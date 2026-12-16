"""Testes de `pixfraud.temporal`: caminhos que respeitam a ordem dos Pix."""

from pathlib import Path

import networkx as nx
import pandas as pd
import pytest

from pixfraud.graph import build_graph
from pixfraud.temporal import (
    dwell_time,
    money_returns,
    strangers_then_out,
    temporal_features,
    temporal_reachability,
    temporal_trail,
    temporal_trail_transactions,
    windowed_in_degree,
    windowed_parallel_paths,
)

DADOS = Path(__file__).parents[1] / "estudos" / "dados"


@pytest.fixture(scope="module")
def tx():
    return pd.read_csv(DADOS / "exemplo_transacoes.csv", parse_dates=["timestamp"])


def test_backward_reachability_respects_time(tx):
    # davi e elisa alcançam conta_x no grafo estático, mas só por Pix fora de ordem
    static = nx.ancestors(build_graph(tx), "conta_x")
    temporal = temporal_reachability(tx, "conta_x", direction="backward")
    assert {"davi", "elisa"} <= static
    assert set(temporal.index) == {"ana", "bruno", "carla", "fabio"}
    assert temporal["bruno"] == pd.Timestamp("2026-03-02 19:40")


def test_forward_reachability_gives_earliest_arrival(tx):
    arrival = temporal_reachability(tx, "ana", direction="forward")
    assert arrival["conta_z"] == pd.Timestamp("2026-03-06 11:02")
    assert "elisa" in nx.descendants(build_graph(tx), "ana")
    assert "elisa" not in arrival.index  # davi -> elisa acontece antes de o dinheiro chegar em davi


def test_trail_with_max_delay_and_hops(tx):
    slow = temporal_trail_transactions(tx, "carla", max_delay="1h")
    assert "conta_y" not in set(slow["receiver"])  # conta_x só repassa 8h depois
    fast = temporal_trail(tx, "carla", max_delay="12h")
    assert fast.has_edge("conta_x", "conta_y") and fast.has_edge("conta_y", "conta_z")
    one_hop = temporal_trail_transactions(tx, "carla", max_hops=1)
    assert set(one_hop["sender"]) == {"carla"}
    with pytest.raises(ValueError):
        temporal_reachability(tx, "ana", direction="sideways")


def test_dwell_time_and_windows(tx):
    dwell = dwell_time(tx)
    assert dwell["conta_x"] == pytest.approx(499.0)  # esperas de 506, 499 e 35 minutos
    assert dwell["conta_y"] == pytest.approx(22.0)
    assert "conta_z" not in dwell.index  # nunca repassa
    windows = windowed_in_degree(tx)
    assert windows.loc[pd.Timestamp("2026-03-03"), "padaria"] == 2


def test_temporal_features(tx):
    accounts = pd.DataFrame({"account_id": sorted(set(tx["sender"]) | set(tx["receiver"]))})
    features = temporal_features(tx, accounts)
    span = (tx["timestamp"].max() - tx["timestamp"].min()).total_seconds() / 60
    assert features.loc["conta_z", "dwell_time_min"] == pytest.approx(span)
    assert features.loc["conta_x", "max_daily_in_degree"] == 2
    assert list(features.columns) == ["dwell_time_min", "max_daily_in_degree"]


def _pix(*rows):
    """Tabela de Pix a partir de (hora, quem paga, quem recebe[, valor])."""
    return pd.DataFrame([{"timestamp": pd.Timestamp("2026-01-01") + pd.Timedelta(hours=r[0]), "sender": r[1],
                          "receiver": r[2], "amount": r[3] if len(r) > 3 else 10.0} for r in rows])


def test_money_returns_needs_order_window_and_three_accounts():
    in_order = _pix((1, "a", "b"), (2, "b", "c"), (3, "c", "a"))
    assert money_returns(in_order, ["a", "b", "c"]).to_dict() == {"a": 1, "b": 0, "c": 0}
    assert money_returns(_pix((3, "a", "b"), (2, "b", "c"), (1, "c", "a")), ["a"])["a"] == 0  # fora de ordem
    slow = _pix((1, "a", "b"), (2, "b", "c"), (30, "c", "a"))
    assert money_returns(slow, ["a"])["a"] == 0 and money_returns(slow, ["a"], window="48h")["a"] == 1
    assert money_returns(_pix((1, "a", "b"), (2, "b", "a")), ["a"])["a"] == 0  # devolução direta
    assert money_returns(_pix((1, "a", "b"), (2, "b", "c"), (3, "c", "b"), (4, "b", "a")), ["a"])["a"] == 0
    long = _pix((1, "a", "b"), (2, "b", "c"), (3, "c", "d"), (4, "d", "a"))
    assert money_returns(long, ["a"], max_len=3)["a"] == 0 and money_returns(long, ["a"], max_len=4)["a"] == 1


def test_windowed_parallel_paths_counts_middle_accounts_in_time():
    tx = _pix((1, "a", "x"), (2, "a", "y"), (3, "x", "z"), (4, "y", "z"), (5, "a", "w"), (40, "w", "z"))
    assert windowed_parallel_paths(tx, ["a", "x"]).to_dict() == {"a": 2, "x": 0}  # w só entrega no dia seguinte
    assert windowed_parallel_paths(tx, ["a"], window="72h")["a"] == 3
    assert windowed_parallel_paths(_pix((5, "a", "x"), (3, "x", "z")), ["a"])["a"] == 0  # entregou antes de receber


def test_strangers_then_out_needs_new_payers_and_a_quick_exit():
    scam = _pix((1.0, "v1", "m", 100), (1.5, "v2", "m", 200), (2, "m", "c", 250))
    assert strangers_then_out(scam, ["m", "c"]).to_dict() == {"m": 250, "c": 0}
    assert strangers_then_out(_pix((1, "v1", "m", 100), (20, "m", "c", 90)), ["m"])["m"] == 0  # saiu tarde
    friend = _pix((1, "v1", "m", 5), (50, "v1", "m", 100), (51, "m", "c", 90))
    assert strangers_then_out(friend, ["m"])["m"] == 0  # só o primeiro Pix é de um estranho
