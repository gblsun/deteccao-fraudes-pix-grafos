"""Quanto do ganho de separar PF de PJ sobra quando a fraude também usa empresas? (resultados, seção 2.10)

A seção 2.8 achou um ganho grande ao comparar cada conta só com as do mesmo tipo, mas com dois
otimismos: no gerador nenhuma fraude era PJ, e a melhor variante foi escolhida nas sementes em que foi
medida (1 a 30). Este script tira os dois:

* parte das contas abertas para a fraude é uma PJ de fachada (``p_company_fraud_account``), com ou sem
  Pix de clientes (``front_company_sales``). Com a mesma semente, só o tipo da conta muda;
* as sementes são novas (a partir de ``--primeira-semente``, padrão 101).

Variantes da fila, todas medidas em **todas** as contas:

* ``original``: sem usar o tipo da conta;
* ``fila_por_tipo``: posição do escore entre as contas do mesmo tipo;
* ``atributos_por_tipo``: atributos padronizados dentro do tipo, antes do detector;
* ``so_pf``: detector só nas PF; as PJ vão todas empatadas para o fim da fila, então fraude PJ é perdida;
* ``rede_sem_envios_de_pj``: atributos de grafo calculados sem os Pix enviados por PJ
  (``pixfraud.account_type.without_company_payments``; os outros atributos não mudam);
* ``rede_e_fila``: a anterior, com a fila por tipo.

Saídas em reports/05_interpretacao/results/: fraude_pj_execucoes.csv, fraude_pj_resumo.csv,
fraude_pj_comparacoes.csv (cada variante × original, pareado por semente), fraude_pj_conjuntos.csv
(grafo e completo × tabular) e fraude_pj_meta.json; figura fraude_pj.png.

Cada rede pronta fica em <saida>/logs/ até o fim: rodar de novo depois de uma queda retoma dali.

Uso:
    python scripts/05_interpretacao/avaliar_fraude_pj.py --sementes 30 --processos 8
"""

import argparse
import time
from dataclasses import replace
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.metrics import average_precision_score  # noqa: E402

from pixfraud.account_type import (  # noqa: E402
    is_company,
    rank_within_type,
    standardize_within_type,
    without_company_payments,
)
from pixfraud.anomaly import DETECTORS  # noqa: E402
from pixfraud.experiment import (  # noqa: E402
    load_experiment_config,
    load_scenarios,
    prepare,
    run_resumable,
    save_metadata,
    seeded_models,
)
from pixfraud.features import FEATURE_SETS, build_features  # noqa: E402
from pixfraud.graph import build_graph  # noqa: E402
from pixfraud.simulation import generate_dataset, load_config, with_overrides  # noqa: E402
from pixfraud.stats import compare_runs, summarize_runs  # noqa: E402
from pixfraud.visualization import INK, INK_SECONDARY, SURFACE, model_label  # noqa: E402

MODELS = ["isolation_forest", "dbscan"]
SETS = ["tabular", "grafo", "temporal", "completo"]
GRAPH_COLUMNS = FEATURE_SETS["grafo_avancado"]
# fração das contas abertas para a fraude que são PJ, e Pix de clientes que cada uma recebe
COMPANIES = {"pj_0": (0.0, 0), "pj_25": (0.25, 0), "pj_50": (0.5, 0), "pj_100": (1.0, 0),
             "pj_50_com_clientes": (0.5, 20)}
COLORS = {"original": "#8a8a86", "fila_por_tipo": "#7a5cc7", "atributos_por_tipo": "#c4661f", "so_pf": "#2f8f6b",
          "rede_sem_envios_de_pj": "#4c78a8", "rede_e_fila": "#b0336b"}


def main() -> None:
    """Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo)."""
    parser = argparse.ArgumentParser(description="O ganho de separar PF de PJ quando a fraude usa empresas.")
    parser.add_argument("--config", default="configs/experimento.yaml")
    parser.add_argument("--arquivo-cenarios", default="configs/cenarios.yaml")
    parser.add_argument("--cenario", default="calibrado")
    parser.add_argument("--sementes", type=int, default=30, help="nº de repetições por fração de PJ")
    parser.add_argument("--primeira-semente", type=int, default=101, help="fora das usadas para escolher a variante")
    parser.add_argument("--processos", type=int, default=1, help="sementes rodando ao mesmo tempo (memória!)")
    parser.add_argument("--saida", default="reports/05_interpretacao")
    args = parser.parse_args()
    began = time.time()

    config, base = load_experiment_config(args.config), load_config(args.config)
    hard = load_scenarios(args.arquivo_cenarios)[args.cenario]
    scenarios = {name: hard | {"p_company_fraud_account": share, "front_company_sales": sales}
                 for name, (share, sales) in COMPANIES.items()}
    seeds = list(range(args.primeira_semente, args.primeira_semente + args.sementes))
    jobs = [(name, with_overrides(base, overrides), config, seed)
            for name, overrides in scenarios.items() for seed in seeds]
    runs = []
    progress = Path(args.saida) / "logs" / "fraude_pj"  # fora do git; retoma daqui se a execução cair
    for job, run in zip(jobs, run_resumable(_one_network, jobs, progress, args.processos), strict=True):
        runs += run
        print(f"{job[0]}: semente {job[3]} concluída", flush=True)
    runs = pd.DataFrame(runs)

    summary = summarize_runs(runs, "average_precision", by=["cenario", "variante"])
    variants = [v for v in COLORS if v != "original"]
    against_original = compare_runs(
        runs.assign(conjunto=runs["atributos"], atributos=runs["variante"]).drop(columns="variante"),
        [(v, "original") for v in variants], ["average_precision"], by=["cenario", "conjunto"])
    against_tabular = compare_runs(runs, [("grafo", "tabular"), ("completo", "tabular")], ["average_precision"],
                                   by=["cenario", "variante"])
    results, figures = Path(args.saida) / "results", Path(args.saida) / "figures"
    results.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    runs.to_csv(results / "fraude_pj_execucoes.csv", index=False)
    summary.to_csv(results / "fraude_pj_resumo.csv")
    against_original.to_csv(results / "fraude_pj_comparacoes.csv", index=False)
    against_tabular.to_csv(results / "fraude_pj_conjuntos.csv", index=False)
    save_metadata(results / "fraude_pj_meta.json", config, cenarios=scenarios, sementes=seeds,
                  duracao_s=round(time.time() - began))
    _plot(summary, figures / "fraude_pj.png", args.sementes)
    print(summary["mean"].unstack("variante")[list(COLORS)].round(3).to_string())


def _one_network(name, simulation, config, seed):
    """Uma rede: a AP de cada (atributos, modelo, variante), sempre sobre todas as contas."""
    accounts, tx = generate_dataset(replace(simulation, seed=seed))
    prepared = prepare(accounts, tx, config)
    features, labels = prepared.features, prepared.labels
    company = is_company(accounts, features.index)
    graph = build_graph(without_company_payments(tx, accounts), accounts["account_id"])
    cleaned = build_features(tx, accounts, graph, **config.get("atributos", {})).reindex(features.index)
    cleaned = features.assign(**{c: cleaned[c] for c in GRAPH_COLUMNS})
    models = seeded_models(config["modelos"], seed)
    runs = []
    for set_name in SETS:
        table, clean = features[FEATURE_SETS[set_name]], cleaned[FEATURE_SETS[set_name]]
        uses_graph = any(c in GRAPH_COLUMNS for c in table)
        for model in MODELS:
            def detect(x, model=model):
                """Escore do detector ``model`` na tabela ``x``."""
                return DETECTORS[model](x, **models.get(model, {})).scores

            original = detect(table)
            without = detect(clean) if uses_graph else original
            people = detect(table[~company])
            scores = {
                "original": original,
                "fila_por_tipo": rank_within_type(original, company),
                "atributos_por_tipo": detect(standardize_within_type(table, company)),
                "so_pf": people.reindex(features.index, fill_value=people.min() - 1),
                "rede_sem_envios_de_pj": without,
                "rede_e_fila": rank_within_type(without, company),
            }
            runs += [{"cenario": name, "semente": seed, "atributos": set_name, "modelo": model, "variante": variant,
                      "fraudes": int(labels.sum()), "fraudes_pj": int((labels & company).sum()),
                      "average_precision": average_precision_score(labels, score)}
                     for variant, score in scores.items()]
    return runs


def _plot(summary: pd.DataFrame, path: Path, n: int) -> None:
    """AP por fração de fraude PJ, uma linha por variante; colunas = atributos, linhas = detector."""
    shares = ["pj_0", "pj_25", "pj_50", "pj_100"]
    x = [100 * COMPANIES[s][0] for s in shares]
    fig, axes = plt.subplots(len(MODELS), len(SETS), figsize=(11, 5.6), sharex=True, sharey=True,
                             layout="constrained")
    for i, model in enumerate(MODELS):
        for j, set_name in enumerate(SETS):
            ax = axes[i, j]
            for variant, color in COLORS.items():
                rows = pd.DataFrame([summary.loc[(s, variant, set_name, model)] for s in shares])
                ax.fill_between(x, rows["ic_inferior"], rows["ic_superior"], color=color, alpha=0.12, lw=0)
                ax.plot(x, rows["mean"], "-o", color=color, ms=4, lw=1.8,
                        label=variant.replace("_", " ") if i == j == 0 else None)
            ax.set_title(f"{set_name}, {model_label(model)}", color=INK, fontsize=9, loc="left")
            ax.grid(axis="y", color="#e5e4e0", lw=0.6)
            ax.spines[["top", "right", "left"]].set_visible(False)
            ax.tick_params(length=0, colors=INK_SECONDARY)
    axes[0, 0].set_ylim(0, 1.05 * summary.loc[shares, "ic_superior"].max())  # eixo comum: vale para todos
    for ax in axes[-1]:
        ax.set_xlabel("fraudes que são empresas (%)", color=INK_SECONDARY, fontsize=8)
    fig.supylabel("average precision (média e IC 95%)", color=INK_SECONDARY, fontsize=9)
    fig.legend(loc="outside lower center", ncols=len(COLORS), frameon=False, fontsize=8)
    fig.suptitle(f"Separar PF de PJ quando a fraude também usa empresas ({n} sementes novas)", color=INK, fontsize=11,
                 x=0.01, ha="left")
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)


if __name__ == "__main__":
    main()
