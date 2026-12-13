---
tags: [mapa]
---

# Testes

Testes automatizados com [pytest](https://docs.pytest.org). Rodam no GitHub a cada push
(`.github/workflows/testes.yml`) e devem passar antes de qualquer commit.

```powershell
pytest                            # todos
pytest tests/test_simulation.py   # um arquivo
pytest -k online                  # só os testes com "online" no nome
pytest -m "not lento"             # pula os que rodam scripts inteiros e o app (~15 s no total)
ruff check .                      # estilo e erros comuns (configuração no pyproject.toml)
```

Os testes usam datasets minúsculos gerados na hora (centenas de contas, poucos dias),
então não dependem de `data/`. O teste do app é pulado se o Streamlit não estiver
instalado.

## O que cada arquivo testa

| Arquivo | Módulo | Principais verificações |
|---------|--------|-------------------------|
| `test_simulation.py` | `simulation` | mesma semente = mesmo dataset; papéis e rótulos; parâmetros de realismo (horário, idade, inativos, relógio de atividade); auditoria de papéis em todos os cenários; estrutura aleatória (varia com a semente, não muda nada quando desligada); empresas de fachada só mudam o tipo da conta |
| `test_graph_tools.py` | `graph` | agregação de Pix repetidos, CSV de exemplo, matriz de adjacência, trilha do dinheiro |
| `test_features.py` | `features` | cada atributo calculado à mão num grafo pequeno |
| `test_temporal.py` | `temporal` | caminhos que respeitam o tempo, espera máxima, tempo de permanência |
| `test_bursts.py` | `bursts` | pagadores distintos e novos na última hora, contados à mão; não olha para o futuro; vizinhos suspeitos num triângulo |
| `test_account_type.py` | `account_type` | posição e padronização dentro do tipo; rede sem os Pix de empresas |
| `test_conformal.py` | `conformal` | p-valores e Benjamini-Hochberg à mão; tamanho mínimo da calibração; a taxa de alarmes falsos fica abaixo da pedida em dados sorteados |
| `test_communities.py` | `communities` | comunidades, k-núcleos, subgrafo denso plantado, FRAUDAR acha as quadrilhas uma depois da outra e ignora o bloco que é a rede inteira, OddBall acha a estrela |
| `test_flow.py` | `flow` | fluxo máximo = corte mínimo, contas a bloquear, propagação de risco |
| `test_algorithms.py` | `algorithms` | caminho gargalo, ramificação máxima, VF2, HITS, cosseno = ângulo entre vetores |
| `test_network.py` | `network` | expoente da lei de potência recuperado, BA × ER, componente gigante fraca e forte, passeios que terminam na coletora (ou passam por ela, com `collector_payouts`) |
| `test_patterns.py` | `patterns` | formato dos padrões, comissão por salto, injeção |
| `test_anomaly.py` | `models.unsupervised`, `evaluation` | o detector acha o ponto isolado; o k-means não perde um grupinho estranho; o PCA acha quem quebra a correlação; métricas num ranking perfeito |
| `test_tuning.py` | `tuning`, `models` | os módulos antigos reexportam os mesmos modelos; toda grade usa modelos e hiperparâmetros que existem; a grade só se amplia na ponta do vencedor, no mesmo passo e sem passar do limite; a configuração atual entra uma vez e vence os empates |
| `test_evaluation.py` | `evaluation`, `visualization` | recall por grupo; matriz de resultados |
| `test_stats.py` | `stats` | delta de Cliff, Holm, bootstrap, testes pareados, modelo nulo |
| `test_experiment.py` | `experiment` | uma rodada por semente; cenários válidos; `run_resumable` continua de onde parou depois de um erro |
| `test_external.py` | `external` | AMLworld e PaySim (com arquivos de exemplo embutidos), formas de pagamento, tipologias, posição na tentativa (origem, meio, destino), janelas |
| `test_buscar.py` | `scripts/ferramentas/buscar.py` | acentos e separadores ignorados, palavras de parada, nota do título primeiro, vizinhos sem bibliotecas, código citado nas notas |
| `test_historico.py` | `scripts/ferramentas/gerar_historico.py` | dias em ordem, contagem por tipo de arquivo, link para o diário; a nota versionada acompanha os commits (pulado em clone parcial, como no CI) |
| `test_online.py` | `online` | dinheiro recuperado calculado à mão, exposição, pontos de corte |
| `test_bcb.py` | `bcb` | novas tentativas em 504 e falha de conexão, sem tentar de novo em erro definitivo (404); parâmetros da URL (sem rede) |
| `test_gnn_direcionada.py` | `gnn` | a GraphSAGE direcionada (`graphsage_scores`) fica bem acima do acaso e é reproduzível pela semente (pulado sem `torch_geometric`) |
| `test_graph_models.py` | `graph_models` | FRAUDAR por remoção gulosa e node2vec + Isolation Forest |
| `test_gnn.py` | `gnn` | a GraphSAGE acha a quadrilha só pela estrutura (atributos são ruído); o DOMINANT pontua mais a quadrilha; recusa grafo grande demais (pulado sem torch) |
| `test_explorer.py` | `explorer` | layout por comunidades, página HTML, vários modelos no seletor e o gabarito para o modo "Acertos" |
| `test_pipeline.py` | tudo | o pipeline de ponta a ponta num dataset pequeno |
| `test_scripts.py` | `scripts/` | os scripts de avaliação rodam e gravam o que prometem; progresso salvo é reaproveitado |
| `test_app.py` | `app/` | o explorador Streamlit abre todas as abas sem erro e gera uma rede nova a partir de uma semente digitada |
| `test_exploration.py` | `exploration` | resumo da rede calculado à mão (golpes sem contar repasses, componente gigante), top-k (achou, alarme falso, perdeu), ordem dos modelos por grupo e AP, mesma semente = mesma rede |
| `test_docs.py` | documentação | links relativos existem, toda nota tem tag, cada pasta tem nota-mapa, docstrings, `docs/grafo-de-notas.json` e o grafo do Graphify atualizados |

## Escrevendo um teste novo

Um arquivo por módulo (`test_<módulo>.py`). Prefira casos pequenos em que o resultado
certo dá para calcular à mão (veja `test_online.py`) e use `SimulationConfig` com poucas
contas quando precisar de um dataset.
