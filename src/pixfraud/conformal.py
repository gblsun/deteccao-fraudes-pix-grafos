"""Detecção conformal: do escore de qualquer modelo a uma decisão conta por conta, com FDR controlada.

Cada conta ganha um p-valor: a fração das contas de **calibração** (tidas como legítimas) com escore pelo
menos tão alto quanto o dela (Vovk et al., 2005; Bates et al., 2023). Benjamini-Hochberg escolhe então
quantas marcar para que, em média, no máximo uma fração ``q`` das marcadas seja alarme falso.

* ``conformal_pvalues``: o p-valor de cada conta, com a opção de calibrar dentro de cada grupo (PF e PJ);
* ``benjamini_hochberg``: as contas marcadas para um ``q``;
* ``calibration_needed``: quantas contas de calibração são necessárias para conseguir marcar ``k`` contas;
* ``false_discovery``: o que aconteceu de fato (alarmes falsos e fraudes achadas), quando há gabarito.
"""

from __future__ import annotations

import math

import numpy as np
import pandas as pd


def conformal_pvalues(
    scores: pd.Series,
    calibration: pd.Series,
    group: pd.Series | None = None,
    calibration_group: pd.Series | None = None,
) -> pd.Series:
    """p-valor conformal de cada conta: ``(1 + #{calibração com escore >= o dela}) / (1 + n)``.

    Com ``group`` e ``calibration_group`` (por exemplo, PF ou PJ), cada conta é comparada só com a
    calibração do mesmo grupo. Um grupo sem calibração recebe p = 1 (nunca é marcado).
    """
    if (group is None) != (calibration_group is None):
        raise ValueError("informe os dois grupos (das contas e da calibração) ou nenhum")
    if group is None:
        return pd.Series(_pvalues(scores.to_numpy(float), calibration.to_numpy(float)), index=scores.index, name="p")
    result = pd.Series(1.0, index=scores.index, name="p")
    groups, reference = np.asarray(group), np.asarray(calibration_group)
    for value in pd.unique(groups):
        mask = groups == value
        result[mask] = _pvalues(scores.to_numpy(float)[mask], calibration.to_numpy(float)[reference == value])
    return result


def _pvalues(scores: np.ndarray, calibration: np.ndarray) -> np.ndarray:
    """p-valores de ``scores`` contra ``calibration`` (empates contam contra a conta: o teste fica conservador)."""
    ordered = np.sort(calibration)
    at_least = len(ordered) - np.searchsorted(ordered, scores, side="left")
    return (1 + at_least) / (1 + len(ordered))


def benjamini_hochberg(pvalues: pd.Series, q: float = 0.1) -> pd.Series:
    """Contas marcadas por Benjamini-Hochberg: as ``k`` de menor p, com o maior ``k`` tal que p(k) <= q·k/m."""
    if not 0 < q < 1:
        raise ValueError("q deve estar entre 0 e 1")
    p = pvalues.to_numpy(float)
    ordered = np.sort(p)
    passes = np.flatnonzero(ordered <= q * np.arange(1, len(p) + 1) / len(p))
    threshold = ordered[passes[-1]] if passes.size else -1.0
    return pd.Series(p <= threshold, index=pvalues.index, name="marcada")


def calibration_needed(n_tests: int, k: int, q: float = 0.1) -> int:
    """Menor calibração com que dá para marcar ``k`` de ``n_tests`` contas, mesmo com um escore perfeito.

    O menor p-valor possível é ``1 / (1 + n)``; para ``k`` contas com esse p passarem, é preciso
    ``1 / (1 + n) <= q·k/m``. Com fraude rara, é este o limite que aparece primeiro.
    """
    return max(0, math.ceil(n_tests / (k * q) - 1e-9) - 1)


def false_discovery(flagged: pd.Series, labels: pd.Series) -> dict[str, float]:
    """Contas marcadas, fração de alarmes falsos entre elas (0 se nenhuma) e fração das fraudes achadas."""
    labels = labels.reindex(flagged.index).astype(bool)
    n, hits = int(flagged.sum()), int((flagged & labels).sum())
    return {"marcadas": n, "falsos": n - hits, "fdp": (n - hits) / n if n else 0.0,
            "recall": hits / int(labels.sum()) if labels.any() else 0.0}
