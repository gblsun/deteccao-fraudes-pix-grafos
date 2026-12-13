"""Janelas de 1 hora e atributos de grupo ajudam a achar a quadrilha, e a achá-la a tempo?

**Estudo 1, com o mês inteiro.** Acrescenta aos conjuntos ``temporal`` e ``completo``:

* ``hora``: rajadas de 1 hora e pagadores que nunca tinham pago a conta (``pixfraud.bursts``);
* ``grupo``: vizinhos suspeitos, ligações e ciclos entre eles, em duas etapas: o conjunto original dá um
  primeiro escore, as 5% contas mais suspeitas viram o "grupo", e o detector roda de novo com os atributos
  de grupo. Nenhum rótulo é usado.

Mede a AP, com a fila normal e com a fila dentro do tipo da conta (PF ou PJ, ver
``pixfraud.account_type``), e o recall no top-k de cada papel (k = nº de fraudes).

**Estudo 2, ao longo do tempo.** Refaz a fila a cada corte, só com os Pix feitos até ali, e bloqueia cada
conta quando ela aparece no topo (``pixfraud.online``). Três ritmos de trabalho:

* ``6h``: cortes de 6 h, uma lista de k contas por corte (como em avaliar_deteccao_online.py);
* ``1h_lista_curta``: cortes de 1 h, k/6 contas por lista, ou seja, o mesmo nº de posições por dia;
* ``1h_mesma_lista``: cortes de 1 h, k contas por lista. Listas seguidas repetem quase as mesmas contas,
  então o trabalho de verdade é ``contas_revisadas``: quantas contas **diferentes** apareceram.

Saídas em reports/04_avaliacao/results/: janelas_1h_execucoes.csv, janelas_1h_resumo.csv,
janelas_1h_comparacoes.csv (cada acréscimo × conjunto original, pareado por semente), janelas_1h_papeis.csv,
janelas_1h_online.csv, janelas_1h_online_resumo.csv, janelas_1h_online_comparacoes.csv e
janelas_1h_meta.json; figura janelas_1h.png. Cada rede pronta fica em <saida>/logs/ até o fim: rodar de
novo depois de uma queda retoma dali.

Uso:
    python scripts/04_avaliacao/avaliar_janelas_de_1h.py --sementes 30 --sementes-online 10 --processos 8
"""

import argparse
import math
import time
from dataclasses import replace
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.metrics import average_precision_score  # noqa: E402

from pixfraud.account_type import is_company, rank_within_type  # noqa: E402
from pixfraud.bursts import burst_features, burst_table, group_features  # noqa: E402
from pixfraud.experiment import (  # noqa: E402
    load_experiment_config,
    load_scenarios,
    prepare,
    run_resumable,
    save_metadata,
    seeded_models,
)
from pixfraud.features import FEATURE_SETS  # noqa: E402
from pixfraud.graph import build_graph  # noqa: E402
from pixfraud.models import DETECTORS  # noqa: E402
from pixfraud.online import exposure_times, first_flags, recovered_amount, relevant_checkpoints  # noqa: E402
from pixfraud.simulation import FRAUD_ROLES, generate_dataset, load_config, with_overrides  # noqa: E402
from pixfraud.stats import compare_runs, summarize_runs  # noqa: E402
from pixfraud.temporal import temporal_features  # noqa: E402
from pixfraud.visualization import INK, INK_SECONDARY, SURFACE, model_label  # noqa: E402

MODELS = ["isolation_forest", "dbscan"]
BASES = ["temporal", "completo"]
ADDITIONS = ["", "_hora", "_grupo", "_hora_grupo"]
PACES = {"6h": ("6h", 1.0), "1h_lista_curta": ("1h", 1 / 6), "1h_mesma_lista": ("1h", 1.0)}
HORIZON = "72h"
CASHOUTS = ["1h", "6h", "24h"]
ONLINE_METRICS = ["detectadas_72h", "atraso_mediano_h", "contas_revisadas", *(f"recuperado_{c}" for c in CASHOUTS)]
COLORS = {"": "#8a8a86", "_hora": "#7a5cc7", "_grupo": "#c4661f", "_hora_grupo": "#2f8f6b"}


def main() -> None:
    """Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo)."""
    parser = argparse.ArgumentParser(description="Janelas de 1 hora e atributos de grupo.")
    parser.add_argument("--config", default="configs/experimento.yaml")
    parser.add_argument("--arquivo-cenarios", default="configs/cenarios.yaml")
    parser.add_argument("--cenarios", nargs="+", default=["realista", "calibrado"])
    parser.add_argument("--sementes", type=int, default=30, help="estudo 1: nº de sementes")
    parser.add_argument("--sementes-online", type=int, default=10, help="estudo 2: nº de sementes")
    parser.add_argument("--processos", type=int, default=1, help="sementes rodando ao mesmo tempo (memória!)")
    parser.add_argument("--saida", default="reports/04_avaliacao")
    args = parser.parse_args()
    began = time.time()

    config, base = load_experiment_config(args.config), load_config(args.config)
    saved = load_scenarios(args.arquivo_cenarios)
    simulations = {name: with_overrides(base, saved[name]) for name in args.cenarios}
    logs = Path(args.saida) / "logs"
    runs, roles, online = [], [], []
    jobs = [(n, sim, config, seed) for n, sim in simulations.items() for seed in range(1, args.sementes + 1)]
    for job, (run, role) in zip(jobs, run_resumable(_whole_month, jobs, logs / "janelas_1h", args.processos),
                                strict=True):
        runs += run
        roles += role
        print(f"mês inteiro, {job[0]}: semente {job[3]} concluída", flush=True)
    jobs = [(n, sim, config, seed) for n, sim in simulations.items() for seed in range(1, args.sementes_online + 1)]
    for job, rows in zip(jobs, run_resumable(_over_time, jobs, logs / "janelas_1h_online", args.processos),
                         strict=True):
        online += rows
        print(f"ao longo do tempo, {job[0]}: semente {job[3]} concluída", flush=True)
    runs, roles, online = pd.DataFrame(runs), pd.DataFrame(roles), pd.DataFrame(online)

    summary = summarize_runs(runs, "average_precision", by=["cenario", "fila"])
    pairs = [(b + a, b) for b in BASES for a in ADDITIONS[1:]]
    against = compare_runs(runs, pairs, ["average_precision"], by=["cenario", "fila"])
    by = ["cenario", "ritmo"]
    online_summary = pd.concat({m: summarize_runs(online, m, by=by) for m in ONLINE_METRICS}, names=["metrica"])
    paired = [m for m in ONLINE_METRICS if m != "atraso_mediano_h"]  # o atraso só existe se algo foi achado
    sets_online = compare_runs(online, [("temporal" + a, "temporal") for a in ADDITIONS[1:]], paired, by=by)
    paces = compare_runs(online.assign(conjunto=online["atributos"], atributos=online["ritmo"]).drop(columns="ritmo"),
                         [(p, "6h") for p in PACES if p != "6h"], paired, by=["cenario", "conjunto"])
    online_against = pd.concat({"atributos": sets_online, "ritmo": paces}, names=["o_que_muda"]).reset_index(level=0)

    results, figures = Path(args.saida) / "results", Path(args.saida) / "figures"
    results.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    runs.to_csv(results / "janelas_1h_execucoes.csv", index=False)
    summary.to_csv(results / "janelas_1h_resumo.csv")
    against.to_csv(results / "janelas_1h_comparacoes.csv", index=False)
    roles.to_csv(results / "janelas_1h_papeis.csv", index=False)
    online.to_csv(results / "janelas_1h_online.csv", index=False)
    online_summary.to_csv(results / "janelas_1h_online_resumo.csv")
    online_against.to_csv(results / "janelas_1h_online_comparacoes.csv", index=False)
    save_metadata(results / "janelas_1h_meta.json", config, cenarios={n: saved[n] for n in args.cenarios},
                  sementes=args.sementes, sementes_online=args.sementes_online, ritmos=PACES, horizonte=HORIZON,
                  duracao_s=round(time.time() - began))
    _plot(summary, online_summary, args.cenarios, figures / "janelas_1h.png", args)
    print(summary["mean"].unstack("atributos").round(3).to_string())
    print(roles.groupby(["cenario", "modelo", "atributos", "papel"])["recall"].mean().unstack("papel").round(2)
          .to_string())
    print(online_summary["mean"].unstack("metrica")[ONLINE_METRICS].round(2).to_string())


def _scores(table, hourly, graph, detect) -> dict[str, pd.Series]:
    """Escore de cada acréscimo. O do conjunto sem grupo é também a primeira etapa do atributo de grupo."""
    plain, hour = detect(table), detect(hourly)
    return {"": plain, "_hora": hour, "_grupo": detect(table.join(group_features(graph, plain))),
            "_hora_grupo": detect(hourly.join(group_features(graph, hour)))}


def _whole_month(name, simulation, config, seed):
    """Estudo 1: uma rede, com todos os conjuntos, detectores e as duas filas."""
    accounts, tx = generate_dataset(replace(simulation, seed=seed))
    prepared = prepare(accounts, tx, config)
    features, labels = prepared.features, prepared.labels
    company = is_company(accounts, features.index)
    role = accounts.set_index("account_id")["role"].reindex(features.index)
    hour = burst_features(burst_table(tx), features.index)
    models = seeded_models(config["modelos"], seed)
    runs, roles = [], []
    for model in MODELS:
        def detect(x, model=model):
            """Escore do detector ``model`` na tabela ``x``."""
            return DETECTORS[model](x, **models.get(model, {})).scores

        for base in BASES:
            table = features[FEATURE_SETS[base]]
            for addition, score in _scores(table, table.join(hour), prepared.graph, detect).items():
                key = {"cenario": name, "semente": seed, "atributos": base + addition, "modelo": model}
                for queue, s in (("normal", score), ("por_tipo", rank_within_type(score, company))):
                    runs.append({**key, "fila": queue, "average_precision": average_precision_score(labels, s)})
                top = set(score.nlargest(int(labels.sum())).index)
                roles += [{**key, "papel": r, "contas": int((role == r).sum()),
                           "recall": float(np.mean([a in top for a in role.index[role == r]]))}
                          for r in FRAUD_ROLES if (role == r).any()]
    return runs, roles


def _over_time(name, simulation, config, seed) -> list[dict]:
    """Estudo 2: a fila refeita a cada hora; os cortes de 6 h são um a cada seis dos mesmos instantes."""
    accounts, tx = generate_dataset(replace(simulation, seed=seed))
    fraud = accounts.loc[accounts["is_fraud"], "account_id"]
    exposure = exposure_times(tx, fraud)
    models = seeded_models(config["modelos"], seed)
    bursts = burst_table(tx)
    cuts = {freq: relevant_checkpoints(exposure, freq, HORIZON) for freq in ("1h", "6h")}
    k, flags = len(fraud), []
    for t in cuts["1h"].union(cuts["6h"]):
        before = tx[tx["timestamp"] < t]
        active = accounts[accounts["account_id"].isin(set(before["sender"]) | set(before["receiver"]))]
        if len(active) <= k:
            continue
        table = temporal_features(before, active)
        graph = build_graph(before, active["account_id"])
        hourly = table.join(burst_features(bursts, table.index, until=t))
        for model in MODELS:
            def detect(x, model=model):
                """Escore do detector ``model`` na tabela ``x``."""
                return DETECTORS[model](x, **models.get(model, {})).scores

            for addition, score in _scores(table, hourly, graph, detect).items():
                flags += [(t, "temporal" + addition, model, account, position)
                          for position, account in enumerate(score.nlargest(k).index)]
    flags = pd.DataFrame(flags, columns=["corte", "atributos", "modelo", "account_id", "posicao"])
    rows = []
    for pace, (freq, share) in PACES.items():
        reviewed = flags[flags["corte"].isin(cuts[freq]) & (flags["posicao"] < math.ceil(k * share))]
        for (set_name, model), group in reviewed.groupby(["atributos", "modelo"], sort=False):
            first = first_flags(group, exposure)
            delay = first - exposure
            in_time = delay <= pd.Timedelta(HORIZON)
            hours = delay[in_time].dt.total_seconds() / 3600
            rows.append({
                "cenario": name, "semente": seed, "ritmo": pace, "atributos": set_name, "modelo": model,
                "detectadas_72h": float(in_time.mean()),
                "atraso_mediano_h": float(hours.median()) if in_time.any() else np.nan,
                "contas_revisadas": int(group["account_id"].nunique()),
                **{f"recuperado_{c}": recovered_amount(tx, fraud, first, cashout=c)["fracao_recuperada"]
                   for c in CASHOUTS},
            })
    return rows


def _plot(summary: pd.DataFrame, online: pd.DataFrame, scenarios: list, path: Path, args) -> None:
    """Em cima, a AP de cada acréscimo no mês inteiro; embaixo, o dinheiro retido em cada ritmo (saque em 1 h)."""
    fig, axes = plt.subplots(2, 2 * len(scenarios), figsize=(5.4 * len(scenarios), 6.2), sharey="row",
                             layout="constrained", squeeze=False)
    width = 0.2
    for i, scenario in enumerate(scenarios):
        for j, model in enumerate(MODELS):
            top, bottom = axes[0, 2 * i + j], axes[1, 2 * i + j]
            for n, (addition, color) in enumerate(COLORS.items()):
                shift = (n - 1.5) * width
                rows = [summary.loc[(scenario, "normal", b + addition, model)] for b in BASES]
                _bars(top, np.arange(len(BASES)) + shift, rows, width, color)
                rows = [online.loc[("recuperado_1h", scenario, p, "temporal" + addition, model)] for p in PACES]
                _bars(bottom, np.arange(len(PACES)) + shift, rows, width, color)
            top.set_xticks(range(len(BASES)), BASES, color=INK_SECONDARY, fontsize=8)
            bottom.set_xticks(range(len(PACES)), ["6 h", "1 h, lista\ncurta", "1 h, mesma\nlista"],
                              color=INK_SECONDARY, fontsize=8)
            top.set_title(f"{scenario}, {model_label(model)}", color=INK, fontsize=9, loc="left")
    axes[0, 0].set_ylabel("average precision", color=INK_SECONDARY, fontsize=9)
    axes[1, 0].set_ylabel("dinheiro retido (saque em 1 h)", color=INK_SECONDARY, fontsize=9)
    for ax in axes.flat:
        ax.grid(axis="y", color="#e5e4e0", lw=0.6)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(length=0)
        ax.set_ylim(0, 1)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in COLORS.values()]
    fig.legend(handles, ["conjunto original", "+ hora", "+ grupo", "+ hora e grupo"], loc="outside lower center",
               ncols=4, frameon=False, fontsize=8)
    fig.suptitle(f"Janelas de 1 hora e atributos de grupo: mês inteiro ({args.sementes} sementes, em cima) e ao longo "
                 f"do tempo ({args.sementes_online} sementes, atributos temporais)", color=INK, fontsize=10,
                 x=0.01, ha="left")
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)


def _bars(ax, x, rows, width, color) -> None:
    """Barras da média com o IC 95%."""
    mean = [r["mean"] for r in rows]
    error = [[max(0.0, r["mean"] - r["ic_inferior"]) for r in rows],
             [max(0.0, r["ic_superior"] - r["mean"]) for r in rows]]
    ax.bar(x, mean, width * 0.92, color=color, yerr=error, ecolor=INK_SECONDARY, error_kw={"lw": 0.8})


if __name__ == "__main__":
    main()
