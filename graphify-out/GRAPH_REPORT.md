# Graph Report - deteccao-fraudes-pix-grafos  (2026-12-14)

## Corpus Check
- 300 files · ~190,737 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 3, .bib 1)

## Summary
- 3052 nodes · 7779 edges · 163 communities (134 shown, 29 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 963 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `71e69534`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- audit_roles
- modelos
- test_scripts.py
- flow.py
- out_of_fold_scores
- explorer.py
- external.py
- test_docs.py
- prepare_matrix
- gerar_historico.py
- conformal.py
- test_simulation.py
- rank_models
- visualization.py
- argparse
- _plot_changes
- network.py
- gradient_boosting_scores
- main
- simulacao
- json
- supervised/__init__.py
- Notas da pesquisa no Obsidian
- atributos
- structural_features
- _plot_models
- stats.py
- simulacao
- unsupervised/__init__.py
- pixfraud
- _module_name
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
- sage_supervised_scores
- Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning
- gnn.py
- test_bcb.py
- resultados.md
- Modelos usados na pesquisa (e outros que caberiam)
- _stage_evaluation
- Detection
- documentar_codigo.py
- graph_from_csv
- graphsage_scores
- _evaluate
- account_type.py
- ast
- fraudar_scores
- subprocess
- communities.py
- dbscan
- _measure
- Módulos
- Modelos
- calibrado
- max_leaf_nodes
- _profile
- prepare_matrix
- aleatorio
- compare_runs
- reproduzir_tudo.py
- _fraud_ring
- modelos
- evaluate
- graph.py
- fit_sage
- gerar_ilustracoes.py
- test_temporal.py
- Instruções para agentes
- _plot_degrees
- categorical_variables
- Glossário
- pytest
- DataFrame
- exportar_grafo_de_notas.py
- detect_communities
- A rede Pix dentro do cofre
- test_algorithms.py
- test_graph_models.py
- mapa-da-pesquisa.md
- Documentar
- mapa-dos-testes.md
- `scripts/04_avaliacao/`
- blocking_accounts
- run_resumable
- dominant_scores
- seeded_models
- gerar_relatorio.py
- dimensions
- isolation_forest
- As hipóteses se confirmam?
- Testes de hipótese por padrão de fraude (H8)
- n_clusters
- pandas
- json
- test_gnn.py
- negativos_dificeis
- main
- Onde mexer para...
- Mapa
- test_gnn_direcionada.py
- Configurações
- _features
- alpha
- _precision_at_k
- Cola: teoria dos grafos × NetworkX
- isolation_forest
- _one_network
- matplotlib_pyplot
- `pixfraud.models.semi_supervised.personalized_pagerank`
- compare_with_reference
- _mean_percentile
- two_cliques
- sparse_graph_with_block
- `scripts/ferramentas/`
- describe
- fraudar
- configs/README.md
- autoencoder
- isolation_forest
- local_outlier_factor
- cycles_through
- one_class_svm
- glossario/README.md
- test_features.py
- dbscan
- gradient_boosting
- kmeans
- random_forest
- experimento_otimizado.yaml
- _known_frauds
- _suffix
- test_flow.py
- _scenarios
- pca
- Testes
- scripts/README.md
- models/README.md
- busca_hiperparametros.yaml
- Testes
- Próximos passos
- Fluxo da pesquisa
- roles_with_victims
- one_class_svm.py
- _z_score
- _plot
- _plot_share
- Revisão bibliográfica
- kmeans
- `pixfraud.models.unsupervised.proximity.knn`
- _attach_roles

## God Nodes (most connected - your core abstractions)
1. `generate_dataset()` - 82 edges
2. `Módulos` - 67 edges
3. `simulacao` - 42 edges
4. `simulacao` - 39 edges
5. `SimulationConfig` - 36 edges
6. `build_graph()` - 36 edges
7. `prepare()` - 36 edges
8. `prepare_matrix()` - 36 edges
9. `Detection` - 35 edges
10. `save_metadata()` - 35 edges

## Surprising Connections (you probably didn't know these)
- `[`auditar_papeis.py`](../../scripts/01_dados/auditar_papeis.py)` --references--> `audit_roles()`  [INFERRED]
  docs/codigo/scripts.01_dados.md → src/pixfraud/simulation.py
- `[`validar_realismo.py`](../../scripts/01_dados/validar_realismo.py)` --references--> `null_model_test()`  [INFERRED]
  docs/codigo/scripts.01_dados.md → src/pixfraud/stats.py
- `[`test_pipeline.py`](../../tests/test_pipeline.py)` --references--> `test_pipeline_end_to_end()`  [INFERRED]
  docs/codigo/testes.md → tests/test_pipeline.py
- `Regras gerais` --references--> `compare_runs()`  [INFERRED]
  docs/plano-de-testes-estatisticos.md → src/pixfraud/stats.py
- `Funções em [`stats.py`](../src/pixfraud/stats.py)` --references--> `contingency_test()`  [INFERRED]
  docs/plano-de-testes-estatisticos.md → src/pixfraud/stats.py

## Import Cycles
- 4-file cycle: `src/pixfraud/models/__init__.py -> src/pixfraud/models/unsupervised/__init__.py -> src/pixfraud/models/unsupervised/neural/__init__.py -> src/pixfraud/models/unsupervised/neural/dominant.py -> src/pixfraud/models/__init__.py`

## Communities (163 total, 29 thin omitted)

### Community 0 - "audit_roles"
Cohesion: 0.06
Nodes (25): `audit_roles` (função), Classes e funções, `draw_structure` (função), Funções internas, `generate_dataset` (função), `load_config` (função), `load_dataset` (função), `pixfraud.simulation` (+17 more)

### Community 1 - "modelos"
Cohesion: 0.04
Nodes (46): contamination, max_iter, seed, eps, eps_quantile, max_exact, min_samples, contamination (+38 more)

### Community 2 - "test_scripts.py"
Cohesion: 0.15
Nodes (36): [`test_scripts.py`](../../tests/test_scripts.py), _git(), _check_metadata(), _require_torch(), _run(), test_auditar_papeis(), test_avaliar_atributos(), test_avaliar_cenarios() (+28 more)

### Community 3 - "flow.py"
Cohesion: 0.21
Nodes (6): `relevant_accounts` (função), Fluxo máximo e corte mínimo, _as_list(), blocking_cut(), _flow_network(), relevant_accounts()

### Community 4 - "out_of_fold_scores"
Cohesion: 0.16
Nodes (9): Classes e funções, `known_fraud_out_of_fold` (função), `out_of_fold_scores` (função), `pixfraud.models.supervised.cross_validation`, Quem usa este módulo, `pixfraud.models.supervised`, Quem usa este módulo, known_fraud_out_of_fold() (+1 more)

### Community 5 - "explorer.py"
Cohesion: 0.09
Nodes (22): Classes e funções, `community_layout` (função), `explorer_payload` (função), Funções internas, `network_explorer_html` (função), `pixfraud.explorer`, Quem usa este módulo, `save_network_explorer` (função) (+14 more)

### Community 6 - "external.py"
Cohesion: 0.06
Nodes (38): `amlworld_rates` (função), Classes e funções, Funções internas, `laundering_keys` (função), `load_amlworld` (função), `load_paysim` (função), `pattern_accounts` (função), `pixfraud.external` (+30 more)

### Community 7 - "test_docs.py"
Cohesion: 0.13
Nodes (13): [`test_docs.py`](../../tests/test_docs.py), Cores do grafo, por tipo de nota, _code_docs(), test_code_docs_are_up_to_date(), test_code_graph_leaves_out_private_and_generated_files(), test_every_directory_is_described(), test_every_docs_folder_has_a_named_map_note(), test_every_folder_has_a_readme() (+5 more)

### Community 8 - "prepare_matrix"
Cohesion: 0.14
Nodes (7): `top_fraction` (função), `autoencoder` (função), Classes e funções, `pixfraud.models.unsupervised.neural.autoencoder`, Quem usa este módulo, top_fraction(), autoencoder()

### Community 9 - "gerar_historico.py"
Cohesion: 0.07
Nodes (27): 01/10/2026, 02/10/2026, 06/10/2026, 08/10/2026, 12/10/2026, 12/12/2026, 13/10/2026, 13/12/2026 (+19 more)

### Community 10 - "conformal.py"
Cohesion: 0.06
Nodes (40): `benjamini_hochberg` (função), `calibration_needed` (função), Classes e funções, `conformal_pvalues` (função), `false_discovery` (função), Funções internas, `pixfraud.conformal`, Quem usa este módulo (+32 more)

### Community 11 - "test_simulation.py"
Cohesion: 0.08
Nodes (42): [`test_simulation.py`](../../tests/test_simulation.py), _chain_slots(), generate_dataset(), _has_look_alikes(), SimulationConfig, data(), prepared(), calibrated() (+34 more)

### Community 12 - "rank_models"
Cohesion: 0.07
Nodes (25): explorer_page(), model_scores(), network(), network_title(), `all_model_scores` (função), Classes e funções, `generate_network` (função), `network_summary` (função) (+17 more)

### Community 13 - "visualization.py"
Cohesion: 0.05
Nodes (44): Classes e funções, `draw_graph` (função), `explain_account` (função), `flow_layout` (função), `format_ci` (função), `format_number` (função), Funções internas, `graph_html` (função) (+36 more)

### Community 14 - "argparse"
Cohesion: 0.08
Nodes (34): main(), main(), main(), main(), main(), main(), main(), _score_star() (+26 more)

### Community 15 - "_plot_changes"
Cohesion: 0.32
Nodes (3): _plot_changes(), _plot_queue(), _shares()

### Community 16 - "network.py"
Cohesion: 0.09
Nodes (28): Classes e funções, `compare_network_models` (função), `component_summary` (função), `degree_sequence` (função), `fit_power_law` (função), Funções internas, `giant_component` (função), `pixfraud.network` (+20 more)

### Community 17 - "gradient_boosting_scores"
Cohesion: 0.20
Nodes (7): Classes e funções, `gradient_boosting_scores` (função), `make_gradient_boosting` (função), `pixfraud.models.supervised.trees.gradient_boosting`, Quem usa este módulo, gradient_boosting_scores(), make_gradient_boosting()

### Community 18 - "main"
Cohesion: 0.14
Nodes (6): _convergence(), _draws(), _one_seed(), _paired_needs(), _plot(), _run()

### Community 19 - "simulacao"
Cohesion: 0.05
Nodes (42): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+34 more)

### Community 20 - "json"
Cohesion: 0.06
Nodes (19): buscar_codigo(), buscar_notas(), _carregar_exportador(), _casa(), codigo_citado(), grafo_velho(), _lista(), main() (+11 more)

### Community 21 - "supervised/__init__.py"
Cohesion: 0.16
Nodes (9): Classes e funções, `make_random_forest` (função), `pixfraud.models.supervised.trees.random_forest`, Quem usa este módulo, `random_forest_known_fraud_scores` (função), `random_forest_scores` (função), make_random_forest(), random_forest_known_fraud_scores() (+1 more)

### Community 22 - "Notas da pesquisa no Obsidian"
Cohesion: 0.17
Nodes (11): A skill `/documentar`, Abrir, Busca única nos dois grafos, Grafo de conhecimento do código (Graphify), Notas da pesquisa no Obsidian, Para agentes e ferramentas de IA, Plugins da comunidade (opcionais), Por que nenhuma nota se chama "README" (+3 more)

### Community 23 - "atributos"
Cohesion: 0.67
Nodes (3): atributos, betweenness_k, seed

### Community 24 - "structural_features"
Cohesion: 0.10
Nodes (17): Classes e funções, `community_summary` (função), `core_numbers` (função), `detect_communities` (função), `egonet_features` (função), `fraudar_blocks` (função), `fraudar_scores` (função), `oddball_scores` (função) (+9 more)

### Community 25 - "_plot_models"
Cohesion: 0.22
Nodes (4): _chance_table(), _plot_comparisons(), _plot_critical_difference(), _plot_models()

### Community 26 - "stats.py"
Cohesion: 0.16
Nodes (10): Classes raras (desbalanceamento), Correção de Holm, Delta de Cliff ($\delta$), Teste de Friedman e diferença crítica de Nemenyi, Intervalo de confiança (IC 95%), Teste de Mann-Whitney, Otimização de hiperparâmetros, ROC-AUC (+2 more)

### Community 27 - "simulacao"
Cohesion: 0.05
Nodes (39): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+31 more)

### Community 28 - "unsupervised/__init__.py"
Cohesion: 0.13
Nodes (9): Classes e funções, `node2vec_embedding` (função), `node2vec_isolation_forest` (função), `pixfraud.models.unsupervised.graph.node2vec`, Quem usa este módulo, `pixfraud.models.unsupervised.graph`, Quem usa este módulo, node2vec_embedding() (+1 more)

### Community 30 - "_module_name"
Cohesion: 0.32
Nodes (4): _imports(), _module_name(), _note_of(), _who_imports()

### Community 31 - "simulation.py"
Cohesion: 0.07
Nodes (5): main(), 3. Modelos, _seeds_for_power(), 4. Avaliação, 5. Interpretação

### Community 32 - "cenarios.yaml"
Cohesion: 0.05
Nodes (42): base, coletor_ativo, collector_payouts, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction, com_inativos (+34 more)

### Community 33 - "tuning/__init__.py"
Cohesion: 0.05
Nodes (34): `average_precision` (função), `choose` (função), `chosen_params` (função), Classes e funções, `model_scores` (função), `pixfraud.tuning.search`, Quem usa este módulo, `score_candidates` (função) (+26 more)

### Community 34 - "patterns.py"
Cohesion: 0.09
Nodes (25): `load_amlworld_patterns` (função), `pattern_positions` (função), `chain` (função), Classes e funções, `cycle` (função), `cycles_through` (função), `fan_in` (função), `fan_out` (função) (+17 more)

### Community 35 - "Plano de testes estatísticos"
Cohesion: 0.22
Nodes (9): Como os testes aparecem nas figuras, Documentação, Funções em [`stats.py`](../src/pixfraud/stats.py), Implementação, Kruskal-Wallis ou Friedman?, Plano de testes estatísticos, Referências, Regras gerais (+1 more)

### Community 36 - "label_spreading"
Cohesion: 0.11
Nodes (9): Classes e funções, `label_spreading` (função), `pixfraud.models.semi_supervised.label_spreading`, Quem usa este módulo, `pixfraud.models.semi_supervised`, Quem usa este módulo, [`avaliar_propagacao.py`](../../scripts/04_avaliacao/avaliar_propagacao.py), label_spreading() (+1 more)

### Community 37 - "build_features"
Cohesion: 0.07
Nodes (28): `build_features` (função), Classes e funções, `graph_features` (função), `pixfraud.features`, Quem usa este módulo, `tabular_features` (função), Coeficiente de agrupamento (clustering), Grau (in_degree, out_degree) (+20 more)

### Community 38 - "build_graph"
Cohesion: 0.16
Nodes (11): `build_graph` (função), Classes e funções, `graph_from_csv` (função), `graph_from_edges` (função), `money_trail` (função), `pixfraud.graph`, Quem usa este módulo, Grafo direcionado ponderado (+3 more)

### Community 39 - "test_experiment.py"
Cohesion: 0.18
Nodes (16): [`test_experiment.py`](../../tests/test_experiment.py), _planted(), _square(), test_comparisons_use_known_feature_sets(), test_feature_ablation_finds_the_informative_feature(), test_known_fraud_scores_learn_from_a_few_known(), test_load_scenarios_rejects_unknown_parameter(), test_repository_scenarios_are_valid() (+8 more)

### Community 40 - "_over_time"
Cohesion: 0.05
Nodes (32): `burst_features` (função), `burst_table` (função), Classes e funções, `group_features` (função), `pixfraud.bursts`, Quem usa este módulo, `checkpoint_flags` (função), Classes e funções (+24 more)

### Community 41 - "ecod.py"
Cohesion: 0.33
Nodes (5): Classes e funções, `ecod` (função), `pixfraud.models.unsupervised.statistical.ecod`, Quem usa este módulo, ecod()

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
Cohesion: 0.11
Nodes (13): Classes e funções, `fetch` (função), `pixfraud.bcb`, Quem usa este módulo, [`test_bcb.py`](../../tests/test_bcb.py), fetch(), _http(), _Resposta (+5 more)

### Community 47 - "resultados.md"
Cohesion: 0.12
Nodes (12): Conta laranja (conta de passagem), DBSCAN e k-distance, Detecção conformal (p-valor por conta), Isolation Forest, K-Means, KNN (k vizinhos mais próximos), Local Outlier Factor (LOF), MED (Mecanismo Especial de Devolução) (+4 more)

### Community 48 - "Modelos usados na pesquisa (e outros que caberiam)"
Cohesion: 0.18
Nodes (11): 1. Preparação dos atributos, 2. [Isolation Forest](glossario/isolation-forest.md) (não supervisionado), 3. [DBSCAN](glossario/dbscan-e-k-distance.md) (não supervisionado), 4. [Local Outlier Factor — LOF](glossario/lof.md) (não supervisionado), 5. Louvain e OddBall (dentro dos atributos), 6. [PageRank](glossario/pagerank.md) personalizado, para "[culpa por associação](glossario/propagacao-de-risco.md)" (semi-supervisionado), 7. [Random Forest](glossario/random-forest.md), como teto (supervisionado), 9. [Redes neurais para grafos](glossario/redes-neurais-para-grafos.md) (GNN) (+3 more)

### Community 49 - "_stage_evaluation"
Cohesion: 0.16
Nodes (8): `plot_test_statistic` (função), _grid(), main(), _stage_data(), _stage_evaluation(), _stage_exploration(), _stage_models(), plot_test_statistic()

### Community 50 - "Detection"
Cohesion: 0.16
Nodes (3): `detection` (função), Detection, detection()

### Community 51 - "documentar_codigo.py"
Cohesion: 0.06
Nodes (41): `app/explorador.py`, `pixfraud.anomaly`, Quem usa este módulo, `pixfraud.models`, Quem usa este módulo, `pixfraud.models.supervised.neural`, Quem usa este módulo, `pixfraud.models.supervised.trees` (+33 more)

### Community 52 - "graph_from_csv"
Cohesion: 0.22
Nodes (7): [`test_graph_tools.py`](../../tests/test_graph_tools.py), graph_from_csv(), A(), test_adjacency_matrix_sums_are_degrees(), test_graph_from_csv_example(), test_graph_from_edges_aggregates_or_keeps_parallel_edges(), test_money_trail_directions()

### Community 53 - "graphsage_scores"
Cohesion: 0.15
Nodes (6): Classes e funções, `directed_sage` (função), `graphsage_scores` (função), directed_sage(), __init__(), graphsage_scores()

### Community 54 - "_evaluate"
Cohesion: 0.29
Nodes (4): `effect_size_label` (função), _evaluate(), _summarize(), effect_size_label()

### Community 55 - "account_type.py"
Cohesion: 0.08
Nodes (24): Classes e funções, `is_company` (função), `pixfraud.account_type`, Quem usa este módulo, `rank_within_type` (função), `standardize_within_type` (função), `without_company_payments` (função), [`avaliar_fraude_pj.py`](../../scripts/05_interpretacao/avaliar_fraude_pj.py) (+16 more)

### Community 56 - "ast"
Cohesion: 0.11
Nodes (15): app_note(), build_notes(), _cli_options(), _definition_block(), _definitions(), _first_line(), _front(), map_note() (+7 more)

### Community 57 - "fraudar_scores"
Cohesion: 0.25
Nodes (9): Funções internas, `pixfraud.communities`, Quem usa este módulo, [`avaliar_fraudar.py`](../../scripts/04_avaliacao/avaliar_fraudar.py), FRAUDAR, 10. Modelos integrados em 29/09 (implementados, ainda sem resultados), 8. [FRAUDAR](glossario/fraudar.md) (não supervisionado, só estrutura), fraudar_blocks() (+1 more)

### Community 58 - "subprocess"
Cohesion: 0.22
Nodes (6): [`test_historico.py`](../../tests/test_historico.py), _commit(), repo(), test_history_lists_each_day_with_what_was_created_and_changed(), test_kind_of_file(), test_saved_history_matches_the_commits()

### Community 59 - "communities.py"
Cohesion: 0.14
Nodes (11): `densest_subgraph` (função), `participation_coefficient` (função), `peeling_scores` (função), `undirected_simple` (função), Coeficiente de participação, _densest(), densest_subgraph(), _fraudar_weighted() (+3 more)

### Community 60 - "dbscan"
Cohesion: 0.20
Nodes (9): App e testes, Mapa do código, Pacote `pixfraud`, Scripts, Classes e funções, `dbscan` (função), `pixfraud.models.unsupervised.proximity.dbscan`, Quem usa este módulo (+1 more)

### Community 62 - "Módulos"
Cohesion: 0.08
Nodes (26): `bipartite_projection` (função), Classes e funções, `cosine_similarity` (função), `find_pattern` (função), Funções internas, `hubs_authorities` (função), `laundering_depth` (função), `longest_chain` (função) (+18 more)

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

### Community 69 - "compare_runs"
Cohesion: 0.06
Nodes (45): `bootstrap_metric` (função), Classes e funções, `compare_groups` (função), `compare_runs` (função), `contingency_test` (função), `dunn_posthoc` (função), `epsilon_squared_label` (função), `friedman_models` (função) (+37 more)

### Community 70 - "reproduzir_tudo.py"
Cohesion: 0.12
Nodes (9): abrir(), anotar(), formatar(), gnn_disponivel(), graphify(), main(), para_abrir(), plano() (+1 more)

### Community 71 - "_fraud_ring"
Cohesion: 0.16
Nodes (7): _collector_payouts(), _fraud_ring(), _hops(), _later(), _launder(), _pick_person(), _recruit()

### Community 72 - "modelos"
Cohesion: 0.12
Nodes (16): contamination, contamination, method, n_neighbors, n_neighbors, modelos, ecod, knn (+8 more)

### Community 73 - "evaluate"
Cohesion: 0.18
Nodes (10): Classes e funções, `evaluate` (função), `pixfraud.evaluation`, Quem usa este módulo, `ranking_metrics` (função), `recall_by_group` (função), Average precision (AP), Precision@k (+2 more)

### Community 74 - "graph.py"
Cohesion: 0.06
Nodes (8): br(), brl(), roll_dice(), use_shortcut(), Diretórios, 2. Exploração, Ferramentas, test_pipeline_end_to_end()

### Community 75 - "fit_sage"
Cohesion: 0.15
Nodes (7): Classes e funções, `fit_sage` (função), `GraphSAGE` (classe), `sage_known_fraud_scores` (função), `sage_supervised_scores` (função), fit_sage(), GraphSAGE

### Community 76 - "gerar_ilustracoes.py"
Cohesion: 0.21
Nodes (6): _animacao(), _dataset_pequeno(), _legenda(), main(), _padroes(), _rede_exemplo()

### Community 77 - "test_temporal.py"
Cohesion: 0.07
Nodes (27): Classes e funções, `dwell_time` (função), Funções internas, `pixfraud.temporal`, Quem usa este módulo, `temporal_features` (função), `temporal_reachability` (função), `temporal_trail` (função) (+19 more)

### Community 78 - "Instruções para agentes"
Cohesion: 0.25
Nodes (8): Ao editar notas, Autoria, Como se orientar, Código, Git, Instruções para agentes, Norma de escrita: explícito sem ser cansativo, Regra principal: LGPD no contexto do Pix

### Community 81 - "Glossário"
Cohesion: 0.40
Nodes (5): Avaliação e estatística, Detecção, Glossário, Pix e dados, Teoria dos grafos

### Community 82 - "pytest"
Cohesion: 0.23
Nodes (17): [`test_stats.py`](../../tests/test_stats.py), _roles_sample(), test_bootstrap_metric_perfect_ranking(), test_cliffs_delta_and_labels(), test_compare_groups_finds_the_separating_feature(), test_compare_runs_and_summary_by_scenario(), test_compare_runs_between_models(), test_contingency_test() (+9 more)

### Community 83 - "DataFrame"
Cohesion: 0.11
Nodes (11): _after_activity(), _amounts(), _camouflage_transactions(), _day_weights(), _front_companies(), _look_alike_transactions(), _merchant_popularity(), _normal_transactions() (+3 more)

### Community 84 - "exportar_grafo_de_notas.py"
Cohesion: 0.32
Nodes (3): _filtros_do_cofre(), grafo_de_notas(), notas_do_cofre()

### Community 85 - "detect_communities"
Cohesion: 0.29
Nodes (8): [`test_communities.py`](../../tests/test_communities.py), test_communities_split_the_cliques(), test_densest_subgraph_finds_planted_clique(), test_fraudar_finds_rings_one_after_another(), test_fraudar_scores_ignore_a_block_that_is_most_of_the_network(), test_oddball_flags_star(), test_participation_and_cores(), test_structural_features_columns()

### Community 86 - "A rede Pix dentro do cofre"
Cohesion: 0.50
Nodes (4): A rede Pix dentro do cofre, Como gerar outros recortes, Figuras estáticas, Rede inteira, interativa

### Community 87 - "test_algorithms.py"
Cohesion: 0.33
Nodes (8): [`test_algorithms.py`](../../tests/test_algorithms.py), graph_from_edges(), test_find_pattern_locates_injected_scatter_gather(), test_hits_similarity_and_projection(), test_laundering_depth_and_longest_chain(), test_money_backbone_keeps_main_source(), test_similar_accounts_cosine_uses_amounts(), test_widest_path()

### Community 88 - "test_graph_models.py"
Cohesion: 0.24
Nodes (10): [`test_graph_models.py`](../../tests/test_graph_models.py), peeling_scores(), test_densest_subgraph_still_finds_the_block(), test_fraudar_detector_marks_the_block(), test_graph_detectors_run_on_a_generated_dataset(), test_node2vec_embedding_handles_isolated_accounts(), test_node2vec_embedding_is_reproducible(), test_node2vec_isolation_forest_returns_one_score_per_account() (+2 more)

### Community 89 - "mapa-da-pesquisa.md"
Cohesion: 0.11
Nodes (14): As abas, Escolher a rede, Explorador interativo, Guia do explorador, Cronograma, A pesquisa, Anotações, Documentação da pesquisa (+6 more)

### Community 90 - "Documentar"
Cohesion: 0.29
Nodes (7): 1. Veja o que mudou, 2. Escreva só onde a mudança chega, 3. Confira cada número, 4. Regenere o que é gerado, 5. Teste e só então faça o commit, 6. Conte o que fez, Documentar

### Community 91 - "mapa-dos-testes.md"
Cohesion: 0.33
Nodes (4): Escrevendo um teste novo, O que cada arquivo testa, Testes, Mapa dos testes

### Community 92 - "`scripts/04_avaliacao/`"
Cohesion: 0.20
Nodes (10): [`avaliar_atributos.py`](../../scripts/04_avaliacao/avaliar_atributos.py), [`avaliar_cenarios.py`](../../scripts/04_avaliacao/avaliar_cenarios.py), [`avaliar_conformal.py`](../../scripts/04_avaliacao/avaliar_conformal.py), [`avaliar_deteccao_online.py`](../../scripts/04_avaliacao/avaliar_deteccao_online.py), [`avaliar_externo.py`](../../scripts/04_avaliacao/avaliar_externo.py), [`avaliar_gnn.py`](../../scripts/04_avaliacao/avaliar_gnn.py), [`avaliar_janelas_de_1h.py`](../../scripts/04_avaliacao/avaliar_janelas_de_1h.py), [`avaliar_robustez.py`](../../scripts/04_avaliacao/avaliar_robustez.py) (+2 more)

### Community 93 - "blocking_accounts"
Cohesion: 0.20
Nodes (8): `blocking_accounts` (função), `blocking_cut` (função), Classes e funções, Funções internas, `max_money_flow` (função), `pixfraud.flow`, Quem usa este módulo, blocking_accounts()

### Community 94 - "run_resumable"
Cohesion: 0.22
Nodes (4): `process_pool` (função), process_pool(), _run_and_save(), run_resumable()

### Community 95 - "dominant_scores"
Cohesion: 0.18
Nodes (6): Classes e funções, `dominant_scores` (função), `pixfraud.models.unsupervised.neural.dominant`, Quem usa este módulo, Redes neurais para grafos (GNN), dominant_scores()

### Community 96 - "seeded_models"
Cohesion: 0.05
Nodes (33): `all_model_scores` (função), Classes e funções, `feature_ablation` (função), Funções internas, `known_fraud_scores` (função), `load_experiment_config` (função), `load_scenarios` (função), `pixfraud.experiment` (+25 more)

### Community 98 - "dimensions"
Cohesion: 0.18
Nodes (11): inteiro, max, min, valores, node2vec_if, dimensions, window, inteiro (+3 more)

### Community 99 - "isolation_forest"
Cohesion: 0.20
Nodes (10): isolation_forest, max_features, max_samples, n_estimators, max, min, valores, max (+2 more)

### Community 100 - "As hipóteses se confirmam?"
Cohesion: 0.50
Nodes (4): As hipóteses se confirmam?, O que cada veredito quer dizer, O que isso não prova, Quadro

### Community 101 - "Testes de hipótese por padrão de fraude (H8)"
Cohesion: 0.50
Nodes (4): H8 fora do gerador: o AMLworld, Próximos passos, Resultados, Testes de hipótese por padrão de fraude (H8)

### Community 102 - "n_clusters"
Cohesion: 0.20
Nodes (10): kmeans, large_fraction, n_clusters, max, min, valores, inteiro, max (+2 more)

### Community 103 - "pandas"
Cohesion: 0.13
Nodes (23): [`test_anomaly.py`](../../tests/test_anomaly.py), [`test_online.py`](../../tests/test_online.py), bcb_reference(), blob_with_outlier(), test_autoencoder_is_reproducible_with_the_seed(), test_dbscan_falls_back_to_core_points_on_big_datasets(), test_dbscan_handles_mostly_identical_accounts(), test_detector_flags_outlier() (+15 more)

### Community 104 - "json"
Cohesion: 0.31
Nodes (7): [`test_buscar.py`](../../tests/test_buscar.py), _cofre(), test_codigo_acha_pelo_nome_e_mostra_so_vizinhos_do_repositorio(), test_codigo_citado_conta_as_notas_que_apontam_para_cada_py(), test_normalizar_ignora_acentos_maiusculas_e_separadores(), test_notas_exigem_todos_os_termos_e_poem_o_titulo_na_frente(), test_termos_tiram_palavras_de_parada_mas_guardam_a_expressao()

### Community 105 - "test_gnn.py"
Cohesion: 0.24
Nodes (6): [`test_gnn.py`](../../tests/test_gnn.py), ring_in_sparse_network(), test_dominant_refuses_graphs_that_would_not_fit(), test_dominant_scores_are_aligned_and_flag_the_ring(), test_sage_finds_the_rest_of_the_ring_from_a_few_known(), test_sage_learns_the_ring_from_structure_alone()

### Community 106 - "negativos_dificeis"
Cohesion: 0.20
Nodes (10): negativos_dificeis, calendar, employees_per_merchant, fraud_hours, n_rings, p_fast_forwarder, p_new_fraud_account, p_organizer (+2 more)

### Community 108 - "Onde mexer para..."
Cohesion: 0.50
Nodes (4): Como as peças se encaixam, Onde mexer para..., `pixfraud`: o código da pesquisa, Referência completa da API

### Community 109 - "Mapa"
Cohesion: 0.20
Nodes (10): 1. Dados, 2. Exploração, 3. Modelos, 4. Avaliação, 5. Interpretação, Ferramentas, Mapa, Pipeline (+2 more)

### Community 110 - "test_gnn_direcionada.py"
Cohesion: 0.47
Nodes (4): [`test_gnn_direcionada.py`](../../tests/test_gnn_direcionada.py), test_graphsage_beats_chance_and_covers_every_account(), test_graphsage_is_available(), test_graphsage_is_reproducible_with_the_seed()

### Community 111 - "Configurações"
Cohesion: 0.67
Nodes (3): Configurações, Criar um cenário, Mudar um parâmetro

### Community 113 - "alpha"
Cohesion: 0.22
Nodes (9): max, min, valores, autoencoder, alpha, bottleneck, max, min (+1 more)

### Community 115 - "Cola: teoria dos grafos × NetworkX"
Cohesion: 0.40
Nodes (4): Armadilhas comuns, Cola: teoria dos grafos × NetworkX, Comandos, Glossário

### Community 116 - "isolation_forest"
Cohesion: 0.17
Nodes (9): Classes e funções, `isolation_forest` (função), `pixfraud.models.unsupervised.isolation.isolation_forest`, Quem usa este módulo, `pixfraud.models.unsupervised.isolation`, Quem usa este módulo, `pixfraud.models.unsupervised`, Quem usa este módulo (+1 more)

### Community 117 - "_one_network"
Cohesion: 0.40
Nodes (3): `cliffs_delta` (função), _one_network(), cliffs_delta()

### Community 118 - "matplotlib_pyplot"
Cohesion: 0.04
Nodes (25): [`test_evaluation.py`](../../tests/test_evaluation.py), _plot_roles(), _plot(), _plot_ablation(), _plot_ceiling(), _append_to_saved(), _plot_effects(), _plot_metric() (+17 more)

### Community 119 - "`pixfraud.models.semi_supervised.personalized_pagerank`"
Cohesion: 0.50
Nodes (4): Classes e funções, `pixfraud.models.semi_supervised.personalized_pagerank`, `propagate_risk` (função), Quem usa este módulo

### Community 124 - "`scripts/ferramentas/`"
Cohesion: 0.22
Nodes (9): [`buscar.py`](../../scripts/ferramentas/buscar.py), [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py), [`exportar_grafo_de_notas.py`](../../scripts/ferramentas/exportar_grafo_de_notas.py), [`gerar_historico.py`](../../scripts/ferramentas/gerar_historico.py), [`gerar_ilustracoes.py`](../../scripts/ferramentas/gerar_ilustracoes.py), [`gerar_relatorio.py`](../../scripts/ferramentas/gerar_relatorio.py), [`ilustrar_grafos_de_conhecimento.py`](../../scripts/ferramentas/ilustrar_grafos_de_conhecimento.py), [`ilustrar_testes.py`](../../scripts/ferramentas/ilustrar_testes.py) (+1 more)

### Community 125 - "describe"
Cohesion: 0.20
Nodes (5): `adjacency_matrix` (função), `describe` (função), adjacency_matrix(), describe(), test_describe()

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
Cohesion: 0.08
Nodes (19): Funções internas, `parallel_paths` (função), `pattern_members` (função), `pixfraud.patterns`, Quem usa este módulo, `pattern_tests` (função), Como foi testado, _kept() (+11 more)

### Community 132 - "one_class_svm"
Cohesion: 0.33
Nodes (6): one_class_svm, gamma, max_exact, n_components, nu, seed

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

### Community 142 - "test_flow.py"
Cohesion: 0.31
Nodes (8): [`test_flow.py`](../../tests/test_flow.py), max_money_flow(), test_blocking_accounts(), test_label_spreading_pulls_toward_known_sides(), test_label_spreading_reaches_ring_members(), test_max_flow_equals_min_cut(), test_propagate_risk_reaches_ring_members(), test_single_source_is_limited_by_its_route()

### Community 146 - "pca"
Cohesion: 0.20
Nodes (5): Classes e funções, `pca` (função), `pixfraud.models.unsupervised.statistical.pca`, Quem usa este módulo, pca()

### Community 147 - "Testes"
Cohesion: 0.18
Nodes (11): `fraud_nodes` (função), [`test_patterns.py`](../../tests/test_patterns.py), fraud_nodes(), test_chain_loses_fee_at_each_hop(), test_cycle_is_strongly_connected(), test_cycles_through_skips_reciprocal_pairs(), test_inject_maps_victims_to_existing_accounts(), test_mule_ring_money_reaches_collector() (+3 more)

### Community 151 - "busca_hiperparametros.yaml"
Cohesion: 0.10
Nodes (23): dbscan, min_samples, max, min, valores, knn, method, n_neighbors (+15 more)

### Community 152 - "Testes"
Cohesion: 0.29
Nodes (5): [`test_app.py`](../../tests/test_app.py), [`test_pipeline.py`](../../tests/test_pipeline.py), Testes, test_app_runs_all_tabs_with_the_saved_dataset(), test_typed_seed_generates_a_new_network()

### Community 154 - "Próximos passos"
Cohesion: 0.29
Nodes (7): As 10 próximas atividades, em ordem, Dados, Feito desde a última atualização, Para a próxima reunião, Pesquisa, Próximos passos, Repositório

### Community 155 - "Fluxo da pesquisa"
Cohesion: 0.33
Nodes (6): A ordem das etapas, As pastas seguem as etapas, Como está hoje × o ideal, Fluxo da pesquisa, Mapa mental, Por que esta ordem

### Community 161 - "one_class_svm.py"
Cohesion: 0.14
Nodes (7): Classes e funções, `one_class_svm` (função), `pixfraud.models.unsupervised.boundary.one_class_svm`, Quem usa este módulo, `pixfraud.models.unsupervised.boundary`, Quem usa este módulo, one_class_svm()

### Community 174 - "Revisão bibliográfica"
Cohesion: 0.50
Nodes (4): Como fichar uma leitura, Fichamentos, Revisão bibliográfica, Sugestões de leitura

### Community 178 - "kmeans"
Cohesion: 0.18
Nodes (10): Classes e funções, `Detection` (classe), `pixfraud.models.base`, `prepare_matrix` (função), Quem usa este módulo, Classes e funções, `kmeans` (função), `pixfraud.models.unsupervised.proximity.kmeans` (+2 more)

### Community 179 - "`pixfraud.models.unsupervised.proximity.knn`"
Cohesion: 0.33
Nodes (5): Classes e funções, `knn` (função), `pixfraud.models.unsupervised.proximity.knn`, Quem usa este módulo, knn()

## Knowledge Gaps
- **1 isolated node(s):** `pixfraud`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1339 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Módulos` connect `compare_runs` to `explorer.py`, `external.py`, `conformal.py`, `test_simulation.py`, `rank_models`, `visualization.py`, `argparse`, `test_flow.py`, `network.py`, `structural_features`, `tuning/__init__.py`, `patterns.py`, `label_spreading`, `build_features`, `build_graph`, `_over_time`, `test_bcb.py`, `Detection`, `account_type.py`, `Módulos`, `evaluate`, `test_temporal.py`, `blocking_accounts`, `run_resumable`, `seeded_models`, `Onde mexer para...`, `matplotlib_pyplot`, `describe`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `generate_dataset()` (e.g. with ``draw_structure` (função)` and ``generate_dataset` (função)`) actually correct?**
  _`generate_dataset()` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pixfraud` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `audit_roles` be split into smaller, more focused modules?**
  _Cohesion score 0.06153846153846154 - nodes in this community are weakly interconnected._
- **Why does `modelos` connect `modelos` to `resultados.md`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Should `modelos` be split into smaller, more focused modules?**
  _Cohesion score 0.043478260869565216 - nodes in this community are weakly interconnected._
- **Why does `Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning` connect `build_features` to `mapa-da-pesquisa.md`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._