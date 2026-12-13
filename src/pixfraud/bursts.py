"""Atributos para achar a quadrilha cedo: rajadas de 1 hora e o grupo de vizinhos suspeitos.

* ``burst_table``: para cada Pix, quantos pagadores diferentes, e quantos pagadores **novos**, a conta que
  recebe teve na última hora. Só olha para trás, então vale para qualquer ponto de corte;
* ``burst_features``: o resumo por conta (``BURST_FEATURES``);
* ``group_features``: o que há em volta da conta entre as mais suspeitas (``GROUP_FEATURES``). As formas de
  quadrilha são marcas do grupo, e não de uma conta sozinha (docs/testes-por-padrao.md). Precisa de um
  primeiro escore, de qualquer detector, para dizer quem é suspeito.
"""

from __future__ import annotations

import networkx as nx
import numpy as np
import pandas as pd

from pixfraud.communities import undirected_simple
from pixfraud.patterns import cycles_through

BURST_FEATURES = ["max_hourly_payers", "max_hourly_new_payers", "new_payer_ratio"]
GROUP_FEATURES = ["suspicious_neighbors", "suspicious_share", "suspicious_links", "suspicious_cycles"]
CYCLE_MAX_LEN = 4


def burst_table(transactions: pd.DataFrame, window: str = "1h") -> pd.DataFrame:
    """Para cada Pix, o que a conta que recebe viu na janela que termina nele (inclusive).

    Colunas: ``receiver``, ``timestamp``, ``pagadores`` (pagadores distintos na janela), ``novo`` (é o primeiro
    Pix desse pagador para essa conta) e ``novos`` (pagadores novos na janela). Mesmo índice das transações.
    """
    tx = transactions.sort_values("timestamp", kind="stable")
    result = tx[["receiver", "timestamp"]].copy()
    result["novo"] = ~tx.duplicated(["sender", "receiver"])
    span = pd.Timedelta(window).to_timedelta64()
    payers, fresh = np.zeros(len(tx), dtype=int), np.zeros(len(tx), dtype=int)
    times, senders, new = tx["timestamp"].to_numpy(), tx["sender"].to_numpy(), result["novo"].to_numpy()
    for rows in tx.groupby("receiver", sort=False).indices.values():
        start, inside, n_new = 0, {}, 0
        for i in rows:
            inside[senders[i]] = inside.get(senders[i], 0) + 1
            n_new += new[i]
            while times[i] - times[rows[start]] > span:
                old = rows[start]
                inside[senders[old]] -= 1
                if not inside[senders[old]]:
                    del inside[senders[old]]
                n_new -= new[old]
                start += 1
            payers[i], fresh[i] = len(inside), n_new
    result["pagadores"], result["novos"] = payers, fresh
    return result


def burst_features(bursts: pd.DataFrame, accounts: pd.Index, until: pd.Timestamp | None = None) -> pd.DataFrame:
    """``BURST_FEATURES`` de cada conta, só com os Pix anteriores a ``until`` (``None`` = todos).

    ``new_payer_ratio`` é a fração dos Pix recebidos que é o primeiro daquele pagador. Quem nunca recebeu
    fica com 0 nos três.
    """
    if until is not None:
        bursts = bursts[bursts["timestamp"] < until]
    table = bursts.groupby("receiver").agg(max_hourly_payers=("pagadores", "max"),
                                           max_hourly_new_payers=("novos", "max"), new_payer_ratio=("novo", "mean"))
    return table.reindex(accounts).fillna(0.0)[BURST_FEATURES]


def group_features(graph: nx.DiGraph, scores: pd.Series, fraction: float = 0.05) -> pd.DataFrame:
    """``GROUP_FEATURES`` de cada conta, com as ``fraction`` contas de maior escore como suspeitas.

    * ``suspicious_neighbors`` e ``suspicious_share``: nº e fração dos vizinhos que são suspeitos;
    * ``suspicious_links``: nº de ligações entre esses vizinhos (a densidade do grupo em volta da conta);
    * ``suspicious_cycles``: ciclos de 3 a ``CYCLE_MAX_LEN`` contas que passam por ela, só entre suspeitas.
    """
    simple = undirected_simple(graph)
    suspects = set(scores.nlargest(max(1, round(fraction * len(scores)))).index)
    close = {v: suspects.intersection(simple[v]) for v in suspects if v in simple}  # suspeitas ligadas entre si
    rows = {}
    for account in scores.index:
        around = suspects.intersection(simple[account]) if account in simple else set()
        links = sum(len(close[v] & around) for v in around) // 2
        rows[account] = (len(around), len(around) / simple.degree(account) if around else 0.0, links)
    table = pd.DataFrame.from_dict(rows, orient="index", columns=GROUP_FEATURES[:3], dtype=float)
    inside = graph.subgraph(suspects)
    table["suspicious_cycles"] = cycles_through(inside, [a for a in scores.index if a in inside], CYCLE_MAX_LEN)
    return table.reindex(scores.index).fillna(0.0)
