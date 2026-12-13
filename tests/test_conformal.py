"""Testes de `pixfraud.conformal`: p-valores à mão, Benjamini-Hochberg e a garantia em dados sorteados."""

import numpy as np
import pandas as pd
import pytest

from pixfraud.conformal import benjamini_hochberg, calibration_needed, conformal_pvalues, false_discovery


def test_pvalues_by_hand():
    p = conformal_pvalues(pd.Series([10.0, 2.0, 0.0], index=list("abc")), pd.Series([1.0, 2.0, 3.0]))
    # acima de todas: 1/4; empate com a do meio conta: (1 + 2)/4; abaixo de todas: 1
    assert p.to_dict() == {"a": 0.25, "b": 0.75, "c": 1.0}


def test_pvalues_within_group():
    scores = pd.Series([5.0, 5.0, 5.0], index=list("abc"))
    p = conformal_pvalues(scores, pd.Series([1.0, 9.0]), pd.Series(["PF", "PJ", "?"]), pd.Series(["PF", "PJ"]))
    assert p.to_dict() == {"a": 0.5, "b": 1.0, "c": 1.0}
    with pytest.raises(ValueError):
        conformal_pvalues(scores, pd.Series([1.0]), group=pd.Series([1, 1, 1]))


def test_benjamini_hochberg_by_hand():
    p = pd.Series([0.01, 0.04, 0.03, 0.5])  # limites com q = 0,05: 0,0125; 0,025; 0,0375; 0,05
    assert benjamini_hochberg(p, 0.05).tolist() == [True, False, False, False]
    # q = 0,1: 0,025; 0,05; 0,075; o terceiro menor passa e leva os dois anteriores
    assert benjamini_hochberg(p, 0.1).tolist() == [True, True, True, False]
    assert not benjamini_hochberg(pd.Series([0.9, 0.8]), 0.1).any()


def test_calibration_needed_is_the_exact_limit():
    n = calibration_needed(1000, k=5, q=0.1)
    assert n == 1999
    for size, works in ((n, True), (n - 1, False)):
        p = pd.Series([1 / (1 + size)] * 5 + [1.0] * 995)
        assert benjamini_hochberg(p, 0.1).any() == works


def test_fdr_is_controlled_on_average():
    rng = np.random.default_rng(0)
    labels = pd.Series([True] * 50 + [False] * 950)
    rates = []
    for _ in range(200):
        scores = pd.Series(np.where(labels, rng.normal(4, 1, 1000), rng.normal(0, 1, 1000)))
        p = conformal_pvalues(scores, pd.Series(rng.normal(0, 1, 2000)))
        rates.append(false_discovery(benjamini_hochberg(p, 0.1), labels))
    rates = pd.DataFrame(rates)
    assert rates["fdp"].mean() < 0.12  # a garantia é 0,10 x 0,95, mais a folga do sorteio
    assert rates["recall"].mean() > 0.8
