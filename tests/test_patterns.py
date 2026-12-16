"""Testes de `pixfraud.patterns`: formato dos padrões de fraude e injeção num grafo."""

import matplotlib

matplotlib.use("Agg")

import networkx as nx  # noqa: E402
import pandas as pd  # noqa: E402
import pytest  # noqa: E402

from pixfraud.graph import graph_from_edges  # noqa: E402
from pixfraud.patterns import (  # noqa: E402
    PATTERN_SCENARIOS,
    PATTERNS,
    _walk_cycles,
    chain,
    cycle,
    cycles_through,
    fraud_nodes,
    inject,
    mule_ring,
    parallel_paths,
    pattern_members,
    scatter_gather,
)
from pixfraud.simulation import FRAUD_ROLES, SimulationConfig, generate_dataset  # noqa: E402
from pixfraud.visualization import draw_graph, flow_layout, save_graph  # noqa: E402


@pytest.mark.parametrize("name", sorted(PATTERNS))
def test_patterns_are_well_formed(name):
    graph = PATTERNS[name]()
    assert nx.is_weakly_connected(graph)
    assert all("role" in data for _, data in graph.nodes(data=True))
    assert all(data["amount"] > 0 and data["count"] == 1 for *_, data in graph.edges(data=True))
    assert nx.is_directed_acyclic_graph(graph) == (name != "cycle")


def test_chain_loses_fee_at_each_hop():
    graph = chain(length=3, amount=1000, fee=0.1)
    assert [d["amount"] for *_, d in graph.edges(data=True)] == [1000.0, 900.0]
    assert nx.dag_longest_path_length(graph) == 2


def test_cycle_is_strongly_connected():
    assert nx.is_strongly_connected(cycle(5))


def test_mule_ring_money_reaches_collector():
    graph = mule_ring(n_victims=4, n_mules=2, chain_length=1)
    assert graph.in_degree("coletor") == 1
    assert all(nx.has_path(graph, f"vitima_{i}", "coletor") for i in range(4))


def test_inject_maps_victims_to_existing_accounts():
    background = graph_from_edges([(f"c{i}", f"c{(i + 1) % 20}", 10) for i in range(20)])
    result = inject(background, mule_ring(n_victims=3), prefix="q1", seed=0)
    assert background.number_of_nodes() == 20  # original intacto
    new = set(result) - set(background)
    assert new == {f"q1_{v}" for v in ["laranja_0", "laranja_1", "intermediario_0", "intermediario_1", "coletor"]}
    victims = [v for v, role in result.nodes(data="role") if role == "vitima"]
    assert len(victims) == 3 and set(victims) <= set(background)
    assert set(fraud_nodes(result)) == new
    assert nx.is_weakly_connected(result)
    with pytest.raises(ValueError):
        inject(result, mule_ring(), prefix="q1")


def test_flow_layout_and_exports(tmp_path):
    graph = mule_ring()
    pos = flow_layout(graph)
    assert pos["vitima_0"][0] < pos["laranja_0"][0] < pos["coletor"][0]
    with pytest.raises(ValueError):
        flow_layout(cycle())
    draw_graph(cycle(), layout="circular")
    for ext in ("png", "html", "gexf", "graphml"):
        assert save_graph(graph, tmp_path / f"anel.{ext}").stat().st_size > 0
    assert "vis-network" in (tmp_path / "anel.html").read_text(encoding="utf-8")


def test_cycles_through_skips_reciprocal_pairs():
    graph = cycle(length=4)
    graph.add_edges_from([("x", "y"), ("y", "x")])  # par recíproco: não conta
    counts = cycles_through(graph, list(graph), max_len=4)
    assert counts[[v for v in graph if v not in ("x", "y")]].eq(1).all()
    assert counts[["x", "y"]].eq(0).all()
    assert cycles_through(cycle(length=5), list(cycle(length=5)), max_len=4).eq(0).all()  # longo demais


def test_parallel_paths_finds_scatter_gather():
    graph = scatter_gather(n_middle=4)
    mule = next(v for v, r in graph.nodes(data="role") if r == "laranja")
    assert parallel_paths(graph, [mule])[mule] == 4


def test_pattern_members_reads_the_scenarios():
    cfg = SimulationConfig(n_people=300, n_merchants=10, n_days=5, n_rings=4, victims_per_ring=5,
                           collector_cashout=True, laundering_typologies=("cadeia", "ciclo", "espalha_junta"))
    accounts, transactions = generate_dataset(cfg)
    members = pattern_members(accounts, transactions)
    assert set(members["padrao"]) <= set(PATTERN_SCENARIOS)
    assert {"golpe", "saida"} <= set(members["padrao"])
    assert members["role"].isin(FRAUD_ROLES).all()
    roles = members.groupby("padrao")["role"].agg(set)
    assert roles["golpe"] == {"laranja"} and roles["saida"] == {"coletor"}
    assert isinstance(members, pd.DataFrame) and not members.duplicated().any()


@pytest.mark.parametrize("seed", range(6))
def test_fast_cycle_count_matches_the_walk(seed):
    graph = nx.gnp_random_graph(13, 0.15 + 0.06 * seed, seed=seed, directed=True)
    graph.add_edge(0, 0)  # laço não conta
    for max_len in (3, 4, 5):
        assert cycles_through(graph, graph, max_len).tolist() == _walk_cycles(graph, graph, max_len).tolist()
