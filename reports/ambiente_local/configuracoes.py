"""Com que código, sementes e configuração cada rodada local rodou, para poder refazê-la.

``registro`` guarda isso uma vez só, quando a rodada começa, em registros/<rodada>_<tentativa>.json, com uma cópia
do código em registros/<rodada>_<tentativa>.zip: mudar o código depois não muda o que ficou anotado. Os valores vêm
dos próprios scripts e arquivos de configs/, e não de uma segunda lista escrita à mão.

``config`` tem sempre as mesmas chaves, para a nuvem usar igual:

* ``comando``; ``cenarios``: o que cada cenário troca no ``gerador_base``, que traz todos os parâmetros do gerador;
* ``atributos``: parâmetros do cálculo e as colunas de cada conjunto; ``variantes``; ``protocolos``;
* ``hiperparametros``: ``busca`` (o procedimento, ou nulo), ``fixos``, ``testados`` e ``escolhidos`` (nulo enquanto
  a busca não termina);
* ``codigo``: a cópia do código e os arquivos diferentes do commit.
"""

import ast
import inspect
import json
import os
import subprocess
import sys
import zipfile
from dataclasses import asdict
from pathlib import Path

os.environ.setdefault("MLFLOW_DISABLE_AGENT_HINT", "1")
FOLDER = Path("reports/ambiente_local")
sys.path[:0] = [str(FOLDER / "grade"), "scripts/05_interpretacao", "scripts/04_avaliacao"]

import comparar_dataset_realista as pix  # noqa: E402
import investigar_calibrado as calibrado  # noqa: E402
import pandas as pd  # noqa: E402
import rodar_grade as grade  # noqa: E402

from pixfraud.experiment import load_experiment_config, load_scenarios  # noqa: E402
from pixfraud.features import FEATURE_SETS  # noqa: E402
from pixfraud.simulation import load_config, with_overrides  # noqa: E402

EXPERIMENT, CODE = "configs/experimento.yaml", ["src", "configs", "scripts"]
CALIBRADO, PIX = "scripts/05_interpretacao/investigar_calibrado.py", "scripts/04_avaliacao/comparar_dataset_realista.py"
COMMANDS = {
    ("grade", 1): f"python -W ignore {FOLDER.as_posix()}/grade/rodar_grade.py --processos 2",
    ("calibrado_30_sementes", 1): f"python {CALIBRADO} --sementes 30 --processos 8",
    ("calibrado_30_sementes", 2): f"python {CALIBRADO} --sementes 30 --processos 6 "
                                  f"--saida {FOLDER.as_posix()}/calibrado_30_sementes",
    ("pix_real", 1): f"python {PIX} --sementes 30 --sementes-grandes 10 --processos 8 --processos-grandes 4",
    ("pix_real", 2): f"python -u {PIX} --sementes 30 --sementes-grandes 10 --processos 6 --processos-grandes 4 "
                     f"--saida {FOLDER.as_posix()}/pix_real "
                     f"--exportar {FOLDER.as_posix()}/exportacoes/pix_real.jsonl",
}
# tentativas que caíram antes de este registro existir: o commit vem do reflog do git, pelo horário de início
BEFORE = {("pix_real", 1): "10d63b0", ("calibrado_30_sementes", 1): "cb67e47"}


def registro(name: str, attempt: int, status: str) -> dict:
    """``commit``, ``mudancas_nao_commitadas``, ``sementes`` e ``config`` de uma tentativa."""
    path = FOLDER / "registros" / f"{name}_{attempt}.json"
    if path.exists():
        saved = json.loads(path.read_text(encoding="utf-8"))
    else:
        seeds, config = PLANS[name]()
        saved = {"commit": None, "mudancas_nao_commitadas": None, "sementes": seeds,
                 "config": {"comando": COMMANDS[name, attempt], **config, "codigo": None}}
        if status != "na fila":
            _freeze(saved, path, BEFORE.get((name, attempt)))
    if name == "grade":
        saved["config"]["hiperparametros"]["escolhidos"] = _chosen()
    return saved


def _freeze(saved: dict, path: Path, old_commit: str | None) -> None:
    """Anota o commit e o que difere dele, copia o código e grava tudo."""
    path.parent.mkdir(exist_ok=True)
    saved["commit"] = _git("rev-parse", old_commit or "HEAD").strip()
    if old_commit:
        saved["mudancas_nao_commitadas"] = "sim"
        saved["config"]["codigo"] = {"copia": None, "fora_do_commit": None,
                                     "nota": "a rodada caiu antes de o código ser copiado"}
    else:
        changed = [line[3:] for line in _git("status", "--porcelain", "-uall", "--", *CODE).splitlines()]
        saved["mudancas_nao_commitadas"] = "sim" if changed else "não"
        files = [f for f in _git("ls-files", "-co", "--exclude-standard", "--", *CODE).splitlines() if Path(f).exists()]
        with zipfile.ZipFile(path.with_suffix(".zip"), "w", zipfile.ZIP_DEFLATED) as copy:
            for file in [*files, *(p.as_posix() for p in (FOLDER / "grade").glob("*.py"))]:
                copy.write(file)
        saved["config"]["codigo"] = {"copia": path.with_suffix(".zip").as_posix(), "fora_do_commit": changed}
    partial = path.with_suffix(".parcial")
    partial.write_text(json.dumps(saved, indent=2, ensure_ascii=False), encoding="utf-8")
    partial.replace(path)


def _git(*args: str) -> str:
    """Saída de um comando do git que só lê (sem travar o índice)."""
    return subprocess.run(["git", "--no-optional-locks", "-c", "core.quotepath=false", *args], capture_output=True,
                          text=True, encoding="utf-8", check=True).stdout


def _generator(scenarios: dict[str, dict]) -> dict:
    """Todos os parâmetros do gerador e o que cada cenário troca neles (a semente está em ``sementes``)."""
    base = load_config(EXPERIMENT)
    default = {k: v for k, v in asdict(base).items() if k != "seed"}
    changed = {name: {k: v for k, v in asdict(with_overrides(base, s)).items() if k != "seed" and v != default[k]}
               for name, s in scenarios.items()}
    return {"cenarios": changed, "gerador_base": default}


def _features(sets: dict) -> dict:
    """Os parâmetros do cálculo dos atributos e as colunas de cada conjunto."""
    return {**load_experiment_config(EXPERIMENT)["atributos"], "conjuntos": sets}


def _by_hand(models: list[str]) -> dict:
    """Hiperparâmetros sem busca: os de configs/experimento.yaml, com a semente da rede."""
    used = {m: {k: v for k, v in load_experiment_config(EXPERIMENT)["modelos"][m].items() if k != "seed"}
            for m in models}
    return {"busca": None, "fixos": "a semente do modelo é a da rede", "testados": {m: [p] for m, p in used.items()},
            "escolhidos": used}


def _plan_grade() -> tuple[dict, dict]:
    """Sementes e configuração da grade, com os valores padrão do script."""
    scenarios = load_scenarios("configs/cenarios.yaml")
    functions = {**grade.DETECTORS, "dominant": grade.dominant_scores, "random_forest": grade.make_random_forest,
                 "graphsage": grade.fit_sage}
    fixed = {m: {p.name: p.default for p in inspect.signature(functions[m]).parameters.values()
                 if p.default is not p.empty and p.name != "seed" and p.name not in grade.SPACES[m]}
             for m in grade.ORDER}
    seeds = {"teste": list(range(1, 11)), "validacao": [grade.VALIDATION_SEED + i for i in range(3)],
             "treino": [grade.TRAIN_SEED + i for i in range(1, 11)], "sorteio_da_busca": grade.SEARCH_SEED}
    return seeds, {
        **_generator({n: scenarios[n] for n in ("realista", "calibrado")}),
        "atributos": _features({s: FEATURE_SETS[s] for s in grade.SETS}), "variantes": grade.VARIANTS,
        "protocolos": [grade.UNSUPERVISED, *grade.PROTOCOLS, "rotulos_embaralhados"],
        "hiperparametros": {
            "busca": {"procedimento": "configuração atual + sorteio sem repetição; maior AP média na validação",
                      "configuracoes_por_combinacao": grade.BUDGET, "espacos": grade.SPACES},
            "fixos": fixed, "testados": {m: grade.candidates(m) for m in grade.ORDER}, "escolhidos": None}}


def _plan_calibrado() -> tuple[dict, dict]:
    """Sementes e configuração da rodada de 30 sementes."""
    variants = ["original", "fila_por_tipo", "atributos_por_tipo", "atributos_em_percentil", "so_pf",
                "sem_comercios", "sem_comercios_e_parecidas"]
    return {"teste": list(range(1, 31))}, {
        **_generator(calibrado._scenarios(load_scenarios("configs/cenarios.yaml"))),
        "atributos": _features({s: FEATURE_SETS[s] for s in calibrado.SETS}), "variantes": variants,
        "protocolos": ["sem_rotulos"], "taxa_da_ap_mesma_taxa": 0.006,
        "hiperparametros": _by_hand(calibrado.MODELS)}


def _plan_pix() -> tuple[dict, dict]:
    """Sementes e configuração do pix_real; as redes grandes usam menos sementes."""
    scenarios = load_scenarios("configs/cenarios_pix_real.yaml")
    plan = _generator({n: scenarios[n] for n in pix.STEPS})
    big = [n for n, s in plan["cenarios"].items() if s.get("n_people", 0) >= pix.BIG]
    return {"teste": list(range(201, 231)), "teste_redes_grandes": list(range(201, 211))}, {
        **plan, "redes_grandes": big, "atributos": _features(pix.SETS), "variantes": ["original"],
        "protocolos": ["sem_rotulos"], "contas_revisadas": pix.REVIEWED, "hiperparametros": _by_hand(pix.MODELS)}


PLANS = {"grade": _plan_grade, "calibrado_30_sementes": _plan_calibrado, "pix_real": _plan_pix}


def _chosen() -> dict | None:
    """Cenário -> modelo -> atributos -> variante -> hiperparâmetros escolhidos, ou nulo antes do fim da busca."""
    path = FOLDER / "grade" / "busca_resumo.csv"
    if not path.exists():
        return None
    table, chosen = pd.read_csv(path), {}
    for row in table[table["escolhido"]].itertuples():
        place = chosen.setdefault(row.cenario, {}).setdefault(row.modelo, {}).setdefault(row.atributos, {})
        place[row.variante] = ast.literal_eval(row.parametros)
    return chosen
