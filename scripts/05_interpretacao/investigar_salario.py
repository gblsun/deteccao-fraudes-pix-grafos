"""Que atributos de grafo o salário confunde? (resultados, seção 2.9)

A seção 2.8 mostrou que os salários derrubam o grafo. Aqui cada rede é comparada **com ela mesma**:
os atributos de grafo são calculados com todos os Pix e de novo sem os de salário
(``salario`` e ``repasse_salario``). Como o resto da rede é idêntico, toda diferença vem do salário.

1. **O que muda em cada atributo?** Delta de Cliff entre as fraudes e os assalariados, e entre as
   fraudes e as outras legítimas, com e sem os Pix de salário.
2. **Qual atributo carrega o prejuízo?** AP trocando um atributo de cada vez pela versão sem salário
   (``so_este_limpo``) e trocando todos menos ele (``todos_menos_este``).
3. **Dá para corrigir sem saber o que é salário?** O banco não tem essa etiqueta, mas sabe quem é
   empresa. Variantes usáveis: calcular os atributos de grafo sem os Pix de PJ para PF
   (``sem_pj_para_pf``) ou sem nenhum Pix enviado por PJ (``sem_envios_de_pj``).

``sem_salario`` usa a etiqueta do gerador: é o alvo, não uma solução.

Saídas em reports/05_interpretacao/results/: salario_efeitos.csv (delta de Cliff), salario_trocas.csv
(AP por atributo trocado), salario_resumo.csv, salario_comparacoes.csv (cada variante × original,
pareado por semente) e salario_meta.json; figura salario_atributos.png.

Cada rede pronta fica em <saida>/logs/ até o fim: rodar de novo depois de uma queda retoma dali.

Uso:
    python scripts/05_interpretacao/investigar_salario.py --sementes 30 --processos 8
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

from pixfraud.account_type import without_company_payments  # noqa: E402
from pixfraud.anomaly import DETECTORS  # noqa: E402
from pixfraud.experiment import (  # noqa: E402
    load_experiment_config,
    load_scenarios,
    run_resumable,
    save_metadata,
    seeded_models,
)
from pixfraud.features import GRAPH_FEATURES, graph_features  # noqa: E402
from pixfraud.graph import build_graph  # noqa: E402
from pixfraud.simulation import generate_dataset, load_config, with_overrides  # noqa: E402
from pixfraud.stats import cliffs_delta, compare_runs, summarize_runs  # noqa: E402
from pixfraud.visualization import INK, INK_SECONDARY, SURFACE, model_label  # noqa: E402

MODELS = ["isolation_forest", "dbscan"]
SALARY = ["salario", "repasse_salario"]
NETWORKS = ["sem_salario", "sem_pj_para_pf", "sem_envios_de_pj"]


def main() -> None:
    """Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo)."""
    parser = argparse.ArgumentParser(description="Que atributos de grafo o salário confunde.")
    parser.add_argument("--config", default="configs/experimento.yaml")
    parser.add_argument("--arquivo-cenarios", default="configs/cenarios.yaml")
    parser.add_argument("--sementes", type=int, default=30, help="nº de repetições por cenário (sementes 1, 2, ...)")
    parser.add_argument("--processos", type=int, default=1, help="sementes rodando ao mesmo tempo (memória!)")
    parser.add_argument("--saida", default="reports/05_interpretacao")
    args = parser.parse_args()
    began = time.time()

    config, base = load_experiment_config(args.config), load_config(args.config)
    saved = load_scenarios(args.arquivo_cenarios)
    salary = {k: saved["calibrado"][k] for k in ("employees_per_merchant", "p_fast_forwarder")
              if k in saved["calibrado"]}
    scenarios = {"realista_com_salarios": saved["realista"] | salary, "calibrado": saved["calibrado"]}
    jobs = [(name, with_overrides(base, overrides), config, seed)
            for name, overrides in scenarios.items() for seed in range(1, args.sementes + 1)]
    effects, runs = [], []
    progress = Path(args.saida) / "logs" / "salario"  # fora do git; retoma daqui se a execução cair
    for job, (effect, run) in zip(jobs, run_resumable(_one_network, jobs, progress, args.processos), strict=True):
        effects += effect
        runs += run
        print(f"{job[0]}: semente {job[3]} concluída", flush=True)
    effects, runs = pd.DataFrame(effects), pd.DataFrame(runs)
    summary = summarize_runs(runs, "average_precision", by=["cenario"])
    variants = [v for v in runs["atributos"].unique() if v != "original"]
    against = compare_runs(runs, [(v, "original") for v in variants], ["average_precision"], by=["cenario"])

    results, figures = Path(args.saida) / "results", Path(args.saida) / "figures"
    results.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    effects.to_csv(results / "salario_efeitos.csv", index=False)
    runs.to_csv(results / "salario_trocas.csv", index=False)
    summary.to_csv(results / "salario_resumo.csv")
    against.to_csv(results / "salario_comparacoes.csv", index=False)
    save_metadata(results / "salario_meta.json", config, cenarios=scenarios,
                  sementes=list(range(1, args.sementes + 1)), duracao_s=round(time.time() - began))
    _plot(effects, summary, figures / "salario_atributos.png", args.sementes)

    print(effects.groupby(["cenario", "grupo", "atributo", "rede"], sort=False)["delta"].mean().unstack("rede")
          .round(2).to_string())
    print(summary["mean"].unstack("modelo").round(3).to_string())


def _one_network(name, simulation, config, seed):
    """Uma rede: delta de Cliff por atributo e AP de cada troca, com e sem os Pix de salário."""
    accounts, tx = generate_dataset(replace(simulation, seed=seed))
    ids = accounts["account_id"]
    labels = accounts.set_index("account_id")["is_fraud"].astype(bool)
    networks = {
        "original": tx,
        "sem_salario": tx[~tx["scenario"].isin(SALARY)],
        "sem_pj_para_pf": without_company_payments(tx, accounts, to_companies=False),
        "sem_envios_de_pj": without_company_payments(tx, accounts),
    }
    tables = {}
    for network, subset in networks.items():
        table = graph_features(build_graph(subset, ids), **config.get("atributos", {}))
        tables[network] = table.reindex(labels.index).fillna(0.0)
    paid = labels.index.isin(tx.loc[tx["scenario"] == "salario", "receiver"])
    groups = {"assalariado": paid & ~labels, "outra_legitima": ~paid & ~labels}
    effects = [{"cenario": name, "semente": seed, "grupo": group, "atributo": column, "rede": network,
                "delta": cliffs_delta(tables[network].loc[labels, column], tables[network].loc[mask, column])}
               for group, mask in groups.items() for column in GRAPH_FEATURES
               for network in ("original", "sem_salario")]

    full, clean = tables["original"], tables["sem_salario"]
    variants = dict(tables)
    for column in GRAPH_FEATURES:
        variants[f"so_este_limpo:{column}"] = full.assign(**{column: clean[column]})
        variants[f"todos_menos_este:{column}"] = clean.assign(**{column: full[column]})
    models = seeded_models(config["modelos"], seed)
    runs = [{"cenario": name, "semente": seed, "atributos": variant, "modelo": model,
             "average_precision": average_precision_score(labels, DETECTORS[model](table, **models.get(model, {}))
                                                          .scores)}
            for variant, table in variants.items() for model in MODELS]
    return effects, runs


def _plot(effects: pd.DataFrame, summary: pd.DataFrame, path: Path, n: int) -> None:
    """À esquerda, o delta de Cliff fraude × assalariado com e sem salário; à direita, a AP de cada rede."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4), layout="constrained", width_ratios=[1.2, 1])
    ax = axes[0]
    part = effects[(effects["cenario"] == "calibrado") & (effects["grupo"] == "assalariado")]
    delta = part.groupby(["atributo", "rede"])["delta"].mean().unstack().loc[GRAPH_FEATURES]
    y = range(len(delta))
    ax.hlines(y, delta["sem_salario"], delta["original"], color="#cfcdc7", lw=2)
    ax.plot(delta["original"], y, "o", color="#b8860b", ms=8, label="com os Pix de salário")
    ax.plot(delta["sem_salario"], y, "o", color="#7a5cc7", ms=8, label="sem os Pix de salário")
    ax.axvline(0, color=INK_SECONDARY, lw=0.8, ls=":")
    ax.set_yticks(y, delta.index, color=INK_SECONDARY)
    ax.set_xlim(-1.05, 1.05)
    ax.set_xlabel("delta de Cliff (0 = não separa)", color=INK_SECONDARY)
    ax.set_title("Fraude × assalariado, calibrado", color=INK, fontsize=10, loc="left")
    ax.invert_yaxis()
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncols=2, frameon=False, fontsize=8)
    ax = axes[1]
    names = {"original": "todos os Pix", "sem_pj_para_pf": "sem Pix de PJ para PF",
             "sem_envios_de_pj": "sem Pix enviados por PJ", "sem_salario": "sem salário (gabarito)"}
    for model, color, shift in ((MODELS[0], "#7a5cc7", -0.13), (MODELS[1], "#c4661f", 0.13)):
        rows = pd.DataFrame([summary.loc[("calibrado", v, model)] for v in names])
        at = [i + shift for i in range(len(names))]
        ax.hlines(at, rows["ic_inferior"], rows["ic_superior"], color=color, lw=2)
        ax.plot(rows["mean"], at, "o", color=color, ms=6, label=model_label(model))
    ax.set_yticks(range(len(names)), list(names.values()), color=INK_SECONDARY)
    ax.invert_yaxis()
    ax.set_xlim(left=0)
    ax.set_xlabel("AP dos atributos de grafo (média e IC 95%)", color=INK_SECONDARY)
    ax.set_title("Rede usada nos atributos, calibrado", color=INK, fontsize=10, loc="left")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncols=2, frameon=False, fontsize=8)
    for ax in axes:
        ax.grid(axis="x", color="#e5e4e0", lw=0.6)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(length=0)
    fig.suptitle(f"O que o salário faz com os atributos de grafo ({n} sementes)", color=INK, fontsize=11,
                 x=0.01, ha="left")
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)


if __name__ == "__main__":
    main()
