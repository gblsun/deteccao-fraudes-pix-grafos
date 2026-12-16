"""H8 fora do gerador: os padrões de lavagem do AMLworld deixam a marca prevista, e os modelos os acham?

Repete ``testes_por_padrao.py`` num dataset que não fomos nós que geramos e que diz a tipologia de cada
tentativa de lavagem. A rede é uma só (o período inteiro), então não há repetição por semente: o tamanho
da amostra é o nº de contas de cada padrão. As hipóteses (``HYPOTHESES``) foram escritas antes de ver
qualquer resultado, a partir do desenho de cada tipologia.

Cada hipótese vale para uma **posição** (``pixfraud.external.pattern_positions``): no leque de entrada, o
centro é quem recebe; as pontas são contas comuns que fizeram um Pix.

1. **A marca existe?** Mann-Whitney unilateral com Holm por padrão e delta de Cliff (positivo = como
   previsto), contra duas referências:
   * ``legitimas``: uma amostra das contas sem lavagem;
   * ``mesmo_grau``: legítimas com grau de entrada e de saída quase iguais. É o controle difícil: diz se
     sobra alguma marca além de "tem muitos parceiros". As hipóteses de grau não são testadas aqui.
2. **A forma é mais comum que o acaso?** Modelo nulo com os mesmos graus, para ciclos curtos, caminhos
   paralelos e densidade entre as contas do padrão.
3. **Os modelos acham?** Recall no top-k (k = nº de contas com lavagem) por tipologia e teste
   hipergeométrico contra um sorteio, com os atributos ``completo``.

4. **E no tempo?** As marcas de ciclo e de caminhos paralelos contam o período inteiro. ``TIME_HYPOTHESES``
   repete as duas exigindo que os Pix estejam em ordem e caibam em 24 horas, a janela de
   ``padroes_no_tempo.py``, e em 72 horas, porque aqui uma lavagem dura dias. Sai em ``h8_tempo.csv``;
   ``--so-tempo`` roda só esta parte.

**O recorte importa.** As tentativas de lavagem usam várias moedas. Só com dólar (``amlworld_pix``), a
maioria fica partida e a forma some; por isso o padrão aqui é ACH e Wire em todas as moedas. As marcas
usadas são contagens, tempos e razões dentro da conta, que não dependem da moeda. O quanto de cada
tentativa sobrou sai em ``h8_recorte.csv``.

Saídas em reports/amlworld/results/ (com ``--nome`` no lugar de h8): h8_marcas.csv, h8_tempo.csv, h8_nulo.csv,
h8_modelos.csv, h8_contas.csv (nº de contas por tipologia e posição), h8_recorte.csv e h8_meta.json;
figura reports/amlworld/figures/h8_marcas.png.

Uso:
    python scripts/02_exploracao/testes_por_padrao_externo.py --dados data/external/amlworld_pix_moedas \\
        --padroes data/raw/amlworld/HI-Small_Patterns.txt
"""

import argparse
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import networkx as nx  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy import stats as sps  # noqa: E402
from scipy.spatial import cKDTree  # noqa: E402

from pixfraud.experiment import load_experiment_config, prepare, save_metadata  # noqa: E402
from pixfraud.external import laundering_keys, load_amlworld_patterns, pattern_positions  # noqa: E402
from pixfraud.features import FEATURE_SETS, tabular_features  # noqa: E402
from pixfraud.graph import build_graph  # noqa: E402
from pixfraud.models import DETECTORS  # noqa: E402
from pixfraud.patterns import cycles_through, parallel_paths  # noqa: E402
from pixfraud.simulation import load_dataset  # noqa: E402
from pixfraud.stats import null_model_tests, pattern_tests  # noqa: E402
from pixfraud.temporal import money_returns, temporal_features, windowed_parallel_paths  # noqa: E402
from pixfraud.visualization import INK, INK_SECONDARY, SURFACE  # noqa: E402

CYCLE_MAX_LEN = 5  # o mesmo de testes_por_padrao.py
PASSES = [("pass_through", "maior"), ("dwell_time_min", "menor")]
# (tipologia, posição) -> H1 de cada atributo
HYPOTHESES = {
    ("fan_in", "destino"): [("in_degree", "maior"), ("max_daily_in_degree", "maior")],
    ("fan_out", "origem"): [("out_degree", "maior")],
    ("gather_scatter", "meio"): [("in_degree", "maior"), ("out_degree", "maior"), *PASSES],
    ("scatter_gather", "origem"): [("out_degree", "maior"), ("caminhos_paralelos", "maior")],
    ("scatter_gather", "meio"): PASSES,
    ("cycle", "meio"): [("ciclos_curtos", "maior"), *PASSES],
    ("bipartite", "origem"): [("out_degree", "maior")],
    ("bipartite", "destino"): [("in_degree", "maior")],
    ("stack", "origem"): [("caminhos_paralelos", "maior")],
    ("stack", "meio"): PASSES,
    ("random", "meio"): PASSES,
}
TIME_WINDOWS = ["24h", "72h"]
# (tipologia, posição) -> marca no período inteiro e a mesma marca no tempo
TIME_HYPOTHESES = {
    ("cycle", "meio"): ("ciclos_curtos", "voltas"),
    ("scatter_gather", "origem"): ("caminhos_paralelos", "paralelos"),
    ("stack", "origem"): ("caminhos_paralelos", "paralelos"),
}
DEGREE = {"in_degree", "out_degree", "max_daily_in_degree"}
MODELS = ["isolation_forest", "pca", "ecod", "knn", "dbscan"]


def main() -> None:
    """Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo)."""
    parser = argparse.ArgumentParser(description="Testes por padrão de lavagem no AMLworld.")
    parser.add_argument("--config", default="configs/experimento.yaml")
    parser.add_argument("--dados", default="data/external/amlworld_pix_moedas")
    parser.add_argument("--padroes", default="data/raw/amlworld/HI-Small_Patterns.txt")
    parser.add_argument("--amostra-legitimas", type=int, default=2000)
    parser.add_argument("--vizinhas", type=int, default=5, help="legítimas de mesmo grau por conta do padrão")
    parser.add_argument("--amostras-nulas", type=int, default=50)
    parser.add_argument("--modelos", nargs="*", default=MODELS, choices=sorted(DETECTORS), help="vazio = pular")
    parser.add_argument("--so-tempo", action="store_true", help="só as marcas em 24 e 72 horas (parte 4)")
    parser.add_argument("--semente", type=int, default=42)
    parser.add_argument("--nome", default="h8", help="prefixo dos arquivos de saída")
    parser.add_argument("--saida", default="reports/amlworld")
    args = parser.parse_args()
    began = time.time()

    config = load_experiment_config(args.config)
    accounts, tx = load_dataset(args.dados)
    patterns = load_amlworld_patterns(args.padroes)
    positions = pattern_positions(patterns, tx)
    members = (positions.assign(padrao=positions["typology"] + "/" + positions["posicao"])
               [["account_id", "typology", "padrao"]].drop_duplicates())
    labels = accounts.set_index("account_id")["is_fraud"].astype(bool)
    graph = build_graph(tx, accounts["account_id"])
    results, figures = Path(args.saida) / "results", Path(args.saida) / "figures"
    results.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    timed = _time_marks(accounts, tx, graph, labels, members, args)
    timed.to_csv(results / f"{args.nome}_tempo.csv", index=False)
    print(timed[["referencia", "padrao", "atributo", "n padrão", "mediana padrão", "mediana referência",
                 "delta de Cliff", "p ajustado (Holm)"]].round(4).to_string(index=False), flush=True)
    if args.so_tempo:
        return
    (members.groupby(["typology", "padrao"])["account_id"].nunique().rename("contas").reset_index()
     .to_csv(results / f"{args.nome}_contas.csv", index=False))

    _kept(patterns, tx).to_csv(results / f"{args.nome}_recorte.csv", index=False)

    marks = _marks(accounts, tx, graph, labels, members, args)
    marks.to_csv(results / f"{args.nome}_marcas.csv", index=False)
    print(marks[["referencia", "padrao", "atributo", "n padrão", "mediana padrão", "mediana referência",
                 "delta de Cliff", "p ajustado (Holm)"]].round(3).to_string(index=False), flush=True)
    null = _null(graph, members, args)
    null.to_csv(results / f"{args.nome}_nulo.csv", index=False)
    print(null.round(3).to_string(index=False), f"\n{time.time() - began:.0f} s", flush=True)
    if args.modelos:
        found = _models(accounts, tx, config, members, args.modelos)
        found.to_csv(results / f"{args.nome}_modelos.csv", index=False)
        print(found.pivot(index="typology", columns="modelo", values="recall_top_k").round(3).to_string())
    save_metadata(results / f"{args.nome}_meta.json", config, dados=args.dados, padroes=args.padroes,
                  modelos=args.modelos,
                  hipoteses={"/".join(k): v for k, v in HYPOTHESES.items()}, amostras_nulas=args.amostras_nulas,
                  amostra_legitimas=args.amostra_legitimas, vizinhas=args.vizinhas, ciclo_max=CYCLE_MAX_LEN,
                  semente=args.semente, duracao_s=round(time.time() - began))
    _plot(marks, figures / f"{args.nome}_marcas.png")


def _kept(patterns: pd.DataFrame, tx: pd.DataFrame) -> pd.DataFrame:
    """Quanto de cada tipologia sobrou no recorte: transações e tentativas inteiras."""
    keys = ["timestamp", "sender", "receiver", "amount"]
    inside = patterns.merge(laundering_keys(tx), on=keys, how="left", indicator=True)
    attempts = (inside.assign(ficou=inside["_merge"].eq("both")).groupby(["typology", "attempt"])["ficou"]
                .agg(transacoes="size", no_recorte="sum").reset_index())
    attempts["inteira"] = attempts["transacoes"] == attempts["no_recorte"]
    return (attempts.groupby("typology").agg(tentativas=("attempt", "size"), transacoes=("transacoes", "sum"),
                                             no_recorte=("no_recorte", "sum"), inteiras=("inteira", "sum"))
            .reset_index())


def _marks(accounts, tx, graph, labels, members, args) -> pd.DataFrame:
    """Mann-Whitney de cada hipótese, contra a amostra de legítimas e contra as de mesmo grau."""
    features = tabular_features(tx, accounts).join(temporal_features(tx, accounts))
    features["in_degree"] = pd.Series(dict(graph.in_degree()))
    features["out_degree"] = pd.Series(dict(graph.out_degree()))
    features = features.fillna(0.0)
    sample, twins = _references(features, labels, members, args)
    nodes = sample.union(pd.Index(members["account_id"].unique()))
    for ids in twins.values():
        nodes = nodes.union(ids)
    table = features.loc[nodes].copy()
    table["ciclos_curtos"] = cycles_through(graph, nodes, CYCLE_MAX_LEN)
    table["caminhos_paralelos"] = parallel_paths(graph, nodes)

    tests = []
    for (typology, position), hypotheses in HYPOTHESES.items():
        pattern = f"{typology}/{position}"
        tests.append(pattern_tests(table, members, pd.Series(True, index=sample), {pattern: hypotheses})
                     .assign(referencia="legitimas"))
        beyond_degree = [h for h in hypotheses if h[0] not in DEGREE]
        if beyond_degree and pattern in twins:
            tests.append(pattern_tests(table, members, pd.Series(True, index=twins[pattern]),
                                       {pattern: beyond_degree}).assign(referencia="mesmo_grau"))
    return pd.concat(tests, ignore_index=True)


def _time_marks(accounts, tx, graph, labels, members, args) -> pd.DataFrame:
    """Ciclo e caminhos paralelos no período inteiro e nas janelas de ``TIME_WINDOWS``, contra as duas referências."""
    features = pd.DataFrame({"in_degree": dict(graph.in_degree()), "out_degree": dict(graph.out_degree())})
    features = features.reindex(accounts["account_id"]).fillna(0.0)
    sample, twins = _references(features, labels, members, args)
    tests = []
    for (typology, position), (whole, timed) in TIME_HYPOTHESES.items():
        pattern = f"{typology}/{position}"
        if pattern not in twins:
            continue
        nodes = sample.union(twins[pattern]).union(pd.Index(members.loc[members["padrao"] == pattern, "account_id"]))
        cycle = whole == "ciclos_curtos"
        table = pd.DataFrame(index=nodes)
        table[whole] = cycles_through(graph, nodes, CYCLE_MAX_LEN) if cycle else parallel_paths(graph, nodes)
        for window in TIME_WINDOWS:
            table[f"{timed}_{window}"] = (money_returns(tx, nodes, window, CYCLE_MAX_LEN) if cycle
                                          else windowed_parallel_paths(tx, nodes, window))
        hypotheses = {pattern: [(column, "maior") for column in table]}
        for reference, ids in (("legitimas", sample), ("mesmo_grau", twins[pattern])):
            tests.append(pattern_tests(table, members, pd.Series(True, index=ids), hypotheses)
                         .assign(referencia=reference))
    return pd.concat(tests, ignore_index=True)


def _references(features, labels, members, args) -> tuple[pd.Index, dict[str, pd.Index]]:
    """Uma amostra das legítimas e, para cada padrão, as legítimas de grau de entrada e de saída mais parecido."""
    rng = np.random.default_rng(args.semente)
    legit = labels.index[~labels]
    sample = pd.Index(rng.choice(legit, size=min(args.amostra_legitimas, len(legit)), replace=False))
    degrees = np.log1p(features[["in_degree", "out_degree"]].to_numpy(float))
    where = features.index.get_indexer(legit)
    # o ruído mínimo sorteia entre as legítimas de grau idêntico, em vez de repetir sempre as primeiras
    tree = cKDTree(degrees[where] + rng.normal(0, 1e-6, (len(where), 2)))
    twins = {}
    for pattern, ids in members.groupby("padrao")["account_id"]:
        _, nearest = tree.query(degrees[features.index.get_indexer(ids)], k=args.vizinhas)
        twins[pattern] = pd.Index(legit[np.unique(nearest)])
    return sample, twins


def _null(graph, members, args) -> pd.DataFrame:
    """As marcas de forma de cada tipologia contra redes sorteadas com os mesmos graus."""
    statistics = {}
    for typology, ids in members.groupby("typology")["account_id"]:
        ids = list(ids.unique())
        statistics[(typology, "densidade")] = lambda g, n=ids: nx.density(g.subgraph(n))
        statistics[(typology, "ciclos_curtos")] = lambda g, n=ids: cycles_through(g, n, CYCLE_MAX_LEN).sum()
        statistics[(typology, "caminhos_paralelos")] = lambda g, n=ids: parallel_paths(g, n).sum()
    results = null_model_tests(graph, statistics, n_samples=args.amostras_nulas, seed=args.semente)
    return pd.DataFrame([{"typology": t, "estatistica": s, **r} for (t, s), r in results.items()])


def _models(accounts, tx, config, members, models) -> pd.DataFrame:
    """Recall no top-k de cada tipologia, por modelo, contra um sorteio de k contas."""
    prepared = prepare(accounts, tx, config)
    k, total, rows = int(prepared.labels.sum()), len(prepared.labels), []
    for model in models:
        table = prepared.features[FEATURE_SETS["completo"]]
        scores = DETECTORS[model](table, **config["modelos"].get(model, {})).scores
        top = set(scores.nlargest(k).index)
        for typology, ids in members.groupby("typology")["account_id"]:
            ids = ids.unique()
            hits = sum(a in top for a in ids)
            rows.append({"modelo": model, "typology": typology, "contas": len(ids), "achadas": hits,
                         "recall_top_k": hits / len(ids), "k": k, "esperado_ao_acaso": k / total,
                         "p_hipergeometrico": float(sps.hypergeom.sf(hits - 1, total, len(ids), k))})
        print(f"{model} concluído", flush=True)
    return pd.DataFrame(rows)


def _plot(marks: pd.DataFrame, path: Path) -> None:
    """Delta de Cliff de cada hipótese contra as legítimas e contra as legítimas de mesmo grau."""
    wide = marks.pivot_table(index=["padrao", "atributo"], columns="referencia", values="delta de Cliff", sort=False)
    fig, ax = plt.subplots(figsize=(8.5, 0.32 * len(wide) + 1.4), layout="constrained")
    y = np.arange(len(wide))
    for column, color, marker, label in (("legitimas", "#c4661f", "o", "contra as legítimas"),
                                         ("mesmo_grau", "#7a5cc7", "D", "contra legítimas de mesmo grau")):
        if column in wide:
            ax.plot(wide[column], y, marker, color=color, ms=7, label=label)
    ax.axvline(0, color=INK_SECONDARY, lw=0.8, ls=":")
    ax.set_yticks(y, [f"{p}: {a}" for p, a in wide.index], color=INK_SECONDARY, fontsize=8)
    ax.invert_yaxis()
    ax.set_xlim(-1.05, 1.05)
    ax.set_xlabel("delta de Cliff (positivo = como previsto)", color=INK_SECONDARY)
    ax.grid(axis="x", color="#e5e4e0", lw=0.6)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(length=0)
    fig.legend(loc="outside lower center", ncols=2, frameon=False, fontsize=8)
    ax.set_title("Marca prevista de cada tipologia no AMLworld", color=INK, fontsize=11, loc="left")
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)


if __name__ == "__main__":
    main()
