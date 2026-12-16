"""Onde cada rodada local rodou, com que máquina e como terminou, em tabelas prontas para o painel.

Grava nesta pasta:

* ambiente.csv: uma linha por tentativa de rodada. As nove primeiras colunas são as mesmas na nuvem: ambiente,
  rodada, tentativa, inicio, fim, status, commit, sementes e config (as duas últimas em JSON, ver
  configuracoes.py). Depois vêm se havia mudanças não commitadas, a máquina e as versões;
* ambiente.json: o mesmo, com a máquina separada das rodadas.

Quando uma rodada termina, põe ``ambiente`` como primeira coluna de todas as tabelas de resultado dela, para juntar
com as da nuvem. Só observa de fora: não altera os scripts nem os processos das rodadas.

Status: ``concluída`` (gravou os metadados finais), ``em andamento``, ``na fila``, ``falhou`` (parou com erro no log)
ou ``interrompida`` (parou sem erro e sem terminar).

Uso, da raiz do repositório:
    python reports/ambiente_local/gerar_ambiente.py            # atualiza uma vez
    python reports/ambiente_local/gerar_ambiente.py --vigiar   # atualiza a cada minuto até todas terminarem
"""

import argparse
import csv
import importlib.metadata
import json
import os
import platform
import subprocess
import time
import winreg
from datetime import datetime
from pathlib import Path

import torch
from configuracoes import registro

FOLDER, ENVIRONMENT = Path("reports/ambiente_local"), "Windows local"
LIBRARIES = ["numpy", "pandas", "scipy", "scikit-learn", "networkx", "torch", "torch-geometric", "mlflow"]
# rodada -> (trecho do comando, metadados finais, pastas das tabelas)
RUNS = {
    "grade": ("rodar_grade.py", "grade/meta.json", "grade"),
    "calibrado_30_sementes": ("investigar_calibrado.py", "calibrado_30_sementes/results/calibrado_meta.json",
                              "calibrado_30_sementes/results"),
    "pix_real": ("comparar_dataset_realista.py", "pix_real/results/pix_real_meta.json", "pix_real/results"),
}
# tentativas que o reinício inesperado do PC derrubou, com os horários dos logs e do Windows
REBOOT = "2026-12-14T19:24:35"
BEFORE = [
    {"rodada": "pix_real", "tentativa": 1, "inicio": "2026-12-14T16:14:37", "fim": REBOOT, "status": "interrompida",
     "observacao": "reinício inesperado do PC; nada ficou salvo e os 4 cenários prontos foram perdidos"},
    {"rodada": "calibrado_30_sementes", "tentativa": 1, "inicio": "2026-12-14T19:19:57", "fim": REBOOT,
     "status": "interrompida", "observacao": "reinício inesperado do PC; nada ficou salvo"},
]
NOTES = {
    "calibrado_30_sementes": "aproveita 16 redes calculadas entre 19h39 e 19h50, antes de mudar de pasta",
    "grade": "dividiu o processador com outras rodadas: os tempos por modelo são aproximados. Em 15/12 os "
             "testes que faltavam do DOMINANT no calibrado foram para a GPU",
}
# a grade começou na CPU e terminou o DOMINANT na GPU, com o Python de .venv-gpu (grade/dominant_gpu.py)
GRADE_GPU = {"gpu_usada": "em parte",
             "gpu_motivo": "só os últimos testes do DOMINANT no calibrado (dispositivo = cuda em execucoes.csv), com "
                           "torch 2.15.0+cu132; o resto na CPU"}


def main() -> None:
    """Atualiza os arquivos uma vez ou, com ``--vigiar``, até todas as rodadas terminarem."""
    parser = argparse.ArgumentParser(description="Metadados do ambiente das rodadas locais.")
    parser.add_argument("--vigiar", action="store_true")
    args = parser.parse_args()
    fixed = machine()
    while True:
        try:
            rows = update(fixed)
        except (OSError, ValueError) as error:  # arquivo em uso: tenta de novo em um minuto
            print(f"aviso: {error}", flush=True)
            rows = None
        if not args.vigiar or (rows and all(r["status"] == "concluída" for r in rows if r["tentativa"] == 2
                                            or r["rodada"] == "grade")):
            break
        time.sleep(60)


def update(fixed: dict) -> list[dict]:
    """Mede o estado de cada rodada, marca as tabelas das concluídas e grava os dois arquivos."""
    commands, now = running(), datetime.now().isoformat(timespec="seconds")
    rows = [*BEFORE]
    for name, (command, meta, tables) in RUNS.items():
        alive = [command, "dominant_gpu.py"] if name == "grade" else [command]
        rows.append({"rodada": name, "tentativa": 1 + sum(b["rodada"] == name for b in BEFORE),
                     **state(name, any(c in line for line in commands for c in alive), FOLDER / meta)})
        if rows[-1]["status"] == "concluída":
            for path in (FOLDER / tables).glob("*.csv"):
                add_column(path)
    table = []
    for r in rows:
        code = registro(r["rodada"], r["tentativa"], r["status"])
        table.append({
            "ambiente": ENVIRONMENT, **{k: r[k] for k in ("rodada", "tentativa", "inicio", "fim", "status")},
            **{k: code[k] for k in ("commit", "sementes", "config", "mudancas_nao_commitadas")},
            "duracao_min": minutes(r["inicio"], r["fim"]), **fixed, **(GRADE_GPU if r["rodada"] == "grade" else {}),
            "mlflow": fixed["mlflow"]
            if r["rodada"] == "grade" or (r["rodada"], r["tentativa"]) == ("pix_real", 2) else "",
            "observacao": r["observacao"], "atualizado_em": now})
    lines = [[json.dumps(v, ensure_ascii=False) if isinstance(v, dict) else v for v in r.values()] for r in table]
    replace_file(FOLDER / "ambiente.csv", lambda f: write_rows(f, [list(table[0]), *lines]))
    content = {"ambiente": ENVIRONMENT, "atualizado_em": now, "maquina": fixed, "rodadas": [
        {k: v for k, v in r.items() if k not in fixed and k != "atualizado_em"} for r in table]}
    replace_file(FOLDER / "ambiente.json", lambda f: json.dump(content, f, indent=2, ensure_ascii=False))
    return rows


def machine() -> dict:
    """A máquina e as versões, iguais para todas as rodadas."""
    def cim(query):
        """Uma propriedade do Windows, pelo PowerShell (só leitura)."""
        done = subprocess.run(["powershell", "-NoProfile", "-Command", query], capture_output=True, text=True,
                              check=True)
        return done.stdout.strip()

    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows NT\CurrentVersion") as key:
        release = winreg.QueryValueEx(key, "DisplayVersion")[0]
    gpu = cim("(Get-CimInstance Win32_VideoController | Where-Object Name -match 'NVIDIA').Name")
    used = torch.cuda.is_available()
    return {
        "sistema": f"{cim('(Get-CimInstance Win32_OperatingSystem).Caption')} {release} ({platform.version()})",
        "cpu": cim("(Get-CimInstance Win32_Processor).Name"),
        "nucleos_fisicos": int(cim("(Get-CimInstance Win32_Processor).NumberOfCores")),
        "nucleos_logicos": os.cpu_count(),
        "memoria_gb": round(int(cim("(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory")) / 2**30, 1),
        "gpu": gpu, "gpu_usada": "sim" if used else "não",
        "gpu_motivo": "" if used else f"o PyTorch instalado é só para CPU ({torch.__version__})",
        "python": platform.python_version(), **{n: importlib.metadata.version(n) for n in LIBRARIES},
    }


def running() -> list[str]:
    """As linhas de comando dos processos Python em execução."""
    query = "(Get-CimInstance Win32_Process -Filter \"name='python.exe'\").CommandLine"
    done = subprocess.run(["powershell", "-NoProfile", "-Command", query], capture_output=True, text=True, check=True)
    return [line for line in done.stdout.splitlines() if "ambiente_local" in line]


def state(name: str, alive: bool, meta: Path) -> dict:
    """Início, fim e status de uma rodada, pelo log, pelos processos e pelos metadados finais."""
    log, note = FOLDER / name / "rodada.log", NOTES.get(name, "")
    if not log.exists():
        return {"inicio": "", "fim": "", "status": "na fila", "observacao": note or "começa quando a grade terminar"}
    info = log.stat()
    start = moment(getattr(info, "st_birthtime", info.st_ctime))
    if meta.exists():
        end = json.loads(meta.read_text(encoding="utf-8"))["gerado_em"]
        return {"inicio": start, "fim": end, "status": "concluída", "observacao": note}
    if alive:
        return {"inicio": start, "fim": "", "status": "em andamento", "observacao": note}
    failed = "Traceback (most recent call last)" in log.read_text(encoding="utf-8", errors="replace")
    return {"inicio": start, "fim": moment(info.st_mtime), "status": "falhou" if failed else "interrompida",
            "observacao": note}


def add_column(path: Path) -> None:
    """Põe ``ambiente`` na frente da tabela, se ainda não houver, sem mexer nos outros valores."""
    with path.open(encoding="utf-8", newline="") as file:
        rows = list(csv.reader(file))
    if rows and "ambiente" not in rows[0]:
        replace_file(path, lambda f: write_rows(f, [["ambiente", *rows[0]], *([ENVIRONMENT, *r] for r in rows[1:])]))


def write_rows(file, rows) -> None:
    """Escreve as linhas em CSV."""
    csv.writer(file, lineterminator="\n").writerows(rows)


def replace_file(path: Path, write) -> None:
    """Grava num arquivo provisório e troca de uma vez, para quem lê nunca pegar um arquivo pela metade."""
    partial = path.with_suffix(path.suffix + ".parcial")
    with partial.open("w", encoding="utf-8", newline="") as file:
        write(file)
    partial.replace(path)


def moment(seconds: float) -> str:
    """Data e hora locais no formato ISO."""
    return datetime.fromtimestamp(seconds).isoformat(timespec="seconds")


def minutes(start: str, end: str) -> float | str:
    """Duração em minutos, ou vazio se ainda não terminou."""
    return round((datetime.fromisoformat(end) - datetime.fromisoformat(start)).total_seconds() / 60, 1) if end else ""


if __name__ == "__main__":
    main()
