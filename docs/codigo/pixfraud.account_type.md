---
tags: [codigo]
---

# `pixfraud.account_type`

> Nota gerada por [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py) a partir das docstrings. Não edite à mão: mude a docstring no código e rode o script de novo.

Arquivo: [`src/pixfraud/account_type.py`](../../src/pixfraud/account_type.py) · [mapa do código](mapa-do-codigo.md)

Comparar cada conta só com as do mesmo tipo: pessoa física (PF) ou empresa (PJ).

O banco conhece o tipo da conta, e PF e PJ usam o Pix de formas muito diferentes: um comércio
recebe de centenas de pessoas sem que isso seja estranho. Três usos desse dado, todos sem rótulo:

* `rank_within_type`: o mesmo escore, trocado pela posição entre as contas do mesmo tipo;
* `standardize_within_type`: cada atributo padronizado dentro do tipo, antes do detector;
* `without_company_payments`: a rede sem os Pix enviados por empresas (salários, fornecedores),
  para calcular os atributos de grafo só com as relações entre pessoas e de pessoas para empresas.

## Classes e funções

### `is_company` (função)

```python
def is_company(accounts: pd.DataFrame, index: pd.Index | None=None) -> pd.Series
```

Quais contas são PJ, por `account_id` (na ordem de `index`, se dada).

### `rank_within_type` (função)

```python
def rank_within_type(scores: pd.Series, company: pd.Series) -> pd.Series
```

Percentil (0 a 1) do escore de cada conta entre as contas do mesmo tipo.

### `standardize_within_type` (função)

```python
def standardize_within_type(table: pd.DataFrame, company: pd.Series) -> pd.DataFrame
```

Cada atributo, em log, com média 0 e desvio 1 entre as contas do mesmo tipo (PF ou PJ).

Os detectores aplicam `log1p` por dentro e não aceitam negativos (`prepare_matrix`); por
isso a coluna é deslocada para começar em 0 e passa por `expm1`, que o `log1p` desfaz.

### `without_company_payments` (função)

```python
def without_company_payments(transactions: pd.DataFrame, accounts: pd.DataFrame, to_companies: bool=True) -> pd.DataFrame
```

As transações sem os Pix enviados por PJ; com `to_companies=False`, só sem os de PJ para PF.

## Quem usa este módulo

- [`scripts/04_avaliacao/avaliar_conformal.py`](scripts.04_avaliacao.md)
- [`scripts/04_avaliacao/avaliar_janelas_de_1h.py`](scripts.04_avaliacao.md)
- [`scripts/05_interpretacao/avaliar_fraude_pj.py`](scripts.05_interpretacao.md)
- [`scripts/05_interpretacao/investigar_calibrado.py`](scripts.05_interpretacao.md)
- [`scripts/05_interpretacao/investigar_salario.py`](scripts.05_interpretacao.md)
- [`tests/test_account_type.py`](testes.md)
