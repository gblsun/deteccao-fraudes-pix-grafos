"""Leva para o MLflow deste PC as execuções do Windows, do Linux (WSL) e da nuvem, sem duplicar.

De onde vêm:

* ``Windows local``: reports/ambiente_local/exportacoes/*.jsonl (a cada 30 s);
* ``Linux (WSL) local``: reports/ambiente_linux/exportacoes/*.jsonl (a cada 30 s);
* ``nuvem``: a pasta reports/nuvem/ da branch resultados-nuvem no GitHub (a cada 5 min). O ``git fetch`` só atualiza a
  referência origin/resultados-nuvem, e os arquivos são lidos direto do git: a branch em uso e a árvore de trabalho
  não mudam. Enquanto a branch não existe, só espera.

A etiqueta ``ambiente`` vem da origem, e não do que o arquivo diz. Formatos aceitos:

* o de ``pixfraud.run_export``, uma execução por linha (o recomendado);
* JSON ou JSONL com ``run.to_dictionary()`` do MLflow (``info`` e ``data``), solto, em lista ou dentro de ``runs``;
* o mesmo achatado, como a nuvem publica: ``run_name`` (ou ``run_id``), ``params``, ``metrics`` e ``tags``;
* CSV de ``mlflow.search_runs()`` (colunas run_id ou run_name, metrics.*, params.*, tags.*).

O experimento é o cenário (``params.cenario``), como na grade local; sem ele, o nome que o export der.

Outros arquivos são ignorados. Cada execução guarda a etiqueta ``origem_id``; se ela já existe, só é atualizada
quando o conteúdo muda, e uma que você apagou no painel não volta. O conteúdo é tratado só como dado.

Uso, da raiz do repositório:
    python reports/ambiente_local/sincronizar_mlflow.py            # fica sincronizando
    python reports/ambiente_local/sincronizar_mlflow.py --uma-vez
"""

import argparse
import hashlib
import io
import json
import math
import msvcrt
import os
import subprocess
import time
from datetime import datetime
from pathlib import Path

os.environ["MLFLOW_DISABLE_TELEMETRY"] = "true"  # nada sai desta máquina
os.environ["MLFLOW_DISABLE_AGENT_HINT"] = "1"

import pandas as pd  # noqa: E402
from mlflow.entities import Metric, Param, RunTag, ViewType  # noqa: E402
from mlflow.tracking import MlflowClient  # noqa: E402

from pixfraud.run_export import CLOUD, LINUX, WINDOWS  # noqa: E402

BRANCH, CLOUD_FOLDER, MAX_BYTES = "resultados-nuvem", "reports/nuvem", 100 * 2**20
ENDED = ("FINISHED", "FAILED", "KILLED")


def main() -> None:
    """Sincroniza uma vez ou fica em laço; só uma cópia pode rodar por vez."""
    parser = argparse.ArgumentParser(description="Junta no MLflow local as execuções dos três ambientes.")
    parser.add_argument("--mlflow", default="reports/ambiente_local/mlflow")
    parser.add_argument("--repo", default=".")
    parser.add_argument("--uma-vez", action="store_true")
    args = parser.parse_args()
    repo, folder = Path(args.repo), Path(args.mlflow).resolve()
    lock = open(folder / "sincronizar.lock", "w")  # noqa: SIM115 - fica aberto enquanto o script roda
    try:
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
    except OSError:
        raise SystemExit("já há um sincronizador rodando") from None
    target, cloud, next_cloud = Target(folder), Cloud(repo), 0.0
    files = {WINDOWS: repo / "reports/ambiente_local/exportacoes", LINUX: repo / "reports/ambiente_linux/exportacoes"}
    seen = {}
    while True:
        for where, place in files.items():
            for path in sorted(place.glob("*.jsonl")):
                stamp = (path.stat().st_size, path.stat().st_mtime_ns)
                if seen.get(path) != stamp and attempt(lambda p=path, w=where: target.save(
                        parse(p.name, p.read_bytes()), w), path.name):
                    seen[path] = stamp
        if time.time() >= next_cloud:
            attempt(lambda: cloud.sync(target), "nuvem")
            next_cloud = time.time() + 300
        if args.uma_vez:
            break
        time.sleep(30)


def say(text: str) -> None:
    """Uma linha no log, com a hora."""
    print(f"{datetime.now():%d/%m %H:%M:%S} {text}", flush=True)


def attempt(action, label: str) -> bool:
    """Executa ``action``; um erro vira aviso, e a próxima volta tenta de novo."""
    try:
        return action() is not False
    except Exception as error:  # noqa: BLE001 - o sincronizador não pode parar por um arquivo ou pela rede
        say(f"aviso ({label}): {type(error).__name__}: {str(error)[:300]}")
        return False


class Cloud:
    """A branch de resultados da nuvem, lida sem tocar na árvore de trabalho."""

    def __init__(self, repo: Path):
        """``repo`` é o clone local; nada nele muda além da referência remota da branch."""
        self.repo, self.imported, self.state = repo, None, None

    def sync(self, target: "Target") -> bool:
        """Importa o que houver de novo na branch, se ela já existir."""
        found = self._git("ls-remote", "--heads", "origin", f"refs/heads/{BRANCH}").split()
        if not found:
            self._note(f"a branch {BRANCH} ainda não existe: esperando")
            return True
        if found[0].decode() == self.imported:
            return True
        ref = f"refs/remotes/origin/{BRANCH}"
        self._git("fetch", "--quiet", "--no-tags", "--no-write-fetch-head", "--no-auto-maintenance", "origin",
                  f"+refs/heads/{BRANCH}:{ref}")
        commit = self._git("rev-parse", ref).decode().strip()
        runs, skipped = {}, []
        for line in self._git("ls-tree", "-r", "-l", "-z", commit, "--", f"{CLOUD_FOLDER}/").decode().split("\0"):
            if not line:
                continue
            (_, kind, blob, size), path = line.split("\t")[0].split(), line.split("\t", 1)[1]
            if kind != "blob" or not path.endswith((".json", ".jsonl", ".csv")) or int(size) > MAX_BYTES:
                continue
            try:
                found_here = parse(path, self._git("cat-file", "blob", blob))
            except (ValueError, KeyError, TypeError, AttributeError) as error:
                skipped.append(f"{path} ({type(error).__name__})")
                continue
            runs |= {r["id"]: r for r in found_here}
        self._note(f"nuvem em {commit[:7]}: {len(runs)} execuções no export"
                   + (f"; arquivos ilegíveis: {', '.join(skipped)}" if skipped else ""))
        if target.save(list(runs.values()), CLOUD):
            self.imported = commit
        return True

    def _note(self, text: str) -> None:
        """Escreve no log só quando a situação muda."""
        if text != self.state:
            say(text)
            self.state = text

    def _git(self, *args: str) -> bytes:
        """Saída de um comando do git, que nunca abre janela pedindo senha."""
        quiet = os.environ | {"GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}
        done = subprocess.run(["git", "--no-optional-locks", "-C", str(self.repo), *args], capture_output=True,
                              env=quiet, stdin=subprocess.DEVNULL, timeout=240)
        if done.returncode:
            raise RuntimeError(f"git {args[0]}: {done.stderr.decode(errors='replace').strip()}")
        return done.stdout


def parse(name: str, content: bytes) -> list[dict]:
    """As execuções de um arquivo, todas no formato de ``pixfraud.run_export``; vazio se não for um export."""
    text = content.decode("utf-8-sig")
    if name.endswith(".csv"):
        header = text.split("\n", 1)[0]
        if ("run_id" not in header and "run_name" not in header) or "metrics." not in header:
            return []
        records = [_from_table(r) for r in pd.read_csv(io.StringIO(text), dtype=str).to_dict("records")]
    elif name.endswith(".jsonl"):
        lines = text.split("\n")[:-1]  # sem a última, que pode estar sendo escrita agora; completa, ela é vazia
        records = [json.loads(line) for line in lines if line.strip()]
    else:
        records = json.loads(text)
        records = records.get("runs", [records]) if isinstance(records, dict) else records
    runs = {}
    for record in records if isinstance(records, list) else []:
        if isinstance(record, dict) and "info" in record and "data" in record:
            record = _from_mlflow(record)
        elif isinstance(record, dict) and "metrics" in record and ("run_name" in record or "run_id" in record):
            record = _from_mlflow({"info": {k: record.get(k) for k in ("run_id", "run_name", "status", "start_time",
                                                                       "end_time")}
                                   | {"run_id": record.get("run_id") or record["run_name"],
                                      "experiment_name": record.get("experiment")},
                                   "data": {k: record.get(k) for k in ("params", "metrics", "tags")}})
        if isinstance(record, dict) and {"id", "experimento", "metricas"} <= set(record):
            runs[record["id"]] = record  # a última linha de cada id é a mais nova
    return list(runs.values())


def _from_mlflow(run: dict) -> dict:
    """Converte ``run.to_dictionary()``. A ``chave`` da grade, que não muda se a nuvem recomeçar, vale mais que o id."""
    info, data = run["info"], run["data"]
    params, tags = data.get("params") or {}, data.get("tags") or {}
    key = f"{tags['versao']}-{tags['chave']}" if tags.get("chave") and tags.get("versao") else info["run_id"]
    return {"id": key, "nome": info.get("run_name") or tags.get("mlflow.runName") or key,
            "experimento": (params.get("cenario") or run.get("experiment_name") or info.get("experiment_name")
                            or "nuvem"),
            "status": info.get("status") or "FINISHED", "inicio_ms": info.get("start_time"),
            "fim_ms": info.get("end_time"), "parametros": params, "metricas": data.get("metrics") or {},
            "etiquetas": tags}


def _from_table(row: dict) -> dict:
    """Converte uma linha de ``mlflow.search_runs()``."""
    row = {k: v for k, v in row.items() if isinstance(v, str)}  # sem as células vazias

    def part(prefix):
        """As colunas que começam com ``prefix``."""
        return {k[len(prefix):]: v for k, v in row.items() if k.startswith(prefix)}

    def when(column):
        """Horário da coluna em milissegundos."""
        if column not in row:
            return None
        value = row[column]
        return int(float(value)) if value.replace(".", "", 1).isdigit() else int(pd.Timestamp(value).timestamp() * 1000)

    info = {"run_id": row.get("run_id") or row["run_name"], "run_name": row.get("run_name"),
            "status": row.get("status"), "start_time": when("start_time"),
            "end_time": when("end_time"), "experiment_name": row.get("experiment_name")}
    return _from_mlflow({"info": info, "data": {"params": part("params."), "metrics": part("metrics."),
                                                "tags": part("tags.")}})


class Target:
    """O MLflow deste PC, gravado direto no banco: funciona mesmo com o painel fechado."""

    def __init__(self, folder: Path):
        """Lê o que já foi importado, incluindo o que foi apagado no painel."""
        self.folder, self.client = folder, MlflowClient(f"sqlite:///{(folder / 'mlflow.db').as_posix()}")
        self.experiments, self.known = {}, {}
        for experiment in self.client.search_experiments(view_type=ViewType.ALL):
            self.experiments[experiment.name] = experiment.experiment_id
            token = None
            while True:
                page = self.client.search_runs([experiment.experiment_id], "tags.origem_id LIKE '%'", ViewType.ALL,
                                               max_results=1000, page_token=token)
                for run in page:
                    tags = run.data.tags
                    self.known[tags["ambiente"], tags["origem_id"]] = [
                        run.info.run_id, tags.get("origem_hash"), set(run.data.params),
                        run.info.lifecycle_stage == "deleted"]
                token = page.token
                if not token:
                    break

    def save(self, runs: list[dict], where: str) -> bool:
        """Cria as execuções novas e atualiza as que mudaram; devolve se todas deram certo."""
        created = updated = failed = 0
        for run in runs:
            digest = hashlib.sha256(json.dumps(run, sort_keys=True).encode()).hexdigest()[:24]
            old = self.known.get((where, str(run["id"])))
            if old and (old[3] or old[1] == digest):
                continue
            if attempt(lambda r=run, d=digest: self._write(r, where, d), f"execução {run['id']}"):
                created, updated = created + (not old), updated + bool(old)
            else:
                failed += 1
            time.sleep(0.03)  # deixa o banco livre para a grade, que grava nele ao mesmo tempo
        if created or failed or (updated and where == CLOUD):
            say(f"{where}: {created} novas, {updated} atualizadas" + (f", {failed} com erro" if failed else ""))
        return not failed

    def _write(self, run: dict, where: str, digest: str) -> None:
        """Grava uma execução; ``origem_hash`` vai por último, então uma gravação pela metade é refeita."""
        key, now = (where, str(run["id"])), int(time.time() * 1000)
        status, tags = str(run.get("status") or "FINISHED"), run.get("etiquetas") or {}
        if key not in self.known:
            created = self.client.create_run(
                self._experiment(str(run["experimento"])), start_time=int(run.get("inicio_ms") or now),
                tags={"ambiente": where, "origem_id": key[1]}, run_name=str(run.get("nome") or key[1])[:250])
            self.known[key] = [created.info.run_id, None, set(), False]
        old = self.known[key]
        params = {k: v for k, v in (run.get("parametros") or {}).items() if k not in old[2]}
        params |= {} if "ambiente" in old[2] else {"ambiente": where}
        values = {k: float(v) for k, v in run["metricas"].items() if v is not None}
        self.client.log_batch(
            old[0], [Metric(k, v, now, int(run.get("passo") or 0)) for k, v in values.items() if math.isfinite(v)],
            [Param(k, str(v)[:6000]) for k, v in params.items()][:100],
            [RunTag(k, str(v)[:5000]) for k, v in tags.items()
             if not k.startswith("mlflow.") and k not in ("ambiente", "origem_id", "origem_hash")][:90])
        old[2] |= set(params)
        if status in ENDED:
            self.client.set_terminated(old[0], status, int(run.get("fim_ms") or now))
        self.client.set_tag(old[0], "origem_hash", digest)
        old[1] = digest

    def _experiment(self, name: str) -> str:
        """O id do experimento, criado se for novo (a grade pode tê-lo criado nesse meio-tempo)."""
        if name not in self.experiments:
            found = self.client.get_experiment_by_name(name)
            place = (self.folder / "artefatos" / hashlib.sha256(name.encode()).hexdigest()[:12]).as_uri()
            self.experiments[name] = found.experiment_id if found else self.client.create_experiment(name, place)
        return self.experiments[name]


if __name__ == "__main__":
    main()
