---
tags: [codigo]
---

# `pixfraud.patterns`

> Nota gerada por [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py) a partir das docstrings. Não edite à mão: mude a docstring no código e rode o script de novo.

Arquivo: [`src/pixfraud/patterns.py`](../../src/pixfraud/patterns.py) · [mapa do código](mapa-do-codigo.md)

Padrões de fraude como pequenos grafos, para estudo e para injetar em redes maiores.

Cada função devolve um `nx.DiGraph` em que as arestas têm `amount` (valor)
e `count` (nº de Pix) e os vértices têm `role`: `vitima` para contas
honestas que pagaram um golpe, ou um dos papéis de fraude (`laranja`,
`intermediario`, `coletor`). Os formatos seguem os padrões clássicos de
lavagem de dinheiro (fan-in, fan-out, cadeia, ciclo, scatter-gather; ver
`altman2023realistic` em `docs/referencias.bib`).

O caminho inverso também está aqui: `pattern_members` diz que contas de um
dataset gerado participaram de cada padrão, e `cycles_through` e
`parallel_paths` medem, conta por conta, a marca estrutural de dois deles
(ciclo e espalha-junta), para os testes de hipótese por padrão
(`docs/testes-por-padrao.md`).

## Classes e funções

### `fan_in` (função)

```python
def fan_in(n_sources: int=5, amount: float=500.0) -> nx.DiGraph
```

Várias vítimas pagam a mesma conta laranja (muitos -> um).

### `fan_out` (função)

```python
def fan_out(n_targets: int=5, amount: float=2500.0) -> nx.DiGraph
```

Pulverização: a laranja divide o valor entre várias contas (um -> muitos).

### `chain` (função)

```python
def chain(length: int=4, amount: float=1000.0, fee: float=0.03) -> nx.DiGraph
```

Lavagem em cadeia: laranja -> intermediários -> coletor, com comissão `fee` a cada salto.

`length` é o número de contas na cadeia (no mínimo 2).

### `cycle` (função)

```python
def cycle(length: int=4, amount: float=1000.0, fee: float=0.0) -> nx.DiGraph
```

Ciclo (*round-tripping*): o dinheiro passa por várias contas e volta à primeira.

### `scatter_gather` (função)

```python
def scatter_gather(n_middle: int=4, amount: float=1000.0, fee: float=0.02) -> nx.DiGraph
```

Espalha e junta: laranja -> vários intermediários -> coletor.

### `mule_ring` (função)

```python
def mule_ring(n_victims: int=6, n_mules: int=2, chain_length: int=2, amount: float=800.0, fee: float=0.03) -> nx.DiGraph
```

Quadrilha completa: vítimas -> laranjas -> cadeia de intermediários -> coletor.

É o mesmo formato usado pelo gerador do dataset sintético. As vítimas são
distribuídas entre as laranjas em rodízio.

### `inject` (função)

```python
def inject(graph: nx.DiGraph, pattern: nx.DiGraph, prefix: str='padrao', camouflage: int=2, seed: int | None=None) -> nx.DiGraph
```

Copia `pattern` para dentro de `graph` e devolve o novo grafo (o original não muda).

* vértices com papel `vitima` são associados a contas já existentes,
  sorteadas, que passam a ter `role="vitima"`;
* os demais viram contas novas, chamadas `{prefix}_{nome no padrão}`;
* cada conta nova faz `camouflage` Pix pequenos para contas existentes
  sorteadas, para não ficar isolada do resto da rede;
* vértices do grafo original sem papel recebem `role="normal"`.

### `fraud_nodes` (função)

```python
def fraud_nodes(graph: nx.Graph) -> list
```

Vértices cujo `role` é um papel de fraude (laranja, intermediário ou coletor).

### `pattern_members` (função)

```python
def pattern_members(accounts: pd.DataFrame, transactions: pd.DataFrame) -> pd.DataFrame
```

Contas da quadrilha que participaram de cada padrão: colunas `account_id`, `padrao` e `role`.

Os padrões são os de `PATTERN_SCENARIOS`, lidos da coluna `scenario`
das transações. Só entram contas com papel de fraude (as vítimas são
contas legítimas). Uma conta pode estar em mais de um padrão: a mesma
laranja recebe o golpe e faz o repasse.

### `cycles_through` (função)

```python
def cycles_through(graph: nx.DiGraph, nodes: Iterable, max_len: int=4) -> pd.Series
```

Nº de ciclos dirigidos simples, de 3 a `max_len` contas, que passam por cada conta de `nodes`.

É a marca do *round-tripping*: o dinheiro sai e volta à mesma conta em
poucos saltos. Pares recíprocos (A paga B, B paga A) ficam de fora, porque
entre amigos são comuns e diriam pouco. Um ciclo com `m` contas de
`nodes` conta uma vez para cada uma delas.

Até 5 contas, conta com a matriz de adjacência (`_count_cycles`): percorrer
os ciclos um a um explode quando há contas que pagam centenas de outras.

### `parallel_paths` (função)

```python
def parallel_paths(graph: nx.DiGraph, nodes: Iterable) -> pd.Series
```

Para cada conta `u`, o maior nº de caminhos `u -> v -> w` distintos até um mesmo destino `w`.

É a marca do espalha-junta (*scatter-gather*): a laranja divide o dinheiro
entre vários intermediários que entregam tudo à mesma coletora. Contas
legítimas também têm caminhos paralelos (amigos em comum), então o teste
é se a quadrilha tem **mais**.

## Funções internas

Usadas só dentro do módulo (o nome começa com `_`).

- `def _add(graph: nx.DiGraph, u: str, v: str, amount: float) -> None`: Acrescenta um Pix ao padrão, com o valor arredondado em centavos.
- `def _merge_edge(graph: nx.DiGraph, u, v, amount: float, count: int) -> None`: Soma valor e contagem numa ligação que já existe, ou cria a ligação.
- `def _walk_cycles(graph: nx.DiGraph, nodes: Iterable, max_len: int) -> pd.Series`: `cycles_through` por busca em profundidade, para qualquer `max_len`.
- `def _count_cycles(graph: nx.DiGraph, nodes: list, max_len: int) -> list[int]`: Ciclos simples de 3 a `max_len` (no máximo 5) contas por cada conta, sem percorrê-los.
- `def _unit(size: int, n: int) -> np.ndarray`: Vetor com 1 na posição `n`.

## Quem usa este módulo

- [`app/explorador.py`](app.md)
- [`pixfraud.bursts`](pixfraud.bursts.md)
- [`scripts/02_exploracao/criar_grafo.py`](scripts.02_exploracao.md)
- [`scripts/02_exploracao/padroes_no_tempo.py`](scripts.02_exploracao.md)
- [`scripts/02_exploracao/testes_por_padrao.py`](scripts.02_exploracao.md)
- [`scripts/02_exploracao/testes_por_padrao_externo.py`](scripts.02_exploracao.md)
- [`scripts/ferramentas/gerar_ilustracoes.py`](scripts.ferramentas.md)
- [`tests/test_algorithms.py`](testes.md)
- [`tests/test_patterns.py`](testes.md)
