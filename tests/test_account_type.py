"""Testes de `pixfraud.account_type`: comparar cada conta só com as do mesmo tipo (PF ou PJ)."""

import numpy as np
import pandas as pd

from pixfraud.account_type import is_company, rank_within_type, standardize_within_type, without_company_payments

ACCOUNTS = pd.DataFrame({"account_id": list("abcxy"), "account_type": ["PF", "PF", "PF", "PJ", "PJ"]})


def test_is_company_follows_the_given_order():
    assert is_company(ACCOUNTS, pd.Index(["x", "a", "?"])).tolist() == [True, False, False]


def test_rank_within_type_ignores_the_other_type():
    scores = pd.Series({"a": 1.0, "b": 2.0, "c": 3.0, "x": 100.0, "y": 50.0})
    ranks = rank_within_type(scores, is_company(ACCOUNTS))
    # a PF mais suspeita empata com a PJ mais suspeita, mesmo com escore bem menor
    assert ranks["c"] == ranks["x"] == 1.0 and ranks["y"] == 0.5


def test_standardize_within_type_centers_each_type():
    table = pd.DataFrame({"grau": [1.0, 2.0, 3.0, 100.0, 300.0], "constante": 7.0}, index=list("abcxy"))
    result = standardize_within_type(table, is_company(ACCOUNTS))
    assert (result >= 0).all().all()  # os detectores não aceitam negativos
    logs = np.log1p(result["grau"])  # é o que o detector vê
    assert np.isclose(logs[list("abc")].mean(), logs[list("xy")].mean())
    assert np.isclose(logs[list("abc")].std(), 1) and np.isclose(logs[list("xy")].std(), 1)
    assert np.isfinite(result["constante"]).all()


def test_without_company_payments():
    tx = pd.DataFrame({"sender": ["a", "x", "x", "b"], "receiver": ["x", "a", "y", "c"]})
    assert without_company_payments(tx, ACCOUNTS).index.tolist() == [0, 3]
    assert without_company_payments(tx, ACCOUNTS, to_companies=False).index.tolist() == [0, 2, 3]  # fica PJ -> PJ
