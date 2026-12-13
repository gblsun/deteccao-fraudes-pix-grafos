# Graph Report - deteccao-fraudes-pix-grafos  (2026-12-13)

## Corpus Check
- 285 files · ~170,701 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 3, .bib 1)

## Summary
- 2838 nodes · 7079 edges · 173 communities (150 shown, 23 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 812 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3143eaaa`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- audit_roles
- modelos
- test_scripts.py
- flow.py
- Testes
- explorer.py
- external.py
- test_docs.py
- _plot_models
- gerar_historico.py
- _evaluate
- test_simulation.py
- generate_network
- draw_graph
- time
- investigar_calibrado.py
- network.py
- Histórico de mudanças
- main
- simulacao
- buscar.py
- out_of_fold_scores
- Classes e funções
- Configurações
- _plot_roles
- test_temporal.py
- graph_from_csv
- simulacao
- fraudar_scores
- pixfraud
- test_patterns.py
- simulation.py
- sem_valor
- tuning/__init__.py
- patterns.py
- Plano de testes estatísticos
- label_spreading
- build_features
- build_graph
- test_experiment.py
- stats.py
- gerar_ilustracoes.py
- mapa-do-codigo.md
- supervised/__init__.py
- Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning
- Cola: teoria dos grafos × NetworkX
- test_bcb.py
- gnn.py
- Modelos usados na pesquisa (e outros que caberiam)
- _stage_evaluation
- Detection
- testes.md
- pca
- graphsage_directed.py
- Fluxo da pesquisa
- pytest
- ast
- unsupervised/__init__.py
- subprocess
- Param
- fraudar
- SimulationConfig
- Módulos
- Modelos
- calibrado
- max_leaf_nodes
- _profile
- _plot_share
- aleatorio
- null_model_test
- reproduzir_tudo.py
- _fraud_ring
- modelos
- evaluate
- explorador.py
- stats.py
- load_dataset
- Classes e funções
- Instruções para agentes
- Resultados
- paired_comparison
- Glossário
- compare_groups
- load_dataset
- exportar_grafo_de_notas.py
- detect_communities
- A rede Pix dentro do cofre
- autoencoder
- test_graph_models.py
- pixfraud/README.md
- make_random_forest
- _grafo_de_notas
- `scripts/04_avaliacao/`
- test_flow.py
- Módulos
- choose
- Classes e funções
- `pixfraud.models.unsupervised.neural.dominant`
- dimensions
- isolation_forest
- Path
- test_features.py
- n_clusters
- pandas
- json
- test_gnn.py
- negativos_dificeis
- test_tuning.py
- gerar_relatorio.py
- Mapa
- test_app.py
- pixfraud.graph_models.md
- pattern_tests
- alpha
- quadrilhas_realistas
- Documentar
- local_outlier_factor
- pca
- plot_value_matrix
- holm_correction
- _plot_degrees
- _plot_typologies
- _plot
- pixfraud.models.md
- `scripts/ferramentas/`
- test_explorer.py
- Mapa do código
- _plot
- autoencoder
- isolation_forest
- test_online.py
- structural_null
- one_class_svm
- contingency_test
- `pixfraud.flow`
- dbscan
- gradient_boosting
- kmeans
- random_forest
- experimento_otimizado.yaml
- atributos
- main
- pixfraud.gnn.md
- min_samples
- n_neighbors
- coletor_ativo
- repasse_lento
- gamma
- realista
- com_inativos
- `pixfraud.models.unsupervised.proximity.kmeans`
- `scripts/03_modelos/`
- Documentação da pesquisa
- Revisão bibliográfica
- test_exploration.py
- ecod
- roles_with_victims
- _plot_ceiling
- pixfraud.models.supervised.md
- one_class_svm.py
- `scripts/01_dados/`
- _attach_roles
- _plot
- `pixfraud.anomaly`
- `pixfraud`
- codigo/README.md
- _known_frauds
- compare_with_reference
- `scripts/05_interpretacao/`
- _has_look_alikes
- scripts/README.md

## God Nodes (most connected - your core abstractions)
1. `generate_dataset()` - 73 edges
2. `Módulos` - 57 edges
3. `simulacao` - 40 edges
4. `simulacao` - 39 edges
5. `Detection` - 36 edges
6. `SimulationConfig` - 35 edges
7. `prepare_matrix()` - 35 edges
8. `prepare()` - 32 edges
9. `build_graph()` - 31 edges
10. `with_overrides()` - 31 edges

## Surprising Connections (you probably didn't know these)
- ``model_scores` (função)` --references--> `Prepared`  [INFERRED]
  docs/codigo/pixfraud.tuning.search.md → src/pixfraud/experiment.py
- `Outros modelos que caberiam nesta pesquisa` --references--> `Detection`  [INFERRED]
  docs/modelos.md → src/pixfraud/models/base.py
- ``SimulationConfig` (classe)` --references--> `SimulationConfig`  [INFERRED]
  docs/codigo/pixfraud.simulation.md → src/pixfraud/simulation.py
- ``draw_graph` (função)` --references--> `draw_graph()`  [INFERRED]
  docs/codigo/pixfraud.visualization.md → src/pixfraud/visualization.py
- ``plot_heat_graph` (função)` --references--> `plot_heat_graph()`  [INFERRED]
  docs/codigo/pixfraud.visualization.md → src/pixfraud/visualization.py

## Import Cycles
- 4-file cycle: `src/pixfraud/models/__init__.py -> src/pixfraud/models/unsupervised/__init__.py -> src/pixfraud/models/unsupervised/neural/__init__.py -> src/pixfraud/models/unsupervised/neural/dominant.py -> src/pixfraud/models/__init__.py`

## Communities (173 total, 23 thin omitted)

### Community 0 - "audit_roles"
Cohesion: 0.08
Nodes (23): `audit_roles` (função), Classes e funções, `draw_structure` (função), Funções internas, `generate_dataset` (função), `load_config` (função), `load_dataset` (função), `pixfraud.simulation` (+15 more)

### Community 1 - "modelos"
Cohesion: 0.04
Nodes (46): contamination, max_iter, seed, eps, eps_quantile, max_exact, min_samples, contamination (+38 more)

### Community 2 - "test_scripts.py"
Cohesion: 0.20
Nodes (29): [`test_scripts.py`](../../tests/test_scripts.py), _check_metadata(), _require_torch(), _run(), test_auditar_papeis(), test_avaliar_atributos(), test_avaliar_cenarios(), test_avaliar_cenarios_acrescentar_junta_aos_salvos() (+21 more)

### Community 3 - "flow.py"
Cohesion: 0.17
Nodes (7): Fluxo máximo e corte mínimo, main(), _as_list(), blocking_accounts(), blocking_cut(), _flow_network(), relevant_accounts()

### Community 4 - "Testes"
Cohesion: 0.09
Nodes (16): `checkpoint_flags` (função), Classes e funções, `exposure_times` (função), `first_flags` (função), `pixfraud.online`, Quem usa este módulo, `recovered_amount` (função), `relevant_checkpoints` (função) (+8 more)

### Community 5 - "explorer.py"
Cohesion: 0.12
Nodes (15): Classes e funções, `community_layout` (função), `explorer_payload` (função), Funções internas, `network_explorer_html` (função), `pixfraud.explorer`, Quem usa este módulo, `save_network_explorer` (função) (+7 more)

### Community 6 - "external.py"
Cohesion: 0.08
Nodes (26): Classes e funções, Funções internas, `load_amlworld` (função), `load_paysim` (função), `pattern_accounts` (função), `pixfraud.external`, Quem usa este módulo, `time_windows` (função) (+18 more)

### Community 7 - "test_docs.py"
Cohesion: 0.08
Nodes (24): [`test_docs.py`](../../tests/test_docs.py), A skill `/documentar`, Abrir, Busca única nos dois grafos, Cores do grafo, por tipo de nota, Grafo de conhecimento do código (Graphify), Notas da pesquisa no Obsidian, Para agentes e ferramentas de IA (+16 more)

### Community 8 - "_plot_models"
Cohesion: 0.16
Nodes (7): _chance_table(), _evaluate(), _evaluate_star(), main(), _plot_comparisons(), _plot_critical_difference(), _plot_models()

### Community 9 - "gerar_historico.py"
Cohesion: 0.15
Nodes (9): build_history(), days_of(), describe_files(), is_shallow(), kind_of(), main(), read_commits(), render_day() (+1 more)

### Community 10 - "_evaluate"
Cohesion: 0.14
Nodes (14): `friedman_models` (função), Funções internas, `permutation_test_metric` (função), `pixfraud.stats`, Quem usa este módulo, `topk_hypergeom` (função), Teste de permutação, O modelo é melhor que o acaso? (+6 more)

### Community 11 - "test_simulation.py"
Cohesion: 0.12
Nodes (31): [`test_simulation.py`](../../tests/test_simulation.py), generate_dataset(), test_checkpoint_flags_budget(), calibrated(), dataset(), test_calibrated_scenario_matches_bcb_numbers(), test_collector_payouts_and_cashout_are_alternatives(), test_collector_payouts_empties_the_collector() (+23 more)

### Community 12 - "generate_network"
Cohesion: 0.14
Nodes (13): `all_model_scores` (função), Classes e funções, `generate_network` (função), `network_summary` (função), `picker_entries` (função), `pixfraud.exploration`, Quem usa este módulo, `rank_models` (função) (+5 more)

### Community 13 - "draw_graph"
Cohesion: 0.13
Nodes (13): Funções internas, `graph_html` (função), `pixfraud.visualization`, Quem usa este módulo, `save_graph` (função), draw_graph(), _format_amount(), graph_html() (+5 more)

### Community 14 - "time"
Cohesion: 0.08
Nodes (32): main(), main(), main(), main(), main(), main(), main(), main() (+24 more)

### Community 15 - "investigar_calibrado.py"
Cohesion: 0.11
Nodes (8): _legit_group(), main(), _one_network(), _plot_changes(), _plot_queue(), _scenarios(), _shares(), _standardize_by_type()

### Community 16 - "network.py"
Cohesion: 0.08
Nodes (29): Classes e funções, `compare_network_models` (função), `component_summary` (função), `degree_sequence` (função), `fit_power_law` (função), Funções internas, `giant_component` (função), `pixfraud.network` (+21 more)

### Community 17 - "Histórico de mudanças"
Cohesion: 0.11
Nodes (18): 01/10/2026, 02/10/2026, 06/10/2026, 08/10/2026, 12/10/2026, 12/12/2026, 13/10/2026, 13/12/2026 (+10 more)

### Community 18 - "main"
Cohesion: 0.14
Nodes (9): _convergence(), _draws(), main(), _one_seed(), _paired_needs(), _plot(), _run(), _seeds_for_power() (+1 more)

### Community 19 - "simulacao"
Cohesion: 0.05
Nodes (40): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+32 more)

### Community 20 - "buscar.py"
Cohesion: 0.13
Nodes (10): buscar_codigo(), buscar_notas(), _carregar_exportador(), _casa(), codigo_citado(), grafo_velho(), _lista(), main() (+2 more)

### Community 21 - "out_of_fold_scores"
Cohesion: 0.11
Nodes (13): Classes e funções, `known_fraud_out_of_fold` (função), `out_of_fold_scores` (função), `pixfraud.models.supervised.cross_validation`, Quem usa este módulo, `pixfraud.models.supervised`, Quem usa este módulo, known_fraud_out_of_fold() (+5 more)

### Community 22 - "Classes e funções"
Cohesion: 0.09
Nodes (22): Classes e funções, `draw_graph` (função), `explain_account` (função), `format_ci` (função), `format_number` (função), `model_label` (função), `plot_critical_difference` (função), `plot_differences` (função) (+14 more)

### Community 23 - "Configurações"
Cohesion: 0.67
Nodes (3): Configurações, Criar um cenário, Mudar um parâmetro

### Community 24 - "_plot_roles"
Cohesion: 0.22
Nodes (3): categorical_variables(), _plot_roles(), summarize()

### Community 25 - "test_temporal.py"
Cohesion: 0.08
Nodes (26): Classes e funções, `dwell_time` (função), Funções internas, `pixfraud.temporal`, Quem usa este módulo, `temporal_features` (função), `temporal_reachability` (função), `temporal_trail` (função) (+18 more)

### Community 26 - "graph_from_csv"
Cohesion: 0.17
Nodes (9): `describe` (função), [`test_graph_tools.py`](../../tests/test_graph_tools.py), describe(), graph_from_csv(), test_adjacency_matrix_sums_are_degrees(), test_describe(), test_graph_from_csv_example(), test_graph_from_edges_aggregates_or_keeps_parallel_edges() (+1 more)

### Community 27 - "simulacao"
Cohesion: 0.05
Nodes (39): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+31 more)

### Community 28 - "fraudar_scores"
Cohesion: 0.18
Nodes (10): [`avaliar_fraudar.py`](../../scripts/04_avaliacao/avaliar_fraudar.py), FRAUDAR, 8. [FRAUDAR](glossario/fraudar.md) (não supervisionado, só estrutura), _densest(), fraudar_blocks(), fraudar_scores(), _fraudar_weighted(), _peel() (+2 more)

### Community 30 - "test_patterns.py"
Cohesion: 0.10
Nodes (16): `fraud_nodes` (função), `mule_ring` (função), `flow_layout` (função), [`test_patterns.py`](../../tests/test_patterns.py), chain(), fraud_nodes(), mule_ring(), flow_layout() (+8 more)

### Community 31 - "simulation.py"
Cohesion: 0.07
Nodes (7): 2. Exploração, 3. Modelos, 4. Avaliação, plot_heat_graph(), test_plot_value_matrix(), test_standard_result_figures(), test_pipeline_end_to_end()

### Community 32 - "sem_valor"
Cohesion: 0.50
Nodes (4): sem_valor, fraud_amount_shift, fraud_hours, p_new_fraud_account

### Community 33 - "tuning/__init__.py"
Cohesion: 0.09
Nodes (18): `average_precision` (função), `score_candidates` (função), `candidates` (função), Classes e funções, `full_params` (função), `grid` (função), `load_search_spaces` (função), `model_function` (função) (+10 more)

### Community 34 - "patterns.py"
Cohesion: 0.08
Nodes (31): `load_amlworld_patterns` (função), `chain` (função), Classes e funções, `cycle` (função), `cycles_through` (função), `fan_in` (função), `fan_out` (função), Funções internas (+23 more)

### Community 35 - "Plano de testes estatísticos"
Cohesion: 0.22
Nodes (9): Como os testes aparecem nas figuras, Documentação, Funções em [`stats.py`](../src/pixfraud/stats.py), Implementação, Kruskal-Wallis ou Friedman?, Plano de testes estatísticos, Referências, Regras gerais (+1 more)

### Community 36 - "label_spreading"
Cohesion: 0.10
Nodes (12): Classes e funções, `label_spreading` (função), `pixfraud.models.semi_supervised.label_spreading`, Quem usa este módulo, Classes e funções, `pixfraud.models.semi_supervised.personalized_pagerank`, `propagate_risk` (função), Quem usa este módulo (+4 more)

### Community 37 - "build_features"
Cohesion: 0.07
Nodes (27): `build_features` (função), Classes e funções, `graph_features` (função), `pixfraud.features`, Quem usa este módulo, `tabular_features` (função), Coeficiente de agrupamento (clustering), Grau (in_degree, out_degree) (+19 more)

### Community 38 - "build_graph"
Cohesion: 0.12
Nodes (13): `adjacency_matrix` (função), `build_graph` (função), Classes e funções, `graph_from_csv` (função), `graph_from_edges` (função), `money_trail` (função), `pixfraud.graph`, Quem usa este módulo (+5 more)

### Community 39 - "test_experiment.py"
Cohesion: 0.11
Nodes (20): `feature_ablation` (função), `supervised_scores` (função), [`test_experiment.py`](../../tests/test_experiment.py), all_model_scores(), feature_ablation(), run_seeds(), supervised_scores(), _planted() (+12 more)

### Community 40 - "stats.py"
Cohesion: 0.06
Nodes (25): Parâmetros dos experimentos, Diretórios, Cronograma, Conta laranja (conta de passagem), DBSCAN e k-distance, Isolation Forest, K-Means, Local Outlier Factor (LOF) (+17 more)

### Community 41 - "gerar_ilustracoes.py"
Cohesion: 0.19
Nodes (6): _animacao(), _legenda(), main(), _padroes(), _rede_exemplo(), Ferramentas

### Community 42 - "mapa-do-codigo.md"
Cohesion: 0.12
Nodes (14): `pixfraud.models.unsupervised.boundary`, Quem usa este módulo, `pixfraud.models.unsupervised.graph.node2vec`, Quem usa este módulo, `pixfraud.models.unsupervised.graph`, Quem usa este módulo, `pixfraud.models.unsupervised.isolation`, Quem usa este módulo (+6 more)

### Community 43 - "supervised/__init__.py"
Cohesion: 0.16
Nodes (7): Classes e funções, `gradient_boosting_scores` (função), `make_gradient_boosting` (função), `pixfraud.models.supervised.trees.gradient_boosting`, Quem usa este módulo, gradient_boosting_scores(), make_gradient_boosting()

### Community 44 - "Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning"
Cohesion: 0.20
Nodes (10): 1. Objetivos do Projeto, 2. Procedimentos Metodológicos, 3. Cronograma, 4. Referências Bibliográficas, Cursos e materiais complementares, Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning, Introdução, Objetivo Geral (+2 more)

### Community 45 - "Cola: teoria dos grafos × NetworkX"
Cohesion: 0.40
Nodes (4): Armadilhas comuns, Cola: teoria dos grafos × NetworkX, Comandos, Glossário

### Community 46 - "test_bcb.py"
Cohesion: 0.10
Nodes (14): Classes e funções, `fetch` (função), `pixfraud.bcb`, Quem usa este módulo, [`test_bcb.py`](../../tests/test_bcb.py), main(), fetch(), _http() (+6 more)

### Community 47 - "gnn.py"
Cohesion: 0.05
Nodes (25): `pixfraud.gnn`, Quem usa este módulo, Classes e funções, `pixfraud.models.supervised.neural.graphsage_directed`, Quem usa este módulo, `fit_sage` (função), `GraphSAGE` (classe), `pixfraud.models.supervised.neural.graphsage` (+17 more)

### Community 48 - "Modelos usados na pesquisa (e outros que caberiam)"
Cohesion: 0.18
Nodes (11): 10. Modelos integrados em 29/09 (implementados, ainda sem resultados), 1. Preparação dos atributos, 2. [Isolation Forest](glossario/isolation-forest.md) (não supervisionado), 3. [DBSCAN](glossario/dbscan-e-k-distance.md) (não supervisionado), 4. [Local Outlier Factor — LOF](glossario/lof.md) (não supervisionado), 5. Louvain e OddBall (dentro dos atributos), 6. [PageRank](glossario/pagerank.md) personalizado, para "[culpa por associação](glossario/propagacao-de-risco.md)" (semi-supervisionado), 7. [Random Forest](glossario/random-forest.md), como teto (supervisionado) (+3 more)

### Community 49 - "_stage_evaluation"
Cohesion: 0.15
Nodes (9): `plot_normality` (função), `plot_test_statistic` (função), _grid(), _stage_data(), _stage_evaluation(), _stage_exploration(), _stage_models(), plot_normality() (+1 more)

### Community 50 - "Detection"
Cohesion: 0.11
Nodes (9): Classes e funções, `Detection` (classe), `detection` (função), `prepare_matrix` (função), `top_fraction` (função), Detection, detection(), prepare_matrix() (+1 more)

### Community 52 - "pca"
Cohesion: 0.67
Nodes (3): pca, components, weighted

### Community 53 - "graphsage_directed.py"
Cohesion: 0.10
Nodes (13): Classes e funções, `directed_sage` (função), `graphsage_scores` (função), As 10 próximas atividades, em ordem, Dados, Feito desde a última atualização, Para a próxima reunião, Pesquisa (+5 more)

### Community 54 - "Fluxo da pesquisa"
Cohesion: 0.29
Nodes (7): A ordem das etapas, As pastas seguem as etapas, Cada etapa no projeto, Como está hoje × o ideal, Fluxo da pesquisa, Mapa mental, Por que esta ordem

### Community 55 - "pytest"
Cohesion: 0.23
Nodes (17): [`test_stats.py`](../../tests/test_stats.py), _roles_sample(), test_bootstrap_metric_perfect_ranking(), test_cliffs_delta_and_labels(), test_compare_groups_finds_the_separating_feature(), test_compare_runs_and_summary_by_scenario(), test_compare_runs_between_models(), test_contingency_test() (+9 more)

### Community 56 - "ast"
Cohesion: 0.08
Nodes (18): app_note(), build_notes(), _cli_options(), _definition_block(), _definitions(), directories_note(), _first_line(), _front() (+10 more)

### Community 57 - "unsupervised/__init__.py"
Cohesion: 0.10
Nodes (10): Classes e funções, `node2vec_embedding` (função), `node2vec_isolation_forest` (função), Classes e funções, `isolation_forest` (função), `pixfraud.models.unsupervised.isolation.isolation_forest`, Quem usa este módulo, node2vec_embedding() (+2 more)

### Community 58 - "subprocess"
Cohesion: 0.17
Nodes (7): [`test_historico.py`](../../tests/test_historico.py), _git(), _commit(), repo(), test_history_lists_each_day_with_what_was_created_and_changed(), test_kind_of_file(), test_saved_history_matches_the_commits()

### Community 59 - "Param"
Cohesion: 0.13
Nodes (8): `expand` (função), Funções internas, `Param` (classe), `pixfraud.tuning.search_space`, Quem usa este módulo, expand(), Param, _tidy()

### Community 60 - "fraudar"
Cohesion: 0.10
Nodes (18): Pacote `pixfraud`, `pixfraud.models.base`, Quem usa este módulo, Classes e funções, `fraudar` (função), `pixfraud.models.unsupervised.graph.fraudar`, Quem usa este módulo, Classes e funções (+10 more)

### Community 61 - "SimulationConfig"
Cohesion: 0.13
Nodes (8): _dataset_pequeno(), _chain_slots(), SimulationConfig, Escrevendo um teste novo, O que cada arquivo testa, Testes, data(), prepared()

### Community 62 - "Módulos"
Cohesion: 0.07
Nodes (33): `bipartite_projection` (função), Classes e funções, `cosine_similarity` (função), `find_pattern` (função), Funções internas, `hubs_authorities` (função), `laundering_depth` (função), `longest_chain` (função) (+25 more)

### Community 63 - "Modelos"
Cohesion: 0.17
Nodes (12): As pastas, Cada modelo, Como cada modelo se saiu, Como reproduzir, Modelos, Não supervisionados, O ganho de verdade: nas redes de teste, O que a tabela diz (+4 more)

### Community 64 - "calibrado"
Cohesion: 0.10
Nodes (20): calibrado, amount_mu, calendar, collector_cashout, employees_per_merchant, fraud_amount_shift, fraud_hours, laundering_typologies (+12 more)

### Community 65 - "max_leaf_nodes"
Cohesion: 0.12
Nodes (19): gradient_boosting, learning_rate, max_leaf_nodes, min_samples_leaf, max, min, valores, inteiro (+11 more)

### Community 68 - "aleatorio"
Cohesion: 0.12
Nodes (16): aleatorio, amount_mu, calendar, estrutura_aleatoria, fraud_amount_shift, fraud_hours, laundering_typologies, merchant_amount_mu (+8 more)

### Community 69 - "null_model_test"
Cohesion: 0.31
Nodes (5): `null_model_tests` (função), Testes por etapa, null_model_test(), null_model_tests(), _z_score()

### Community 70 - "reproduzir_tudo.py"
Cohesion: 0.13
Nodes (9): abrir(), anotar(), formatar(), gnn_disponivel(), graphify(), main(), para_abrir(), plano() (+1 more)

### Community 71 - "_fraud_ring"
Cohesion: 0.15
Nodes (8): _after_activity(), _fraud_ring(), _hops(), _later(), _launder(), _pick_person(), _recruit(), test_activity_clock()

### Community 72 - "modelos"
Cohesion: 0.12
Nodes (16): contamination, contamination, method, n_neighbors, n_neighbors, modelos, ecod, knn (+8 more)

### Community 73 - "evaluate"
Cohesion: 0.14
Nodes (14): Classes e funções, `evaluate` (função), `pixfraud.evaluation`, Quem usa este módulo, `ranking_metrics` (função), `recall_by_group` (função), [`test_evaluation.py`](../../tests/test_evaluation.py), Average precision (AP) (+6 more)

### Community 74 - "explorador.py"
Cohesion: 0.07
Nodes (16): br(), brl(), roll_dice(), use_shortcut(), As abas, Escolher a rede, Explorador interativo, Guia do explorador (+8 more)

### Community 75 - "stats.py"
Cohesion: 0.18
Nodes (3): Detecção conformal (p-valor por conta), Intervalo de confiança (IC 95%), 5. Interpretação

### Community 76 - "load_dataset"
Cohesion: 0.15
Nodes (6): explorer_page(), model_scores(), network(), network_title(), _check_saved_dataset(), load_dataset()

### Community 77 - "Classes e funções"
Cohesion: 0.08
Nodes (28): Classes e funções, `community_summary` (função), `core_numbers` (função), `densest_subgraph` (função), `egonet_features` (função), `fraudar_blocks` (função), `fraudar_scores` (função), Funções internas (+20 more)

### Community 78 - "Instruções para agentes"
Cohesion: 0.25
Nodes (8): Ao editar notas, Autoria, Como se orientar, Código, Git, Instruções para agentes, Norma de escrita: explícito sem ser cansativo, Regra principal: LGPD no contexto do Pix

### Community 79 - "Resultados"
Cohesion: 0.12
Nodes (17): 10. Redes neurais para grafos (GNN), 12. Quantas sementes bastam? A AP média com 10, 100, 500 e 1000, 13. Tipo de rede, passeios aleatórios, cosseno e a coletora que esvazia o dinheiro, 14. Cuidados na interpretação, 15. Conclusão parcial, 16. Próximos passos, 1. Cenário base: o tabular parece bastar, 2. Cenários de dificuldade: a vantagem do tabular vinha dos atalhos do gerador (+9 more)

### Community 80 - "paired_comparison"
Cohesion: 0.22
Nodes (6): `bootstrap_metric` (função), `paired_comparison` (função), Bootstrap, Teste de Wilcoxon pareado, bootstrap_metric(), paired_comparison()

### Community 81 - "Glossário"
Cohesion: 0.40
Nodes (5): Avaliação e estatística, Detecção, Glossário, Pix e dados, Teoria dos grafos

### Community 82 - "compare_groups"
Cohesion: 0.12
Nodes (16): Classes e funções, `cliffs_delta` (função), `compare_groups` (função), `dunn_posthoc` (função), `effect_size_label` (função), `kruskal_groups` (função), `null_model_test` (função), `summarize_runs` (função) (+8 more)

### Community 83 - "load_dataset"
Cohesion: 0.11
Nodes (16): [`test_gnn_direcionada.py`](../../tests/test_gnn_direcionada.py), _accounts_table(), _amounts(), _camouflage_transactions(), _collector_payouts(), _contestations(), _day_weights(), _look_alike_transactions() (+8 more)

### Community 84 - "exportar_grafo_de_notas.py"
Cohesion: 0.20
Nodes (5): como_json(), _filtros_do_cofre(), grafo_de_notas(), main(), notas_do_cofre()

### Community 85 - "detect_communities"
Cohesion: 0.17
Nodes (9): `detect_communities` (função), [`test_communities.py`](../../tests/test_communities.py), Comunidades e modularidade (Louvain), detect_communities(), test_communities_split_the_cliques(), test_densest_subgraph_finds_planted_clique(), test_oddball_flags_star(), test_participation_and_cores() (+1 more)

### Community 86 - "A rede Pix dentro do cofre"
Cohesion: 0.50
Nodes (4): A rede Pix dentro do cofre, Como gerar outros recortes, Figuras estáticas, Rede inteira, interativa

### Community 87 - "autoencoder"
Cohesion: 0.25
Nodes (5): `autoencoder` (função), Classes e funções, `pixfraud.models.unsupervised.neural.autoencoder`, Quem usa este módulo, autoencoder()

### Community 88 - "test_graph_models.py"
Cohesion: 0.18
Nodes (11): [`test_graph_models.py`](../../tests/test_graph_models.py), peeling_scores(), sparse_graph_with_block(), test_densest_subgraph_still_finds_the_block(), test_fraudar_detector_marks_the_block(), test_graph_detectors_run_on_a_generated_dataset(), test_node2vec_embedding_handles_isolated_accounts(), test_node2vec_embedding_is_reproducible() (+3 more)

### Community 89 - "pixfraud/README.md"
Cohesion: 0.20
Nodes (3): Classes raras (desbalanceamento), KNN (k vizinhos mais próximos), ROC-AUC

### Community 90 - "make_random_forest"
Cohesion: 0.13
Nodes (13): `known_fraud_scores` (função), Classes e funções, `make_random_forest` (função), `pixfraud.models.supervised.trees.random_forest`, Quem usa este módulo, `random_forest_known_fraud_scores` (função), `random_forest_scores` (função), [`avaliar_gnn_rotulos.py`](../../scripts/04_avaliacao/avaliar_gnn_rotulos.py) (+5 more)

### Community 91 - "_grafo_de_notas"
Cohesion: 0.17
Nodes (7): _cor_da_nota(), _grafo_de_notas(), _grafo_do_codigo(), _grupos_do_obsidian(), main(), _pasta(), _rotulo()

### Community 92 - "`scripts/04_avaliacao/`"
Cohesion: 0.22
Nodes (9): [`avaliar_atributos.py`](../../scripts/04_avaliacao/avaliar_atributos.py), [`avaliar_cenarios.py`](../../scripts/04_avaliacao/avaliar_cenarios.py), [`avaliar_deteccao_online.py`](../../scripts/04_avaliacao/avaliar_deteccao_online.py), [`avaliar_externo.py`](../../scripts/04_avaliacao/avaliar_externo.py), [`avaliar_gnn.py`](../../scripts/04_avaliacao/avaliar_gnn.py), [`avaliar_propagacao.py`](../../scripts/04_avaliacao/avaliar_propagacao.py), [`avaliar_robustez.py`](../../scripts/04_avaliacao/avaliar_robustez.py), [`avaliar_sementes.py`](../../scripts/04_avaliacao/avaliar_sementes.py) (+1 more)

### Community 93 - "test_flow.py"
Cohesion: 0.24
Nodes (9): [`test_flow.py`](../../tests/test_flow.py), max_money_flow(), A(), test_blocking_accounts(), test_label_spreading_pulls_toward_known_sides(), test_label_spreading_reaches_ring_members(), test_max_flow_equals_min_cut(), test_propagate_risk_reaches_ring_members() (+1 more)

### Community 94 - "Módulos"
Cohesion: 0.15
Nodes (8): `compare_runs` (função), `epsilon_squared_label` (função), _evaluate(), _summarize(), Módulos, compare_runs(), epsilon_squared_label(), kruskal_groups()

### Community 95 - "choose"
Cohesion: 0.22
Nodes (8): `choose` (função), `chosen_params` (função), Classes e funções, `model_scores` (função), `pixfraud.tuning.search`, Quem usa este módulo, choose(), chosen_params()

### Community 96 - "Classes e funções"
Cohesion: 0.12
Nodes (16): `all_model_scores` (função), Classes e funções, Funções internas, `load_experiment_config` (função), `load_scenarios` (função), `pixfraud.experiment`, `prepare` (função), `Prepared` (classe) (+8 more)

### Community 97 - "`pixfraud.models.unsupervised.neural.dominant`"
Cohesion: 0.50
Nodes (4): Classes e funções, `dominant_scores` (função), `pixfraud.models.unsupervised.neural.dominant`, Quem usa este módulo

### Community 98 - "dimensions"
Cohesion: 0.18
Nodes (11): inteiro, max, min, valores, node2vec_if, dimensions, window, inteiro (+3 more)

### Community 99 - "isolation_forest"
Cohesion: 0.20
Nodes (10): isolation_forest, max_features, max_samples, n_estimators, max, min, valores, max (+2 more)

### Community 100 - "Path"
Cohesion: 0.22
Nodes (6): _imports(), main(), _module_name(), _note_of(), _read(), _who_imports()

### Community 101 - "test_features.py"
Cohesion: 0.22
Nodes (6): [`test_features.py`](../../tests/test_features.py), [`test_pipeline.py`](../../tests/test_pipeline.py), Testes, chain(), test_features(), test_graph_aggregates_repeated_pairs()

### Community 102 - "n_clusters"
Cohesion: 0.20
Nodes (10): kmeans, large_fraction, n_clusters, max, min, valores, inteiro, max (+2 more)

### Community 103 - "pandas"
Cohesion: 0.16
Nodes (17): [`test_anomaly.py`](../../tests/test_anomaly.py), bcb_reference(), blob_with_outlier(), test_autoencoder_is_reproducible_with_the_seed(), test_dbscan_falls_back_to_core_points_on_big_datasets(), test_dbscan_handles_mostly_identical_accounts(), test_detector_flags_outlier(), test_ecod_uses_both_tails() (+9 more)

### Community 104 - "json"
Cohesion: 0.31
Nodes (7): [`test_buscar.py`](../../tests/test_buscar.py), _cofre(), test_codigo_acha_pelo_nome_e_mostra_so_vizinhos_do_repositorio(), test_codigo_citado_conta_as_notas_que_apontam_para_cada_py(), test_normalizar_ignora_acentos_maiusculas_e_separadores(), test_notas_exigem_todos_os_termos_e_poem_o_titulo_na_frente(), test_termos_tiram_palavras_de_parada_mas_guardam_a_expressao()

### Community 105 - "test_gnn.py"
Cohesion: 0.27
Nodes (6): [`test_gnn.py`](../../tests/test_gnn.py), ring_in_sparse_network(), test_dominant_refuses_graphs_that_would_not_fit(), test_dominant_scores_are_aligned_and_flag_the_ring(), test_sage_finds_the_rest_of_the_ring_from_a_few_known(), test_sage_learns_the_ring_from_structure_alone()

### Community 106 - "negativos_dificeis"
Cohesion: 0.20
Nodes (10): negativos_dificeis, calendar, employees_per_merchant, fraud_hours, n_rings, p_fast_forwarder, p_new_fraud_account, p_organizer (+2 more)

### Community 107 - "test_tuning.py"
Cohesion: 0.29
Nodes (8): [`test_tuning.py`](../../tests/test_tuning.py), test_choose_keeps_the_current_config_on_a_tie(), test_every_grid_names_real_models_and_parameters(), test_expand_only_touches_parameters_whose_winner_is_at_an_edge(), test_grid_and_candidates_include_the_current_config_once(), test_old_modules_reexport_the_same_models(), test_param_goes_beyond_the_edge_with_the_same_step_and_stops_at_the_limit(), test_score_candidates_on_a_small_network()

### Community 109 - "Mapa"
Cohesion: 0.20
Nodes (10): 1. Dados, 2. Exploração, 3. Modelos, 4. Avaliação, 5. Interpretação, Ferramentas, Mapa, Pipeline (+2 more)

### Community 110 - "test_app.py"
Cohesion: 0.29
Nodes (4): [`test_app.py`](../../tests/test_app.py), app(), test_app_runs_all_tabs_with_the_saved_dataset(), test_typed_seed_generates_a_new_network()

### Community 112 - "pattern_tests"
Cohesion: 0.20
Nodes (9): `pattern_members` (função), `pattern_tests` (função), [`testes_por_padrao.py`](../../scripts/02_exploracao/testes_por_padrao.py), Como foi testado, Próximos passos, Resultados, Testes de hipótese por padrão de fraude (H8), pattern_members() (+1 more)

### Community 113 - "alpha"
Cohesion: 0.22
Nodes (9): max, min, valores, autoencoder, alpha, bottleneck, max, min (+1 more)

### Community 114 - "quadrilhas_realistas"
Cohesion: 0.22
Nodes (9): quadrilhas_realistas, collector_cashout, fraud_hours, laundering_typologies, n_rings, p_contested, p_new_fraud_account, p_recruited_mule (+1 more)

### Community 115 - "Documentar"
Cohesion: 0.29
Nodes (7): 1. Veja o que mudou, 2. Escreva só onde a mudança chega, 3. Confira cada número, 4. Regenere o que é gerado, 5. Teste e só então faça o commit, 6. Conte o que fez, Documentar

### Community 116 - "local_outlier_factor"
Cohesion: 0.33
Nodes (5): Classes e funções, `local_outlier_factor` (função), `pixfraud.models.unsupervised.proximity.local_outlier_factor`, Quem usa este módulo, local_outlier_factor()

### Community 117 - "pca"
Cohesion: 0.20
Nodes (5): Classes e funções, `pca` (função), `pixfraud.models.unsupervised.statistical.pca`, Quem usa este módulo, pca()

### Community 118 - "plot_value_matrix"
Cohesion: 0.12
Nodes (7): `plot_value_matrix` (função), _append_to_saved(), _plot_effects(), _plot_metric(), _plot(), _plot(), plot_value_matrix()

### Community 119 - "holm_correction"
Cohesion: 0.29
Nodes (4): `holm_correction` (função), Correção de Holm, holm_correction(), _precision_at_k()

### Community 120 - "_plot_degrees"
Cohesion: 0.22
Nodes (3): _ccdf(), _degree_graphs(), _plot_degrees()

### Community 123 - "pixfraud.models.md"
Cohesion: 0.32
Nodes (4): `pixfraud.models`, Quem usa este módulo, `pixfraud.tuning`, Quem usa este módulo

### Community 124 - "`scripts/ferramentas/`"
Cohesion: 0.22
Nodes (9): [`buscar.py`](../../scripts/ferramentas/buscar.py), [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py), [`exportar_grafo_de_notas.py`](../../scripts/ferramentas/exportar_grafo_de_notas.py), [`gerar_historico.py`](../../scripts/ferramentas/gerar_historico.py), [`gerar_ilustracoes.py`](../../scripts/ferramentas/gerar_ilustracoes.py), [`gerar_relatorio.py`](../../scripts/ferramentas/gerar_relatorio.py), [`ilustrar_grafos_de_conhecimento.py`](../../scripts/ferramentas/ilustrar_grafos_de_conhecimento.py), [`ilustrar_testes.py`](../../scripts/ferramentas/ilustrar_testes.py) (+1 more)

### Community 125 - "test_explorer.py"
Cohesion: 0.39
Nodes (5): [`test_explorer.py`](../../tests/test_explorer.py), test_community_layout_keeps_groups_apart(), test_payload_and_page(), test_ring_accounts_are_drawn_in_the_center(), test_several_risk_models_go_to_the_model_picker()

### Community 126 - "Mapa do código"
Cohesion: 0.67
Nodes (3): App e testes, Mapa do código, Scripts

### Community 127 - "_plot"
Cohesion: 0.29
Nodes (3): `model_color` (função), _plot(), model_color()

### Community 128 - "autoencoder"
Cohesion: 0.33
Nodes (6): alpha, bottleneck, contamination, max_iter, seed, autoencoder

### Community 129 - "isolation_forest"
Cohesion: 0.33
Nodes (6): contamination, max_features, max_samples, n_estimators, seed, isolation_forest

### Community 130 - "test_online.py"
Cohesion: 0.33
Nodes (6): [`test_online.py`](../../tests/test_online.py), _recovered(), test_blocked_mule_keeps_money_that_arrives_later(), test_exposure_and_first_flags(), test_recovered_amount(), _tx()

### Community 131 - "structural_null"
Cohesion: 0.22
Nodes (3): found_by_models(), marks(), structural_null()

### Community 132 - "one_class_svm"
Cohesion: 0.33
Nodes (6): one_class_svm, gamma, max_exact, n_components, nu, seed

### Community 133 - "contingency_test"
Cohesion: 0.25
Nodes (7): `contingency_test` (função), [`analisar_tipo_de_rede.py`](../../scripts/02_exploracao/analisar_tipo_de_rede.py), [`criar_grafo.py`](../../scripts/02_exploracao/criar_grafo.py), [`inferencia_atributos.py`](../../scripts/02_exploracao/inferencia_atributos.py), `scripts/02_exploracao/`, [`visualizar_rede.py`](../../scripts/02_exploracao/visualizar_rede.py), contingency_test()

### Community 134 - "`pixfraud.flow`"
Cohesion: 0.25
Nodes (8): `blocking_accounts` (função), `blocking_cut` (função), Classes e funções, Funções internas, `max_money_flow` (função), `pixfraud.flow`, Quem usa este módulo, `relevant_accounts` (função)

### Community 135 - "dbscan"
Cohesion: 0.40
Nodes (5): eps, eps_quantile, max_exact, min_samples, dbscan

### Community 136 - "gradient_boosting"
Cohesion: 0.40
Nodes (5): learning_rate, max_iter, max_leaf_nodes, min_samples_leaf, gradient_boosting

### Community 137 - "kmeans"
Cohesion: 0.40
Nodes (5): contamination, large_fraction, n_clusters, seed, kmeans

### Community 138 - "random_forest"
Cohesion: 0.40
Nodes (5): random_forest, max_depth, max_features, min_samples_leaf, n_estimators

### Community 139 - "experimento_otimizado.yaml"
Cohesion: 0.50
Nodes (3): atributos, betweenness_k, seed

### Community 140 - "atributos"
Cohesion: 0.67
Nodes (3): atributos, betweenness_k, seed

### Community 142 - "pixfraud.gnn.md"
Cohesion: 0.19
Nodes (6): `pixfraud.models.supervised.neural`, Quem usa este módulo, `pixfraud.models.torch_utils`, Quem usa este módulo, [`reproduzir_tudo.py`](../../scripts/reproduzir_tudo.py), `scripts/ (raiz)`

### Community 145 - "min_samples"
Cohesion: 0.33
Nodes (6): dbscan, min_samples, inteiro, max, min, valores

### Community 146 - "n_neighbors"
Cohesion: 0.31
Nodes (9): knn, method, n_neighbors, local_outlier_factor, n_neighbors, inteiro, max, min (+1 more)

### Community 147 - "coletor_ativo"
Cohesion: 0.33
Nodes (6): coletor_ativo, collector_payouts, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction

### Community 148 - "repasse_lento"
Cohesion: 0.33
Nodes (6): repasse_lento, forward_delay_min, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction

### Community 149 - "gamma"
Cohesion: 0.40
Nodes (5): max, min, valores, one_class_svm, gamma

### Community 150 - "realista"
Cohesion: 0.40
Nodes (5): realista, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction

### Community 151 - "com_inativos"
Cohesion: 0.50
Nodes (4): com_inativos, fraud_hours, p_new_fraud_account, quiet_fraction

### Community 152 - "`pixfraud.models.unsupervised.proximity.kmeans`"
Cohesion: 0.33
Nodes (5): Classes e funções, `kmeans` (função), `pixfraud.models.unsupervised.proximity.kmeans`, Quem usa este módulo, kmeans()

### Community 153 - "`scripts/03_modelos/`"
Cohesion: 0.50
Nodes (4): [`avaliar_modelos.py`](../../scripts/03_modelos/avaliar_modelos.py), [`otimizar_hiperparametros.py`](../../scripts/03_modelos/otimizar_hiperparametros.py), [`rodar_experimento.py`](../../scripts/03_modelos/rodar_experimento.py), `scripts/03_modelos/`

### Community 154 - "Documentação da pesquisa"
Cohesion: 0.50
Nodes (4): A pesquisa, Anotações, Documentação da pesquisa, Documentação do código e dos dados

### Community 155 - "Revisão bibliográfica"
Cohesion: 0.50
Nodes (4): Como fichar uma leitura, Fichamentos, Revisão bibliográfica, Sugestões de leitura

### Community 156 - "test_exploration.py"
Cohesion: 0.36
Nodes (5): [`test_exploration.py`](../../tests/test_exploration.py), test_generate_network_is_reproducible_and_follows_the_scenario(), test_network_summary_counts_by_hand(), test_rank_models_orders_each_group_by_ap_and_feeds_the_picker(), test_top_k_outcome_sorts_hits_misses_and_false_alarms()

### Community 157 - "ecod"
Cohesion: 0.33
Nodes (5): Classes e funções, `ecod` (função), `pixfraud.models.unsupervised.statistical.ecod`, Quem usa este módulo, ecod()

### Community 161 - "one_class_svm.py"
Cohesion: 0.14
Nodes (7): Classes e funções, `one_class_svm` (função), `pixfraud.models.unsupervised.boundary.one_class_svm`, Quem usa este módulo, `pixfraud.models.unsupervised`, Quem usa este módulo, one_class_svm()

### Community 162 - "`scripts/01_dados/`"
Cohesion: 0.33
Nodes (6): [`auditar_papeis.py`](../../scripts/01_dados/auditar_papeis.py), [`baixar_dados_bcb.py`](../../scripts/01_dados/baixar_dados_bcb.py), [`gerar_dataset.py`](../../scripts/01_dados/gerar_dataset.py), [`importar_dataset.py`](../../scripts/01_dados/importar_dataset.py), `scripts/01_dados/`, [`validar_realismo.py`](../../scripts/01_dados/validar_realismo.py)

### Community 170 - "`scripts/05_interpretacao/`"
Cohesion: 0.67
Nodes (3): [`investigar_calibrado.py`](../../scripts/05_interpretacao/investigar_calibrado.py), [`investigar_falsos_positivos.py`](../../scripts/05_interpretacao/investigar_falsos_positivos.py), `scripts/05_interpretacao/`

## Knowledge Gaps
- **1 isolated node(s):** `pixfraud`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1251 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `simulacao` connect `simulacao` to `experimento_otimizado.yaml`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `generate_dataset()` (e.g. with ``draw_structure` (função)` and ``generate_dataset` (função)`) actually correct?**
  _`generate_dataset()` has 6 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pixfraud` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `audit_roles` be split into smaller, more focused modules?**
  _Cohesion score 0.08374384236453201 - nodes in this community are weakly interconnected._
- **Why does `modelos` connect `modelos` to `autoencoder`, `isolation_forest`, `one_class_svm`, `dbscan`, `gradient_boosting`, `kmeans`, `random_forest`, `experimento_otimizado.yaml`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Should `modelos` be split into smaller, more focused modules?**
  _Cohesion score 0.043478260869565216 - nodes in this community are weakly interconnected._
- **Why does `Módulos` connect `Módulos` to `flow.py`, `Testes`, `explorer.py`, `external.py`, `_evaluate`, `test_simulation.py`, `generate_network`, `draw_graph`, `time`, `network.py`, `out_of_fold_scores`, `Classes e funções`, `test_temporal.py`, `graph_from_csv`, `simulation.py`, `tuning/__init__.py`, `patterns.py`, `label_spreading`, `build_features`, `build_graph`, `test_experiment.py`, `test_bcb.py`, `Detection`, `Param`, `SimulationConfig`, `Módulos`, `evaluate`, `Classes e funções`, `compare_groups`, `detect_communities`, `test_flow.py`, `choose`, `Classes e funções`, `plot_value_matrix`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._