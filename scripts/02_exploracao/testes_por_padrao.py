"""Testes de hipótese por padrão de fraude: cada formato deixa a marca prevista, e os modelos o acham?

Complementa ``inferencia_atributos.py``. Aquele script compara fraude com legítima
e os papéis entre si; este separa as contas da quadrilha pelo **padrão** de que
participaram (``patterns.pattern_members``): golpe (fan-in na laranja), repasse
(laranja -> cadeia -> coletora), ciclo, espalha-junta, bipartido e saída da
coletora. Hipóteses e leitura: docs/testes-por-padrao.md e
notebooks/03_testes_por_padrao.ipynb.

Cenário ``aleatorio`` com mais quadrilhas (``--quadrilhas``, 10 por padrão), para
que cada padrão tenha contas suficientes em cada semente.

1. **A marca existe?** Sementes de validação (1001, 1002...):
   * Mann-Whitney unilateral, padrão × contas legítimas e padrão × um controle
     difícil (o legítimo que imita o padrão: comércios para o fan-in e a saída,
     quem repassa o salário para o repasse), com delta de Cliff e Holm por
     padrão (``stats.pattern_tests``);
   * modelo nulo com graus preservados (``stats.null_model_tests``) para as
     marcas estruturais: ciclos curtos (ciclo), caminhos paralelos
     (espalha-junta e bipartido) e densidade entre as contas do padrão.
     Contas de grau baixo quase nunca fecham ciclos por acaso; a pergunta certa
     é "mais do que o acaso com estes graus?", e não "mais do que uma pessoa
     comum, que vive numa comunidade densa?".
2. **Os modelos acham?** Sementes de teste (1 a 10): todos os modelos do
   explorador (``exploration.all_model_scores``, atributos ``completo``); para
   cada padrão, o recall no top-k (k = nº de fraudes) e o teste hipergeométrico
   contra um top-k sorteado.

Saídas em reports/02_exploracao/results/:
    testes_padrao_mw.csv        (semente, padrão, referência, atributo): medianas, p, p de Holm, delta de Cliff
    testes_padrao_nulo.csv      (semente, padrão, estatística): observado, média e desvio nulos, z, p empírico
    testes_padrao_membros.csv   (semente, padrão, papel): nº de contas
    testes_padrao_modelos.csv   (semente, modelo, padrão): contas, achadas no top-k, recall, esperado e p
    testes_padrao_meta.json     como o resultado foi gerado

Uso:
    python scripts/02_exploracao/testes_por_padrao.py
    python scripts/02_exploracao/testes_por_padrao.py --sementes-validacao 2 --sementes-teste 3 --amostras-nulas 20
"""

import argparse
import time
from dataclasses import replace
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd
from scipy import stats as sps

from pixfraud.experiment import load_experiment_config, load_scenarios, prepare, save_metadata, seeded_models
from pixfraud.exploration import all_model_scores
from pixfraud.features import FEATURE_SETS
from pixfraud.patterns import cycles_through, parallel_paths, pattern_members
from pixfraud.simulation import generate_dataset, load_config, with_overrides
from pixfraud.stats import null_model_tests, pattern_tests

FIRST_VALIDATION_SEED = 1001
CYCLE_MAX_LEN = 5
LEGIT_SAMPLE = 500  # contas legítimas sorteadas para as marcas estruturais (caras de calcular)

# H1 de cada padrão: (atributo, sentido). Ver docs/testes-por-padrao.md.
HYPOTHESES = {
    "golpe": [("max_daily_in_degree", "maior"), ("n_received", "maior")],
    "repasse": [("pass_through", "maior"), ("dwell_time_min", "menor"), ("betweenness", "maior")],
    "ciclo": [("ciclos_curtos", "maior")],
    "espalha_junta": [("caminhos_paralelos", "maior")],
    "bipartido": [("caminhos_paralelos", "maior"), ("pass_through", "maior")],
    "saida": [("amount_received", "maior"), ("pass_through", "maior"), ("out_degree", "maior")],
}
# O controle difícil: contas legítimas que fazem o mesmo movimento por motivo honesto.
CONTROLS = {"golpe": "comercio", "saida": "comercio", "repasse": "repassa_salario"}


def main() -> None:
    """Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo)."""
    parser = argparse.ArgumentParser(description="Testes de hipótese por padrão de fraude.")
    parser.add_argument("--config", default="configs/experimento.yaml")
    parser.add_argument("--arquivo-cenarios", default="configs/cenarios.yaml")
    parser.add_argument("--cenario", default="aleatorio")
    parser.add_argument("--quadrilhas", type=int, default=10, help="nº (médio) de quadrilhas por rede")
    parser.add_argument("--sementes-validacao", type=int, default=5, help="1001, 1002, ...: a marca existe?")
    parser.add_argument("--sementes-teste", type=int, default=10, help="1, 2, ...: os modelos acham? (0 = pular)")
    parser.add_argument("--amostras-nulas", type=int, default=50)
    parser.add_argument("--saida", default="reports/02_exploracao")
    args = parser.parse_args()
    began = time.time()

    config = load_experiment_config(args.config)
    scenarios = load_scenarios(args.arquivo_cenarios)
    if args.cenario not in scenarios:
        parser.error(f"cenário desconhecido: {args.cenario}")
    overrides = {**scenarios[args.cenario], "n_rings": args.quadrilhas}
    simulation = with_overrides(load_config(args.config), overrides)
    validation = list(range(FIRST_VALIDATION_SEED, FIRST_VALIDATION_SEED + args.sementes_validacao))
    test = list(range(1, args.sementes_teste + 1))

    mw, null, sizes, detection = [], [], [], []
    for seed in validation:
        accounts, tx = generate_dataset(replace(simulation, seed=seed))
        prepared = prepare(accounts, tx, config)
        members = pattern_members(accounts, tx)
        sizes.append(members.groupby(["padrao", "role"]).size().rename("contas").reset_index().assign(semente=seed))
        mw += marks(prepared, accounts, tx, members, seed)
        null += structural_null(prepared.graph, members, args.amostras_nulas, seed)
        print(f"validação: semente {seed} ({time.time() - began:.0f} s)", flush=True)

    for seed in test:
        accounts, tx = generate_dataset(replace(simulation, seed=seed))
        prepared = prepare(accounts, tx, config)
        members = pattern_members(accounts, tx)
        seeded = {**config, "modelos": seeded_models(config["modelos"], seed)}
        scores = all_model_scores(prepared, FEATURE_SETS["completo"], seeded, seed)
        detection += found_by_models(scores, prepared.labels, members, seed)
        print(f"teste: semente {seed} ({time.time() - began:.0f} s)", flush=True)

    results = Path(args.saida) / "results"
    results.mkdir(parents=True, exist_ok=True)
    mw = pd.DataFrame(mw)
    mw.to_csv(results / "testes_padrao_mw.csv", index=False)
    pd.DataFrame(null).to_csv(results / "testes_padrao_nulo.csv", index=False)
    pd.concat(sizes, ignore_index=True).to_csv(results / "testes_padrao_membros.csv", index=False)
    if detection:
        pd.DataFrame(detection).to_csv(results / "testes_padrao_modelos.csv", index=False)
    save_metadata(results / "testes_padrao_meta.json", config, cenario=args.cenario, simulacao=overrides,
                  sementes_validacao=validation, sementes_teste=test, hipoteses=HYPOTHESES, controles=CONTROLS,
                  amostras_nulas=args.amostras_nulas, ciclo_max=CYCLE_MAX_LEN, amostra_legitimas=LEGIT_SAMPLE,
                  duracao_s=round(time.time() - began))

    summary = (mw.assign(sig=mw["p ajustado (Holm)"] < 0.05)
               .groupby(["padrao", "referencia", "atributo"])
               .agg(delta_medio=("delta de Cliff", "mean"), sementes_significativas=("sig", "sum"),
                    sementes=("sig", "size")).round(3))
    print("\nMann-Whitney unilateral (delta > 0 = no sentido previsto):")
    print(summary.to_string())


def marks(prepared, accounts: pd.DataFrame, tx: pd.DataFrame, members: pd.DataFrame, seed: int) -> list[dict]:
    """Os testes de Mann-Whitney de uma semente, contra as legítimas e contra o controle difícil."""
    info = accounts.set_index("account_id")
    legit = ~info["is_fraud"].astype(bool)
    rng = np.random.default_rng(seed)
    sample = pd.Index(rng.choice(info.index[legit], size=min(LEGIT_SAMPLE, int(legit.sum())), replace=False))
    forwarders = set(tx.loc[tx["scenario"] == "repasse_salario", "sender"])
    groups = {
        "legitimas": legit,
        "comercio": legit & (info["role"] == "comercio"),
        "repassa_salario": legit & info.index.isin(forwarders),
    }

    graph = prepared.graph
    structural_nodes = sample.union(pd.Index(members["account_id"].unique()))
    for name in groups:  # o controle difícil inteiro também, para comparar com ele
        if name != "legitimas":
            structural_nodes = structural_nodes.union(info.index[groups[name]])
    features = prepared.features.copy()
    features["ciclos_curtos"] = cycles_through(graph, structural_nodes, CYCLE_MAX_LEN)
    features["caminhos_paralelos"] = parallel_paths(graph, structural_nodes)

    rows = []
    for reference, mask in groups.items():
        hypotheses = HYPOTHESES if reference == "legitimas" else {
            p: h for p, h in HYPOTHESES.items() if CONTROLS.get(p) == reference}
        table = features
        if reference == "legitimas":  # as marcas estruturais só existem na amostra
            table = features.loc[features.index.isin(structural_nodes)]
        table = pattern_tests(table, members, mask.reindex(table.index).fillna(False), hypotheses)
        rows += table.assign(semente=seed, referencia=reference).to_dict("records")
    return rows


def structural_null(graph: nx.DiGraph, members: pd.DataFrame, n_samples: int, seed: int) -> list[dict]:
    """As marcas estruturais de cada padrão contra grafos aleatórios com os mesmos graus."""
    by_pattern = members.groupby("padrao")["account_id"].agg(list).to_dict()
    statistics = {}
    if by_pattern.get("ciclo"):
        nodes = by_pattern["ciclo"]
        statistics[("ciclo", "ciclos_curtos")] = lambda g, n=nodes: cycles_through(g, n, CYCLE_MAX_LEN).sum()
    for pattern in ("espalha_junta", "bipartido"):
        if by_pattern.get(pattern):
            nodes = by_pattern[pattern]
            statistics[(pattern, "caminhos_paralelos")] = lambda g, n=nodes: parallel_paths(g, n).sum()
    for pattern, nodes in by_pattern.items():
        if len(nodes) >= 2:
            statistics[(pattern, "densidade")] = lambda g, n=nodes: nx.density(g.subgraph(n))
    if not statistics:
        return []
    results = null_model_tests(graph, statistics, n_samples=n_samples, seed=seed)
    return [{"semente": seed, "padrao": p, "estatistica": s, "contas": len(by_pattern[p]), **r}
            for (p, s), r in results.items()]


def found_by_models(scores: dict, labels: pd.Series, members: pd.DataFrame, seed: int) -> list[dict]:
    """Para cada modelo e padrão: quantas contas do padrão estão no top-k, contra um sorteio de k contas."""
    rows = []
    for model, (group, score) in scores.items():
        y = labels.reindex(score.index).astype(bool)
        k = int(y.sum())
        top = set(score.nlargest(k).index)
        total = len(score)
        for pattern, ids in members.groupby("padrao")["account_id"]:
            ids = [a for a in ids if a in score.index]
            hits = sum(a in top for a in ids)
            rows.append({
                "semente": seed, "modelo": model, "grupo": group, "padrao": pattern, "contas": len(ids),
                "achadas": hits, "recall_top_k": hits / len(ids) if ids else np.nan, "k": k,
                "esperado_ao_acaso": k * len(ids) / total,
                "p_hipergeometrico": float(sps.hypergeom.sf(hits - 1, total, len(ids), k)),
            })
    return rows


if __name__ == "__main__":
    main()
