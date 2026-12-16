"""Registra as execuções da grade no MLflow, um experimento por cenário, direto no banco local.

Só o processo principal grava, então não há disputa pelo banco. Cada execução tem uma chave: se a grade cair e for
retomada, o que já está no MLflow não é registrado de novo. Um erro do MLflow vira aviso e nunca derruba a grade, que
guarda os mesmos números nos CSVs.
"""

import ast
import hashlib
import os
import time
from pathlib import Path

os.environ["MLFLOW_DISABLE_TELEMETRY"] = "true"  # nada sai desta máquina

from mlflow.entities import Metric, Param, RunTag  # noqa: E402
from mlflow.tracking import MlflowClient  # noqa: E402

METRICS = {"average_precision": "AP", "precision_at_k": "P_at_k", "roc_auc": "ROC_AUC", "segundos": "tempo_s",
           "taxa_fraude": "AP_do_acaso"}
PARAMS = ["cenario", "modelo", "atributos", "variante", "protocolo", "semente"]


class Registro:
    """A ligação com o MLflow guardado em ``folder``."""

    def __init__(self, folder: str, version: str, threads: int, environment: str = "local"):
        """Abre (ou cria) o banco e lembra o que já foi registrado com esta versão do código."""
        self.folder = Path(folder).resolve()
        self.folder.mkdir(parents=True, exist_ok=True)
        self.client = MlflowClient(f"sqlite:///{(self.folder / 'mlflow.db').as_posix()}")
        self.version, self.threads, self.environment = version, threads, environment
        self.experiments, self.known, self.progress = {}, {}, {}

    def grava(self, rows: list[dict], stage: str, done: int, total: int) -> None:
        """Registra as linhas de um job e o andamento da etapa."""
        try:
            for row in rows:
                self._run(row, stage)
            self._progress(stage, done, total)
        except Exception as error:  # noqa: BLE001 - o painel é opcional; a grade não pode parar por causa dele
            print(f"aviso: MLflow não registrou ({type(error).__name__}: {error})", flush=True)

    def _experiment(self, name: str) -> str:
        """O id do experimento, criado na primeira vez."""
        if name not in self.experiments:
            found = self.client.get_experiment_by_name(name)
            place = (self.folder / "artefatos" / name).as_uri()
            self.experiments[name] = found.experiment_id if found else self.client.create_experiment(name, place)
        return self.experiments[name]

    def _keys(self, experiment: str) -> set:
        """As chaves já registradas no experimento."""
        if experiment not in self.known:
            keys, token = set(), None
            while True:
                page = self.client.search_runs([experiment], f"tags.versao = '{self.version}'", max_results=1000,
                                               page_token=token)
                keys |= {run.data.tags.get("chave") for run in page if run.info.status == "FINISHED"}
                token = page.token
                if not token:
                    break
            self.known[experiment] = keys
        return self.known[experiment]

    def _run(self, row: dict, stage: str) -> None:
        """Uma execução: parâmetros, métricas e etiquetas."""
        identity = [stage, *(str(row[p]) for p in PARAMS), row["parametros"]]
        key = hashlib.sha256("|".join(identity).encode()).hexdigest()[:20]
        experiment = self._experiment(row["cenario"])
        if key in self._keys(experiment):
            return
        end = int(row["terminou_em"] * 1000)
        name = f"{row['modelo']} {row['atributos']} {row['variante']} s{row['semente']}"
        tags = {"chave": key, "versao": self.version, "etapa": stage, "ambiente": self.environment,
                "rotulos": "sem" if row["protocolo"] == "sem_rotulos" else "com"}
        run = self.client.create_run(experiment, start_time=end - int(row["segundos"] * 1000), tags=tags, run_name=name)
        params = {p: row[p] for p in PARAMS} | {"ambiente": self.environment, "etapa": stage, "threads": self.threads}
        params |= {f"hp_{k}": v for k, v in ast.literal_eval(row["parametros"]).items()}
        metrics = [Metric(new, float(row[old]), end, 0) for old, new in METRICS.items()]
        self.client.log_batch(run.info.run_id, metrics, [Param(k, str(v)) for k, v in params.items()],
                              [RunTag("hiperparametros", row["parametros"])])
        self.client.set_terminated(run.info.run_id, end_time=end)
        self._keys(experiment).add(key)

    def _progress(self, stage: str, done: int, total: int) -> None:
        """Quantos jobs da etapa terminaram, num experimento só de andamento."""
        if stage not in self.progress:
            self.progress[stage] = self.client.create_run(self._experiment("andamento"), run_name=stage,
                                                          tags={"versao": self.version}).info.run_id
        now, run = int(time.time() * 1000), self.progress[stage]
        self.client.log_batch(run, [Metric("prontos", done, now, done), Metric("total", total, now, done),
                                    Metric("porcento", 100 * done / total, now, done)])
        if done == total:
            self.client.set_terminated(run)
