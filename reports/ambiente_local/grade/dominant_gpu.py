"""Calcula na GPU os testes do DOMINANT que faltam na grade, sem perder os que já ficaram prontos na CPU.

``rodar_grade.py`` retoma pelos arquivos de logs/teste, cujo nome depende do código da grade e do pacote: mudar
qualquer um dos dois refaria tudo. Por isso a versão para GPU fica aqui, à parte. Este script refaz a lista de testes
com o próprio ``rodar_grade.main``, calcula na GPU só os do DOMINANT sem arquivo e grava cada um com o nome que a grade
espera. Depois, ``rodar_grade.py`` (sem mudança) lê todos, calcula os controles que faltam e fecha as tabelas.

A conta é a mesma do pacote: os pesos são sorteados na CPU com a mesma semente e só então vão para a GPU. Os
resultados podem diferir nas últimas casas, e ``--conferir`` mede quanto, repetindo testes já feitos na CPU. As linhas
calculadas aqui levam ``dispositivo`` = ``cuda``; nas outras a coluna fica vazia (CPU).

Uso, da raiz do repositório, com o Python de .venv-gpu:
    python reports/ambiente_local/grade/dominant_gpu.py --listar       # só conta o que falta
    python reports/ambiente_local/grade/dominant_gpu.py --conferir 4   # compara com 4 testes da CPU; não grava
    python reports/ambiente_local/grade/dominant_gpu.py                # calcula os que faltam
"""

import argparse
import hashlib
import inspect
import pickle
import sys
import time
from pathlib import Path

import pandas as pd
import rodar_grade as grade
import torch
import torch.utils.checkpoint

from pixfraud.models import torch_utils
from pixfraud.models.base import prepare_matrix


class Collected(Exception):
    """Interrompe ``rodar_grade.main`` quando a lista de testes está pronta, antes de ele gravar o resultado."""


def main() -> None:
    """Lista, confere ou calcula os testes do DOMINANT."""
    parser = argparse.ArgumentParser(description="Testes do DOMINANT que faltam na grade, na GPU.")
    parser.add_argument("--listar", action="store_true")
    parser.add_argument("--conferir", type=int, default=0, metavar="N")
    args = parser.parse_args()
    jobs, files = test_jobs()
    done = [f.exists() for f in files]
    waiting = [(j, f) for j, f, d in zip(jobs, files, done) if not d and j[3] == "dominant"]
    print(f"{sum(done)}/{len(jobs)} testes prontos; faltam {len(waiting)} do DOMINANT e "
          f"{len(jobs) - sum(done) - len(waiting)} de outros modelos", flush=True)
    if args.listar:
        return
    grade.dominant_scores = dominant_scores_gpu
    if args.conferir:
        ready = [(j, f) for j, f, d in zip(jobs, files, done) if d and j[3] == "dominant" and j[1] == "calibrado"]
        for job, file in ready[:: max(1, len(ready) // args.conferir)][:args.conferir]:
            old, new = pickle.loads(file.read_bytes())[0], grade.measure(*job)[0]
            print(f"{job[4]}, {job[5]}, rede {job[2]}: AP {old['average_precision']:.6f} na CPU "
                  f"({old['segundos']:.0f} s), {new['average_precision']:.6f} na GPU ({new['segundos']:.0f} s); "
                  f"P@k {old['precision_at_k']:.4f} e {new['precision_at_k']:.4f}; "
                  f"memória {torch.cuda.max_memory_reserved() / 2**30:.2f} GB", flush=True)
        return
    began = time.time()
    for i, (job, file) in enumerate(waiting, 1):
        rows = [{**row, "dispositivo": "cuda"} for row in grade.measure(*job)]
        partial = file.with_suffix(".parcial")
        partial.write_bytes(pickle.dumps(rows))
        partial.replace(file)
        # começo igual ao das linhas de rodar_grade.py, que o painel lê
        print(f"teste {sum(done) + i}/{len(jobs)}: dominant, {job[1]}, {job[4]}, {job[5]}, rede {job[2]} na GPU "
              f"({time.time() - began:.0f} s)", flush=True)


def test_jobs() -> tuple[list[tuple], list[Path]]:
    """Os testes da grade, na ordem, e o arquivo de cada um. Não grava nada e exige redes e busca prontas."""
    found = {}

    def only_read(function, jobs, folder, processes=1):
        """No lugar de ``run_resumable``: lê os resultados prontos e, na etapa de teste, só guarda a lista."""
        # a mesma conta de pixfraud.experiment.run_resumable
        code = hashlib.sha256(Path(inspect.getfile(function)).read_bytes())
        used = [m.__file__ for name, m in sys.modules.items() if name.startswith("pixfraud.") and m.__file__]
        for path in sorted(used):
            code.update(Path(path).read_bytes())
        files = [Path(folder) / (hashlib.sha256(code.digest() + repr(job).encode()).hexdigest()[:24] + ".pkl")
                 for job in jobs]
        if Path(folder).name == "teste":
            found["jobs"], found["files"] = jobs, files
            raise Collected
        missing = sum(not f.exists() for f in files)
        if missing:
            raise SystemExit(f"{folder}: {missing} de {len(files)} arquivos não batem com o código atual")
        return (pickle.loads(f.read_bytes()) for f in files)

    to_csv, write_bytes, argv = pd.DataFrame.to_csv, Path.write_bytes, sys.argv
    grade.run_resumable, sys.argv = only_read, [argv[0], "--mlflow", ""]
    pd.DataFrame.to_csv = Path.write_bytes = lambda *_, **__: None  # a grade pode estar usando a pasta
    try:
        grade.main()
    except Collected:
        pass
    finally:
        pd.DataFrame.to_csv, Path.write_bytes, sys.argv = to_csv, write_bytes, argv
    return found["jobs"], found["files"]


def dominant_scores_gpu(graph, features, hidden=64, latent=32, epochs=300, alpha=0.5, learning_rate=5e-3, seed=42,
                        rows_at_once=2048) -> pd.Series:
    """``pixfraud`` ``dominant_scores`` na GPU, com o erro das ligações somado em blocos de linhas.

    A matriz contas × contas inteira, com os gradientes, não cabe na placa; em blocos, cada pedaço é refeito na
    volta (checkpoint). O resultado é o mesmo, com menos memória.
    """
    nn, n = torch.nn, len(features)
    torch.manual_seed(seed)
    matrix = torch.tensor(prepare_matrix(features), dtype=torch.float32)
    gcn, _ = torch_utils.adjacency(graph, features.index)
    # mesma ordem de criação do pacote, para os pesos iniciais saírem iguais
    encoder = nn.ModuleList([nn.Linear(matrix.shape[1], hidden), nn.Linear(hidden, latent)])
    attribute_decoder = nn.ModuleList([nn.Linear(latent, hidden), nn.Linear(hidden, matrix.shape[1])])
    structure_decoder = nn.Linear(latent, latent)
    net = nn.ModuleList([encoder, attribute_decoder, structure_decoder]).cuda()
    x, gcn = matrix.cuda(), gcn.cuda().coalesce()
    target = (gcn.to_dense() > 0).to(torch.bool)
    target.fill_diagonal_(False)
    optimizer = torch.optim.Adam(net.parameters(), lr=learning_rate)

    def block(s, start):
        """Erro das ligações das contas de um bloco de linhas."""
        rows = slice(start, start + rows_at_once)
        return ((target[rows].float() - torch.sigmoid(s[rows] @ s.T)) ** 2).sum(dim=1).sqrt()

    def forward():
        """Os dois erros de cada conta, como no pacote."""
        h = torch.relu(torch.sparse.mm(gcn, encoder[0](x)))
        z = torch.relu(torch.sparse.mm(gcn, encoder[1](h)))
        x_hat = torch.sparse.mm(gcn, attribute_decoder[1](torch.relu(torch.sparse.mm(gcn, attribute_decoder[0](z)))))
        s = torch.relu(torch.sparse.mm(gcn, structure_decoder(z)))
        structure = [torch.utils.checkpoint.checkpoint(block, s, start, use_reentrant=False)
                     for start in range(0, n, rows_at_once)]
        return ((x - x_hat) ** 2).sum(dim=1).sqrt(), torch.cat(structure)

    for _ in range(epochs):
        optimizer.zero_grad()
        attribute_error, structure_error = forward()
        (alpha * attribute_error.mean() + (1 - alpha) * structure_error.mean()).backward()
        optimizer.step()
    with torch.no_grad():
        attribute_error, structure_error = forward()
        score = (alpha * attribute_error / attribute_error.mean().clamp_min(1e-12)
                 + (1 - alpha) * structure_error / structure_error.mean().clamp_min(1e-12))
    return pd.Series(score.cpu().numpy().astype(float), index=features.index, name="score")


if __name__ == "__main__":
    main()
