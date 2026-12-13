---
tags: [codigo]
---

# `pixfraud.bursts`

> Nota gerada por [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py) a partir das docstrings. Não edite à mão: mude a docstring no código e rode o script de novo.

Arquivo: [`src/pixfraud/bursts.py`](../../src/pixfraud/bursts.py) · [mapa do código](mapa-do-codigo.md)

Atributos para achar a quadrilha cedo: rajadas de 1 hora e o grupo de vizinhos suspeitos.

* `burst_table`: para cada Pix, quantos pagadores diferentes, e quantos pagadores **novos**, a conta que
  recebe teve na última hora. Só olha para trás, então vale para qualquer ponto de corte;
* `burst_features`: o resumo por conta (`BURST_FEATURES`);
* `group_features`: o que há em volta da conta entre as mais suspeitas (`GROUP_FEATURES`). As formas de
  quadrilha são marcas do grupo, e não de uma conta sozinha (docs/testes-por-padrao.md). Precisa de um
  primeiro escore, de qualquer detector, para dizer quem é suspeito.

## Classes e funções

### `burst_table` (função)

```python
def burst_table(transactions: pd.DataFrame, window: str='1h') -> pd.DataFrame
```

Para cada Pix, o que a conta que recebe viu na janela que termina nele (inclusive).

Colunas: `receiver`, `timestamp`, `pagadores` (pagadores distintos na janela), `novo` (é o primeiro
Pix desse pagador para essa conta) e `novos` (pagadores novos na janela). Mesmo índice das transações.

### `burst_features` (função)

```python
def burst_features(bursts: pd.DataFrame, accounts: pd.Index, until: pd.Timestamp | None=None) -> pd.DataFrame
```

`BURST_FEATURES` de cada conta, só com os Pix anteriores a `until` (`None` = todos).

`new_payer_ratio` é a fração dos Pix recebidos que é o primeiro daquele pagador. Quem nunca recebeu
fica com 0 nos três.

### `group_features` (função)

```python
def group_features(graph: nx.DiGraph, scores: pd.Series, fraction: float=0.05) -> pd.DataFrame
```

`GROUP_FEATURES` de cada conta, com as `fraction` contas de maior escore como suspeitas.

* `suspicious_neighbors` e `suspicious_share`: nº e fração dos vizinhos que são suspeitos;
* `suspicious_links`: nº de ligações entre esses vizinhos (a densidade do grupo em volta da conta);
* `suspicious_cycles`: ciclos de 3 a `CYCLE_MAX_LEN` contas que passam por ela, só entre suspeitas.

## Quem usa este módulo

- [`scripts/04_avaliacao/avaliar_janelas_de_1h.py`](scripts.04_avaliacao.md)
- [`tests/test_bursts.py`](testes.md)
