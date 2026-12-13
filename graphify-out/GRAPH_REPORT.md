# Graph Report - deteccao-fraudes-pix-grafos  (2026-12-13)

## Corpus Check
- 299 files · ~188,049 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 3, .bib 1)

## Summary
- 3030 nodes · 7736 edges · 189 communities (158 shown, 31 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 925 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `59e67b1d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- audit_roles
- modelos
- test_scripts.py
- networkx
- bursts.py
- explorer.py
- external.py
- test_docs.py
- _plot_models
- gerar_historico.py
- conformal.py
- test_simulation.py
- generate_network
- draw_graph
- prepare
- _plot_changes
- network.py
- Histórico de mudanças
- main
- simulacao
- buscar.py
- out_of_fold_scores
- Classes e funções
- experimento.yaml
- communities.py
- test_temporal.py
- resultados.md
- simulacao
- supervised_scores
- pixfraud
- plot_heat_graph
- simulation.py
- cenarios.yaml
- tuning/__init__.py
- patterns.py
- Plano de testes estatísticos
- label_spreading
- build_features
- describe
- test_experiment.py
- online.py
- ecod.py
- mapa-do-codigo.md
- `pixfraud.stats`
- Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning
- gnn.py
- test_bcb.py
- sage_supervised_scores
- Modelos usados na pesquisa (e outros que caberiam)
- _stage_evaluation
- Detection
- testes.md
- graph_from_csv
- graphsage_scores
- compare_groups
- _one_network
- ast
- node2vec_embedding
- subprocess
- fraudar_scores
- kmeans
- generate_dataset
- Módulos
- Modelos
- calibrado
- max_leaf_nodes
- _profile
- Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning
- aleatorio
- dunn_posthoc
- reproduzir_tudo.py
- _fraud_ring
- modelos
- evaluate
- explorador.py
- permutation_test_metric
- build_graph
- fit_sage
- Instruções para agentes
- Resultados
- testes_por_padrao_externo.py
- Glossário
- pytest
- DataFrame
- exportar_grafo_de_notas.py
- detect_communities
- A rede Pix dentro do cofre
- prepare_matrix
- test_graph_models.py
- mapa-dos-scripts.md
- Documentar
- _grafo_de_notas
- `scripts/04_avaliacao/`
- is_company
- bcb.py
- holm_correction
- Classes e funções
- dominant_scores
- dimensions
- isolation_forest
- test_flow.py
- min_samples
- n_clusters
- pandas
- json
- test_gnn.py
- negativos_dificeis
- test_tuning.py
- gerar_relatorio.py
- Mapa
- categorical_variables
- fraudar
- _features
- alpha
- quadrilhas_realistas
- _one_network
- isolation_forest
- _one_network
- plot_value_matrix
- propagate_risk
- compare_with_reference
- _mean_percentile
- _plot_degrees
- min_samples_leaf
- `scripts/ferramentas/`
- local_outlier_factor
- _over_time
- _plot
- autoencoder
- isolation_forest
- test_online.py
- cycles_through
- one_class_svm
- contingency_test
- test_features.py
- dbscan
- gradient_boosting
- kmeans
- random_forest
- experimento_otimizado.yaml
- _plot
- Explorador interativo
- `pixfraud.models.supervised.neural`
- _scenarios
- n_neighbors
- _git
- _plot
- gamma
- _has_look_alikes
- busca_hiperparametros.yaml
- Testes
- `scripts/03_modelos/`
- test_bursts.py
- Fluxo da pesquisa
- Próximos passos
- coletor_ativo
- repasse_lento
- one_class_svm
- _plot_typologies
- one_class_svm.py
- pattern_tests
- _plot
- _plot
- _plot_share
- mapa-dos-testes.md
- codigo/README.md
- realista
- dbscan
- without_company_payments
- gradient_boosting
- kmeans
- random_forest
- pixfraud.tuning.md
- com_inativos
- autoencoder
- relevant_checkpoints
- `pixfraud.models.unsupervised.proximity.kmeans`
- `pixfraud.models.unsupervised.proximity.knn`
- Documentação da pesquisa
- _attach_roles
- Prepared
- `pixfraud.temporal`
- `pixfraud.models.supervised.trees.gradient_boosting`
- `pixfraud.models.unsupervised.graph`
- `pixfraud.models.unsupervised.neural`
- `pixfraud.models.unsupervised.statistical`
- `scripts/ (raiz)`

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
- `7.1. Decidir conta por conta, com a taxa de alarmes falsos controlada` --references--> `calibration_needed()`  [INFERRED]
  docs/resultados.md → src/pixfraud/conformal.py
- `1. Dados` --references--> `audit_roles()`  [INFERRED]
  scripts/mapa-dos-scripts.md → src/pixfraud/simulation.py
- `Pipeline` --references--> `run_resumable()`  [INFERRED]
  scripts/mapa-dos-scripts.md → src/pixfraud/experiment.py
- ``model_scores` (função)` --references--> `Prepared`  [INFERRED]
  docs/codigo/pixfraud.tuning.search.md → src/pixfraud/experiment.py
- ``Detection` (classe)` --references--> `Detection`  [INFERRED]
  docs/codigo/pixfraud.models.base.md → src/pixfraud/models/base.py

## Import Cycles
- 4-file cycle: `src/pixfraud/models/__init__.py -> src/pixfraud/models/unsupervised/__init__.py -> src/pixfraud/models/unsupervised/neural/__init__.py -> src/pixfraud/models/unsupervised/neural/dominant.py -> src/pixfraud/models/__init__.py`

## Communities (189 total, 31 thin omitted)

### Community 0 - "audit_roles"
Cohesion: 0.09
Nodes (21): `audit_roles` (função), Classes e funções, `draw_structure` (função), Funções internas, `generate_dataset` (função), `load_config` (função), `load_dataset` (função), `pixfraud.simulation` (+13 more)

### Community 1 - "modelos"
Cohesion: 0.12
Nodes (16): contamination, contamination, n_estimators, seed, contamination, n_neighbors, n_neighbors, modelos (+8 more)

### Community 2 - "test_scripts.py"
Cohesion: 0.15
Nodes (36): [`test_scripts.py`](../../tests/test_scripts.py), save_dataset(), _check_metadata(), _require_torch(), _run(), test_auditar_papeis(), test_avaliar_atributos(), test_avaliar_cenarios() (+28 more)

### Community 3 - "networkx"
Cohesion: 0.12
Nodes (16): `blocking_accounts` (função), `blocking_cut` (função), Classes e funções, Funções internas, `max_money_flow` (função), `pixfraud.flow`, Quem usa este módulo, `relevant_accounts` (função) (+8 more)

### Community 4 - "bursts.py"
Cohesion: 0.15
Nodes (9): `burst_features` (função), `burst_table` (função), Classes e funções, `group_features` (função), `pixfraud.bursts`, Quem usa este módulo, burst_features(), burst_table() (+1 more)

### Community 5 - "explorer.py"
Cohesion: 0.10
Nodes (20): Classes e funções, `community_layout` (função), `explorer_payload` (função), Funções internas, `network_explorer_html` (função), `pixfraud.explorer`, Quem usa este módulo, `save_network_explorer` (função) (+12 more)

### Community 6 - "external.py"
Cohesion: 0.08
Nodes (29): Classes e funções, Funções internas, `load_amlworld` (função), `load_paysim` (função), `pattern_accounts` (função), `pattern_positions` (função), `pixfraud.external`, Quem usa este módulo (+21 more)

### Community 7 - "test_docs.py"
Cohesion: 0.08
Nodes (24): [`test_docs.py`](../../tests/test_docs.py), A skill `/documentar`, Abrir, Busca única nos dois grafos, Cores do grafo, por tipo de nota, Grafo de conhecimento do código (Graphify), Notas da pesquisa no Obsidian, Para agentes e ferramentas de IA (+16 more)

### Community 8 - "_plot_models"
Cohesion: 0.22
Nodes (4): _chance_table(), _plot_comparisons(), _plot_critical_difference(), _plot_models()

### Community 9 - "gerar_historico.py"
Cohesion: 0.15
Nodes (9): build_history(), days_of(), describe_files(), is_shallow(), kind_of(), main(), read_commits(), render_day() (+1 more)

### Community 10 - "conformal.py"
Cohesion: 0.11
Nodes (20): `benjamini_hochberg` (função), `calibration_needed` (função), Classes e funções, `conformal_pvalues` (função), `false_discovery` (função), Funções internas, `pixfraud.conformal`, Quem usa este módulo (+12 more)

### Community 11 - "test_simulation.py"
Cohesion: 0.11
Nodes (33): [`test_simulation.py`](../../tests/test_simulation.py), generate_dataset(), test_checkpoint_flags_budget(), calibrated(), dataset(), test_calibrated_scenario_matches_bcb_numbers(), test_collector_payouts_and_cashout_are_alternatives(), test_collector_payouts_empties_the_collector() (+25 more)

### Community 12 - "generate_network"
Cohesion: 0.06
Nodes (25): explorer_page(), model_scores(), network(), network_title(), roles_with_victims(), with_roles(), `all_model_scores` (função), Classes e funções (+17 more)

### Community 13 - "draw_graph"
Cohesion: 0.13
Nodes (14): Funções internas, `graph_html` (função), `pixfraud.visualization`, Quem usa este módulo, `save_graph` (função), `to_html` (função), draw_graph(), _format_amount() (+6 more)

### Community 14 - "prepare"
Cohesion: 0.06
Nodes (47): main(), main(), main(), main(), main(), main(), _evaluate(), _evaluate_star() (+39 more)

### Community 15 - "_plot_changes"
Cohesion: 0.22
Nodes (4): _legit_group(), _plot_changes(), _plot_queue(), _shares()

### Community 16 - "network.py"
Cohesion: 0.08
Nodes (30): Classes e funções, `compare_network_models` (função), `component_summary` (função), `degree_sequence` (função), `fit_power_law` (função), Funções internas, `giant_component` (função), `pixfraud.network` (+22 more)

### Community 17 - "Histórico de mudanças"
Cohesion: 0.11
Nodes (18): 01/10/2026, 02/10/2026, 06/10/2026, 08/10/2026, 12/10/2026, 12/12/2026, 13/10/2026, 13/12/2026 (+10 more)

### Community 18 - "main"
Cohesion: 0.14
Nodes (6): _draws(), _one_seed(), _paired_needs(), _plot(), _run(), _seeds_for_power()

### Community 19 - "simulacao"
Cohesion: 0.05
Nodes (42): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+34 more)

### Community 20 - "buscar.py"
Cohesion: 0.13
Nodes (10): buscar_codigo(), buscar_notas(), _carregar_exportador(), _casa(), codigo_citado(), grafo_velho(), _lista(), main() (+2 more)

### Community 21 - "out_of_fold_scores"
Cohesion: 0.06
Nodes (24): Classes e funções, `known_fraud_out_of_fold` (função), `out_of_fold_scores` (função), `pixfraud.models.supervised.cross_validation`, Quem usa este módulo, `pixfraud.models.supervised`, Quem usa este módulo, Classes e funções (+16 more)

### Community 22 - "Classes e funções"
Cohesion: 0.12
Nodes (18): Classes e funções, `draw_graph` (função), `format_ci` (função), `format_number` (função), `model_color` (função), `model_label` (função), `plot_critical_difference` (função), `plot_differences` (função) (+10 more)

### Community 23 - "experimento.yaml"
Cohesion: 0.20
Nodes (7): atributos, betweenness_k, seed, Configurações, Criar um cenário, Mudar um parâmetro, Parâmetros dos experimentos

### Community 24 - "communities.py"
Cohesion: 0.08
Nodes (27): Classes e funções, `community_summary` (função), `core_numbers` (função), `densest_subgraph` (função), `egonet_features` (função), `fraudar_blocks` (função), `fraudar_scores` (função), `oddball_scores` (função) (+19 more)

### Community 25 - "test_temporal.py"
Cohesion: 0.08
Nodes (24): Classes e funções, `dwell_time` (função), `temporal_features` (função), `temporal_reachability` (função), `temporal_trail` (função), `temporal_trail_transactions` (função), `windowed_in_degree` (função), [`test_temporal.py`](../../tests/test_temporal.py) (+16 more)

### Community 26 - "resultados.md"
Cohesion: 0.07
Nodes (19): Classes raras (desbalanceamento), Conta laranja (conta de passagem), DBSCAN e k-distance, Detecção conformal (p-valor por conta), Intervalo de confiança (IC 95%), Isolation Forest, K-Means, KNN (k vizinhos mais próximos) (+11 more)

### Community 27 - "simulacao"
Cohesion: 0.05
Nodes (39): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+31 more)

### Community 28 - "supervised_scores"
Cohesion: 0.15
Nodes (8): `feature_ablation` (função), `run_detectors` (função), Random Forest (como teto supervisionado), Validação cruzada estratificada, all_model_scores(), feature_ablation(), run_detectors(), supervised_scores()

### Community 30 - "plot_heat_graph"
Cohesion: 0.12
Nodes (11): `explain_account` (função), `flow_layout` (função), `plot_heat_graph` (função), `plot_risk_heatmap` (função), [`test_pipeline.py`](../../tests/test_pipeline.py), explain_account(), flow_layout(), reorder() (+3 more)

### Community 31 - "simulation.py"
Cohesion: 0.08
Nodes (3): _write_config(), 4. Avaliação, 5. Interpretação

### Community 32 - "cenarios.yaml"
Cohesion: 0.15
Nodes (12): base, sem_atalhos, fraud_hours, p_new_fraud_account, sem_horario, fraud_hours, sem_idade, p_new_fraud_account (+4 more)

### Community 33 - "tuning/__init__.py"
Cohesion: 0.05
Nodes (34): `average_precision` (função), `choose` (função), `chosen_params` (função), Classes e funções, `model_scores` (função), `pixfraud.tuning.search`, Quem usa este módulo, `score_candidates` (função) (+26 more)

### Community 34 - "patterns.py"
Cohesion: 0.07
Nodes (35): `load_amlworld_patterns` (função), `chain` (função), Classes e funções, `cycle` (função), `fan_in` (função), `fan_out` (função), `fraud_nodes` (função), `inject` (função) (+27 more)

### Community 35 - "Plano de testes estatísticos"
Cohesion: 0.22
Nodes (9): Como os testes aparecem nas figuras, Documentação, Funções em [`stats.py`](../src/pixfraud/stats.py), Implementação, Kruskal-Wallis ou Friedman?, Plano de testes estatísticos, Referências, Regras gerais (+1 more)

### Community 36 - "label_spreading"
Cohesion: 0.15
Nodes (6): Classes e funções, `label_spreading` (função), `pixfraud.models.semi_supervised.label_spreading`, Quem usa este módulo, [`avaliar_propagacao.py`](../../scripts/04_avaliacao/avaliar_propagacao.py), label_spreading()

### Community 37 - "build_features"
Cohesion: 0.14
Nodes (13): `build_features` (função), Classes e funções, `graph_features` (função), `pixfraud.features`, Quem usa este módulo, `tabular_features` (função), Coeficiente de agrupamento (clustering), Grau (in_degree, out_degree) (+5 more)

### Community 38 - "describe"
Cohesion: 0.13
Nodes (11): `adjacency_matrix` (função), `build_graph` (função), Classes e funções, `describe` (função), `graph_from_csv` (função), `graph_from_edges` (função), `pixfraud.graph`, Quem usa este módulo (+3 more)

### Community 39 - "test_experiment.py"
Cohesion: 0.17
Nodes (16): [`test_experiment.py`](../../tests/test_experiment.py), run_seeds(), _planted(), _square(), test_comparisons_use_known_feature_sets(), test_feature_ablation_finds_the_informative_feature(), test_known_fraud_scores_learn_from_a_few_known(), test_load_scenarios_rejects_unknown_parameter() (+8 more)

### Community 40 - "online.py"
Cohesion: 0.16
Nodes (11): `checkpoint_flags` (função), Classes e funções, `exposure_times` (função), `first_flags` (função), `pixfraud.online`, Quem usa este módulo, `recovered_amount` (função), checkpoint_flags() (+3 more)

### Community 41 - "ecod.py"
Cohesion: 0.19
Nodes (5): Classes e funções, `ecod` (função), `pixfraud.models.unsupervised.statistical.ecod`, Quem usa este módulo, ecod()

### Community 43 - "`pixfraud.stats`"
Cohesion: 0.19
Nodes (11): `bootstrap_metric` (função), Classes e funções, `compare_runs` (função), Funções internas, `paired_comparison` (função), `pixfraud.stats`, Quem usa este módulo, `summarize_runs` (função) (+3 more)

### Community 44 - "Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning"
Cohesion: 0.20
Nodes (10): 1. Objetivos do Projeto, 2. Procedimentos Metodológicos, 3. Cronograma, 4. Referências Bibliográficas, Cursos e materiais complementares, Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning, Introdução, Objetivo Geral (+2 more)

### Community 45 - "gnn.py"
Cohesion: 0.13
Nodes (9): `adjacency` (função), `available` (função), Classes e funções, `pixfraud.models.torch_utils`, Quem usa este módulo, `require_torch` (função), adjacency(), available() (+1 more)

### Community 46 - "test_bcb.py"
Cohesion: 0.25
Nodes (8): [`test_bcb.py`](../../tests/test_bcb.py), _http(), _Resposta, _servidor(), urlopen(), test_desiste_depois_das_tentativas(), test_nao_tenta_de_novo_em_erro_definitivo(), test_tenta_de_novo_em_504_e_falha_de_conexao()

### Community 47 - "sage_supervised_scores"
Cohesion: 0.20
Nodes (6): `pixfraud.gnn`, Quem usa este módulo, `pixfraud.models.supervised.neural.graphsage`, Quem usa este módulo, sage_known_fraud_scores(), sage_supervised_scores()

### Community 48 - "Modelos usados na pesquisa (e outros que caberiam)"
Cohesion: 0.18
Nodes (11): 1. Preparação dos atributos, 2. [Isolation Forest](glossario/isolation-forest.md) (não supervisionado), 3. [DBSCAN](glossario/dbscan-e-k-distance.md) (não supervisionado), 4. [Local Outlier Factor — LOF](glossario/lof.md) (não supervisionado), 5. Louvain e OddBall (dentro dos atributos), 6. [PageRank](glossario/pagerank.md) personalizado, para "[culpa por associação](glossario/propagacao-de-risco.md)" (semi-supervisionado), 7. [Random Forest](glossario/random-forest.md), como teto (supervisionado), 9. [Redes neurais para grafos](glossario/redes-neurais-para-grafos.md) (GNN) (+3 more)

### Community 49 - "_stage_evaluation"
Cohesion: 0.15
Nodes (9): `plot_normality` (função), `plot_test_statistic` (função), _grid(), _stage_data(), _stage_evaluation(), _stage_exploration(), _stage_models(), plot_normality() (+1 more)

### Community 50 - "Detection"
Cohesion: 0.11
Nodes (7): `detection` (função), Detection, detection(), top_fraction(), Modelos, kmeans(), knn()

### Community 51 - "testes.md"
Cohesion: 0.16
Nodes (7): `app/explorador.py`, `pixfraud.anomaly`, Quem usa este módulo, `pixfraud.models`, Quem usa este módulo, `pixfraud`, Quem usa este módulo

### Community 52 - "graph_from_csv"
Cohesion: 0.19
Nodes (8): `money_trail` (função), [`test_graph_tools.py`](../../tests/test_graph_tools.py), graph_from_csv(), money_trail(), test_adjacency_matrix_sums_are_degrees(), test_graph_from_csv_example(), test_graph_from_edges_aggregates_or_keeps_parallel_edges(), test_money_trail_directions()

### Community 53 - "graphsage_scores"
Cohesion: 0.15
Nodes (8): Classes e funções, `directed_sage` (função), `graphsage_scores` (função), `pixfraud.models.supervised.neural.graphsage_directed`, Quem usa este módulo, directed_sage(), __init__(), graphsage_scores()

### Community 54 - "compare_groups"
Cohesion: 0.25
Nodes (6): `compare_groups` (função), `effect_size_label` (função), Delta de Cliff ($\delta$), Teste de Mann-Whitney, compare_groups(), effect_size_label()

### Community 55 - "_one_network"
Cohesion: 0.16
Nodes (11): Classes e funções, `is_company` (função), `pixfraud.account_type`, Quem usa este módulo, `rank_within_type` (função), `standardize_within_type` (função), `without_company_payments` (função), _one_network() (+3 more)

### Community 56 - "ast"
Cohesion: 0.07
Nodes (24): app_note(), build_notes(), _cli_options(), _definition_block(), _definitions(), directories_note(), _first_line(), _front() (+16 more)

### Community 57 - "node2vec_embedding"
Cohesion: 0.18
Nodes (7): Classes e funções, `node2vec_embedding` (função), `node2vec_isolation_forest` (função), `pixfraud.models.unsupervised.graph.node2vec`, Quem usa este módulo, node2vec_embedding(), node2vec_isolation_forest()

### Community 58 - "subprocess"
Cohesion: 0.20
Nodes (6): [`test_historico.py`](../../tests/test_historico.py), _commit(), repo(), test_history_lists_each_day_with_what_was_created_and_changed(), test_kind_of_file(), test_saved_history_matches_the_commits()

### Community 59 - "fraudar_scores"
Cohesion: 0.25
Nodes (9): Funções internas, `pixfraud.communities`, Quem usa este módulo, [`avaliar_fraudar.py`](../../scripts/04_avaliacao/avaliar_fraudar.py), FRAUDAR, 10. Modelos integrados em 29/09 (implementados, ainda sem resultados), 8. [FRAUDAR](glossario/fraudar.md) (não supervisionado, só estrutura), fraudar_blocks() (+1 more)

### Community 60 - "kmeans"
Cohesion: 0.09
Nodes (20): App e testes, Mapa do código, Pacote `pixfraud`, Scripts, Classes e funções, `Detection` (classe), `pixfraud.models.base`, `prepare_matrix` (função) (+12 more)

### Community 61 - "generate_dataset"
Cohesion: 0.13
Nodes (7): _dataset_pequeno(), _chain_slots(), SimulationConfig, app(), data(), prepared(), test_dataset_without_rings_has_only_legit_accounts()

### Community 62 - "Módulos"
Cohesion: 0.07
Nodes (37): `bipartite_projection` (função), Classes e funções, `cosine_similarity` (função), `find_pattern` (função), Funções internas, `hubs_authorities` (função), `laundering_depth` (função), `longest_chain` (função) (+29 more)

### Community 63 - "Modelos"
Cohesion: 0.17
Nodes (12): As pastas, Cada modelo, Como cada modelo se saiu, Como reproduzir, Modelos, Não supervisionados, O ganho de verdade: nas redes de teste, O que a tabela diz (+4 more)

### Community 64 - "calibrado"
Cohesion: 0.10
Nodes (20): calibrado, amount_mu, calendar, collector_cashout, employees_per_merchant, fraud_amount_shift, fraud_hours, laundering_typologies (+12 more)

### Community 65 - "max_leaf_nodes"
Cohesion: 0.20
Nodes (10): gradient_boosting, learning_rate, max_leaf_nodes, max, min, valores, inteiro, max (+2 more)

### Community 67 - "Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning"
Cohesion: 0.14
Nodes (14): Atributos, Como começar, Como o dinheiro se move, Dados, Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning, Estrutura, Grafos de conhecimento: Obsidian e Graphify, Graphify: o mapa do código (+6 more)

### Community 68 - "aleatorio"
Cohesion: 0.12
Nodes (16): aleatorio, amount_mu, calendar, estrutura_aleatoria, fraud_amount_shift, fraud_hours, laundering_typologies, merchant_amount_mu (+8 more)

### Community 69 - "dunn_posthoc"
Cohesion: 0.15
Nodes (10): `dunn_posthoc` (função), `epsilon_squared_label` (função), `friedman_models` (função), `kruskal_groups` (função), Teste de Kruskal-Wallis, Teste de Dunn, dunn_posthoc(), epsilon_squared_label() (+2 more)

### Community 70 - "reproduzir_tudo.py"
Cohesion: 0.13
Nodes (9): abrir(), anotar(), formatar(), gnn_disponivel(), graphify(), main(), para_abrir(), plano() (+1 more)

### Community 71 - "_fraud_ring"
Cohesion: 0.13
Nodes (9): _after_activity(), _collector_payouts(), _fraud_ring(), _hops(), _later(), _launder(), _pick_person(), _recruit() (+1 more)

### Community 72 - "modelos"
Cohesion: 0.12
Nodes (16): contamination, contamination, method, n_neighbors, n_neighbors, modelos, ecod, knn (+8 more)

### Community 73 - "evaluate"
Cohesion: 0.12
Nodes (16): Classes e funções, `evaluate` (função), `pixfraud.evaluation`, Quem usa este módulo, `ranking_metrics` (função), `recall_by_group` (função), [`test_evaluation.py`](../../tests/test_evaluation.py), Average precision (AP) (+8 more)

### Community 74 - "explorador.py"
Cohesion: 0.17
Nodes (4): br(), brl(), roll_dice(), use_shortcut()

### Community 75 - "permutation_test_metric"
Cohesion: 0.20
Nodes (9): `permutation_test_metric` (função), `topk_hypergeom` (função), Teste de permutação, O modelo é melhor que o acaso?, Testes de hipótese para classificadores, Um modelo é melhor que outro?, "É comércio ou não?", permutation_test_metric() (+1 more)

### Community 76 - "build_graph"
Cohesion: 0.19
Nodes (8): Grafo direcionado ponderado, _animacao(), quadro(), _legenda(), main(), _padroes(), _rede_exemplo(), build_graph()

### Community 77 - "fit_sage"
Cohesion: 0.15
Nodes (7): Classes e funções, `fit_sage` (função), `GraphSAGE` (classe), `sage_known_fraud_scores` (função), `sage_supervised_scores` (função), fit_sage(), GraphSAGE

### Community 78 - "Instruções para agentes"
Cohesion: 0.10
Nodes (16): Ao editar notas, Autoria, Como se orientar, Código, Git, Instruções para agentes, Norma de escrita: explícito sem ser cansativo, Regra principal: LGPD no contexto do Pix (+8 more)

### Community 79 - "Resultados"
Cohesion: 0.11
Nodes (19): 10. Redes neurais para grafos (GNN), 12. Quantas sementes bastam? A AP média com 10, 100, 500 e 1000, 13. Tipo de rede, passeios aleatórios, cosseno e a coletora que esvazia o dinheiro, 14. Cuidados na interpretação, 15. Conclusão parcial, 16. Próximos passos, 1. Cenário base: o tabular parece bastar, 2. Cenários de dificuldade: a vantagem do tabular vinha dos atalhos do gerador (+11 more)

### Community 80 - "testes_por_padrao_externo.py"
Cohesion: 0.19
Nodes (4): _kept(), main(), _models(), _plot()

### Community 81 - "Glossário"
Cohesion: 0.40
Nodes (5): Avaliação e estatística, Detecção, Glossário, Pix e dados, Teoria dos grafos

### Community 82 - "pytest"
Cohesion: 0.23
Nodes (17): [`test_stats.py`](../../tests/test_stats.py), _roles_sample(), test_bootstrap_metric_perfect_ranking(), test_cliffs_delta_and_labels(), test_compare_groups_finds_the_separating_feature(), test_compare_runs_and_summary_by_scenario(), test_compare_runs_between_models(), test_contingency_test() (+9 more)

### Community 83 - "DataFrame"
Cohesion: 0.10
Nodes (16): [`test_gnn_direcionada.py`](../../tests/test_gnn_direcionada.py), _accounts_table(), _amounts(), _camouflage_transactions(), _contestations(), _day_weights(), _front_companies(), _look_alike_transactions() (+8 more)

### Community 84 - "exportar_grafo_de_notas.py"
Cohesion: 0.20
Nodes (5): como_json(), _filtros_do_cofre(), grafo_de_notas(), main(), notas_do_cofre()

### Community 85 - "detect_communities"
Cohesion: 0.16
Nodes (12): `detect_communities` (função), [`test_communities.py`](../../tests/test_communities.py), Comunidades e modularidade (Louvain), detect_communities(), test_communities_split_the_cliques(), test_densest_subgraph_finds_planted_clique(), test_fraudar_finds_rings_one_after_another(), test_fraudar_scores_ignore_a_block_that_is_most_of_the_network() (+4 more)

### Community 86 - "A rede Pix dentro do cofre"
Cohesion: 0.50
Nodes (4): A rede Pix dentro do cofre, Como gerar outros recortes, Figuras estáticas, Rede inteira, interativa

### Community 87 - "prepare_matrix"
Cohesion: 0.17
Nodes (5): `autoencoder` (função), Classes e funções, `pixfraud.models.unsupervised.neural.autoencoder`, Quem usa este módulo, autoencoder()

### Community 88 - "test_graph_models.py"
Cohesion: 0.18
Nodes (11): [`test_graph_models.py`](../../tests/test_graph_models.py), peeling_scores(), sparse_graph_with_block(), test_densest_subgraph_still_finds_the_block(), test_fraudar_detector_marks_the_block(), test_graph_detectors_run_on_a_generated_dataset(), test_node2vec_embedding_handles_isolated_accounts(), test_node2vec_embedding_is_reproducible() (+3 more)

### Community 89 - "mapa-dos-scripts.md"
Cohesion: 0.06
Nodes (14): Guia do explorador, Diretórios, Cronograma, Mapa da pesquisa, Trilha de estudos, Convenções, Notebooks da pesquisa, Mapa dos notebooks (+6 more)

### Community 90 - "Documentar"
Cohesion: 0.29
Nodes (7): 1. Veja o que mudou, 2. Escreva só onde a mudança chega, 3. Confira cada número, 4. Regenere o que é gerado, 5. Teste e só então faça o commit, 6. Conte o que fez, Documentar

### Community 91 - "_grafo_de_notas"
Cohesion: 0.14
Nodes (7): _cor_da_nota(), _grafo_de_notas(), _grafo_do_codigo(), _grupos_do_obsidian(), main(), _pasta(), _rotulo()

### Community 92 - "`scripts/04_avaliacao/`"
Cohesion: 0.13
Nodes (14): `known_fraud_scores` (função), [`avaliar_atributos.py`](../../scripts/04_avaliacao/avaliar_atributos.py), [`avaliar_cenarios.py`](../../scripts/04_avaliacao/avaliar_cenarios.py), [`avaliar_conformal.py`](../../scripts/04_avaliacao/avaliar_conformal.py), [`avaliar_deteccao_online.py`](../../scripts/04_avaliacao/avaliar_deteccao_online.py), [`avaliar_externo.py`](../../scripts/04_avaliacao/avaliar_externo.py), [`avaliar_gnn.py`](../../scripts/04_avaliacao/avaliar_gnn.py), [`avaliar_gnn_rotulos.py`](../../scripts/04_avaliacao/avaliar_gnn_rotulos.py) (+6 more)

### Community 93 - "is_company"
Cohesion: 0.31
Nodes (6): [`test_account_type.py`](../../tests/test_account_type.py), is_company(), test_is_company_follows_the_given_order(), test_rank_within_type_ignores_the_other_type(), test_standardize_within_type_centers_each_type(), test_without_company_payments()

### Community 94 - "bcb.py"
Cohesion: 0.17
Nodes (5): Classes e funções, `fetch` (função), `pixfraud.bcb`, Quem usa este módulo, fetch()

### Community 95 - "holm_correction"
Cohesion: 0.29
Nodes (4): `holm_correction` (função), Correção de Holm, holm_correction(), _precision_at_k()

### Community 96 - "Classes e funções"
Cohesion: 0.12
Nodes (16): `all_model_scores` (função), Classes e funções, Funções internas, `load_experiment_config` (função), `load_scenarios` (função), `pixfraud.experiment`, `prepare` (função), Quem usa este módulo (+8 more)

### Community 97 - "dominant_scores"
Cohesion: 0.18
Nodes (6): Classes e funções, `dominant_scores` (função), `pixfraud.models.unsupervised.neural.dominant`, Quem usa este módulo, Redes neurais para grafos (GNN), dominant_scores()

### Community 98 - "dimensions"
Cohesion: 0.18
Nodes (11): inteiro, max, min, valores, node2vec_if, dimensions, window, inteiro (+3 more)

### Community 99 - "isolation_forest"
Cohesion: 0.20
Nodes (10): isolation_forest, max_features, max_samples, n_estimators, max, min, valores, max (+2 more)

### Community 100 - "test_flow.py"
Cohesion: 0.27
Nodes (8): [`test_flow.py`](../../tests/test_flow.py), A(), test_blocking_accounts(), test_label_spreading_pulls_toward_known_sides(), test_label_spreading_reaches_ring_members(), test_max_flow_equals_min_cut(), test_propagate_risk_reaches_ring_members(), test_single_source_is_limited_by_its_route()

### Community 101 - "min_samples"
Cohesion: 0.33
Nodes (6): dbscan, min_samples, inteiro, max, min, valores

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

### Community 107 - "test_tuning.py"
Cohesion: 0.29
Nodes (8): [`test_tuning.py`](../../tests/test_tuning.py), test_choose_keeps_the_current_config_on_a_tie(), test_every_grid_names_real_models_and_parameters(), test_expand_only_touches_parameters_whose_winner_is_at_an_edge(), test_grid_and_candidates_include_the_current_config_once(), test_old_modules_reexport_the_same_models(), test_param_goes_beyond_the_edge_with_the_same_step_and_stops_at_the_limit(), test_score_candidates_on_a_small_network()

### Community 109 - "Mapa"
Cohesion: 0.20
Nodes (10): 1. Dados, 2. Exploração, 3. Modelos, 4. Avaliação, 5. Interpretação, Ferramentas, Mapa, Pipeline (+2 more)

### Community 110 - "categorical_variables"
Cohesion: 0.22
Nodes (3): categorical_variables(), _plot_roles(), summarize()

### Community 111 - "fraudar"
Cohesion: 0.25
Nodes (7): `pixfraud.graph_models`, Quem usa este módulo, Classes e funções, `fraudar` (função), `pixfraud.models.unsupervised.graph.fraudar`, Quem usa este módulo, fraudar()

### Community 113 - "alpha"
Cohesion: 0.22
Nodes (9): max, min, valores, autoencoder, alpha, bottleneck, max, min (+1 more)

### Community 114 - "quadrilhas_realistas"
Cohesion: 0.22
Nodes (9): quadrilhas_realistas, collector_cashout, fraud_hours, laundering_typologies, n_rings, p_contested, p_new_fraud_account, p_recruited_mule (+1 more)

### Community 116 - "isolation_forest"
Cohesion: 0.20
Nodes (7): Classes e funções, `isolation_forest` (função), `pixfraud.models.unsupervised.isolation.isolation_forest`, Quem usa este módulo, `pixfraud.models.unsupervised.isolation`, Quem usa este módulo, isolation_forest()

### Community 117 - "_one_network"
Cohesion: 0.40
Nodes (3): `cliffs_delta` (função), _one_network(), cliffs_delta()

### Community 118 - "plot_value_matrix"
Cohesion: 0.08
Nodes (10): `plot_value_matrix` (função), _plot_ablation(), _plot_ceiling(), _append_to_saved(), _plot_effects(), _plot_metric(), _plot(), _plot() (+2 more)

### Community 119 - "propagate_risk"
Cohesion: 0.20
Nodes (7): Classes e funções, `pixfraud.models.semi_supervised.personalized_pagerank`, `propagate_risk` (função), Quem usa este módulo, `pixfraud.models.semi_supervised`, Quem usa este módulo, propagate_risk()

### Community 122 - "_plot_degrees"
Cohesion: 0.22
Nodes (3): _ccdf(), _degree_graphs(), _plot_degrees()

### Community 123 - "min_samples_leaf"
Cohesion: 0.31
Nodes (9): min_samples_leaf, inteiro, max, min, valores, random_forest, max_depth, max_features (+1 more)

### Community 124 - "`scripts/ferramentas/`"
Cohesion: 0.22
Nodes (9): [`buscar.py`](../../scripts/ferramentas/buscar.py), [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py), [`exportar_grafo_de_notas.py`](../../scripts/ferramentas/exportar_grafo_de_notas.py), [`gerar_historico.py`](../../scripts/ferramentas/gerar_historico.py), [`gerar_ilustracoes.py`](../../scripts/ferramentas/gerar_ilustracoes.py), [`gerar_relatorio.py`](../../scripts/ferramentas/gerar_relatorio.py), [`ilustrar_grafos_de_conhecimento.py`](../../scripts/ferramentas/ilustrar_grafos_de_conhecimento.py), [`ilustrar_testes.py`](../../scripts/ferramentas/ilustrar_testes.py) (+1 more)

### Community 125 - "local_outlier_factor"
Cohesion: 0.25
Nodes (7): Classes e funções, `local_outlier_factor` (função), `pixfraud.models.unsupervised.proximity.local_outlier_factor`, Quem usa este módulo, `pixfraud.models.unsupervised.proximity`, Quem usa este módulo, local_outlier_factor()

### Community 126 - "_over_time"
Cohesion: 0.25
Nodes (4): _over_time(), _scores(), _whole_month(), detect()

### Community 128 - "autoencoder"
Cohesion: 0.33
Nodes (6): alpha, bottleneck, contamination, max_iter, seed, autoencoder

### Community 129 - "isolation_forest"
Cohesion: 0.33
Nodes (6): contamination, max_features, max_samples, n_estimators, seed, isolation_forest

### Community 130 - "test_online.py"
Cohesion: 0.31
Nodes (7): [`test_online.py`](../../tests/test_online.py), _recovered(), test_blocked_mule_keeps_money_that_arrives_later(), test_exposure_and_first_flags(), test_recovered_amount(), test_relevant_checkpoints_skip_quiet_periods(), _tx()

### Community 131 - "cycles_through"
Cohesion: 0.11
Nodes (12): `cycles_through` (função), Funções internas, `parallel_paths` (função), `pixfraud.patterns`, Quem usa este módulo, _marks(), _null(), found_by_models() (+4 more)

### Community 132 - "one_class_svm"
Cohesion: 0.33
Nodes (6): one_class_svm, gamma, max_exact, n_components, nu, seed

### Community 133 - "contingency_test"
Cohesion: 0.22
Nodes (8): `contingency_test` (função), [`analisar_tipo_de_rede.py`](../../scripts/02_exploracao/analisar_tipo_de_rede.py), [`criar_grafo.py`](../../scripts/02_exploracao/criar_grafo.py), [`inferencia_atributos.py`](../../scripts/02_exploracao/inferencia_atributos.py), `scripts/02_exploracao/`, [`testes_por_padrao_externo.py`](../../scripts/02_exploracao/testes_por_padrao_externo.py), [`visualizar_rede.py`](../../scripts/02_exploracao/visualizar_rede.py), contingency_test()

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

### Community 141 - "Explorador interativo"
Cohesion: 0.67
Nodes (3): As abas, Escolher a rede, Explorador interativo

### Community 146 - "n_neighbors"
Cohesion: 0.53
Nodes (6): n_neighbors, n_neighbors, inteiro, max, min, valores

### Community 149 - "gamma"
Cohesion: 0.40
Nodes (5): max, min, valores, one_class_svm, gamma

### Community 151 - "busca_hiperparametros.yaml"
Cohesion: 0.29
Nodes (6): knn, method, local_outlier_factor, pca, components, weighted

### Community 152 - "Testes"
Cohesion: 0.33
Nodes (4): [`test_app.py`](../../tests/test_app.py), Testes, test_app_runs_all_tabs_with_the_saved_dataset(), test_typed_seed_generates_a_new_network()

### Community 153 - "`scripts/03_modelos/`"
Cohesion: 0.50
Nodes (4): [`avaliar_modelos.py`](../../scripts/03_modelos/avaliar_modelos.py), [`otimizar_hiperparametros.py`](../../scripts/03_modelos/otimizar_hiperparametros.py), [`rodar_experimento.py`](../../scripts/03_modelos/rodar_experimento.py), `scripts/03_modelos/`

### Community 154 - "test_bursts.py"
Cohesion: 0.52
Nodes (5): [`test_bursts.py`](../../tests/test_bursts.py), test_burst_counts_distinct_and_new_payers(), test_burst_features_do_not_see_the_future(), test_group_features_by_hand(), _tx()

### Community 155 - "Fluxo da pesquisa"
Cohesion: 0.29
Nodes (7): A ordem das etapas, As pastas seguem as etapas, Cada etapa no projeto, Como está hoje × o ideal, Fluxo da pesquisa, Mapa mental, Por que esta ordem

### Community 156 - "Próximos passos"
Cohesion: 0.29
Nodes (7): As 10 próximas atividades, em ordem, Dados, Feito desde a última atualização, Para a próxima reunião, Pesquisa, Próximos passos, Repositório

### Community 157 - "coletor_ativo"
Cohesion: 0.33
Nodes (6): coletor_ativo, collector_payouts, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction

### Community 158 - "repasse_lento"
Cohesion: 0.33
Nodes (6): repasse_lento, forward_delay_min, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction

### Community 159 - "one_class_svm"
Cohesion: 0.33
Nodes (6): one_class_svm, gamma, max_exact, n_components, nu, seed

### Community 161 - "one_class_svm.py"
Cohesion: 0.11
Nodes (10): Classes e funções, `one_class_svm` (função), `pixfraud.models.unsupervised.boundary.one_class_svm`, Quem usa este módulo, `pixfraud.models.unsupervised.boundary`, Quem usa este módulo, `pixfraud.models.unsupervised`, Quem usa este módulo (+2 more)

### Community 162 - "pattern_tests"
Cohesion: 0.08
Nodes (23): `pattern_members` (função), `null_model_test` (função), `null_model_tests` (função), `pattern_tests` (função), [`auditar_papeis.py`](../../scripts/01_dados/auditar_papeis.py), [`baixar_dados_bcb.py`](../../scripts/01_dados/baixar_dados_bcb.py), [`gerar_dataset.py`](../../scripts/01_dados/gerar_dataset.py), [`importar_dataset.py`](../../scripts/01_dados/importar_dataset.py) (+15 more)

### Community 166 - "mapa-dos-testes.md"
Cohesion: 0.33
Nodes (4): Escrevendo um teste novo, O que cada arquivo testa, Testes, Mapa dos testes

### Community 168 - "realista"
Cohesion: 0.40
Nodes (5): realista, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction

### Community 169 - "dbscan"
Cohesion: 0.40
Nodes (5): eps, eps_quantile, max_exact, min_samples, dbscan

### Community 170 - "without_company_payments"
Cohesion: 0.40
Nodes (5): [`avaliar_fraude_pj.py`](../../scripts/05_interpretacao/avaliar_fraude_pj.py), [`investigar_calibrado.py`](../../scripts/05_interpretacao/investigar_calibrado.py), [`investigar_falsos_positivos.py`](../../scripts/05_interpretacao/investigar_falsos_positivos.py), [`investigar_salario.py`](../../scripts/05_interpretacao/investigar_salario.py), `scripts/05_interpretacao/`

### Community 171 - "gradient_boosting"
Cohesion: 0.40
Nodes (5): learning_rate, max_iter, max_leaf_nodes, min_samples_leaf, gradient_boosting

### Community 172 - "kmeans"
Cohesion: 0.40
Nodes (5): contamination, large_fraction, n_clusters, seed, kmeans

### Community 173 - "random_forest"
Cohesion: 0.40
Nodes (5): random_forest, max_depth, max_features, min_samples_leaf, n_estimators

### Community 175 - "com_inativos"
Cohesion: 0.50
Nodes (4): com_inativos, fraud_hours, p_new_fraud_account, quiet_fraction

### Community 176 - "autoencoder"
Cohesion: 0.50
Nodes (4): contamination, max_iter, seed, autoencoder

### Community 178 - "`pixfraud.models.unsupervised.proximity.kmeans`"
Cohesion: 0.50
Nodes (4): Classes e funções, `kmeans` (função), `pixfraud.models.unsupervised.proximity.kmeans`, Quem usa este módulo

### Community 179 - "`pixfraud.models.unsupervised.proximity.knn`"
Cohesion: 0.50
Nodes (4): Classes e funções, `knn` (função), `pixfraud.models.unsupervised.proximity.knn`, Quem usa este módulo

### Community 180 - "Documentação da pesquisa"
Cohesion: 0.50
Nodes (4): A pesquisa, Anotações, Documentação da pesquisa, Documentação do código e dos dados

### Community 183 - "`pixfraud.temporal`"
Cohesion: 0.67
Nodes (3): Funções internas, `pixfraud.temporal`, Quem usa este módulo

## Knowledge Gaps
- **1 isolated node(s):** `pixfraud`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1330 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **31 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `modelos` connect `modelos` to `autoencoder`, `isolation_forest`, `one_class_svm`, `dbscan`, `gradient_boosting`, `kmeans`, `random_forest`, `experimento_otimizado.yaml`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `generate_dataset()` (e.g. with ``draw_structure` (função)` and ``generate_dataset` (função)`) actually correct?**
  _`generate_dataset()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pixfraud` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `audit_roles` be split into smaller, more focused modules?**
  _Cohesion score 0.09230769230769231 - nodes in this community are weakly interconnected._
- **Why does `Módulos` connect `Módulos` to `networkx`, `bursts.py`, `explorer.py`, `external.py`, `conformal.py`, `test_simulation.py`, `generate_network`, `draw_graph`, `prepare`, `network.py`, `communities.py`, `test_temporal.py`, `supervised_scores`, `plot_heat_graph`, `tuning/__init__.py`, `patterns.py`, `build_features`, `describe`, `test_experiment.py`, `online.py`, `Detection`, `graph_from_csv`, `compare_groups`, `_one_network`, `generate_dataset`, `dunn_posthoc`, `evaluate`, `permutation_test_metric`, `build_graph`, `detect_communities`, `bcb.py`, `plot_value_matrix`, `propagate_risk`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Should `modelos` be split into smaller, more focused modules?**
  _Cohesion score 0.125 - nodes in this community are weakly interconnected._
- **Why does `generate_dataset()` connect `test_simulation.py` to `audit_roles`, `test_scripts.py`, `generate_network`, `prepare`, `network.py`, `_has_look_alikes`, `plot_heat_graph`, `simulation.py`, `pattern_tests`, `_one_network`, `generate_dataset`, `Módulos`, `_fraud_ring`, `DataFrame`, `test_graph_models.py`, `mapa-dos-scripts.md`, `Classes e funções`, `test_flow.py`, `pandas`, `test_tuning.py`, `_features`, `_one_network`, `_one_network`, `_over_time`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._