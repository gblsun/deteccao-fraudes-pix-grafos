"""Por que o Random Forest passa de 0,9 de AP mesmo com treino e teste em redes separadas?

Usa as redes guardadas por rodar_grade.py (logs/redes/), os mesmos 10 pares e os hiperparâmetros padrão:

* ``sozinho``: a AP de cada atributo, sem modelo nenhum (ordena as contas por ele, do maior ou do menor; o sentido é
  escolhido na rede de treino);
* ``so_ele``: Random Forest treinado só com o atributo;
* ``sem_ele``: Random Forest com todos os outros atributos;
* ``entre_cenarios``: treina num cenário e testa no outro. Os dois saem do mesmo gerador, então uma AP alta aqui ainda
  não prova que o modelo acharia fraude no Pix real.

Saídas: por_que_atributos.csv e por_que_cenarios.csv.

Uso, depois de rodar_grade.py:
    python reports/ambiente_local/grade/por_que_tao_alto.py
"""

import pickle
from pathlib import Path

import pandas as pd
from sklearn.metrics import average_precision_score

from pixfraud.features import FEATURE_SETS
from pixfraud.models.supervised.trees.random_forest import make_random_forest

FOLDER = Path("reports/ambiente_local/grade")
SCENARIOS, COLUMNS = ["realista", "calibrado"], FEATURE_SETS["completo"]


def main() -> None:
    """Mede cada atributo e a troca de cenário, e grava os dois CSVs."""
    rows, crossed = [], []
    for seed in range(1, 11):
        train = {n: load(n, 2000 + seed) for n in SCENARIOS}
        test = {n: load(n, seed) for n in SCENARIOS}
        for name in SCENARIOS:
            for source in SCENARIOS:
                crossed.append({"treino": source, "teste": name, "semente": seed,
                                "average_precision": forest(train[source], test[name], COLUMNS, seed)})
            (x, y), (x_test, y_test) = train[name], test[name]
            for column in COLUMNS:
                up = average_precision_score(y, x[column]) >= average_precision_score(y, -x[column])
                rows.append({"cenario": name, "semente": seed, "atributo": column,
                             "sozinho": average_precision_score(y_test, x_test[column] * (1 if up else -1)),
                             "so_ele": forest(train[name], test[name], [column], seed),
                             "sem_ele": forest(train[name], test[name], [c for c in COLUMNS if c != column], seed)})
        print(f"par {seed}/10", flush=True)
    table = pd.DataFrame(rows).drop(columns="semente").groupby(["cenario", "atributo"]).agg(["mean", "std"])
    table.columns = ["_".join(c) for c in table.columns]
    table.sort_values(["cenario", "so_ele_mean"], ascending=[True, False]).to_csv(FOLDER / "por_que_atributos.csv")
    cross = pd.DataFrame(crossed).groupby(["treino", "teste"])["average_precision"].agg(["mean", "std"])
    cross.to_csv(FOLDER / "por_que_cenarios.csv")
    print(table.round(3).to_string(), "\n", cross.round(3).to_string())


def load(name: str, seed: int) -> tuple[pd.DataFrame, pd.Series]:
    """Atributos e rótulos de uma rede guardada."""
    _, features, labels, _, _ = pickle.loads((FOLDER / "logs" / "redes" / f"{name}_{seed}.pkl").read_bytes())
    return features[COLUMNS], labels


def forest(train, test, columns: list[str], seed: int) -> float:
    """AP, na rede de teste, do Random Forest treinado na outra rede."""
    model = make_random_forest(seed=seed).fit(train[0][columns], train[1])
    return average_precision_score(test[1], model.predict_proba(test[0][columns])[:, 1])


if __name__ == "__main__":
    main()
