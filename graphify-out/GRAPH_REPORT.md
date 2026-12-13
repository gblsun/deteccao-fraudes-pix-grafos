# Graph Report - deteccao-fraudes-pix-grafos  (2026-12-13)

## Corpus Check
- 299 files · ~186,449 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 3, .bib 1)

## Summary
- 3028 nodes · 7724 edges · 175 communities (152 shown, 23 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 924 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f2f840ac`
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
- gerar_historico.py
- conformal.py
- test_simulation.py
- generate_network
- draw_graph
- prepare
- model_label
- network.py
- Histórico de mudanças
- main
- simulacao
- buscar.py
- out_of_fold_scores
- test_evaluation.py
- experimento.yaml
- communities.py
- test_temporal.py
- gnn.py
- simulacao
- fraudar_scores
- pixfraud
- flow_layout
- simulation.py
- cenarios.yaml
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
- burst_features
- Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning
- Cola: teoria dos grafos × NetworkX
- test_bcb.py
- sage_supervised_scores
- Modelos usados na pesquisa (e outros que caberiam)
- _stage_evaluation
- Detection
- testes.md
- supervised_scores
- graphsage_directed.py
- Fluxo da pesquisa
- _one_network
- ast
- node2vec_embedding
- subprocess
- detect_communities
- kmeans
- generate_dataset
- Módulos
- Modelos
- calibrado
- max_leaf_nodes
- _profile
- Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning
- aleatorio
- propagate_risk
- reproduzir_tudo.py
- _fraud_ring
- modelos
- evaluate
- explorador.py
- load_amlworld_patterns
- load_dataset
- Classes e funções
- Instruções para agentes
- Resultados
- main
- Glossário
- numpy
- DataFrame
- exportar_grafo_de_notas.py
- detect_communities
- A rede Pix dentro do cofre
- prepare_matrix
- test_graph_models.py
- pixfraud/README.md
- draw_graph
- _grafo_de_notas
- `scripts/04_avaliacao/`
- is_company
- Módulos
- min_samples_leaf
- Classes e funções
- dominant_scores
- dimensions
- isolation_forest
- Classes e funções
- plot_risk_heatmap
- n_clusters
- pandas
- json
- test_gnn.py
- negativos_dificeis
- test_tuning.py
- gerar_relatorio.py
- Mapa
- Testes
- fraudar
- Testes de hipótese por padrão de fraude (H8)
- alpha
- quadrilhas_realistas
- test_network.py
- local_outlier_factor
- pca
- plot_value_matrix
- run_resumable
- _plot_degrees
- _over_time
- GraphSAGE
- pixfraud.models.md
- `scripts/ferramentas/`
- knn
- load_dataset
- _plot
- autoencoder
- isolation_forest
- test_online.py
- cycles_through
- one_class_svm
- pattern_positions
- test_bursts.py
- dbscan
- gradient_boosting
- kmeans
- random_forest
- experimento_otimizado.yaml
- Próximos passos
- guia-do-explorador.md
- scripts.raiz.md
- Prepared
- busca_hiperparametros.yaml
- coletor_ativo
- repasse_lento
- gamma
- realista
- com_inativos
- core_numbers
- `scripts/03_modelos/`
- Documentação da pesquisa
- Revisão bibliográfica
- test_exploration.py
- _metrics
- roles_with_victims
- generate_network
- `pixfraud.models.supervised.trees`
- one_class_svm.py
- `scripts/01_dados/`
- Estudos: teoria dos grafos aplicada a fraudes no Pix
- pixfraud.models.supervised.md
- bcb_reference
- _one_network
- codigo/README.md
- ring_in_sparse_network
- `pixfraud.models.supervised.neural`
- without_company_payments
- `pixfraud.models.unsupervised.isolation`
- scripts/README.md
- `pixfraud.models.unsupervised.neural`
- _salary_days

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
10. `with_overrides()` - 35 edges

## Surprising Connections (you probably didn't know these)
- ``is_company` (função)` --references--> `is_company()`  [INFERRED]
  docs/codigo/pixfraud.account_type.md → src/pixfraud/account_type.py
- ``without_company_payments` (função)` --references--> `without_company_payments()`  [INFERRED]
  docs/codigo/pixfraud.account_type.md → src/pixfraud/account_type.py
- ``model_scores` (função)` --references--> `Prepared`  [INFERRED]
  docs/codigo/pixfraud.tuning.search.md → src/pixfraud/experiment.py
- ``load_experiment_config` (função)` --references--> `load_experiment_config()`  [INFERRED]
  docs/codigo/pixfraud.experiment.md → src/pixfraud/experiment.py
- ``prepare` (função)` --references--> `prepare()`  [INFERRED]
  docs/codigo/pixfraud.experiment.md → src/pixfraud/experiment.py

## Import Cycles
- 4-file cycle: `src/pixfraud/models/__init__.py -> src/pixfraud/models/unsupervised/__init__.py -> src/pixfraud/models/unsupervised/neural/__init__.py -> src/pixfraud/models/unsupervised/neural/dominant.py -> src/pixfraud/models/__init__.py`

## Communities (175 total, 23 thin omitted)

### Community 0 - "audit_roles"
Cohesion: 0.10
Nodes (20): `audit_roles` (função), Classes e funções, `draw_structure` (função), Funções internas, `generate_dataset` (função), `load_config` (função), `pixfraud.simulation`, Quem usa este módulo (+12 more)

### Community 1 - "modelos"
Cohesion: 0.04
Nodes (46): contamination, max_iter, seed, eps, eps_quantile, max_exact, min_samples, contamination (+38 more)

### Community 2 - "test_scripts.py"
Cohesion: 0.15
Nodes (36): [`test_scripts.py`](../../tests/test_scripts.py), save_dataset(), _check_metadata(), _require_torch(), _run(), test_auditar_papeis(), test_avaliar_atributos(), test_avaliar_cenarios() (+28 more)

### Community 3 - "networkx"
Cohesion: 0.10
Nodes (23): `blocking_accounts` (função), `blocking_cut` (função), Classes e funções, Funções internas, `max_money_flow` (função), `pixfraud.flow`, Quem usa este módulo, `relevant_accounts` (função) (+15 more)

### Community 4 - "Testes"
Cohesion: 0.13
Nodes (13): `checkpoint_flags` (função), Classes e funções, `exposure_times` (função), `first_flags` (função), `pixfraud.online`, Quem usa este módulo, `recovered_amount` (função), `relevant_checkpoints` (função) (+5 more)

### Community 5 - "explorer.py"
Cohesion: 0.10
Nodes (20): Classes e funções, `community_layout` (função), `explorer_payload` (função), Funções internas, `network_explorer_html` (função), `pixfraud.explorer`, Quem usa este módulo, `save_network_explorer` (função) (+12 more)

### Community 6 - "external.py"
Cohesion: 0.13
Nodes (11): `pattern_accounts` (função), main(), _account(), _accounts_table(), _amlworld_chunk(), load_amlworld(), load_paysim(), _parties() (+3 more)

### Community 7 - "test_docs.py"
Cohesion: 0.08
Nodes (24): [`test_docs.py`](../../tests/test_docs.py), A skill `/documentar`, Abrir, Busca única nos dois grafos, Cores do grafo, por tipo de nota, Grafo de conhecimento do código (Graphify), Notas da pesquisa no Obsidian, Para agentes e ferramentas de IA (+16 more)

### Community 8 - "_plot_models"
Cohesion: 0.25
Nodes (3): _chance_table(), _plot_comparisons(), _plot_models()

### Community 9 - "gerar_historico.py"
Cohesion: 0.15
Nodes (9): build_history(), days_of(), describe_files(), is_shallow(), kind_of(), main(), read_commits(), render_day() (+1 more)

### Community 10 - "conformal.py"
Cohesion: 0.11
Nodes (20): `benjamini_hochberg` (função), `calibration_needed` (função), Classes e funções, `conformal_pvalues` (função), `false_discovery` (função), Funções internas, `pixfraud.conformal`, Quem usa este módulo (+12 more)

### Community 11 - "test_simulation.py"
Cohesion: 0.12
Nodes (29): [`test_simulation.py`](../../tests/test_simulation.py), test_propagate_risk_reaches_ring_members(), test_walks_from_victims_end_at_collectors(), test_activity_clock(), test_calibrated_scenario_matches_bcb_numbers(), test_collector_payouts_and_cashout_are_alternatives(), test_collector_payouts_empties_the_collector(), test_collectors_cash_out_to_a_merchant() (+21 more)

### Community 12 - "generate_network"
Cohesion: 0.15
Nodes (12): `all_model_scores` (função), Classes e funções, `network_summary` (função), `picker_entries` (função), `pixfraud.exploration`, Quem usa este módulo, `rank_models` (função), `top_k_outcome` (função) (+4 more)

### Community 13 - "draw_graph"
Cohesion: 0.22
Nodes (6): `graph_html` (função), `save_graph` (função), graph_html(), save_graph(), _serializable(), to_html()

### Community 14 - "prepare"
Cohesion: 0.05
Nodes (43): Intervalo de confiança (IC 95%), main(), compare_with_reference(), main(), synthetic_statistics(), main(), main(), _evaluate() (+35 more)

### Community 15 - "model_label"
Cohesion: 0.06
Nodes (12): `model_label` (função), _bars(), _plot(), _plot(), _legit_group(), _plot_changes(), _plot_queue(), _shares() (+4 more)

### Community 16 - "network.py"
Cohesion: 0.10
Nodes (20): Classes e funções, `compare_network_models` (função), `component_summary` (função), `degree_sequence` (função), `fit_power_law` (função), Funções internas, `giant_component` (função), `pixfraud.network` (+12 more)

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
Nodes (24): Classes e funções, `known_fraud_out_of_fold` (função), `out_of_fold_scores` (função), `pixfraud.models.supervised.cross_validation`, Quem usa este módulo, Classes e funções, `gradient_boosting_scores` (função), `make_gradient_boosting` (função) (+16 more)

### Community 22 - "test_evaluation.py"
Cohesion: 0.14
Nodes (14): `format_ci` (função), `format_number` (função), `plot_differences` (função), `plot_model_intervals` (função), [`test_evaluation.py`](../../tests/test_evaluation.py), format_ci(), format_number(), plot_differences() (+6 more)

### Community 23 - "experimento.yaml"
Cohesion: 0.20
Nodes (7): atributos, betweenness_k, seed, Configurações, Criar um cenário, Mudar um parâmetro, Parâmetros dos experimentos

### Community 24 - "communities.py"
Cohesion: 0.18
Nodes (9): `densest_subgraph` (função), `peeling_scores` (função), `undirected_simple` (função), _densest(), densest_subgraph(), _fraudar_weighted(), _peel(), peeling_scores() (+1 more)

### Community 25 - "test_temporal.py"
Cohesion: 0.08
Nodes (27): Classes e funções, `dwell_time` (função), Funções internas, `pixfraud.temporal`, Quem usa este módulo, `temporal_features` (função), `temporal_reachability` (função), `temporal_trail` (função) (+19 more)

### Community 26 - "gnn.py"
Cohesion: 0.13
Nodes (9): `adjacency` (função), `available` (função), Classes e funções, `pixfraud.models.torch_utils`, Quem usa este módulo, `require_torch` (função), adjacency(), available() (+1 more)

### Community 27 - "simulacao"
Cohesion: 0.05
Nodes (39): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+31 more)

### Community 28 - "fraudar_scores"
Cohesion: 0.27
Nodes (9): Funções internas, `pixfraud.communities`, Quem usa este módulo, [`avaliar_fraudar.py`](../../scripts/04_avaliacao/avaliar_fraudar.py), FRAUDAR, 8. [FRAUDAR](glossario/fraudar.md) (não supervisionado, só estrutura), fraudar_blocks(), fraudar_scores() (+1 more)

### Community 30 - "flow_layout"
Cohesion: 0.33
Nodes (3): `flow_layout` (função), flow_layout(), reorder()

### Community 31 - "simulation.py"
Cohesion: 0.07
Nodes (6): main(), main(), 2. Exploração, 3. Modelos, 4. Avaliação, 5. Interpretação

### Community 32 - "cenarios.yaml"
Cohesion: 0.15
Nodes (12): base, sem_atalhos, fraud_hours, p_new_fraud_account, sem_horario, fraud_hours, sem_idade, p_new_fraud_account (+4 more)

### Community 33 - "tuning/__init__.py"
Cohesion: 0.05
Nodes (34): `average_precision` (função), `choose` (função), `chosen_params` (função), Classes e funções, `model_scores` (função), `pixfraud.tuning.search`, Quem usa este módulo, `score_candidates` (função) (+26 more)

### Community 34 - "patterns.py"
Cohesion: 0.08
Nodes (32): `load_amlworld_patterns` (função), `chain` (função), Classes e funções, `cycle` (função), `fan_in` (função), `fan_out` (função), `fraud_nodes` (função), `inject` (função) (+24 more)

### Community 35 - "Plano de testes estatísticos"
Cohesion: 0.22
Nodes (9): Como os testes aparecem nas figuras, Documentação, Funções em [`stats.py`](../src/pixfraud/stats.py), Implementação, Kruskal-Wallis ou Friedman?, Plano de testes estatísticos, Referências, Regras gerais (+1 more)

### Community 36 - "label_spreading"
Cohesion: 0.18
Nodes (6): Classes e funções, `label_spreading` (função), `pixfraud.models.semi_supervised.label_spreading`, Quem usa este módulo, [`avaliar_propagacao.py`](../../scripts/04_avaliacao/avaliar_propagacao.py), label_spreading()

### Community 37 - "build_features"
Cohesion: 0.14
Nodes (13): `build_features` (função), Classes e funções, `graph_features` (função), `pixfraud.features`, Quem usa este módulo, `tabular_features` (função), Coeficiente de agrupamento (clustering), Grau (in_degree, out_degree) (+5 more)

### Community 38 - "build_graph"
Cohesion: 0.06
Nodes (34): `adjacency_matrix` (função), `build_graph` (função), Classes e funções, `describe` (função), `graph_from_csv` (função), `graph_from_edges` (função), `money_trail` (função), `pixfraud.graph` (+26 more)

### Community 39 - "test_experiment.py"
Cohesion: 0.17
Nodes (16): [`test_experiment.py`](../../tests/test_experiment.py), run_seeds(), _planted(), _square(), test_comparisons_use_known_feature_sets(), test_feature_ablation_finds_the_informative_feature(), test_known_fraud_scores_learn_from_a_few_known(), test_load_scenarios_rejects_unknown_parameter() (+8 more)

### Community 40 - "stats.py"
Cohesion: 0.09
Nodes (17): Classes raras (desbalanceamento), Conta laranja (conta de passagem), DBSCAN e k-distance, Detecção conformal (p-valor por conta), Isolation Forest, K-Means, KNN (k vizinhos mais próximos), Local Outlier Factor (LOF) (+9 more)

### Community 41 - "gerar_ilustracoes.py"
Cohesion: 0.23
Nodes (6): _animacao(), quadro(), _legenda(), main(), _padroes(), _rede_exemplo()

### Community 43 - "burst_features"
Cohesion: 0.15
Nodes (9): `burst_features` (função), `burst_table` (função), Classes e funções, `group_features` (função), `pixfraud.bursts`, Quem usa este módulo, burst_features(), burst_table() (+1 more)

### Community 44 - "Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning"
Cohesion: 0.20
Nodes (10): 1. Objetivos do Projeto, 2. Procedimentos Metodológicos, 3. Cronograma, 4. Referências Bibliográficas, Cursos e materiais complementares, Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning, Introdução, Objetivo Geral (+2 more)

### Community 45 - "Cola: teoria dos grafos × NetworkX"
Cohesion: 0.40
Nodes (4): Armadilhas comuns, Cola: teoria dos grafos × NetworkX, Comandos, Glossário

### Community 46 - "test_bcb.py"
Cohesion: 0.25
Nodes (8): [`test_bcb.py`](../../tests/test_bcb.py), _http(), _Resposta, _servidor(), urlopen(), test_desiste_depois_das_tentativas(), test_nao_tenta_de_novo_em_erro_definitivo(), test_tenta_de_novo_em_504_e_falha_de_conexao()

### Community 47 - "sage_supervised_scores"
Cohesion: 0.14
Nodes (11): `pixfraud.gnn`, Quem usa este módulo, Classes e funções, `fit_sage` (função), `pixfraud.models.supervised.neural.graphsage`, Quem usa este módulo, `sage_known_fraud_scores` (função), `sage_supervised_scores` (função) (+3 more)

### Community 48 - "Modelos usados na pesquisa (e outros que caberiam)"
Cohesion: 0.18
Nodes (11): 10. Modelos integrados em 29/09 (implementados, ainda sem resultados), 1. Preparação dos atributos, 2. [Isolation Forest](glossario/isolation-forest.md) (não supervisionado), 3. [DBSCAN](glossario/dbscan-e-k-distance.md) (não supervisionado), 4. [Local Outlier Factor — LOF](glossario/lof.md) (não supervisionado), 5. Louvain e OddBall (dentro dos atributos), 6. [PageRank](glossario/pagerank.md) personalizado, para "[culpa por associação](glossario/propagacao-de-risco.md)" (semi-supervisionado), 7. [Random Forest](glossario/random-forest.md), como teto (supervisionado) (+3 more)

### Community 49 - "_stage_evaluation"
Cohesion: 0.14
Nodes (9): _grid(), main(), _stage_data(), _stage_evaluation(), _stage_exploration(), _stage_models(), plot_heat_graph(), plot_normality() (+1 more)

### Community 50 - "Detection"
Cohesion: 0.12
Nodes (4): `detection` (função), Detection, detection(), Modelos

### Community 51 - "testes.md"
Cohesion: 0.17
Nodes (7): `app/explorador.py`, `pixfraud.anomaly`, Quem usa este módulo, `pixfraud.models`, Quem usa este módulo, `pixfraud`, Quem usa este módulo

### Community 52 - "supervised_scores"
Cohesion: 0.14
Nodes (9): `feature_ablation` (função), `run_detectors` (função), `supervised_scores` (função), Random Forest (como teto supervisionado), Validação cruzada estratificada, all_model_scores(), feature_ablation(), run_detectors() (+1 more)

### Community 53 - "graphsage_directed.py"
Cohesion: 0.15
Nodes (8): Classes e funções, `directed_sage` (função), `graphsage_scores` (função), `pixfraud.models.supervised.neural.graphsage_directed`, Quem usa este módulo, directed_sage(), __init__(), graphsage_scores()

### Community 54 - "Fluxo da pesquisa"
Cohesion: 0.33
Nodes (6): A ordem das etapas, As pastas seguem as etapas, Como está hoje × o ideal, Fluxo da pesquisa, Mapa mental, Por que esta ordem

### Community 55 - "_one_network"
Cohesion: 0.16
Nodes (10): Classes e funções, `is_company` (função), `pixfraud.account_type`, Quem usa este módulo, `rank_within_type` (função), `standardize_within_type` (função), `without_company_payments` (função), _one_network() (+2 more)

### Community 56 - "ast"
Cohesion: 0.07
Nodes (24): app_note(), build_notes(), _cli_options(), _definition_block(), _definitions(), directories_note(), _first_line(), _front() (+16 more)

### Community 57 - "node2vec_embedding"
Cohesion: 0.17
Nodes (9): Classes e funções, `node2vec_embedding` (função), `node2vec_isolation_forest` (função), `pixfraud.models.unsupervised.graph.node2vec`, Quem usa este módulo, `pixfraud.models.unsupervised.graph`, Quem usa este módulo, node2vec_embedding() (+1 more)

### Community 58 - "subprocess"
Cohesion: 0.20
Nodes (6): [`test_historico.py`](../../tests/test_historico.py), _commit(), repo(), test_history_lists_each_day_with_what_was_created_and_changed(), test_kind_of_file(), test_saved_history_matches_the_commits()

### Community 59 - "detect_communities"
Cohesion: 0.15
Nodes (9): `detect_communities` (função), `participation_coefficient` (função), `structural_features` (função), Coeficiente de participação, Comunidades e modularidade (Louvain), detect_communities(), participation_coefficient(), _power_law_score() (+1 more)

### Community 60 - "kmeans"
Cohesion: 0.12
Nodes (14): App e testes, Mapa do código, Pacote `pixfraud`, Scripts, Classes e funções, `dbscan` (função), `pixfraud.models.unsupervised.proximity.dbscan`, Quem usa este módulo (+6 more)

### Community 61 - "generate_dataset"
Cohesion: 0.11
Nodes (14): _dataset_pequeno(), _chain_slots(), generate_dataset(), _has_look_alikes(), SimulationConfig, app(), data(), prepared() (+6 more)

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
Cohesion: 0.20
Nodes (10): gradient_boosting, learning_rate, max_leaf_nodes, max, min, valores, inteiro, max (+2 more)

### Community 67 - "Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning"
Cohesion: 0.14
Nodes (14): Atributos, Como começar, Como o dinheiro se move, Dados, Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning, Estrutura, Grafos de conhecimento: Obsidian e Graphify, Graphify: o mapa do código (+6 more)

### Community 68 - "aleatorio"
Cohesion: 0.12
Nodes (16): aleatorio, amount_mu, calendar, estrutura_aleatoria, fraud_amount_shift, fraud_hours, laundering_typologies, merchant_amount_mu (+8 more)

### Community 69 - "propagate_risk"
Cohesion: 0.15
Nodes (7): Classes e funções, `pixfraud.models.semi_supervised.personalized_pagerank`, `propagate_risk` (função), Quem usa este módulo, `pixfraud.models.semi_supervised`, Quem usa este módulo, propagate_risk()

### Community 70 - "reproduzir_tudo.py"
Cohesion: 0.13
Nodes (9): abrir(), anotar(), formatar(), gnn_disponivel(), graphify(), main(), para_abrir(), plano() (+1 more)

### Community 71 - "_fraud_ring"
Cohesion: 0.14
Nodes (8): _after_activity(), _collector_payouts(), _fraud_ring(), _hops(), _later(), _launder(), _pick_person(), _recruit()

### Community 72 - "modelos"
Cohesion: 0.12
Nodes (16): contamination, contamination, method, n_neighbors, n_neighbors, modelos, ecod, knn (+8 more)

### Community 73 - "evaluate"
Cohesion: 0.15
Nodes (11): Classes e funções, `evaluate` (função), `pixfraud.evaluation`, Quem usa este módulo, `ranking_metrics` (função), `recall_by_group` (função), Average precision (AP), Precision@k (+3 more)

### Community 74 - "explorador.py"
Cohesion: 0.17
Nodes (4): br(), brl(), roll_dice(), use_shortcut()

### Community 75 - "load_amlworld_patterns"
Cohesion: 0.23
Nodes (9): [`test_external.py`](../../tests/test_external.py), _account_id(), load_amlworld_patterns(), test_amlworld_payment_formats(), test_load_amlworld(), test_load_amlworld_patterns(), test_load_paysim(), test_pattern_positions() (+1 more)

### Community 76 - "load_dataset"
Cohesion: 0.24
Nodes (4): explorer_page(), model_scores(), network(), network_title()

### Community 77 - "Classes e funções"
Cohesion: 0.18
Nodes (10): Classes e funções, `community_summary` (função), `egonet_features` (função), `fraudar_blocks` (função), `fraudar_scores` (função), `oddball_scores` (função), Egonet e OddBall, community_summary() (+2 more)

### Community 78 - "Instruções para agentes"
Cohesion: 0.12
Nodes (15): Ao editar notas, Autoria, Como se orientar, Código, Git, Instruções para agentes, Norma de escrita: explícito sem ser cansativo, Regra principal: LGPD no contexto do Pix (+7 more)

### Community 79 - "Resultados"
Cohesion: 0.12
Nodes (17): 10. Redes neurais para grafos (GNN), 12. Quantas sementes bastam? A AP média com 10, 100, 500 e 1000, 13. Tipo de rede, passeios aleatórios, cosseno e a coletora que esvazia o dinheiro, 14. Cuidados na interpretação, 15. Conclusão parcial, 16. Próximos passos, 1. Cenário base: o tabular parece bastar, 2. Cenários de dificuldade: a vantagem do tabular vinha dos atalhos do gerador (+9 more)

### Community 80 - "main"
Cohesion: 0.21
Nodes (5): _kept(), main(), _marks(), _models(), _plot()

### Community 81 - "Glossário"
Cohesion: 0.40
Nodes (5): Avaliação e estatística, Detecção, Glossário, Pix e dados, Teoria dos grafos

### Community 82 - "numpy"
Cohesion: 0.04
Nodes (73): `bootstrap_metric` (função), Classes e funções, `cliffs_delta` (função), `compare_groups` (função), `compare_runs` (função), `contingency_test` (função), `dunn_posthoc` (função), `effect_size_label` (função) (+65 more)

### Community 83 - "DataFrame"
Cohesion: 0.12
Nodes (11): _accounts_table(), _amounts(), _camouflage_transactions(), _contestations(), _day_weights(), _front_companies(), _look_alike_transactions(), _merchant_popularity() (+3 more)

### Community 84 - "exportar_grafo_de_notas.py"
Cohesion: 0.20
Nodes (5): como_json(), _filtros_do_cofre(), grafo_de_notas(), main(), notas_do_cofre()

### Community 85 - "detect_communities"
Cohesion: 0.22
Nodes (8): [`test_communities.py`](../../tests/test_communities.py), test_communities_split_the_cliques(), test_densest_subgraph_finds_planted_clique(), test_fraudar_finds_rings_one_after_another(), test_oddball_flags_star(), test_participation_and_cores(), test_structural_features_columns(), two_cliques()

### Community 86 - "A rede Pix dentro do cofre"
Cohesion: 0.50
Nodes (4): A rede Pix dentro do cofre, Como gerar outros recortes, Figuras estáticas, Rede inteira, interativa

### Community 87 - "prepare_matrix"
Cohesion: 0.07
Nodes (18): Classes e funções, `Detection` (classe), `pixfraud.models.base`, `prepare_matrix` (função), Quem usa este módulo, `top_fraction` (função), `autoencoder` (função), Classes e funções (+10 more)

### Community 88 - "test_graph_models.py"
Cohesion: 0.20
Nodes (10): [`test_graph_models.py`](../../tests/test_graph_models.py), sparse_graph_with_block(), test_densest_subgraph_still_finds_the_block(), test_fraudar_detector_marks_the_block(), test_graph_detectors_run_on_a_generated_dataset(), test_node2vec_embedding_handles_isolated_accounts(), test_node2vec_embedding_is_reproducible(), test_node2vec_isolation_forest_returns_one_score_per_account() (+2 more)

### Community 89 - "pixfraud/README.md"
Cohesion: 0.11
Nodes (8): Diretórios, Cronograma, Mapa da pesquisa, Trilha de estudos, Convenções, Notebooks da pesquisa, Mapa dos notebooks, Mapa dos testes

### Community 90 - "draw_graph"
Cohesion: 0.22
Nodes (5): `draw_graph` (função), draw_graph(), _format_amount(), _layout(), _node_colors()

### Community 91 - "_grafo_de_notas"
Cohesion: 0.15
Nodes (8): _cor_da_nota(), _grafo_de_notas(), _grafo_do_codigo(), _grupos_do_obsidian(), main(), _pasta(), _rotulo(), Ferramentas

### Community 92 - "`scripts/04_avaliacao/`"
Cohesion: 0.13
Nodes (14): `known_fraud_scores` (função), [`avaliar_atributos.py`](../../scripts/04_avaliacao/avaliar_atributos.py), [`avaliar_cenarios.py`](../../scripts/04_avaliacao/avaliar_cenarios.py), [`avaliar_conformal.py`](../../scripts/04_avaliacao/avaliar_conformal.py), [`avaliar_deteccao_online.py`](../../scripts/04_avaliacao/avaliar_deteccao_online.py), [`avaliar_externo.py`](../../scripts/04_avaliacao/avaliar_externo.py), [`avaliar_gnn.py`](../../scripts/04_avaliacao/avaliar_gnn.py), [`avaliar_gnn_rotulos.py`](../../scripts/04_avaliacao/avaliar_gnn_rotulos.py) (+6 more)

### Community 93 - "is_company"
Cohesion: 0.31
Nodes (6): [`test_account_type.py`](../../tests/test_account_type.py), is_company(), test_is_company_follows_the_given_order(), test_rank_within_type_ignores_the_other_type(), test_standardize_within_type_centers_each_type(), test_without_company_payments()

### Community 94 - "Módulos"
Cohesion: 0.18
Nodes (9): Classes e funções, `fetch` (função), `pixfraud.bcb`, Quem usa este módulo, fetch(), Como as peças se encaixam, Módulos, `pixfraud`: o código da pesquisa (+1 more)

### Community 95 - "min_samples_leaf"
Cohesion: 0.31
Nodes (9): min_samples_leaf, inteiro, max, min, valores, random_forest, max_depth, max_features (+1 more)

### Community 96 - "Classes e funções"
Cohesion: 0.13
Nodes (15): `all_model_scores` (função), Classes e funções, Funções internas, `load_experiment_config` (função), `load_scenarios` (função), `pixfraud.experiment`, `prepare` (função), Quem usa este módulo (+7 more)

### Community 97 - "dominant_scores"
Cohesion: 0.17
Nodes (7): Classes e funções, `dominant_scores` (função), `pixfraud.models.unsupervised.neural.dominant`, Quem usa este módulo, Redes neurais para grafos (GNN), 9. [Redes neurais para grafos](glossario/redes-neurais-para-grafos.md) (GNN), dominant_scores()

### Community 98 - "dimensions"
Cohesion: 0.18
Nodes (11): inteiro, max, min, valores, node2vec_if, dimensions, window, inteiro (+3 more)

### Community 99 - "isolation_forest"
Cohesion: 0.20
Nodes (10): isolation_forest, max_features, max_samples, n_estimators, max, min, valores, max (+2 more)

### Community 100 - "Classes e funções"
Cohesion: 0.22
Nodes (9): Classes e funções, Funções internas, `pixfraud.visualization`, `plot_heat_graph` (função), `plot_normality` (função), `plot_test_statistic` (função), `plot_value_matrix` (função), Quem usa este módulo (+1 more)

### Community 101 - "plot_risk_heatmap"
Cohesion: 0.25
Nodes (4): `explain_account` (função), `plot_risk_heatmap` (função), explain_account(), plot_risk_heatmap()

### Community 102 - "n_clusters"
Cohesion: 0.20
Nodes (10): kmeans, large_fraction, n_clusters, max, min, valores, inteiro, max (+2 more)

### Community 103 - "pandas"
Cohesion: 0.23
Nodes (15): [`test_anomaly.py`](../../tests/test_anomaly.py), blob_with_outlier(), test_autoencoder_is_reproducible_with_the_seed(), test_dbscan_falls_back_to_core_points_on_big_datasets(), test_dbscan_handles_mostly_identical_accounts(), test_detector_flags_outlier(), test_ecod_uses_both_tails(), test_evaluate_perfect_ranking() (+7 more)

### Community 104 - "json"
Cohesion: 0.31
Nodes (7): [`test_buscar.py`](../../tests/test_buscar.py), _cofre(), test_codigo_acha_pelo_nome_e_mostra_so_vizinhos_do_repositorio(), test_codigo_citado_conta_as_notas_que_apontam_para_cada_py(), test_normalizar_ignora_acentos_maiusculas_e_separadores(), test_notas_exigem_todos_os_termos_e_poem_o_titulo_na_frente(), test_termos_tiram_palavras_de_parada_mas_guardam_a_expressao()

### Community 105 - "test_gnn.py"
Cohesion: 0.36
Nodes (5): [`test_gnn.py`](../../tests/test_gnn.py), test_dominant_refuses_graphs_that_would_not_fit(), test_dominant_scores_are_aligned_and_flag_the_ring(), test_sage_finds_the_rest_of_the_ring_from_a_few_known(), test_sage_learns_the_ring_from_structure_alone()

### Community 106 - "negativos_dificeis"
Cohesion: 0.20
Nodes (10): negativos_dificeis, calendar, employees_per_merchant, fraud_hours, n_rings, p_fast_forwarder, p_new_fraud_account, p_organizer (+2 more)

### Community 107 - "test_tuning.py"
Cohesion: 0.29
Nodes (8): [`test_tuning.py`](../../tests/test_tuning.py), test_choose_keeps_the_current_config_on_a_tie(), test_every_grid_names_real_models_and_parameters(), test_expand_only_touches_parameters_whose_winner_is_at_an_edge(), test_grid_and_candidates_include_the_current_config_once(), test_old_modules_reexport_the_same_models(), test_param_goes_beyond_the_edge_with_the_same_step_and_stops_at_the_limit(), test_score_candidates_on_a_small_network()

### Community 109 - "Mapa"
Cohesion: 0.20
Nodes (10): 1. Dados, 2. Exploração, 3. Modelos, 4. Avaliação, 5. Interpretação, Ferramentas, Mapa, Pipeline (+2 more)

### Community 110 - "Testes"
Cohesion: 0.16
Nodes (10): [`test_app.py`](../../tests/test_app.py), [`test_gnn_direcionada.py`](../../tests/test_gnn_direcionada.py), [`test_pipeline.py`](../../tests/test_pipeline.py), Testes, test_app_runs_all_tabs_with_the_saved_dataset(), test_typed_seed_generates_a_new_network(), test_graphsage_beats_chance_and_covers_every_account(), test_graphsage_is_available() (+2 more)

### Community 111 - "fraudar"
Cohesion: 0.25
Nodes (7): `pixfraud.graph_models`, Quem usa este módulo, Classes e funções, `fraudar` (função), `pixfraud.models.unsupervised.graph.fraudar`, Quem usa este módulo, fraudar()

### Community 112 - "Testes de hipótese por padrão de fraude (H8)"
Cohesion: 0.50
Nodes (4): H8 fora do gerador: o AMLworld, Próximos passos, Resultados, Testes de hipótese por padrão de fraude (H8)

### Community 113 - "alpha"
Cohesion: 0.22
Nodes (9): max, min, valores, autoencoder, alpha, bottleneck, max, min (+1 more)

### Community 114 - "quadrilhas_realistas"
Cohesion: 0.22
Nodes (9): quadrilhas_realistas, collector_cashout, fraud_hours, laundering_typologies, n_rings, p_contested, p_new_fraud_account, p_recruited_mule (+1 more)

### Community 115 - "test_network.py"
Cohesion: 0.36
Nodes (7): [`test_network.py`](../../tests/test_network.py), test_barabasi_albert_is_more_heavy_tailed_than_erdos_renyi(), test_compare_network_models(), test_degree_sequence_counts_distinct_partners(), test_giant_component_weak_and_strong(), test_power_law_fit_recovers_exponent(), test_random_walk_follows_money_until_a_sink()

### Community 116 - "local_outlier_factor"
Cohesion: 0.25
Nodes (7): Classes e funções, `local_outlier_factor` (função), `pixfraud.models.unsupervised.proximity.local_outlier_factor`, Quem usa este módulo, `pixfraud.models.unsupervised.proximity`, Quem usa este módulo, local_outlier_factor()

### Community 117 - "pca"
Cohesion: 0.33
Nodes (5): Classes e funções, `pca` (função), `pixfraud.models.unsupervised.statistical.pca`, Quem usa este módulo, pca()

### Community 118 - "plot_value_matrix"
Cohesion: 0.05
Nodes (17): _plot_ablation(), _plot_ceiling(), _append_to_saved(), _evaluate(), main(), _plot_effects(), _plot_metric(), _summarize() (+9 more)

### Community 119 - "run_resumable"
Cohesion: 0.28
Nodes (5): _run_and_save(), run_resumable(), Escrevendo um teste novo, O que cada arquivo testa, Testes

### Community 120 - "_plot_degrees"
Cohesion: 0.16
Nodes (5): _ccdf(), _degree_graphs(), main(), _measure(), _plot_degrees()

### Community 121 - "_over_time"
Cohesion: 0.25
Nodes (4): _over_time(), _scores(), _whole_month(), detect()

### Community 124 - "`scripts/ferramentas/`"
Cohesion: 0.22
Nodes (9): [`buscar.py`](../../scripts/ferramentas/buscar.py), [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py), [`exportar_grafo_de_notas.py`](../../scripts/ferramentas/exportar_grafo_de_notas.py), [`gerar_historico.py`](../../scripts/ferramentas/gerar_historico.py), [`gerar_ilustracoes.py`](../../scripts/ferramentas/gerar_ilustracoes.py), [`gerar_relatorio.py`](../../scripts/ferramentas/gerar_relatorio.py), [`ilustrar_grafos_de_conhecimento.py`](../../scripts/ferramentas/ilustrar_grafos_de_conhecimento.py), [`ilustrar_testes.py`](../../scripts/ferramentas/ilustrar_testes.py) (+1 more)

### Community 125 - "knn"
Cohesion: 0.33
Nodes (5): Classes e funções, `knn` (função), `pixfraud.models.unsupervised.proximity.knn`, Quem usa este módulo, knn()

### Community 126 - "load_dataset"
Cohesion: 0.29
Nodes (4): `load_dataset` (função), _check_saved_dataset(), load_dataset(), test_contestation_column_survives_save_and_load()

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
Cohesion: 0.31
Nodes (7): [`test_online.py`](../../tests/test_online.py), _recovered(), test_blocked_mule_keeps_money_that_arrives_later(), test_exposure_and_first_flags(), test_recovered_amount(), test_relevant_checkpoints_skip_quiet_periods(), _tx()

### Community 131 - "cycles_through"
Cohesion: 0.07
Nodes (21): `cycles_through` (função), Funções internas, `parallel_paths` (função), `pattern_members` (função), `pixfraud.patterns`, Quem usa este módulo, `null_model_test` (função), `null_model_tests` (função) (+13 more)

### Community 132 - "one_class_svm"
Cohesion: 0.33
Nodes (6): one_class_svm, gamma, max_exact, n_components, nu, seed

### Community 133 - "pattern_positions"
Cohesion: 0.13
Nodes (14): Classes e funções, Funções internas, `load_amlworld` (função), `load_paysim` (função), `pattern_positions` (função), `pixfraud.external`, Quem usa este módulo, `time_windows` (função) (+6 more)

### Community 134 - "test_bursts.py"
Cohesion: 0.52
Nodes (5): [`test_bursts.py`](../../tests/test_bursts.py), test_burst_counts_distinct_and_new_payers(), test_burst_features_do_not_see_the_future(), test_group_features_by_hand(), _tx()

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

### Community 140 - "Próximos passos"
Cohesion: 0.29
Nodes (7): As 10 próximas atividades, em ordem, Dados, Feito desde a última atualização, Para a próxima reunião, Pesquisa, Próximos passos, Repositório

### Community 141 - "guia-do-explorador.md"
Cohesion: 0.33
Nodes (4): As abas, Escolher a rede, Explorador interativo, Guia do explorador

### Community 145 - "Prepared"
Cohesion: 0.33
Nodes (4): `Prepared` (classe), [`testes_por_padrao.py`](../../scripts/02_exploracao/testes_por_padrao.py), Prepared, all_model_scores()

### Community 146 - "busca_hiperparametros.yaml"
Cohesion: 0.13
Nodes (18): dbscan, min_samples, knn, method, n_neighbors, local_outlier_factor, n_neighbors, inteiro (+10 more)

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

### Community 152 - "core_numbers"
Cohesion: 0.40
Nodes (3): `core_numbers` (função), K-núcleo (core number), core_numbers()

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

### Community 161 - "one_class_svm.py"
Cohesion: 0.08
Nodes (14): Classes e funções, `one_class_svm` (função), `pixfraud.models.unsupervised.boundary.one_class_svm`, Quem usa este módulo, `pixfraud.models.unsupervised.boundary`, Quem usa este módulo, Classes e funções, `isolation_forest` (função) (+6 more)

### Community 162 - "`scripts/01_dados/`"
Cohesion: 0.33
Nodes (6): [`auditar_papeis.py`](../../scripts/01_dados/auditar_papeis.py), [`baixar_dados_bcb.py`](../../scripts/01_dados/baixar_dados_bcb.py), [`gerar_dataset.py`](../../scripts/01_dados/gerar_dataset.py), [`importar_dataset.py`](../../scripts/01_dados/importar_dataset.py), `scripts/01_dados/`, [`validar_realismo.py`](../../scripts/01_dados/validar_realismo.py)

### Community 163 - "Estudos: teoria dos grafos aplicada a fraudes no Pix"
Cohesion: 0.50
Nodes (4): Como usar, Dados de exemplo, Estudos: teoria dos grafos aplicada a fraudes no Pix, Roteiro

### Community 170 - "without_company_payments"
Cohesion: 0.22
Nodes (7): [`avaliar_fraude_pj.py`](../../scripts/05_interpretacao/avaliar_fraude_pj.py), [`investigar_calibrado.py`](../../scripts/05_interpretacao/investigar_calibrado.py), [`investigar_falsos_positivos.py`](../../scripts/05_interpretacao/investigar_falsos_positivos.py), [`investigar_salario.py`](../../scripts/05_interpretacao/investigar_salario.py), `scripts/05_interpretacao/`, _one_network(), without_company_payments()

## Knowledge Gaps
- **1 isolated node(s):** `pixfraud`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1331 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `generate_dataset()` connect `generate_dataset` to `audit_roles`, `test_scripts.py`, `networkx`, `test_simulation.py`, `prepare`, `generate_network`, `simulation.py`, `patterns.py`, `_one_network`, `without_company_payments`, `_stage_evaluation`, `_one_network`, `_fraud_ring`, `numpy`, `DataFrame`, `test_graph_models.py`, `Módulos`, `Classes e funções`, `pandas`, `test_tuning.py`, `Testes`, `_plot_degrees`, `_over_time`, `load_dataset`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `generate_dataset()` (e.g. with ``draw_structure` (função)` and ``generate_dataset` (função)`) actually correct?**
  _`generate_dataset()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pixfraud` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `audit_roles` be split into smaller, more focused modules?**
  _Cohesion score 0.09666666666666666 - nodes in this community are weakly interconnected._
- **Why does `Módulos` connect `Módulos` to `networkx`, `Testes`, `explorer.py`, `external.py`, `pattern_positions`, `conformal.py`, `generate_network`, `prepare`, `network.py`, `test_temporal.py`, `generate_network`, `tuning/__init__.py`, `patterns.py`, `build_features`, `build_graph`, `test_experiment.py`, `without_company_payments`, `burst_features`, `_stage_evaluation`, `Detection`, `supervised_scores`, `_one_network`, `detect_communities`, `generate_dataset`, `Módulos`, `propagate_risk`, `evaluate`, `load_amlworld_patterns`, `Classes e funções`, `numpy`, `draw_graph`, `plot_risk_heatmap`, `plot_value_matrix`, `run_resumable`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Should `modelos` be split into smaller, more focused modules?**
  _Cohesion score 0.043478260869565216 - nodes in this community are weakly interconnected._
- **Why does `modelos` connect `modelos` to `autoencoder`, `isolation_forest`, `one_class_svm`, `dbscan`, `gradient_boosting`, `kmeans`, `random_forest`, `experimento_otimizado.yaml`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._