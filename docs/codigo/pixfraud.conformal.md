---
tags: [codigo]
---

# `pixfraud.conformal`

> Nota gerada por [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py) a partir das docstrings. Não edite à mão: mude a docstring no código e rode o script de novo.

Arquivo: [`src/pixfraud/conformal.py`](../../src/pixfraud/conformal.py) · [mapa do código](mapa-do-codigo.md)

Detecção conformal: do escore de qualquer modelo a uma decisão conta por conta, com FDR controlada.

Cada conta ganha um p-valor: a fração das contas de **calibração** (tidas como legítimas) com escore pelo
menos tão alto quanto o dela (Vovk et al., 2005; Bates et al., 2023). Benjamini-Hochberg escolhe então
quantas marcar para que, em média, no máximo uma fração `q` das marcadas seja alarme falso.

* `conformal_pvalues`: o p-valor de cada conta, com a opção de calibrar dentro de cada grupo (PF e PJ);
* `benjamini_hochberg`: as contas marcadas para um `q`;
* `calibration_needed`: quantas contas de calibração são necessárias para conseguir marcar `k` contas;
* `false_discovery`: o que aconteceu de fato (alarmes falsos e fraudes achadas), quando há gabarito.

## Classes e funções

### `conformal_pvalues` (função)

```python
def conformal_pvalues(scores: pd.Series, calibration: pd.Series, group: pd.Series | None=None, calibration_group: pd.Series | None=None) -> pd.Series
```

p-valor conformal de cada conta: `(1 + #{calibração com escore >= o dela}) / (1 + n)`.

Com `group` e `calibration_group` (por exemplo, PF ou PJ), cada conta é comparada só com a
calibração do mesmo grupo. Um grupo sem calibração recebe p = 1 (nunca é marcado).

### `benjamini_hochberg` (função)

```python
def benjamini_hochberg(pvalues: pd.Series, q: float=0.1) -> pd.Series
```

Contas marcadas por Benjamini-Hochberg: as `k` de menor p, com o maior `k` tal que p(k) <= q·k/m.

### `calibration_needed` (função)

```python
def calibration_needed(n_tests: int, k: int, q: float=0.1) -> int
```

Menor calibração com que dá para marcar `k` de `n_tests` contas, mesmo com um escore perfeito.

O menor p-valor possível é `1 / (1 + n)`; para `k` contas com esse p passarem, é preciso
`1 / (1 + n) <= q·k/m`. Com fraude rara, é este o limite que aparece primeiro.

### `false_discovery` (função)

```python
def false_discovery(flagged: pd.Series, labels: pd.Series) -> dict[str, float]
```

Contas marcadas, fração de alarmes falsos entre elas (0 se nenhuma) e fração das fraudes achadas.

## Funções internas

Usadas só dentro do módulo (o nome começa com `_`).

- `def _pvalues(scores: np.ndarray, calibration: np.ndarray) -> np.ndarray`: p-valores de `scores` contra `calibration` (empates contam contra a conta: o teste fica conservador).

## Quem usa este módulo

- [`scripts/04_avaliacao/avaliar_conformal.py`](scripts.04_avaliacao.md)
- [`tests/test_conformal.py`](testes.md)
