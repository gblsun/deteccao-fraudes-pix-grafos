"""Exporta as execuções de um estudo para um arquivo, que depois é importado no MLflow.

Cada linha do arquivo (JSONL) é uma execução. Quem roda o estudo só escreve no arquivo, sem rede e sem precisar do
MLflow instalado: funciona igual no Windows, no Linux (WSL) e na nuvem. Se o estudo for retomado e gravar a mesma
execução de novo, o ``id`` se repete e quem importa a reconhece.
"""

import hashlib
import json
import platform
import time
from pathlib import Path

WINDOWS, LINUX, CLOUD = "Windows local", "Linux (WSL) local", "nuvem"


def environment() -> str:
    """O nome do ambiente em que o código está rodando."""
    if platform.system() == "Windows":
        return WINDOWS
    return LINUX if "microsoft" in platform.release().lower() else CLOUD


class RunExport:
    """O arquivo em que uma rodada grava as suas execuções."""

    def __init__(self, path: str | Path, study: str, version: str = "", where: str | None = None):
        """``study`` é o nome da rodada; ``version`` muda quando o código ou a configuração mudam."""
        self.path, self.study, self.version, self.where = Path(path), study, version, where or environment()
        self.began = int(time.time() * 1000)

    def add(self, experiment: str, name: str, params: dict, metrics: dict, tags: dict | None = None,
            ended: float | None = None) -> None:
        """Grava uma execução terminada; ``metrics["tempo_s"]``, se houver, dá o horário de início."""
        end = int((ended or time.time()) * 1000)
        start = end - int(1000 * metrics.get("tempo_s", 0))
        self._write(experiment, name, params, metrics, tags or {}, "FINISHED", start, end, 0)

    def progress(self, stage: str, done: int, total: int) -> None:
        """Atualiza o andamento de uma etapa, no experimento ``andamento``."""
        self._write("andamento", f"{self.study} {stage}", {"rodada": self.study, "etapa": stage},
                    {"prontos": done, "total": total, "porcento": 100 * done / total}, {},
                    "FINISHED" if done == total else "RUNNING", self.began, int(time.time() * 1000), done)

    def _write(self, experiment, name, params, metrics, tags, status, start, end, step) -> None:
        """Acrescenta uma linha ao arquivo."""
        params = {k: str(v) for k, v in params.items()}
        identity = [self.where, self.study, self.version, experiment, params]
        line = {"id": hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()[:24],
                "experimento": experiment, "nome": name, "ambiente": self.where, "status": status,
                "inicio_ms": start, "fim_ms": end, "passo": step, "parametros": params,
                "metricas": {k: float(v) for k, v in metrics.items()},
                "etiquetas": {"rodada": self.study, "versao": self.version, **{k: str(v) for k, v in tags.items()}}}
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8", newline="\n") as file:
            file.write(json.dumps(line, ensure_ascii=False) + "\n")
