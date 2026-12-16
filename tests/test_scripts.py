"""Testes de fumaça dos scripts de avaliação, num dataset minúsculo."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pandas as pd
import pytest

from pixfraud.anomaly import DETECTORS
from pixfraud.experiment import SUPERVISED_MODELS
from pixfraud.simulation import SimulationConfig, generate_dataset, save_dataset

pytestmark = pytest.mark.lento  # cada teste roda um script inteiro

ROOT = Path(__file__).parents[1]
CONFIG = """
simulacao: {n_people: 150, n_merchants: 8, n_days: 4, n_rings: 2, victims_per_ring: 5}
atributos: {betweenness_k: 50}
modelos:
  isolation_forest: {n_estimators: 50}
  dbscan: {min_samples: 5}
"""
SCENARIOS = """
base: {}
dificil: {fraud_hours: comercial, p_new_fraud_account: 0.0, quiet_fraction: 0.3}
"""


def _run(script: str, *args: str) -> str:
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    path = next((ROOT / "scripts").rglob(script))  # os scripts ficam em scripts/<etapa>/
    done = subprocess.run([sys.executable, str(path), *args], check=True, capture_output=True, env=env)
    return done.stdout.decode("utf-8")


def _require_torch() -> None:
    from pixfraud import gnn

    if gnn.torch is None:  # sem o extra "gnn", ou com a DLL do torch bloqueada pelo Windows
        pytest.skip("torch indisponível")


def _check_metadata(path, cenarios=None) -> dict:
    """O *_meta.json existe e tem o que é preciso para refazer o resultado."""
    meta = json.loads(path.read_text(encoding="utf-8"))
    assert {"gerado_em", "commit", "python", "pacotes", "configuracao", "duracao_s"} <= set(meta)
    assert meta["configuracao"]["modelos"]["dbscan"] == {"min_samples": 5}
    if cenarios:
        assert set(meta["cenarios"]) == cenarios
    return meta


def test_avaliar_cenarios(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    _run("avaliar_cenarios.py", "--config", str(tmp_path / "config.yaml"),
         "--arquivo-cenarios", str(tmp_path / "cenarios.yaml"), "--sementes", "2", "--saida", str(tmp_path))

    runs = pd.read_csv(tmp_path / "results" / "cenarios_execucoes.csv")
    assert set(runs["cenario"]) == {"base", "dificil"} and set(runs["semente"]) == {1, 2}
    comparisons = pd.read_csv(tmp_path / "results" / "cenarios_comparacoes.csv")
    assert {"cenario", "comparação", "p Wilcoxon (Holm)"} <= set(comparisons.columns)
    effects = pd.read_csv(tmp_path / "results" / "cenarios_efeitos.csv")
    _check_metadata(tmp_path / "results" / "cenarios_meta.json", cenarios={"base", "dificil"})
    assert effects["delta_medio"].between(-1, 1).all()
    for figure in ("cenarios_average_precision.png", "cenarios_efeitos.png"):
        assert (tmp_path / "figures" / figure).stat().st_size > 0


def test_avaliar_cenarios_acrescentar_junta_aos_salvos(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    common = ("--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios", str(tmp_path / "cenarios.yaml"),
              "--sementes", "2", "--saida", str(tmp_path))
    _run("avaliar_cenarios.py", *common, "--cenarios", "base")
    first = pd.read_csv(tmp_path / "results" / "cenarios_execucoes.csv")
    _run("avaliar_cenarios.py", *common, "--cenarios", "dificil", "--acrescentar")

    runs = pd.read_csv(tmp_path / "results" / "cenarios_execucoes.csv")
    assert list(dict.fromkeys(runs["cenario"])) == ["base", "dificil"]
    kept = runs[runs["cenario"] == "base"].reset_index(drop=True)
    pd.testing.assert_frame_equal(kept, first, check_dtype=False)
    assert set(pd.read_csv(tmp_path / "results" / "cenarios_comparacoes.csv")["cenario"]) == {"base", "dificil"}
    assert set(pd.read_csv(tmp_path / "results" / "cenarios_efeitos.csv")["cenario"]) == {"base", "dificil"}
    _check_metadata(tmp_path / "results" / "cenarios_meta.json", cenarios={"base", "dificil"})

    with pytest.raises(subprocess.CalledProcessError):
        _run("avaliar_cenarios.py", *common[:-3], "3", "--saida", str(tmp_path), "--cenarios", "dificil",
             "--acrescentar")


def test_avaliar_robustez(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    _run("avaliar_robustez.py", "--config", str(tmp_path / "config.yaml"), "--sementes", "2", "--saida", str(tmp_path))
    summary = pd.read_csv(tmp_path / "results" / "robustez_resumo.csv")
    assert set(summary["métrica"]) >= {"average_precision", "roc_auc"}
    assert (tmp_path / "figures" / "robustez_average_precision.png").exists()
    assert _check_metadata(tmp_path / "results" / "robustez_meta.json")["sementes"] == [1, 2]


def test_gerar_dataset_sorteia_semente_e_reproduz_com_seed(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")

    def gerar(pasta: str, *seed: str) -> tuple[int, str]:
        _run("gerar_dataset.py", "--config", str(tmp_path / "config.yaml"), "--saida", str(tmp_path / pasta), *seed)
        meta = json.loads((tmp_path / pasta / "dataset_meta.json").read_text(encoding="utf-8"))
        assert meta["configuracao"]["seed"] == meta["seed"]
        return meta["seed"], (tmp_path / pasta / "transactions.csv").read_text(encoding="utf-8")

    seed_a, _ = gerar("a")
    seed_b, _ = gerar("b")
    assert seed_a != seed_b  # sem --seed, cada execução sorteia uma semente nova
    seed_c, dados_c = gerar("c", "--seed", "7")
    seed_d, dados_d = gerar("d", "--seed", "7")
    assert seed_c == seed_d == 7 and dados_c == dados_d


def test_reproduzir_tudo_lista_as_etapas_em_ordem():
    etapas = [linha.split()[0] for linha in _run("reproduzir_tudo.py", "--listar").splitlines()
              if linha.split() and linha.split()[0] in {"dataset", "experimento", "robustez", "cenarios", "online",
                                                         "atributos", "propagacao", "fraudar", "conformal",
                                                         "janelas_1h", "auditoria", "falsos_positivos", "calibrado",
                                                         "salario", "fraude_pj", "gnn", "gnn_rotulos"}]
    esperadas = ["dataset", "experimento", "robustez", "cenarios", "online", "atributos", "propagacao", "fraudar",
                 "conformal", "janelas_1h", "auditoria", "falsos_positivos", "calibrado", "salario", "fraude_pj",
                 "gnn", "gnn_rotulos"]
    from pixfraud import gnn

    assert etapas == [e for e in esperadas if not e.startswith("gnn") or gnn.available()]
    rapido = _run("reproduzir_tudo.py", "--rapido", "--listar", "--etapas", "experimento")
    assert "--saida reports_teste" in rapido and "robustez" not in rapido


def test_reproduzir_tudo_extras_vem_depois_e_mostram_tempo():
    saida = _run("reproduzir_tudo.py", "--listar", "--extras")
    nomes = [linha.split()[0] for linha in saida.splitlines() if linha.startswith(("fraudar", "rede", "ilustracoes",
                                                                                  "notas", "graphify", "relatorio"))]
    assert nomes[0] == "fraudar" and nomes[1:4] == ["rede", "ilustracoes", "notas"] and nomes[-1] == "relatorio"
    assert "total estimado: ~" in saida and "obsidian://open?path=" in saida
    assert "rede_completa" not in _run("reproduzir_tudo.py", "--listar")  # sem --extras, só os resultados
    assert "obsidian://" not in _run("reproduzir_tudo.py", "--listar", "--extras", "--sem-abrir")


def test_reproduzir_tudo_roda_so_as_etapas_pedidas(tmp_path):
    _run("reproduzir_tudo.py", "--rapido", "--etapas", "dataset", "experimento",
         "--dados", str(tmp_path / "synthetic"), "--saida", str(tmp_path / "reports"))
    assert (tmp_path / "synthetic" / "dataset_meta.json").exists()
    assert (tmp_path / "processed" / "features.csv").exists()
    assert (tmp_path / "reports" / "03_modelos" / "results" / "metricas.csv").exists()
    assert not (tmp_path / "reports" / "04_avaliacao" / "results" / "robustez_resumo.csv").exists()


def test_validar_realismo(tmp_path):
    bcb = tmp_path / "bcb"
    bcb.mkdir()
    # agregados no formato dos dados abertos do Pix (ver pixfraud.bcb), com números redondos
    pd.DataFrame({"AnoMes": 202506, "PAG_PFPJ": ["PF", "PF", "PJ", "PJ"], "REC_PFPJ": ["PF", "PJ", "PF", "PJ"],
                  "NATUREZA": ["P2P", "P2B", "B2P", "B2B"], "VALOR": [2000.0, 500.0, 900.0, 4000.0],
                  "QUANTIDADE": [10, 5, 3, 2]}).to_csv(bcb / "transacoes_202506.csv", index=False)
    pd.DataFrame({"AnoMes": [202506], "Qtdecontestacoesaceitasacada100mil": [5.0],
                  "ValorPixcontestadosaceitos": [2000.0], "Qtdecontestacoesaceitas": [1]}).to_csv(
        bcb / "fraudes_202506.csv", index=False)
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    _run("validar_realismo.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--cenarios", "base", "--sementes", "2", "--amostras-nulas", "3",
         "--bcb", str(bcb), "--saida", str(tmp_path))
    comparison = pd.read_csv(tmp_path / "results" / "realismo_comparacao.csv").set_index("estatistica")
    assert comparison.loc["fracao_p2b", "bcb"] == pytest.approx(1 / 3)
    assert comparison.loc["ticket_p2p", "bcb"] == pytest.approx(200.0)
    assert comparison.loc["fracao_pj_pagadora", "bcb"] == pytest.approx(0.25)
    assert comparison["p_equivalencia"].dropna().between(0, 1).all()
    structure = pd.read_csv(tmp_path / "results" / "realismo_estrutura.csv")
    assert set(structure["estatistica"]) == {"reciprocidade", "transitividade"}
    _check_metadata(tmp_path / "results" / "realismo_meta.json", cenarios={"base"})


def test_inferencia_atributos(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    _run("inferencia_atributos.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--cenarios", "base", "dificil", "--sementes", "2", "--saida", str(tmp_path))
    runs = pd.read_csv(tmp_path / "results" / "inferencia_execucoes.csv")
    assert set(runs["semente"]) == {1001, 1002}  # só as sementes de validação
    assert set(runs["teste"]) == {"fraude", "papeis", "categorica"}
    roles = pd.read_csv(tmp_path / "results" / "inferencia_papeis.csv")
    assert roles["efeito_medio"].between(0, 1).all() and roles["sementes_significativas"].between(0, 2).all()
    assert (tmp_path / "results" / "inferencia_dunn.csv").exists()
    assert (tmp_path / "figures" / "inferencia_papeis.png").stat().st_size > 0
    _check_metadata(tmp_path / "results" / "inferencia_meta.json", cenarios={"base", "dificil"})


def test_testes_por_padrao(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS + "lavagem: {collector_cashout: true, laundering_typologies: "
                                            "[cadeia, ciclo, espalha_junta]}\n", encoding="utf-8")
    _run("testes_por_padrao.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--cenario", "lavagem", "--quadrilhas", "4", "--sementes-validacao", "1",
         "--sementes-teste", "1", "--amostras-nulas", "3", "--saida", str(tmp_path))
    results = tmp_path / "results"
    mw = pd.read_csv(results / "testes_padrao_mw.csv")
    assert {"golpe", "saida"} <= set(mw["padrao"]) and set(mw["semente"]) == {1001}
    assert mw["p ajustado (Holm)"].between(0, 1).all()
    assert (pd.read_csv(results / "testes_padrao_nulo.csv")["estatistica"] == "densidade").any()
    models = pd.read_csv(results / "testes_padrao_modelos.csv")
    assert set(models["semente"]) == {1} and models["recall_top_k"].dropna().between(0, 1).all()
    _check_metadata(results / "testes_padrao_meta.json")


def test_ilustrar_testes(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    # AP de 4 modelos em 5 sementes, como em modelos_execucoes.csv
    # (a diferença entre modelos varia por semente: constante, o histograma dela não tem largura)
    rows = [{"cenario": "base", "semente": s, "modelo": m, "average_precision": ap * (1 + 0.05 * s)}
            for s in range(1, 6) for m, ap in (("dbscan", 0.2), ("random_forest", 0.6), ("ecod", 0.3), ("pca", 0.25))]
    pd.DataFrame(rows).to_csv(tmp_path / "execucoes.csv", index=False)
    _run("ilustrar_testes.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--cenario", "base", "--execucoes", str(tmp_path / "execucoes.csv"),
         "--saida", str(tmp_path))
    for stage in ("01_dados", "02_exploracao", "03_modelos", "04_avaliacao"):
        assert (tmp_path / stage / "figures" / f"testes_{stage}.png").stat().st_size > 0


def test_avaliar_externo(tmp_path):
    # um dataset sintético pequeno fazendo o papel de dataset externo, com o papel como "tipologia"
    accounts, transactions = generate_dataset(SimulationConfig(n_people=200, n_merchants=10, n_days=6, n_rings=3,
                                                               victims_per_ring=5))
    data = tmp_path / "externo"
    save_dataset(accounts, transactions, data)
    fraud = accounts[accounts["is_fraud"]]
    fraud[["account_id", "role"]].rename(columns={"role": "typology"}).to_csv(data / "patterns.csv", index=False)
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    args = ["--config", str(tmp_path / "config.yaml"), "--dados", str(data), "--dias-janela", "2",
            "--min-fraudes", "1", "--saida", str(tmp_path / "saida")]
    first = _run("avaliar_externo.py", *args, "--modelos", "isolation_forest")
    assert "reaproveitada" not in first
    # um detector novo não é esquecido: a janela salva é completada só com os que faltam
    assert "reaproveitada" not in _run("avaliar_externo.py", *args)
    assert "reaproveitada" in _run("avaliar_externo.py", *args)  # agora tudo já está salvo

    runs = pd.read_csv(tmp_path / "saida" / "results" / "externo_execucoes.csv")
    assert runs["janela"].nunique() >= 1 and set(runs["modelo"]) == set(DETECTORS)
    typologies = pd.read_csv(tmp_path / "saida" / "results" / "externo_tipologias.csv")
    assert set(typologies["typology"]) <= {"laranja", "intermediario", "coletor"}
    assert typologies["recall_at_k"].between(0, 1).all()
    assert (tmp_path / "saida" / "figures" / "externo_tipologias.png").exists()
    _check_metadata(tmp_path / "saida" / "results" / "externo_meta.json")


def test_avaliar_deteccao_online(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    args = ["--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios", str(tmp_path / "cenarios.yaml"),
            "--cenarios", "dificil", "--sementes", "2", "--frequencia", "12h", "--conjuntos", "tabular", "grafo",
            "--saida", str(tmp_path)]
    _run("avaliar_deteccao_online.py", *args)
    runs = pd.read_csv(tmp_path / "results" / "online_execucoes.csv")
    assert set(runs["atributos"]) == {"tabular", "grafo", "oráculo"}
    recovered = runs[["recuperado_1h", "recuperado_6h", "recuperado_24h"]]
    assert recovered.stack().between(0, 1 + 1e-9).all()  # soma de pedaços: arredondamento
    assert (runs["recuperado_1h"] <= runs["recuperado_24h"] + 1e-9).all()  # mais prazo, mais dinheiro retido
    assert len(list((tmp_path / "results" / "online_cortes").glob("*.csv"))) == 2
    assert (tmp_path / "figures" / "online_deteccao.png").exists()
    assert _check_metadata(tmp_path / "results" / "online_meta.json")["saque"] == ["1h", "6h", "24h"]


def test_avaliar_atributos(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    _run("avaliar_atributos.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--cenarios", "dificil", "--sementes", "2", "--conjunto", "grafo",
         "--saida", str(tmp_path))
    ablation = pd.read_csv(tmp_path / "results" / "atributos_ablacao.csv")
    assert len(ablation) == 2 * len(DETECTORS) * 6  # sementes × detectores × atributos do conjunto "grafo"
    ceiling = pd.read_csv(tmp_path / "results" / "atributos_teto.csv")
    expected = {*DETECTORS, *SUPERVISED_MODELS}
    assert expected <= set(ceiling["modelo"]) and set(ceiling["modelo"]) - expected <= {"graphsage"}
    assert ceiling["average_precision"].between(0, 1).all()
    _check_metadata(tmp_path / "results" / "atributos_meta.json", cenarios={"dificil"})
    for figure in ("atributos_ablacao.png", "atributos_teto.png"):
        assert (tmp_path / "figures" / figure).exists()


def test_avaliar_propagacao(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    _run("avaliar_propagacao.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--cenarios", "dificil", "--sementes", "2", "--fracoes", "0.25",
         "--saida", str(tmp_path))
    runs = pd.read_csv(tmp_path / "results" / "propagacao_execucoes.csv")
    assert set(runs["metodo"]) == {"propagacao", "propagacao_relativa", "label_spreading", "completo_dbscan",
                                   "temporal_if", "combinado", "label_spreading_combinado"}
    assert runs["average_precision"].between(0, 1).all()
    assert (runs["fraudes_conhecidas"] >= 1).all()
    comparisons = pd.read_csv(tmp_path / "results" / "propagacao_comparacoes.csv")
    assert {"combinado - completo_dbscan", "label_spreading - propagacao_relativa"} <= set(comparisons["comparação"])
    _check_metadata(tmp_path / "results" / "propagacao_meta.json", cenarios={"dificil"})
    assert (tmp_path / "figures" / "propagacao_average_precision.png").exists()

    # fraudes conhecidas pelas contestações (MED), e não sorteadas
    (tmp_path / "contestado.yaml").write_text("contestado: {p_contested: 1.0, contest_delay_h: 1}\n", encoding="utf-8")
    out = tmp_path / "contestacao"
    _run("avaliar_propagacao.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "contestado.yaml"), "--cenarios", "contestado", "--sementes", "2", "--conhecidas",
         "contestacao", "--saida", str(out))
    contested = pd.read_csv(out / "results" / "propagacao_execucoes.csv")
    assert set(contested["conhecidas"]) == {"contestacao"}


def test_avaliar_modelos(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    _run("avaliar_modelos.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--cenarios", "base", "dificil", "--sementes", "2", "--processos", "2",
         "--saida", str(tmp_path))
    runs = pd.read_csv(tmp_path / "results" / "modelos_execucoes.csv")
    assert {*DETECTORS, "fraudar", "node2vec_if", "label_spreading", "random_forest"} <= set(runs["modelo"])
    # todos os modelos avaliados nas mesmas contas, em cada semente
    assert runs.groupby(["cenario", "semente"])["contas_avaliadas"].nunique().eq(1).all()
    assert runs["average_precision"].between(0, 1).all()
    comparisons = pd.read_csv(tmp_path / "results" / "modelos_comparacoes.csv")
    assert "ecod - dbscan" in set(comparisons["comparação"])
    _check_metadata(tmp_path / "results" / "modelos_meta.json", cenarios={"base", "dificil"})
    for figure in ("modelos_average_precision.png", "modelos_comparacoes.png", "modelos_diferenca_critica.png"):
        assert (tmp_path / "figures" / figure).stat().st_size > 0
    # Friedman por cenário, testes contra o acaso e Kruskal-Wallis entre os cenários
    friedman = pd.read_csv(tmp_path / "results" / "modelos_friedman.csv")
    assert set(friedman["cenario"]) == {"base", "dificil"} and (friedman["diferença crítica"] > 0).all()
    assert {"p_permutacao", "p_hipergeometrico"} <= set(runs.columns) and runs["p_permutacao"].between(0, 1).all()
    assert len(pd.read_csv(tmp_path / "results" / "modelos_acaso.csv")) == runs.groupby(["cenario", "modelo"]).ngroups
    assert (tmp_path / "results" / "modelos_cenarios_kw.csv").exists()
    _run("avaliar_modelos.py", "--so-figuras", "--saida", str(tmp_path))  # redesenha só a partir dos CSVs


def test_avaliar_fraudar(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    _run("avaliar_fraudar.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--cenarios", "base", "dificil", "--sementes", "2", "--saida", str(tmp_path))
    runs = pd.read_csv(tmp_path / "results" / "fraudar_execucoes.csv")
    assert set(runs["metodo"]) == {"fraudar", "completo_dbscan", "combinado"}
    assert runs["average_precision"].between(0, 1).all() and runs["cobertura"].between(0, 1).all()
    comparisons = pd.read_csv(tmp_path / "results" / "fraudar_comparacoes.csv")
    assert "fraudar - completo_dbscan" in set(comparisons["comparação"])
    _check_metadata(tmp_path / "results" / "fraudar_meta.json", cenarios={"base", "dificil"})
    assert (tmp_path / "figures" / "fraudar_average_precision.png").exists()


def test_avaliar_gnn(tmp_path):
    _require_torch()
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    _run("avaliar_gnn.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--cenarios", "base", "--sementes", "2", "--epocas", "20",
         "--saida", str(tmp_path))
    runs = pd.read_csv(tmp_path / "results" / "gnn_execucoes.csv")
    assert {"dominant_completo", "sage_tabular", "rf_tabular"} <= set(runs["metodo"])
    assert runs["average_precision"].between(0, 1).all()
    comparisons = pd.read_csv(tmp_path / "results" / "gnn_comparacoes.csv")
    assert "sage_tabular - rf_tabular" in set(comparisons["comparação"])
    _check_metadata(tmp_path / "results" / "gnn_meta.json", cenarios={"base"})
    assert (tmp_path / "figures" / "gnn_average_precision.png").exists()


def test_avaliar_gnn_rotulos(tmp_path):
    _require_torch()
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    _run("avaliar_gnn_rotulos.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--cenarios", "base", "--sementes", "2", "--fracoes", "0.25",
         "--epocas", "20", "--saida", str(tmp_path))
    runs = pd.read_csv(tmp_path / "results" / "gnn_rotulos_execucoes.csv")
    assert {"sage_tabular", "rf_tabular", "propagacao_combinado"} <= set(runs["metodo"])
    assert runs["average_precision"].between(0, 1).all() and (runs["fraudes_conhecidas"] >= 1).all()
    comparisons = pd.read_csv(tmp_path / "results" / "gnn_rotulos_comparacoes.csv")
    assert "sage_tabular - rf_tabular" in set(comparisons["comparação"])
    _check_metadata(tmp_path / "results" / "gnn_rotulos_meta.json", cenarios={"base"})
    assert (tmp_path / "figures" / "gnn_rotulos_average_precision.png").exists()


def test_gerar_relatorio(tmp_path):
    pytest.importorskip("pypandoc")
    out = tmp_path / "relatorio.html"
    _run("gerar_relatorio.py", "--formato", "html", "--saida", str(out))
    html = out.read_text(encoding="utf-8")
    assert "Referências" in html and "???" not in html  # "???" = chave de citação que não existe no .bib


def test_investigar_falsos_positivos(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    out = _run("investigar_falsos_positivos.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
               str(tmp_path / "cenarios.yaml"), "--cenarios", "base", "dificil", "--sementes", "2", "--top", "5",
               "--dados", str(tmp_path / "nada"), "--saida", str(tmp_path))
    assert "comércios" in out
    roles = pd.read_csv(tmp_path / "results" / "falsos_positivos_papeis.csv")
    assert set(roles["modelo"]) == set(DETECTORS) and set(roles["cenario"]) == {"base", "dificil"}
    assert (roles["falsos_positivos"] == roles[["comercio", "vitima", "normal"]].sum(axis=1)).all()
    every_role = ["laranja", "intermediario", "coletor", "comercio", "vitima", "normal"]
    assert (roles[every_role].sum(axis=1) == roles["k"]).all()
    top = pd.read_csv(tmp_path / "results" / "falsos_positivos_top.csv")
    assert top.groupby(["cenario", "modelo"]).size().eq(5).all()
    assert (tmp_path / "figures" / "falsos_positivos_comercio.png").stat().st_size > 0
    _check_metadata(tmp_path / "results" / "falsos_positivos_meta.json", cenarios={"base", "dificil"})


def test_investigar_calibrado(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(
        "realista: {quiet_fraction: 0.3}\n"
        "calibrado: {quiet_fraction: 0.3, n_people: 200, employees_per_merchant: 3, p_organizer: 0.1}\n",
        encoding="utf-8")
    _run("investigar_calibrado.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--sementes", "2", "--taxa", "0.05", "--saida", str(tmp_path))
    results = tmp_path / "results"
    runs = pd.read_csv(results / "calibrado_execucoes.csv")
    assert runs.groupby(["cenario", "semente", "atributos", "modelo"])["variante"].nunique().eq(7).all()
    assert runs[["average_precision", "ap_mesma_taxa"]].stack().between(0, 1).all()
    # tirar contas da avaliação só pode tirar legítimas
    assert runs.groupby(["cenario", "semente"])["fraudes"].nunique().eq(1).all()
    queue = pd.read_csv(results / "calibrado_fila.csv")
    per_run = queue.groupby(["cenario", "semente", "atributos", "modelo", "variante"])["fracao_das_legitimas"].sum()
    assert per_run.sub(1).abs().lt(1e-9).all()  # todo mundo que não é fraude cai em exatamente um grupo
    for name in ("calibrado_fila.png", "calibrado_mudancas.png"):
        assert (tmp_path / "figures" / name).stat().st_size > 0
    meta = _check_metadata(results / "calibrado_meta.json")
    # desligar o grupo devolve o valor do realista (aqui, o padrão do gerador)
    assert "employees_per_merchant" not in meta["cenarios"]["calibrado_sem_salarios"]
    assert meta["cenarios"]["realista_com_salarios"]["employees_per_merchant"] == 3


def _two_scenarios(tmp_path) -> list[str]:
    """Configuração pequena com um ``realista`` e um ``calibrado`` de mentira, como argumentos de script."""
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text("realista: {quiet_fraction: 0.3, n_days: 10}\n"
                                            "calibrado: {quiet_fraction: 0.3, employees_per_merchant: 3, n_days: 10}\n",
                                            encoding="utf-8")
    return ["--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios", str(tmp_path / "cenarios.yaml"),
            "--saida", str(tmp_path)]


def test_investigar_salario(tmp_path):
    _run("investigar_salario.py", *_two_scenarios(tmp_path), "--sementes", "2")
    results = tmp_path / "results"
    effects = pd.read_csv(results / "salario_efeitos.csv")
    assert set(effects["rede"]) == {"original", "sem_salario"} and effects["delta"].between(-1, 1).all()
    swaps = pd.read_csv(results / "salario_trocas.csv")
    assert {"original", "sem_salario", "sem_pj_para_pf", "sem_envios_de_pj"} <= set(swaps["atributos"])
    assert swaps["average_precision"].between(0, 1).all()
    assert (tmp_path / "figures" / "salario_atributos.png").stat().st_size > 0
    _check_metadata(results / "salario_meta.json", cenarios={"realista_com_salarios", "calibrado"})
    assert not (tmp_path / "logs" / "salario").exists()  # o progresso é apagado quando termina


def test_avaliar_fraude_pj(tmp_path):
    _run("avaliar_fraude_pj.py", *_two_scenarios(tmp_path), "--sementes", "2")
    results = tmp_path / "results"
    runs = pd.read_csv(results / "fraude_pj_execucoes.csv")
    assert set(runs["semente"]) == {101, 102}
    ap = runs.pivot_table(index=["semente", "atributos", "modelo"], columns=["variante", "cenario"],
                          values="average_precision")
    # sem usar o tipo da conta, trocar PF por PJ não muda nada; jogar as PJ para o fim perde tudo
    pd.testing.assert_series_equal(ap["original"]["pj_0"], ap["original"]["pj_100"], check_names=False)
    assert ap["so_pf"]["pj_100"].lt(ap["so_pf"]["pj_0"]).all()
    assert (tmp_path / "figures" / "fraude_pj.png").stat().st_size > 0
    _check_metadata(results / "fraude_pj_meta.json")


def test_testes_por_padrao_externo(tmp_path):
    # um dataset sintético fazendo o papel do AMLworld, com os Pix de cada cenário como "tentativa"
    accounts, tx = generate_dataset(SimulationConfig(n_people=150, n_merchants=8, n_days=5, n_rings=3,
                                                     victims_per_ring=5))
    for column in ("sender", "receiver"):
        tx[column] = "1_" + tx[column]
    accounts["account_id"] = "1_" + accounts["account_id"]
    tx["timestamp"] = tx["timestamp"].dt.floor("min")
    save_dataset(accounts, tx, tmp_path / "externo")
    lines = []
    for name, group in zip(("GATHER-SCATTER", "STACK"), (tx[tx["is_fraud"]].iloc[::2], tx[tx["is_fraud"]].iloc[1::2]),
                           strict=True):
        lines.append(f"BEGIN LAUNDERING ATTEMPT - {name}")
        lines += [f"{t.timestamp:%Y/%m/%d %H:%M},001,{t.sender[2:]},001,{t.receiver[2:]},{t.amount},US Dollar,"
                  f"{t.amount},US Dollar,ACH,1" for t in group.itertuples()]
        lines.append(f"END LAUNDERING ATTEMPT - {name}\n")
    (tmp_path / "padroes.txt").write_text("\n".join(lines), encoding="utf-8")
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    _run("testes_por_padrao_externo.py", "--config", str(tmp_path / "config.yaml"), "--dados",
         str(tmp_path / "externo"), "--padroes", str(tmp_path / "padroes.txt"), "--amostras-nulas", "3",
         "--amostra-legitimas", "50", "--modelos", "pca", "--saida", str(tmp_path))
    results = tmp_path / "results"
    kept = pd.read_csv(results / "h8_recorte.csv")
    assert set(kept["typology"]) == {"gather_scatter", "stack"}
    marks = pd.read_csv(results / "h8_marcas.csv")
    assert set(marks["referencia"]) == {"legitimas", "mesmo_grau"} and marks["delta de Cliff"].between(-1, 1).all()
    # contra contas de mesmo grau, o grau não é testado: seria igual por construção
    assert not marks.loc[marks["referencia"] == "mesmo_grau", "atributo"].isin(["in_degree", "out_degree"]).any()
    assert pd.read_csv(results / "h8_modelos.csv")["recall_top_k"].between(0, 1).all()
    assert (tmp_path / "figures" / "h8_marcas.png").stat().st_size > 0
    _check_metadata(results / "h8_meta.json")


def test_avaliar_conformal(tmp_path):
    _run("avaliar_conformal.py", *_two_scenarios(tmp_path), "--sementes", "2", "--meses", "2", "--meses-treino", "2",
         "--cenarios", "calibrado", "--conjuntos", "temporal")
    results = tmp_path / "results"
    runs = pd.read_csv(results / "conformal_execucoes.csv")
    assert runs["semente"].nunique() == 2 and runs[["fdp", "recall"]].stack().between(0, 1).all()
    assert (runs["falsos"] <= runs["marcadas"]).all()
    flagged = runs[runs["calibracao"] != "topo"].pivot_table(index=["semente", "modelo", "calibracao"], columns="q",
                                                              values="marcadas")
    assert (flagged[0.05] <= flagged[0.2]).all()  # aceitar mais alarmes falsos nunca marca menos contas
    # fraude escondida na calibração só pode aumentar os p-valores, e portanto marcar menos
    table = flagged[0.2].unstack("calibracao")
    assert (table["suja"] <= table["limpa"]).all()
    assert (tmp_path / "figures" / "conformal.png").stat().st_size > 0
    _check_metadata(results / "conformal_meta.json", cenarios={"calibrado"})


def test_avaliar_janelas_de_1h(tmp_path):
    _run("avaliar_janelas_de_1h.py", *_two_scenarios(tmp_path), "--sementes", "2", "--sementes-online", "2",
         "--cenarios", "calibrado")
    results = tmp_path / "results"
    runs = pd.read_csv(results / "janelas_1h_execucoes.csv")
    assert runs["atributos"].nunique() == 8 and runs["average_precision"].between(0, 1).all()
    online = pd.read_csv(results / "janelas_1h_online.csv")
    found = online.pivot_table(index=["semente", "atributos", "modelo"], columns="ritmo", values="contas_revisadas")
    # com a mesma lista, olhar mais vezes só pode mostrar mais contas diferentes
    assert (found["1h_mesma_lista"] >= found["6h"]).all() and (found["1h_mesma_lista"] >= found["1h_lista_curta"]).all()
    assert (tmp_path / "figures" / "janelas_1h.png").stat().st_size > 0
    _check_metadata(results / "janelas_1h_meta.json", cenarios={"calibrado"})


def test_auditar_papeis(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS + "sorteado: {estrutura_aleatoria: true}\n", encoding="utf-8")
    save_dataset(*generate_dataset(SimulationConfig(n_people=150, n_merchants=8, n_days=4, n_rings=2)),
                 tmp_path / "dados")
    _run("auditar_papeis.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--sementes", "2", "--dados", str(tmp_path / "dados"),
         "--saida", str(tmp_path))
    summary = pd.read_csv(tmp_path / "results" / "auditoria_resumo.csv")
    assert len(summary) == 1 + 3 * 2  # o dataset gravado e 2 sementes de cada cenário
    random = summary[summary["cenario"] == "sorteado"]
    assert random["violacoes"].eq(0).all() and random["quadrilhas"].ge(1).all()
    profiles = pd.read_csv(tmp_path / "results" / "auditoria_perfis.csv", index_col=0)
    assert profiles.loc["comercio", "pagou_a"].min() == 0  # no base, o comércio só recebe
    _check_metadata(tmp_path / "results" / "auditoria_meta.json", cenarios={"base", "dificil", "sorteado"})


def test_gerar_dataset_com_estrutura_aleatoria(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    out = _run("gerar_dataset.py", "--config", str(tmp_path / "config.yaml"), "--saida", str(tmp_path),
               "--seed", "3", "--aleatorio")
    assert "estrutura sorteada" in out
    meta = json.loads((tmp_path / "dataset_meta.json").read_text(encoding="utf-8"))
    assert meta["estrutura"]["estrutura_aleatoria"] and meta["estrutura"]["quadrilhas"]
    accounts = pd.read_csv(tmp_path / "accounts.csv")
    assert (accounts["role"] == "coletor").sum() == len(meta["estrutura"]["quadrilhas"])


def test_comparar_dataset_realista(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(SCENARIOS, encoding="utf-8")
    _run("comparar_dataset_realista.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--cenarios", "base", "dificil", "--sementes", "2", "--saida", str(tmp_path))
    runs = pd.read_csv(tmp_path / "results" / "pix_real_execucoes.csv")
    assert len(runs) == 2 * 2 * 2 * 7  # cenários × sementes × modelos × conjuntos
    assert (runs["achadas_por_rede"] <= runs["fraudes"]).all()
    comparisons = pd.read_csv(tmp_path / "results" / "pix_real_comparacoes.csv")
    assert "completo_tempo - completo" in set(comparisons["comparação"])
    assert (tmp_path / "figures" / "pix_real.png").stat().st_size > 0
    _check_metadata(tmp_path / "results" / "pix_real_meta.json", cenarios={"base", "dificil"})


def test_padroes_no_tempo(tmp_path):
    (tmp_path / "config.yaml").write_text(CONFIG, encoding="utf-8")
    (tmp_path / "cenarios.yaml").write_text(
        "aleatorio: {laundering_typologies: [cadeia, ciclo, espalha_junta, bipartido]}\n", encoding="utf-8")
    _run("padroes_no_tempo.py", "--config", str(tmp_path / "config.yaml"), "--arquivo-cenarios",
         str(tmp_path / "cenarios.yaml"), "--variantes", "aleatorio", "--sementes", "2", "--quadrilhas", "8",
         "--saida", str(tmp_path))
    summary = pd.read_csv(tmp_path / "results" / "padroes_tempo_resumo.csv")
    assert set(summary["medida"]) == {"antiga", "no_tempo"} and set(summary["referencia"]) == {"legitimas", "controle"}
    assert summary["delta_medio"].between(-1, 1).all()
    assert (tmp_path / "figures" / "padroes_tempo.png").stat().st_size > 0
