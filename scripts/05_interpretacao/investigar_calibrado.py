"""Por que os atributos de grafo perdem no cenário ``calibrado``? (resultados, seção 2.7)

No ``realista``, o grafo vence os atributos tabulares; no ``calibrado``, o cenário mais
próximo do Pix real, perde e mal passa do acaso. O script responde três perguntas:

1. **Quem está na frente das fraudes na fila?** Conta as legítimas com escore maior que o da
   fraude mediana e diz de que grupo são: comércio, organizador de vaquinha, quem repassa o
   salário, vítima, assalariado ou pessoa comum. O grupo vem do gerador; o detector não o vê.
2. **Comparar cada conta só com as do mesmo tipo resolve?** Usa o tipo da conta (PF ou PJ), que
   um banco conhece, e não o papel na fraude. Variantes da fila:

   * ``original``: como nos outros estudos;
   * ``fila_por_tipo``: o mesmo escore, trocado pelo percentil entre as contas do mesmo tipo;
   * ``atributos_por_tipo``: cada atributo padronizado dentro do tipo, antes do detector;
   * ``so_pf``: detector treinado e avaliado só nas PF. **Otimista**: no gerador nenhuma fraude
     é PJ, então tirar as PJ não custa nada; na vida real custaria;
   * ``sem_comercios`` e ``sem_comercios_e_parecidas``: diagnósticos, não usáveis na prática. O
     escore original, sem contar na avaliação os comércios (e quem organiza vaquinha ou repassa
     o salário). Mostram quanto da perda vem desses grupos.

3. **Que mudança derruba o grafo?** Liga no ``realista``, uma de cada vez, e desliga do
   ``calibrado``, uma de cada vez, as mudanças que separam os dois (``GROUPS``).

A average precision (AP) cai sozinha quando a fraude fica mais rara. Por isso há também a
``ap_mesma_taxa``: a AP que a mesma fila teria se as fraudes fossem ``--taxa`` das contas
(cada legítima ganha um peso).

Saídas em reports/05_interpretacao/results/:
    calibrado_execucoes.csv     (cenário, semente, atributos, modelo, variante): AP nas duas taxas
    calibrado_resumo.csv        média e IC 95% de cada métrica
    calibrado_comparacoes.csv   pareado por semente: grafo × tabular em cada variante
    calibrado_variantes.csv     pareado por semente: cada variante × original
    calibrado_fila.csv          quem está à frente da fraude mediana, por grupo
    calibrado_meta.json         como o resultado foi gerado
e as figuras calibrado_fila.png e calibrado_mudancas.png em reports/05_interpretacao/figures/.

Uso:
    python scripts/05_interpretacao/investigar_calibrado.py --sementes 30 --processos 8
"""

import argparse
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.metrics import average_precision_score  # noqa: E402

from pixfraud.anomaly import DETECTORS  # noqa: E402
from pixfraud.experiment import (  # noqa: E402
    load_experiment_config,
    load_scenarios,
    prepare,
    save_metadata,
    seeded_models,
)
from pixfraud.features import FEATURE_SETS  # noqa: E402
from pixfraud.simulation import generate_dataset, load_config, with_overrides  # noqa: E402
from pixfraud.stats import compare_runs, summarize_runs  # noqa: E402
from pixfraud.visualization import INK, INK_SECONDARY, SURFACE, model_label  # noqa: E402

SETS = ["tabular", "grafo", "temporal", "completo"]
MODELS = ["isolation_forest", "dbscan"]
LEGIT_GROUPS = ["comercio", "organizador", "repassador", "vitima", "assalariado", "pessoa"]
GROUP_LABELS = {"comercio": "comércio", "organizador": "organizador de vaquinha", "repassador": "repassa o salário",
                "vitima": "vítima", "assalariado": "assalariado", "pessoa": "pessoa comum"}
GROUP_COLORS = {"comercio": "#4c78a8", "organizador": "#f58518", "repassador": "#b279a2", "vitima": "#54a24b",
                "assalariado": "#b8860b", "pessoa": "#b0b0b0"}
# O que muda do `realista` para o `calibrado`, em grupos de parâmetros da simulação.
GROUPS = {
    "escala": ["n_people", "n_merchants"],
    "legitimas": ["employees_per_merchant", "p_fast_forwarder", "supplier_tx_per_week", "p_organizer", "calendar"],
    # as quatro partes do grupo acima (quem repassa o salário precisa receber um, por isso vai junto)
    "salarios": ["employees_per_merchant", "p_fast_forwarder"],
    "fornecedores": ["supplier_tx_per_week"],
    "vaquinhas": ["p_organizer"],
    "calendario": ["calendar"],
    "quadrilhas": ["p_recruited_mule", "collector_cashout", "laundering_typologies"],
    "valores": ["p_merchant", "amount_mu", "merchant_amount_mu", "fraud_amount_shift"],
}
CHANGE_LABELS = {"escala": "rede 5x maior", "legitimas": "rotinas legítimas (as 4 abaixo)",
                 "salarios": "   salários", "fornecedores": "   fornecedores", "vaquinhas": "   vaquinhas",
                 "calendario": "   calendário semanal",
                 "quadrilhas": "quadrilhas que se escondem", "valores": "valores e comércio do BCB"}
METRICS = ["average_precision", "ap_mesma_taxa"]


def main() -> None:
    """Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo)."""
    parser = argparse.ArgumentParser(description="Investiga por que o grafo perde no cenário calibrado.")
    parser.add_argument("--config", default="configs/experimento.yaml")
    parser.add_argument("--arquivo-cenarios", default="configs/cenarios.yaml")
    parser.add_argument("--sementes", type=int, default=30, help="nº de repetições por cenário (sementes 1, 2, ...)")
    parser.add_argument("--taxa", type=float, default=0.006, help="taxa de fraude comum da ap_mesma_taxa")
    parser.add_argument("--processos", type=int, default=1, help="sementes rodando ao mesmo tempo (memória!)")
    parser.add_argument("--saida", default="reports/05_interpretacao")
    args = parser.parse_args()
    began = time.time()

    config, base = load_experiment_config(args.config), load_config(args.config)
    scenarios = _scenarios(load_scenarios(args.arquivo_cenarios))
    jobs = [(name, with_overrides(base, overrides), config, seed, args.taxa)
            for name, overrides in scenarios.items() for seed in range(1, args.sementes + 1)]
    runs, queues = [], []
    with ProcessPoolExecutor(max_workers=args.processos) as pool:
        for job, (run, queue) in zip(jobs, pool.map(_one_network, *zip(*jobs)), strict=True):
            runs += run
            queues += queue
            print(f"{job[0]}: semente {job[3]}/{args.sementes} concluída", flush=True)
    runs, queues = pd.DataFrame(runs), pd.DataFrame(queues)

    by = ["cenario", "variante"]
    summary = pd.concat({m: summarize_runs(runs, m, by=by) for m in METRICS}, names=["metrica"])
    against_tabular = compare_runs(runs, [("grafo", "tabular"), ("completo", "tabular")], METRICS, by=by)
    variants = [v for v in runs["variante"].unique() if v != "original"]
    against_original = compare_runs(runs.drop(columns="atributos").rename(columns={"variante": "atributos"})
                                    .assign(conjunto=runs["atributos"]),
                                    [(v, "original") for v in variants], METRICS, by=["cenario", "conjunto"])

    results, figures = Path(args.saida) / "results", Path(args.saida) / "figures"
    results.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    runs.to_csv(results / "calibrado_execucoes.csv", index=False)
    summary.to_csv(results / "calibrado_resumo.csv")
    against_tabular.to_csv(results / "calibrado_comparacoes.csv", index=False)
    against_original.to_csv(results / "calibrado_variantes.csv", index=False)
    queues.to_csv(results / "calibrado_fila.csv", index=False)
    save_metadata(results / "calibrado_meta.json", config, cenarios=scenarios,
                  sementes=list(range(1, args.sementes + 1)), taxa=args.taxa, duracao_s=round(time.time() - began))
    _plot_queue(queues, figures / "calibrado_fila.png", args.sementes)
    _plot_changes(summary, figures / "calibrado_mudancas.png", args.sementes, args.taxa)

    mean = runs.groupby(["cenario", "atributos", "modelo", "variante"], sort=False)[METRICS].mean()
    for metric in METRICS:
        print(f"\n{metric} média por variante da fila:")
        print(mean.loc[["realista", "calibrado"], metric].unstack("variante")[["original", *variants]].round(3)
              .to_string())
    print("\nap_mesma_taxa original por cenário:")
    print(mean.xs("original", level="variante")["ap_mesma_taxa"].unstack(["atributos", "modelo"]).loc[list(scenarios)]
          .round(3).to_string())
    print("\nquem está à frente da fraude mediana, atributos de grafo (fração de cada grupo):")
    print(_shares(queues[queues["atributos"] == "grafo"]).round(2).to_string())


def _scenarios(saved: dict[str, dict]) -> dict[str, dict]:
    """``realista`` e ``calibrado``, mais cada grupo de ``GROUPS`` ligado no primeiro e desligado do segundo."""
    easy, hard = saved["realista"], saved["calibrado"]
    scenarios = {"realista": easy, "calibrado": hard}
    for group, keys in GROUPS.items():
        scenarios[f"realista_com_{group}"] = easy | {k: hard[k] for k in keys if k in hard}
    for group, keys in GROUPS.items():
        kept = {k: v for k, v in hard.items() if k not in keys}
        scenarios[f"calibrado_sem_{group}"] = kept | {k: easy[k] for k in keys if k in easy}
    return scenarios


def _one_network(name, simulation, config, seed, rate):
    """Gera uma rede e mede a fila de cada (atributos, modelo): AP por variante e quem está na frente."""
    accounts, tx = generate_dataset(replace(simulation, seed=seed))
    prepared = prepare(accounts, tx, config)
    features, labels = prepared.features, prepared.labels
    company = accounts.set_index("account_id")["account_type"].eq("PJ").reindex(features.index)
    group = _legit_group(accounts, tx).reindex(features.index)
    population = group[~labels].value_counts(normalize=True)
    models = seeded_models(config["modelos"], seed)
    not_merchant = group != "comercio"
    not_alike = not_merchant & ~group.isin(["organizador", "repassador"])
    runs, queues = [], []
    for set_name in SETS:
        table = features[FEATURE_SETS[set_name]]
        by_type = _standardize_by_type(table, company)
        for model in MODELS:
            def detect(x, model=model):
                """Escore do detector ``model`` na tabela ``x``."""
                return DETECTORS[model](x, **models.get(model, {})).scores

            original, typed = detect(table), detect(by_type)
            scores = {
                "original": original,
                "fila_por_tipo": original.groupby(company).rank(pct=True),
                "atributos_por_tipo": typed,
                "so_pf": detect(table[~company]),
                "sem_comercios": original[not_merchant],
                "sem_comercios_e_parecidas": original[not_alike],
            }
            key = {"cenario": name, "semente": seed, "atributos": set_name, "modelo": model}
            for variant, score in scores.items():
                y = labels[score.index]
                weight = np.where(y, 1.0, y.sum() * (1 - rate) / rate / (~y).sum())
                runs.append({**key, "variante": variant, "contas": len(y), "fraudes": int(y.sum()),
                             "average_precision": average_precision_score(y, score),
                             "ap_mesma_taxa": average_precision_score(y, score, sample_weight=weight)})
            for variant, score in (("original", original), ("atributos_por_tipo", typed)):
                ahead = group[(score > score[labels].median()) & ~labels].value_counts()
                queues += [{**key, "variante": variant, "grupo": g, "contas_a_frente": int(ahead.get(g, 0)),
                            "fracao_das_legitimas": population.get(g, 0.0)} for g in LEGIT_GROUPS]
    return runs, queues


def _legit_group(accounts: pd.DataFrame, tx: pd.DataFrame) -> pd.Series:
    """O grupo de cada conta, do mais específico para o mais geral (uma conta pode caber em vários)."""
    info = accounts.set_index("account_id")
    group = pd.Series("pessoa", index=info.index)
    group[tx.loc[tx["scenario"] == "salario", "receiver"].unique()] = "assalariado"
    group[info["is_victim"]] = "vitima"
    group[tx.loc[tx["scenario"] == "repasse_salario", "sender"].unique()] = "repassador"
    group[tx.loc[tx["scenario"] == "vaquinha", "receiver"].unique()] = "organizador"  # os comércios saem abaixo
    group[info["role"] == "comercio"] = "comercio"
    group[info["is_fraud"]] = "fraude"
    return group


def _standardize_by_type(table: pd.DataFrame, company: pd.Series) -> pd.DataFrame:
    """Cada atributo, em log, com média 0 e desvio 1 entre as contas do mesmo tipo (PF ou PJ).

    Os detectores aplicam ``log1p`` por dentro e não aceitam negativos (``prepare_matrix``); por
    isso a coluna é deslocada para começar em 0 e passa por ``expm1``, que o ``log1p`` desfaz.
    """
    logs = np.log1p(table.astype(float))
    grouped = logs.groupby(company)
    z = (logs - grouped.transform("mean")) / grouped.transform("std").replace(0, 1).fillna(1)
    return np.expm1(z - z.min())


def _shares(queues: pd.DataFrame) -> pd.DataFrame:
    """Fração de cada grupo entre as legítimas à frente da fraude mediana (média das sementes)."""
    wide = queues.pivot_table(index=["cenario", "modelo", "variante", "semente"], columns="grupo",
                              values="contas_a_frente", sort=False)[LEGIT_GROUPS]
    total = wide.sum(axis=1)
    share = wide.div(total.where(total > 0), axis=0)
    return share.assign(contas_a_frente=total).groupby(["cenario", "modelo", "variante"], sort=False).mean()


def _plot_queue(queues: pd.DataFrame, path: Path, n: int) -> None:
    """Barras empilhadas: de que grupo são as legítimas à frente da fraude mediana, com o grafo."""
    queues = queues[(queues["atributos"] == "grafo") & queues["cenario"].isin(["realista", "calibrado"])]
    shares = _shares(queues)
    population = queues.groupby(["cenario", "grupo"])["fracao_das_legitimas"].mean().unstack()[LEGIT_GROUPS]
    bars = []
    for scenario in ("realista", "calibrado"):
        bars.append((f"{scenario}: todas as legítimas", population.loc[scenario], None))
        for model in MODELS:
            row = shares.loc[(scenario, model, "original")]
            bars.append((f"{scenario}: à frente, {model_label(model)}", row[LEGIT_GROUPS], row["contas_a_frente"]))
    fig, ax = plt.subplots(figsize=(9, 3.6), layout="constrained")
    for i, (_, values, count) in enumerate(bars):
        left = 0.0
        for g in LEGIT_GROUPS:
            ax.barh(i, values[g], left=left, color=GROUP_COLORS[g], edgecolor=SURFACE, height=0.7,
                    label=GROUP_LABELS[g] if i == 0 else None)
            if values[g] >= 0.06:
                ax.text(left + values[g] / 2, i, f"{values[g]:.0%}", ha="center", va="center", fontsize=8, color=INK)
            left += values[g]
        if count is not None:
            ax.text(1.01, i, f"{count:.0f} contas", va="center", fontsize=8, color=INK_SECONDARY)
    ax.set_yticks(range(len(bars)), [b[0] for b in bars], color=INK_SECONDARY)
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.set_xticks([])
    ax.tick_params(length=0)
    ax.spines[:].set_visible(False)
    ax.set_title(f"Legítimas à frente da fraude mediana, com os atributos de grafo (média de {n} sementes)",
                 color=INK, fontsize=10, loc="left")
    fig.legend(loc="outside lower center", ncols=len(LEGIT_GROUPS), frameon=False, fontsize=8)
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)


def _plot_changes(summary: pd.DataFrame, path: Path, n: int, rate: float) -> None:
    """AP na mesma taxa de fraude, grafo × tabular, ligando e desligando cada mudança do ``calibrado``."""
    order = [("realista", "realista"),
             *[(f"realista_com_{g}", f"  + {CHANGE_LABELS[g]}") for g in GROUPS],
             ("calibrado", "calibrado"),
             *[(f"calibrado_sem_{g}", f"  − {CHANGE_LABELS[g]}") for g in GROUPS]]
    fig, axes = plt.subplots(1, len(MODELS), figsize=(10, 6.2), sharex=True, sharey=True, layout="constrained")
    for ax, model in zip(axes, MODELS, strict=True):
        for set_name, color, shift in (("grafo", "#7a5cc7", -0.14), ("tabular", "#c4661f", 0.14)):
            rows = pd.DataFrame([summary.loc[("ap_mesma_taxa", s, "original", set_name, model)] for s, _ in order])
            y = np.arange(len(order)) + shift
            ax.hlines(y, rows["ic_inferior"], rows["ic_superior"], color=color, lw=2)
            ax.plot(rows["mean"], y, "o", color=color, ms=6, label=set_name if model == MODELS[0] else None)
        ax.axvline(rate, color=INK_SECONDARY, lw=0.8, ls=":")
        ax.set_title(model_label(model), color=INK, fontsize=10, loc="left")
        ax.set_xlabel(f"AP com {rate:.1%} de fraude (média e IC 95%)".replace(".", ","), color=INK_SECONDARY)
        ax.grid(axis="x", color="#e5e4e0", lw=0.6)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(length=0)
        ax.axhline(len(GROUPS) + 0.5, color="#cfcdc7", lw=0.8)
    axes[0].set_yticks(range(len(order)), [label for _, label in order], color=INK_SECONDARY, ha="left")
    axes[0].tick_params(axis="y", pad=185)
    axes[0].invert_yaxis()
    axes[0].set_xlim(left=0)
    fig.legend(loc="outside lower center", ncols=2, frameon=False, fontsize=9, title="atributos")
    fig.suptitle(f"Qual mudança derruba o grafo? ({n} sementes)", color=INK, fontsize=11, x=0.01, ha="left")
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)


if __name__ == "__main__":
    main()
