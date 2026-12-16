"""Grade local, do zero: cada modelo, em cada forma de atributos, com a mesma busca de hiperparâmetros.

8 modelos × 4 conjuntos × 2 variantes (``original`` e ``percentil``: percentil de cada atributo entre as contas do
mesmo tipo, PF ou PJ) × 2 cenários. Nenhum resultado antigo é lido.

1. **Redes.** Cada rede é gerada uma vez e guardada em logs/redes/; todos os modelos leem os mesmos arquivos. São
   três grupos, sem conta nem ligação em comum: treino (sementes 2001 em diante), validação (1001 em diante) e teste
   (1 a 10).
2. **Busca.** Cada combinação (cenário, modelo, conjunto, variante) testa ``BUDGET`` configurações: a atual de
   configs/experimento.yaml e outras sorteadas, sem repetir, de ``SPACES`` (semente fixa; as mesmas em todas as
   combinações do modelo). Vence a de maior AP média nas redes de **validação**. São 6 porque o PCA só tem 6
   configurações possíveis: assim o orçamento é igual para todos.
3. **Teste.** Só a vencedora roda nas redes de teste, que a busca nunca vê.

Os **não supervisionados** nunca treinam com rótulos: ajustam-se à própria rede em que dão a nota, como numa fila de
risco real. Os rótulos das redes de validação só escolhem a configuração.

Os **supervisionados** (Random Forest e GraphSAGE) têm um resultado principal e três de controle (coluna
``protocolo``):

* ``redes_separadas`` (o principal): treina na rede 2000+i e testa na rede i. Normalização e percentil são
  ajustados só na rede de treino. A GraphSAGE decide quando parar numa terceira rede, de validação;
* ``mesma_rede_original``: o código do repositório, validação cruzada de 5 partes dentro da rede de teste, com
  normalização e percentil ajustados em todas as contas;
* ``mesma_rede_corrigida``: igual, mas com normalização e percentil ajustados só nas contas de treino de cada parte;
* ``rotulos_embaralhados``: ``redes_separadas`` com os rótulos do treino e da parada sorteados.
  Deve dar a AP do acaso; se der mais, há vazamento.

A AP é medida em todas as contas da rede. A vitrine (``avaliar_modelos.py``) tira algumas da avaliação, então os
números dela não são comparáveis com estes.

Cada execução também vai para o MLflow (registro.py), num experimento por cenário: dá para acompanhar enquanto roda.

Saídas nesta pasta: busca_execucoes.csv, busca_resumo.csv, execucoes.csv (teste), resumo.csv, comparacoes.csv
(percentil × original), vazamento.csv (quanto a AP cai de um protocolo para o outro), redes.csv, melhores.csv (a
melhor forma contra as outras), meta.json e codigo_nao_commitado.patch. Retoma de logs/ se cair no meio.

Uso, da raiz do repositório:
    python reports/ambiente_local/grade/rodar_grade.py --processos 4
"""

import argparse
import hashlib
import importlib.metadata
import itertools
import os
import pickle
import platform
import shutil
import subprocess
import time
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from registro import Registro
from scipy import stats
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.preprocessing import StandardScaler

from pixfraud.account_type import is_company
from pixfraud.anomaly import DETECTORS
from pixfraud.experiment import load_experiment_config, load_scenarios, prepare, run_resumable, save_metadata
from pixfraud.features import FEATURE_SETS
from pixfraud.gnn import dominant_scores, graphsage_scores
from pixfraud.models.supervised.neural.graphsage_directed import directed_sage
from pixfraud.models.supervised.trees.random_forest import make_random_forest, random_forest_scores
from pixfraud.simulation import generate_dataset, load_config, with_overrides
from pixfraud.stats import compare_runs, holm_correction, summarize_runs

SETS = ["tabular", "grafo", "temporal", "completo"]
VARIANTS = ["original", "percentil"]
BUDGET, SEARCH_SEED, VALIDATION_SEED, TRAIN_SEED = 6, 2026, 1001, 2000
# valores possíveis de cada hiperparâmetro que muda a ordem das contas; o primeiro é o atual do projeto
SPACES = {
    "isolation_forest": {"max_samples": ["auto", 0.1, 0.25, 0.5, 1.0], "max_features": [1.0, 0.25, 0.5],
                         "n_estimators": [300, 100]},
    "dbscan": {"min_samples": [10, 3, 5, 20, 40, 80, 160]},
    "local_outlier_factor": {"n_neighbors": [20, 5, 10, 50, 100, 200, 400]},
    "knn": {"n_neighbors": [10, 3, 5, 20, 40, 80, 160], "method": ["mean", "largest"]},
    "pca": {"components": ["all", "major", "minor"], "weighted": [True, False]},
    "dominant": {"alpha": [0.5, 0.2, 0.8], "learning_rate": [0.005, 0.001, 0.01], "hidden": [64, 32],
                 "latent": [32, 16]},
    "random_forest": {"max_depth": [None, 4, 8], "min_samples_leaf": [1, 3, 5], "max_features": ["sqrt", 0.5]},
    "graphsage": {"hidden": [64, 32, 128], "learning_rate": [0.01, 0.003, 0.03], "dropout": [0.3, 0.1, 0.5]},
}
SUPERVISED_MODELS = ["random_forest", "graphsage"]
ORDER = ["pca", "knn", "dbscan", "local_outlier_factor", "isolation_forest", "random_forest", "graphsage", "dominant"]
CELL = ["cenario", "modelo", "atributos", "variante"]
UNSUPERVISED, SEPARATE = "sem_rotulos", "redes_separadas"
PROTOCOLS = [SEPARATE, "mesma_rede_corrigida", "mesma_rede_original"]


def main() -> None:
    """Gera as redes, busca os hiperparâmetros na validação, mede no teste e grava tudo."""
    parser = argparse.ArgumentParser(description="Grade local de modelos e formas de atributos, com busca igual.")
    parser.add_argument("--cenarios", nargs="+", default=["realista", "calibrado"])
    parser.add_argument("--modelos", nargs="+", default=ORDER, choices=ORDER)
    parser.add_argument("--sementes", type=int, default=10)
    parser.add_argument("--validacao", type=int, default=3, help="nº de redes de validação por cenário")
    parser.add_argument("--processos", type=int, default=4)
    parser.add_argument("--threads", type=int, default=2, help="threads do PyTorch em cada processo")
    parser.add_argument("--saida", default="reports/ambiente_local/grade")
    parser.add_argument("--mlflow", default="reports/ambiente_local/mlflow", help="pasta do MLflow (vazio = não usa)")
    args = parser.parse_args()
    began, folder = time.time(), Path(args.saida)
    logs, models = folder / "logs", [m for m in ORDER if m in args.modelos]
    config, base = load_experiment_config("configs/experimento.yaml"), load_config("configs/experimento.yaml")
    scenarios = load_scenarios("configs/cenarios.yaml")
    folder.mkdir(parents=True, exist_ok=True)
    patch = subprocess.run(["git", "diff", "HEAD", "--", "src", "configs"], capture_output=True, check=True).stdout
    (folder / "codigo_nao_commitado.patch").write_bytes(patch)

    test = list(range(1, args.sementes + 1))
    validation = list(range(VALIDATION_SEED, VALIDATION_SEED + args.validacao))
    training = [TRAIN_SEED + i for i in range(1, max(args.sementes, args.validacao) + 1)]
    networks = {}
    for name in args.cenarios:
        for seed in [*validation, *training, *test]:
            simulation = replace(with_overrides(base, scenarios[name]), seed=seed)
            networks[name, seed] = (logs / "redes" / f"{name}_{seed}.pkl", simulation)
    builds = [(str(p), s, config) for p, s in networks.values()]
    for _ in zip(builds, run_resumable(build_network, builds, logs / "prontas", args.processos)):
        pass
    check_networks({k: p for k, (p, _) in networks.items()}).to_csv(folder / "redes.csv", index=False)
    print(f"{len(networks)} redes prontas: {time.time() - began:.0f} s", flush=True)

    tried = {m: candidates(m) for m in models}
    version = hashlib.sha256(Path(__file__).read_bytes() + patch).hexdigest()[:12]
    log = Registro(args.mlflow, version, args.threads) if args.mlflow else None

    def job(model, name, set_name, variant, seed, protocol, options):
        """Um treino e teste: a rede avaliada e, com redes separadas, a de treino e a que decide quando parar."""
        paths = [networks[name, seed][0]]
        if protocol in (SEPARATE, "rotulos_embaralhados"):
            i = seed - VALIDATION_SEED if seed in validation else seed - 1
            stop = validation[(i + 1) % len(validation)]
            paths += [networks[name, TRAIN_SEED + 1 + i][0], networks[name, stop][0]]
        return [str(p) for p in paths], name, seed, model, set_name, variant, protocol, options, args.threads

    def main_protocol(model):
        """O protocolo do resultado principal de cada modelo, que é também o da busca."""
        return SEPARATE if model in SUPERVISED_MODELS else UNSUPERVISED

    search = [job(m, n, s, v, seed, main_protocol(m), tried[m])
              for m in models for n in args.cenarios for s in SETS for v in VARIANTS for seed in validation]
    found = pd.DataFrame(_run(search, logs / "busca", args.processos, "busca", began, log))
    found.to_csv(folder / "busca_execucoes.csv", index=False)
    ranking = (found.groupby([*CELL, "candidato", "parametros"], sort=False)["average_precision"]
               .agg(ap_media="mean", ap_desvio="std", redes="size").reset_index())
    best = ranking.loc[ranking.groupby(CELL, sort=False)["ap_media"].idxmax()]  # empate: o primeiro, o atual
    ranking["escolhido"] = ranking.index.isin(best.index)
    ranking.to_csv(folder / "busca_resumo.csv", index=False)
    chosen = best.set_index(CELL)["candidato"]

    final = [job(m, n, s, v, seed, protocol, [tried[m][chosen[n, m, s, v]]])
             for m in models for n in args.cenarios for s in SETS for v in VARIANTS
             for protocol in (PROTOCOLS if m in SUPERVISED_MODELS else [UNSUPERVISED]) for seed in test]
    final += [job(m, n, "completo", "original", seed, "rotulos_embaralhados",
                  [tried[m][chosen[n, m, "completo", "original"]]])
              for m in models if m in SUPERVISED_MODELS for n in args.cenarios for seed in test]
    runs = pd.DataFrame(_run(final, logs / "teste", args.processos, "teste", began, log)).drop(columns="candidato")
    runs.to_csv(folder / "execucoes.csv", index=False)
    summary = summarize_runs(runs, "average_precision", by=["cenario", "variante", "protocolo"]).reset_index()
    summary["vezes_o_acaso"] = summary["mean"] / summary["cenario"].map(runs.groupby("cenario")["taxa_fraude"].mean())
    summary.sort_values(["cenario", "mean"], ascending=[True, False]).to_csv(folder / "resumo.csv", index=False)
    everything, runs = runs, runs[runs["protocolo"].isin([UNSUPERVISED, SEPARATE])]
    if len(test) > 1:
        protocol_drop(everything).to_csv(folder / "vazamento.csv", index=False)
        by_variant = runs.assign(conjunto=runs["atributos"], atributos=runs["variante"])
        compare_runs(by_variant, [("percentil", "original")], ["average_precision"],
                     by=["cenario", "conjunto"]).to_csv(folder / "comparacoes.csv", index=False)
        pd.concat([against_best(runs, n, g, label) for n in args.cenarios for label, g in
                   (("sem rótulos", [m for m in models if m not in SUPERVISED_MODELS]),
                    ("com rótulos", [m for m in models if m in SUPERVISED_MODELS])) if g]
                  ).to_csv(folder / "melhores.csv", index=False)
    save_metadata(
        folder / "meta.json", config, ambiente="PC local", sistema=platform.platform(),
        processador=platform.processor(), nucleos_logicos=os.cpu_count(),
        pacotes_gnn={n: importlib.metadata.version(n) for n in ("torch", "torch-geometric")},
        cenarios={n: scenarios[n] for n in args.cenarios}, sementes_teste=test, sementes_validacao=validation,
        sementes_treino=training, pares_treino_teste=[[TRAIN_SEED + i, i] for i in test],
        conjuntos={s: FEATURE_SETS[s] for s in SETS}, variantes=VARIANTS, processos=args.processos,
        threads=args.threads,
        busca={"procedimento": "configuração atual + sorteio sem repetição; maior AP média na validação",
               "configuracoes_por_combinacao": BUDGET, "redes_de_validacao": len(validation),
               "semente_do_sorteio": SEARCH_SEED, "espacos": {m: SPACES[m] for m in models}, "testadas": tried},
        escolhidos=[{**dict(zip(CELL, cell)), "parametros": tried[cell[1]][i]} for cell, i in chosen.items()],
        codigo_diferente_do_commit=bool(patch), sha256_do_patch=hashlib.sha256(patch).hexdigest(),
        sha256_do_script=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        duracao_s=round(time.time() - began))
    for done in ("prontas", "busca", "teste"):
        shutil.rmtree(logs / done)
    print(summary.pivot_table(index=["protocolo", "modelo", "atributos"], columns=["cenario", "variante"],
                              values="mean").round(3).to_string())


def _run(jobs: list[tuple], folder: Path, processes: int, stage: str, began: float, log=None) -> list[dict]:
    """Roda os jobs em paralelo, um arquivo por job, e junta as linhas.

    ``zip`` para quando os jobs acabam, sem esgotar ``run_resumable``; assim a pasta com os resultados não é
    apagada, e uma queda na etapa seguinte não obriga a refazer esta. ``main`` apaga tudo no fim.
    """
    rows = []
    for i, (job, done) in enumerate(zip(jobs, run_resumable(measure, jobs, folder, processes)), 1):
        rows += done
        if log:
            log.grava(done, stage, i, len(jobs))
        if i == len(jobs) or jobs[i][3:7] != job[3:7]:
            print(f"{stage} {i}/{len(jobs)}: {job[3]}, {job[1]}, {job[4]}, {job[5]}, {job[6]} "
                  f"({time.time() - began:.0f} s)", flush=True)
    return rows


def candidates(model: str) -> list[dict]:
    """A configuração atual do projeto e ``BUDGET - 1`` outras, sorteadas do espaço do modelo."""
    space = SPACES[model]
    every = [dict(zip(space, values)) for values in itertools.product(*space.values())]
    rng = np.random.default_rng([SEARCH_SEED, ORDER.index(model)])
    picked = rng.choice(np.arange(1, len(every)), size=min(BUDGET, len(every)) - 1, replace=False)
    return [every[0], *(every[i] for i in sorted(picked))]


def build_network(path: str, simulation, config: dict) -> bool:
    """Gera a rede, calcula os atributos e guarda o que os modelos usam."""
    accounts, tx = generate_dataset(simulation)
    prepared = prepare(accounts, tx, config)
    ends = pd.util.hash_pandas_object(tx[["timestamp", "sender", "receiver", "amount"]], index=False).to_numpy()
    content = (prepared.graph, prepared.features, prepared.labels, is_company(accounts, prepared.features.index), ends)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_bytes(pickle.dumps(content))
    return True


def check_networks(paths: dict) -> pd.DataFrame:
    """Tamanho de cada rede e quantos Pix dela (instante, pontas e valor) também estão em outra rede do cenário."""
    loaded = {key: pickle.loads(path.read_bytes())[1:] for key, path in paths.items()}
    rows = []
    for (name, seed), (features, labels, company, sent) in loaded.items():
        others = np.concatenate([c[3] for (n, s), c in loaded.items() if n == name and s != seed])
        rows.append({"cenario": name, "semente": seed, "contas": len(features), "fraudes": int(labels.sum()),
                     "empresas": int(company.sum()), "pix": len(sent),
                     "pix_repetidos_em_outra_rede": int(np.isin(sent, others).sum())})
    table = pd.DataFrame(rows)
    if table["pix_repetidos_em_outra_rede"].any():
        raise RuntimeError("há Pix repetidos entre redes: treino e teste não estão separados")
    return table


def measure(paths: list[str], name: str, seed: int, model: str, set_name: str, variant: str, protocol: str,
            tried: list[dict], threads: int) -> list[dict]:
    """A AP de cada configuração de ``tried`` na rede ``paths[0]``."""
    torch.set_num_threads(threads)
    graph, features, labels, company, _ = pickle.loads(Path(paths[0]).read_bytes())
    columns, k, rows = FEATURE_SETS[set_name], int(labels.sum()), []
    table, percentile = features[columns], variant == "percentil"
    ranked = table.groupby(company).rank(pct=True) if percentile else table
    others = [pickle.loads(Path(p).read_bytes())[:4] for p in paths[1:]]
    others = [(g, f[columns], y, c) for g, f, y, c in others]
    if protocol == "rotulos_embaralhados":
        rng = np.random.default_rng([seed, 5])  # também na rede de parada: escolher a época com rótulos reais ajuda
        others = [(g, f, pd.Series(rng.permutation(y.to_numpy()), index=y.index), c) for g, f, y, c in others]
    for i, params in enumerate(tried):
        began = time.time()
        if others:
            scores = separate_networks(model, (graph, table, labels, company), *others, percentile, seed, params)
        elif protocol == "mesma_rede_corrigida":
            scores = same_network(model, graph, table, labels, company, percentile, seed, params)
        elif model == "dominant":
            scores = dominant_scores(graph, ranked, seed=seed, **params)
        elif model == "graphsage":
            scores = graphsage_scores(graph, ranked, labels, seed=seed, **params)
        elif model == "random_forest":
            scores = random_forest_scores(ranked, labels, seed=seed, **params)
        else:
            extra = {"seed": seed} if model == "isolation_forest" else {}
            scores = DETECTORS[model](ranked, **params, **extra).scores
        scores = scores.reindex(labels.index)
        rows.append({"cenario": name, "semente": seed, "modelo": model, "atributos": set_name, "variante": variant,
                     "protocolo": protocol, "candidato": i, "parametros": repr(params),
                     "average_precision": float(average_precision_score(labels, scores)),
                     "precision_at_k": float(labels[scores.nlargest(k).index].mean()),
                     "roc_auc": float(roc_auc_score(labels, scores)), "terminou_em": time.time(),
                     "taxa_fraude": float(labels.mean()), "segundos": round(time.time() - began, 1)})
    return rows


def fit_preparation(table: pd.DataFrame, company: pd.Series, percentile: bool, scale: bool):
    """Ajusta percentil por tipo de conta e normalização só em ``table``; devolve a função que os aplica."""
    ordered = {kind: np.sort(table[(company == kind).to_numpy()].to_numpy(float), axis=0) for kind in (False, True)}

    def rank(new, new_company):
        """Posição (0 a 1) de cada valor entre as contas de treino do mesmo tipo."""
        values, result = new.to_numpy(float), np.full(new.shape, 0.5)
        for kind, reference in ordered.items():
            rows = (new_company == kind).to_numpy()
            if len(reference) and rows.any():
                for c in range(values.shape[1]):
                    column = values[rows, c]
                    below = np.searchsorted(reference[:, c], column, "left")
                    result[rows, c] = (below + np.searchsorted(reference[:, c], column, "right")) / 2 / len(reference)
        return result

    def raw(new, new_company):
        """Atributos crus ou em percentil."""
        return rank(new, new_company) if percentile else new.to_numpy(float)

    if not scale:
        return raw
    scaler = StandardScaler().fit(np.log1p(raw(table, company)))
    return lambda new, new_company: scaler.transform(np.log1p(raw(new, new_company)))


def separate_networks(model, test, train, stop, percentile, seed, params) -> pd.Series:
    """Treina na rede ``train`` e dá nota às contas da rede ``test``; ``stop`` decide quando a GraphSAGE para."""
    graph, table, labels, company = train
    ready = fit_preparation(table, company, percentile, scale=model == "graphsage")
    y = labels.to_numpy(bool)
    if model == "random_forest":
        forest = make_random_forest(seed=seed, **params).fit(ready(table, company), y)
        return pd.Series(forest.predict_proba(ready(test[1], test[3]))[:, 1], index=test[1].index)

    def tensors(network):
        """Atributos preparados com o ajuste do treino e ligações nos dois sentidos."""
        g, t, _, c = network
        return torch.tensor(ready(t, c), dtype=torch.float32), *edge_tensors(g, t.index)

    stop_labels = stop[2].to_numpy(bool)
    net = fit_sage(tensors(train), y, np.arange(len(y)), tensors(stop), stop_labels, np.arange(len(stop_labels)),
                   seed, **params)
    return pd.Series(predict(net, tensors(test)), index=test[1].index)


def same_network(model, graph, table, labels, company, percentile, seed, params, folds: int = 5) -> pd.Series:
    """Validação cruzada dentro da rede, com percentil e normalização ajustados só nas contas de treino."""
    y, scores = labels.to_numpy(bool), np.zeros(len(labels))
    edges = edge_tensors(graph, table.index) if model == "graphsage" else None
    for fold, (train, test) in enumerate(StratifiedKFold(folds, shuffle=True, random_state=seed).split(table, y)):
        ready = fit_preparation(table.iloc[train], company.iloc[train], percentile, scale=model == "graphsage")
        x = ready(table, company)
        if model == "random_forest":
            scores[test] = make_random_forest(seed=seed, **params).fit(x[train], y[train]).predict_proba(x[test])[:, 1]
            continue
        network = (torch.tensor(x, dtype=torch.float32), *edges)
        fit, check = train_test_split(train, test_size=0.2, stratify=y[train], random_state=seed + fold)
        net = fit_sage(network, y, fit, network, y, check, seed * 100 + fold, **params)
        scores[test] = predict(net, network)[test]
    return pd.Series(scores, index=table.index)


def edge_tensors(graph, nodes) -> tuple:
    """As ligações da rede nos dois sentidos, na ordem de ``nodes``."""
    position = {v: i for i, v in enumerate(nodes)}
    edges = torch.tensor([(position[u], position[v]) for u, v in graph.edges() if u != v], dtype=torch.long).t()
    return edges, edges.flip(0)


def fit_sage(network, y, fit, check_network, check_y, check, seed, hidden=64, learning_rate=0.01, dropout=0.3,
             epochs=200, patience=20):
    """A GraphSAGE do repositório (mesma rede, perda e parada), com a parada medida em qualquer rede."""
    torch.manual_seed(seed)
    net = directed_sage(network[0].shape[1], hidden, dropout)
    optimizer = torch.optim.Adam(net.parameters(), lr=learning_rate, weight_decay=5e-4)
    positives = max(float(y[fit].sum()), 1.0)
    loss_fn = torch.nn.BCEWithLogitsLoss(pos_weight=torch.tensor((len(fit) - positives) / positives))
    target, rows = torch.tensor(y[fit], dtype=torch.float32), torch.tensor(fit)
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
    """Escore de cada conta da rede (antes da sigmoide, que não muda a ordem)."""
    net.eval()
    with torch.no_grad():
        return net(*network).numpy()


def protocol_drop(runs: pd.DataFrame) -> pd.DataFrame:
    """AP média de cada supervisionado em cada protocolo e a queda do código original até as redes separadas."""
    part = runs[runs["modelo"].isin(SUPERVISED_MODELS) & runs["protocolo"].isin(PROTOCOLS)]
    if part.empty:
        return part
    table = part.pivot_table(index=CELL, columns="protocolo", values="average_precision", aggfunc=["mean", "std"])
    table.columns = [f"{'ap' if kind == 'mean' else 'desvio'}_{protocol}" for kind, protocol in table.columns]
    table["queda_so_da_normalizacao"] = table["ap_mesma_rede_original"] - table["ap_mesma_rede_corrigida"]
    table["queda_total"] = table["ap_mesma_rede_original"] - table[f"ap_{SEPARATE}"]
    return table.reset_index()


def against_best(runs: pd.DataFrame, name: str, models: list[str], label: str) -> pd.DataFrame:
    """A combinação de maior AP média do cenário contra cada uma das outras (Wilcoxon pareado, Holm)."""
    part = runs[(runs["cenario"] == name) & runs["modelo"].isin(models)]
    wide = part.pivot(index="semente", columns=["modelo", "atributos", "variante"], values="average_precision")
    order = wide.mean().sort_values(ascending=False).index
    top, rows = wide[order[0]], []
    for other in order[1:]:
        gap = top - wide[other]
        p = float(stats.wilcoxon(gap).pvalue) if gap.abs().max() > 0 else 1.0
        rows.append({"cenario": name, "grupo": label, "melhor": " / ".join(order[0]), "ap_melhor": top.mean(),
                     "outra": " / ".join(other), "ap_outra": wide[other].mean(), "diferenca": gap.mean(),
                     "melhor_vence_em": int((gap > 0).sum()), "sementes": len(gap), "p_wilcoxon": p})
    table = pd.DataFrame(rows)
    return table.assign(p_holm=holm_correction(table["p_wilcoxon"])) if len(table) else table


if __name__ == "__main__":
    main()
