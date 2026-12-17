---
tags: [diario]
---

# Histórico de mudanças

O que foi criado e alterado em cada dia, do mais novo para o mais antigo. O porquê de cada mudança
está no [diário de pesquisa](diario/diario-de-pesquisa.md).

> Nota gerada por [`gerar_historico.py`](../scripts/ferramentas/gerar_historico.py) a partir dos
> commits; não edite à mão. O commit mais recente só entra na atualização seguinte. Merges e arquivos
> regenerados por script ficam de fora.

Volta para o [índice da documentação](mapa-da-pesquisa.md).

## 16/12/2026

Por quê: [diário do dia](diario/2026-12-16.md).

- **Guarda as rodadas do Ubuntu e confere com as do Windows** ([1f4b408](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/1f4b408f603f))
  - Novos: 2 figuras (`calibrado_fila.png`, `calibrado_mudancas.png`), 22 arquivos de resultado
  - Alterados: 1 arquivo de código
- **Guarda as rodadas do Windows com a máquina e o código de cada uma** ([b89fb0f](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/b89fb0f50f66))
  - Novos: 10 arquivos de código, 3 figuras (`calibrado_fila.png`, `calibrado_mudancas.png`, `pix_real.png`), 38 arquivos de resultado
  - Alterados: 1 arquivo de código, 1 arquivo de teste
- **Aproxima o gerador do Pix real e repete o AMLworld em janelas de 1 dia** ([755a5ab](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/755a5ab36294))
  - Novos: 3 arquivos de código (`padroes_no_tempo.py`, `comparar_dataset_realista.py`, `run_export.py`), 3 figuras (`padroes_tempo.png`, `amlworld_pix_1dia_tipologias.png`, `amlworld_pix_moedas_1dia_tipologias.png`), 14 arquivos de resultado, 1 outro arquivo (`cenarios_pix_real.yaml`)
  - Alterados: 8 arquivos de código, 6 arquivos de teste, 1 figura, 7 arquivos de resultado, 4 documentos, 1 outro arquivo

## 14/12/2026

Por quê: [diário do dia](diario/2026-12-14.md).

- **Atualiza o teste do investigar_calibrado para as 7 variantes** ([e2c30ce](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/e2c30ce20a10))
  - Alterados: 1 arquivo de teste
- **Testa os atributos em percentil no calibrado** ([e148c21](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/e148c2138d62))
  - Alterados: 1 arquivo de código
- **Refaz o AMLworld com todas as moedas e reúne as hipóteses no README** ([10d63b0](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/10d63b0373bd))
  - Novos: 2 figuras (`amlworld_pix_moedas_tipologias.png`, `explorador_streamlit.png`), 5 arquivos de resultado, 2 documentos (`2026-12-14.md`, `hipoteses.md`)
  - Alterados: 5 arquivos de código, 1 arquivo de teste, 12 documentos

## 13/12/2026

Por quê: [diário do dia](diario/2026-12-13.md).

- **Evita que os testes travem no GitHub** ([71e6953](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/71e695345e47))
  - Alterados: 5 arquivos de código, 1 outro arquivo
- **Corrige os dados do teste das figuras didáticas** ([5644500](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/564450006ca0))
  - Alterados: 1 arquivo de teste
- **Mostra que cortes e rajadas de 1 hora dobram o dinheiro retido** ([9eca6ab](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/9eca6abf4f9f))
  - Novos: 1 figura (`janelas_1h.png`), 8 arquivos de resultado
  - Alterados: 7 documentos
- **Mostra que a detecção conformal cumpre a taxa de alarmes falsos** ([59e67b1](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/59e67b1d2d5e))
  - Novos: 1 figura (`conformal.png`), 3 arquivos de resultado (`conformal_execucoes.csv`, `conformal_meta.json`, `conformal_resumo.csv`)
  - Alterados: 7 documentos
- **Mede a fraude com empresas de fachada e repete H8 no AMLworld** ([85ed140](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/85ed1402f4a5))
  - Novos: 8 arquivos de código, 3 arquivos de teste (`test_account_type.py`, `test_bursts.py`, `test_conformal.py`), 4 figuras, 22 arquivos de resultado
  - Alterados: 5 arquivos de código, 4 arquivos de teste, 15 documentos, 2 outros arquivos
- **Gera o histórico de mudanças a partir dos commits** ([f2f840a](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/f2f840ac864b))
  - Novos: 1 arquivo de código (`gerar_historico.py`), 1 arquivo de teste (`test_historico.py`)
  - Alterados: 1 arquivo de código, 10 documentos
- **Ignora as saídas dos exemplos da trilha de estudos** ([3143eaa](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/3143eaaa88ac))
  - Alterados: 1 documento, 1 outro arquivo
- **Explica por que o grafo perde no cenário calibrado** ([4949f94](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/4949f946888e))
  - Novos: 1 arquivo de código (`investigar_calibrado.py`), 2 figuras (`calibrado_fila.png`, `calibrado_mudancas.png`), 6 arquivos de resultado
  - Alterados: 1 arquivo de código, 1 arquivo de teste, 6 documentos
- **Skill /documentar e teste que avisa quando o grafo do código fica velho** ([ef790c8](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/ef790c8585fb))
  - Novos: 2 documentos (`SKILL.md`, `2026-12-13.md`)
  - Alterados: 1 arquivo de código, 1 arquivo de teste, 4 documentos

## 12/12/2026

Por quê: [diário do dia](diario/2026-12-12.md).

- **Diário de 12/12 e correção de quanto as médias mudaram com 100 sementes** ([89a3de9](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/89a3de939ccb))
  - Novos: 1 documento (`2026-12-12.md`)
  - Alterados: 3 documentos
- **Cenários de realismo com 100 sementes: no calibrado, o grafo sozinho perde** ([d67d542](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/d67d54268fdb))
  - Alterados: 2 arquivos de código, 1 arquivo de teste, 2 figuras, 5 arquivos de resultado, 4 documentos
- **GNN com 10 sementes: conclusões mantidas, agora com significância** ([4dbec38](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/4dbec388b7b8))
  - Alterados: 1 arquivo de código, 1 figura, 4 arquivos de resultado, 3 documentos
- **Seções 1 e 2 dos resultados com 100 sementes, como decidido para o relatório** ([23a2cea](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/23a2cea7916e))
  - Alterados: 1 arquivo de código, 3 figuras, 9 arquivos de resultado, 4 documentos
- **CLAUDE.md: norma de escrita explícita sem ser cansativa** ([e0325c1](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/e0325c12c6ce))
  - Alterados: 1 documento
- **Atualiza os próximos passos: as 10 próximas atividades e o que já foi feito** ([3ad09e5](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/3ad09e576527))
  - Alterados: 1 documento

## 19/11/2026

- **Slides de H8: conclusões com a evidência de cada uma e resumo final** ([a2551fd](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/a2551fd50e0e))
  - Alterados: 1 documento
- **Testes de hipótese por padrão de fraude (H8)** ([9cbd5b7](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/9cbd5b7e291e))
  - Novos: 1 arquivo de código (`testes_por_padrao.py`), 1 notebook (`03_testes_por_padrao.ipynb`), 5 arquivos de resultado, 2 documentos (`IC_H8_testes_por_padrao.pdf`, `testes-por-padrao.md`)
  - Alterados: 3 arquivos de código, 3 arquivos de teste, 6 documentos

## 13/10/2026

- **Versiona os resultados das etapas 01, 02, 03 e 05 e faz o teste de links acusar arquivos fora do git** ([568f16d](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/568f16dcd415))
  - Novos: 3 figuras (`inferencia_papeis.png`, `modelos_diferenca_critica.png`, `falsos_positivos_comercio.png`), 20 arquivos de resultado
  - Alterados: 1 arquivo de teste, 2 figuras, 4 arquivos de resultado

## 12/10/2026

- **Documentação do código gerada das docstrings, uma nota por módulo, pasta e diretório** ([665609e](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/665609eea87d))
  - Novos: 1 arquivo de código (`documentar_codigo.py`)
  - Alterados: 45 arquivos de código, 1 arquivo de teste, 5 documentos, 1 outro arquivo
- **Testes estatísticos por etapa, figuras didáticas dos testes e README em cada pasta** ([9fa5497](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/9fa5497d056d))
  - Novos: 1 arquivo de código (`ilustrar_testes.py`), 4 figuras, 15 documentos
  - Alterados: 3 arquivos de código, 1 arquivo de teste, 7 documentos
- **inferencia_atributos.py: quebra a linha longa da gravação do teste de Dunn** ([d40a2ff](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/d40a2ffb16e8))
  - Alterados: 1 arquivo de código
- **CLAUDE.md: commit automático direto no branch atual, sem PR; push só quando pedido** ([edbd1e7](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/edbd1e7056f8))
  - Alterados: 1 documento
- **Organiza scripts e resultados por etapa e começa o plano de testes estatísticos** ([7d5f0f1](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/7d5f0f1b4a1a))
  - Novos: 2 arquivos de código (`validar_realismo.py`, `inferencia_atributos.py`), 1 documento (`plano-de-testes-estatisticos.md`)
  - Alterados: 7 arquivos de código, 4 arquivos de teste, 6 notebooks, 34 documentos, 6 outros arquivos
  - Renomeados: 26 arquivos de código, 55 figuras, 57 arquivos de resultado

## 08/10/2026

Por quê: [diário do dia](diario/2026-10-08.md).

- **Corrige o merge com origin/main, desenha a rede sem WebGL e documenta o fluxo da pesquisa** ([055437d](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/055437d377a0))
  - Novos: 1 documento (`fluxo-da-pesquisa.md`)
  - Alterados: 5 arquivos de código, 1 arquivo de teste, 1 documento
- **WIP local antes do merge com origin/main: explorador, experiment e auditoria** ([e4b4f22](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/e4b4f22c0a69))
  - Novos: 4 arquivos de resultado
  - Alterados: 4 arquivos de código, 2 arquivos de teste, 1 arquivo de resultado, 2 documentos
- **Modelos em pastas, kNN/k-means/PCA, otimização de hiperparâmetros e explorador com escolha de semente** ([d70e4d3](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/d70e4d347993))
  - Novos: 38 arquivos de código, 2 arquivos de teste (`test_exploration.py`, `test_tuning.py`), 4 figuras, 11 arquivos de resultado, 11 documentos, 2 outros arquivos (`busca_hiperparametros.yaml`, `experimento_otimizado.yaml`)
  - Alterados: 12 arquivos de código, 5 arquivos de teste, 1 arquivo de resultado, 10 documentos, 1 outro arquivo

## 06/10/2026

- **Busca única no código e nas notas, e Graphify mais enxuto para gastar menos tokens** ([4cab6c3](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/4cab6c3d6bbc))
  - Novos: 1 arquivo de código (`buscar.py`), 1 arquivo de teste (`test_buscar.py`), 1 outro arquivo (`settings.json`)
  - Alterados: 6 documentos, 1 outro arquivo

## 02/10/2026

- **Docs da reunião de 01/10: correção da ata, glossário, estrutura aleatória e mapas** ([9c88c97](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/9c88c974a462))
  - Novos: 4 documentos
  - Alterados: 1 arquivo de código, 1 arquivo de teste, 6 documentos
- **KNN, K-Means e PCA; estrutura aleatória no gerador; auditoria de papéis e falsos positivos** ([e18df52](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/e18df52c515c))
  - Novos: 2 arquivos de código (`auditar_papeis.py`, `investigar_falsos_positivos.py`)
  - Alterados: 8 arquivos de código, 6 arquivos de teste, 2 outros arquivos
- **Atualiza o grafo do Graphify e alinha a tabela do mapa da pesquisa** ([01802a0](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/01802a022544))
  - Alterados: 1 documento

## 01/10/2026

- **Ata da reunião de 01/10: falsos positivos com percentil de risco 100%** ([ec1d8f4](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/ec1d8f41e1d9))
  - Novos: 1 documento (`2026-10-01.md`)
  - Alterados: 1 documento

## 29/09/2026

Por quê: [diário do dia](diario/2026-09-29.md).

- **gnn: o módulo importa sem torch (available() e scripts que pulam a GNN)** ([e0dfa03](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/e0dfa03315c7))
  - Alterados: 1 arquivo de código
- **Resultados da reunião de 24/09: 1000 sementes, tipo de rede e coletora ativa** ([78e4bcc](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/78e4bccb0f77))
  - Novos: 1 notebook (`06_tipo_de_rede.ipynb`), 4 figuras, 15 arquivos de resultado, 1 documento (`2026-09-29.md`)
  - Alterados: 1 arquivo de código, 1 notebook, 7 documentos
- **avaliar_sementes.py: sementes necessárias para cada comparação pareada (poder de 80%)** ([32161aa](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/32161aae7c78))
  - Alterados: 1 arquivo de código
- **analisar_tipo_de_rede.py: figura em dois painéis (modelos clássicos; entrada × saída)** ([3a6b179](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/3a6b1798778d))
  - Alterados: 1 arquivo de código
- **Tipo de rede, cosseno e coletora que esvazia o dinheiro (reunião de 24/09)** ([8ffdd57](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/8ffdd57f19f9))
  - Novos: 2 arquivos de código (`analisar_tipo_de_rede.py`, `network.py`), 1 arquivo de teste (`test_network.py`)
  - Alterados: 2 arquivos de código, 2 arquivos de teste, 4 documentos, 3 outros arquivos

## 28/09/2026

Por quê: [diário do dia](diario/2026-09-28.md).

- **avaliar_sementes.py: convergência da AP média com 10, 100, 500 e 1000 sementes** ([37a0316](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/37a0316831ec))
  - Novos: 1 arquivo de código (`avaliar_sementes.py`)
- **WIP local de 24/09: avaliar_modelos.py, ranking_metrics e mais sementes** ([e2d3770](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/e2d3770c0f70))
  - Novos: 1 arquivo de código (`avaliar_modelos.py`)
  - Alterados: 9 arquivos de código, 4 arquivos de teste, 1 outro arquivo
- **Próximos passos: título e descrição da PR #1 já atualizados** ([4bf5ee7](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/4bf5ee7b982b))
  - Alterados: 1 documento
- **Nota de próximos passos, para retomar na próxima sessão** ([296aad7](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/296aad71d40f))
  - Novos: 1 documento (`proximos-passos.md`)
  - Alterados: 2 documentos
- **Resultados da reprodução completa e grafo do código atualizados** ([e9dcf58](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/e9dcf581c030))
  - Alterados: 18 figuras, 8 arquivos de resultado, 2 outros arquivos
- **Explorador da rede: quadrilhas no centro, setas no sentido do dinheiro** ([2228364](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/2228364e07f0))
  - Alterados: 1 arquivo de código, 1 arquivo de teste, 1 arquivo de resultado, 2 documentos
- **GraphSAGE com poucos rótulos: a vantagem da GNN não sobrevive** ([ee637bb](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/ee637bb5491b))
  - Novos: 1 arquivo de código (`avaliar_gnn_rotulos.py`), 1 figura (`gnn_rotulos_average_precision.png`), 4 arquivos de resultado, 1 documento (`2026-09-28.md`)
  - Alterados: 3 arquivos de código, 3 arquivos de teste, 4 documentos

## 26/09/2026

Por quê: [diário do dia](diario/2026-09-26.md).

- **FRAUDAR avaliado e primeira GNN (DOMINANT e GraphSAGE)** ([a4a1100](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/a4a110052c9e))
  - Novos: 3 arquivos de código (`avaliar_fraudar.py`, `avaliar_gnn.py`, `gnn.py`), 1 arquivo de teste (`test_gnn.py`), 2 figuras (`fraudar_average_precision.png`, `gnn_average_precision.png`), 8 arquivos de resultado, 3 documentos (`2026-09-26.md`, `fraudar.md`, `redes-neurais-para-grafos.md`)
  - Alterados: 2 arquivos de código, 2 arquivos de teste, 11 documentos, 1 outro arquivo
- **Resultados gerados de novo pelo reproduzir_tudo.py completo** ([b03635d](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/b03635d9bc47))
  - Novos: 1 arquivo de resultado (`online_meta.json`)
  - Alterados: 22 figuras, 15 arquivos de resultado
- **reproduzir_tudo.py: tempo médio por etapa e --extras** ([67d5312](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/67d5312d1ba8))
  - Alterados: 1 arquivo de código, 1 arquivo de teste, 4 documentos
- **Download do BCB tenta de novo em 504 e aceita --top** ([9ec7449](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/9ec7449853f7))
  - Novos: 1 arquivo de teste (`test_bcb.py`)
  - Alterados: 2 arquivos de código, 2 documentos
- **Orquestrador do pipeline em Python** ([a5cdfa4](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/a5cdfa4072ca))
  - Novos: 1 arquivo de código (`reproduzir_tudo.py`)
  - Alterados: 1 arquivo de código, 1 arquivo de teste, 5 documentos
- **Documenta o 504 ao baixar as transações do BCB** ([186a6b9](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/186a6b910645))
  - Alterados: 1 documento
- **gerar_dataset.py sorteia uma semente nova a cada execução** ([8663458](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/866345800c98))
  - Alterados: 3 arquivos de código, 1 arquivo de teste, 4 documentos
- **Troca a regra de anonimato pela LGPD no contexto do Pix** ([0885e4f](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/0885e4f147f7))
  - Alterados: 1 arquivo de teste, 7 documentos, 2 outros arquivos
- **Gera os resultados de novo com o Local Outlier Factor** ([3455e62](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/3455e6249f0f))
  - Novos: 12 figuras, 1 arquivo de resultado (`metricas_meta.json`)
  - Alterados: 19 figuras, 10 arquivos de resultado
- **Ata da reunião de orientação de 24/09** ([76e81ee](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/76e81ee0917b))
  - Novos: 1 documento (`2026-09-24.md`)
  - Alterados: 1 documento

## 25/09/2026

- **Regenera a página da rede completa com o código atual** ([7e11931](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/7e11931aa715))
  - Alterados: 1 arquivo de resultado

## 24/09/2026

- **Grafos de conhecimento para agentes de IA: grafo de notas do Obsidian e Graphify** ([685cc0f](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/685cc0fbf3c8))
  - Novos: 2 arquivos de código (`exportar_grafo_de_notas.py`, `ilustrar_grafos_de_conhecimento.py`), 2 figuras (`grafo_de_notas.png`, `grafo_do_codigo.png`), 1 documento (`CLAUDE.md`), 1 outro arquivo (`.graphifyignore`)
  - Alterados: 1 arquivo de teste, 6 documentos, 2 outros arquivos
- **Modelos de grafo, label spreading e tetos supervisionados (gradient boosting e GNN)** ([412d19e](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/412d19edc350))
  - Novos: 2 arquivos de código (`gnn.py`, `graph_models.py`), 2 arquivos de teste (`test_gnn.py`, `test_graph_models.py`)
  - Alterados: 6 arquivos de código, 3 arquivos de teste, 1 outro arquivo

## 23/09/2026

- **Três detectores novos (ECOD, One-Class SVM, autoencoder) e correções nos estudos** ([1922ad9](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/1922ad91a223))
  - Alterados: 9 arquivos de código, 3 arquivos de teste, 1 outro arquivo
- **Simulação mais realista: calibração com o BCB, negativos difíceis e quadrilhas** ([3526edb](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/3526edb88385))
  - Alterados: 1 arquivo de código, 1 arquivo de teste, 2 documentos, 2 outros arquivos
- **Preenche o diário de pesquisa dos dias 21 e 22/09** ([688b48e](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/688b48e1e984))
  - Novos: 1 documento (`2026-09-21.md`)
  - Alterados: 2 documentos

## 22/09/2026

Por quê: [diário do dia](diario/2026-09-22.md).

- **Cria docs/futuro/: ideias futuras, com a IA agêntica em tempo real do autor** ([7174a95](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/7174a953e352))
  - Novos: 7 documentos
  - Alterados: 1 documento
- **Bibliografia: TCC de Guerra e trabalhos relacionados de GNN para fraude** ([0c2772e](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/0c2772ea48f6))
  - Novos: 4 documentos
  - Alterados: 3 documentos
- **Lista de figuras numerada em reports/mapa-dos-resultados.md** ([8e5f2bd](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/8e5f2bd35b83))
  - Alterados: 1 documento
- **Organiza o cofre para agentes de IA: llms.txt, tags que faltavam e novas cores** ([498ba8a](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/498ba8af412b))
  - Novos: 1 documento (`llms.txt`)
  - Alterados: 1 arquivo de teste, 10 documentos, 1 outro arquivo
- **Avalia o LOF nos estudos de robustez e roda o AMLworld com todas as formas** ([27d556b](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/27d556b0ec40))
  - Novos: 1 figura (`amlworld_tipologias.png`), 7 arquivos de resultado
  - Alterados: 2 arquivos de teste, 1 figura, 6 arquivos de resultado, 2 documentos
- **Torna o cofre do Obsidian legível: mapas com nome próprio, cores e glossário** ([8392915](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/83929156c62c))
  - Novos: 45 documentos, 1 outro arquivo (`graph.json`)
  - Alterados: 1 arquivo de teste, 40 documentos, 2 outros arquivos
- **Acrescenta o LOF como terceiro detector e ilustra o README** ([1fed45d](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/1fed45d0eb51))
  - Novos: 1 arquivo de código (`gerar_ilustracoes.py`), 3 figuras (`padroes_de_fraude.png`, `quadrilha.gif`, `rede_exemplo.png`), 2 outros arquivos (`extensions.json`, `settings.json`)
  - Alterados: 3 arquivos de código, 1 arquivo de teste, 3 documentos, 2 outros arquivos
- **Aponta o cronograma para o documento dos modelos** ([ae07279](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/ae07279939ff))
  - Alterados: 1 documento
- **Documenta os modelos usados e os que caberiam na pesquisa** ([40f0aa3](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/40f0aa3bf176))
  - Novos: 1 documento (`modelos.md`)
  - Alterados: 1 documento
- **Torna o uso de memória do DBSCAN um parâmetro da configuração** ([c3ec1bf](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/c3ec1bf7aedc))
  - Alterados: 1 arquivo de código, 1 arquivo de teste, 2 documentos, 1 outro arquivo
- **Aponta o índice da documentação para os novos mapas do cofre** ([f158320](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/f1583203c858))
  - Alterados: 1 documento
- **Monta o grafo de notas do cofre: mapas, leituras e índices** ([f30dc62](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/f30dc621f102))
  - Novos: 21 documentos
  - Alterados: 1 documento
- **Anota o limite de tamanho das janelas na avaliação externa** ([0ceee43](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/0ceee4373858))
  - Alterados: 1 documento
- **Avalia a detecção a tempo e o AMLworld, e reescreve os resultados** ([bd32926](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/bd329266c0c4))
  - Novos: 1 arquivo de código (`gerar_relatorio.py`), 2 figuras (`amlworld_pix_tipologias.png`, `online_deteccao.png`), 8 arquivos de resultado, 7 documentos, 2 outros arquivos (`abnt.csl`, `metadados.yaml`)
  - Alterados: 1 arquivo de teste, 4 documentos
- **Mede a contribuição de cada atributo e o ganho de usar fraudes já conhecidas** ([aa4c5f4](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/aa4c5f4cdbf4))
  - Novos: 2 arquivos de código (`avaliar_atributos.py`, `avaliar_propagacao.py`), 3 figuras (`atributos_ablacao.png`, `atributos_teto.png`, `propagacao_average_precision.png`), 9 arquivos de resultado
  - Alterados: 1 arquivo de teste
- **Rastreabilidade dos resultados, reprodução em um comando e referência da API** ([4b42544](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/4b4254488dc0))
  - Novos: 1 arquivo de código (`reproduzir_tudo.ps1`)
  - Alterados: 8 arquivos de código, 2 arquivos de teste, 3 documentos, 3 outros arquivos
- **Adiciona o notebook 02: perfis de fraude por papel e por tipologia** ([58a9a72](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/58a9a7261c55))
  - Novos: 1 notebook (`02_perfis_de_fraude.ipynb`)
  - Alterados: 1 documento
- **Refaz o notebook 01 e valida o gerador contra as estatísticas do BCB** ([ac56180](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/ac56180a0217))
  - Alterados: 1 notebook, 1 documento
- **Adiciona lint com Ruff, CI em Python 3.10 a 3.13 e atalho para testes rápidos** ([3476204](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/3476204d3061))
  - Alterados: 5 arquivos de código, 3 arquivos de teste, 1 documento, 2 outros arquivos
- **Documenta todas as pastas e protege a documentação com testes** ([5bc6a4a](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/5bc6a4a40fd5))
  - Novos: 1 arquivo de teste (`test_docs.py`), 9 documentos
  - Alterados: 5 arquivos de código, 15 arquivos de teste, 2 documentos
- **Salva o progresso das avaliações longas e pula janelas sem movimento normal** ([703d2dc](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/703d2dc8ff07))
  - Alterados: 2 arquivos de código, 1 arquivo de teste
- **Avalia se a detecção acontece a tempo de bloquear o dinheiro** ([cd8b1ee](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/cd8b1ee3a72a))
  - Novos: 2 arquivos de código (`avaliar_deteccao_online.py`, `online.py`), 1 arquivo de teste (`test_online.py`)
- **Prepara a validação externa no AMLworld "à moda Pix"** ([21eb816](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/21eb816ace01))
  - Novos: 1 arquivo de código (`avaliar_externo.py`), 1 arquivo de teste (`test_evaluation.py`)
  - Alterados: 4 arquivos de código, 2 arquivos de teste, 1 documento
- **Faz os repasses seguirem o perfil horário e acrescenta o cenário sem_valor** ([1bff81c](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/1bff81cf9ad0))
  - Alterados: 3 arquivos de código, 1 arquivo de teste, 2 figuras, 4 arquivos de resultado, 1 outro arquivo
- **Organiza as notas da pesquisa como cofre do Obsidian** ([2fdc033](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/2fdc0333cff7))
  - Novos: 4 documentos, 3 outros arquivos (`app.json`, `daily-notes.json`, `templates.json`)
  - Alterados: 2 documentos, 1 outro arquivo
  - Apagados: 1 documento
- **Adiciona cenários de dificuldade e compara tabular × grafo sem os atalhos do gerador** ([90754bc](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/90754bca538f))
  - Novos: 1 arquivo de código (`avaliar_cenarios.py`), 2 arquivos de teste (`test_experiment.py`, `test_scripts.py`), 2 figuras (`cenarios_average_precision.png`, `cenarios_efeitos.png`), 4 arquivos de resultado, 1 documento (`resultados.md`), 1 outro arquivo (`cenarios.yaml`)
  - Alterados: 4 arquivos de código, 2 arquivos de teste, 3 documentos, 2 outros arquivos

## 21/09/2026

Por quê: [diário do dia](diario/2026-09-21.md).

- **Adiciona algoritmos de grafos, análise temporal, estatística e explorador interativo** ([da7afc0](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/da7afc018a9e))
  - Novos: 12 arquivos de código, 8 arquivos de teste, 13 figuras, 4 arquivos de resultado
  - Alterados: 4 arquivos de código, 1 arquivo de teste, 6 figuras, 1 arquivo de resultado
- **Adiciona material de estudo e ferramentas para criar grafos** ([54337a1](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/54337a151278))
  - Novos: 2 arquivos de código (`criar_grafo.py`, `patterns.py`), 2 arquivos de teste (`test_graph_tools.py`, `test_patterns.py`), 6 notebooks, 1 figura (`trilha_coletor.png`), 1 arquivo de resultado (`trilha_coletor.html`), 3 documentos (`proposta-original.pdf`, `estudos/README.md`, `cola-networkx.md`), 2 outros arquivos (`exemplo_contas.csv`, `exemplo_transacoes.csv`)
  - Alterados: 2 arquivos de código, 1 arquivo de teste, 4 documentos
- **Estrutura inicial da pesquisa de detecção de fraudes em PIX** ([35107d7](https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/35107d79d604))
  - Novos: 11 arquivos de código, 4 arquivos de teste, 1 notebook (`01_analise_exploratoria.ipynb`), 12 figuras, 1 arquivo de resultado (`metricas.csv`), 7 documentos, 5 outros arquivos
