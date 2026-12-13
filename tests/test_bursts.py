"""Testes de `pixfraud.bursts`: rajadas e vizinhos suspeitos calculados à mão."""

import pandas as pd

from pixfraud.bursts import burst_features, burst_table, group_features
from pixfraud.graph import build_graph


def _tx(rows):
    tx = pd.DataFrame(rows, columns=["sender", "receiver", "hora"])
    return tx.assign(timestamp=pd.Timestamp("2026-01-01") + pd.to_timedelta(tx["hora"], unit="min"), amount=10.0)


def test_burst_counts_distinct_and_new_payers():
    tx = _tx([("a", "x", 0), ("b", "x", 30), ("a", "x", 50), ("c", "x", 85), ("a", "x", 500), ("x", "y", 60)])
    bursts = burst_table(tx)
    # aos 85 min, a janela vai dos 25 aos 85: b (novo), a (já tinha pago aos 0) e c (novo)
    assert bursts.loc[[0, 1, 2, 3, 4], "pagadores"].tolist() == [1, 2, 2, 3, 1]
    assert bursts.loc[[0, 1, 2, 3, 4], "novos"].tolist() == [1, 2, 2, 2, 0]
    table = burst_features(bursts, pd.Index(["x", "y", "a"]))
    assert table.loc["x"].tolist() == [3, 2, 0.6]
    assert table.loc["a"].tolist() == [0, 0, 0]  # nunca recebeu


def test_burst_features_do_not_see_the_future():
    tx = _tx([("a", "x", 0), ("b", "x", 30), ("c", "x", 40)])
    cut = pd.Timestamp("2026-01-01 00:35")
    early = burst_features(burst_table(tx), pd.Index(["x"]), until=cut)
    assert early.equals(burst_features(burst_table(tx[tx["timestamp"] < cut]), pd.Index(["x"])))
    assert early.loc["x", "max_hourly_payers"] == 2


def test_group_features_by_hand():
    # x, y e z suspeitas formam um ciclo; w é vizinha de x e não é suspeita
    tx = _tx([("x", "y", 0), ("y", "z", 1), ("z", "x", 2), ("w", "x", 3)])
    scores = pd.Series({"x": 3.0, "y": 2.9, "z": 2.8, "w": 0.1})
    table = group_features(build_graph(tx), scores, fraction=0.75)
    assert table.loc["x"].tolist() == [2, 2 / 3, 1, 1]
    assert table.loc["w"].tolist() == [1, 1, 0, 0]
