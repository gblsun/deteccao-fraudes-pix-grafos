"""Padrões de fraude como pequenos grafos, para estudo e para injetar em redes maiores.

Cada função devolve um ``nx.DiGraph`` em que as arestas têm ``amount`` (valor)
e ``count`` (nº de Pix) e os vértices têm ``role``: ``vitima`` para contas
honestas que pagaram um golpe, ou um dos papéis de fraude (``laranja``,
``intermediario``, ``coletor``). Os formatos seguem os padrões clássicos de
lavagem de dinheiro (fan-in, fan-out, cadeia, ciclo, scatter-gather; ver
``altman2023realistic`` em ``docs/referencias.bib``).

O caminho inverso também está aqui: ``pattern_members`` diz que contas de um
dataset gerado participaram de cada padrão, e ``cycles_through`` e
``parallel_paths`` medem, conta por conta, a marca estrutural de dois deles
(ciclo e espalha-junta), para os testes de hipótese por padrão
(``docs/testes-por-padrao.md``).
"""

from __future__ import annotations

from collections.abc import Iterable

import networkx as nx
import numpy as np
import pandas as pd
from scipy import sparse

from pixfraud.simulation import FRAUD_ROLES

# Os padrões do gerador (coluna ``scenario`` das transações), agrupados como nos testes.
PATTERN_SCENARIOS = {
    "golpe": ("falso_suporte", "clonagem_whatsapp"),
    "repasse": ("repasse_laranja", "lavagem_em_cadeia"),
    "ciclo": ("ciclo",),
    "espalha_junta": ("espalha_junta",),
    "bipartido": ("bipartido",),
    "saida": ("saque", "saida_coletor"),
}
# Que ponta do Pix é a conta do padrão: no golpe, quem recebe (a laranja do fan-in);
# na saída, quem envia (a coletora); nos repasses, as duas pontas que são da quadrilha.
_PATTERN_SIDE = {"golpe": ("receiver",), "saida": ("sender",)}


def _add(graph: nx.DiGraph, u: str, v: str, amount: float) -> None:
    """Acrescenta um Pix ao padrão, com o valor arredondado em centavos."""
    graph.add_edge(u, v, amount=round(float(amount), 2), count=1)


def fan_in(n_sources: int = 5, amount: float = 500.0) -> nx.DiGraph:
    """Várias vítimas pagam a mesma conta laranja (muitos -> um)."""
    graph = nx.DiGraph()
    graph.add_node("laranja", role="laranja")
    for i in range(n_sources):
        graph.add_node(f"vitima_{i}", role="vitima")
        _add(graph, f"vitima_{i}", "laranja", amount)
    return graph


def fan_out(n_targets: int = 5, amount: float = 2500.0) -> nx.DiGraph:
    """Pulverização: a laranja divide o valor entre várias contas (um -> muitos)."""
    graph = nx.DiGraph()
    graph.add_node("laranja", role="laranja")
    for i in range(n_targets):
        graph.add_node(f"intermediario_{i}", role="intermediario")
        _add(graph, "laranja", f"intermediario_{i}", amount / n_targets)
    return graph


def chain(length: int = 4, amount: float = 1000.0, fee: float = 0.03) -> nx.DiGraph:
    """Lavagem em cadeia: laranja -> intermediários -> coletor, com comissão ``fee`` a cada salto.

    ``length`` é o número de contas na cadeia (no mínimo 2).
    """
    if length < 2:
        raise ValueError("a cadeia precisa de pelo menos 2 contas")
    names = ["laranja"] + [f"intermediario_{i}" for i in range(1, length - 1)] + ["coletor"]
    graph = nx.DiGraph()
    for name in names:
        graph.add_node(name, role=name.split("_")[0])
    for u, v in zip(names[:-1], names[1:]):
        _add(graph, u, v, amount)
        amount *= 1 - fee
    return graph


def cycle(length: int = 4, amount: float = 1000.0, fee: float = 0.0) -> nx.DiGraph:
    """Ciclo (*round-tripping*): o dinheiro passa por várias contas e volta à primeira."""
    if length < 2:
        raise ValueError("o ciclo precisa de pelo menos 2 contas")
    names = [f"intermediario_{i}" for i in range(length)]
    graph = nx.DiGraph()
    graph.add_nodes_from(names, role="intermediario")
    for u, v in zip(names, names[1:] + names[:1]):
        _add(graph, u, v, amount)
        amount *= 1 - fee
    return graph


def scatter_gather(n_middle: int = 4, amount: float = 1000.0, fee: float = 0.02) -> nx.DiGraph:
    """Espalha e junta: laranja -> vários intermediários -> coletor."""
    graph = nx.DiGraph()
    graph.add_node("laranja", role="laranja")
    graph.add_node("coletor", role="coletor")
    part = amount / n_middle
    for i in range(n_middle):
        middle = f"intermediario_{i}"
        graph.add_node(middle, role="intermediario")
        _add(graph, "laranja", middle, part)
        _add(graph, middle, "coletor", part * (1 - fee))
    return graph


def mule_ring(
    n_victims: int = 6,
    n_mules: int = 2,
    chain_length: int = 2,
    amount: float = 800.0,
    fee: float = 0.03,
) -> nx.DiGraph:
    """Quadrilha completa: vítimas -> laranjas -> cadeia de intermediários -> coletor.

    É o mesmo formato usado pelo gerador do dataset sintético. As vítimas são
    distribuídas entre as laranjas em rodízio.
    """
    graph = nx.DiGraph()
    mules = [f"laranja_{j}" for j in range(n_mules)]
    middle = [f"intermediario_{k}" for k in range(chain_length)]
    graph.add_nodes_from(mules, role="laranja")
    graph.add_nodes_from(middle, role="intermediario")
    graph.add_node("coletor", role="coletor")
    received = dict.fromkeys(mules, 0.0)
    for i in range(n_victims):
        victim, mule = f"vitima_{i}", mules[i % n_mules]
        graph.add_node(victim, role="vitima")
        _add(graph, victim, mule, amount)
        received[mule] += amount
    for mule, total in received.items():
        if total:
            _add(graph, mule, (middle or ["coletor"])[0], total * (1 - fee))
    path = middle + ["coletor"]
    total = sum(received.values()) * (1 - fee)
    for u, v in zip(path[:-1], path[1:]):
        total *= 1 - fee
        _add(graph, u, v, total)
    return graph


PATTERNS = {
    "fan_in": fan_in,
    "fan_out": fan_out,
    "chain": chain,
    "cycle": cycle,
    "scatter_gather": scatter_gather,
    "mule_ring": mule_ring,
}


def inject(
    graph: nx.DiGraph,
    pattern: nx.DiGraph,
    prefix: str = "padrao",
    camouflage: int = 2,
    seed: int | None = None,
) -> nx.DiGraph:
    """Copia ``pattern`` para dentro de ``graph`` e devolve o novo grafo (o original não muda).

    * vértices com papel ``vitima`` são associados a contas já existentes,
      sorteadas, que passam a ter ``role="vitima"``;
    * os demais viram contas novas, chamadas ``{prefix}_{nome no padrão}``;
    * cada conta nova faz ``camouflage`` Pix pequenos para contas existentes
      sorteadas, para não ficar isolada do resto da rede;
    * vértices do grafo original sem papel recebem ``role="normal"``.
    """
    rng = np.random.default_rng(seed)
    existing = list(graph.nodes)
    victims = [v for v, role in pattern.nodes(data="role") if role == "vitima"]
    if len(victims) > len(existing):
        raise ValueError("o grafo tem menos contas do que o padrão tem vítimas")

    result = graph.copy()
    for v in result:
        result.nodes[v].setdefault("role", "normal")
    chosen = rng.choice(len(existing), size=len(victims), replace=False)
    mapping = {v: existing[i] for v, i in zip(victims, chosen)}
    mapping |= {v: f"{prefix}_{v}" for v in pattern if v not in mapping}

    for v, data in pattern.nodes(data=True):
        if mapping[v] in result and data.get("role") != "vitima":
            raise ValueError(f"já existe uma conta chamada {mapping[v]!r}; use outro prefix")
        result.add_node(mapping[v], **data)
    for u, v, data in pattern.edges(data=True):
        _merge_edge(result, mapping[u], mapping[v], data["amount"], data.get("count", 1))
    for v in pattern:
        if pattern.nodes[v].get("role") != "vitima":
            for i in rng.choice(len(existing), size=min(camouflage, len(existing)), replace=False):
                _merge_edge(result, mapping[v], existing[i], round(float(rng.lognormal(4.0, 1.0)), 2), 1)
    return result


def fraud_nodes(graph: nx.Graph) -> list:
    """Vértices cujo ``role`` é um papel de fraude (laranja, intermediário ou coletor)."""
    return [v for v, role in graph.nodes(data="role") if role in FRAUD_ROLES]


def _merge_edge(graph: nx.DiGraph, u, v, amount: float, count: int) -> None:
    """Soma valor e contagem numa ligação que já existe, ou cria a ligação."""
    if graph.has_edge(u, v):
        graph[u][v]["amount"] = graph[u][v].get("amount", 0.0) + amount
        graph[u][v]["count"] = graph[u][v].get("count", 0) + count
    else:
        graph.add_edge(u, v, amount=amount, count=count)


def pattern_members(accounts: pd.DataFrame, transactions: pd.DataFrame) -> pd.DataFrame:
    """Contas da quadrilha que participaram de cada padrão: colunas ``account_id``, ``padrao`` e ``role``.

    Os padrões são os de ``PATTERN_SCENARIOS``, lidos da coluna ``scenario``
    das transações. Só entram contas com papel de fraude (as vítimas são
    contas legítimas). Uma conta pode estar em mais de um padrão: a mesma
    laranja recebe o golpe e faz o repasse.
    """
    roles = accounts.set_index("account_id")["role"]
    rows = []
    for name, scenarios in PATTERN_SCENARIOS.items():
        tx = transactions[transactions["scenario"].isin(scenarios)]
        sides = _PATTERN_SIDE.get(name, ("sender", "receiver"))
        ids = pd.unique(pd.concat([tx[side] for side in sides], ignore_index=True)) if len(tx) else []
        rows += [(a, name, roles[a]) for a in ids if roles.get(a) in FRAUD_ROLES]
    return pd.DataFrame(rows, columns=["account_id", "padrao", "role"])


def cycles_through(graph: nx.DiGraph, nodes: Iterable, max_len: int = 4) -> pd.Series:
    """Nº de ciclos dirigidos simples, de 3 a ``max_len`` contas, que passam por cada conta de ``nodes``.

    É a marca do *round-tripping*: o dinheiro sai e volta à mesma conta em
    poucos saltos. Pares recíprocos (A paga B, B paga A) ficam de fora, porque
    entre amigos são comuns e diriam pouco. Um ciclo com ``m`` contas de
    ``nodes`` conta uma vez para cada uma delas.

    Até 5 contas, conta com a matriz de adjacência (``_count_cycles``): percorrer
    os ciclos um a um explode quando há contas que pagam centenas de outras.
    """
    nodes = list(nodes)
    if 3 <= max_len <= 5 and nodes:
        return pd.Series(_count_cycles(graph, nodes, max_len), index=nodes, name="ciclos_curtos", dtype=float)
    return _walk_cycles(graph, nodes, max_len)


def _walk_cycles(graph: nx.DiGraph, nodes: Iterable, max_len: int) -> pd.Series:
    """``cycles_through`` por busca em profundidade, para qualquer ``max_len``."""
    counts = {}
    for start in nodes:
        found, stack = 0, [(start, iter(graph.successors(start)), 1)]
        on_path = {start}
        while stack:
            node, children, depth = stack[-1]
            child = next(children, None)
            if child is None:
                stack.pop()
                on_path.discard(node)
                continue
            if child == start:
                found += depth >= 3  # laço e par recíproco não contam
            elif child not in on_path and depth < max_len:
                on_path.add(child)
                stack.append((child, iter(graph.successors(child)), depth + 1))
        counts[start] = found
    return pd.Series(counts, name="ciclos_curtos", dtype=float)


def _count_cycles(graph: nx.DiGraph, nodes: list, max_len: int) -> list[int]:
    """Ciclos simples de 3 a ``max_len`` (no máximo 5) contas por cada conta, sem percorrê-los.

    Conta os passeios ``s -> a -> ... -> b -> s`` com produtos da matriz de adjacência e desconta os que
    repetem conta. Com ``o`` = quem ``s`` paga e ``i`` = quem paga ``s``, um passeio de 5 contas
    ``s a x y b`` só repete se ``a = y``, ``x = b`` ou ``a = b`` (as duas primeiras podem ocorrer juntas).
    """
    order = {v: n for n, v in enumerate(graph)}
    edges = np.array([(order[u], order[v]) for u, v in graph.edges() if u != v], dtype=int).reshape(-1, 2)
    size = len(order)
    out = sparse.csr_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])), shape=(size, size))
    back = out.T.tocsr()
    mutual = out.multiply(back).tocsr()
    pairs = np.asarray(mutual.sum(axis=1)).ravel()
    triangles: dict[int, float] = {}  # passeios a -> x -> y -> a, calculados só para quem precisa

    def row(matrix, n):
        """Linha ``n`` da matriz como vetor denso."""
        dense = np.zeros(size)
        start, end = matrix.indptr[n], matrix.indptr[n + 1]
        dense[matrix.indices[start:end]] = matrix.data[start:end]
        return dense

    counts = []
    for node in nodes:
        s = order[node]
        o, i = row(out, s), row(back, s)
        two = back @ o  # passeios s -> a -> .
        into = out @ i  # passeios . -> b -> s
        total = two @ i
        if max_len >= 4:
            pairs_s = pairs - row(mutual, s)
            x = two.copy()
            x[s] = 0
            three = back @ x
            total += three @ i - (o * i) @ pairs_s
        if max_len == 5:
            y = three.copy()
            y[s] = 0
            both = np.flatnonzero(o * i)
            for a in both:
                if a not in triangles:
                    triangles[a] = float((back @ (back @ _unit(size, a))) @ row(back, a))
            closed = sum(triangles[a] for a in both) - two[both].sum() - into[both].sum()
            total += (back @ y) @ i - (o * pairs_s) @ into - (i * pairs_s) @ two + o @ (mutual @ i) - closed
        counts.append(round(total))
    return counts


def _unit(size: int, n: int) -> np.ndarray:
    """Vetor com 1 na posição ``n``."""
    vector = np.zeros(size)
    vector[n] = 1.0
    return vector


def parallel_paths(graph: nx.DiGraph, nodes: Iterable) -> pd.Series:
    """Para cada conta ``u``, o maior nº de caminhos ``u -> v -> w`` distintos até um mesmo destino ``w``.

    É a marca do espalha-junta (*scatter-gather*): a laranja divide o dinheiro
    entre vários intermediários que entregam tudo à mesma coletora. Contas
    legítimas também têm caminhos paralelos (amigos em comum), então o teste
    é se a quadrilha tem **mais**.
    """
    result = {}
    for u in nodes:
        reach: dict = {}
        for v in graph.successors(u):
            if v == u:
                continue
            for w in graph.successors(v):
                if w not in (u, v):
                    reach[w] = reach.get(w, 0) + 1
        result[u] = max(reach.values(), default=0)
    return pd.Series(result, name="caminhos_paralelos", dtype=float)
