# Graph Report - deteccao-fraudes-pix-grafos  (2026-12-16)

## Corpus Check
- 305 files · ~198,774 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 3, .bib 1)

## Summary
- 3296 nodes · 8216 edges · 184 communities (169 shown, 15 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 1013 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cb67e470`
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
- rank_models
- Classes e funções
- argparse
- _plot_queue
- network.py
- gradient_boosting_scores
- main
- simulacao
- buscar.py
- supervised/__init__.py
- testes.md
- atributos
- structural_features
- _plot_models
- stats.py
- simulacao
- unsupervised/__init__.py
- pixfraud
- one_network
- simulation.py
- cenarios.yaml
- search_space.py
- patterns.py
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
- Classes e funções
- account_type.py
- ast
- fraudar_scores
- subprocess
- numpy
- dbscan
- component_summary
- `pixfraud.algorithms`
- Modelos
- calibrado
- max_leaf_nodes
- _profile
- pix_real
- aleatorio
- `pixfraud.stats`
- reproduzir_tudo.py
- _fraud_ring
- modelos
- taxa_2x
- graph.py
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
- search.py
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
- Onde mexer para...
- Mapa
- test_gnn_direcionada.py
- Param
- _features
- alpha
- holm_correction
- Cola: teoria dos grafos × NetworkX
- isolation_forest
- Histórico de mudanças
- matplotlib_pyplot
- recovered_amount
- compare_with_reference
- _mean_percentile
- aleatorio
- compare_groups
- `scripts/ferramentas/`
- test_tuning.py
- fraudar
- Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning
- autoencoder
- isolation_forest
- local_outlier_factor
- pattern_tests
- one_class_svm
- _grafo_de_notas
- test_features.py
- dbscan
- gradient_boosting
- kmeans
- random_forest
- experimento_otimizado.yaml
- plot_heat_graph
- _over_time
- test_online.py
- quadrilhas_realistas
- pca
- test_patterns.py
- scripts/README.md
- structural_null
- null_model_tests
- n_neighbors
- Testes
- test_bursts.py
- Próximos passos
- Fluxo da pesquisa
- test_evaluation.py
- min_samples
- coletor_ativo
- repasse_lento
- _plot
- one_class_svm.py
- _plot_typologies
- _plot
- _plot
- model_label
- directories_note
- gamma
- realista
- `pixfraud.models.supervised.neural.graphsage_directed`
- _metrics
- com_inativos
- detect_communities
- participation_coefficient
- Revisão bibliográfica
- `pixfraud.models.supervised.neural`
- `scripts/03_modelos/`
- Documentação da pesquisa
- kmeans
- `pixfraud.models.unsupervised.proximity.knn`
- Explorador interativo
- pca
- `pixfraud.models.unsupervised.neural`
- codigo/README.md

## God Nodes (most connected - your core abstractions)
1. `generate_dataset()` - 86 edges
2. `Módulos` - 67 edges
3. `simulacao` - 42 edges
4. `simulacao` - 39 edges
5. `with_overrides()` - 37 edges
6. `build_graph()` - 37 edges
7. `save_metadata()` - 37 edges
8. `prepare()` - 37 edges
9. `load_scenarios()` - 37 edges
10. `SimulationConfig` - 36 edges

## Surprising Connections (you probably didn't know these)
- ``cycle` (função)` --references--> `cycle()`  [INFERRED]
  docs/codigo/pixfraud.patterns.md → src/pixfraud/patterns.py
- ``SimulationConfig` (classe)` --references--> `SimulationConfig`  [INFERRED]
  docs/codigo/pixfraud.simulation.md → src/pixfraud/simulation.py
- `Escrevendo um teste novo` --references--> `SimulationConfig`  [INFERRED]
  tests/mapa-dos-testes.md → src/pixfraud/simulation.py
- ``load_config` (função)` --references--> `load_config()`  [INFERRED]
  docs/codigo/pixfraud.simulation.md → src/pixfraud/simulation.py
- ``with_overrides` (função)` --references--> `with_overrides()`  [INFERRED]
  docs/codigo/pixfraud.simulation.md → src/pixfraud/simulation.py

## Import Cycles
- 4-file cycle: `src/pixfraud/models/__init__.py -> src/pixfraud/models/unsupervised/__init__.py -> src/pixfraud/models/unsupervised/neural/__init__.py -> src/pixfraud/models/unsupervised/neural/dominant.py -> src/pixfraud/models/__init__.py`

## Communities (184 total, 15 thin omitted)

### Community 0 - "audit_roles"
Cohesion: 0.11
Nodes (17): `audit_roles` (função), Classes e funções, `draw_structure` (função), Funções internas, `generate_dataset` (função), `load_config` (função), `pixfraud.simulation`, Quem usa este módulo (+9 more)

### Community 1 - "modelos"
Cohesion: 0.04
Nodes (46): contamination, max_iter, seed, eps, eps_quantile, max_exact, min_samples, contamination (+38 more)

### Community 2 - "test_scripts.py"
Cohesion: 0.16
Nodes (37): [`test_scripts.py`](../../tests/test_scripts.py), _check_metadata(), _require_torch(), _run(), test_auditar_papeis(), test_avaliar_atributos(), test_avaliar_cenarios(), test_avaliar_cenarios_acrescentar_junta_aos_salvos() (+29 more)

### Community 3 - "main"
Cohesion: 0.11
Nodes (21): `blocking_accounts` (função), `blocking_cut` (função), Classes e funções, Funções internas, `max_money_flow` (função), `pixfraud.flow`, Quem usa este módulo, `relevant_accounts` (função) (+13 more)

### Community 4 - "out_of_fold_scores"
Cohesion: 0.12
Nodes (9): Classes e funções, `known_fraud_out_of_fold` (função), `out_of_fold_scores` (função), `pixfraud.models.supervised.cross_validation`, Quem usa este módulo, `pixfraud.models.supervised`, Quem usa este módulo, known_fraud_out_of_fold() (+1 more)

### Community 5 - "explorer.py"
Cohesion: 0.10
Nodes (20): Classes e funções, `community_layout` (função), `explorer_payload` (função), Funções internas, `network_explorer_html` (função), `pixfraud.explorer`, Quem usa este módulo, `save_network_explorer` (função) (+12 more)

### Community 6 - "external.py"
Cohesion: 0.07
Nodes (35): `amlworld_rates` (função), Classes e funções, Funções internas, `laundering_keys` (função), `load_amlworld` (função), `load_paysim` (função), `pattern_accounts` (função), `pattern_positions` (função) (+27 more)

### Community 7 - "test_docs.py"
Cohesion: 0.08
Nodes (24): [`test_docs.py`](../../tests/test_docs.py), A skill `/documentar`, Abrir, Busca única nos dois grafos, Cores do grafo, por tipo de nota, Grafo de conhecimento do código (Graphify), Notas da pesquisa no Obsidian, Para agentes e ferramentas de IA (+16 more)

### Community 8 - "prepare_matrix"
Cohesion: 0.18
Nodes (5): `autoencoder` (função), Classes e funções, `pixfraud.models.unsupervised.neural.autoencoder`, Quem usa este módulo, autoencoder()

### Community 9 - "gerar_historico.py"
Cohesion: 0.15
Nodes (9): build_history(), days_of(), describe_files(), is_shallow(), kind_of(), main(), read_commits(), render_day() (+1 more)

### Community 10 - "conformal.py"
Cohesion: 0.11
Nodes (20): `benjamini_hochberg` (função), `calibration_needed` (função), Classes e funções, `conformal_pvalues` (função), `false_discovery` (função), Funções internas, `pixfraud.conformal`, Quem usa este módulo (+12 more)

### Community 11 - "test_simulation.py"
Cohesion: 0.06
Nodes (53): [`test_simulation.py`](../../tests/test_simulation.py), Grafo direcionado ponderado, _fingerprint(), _one_network(), build_graph(), _chain_slots(), generate_dataset(), _has_look_alikes() (+45 more)

### Community 12 - "rank_models"
Cohesion: 0.05
Nodes (28): explorer_page(), network_title(), roles_with_victims(), with_roles(), Classes e funções, `evaluate` (função), `pixfraud.evaluation`, Quem usa este módulo (+20 more)

### Community 13 - "Classes e funções"
Cohesion: 0.10
Nodes (20): Classes e funções, `draw_graph` (função), `format_ci` (função), `format_number` (função), `model_color` (função), `plot_critical_difference` (função), `plot_differences` (função), `plot_model_intervals` (função) (+12 more)

### Community 14 - "argparse"
Cohesion: 0.06
Nodes (40): model_scores(), network(), `epsilon_squared_label` (função), Intervalo de confiança (IC 95%), main(), main(), main(), main() (+32 more)

### Community 15 - "_plot_queue"
Cohesion: 0.25
Nodes (3): _legit_group(), _plot_queue(), _shares()

### Community 16 - "network.py"
Cohesion: 0.12
Nodes (19): Classes e funções, `compare_network_models` (função), `degree_sequence` (função), `fit_power_law` (função), Funções internas, `giant_component` (função), `pixfraud.network`, Quem usa este módulo (+11 more)

### Community 17 - "gradient_boosting_scores"
Cohesion: 0.20
Nodes (7): Classes e funções, `gradient_boosting_scores` (função), `make_gradient_boosting` (função), `pixfraud.models.supervised.trees.gradient_boosting`, Quem usa este módulo, gradient_boosting_scores(), make_gradient_boosting()

### Community 18 - "main"
Cohesion: 0.10
Nodes (10): `process_pool` (função), _convergence(), _draws(), main(), _one_seed(), _paired_needs(), _plot(), _run() (+2 more)

### Community 19 - "simulacao"
Cohesion: 0.05
Nodes (42): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+34 more)

### Community 20 - "buscar.py"
Cohesion: 0.13
Nodes (10): buscar_codigo(), buscar_notas(), _carregar_exportador(), _casa(), codigo_citado(), grafo_velho(), _lista(), main() (+2 more)

### Community 21 - "supervised/__init__.py"
Cohesion: 0.16
Nodes (9): Classes e funções, `make_random_forest` (função), `pixfraud.models.supervised.trees.random_forest`, Quem usa este módulo, `random_forest_known_fraud_scores` (função), `random_forest_scores` (função), make_random_forest(), random_forest_known_fraud_scores() (+1 more)

### Community 22 - "testes.md"
Cohesion: 0.16
Nodes (7): `app/explorador.py`, `pixfraud.anomaly`, Quem usa este módulo, `pixfraud.models`, Quem usa este módulo, `pixfraud`, Quem usa este módulo

### Community 23 - "atributos"
Cohesion: 0.67
Nodes (3): atributos, betweenness_k, seed

### Community 24 - "structural_features"
Cohesion: 0.13
Nodes (11): `community_summary` (função), `core_numbers` (função), `oddball_scores` (função), `structural_features` (função), Egonet e OddBall, K-núcleo (core number), community_summary(), core_numbers() (+3 more)

### Community 25 - "_plot_models"
Cohesion: 0.22
Nodes (4): _chance_table(), _plot_comparisons(), _plot_critical_difference(), _plot_models()

### Community 27 - "simulacao"
Cohesion: 0.05
Nodes (39): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+31 more)

### Community 28 - "unsupervised/__init__.py"
Cohesion: 0.15
Nodes (9): Classes e funções, `node2vec_embedding` (função), `node2vec_isolation_forest` (função), `pixfraud.models.unsupervised.graph.node2vec`, Quem usa este módulo, `pixfraud.models.unsupervised.graph`, Quem usa este módulo, node2vec_embedding() (+1 more)

### Community 30 - "one_network"
Cohesion: 0.09
Nodes (20): Classes e funções, `dwell_time` (função), Funções internas, `money_returns` (função), `pixfraud.temporal`, Quem usa este módulo, `strangers_then_out` (função), `temporal_features` (função) (+12 more)

### Community 32 - "cenarios.yaml"
Cohesion: 0.15
Nodes (12): base, sem_atalhos, fraud_hours, p_new_fraud_account, sem_horario, fraud_hours, sem_idade, p_new_fraud_account (+4 more)

### Community 33 - "search_space.py"
Cohesion: 0.14
Nodes (13): `candidates` (função), Classes e funções, `full_params` (função), `grid` (função), `load_search_spaces` (função), `model_function` (função), `params_key` (função), candidates() (+5 more)

### Community 34 - "patterns.py"
Cohesion: 0.08
Nodes (26): `load_amlworld_patterns` (função), `chain` (função), Classes e funções, `cycle` (função), `cycles_through` (função), `fan_in` (função), `fan_out` (função), Funções internas (+18 more)

### Community 35 - "Plano de testes estatísticos"
Cohesion: 0.17
Nodes (11): `contingency_test` (função), Como os testes aparecem nas figuras, Documentação, Funções em [`stats.py`](../src/pixfraud/stats.py), Implementação, Kruskal-Wallis ou Friedman?, Plano de testes estatísticos, Referências (+3 more)

### Community 36 - "label_spreading"
Cohesion: 0.06
Nodes (24): Classes e funções, `label_spreading` (função), `pixfraud.models.semi_supervised.label_spreading`, Quem usa este módulo, Classes e funções, `pixfraud.models.semi_supervised.personalized_pagerank`, `propagate_risk` (função), Quem usa este módulo (+16 more)

### Community 37 - "build_features"
Cohesion: 0.13
Nodes (14): `build_features` (função), Classes e funções, `graph_features` (função), `pixfraud.features`, Quem usa este módulo, `tabular_features` (função), Coeficiente de agrupamento (clustering), Grau (in_degree, out_degree) (+6 more)

### Community 38 - "draw_graph"
Cohesion: 0.13
Nodes (13): Funções internas, `graph_html` (função), `pixfraud.visualization`, Quem usa este módulo, `save_graph` (função), draw_graph(), _format_amount(), graph_html() (+5 more)

### Community 39 - "test_experiment.py"
Cohesion: 0.11
Nodes (22): [`test_experiment.py`](../../tests/test_experiment.py), _evaluate(), main(), _summarize(), load_scenarios(), run_seeds(), _planted(), _square() (+14 more)

### Community 40 - "burst_features"
Cohesion: 0.15
Nodes (9): `burst_features` (função), `burst_table` (função), Classes e funções, `group_features` (função), `pixfraud.bursts`, Quem usa este módulo, burst_features(), burst_table() (+1 more)

### Community 41 - "top_fraction"
Cohesion: 0.15
Nodes (7): `top_fraction` (função), Classes e funções, `ecod` (função), `pixfraud.models.unsupervised.statistical.ecod`, Quem usa este módulo, top_fraction(), ecod()

### Community 42 - "empresas_reais"
Cohesion: 0.09
Nodes (23): empresas_reais, amount_mu, calendar, collector_cashout, company_payout_mean, company_payouts_per_week, employees_per_merchant, fraud_amount_shift (+15 more)

### Community 43 - "sage_supervised_scores"
Cohesion: 0.16
Nodes (9): `pixfraud.gnn`, Quem usa este módulo, `pixfraud.models.supervised.neural.graphsage`, Quem usa este módulo, Redes neurais para grafos (GNN), 10. Modelos integrados em 29/09 (implementados, ainda sem resultados), sage_known_fraud_scores(), sage_supervised_scores() (+1 more)

### Community 44 - "Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning"
Cohesion: 0.20
Nodes (10): 1. Objetivos do Projeto, 2. Procedimentos Metodológicos, 3. Cronograma, 4. Referências Bibliográficas, Cursos e materiais complementares, Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning, Introdução, Objetivo Geral (+2 more)

### Community 45 - "adjacency"
Cohesion: 0.20
Nodes (6): `adjacency` (função), Classes e funções, `pixfraud.models.torch_utils`, Quem usa este módulo, `require_torch` (função), adjacency()

### Community 46 - "test_bcb.py"
Cohesion: 0.10
Nodes (14): Classes e funções, `fetch` (função), `pixfraud.bcb`, Quem usa este módulo, [`test_bcb.py`](../../tests/test_bcb.py), main(), fetch(), _http() (+6 more)

### Community 47 - "resultados.md"
Cohesion: 0.08
Nodes (21): Configurações, Criar um cenário, Mudar um parâmetro, Classes raras (desbalanceamento), Conta laranja (conta de passagem), DBSCAN e k-distance, Detecção conformal (p-valor por conta), Isolation Forest (+13 more)

### Community 48 - "Modelos usados na pesquisa (e outros que caberiam)"
Cohesion: 0.20
Nodes (10): 1. Preparação dos atributos, 2. [Isolation Forest](glossario/isolation-forest.md) (não supervisionado), 3. [DBSCAN](glossario/dbscan-e-k-distance.md) (não supervisionado), 4. [Local Outlier Factor — LOF](glossario/lof.md) (não supervisionado), 5. Louvain e OddBall (dentro dos atributos), 6. [PageRank](glossario/pagerank.md) personalizado, para "[culpa por associação](glossario/propagacao-de-risco.md)" (semi-supervisionado), 7. [Random Forest](glossario/random-forest.md), como teto (supervisionado), Como as peças se encaixam (+2 more)

### Community 49 - "_stage_evaluation"
Cohesion: 0.15
Nodes (9): `plot_normality` (função), `plot_test_statistic` (função), _grid(), _stage_data(), _stage_evaluation(), _stage_exploration(), _stage_models(), plot_normality() (+1 more)

### Community 50 - "Detection"
Cohesion: 0.14
Nodes (3): `detection` (função), Detection, detection()

### Community 51 - "documentar_codigo.py"
Cohesion: 0.15
Nodes (4): `pixfraud.models.supervised.trees`, Quem usa este módulo, [`reproduzir_tudo.py`](../../scripts/reproduzir_tudo.py), `scripts/ (raiz)`

### Community 52 - "graph_from_csv"
Cohesion: 0.08
Nodes (20): `adjacency_matrix` (função), `build_graph` (função), Classes e funções, `describe` (função), `graph_from_csv` (função), `graph_from_edges` (função), `money_trail` (função), `pixfraud.graph` (+12 more)

### Community 53 - "graphsage_scores"
Cohesion: 0.18
Nodes (6): Classes e funções, `directed_sage` (função), `graphsage_scores` (função), directed_sage(), __init__(), graphsage_scores()

### Community 54 - "Classes e funções"
Cohesion: 0.15
Nodes (11): Classes e funções, `cliffs_delta` (função), `compare_runs` (função), `effect_size_label` (função), `null_model_test` (função), `paired_comparison` (função), `summarize_runs` (função), Teste de Wilcoxon pareado (+3 more)

### Community 55 - "account_type.py"
Cohesion: 0.10
Nodes (21): Classes e funções, `is_company` (função), `pixfraud.account_type`, Quem usa este módulo, `rank_within_type` (função), `standardize_within_type` (função), `without_company_payments` (função), [`avaliar_fraude_pj.py`](../../scripts/05_interpretacao/avaliar_fraude_pj.py) (+13 more)

### Community 56 - "ast"
Cohesion: 0.07
Nodes (21): app_note(), build_notes(), _cli_options(), _definition_block(), _definitions(), _first_line(), _front(), _imports() (+13 more)

### Community 57 - "fraudar_scores"
Cohesion: 0.17
Nodes (14): Classes e funções, `densest_subgraph` (função), `egonet_features` (função), `fraudar_blocks` (função), `fraudar_scores` (função), Funções internas, `pixfraud.communities`, Quem usa este módulo (+6 more)

### Community 58 - "subprocess"
Cohesion: 0.20
Nodes (6): [`test_historico.py`](../../tests/test_historico.py), _commit(), repo(), test_history_lists_each_day_with_what_was_created_and_changed(), test_kind_of_file(), test_saved_history_matches_the_commits()

### Community 59 - "numpy"
Cohesion: 0.06
Nodes (16): `peeling_scores` (função), categorical_variables(), _plot_roles(), summarize(), _plot(), _plot(), _seeds_for_power(), _plot_changes() (+8 more)

### Community 60 - "dbscan"
Cohesion: 0.18
Nodes (10): Classes e funções, `Detection` (classe), `pixfraud.models.base`, `prepare_matrix` (função), Quem usa este módulo, Classes e funções, `dbscan` (função), `pixfraud.models.unsupervised.proximity.dbscan` (+2 more)

### Community 61 - "component_summary"
Cohesion: 0.13
Nodes (9): `component_summary` (função), `random_walk` (função), `random_walk_visits` (função), Componente gigante, _measure(), component_summary(), random_walk(), random_walk_visits() (+1 more)

### Community 62 - "`pixfraud.algorithms`"
Cohesion: 0.12
Nodes (17): `bipartite_projection` (função), Classes e funções, `cosine_similarity` (função), `find_pattern` (função), Funções internas, `hubs_authorities` (função), `pixfraud.algorithms`, Quem usa este módulo (+9 more)

### Community 63 - "Modelos"
Cohesion: 0.17
Nodes (12): As pastas, Cada modelo, Como cada modelo se saiu, Como reproduzir, Modelos, Não supervisionados, O ganho de verdade: nas redes de teste, O que a tabela diz (+4 more)

### Community 64 - "calibrado"
Cohesion: 0.10
Nodes (20): calibrado, amount_mu, calendar, collector_cashout, employees_per_merchant, fraud_amount_shift, fraud_hours, laundering_typologies (+12 more)

### Community 65 - "max_leaf_nodes"
Cohesion: 0.12
Nodes (19): gradient_boosting, learning_rate, max_leaf_nodes, min_samples_leaf, max, min, valores, inteiro (+11 more)

### Community 67 - "pix_real"
Cohesion: 0.09
Nodes (23): pix_real, amount_mu, calendar, collector_cashout, company_payout_mean, company_payouts_per_week, employees_per_merchant, fraud_amount_shift (+15 more)

### Community 68 - "aleatorio"
Cohesion: 0.12
Nodes (16): aleatorio, amount_mu, calendar, estrutura_aleatoria, fraud_amount_shift, fraud_hours, laundering_typologies, merchant_amount_mu (+8 more)

### Community 69 - "`pixfraud.stats`"
Cohesion: 0.11
Nodes (17): `bootstrap_metric` (função), `friedman_models` (função), Funções internas, `permutation_test_metric` (função), `pixfraud.stats`, Quem usa este módulo, `topk_hypergeom` (função), Bootstrap (+9 more)

### Community 70 - "reproduzir_tudo.py"
Cohesion: 0.11
Nodes (10): abrir(), anotar(), formatar(), gnn_disponivel(), graphify(), main(), para_abrir(), plano() (+2 more)

### Community 71 - "_fraud_ring"
Cohesion: 0.22
Nodes (5): _fraud_ring(), _hops(), _launder(), _pick_person(), _recruit()

### Community 72 - "modelos"
Cohesion: 0.12
Nodes (16): contamination, contamination, method, n_neighbors, n_neighbors, modelos, ecod, knn (+8 more)

### Community 73 - "taxa_2x"
Cohesion: 0.09
Nodes (23): taxa_2x, amount_mu, calendar, collector_cashout, company_payout_mean, company_payouts_per_week, employees_per_merchant, fraud_amount_shift (+15 more)

### Community 74 - "graph.py"
Cohesion: 0.06
Nodes (5): br(), brl(), roll_dice(), use_shortcut(), 2. Exploração

### Community 75 - "fit_sage"
Cohesion: 0.15
Nodes (7): Classes e funções, `fit_sage` (função), `GraphSAGE` (classe), `sage_known_fraud_scores` (função), `sage_supervised_scores` (função), fit_sage(), GraphSAGE

### Community 76 - "gerar_ilustracoes.py"
Cohesion: 0.20
Nodes (7): _animacao(), quadro(), _dataset_pequeno(), _legenda(), main(), _padroes(), _rede_exemplo()

### Community 77 - "test_temporal.py"
Cohesion: 0.10
Nodes (19): `temporal_reachability` (função), `temporal_trail` (função), [`test_temporal.py`](../../tests/test_temporal.py), Caminho temporal, _best_hops(), _check_direction(), temporal_reachability(), temporal_trail() (+11 more)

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
Cohesion: 0.06
Nodes (21): `load_dataset` (função), main(), main(), _check_saved_dataset(), _accounts_table(), _after_activity(), _amounts(), _camouflage_transactions() (+13 more)

### Community 84 - "exportar_grafo_de_notas.py"
Cohesion: 0.20
Nodes (5): como_json(), _filtros_do_cofre(), grafo_de_notas(), main(), notas_do_cofre()

### Community 85 - "detect_communities"
Cohesion: 0.21
Nodes (9): [`test_communities.py`](../../tests/test_communities.py), test_communities_split_the_cliques(), test_densest_subgraph_finds_planted_clique(), test_fraudar_finds_rings_one_after_another(), test_fraudar_scores_ignore_a_block_that_is_most_of_the_network(), test_oddball_flags_star(), test_participation_and_cores(), test_structural_features_columns() (+1 more)

### Community 86 - "A rede Pix dentro do cofre"
Cohesion: 0.50
Nodes (4): A rede Pix dentro do cofre, Como gerar outros recortes, Figuras estáticas, Rede inteira, interativa

### Community 87 - "test_algorithms.py"
Cohesion: 0.18
Nodes (11): `longest_chain` (função), `money_backbone` (função), [`test_algorithms.py`](../../tests/test_algorithms.py), longest_chain(), money_backbone(), graph_from_edges(), test_find_pattern_locates_injected_scatter_gather(), test_laundering_depth_and_longest_chain() (+3 more)

### Community 88 - "test_graph_models.py"
Cohesion: 0.15
Nodes (11): [`test_graph_models.py`](../../tests/test_graph_models.py), _attach_roles(), sparse_graph_with_block(), test_densest_subgraph_still_finds_the_block(), test_fraudar_detector_marks_the_block(), test_graph_detectors_run_on_a_generated_dataset(), test_node2vec_embedding_handles_isolated_accounts(), test_node2vec_embedding_is_reproducible() (+3 more)

### Community 89 - "mapa-da-pesquisa.md"
Cohesion: 0.10
Nodes (11): Guia do explorador, Parâmetros dos experimentos, Diretórios, Cronograma, Mapa da pesquisa, Trilha de estudos, Convenções, Notebooks da pesquisa (+3 more)

### Community 90 - "Documentar"
Cohesion: 0.29
Nodes (7): 1. Veja o que mudou, 2. Escreva só onde a mudança chega, 3. Confira cada número, 4. Regenere o que é gerado, 5. Teste e só então faça o commit, 6. Conte o que fez, Documentar

### Community 91 - "run_export.py"
Cohesion: 0.11
Nodes (8): Classes e funções, `environment` (função), `pixfraud.run_export`, Quem usa este módulo, `RunExport` (classe), _export(), environment(), RunExport

### Community 92 - "search.py"
Cohesion: 0.13
Nodes (13): `average_precision` (função), `choose` (função), `chosen_params` (função), Classes e funções, `model_scores` (função), `pixfraud.tuning.search`, Quem usa este módulo, `score_candidates` (função) (+5 more)

### Community 93 - "aleatorio_empresas"
Cohesion: 0.10
Nodes (21): aleatorio_empresas, amount_mu, calendar, company_payout_mean, company_payouts_per_week, employees_per_merchant, estrutura_aleatoria, fraud_amount_shift (+13 more)

### Community 94 - "run_resumable"
Cohesion: 0.28
Nodes (5): _run_and_save(), run_resumable(), Escrevendo um teste novo, O que cada arquivo testa, Testes

### Community 95 - "dominant_scores"
Cohesion: 0.18
Nodes (6): Classes e funções, `dominant_scores` (função), `pixfraud.models.unsupervised.neural.dominant`, Quem usa este módulo, 9. [Redes neurais para grafos](glossario/redes-neurais-para-grafos.md) (GNN), dominant_scores()

### Community 96 - "seeded_models"
Cohesion: 0.04
Nodes (42): `all_model_scores` (função), Classes e funções, `feature_ablation` (função), Funções internas, `known_fraud_scores` (função), `load_experiment_config` (função), `load_scenarios` (função), `pixfraud.experiment` (+34 more)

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
Cohesion: 0.16
Nodes (17): [`test_anomaly.py`](../../tests/test_anomaly.py), bcb_reference(), _salary_days(), blob_with_outlier(), test_autoencoder_is_reproducible_with_the_seed(), test_dbscan_falls_back_to_core_points_on_big_datasets(), test_dbscan_handles_mostly_identical_accounts(), test_detector_flags_outlier() (+9 more)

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
Cohesion: 0.18
Nodes (7): `laundering_depth` (função), _amounts(), find_pattern(), laundering_depth(), similar_accounts(), widest_path(), Módulos

### Community 108 - "Onde mexer para..."
Cohesion: 0.50
Nodes (4): Como as peças se encaixam, Onde mexer para..., `pixfraud`: o código da pesquisa, Referência completa da API

### Community 109 - "Mapa"
Cohesion: 0.20
Nodes (10): 1. Dados, 2. Exploração, 3. Modelos, 4. Avaliação, 5. Interpretação, Ferramentas, Mapa, Pipeline (+2 more)

### Community 110 - "test_gnn_direcionada.py"
Cohesion: 0.47
Nodes (4): [`test_gnn_direcionada.py`](../../tests/test_gnn_direcionada.py), test_graphsage_beats_chance_and_covers_every_account(), test_graphsage_is_available(), test_graphsage_is_reproducible_with_the_seed()

### Community 111 - "Param"
Cohesion: 0.13
Nodes (8): `expand` (função), Funções internas, `Param` (classe), `pixfraud.tuning.search_space`, Quem usa este módulo, expand(), Param, _tidy()

### Community 113 - "alpha"
Cohesion: 0.22
Nodes (9): max, min, valores, autoencoder, alpha, bottleneck, max, min (+1 more)

### Community 114 - "holm_correction"
Cohesion: 0.29
Nodes (4): `holm_correction` (função), Correção de Holm, holm_correction(), _precision_at_k()

### Community 115 - "Cola: teoria dos grafos × NetworkX"
Cohesion: 0.40
Nodes (4): Armadilhas comuns, Cola: teoria dos grafos × NetworkX, Comandos, Glossário

### Community 116 - "isolation_forest"
Cohesion: 0.20
Nodes (7): Classes e funções, `isolation_forest` (função), `pixfraud.models.unsupervised.isolation.isolation_forest`, Quem usa este módulo, `pixfraud.models.unsupervised.isolation`, Quem usa este módulo, isolation_forest()

### Community 117 - "Histórico de mudanças"
Cohesion: 0.11
Nodes (19): 01/10/2026, 02/10/2026, 06/10/2026, 08/10/2026, 12/10/2026, 12/12/2026, 13/10/2026, 13/12/2026 (+11 more)

### Community 118 - "matplotlib_pyplot"
Cohesion: 0.06
Nodes (12): _plot_ablation(), _plot_ceiling(), _append_to_saved(), _plot_effects(), _plot_metric(), _plot(), _plot(), _plot() (+4 more)

### Community 119 - "recovered_amount"
Cohesion: 0.18
Nodes (11): `checkpoint_flags` (função), Classes e funções, `exposure_times` (função), `first_flags` (função), `pixfraud.online`, Quem usa este módulo, `recovered_amount` (função), checkpoint_flags() (+3 more)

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
Cohesion: 0.13
Nodes (15): `compare_groups` (função), `dunn_posthoc` (função), `kruskal_groups` (função), [`analisar_tipo_de_rede.py`](../../scripts/02_exploracao/analisar_tipo_de_rede.py), [`criar_grafo.py`](../../scripts/02_exploracao/criar_grafo.py), [`inferencia_atributos.py`](../../scripts/02_exploracao/inferencia_atributos.py), [`padroes_no_tempo.py`](../../scripts/02_exploracao/padroes_no_tempo.py), `scripts/02_exploracao/` (+7 more)

### Community 124 - "`scripts/ferramentas/`"
Cohesion: 0.22
Nodes (9): [`buscar.py`](../../scripts/ferramentas/buscar.py), [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py), [`exportar_grafo_de_notas.py`](../../scripts/ferramentas/exportar_grafo_de_notas.py), [`gerar_historico.py`](../../scripts/ferramentas/gerar_historico.py), [`gerar_ilustracoes.py`](../../scripts/ferramentas/gerar_ilustracoes.py), [`gerar_relatorio.py`](../../scripts/ferramentas/gerar_relatorio.py), [`ilustrar_grafos_de_conhecimento.py`](../../scripts/ferramentas/ilustrar_grafos_de_conhecimento.py), [`ilustrar_testes.py`](../../scripts/ferramentas/ilustrar_testes.py) (+1 more)

### Community 125 - "test_tuning.py"
Cohesion: 0.18
Nodes (10): `pixfraud.tuning`, Quem usa este módulo, [`test_tuning.py`](../../tests/test_tuning.py), test_choose_keeps_the_current_config_on_a_tie(), test_every_grid_names_real_models_and_parameters(), test_expand_only_touches_parameters_whose_winner_is_at_an_edge(), test_grid_and_candidates_include_the_current_config_once(), test_old_modules_reexport_the_same_models() (+2 more)

### Community 126 - "fraudar"
Cohesion: 0.25
Nodes (7): `pixfraud.graph_models`, Quem usa este módulo, Classes e funções, `fraudar` (função), `pixfraud.models.unsupervised.graph.fraudar`, Quem usa este módulo, fraudar()

### Community 127 - "Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning"
Cohesion: 0.13
Nodes (15): Atributos, Como começar, Como o dinheiro se move, Dados, Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning, Estrutura, Grafos de conhecimento: Obsidian e Graphify, Graphify: o mapa do código (+7 more)

### Community 128 - "autoencoder"
Cohesion: 0.33
Nodes (6): alpha, bottleneck, contamination, max_iter, seed, autoencoder

### Community 129 - "isolation_forest"
Cohesion: 0.33
Nodes (6): contamination, max_features, max_samples, n_estimators, seed, isolation_forest

### Community 130 - "local_outlier_factor"
Cohesion: 0.16
Nodes (10): `pixfraud.models.unsupervised`, Classes e funções, `local_outlier_factor` (função), `pixfraud.models.unsupervised.proximity.local_outlier_factor`, Quem usa este módulo, `pixfraud.models.unsupervised.proximity`, Quem usa este módulo, Quem usa este módulo (+2 more)

### Community 131 - "pattern_tests"
Cohesion: 0.10
Nodes (14): `pattern_members` (função), `pattern_tests` (função), Como foi testado, H8 fora do gerador: o AMLworld, Próximos passos, Resultados, Testes de hipótese por padrão de fraude (H8), _marks() (+6 more)

### Community 132 - "one_class_svm"
Cohesion: 0.33
Nodes (6): one_class_svm, gamma, max_exact, n_components, nu, seed

### Community 133 - "_grafo_de_notas"
Cohesion: 0.14
Nodes (7): _cor_da_nota(), _grafo_de_notas(), _grafo_do_codigo(), _grupos_do_obsidian(), main(), _pasta(), _rotulo()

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

### Community 140 - "plot_heat_graph"
Cohesion: 0.15
Nodes (7): `explain_account` (função), `flow_layout` (função), `plot_heat_graph` (função), explain_account(), flow_layout(), reorder(), plot_heat_graph()

### Community 141 - "_over_time"
Cohesion: 0.18
Nodes (5): `relevant_checkpoints` (função), _over_time(), _scores(), detect(), relevant_checkpoints()

### Community 142 - "test_online.py"
Cohesion: 0.31
Nodes (7): [`test_online.py`](../../tests/test_online.py), _recovered(), test_blocked_mule_keeps_money_that_arrives_later(), test_exposure_and_first_flags(), test_recovered_amount(), test_relevant_checkpoints_skip_quiet_periods(), _tx()

### Community 145 - "quadrilhas_realistas"
Cohesion: 0.22
Nodes (9): quadrilhas_realistas, collector_cashout, fraud_hours, laundering_typologies, n_rings, p_contested, p_new_fraud_account, p_recruited_mule (+1 more)

### Community 146 - "pca"
Cohesion: 0.33
Nodes (5): Classes e funções, `pca` (função), `pixfraud.models.unsupervised.statistical.pca`, Quem usa este módulo, pca()

### Community 147 - "test_patterns.py"
Cohesion: 0.12
Nodes (19): `fraud_nodes` (função), `mule_ring` (função), [`test_patterns.py`](../../tests/test_patterns.py), Como usar, Dados de exemplo, Estudos: teoria dos grafos aplicada a fraudes no Pix, Ferramentas para criar grafos, Roteiro (+11 more)

### Community 149 - "structural_null"
Cohesion: 0.22
Nodes (3): found_by_models(), marks(), structural_null()

### Community 150 - "null_model_tests"
Cohesion: 0.43
Nodes (4): `null_model_tests` (função), Testes por etapa, null_model_test(), null_model_tests()

### Community 151 - "n_neighbors"
Cohesion: 0.31
Nodes (9): knn, method, n_neighbors, local_outlier_factor, n_neighbors, inteiro, max, min (+1 more)

### Community 152 - "Testes"
Cohesion: 0.16
Nodes (10): [`test_app.py`](../../tests/test_app.py), [`test_exploration.py`](../../tests/test_exploration.py), [`test_pipeline.py`](../../tests/test_pipeline.py), Testes, test_app_runs_all_tabs_with_the_saved_dataset(), test_typed_seed_generates_a_new_network(), test_generate_network_is_reproducible_and_follows_the_scenario(), test_network_summary_counts_by_hand() (+2 more)

### Community 153 - "test_bursts.py"
Cohesion: 0.52
Nodes (5): [`test_bursts.py`](../../tests/test_bursts.py), test_burst_counts_distinct_and_new_payers(), test_burst_features_do_not_see_the_future(), test_group_features_by_hand(), _tx()

### Community 154 - "Próximos passos"
Cohesion: 0.29
Nodes (7): As 10 próximas atividades, em ordem, Dados, Feito desde a última atualização, Para a próxima reunião, Pesquisa, Próximos passos, Repositório

### Community 155 - "Fluxo da pesquisa"
Cohesion: 0.29
Nodes (7): A ordem das etapas, As pastas seguem as etapas, Cada etapa no projeto, Como está hoje × o ideal, Fluxo da pesquisa, Mapa mental, Por que esta ordem

### Community 156 - "test_evaluation.py"
Cohesion: 0.43
Nodes (5): [`test_evaluation.py`](../../tests/test_evaluation.py), test_plot_value_matrix(), test_ranking_metrics(), test_recall_by_group(), test_standard_result_figures()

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

### Community 165 - "model_label"
Cohesion: 0.12
Nodes (6): `model_label` (função), _plot(), _plot_share(), _tests_table(), _plot(), model_label()

### Community 166 - "directories_note"
Cohesion: 0.33
Nodes (3): directories_note(), _guide(), tracked_directories()

### Community 167 - "gamma"
Cohesion: 0.40
Nodes (5): max, min, valores, one_class_svm, gamma

### Community 168 - "realista"
Cohesion: 0.40
Nodes (5): realista, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction

### Community 169 - "`pixfraud.models.supervised.neural.graphsage_directed`"
Cohesion: 0.40
Nodes (4): `pixfraud.models.supervised.neural.graphsage_directed`, Quem usa este módulo, `available` (função), available()

### Community 171 - "com_inativos"
Cohesion: 0.50
Nodes (4): com_inativos, fraud_hours, p_new_fraud_account, quiet_fraction

### Community 172 - "detect_communities"
Cohesion: 0.50
Nodes (3): `detect_communities` (função), Comunidades e modularidade (Louvain), detect_communities()

### Community 173 - "participation_coefficient"
Cohesion: 0.50
Nodes (3): `participation_coefficient` (função), Coeficiente de participação, participation_coefficient()

### Community 174 - "Revisão bibliográfica"
Cohesion: 0.50
Nodes (4): Como fichar uma leitura, Fichamentos, Revisão bibliográfica, Sugestões de leitura

### Community 175 - "`pixfraud.models.supervised.neural`"
Cohesion: 0.33
Nodes (4): `pixfraud.models.supervised.neural`, Quem usa este módulo, `pixfraud.models.unsupervised.statistical`, Quem usa este módulo

### Community 176 - "`scripts/03_modelos/`"
Cohesion: 0.50
Nodes (4): [`avaliar_modelos.py`](../../scripts/03_modelos/avaliar_modelos.py), [`otimizar_hiperparametros.py`](../../scripts/03_modelos/otimizar_hiperparametros.py), [`rodar_experimento.py`](../../scripts/03_modelos/rodar_experimento.py), `scripts/03_modelos/`

### Community 177 - "Documentação da pesquisa"
Cohesion: 0.50
Nodes (4): A pesquisa, Anotações, Documentação da pesquisa, Documentação do código e dos dados

### Community 178 - "kmeans"
Cohesion: 0.20
Nodes (9): App e testes, Mapa do código, Pacote `pixfraud`, Scripts, Classes e funções, `kmeans` (função), `pixfraud.models.unsupervised.proximity.kmeans`, Quem usa este módulo (+1 more)

### Community 179 - "`pixfraud.models.unsupervised.proximity.knn`"
Cohesion: 0.33
Nodes (5): Classes e funções, `knn` (função), `pixfraud.models.unsupervised.proximity.knn`, Quem usa este módulo, knn()

### Community 180 - "Explorador interativo"
Cohesion: 0.67
Nodes (3): As abas, Escolher a rede, Explorador interativo

### Community 181 - "pca"
Cohesion: 0.67
Nodes (3): pca, components, weighted

## Knowledge Gaps
- **1 isolated node(s):** `pixfraud`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1520 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `modelos` connect `modelos` to `resultados.md`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `generate_dataset()` (e.g. with ``draw_structure` (função)` and ``generate_dataset` (função)`) actually correct?**
  _`generate_dataset()` has 5 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pixfraud` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `audit_roles` be split into smaller, more focused modules?**
  _Cohesion score 0.10822510822510822 - nodes in this community are weakly interconnected._
- **Why does `Módulos` connect `Módulos` to `main`, `explorer.py`, `external.py`, `conformal.py`, `test_simulation.py`, `rank_models`, `plot_heat_graph`, `argparse`, `network.py`, `structural_features`, `one_network`, `search_space.py`, `patterns.py`, `label_spreading`, `build_features`, `draw_graph`, `test_experiment.py`, `burst_features`, `detect_communities`, `test_bcb.py`, `Detection`, `graph_from_csv`, `account_type.py`, `component_summary`, ``pixfraud.algorithms``, ``pixfraud.stats``, `test_temporal.py`, `search.py`, `run_resumable`, `seeded_models`, `Onde mexer para...`, `Param`, `matplotlib_pyplot`, `recovered_amount`, `compare_groups`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Should `modelos` be split into smaller, more focused modules?**
  _Cohesion score 0.043478260869565216 - nodes in this community are weakly interconnected._
- **Why does `pix_real` connect `pix_real` to `aleatorio`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._