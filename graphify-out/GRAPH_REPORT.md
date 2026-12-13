# Graph Report - deteccao-fraudes-pix-grafos  (2026-12-13)

## Corpus Check
- 281 files · ~162,736 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 3, .bib 1)

## Summary
- 2755 nodes · 6901 edges · 168 communities (143 shown, 25 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 791 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `89a3de93`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- audit_roles
- modelos
- test_scripts.py
- networkx
- Testes
- explorer.py
- external.py
- test_docs.py
- _plot_models
- fraudar
- _evaluate
- test_simulation.py
- generate_network
- draw_graph
- time
- autoencoder.py
- network.py
- communities.py
- main
- simulacao
- buscar.py
- out_of_fold_scores
- Classes e funções
- mapa-da-pesquisa.md
- _plot_roles
- test_temporal.py
- communities.py
- simulacao
- detect_communities
- pixfraud
- test_patterns.py
- simulation.py
- cenarios.yaml
- Módulos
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
- Explorador interativo
- Modelos usados na pesquisa (e outros que caberiam)
- _stage_evaluation
- Detection
- testes.md
- busca_hiperparametros.yaml
- graphsage_directed.py
- Fluxo da pesquisa
- pytest
- ast
- unsupervised/__init__.py
- main
- explorer.py
- dbscan
- pixfraud.models.semi_supervised.md
- Módulos
- Modelos
- calibrado
- max_leaf_nodes
- _profile
- _plot_share
- aleatorio
- null_model_test
- json
- `pixfraud.stats`
- modelos
- evaluate
- explorador.py
- _fraud_ring
- random_forest_known_fraud_scores
- Classes e funções
- Instruções para agentes
- Resultados
- compare_groups
- Glossário
- dunn_posthoc
- load_dataset
- exportar_grafo_de_notas.py
- detect_communities
- A rede Pix dentro do cofre
- ecod.py
- test_graph_models.py
- min_samples_leaf
- make_random_forest
- `pixfraud.models.unsupervised.isolation`
- `scripts/04_avaliacao/`
- fraudar_scores
- Classes e funções
- friedman_models
- experiment.py
- `pixfraud.models.unsupervised.neural.dominant`
- dimensions
- isolation_forest
- gnn.py
- SimulationConfig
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
- test_evaluation.py
- alpha
- quadrilhas_realistas
- Documentar
- `pixfraud.models.unsupervised.proximity`
- pca
- plot_value_matrix
- holm_correction
- Notas da pesquisa no Obsidian
- _plot_typologies
- _plot
- `pixfraud.models`
- `scripts/ferramentas/`
- test_explorer.py
- knn
- _plot
- autoencoder
- isolation_forest
- Configurações
- cycles_through
- one_class_svm
- mapa-dos-testes.md
- dbscan
- gradient_boosting
- kmeans
- random_forest
- experimento_otimizado.yaml
- atributos
- test_online.py
- scripts.raiz.md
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
- Mapa do código
- `pixfraud.experiment`
- _versioned_paths
- `pixfraud.models.supervised.neural`
- `pixfraud.models.supervised.trees`
- `pixfraud.models.unsupervised.boundary`
- `pixfraud.models.unsupervised.graph.node2vec`
- `pixfraud.models.unsupervised.graph`
- `pixfraud.models.unsupervised.neural`
- `pixfraud.models.unsupervised.statistical`
- `pixfraud.tuning`
- codigo/README.md

## God Nodes (most connected - your core abstractions)
1. `generate_dataset()` - 72 edges
2. `Módulos` - 57 edges
3. `simulacao` - 40 edges
4. `simulacao` - 39 edges
5. `Detection` - 36 edges
6. `SimulationConfig` - 35 edges
7. `prepare_matrix()` - 35 edges
8. `[`test_simulation.py`](../../tests/test_simulation.py)` - 31 edges
9. `build_graph()` - 31 edges
10. `prepare()` - 31 edges

## Surprising Connections (you probably didn't know these)
- `O que cada arquivo testa` --references--> `graphsage_scores()`  [INFERRED]
  tests/mapa-dos-testes.md → src/pixfraud/models/supervised/neural/graphsage_directed.py
- `Escrevendo um teste novo` --references--> `SimulationConfig`  [INFERRED]
  tests/mapa-dos-testes.md → src/pixfraud/simulation.py
- ``SimulationConfig` (classe)` --references--> `SimulationConfig`  [INFERRED]
  docs/codigo/pixfraud.simulation.md → src/pixfraud/simulation.py
- ``Detection` (classe)` --references--> `Detection`  [INFERRED]
  docs/codigo/pixfraud.models.base.md → src/pixfraud/models/base.py
- `Outros modelos que caberiam nesta pesquisa` --references--> `Detection`  [INFERRED]
  docs/modelos.md → src/pixfraud/models/base.py

## Import Cycles
- 4-file cycle: `src/pixfraud/models/__init__.py -> src/pixfraud/models/unsupervised/__init__.py -> src/pixfraud/models/unsupervised/neural/__init__.py -> src/pixfraud/models/unsupervised/neural/dominant.py -> src/pixfraud/models/__init__.py`

## Communities (168 total, 25 thin omitted)

### Community 0 - "audit_roles"
Cohesion: 0.08
Nodes (23): `audit_roles` (função), Classes e funções, `draw_structure` (função), Funções internas, `generate_dataset` (função), `load_config` (função), `load_dataset` (função), `pixfraud.simulation` (+15 more)

### Community 1 - "modelos"
Cohesion: 0.04
Nodes (46): contamination, max_iter, seed, eps, eps_quantile, max_exact, min_samples, contamination (+38 more)

### Community 2 - "test_scripts.py"
Cohesion: 0.20
Nodes (28): [`test_scripts.py`](../../tests/test_scripts.py), _check_metadata(), _require_torch(), _run(), test_auditar_papeis(), test_avaliar_atributos(), test_avaliar_cenarios(), test_avaliar_cenarios_acrescentar_junta_aos_salvos() (+20 more)

### Community 3 - "networkx"
Cohesion: 0.10
Nodes (21): `blocking_accounts` (função), `blocking_cut` (função), Classes e funções, Funções internas, `max_money_flow` (função), `pixfraud.flow`, Quem usa este módulo, `relevant_accounts` (função) (+13 more)

### Community 4 - "Testes"
Cohesion: 0.09
Nodes (17): `checkpoint_flags` (função), Classes e funções, `exposure_times` (função), `first_flags` (função), `pixfraud.online`, Quem usa este módulo, `recovered_amount` (função), `relevant_checkpoints` (função) (+9 more)

### Community 5 - "explorer.py"
Cohesion: 0.19
Nodes (9): Classes e funções, `community_layout` (função), `explorer_payload` (função), `network_explorer_html` (função), `save_network_explorer` (função), explorer_payload(), _first_days(), network_explorer_html() (+1 more)

### Community 6 - "external.py"
Cohesion: 0.08
Nodes (26): Classes e funções, Funções internas, `load_amlworld` (função), `load_paysim` (função), `pattern_accounts` (função), `pixfraud.external`, Quem usa este módulo, `time_windows` (função) (+18 more)

### Community 7 - "test_docs.py"
Cohesion: 0.17
Nodes (11): [`test_docs.py`](../../tests/test_docs.py), _code_docs(), test_code_docs_are_up_to_date(), test_code_graph_leaves_out_private_and_generated_files(), test_every_directory_is_described(), test_every_docs_folder_has_a_named_map_note(), test_every_folder_has_a_readme(), test_every_vault_note_has_tags_frontmatter() (+3 more)

### Community 8 - "_plot_models"
Cohesion: 0.25
Nodes (3): _chance_table(), _plot_comparisons(), _plot_models()

### Community 9 - "fraudar"
Cohesion: 0.07
Nodes (28): Pacote `pixfraud`, Classes e funções, `Detection` (classe), `pixfraud.models.base`, `prepare_matrix` (função), Quem usa este módulo, Classes e funções, `one_class_svm` (função) (+20 more)

### Community 10 - "_evaluate"
Cohesion: 0.20
Nodes (9): `permutation_test_metric` (função), `topk_hypergeom` (função), Teste de permutação, O modelo é melhor que o acaso?, Testes de hipótese para classificadores, Um modelo é melhor que outro?, "É comércio ou não?", permutation_test_metric() (+1 more)

### Community 11 - "test_simulation.py"
Cohesion: 0.11
Nodes (31): [`test_simulation.py`](../../tests/test_simulation.py), generate_dataset(), _has_look_alikes(), calibrated(), dataset(), test_calibrated_scenario_matches_bcb_numbers(), test_collector_payouts_and_cashout_are_alternatives(), test_collector_payouts_empties_the_collector() (+23 more)

### Community 12 - "generate_network"
Cohesion: 0.06
Nodes (25): explorer_page(), model_scores(), network(), network_title(), roles_with_victims(), with_roles(), `all_model_scores` (função), Classes e funções (+17 more)

### Community 13 - "draw_graph"
Cohesion: 0.12
Nodes (14): Funções internas, `graph_html` (função), `pixfraud.visualization`, Quem usa este módulo, `save_graph` (função), `to_html` (função), draw_graph(), _format_amount() (+6 more)

### Community 14 - "time"
Cohesion: 0.06
Nodes (33): Intervalo de confiança (IC 95%), Teste de Wilcoxon pareado, main(), compare_with_reference(), main(), synthetic_statistics(), main(), main() (+25 more)

### Community 15 - "autoencoder.py"
Cohesion: 0.25
Nodes (5): `autoencoder` (função), Classes e funções, `pixfraud.models.unsupervised.neural.autoencoder`, Quem usa este módulo, autoencoder()

### Community 16 - "network.py"
Cohesion: 0.06
Nodes (32): Classes e funções, `compare_network_models` (função), `component_summary` (função), `degree_sequence` (função), `fit_power_law` (função), Funções internas, `giant_component` (função), `pixfraud.network` (+24 more)

### Community 17 - "communities.py"
Cohesion: 0.32
Nodes (3): `core_numbers` (função), K-núcleo (core number), core_numbers()

### Community 18 - "main"
Cohesion: 0.13
Nodes (9): _convergence(), _draws(), main(), _one_seed(), _paired_needs(), _plot(), _run(), _seeds_for_power() (+1 more)

### Community 19 - "simulacao"
Cohesion: 0.05
Nodes (40): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+32 more)

### Community 20 - "buscar.py"
Cohesion: 0.11
Nodes (10): buscar_codigo(), buscar_notas(), _carregar_exportador(), _casa(), codigo_citado(), grafo_velho(), _lista(), main() (+2 more)

### Community 21 - "out_of_fold_scores"
Cohesion: 0.15
Nodes (9): Classes e funções, `known_fraud_out_of_fold` (função), `out_of_fold_scores` (função), `pixfraud.models.supervised.cross_validation`, Quem usa este módulo, `pixfraud.models.supervised`, Quem usa este módulo, known_fraud_out_of_fold() (+1 more)

### Community 22 - "Classes e funções"
Cohesion: 0.11
Nodes (16): Classes e funções, `draw_graph` (função), `explain_account` (função), `format_ci` (função), `format_number` (função), `model_label` (função), `plot_differences` (função), `plot_model_intervals` (função) (+8 more)

### Community 23 - "mapa-da-pesquisa.md"
Cohesion: 0.12
Nodes (9): Guia do explorador, Parâmetros dos experimentos, Diretórios, Cronograma, Mapa da pesquisa, Trilha de estudos, Convenções, Notebooks da pesquisa (+1 more)

### Community 24 - "_plot_roles"
Cohesion: 0.22
Nodes (3): categorical_variables(), _plot_roles(), summarize()

### Community 25 - "test_temporal.py"
Cohesion: 0.07
Nodes (27): Classes e funções, `dwell_time` (função), Funções internas, `pixfraud.temporal`, Quem usa este módulo, `temporal_features` (função), `temporal_reachability` (função), `temporal_trail` (função) (+19 more)

### Community 26 - "communities.py"
Cohesion: 0.18
Nodes (10): `densest_subgraph` (função), `peeling_scores` (função), `undirected_simple` (função), 10. Modelos integrados em 29/09 (implementados, ainda sem resultados), _densest(), densest_subgraph(), _fraudar_weighted(), _peel() (+2 more)

### Community 27 - "simulacao"
Cohesion: 0.05
Nodes (39): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+31 more)

### Community 28 - "detect_communities"
Cohesion: 0.22
Nodes (8): [`test_communities.py`](../../tests/test_communities.py), test_communities_split_the_cliques(), test_densest_subgraph_finds_planted_clique(), test_fraudar_finds_rings_one_after_another(), test_oddball_flags_star(), test_participation_and_cores(), test_structural_features_columns(), two_cliques()

### Community 30 - "test_patterns.py"
Cohesion: 0.12
Nodes (13): `flow_layout` (função), `plot_heat_graph` (função), [`test_patterns.py`](../../tests/test_patterns.py), chain(), flow_layout(), reorder(), plot_heat_graph(), test_chain_loses_fee_at_each_hop() (+5 more)

### Community 31 - "simulation.py"
Cohesion: 0.08
Nodes (8): main(), main(), _plot_critical_difference(), 3. Modelos, 4. Avaliação, main(), Ferramentas, Mapa dos scripts

### Community 32 - "cenarios.yaml"
Cohesion: 0.15
Nodes (12): base, sem_atalhos, fraud_hours, p_new_fraud_account, sem_horario, fraud_hours, sem_idade, p_new_fraud_account (+4 more)

### Community 33 - "Módulos"
Cohesion: 0.05
Nodes (35): `average_precision` (função), `choose` (função), `chosen_params` (função), Classes e funções, `model_scores` (função), `pixfraud.tuning.search`, Quem usa este módulo, `score_candidates` (função) (+27 more)

### Community 34 - "patterns.py"
Cohesion: 0.09
Nodes (28): `load_amlworld_patterns` (função), `chain` (função), Classes e funções, `cycle` (função), `fan_in` (função), `fan_out` (função), `fraud_nodes` (função), `inject` (função) (+20 more)

### Community 35 - "Plano de testes estatísticos"
Cohesion: 0.22
Nodes (9): Como os testes aparecem nas figuras, Documentação, Funções em [`stats.py`](../src/pixfraud/stats.py), Implementação, Kruskal-Wallis ou Friedman?, Plano de testes estatísticos, Referências, Regras gerais (+1 more)

### Community 36 - "label_spreading"
Cohesion: 0.10
Nodes (12): Classes e funções, `label_spreading` (função), `pixfraud.models.semi_supervised.label_spreading`, Quem usa este módulo, `pixfraud.models.semi_supervised`, Quem usa este módulo, [`test_gnn_direcionada.py`](../../tests/test_gnn_direcionada.py), label_spreading() (+4 more)

### Community 37 - "build_features"
Cohesion: 0.07
Nodes (27): `build_features` (função), Classes e funções, `graph_features` (função), `pixfraud.features`, Quem usa este módulo, `tabular_features` (função), Coeficiente de agrupamento (clustering), Grau (in_degree, out_degree) (+19 more)

### Community 38 - "build_graph"
Cohesion: 0.08
Nodes (20): `adjacency_matrix` (função), `build_graph` (função), Classes e funções, `describe` (função), `graph_from_csv` (função), `graph_from_edges` (função), `money_trail` (função), `pixfraud.graph` (+12 more)

### Community 39 - "test_experiment.py"
Cohesion: 0.21
Nodes (14): [`test_experiment.py`](../../tests/test_experiment.py), _planted(), test_comparisons_use_known_feature_sets(), test_feature_ablation_finds_the_informative_feature(), test_known_fraud_scores_learn_from_a_few_known(), test_load_scenarios_rejects_unknown_parameter(), test_repository_scenarios_are_valid(), test_run_seeds_can_run_only_some_detectors() (+6 more)

### Community 40 - "stats.py"
Cohesion: 0.08
Nodes (18): Classes raras (desbalanceamento), Conta laranja (conta de passagem), DBSCAN e k-distance, Detecção conformal (p-valor por conta), Isolation Forest, K-Means, KNN (k vizinhos mais próximos), Local Outlier Factor (LOF) (+10 more)

### Community 41 - "gerar_ilustracoes.py"
Cohesion: 0.20
Nodes (7): _animacao(), quadro(), _dataset_pequeno(), _legenda(), main(), _padroes(), _rede_exemplo()

### Community 43 - "supervised/__init__.py"
Cohesion: 0.17
Nodes (7): Classes e funções, `gradient_boosting_scores` (função), `make_gradient_boosting` (função), `pixfraud.models.supervised.trees.gradient_boosting`, Quem usa este módulo, gradient_boosting_scores(), make_gradient_boosting()

### Community 44 - "Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning"
Cohesion: 0.20
Nodes (10): 1. Objetivos do Projeto, 2. Procedimentos Metodológicos, 3. Cronograma, 4. Referências Bibliográficas, Cursos e materiais complementares, Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning, Introdução, Objetivo Geral (+2 more)

### Community 45 - "Cola: teoria dos grafos × NetworkX"
Cohesion: 0.40
Nodes (4): Armadilhas comuns, Cola: teoria dos grafos × NetworkX, Comandos, Glossário

### Community 46 - "test_bcb.py"
Cohesion: 0.11
Nodes (13): Classes e funções, `fetch` (função), `pixfraud.bcb`, Quem usa este módulo, [`test_bcb.py`](../../tests/test_bcb.py), fetch(), _http(), _Resposta (+5 more)

### Community 47 - "Explorador interativo"
Cohesion: 0.67
Nodes (3): As abas, Escolher a rede, Explorador interativo

### Community 48 - "Modelos usados na pesquisa (e outros que caberiam)"
Cohesion: 0.18
Nodes (11): 1. Preparação dos atributos, 2. [Isolation Forest](glossario/isolation-forest.md) (não supervisionado), 3. [DBSCAN](glossario/dbscan-e-k-distance.md) (não supervisionado), 4. [Local Outlier Factor — LOF](glossario/lof.md) (não supervisionado), 5. Louvain e OddBall (dentro dos atributos), 6. [PageRank](glossario/pagerank.md) personalizado, para "[culpa por associação](glossario/propagacao-de-risco.md)" (semi-supervisionado), 7. [Random Forest](glossario/random-forest.md), como teto (supervisionado), 9. [Redes neurais para grafos](glossario/redes-neurais-para-grafos.md) (GNN) (+3 more)

### Community 49 - "_stage_evaluation"
Cohesion: 0.15
Nodes (9): `plot_normality` (função), `plot_test_statistic` (função), _grid(), _stage_data(), _stage_evaluation(), _stage_exploration(), _stage_models(), plot_normality() (+1 more)

### Community 50 - "Detection"
Cohesion: 0.08
Nodes (9): `detection` (função), `top_fraction` (função), Detection, detection(), prepare_matrix(), top_fraction(), Modelos, kmeans() (+1 more)

### Community 51 - "testes.md"
Cohesion: 0.19
Nodes (7): `app/explorador.py`, `pixfraud.anomaly`, Quem usa este módulo, `pixfraud`, Quem usa este módulo, [`investigar_falsos_positivos.py`](../../scripts/05_interpretacao/investigar_falsos_positivos.py), `scripts/05_interpretacao/`

### Community 52 - "busca_hiperparametros.yaml"
Cohesion: 0.29
Nodes (6): knn, method, local_outlier_factor, pca, components, weighted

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
Cohesion: 0.07
Nodes (24): app_note(), build_notes(), _cli_options(), _definition_block(), _definitions(), directories_note(), _first_line(), _front() (+16 more)

### Community 57 - "unsupervised/__init__.py"
Cohesion: 0.17
Nodes (5): Classes e funções, `node2vec_embedding` (função), `node2vec_isolation_forest` (função), node2vec_embedding(), node2vec_isolation_forest()

### Community 58 - "main"
Cohesion: 0.19
Nodes (6): _append_to_saved(), _evaluate(), main(), _plot_effects(), _plot_metric(), _summarize()

### Community 59 - "explorer.py"
Cohesion: 0.21
Nodes (6): Funções internas, `pixfraud.explorer`, Quem usa este módulo, community_layout(), _free_spot(), _place_center()

### Community 60 - "dbscan"
Cohesion: 0.33
Nodes (5): Classes e funções, `dbscan` (função), `pixfraud.models.unsupervised.proximity.dbscan`, Quem usa este módulo, dbscan()

### Community 61 - "pixfraud.models.semi_supervised.md"
Cohesion: 0.29
Nodes (4): Classes e funções, `pixfraud.models.semi_supervised.personalized_pagerank`, `propagate_risk` (função), Quem usa este módulo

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
Cohesion: 0.20
Nodes (10): gradient_boosting, learning_rate, max_leaf_nodes, max, min, valores, inteiro, max (+2 more)

### Community 68 - "aleatorio"
Cohesion: 0.12
Nodes (16): aleatorio, amount_mu, calendar, estrutura_aleatoria, fraud_amount_shift, fraud_hours, laundering_typologies, merchant_amount_mu (+8 more)

### Community 69 - "null_model_test"
Cohesion: 0.15
Nodes (11): `null_model_test` (função), `null_model_tests` (função), [`auditar_papeis.py`](../../scripts/01_dados/auditar_papeis.py), [`baixar_dados_bcb.py`](../../scripts/01_dados/baixar_dados_bcb.py), [`gerar_dataset.py`](../../scripts/01_dados/gerar_dataset.py), [`importar_dataset.py`](../../scripts/01_dados/importar_dataset.py), `scripts/01_dados/`, [`validar_realismo.py`](../../scripts/01_dados/validar_realismo.py) (+3 more)

### Community 70 - "json"
Cohesion: 0.05
Nodes (19): como_json(), main(), _cor_da_nota(), _grafo_de_notas(), _grafo_do_codigo(), _grupos_do_obsidian(), main(), _pasta() (+11 more)

### Community 71 - "`pixfraud.stats`"
Cohesion: 0.16
Nodes (10): `bootstrap_metric` (função), `contingency_test` (função), Funções internas, `paired_comparison` (função), `pixfraud.stats`, Quem usa este módulo, Bootstrap, bootstrap_metric() (+2 more)

### Community 72 - "modelos"
Cohesion: 0.12
Nodes (16): contamination, contamination, method, n_neighbors, n_neighbors, modelos, ecod, knn (+8 more)

### Community 73 - "evaluate"
Cohesion: 0.12
Nodes (15): Classes e funções, `evaluate` (função), `pixfraud.evaluation`, Quem usa este módulo, `ranking_metrics` (função), `recall_by_group` (função), Average precision (AP), Precision@k (+7 more)

### Community 74 - "explorador.py"
Cohesion: 0.17
Nodes (4): br(), brl(), roll_dice(), use_shortcut()

### Community 75 - "_fraud_ring"
Cohesion: 0.16
Nodes (7): _collector_payouts(), _fraud_ring(), _hops(), _later(), _launder(), _pick_person(), _recruit()

### Community 76 - "random_forest_known_fraud_scores"
Cohesion: 0.22
Nodes (6): `known_fraud_scores` (função), [`avaliar_gnn_rotulos.py`](../../scripts/04_avaliacao/avaliar_gnn_rotulos.py), 11. GNN com poucos rótulos: a vantagem da GraphSAGE não sobrevive, known_fraud_scores(), random_forest_known_fraud_scores(), random_forest_scores()

### Community 77 - "Classes e funções"
Cohesion: 0.14
Nodes (10): `community_summary` (função), `egonet_features` (função), `oddball_scores` (função), `structural_features` (função), Egonet e OddBall, community_summary(), egonet_features(), oddball_scores() (+2 more)

### Community 78 - "Instruções para agentes"
Cohesion: 0.25
Nodes (8): Ao editar notas, Autoria, Como se orientar, Código, Git, Instruções para agentes, Norma de escrita: explícito sem ser cansativo, Regra principal: LGPD no contexto do Pix

### Community 79 - "Resultados"
Cohesion: 0.12
Nodes (17): 10. Redes neurais para grafos (GNN), 12. Quantas sementes bastam? A AP média com 10, 100, 500 e 1000, 13. Tipo de rede, passeios aleatórios, cosseno e a coletora que esvazia o dinheiro, 14. Cuidados na interpretação, 15. Conclusão parcial, 16. Próximos passos, 1. Cenário base: o tabular parece bastar, 2. Cenários de dificuldade: a vantagem do tabular vinha dos atalhos do gerador (+9 more)

### Community 80 - "compare_groups"
Cohesion: 0.20
Nodes (8): `compare_groups` (função), `effect_size_label` (função), Delta de Cliff ($\delta$), Teste de Mann-Whitney, Testes por etapa, compare_groups(), effect_size_label(), pattern_tests()

### Community 81 - "Glossário"
Cohesion: 0.40
Nodes (5): Avaliação e estatística, Detecção, Glossário, Pix e dados, Teoria dos grafos

### Community 82 - "dunn_posthoc"
Cohesion: 0.18
Nodes (11): `dunn_posthoc` (função), `kruskal_groups` (função), [`analisar_tipo_de_rede.py`](../../scripts/02_exploracao/analisar_tipo_de_rede.py), [`criar_grafo.py`](../../scripts/02_exploracao/criar_grafo.py), [`inferencia_atributos.py`](../../scripts/02_exploracao/inferencia_atributos.py), `scripts/02_exploracao/`, [`visualizar_rede.py`](../../scripts/02_exploracao/visualizar_rede.py), Teste de Kruskal-Wallis (+3 more)

### Community 83 - "load_dataset"
Cohesion: 0.09
Nodes (13): _accounts_table(), _after_activity(), _amounts(), _camouflage_transactions(), _contestations(), _day_weights(), _look_alike_transactions(), _merchant_popularity() (+5 more)

### Community 84 - "exportar_grafo_de_notas.py"
Cohesion: 0.32
Nodes (3): _filtros_do_cofre(), grafo_de_notas(), notas_do_cofre()

### Community 85 - "detect_communities"
Cohesion: 0.16
Nodes (12): Classes e funções, `detect_communities` (função), `fraudar_blocks` (função), `fraudar_scores` (função), Funções internas, `participation_coefficient` (função), `pixfraud.communities`, Quem usa este módulo (+4 more)

### Community 86 - "A rede Pix dentro do cofre"
Cohesion: 0.50
Nodes (4): A rede Pix dentro do cofre, Como gerar outros recortes, Figuras estáticas, Rede inteira, interativa

### Community 87 - "ecod.py"
Cohesion: 0.19
Nodes (5): Classes e funções, `ecod` (função), `pixfraud.models.unsupervised.statistical.ecod`, Quem usa este módulo, ecod()

### Community 88 - "test_graph_models.py"
Cohesion: 0.20
Nodes (10): [`test_graph_models.py`](../../tests/test_graph_models.py), sparse_graph_with_block(), test_densest_subgraph_still_finds_the_block(), test_fraudar_detector_marks_the_block(), test_graph_detectors_run_on_a_generated_dataset(), test_node2vec_embedding_handles_isolated_accounts(), test_node2vec_embedding_is_reproducible(), test_node2vec_isolation_forest_returns_one_score_per_account() (+2 more)

### Community 89 - "min_samples_leaf"
Cohesion: 0.31
Nodes (9): min_samples_leaf, inteiro, max, min, valores, random_forest, max_depth, max_features (+1 more)

### Community 90 - "make_random_forest"
Cohesion: 0.25
Nodes (7): Classes e funções, `make_random_forest` (função), `pixfraud.models.supervised.trees.random_forest`, Quem usa este módulo, `random_forest_known_fraud_scores` (função), `random_forest_scores` (função), make_random_forest()

### Community 92 - "`scripts/04_avaliacao/`"
Cohesion: 0.22
Nodes (9): [`avaliar_atributos.py`](../../scripts/04_avaliacao/avaliar_atributos.py), [`avaliar_cenarios.py`](../../scripts/04_avaliacao/avaliar_cenarios.py), [`avaliar_deteccao_online.py`](../../scripts/04_avaliacao/avaliar_deteccao_online.py), [`avaliar_externo.py`](../../scripts/04_avaliacao/avaliar_externo.py), [`avaliar_gnn.py`](../../scripts/04_avaliacao/avaliar_gnn.py), [`avaliar_propagacao.py`](../../scripts/04_avaliacao/avaliar_propagacao.py), [`avaliar_robustez.py`](../../scripts/04_avaliacao/avaliar_robustez.py), [`avaliar_sementes.py`](../../scripts/04_avaliacao/avaliar_sementes.py) (+1 more)

### Community 93 - "fraudar_scores"
Cohesion: 0.39
Nodes (6): [`avaliar_fraudar.py`](../../scripts/04_avaliacao/avaliar_fraudar.py), FRAUDAR, 8. [FRAUDAR](glossario/fraudar.md) (não supervisionado, só estrutura), fraudar_blocks(), fraudar_scores(), test_fraudar_scores_ignore_a_block_that_is_most_of_the_network()

### Community 94 - "Classes e funções"
Cohesion: 0.25
Nodes (6): Classes e funções, `cliffs_delta` (função), `epsilon_squared_label` (função), `summarize_runs` (função), cliffs_delta(), epsilon_squared_label()

### Community 95 - "friedman_models"
Cohesion: 0.29
Nodes (5): `friedman_models` (função), `plot_critical_difference` (função), Teste de Friedman e diferença crítica de Nemenyi, friedman_models(), plot_critical_difference()

### Community 96 - "experiment.py"
Cohesion: 0.04
Nodes (32): `all_model_scores` (função), Classes e funções, `feature_ablation` (função), `load_experiment_config` (função), `load_scenarios` (função), `prepare` (função), `Prepared` (classe), `run_detectors` (função) (+24 more)

### Community 97 - "`pixfraud.models.unsupervised.neural.dominant`"
Cohesion: 0.50
Nodes (4): Classes e funções, `dominant_scores` (função), `pixfraud.models.unsupervised.neural.dominant`, Quem usa este módulo

### Community 98 - "dimensions"
Cohesion: 0.18
Nodes (11): inteiro, max, min, valores, node2vec_if, dimensions, window, inteiro (+3 more)

### Community 99 - "isolation_forest"
Cohesion: 0.20
Nodes (10): isolation_forest, max_features, max_samples, n_estimators, max, min, valores, max (+2 more)

### Community 100 - "gnn.py"
Cohesion: 0.06
Nodes (24): `pixfraud.gnn`, Quem usa este módulo, Classes e funções, `pixfraud.models.supervised.neural.graphsage_directed`, Quem usa este módulo, `fit_sage` (função), `GraphSAGE` (classe), `pixfraud.models.supervised.neural.graphsage` (+16 more)

### Community 101 - "SimulationConfig"
Cohesion: 0.09
Nodes (18): [`test_features.py`](../../tests/test_features.py), [`test_flow.py`](../../tests/test_flow.py), [`test_online.py`](../../tests/test_online.py), [`test_pipeline.py`](../../tests/test_pipeline.py), Testes, Grafo direcionado ponderado, build_graph(), _chain_slots() (+10 more)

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

### Community 112 - "test_evaluation.py"
Cohesion: 0.39
Nodes (6): [`test_evaluation.py`](../../tests/test_evaluation.py), test_formatters_use_decimal_comma(), test_plot_value_matrix(), test_ranking_metrics(), test_recall_by_group(), test_standard_result_figures()

### Community 113 - "alpha"
Cohesion: 0.22
Nodes (9): max, min, valores, autoencoder, alpha, bottleneck, max, min (+1 more)

### Community 114 - "quadrilhas_realistas"
Cohesion: 0.22
Nodes (9): quadrilhas_realistas, collector_cashout, fraud_hours, laundering_typologies, n_rings, p_contested, p_new_fraud_account, p_recruited_mule (+1 more)

### Community 115 - "Documentar"
Cohesion: 0.29
Nodes (7): 1. Veja o que mudou, 2. Escreva só onde a mudança chega, 3. Confira cada número, 4. Regenere o que é gerado, 5. Teste e só então faça o commit, 6. Conte o que fez, Documentar

### Community 117 - "pca"
Cohesion: 0.33
Nodes (5): Classes e funções, `pca` (função), `pixfraud.models.unsupervised.statistical.pca`, Quem usa este módulo, pca()

### Community 118 - "plot_value_matrix"
Cohesion: 0.10
Nodes (7): `plot_value_matrix` (função), _plot_ablation(), _plot_ceiling(), _plot(), _plot(), _plot(), plot_value_matrix()

### Community 119 - "holm_correction"
Cohesion: 0.29
Nodes (4): `holm_correction` (função), Correção de Holm, holm_correction(), _precision_at_k()

### Community 120 - "Notas da pesquisa no Obsidian"
Cohesion: 0.15
Nodes (12): A skill `/documentar`, Abrir, Busca única nos dois grafos, Cores do grafo, por tipo de nota, Grafo de conhecimento do código (Graphify), Notas da pesquisa no Obsidian, Para agentes e ferramentas de IA, Plugins da comunidade (opcionais) (+4 more)

### Community 124 - "`scripts/ferramentas/`"
Cohesion: 0.25
Nodes (8): [`buscar.py`](../../scripts/ferramentas/buscar.py), [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py), [`exportar_grafo_de_notas.py`](../../scripts/ferramentas/exportar_grafo_de_notas.py), [`gerar_ilustracoes.py`](../../scripts/ferramentas/gerar_ilustracoes.py), [`gerar_relatorio.py`](../../scripts/ferramentas/gerar_relatorio.py), [`ilustrar_grafos_de_conhecimento.py`](../../scripts/ferramentas/ilustrar_grafos_de_conhecimento.py), [`ilustrar_testes.py`](../../scripts/ferramentas/ilustrar_testes.py), `scripts/ferramentas/`

### Community 125 - "test_explorer.py"
Cohesion: 0.39
Nodes (5): [`test_explorer.py`](../../tests/test_explorer.py), test_community_layout_keeps_groups_apart(), test_payload_and_page(), test_ring_accounts_are_drawn_in_the_center(), test_several_risk_models_go_to_the_model_picker()

### Community 126 - "knn"
Cohesion: 0.50
Nodes (4): Classes e funções, `knn` (função), `pixfraud.models.unsupervised.proximity.knn`, Quem usa este módulo

### Community 127 - "_plot"
Cohesion: 0.29
Nodes (3): `model_color` (função), _plot(), model_color()

### Community 128 - "autoencoder"
Cohesion: 0.33
Nodes (6): alpha, bottleneck, contamination, max_iter, seed, autoencoder

### Community 129 - "isolation_forest"
Cohesion: 0.33
Nodes (6): contamination, max_features, max_samples, n_estimators, seed, isolation_forest

### Community 130 - "Configurações"
Cohesion: 0.67
Nodes (3): Configurações, Criar um cenário, Mudar um parâmetro

### Community 131 - "cycles_through"
Cohesion: 0.08
Nodes (18): `cycles_through` (função), Funções internas, `parallel_paths` (função), `pattern_members` (função), `pixfraud.patterns`, Quem usa este módulo, `pattern_tests` (função), Como foi testado (+10 more)

### Community 132 - "one_class_svm"
Cohesion: 0.33
Nodes (6): one_class_svm, gamma, max_exact, n_components, nu, seed

### Community 133 - "mapa-dos-testes.md"
Cohesion: 0.33
Nodes (4): Escrevendo um teste novo, O que cada arquivo testa, Testes, Mapa dos testes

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

### Community 141 - "test_online.py"
Cohesion: 0.38
Nodes (4): _recovered(), test_blocked_mule_keeps_money_that_arrives_later(), test_recovered_amount(), _tx()

### Community 145 - "min_samples"
Cohesion: 0.33
Nodes (6): dbscan, min_samples, inteiro, max, min, valores

### Community 146 - "n_neighbors"
Cohesion: 0.53
Nodes (6): n_neighbors, n_neighbors, inteiro, max, min, valores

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
Cohesion: 0.50
Nodes (4): Classes e funções, `kmeans` (função), `pixfraud.models.unsupervised.proximity.kmeans`, Quem usa este módulo

### Community 153 - "`scripts/03_modelos/`"
Cohesion: 0.50
Nodes (4): [`avaliar_modelos.py`](../../scripts/03_modelos/avaliar_modelos.py), [`otimizar_hiperparametros.py`](../../scripts/03_modelos/otimizar_hiperparametros.py), [`rodar_experimento.py`](../../scripts/03_modelos/rodar_experimento.py), `scripts/03_modelos/`

### Community 154 - "Documentação da pesquisa"
Cohesion: 0.50
Nodes (4): A pesquisa, Anotações, Documentação da pesquisa, Documentação do código e dos dados

### Community 155 - "Revisão bibliográfica"
Cohesion: 0.50
Nodes (4): Como fichar uma leitura, Fichamentos, Revisão bibliográfica, Sugestões de leitura

### Community 156 - "Mapa do código"
Cohesion: 0.67
Nodes (3): App e testes, Mapa do código, Scripts

### Community 157 - "`pixfraud.experiment`"
Cohesion: 0.67
Nodes (3): Funções internas, `pixfraud.experiment`, Quem usa este módulo

## Knowledge Gaps
- **1 isolated node(s):** `pixfraud`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1204 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `modelos` connect `modelos` to `autoencoder`, `isolation_forest`, `one_class_svm`, `dbscan`, `gradient_boosting`, `kmeans`, `random_forest`, `experimento_otimizado.yaml`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `generate_dataset()` (e.g. with ``draw_structure` (função)` and ``generate_dataset` (função)`) actually correct?**
  _`generate_dataset()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pixfraud` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `audit_roles` be split into smaller, more focused modules?**
  _Cohesion score 0.08374384236453201 - nodes in this community are weakly interconnected._
- **Why does `simulacao` connect `simulacao` to `experimento_otimizado.yaml`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Should `modelos` be split into smaller, more focused modules?**
  _Cohesion score 0.043478260869565216 - nodes in this community are weakly interconnected._
- **Why does `modelos` connect `modelos` to `stats.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._