---
tags: [pesquisa]
---

# Próximos passos

O que ficou em aberto, para retomar numa próxima sessão (de pessoa ou de agente de IA).
Marque `[x]` e aponte para onde foi feito; quando tudo de uma seção acabar, apague-a.
Os próximos passos de pesquisa com mais contexto estão em
[resultados, seção 16](resultados.md), nos [testes por padrão](testes-por-padrao.md) e no
[diário](diario/diario-de-pesquisa.md).

Volta para o [índice da documentação](mapa-da-pesquisa.md).

Última atualização: 2026-12-17 (grade, 30 sementes e `pix_real` nos
[três ambientes](rodadas-nos-tres-ambientes.md)).

## As 10 próximas atividades, em ordem

1. **Reunião com o orientador** para fechar as decisões que estão paradas desde 24/09 e
   01/10, levando as [respostas à reunião de 01/10](reunioes/2026-10-01-para-o-orientador.md),
   os [slides de H8](anexos/IC_H8_testes_por_padrao.pdf), as seções 10 a 13 dos
   [resultados](resultados.md) e a pergunta sobre a configuração otimizada (seção
   "Para a próxima reunião", abaixo).
2. ~~**Sementes do relatório**~~: **feito em 12/12/2026.** As seções 1 e 2 dos
   [resultados](resultados.md) foram refeitas com 100 sementes e nenhuma conclusão mudou.
   Falta só o orientador confirmar o número (item 1).
3. ~~**Redes neurais para grafos**~~: **feito em 12/12/2026.** PyTorch 2.15 (CPU) e
   `torch_geometric` 2.8 instalados no `.venv`; [`avaliar_gnn.py`](../scripts/04_avaliacao/avaliar_gnn.py)
   rodado com 10 sementes ([resultados, seção 10](resultados.md)); DOMINANT e GraphSAGE já
   estavam na vitrine de modelos desde 12/10. Ficam de fora só da otimização de
   hiperparâmetros, de propósito: cada treino leva minutos.
4. ~~**Cenários novos**~~: **feito em 12/12/2026** ([resultados, seção 2.7](resultados.md)).
   Achado importante: no realista (BCB), os atributos de grafo sozinhos perdem para os
   tabulares, e só os temporais se sustentam. **O porquê foi testado em 13/12/2026**
   ([seção 2.8](resultados.md)): salários e fornecedores derrubam o grafo, e os valores do BCB
   levantam o tabular. No mesmo dia, as seções 2.9 e 2.10 mostraram que o salário confunde a
   intermediação e que o ganho de ordenar a fila por tipo de conta some quando metade da fraude usa
   empresas. **Novo passo:** confirmar em sementes novas a padronização dos atributos por tipo, e
   variar mais os comércios do gerador.
5. **Validação externa**: ~~importar o AMLworld e repetir H8 lá~~, **feito em 13/12/2026**
   ([testes por padrão](testes-por-padrao.md)). ~~Refazer a seção 8 dos [resultados](resultados.md) com todas
   as moedas~~, **feito em 14/12/2026**: o grafo vence com o DBSCAN e empata com o Isolation Forest.
   **Novo passo:** janelas de 1 dia (mais repetições) e H8 com os valores em dólar.
6. ~~**Detecção conformal com FDR**~~: **feito em 13/12/2026**
   ([resultados, seção 7.1](resultados.md)). **Novo passo:** limpar a calibração das fraudes não
   descobertas, que é o que derruba a detecção ([ideia](futuro/deteccao-conformal-com-fdr.md)).
7. ~~**Detecção a tempo e atributos de grupo**~~: **feito em 13/12/2026**
   ([resultados, seção 5.1](resultados.md)). Cortes e rajadas de 1 hora ajudam com DBSCAN; os
   vizinhos suspeitos, não. **Novo passo:** tirar da lista a conta já revisada e liberada, e montar o
   grupo a partir das contestações.
8. **Limpar as duplicatas de modelos**: comparar as duas GraphSAGE
   (`sage_supervised_scores` × `graphsage_scores`) e os dois FRAUDAR (blocos × remoção
   gulosa) e ficar com uma de cada; no FRAUDAR, pesos com o tempo e critério de parada
   melhor que "5% das contas".
9. **Leituras**: fichar de verdade `guerra2025gnnfraude`, `dou2020caregnn`,
   `motie2024gnnreview` e `dellagarza2023aml` ([leituras](leituras/mapa-das-leituras.md)) e
   conferir o TCC de Guerra na fonte primária antes de usá-lo no relatório.
10. **Relatório final**: marcar no [cronograma](cronograma.md) as etapas que já têm entrega
    (hoje nenhuma está `[x]`), fazer uma reprodução completa limpa com
    `python scripts/reproduzir_tudo.py` (para os `*_meta.json` saírem com
    `alteracoes_nao_commitadas: false`) e começar a escrita do relatório científico.

## Para a próxima reunião

- [ ] **Corrigir H5 nos slides**: "10 de 10 redes" valia antes do realista (BCB). Hoje o grafo vence em 7 dos
  11 cenários, perde no realista (BCB), e no AMLworld só vence com o DBSCAN ([hipóteses](hipoteses.md)).

- [ ] **O achado do realista (BCB)** ([resultados, seção 2.7](resultados.md)): no cenário mais
  próximo do Pix real, o grafo sozinho perde para o tabular e o melhor é o `temporal`
  (AP 0,29, ~190 vezes o acaso). Isso qualifica a conclusão principal da pesquisa.
  **A causa** (seção 2.8, 30 sementes): pagamentos de salário e a fornecedores confundem o
  grafo, e os golpes de valor alto facilitam o tabular. **A fila separada por PF e PJ** leva o
  `temporal` de 0,28 para 0,46, mas o ganho some se metade da fraude usar empresas (seção 2.10).
  Perguntar que fração de fraude PJ é razoável supor.
- [ ] **O sinal mais forte do gerador não aparece no AMLworld**: lá, o dinheiro da lavagem não sai
  mais rápido que o das contas comuns ([testes por padrão](testes-por-padrao.md)). Discutir o
  quanto o relatório pode se apoiar no tempo de permanência.

- [ ] Respostas à [reunião de 01/10](reunioes/2026-10-01.md): falsos positivos com percentil
  100% (são comércios de verdade, C001118 e C000560), auditoria de papéis e modelos de
  proximidade, em [para o orientador](reunioes/2026-10-01-para-o-orientador.md).
- [ ] Anotações da [reunião de 24/09](reunioes/2026-09-24.md) já resolvidas: tipo de rede
  (só os recebimentos têm lei de potência), cosseno × Jaccard e coletora ativa
  ([resultados, seção 13](resultados.md)).
- [ ] **Confirmar as 100 sementes**: já adotadas nas seções 1 e 2 (12/12/2026). Mostrar que
  as médias mudaram no máximo 0,02 (seção 1) e 0,045 (seção 2) em relação às 10 sementes e que só diferenças pequenas
  (≈ 0,01 a 0,03) mudaram de "não significativa" para "significativa". Argumento no
  [diário de 29/09](diario/2026-09-29.md) e em [resultados, seção 12](resultados.md).
- [ ] Seções 10 e 11 dos [resultados](resultados.md): a GNN só compensa com muitos rótulos;
  com poucas contestações, a propagação de risco ainda é melhor.
- [ ] H8: os [testes por padrão de fraude](testes-por-padrao.md) e os
  [slides](anexos/IC_H8_testes_por_padrao.pdf).
- [ ] Se o relatório usa a configuração otimizada, exceto o autoencoder no realista (BCB)
  ([diário de 08/10](diario/2026-10-08.md)).
- [ ] Cenários de dificuldade e detecção a tempo (pendente desde 22/09), e se a taxa de
  fraude do cenário intermediário (0,6% das contas) é alta demais.

## Pesquisa

- [ ] **`pix_real` com busca de hiperparâmetros e percentil por tipo**: hoje ele usa a configuração padrão e os atributos
  originais, e foram essas duas mudanças que mais ajudaram na grade
  ([rodadas nos três ambientes](rodadas-nos-tres-ambientes.md)).
- [ ] Ampliar as faixas de busca em que o melhor valor ficou na ponta (por exemplo, `alpha` 0,2 no DOMINANT) e repetir a
  GraphSAGE com mais de uma semente de treino, porque o resultado dela depende do sorteio.
- [ ] **GraphSAGE para positivo e não rotulado**: uma perda própria para contas sem rótulo
  e a GraphSAGE partindo do escore de [`flow.propagate_risk`](../src/pixfraud/flow.py)
  ([resultados, seção 11](resultados.md)).
- [ ] Transformar a conferência por papel da coletora (percentil no ranking) num script e
  decidir se `collector_payouts` passa a valer no gerador padrão.
- [ ] Usar o cosseno e os passeios aleatórios como escore e comparar com a propagação de
  risco ([resultados, seção 13](resultados.md)).
- [ ] Testar o conjunto `completo` sem o PageRank e novas tipologias no gerador
  ([resultados, seção 16](resultados.md)).
- [ ] Decidir se alguma ideia de [`futuro/`](futuro/ideias-futuras.md) vira experimento
  dentro do cronograma.

## Dados

- [ ] Calibração do gerador com o BCB, bloqueada pelo erro 504 do servidor.

## Repositório

- [ ] Incluir `avaliar_sementes.py` e `analisar_tipo_de_rede.py` no `reproduzir_tudo.py`.
- [ ] A etapa `gnn_rotulos` já tem resultado com 10 sementes, mas ainda não rodou dentro de
  uma reprodução completa.
- [ ] O Controle Inteligente de Aplicativos do Windows bloqueia a `_liblinear.pyd` do
  scikit-learn 1.9.1 nesta máquina; o `.venv` usa o 1.8.0. Se outro computador tiver o
  mesmo erro, `pip install scikit-learn==1.8.0`.

## Feito desde a última atualização

- [x] Grade de 8 modelos, 30 sementes e `pix_real` no Windows e no Ubuntu, e a grade também na nuvem (14 a 16/12/2026;
  [rodadas nos três ambientes](rodadas-nos-tres-ambientes.md)).
- [x] Que atributos o salário confunde e quanto o ganho de separar PF de PJ depende de a fraude não
  usar empresas (13/12/2026; [resultados, seções 2.9 e 2.10](resultados.md)).
- [x] Janelas de 1 hora e atributos de grupo (13/12/2026;
  [`avaliar_janelas_de_1h.py`](../scripts/04_avaliacao/avaliar_janelas_de_1h.py)).
- [x] Detecção conformal com a taxa de alarmes falsos controlada (13/12/2026;
  [`avaliar_conformal.py`](../scripts/04_avaliacao/avaliar_conformal.py)).
- [x] AMLworld importado nesta máquina, sem conta no Kaggle ([data/README.md](../data/README.md)), e
  H8 repetido lá (13/12/2026).
- [x] `reports/estudos/anel.png` e `trilha.html`, saídas dos exemplos da
  [trilha de estudos](../estudos/trilha-de-estudos.md), entraram no `.gitignore` (13/12/2026).
- [x] Por que o grafo perde no realista (BCB) (13/12/2026):
  [`investigar_calibrado.py`](../scripts/05_interpretacao/investigar_calibrado.py), 18
  cenários × 30 sementes, nova etapa realista (BCB) do `reproduzir_tudo.py`
  ([resultados, seção 2.8](resultados.md)).
- [x] Cenários `negativos_dificeis`, `quadrilhas_realistas` e realista (BCB) com 100 sementes
  (12/12/2026), juntados aos 8 cenários pela nova opção `--acrescentar` do
  `avaliar_cenarios.py`; o `reproduzir_tudo.py` passou a rodar os 11.
- [x] GNN com 10 sementes (seção 10 dos [resultados](resultados.md), 12/12/2026): as
  conclusões se mantêm, e as vitórias da GraphSAGE sobre o Random Forest agora são
  significativas (p de Holm 0,008).
- [x] Seções 1 e 2 dos [resultados](resultados.md) refeitas com 100 sementes (12/12/2026);
  o `reproduzir_tudo.py` passou a usar 100 sementes e os mesmos três detectores nessas etapas.
- [x] Integrar o branch local `local-2026-09-24` (29/09; [modelos, seção 10](modelos.md)).
- [x] Rodar [`avaliar_modelos.py`](../scripts/03_modelos/avaliar_modelos.py) e incluí-lo no
  `reproduzir_tudo.py` (`reports/03_modelos/results/modelos_resumo.csv`, 10 sementes).
- [x] PR `modelos-otimizacao-e-explorador` revisado e integrado (PR #5).
- [x] Revisar os falsos positivos com percentil 100% e conferir o papel de C001118 e C000560
  ([`investigar_falsos_positivos.py`](../scripts/05_interpretacao/investigar_falsos_positivos.py),
  [auditoria de papéis](../scripts/01_dados/auditar_papeis.py)).
- [x] Modelos com KNN, K-Means e PCA (`src/pixfraud/models/unsupervised/`).
- [x] GitHub CLI instalado nesta máquina.
- [x] Testes de hipótese por padrão de fraude, H8 ([nota](testes-por-padrao.md)).
