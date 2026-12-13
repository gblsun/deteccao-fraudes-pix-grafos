"""Detecção conformal: dá para decidir conta por conta com a taxa de alarmes falsos controlada?

Simula um banco que tem os meses anteriores e quer decidir que contas marcar no mês atual. Cada mês é uma
rede de outra semente. Para cada mês de teste:

1. o detector dá um escore às contas do mês e às de ``--meses`` meses anteriores, juntas;
2. o p-valor de cada conta é a fração da calibração (meses anteriores) com escore pelo menos tão alto
   (``pixfraud.conformal``);
3. Benjamini-Hochberg marca as contas para cada ``q``: a garantia é que, em média, no máximo ``q`` das
   marcadas sejam alarmes falsos (FDR).

Modelos: Isolation Forest, PCA e kNN, sem rótulo, e um Random Forest treinado em ``--meses-treino`` meses
**ainda mais antigos**, com as fraudes deles já confirmadas. Nenhum modelo vê rótulo do mês de teste nem dos
de calibração.

Calibração:
* ``limpa``: só contas legítimas dos meses anteriores (é quando a garantia vale);
* ``escondidas_10`` e ``escondidas_50``: 10% ou metade das fraudes dos meses anteriores nunca foi
  descoberta e ficou na calibração como se fosse legítima;
* ``suja``: nenhuma foi descoberta (o caso pessimista);
* ``limpa_por_tipo``: limpa, comparando PF com PF e PJ com PJ.

Regra de comparação ``topo``: marcar sempre a mesma fração de contas, a taxa média de fraude do cenário.

Métricas por mês de teste: contas marcadas, fração de alarmes falsos entre elas (0 se nenhuma) e fração das
fraudes achadas (recall). A média da segunda é a FDR.

Saídas em reports/04_avaliacao/results/: conformal_execucoes.csv, conformal_resumo.csv (média e IC 95%) e
conformal_meta.json; figura conformal.png. Os atributos de cada rede pronta ficam em <saida>/logs/ até o
fim: rodar de novo depois de uma queda retoma dali.

Uso:
    python scripts/04_avaliacao/avaliar_conformal.py --sementes 30 --processos 8
"""

import argparse
import time
from dataclasses import replace
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.ensemble import RandomForestClassifier  # noqa: E402

from pixfraud.account_type import is_company  # noqa: E402
from pixfraud.conformal import benjamini_hochberg, conformal_pvalues, false_discovery  # noqa: E402
from pixfraud.experiment import (  # noqa: E402
    load_experiment_config,
    load_scenarios,
    prepare,
    run_resumable,
    save_metadata,
    seeded_models,
)
from pixfraud.features import FEATURE_SETS  # noqa: E402
from pixfraud.models import DETECTORS  # noqa: E402
from pixfraud.simulation import generate_dataset, load_config, with_overrides  # noqa: E402
from pixfraud.stats import summarize_runs  # noqa: E402
from pixfraud.visualization import INK, INK_SECONDARY, SURFACE  # noqa: E402

UNSUPERVISED = ["isolation_forest", "pca", "knn"]
SUPERVISED = "random_forest_meses_anteriores"
HIDDEN = {"escondidas_10": 0.1, "escondidas_50": 0.5}  # fração das fraudes passadas nunca descobertas
COLORS = {"isolation_forest": "#7a5cc7", "pca": "#c4661f", "knn": "#2f8f6b", SUPERVISED: "#4c78a8"}
LABELS = {"isolation_forest": "Isolation Forest", "pca": "PCA", "knn": "kNN",
          SUPERVISED: "Random Forest (meses anteriores)"}


def main() -> None:
    """Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo)."""
    parser = argparse.ArgumentParser(description="Detecção conformal com FDR controlada.")
    parser.add_argument("--config", default="configs/experimento.yaml")
    parser.add_argument("--arquivo-cenarios", default="configs/cenarios.yaml")
    parser.add_argument("--cenarios", nargs="+", default=["realista", "calibrado"])
    parser.add_argument("--conjuntos", nargs="+", default=["temporal", "completo"], choices=list(FEATURE_SETS))
    parser.add_argument("--sementes", type=int, default=30, help="nº de meses de teste por cenário")
    parser.add_argument("--primeira-semente", type=int, default=201)
    parser.add_argument("--meses", type=int, default=5, help="meses anteriores usados na calibração")
    parser.add_argument("--meses-treino", type=int, default=5, help="meses antes deles, para o Random Forest")
    parser.add_argument("--q", type=float, nargs="+", default=[0.05, 0.1, 0.2], help="taxas de alarme falso pedidas")
    parser.add_argument("--processos", type=int, default=1, help="redes ao mesmo tempo (memória!)")
    parser.add_argument("--saida", default="reports/04_avaliacao")
    args = parser.parse_args()
    began = time.time()

    config, base = load_experiment_config(args.config), load_config(args.config)
    saved = load_scenarios(args.arquivo_cenarios)
    before = args.meses + args.meses_treino
    seeds = list(range(args.primeira_semente, args.primeira_semente + before + args.sementes))
    rows = []
    for name in args.cenarios:
        simulation = with_overrides(base, saved[name])
        jobs = [(simulation, config, seed) for seed in seeds]
        months = []
        for seed, month in zip(seeds, run_resumable(_features, jobs, Path(args.saida) / "logs" / f"conformal_{name}",
                                                    args.processos), strict=True):
            months.append(month)
            print(f"{name}: rede {seed} pronta", flush=True)
        rate = float(np.mean([m["fraude"].mean() for m in months]))
        for i in range(before, len(months)):
            rows += [{"cenario": name, "semente": seeds[i], **row}
                     for row in _one_month(months[i], months[i - args.meses:i], months[i - before:i - args.meses],
                                           args.conjuntos, config, seeds[i], args.q, rate)]
            print(f"{name}: mês de teste {seeds[i]} avaliado", flush=True)
    runs = pd.DataFrame(rows)
    by = ["cenario", "calibracao", "q"]
    summary = pd.concat({m: summarize_runs(runs, m, by=by) for m in ("fdp", "recall", "marcadas", "alguma")},
                        names=["metrica"])

    results, figures = Path(args.saida) / "results", Path(args.saida) / "figures"
    results.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    runs.to_csv(results / "conformal_execucoes.csv", index=False)
    summary.to_csv(results / "conformal_resumo.csv")
    save_metadata(results / "conformal_meta.json", config, cenarios={n: saved[n] for n in args.cenarios},
                  sementes=seeds, meses_calibracao=args.meses, meses_treino=args.meses_treino, q=args.q,
                  conjuntos=args.conjuntos, duracao_s=round(time.time() - began))
    _plot(runs, args.cenarios, args.conjuntos[-1], args.q, figures / "conformal.png", args.sementes)
    table = runs.groupby(["cenario", "atributos", "modelo", "calibracao", "q"], sort=False)
    print(table[["marcadas", "fdp", "recall", "alguma"]].mean().round(3).to_string())


def _features(simulation, config, seed) -> pd.DataFrame:
    """Uma rede (um mês): os atributos de cada conta, se é PJ e se é fraude."""
    accounts, tx = generate_dataset(replace(simulation, seed=seed))
    prepared = prepare(accounts, tx, config)
    return prepared.features.assign(pj=is_company(accounts, prepared.features.index), fraude=prepared.labels)


def _one_month(test, calibration_months, train_months, sets, config, seed, qs, rate) -> list[dict]:
    """As decisões de um mês de teste, para cada conjunto, modelo, calibração e q."""
    past = pd.concat(calibration_months, keys=range(len(calibration_months)))
    past.index = [f"{month}:{account}" for month, account in past.index]
    train = pd.concat(train_months, ignore_index=True)
    both = pd.concat([test, past])
    models = seeded_models(config["modelos"], seed)
    rows = []
    for set_name in sets:
        columns = FEATURE_SETS[set_name]
        scores = {m: DETECTORS[m](both[columns], **models.get(m, {})).scores for m in UNSUPERVISED}
        forest = RandomForestClassifier(n_estimators=500, min_samples_leaf=5, class_weight="balanced_subsample",
                                        random_state=seed, n_jobs=2)
        forest.fit(train[columns].to_numpy(), train["fraude"])
        scores[SUPERVISED] = pd.Series(forest.predict_proba(both[columns].to_numpy())[:, 1], index=both.index)
        for model, score in scores.items():
            now, before = score[test.index], score[past.index]
            clean = ~past["fraude"]
            key = {"atributos": set_name, "modelo": model}
            luck = pd.Series(np.random.default_rng(seed).random(len(past)), index=past.index)
            pvalues = {
                "limpa": conformal_pvalues(now, before[clean]),
                **{c: conformal_pvalues(now, before[clean | (luck < share)]) for c, share in HIDDEN.items()},
                "suja": conformal_pvalues(now, before),
                "limpa_por_tipo": conformal_pvalues(now, before[clean], test["pj"], past.loc[clean, "pj"]),
            }
            for calibration, p in pvalues.items():
                for q in qs:
                    outcome = false_discovery(benjamini_hochberg(p, q), test["fraude"])
                    rows.append({**key, "calibracao": calibration, "q": q, "fraudes": int(test["fraude"].sum()),
                                 "contas": len(test), "n_calibracao": len(before), **outcome,
                                 "alguma": float(outcome["marcadas"] > 0)})
            k = max(1, round(rate * len(test)))
            top = pd.Series(test.index.isin(now.nlargest(k).index), index=test.index)
            rows.append({**key, "calibracao": "topo", "q": 0.0, "fraudes": int(test["fraude"].sum()),
                         "contas": len(test), "n_calibracao": 0, **false_discovery(top, test["fraude"]), "alguma": 1.0})
    return rows


def _plot(runs: pd.DataFrame, scenarios: list, set_name: str, qs: list, path: Path, n: int) -> None:
    """FDR observada contra a pedida e recall: calibração limpa (linha cheia) e com 10% escondidas (tracejada)."""
    runs = runs[runs["atributos"] == set_name]
    fig, axes = plt.subplots(2, len(scenarios), figsize=(4.6 * len(scenarios), 6), sharex=True, squeeze=False,
                             layout="constrained")
    for j, scenario in enumerate(scenarios):
        for i, (metric, label) in enumerate((("fdp", "alarmes falsos entre as marcadas"),
                                             ("recall", "fraudes achadas"))):
            ax = axes[i, j]
            for model, color in COLORS.items():
                for calibration, style in (("limpa", "-"), ("escondidas_10", "--")):
                    part = runs[(runs["cenario"] == scenario) & (runs["modelo"] == model)
                                & (runs["calibracao"] == calibration)]
                    ax.plot(qs, part.groupby("q")[metric].mean().reindex(qs), style, marker="o", ms=4, color=color,
                            label=LABELS[model] if calibration == "limpa" and i == j == 0 else None)
            if metric == "fdp":
                ax.plot([0, max(qs)], [0, max(qs)], ":", color=INK_SECONDARY, lw=1,
                        label="limite pedido (q)" if j == 0 else None)
                ax.set_title(scenario, color=INK, fontsize=10, loc="left")
            else:
                ax.set_xlabel("taxa de alarmes falsos pedida (q)", color=INK_SECONDARY, fontsize=9)
                ax.set_ylim(-0.02, 1.02)
            if j == 0:
                ax.set_ylabel(label, color=INK_SECONDARY, fontsize=9)
            ax.grid(axis="y", color="#e5e4e0", lw=0.6)
            ax.spines[["top", "right", "left"]].set_visible(False)
            ax.tick_params(length=0, colors=INK_SECONDARY)
    fig.legend(loc="outside lower center", ncols=3, frameon=False, fontsize=8)
    fig.suptitle(f"Decisão conformal, atributos {set_name} ({n} meses de teste)\n"
                 "linha cheia: calibração só com legítimas; tracejada: 10% das fraudes passadas escondidas nela",
                 color=INK, fontsize=10, x=0.01, ha="left")
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)


if __name__ == "__main__":
    main()
