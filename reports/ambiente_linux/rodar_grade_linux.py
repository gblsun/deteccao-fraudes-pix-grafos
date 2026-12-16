"""A grade de reports/ambiente_local/grade, rodada no Linux (WSL), com as redes neurais na GPU.

A lista de testes, as sementes e a busca são as de ``rodar_grade.py``, sem mudança. O que é próprio do Linux:

* **GPU:** DOMINANT e GraphSAGE rodam na placa; os outros modelos só têm versão para CPU. Os pesos iniciais são os
  mesmos da CPU (sorteados nela, com a mesma semente), mas o dropout da GraphSAGE é sorteado na placa: a AP dela pode
  mudar um pouco em relação à do Windows, sem que haja erro. A coluna ``dispositivo`` diz onde cada linha rodou;
* **fila da placa:** no máximo ``GPU_SLOTS`` processos a usam ao mesmo tempo, para caber nos 6 GB;
* **registro:** no WSL, o endereço 127.0.0.1 não é o do Windows, e gravar no banco do MLflow através de /mnt/c pode
  corrompê-lo. As execuções vão para exportacoes/grade.jsonl, e sincronizar_mlflow.py, no Windows, as importa com a
  etiqueta ``Linux (WSL) local``. Não precisa do MLflow instalado no Linux.

Uso, no WSL, da raiz do repositório (aceita as mesmas opções da grade):
    python reports/ambiente_linux/rodar_grade_linux.py --processos 6
    python reports/ambiente_linux/rodar_grade_linux.py --conferir 2   # GPU contra CPU em redes prontas; não grava
"""

import ast
import contextlib
import fcntl
import itertools
import sys
import time
import types
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from sklearn.metrics import average_precision_score
from sklearn.model_selection import StratifiedKFold, train_test_split

from pixfraud.models.base import prepare_matrix
from pixfraud.models.supervised.neural.graphsage_directed import directed_sage
from pixfraud.run_export import RunExport

METRICS = {"average_precision": "AP", "precision_at_k": "P_at_k", "roc_auc": "ROC_AUC", "segundos": "tempo_s",
           "taxa_fraude": "AP_do_acaso"}
PARAMS = ["cenario", "modelo", "atributos", "variante", "protocolo", "semente"]
ON_GPU, GPU_SLOTS = ("dominant", "graphsage"), 2


class Registro:
    """Substitui o ``Registro`` da grade: mesma interface, mas escreve num arquivo."""

    def __init__(self, folder: str, version: str, threads: int):
        """``folder`` é a pasta das exportações."""
        self.export, self.threads = RunExport(Path(folder) / "grade.jsonl", "grade", version), threads

    def grava(self, rows: list[dict], stage: str, done: int, total: int) -> None:
        """Exporta as linhas de um job e o andamento da etapa."""
        for row in rows:
            params = {p: row[p] for p in PARAMS} | {"etapa": stage, "threads": self.threads}
            params |= {f"hp_{k}": v for k, v in ast.literal_eval(row["parametros"]).items()}
            self.export.add(row["cenario"], f"{row['modelo']} {row['atributos']} {row['variante']} s{row['semente']}",
                            params, {new: row[old] for old, new in METRICS.items()},
                            {"etapa": stage, "rotulos": "sem" if row["protocolo"] == "sem_rotulos" else "com",
                             "dispositivo": row["dispositivo"]},
                            row["terminou_em"])
        self.export.progress(stage, done, total)


# antes de importar a grade, aqui e nos processos que ela abre: assim ela usa este Registro, e não o do MLflow
sys.modules["registro"] = types.SimpleNamespace(Registro=Registro)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ambiente_local" / "grade"))

import dominant_gpu  # noqa: E402
import rodar_grade  # noqa: E402

measure_cpu = rodar_grade.measure


def fit_sage(network, y, fit, check_network, check_y, check, seed, hidden=64, learning_rate=0.01, dropout=0.3,
             epochs=200, patience=20):
    """``rodar_grade.fit_sage`` na GPU: mesma rede, perda, parada e pesos iniciais."""
    torch.manual_seed(seed)
    net = directed_sage(network[0].shape[1], hidden, dropout).cuda()
    network, check_network = [t.cuda() for t in network], [t.cuda() for t in check_network]
    optimizer = torch.optim.Adam(net.parameters(), lr=learning_rate, weight_decay=5e-4)
    positives = max(float(y[fit].sum()), 1.0)
    loss_fn = torch.nn.BCEWithLogitsLoss(pos_weight=torch.tensor((len(fit) - positives) / positives).cuda())
    target, rows = torch.tensor(y[fit], dtype=torch.float32).cuda(), torch.tensor(fit).cuda()
    best, state, waited = -1.0, None, 0
    for _ in range(epochs):
        net.train()
        optimizer.zero_grad()
        loss_fn(net(*network)[rows], target).backward()
        optimizer.step()
        ap = average_precision_score(check_y[check], predict(net, check_network)[check])
        if ap > best:
            best, state, waited = ap, {k: v.clone() for k, v in net.state_dict().items()}, 0
        else:
            waited += 1
            if waited >= patience:
                break
    net.load_state_dict(state)
    return net


def predict(net, network) -> np.ndarray:
    """``rodar_grade.predict`` na GPU."""
    net.eval()
    with torch.no_grad():
        return net(*[t.cuda() for t in network]).cpu().numpy()


def graphsage_scores(graph, features, labels, seed=42, folds=5, **params) -> pd.Series:
    """``graphsage_scores`` do pacote na GPU: mesmas partes e parada (``mesma_rede_original``)."""
    y, scores = labels.reindex(features.index).to_numpy(bool), np.zeros(len(features))
    network = (torch.tensor(prepare_matrix(features), dtype=torch.float32),
               *rodar_grade.edge_tensors(graph, features.index))
    for fold, (train, test) in enumerate(StratifiedKFold(folds, shuffle=True, random_state=seed)
                                         .split(np.zeros(len(y)), y)):
        fit, check = train_test_split(train, test_size=0.2, stratify=y[train], random_state=seed + fold)
        net = fit_sage(network, y, fit, network, y, check, seed * 100 + fold, **params)
        scores[test] = torch.sigmoid(torch.tensor(predict(net, network)))[test].numpy()
    return pd.Series(scores, index=features.index, name="score")


@contextlib.contextmanager
def gpu_turn():
    """Espera uma das ``GPU_SLOTS`` vagas da placa. Se o processo cair, o sistema libera a vaga sozinho."""
    files = [open(f"/tmp/pixfraud_gpu_{i}.vaga", "w") for i in range(GPU_SLOTS)]  # noqa: SIM115
    try:
        for file in itertools.cycle(files):
            try:
                fcntl.flock(file, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                time.sleep(0.1)
        yield
    finally:
        torch.cuda.empty_cache()
        for file in files:
            file.close()


def measure(paths, name, seed, model, *rest) -> list[dict]:
    """``rodar_grade.measure``, com as redes neurais na GPU e a coluna ``dispositivo``."""
    if model not in ON_GPU:
        return [{**row, "dispositivo": "cpu"} for row in measure_cpu(paths, name, seed, model, *rest)]
    with gpu_turn():
        return [{**row, "dispositivo": "cuda"} for row in measure_cpu(paths, name, seed, model, *rest)]


CPU = {n: getattr(rodar_grade, n) for n in ("dominant_scores", "graphsage_scores", "fit_sage", "predict")}
GPU = {"dominant_scores": dominant_gpu.dominant_scores_gpu, "graphsage_scores": graphsage_scores,
       "fit_sage": fit_sage, "predict": predict}
vars(rodar_grade).update(GPU, measure=measure)


def check(n: int) -> None:
    """Compara GPU e CPU nas ``n`` primeiras redes de teste do ``realista``, que já precisam estar prontas."""
    folder = Path("reports/ambiente_linux/grade/logs/redes")
    for i in range(1, n + 1):
        paths = [str(folder / f"realista_{s}.pkl") for s in (i, 2000 + i, 1001)]
        for model, protocol in (("dominant", "sem_rotulos"), ("graphsage", "redes_separadas"),
                                ("graphsage", "mesma_rede_corrigida"), ("graphsage", "mesma_rede_original")):
            job = (paths if protocol == "redes_separadas" else paths[:1], "realista", i, model, "completo", "original",
                   protocol, [rodar_grade.candidates(model)[0]], 2)
            vars(rodar_grade).update(CPU)
            cpu = measure_cpu(*job)[0]
            vars(rodar_grade).update(GPU)
            gpu = measure(*job)[0]
            print(f"{model} {protocol} rede {i}: AP {cpu['average_precision']:.4f} na CPU ({cpu['segundos']} s), "
                  f"{gpu['average_precision']:.4f} na GPU ({gpu['segundos']} s), "
                  f"{torch.cuda.max_memory_reserved() / 2**30:.2f} GB", flush=True)


if __name__ == "__main__":
    if "--conferir" in sys.argv:
        check(int(sys.argv[sys.argv.index("--conferir") + 1]))
        sys.exit()
    for option, value in (("--saida", "reports/ambiente_linux/grade"),
                          ("--mlflow", "reports/ambiente_linux/exportacoes")):
        if option not in sys.argv:
            sys.argv += [option, value]
    rodar_grade.main()
