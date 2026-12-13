"""Comparar cada conta só com as do mesmo tipo: pessoa física (PF) ou empresa (PJ).

O banco conhece o tipo da conta, e PF e PJ usam o Pix de formas muito diferentes: um comércio
recebe de centenas de pessoas sem que isso seja estranho. Três usos desse dado, todos sem rótulo:

* ``rank_within_type``: o mesmo escore, trocado pela posição entre as contas do mesmo tipo;
* ``standardize_within_type``: cada atributo padronizado dentro do tipo, antes do detector;
* ``without_company_payments``: a rede sem os Pix enviados por empresas (salários, fornecedores),
  para calcular os atributos de grafo só com as relações entre pessoas e de pessoas para empresas.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def is_company(accounts: pd.DataFrame, index: pd.Index | None = None) -> pd.Series:
    """Quais contas são PJ, por ``account_id`` (na ordem de ``index``, se dada)."""
    company = accounts.set_index("account_id")["account_type"].eq("PJ")
    return company if index is None else company.reindex(index, fill_value=False)


def rank_within_type(scores: pd.Series, company: pd.Series) -> pd.Series:
    """Percentil (0 a 1) do escore de cada conta entre as contas do mesmo tipo."""
    return scores.groupby(company.reindex(scores.index)).rank(pct=True)


def standardize_within_type(table: pd.DataFrame, company: pd.Series) -> pd.DataFrame:
    """Cada atributo, em log, com média 0 e desvio 1 entre as contas do mesmo tipo (PF ou PJ).

    Os detectores aplicam ``log1p`` por dentro e não aceitam negativos (``prepare_matrix``); por
    isso a coluna é deslocada para começar em 0 e passa por ``expm1``, que o ``log1p`` desfaz.
    """
    logs = np.log1p(table.astype(float))
    grouped = logs.groupby(company.reindex(table.index))
    z = (logs - grouped.transform("mean")) / grouped.transform("std").replace(0, 1).fillna(1)
    return np.expm1(z - z.min())


def without_company_payments(transactions: pd.DataFrame, accounts: pd.DataFrame,
                             to_companies: bool = True) -> pd.DataFrame:
    """As transações sem os Pix enviados por PJ; com ``to_companies=False``, só sem os de PJ para PF."""
    company = is_company(accounts)
    drop = transactions["sender"].map(company).fillna(False).astype(bool)
    if not to_companies:
        drop &= ~transactions["receiver"].map(company).fillna(False).astype(bool)
    return transactions[~drop]
