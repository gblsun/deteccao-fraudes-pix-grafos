# Graph Report - deteccao-fraudes-pix-grafos  (2026-12-17)

## Corpus Check
- 306 files · ~201,831 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 3, .bib 1)

## Summary
- 3308 nodes · 8230 edges · 166 communities (141 shown, 25 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 1013 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1f4b408f`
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
- evaluate
- gerar_historico.py
- conformal.py
- test_simulation.py
- prepare
- Histórico de mudanças
- argparse
- _plot_queue
- network.py
- otimizar_hiperparametros.py
- _plot
- simulacao
- buscar.py
- structural_features
- testes.md
- atributos
- Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning
- _plot_models
- glossario.md
- simulacao
- _fraud_ring
- pixfraud
- generate_dataset
- numpy
- cenarios.yaml
- search_space.py
- patterns.py
- Plano de testes estatísticos
- label_spreading
- build_features
- draw_graph
- test_experiment.py
- burst_features
- unsupervised/__init__.py
- empresas_reais
- gnn.py
- Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning
- fraudar_scores
- test_bcb.py
- resultados.md
- dominant_scores
- model_label
- Detection
- documentar_codigo.py
- build_graph
- is_company
- Rodadas nos três ambientes
- _one_network
- build_notes
- cycles_through
- subprocess
- communities.py
- kmeans
- paired_comparison
- participation_coefficient
- Modelos
- calibrado
- max_leaf_nodes
- _profile
- pix_real
- aleatorio
- `pixfraud.stats`
- reproduzir_tudo.py
- modelos
- taxa_2x
- explorador.py
- guia-do-explorador.md
- gerar_ilustracoes.py
- test_temporal.py
- Instruções para agentes
- holm_correction
- taxa_4x
- Glossário
- pytest
- load_dataset
- exportar_grafo_de_notas.py
- detect_communities
- A rede Pix dentro do cofre
- networkx
- test_graph_models.py
- mapa-da-pesquisa.md
- Documentar
- run_export.py
- kruskal_groups
- aleatorio_empresas
- run_resumable
- _features
- seeded_models
- calibrado
- dimensions
- isolation_forest
- _plot
- Resultados
- n_clusters
- pandas
- json
- test_gnn.py
- negativos_dificeis
- pixfraud/README.md
- pixfraud.bcb.md
- Mapa
- test_gnn_direcionada.py
- `scripts/05_interpretacao/`
- gerar_relatorio.py
- alpha
- contingency_test
- Cola: teoria dos grafos × NetworkX
- isolation_forest
- load_dataset
- matplotlib_pyplot
- _over_time
- compare_with_reference
- _mean_percentile
- aleatorio
- compare_groups
- `scripts/ferramentas/`
- test_tuning.py
- `pixfraud.models.unsupervised.graph.fraudar`
- _plot_roles
- autoencoder
- isolation_forest
- local_outlier_factor
- pattern_tests
- one_class_svm
- _grafo_de_notas
- core_numbers
- dbscan
- gradient_boosting
- kmeans
- random_forest
- experimento_otimizado.yaml
- Configurações
- scripts.raiz.md
- roles_with_victims
- quadrilhas_realistas
- pca
- _known_frauds
- main
- _suffix
- null_model_tests
- n_neighbors
- Testes
- _scenarios
- Próximos passos
- Fluxo da pesquisa
- _plot_share
- busca_hiperparametros.yaml
- scripts/README.md
- _plot
- one_class_svm.py
- _plot
- _one_network
- `scripts/03_modelos/`
- Documentação da pesquisa
- codigo/README.md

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
- `7.1. Decidir conta por conta, com a taxa de alarmes falsos controlada` --references--> `calibration_needed()`  [INFERRED]
  docs/resultados.md → src/pixfraud/conformal.py
- ``model_scores` (função)` --references--> `Prepared`  [INFERRED]
  docs/codigo/pixfraud.tuning.search.md → src/pixfraud/experiment.py
- ``SimulationConfig` (classe)` --references--> `SimulationConfig`  [INFERRED]
  docs/codigo/pixfraud.simulation.md → src/pixfraud/simulation.py
- `Escrevendo um teste novo` --references--> `SimulationConfig`  [INFERRED]
  tests/mapa-dos-testes.md → src/pixfraud/simulation.py
- ``Detection` (classe)` --references--> `Detection`  [INFERRED]
  docs/codigo/pixfraud.models.base.md → src/pixfraud/models/base.py

## Import Cycles
- 4-file cycle: `src/pixfraud/models/__init__.py -> src/pixfraud/models/unsupervised/__init__.py -> src/pixfraud/models/unsupervised/neural/__init__.py -> src/pixfraud/models/unsupervised/neural/dominant.py -> src/pixfraud/models/__init__.py`

## Communities (166 total, 25 thin omitted)

### Community 0 - "audit_roles"
Cohesion: 0.09
Nodes (22): `audit_roles` (função), Classes e funções, `draw_structure` (função), Funções internas, `generate_dataset` (função), `load_config` (função), `load_dataset` (função), `pixfraud.simulation` (+14 more)

### Community 1 - "modelos"
Cohesion: 0.04
Nodes (46): contamination, max_iter, seed, eps, eps_quantile, max_exact, min_samples, contamination (+38 more)

### Community 2 - "test_scripts.py"
Cohesion: 0.15
Nodes (38): [`test_scripts.py`](../../tests/test_scripts.py), save_dataset(), _check_metadata(), _require_torch(), _run(), test_auditar_papeis(), test_avaliar_atributos(), test_avaliar_cenarios() (+30 more)

### Community 3 - "main"
Cohesion: 0.10
Nodes (22): `blocking_accounts` (função), `blocking_cut` (função), Classes e funções, Funções internas, `max_money_flow` (função), `pixfraud.flow`, Quem usa este módulo, `relevant_accounts` (função) (+14 more)

### Community 4 - "out_of_fold_scores"
Cohesion: 0.06
Nodes (25): Classes e funções, `known_fraud_out_of_fold` (função), `out_of_fold_scores` (função), `pixfraud.models.supervised.cross_validation`, Quem usa este módulo, `pixfraud.models.supervised`, Quem usa este módulo, Classes e funções (+17 more)

### Community 5 - "explorer.py"
Cohesion: 0.10
Nodes (20): Classes e funções, `community_layout` (função), `explorer_payload` (função), Funções internas, `network_explorer_html` (função), `pixfraud.explorer`, Quem usa este módulo, `save_network_explorer` (função) (+12 more)

### Community 6 - "external.py"
Cohesion: 0.07
Nodes (35): `amlworld_rates` (função), Classes e funções, Funções internas, `laundering_keys` (função), `load_amlworld` (função), `load_paysim` (função), `pattern_accounts` (função), `pattern_positions` (função) (+27 more)

### Community 7 - "test_docs.py"
Cohesion: 0.08
Nodes (24): [`test_docs.py`](../../tests/test_docs.py), A skill `/documentar`, Abrir, Busca única nos dois grafos, Cores do grafo, por tipo de nota, Grafo de conhecimento do código (Graphify), Notas da pesquisa no Obsidian, Para agentes e ferramentas de IA (+16 more)

### Community 8 - "evaluate"
Cohesion: 0.10
Nodes (17): Classes e funções, `evaluate` (função), `pixfraud.evaluation`, Quem usa este módulo, `ranking_metrics` (função), `recall_by_group` (função), Average precision (AP), Precision@k (+9 more)

### Community 9 - "gerar_historico.py"
Cohesion: 0.15
Nodes (9): build_history(), days_of(), describe_files(), is_shallow(), kind_of(), main(), read_commits(), render_day() (+1 more)

### Community 10 - "conformal.py"
Cohesion: 0.12
Nodes (19): `benjamini_hochberg` (função), `calibration_needed` (função), Classes e funções, `conformal_pvalues` (função), `false_discovery` (função), Funções internas, `pixfraud.conformal`, Quem usa este módulo (+11 more)

### Community 11 - "test_simulation.py"
Cohesion: 0.11
Nodes (27): [`test_simulation.py`](../../tests/test_simulation.py), _fingerprint(), test_activity_clock(), test_calibrated_scenario_matches_bcb_numbers(), test_collector_payouts_and_cashout_are_alternatives(), test_collector_payouts_off_by_default_keeps_dataset(), test_collectors_cash_out_to_a_merchant(), test_commercial_hours_also_apply_to_slow_forwards() (+19 more)

### Community 12 - "prepare"
Cohesion: 0.06
Nodes (29): explorer_page(), model_scores(), network(), network_title(), `Prepared` (classe), `all_model_scores` (função), Classes e funções, `generate_network` (função) (+21 more)

### Community 13 - "Histórico de mudanças"
Cohesion: 0.10
Nodes (20): 01/10/2026, 02/10/2026, 06/10/2026, 08/10/2026, 12/10/2026, 12/12/2026, 13/10/2026, 13/12/2026 (+12 more)

### Community 14 - "argparse"
Cohesion: 0.09
Nodes (35): main(), main(), main(), main(), main(), main(), main(), main() (+27 more)

### Community 15 - "_plot_queue"
Cohesion: 0.32
Nodes (3): _plot_changes(), _plot_queue(), _shares()

### Community 16 - "network.py"
Cohesion: 0.06
Nodes (31): Classes e funções, `compare_network_models` (função), `component_summary` (função), `degree_sequence` (função), `fit_power_law` (função), Funções internas, `giant_component` (função), `pixfraud.network` (+23 more)

### Community 17 - "otimizar_hiperparametros.py"
Cohesion: 0.13
Nodes (6): `process_pool` (função), main(), _score_star(), _write_config(), _run(), process_pool()

### Community 18 - "_plot"
Cohesion: 0.18
Nodes (5): _draws(), _one_seed(), _paired_needs(), _plot(), _seeds_for_power()

### Community 19 - "simulacao"
Cohesion: 0.05
Nodes (42): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+34 more)

### Community 20 - "buscar.py"
Cohesion: 0.13
Nodes (10): buscar_codigo(), buscar_notas(), _carregar_exportador(), _casa(), codigo_citado(), grafo_velho(), _lista(), main() (+2 more)

### Community 21 - "structural_features"
Cohesion: 0.15
Nodes (12): Classes e funções, `community_summary` (função), `densest_subgraph` (função), `egonet_features` (função), `fraudar_blocks` (função), `oddball_scores` (função), `structural_features` (função), Egonet e OddBall (+4 more)

### Community 22 - "testes.md"
Cohesion: 0.18
Nodes (7): `app/explorador.py`, `pixfraud.anomaly`, Quem usa este módulo, `pixfraud.models`, Quem usa este módulo, `pixfraud`, Quem usa este módulo

### Community 23 - "atributos"
Cohesion: 0.67
Nodes (3): atributos, betweenness_k, seed

### Community 24 - "Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning"
Cohesion: 0.13
Nodes (15): Atributos, Como começar, Como o dinheiro se move, Dados, Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning, Estrutura, Grafos de conhecimento: Obsidian e Graphify, Graphify: o mapa do código (+7 more)

### Community 25 - "_plot_models"
Cohesion: 0.15
Nodes (5): _chance_table(), _plot_comparisons(), _plot_critical_difference(), _plot_models(), 3. Modelos

### Community 26 - "glossario.md"
Cohesion: 0.14
Nodes (7): Classes raras (desbalanceamento), Intervalo de confiança (IC 95%), Otimização de hiperparâmetros, Pass-through (dinheiro que atravessa a conta), Glossário, ROC-AUC, Semente (aleatória)

### Community 27 - "simulacao"
Cohesion: 0.05
Nodes (39): simulacao, amount_mu, amount_sigma, calendar, camouflage_tx, cashout_delay_min, chain_length, collector_cashout (+31 more)

### Community 28 - "_fraud_ring"
Cohesion: 0.20
Nodes (6): _fraud_ring(), _hops(), _later(), _launder(), _pick_person(), _recruit()

### Community 30 - "generate_dataset"
Cohesion: 0.10
Nodes (16): _dataset_pequeno(), _chain_slots(), generate_dataset(), _has_look_alikes(), SimulationConfig, app(), data(), prepared() (+8 more)

### Community 31 - "numpy"
Cohesion: 0.08
Nodes (5): 2. Exploração, 4. Avaliação, 5. Interpretação, _after_activity(), _z_score()

### Community 32 - "cenarios.yaml"
Cohesion: 0.06
Nodes (33): base, coletor_ativo, collector_payouts, fraud_hours, n_rings, p_new_fraud_account, quiet_fraction, com_inativos (+25 more)

### Community 33 - "search_space.py"
Cohesion: 0.05
Nodes (34): `average_precision` (função), `choose` (função), `chosen_params` (função), Classes e funções, `model_scores` (função), `pixfraud.tuning.search`, Quem usa este módulo, `score_candidates` (função) (+26 more)

### Community 34 - "patterns.py"
Cohesion: 0.07
Nodes (36): `load_amlworld_patterns` (função), `chain` (função), Classes e funções, `cycle` (função), `fan_in` (função), `fan_out` (função), `fraud_nodes` (função), `inject` (função) (+28 more)

### Community 35 - "Plano de testes estatísticos"
Cohesion: 0.22
Nodes (9): Como os testes aparecem nas figuras, Documentação, Funções em [`stats.py`](../src/pixfraud/stats.py), Implementação, Kruskal-Wallis ou Friedman?, Plano de testes estatísticos, Referências, Regras gerais (+1 more)

### Community 36 - "label_spreading"
Cohesion: 0.07
Nodes (24): Classes e funções, `label_spreading` (função), `pixfraud.models.semi_supervised.label_spreading`, Quem usa este módulo, Classes e funções, `pixfraud.models.semi_supervised.personalized_pagerank`, `propagate_risk` (função), Quem usa este módulo (+16 more)

### Community 37 - "build_features"
Cohesion: 0.14
Nodes (13): `build_features` (função), Classes e funções, `graph_features` (função), `pixfraud.features`, Quem usa este módulo, `tabular_features` (função), Coeficiente de agrupamento (clustering), Grau (in_degree, out_degree) (+5 more)

### Community 38 - "draw_graph"
Cohesion: 0.07
Nodes (29): Classes e funções, `draw_graph` (função), `explain_account` (função), `flow_layout` (função), `format_ci` (função), Funções internas, `graph_html` (função), `pixfraud.visualization` (+21 more)

### Community 39 - "test_experiment.py"
Cohesion: 0.07
Nodes (30): `feature_ablation` (função), `known_fraud_scores` (função), `supervised_scores` (função), `compare_runs` (função), [`avaliar_gnn_rotulos.py`](../../scripts/04_avaliacao/avaliar_gnn_rotulos.py), [`test_experiment.py`](../../tests/test_experiment.py), Random Forest (como teto supervisionado), Validação cruzada estratificada (+22 more)

### Community 40 - "burst_features"
Cohesion: 0.10
Nodes (17): `burst_features` (função), `burst_table` (função), Classes e funções, `group_features` (função), `pixfraud.bursts`, Quem usa este módulo, [`test_bursts.py`](../../tests/test_bursts.py), _scores() (+9 more)

### Community 41 - "unsupervised/__init__.py"
Cohesion: 0.10
Nodes (10): `autoencoder` (função), Classes e funções, `pixfraud.models.unsupervised.neural.autoencoder`, Quem usa este módulo, Classes e funções, `ecod` (função), `pixfraud.models.unsupervised.statistical.ecod`, Quem usa este módulo (+2 more)

### Community 42 - "empresas_reais"
Cohesion: 0.09
Nodes (23): empresas_reais, amount_mu, calendar, collector_cashout, company_payout_mean, company_payouts_per_week, employees_per_merchant, fraud_amount_shift (+15 more)

### Community 43 - "gnn.py"
Cohesion: 0.05
Nodes (33): `pixfraud.gnn`, Quem usa este módulo, Classes e funções, Classes e funções, `directed_sage` (função), `graphsage_scores` (função), `pixfraud.models.supervised.neural.graphsage_directed`, Quem usa este módulo (+25 more)

### Community 44 - "Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning"
Cohesion: 0.20
Nodes (10): 1. Objetivos do Projeto, 2. Procedimentos Metodológicos, 3. Cronograma, 4. Referências Bibliográficas, Cursos e materiais complementares, Detecção de Fraudes em Transações PIX utilizando Teoria dos Grafos e Machine Learning, Introdução, Objetivo Geral (+2 more)

### Community 45 - "fraudar_scores"
Cohesion: 0.25
Nodes (9): `fraudar_scores` (função), Funções internas, `pixfraud.communities`, Quem usa este módulo, [`avaliar_fraudar.py`](../../scripts/04_avaliacao/avaliar_fraudar.py), FRAUDAR, 8. [FRAUDAR](glossario/fraudar.md) (não supervisionado, só estrutura), fraudar_blocks() (+1 more)

### Community 46 - "test_bcb.py"
Cohesion: 0.25
Nodes (8): [`test_bcb.py`](../../tests/test_bcb.py), _http(), _Resposta, _servidor(), urlopen(), test_desiste_depois_das_tentativas(), test_nao_tenta_de_novo_em_erro_definitivo(), test_tenta_de_novo_em_504_e_falha_de_conexao()

### Community 47 - "resultados.md"
Cohesion: 0.12
Nodes (11): Conta laranja (conta de passagem), DBSCAN e k-distance, Isolation Forest, K-Means, KNN (k vizinhos mais próximos), Local Outlier Factor (LOF), MED (Mecanismo Especial de Devolução), PCA (análise de componentes principais) (+3 more)

### Community 48 - "dominant_scores"
Cohesion: 0.09
Nodes (17): Classes e funções, `dominant_scores` (função), `pixfraud.models.unsupervised.neural.dominant`, Quem usa este módulo, Redes neurais para grafos (GNN), 1. Preparação dos atributos, 2. [Isolation Forest](glossario/isolation-forest.md) (não supervisionado), 3. [DBSCAN](glossario/dbscan-e-k-distance.md) (não supervisionado) (+9 more)

### Community 49 - "model_label"
Cohesion: 0.05
Nodes (24): `format_number` (função), `model_color` (função), `model_label` (função), `plot_differences` (função), `plot_model_intervals` (função), `plot_normality` (função), `plot_test_statistic` (função), _plot() (+16 more)

### Community 50 - "Detection"
Cohesion: 0.07
Nodes (16): `pixfraud.graph_models`, Quem usa este módulo, `detection` (função), Classes e funções, `node2vec_embedding` (função), `node2vec_isolation_forest` (função), `pixfraud.models.unsupervised.graph.node2vec`, Quem usa este módulo (+8 more)

### Community 51 - "documentar_codigo.py"
Cohesion: 0.13
Nodes (8): `pixfraud.models.supervised.neural`, Quem usa este módulo, `pixfraud.models.supervised.trees`, Quem usa este módulo, `pixfraud.models.unsupervised.neural`, Quem usa este módulo, `pixfraud.models.unsupervised.statistical`, Quem usa este módulo

### Community 52 - "build_graph"
Cohesion: 0.07
Nodes (25): `adjacency_matrix` (função), `build_graph` (função), Classes e funções, `describe` (função), `graph_from_csv` (função), `graph_from_edges` (função), `money_trail` (função), `pixfraud.graph` (+17 more)

### Community 53 - "is_company"
Cohesion: 0.31
Nodes (6): [`test_account_type.py`](../../tests/test_account_type.py), is_company(), test_is_company_follows_the_given_order(), test_rank_within_type_ignores_the_other_type(), test_standardize_within_type_centers_each_type(), test_without_company_payments()

### Community 54 - "Rodadas nos três ambientes"
Cohesion: 0.20
Nodes (10): A nuvem confirma a ordem dos modelos, Ambientes e tempos, Como refazer, Na taxa real de golpes, o grafo e o tempo seguram a detecção, O percentil por tipo muda o resultado sem rótulos, O que caiu e foi refeito, O que rodou, Rodadas nos três ambientes (+2 more)

### Community 55 - "_one_network"
Cohesion: 0.16
Nodes (11): Classes e funções, `is_company` (função), `pixfraud.account_type`, Quem usa este módulo, `rank_within_type` (função), `standardize_within_type` (função), `without_company_payments` (função), _one_network() (+3 more)

### Community 56 - "build_notes"
Cohesion: 0.07
Nodes (24): app_note(), build_notes(), _cli_options(), _definition_block(), _definitions(), directories_note(), _first_line(), _front() (+16 more)

### Community 57 - "cycles_through"
Cohesion: 0.07
Nodes (16): `cycles_through` (função), Funções internas, `pixfraud.patterns`, Quem usa este módulo, `windowed_parallel_paths` (função), _marks(), _null(), _references() (+8 more)

### Community 58 - "subprocess"
Cohesion: 0.17
Nodes (7): [`test_historico.py`](../../tests/test_historico.py), _git(), _commit(), repo(), test_history_lists_each_day_with_what_was_created_and_changed(), test_kind_of_file(), test_saved_history_matches_the_commits()

### Community 59 - "communities.py"
Cohesion: 0.18
Nodes (9): `peeling_scores` (função), `undirected_simple` (função), 10. Modelos integrados em 29/09 (implementados, ainda sem resultados), _densest(), densest_subgraph(), _fraudar_weighted(), _peel(), peeling_scores() (+1 more)

### Community 60 - "kmeans"
Cohesion: 0.08
Nodes (25): App e testes, Mapa do código, Pacote `pixfraud`, Scripts, Classes e funções, `Detection` (classe), `pixfraud.models.base`, `prepare_matrix` (função) (+17 more)

### Community 61 - "paired_comparison"
Cohesion: 0.22
Nodes (6): `bootstrap_metric` (função), `paired_comparison` (função), Bootstrap, Teste de Wilcoxon pareado, bootstrap_metric(), paired_comparison()

### Community 62 - "participation_coefficient"
Cohesion: 0.25
Nodes (4): `participation_coefficient` (função), Coeficiente de participação, participation_coefficient(), _power_law_score()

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
Cohesion: 0.12
Nodes (16): `friedman_models` (função), Funções internas, `permutation_test_metric` (função), `pixfraud.stats`, Quem usa este módulo, `topk_hypergeom` (função), `plot_critical_difference` (função), Teste de Friedman e diferença crítica de Nemenyi (+8 more)

### Community 70 - "reproduzir_tudo.py"
Cohesion: 0.13
Nodes (9): abrir(), anotar(), formatar(), gnn_disponivel(), graphify(), main(), para_abrir(), plano() (+1 more)

### Community 72 - "modelos"
Cohesion: 0.12
Nodes (16): contamination, contamination, method, n_neighbors, n_neighbors, modelos, ecod, knn (+8 more)

### Community 73 - "taxa_2x"
Cohesion: 0.09
Nodes (23): taxa_2x, amount_mu, calendar, collector_cashout, company_payout_mean, company_payouts_per_week, employees_per_merchant, fraud_amount_shift (+15 more)

### Community 74 - "explorador.py"
Cohesion: 0.10
Nodes (4): br(), brl(), roll_dice(), use_shortcut()

### Community 75 - "guia-do-explorador.md"
Cohesion: 0.29
Nodes (4): As abas, Escolher a rede, Explorador interativo, Guia do explorador

### Community 76 - "gerar_ilustracoes.py"
Cohesion: 0.23
Nodes (5): _animacao(), _legenda(), main(), _padroes(), _rede_exemplo()

### Community 77 - "test_temporal.py"
Cohesion: 0.05
Nodes (41): Classes e funções, `dwell_time` (função), Funções internas, `money_returns` (função), `pixfraud.temporal`, Quem usa este módulo, `strangers_then_out` (função), `temporal_features` (função) (+33 more)

### Community 78 - "Instruções para agentes"
Cohesion: 0.25
Nodes (8): Ao editar notas, Autoria, Como se orientar, Código, Git, Instruções para agentes, Norma de escrita: explícito sem ser cansativo, Regra principal: LGPD no contexto do Pix

### Community 79 - "holm_correction"
Cohesion: 0.29
Nodes (4): `holm_correction` (função), Correção de Holm, holm_correction(), _precision_at_k()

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
Cohesion: 0.09
Nodes (14): _accounts_table(), _amounts(), _camouflage_transactions(), _collector_payouts(), _company_payouts(), _contestations(), _day_weights(), _front_companies() (+6 more)

### Community 84 - "exportar_grafo_de_notas.py"
Cohesion: 0.20
Nodes (5): como_json(), _filtros_do_cofre(), grafo_de_notas(), main(), notas_do_cofre()

### Community 85 - "detect_communities"
Cohesion: 0.16
Nodes (12): `detect_communities` (função), [`test_communities.py`](../../tests/test_communities.py), Comunidades e modularidade (Louvain), detect_communities(), test_communities_split_the_cliques(), test_densest_subgraph_finds_planted_clique(), test_fraudar_finds_rings_one_after_another(), test_fraudar_scores_ignore_a_block_that_is_most_of_the_network() (+4 more)

### Community 86 - "A rede Pix dentro do cofre"
Cohesion: 0.50
Nodes (4): A rede Pix dentro do cofre, Como gerar outros recortes, Figuras estáticas, Rede inteira, interativa

### Community 87 - "networkx"
Cohesion: 0.07
Nodes (35): `bipartite_projection` (função), Classes e funções, `cosine_similarity` (função), `find_pattern` (função), Funções internas, `hubs_authorities` (função), `laundering_depth` (função), `longest_chain` (função) (+27 more)

### Community 88 - "test_graph_models.py"
Cohesion: 0.20
Nodes (10): [`test_graph_models.py`](../../tests/test_graph_models.py), sparse_graph_with_block(), test_densest_subgraph_still_finds_the_block(), test_fraudar_detector_marks_the_block(), test_graph_detectors_run_on_a_generated_dataset(), test_node2vec_embedding_handles_isolated_accounts(), test_node2vec_embedding_is_reproducible(), test_node2vec_isolation_forest_returns_one_score_per_account() (+2 more)

### Community 89 - "mapa-da-pesquisa.md"
Cohesion: 0.09
Nodes (17): Parâmetros dos experimentos, Diretórios, Cronograma, As hipóteses se confirmam?, O que cada veredito quer dizer, O que isso não prova, Quadro, Mapa da pesquisa (+9 more)

### Community 90 - "Documentar"
Cohesion: 0.29
Nodes (7): 1. Veja o que mudou, 2. Escreva só onde a mudança chega, 3. Confira cada número, 4. Regenere o que é gerado, 5. Teste e só então faça o commit, 6. Conte o que fez, Documentar

### Community 91 - "run_export.py"
Cohesion: 0.11
Nodes (8): Classes e funções, `environment` (função), `pixfraud.run_export`, Quem usa este módulo, `RunExport` (classe), _export(), environment(), RunExport

### Community 92 - "kruskal_groups"
Cohesion: 0.33
Nodes (3): `epsilon_squared_label` (função), epsilon_squared_label(), kruskal_groups()

### Community 93 - "aleatorio_empresas"
Cohesion: 0.10
Nodes (21): aleatorio_empresas, amount_mu, calendar, company_payout_mean, company_payouts_per_week, employees_per_merchant, estrutura_aleatoria, fraud_amount_shift (+13 more)

### Community 96 - "seeded_models"
Cohesion: 0.10
Nodes (18): `all_model_scores` (função), Classes e funções, Funções internas, `load_experiment_config` (função), `load_scenarios` (função), `pixfraud.experiment`, `prepare` (função), Quem usa este módulo (+10 more)

### Community 97 - "calibrado"
Cohesion: 0.10
Nodes (20): calibrado, amount_mu, calendar, collector_cashout, employees_per_merchant, fraud_amount_shift, fraud_hours, laundering_typologies (+12 more)

### Community 98 - "dimensions"
Cohesion: 0.18
Nodes (11): inteiro, max, min, valores, node2vec_if, dimensions, window, inteiro (+3 more)

### Community 99 - "isolation_forest"
Cohesion: 0.20
Nodes (10): isolation_forest, max_features, max_samples, n_estimators, max, min, valores, max (+2 more)

### Community 101 - "Resultados"
Cohesion: 0.10
Nodes (20): 10. Redes neurais para grafos (GNN), 12. Quantas sementes bastam? A AP média com 10, 100, 500 e 1000, 13. Tipo de rede, passeios aleatórios, cosseno e a coletora que esvazia o dinheiro, 14. Cuidados na interpretação, 15. Conclusão parcial, 16. Próximos passos, 1. Cenário base: o tabular parece bastar, 2. Cenários de dificuldade: a vantagem do tabular vinha dos atalhos do gerador (+12 more)

### Community 102 - "n_clusters"
Cohesion: 0.20
Nodes (10): kmeans, large_fraction, n_clusters, max, min, valores, inteiro, max (+2 more)

### Community 103 - "pandas"
Cohesion: 0.14
Nodes (20): [`test_anomaly.py`](../../tests/test_anomaly.py), [`test_exploration.py`](../../tests/test_exploration.py), bcb_reference(), blob_with_outlier(), test_autoencoder_is_reproducible_with_the_seed(), test_dbscan_falls_back_to_core_points_on_big_datasets(), test_dbscan_handles_mostly_identical_accounts(), test_detector_flags_outlier() (+12 more)

### Community 104 - "json"
Cohesion: 0.31
Nodes (7): [`test_buscar.py`](../../tests/test_buscar.py), _cofre(), test_codigo_acha_pelo_nome_e_mostra_so_vizinhos_do_repositorio(), test_codigo_citado_conta_as_notas_que_apontam_para_cada_py(), test_normalizar_ignora_acentos_maiusculas_e_separadores(), test_notas_exigem_todos_os_termos_e_poem_o_titulo_na_frente(), test_termos_tiram_palavras_de_parada_mas_guardam_a_expressao()

### Community 105 - "test_gnn.py"
Cohesion: 0.24
Nodes (6): [`test_gnn.py`](../../tests/test_gnn.py), ring_in_sparse_network(), test_dominant_refuses_graphs_that_would_not_fit(), test_dominant_scores_are_aligned_and_flag_the_ring(), test_sage_finds_the_rest_of_the_ring_from_a_few_known(), test_sage_learns_the_ring_from_structure_alone()

### Community 106 - "negativos_dificeis"
Cohesion: 0.20
Nodes (10): negativos_dificeis, calendar, employees_per_merchant, fraud_hours, n_rings, p_fast_forwarder, p_new_fraud_account, p_organizer (+2 more)

### Community 108 - "pixfraud.bcb.md"
Cohesion: 0.40
Nodes (4): Classes e funções, `fetch` (função), `pixfraud.bcb`, Quem usa este módulo

### Community 109 - "Mapa"
Cohesion: 0.20
Nodes (10): 1. Dados, 2. Exploração, 3. Modelos, 4. Avaliação, 5. Interpretação, Ferramentas, Mapa, Pipeline (+2 more)

### Community 110 - "test_gnn_direcionada.py"
Cohesion: 0.47
Nodes (4): [`test_gnn_direcionada.py`](../../tests/test_gnn_direcionada.py), test_graphsage_beats_chance_and_covers_every_account(), test_graphsage_is_available(), test_graphsage_is_reproducible_with_the_seed()

### Community 111 - "`scripts/05_interpretacao/`"
Cohesion: 0.40
Nodes (5): [`avaliar_fraude_pj.py`](../../scripts/05_interpretacao/avaliar_fraude_pj.py), [`investigar_calibrado.py`](../../scripts/05_interpretacao/investigar_calibrado.py), [`investigar_falsos_positivos.py`](../../scripts/05_interpretacao/investigar_falsos_positivos.py), [`investigar_salario.py`](../../scripts/05_interpretacao/investigar_salario.py), `scripts/05_interpretacao/`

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
Cohesion: 0.11
Nodes (10): Classes e funções, `isolation_forest` (função), `pixfraud.models.unsupervised.isolation.isolation_forest`, Quem usa este módulo, `pixfraud.models.unsupervised.isolation`, Quem usa este módulo, `pixfraud.models.unsupervised`, Quem usa este módulo (+2 more)

### Community 118 - "matplotlib_pyplot"
Cohesion: 0.05
Nodes (22): [`test_evaluation.py`](../../tests/test_evaluation.py), _plot_roles(), _plot(), _plot_ablation(), _plot_ceiling(), _append_to_saved(), _plot_effects(), _plot_metric() (+14 more)

### Community 119 - "_over_time"
Cohesion: 0.08
Nodes (22): `checkpoint_flags` (função), Classes e funções, `exposure_times` (função), `first_flags` (função), `pixfraud.online`, Quem usa este módulo, `recovered_amount` (função), `relevant_checkpoints` (função) (+14 more)

### Community 120 - "compare_with_reference"
Cohesion: 0.14
Nodes (10): `equivalence_test` (função), [`auditar_papeis.py`](../../scripts/01_dados/auditar_papeis.py), [`baixar_dados_bcb.py`](../../scripts/01_dados/baixar_dados_bcb.py), [`gerar_dataset.py`](../../scripts/01_dados/gerar_dataset.py), [`importar_dataset.py`](../../scripts/01_dados/importar_dataset.py), `scripts/01_dados/`, [`validar_realismo.py`](../../scripts/01_dados/validar_realismo.py), compare_with_reference() (+2 more)

### Community 122 - "aleatorio"
Cohesion: 0.12
Nodes (16): aleatorio, amount_mu, calendar, estrutura_aleatoria, fraud_amount_shift, fraud_hours, laundering_typologies, merchant_amount_mu (+8 more)

### Community 123 - "compare_groups"
Cohesion: 0.15
Nodes (11): `compare_groups` (função), `dunn_posthoc` (função), `effect_size_label` (função), `kruskal_groups` (função), Delta de Cliff ($\delta$), Teste de Kruskal-Wallis, Teste de Mann-Whitney, Teste de Dunn (+3 more)

### Community 124 - "`scripts/ferramentas/`"
Cohesion: 0.22
Nodes (9): [`buscar.py`](../../scripts/ferramentas/buscar.py), [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py), [`exportar_grafo_de_notas.py`](../../scripts/ferramentas/exportar_grafo_de_notas.py), [`gerar_historico.py`](../../scripts/ferramentas/gerar_historico.py), [`gerar_ilustracoes.py`](../../scripts/ferramentas/gerar_ilustracoes.py), [`gerar_relatorio.py`](../../scripts/ferramentas/gerar_relatorio.py), [`ilustrar_grafos_de_conhecimento.py`](../../scripts/ferramentas/ilustrar_grafos_de_conhecimento.py), [`ilustrar_testes.py`](../../scripts/ferramentas/ilustrar_testes.py) (+1 more)

### Community 125 - "test_tuning.py"
Cohesion: 0.18
Nodes (10): `pixfraud.tuning`, Quem usa este módulo, [`test_tuning.py`](../../tests/test_tuning.py), test_choose_keeps_the_current_config_on_a_tie(), test_every_grid_names_real_models_and_parameters(), test_expand_only_touches_parameters_whose_winner_is_at_an_edge(), test_grid_and_candidates_include_the_current_config_once(), test_old_modules_reexport_the_same_models() (+2 more)

### Community 126 - "`pixfraud.models.unsupervised.graph.fraudar`"
Cohesion: 0.50
Nodes (4): Classes e funções, `fraudar` (função), `pixfraud.models.unsupervised.graph.fraudar`, Quem usa este módulo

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
Cohesion: 0.18
Nodes (10): `pattern_members` (função), `pattern_tests` (função), [`testes_por_padrao.py`](../../scripts/02_exploracao/testes_por_padrao.py), Como foi testado, H8 fora do gerador: o AMLworld, Próximos passos, Resultados, Testes de hipótese por padrão de fraude (H8) (+2 more)

### Community 132 - "one_class_svm"
Cohesion: 0.33
Nodes (6): one_class_svm, gamma, max_exact, n_components, nu, seed

### Community 133 - "_grafo_de_notas"
Cohesion: 0.15
Nodes (8): _cor_da_nota(), _grafo_de_notas(), _grafo_do_codigo(), _grupos_do_obsidian(), main(), _pasta(), _rotulo(), Ferramentas

### Community 134 - "core_numbers"
Cohesion: 0.50
Nodes (3): `core_numbers` (função), K-núcleo (core number), core_numbers()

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

### Community 140 - "Configurações"
Cohesion: 0.67
Nodes (3): Configurações, Criar um cenário, Mudar um parâmetro

### Community 145 - "quadrilhas_realistas"
Cohesion: 0.22
Nodes (9): quadrilhas_realistas, collector_cashout, fraud_hours, laundering_typologies, n_rings, p_contested, p_new_fraud_account, p_recruited_mule (+1 more)

### Community 146 - "pca"
Cohesion: 0.33
Nodes (5): Classes e funções, `pca` (função), `pixfraud.models.unsupervised.statistical.pca`, Quem usa este módulo, pca()

### Community 150 - "null_model_tests"
Cohesion: 0.21
Nodes (9): Classes e funções, `cliffs_delta` (função), `null_model_test` (função), `null_model_tests` (função), `summarize_runs` (função), Testes por etapa, cliffs_delta(), null_model_test() (+1 more)

### Community 151 - "n_neighbors"
Cohesion: 0.31
Nodes (9): knn, method, n_neighbors, local_outlier_factor, n_neighbors, inteiro, max, min (+1 more)

### Community 152 - "Testes"
Cohesion: 0.14
Nodes (9): [`test_app.py`](../../tests/test_app.py), [`test_features.py`](../../tests/test_features.py), [`test_pipeline.py`](../../tests/test_pipeline.py), Testes, test_app_runs_all_tabs_with_the_saved_dataset(), test_typed_seed_generates_a_new_network(), chain(), test_features() (+1 more)

### Community 154 - "Próximos passos"
Cohesion: 0.29
Nodes (7): As 10 próximas atividades, em ordem, Dados, Feito desde a última atualização, Para a próxima reunião, Pesquisa, Próximos passos, Repositório

### Community 155 - "Fluxo da pesquisa"
Cohesion: 0.29
Nodes (7): A ordem das etapas, As pastas seguem as etapas, Cada etapa no projeto, Como está hoje × o ideal, Fluxo da pesquisa, Mapa mental, Por que esta ordem

### Community 157 - "busca_hiperparametros.yaml"
Cohesion: 0.13
Nodes (14): dbscan, min_samples, max, min, valores, inteiro, max, min (+6 more)

### Community 161 - "one_class_svm.py"
Cohesion: 0.14
Nodes (7): Classes e funções, `one_class_svm` (função), `pixfraud.models.unsupervised.boundary.one_class_svm`, Quem usa este módulo, `pixfraud.models.unsupervised.boundary`, Quem usa este módulo, one_class_svm()

### Community 176 - "`scripts/03_modelos/`"
Cohesion: 0.50
Nodes (4): [`avaliar_modelos.py`](../../scripts/03_modelos/avaliar_modelos.py), [`otimizar_hiperparametros.py`](../../scripts/03_modelos/otimizar_hiperparametros.py), [`rodar_experimento.py`](../../scripts/03_modelos/rodar_experimento.py), `scripts/03_modelos/`

### Community 177 - "Documentação da pesquisa"
Cohesion: 0.50
Nodes (4): A pesquisa, Anotações, Documentação da pesquisa, Documentação do código e dos dados

## Knowledge Gaps
- **1 isolated node(s):** `pixfraud`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1530 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `modelos` connect `modelos` to `resultados.md`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `generate_dataset()` (e.g. with ``draw_structure` (função)` and ``generate_dataset` (função)`) actually correct?**
  _`generate_dataset()` has 5 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pixfraud` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `audit_roles` be split into smaller, more focused modules?**
  _Cohesion score 0.08831908831908832 - nodes in this community are weakly interconnected._
- **Why does `generate_dataset()` connect `generate_dataset` to `audit_roles`, `test_scripts.py`, `main`, `evaluate`, `test_simulation.py`, `prepare`, `argparse`, `otimizar_hiperparametros.py`, `_fraud_ring`, `numpy`, `patterns.py`, `draw_graph`, `burst_features`, `_one_network`, `model_label`, `_one_network`, `test_temporal.py`, `load_dataset`, `test_graph_models.py`, `_features`, `seeded_models`, `pandas`, `load_dataset`, `_over_time`, `test_tuning.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Should `modelos` be split into smaller, more focused modules?**
  _Cohesion score 0.043478260869565216 - nodes in this community are weakly interconnected._
- **Why does `Módulos` connect `prepare` to `main`, `explorer.py`, `external.py`, `evaluate`, `conformal.py`, `argparse`, `network.py`, `structural_features`, `generate_dataset`, `search_space.py`, `patterns.py`, `label_spreading`, `build_features`, `draw_graph`, `test_experiment.py`, `burst_features`, `Detection`, `build_graph`, `_one_network`, ``pixfraud.stats``, `test_temporal.py`, `detect_communities`, `networkx`, `kruskal_groups`, `run_resumable`, `seeded_models`, `matplotlib_pyplot`, `_over_time`, `compare_groups`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._