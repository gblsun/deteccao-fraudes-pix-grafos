"""Roda no Linux (WSL), uma depois da outra, as três rodadas já feitas no Windows: grade, 30 sementes e pix_real.

Os cálculos acontecem numa cópia do repositório no disco do próprio Linux, mais rápido que /mnt/c. Para esta pasta, no
Windows, vão:

* <rodada>/: o rodada.log, enquanto roda, e as tabelas, quando termina, com a coluna ``ambiente`` na frente;
* exportacoes/*.jsonl: cada execução, que sincronizar_mlflow.py importa no MLflow (as 30 sementes não exportam);
* ambiente.csv e ambiente.json: uma linha por tentativa, com as mesmas colunas de reports/ambiente_local/ambiente.csv.

Rodar de novo depois de uma queda pula as rodadas concluídas e retoma a que parou, como uma nova tentativa. O
``pix_real`` começa com 3 redes por vez, porque o WSL só tem 15 GB; se cair, tenta com 2 e depois com 1.

Uso, no WSL, da raiz da cópia:
    python reports/ambiente_linux/rodar_tudo.py --destino /mnt/c/.../reports/ambiente_linux
"""

import argparse
import csv
import importlib.metadata
import json
import os
import platform
import shutil
import subprocess
import sys
import types
from datetime import datetime
from pathlib import Path

import torch

from pixfraud.run_export import LINUX

sys.modules["registro"] = types.SimpleNamespace(Registro=None)  # o do Windows precisa do MLflow
sys.path.insert(0, "reports/ambiente_local")

import configuracoes  # noqa: E402

HERE = Path("reports/ambiente_linux")
LIBRARIES = ["numpy", "pandas", "scipy", "scikit-learn", "networkx", "torch", "torch-geometric"]
CPU_ONLY = "Isolation Forest e DBSCAN só têm versão para CPU"
PIX = [f"{configuracoes.PIX}", "--sementes", "30", "--sementes-grandes", "10", "--processos", "6",
       "--saida", f"{HERE}/pix_real", "--exportar", f"{HERE}/exportacoes/pix_real.jsonl", "--processos-grandes"]
# rodada -> (comandos a tentar, pasta das tabelas, metadados finais, GPU usada, motivo)
RUNS = {
    "grade": ([[f"{HERE}/rodar_grade_linux.py", "--processos", "6"]], "grade", "grade/meta.json", "em parte",
              "DOMINANT e GraphSAGE na GPU; os outros modelos só têm versão para CPU"),
    "calibrado_30_sementes": ([[configuracoes.CALIBRADO, "--sementes", "30", "--processos", "6",
                                "--saida", f"{HERE}/calibrado_30_sementes"]], "calibrado_30_sementes",
                              "calibrado_30_sementes/results/calibrado_meta.json", "não", CPU_ONLY),
    "pix_real": ([[*PIX, n] for n in ("3", "2", "1")], "pix_real", "pix_real/results/pix_real_meta.json", "não",
                 CPU_ONLY),
}


def main() -> None:
    """Roda a fila e atualiza a tabela de ambiente a cada início e fim."""
    parser = argparse.ArgumentParser(description="As três rodadas no Linux, em fila.")
    parser.add_argument("--destino", required=True, help="reports/ambiente_linux do repositório no Windows")
    parser.add_argument("--rodadas", nargs="+", default=list(RUNS), choices=list(RUNS))
    parser.add_argument("--processos", default="6", help="processos em paralelo (memória!); não muda os resultados")
    args = parser.parse_args()
    target, fixed = Path(args.destino), machine()
    table = target / "ambiente.json"
    rows = json.loads(table.read_text(encoding="utf-8"))["rodadas"] if table.exists() else []
    for row in rows:
        if row["status"] == "em andamento":  # a fila caiu sem conseguir anotar o fim
            log = target / row["rodada"] / "rodada.log"
            row.update(status="interrompida", fim=moment(log.stat().st_mtime) if log.exists() else "",
                       observacao="a fila caiu; o fim é a última linha do log")
    for name in args.rodadas:
        commands, folder, meta, gpu, reason = RUNS[name]
        if any(r["rodada"] == name and r["status"] == "concluída" for r in rows):
            continue
        for command in commands:
            command = [args.processos if before == "--processos" else part
                       for before, part in zip(["", *command], command)]
            row = {"rodada": name, "tentativa": 1 + sum(r["rodada"] == name for r in rows), "inicio": moment(),
                   "fim": "", "status": "em andamento", **plan(name, command), "gpu_usada": gpu, "gpu_motivo": reason,
                   "observacao": ""}
            rows.append(row)
            save(target, rows, fixed)
            print(f"{row['inicio']} começa {name}, tentativa {row['tentativa']}", flush=True)
            code = run(command, target / folder / "rodada.log")
            row["fim"], done = moment(), code == 0 and (HERE / meta).exists()
            row["status"] = "concluída" if done else "falhou"
            row["observacao"] = "" if done else f"saiu com código {code}; ver rodada.log"
            if done:
                copy_results(HERE / folder, target / folder)
            save(target, rows, fixed)
            print(f"{row['fim']} {row['status']}: {name}", flush=True)
            if done:
                break


def run(command: list[str], log: Path) -> int:
    """Roda um script e acrescenta tudo o que ele imprime ao log."""
    log.parent.mkdir(parents=True, exist_ok=True)
    # sem isto, cada um dos processos paralelos abriria 16 threads
    env = {**os.environ, "OMP_NUM_THREADS": "2", "OPENBLAS_NUM_THREADS": "2"}
    with log.open("a", encoding="utf-8") as file:
        return subprocess.run([sys.executable, "-u", "-W", "ignore", *command], stdout=file, stderr=subprocess.STDOUT,
                              env=env).returncode


def plan(name: str, command: list[str]) -> dict:
    """Commit, sementes e configuração, tirados dos próprios scripts, como na tabela do Windows."""
    seeds, config = configuracoes.PLANS[name]()
    changed = [line[3:] for line in configuracoes._git("status", "--porcelain", "-uall", "--", *configuracoes.CODE)
               .splitlines()]
    copy = HERE / "registros" / "codigo.zip"
    return {"commit": configuracoes._git("rev-parse", "HEAD").strip(), "sementes": seeds,
            "config": {"comando": "python " + " ".join(command), **config,
                       "codigo": {"copia": copy.as_posix(), "fora_do_commit": changed}},
            "mudancas_nao_commitadas": "sim" if changed else "não"}


def machine() -> dict:
    """A máquina e as versões, iguais para todas as rodadas."""
    cpu = next(line.split(":")[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
               if line.startswith("model name"))
    cores = {line for line in subprocess.run(["lscpu", "-p=CORE,SOCKET"], capture_output=True, text=True,
                                             check=True).stdout.splitlines() if not line.startswith("#")}
    memory = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**30
    system = platform.freedesktop_os_release()["PRETTY_NAME"]
    return {"sistema": f"{system} no WSL 2 ({platform.release()})", "cpu": cpu, "nucleos_fisicos": len(cores),
            "nucleos_logicos": os.cpu_count(), "memoria_gb": round(memory, 1), "gpu": torch.cuda.get_device_name(0),
            "python": platform.python_version(), **{n: importlib.metadata.version(n) for n in LIBRARIES}}


def save(target: Path, rows: list[dict], fixed: dict) -> None:
    """Grava ambiente.csv e ambiente.json, com as colunas na ordem da tabela do Windows."""
    now = moment()
    first = ["rodada", "tentativa", "inicio", "fim", "status", "commit", "sementes", "config",
             "mudancas_nao_commitadas"]
    machine_first = ["sistema", "cpu", "nucleos_fisicos", "nucleos_logicos", "memoria_gb", "gpu"]
    lines = []
    for r in rows:
        r["duracao_min"] = round((datetime.fromisoformat(r["fim"]) - datetime.fromisoformat(r["inicio"]))
                                 .total_seconds() / 60, 1) if r["fim"] else ""
        lines.append({"ambiente": LINUX, **{k: r[k] for k in first}, "duracao_min": r["duracao_min"],
                      **{k: fixed[k] for k in machine_first}, "gpu_usada": r["gpu_usada"],
                      "gpu_motivo": r["gpu_motivo"], **{k: v for k, v in fixed.items() if k not in machine_first},
                      "mlflow": "", "observacao": r["observacao"], "atualizado_em": now})
    target.mkdir(parents=True, exist_ok=True)
    with (target / "ambiente.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, list(lines[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows({k: json.dumps(v, ensure_ascii=False) if isinstance(v, dict) else v for k, v in line.items()}
                         for line in lines)
    partial = target / "ambiente.parcial"
    partial.write_text(json.dumps({"ambiente": LINUX, "atualizado_em": now, "maquina": fixed, "rodadas": rows},
                                  indent=2, ensure_ascii=False), encoding="utf-8")
    partial.replace(target / "ambiente.json")


def copy_results(source: Path, target: Path) -> None:
    """Leva as tabelas e figuras para o Windows, com ``ambiente`` como primeira coluna dos CSV."""
    for path in source.rglob("*"):
        relative = path.relative_to(source)
        if path.is_dir() or "logs" in relative.parts:
            continue
        (target / relative).parent.mkdir(parents=True, exist_ok=True)
        if path.suffix != ".csv":
            shutil.copyfile(path, target / relative)
            continue
        with path.open(encoding="utf-8", newline="") as file:
            rows = list(csv.reader(file))
        with (target / relative).open("w", encoding="utf-8", newline="") as file:
            csv.writer(file, lineterminator="\n").writerows(
                [["ambiente", *rows[0]], *([LINUX, *r] for r in rows[1:])] if rows else [])


def moment(seconds: float | None = None) -> str:
    """Data e hora locais no formato ISO."""
    when = datetime.now() if seconds is None else datetime.fromtimestamp(seconds)
    return when.isoformat(timespec="seconds")


if __name__ == "__main__":
    main()
