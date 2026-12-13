# Graph Report - deteccao-fraudes-pix-grafos  (2026-12-13)

## Corpus Check
- 299 files · ~188,220 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 3, .bib 1)

## Summary
- 3038 nodes · 7746 edges · 182 communities (159 shown, 23 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 947 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `56445000`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- audit_roles
- modelos
- test_scripts.py
- flow.py
- bursts.py
- explorer.py
- external.py
- test_docs.py
- prepare_matrix
- gerar_historico.py
- conformal.py
- test_simulation.py
- rank_models
- draw_graph
- argparse
- _plot_changes
- network.py
- Histórico de mudanças
- main
- simulacao
- buscar.py
- out_of_fold_scores
- Classes e funções
- pca
- structural_features
- test_temporal.py
- stats.py
- simulacao
- unsupervised/__init__.py
- pixfraud
- plot_heat_graph
- simulation.py
- cenarios.yaml
- tuning/__init__.py
- patterns.py
- Plano de testes estatísticos
- label_spreading
- build_features
- build_graph
- test_experiment.py
- _over_time
- ecod.py
- mapa-do-codigo.md
- sage_supervised_scores
- Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning
- gnn.py
- test_bcb.py
- resultados.md
- Modelos usados na pesquisa (e outros que caberiam)
- _stage_evaluation
- Detection
- testes.md
- graph_from_csv
- graphsage_scores
- Classes e funções
- account_type.py
- ast
- fraudar_scores
- subprocess
- communities.py
- dbscan
- SimulationConfig
- Módulos
- Modelos
- calibrado
- max_leaf_nodes
- _profile
- Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning
- aleatorio
- compare_runs
- reproduzir_tudo.py
- _fraud_ring
- modelos
- evaluate
- explorador.py
- fit_sage
- matplotlib_pyplot
- temporal_trail
- Instruções para agentes
- Resultados
- prepare
- Glossário
- pytest
- DataFrame
- exportar_grafo_de_notas.py
- detect_communities
- A rede Pix dentro do cofre
- test_algorithms.py
- test_graph_models.py
- mapa-dos-scripts.md
- Documentar
- _grafo_de_notas
- `scripts/04_avaliacao/`
- blocking_accounts
- run_resumable
- dominant_scores
- seeded_models
- pixfraud.gnn.md
- dimensions
- isolation_forest
- _plot_metric
- test_exploration.py
- n_clusters
- pandas
- json
- test_gnn.py
- negativos_dificeis
- test_tuning.py
- time_windows
- Mapa
- numpy
- _fraud_ring
- _features
- alpha
- quadrilhas_realistas
- Cola: teoria dos grafos × NetworkX
- isolation_forest
- _one_network
- plot_value_matrix
- `pixfraud.models.semi_supervised.personalized_pagerank`
- compare_with_reference
- _mean_percentile
- is_company
- load_amlworld_patterns
- `scripts/ferramentas/`
- describe
- fraudar
- _plot
- autoencoder
- isolation_forest
- local_outlier_factor
- cycles_through
- one_class_svm
- test_external.py
- test_features.py
- dbscan
- gradient_boosting
- kmeans
- random_forest
- experimento_otimizado.yaml
- oddball_scores
- Explorador interativo
- test_flow.py
- fetch
- pca
- Testes
- _plot
- `pixfraud.anomaly`
- test_evaluation.py
- n_neighbors
- Testes
- `scripts/03_modelos/`
- Próximos passos
- Fluxo da pesquisa
- `pixfraud`
- roles_with_victims
- min_samples
- coletor_ativo
- _plot_typologies
- one_class_svm.py
- null_model_tests
- _plot
- _plot
- _plot_share
- repasse_lento
- codigo/README.md
- gamma
- realista
- dwell_time
- `scripts/05_interpretacao/`
- com_inativos
- Revisão bibliográfica
- Estudos: teoria dos grafos aplicada a fraudes no Pix
- pattern_positions
- kmeans
- `pixfraud.models.unsupervised.proximity.knn`
- _attach_roles
- Classes e funções
- pixfraud.models.supervised.md

## God Nodes (most connected - your core abstractions)
1. `generate_dataset()` - 82 edges
2. `Módulos` - 67 edges
3. `simulacao` - 42 edges
4. `simulacao` - 39 edges
5. `prepare()` - 36 edges
6. `SimulationConfig` - 36 edges
7. `build_graph()` - 36 edges
8. `prepare_matrix()` - 36 edges
9. `save_metadata()` - 35 edges
10. `Detection` - 35 edges

## Surprising Connections (you probably didn't know these)
- ``model_scores` (função)` --references--> `Prepared`  [INFERRED]
  docs/codigo/pixfraud.tuning.search.md → src/pixfraud/experiment.py
- ``load_experiment_config` (função)` --references--> `load_experiment_config()`  [INFERRED]
  docs/codigo/pixfraud.experiment.md → src/pixfraud/experiment.py
- ``prepare` (função)` --references--> `prepare()`  [INFERRED]
  docs/codigo/pixfraud.experiment.md → src/pixfraud/experiment.py
- ``run_resumable` (função)` --references--> `run_resumable()`  [INFERRED]
  docs/codigo/pixfraud.experiment.md → src/pixfraud/experiment.py
- `Pipeline` --references--> `run_resumable()`  [INFERRED]
  scripts/mapa-dos-scripts.md → src/pixfraud/experiment.py

## Import Cycles
- 4-file cycle: `src/pixfraud/models/__init__.py -> src/pixfraud/models/unsupervised/__init__.py -> src/pixfraud/models/unsupervised/neural/__init__.py -> src/pixfraud/models/unsupervised/neural/dominant.py -> src/pixfraud/models/__init__.py`

## Communities (182 total, 23 thin omitted)

### Community 0 - "audit_roles"
Cohesion: 0.09
Nodes (21): `audit_roles` (função), Classes e funções, `draw_structure` (função), Funções internas, `generate_dataset` (função), `load_config` (função), `load_dataset` (função), `pixfraud.simulation` (+13 more)

### Community 1 - "modelos"
Cohesion: 0.04
Nodes (46): contamination, max_iter, seed, eps, eps_quantile, max_exact, min_samples, contamination (+38 more)

### Community 2 - "test_scripts.py"
Cohesion: 0.15
Nodes (36): [`test_scripts.py`](../../tests/test_scripts.py), save_dataset(), _check_metadata(), _require_torch(), _run(), test_auditar_papeis(), test_avaliar_atributos(), test_avaliar_cenarios() (+28 more)

### Community 3 - "flow.py"
Cohesion: 0.20
Nodes (8): Fluxo máximo e corte mínimo, main(), _as_list(), blocking_cut(), _flow_network(), max_money_flow(), relevant_accounts(), test_single_source_is_limited_by_its_route()

### Community 4 - "bursts.py"
Cohesion: 0.11
Nodes (15): `burst_features` (função), `burst_table` (função), Classes e funções, `group_features` (função), `pixfraud.bursts`, Quem usa este módulo, [`test_bursts.py`](../../tests/test_bursts.py), _scores() (+7 more)

### Community 5 - "explorer.py"
Cohesion: 0.10
Nodes (20): Classes e funções, `community_layout` (função), `explorer_payload` (função), Funções internas, `network_explorer_html` (função), `pixfraud.explorer`, Quem usa este módulo, `save_network_explorer` (função) (+12 more)

### Community 6 - "external.py"
Cohesion: 0.18
Nodes (7): _account(), _accounts_table(), _amlworld_chunk(), load_amlworld(), load_paysim(), _parties(), _project_format()

### Community 7 - "test_docs.py"
Cohesion: 0.09
Nodes (23): [`test_docs.py`](../../tests/test_docs.py), A skill `/documentar`, Abrir, Busca única nos dois grafos, Cores do grafo, por tipo de nota, Grafo de conhecimento do código (Graphify), Notas da pesquisa no Obsidian, Para agentes e ferramentas de IA (+15 more)

### Community 8 - "prepare_matrix"
Cohesion: 0.12
Nodes (6): `autoencoder` (função), Classes e funções, `pixfraud.models.unsupervised.neural.autoencoder`, Quem usa este módulo, prepare_matrix(), autoencoder()

### Community 9 - "gerar_historico.py"
Cohesion: 0.15
Nodes (9): build_history(), days_of(), describe_files(), is_shallow(), kind_of(), main(), read_commits(), render_day() (+1 more)

### Community 10 - "conformal.py"
Cohesion: 0.11
Nodes (20): `benjamini_hochberg` (função), `calibration_needed` (função), Classes e funções, `conformal_pvalues` (função), `false_discovery` (função), Funções internas, `pixfraud.conformal`, Quem usa este módulo (+12 more)

### Community 11 - "test_simulation.py"
Cohesion: 0.11
Nodes (34): [`test_simulation.py`](../../tests/test_simulation.py), generate_dataset(), test_checkpoint_flags_budget(), test_pipeline_end_to_end(), calibrated(), dataset(), test_calibrated_scenario_matches_bcb_numbers(), test_collector_payouts_and_cashout_are_alternatives() (+26 more)

### Community 12 - "rank_models"
Cohesion: 0.12
Nodes (14): `all_model_scores` (função), Classes e funções, `generate_network` (função), `network_summary` (função), `picker_entries` (função), `pixfraud.exploration`, Quem usa este módulo, `rank_models` (função) (+6 more)

### Community 13 - "draw_graph"
Cohesion: 0.13
Nodes (13): Funções internas, `graph_html` (função), `pixfraud.visualization`, Quem usa este módulo, `save_graph` (função), draw_graph(), _format_amount(), graph_html() (+5 more)

### Community 14 - "argparse"
Cohesion: 0.08
Nodes (29): `summarize_runs` (função), Intervalo de confiança (IC 95%), main(), main(), main(), main(), main(), main() (+21 more)

### Community 15 - "_plot_changes"
Cohesion: 0.22
Nodes (4): _legit_group(), _plot_changes(), _plot_queue(), _shares()

### Community 16 - "network.py"
Cohesion: 0.06
Nodes (32): Classes e funções, `compare_network_models` (função), `component_summary` (função), `degree_sequence` (função), `fit_power_law` (função), Funções internas, `giant_component` (função), `pixfraud.network` (+24 more)

### Community 17 - "Histórico de mudanças"
Cohesion: 0.11
Nodes (18): 01/10/2026, 02/10/2026, 06/10/2026, 08/10/2026, 12/10/2026, 12/12/2026, 13/10/2026, 13/12/2026 (+10 more)

### Community 18 - "main"
Cohesion: 0.12
Nodes (9): _convergence(), _draws(), main(), _one_seed(), _paired_needs(), _plot(), _run(), _seeds_for_power() (+1 more)

### Community 19 - "simulacao"
Cohesion: 0.05
Nodes (42): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+34 more)

### Community 20 - "buscar.py"
Cohesion: 0.13
Nodes (10): buscar_codigo(), buscar_notas(), _carregar_exportador(), _casa(), codigo_citado(), grafo_velho(), _lista(), main() (+2 more)

### Community 21 - "out_of_fold_scores"
Cohesion: 0.06
Nodes (25): Classes e funções, `known_fraud_out_of_fold` (função), `out_of_fold_scores` (função), `pixfraud.models.supervised.cross_validation`, Quem usa este módulo, `pixfraud.models.supervised`, Quem usa este módulo, Classes e funções (+17 more)

### Community 22 - "Classes e funções"
Cohesion: 0.11
Nodes (19): Classes e funções, `draw_graph` (função), `format_ci` (função), `format_number` (função), `model_color` (função), `model_label` (função), `plot_critical_difference` (função), `plot_differences` (função) (+11 more)

### Community 23 - "pca"
Cohesion: 0.17
Nodes (9): pca, components, weighted, atributos, betweenness_k, seed, Configurações, Criar um cenário (+1 more)

### Community 24 - "structural_features"
Cohesion: 0.15
Nodes (9): `core_numbers` (função), `participation_coefficient` (função), `structural_features` (função), Coeficiente de participação, K-núcleo (core number), core_numbers(), participation_coefficient(), _power_law_score() (+1 more)

### Community 25 - "test_temporal.py"
Cohesion: 0.23
Nodes (8): [`test_temporal.py`](../../tests/test_temporal.py), temporal_reachability(), test_backward_reachability_respects_time(), test_dwell_time_and_windows(), test_forward_reachability_gives_earliest_arrival(), test_temporal_features(), test_trail_with_max_delay_and_hops(), tx()

### Community 27 - "simulacao"
Cohesion: 0.05
Nodes (39): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+31 more)

### Community 28 - "unsupervised/__init__.py"
Cohesion: 0.15
Nodes (9): Classes e funções, `node2vec_embedding` (função), `node2vec_isolation_forest` (função), `pixfraud.models.unsupervised.graph.node2vec`, Quem usa este módulo, `pixfraud.models.unsupervised.graph`, Quem usa este módulo, node2vec_embedding() (+1 more)

### Community 30 - "plot_heat_graph"
Cohesion: 0.12
Nodes (9): `explain_account` (função), `flow_layout` (função), `plot_heat_graph` (função), `plot_risk_heatmap` (função), explain_account(), flow_layout(), reorder(), plot_heat_graph() (+1 more)

### Community 32 - "cenarios.yaml"
Cohesion: 0.15
Nodes (12): base, sem_atalhos, fraud_hours, p_new_fraud_account, sem_horario, fraud_hours, sem_idade, p_new_fraud_account (+4 more)

### Community 33 - "tuning/__init__.py"
Cohesion: 0.05
Nodes (34): `average_precision` (função), `choose` (função), `chosen_params` (função), Classes e funções, `model_scores` (função), `pixfraud.tuning.search`, Quem usa este módulo, `score_candidates` (função) (+26 more)

### Community 34 - "patterns.py"
Cohesion: 0.18
Nodes (12): `load_amlworld_patterns` (função), 8. Validação externa: AMLworld, Ferramentas para criar grafos, _add(), chain(), cycle(), fan_in(), fan_out() (+4 more)

### Community 35 - "Plano de testes estatísticos"
Cohesion: 0.22
Nodes (9): Como os testes aparecem nas figuras, Documentação, Funções em [`stats.py`](../src/pixfraud/stats.py), Implementação, Kruskal-Wallis ou Friedman?, Plano de testes estatísticos, Referências, Regras gerais (+1 more)

### Community 36 - "label_spreading"
Cohesion: 0.12
Nodes (9): Classes e funções, `label_spreading` (função), `pixfraud.models.semi_supervised.label_spreading`, Quem usa este módulo, `pixfraud.models.semi_supervised`, Quem usa este módulo, [`avaliar_propagacao.py`](../../scripts/04_avaliacao/avaliar_propagacao.py), label_spreading() (+1 more)

### Community 37 - "build_features"
Cohesion: 0.14
Nodes (13): `build_features` (função), Classes e funções, `graph_features` (função), `pixfraud.features`, Quem usa este módulo, `tabular_features` (função), Coeficiente de agrupamento (clustering), Grau (in_degree, out_degree) (+5 more)

### Community 38 - "build_graph"
Cohesion: 0.16
Nodes (11): `build_graph` (função), Classes e funções, `graph_from_csv` (função), `graph_from_edges` (função), `money_trail` (função), `pixfraud.graph`, Quem usa este módulo, Grafo direcionado ponderado (+3 more)

### Community 39 - "test_experiment.py"
Cohesion: 0.13
Nodes (19): [`test_experiment.py`](../../tests/test_experiment.py), _evaluate(), _summarize(), run_seeds(), _planted(), _square(), test_comparisons_use_known_feature_sets(), test_feature_ablation_finds_the_informative_feature() (+11 more)

### Community 40 - "_over_time"
Cohesion: 0.07
Nodes (24): `checkpoint_flags` (função), Classes e funções, `exposure_times` (função), `first_flags` (função), `pixfraud.online`, Quem usa este módulo, `recovered_amount` (função), `relevant_checkpoints` (função) (+16 more)

### Community 41 - "ecod.py"
Cohesion: 0.19
Nodes (5): Classes e funções, `ecod` (função), `pixfraud.models.unsupervised.statistical.ecod`, Quem usa este módulo, ecod()

### Community 42 - "mapa-do-codigo.md"
Cohesion: 0.21
Nodes (4): `pixfraud.models.unsupervised.neural`, Quem usa este módulo, `pixfraud.models.unsupervised.statistical`, Quem usa este módulo

### Community 43 - "sage_supervised_scores"
Cohesion: 0.20
Nodes (6): `pixfraud.gnn`, Quem usa este módulo, `pixfraud.models.supervised.neural.graphsage`, Quem usa este módulo, sage_known_fraud_scores(), sage_supervised_scores()

### Community 44 - "Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning"
Cohesion: 0.20
Nodes (10): 1. Objetivos do Projeto, 2. Procedimentos Metodológicos, 3. Cronograma, 4. Referências Bibliográficas, Cursos e materiais complementares, Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning, Introdução, Objetivo Geral (+2 more)

### Community 45 - "gnn.py"
Cohesion: 0.11
Nodes (11): `pixfraud.models.supervised.neural.graphsage_directed`, Quem usa este módulo, `adjacency` (função), `available` (função), Classes e funções, `pixfraud.models.torch_utils`, Quem usa este módulo, `require_torch` (função) (+3 more)

### Community 46 - "test_bcb.py"
Cohesion: 0.25
Nodes (8): [`test_bcb.py`](../../tests/test_bcb.py), _http(), _Resposta, _servidor(), urlopen(), test_desiste_depois_das_tentativas(), test_nao_tenta_de_novo_em_erro_definitivo(), test_tenta_de_novo_em_504_e_falha_de_conexao()

### Community 47 - "resultados.md"
Cohesion: 0.08
Nodes (18): Classes raras (desbalanceamento), Conta laranja (conta de passagem), DBSCAN e k-distance, Detecção conformal (p-valor por conta), Isolation Forest, K-Means, KNN (k vizinhos mais próximos), Local Outlier Factor (LOF) (+10 more)

### Community 48 - "Modelos usados na pesquisa (e outros que caberiam)"
Cohesion: 0.18
Nodes (11): 1. Preparação dos atributos, 2. [Isolation Forest](glossario/isolation-forest.md) (não supervisionado), 3. [DBSCAN](glossario/dbscan-e-k-distance.md) (não supervisionado), 4. [Local Outlier Factor — LOF](glossario/lof.md) (não supervisionado), 5. Louvain e OddBall (dentro dos atributos), 6. [PageRank](glossario/pagerank.md) personalizado, para "[culpa por associação](glossario/propagacao-de-risco.md)" (semi-supervisionado), 7. [Random Forest](glossario/random-forest.md), como teto (supervisionado), 9. [Redes neurais para grafos](glossario/redes-neurais-para-grafos.md) (GNN) (+3 more)

### Community 49 - "_stage_evaluation"
Cohesion: 0.15
Nodes (9): `plot_normality` (função), `plot_test_statistic` (função), _grid(), _stage_data(), _stage_evaluation(), _stage_exploration(), _stage_models(), plot_normality() (+1 more)

### Community 50 - "Detection"
Cohesion: 0.14
Nodes (4): `detection` (função), Detection, detection(), top_fraction()

### Community 52 - "graph_from_csv"
Cohesion: 0.21
Nodes (8): [`test_graph_tools.py`](../../tests/test_graph_tools.py), graph_from_csv(), A(), test_adjacency_matrix_sums_are_degrees(), test_describe(), test_graph_from_csv_example(), test_graph_from_edges_aggregates_or_keeps_parallel_edges(), test_money_trail_directions()

### Community 53 - "graphsage_scores"
Cohesion: 0.12
Nodes (9): Classes e funções, `directed_sage` (função), `graphsage_scores` (função), directed_sage(), __init__(), graphsage_scores(), Escrevendo um teste novo, O que cada arquivo testa (+1 more)

### Community 54 - "Classes e funções"
Cohesion: 0.11
Nodes (15): `chain` (função), Classes e funções, `cycle` (função), `fan_in` (função), `fan_out` (função), `fraud_nodes` (função), Funções internas, `inject` (função) (+7 more)

### Community 55 - "account_type.py"
Cohesion: 0.15
Nodes (11): Classes e funções, `is_company` (função), `pixfraud.account_type`, Quem usa este módulo, `rank_within_type` (função), `standardize_within_type` (função), `without_company_payments` (função), _one_network() (+3 more)

### Community 56 - "ast"
Cohesion: 0.07
Nodes (24): app_note(), build_notes(), _cli_options(), _definition_block(), _definitions(), directories_note(), _first_line(), _front() (+16 more)

### Community 57 - "fraudar_scores"
Cohesion: 0.21
Nodes (12): Classes e funções, `fraudar_blocks` (função), `fraudar_scores` (função), Funções internas, `pixfraud.communities`, Quem usa este módulo, [`avaliar_fraudar.py`](../../scripts/04_avaliacao/avaliar_fraudar.py), FRAUDAR (+4 more)

### Community 58 - "subprocess"
Cohesion: 0.14
Nodes (8): [`test_historico.py`](../../tests/test_historico.py), _git(), _versioned_paths(), _commit(), repo(), test_history_lists_each_day_with_what_was_created_and_changed(), test_kind_of_file(), test_saved_history_matches_the_commits()

### Community 59 - "communities.py"
Cohesion: 0.17
Nodes (10): `community_summary` (função), `densest_subgraph` (função), `peeling_scores` (função), `undirected_simple` (função), community_summary(), _densest(), densest_subgraph(), _fraudar_weighted() (+2 more)

### Community 60 - "dbscan"
Cohesion: 0.17
Nodes (11): Classes e funções, `Detection` (classe), `pixfraud.models.base`, `prepare_matrix` (função), Quem usa este módulo, `top_fraction` (função), Classes e funções, `dbscan` (função) (+3 more)

### Community 61 - "SimulationConfig"
Cohesion: 0.18
Nodes (5): _dataset_pequeno(), _chain_slots(), SimulationConfig, data(), test_dataset_without_rings_has_only_legit_accounts()

### Community 62 - "Módulos"
Cohesion: 0.08
Nodes (24): `bipartite_projection` (função), Classes e funções, `cosine_similarity` (função), `find_pattern` (função), Funções internas, `hubs_authorities` (função), `laundering_depth` (função), `longest_chain` (função) (+16 more)

### Community 63 - "Modelos"
Cohesion: 0.17
Nodes (12): As pastas, Cada modelo, Como cada modelo se saiu, Como reproduzir, Modelos, Não supervisionados, O ganho de verdade: nas redes de teste, O que a tabela diz (+4 more)

### Community 64 - "calibrado"
Cohesion: 0.10
Nodes (20): calibrado, amount_mu, calendar, collector_cashout, employees_per_merchant, fraud_amount_shift, fraud_hours, laundering_typologies (+12 more)

### Community 65 - "max_leaf_nodes"
Cohesion: 0.12
Nodes (19): gradient_boosting, learning_rate, max_leaf_nodes, min_samples_leaf, max, min, valores, inteiro (+11 more)

### Community 67 - "Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning"
Cohesion: 0.14
Nodes (14): Atributos, Como começar, Como o dinheiro se move, Dados, Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning, Estrutura, Grafos de conhecimento: Obsidian e Graphify, Graphify: o mapa do código (+6 more)

### Community 68 - "aleatorio"
Cohesion: 0.12
Nodes (16): aleatorio, amount_mu, calendar, estrutura_aleatoria, fraud_amount_shift, fraud_hours, laundering_typologies, merchant_amount_mu (+8 more)

### Community 69 - "compare_runs"
Cohesion: 0.05
Nodes (49): `bootstrap_metric` (função), Classes e funções, `compare_groups` (função), `compare_runs` (função), `contingency_test` (função), `dunn_posthoc` (função), `effect_size_label` (função), `epsilon_squared_label` (função) (+41 more)

### Community 70 - "reproduzir_tudo.py"
Cohesion: 0.12
Nodes (8): abrir(), anotar(), formatar(), gnn_disponivel(), graphify(), para_abrir(), plano(), tempos_medios()

### Community 71 - "_fraud_ring"
Cohesion: 0.20
Nodes (6): _after_activity(), _collector_payouts(), _hops(), _later(), _launder(), test_activity_clock()

### Community 72 - "modelos"
Cohesion: 0.12
Nodes (16): contamination, contamination, method, n_neighbors, n_neighbors, modelos, ecod, knn (+8 more)

### Community 73 - "evaluate"
Cohesion: 0.12
Nodes (16): Classes e funções, `evaluate` (função), `pixfraud.evaluation`, Quem usa este módulo, `ranking_metrics` (função), `recall_by_group` (função), Average precision (AP), Precision@k (+8 more)

### Community 74 - "explorador.py"
Cohesion: 0.17
Nodes (4): br(), brl(), roll_dice(), use_shortcut()

### Community 75 - "fit_sage"
Cohesion: 0.15
Nodes (7): Classes e funções, `fit_sage` (função), `GraphSAGE` (classe), `sage_known_fraud_scores` (função), `sage_supervised_scores` (função), fit_sage(), GraphSAGE

### Community 76 - "matplotlib_pyplot"
Cohesion: 0.11
Nodes (9): _chance_table(), _plot_comparisons(), _plot_critical_difference(), _plot_models(), _animacao(), _legenda(), main(), _padroes() (+1 more)

### Community 77 - "temporal_trail"
Cohesion: 0.15
Nodes (8): `temporal_trail` (função), Caminho temporal, _best_hops(), _check_direction(), temporal_features(), temporal_trail(), temporal_trail_transactions(), windowed_in_degree()

### Community 78 - "Instruções para agentes"
Cohesion: 0.25
Nodes (8): Ao editar notas, Autoria, Como se orientar, Código, Git, Instruções para agentes, Norma de escrita: explícito sem ser cansativo, Regra principal: LGPD no contexto do Pix

### Community 79 - "Resultados"
Cohesion: 0.11
Nodes (19): 10. Redes neurais para grafos (GNN), 12. Quantas sementes bastam? A AP média com 10, 100, 500 e 1000, 13. Tipo de rede, passeios aleatórios, cosseno e a coletora que esvazia o dinheiro, 14. Cuidados na interpretação, 15. Conclusão parcial, 16. Próximos passos, 1. Cenário base: o tabular parece bastar, 2. Cenários de dificuldade: a vantagem do tabular vinha dos atalhos do gerador (+11 more)

### Community 80 - "prepare"
Cohesion: 0.07
Nodes (18): explorer_page(), model_scores(), network(), network_title(), `Prepared` (classe), main(), _models(), main() (+10 more)

### Community 81 - "Glossário"
Cohesion: 0.40
Nodes (5): Avaliação e estatística, Detecção, Glossário, Pix e dados, Teoria dos grafos

### Community 82 - "pytest"
Cohesion: 0.23
Nodes (17): [`test_stats.py`](../../tests/test_stats.py), _roles_sample(), test_bootstrap_metric_perfect_ranking(), test_cliffs_delta_and_labels(), test_compare_groups_finds_the_separating_feature(), test_compare_runs_and_summary_by_scenario(), test_compare_runs_between_models(), test_contingency_test() (+9 more)

### Community 83 - "DataFrame"
Cohesion: 0.11
Nodes (13): _accounts_table(), _amounts(), _camouflage_transactions(), _contestations(), _day_weights(), _front_companies(), _has_look_alikes(), _look_alike_transactions() (+5 more)

### Community 84 - "exportar_grafo_de_notas.py"
Cohesion: 0.20
Nodes (5): como_json(), _filtros_do_cofre(), grafo_de_notas(), main(), notas_do_cofre()

### Community 85 - "detect_communities"
Cohesion: 0.16
Nodes (12): `detect_communities` (função), [`test_communities.py`](../../tests/test_communities.py), Comunidades e modularidade (Louvain), detect_communities(), test_communities_split_the_cliques(), test_densest_subgraph_finds_planted_clique(), test_fraudar_finds_rings_one_after_another(), test_fraudar_scores_ignore_a_block_that_is_most_of_the_network() (+4 more)

### Community 86 - "A rede Pix dentro do cofre"
Cohesion: 0.50
Nodes (4): A rede Pix dentro do cofre, Como gerar outros recortes, Figuras estáticas, Rede inteira, interativa

### Community 87 - "test_algorithms.py"
Cohesion: 0.24
Nodes (10): [`test_algorithms.py`](../../tests/test_algorithms.py), money_backbone(), graph_from_edges(), test_cosine_similarity_is_the_angle_between_vectors(), test_find_pattern_locates_injected_scatter_gather(), test_hits_similarity_and_projection(), test_laundering_depth_and_longest_chain(), test_money_backbone_keeps_main_source() (+2 more)

### Community 88 - "test_graph_models.py"
Cohesion: 0.21
Nodes (10): [`test_graph_models.py`](../../tests/test_graph_models.py), peeling_scores(), sparse_graph_with_block(), test_densest_subgraph_still_finds_the_block(), test_fraudar_detector_marks_the_block(), test_node2vec_embedding_handles_isolated_accounts(), test_node2vec_embedding_is_reproducible(), test_node2vec_isolation_forest_returns_one_score_per_account() (+2 more)

### Community 89 - "mapa-dos-scripts.md"
Cohesion: 0.06
Nodes (19): Guia do explorador, Parâmetros dos experimentos, Diretórios, Cronograma, A pesquisa, Anotações, Documentação da pesquisa, Documentação do código e dos dados (+11 more)

### Community 90 - "Documentar"
Cohesion: 0.29
Nodes (7): 1. Veja o que mudou, 2. Escreva só onde a mudança chega, 3. Confira cada número, 4. Regenere o que é gerado, 5. Teste e só então faça o commit, 6. Conte o que fez, Documentar

### Community 91 - "_grafo_de_notas"
Cohesion: 0.17
Nodes (7): _cor_da_nota(), _grafo_de_notas(), _grafo_do_codigo(), _grupos_do_obsidian(), main(), _pasta(), _rotulo()

### Community 92 - "`scripts/04_avaliacao/`"
Cohesion: 0.20
Nodes (10): [`avaliar_atributos.py`](../../scripts/04_avaliacao/avaliar_atributos.py), [`avaliar_cenarios.py`](../../scripts/04_avaliacao/avaliar_cenarios.py), [`avaliar_conformal.py`](../../scripts/04_avaliacao/avaliar_conformal.py), [`avaliar_deteccao_online.py`](../../scripts/04_avaliacao/avaliar_deteccao_online.py), [`avaliar_externo.py`](../../scripts/04_avaliacao/avaliar_externo.py), [`avaliar_gnn.py`](../../scripts/04_avaliacao/avaliar_gnn.py), [`avaliar_janelas_de_1h.py`](../../scripts/04_avaliacao/avaliar_janelas_de_1h.py), [`avaliar_robustez.py`](../../scripts/04_avaliacao/avaliar_robustez.py) (+2 more)

### Community 93 - "blocking_accounts"
Cohesion: 0.18
Nodes (9): `blocking_accounts` (função), `blocking_cut` (função), Classes e funções, Funções internas, `max_money_flow` (função), `pixfraud.flow`, Quem usa este módulo, `relevant_accounts` (função) (+1 more)

### Community 94 - "run_resumable"
Cohesion: 0.22
Nodes (4): `process_pool` (função), process_pool(), _run_and_save(), run_resumable()

### Community 95 - "dominant_scores"
Cohesion: 0.18
Nodes (6): Classes e funções, `dominant_scores` (função), `pixfraud.models.unsupervised.neural.dominant`, Quem usa este módulo, Redes neurais para grafos (GNN), dominant_scores()

### Community 96 - "seeded_models"
Cohesion: 0.06
Nodes (28): `all_model_scores` (função), Classes e funções, `feature_ablation` (função), Funções internas, `known_fraud_scores` (função), `load_experiment_config` (função), `load_scenarios` (função), `pixfraud.experiment` (+20 more)

### Community 97 - "pixfraud.gnn.md"
Cohesion: 0.24
Nodes (4): `pixfraud.models.supervised.neural`, Quem usa este módulo, [`reproduzir_tudo.py`](../../scripts/reproduzir_tudo.py), `scripts/ (raiz)`

### Community 98 - "dimensions"
Cohesion: 0.18
Nodes (11): inteiro, max, min, valores, node2vec_if, dimensions, window, inteiro (+3 more)

### Community 99 - "isolation_forest"
Cohesion: 0.20
Nodes (10): isolation_forest, max_features, max_samples, n_estimators, max, min, valores, max (+2 more)

### Community 100 - "_plot_metric"
Cohesion: 0.28
Nodes (3): _append_to_saved(), _plot_effects(), _plot_metric()

### Community 101 - "test_exploration.py"
Cohesion: 0.36
Nodes (5): [`test_exploration.py`](../../tests/test_exploration.py), test_generate_network_is_reproducible_and_follows_the_scenario(), test_network_summary_counts_by_hand(), test_rank_models_orders_each_group_by_ap_and_feeds_the_picker(), test_top_k_outcome_sorts_hits_misses_and_false_alarms()

### Community 102 - "n_clusters"
Cohesion: 0.20
Nodes (10): kmeans, large_fraction, n_clusters, max, min, valores, inteiro, max (+2 more)

### Community 103 - "pandas"
Cohesion: 0.19
Nodes (16): [`test_anomaly.py`](../../tests/test_anomaly.py), bcb_reference(), blob_with_outlier(), test_autoencoder_is_reproducible_with_the_seed(), test_dbscan_falls_back_to_core_points_on_big_datasets(), test_dbscan_handles_mostly_identical_accounts(), test_detector_flags_outlier(), test_ecod_uses_both_tails() (+8 more)

### Community 104 - "json"
Cohesion: 0.18
Nodes (7): [`test_buscar.py`](../../tests/test_buscar.py), _cofre(), test_codigo_acha_pelo_nome_e_mostra_so_vizinhos_do_repositorio(), test_codigo_citado_conta_as_notas_que_apontam_para_cada_py(), test_normalizar_ignora_acentos_maiusculas_e_separadores(), test_notas_exigem_todos_os_termos_e_poem_o_titulo_na_frente(), test_termos_tiram_palavras_de_parada_mas_guardam_a_expressao()

### Community 105 - "test_gnn.py"
Cohesion: 0.24
Nodes (6): [`test_gnn.py`](../../tests/test_gnn.py), ring_in_sparse_network(), test_dominant_refuses_graphs_that_would_not_fit(), test_dominant_scores_are_aligned_and_flag_the_ring(), test_sage_finds_the_rest_of_the_ring_from_a_few_known(), test_sage_learns_the_ring_from_structure_alone()

### Community 106 - "negativos_dificeis"
Cohesion: 0.20
Nodes (10): negativos_dificeis, calendar, employees_per_merchant, fraud_hours, n_rings, p_fast_forwarder, p_new_fraud_account, p_organizer (+2 more)

### Community 107 - "test_tuning.py"
Cohesion: 0.16
Nodes (12): `pixfraud.models`, Quem usa este módulo, `pixfraud.tuning`, Quem usa este módulo, [`test_tuning.py`](../../tests/test_tuning.py), test_choose_keeps_the_current_config_on_a_tie(), test_every_grid_names_real_models_and_parameters(), test_expand_only_touches_parameters_whose_winner_is_at_an_edge() (+4 more)

### Community 108 - "time_windows"
Cohesion: 0.22
Nodes (8): Classes e funções, Funções internas, `load_amlworld` (função), `load_paysim` (função), `pixfraud.external`, Quem usa este módulo, `time_windows` (função), time_windows()

### Community 109 - "Mapa"
Cohesion: 0.20
Nodes (10): 1. Dados, 2. Exploração, 3. Modelos, 4. Avaliação, 5. Interpretação, Ferramentas, Mapa, Pipeline (+2 more)

### Community 110 - "numpy"
Cohesion: 0.10
Nodes (10): [`test_gnn_direcionada.py`](../../tests/test_gnn_direcionada.py), categorical_variables(), _plot_roles(), summarize(), _precision_at_k(), prepared(), test_graphsage_beats_chance_and_covers_every_account(), test_graphsage_is_available() (+2 more)

### Community 111 - "_fraud_ring"
Cohesion: 0.40
Nodes (3): _fraud_ring(), _pick_person(), _recruit()

### Community 113 - "alpha"
Cohesion: 0.22
Nodes (9): max, min, valores, autoencoder, alpha, bottleneck, max, min (+1 more)

### Community 114 - "quadrilhas_realistas"
Cohesion: 0.22
Nodes (9): quadrilhas_realistas, collector_cashout, fraud_hours, laundering_typologies, n_rings, p_contested, p_new_fraud_account, p_recruited_mule (+1 more)

### Community 115 - "Cola: teoria dos grafos × NetworkX"
Cohesion: 0.40
Nodes (4): Armadilhas comuns, Cola: teoria dos grafos × NetworkX, Comandos, Glossário

### Community 116 - "isolation_forest"
Cohesion: 0.20
Nodes (7): Classes e funções, `isolation_forest` (função), `pixfraud.models.unsupervised.isolation.isolation_forest`, Quem usa este módulo, `pixfraud.models.unsupervised.isolation`, Quem usa este módulo, isolation_forest()

### Community 117 - "_one_network"
Cohesion: 0.40
Nodes (3): `cliffs_delta` (função), _one_network(), cliffs_delta()

### Community 118 - "plot_value_matrix"
Cohesion: 0.10
Nodes (7): `plot_value_matrix` (função), _plot_ablation(), _plot_ceiling(), _plot(), _plot(), _plot(), plot_value_matrix()

### Community 119 - "`pixfraud.models.semi_supervised.personalized_pagerank`"
Cohesion: 0.50
Nodes (4): Classes e funções, `pixfraud.models.semi_supervised.personalized_pagerank`, `propagate_risk` (função), Quem usa este módulo

### Community 121 - "_mean_percentile"
Cohesion: 0.25
Nodes (4): _known_frauds(), main(), _mean_percentile(), _scores()

### Community 122 - "is_company"
Cohesion: 0.31
Nodes (6): [`test_account_type.py`](../../tests/test_account_type.py), is_company(), test_is_company_follows_the_given_order(), test_rank_within_type_ignores_the_other_type(), test_standardize_within_type_centers_each_type(), test_without_company_payments()

### Community 123 - "load_amlworld_patterns"
Cohesion: 0.22
Nodes (5): `pattern_accounts` (função), main(), _account_id(), load_amlworld_patterns(), pattern_accounts()

### Community 124 - "`scripts/ferramentas/`"
Cohesion: 0.22
Nodes (9): [`buscar.py`](../../scripts/ferramentas/buscar.py), [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py), [`exportar_grafo_de_notas.py`](../../scripts/ferramentas/exportar_grafo_de_notas.py), [`gerar_historico.py`](../../scripts/ferramentas/gerar_historico.py), [`gerar_ilustracoes.py`](../../scripts/ferramentas/gerar_ilustracoes.py), [`gerar_relatorio.py`](../../scripts/ferramentas/gerar_relatorio.py), [`ilustrar_grafos_de_conhecimento.py`](../../scripts/ferramentas/ilustrar_grafos_de_conhecimento.py), [`ilustrar_testes.py`](../../scripts/ferramentas/ilustrar_testes.py) (+1 more)

### Community 125 - "describe"
Cohesion: 0.22
Nodes (4): `adjacency_matrix` (função), `describe` (função), adjacency_matrix(), describe()

### Community 126 - "fraudar"
Cohesion: 0.25
Nodes (7): `pixfraud.graph_models`, Quem usa este módulo, Classes e funções, `fraudar` (função), `pixfraud.models.unsupervised.graph.fraudar`, Quem usa este módulo, fraudar()

### Community 128 - "autoencoder"
Cohesion: 0.33
Nodes (6): alpha, bottleneck, contamination, max_iter, seed, autoencoder

### Community 129 - "isolation_forest"
Cohesion: 0.33
Nodes (6): contamination, max_features, max_samples, n_estimators, seed, isolation_forest

### Community 130 - "local_outlier_factor"
Cohesion: 0.25
Nodes (7): Classes e funções, `local_outlier_factor` (função), `pixfraud.models.unsupervised.proximity.local_outlier_factor`, Quem usa este módulo, `pixfraud.models.unsupervised.proximity`, Quem usa este módulo, local_outlier_factor()

### Community 131 - "cycles_through"
Cohesion: 0.07
Nodes (18): `cycles_through` (função), `parallel_paths` (função), `pattern_tests` (função), Como foi testado, H8 fora do gerador: o AMLworld, Próximos passos, Resultados, Testes de hipótese por padrão de fraude (H8) (+10 more)

### Community 132 - "one_class_svm"
Cohesion: 0.33
Nodes (6): one_class_svm, gamma, max_exact, n_components, nu, seed

### Community 133 - "test_external.py"
Cohesion: 0.36
Nodes (7): [`test_external.py`](../../tests/test_external.py), test_amlworld_payment_formats(), test_load_amlworld(), test_load_amlworld_patterns(), test_load_paysim(), test_pattern_positions(), test_time_windows_relabel_each_window()

### Community 134 - "test_features.py"
Cohesion: 0.29
Nodes (4): [`test_features.py`](../../tests/test_features.py), chain(), test_features(), test_graph_aggregates_repeated_pairs()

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

### Community 140 - "oddball_scores"
Cohesion: 0.29
Nodes (5): `egonet_features` (função), `oddball_scores` (função), Egonet e OddBall, egonet_features(), oddball_scores()

### Community 141 - "Explorador interativo"
Cohesion: 0.67
Nodes (3): As abas, Escolher a rede, Explorador interativo

### Community 142 - "test_flow.py"
Cohesion: 0.39
Nodes (6): [`test_flow.py`](../../tests/test_flow.py), test_blocking_accounts(), test_label_spreading_pulls_toward_known_sides(), test_label_spreading_reaches_ring_members(), test_max_flow_equals_min_cut(), test_propagate_risk_reaches_ring_members()

### Community 145 - "fetch"
Cohesion: 0.29
Nodes (5): Classes e funções, `fetch` (função), `pixfraud.bcb`, Quem usa este módulo, fetch()

### Community 146 - "pca"
Cohesion: 0.33
Nodes (5): Classes e funções, `pca` (função), `pixfraud.models.unsupervised.statistical.pca`, Quem usa este módulo, pca()

### Community 147 - "Testes"
Cohesion: 0.21
Nodes (12): [`test_patterns.py`](../../tests/test_patterns.py), [`test_pipeline.py`](../../tests/test_pipeline.py), Testes, test_chain_loses_fee_at_each_hop(), test_cycle_is_strongly_connected(), test_cycles_through_skips_reciprocal_pairs(), test_flow_layout_and_exports(), test_inject_maps_victims_to_existing_accounts() (+4 more)

### Community 150 - "test_evaluation.py"
Cohesion: 0.43
Nodes (5): [`test_evaluation.py`](../../tests/test_evaluation.py), test_plot_value_matrix(), test_ranking_metrics(), test_recall_by_group(), test_standard_result_figures()

### Community 151 - "n_neighbors"
Cohesion: 0.31
Nodes (9): knn, method, n_neighbors, local_outlier_factor, n_neighbors, inteiro, max, min (+1 more)

### Community 152 - "Testes"
Cohesion: 0.29
Nodes (4): [`test_app.py`](../../tests/test_app.py), app(), test_app_runs_all_tabs_with_the_saved_dataset(), test_typed_seed_generates_a_new_network()

### Community 153 - "`scripts/03_modelos/`"
Cohesion: 0.50
Nodes (4): [`avaliar_modelos.py`](../../scripts/03_modelos/avaliar_modelos.py), [`otimizar_hiperparametros.py`](../../scripts/03_modelos/otimizar_hiperparametros.py), [`rodar_experimento.py`](../../scripts/03_modelos/rodar_experimento.py), `scripts/03_modelos/`

### Community 154 - "Próximos passos"
Cohesion: 0.29
Nodes (7): As 10 próximas atividades, em ordem, Dados, Feito desde a última atualização, Para a próxima reunião, Pesquisa, Próximos passos, Repositório

### Community 155 - "Fluxo da pesquisa"
Cohesion: 0.29
Nodes (7): A ordem das etapas, As pastas seguem as etapas, Cada etapa no projeto, Como está hoje × o ideal, Fluxo da pesquisa, Mapa mental, Por que esta ordem

### Community 158 - "min_samples"
Cohesion: 0.33
Nodes (6): dbscan, min_samples, inteiro, max, min, valores

### Community 159 - "coletor_ativo"
Cohesion: 0.33
Nodes (6): coletor_ativo, collector_payouts, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction

### Community 161 - "one_class_svm.py"
Cohesion: 0.12
Nodes (9): Classes e funções, `one_class_svm` (função), `pixfraud.models.unsupervised.boundary.one_class_svm`, Quem usa este módulo, `pixfraud.models.unsupervised.boundary`, Quem usa este módulo, `pixfraud.models.unsupervised`, Quem usa este módulo (+1 more)

### Community 162 - "null_model_tests"
Cohesion: 0.11
Nodes (17): `null_model_tests` (função), [`auditar_papeis.py`](../../scripts/01_dados/auditar_papeis.py), [`baixar_dados_bcb.py`](../../scripts/01_dados/baixar_dados_bcb.py), [`gerar_dataset.py`](../../scripts/01_dados/gerar_dataset.py), [`importar_dataset.py`](../../scripts/01_dados/importar_dataset.py), `scripts/01_dados/`, [`validar_realismo.py`](../../scripts/01_dados/validar_realismo.py), [`analisar_tipo_de_rede.py`](../../scripts/02_exploracao/analisar_tipo_de_rede.py) (+9 more)

### Community 166 - "repasse_lento"
Cohesion: 0.33
Nodes (6): repasse_lento, forward_delay_min, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction

### Community 169 - "gamma"
Cohesion: 0.40
Nodes (5): max, min, valores, one_class_svm, gamma

### Community 170 - "realista"
Cohesion: 0.40
Nodes (5): realista, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction

### Community 171 - "dwell_time"
Cohesion: 0.40
Nodes (3): `dwell_time` (função), Tempo de permanência (dwell time), dwell_time()

### Community 172 - "`scripts/05_interpretacao/`"
Cohesion: 0.40
Nodes (5): [`avaliar_fraude_pj.py`](../../scripts/05_interpretacao/avaliar_fraude_pj.py), [`investigar_calibrado.py`](../../scripts/05_interpretacao/investigar_calibrado.py), [`investigar_falsos_positivos.py`](../../scripts/05_interpretacao/investigar_falsos_positivos.py), [`investigar_salario.py`](../../scripts/05_interpretacao/investigar_salario.py), `scripts/05_interpretacao/`

### Community 173 - "com_inativos"
Cohesion: 0.50
Nodes (4): com_inativos, fraud_hours, p_new_fraud_account, quiet_fraction

### Community 174 - "Revisão bibliográfica"
Cohesion: 0.50
Nodes (4): Como fichar uma leitura, Fichamentos, Revisão bibliográfica, Sugestões de leitura

### Community 175 - "Estudos: teoria dos grafos aplicada a fraudes no Pix"
Cohesion: 0.50
Nodes (4): Como usar, Dados de exemplo, Estudos: teoria dos grafos aplicada a fraudes no Pix, Roteiro

### Community 178 - "kmeans"
Cohesion: 0.20
Nodes (9): App e testes, Mapa do código, Pacote `pixfraud`, Scripts, Classes e funções, `kmeans` (função), `pixfraud.models.unsupervised.proximity.kmeans`, Quem usa este módulo (+1 more)

### Community 179 - "`pixfraud.models.unsupervised.proximity.knn`"
Cohesion: 0.33
Nodes (5): Classes e funções, `knn` (função), `pixfraud.models.unsupervised.proximity.knn`, Quem usa este módulo, knn()

### Community 183 - "Classes e funções"
Cohesion: 0.25
Nodes (8): Classes e funções, Funções internas, `pixfraud.temporal`, Quem usa este módulo, `temporal_features` (função), `temporal_reachability` (função), `temporal_trail_transactions` (função), `windowed_in_degree` (função)

## Knowledge Gaps
- **1 isolated node(s):** `pixfraud`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1334 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `modelos` connect `modelos` to `resultados.md`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `generate_dataset()` (e.g. with ``draw_structure` (função)` and ``generate_dataset` (função)`) actually correct?**
  _`generate_dataset()` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pixfraud` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `audit_roles` be split into smaller, more focused modules?**
  _Cohesion score 0.09230769230769231 - nodes in this community are weakly interconnected._
- **Why does `simulacao` connect `simulacao` to `resultados.md`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Should `modelos` be split into smaller, more focused modules?**
  _Cohesion score 0.043478260869565216 - nodes in this community are weakly interconnected._
- **Why does `modelos` connect `modelos` to `autoencoder`, `isolation_forest`, `one_class_svm`, `dbscan`, `gradient_boosting`, `kmeans`, `random_forest`, `experimento_otimizado.yaml`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._