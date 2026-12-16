"""Grafos temporais: caminhos que respeitam a ordem cronológica dos Pix.

No grafo agregado, "existe caminho de A até B" não garante que o dinheiro de A
possa ter chegado a B: os Pix do caminho precisam acontecer em ordem. Aqui as
funções trabalham direto sobre a tabela de transações (colunas ``sender``,
``receiver``, ``amount`` e ``timestamp``).
"""

from __future__ import annotations

from bisect import bisect_right
from collections.abc import Iterable

import networkx as nx
import numpy as np
import pandas as pd

from pixfraud.graph import build_graph

DIRECTIONS = ("forward", "backward")


def temporal_reachability(
    transactions: pd.DataFrame,
    account,
    direction: str = "forward",
    start: pd.Timestamp | str | None = None,
    end: pd.Timestamp | str | None = None,
) -> pd.Series:
    """Contas ligadas a ``account`` por caminhos temporais.

    * ``direction="forward"`` (*earliest arrival*): para onde o dinheiro de
      ``account``, disponível a partir de ``start``, pode ter chegado. O valor
      de cada conta é o primeiro instante em que o dinheiro pode chegar a ela.
    * ``direction="backward"`` (*latest departure*): de onde pode ter vindo o
      dinheiro que estava em ``account`` até ``end``. O valor de cada conta é o
      último instante em que ela ainda pode enviar dinheiro que chegue a
      ``account`` a tempo.

    Uma única passada pelos Pix em ordem cronológica (ou inversa) resolve o
    problema: O(m log m) por causa da ordenação.
    """
    _check_direction(direction)
    tx = transactions[["sender", "receiver", "timestamp"]]
    if direction == "forward":
        best = {account: pd.Timestamp(start) if start is not None else pd.Timestamp.min}
        for u, v, t in tx.sort_values("timestamp", kind="stable").itertuples(index=False):
            if u in best and t >= best[u] and t < best.get(v, pd.Timestamp.max):
                best[v] = t
    else:
        best = {account: pd.Timestamp(end) if end is not None else pd.Timestamp.max}
        for u, v, t in tx.sort_values("timestamp", ascending=False, kind="stable").itertuples(index=False):
            if v in best and t <= best[v] and t > best.get(u, pd.Timestamp.min):
                best[u] = t
    best.pop(account)
    return pd.Series(best, name="first_arrival" if direction == "forward" else "last_departure").sort_values()


def temporal_trail_transactions(
    transactions: pd.DataFrame,
    account,
    direction: str = "forward",
    max_hops: int | None = None,
    max_delay: pd.Timedelta | str | None = None,
    start: pd.Timestamp | str | None = None,
    end: pd.Timestamp | str | None = None,
) -> pd.DataFrame:
    """Os Pix que formam caminhos temporais a partir de ``account`` (ou até ela).

    Além da ordem cronológica, dá para limitar o número de saltos
    (``max_hops``) e o tempo máximo que o dinheiro fica parado em cada conta
    intermediária (``max_delay``, ex.: ``"2h"``). Isso é útil para seguir
    repasses rápidos, típicos de contas laranja.
    """
    _check_direction(direction)
    delay = pd.Timedelta(max_delay) if max_delay is not None else None
    hops_limit = max_hops if max_hops is not None else float("inf")
    forward = direction == "forward"
    ordered = transactions.sort_values("timestamp", ascending=forward, kind="stable")

    # Para cada conta alcançada: lista de (instante, saltos) em que o dinheiro
    # chega a ela (forward) ou precisa sair dela (backward).
    origin = pd.Timestamp(start if forward else end) if (start if forward else end) is not None else None
    events: dict = {account: [(origin, 0)]}
    used = []
    for row in ordered.itertuples():
        here, there = (row.sender, row.receiver) if forward else (row.receiver, row.sender)
        if here not in events:
            continue
        t = row.timestamp
        hops = _best_hops(events[here], t, forward, delay, is_origin=here == account)
        if hops is None or hops >= hops_limit:
            continue
        used.append(row.Index)
        events.setdefault(there, []).append((t, hops + 1))
    return transactions.loc[used].sort_values("timestamp")


def temporal_trail(transactions: pd.DataFrame, account, **kwargs) -> nx.DiGraph:
    """Grafo (agregado) dos Pix de ``temporal_trail_transactions``; aceita os mesmos parâmetros."""
    return build_graph(temporal_trail_transactions(transactions, account, **kwargs))


def dwell_time(transactions: pd.DataFrame) -> pd.Series:
    """Tempo de permanência do dinheiro, em minutos, por conta.

    Para cada Pix recebido, mede quanto tempo a conta leva até fazer o próximo
    Pix de saída; o resultado é a mediana dessas esperas. Contas laranja
    repassam em minutos; pessoas comuns, em horas ou dias. Contas que nunca
    enviam depois de receber ficam de fora do resultado.
    """
    incoming = transactions[["receiver", "timestamp"]].rename(columns={"receiver": "account"})
    outgoing = transactions[["sender", "timestamp"]].rename(columns={"sender": "account", "timestamp": "out_time"})
    merged = pd.merge_asof(
        incoming.sort_values("timestamp"),
        outgoing.sort_values("out_time"),
        left_on="timestamp",
        right_on="out_time",
        by="account",
        direction="forward",
    )
    minutes = (merged["out_time"] - merged["timestamp"]).dt.total_seconds() / 60
    return minutes.groupby(merged["account"]).median().dropna().rename("dwell_time_min")


def windowed_in_degree(transactions: pd.DataFrame, freq: str = "1D") -> pd.DataFrame:
    """Grau de entrada por janela de tempo: linhas = janelas, colunas = contas.

    Cada célula é o número de pagadores distintos da conta naquela janela
    (``freq`` no formato do pandas: ``"1D"``, ``"6h"``, ``"7D"``...).
    """
    window = transactions["timestamp"].dt.floor(freq)
    counts = transactions.groupby([window, "receiver"])["sender"].nunique()
    return counts.unstack(fill_value=0)


def temporal_features(transactions: pd.DataFrame, accounts: pd.DataFrame, freq: str = "1D") -> pd.DataFrame:
    """Atributos temporais por conta: ``dwell_time_min`` e ``max_daily_in_degree``.

    Contas que nunca repassam recebem como tempo de permanência a duração
    total do período, o maior valor possível.
    """
    span = (transactions["timestamp"].max() - transactions["timestamp"].min()).total_seconds() / 60
    windows = windowed_in_degree(transactions, freq)
    df = pd.DataFrame(index=pd.Index(accounts["account_id"], name="account_id"))
    df["dwell_time_min"] = dwell_time(transactions).reindex(df.index).fillna(span)
    df["max_daily_in_degree"] = windows.max().reindex(df.index).fillna(0)
    return df


def money_returns(transactions: pd.DataFrame, accounts: Iterable, window: str = "24h", max_len: int = 5) -> pd.Series:
    """Quantos Pix enviados por cada conta voltam a ela por um ciclo de 3 a ``max_len`` contas dentro de ``window``.

    É a versão no tempo de ``patterns.cycles_through``: ali basta os Pix existirem em algum dia do mês; aqui
    cada um precisa acontecer depois do anterior, e a volta se fecha em ``window``. A devolução direta (A paga
    B, B paga A) não conta. O caminho mais cedo até cada conta basta: um caminho que passa duas vezes pela
    mesma conta sempre pode ser encurtado.
    """
    sent, span = _sent_by(transactions), pd.Timedelta(window).value
    returns = {}
    for account in accounts:
        times, receivers = sent.get(account, ((), ()))
        returns[account] = sum(_comes_back(sent, account, first, t, t + span, max_len)
                               for t, first in zip(times, receivers) if first != account)
    return pd.Series(returns, name="voltas_24h", dtype=float)


def _comes_back(sent, account, first, start, end, max_len) -> bool:
    """O dinheiro que saiu para ``first`` em ``start`` pode ter voltado a ``account`` até ``end``, sem devolução?"""
    arrival, frontier = {first: start}, [first]
    for hop in range(2, max_len + 1):
        reached = {}
        for node in frontier:
            times, receivers = sent.get(node, ((), ()))
            for i in range(bisect_right(times, arrival[node]), bisect_right(times, end)):
                target, t = receivers[i], times[i]
                if target == account:
                    if hop >= 3 and node != first:
                        return True
                elif t < arrival.get(target, end + 1):
                    if t < reached.get(target, end + 1):
                        reached[target] = t
        arrival.update(reached)
        frontier = list(reached)
    return False


def windowed_parallel_paths(transactions: pd.DataFrame, accounts: Iterable, window: str = "24h") -> pd.Series:
    """Maior nº de intermediários por onde o dinheiro de cada conta chega a um mesmo destino dentro de ``window``.

    É a versão no tempo de ``patterns.parallel_paths``: ``u -> v`` e depois ``v -> w``, tudo dentro da janela
    que começa num Pix de ``u``.
    """
    sent, span = _sent_by(transactions), pd.Timedelta(window).value
    widest = {}
    for account in accounts:
        times, receivers = sent.get(account, ((), ()))
        best = 0
        for i, start in enumerate(times):
            middle: dict = {}  # destino -> intermediários que já entregaram a ele
            for j in range(i, bisect_right(times, start + span)):
                v = receivers[j]
                out_times, targets = sent.get(v, ((), ()))
                for k in range(bisect_right(out_times, times[j]), bisect_right(out_times, start + span)):
                    if targets[k] not in (account, v):
                        middle.setdefault(targets[k], set()).add(v)
            best = max(best, max(map(len, middle.values()), default=0))
        widest[account] = best
    return pd.Series(widest, name="paralelos_24h", dtype=float)


def strangers_then_out(transactions: pd.DataFrame, accounts: Iterable, gather: str = "1h",
                       out: str = "6h") -> pd.Series:
    """Maior valor que a conta recebe de pagadores **novos** em ``gather`` e manda embora nas ``out`` seguintes.

    É a marca do golpe, e não só a de receber de muita gente (que todo comércio tem): estranhos pagam e o
    dinheiro sai logo. Conta o menor entre o que entrou dos novos e o que saiu, em reais.
    """
    tx = transactions.sort_values("timestamp", kind="stable")
    fresh = tx[~tx.duplicated(["sender", "receiver"])]
    wanted = set(accounts)
    incoming = fresh[fresh["receiver"].isin(wanted)].groupby("receiver")
    outgoing = dict(list(tx[tx["sender"].isin(wanted)].groupby("sender")[["timestamp", "amount"]]))
    gather_ns, out_ns = pd.Timedelta(gather).to_timedelta64(), pd.Timedelta(out).to_timedelta64()
    result = dict.fromkeys(accounts, 0.0)
    for account, rows in incoming:
        if account not in outgoing:
            continue
        t, total = rows["timestamp"].to_numpy(), np.concatenate([[0.0], rows["amount"].cumsum().to_numpy()])
        t_out = outgoing[account]["timestamp"].to_numpy()
        total_out = np.concatenate([[0.0], outgoing[account]["amount"].cumsum().to_numpy()])
        received = total[1:] - total[np.searchsorted(t, t - gather_ns, side="left")]
        first = np.searchsorted(t, t - gather_ns, side="left")  # 1º Pix de cada rajada
        left = np.searchsorted(t_out, t[first], side="right")
        gone = total_out[np.searchsorted(t_out, t + out_ns, side="right")] - total_out[left]
        result[account] = float(np.minimum(received, gone).max())
    return pd.Series(result, name="estranhos_e_sai", dtype=float)


def _sent_by(transactions: pd.DataFrame) -> dict:
    """Para cada conta, os instantes (ns) dos Pix que enviou, em ordem, e quem recebeu cada um."""
    tx = transactions.sort_values("timestamp", kind="stable")
    times = tx["timestamp"].astype("datetime64[ns]").astype("int64").to_numpy()
    receivers = tx["receiver"].to_numpy()
    return {a: (times[i].tolist(), receivers[i].tolist()) for a, i in tx.groupby("sender", sort=False).indices.items()}


def _best_hops(events, t, forward, delay, is_origin):
    """Menor nº de saltos entre os eventos compatíveis com um Pix no instante ``t``."""
    best = None
    for when, hops in events:
        if when is not None:
            gap = (t - when) if forward else (when - t)
            if gap < pd.Timedelta(0):
                continue
            if delay is not None and not is_origin and gap > delay:
                continue
        if best is None or hops < best:
            best = hops
    return best


def _check_direction(direction: str) -> None:
    """Erro se ``direction`` não for uma das direções aceitas."""
    if direction not in DIRECTIONS:
        raise ValueError(f"direction deve ser um de {DIRECTIONS}")
