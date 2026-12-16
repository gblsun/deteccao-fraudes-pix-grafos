"""O que muda na detecção quando o dataset fica com os números do Pix real? (resultados, seção 17)

Vai do ``calibrado`` ao ``pix_real`` um passo de cada vez (configs/cenarios_pix_real.yaml): primeiro as
empresas passam a pagar como no Pix real, depois a taxa de golpes cai de ~10 vezes a real até a real,
aumentando a rede. Em cada cenário, roda os detectores com cada conjunto de atributos.

A AP (average precision) ao acaso é a taxa de fraude, que cai junto com o passo. Por isso a comparação entre
cenários usa também ``achadas_por_rede`` (quantas das contas de fraude estão nas 50 mais suspeitas: a lista que
um analista revisaria) e ``vezes_o_acaso``.

Com ``tempo``, acrescenta o conjunto ``completo_tempo``: o ``completo`` mais as três marcas medidas em 24 horas
(``pixfraud.temporal``: money_returns, windowed_parallel_paths e strangers_then_out).

Saídas em reports/04_avaliacao/results/: pix_real_execucoes.csv, pix_real_resumo.csv, pix_real_comparacoes.csv
(conjuntos de atributos, pareados por semente) e pix_real_meta.json; figura pix_real.png.

Cada cenário que termina vira um CSV em <saida>/logs/pix_real_prontos/, e rodar de novo depois de uma queda pula
os que já estão lá. No cenário interrompido, as redes prontas também são aproveitadas. Mudar os parâmetros do
cenário, as sementes ou o código muda o nome do arquivo, e aí ele é refeito. Tudo é apagado no fim. A rede do
``pix_real`` tem ~95 mil contas e ~1,5 milhão de Pix, e leva dezenas de minutos e alguns GB de memória.

Com ``--exportar``, cada execução também vai para um arquivo que o MLflow importa (``pixfraud.run_export``).

Uso:
    python scripts/04_avaliacao/comparar_dataset_realista.py --sementes 30 --sementes-grandes 10 --processos 8
"""

import argparse
import hashlib
import shutil
import sys
import time
from dataclasses import replace
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.metrics import average_precision_score, roc_auc_score  # noqa: E402

from pixfraud.anomaly import DETECTORS  # noqa: E402
from pixfraud.experiment import (  # noqa: E402
    load_experiment_config,
    load_scenarios,
    prepare,
    run_resumable,
    save_metadata,
    seeded_models,
)
from pixfraud.features import FEATURE_SETS  # noqa: E402
from pixfraud.run_export import RunExport  # noqa: E402
from pixfraud.simulation import SCAM_SCENARIOS, generate_dataset, load_config, with_overrides  # noqa: E402
from pixfraud.stats import compare_runs, summarize_runs  # noqa: E402
from pixfraud.temporal import money_returns, strangers_then_out, windowed_parallel_paths  # noqa: E402
from pixfraud.visualization import INK, INK_SECONDARY, SURFACE, model_label  # noqa: E402

STEPS = ["calibrado", "empresas_reais", "taxa_4x", "taxa_2x", "pix_real"]
MODELS = ["isolation_forest", "dbscan"]
REVIEWED = 50  # contas que o analista revisa por rede
BIG = 20_000  # a partir daqui, a rede usa --sementes-grandes e --processos-grandes
SETS = {**FEATURE_SETS, "completo_tempo": [*FEATURE_SETS["completo"], "voltas_24h", "paralelos_24h", "estranhos_e_sai"]}
PAIRS = [("grafo", "tabular"), ("grafo_avancado", "tabular"), ("temporal", "tabular"), ("completo", "tabular"),
         ("completo_tempo", "completo"), ("completo_tempo", "temporal")]
METRICS = ["average_precision", "achadas_por_rede", "vezes_o_acaso"]
COLORS = {"tabular": "#8a8a86", "grafo": "#4c78a8", "grafo_avancado": "#2f8f6b", "temporal": "#c4661f",
          "completo": "#7a5cc7", "completo_tempo": "#b0336b"}


def main() -> None:
    """Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo)."""
    parser = argparse.ArgumentParser(description="A detecção do calibrado até os números do Pix real.")
    parser.add_argument("--config", default="configs/experimento.yaml")
    parser.add_argument("--arquivo-cenarios", default="configs/cenarios_pix_real.yaml")
    parser.add_argument("--cenarios", nargs="+", default=STEPS)
    parser.add_argument("--sementes", type=int, default=30)
    parser.add_argument("--sementes-grandes", type=int, default=10, help=f"para redes com {BIG} pessoas ou mais")
    parser.add_argument("--primeira-semente", type=int, default=201, help="sementes não usadas em outro estudo")
    parser.add_argument("--processos", type=int, default=1)
    parser.add_argument("--processos-grandes", type=int, default=4, help="as redes grandes ocupam alguns GB cada")
    parser.add_argument("--saida", default="reports/04_avaliacao")
    parser.add_argument("--exportar", default="", help="arquivo .jsonl com as execuções, para o MLflow")
    args = parser.parse_args()
    began = time.time()

    config, base = load_experiment_config(args.config), load_config(args.config)
    scenarios = load_scenarios(args.arquivo_cenarios)
    unknown = [n for n in args.cenarios if n not in scenarios]
    if unknown:
        parser.error(f"cenários desconhecidos: {', '.join(unknown)}")
    logs, runs = Path(args.saida) / "logs", []
    for name in args.cenarios:
        simulation = with_overrides(base, scenarios[name])
        big = simulation.n_people >= BIG
        seeds = range(args.primeira_semente,
                      args.primeira_semente + (args.sementes_grandes if big else args.sementes))
        jobs = [(name, replace(simulation, seed=seed), config) for seed in seeds]
        version = _fingerprint(jobs)
        saved = logs / "pix_real_prontos" / f"{name}_{version}.csv"
        export = RunExport(args.exportar, "pix_real", version) if args.exportar else None
        if saved.exists():
            runs.append(pd.read_csv(saved))
            print(f"{name}: já estava salvo, pulado", flush=True)
            continue
        processes = min(args.processos, args.processos_grandes) if big else args.processos
        rows, networks = [], logs / f"pix_real_{name}"
        # zip para quando os jobs acabam, sem esgotar run_resumable: as redes só são apagadas depois do CSV pronto
        for i, (_, done) in enumerate(zip(jobs, run_resumable(one_network, jobs, networks, processes)), 1):
            rows += done
            if export:
                _export(export, done, config["modelos"])
                export.progress(name, i, len(jobs))
            print(f"{name}: semente {done[0]['semente']} ({time.time() - began:.0f} s)", flush=True)
        _save_scenario(rows, saved)
        shutil.rmtree(networks)
        runs.append(pd.read_csv(saved))
        print(f"{name}: salvo em {saved.as_posix()}", flush=True)

    runs = pd.concat(runs, ignore_index=True)
    results, figures = Path(args.saida) / "results", Path(args.saida) / "figures"
    results.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    runs.to_csv(results / "pix_real_execucoes.csv", index=False)
    summary = pd.concat([summarize_runs(runs, m, by=["cenario"]).reset_index().assign(métrica=m) for m in METRICS])
    summary.to_csv(results / "pix_real_resumo.csv", index=False)
    if min(runs.groupby("cenario")["semente"].nunique()) > 1:
        comparisons = pd.concat([compare_runs(group, PAIRS, METRICS[:2]).assign(cenario=name)
                                 for name, group in runs.groupby("cenario", sort=False)])
        comparisons.to_csv(results / "pix_real_comparacoes.csv", index=False)
        ap = comparisons[comparisons["métrica"] == "average_precision"]
        print(ap[["cenario", "modelo", "comparação", "diferença média", "a vence em", "n", "p Wilcoxon (Holm)"]]
              .round(4).to_string(index=False))
    save_metadata(results / "pix_real_meta.json", config, cenarios={n: scenarios[n] for n in args.cenarios},
                  sementes=args.sementes, sementes_grandes=args.sementes_grandes,
                  primeira_semente=args.primeira_semente, revisadas=REVIEWED, conjuntos=list(SETS),
                  duracao_s=round(time.time() - began))
    print(summary[summary["métrica"] == "average_precision"].round(3).to_string(index=False))
    _plot(summary, runs, figures / "pix_real.png")
    shutil.rmtree(logs / "pix_real_prontos")


def _export(export: RunExport, rows: list[dict], models: dict) -> None:
    """Uma execução por linha, com os mesmos nomes de parâmetros e métricas da grade."""
    for row in rows:
        params = {p: row[p] for p in ("cenario", "modelo", "atributos", "semente")}
        params |= {"variante": "original", "protocolo": "sem_rotulos", "etapa": "teste"}
        params |= {f"hp_{k}": v for k, v in models[row["modelo"]].items() if k != "seed"}
        metrics = {"AP": row["average_precision"], "P_at_k": row["precision_at_k"], "ROC_AUC": row["roc_auc"],
                   "tempo_s": row["segundos"], "AP_do_acaso": row["fraudes"] / row["contas"],
                   "vezes_o_acaso": row["vezes_o_acaso"], "achadas_por_rede": row["achadas_por_rede"]}
        export.add(row["cenario"], f"{row['modelo']} {row['atributos']} original s{row['semente']}", params, metrics,
                   {"etapa": "teste", "rotulos": "sem"}, row["terminou_em"])


def _fingerprint(jobs: list[tuple]) -> str:
    """Resumo dos parâmetros, das sementes e do código: um resultado salvo só vale se nada disso mudou."""
    used = {m.__file__ for name, m in sys.modules.items() if name.startswith("pixfraud.") and m.__file__}
    digest = hashlib.sha256(repr(jobs).encode())
    for path in [__file__, *sorted(used)]:
        digest.update(Path(path).read_bytes())
    return digest.hexdigest()[:16]


def _save_scenario(rows: list[dict], path: Path) -> None:
    """Grava o CSV de um cenário de uma vez só: um arquivo pela metade nunca fica com o nome final."""
    path.parent.mkdir(parents=True, exist_ok=True)
    partial = path.with_suffix(".parcial")
    pd.DataFrame(rows).to_csv(partial, index=False)
    partial.replace(path)


def one_network(name: str, simulation, config: dict) -> list[dict]:
    """Gera uma rede, mede cada detector com cada conjunto de atributos e devolve uma linha por combinação."""
    accounts, tx = generate_dataset(simulation)
    prepared = prepare(accounts, tx, config)
    ids = list(prepared.features.index)
    features = prepared.features.join([money_returns(tx, ids), windowed_parallel_paths(tx, ids),
                                       strangers_then_out(tx, ids)])
    labels = prepared.labels.reindex(features.index)
    scams, chance = int(tx["scenario"].isin(SCAM_SCENARIOS).sum()), float(labels.mean())
    models, rows = seeded_models(config["modelos"], simulation.seed), []
    for set_name, columns in SETS.items():
        for model in MODELS:
            began = time.time()
            scores = DETECTORS[model](features[columns], **models.get(model, {})).scores.reindex(labels.index)
            ap = float(average_precision_score(labels, scores))
            rows.append({"cenario": name, "semente": simulation.seed, "atributos": set_name, "modelo": model,
                         "average_precision": ap, "vezes_o_acaso": ap / chance,
                         "precision_at_k": float(labels[scores.nlargest(int(labels.sum())).index].mean()),
                         "roc_auc": float(roc_auc_score(labels, scores)), "terminou_em": time.time(),
                         "segundos": round(time.time() - began, 1),
                         "achadas_por_rede": int(labels[scores.nlargest(REVIEWED).index].sum()),
                         "fraudes": int(labels.sum()), "contas": len(labels), "pix": len(tx),
                         "golpes_100mil": 1e5 * scams / len(tx)})
    return rows


def _plot(summary: pd.DataFrame, runs: pd.DataFrame, path: Path) -> None:
    """Quantas fraudes caem nas 50 contas revisadas, por cenário e conjunto de atributos."""
    steps = list(dict.fromkeys(runs["cenario"]))
    rate = runs.groupby("cenario")["golpes_100mil"].mean()
    frauds = runs.groupby("cenario")["fraudes"].mean()
    table = summary[summary["métrica"] == "achadas_por_rede"]
    fig, axes = plt.subplots(1, len(MODELS), figsize=(11, 4.6), sharey=True, layout="constrained")
    for ax, model in zip(axes, MODELS):
        for name, color in COLORS.items():
            line = (table[(table["modelo"] == model) & (table["atributos"] == name)].set_index("cenario")
                    .reindex(steps))
            ax.plot(range(len(steps)), line["mean"], "o-", color=color, lw=2, ms=6, label=name.replace("_", " + "))
        ax.plot(range(len(steps)), frauds.reindex(steps), ls=":", color=INK_SECONDARY, lw=1.2,
                label="fraudes na rede")
        ax.set_xticks(range(len(steps)), [f"{s}\n{rate[s]:.0f} por 100 mil" for s in steps], fontsize=8,
                      color=INK_SECONDARY)
        ax.set_title(model_label(model), loc="left", color=INK, fontsize=11)
        ax.grid(axis="y", color="#e5e4e0", lw=0.6)
        ax.set_axisbelow(True)
        ax.set_ylim(bottom=0)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(length=0)
    axes[0].set_ylabel(f"contas de fraude entre as {REVIEWED} mais suspeitas", color=INK_SECONDARY)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside lower center", ncols=7, frameon=False, fontsize=8)
    fig.suptitle("Do dataset calibrado aos números do Pix real (golpes a cada 100 mil Pix embaixo)", color=INK,
                 fontsize=12)
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)


if __name__ == "__main__":
    main()
