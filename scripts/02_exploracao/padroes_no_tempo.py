"""H8 medido no tempo: a marca de cada padrão aparece quando os Pix precisam caber em 24 horas e em ordem?

Em ``testes_por_padrao.py``, as marcas de forma só denunciavam o grupo, e não a conta. Um motivo possível é a
medida: um ciclo conta mesmo que um Pix seja do dia 3 e o outro do dia 28, e pessoas comuns fecham muitos ciclos
assim num mês. Este script compara cada marca **antiga** com a mesma marca **no tempo**:

* ciclo: ``ciclos_curtos`` × ``voltas_24h`` (o dinheiro sai e volta em 24 horas);
* espalha-e-junta e bipartido: ``caminhos_paralelos`` × ``paralelos_24h``;
* golpe: ``max_daily_in_degree`` × ``estranhos_e_sai`` (recebe de pagadores novos numa hora e manda embora).

Duas referências: uma amostra das legítimas e um **controle difícil** (comércios para o golpe; legítimas com os
mesmos graus de entrada e saída para as formas).

**Critério, escrito antes de rodar:** a marca conta como confirmada se, contra as **duas** referências, o delta
de Cliff médio passar de 0,33 (efeito médio) e o p de Holm ficar abaixo de 0,05 em pelo menos 80% das redes.

As variantes mostram de que parâmetro o resultado depende: a estrutura sorteada de antes (``aleatorio``), a
mesma com as empresas pagando como no Pix real (``aleatorio_empresas``) e, nesta, repasses mais lentos.

Saídas em reports/02_exploracao/results/: padroes_tempo_execucoes.csv (um teste por linha),
padroes_tempo_resumo.csv (média das redes e o veredito) e padroes_tempo_meta.json; figura padroes_tempo.png.

Uso:
    python scripts/02_exploracao/padroes_no_tempo.py --sementes 20 --processos 8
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
from scipy.spatial import cKDTree  # noqa: E402

from pixfraud.experiment import load_experiment_config, load_scenarios, run_resumable, save_metadata  # noqa: E402
from pixfraud.graph import build_graph  # noqa: E402
from pixfraud.patterns import cycles_through, parallel_paths, pattern_members  # noqa: E402
from pixfraud.simulation import generate_dataset, load_config, with_overrides  # noqa: E402
from pixfraud.stats import pattern_tests  # noqa: E402
from pixfraud.temporal import (  # noqa: E402
    money_returns,
    strangers_then_out,
    windowed_in_degree,
    windowed_parallel_paths,
)
from pixfraud.visualization import INK, INK_SECONDARY, SURFACE  # noqa: E402

# padrão -> (marca antiga, marca no tempo)
MARKS = {"ciclo": ("ciclos_curtos", "voltas_24h"), "espalha_junta": ("caminhos_paralelos", "paralelos_24h"),
         "bipartido": ("caminhos_paralelos", "paralelos_24h"), "golpe": ("max_daily_in_degree", "estranhos_e_sai")}
CYCLE_MAX_LEN = 5
LEGIT_SAMPLE = 500
TWINS = 5  # legítimas de mesmo grau por conta do padrão
# variante -> (cenário, parâmetros trocados)
VARIANTS = {
    "aleatorio": ("aleatorio", {}),
    "empresas": ("aleatorio_empresas", {}),
    "empresas_repasse_6h": ("aleatorio_empresas", {"forward_delay_min": 360}),
    "empresas_repasse_24h": ("aleatorio_empresas", {"forward_delay_min": 1440}),
}
MIN_DELTA, ALPHA, MIN_SHARE = 0.33, 0.05, 0.8


def main() -> None:
    """Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo)."""
    parser = argparse.ArgumentParser(description="As marcas de H8 medidas em 24 horas.")
    parser.add_argument("--config", default="configs/experimento.yaml")
    parser.add_argument("--arquivo-cenarios", default="configs/cenarios_pix_real.yaml")
    parser.add_argument("--variantes", nargs="+", default=list(VARIANTS), choices=list(VARIANTS))
    parser.add_argument("--quadrilhas", type=int, default=10, help="nº médio por rede, como em testes_por_padrao.py")
    parser.add_argument("--sementes", type=int, default=20)
    parser.add_argument("--primeira-semente", type=int, default=3001, help="sementes não usadas em outro estudo")
    parser.add_argument("--processos", type=int, default=1)
    parser.add_argument("--saida", default="reports/02_exploracao")
    args = parser.parse_args()
    began = time.time()

    config, base = load_experiment_config(args.config), load_config(args.config)
    scenarios = load_scenarios(args.arquivo_cenarios)
    jobs = []
    for variant in args.variantes:
        scenario, changes = VARIANTS[variant]
        simulation = with_overrides(base, {**scenarios[scenario], **changes, "n_rings": args.quadrilhas})
        jobs += [(variant, replace(simulation, seed=args.primeira_semente + i)) for i in range(args.sementes)]
    tests = []
    for rows in run_resumable(one_network, jobs, Path(args.saida) / "logs" / "padroes_tempo", args.processos):
        tests += rows
        if rows:
            print(f"{rows[0]['variante']}: semente {rows[0]['semente']} ({time.time() - began:.0f} s)", flush=True)
    tests = pd.DataFrame(tests)
    summary = verdicts(tests)

    results, figures = Path(args.saida) / "results", Path(args.saida) / "figures"
    results.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    tests.to_csv(results / "padroes_tempo_execucoes.csv", index=False)
    summary.to_csv(results / "padroes_tempo_resumo.csv", index=False)
    save_metadata(results / "padroes_tempo_meta.json", config, variantes={v: VARIANTS[v][1] for v in args.variantes},
                  sementes=args.sementes, primeira_semente=args.primeira_semente, quadrilhas=args.quadrilhas,
                  marcas=MARKS, criterio={"delta": MIN_DELTA, "alfa": ALPHA, "fracao_das_redes": MIN_SHARE},
                  duracao_s=round(time.time() - began))
    print(summary.round(3).to_string(index=False))
    _plot(summary, figures / "padroes_tempo.png")


def one_network(variant: str, simulation) -> list[dict]:
    """Os testes de uma rede: cada marca, antiga e no tempo, contra as legítimas e contra o controle difícil."""
    accounts, tx = generate_dataset(simulation)
    info = accounts.set_index("account_id")
    graph = build_graph(tx, accounts["account_id"])
    members = pattern_members(accounts, tx)
    members = members[members["padrao"].isin(MARKS)]
    rng = np.random.default_rng(simulation.seed)
    legit = info.index[~info["is_fraud"].astype(bool)]
    sample = pd.Index(rng.choice(legit, size=min(LEGIT_SAMPLE, len(legit)), replace=False))
    degrees = pd.DataFrame({"entrada": dict(graph.in_degree()), "saida": dict(graph.out_degree())})
    points = np.log1p(degrees.loc[legit].to_numpy(float))
    tree = cKDTree(points + rng.normal(0, 1e-6, points.shape))  # o ruído desempata contas de grau igual
    controls = {}
    for pattern, ids in members.groupby("padrao")["account_id"]:
        _, nearest = tree.query(np.log1p(degrees.loc[ids].to_numpy(float)), k=TWINS)
        controls[pattern] = legit[np.unique(nearest)]
    controls["golpe"] = info.index[info["role"] == "comercio"]

    nodes = sample.union(pd.Index(members["account_id"].unique()))
    for ids in controls.values():
        nodes = nodes.union(ids)
    shaped = nodes.difference(controls["golpe"].difference(sample))  # formas não são testadas contra os comércios
    table = pd.DataFrame(index=nodes)
    table["ciclos_curtos"] = cycles_through(graph, shaped, CYCLE_MAX_LEN)
    table["caminhos_paralelos"] = parallel_paths(graph, shaped)
    table["voltas_24h"] = money_returns(tx, shaped, "24h", CYCLE_MAX_LEN)
    table["paralelos_24h"] = windowed_parallel_paths(tx, shaped, "24h")
    table["max_daily_in_degree"] = windowed_in_degree(tx[tx["receiver"].isin(nodes)]).max()
    table["estranhos_e_sai"] = strangers_then_out(tx, nodes)
    table = table.fillna(0.0)

    rows = []
    for pattern, marks in MARKS.items():
        hypotheses = {pattern: [(mark, "maior") for mark in marks]}
        for reference, ids in (("legitimas", sample), ("controle", controls.get(pattern, []))):
            tested = pattern_tests(table, members, pd.Series(True, index=ids), hypotheses)
            rows += tested.assign(variante=variant, semente=simulation.seed, referencia=reference,
                                  medida=["antiga", "no_tempo"][: len(tested)]).to_dict("records")
    return rows


def verdicts(tests: pd.DataFrame) -> pd.DataFrame:
    """Média das redes por marca e referência, e se a marca passa no critério contra as duas referências."""
    keys = ["variante", "padrao", "medida", "atributo"]
    table = (tests.assign(significativa=tests["p ajustado (Holm)"] < ALPHA)
             .groupby([*keys, "referencia"], sort=False)
             .agg(delta_medio=("delta de Cliff", "mean"), delta_desvio=("delta de Cliff", "std"),
                  significativas=("significativa", "mean"), redes=("semente", "nunique"),
                  contas_media=("n padrão", "mean")).reset_index())
    table["passa"] = (table["delta_medio"] > MIN_DELTA) & (table["significativas"] >= MIN_SHARE)
    both = table.groupby(keys)["passa"].transform("all") & (table.groupby(keys)["passa"].transform("size") == 2)
    return table.assign(confirmada=both)


def _plot(summary: pd.DataFrame, path: Path) -> None:
    """Delta de Cliff contra o controle difícil, marca antiga e no tempo, um painel por variante."""
    variants, patterns = list(dict.fromkeys(summary["variante"])), list(MARKS)
    fig, axes = plt.subplots(1, len(variants), figsize=(3.1 * len(variants) + 1, 3.4), sharey=True, sharex=True,
                             layout="constrained", squeeze=False)
    for ax, variant in zip(axes[0], variants):
        part = summary[(summary["variante"] == variant) & (summary["referencia"] == "controle")]
        for kind, color, marker, label in (("antiga", "#8a8a86", "o", "no mês inteiro (antes)"),
                                           ("no_tempo", "#c4661f", "D", "em ordem e em 24 horas (agora)")):
            values = part[part["medida"] == kind].set_index("padrao")["delta_medio"].reindex(patterns)
            ax.plot(values, range(len(patterns)), marker, color=color, ms=8, label=label)
        ax.axvline(0, color=INK_SECONDARY, lw=0.8)
        ax.axvline(MIN_DELTA, color=INK_SECONDARY, lw=0.8, ls=":")
        ax.set_title(variant.replace("_", " "), loc="left", color=INK, fontsize=10)
        ax.set_yticks(range(len(patterns)), [p.replace("_", "-") for p in patterns], color=INK_SECONDARY)
        ax.grid(axis="x", color="#e5e4e0", lw=0.6)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(length=0)
    axes[0][0].invert_yaxis()
    axes[0][0].set_xlim(-1.05, 1.05)
    fig.supxlabel("delta de Cliff contra o controle difícil (pontilhado: mínimo do critério, 0,33)",
                  color=INK_SECONDARY, fontsize=9)
    handles, labels = axes[0][0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside upper center", ncols=2, frameon=False, fontsize=9)
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)


if __name__ == "__main__":
    main()
