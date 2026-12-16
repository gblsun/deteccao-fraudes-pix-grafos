# Graph Report - deteccao-fraudes-pix-grafos  (2026-12-16)

## Corpus Check
- 305 files · ~199,048 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 3, .bib 1)

## Summary
- 3297 nodes · 8217 edges · 179 communities (163 shown, 16 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 1013 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `755a5ab3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- audit_roles
- modelos
- test_scripts.py
- main
- out_of_fold_scores
- explorer.py
- external.py
- test_docs.py
- prepare_matrix
- gerar_historico.py
- conformal.py
- test_simulation.py
- prepare
- test_evaluation.py
- argparse
- _plot_queue
- network.py
- load_experiment_config
- main
- simulacao
- buscar.py
- parallel_paths
- testes.md
- atributos
- test_graph_tools.py
- _plot_models
- stats.py
- simulacao
- unsupervised/__init__.py
- pixfraud
- build_graph
- simulation.py
- cenarios.yaml
- search_space.py
- DiGraph
- Plano de testes estatísticos
- label_spreading
- build_features
- draw_graph
- test_experiment.py
- burst_features
- top_fraction
- empresas_reais
- sage_supervised_scores
- Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning
- adjacency
- test_bcb.py
- resultados.md
- Modelos usados na pesquisa (e outros que caberiam)
- _stage_evaluation
- Detection
- documentar_codigo.py
- graph_from_csv
- graphsage_scores
- _one_network
- account_type.py
- build_notes
- cycles_through
- subprocess
- communities.py
- kmeans
- Classes e funções
- `pixfraud.algorithms`
- Modelos
- calibrado
- max_leaf_nodes
- _profile
- pix_real
- aleatorio
- `pixfraud.stats`
- reproduzir_tudo.py
- bcb.py
- modelos
- taxa_2x
- patterns.py
- fit_sage
- gerar_ilustracoes.py
- test_temporal.py
- Instruções para agentes
- _plot_degrees
- taxa_4x
- Glossário
- pytest
- load_dataset
- exportar_grafo_de_notas.py
- detect_communities
- A rede Pix dentro do cofre
- test_algorithms.py
- test_graph_models.py
- mapa-da-pesquisa.md
- Documentar
- run_export.py
- `scripts/04_avaliacao/`
- aleatorio_empresas
- run_resumable
- dominant_scores
- seeded_models
- calibrado
- dimensions
- isolation_forest
- As hipóteses se confirmam?
- Resultados
- n_clusters
- pandas
- json
- test_gnn.py
- negativos_dificeis
- Módulos
- plot_critical_difference
- Mapa
- test_gnn_direcionada.py
- Notas da pesquisa no Obsidian
- graphsage_scores
- alpha
- contingency_test
- Cola: teoria dos grafos × NetworkX
- isolation_forest
- min_samples_leaf
- matplotlib_pyplot
- _over_time
- compare_with_reference
- _mean_percentile
- aleatorio
- compare_groups
- `scripts/ferramentas/`
- test_tuning.py
- fraudar
- _plot_roles
- autoencoder
- isolation_forest
- local_outlier_factor
- pattern_tests
- one_class_svm
- _grafo_de_notas
- _plot_metric
- dbscan
- gradient_boosting
- kmeans
- random_forest
- experimento_otimizado.yaml
- plot_heat_graph
- test_app.py
- roles_with_victims
- quadrilhas_realistas
- pca
- test_patterns.py
- main
- structural_null
- null_model_tests
- n_neighbors
- Testes
- _plot
- Próximos passos
- Fluxo da pesquisa
- _plot_share
- min_samples
- coletor_ativo
- repasse_lento
- experiment.py
- one_class_svm.py
- _plot_typologies
- sem_valor
- hubs_authorities
- model_label
- verdicts
- gamma
- realista
- _one_network
- `pixfraud.models.supervised.trees`
- com_inativos
- `pixfraud`
- Revisão bibliográfica
- `pixfraud.models.unsupervised.statistical`
- `scripts/03_modelos/`
- Documentação da pesquisa
- busca_hiperparametros.yaml
- `pixfraud.models.unsupervised.neural`

## God Nodes (most connected - your core abstractions)
1. `generate_dataset()` - 86 edges
2. `Módulos` - 67 edges
3. `simulacao` - 42 edges
4. `simulacao` - 39 edges
5. `build_graph()` - 37 edges
6. `save_metadata()` - 37 edges
7. `prepare()` - 37 edges
8. `with_overrides()` - 37 edges
9. `load_scenarios()` - 37 edges
10. `SimulationConfig` - 36 edges

## Surprising Connections (you probably didn't know these)
- ``model_scores` (função)` --references--> `Prepared`  [INFERRED]
  docs/codigo/pixfraud.tuning.search.md → src/pixfraud/experiment.py
- ``SimulationConfig` (classe)` --references--> `SimulationConfig`  [INFERRED]
  docs/codigo/pixfraud.simulation.md → src/pixfraud/simulation.py
- `Escrevendo um teste novo` --references--> `SimulationConfig`  [INFERRED]
  tests/mapa-dos-testes.md → src/pixfraud/simulation.py
- ``Detection` (classe)` --references--> `Detection`  [INFERRED]
  docs/codigo/pixfraud.models.base.md → src/pixfraud/models/base.py
- `Outros modelos que caberiam nesta pesquisa` --references--> `Detection`  [INFERRED]
  docs/modelos.md → src/pixfraud/models/base.py

## Import Cycles
- 4-file cycle: `src/pixfraud/models/__init__.py -> src/pixfraud/models/unsupervised/__init__.py -> src/pixfraud/models/unsupervised/neural/__init__.py -> src/pixfraud/models/unsupervised/neural/dominant.py -> src/pixfraud/models/__init__.py`

## Communities (179 total, 16 thin omitted)

### Community 0 - "audit_roles"
Cohesion: 0.10
Nodes (18): `audit_roles` (função), Classes e funções, `draw_structure` (função), Funções internas, `generate_dataset` (função), `load_config` (função), `load_dataset` (função), `pixfraud.simulation` (+10 more)

### Community 1 - "modelos"
Cohesion: 0.04
Nodes (46): contamination, max_iter, seed, eps, eps_quantile, max_exact, min_samples, contamination (+38 more)

### Community 2 - "test_scripts.py"
Cohesion: 0.16
Nodes (37): [`test_scripts.py`](../../tests/test_scripts.py), _check_metadata(), _require_torch(), _run(), test_auditar_papeis(), test_avaliar_atributos(), test_avaliar_cenarios(), test_avaliar_cenarios_acrescentar_junta_aos_salvos() (+29 more)

### Community 3 - "main"
Cohesion: 0.12
Nodes (18): `blocking_accounts` (função), `blocking_cut` (função), Classes e funções, Funções internas, `max_money_flow` (função), `pixfraud.flow`, Quem usa este módulo, `relevant_accounts` (função) (+10 more)

### Community 4 - "out_of_fold_scores"
Cohesion: 0.05
Nodes (30): `known_fraud_scores` (função), Classes e funções, `known_fraud_out_of_fold` (função), `out_of_fold_scores` (função), `pixfraud.models.supervised.cross_validation`, Quem usa este módulo, `pixfraud.models.supervised`, Quem usa este módulo (+22 more)

### Community 5 - "explorer.py"
Cohesion: 0.09
Nodes (20): Classes e funções, `community_layout` (função), `explorer_payload` (função), Funções internas, `network_explorer_html` (função), `pixfraud.explorer`, Quem usa este módulo, `save_network_explorer` (função) (+12 more)

### Community 6 - "external.py"
Cohesion: 0.05
Nodes (45): Classes e funções, `evaluate` (função), `pixfraud.evaluation`, Quem usa este módulo, `ranking_metrics` (função), `recall_by_group` (função), `amlworld_rates` (função), Classes e funções (+37 more)

### Community 7 - "test_docs.py"
Cohesion: 0.15
Nodes (12): [`test_docs.py`](../../tests/test_docs.py), _code_docs(), test_code_docs_are_up_to_date(), test_code_graph_is_up_to_date(), test_code_graph_leaves_out_private_and_generated_files(), test_every_directory_is_described(), test_every_docs_folder_has_a_named_map_note(), test_every_folder_has_a_readme() (+4 more)

### Community 8 - "prepare_matrix"
Cohesion: 0.25
Nodes (5): `autoencoder` (função), Classes e funções, `pixfraud.models.unsupervised.neural.autoencoder`, Quem usa este módulo, autoencoder()

### Community 9 - "gerar_historico.py"
Cohesion: 0.06
Nodes (29): 01/10/2026, 02/10/2026, 06/10/2026, 08/10/2026, 12/10/2026, 12/12/2026, 13/10/2026, 13/12/2026 (+21 more)

### Community 10 - "conformal.py"
Cohesion: 0.12
Nodes (19): `benjamini_hochberg` (função), `calibration_needed` (função), Classes e funções, `conformal_pvalues` (função), `false_discovery` (função), Funções internas, `pixfraud.conformal`, Quem usa este módulo (+11 more)

### Community 11 - "test_simulation.py"
Cohesion: 0.08
Nodes (39): [`test_simulation.py`](../../tests/test_simulation.py), 1. Dados, _fingerprint(), audit_roles(), calibrated(), dataset(), test_activity_clock(), test_audit_catches_a_wrong_role() (+31 more)

### Community 12 - "prepare"
Cohesion: 0.09
Nodes (20): `Prepared` (classe), `all_model_scores` (função), Classes e funções, `generate_network` (função), `network_summary` (função), `picker_entries` (função), `pixfraud.exploration`, Quem usa este módulo (+12 more)

### Community 13 - "test_evaluation.py"
Cohesion: 0.14
Nodes (14): `format_ci` (função), `format_number` (função), `plot_differences` (função), `plot_model_intervals` (função), [`test_evaluation.py`](../../tests/test_evaluation.py), format_ci(), format_number(), plot_differences() (+6 more)

### Community 14 - "argparse"
Cohesion: 0.08
Nodes (29): `epsilon_squared_label` (função), Intervalo de confiança (IC 95%), main(), main(), main(), main(), main(), main() (+21 more)

### Community 15 - "_plot_queue"
Cohesion: 0.22
Nodes (4): _legit_group(), _plot_changes(), _plot_queue(), _shares()

### Community 16 - "network.py"
Cohesion: 0.08
Nodes (29): Classes e funções, `compare_network_models` (função), `component_summary` (função), `degree_sequence` (função), `fit_power_law` (função), Funções internas, `giant_component` (função), `pixfraud.network` (+21 more)

### Community 17 - "load_experiment_config"
Cohesion: 0.08
Nodes (13): explorer_page(), model_scores(), network(), network_title(), main(), _models(), main(), _score_star() (+5 more)

### Community 18 - "main"
Cohesion: 0.13
Nodes (8): _convergence(), _draws(), main(), _one_seed(), _paired_needs(), _plot(), _run(), _suffix()

### Community 19 - "simulacao"
Cohesion: 0.05
Nodes (42): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+34 more)

### Community 20 - "buscar.py"
Cohesion: 0.13
Nodes (10): buscar_codigo(), buscar_notas(), _carregar_exportador(), _casa(), codigo_citado(), grafo_velho(), _lista(), main() (+2 more)

### Community 21 - "parallel_paths"
Cohesion: 0.13
Nodes (8): `parallel_paths` (função), _kept(), _marks(), _null(), _plot(), _references(), _time_marks(), parallel_paths()

### Community 22 - "testes.md"
Cohesion: 0.20
Nodes (3): `app/explorador.py`, `pixfraud.anomaly`, Quem usa este módulo

### Community 23 - "atributos"
Cohesion: 0.67
Nodes (3): atributos, betweenness_k, seed

### Community 24 - "test_graph_tools.py"
Cohesion: 0.16
Nodes (9): `adjacency_matrix` (função), `describe` (função), [`test_graph_tools.py`](../../tests/test_graph_tools.py), adjacency_matrix(), describe(), test_adjacency_matrix_sums_are_degrees(), test_describe(), test_graph_from_csv_example() (+1 more)

### Community 25 - "_plot_models"
Cohesion: 0.22
Nodes (4): _chance_table(), _plot_comparisons(), _plot_critical_difference(), _plot_models()

### Community 27 - "simulacao"
Cohesion: 0.05
Nodes (39): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+31 more)

### Community 28 - "unsupervised/__init__.py"
Cohesion: 0.12
Nodes (9): Classes e funções, `node2vec_embedding` (função), `node2vec_isolation_forest` (função), `pixfraud.models.unsupervised.graph.node2vec`, Quem usa este módulo, `pixfraud.models.unsupervised.graph`, Quem usa este módulo, node2vec_embedding() (+1 more)

### Community 30 - "build_graph"
Cohesion: 0.10
Nodes (16): [`test_flow.py`](../../tests/test_flow.py), Grafo direcionado ponderado, one_network(), build_graph(), _chain_slots(), SimulationConfig, plot_heat_graph(), data() (+8 more)

### Community 31 - "simulation.py"
Cohesion: 0.08
Nodes (3): main(), main(), Mapa dos scripts

### Community 32 - "cenarios.yaml"
Cohesion: 0.22
Nodes (8): base, sem_atalhos, fraud_hours, p_new_fraud_account, sem_horario, fraud_hours, sem_idade, p_new_fraud_account

### Community 33 - "search_space.py"
Cohesion: 0.05
Nodes (34): `average_precision` (função), `choose` (função), `chosen_params` (função), Classes e funções, `model_scores` (função), `pixfraud.tuning.search`, Quem usa este módulo, `score_candidates` (função) (+26 more)

### Community 34 - "DiGraph"
Cohesion: 0.12
Nodes (17): `load_amlworld_patterns` (função), `pattern_positions` (função), `fan_in` (função), `fan_out` (função), `scatter_gather` (função), Como usar, Dados de exemplo, Estudos: teoria dos grafos aplicada a fraudes no Pix (+9 more)

### Community 35 - "Plano de testes estatísticos"
Cohesion: 0.22
Nodes (9): Como os testes aparecem nas figuras, Documentação, Funções em [`stats.py`](../src/pixfraud/stats.py), Implementação, Kruskal-Wallis ou Friedman?, Plano de testes estatísticos, Referências, Regras gerais (+1 more)

### Community 36 - "label_spreading"
Cohesion: 0.10
Nodes (12): Classes e funções, `label_spreading` (função), `pixfraud.models.semi_supervised.label_spreading`, Quem usa este módulo, Classes e funções, `pixfraud.models.semi_supervised.personalized_pagerank`, `propagate_risk` (função), Quem usa este módulo (+4 more)

### Community 37 - "build_features"
Cohesion: 0.07
Nodes (28): `build_features` (função), Classes e funções, `graph_features` (função), `pixfraud.features`, Quem usa este módulo, `tabular_features` (função), Coeficiente de agrupamento (clustering), Grau (in_degree, out_degree) (+20 more)

### Community 38 - "draw_graph"
Cohesion: 0.11
Nodes (19): Classes e funções, `draw_graph` (função), Funções internas, `graph_html` (função), `pixfraud.visualization`, `plot_heat_graph` (função), `plot_normality` (função), `plot_test_statistic` (função) (+11 more)

### Community 39 - "test_experiment.py"
Cohesion: 0.14
Nodes (19): [`test_experiment.py`](../../tests/test_experiment.py), load_scenarios(), run_seeds(), _planted(), _square(), test_comparisons_use_known_feature_sets(), test_feature_ablation_finds_the_informative_feature(), test_known_fraud_scores_learn_from_a_few_known() (+11 more)

### Community 40 - "burst_features"
Cohesion: 0.13
Nodes (14): `burst_features` (função), `burst_table` (função), Classes e funções, `group_features` (função), `pixfraud.bursts`, Quem usa este módulo, [`test_bursts.py`](../../tests/test_bursts.py), burst_features() (+6 more)

### Community 41 - "top_fraction"
Cohesion: 0.19
Nodes (5): Classes e funções, `ecod` (função), `pixfraud.models.unsupervised.statistical.ecod`, Quem usa este módulo, ecod()

### Community 42 - "empresas_reais"
Cohesion: 0.09
Nodes (23): empresas_reais, amount_mu, calendar, collector_cashout, company_payout_mean, company_payouts_per_week, employees_per_merchant, fraud_amount_shift (+15 more)

### Community 43 - "sage_supervised_scores"
Cohesion: 0.17
Nodes (6): `pixfraud.models.supervised.neural.graphsage`, Quem usa este módulo, fit_sage(), sage_known_fraud_scores(), sage_supervised_scores(), require_torch()

### Community 44 - "Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning"
Cohesion: 0.20
Nodes (10): 1. Objetivos do Projeto, 2. Procedimentos Metodológicos, 3. Cronograma, 4. Referências Bibliográficas, Cursos e materiais complementares, Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning, Introdução, Objetivo Geral (+2 more)

### Community 45 - "adjacency"
Cohesion: 0.20
Nodes (6): `adjacency` (função), Classes e funções, `pixfraud.models.torch_utils`, Quem usa este módulo, `require_torch` (função), adjacency()

### Community 46 - "test_bcb.py"
Cohesion: 0.25
Nodes (8): [`test_bcb.py`](../../tests/test_bcb.py), _http(), _Resposta, _servidor(), urlopen(), test_desiste_depois_das_tentativas(), test_nao_tenta_de_novo_em_erro_definitivo(), test_tenta_de_novo_em_504_e_falha_de_conexao()

### Community 47 - "resultados.md"
Cohesion: 0.09
Nodes (17): Classes raras (desbalanceamento), Conta laranja (conta de passagem), DBSCAN e k-distance, Detecção conformal (p-valor por conta), Isolation Forest, K-Means, KNN (k vizinhos mais próximos), Local Outlier Factor (LOF) (+9 more)

### Community 48 - "Modelos usados na pesquisa (e outros que caberiam)"
Cohesion: 0.18
Nodes (11): 1. Preparação dos atributos, 2. [Isolation Forest](glossario/isolation-forest.md) (não supervisionado), 3. [DBSCAN](glossario/dbscan-e-k-distance.md) (não supervisionado), 4. [Local Outlier Factor — LOF](glossario/lof.md) (não supervisionado), 5. Louvain e OddBall (dentro dos atributos), 6. [PageRank](glossario/pagerank.md) personalizado, para "[culpa por associação](glossario/propagacao-de-risco.md)" (semi-supervisionado), 7. [Random Forest](glossario/random-forest.md), como teto (supervisionado), 9. [Redes neurais para grafos](glossario/redes-neurais-para-grafos.md) (GNN) (+3 more)

### Community 49 - "_stage_evaluation"
Cohesion: 0.16
Nodes (8): _grid(), main(), _stage_data(), _stage_evaluation(), _stage_exploration(), _stage_models(), plot_normality(), plot_test_statistic()

### Community 50 - "Detection"
Cohesion: 0.10
Nodes (6): `detection` (função), Detection, detection(), prepare_matrix(), top_fraction(), Modelos

### Community 51 - "documentar_codigo.py"
Cohesion: 0.15
Nodes (4): `pixfraud.models.supervised.neural`, Quem usa este módulo, [`reproduzir_tudo.py`](../../scripts/reproduzir_tudo.py), `scripts/ (raiz)`

### Community 52 - "graph_from_csv"
Cohesion: 0.13
Nodes (11): `build_graph` (função), Classes e funções, `graph_from_csv` (função), `graph_from_edges` (função), `money_trail` (função), `pixfraud.graph`, Quem usa este módulo, graph_from_csv() (+3 more)

### Community 53 - "graphsage_scores"
Cohesion: 0.17
Nodes (9): Classes e funções, `directed_sage` (função), `graphsage_scores` (função), `pixfraud.models.supervised.neural.graphsage_directed`, Quem usa este módulo, `available` (função), directed_sage(), __init__() (+1 more)

### Community 54 - "_one_network"
Cohesion: 0.40
Nodes (3): `cliffs_delta` (função), _one_network(), cliffs_delta()

### Community 55 - "account_type.py"
Cohesion: 0.08
Nodes (25): Classes e funções, `is_company` (função), `pixfraud.account_type`, Quem usa este módulo, `rank_within_type` (função), `standardize_within_type` (função), `without_company_payments` (função), [`avaliar_fraude_pj.py`](../../scripts/05_interpretacao/avaliar_fraude_pj.py) (+17 more)

### Community 56 - "build_notes"
Cohesion: 0.06
Nodes (24): app_note(), build_notes(), _cli_options(), _definition_block(), _definitions(), directories_note(), _first_line(), _front() (+16 more)

### Community 57 - "cycles_through"
Cohesion: 0.16
Nodes (8): `cycles_through` (função), Funções internas, `pixfraud.patterns`, Quem usa este módulo, _count_cycles(), cycles_through(), _unit(), _walk_cycles()

### Community 58 - "subprocess"
Cohesion: 0.13
Nodes (8): [`test_historico.py`](../../tests/test_historico.py), _git(), _versioned_paths(), _commit(), repo(), test_history_lists_each_day_with_what_was_created_and_changed(), test_kind_of_file(), test_saved_history_matches_the_commits()

### Community 59 - "communities.py"
Cohesion: 0.06
Nodes (38): Classes e funções, `community_summary` (função), `core_numbers` (função), `densest_subgraph` (função), `detect_communities` (função), `egonet_features` (função), `fraudar_blocks` (função), `fraudar_scores` (função) (+30 more)

### Community 60 - "kmeans"
Cohesion: 0.08
Nodes (25): App e testes, Mapa do código, Pacote `pixfraud`, Scripts, Classes e funções, `Detection` (classe), `pixfraud.models.base`, `prepare_matrix` (função) (+17 more)

### Community 61 - "Classes e funções"
Cohesion: 0.15
Nodes (10): `chain` (função), Classes e funções, `fraud_nodes` (função), `inject` (função), `mule_ring` (função), `pattern_members` (função), fraud_nodes(), inject() (+2 more)

### Community 62 - "`pixfraud.algorithms`"
Cohesion: 0.17
Nodes (13): `bipartite_projection` (função), Classes e funções, `cosine_similarity` (função), Funções internas, `pixfraud.algorithms`, Quem usa este módulo, `similar_accounts` (função), `vector_angle` (função) (+5 more)

### Community 63 - "Modelos"
Cohesion: 0.17
Nodes (12): As pastas, Cada modelo, Como cada modelo se saiu, Como reproduzir, Modelos, Não supervisionados, O ganho de verdade: nas redes de teste, O que a tabela diz (+4 more)

### Community 64 - "calibrado"
Cohesion: 0.10
Nodes (20): calibrado, amount_mu, calendar, collector_cashout, employees_per_merchant, fraud_amount_shift, fraud_hours, laundering_typologies (+12 more)

### Community 65 - "max_leaf_nodes"
Cohesion: 0.20
Nodes (10): gradient_boosting, learning_rate, max_leaf_nodes, max, min, valores, inteiro, max (+2 more)

### Community 67 - "pix_real"
Cohesion: 0.09
Nodes (23): pix_real, amount_mu, calendar, collector_cashout, company_payout_mean, company_payouts_per_week, employees_per_merchant, fraud_amount_shift (+15 more)

### Community 68 - "aleatorio"
Cohesion: 0.12
Nodes (16): aleatorio, amount_mu, calendar, estrutura_aleatoria, fraud_amount_shift, fraud_hours, laundering_typologies, merchant_amount_mu (+8 more)

### Community 69 - "`pixfraud.stats`"
Cohesion: 0.10
Nodes (23): `bootstrap_metric` (função), Classes e funções, `compare_runs` (função), `friedman_models` (função), Funções internas, `paired_comparison` (função), `permutation_test_metric` (função), `pixfraud.stats` (+15 more)

### Community 70 - "reproduzir_tudo.py"
Cohesion: 0.13
Nodes (9): abrir(), anotar(), formatar(), gnn_disponivel(), graphify(), main(), para_abrir(), plano() (+1 more)

### Community 71 - "bcb.py"
Cohesion: 0.17
Nodes (5): Classes e funções, `fetch` (função), `pixfraud.bcb`, Quem usa este módulo, fetch()

### Community 72 - "modelos"
Cohesion: 0.12
Nodes (16): contamination, contamination, method, n_neighbors, n_neighbors, modelos, ecod, knn (+8 more)

### Community 73 - "taxa_2x"
Cohesion: 0.09
Nodes (23): taxa_2x, amount_mu, calendar, collector_cashout, company_payout_mean, company_payouts_per_week, employees_per_merchant, fraud_amount_shift (+15 more)

### Community 74 - "patterns.py"
Cohesion: 0.08
Nodes (5): br(), brl(), roll_dice(), use_shortcut(), 2. Exploração

### Community 75 - "fit_sage"
Cohesion: 0.18
Nodes (6): Classes e funções, `fit_sage` (função), `GraphSAGE` (classe), `sage_known_fraud_scores` (função), `sage_supervised_scores` (função), GraphSAGE

### Community 76 - "gerar_ilustracoes.py"
Cohesion: 0.20
Nodes (7): _animacao(), quadro(), _dataset_pequeno(), _legenda(), main(), _padroes(), _rede_exemplo()

### Community 77 - "test_temporal.py"
Cohesion: 0.05
Nodes (39): Classes e funções, `dwell_time` (função), Funções internas, `money_returns` (função), `pixfraud.temporal`, Quem usa este módulo, `strangers_then_out` (função), `temporal_features` (função) (+31 more)

### Community 78 - "Instruções para agentes"
Cohesion: 0.25
Nodes (8): Ao editar notas, Autoria, Como se orientar, Código, Git, Instruções para agentes, Norma de escrita: explícito sem ser cansativo, Regra principal: LGPD no contexto do Pix

### Community 79 - "_plot_degrees"
Cohesion: 0.22
Nodes (3): _ccdf(), _degree_graphs(), _plot_degrees()

### Community 80 - "taxa_4x"
Cohesion: 0.09
Nodes (23): taxa_4x, amount_mu, calendar, collector_cashout, company_payout_mean, company_payouts_per_week, employees_per_merchant, fraud_amount_shift (+15 more)

### Community 81 - "Glossário"
Cohesion: 0.40
Nodes (5): Avaliação e estatística, Detecção, Glossário, Pix e dados, Teoria dos grafos

### Community 82 - "pytest"
Cohesion: 0.21
Nodes (18): [`test_stats.py`](../../tests/test_stats.py), _roles_sample(), test_bootstrap_metric_perfect_ranking(), test_cliffs_delta_and_labels(), test_compare_groups_finds_the_separating_feature(), test_compare_runs_and_summary_by_scenario(), test_compare_runs_between_models(), test_contingency_test() (+10 more)

### Community 83 - "load_dataset"
Cohesion: 0.08
Nodes (25): _seeds_for_power(), _accounts_table(), _after_activity(), _amounts(), _camouflage_transactions(), _collector_payouts(), _company_payouts(), _contestations() (+17 more)

### Community 84 - "exportar_grafo_de_notas.py"
Cohesion: 0.20
Nodes (5): como_json(), _filtros_do_cofre(), grafo_de_notas(), main(), notas_do_cofre()

### Community 85 - "detect_communities"
Cohesion: 0.17
Nodes (10): [`test_communities.py`](../../tests/test_communities.py), _attach_roles(), test_communities_split_the_cliques(), test_densest_subgraph_finds_planted_clique(), test_fraudar_finds_rings_one_after_another(), test_fraudar_scores_ignore_a_block_that_is_most_of_the_network(), test_oddball_flags_star(), test_participation_and_cores() (+2 more)

### Community 86 - "A rede Pix dentro do cofre"
Cohesion: 0.50
Nodes (4): A rede Pix dentro do cofre, Como gerar outros recortes, Figuras estáticas, Rede inteira, interativa

### Community 87 - "test_algorithms.py"
Cohesion: 0.14
Nodes (14): `find_pattern` (função), `longest_chain` (função), `money_backbone` (função), [`test_algorithms.py`](../../tests/test_algorithms.py), find_pattern(), longest_chain(), money_backbone(), graph_from_edges() (+6 more)

### Community 88 - "test_graph_models.py"
Cohesion: 0.19
Nodes (11): [`test_graph_models.py`](../../tests/test_graph_models.py), 10. Modelos integrados em 29/09 (implementados, ainda sem resultados), peeling_scores(), sparse_graph_with_block(), test_densest_subgraph_still_finds_the_block(), test_fraudar_detector_marks_the_block(), test_node2vec_embedding_handles_isolated_accounts(), test_node2vec_embedding_is_reproducible() (+3 more)

### Community 89 - "mapa-da-pesquisa.md"
Cohesion: 0.08
Nodes (16): As abas, Escolher a rede, Explorador interativo, Guia do explorador, Configurações, Criar um cenário, Mudar um parâmetro, Parâmetros dos experimentos (+8 more)

### Community 90 - "Documentar"
Cohesion: 0.29
Nodes (7): 1. Veja o que mudou, 2. Escreva só onde a mudança chega, 3. Confira cada número, 4. Regenere o que é gerado, 5. Teste e só então faça o commit, 6. Conte o que fez, Documentar

### Community 91 - "run_export.py"
Cohesion: 0.11
Nodes (8): Classes e funções, `environment` (função), `pixfraud.run_export`, Quem usa este módulo, `RunExport` (classe), _export(), environment(), RunExport

### Community 92 - "`scripts/04_avaliacao/`"
Cohesion: 0.17
Nodes (12): [`avaliar_atributos.py`](../../scripts/04_avaliacao/avaliar_atributos.py), [`avaliar_cenarios.py`](../../scripts/04_avaliacao/avaliar_cenarios.py), [`avaliar_conformal.py`](../../scripts/04_avaliacao/avaliar_conformal.py), [`avaliar_deteccao_online.py`](../../scripts/04_avaliacao/avaliar_deteccao_online.py), [`avaliar_externo.py`](../../scripts/04_avaliacao/avaliar_externo.py), [`avaliar_gnn.py`](../../scripts/04_avaliacao/avaliar_gnn.py), [`avaliar_janelas_de_1h.py`](../../scripts/04_avaliacao/avaliar_janelas_de_1h.py), [`avaliar_propagacao.py`](../../scripts/04_avaliacao/avaliar_propagacao.py) (+4 more)

### Community 93 - "aleatorio_empresas"
Cohesion: 0.10
Nodes (21): aleatorio_empresas, amount_mu, calendar, company_payout_mean, company_payouts_per_week, employees_per_merchant, estrutura_aleatoria, fraud_amount_shift (+13 more)

### Community 94 - "run_resumable"
Cohesion: 0.11
Nodes (8): `process_pool` (função), _features(), main(), _one_month(), _plot(), process_pool(), _run_and_save(), run_resumable()

### Community 95 - "dominant_scores"
Cohesion: 0.18
Nodes (6): Classes e funções, `dominant_scores` (função), `pixfraud.models.unsupervised.neural.dominant`, Quem usa este módulo, Redes neurais para grafos (GNN), dominant_scores()

### Community 96 - "seeded_models"
Cohesion: 0.06
Nodes (29): `all_model_scores` (função), Classes e funções, `feature_ablation` (função), Funções internas, `load_experiment_config` (função), `load_scenarios` (função), `pixfraud.experiment`, `prepare` (função) (+21 more)

### Community 97 - "calibrado"
Cohesion: 0.10
Nodes (20): calibrado, amount_mu, calendar, collector_cashout, employees_per_merchant, fraud_amount_shift, fraud_hours, laundering_typologies (+12 more)

### Community 98 - "dimensions"
Cohesion: 0.18
Nodes (11): inteiro, max, min, valores, node2vec_if, dimensions, window, inteiro (+3 more)

### Community 99 - "isolation_forest"
Cohesion: 0.20
Nodes (10): isolation_forest, max_features, max_samples, n_estimators, max, min, valores, max (+2 more)

### Community 100 - "As hipóteses se confirmam?"
Cohesion: 0.50
Nodes (4): As hipóteses se confirmam?, O que cada veredito quer dizer, O que isso não prova, Quadro

### Community 101 - "Resultados"
Cohesion: 0.10
Nodes (20): 10. Redes neurais para grafos (GNN), 12. Quantas sementes bastam? A AP média com 10, 100, 500 e 1000, 13. Tipo de rede, passeios aleatórios, cosseno e a coletora que esvazia o dinheiro, 14. Cuidados na interpretação, 15. Conclusão parcial, 16. Próximos passos, 1. Cenário base: o tabular parece bastar, 2. Cenários de dificuldade: a vantagem do tabular vinha dos atalhos do gerador (+12 more)

### Community 102 - "n_clusters"
Cohesion: 0.20
Nodes (10): kmeans, large_fraction, n_clusters, max, min, valores, inteiro, max (+2 more)

### Community 103 - "pandas"
Cohesion: 0.19
Nodes (16): [`test_anomaly.py`](../../tests/test_anomaly.py), bcb_reference(), blob_with_outlier(), test_autoencoder_is_reproducible_with_the_seed(), test_dbscan_falls_back_to_core_points_on_big_datasets(), test_dbscan_handles_mostly_identical_accounts(), test_detector_flags_outlier(), test_ecod_uses_both_tails() (+8 more)

### Community 104 - "json"
Cohesion: 0.31
Nodes (7): [`test_buscar.py`](../../tests/test_buscar.py), _cofre(), test_codigo_acha_pelo_nome_e_mostra_so_vizinhos_do_repositorio(), test_codigo_citado_conta_as_notas_que_apontam_para_cada_py(), test_normalizar_ignora_acentos_maiusculas_e_separadores(), test_notas_exigem_todos_os_termos_e_poem_o_titulo_na_frente(), test_termos_tiram_palavras_de_parada_mas_guardam_a_expressao()

### Community 105 - "test_gnn.py"
Cohesion: 0.24
Nodes (6): [`test_gnn.py`](../../tests/test_gnn.py), ring_in_sparse_network(), test_dominant_refuses_graphs_that_would_not_fit(), test_dominant_scores_are_aligned_and_flag_the_ring(), test_sage_finds_the_rest_of_the_ring_from_a_few_known(), test_sage_learns_the_ring_from_structure_alone()

### Community 106 - "negativos_dificeis"
Cohesion: 0.20
Nodes (10): negativos_dificeis, calendar, employees_per_merchant, fraud_hours, n_rings, p_fast_forwarder, p_new_fraud_account, p_organizer (+2 more)

### Community 107 - "Módulos"
Cohesion: 0.19
Nodes (5): `laundering_depth` (função), _amounts(), laundering_depth(), similar_accounts(), widest_path()

### Community 108 - "plot_critical_difference"
Cohesion: 0.18
Nodes (6): `model_color` (função), `plot_critical_difference` (função), Teste de Friedman e diferença crítica de Nemenyi, _plot(), model_color(), plot_critical_difference()

### Community 109 - "Mapa"
Cohesion: 0.20
Nodes (10): 1. Dados, 2. Exploração, 3. Modelos, 4. Avaliação, 5. Interpretação, Ferramentas, Mapa, Pipeline (+2 more)

### Community 110 - "test_gnn_direcionada.py"
Cohesion: 0.32
Nodes (5): [`test_gnn_direcionada.py`](../../tests/test_gnn_direcionada.py), prepared(), test_graphsage_beats_chance_and_covers_every_account(), test_graphsage_is_available(), test_graphsage_is_reproducible_with_the_seed()

### Community 111 - "Notas da pesquisa no Obsidian"
Cohesion: 0.18
Nodes (11): A skill `/documentar`, Abrir, Busca única nos dois grafos, Cores do grafo, por tipo de nota, Grafo de conhecimento do código (Graphify), Notas da pesquisa no Obsidian, Para agentes e ferramentas de IA, Plugins da comunidade (opcionais) (+3 more)

### Community 112 - "graphsage_scores"
Cohesion: 0.20
Nodes (6): `pixfraud.gnn`, Quem usa este módulo, graphsage_scores(), Escrevendo um teste novo, O que cada arquivo testa, Testes

### Community 113 - "alpha"
Cohesion: 0.22
Nodes (9): max, min, valores, autoencoder, alpha, bottleneck, max, min (+1 more)

### Community 114 - "contingency_test"
Cohesion: 0.20
Nodes (9): `contingency_test` (função), [`analisar_tipo_de_rede.py`](../../scripts/02_exploracao/analisar_tipo_de_rede.py), [`criar_grafo.py`](../../scripts/02_exploracao/criar_grafo.py), [`inferencia_atributos.py`](../../scripts/02_exploracao/inferencia_atributos.py), [`padroes_no_tempo.py`](../../scripts/02_exploracao/padroes_no_tempo.py), `scripts/02_exploracao/`, [`testes_por_padrao_externo.py`](../../scripts/02_exploracao/testes_por_padrao_externo.py), [`visualizar_rede.py`](../../scripts/02_exploracao/visualizar_rede.py) (+1 more)

### Community 115 - "Cola: teoria dos grafos × NetworkX"
Cohesion: 0.40
Nodes (4): Armadilhas comuns, Cola: teoria dos grafos × NetworkX, Comandos, Glossário

### Community 116 - "isolation_forest"
Cohesion: 0.17
Nodes (9): Classes e funções, `isolation_forest` (função), `pixfraud.models.unsupervised.isolation.isolation_forest`, Quem usa este módulo, `pixfraud.models.unsupervised.isolation`, Quem usa este módulo, `pixfraud.models.unsupervised`, Quem usa este módulo (+1 more)

### Community 117 - "min_samples_leaf"
Cohesion: 0.31
Nodes (9): min_samples_leaf, inteiro, max, min, valores, random_forest, max_depth, max_features (+1 more)

### Community 118 - "matplotlib_pyplot"
Cohesion: 0.10
Nodes (7): `plot_value_matrix` (função), _plot_ablation(), _plot_ceiling(), _plot(), _plot(), _plot(), plot_value_matrix()

### Community 119 - "_over_time"
Cohesion: 0.07
Nodes (23): `checkpoint_flags` (função), Classes e funções, `exposure_times` (função), `first_flags` (função), `pixfraud.online`, Quem usa este módulo, `recovered_amount` (função), `relevant_checkpoints` (função) (+15 more)

### Community 120 - "compare_with_reference"
Cohesion: 0.14
Nodes (10): `equivalence_test` (função), [`auditar_papeis.py`](../../scripts/01_dados/auditar_papeis.py), [`baixar_dados_bcb.py`](../../scripts/01_dados/baixar_dados_bcb.py), [`gerar_dataset.py`](../../scripts/01_dados/gerar_dataset.py), [`importar_dataset.py`](../../scripts/01_dados/importar_dataset.py), `scripts/01_dados/`, [`validar_realismo.py`](../../scripts/01_dados/validar_realismo.py), compare_with_reference() (+2 more)

### Community 121 - "_mean_percentile"
Cohesion: 0.25
Nodes (4): _known_frauds(), main(), _mean_percentile(), _scores()

### Community 122 - "aleatorio"
Cohesion: 0.12
Nodes (16): aleatorio, amount_mu, calendar, estrutura_aleatoria, fraud_amount_shift, fraud_hours, laundering_typologies, merchant_amount_mu (+8 more)

### Community 123 - "compare_groups"
Cohesion: 0.12
Nodes (13): `compare_groups` (função), `dunn_posthoc` (função), `holm_correction` (função), `kruskal_groups` (função), Correção de Holm, Delta de Cliff ($\delta$), Teste de Kruskal-Wallis, Teste de Mann-Whitney (+5 more)

### Community 124 - "`scripts/ferramentas/`"
Cohesion: 0.22
Nodes (9): [`buscar.py`](../../scripts/ferramentas/buscar.py), [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py), [`exportar_grafo_de_notas.py`](../../scripts/ferramentas/exportar_grafo_de_notas.py), [`gerar_historico.py`](../../scripts/ferramentas/gerar_historico.py), [`gerar_ilustracoes.py`](../../scripts/ferramentas/gerar_ilustracoes.py), [`gerar_relatorio.py`](../../scripts/ferramentas/gerar_relatorio.py), [`ilustrar_grafos_de_conhecimento.py`](../../scripts/ferramentas/ilustrar_grafos_de_conhecimento.py), [`ilustrar_testes.py`](../../scripts/ferramentas/ilustrar_testes.py) (+1 more)

### Community 125 - "test_tuning.py"
Cohesion: 0.16
Nodes (12): `pixfraud.models`, Quem usa este módulo, `pixfraud.tuning`, Quem usa este módulo, [`test_tuning.py`](../../tests/test_tuning.py), test_choose_keeps_the_current_config_on_a_tie(), test_every_grid_names_real_models_and_parameters(), test_expand_only_touches_parameters_whose_winner_is_at_an_edge() (+4 more)

### Community 126 - "fraudar"
Cohesion: 0.25
Nodes (7): `pixfraud.graph_models`, Quem usa este módulo, Classes e funções, `fraudar` (função), `pixfraud.models.unsupervised.graph.fraudar`, Quem usa este módulo, fraudar()

### Community 127 - "_plot_roles"
Cohesion: 0.22
Nodes (3): categorical_variables(), _plot_roles(), summarize()

### Community 128 - "autoencoder"
Cohesion: 0.33
Nodes (6): alpha, bottleneck, contamination, max_iter, seed, autoencoder

### Community 129 - "isolation_forest"
Cohesion: 0.33
Nodes (6): contamination, max_features, max_samples, n_estimators, seed, isolation_forest

### Community 130 - "local_outlier_factor"
Cohesion: 0.25
Nodes (7): Classes e funções, `local_outlier_factor` (função), `pixfraud.models.unsupervised.proximity.local_outlier_factor`, Quem usa este módulo, `pixfraud.models.unsupervised.proximity`, Quem usa este módulo, local_outlier_factor()

### Community 131 - "pattern_tests"
Cohesion: 0.15
Nodes (11): `effect_size_label` (função), `pattern_tests` (função), [`testes_por_padrao.py`](../../scripts/02_exploracao/testes_por_padrao.py), Como foi testado, H8 fora do gerador: o AMLworld, Próximos passos, Resultados, Testes de hipótese por padrão de fraude (H8) (+3 more)

### Community 132 - "one_class_svm"
Cohesion: 0.33
Nodes (6): one_class_svm, gamma, max_exact, n_components, nu, seed

### Community 133 - "_grafo_de_notas"
Cohesion: 0.15
Nodes (8): _cor_da_nota(), _grafo_de_notas(), _grafo_do_codigo(), _grupos_do_obsidian(), main(), _pasta(), _rotulo(), Ferramentas

### Community 134 - "_plot_metric"
Cohesion: 0.28
Nodes (3): _append_to_saved(), _plot_effects(), _plot_metric()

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

### Community 140 - "plot_heat_graph"
Cohesion: 0.14
Nodes (7): `explain_account` (função), `flow_layout` (função), `plot_risk_heatmap` (função), explain_account(), flow_layout(), reorder(), plot_risk_heatmap()

### Community 141 - "test_app.py"
Cohesion: 0.29
Nodes (4): [`test_app.py`](../../tests/test_app.py), app(), test_app_runs_all_tabs_with_the_saved_dataset(), test_typed_seed_generates_a_new_network()

### Community 145 - "quadrilhas_realistas"
Cohesion: 0.22
Nodes (9): quadrilhas_realistas, collector_cashout, fraud_hours, laundering_typologies, n_rings, p_contested, p_new_fraud_account, p_recruited_mule (+1 more)

### Community 146 - "pca"
Cohesion: 0.33
Nodes (5): Classes e funções, `pca` (função), `pixfraud.models.unsupervised.statistical.pca`, Quem usa este módulo, pca()

### Community 147 - "test_patterns.py"
Cohesion: 0.24
Nodes (10): `cycle` (função), [`test_patterns.py`](../../tests/test_patterns.py), cycle(), test_chain_loses_fee_at_each_hop(), test_cycle_is_strongly_connected(), test_cycles_through_skips_reciprocal_pairs(), test_fast_cycle_count_matches_the_walk(), test_flow_layout_and_exports() (+2 more)

### Community 148 - "main"
Cohesion: 0.40
Nodes (3): _evaluate(), main(), _summarize()

### Community 149 - "structural_null"
Cohesion: 0.22
Nodes (3): found_by_models(), marks(), structural_null()

### Community 150 - "null_model_tests"
Cohesion: 0.27
Nodes (6): `null_model_test` (função), `null_model_tests` (função), Testes por etapa, null_model_test(), null_model_tests(), _z_score()

### Community 151 - "n_neighbors"
Cohesion: 0.53
Nodes (6): n_neighbors, n_neighbors, inteiro, max, min, valores

### Community 152 - "Testes"
Cohesion: 0.14
Nodes (11): [`test_exploration.py`](../../tests/test_exploration.py), [`test_features.py`](../../tests/test_features.py), [`test_pipeline.py`](../../tests/test_pipeline.py), Testes, test_generate_network_is_reproducible_and_follows_the_scenario(), test_network_summary_counts_by_hand(), test_rank_models_orders_each_group_by_ap_and_feeds_the_picker(), test_top_k_outcome_sorts_hits_misses_and_false_alarms() (+3 more)

### Community 154 - "Próximos passos"
Cohesion: 0.29
Nodes (7): As 10 próximas atividades, em ordem, Dados, Feito desde a última atualização, Para a próxima reunião, Pesquisa, Próximos passos, Repositório

### Community 155 - "Fluxo da pesquisa"
Cohesion: 0.29
Nodes (7): A ordem das etapas, As pastas seguem as etapas, Cada etapa no projeto, Como está hoje × o ideal, Fluxo da pesquisa, Mapa mental, Por que esta ordem

### Community 157 - "min_samples"
Cohesion: 0.33
Nodes (6): dbscan, min_samples, inteiro, max, min, valores

### Community 158 - "coletor_ativo"
Cohesion: 0.33
Nodes (6): coletor_ativo, collector_payouts, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction

### Community 159 - "repasse_lento"
Cohesion: 0.33
Nodes (6): repasse_lento, forward_delay_min, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction

### Community 161 - "one_class_svm.py"
Cohesion: 0.14
Nodes (7): Classes e funções, `one_class_svm` (função), `pixfraud.models.unsupervised.boundary.one_class_svm`, Quem usa este módulo, `pixfraud.models.unsupervised.boundary`, Quem usa este módulo, one_class_svm()

### Community 163 - "sem_valor"
Cohesion: 0.50
Nodes (4): sem_valor, fraud_amount_shift, fraud_hours, p_new_fraud_account

### Community 165 - "model_label"
Cohesion: 0.09
Nodes (8): `model_label` (função), _bars(), _plot(), _plot(), _save_scenario(), _plot(), _plot(), model_label()

### Community 167 - "gamma"
Cohesion: 0.40
Nodes (5): max, min, valores, one_class_svm, gamma

### Community 168 - "realista"
Cohesion: 0.40
Nodes (5): realista, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction

### Community 171 - "com_inativos"
Cohesion: 0.50
Nodes (4): com_inativos, fraud_hours, p_new_fraud_account, quiet_fraction

### Community 174 - "Revisão bibliográfica"
Cohesion: 0.50
Nodes (4): Como fichar uma leitura, Fichamentos, Revisão bibliográfica, Sugestões de leitura

### Community 176 - "`scripts/03_modelos/`"
Cohesion: 0.50
Nodes (4): [`avaliar_modelos.py`](../../scripts/03_modelos/avaliar_modelos.py), [`otimizar_hiperparametros.py`](../../scripts/03_modelos/otimizar_hiperparametros.py), [`rodar_experimento.py`](../../scripts/03_modelos/rodar_experimento.py), `scripts/03_modelos/`

### Community 177 - "Documentação da pesquisa"
Cohesion: 0.50
Nodes (4): A pesquisa, Anotações, Documentação da pesquisa, Documentação do código e dos dados

### Community 181 - "busca_hiperparametros.yaml"
Cohesion: 0.29
Nodes (6): knn, method, local_outlier_factor, pca, components, weighted

### Community 182 - "`pixfraud.models.unsupervised.neural`"
Cohesion: 0.33
Nodes (3): `pixfraud.models.unsupervised.neural`, Quem usa este módulo, Documentação do código

## Knowledge Gaps
- **1 isolated node(s):** `pixfraud`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1521 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `modelos` connect `modelos` to `resultados.md`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `generate_dataset()` (e.g. with ``draw_structure` (função)` and ``generate_dataset` (função)`) actually correct?**
  _`generate_dataset()` has 5 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pixfraud` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `audit_roles` be split into smaller, more focused modules?**
  _Cohesion score 0.10144927536231885 - nodes in this community are weakly interconnected._
- **Why does `Módulos` connect `external.py` to `main`, `out_of_fold_scores`, `explorer.py`, `conformal.py`, `prepare`, `plot_heat_graph`, `argparse`, `network.py`, `test_graph_tools.py`, `build_graph`, `search_space.py`, `hubs_authorities`, `build_features`, `label_spreading`, `test_experiment.py`, `burst_features`, `draw_graph`, `Detection`, `graph_from_csv`, `account_type.py`, `communities.py`, `Classes e funções`, ``pixfraud.algorithms``, ``pixfraud.stats``, `bcb.py`, `test_temporal.py`, `load_dataset`, `test_algorithms.py`, `run_resumable`, `seeded_models`, `Módulos`, `matplotlib_pyplot`, `_over_time`, `compare_groups`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Should `modelos` be split into smaller, more focused modules?**
  _Cohesion score 0.043478260869565216 - nodes in this community are weakly interconnected._
- **Why does `modelos` connect `modelos` to `autoencoder`, `isolation_forest`, `one_class_svm`, `dbscan`, `gradient_boosting`, `kmeans`, `random_forest`, `experimento_otimizado.yaml`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._