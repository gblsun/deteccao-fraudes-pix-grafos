---
tags: [resultado]
---

# Resultados

Resultados **preliminares**, obtidos só com o dataset sintético (`pixfraud.simulation`).
Todos os números abaixo saem dos arquivos de `reports/*/results/` e podem ser refeitos com:

```powershell
python scripts/reproduzir_tudo.py   # refaz tudo na ordem certa (ver scripts/mapa-dos-scripts.md)
```

Cada semente gera um dataset diferente (~2.140 contas e ~42 mil Pix no cenário base) e muda a semente do
Isolation Forest. Os parâmetros ficam em [`configs/experimento.yaml`](../configs/experimento.yaml)
e [`configs/cenarios.yaml`](../configs/cenarios.yaml).

## Como ler as métricas

* **[Average precision](glossario/average-precision.md) (AP)** é a métrica principal. Um
  detector que ordena as contas ao acaso tem AP igual à taxa de fraude (~0,019 no cenário
  base e 0,006 no intermediário), então 0,5 já é muito melhor que o acaso.
* **[ROC-AUC](glossario/roc-auc.md)** fica acima de 0,96 em quase todas as combinações e
  quase não diferencia nada. Com fraudes raras, ela é otimista: há contas normais demais
  para "empurrar" para baixo do ranking.
* **[Precision@k](glossario/precision-at-k.md)**: das *k* contas mais suspeitas (*k* = nº
  de fraudes reais), que fração é fraude.
* **Testes pareados**: a mesma semente é avaliada pelas duas abordagens, e o
  [Wilcoxon](glossario/teste-de-wilcoxon-pareado.md) ajustado por
  [Holm](glossario/correcao-de-holm.md) diz se a diferença é maior do que o acaso
  explicaria. "Vence em 58/100" quer dizer que a primeira abordagem teve AP maior em 58
  das 100 sementes.
* **Quantas sementes.** As seções 1 e 2 usam **100 sementes**, o número escolhido para o
  relatório ([seção 12](#12-quantas-sementes-bastam-a-ap-média-com-10-100-500-e-1000)); as
  outras seções ainda usam de 5 a 10. Com 100 sementes, até uma diferença de 0,01 de AP
  pode dar p < 0,05. Por isso, **olhe o tamanho da diferença antes do p**: uma diferença
  "significativa" de 0,01 não muda nenhuma conclusão.

## 1. Cenário base: o tabular parece bastar

**Resumo:** no cenário base, os atributos de grafo sozinhos ficam abaixo dos tabulares, e
juntar tudo (`completo`) ganha do tabular por pouco. A seção 2 mostra que essa vantagem do
tabular vem de atalhos do gerador.

Average precision média em **100 sementes**, com IC 95%
([`robustez_resumo.csv`](../reports/04_avaliacao/results/robustez_resumo.csv)). Ao acaso,
a AP seria ~0,019, a taxa de fraude:

| Atributos        | Isolation Forest     | DBSCAN               |
|------------------|----------------------|----------------------|
| tabular          | 0,39 [0,37; 0,40]    | 0,76 [0,75; 0,77]    |
| grafo            | 0,36 [0,35; 0,37]    | 0,43 [0,42; 0,45]    |
| combinado        | 0,38 [0,37; 0,39]    | 0,71 [0,70; 0,71]    |
| temporal         | 0,56 [0,55; 0,56]    | 0,50 [0,49; 0,51]    |
| grafo_avancado   | 0,59 [0,58; 0,60]    | 0,57 [0,56; 0,58]    |
| completo         | 0,56 [0,55; 0,58]    | **0,77** [0,76; 0,77] |

Olhando só para este cenário, a conclusão seria que **os grafos não ajudam**:

* com o DBSCAN, os atributos de grafo ficam 0,32 abaixo dos tabulares (o tabular vence nas
  100 sementes), e somar grafo ao tabular (`combinado`) até **piora** o resultado (−0,05,
  tabular vence em 92/100);
* o conjunto `completo` ganha do tabular por só +0,01 (IC [0,005; 0,023], vence em 58/100,
  p = 0,009). É estatisticamente real, mas pequeno demais para importar.

Duas exceções já aparecem: os atributos estruturais avançados
([k-núcleo](glossario/k-nucleo.md), [OddBall](glossario/egonet-e-oddball.md),
[participação](glossario/coeficiente-de-participacao.md)) melhoram muito os de grafo
clássicos (+0,23 no [Isolation Forest](glossario/isolation-forest.md) e +0,13 no
[DBSCAN](glossario/dbscan-e-k-distance.md), 100 de 100 sementes), e com o Isolation Forest o
`completo` supera o tabular (+0,18, 99 de 100 sementes).

**O que mudou de 10 para 100 sementes (dezembro de 2026).** As médias mudaram no máximo
0,02 e **nenhuma conclusão mudou**. Os intervalos de confiança ficaram cerca de três vezes
mais estreitos. Duas diferenças pequenas, que com 10 sementes não eram significativas,
passaram a ser: `completo − tabular` no DBSCAN (+0,01; antes +0,02, p = 0,46) e
`grafo − tabular` no Isolation Forest (−0,03; antes −0,04, n.s.). É o efeito previsto na
seção 12: com sementes de sobra, diferenças irrelevantes viram "significativas".

**Sobre o terceiro detector.** Um [LOF](glossario/lof.md) também foi avaliado nos mesmos
estudos (todas as seções abaixo continuam comparando só Isolation Forest e DBSCAN, que
sustentam as conclusões). Ele só alcança os outros dois nos cenários
mais difíceis, com o `completo`: AP 0,51 no intermediário e 0,47 no `repasse_lento`, empatado
com o DBSCAN. No cenário base, seu melhor é AP 0,51 com `tabular`, e ele cai para 0,06–0,08
nos conjuntos de grafo. Os números completos e a hipótese para o desempenho fraco estão em
[modelos.md](modelos.md#4-local-outlier-factor--lof-não-supervisionado).

## 2. Cenários de dificuldade: a vantagem do tabular vinha dos atalhos do gerador

**Resumo:** quando os sinais "fáceis" que o gerador embute são desligados, o tabular desaba
e os atributos de grafo quase não mudam. A partir do cenário `sem_atalhos`, o grafo ganha
do tabular com os dois detectores. Todos os números desta seção usam **100 sementes por
cenário**.

O gerador embute sinais "fáceis" por construção (ver "Limitações conhecidas" em
[`data/README.md`](../data/README.md)). Cada cenário desliga parte deles:

| Cenário         | O que muda                                                      | Fraude |
|-----------------|-----------------------------------------------------------------|:------:|
| `base`          | nada: golpes a qualquer hora, 70% das contas fraudulentas novas | 1,8%   |
| `sem_horario`   | (a partir do base) golpes e repasses no perfil horário dos Pix legítimos | 1,9% |
| `sem_idade`     | (a partir do base) contas fraudulentas com a idade das legítimas | 1,8%  |
| `sem_atalhos`   | os dois atalhos desligados                                      | 1,9%   |
| `sem_valor`     | (a partir do sem_atalhos) golpes do tamanho de um Pix comum, e não ~4,5x | 1,9% |
| `com_inativos`  | (a partir do sem_atalhos) + 30% das pessoas quase não usam Pix  | 1,9%   |
| intermediário (`realista`) | + fraudes 3x mais raras                                         | 0,6%   |
| `repasse_lento` | + laranjas esperam ~6 h de atividade (e não ~30 min) antes de repassar | 0,6% |
| `negativos_dificeis` | (a partir do intermediário) + contas legítimas parecidas com fraude: comércios que pagam salário e fornecedor, vaquinhas, quem repassa o salário em poucas horas | 0,6% |
| `quadrilhas_realistas` | (a partir do intermediário) + quadrilhas que se escondem melhor: metade das laranjas com histórico legítimo, quatro formas de lavagem, coletora que saca para corretora | 0,7% |
| realista (BCB) (`calibrado`) | tudo junto, com os números do Banco Central (valores, fração de Pix para empresas) e 10 mil pessoas em vez de 2 mil | 0,15% |

Os três últimos são os **cenários de realismo**: cada um liga uma parte do que o gerador
ainda simplificava, e o realista (BCB) é o mais próximo do Pix real.

Até 17/12/2026, o intermediário se chamava "realista" e o realista (BCB), "calibrado". Só o nome
mostrado mudou: as chaves em `configs/cenarios.yaml`, os arquivos e as colunas dos resultados
continuam com `realista` e `calibrado`. Eles são discutidos no
item 2.7.

Com os golpes no horário comercial, os repasses também seguem o perfil horário: o atraso
de cada repasse é contado num "relógio de atividade", que anda devagar de madrugada.

![Average precision por cenário](../reports/04_avaliacao/figures/cenarios_average_precision.png)

**2.1. O desempenho do tabular desaba quando os atalhos somem.** Com o DBSCAN, a AP do
tabular cai de 0,76 (`base`) para 0,46 sem o horário, 0,59 sem a idade, 0,24 sem os dois,
0,15 com pessoas inativas e 0,11 no intermediário. Os atributos de grafo quase não mudam
nos quatro primeiros cenários (0,43 a 0,44). Em `sem_idade` eles são **idênticos** aos
do `base`, porque só a idade das contas muda e os Pix são os mesmos.

**2.2. A comparação tabular × grafo se inverte.** Diferença de AP `grafo − tabular`, e em
quantas das 100 sementes o lado que ganhou na média venceu
([`cenarios_comparacoes.csv`](../reports/04_avaliacao/results/cenarios_comparacoes.csv)).
Todas as diferenças são significativas (p de Holm < 0,001):

| Cenário         | Isolation Forest          | DBSCAN                     |
|-----------------|---------------------------|----------------------------|
| `base`          | −0,03 (tabular 69/100)    | −0,32 (tabular 100/100)    |
| `sem_horario`   | +0,16 (grafo 100/100)     | −0,03 (tabular 66/100)     |
| `sem_idade`     | +0,14 (grafo 100/100)     | −0,16 (tabular 96/100)     |
| `sem_atalhos`   | +0,27 (grafo 100/100)     | +0,19 (grafo 100/100)      |
| `sem_valor`     | +0,23 (grafo 100/100)     | +0,26 (grafo 100/100)      |
| `com_inativos`  | +0,20 (grafo 100/100)     | +0,18 (grafo 100/100)      |
| intermediário      | +0,14 (grafo 100/100)     | +0,11 (grafo 93/100)       |
| `repasse_lento` | +0,15 (grafo 100/100)     | +0,12 (grafo 95/100)       |
| `negativos_dificeis` | +0,04 (grafo 98/100) | +0,01 (grafo 71/100)       |
| `quadrilhas_realistas` | +0,12 (grafo 100/100) | +0,11 (grafo 95/100)     |
| realista (BCB)     | −0,05 (tabular 97/100)    | −0,06 (tabular 100/100)    |

Com o DBSCAN, a idade da conta sozinha já basta para o tabular vencer, e sem o horário o
tabular fica só um pouco à frente (−0,03). Com os dois atalhos desligados, o grafo vence
com os dois detectores em todos os cenários seguintes **até o `quadrilhas_realistas`**; no
realista (BCB), a vantagem se inverte (item 2.7).

**O que mudou de 10 para 100 sementes (dezembro de 2026).** Nenhuma conclusão mudou; as
médias mudaram no máximo 0,045 (0,04 no Isolation Forest e no DBSCAN). Três detalhes ficaram mais precisos: no `base`, a pequena
vantagem do tabular com Isolation Forest (−0,03) passou a ser significativa; no
`sem_horario` com DBSCAN, o que era empate virou uma vantagem pequena do tabular (−0,03,
antes −0,02 n.s.); e no intermediário e no `repasse_lento` com DBSCAN, o grafo vence em 93 e
95 das 100 sementes, e não em todas, como as 10 sementes sugeriam.

**2.3. O valor inflado dos golpes não explica a vantagem do grafo.** No `sem_valor`, os
atributos de valor perdem o sinal: o efeito de `amount_received` vai de 0,75 para −0,10,
o do [PageRank](glossario/pagerank.md) (ponderado pelo valor) de 0,73 para 0,14 e o do `oddball_ew` de 0,94 para
0,40. O tabular cai de 0,24 para 0,15 (DBSCAN), mas o grafo quase não muda (0,43 → 0,41)
e o `completo` com DBSCAN fica igual (0,61 → 0,62).

**2.4. Juntar tudo é o mais robusto.** Nos oito primeiros cenários, o `completo` com DBSCAN
tem a maior AP em cinco. As exceções são `com_inativos` (5º lugar) e intermediário (2º lugar), em que o
`temporal` com Isolation Forest vence, e `repasse_lento`, em que empata com o `completo` no
LOF (0,473 contra 0,474). Ele supera o tabular em todos os cenários; no `base`, por só
+0,01. No intermediário, tem AP 0,52 [0,51; 0,53], cerca de 85 vezes o
acaso (0,006), e precision@k 0,56: das contas no topo da fila, mais da metade é fraude.

**2.5. Os atributos temporais são fortes, mas dependem do repasse rápido.** O conjunto
`temporal` ([tempo de permanência](glossario/tempo-de-permanencia.md) do dinheiro e pico
diário de pagadores) é o mais estável
nos sete primeiros cenários (Isolation Forest: AP de 0,56 a 0,62) e o melhor sozinho no
intermediário (0,59). Quando as laranjas esperam ~6 h, cai para 0,41. Mesmo assim, o tempo de
permanência continua separando bem (δ = −0,75): 6 h ainda é rápido perto das pessoas
comuns, que passam dias sem repassar.

**2.6. Contas inativas também afetam os atributos de grafo.** Pessoas que quase não usam
Pix têm grau e k-núcleo baixos, como as contas de fraude. Com elas, o efeito do
`out_degree` cai de −0,86 para −0,43, o do `core_number` de −0,93 para −0,72, e a
intermediação (`betweenness`) deixa de separar os grupos (de −0,34 para ~0). O
`grafo_avancado` com Isolation Forest cai de 0,59 para 0,44.

**2.7. Nos cenários de realismo, só os atributos temporais se sustentam.** Os três
cenários novos foram rodados em dezembro de 2026, com 100 sementes cada. AP média
(Isolation Forest e DBSCAN; o acaso é a taxa de fraude, na última linha):

| Atributos | intermediário | `negativos_dificeis` | `quadrilhas_realistas` | realista (BCB) |
|---|:---:|:---:|:---:|:---:|
| tabular, DBSCAN | 0,11 | 0,06 | 0,09 | 0,08 |
| grafo, DBSCAN | 0,22 | 0,07 | 0,21 | 0,02 |
| completo, DBSCAN | 0,52 | 0,31 | 0,42 | 0,14 |
| **temporal, Isolation Forest** | **0,59** | **0,58** | **0,63** | **0,29** |
| *acaso* | *0,006* | *0,006* | *0,007* | *0,0015* |

* **Contas legítimas parecidas com fraude derrubam o grafo.** No `negativos_dificeis`, a
  AP do `grafo` com DBSCAN cai de 0,22 para 0,07 e a do `completo`, de 0,52 para 0,31. Os
  comércios que pagam salário e as vaquinhas têm a mesma forma de leque que uma coletora ou
  uma laranja. O grafo ainda vence o tabular, mas por quase nada (+0,01 no DBSCAN).
* **Quadrilhas que se escondem melhor não mudam o quadro.** O `quadrilhas_realistas` fica
  perto do intermediário em quase tudo (`completo` com DBSCAN: 0,42 contra 0,52), e o grafo
  segue vencendo o tabular (+0,11 a +0,12, 95 a 100 de 100 sementes).
* **No realista (BCB), a vantagem do grafo se inverte.** Os atributos de grafo sozinhos
  ficam abaixo dos tabulares com os dois detectores (−0,05 e −0,06, tabular vence em 97 e
  100 de 100 sementes) e mal passam do acaso (AP 0,02, contra 0,0015). O `completo` com
  DBSCAN (0,14) ainda é cerca de 95 vezes o acaso, mas o melhor é o `temporal` com
  Isolation Forest (0,29, cerca de 190 vezes o acaso).
* **Por que, se os atributos de grafo continuam separando as fraudes?** No realista (BCB), o
  delta de Cliff do PageRank (0,90), do `oddball_ew` (0,99) e do agrupamento (−0,89) é tão
  grande quanto no intermediário. A hipótese era que comércios e organizadores de vaquinha
  enchiam o topo da fila. Ela foi testada e está **só em parte certa**: ver o item 2.8.
* **O que isso muda na conclusão:** "os grafos vencem quando os atalhos somem" vale até o
  `quadrilhas_realistas`, mas não no cenário mais próximo do Pix real. Lá, o sinal mais
  forte é o **tempo** (o dinheiro fica pouco na conta: δ = −0,97 no realista (BCB)), e o
  grafo ajuda só junto com os outros atributos.

**2.8. O grafo perde no realista (BCB) por duas mudanças somadas: as rotinas legítimas o
derrubam, e os valores do Banco Central fortalecem o tabular.** Nenhuma das duas inverte o
resultado sozinha. O teste usa 30 sementes, as mesmas 30 primeiras do item 2.7
([`investigar_calibrado.py`](../scripts/05_interpretacao/investigar_calibrado.py)).

A [AP](glossario/average-precision.md) cai sozinha quando a fraude fica mais rara. Para
comparar cenários, a tabela usa a AP que cada fila teria se as fraudes fossem 0,6% das
contas, como no intermediário. Só esse ajuste leva o grafo no realista (BCB) de 0,02 para 0,07: a
raridade explica uma parte da queda, mas não a maior
([`calibrado_resumo.csv`](../reports/05_interpretacao/results/calibrado_resumo.csv)).

| Cenário (AP com 0,6% de fraude) | grafo, IF | tabular, IF | grafo, DBSCAN | tabular, DBSCAN |
|---|:---:|:---:|:---:|:---:|
| intermediário | 0,21 | 0,05 | 0,22 | 0,10 |
| intermediário + rotinas legítimas | **0,06** | 0,03 | **0,06** | 0,06 |
| intermediário + só os salários | 0,06 | 0,03 | 0,07 | 0,06 |
| intermediário + só os fornecedores | 0,10 | 0,04 | 0,12 | 0,07 |
| intermediário + valores do BCB | 0,25 | **0,25** | 0,26 | **0,26** |
| realista (BCB) | 0,07 | 0,20 | 0,07 | 0,26 |
| realista (BCB) − rotinas legítimas | 0,25 | 0,28 | 0,28 | 0,36 |
| realista (BCB) − valores do BCB | 0,06 | 0,03 | 0,06 | 0,09 |

*IF é o Isolation Forest. "Rotinas legítimas" são salários, fornecedores, vaquinhas e
calendário semanal; "valores do BCB" são os tickets médios, o valor dos golpes e a fração de
Pix para empresas.*

![Qual mudança derruba o grafo](../reports/05_interpretacao/figures/calibrado_mudancas.png)

* **O que derruba o grafo são os salários e, depois, os fornecedores.** Ligar só os salários
  no intermediário já tira 0,15 (IF) e 0,14 (DBSCAN) de AP do grafo, nas 30 sementes. Vaquinhas
  e calendário quase não mudam nada (no máximo −0,02). No realista (BCB), tirar só os salários
  devolve pouco (+0,06 e +0,05), porque as outras rotinas continuam lá; tirar as quatro
  devolve +0,18 e +0,21.
* **O que levanta o tabular são os valores.** No intermediário, o golpe médio é ~3 vezes o Pix
  comum; com os números do BCB, ~9 vezes, e o valor sozinho passa a denunciar a fraude
  (+0,20 no IF e +0,16 no DBSCAN). Com o DBSCAN, a rede 5 vezes maior também ajuda (+0,09).
* **Desfazer uma mudança só também não resolve tudo.** Sem as rotinas legítimas, o grafo
  empata com o tabular no IF (p de Holm 0,49), mas ainda perde por 0,08 no DBSCAN. Sem os
  valores do BCB, vence por 0,03 no IF e perde por 0,02 no DBSCAN
  ([`calibrado_comparacoes.csv`](../reports/05_interpretacao/results/calibrado_comparacoes.csv)).
* **Comércios enchem o topo da fila, mas isso não explica a inversão.** Entre as legítimas
  à frente da fraude mediana, eles são 62% (IF) e 39% (DBSCAN), contra 5% das contas. Só que
  no intermediário, onde o grafo vence, já eram 84% e 56%. Os organizadores de vaquinha, a outra
  metade da hipótese, são de 1% a 3%. O que muda é o tamanho da fila: 339 e 391 legítimas à
  frente, contra 24 e 20 numa rede 5 vezes menor
  ([`calibrado_fila.csv`](../reports/05_interpretacao/results/calibrado_fila.csv)).

![Quem está à frente das fraudes](../reports/05_interpretacao/figures/calibrado_fila.png)

**Separar pessoa física (PF) de empresa (PJ) ajuda muito, mas não devolve a vantagem ao
grafo.** O banco sabe o tipo da conta, então dá para comparar cada uma só com as do mesmo
tipo. AP sem ajuste de taxa, na ordem IF / DBSCAN:

| Variante | grafo, intermediário | grafo, realista (BCB) | tabular, realista (BCB) | completo, realista (BCB) | temporal, realista (BCB) |
|---|:---:|:---:|:---:|:---:|:---:|
| original | 0,21 / 0,22 | 0,02 / 0,02 | 0,08 / 0,08 | 0,06 / 0,14 | 0,27 / 0,24 |
| posição na fila dentro do tipo | 0,48 / 0,37 | 0,05 / 0,03 | 0,11 / 0,10 | 0,30 / 0,22 | **0,44** / 0,42 |
| atributos padronizados por tipo | 0,66 / 0,63 | 0,06 / 0,04 | 0,10 / 0,11 | 0,34 / 0,16 | 0,37 / 0,36 |
| só PF | 0,70 / 0,67 | 0,07 / 0,05 | 0,07 / 0,13 | 0,40 / 0,18 | 0,38 / **0,44** |

* No intermediário, o grafo triplica. No realista (BCB), melhora nas 30 sementes, mas segue abaixo
  do tabular; o mais perto que chega é um empate com IF e só PF (+0,004, p de Holm 0,39). Sem
  o efeito dos comércios, quem mais aparece à frente das fraudes com IF são os
  **assalariados**: 39%, sendo 16% das contas.
* **O ganho prático está no `temporal`**: ordenar a fila dentro de cada tipo leva a AP com IF
  de 0,27 para 0,44 [0,39; 0,49], cerca de 300 vezes o acaso, e melhora nas 30 sementes
  ([`calibrado_variantes.csv`](../reports/05_interpretacao/results/calibrado_variantes.csv)).
* **Esses ganhos são otimistas.** No gerador, nenhuma conta de fraude é PJ; no Pix real,
  golpistas também usam empresas. Além disso, a melhor variante foi escolhida nas mesmas
  sementes em que foi medida. O item 2.10 mede o ganho sem esses dois otimismos.
* **Que atributos o salário confunde?** A hipótese desta seção era o agrupamento, o OddBall e
  o k-núcleo. O item 2.9 a testou: o agrupamento quase não muda, e os outros dois nem fazem
  parte do conjunto `grafo`, que é o que cai. Quem muda é a intermediação.

**2.9. O salário confunde a intermediação e, em segundo lugar, o PageRank.** Cada rede foi
comparada com ela mesma: os atributos de grafo calculados com todos os Pix e de novo sem os de
salário, em 30 sementes
([`investigar_salario.py`](../scripts/05_interpretacao/investigar_salario.py)). Como o resto da
rede é idêntico, toda diferença vem do salário.

O [delta de Cliff](glossario/delta-de-cliff.md) abaixo compara fraudes com assalariados: 0 quer
dizer que o atributo não separa os dois, e o sinal diz quem tem o valor maior
([`salario_efeitos.csv`](../reports/05_interpretacao/results/salario_efeitos.csv)).

| Atributo, fraude × assalariado no realista (BCB) | com salário | sem salário |
|---|:---:|:---:|
| [intermediação](glossario/intermediacao.md) | **−0,24** | **+0,21** |
| [PageRank](glossario/pagerank.md) | +0,82 | +0,97 |
| grau de entrada | −0,26 | −0,13 |
| grau de saída | −0,32 | −0,30 |
| [agrupamento](glossario/coeficiente-de-agrupamento.md) | −0,92 | −0,94 |
| grau médio dos vizinhos | −0,77 | −0,75 |

![O que o salário faz com os atributos de grafo](../reports/05_interpretacao/figures/salario_atributos.png)

* **A intermediação troca de sinal.** Sem o salário, as fraudes ficam mais vezes no caminho
  entre outras contas; com ele, quem fica são os assalariados. A explicação provável está no
  desenho da rede: sem a folha, o comércio quase só recebe, e os caminhos terminam nele. Com a
  folha, tudo o que chega ao comércio passa a seguir pelos funcionários.
* **Ela carrega a maior parte do prejuízo.** Limpar só a intermediação leva a AP do grafo no
  realista (BCB) de 0,018 para 0,034 (Isolation Forest) e 0,036 (DBSCAN), quase o mesmo que limpar
  os seis atributos (0,037 e 0,034). No intermediário com salários, ela recupera 0,06 dos 0,15
  perdidos com IF, e o PageRank, 0,03. Limpar só o agrupamento muda no máximo 0,001
  ([`salario_trocas.csv`](../reports/05_interpretacao/results/salario_trocas.csv)).
* **Dá para corrigir sem saber o que é salário.** O banco não tem essa etiqueta, mas sabe quem é
  empresa. Calcular os atributos de grafo **sem os Pix enviados por PJ** leva a AP no realista (BCB)
  de 0,018 para **0,079** (IF) e **0,086** (DBSCAN), nas 30 sementes. É mais que tirar só os
  salários, porque os pagamentos a fornecedores saem junto
  ([`salario_resumo.csv`](../reports/05_interpretacao/results/salario_resumo.csv)).
* **Ainda é pouco:** 0,086 é ~57 vezes o acaso (0,0015), perto do tabular (0,08) e longe dos 0,27
  do `temporal`. A correção também ignora o dinheiro que sai de uma empresa de fachada.

**2.10. O ganho de ordenar a fila dentro de cada tipo de conta só existe se a fraude quase não
usar empresas.** Com 25% das contas abertas para a fraude em nome de empresa, sobra parte dele;
com 50%, some; com 100%, vira perda. O teste usa o realista (BCB) em **30 sementes novas** (101 a
130), para não medir a variante nas redes em que ela foi escolhida
([`avaliar_fraude_pj.py`](../scripts/05_interpretacao/avaliar_fraude_pj.py)).

AP do conjunto `temporal`, conforme a fração das contas de fraude que são PJ de fachada
([`fraude_pj_resumo.csv`](../reports/05_interpretacao/results/fraude_pj_resumo.csv)):

| Variante, detector | 0% | 25% | 50% | 50%, com clientes | 100% |
|---|:---:|:---:|:---:|:---:|:---:|
| original, IF | 0,28 | 0,28 | 0,28 | 0,23 | 0,28 |
| posição na fila dentro do tipo, IF | **0,46** | **0,39** | 0,31 | 0,28 | 0,19 |
| atributos padronizados por tipo, IF | 0,40 | 0,36 | 0,30 | 0,28 | 0,23 |
| original, DBSCAN | 0,25 | 0,25 | 0,25 | 0,20 | 0,25 |
| posição na fila dentro do tipo, DBSCAN | 0,44 | 0,33 | 0,23 | 0,23 | 0,09 |
| atributos padronizados por tipo, DBSCAN | 0,36 | 0,56 | **0,64** | **0,53** | **0,45** |

*"Com clientes": cada empresa de fachada recebe ~20 Pix de pessoas comuns, para parecer um negócio.
A fila original não usa o tipo da conta, por isso não muda com a fração de PJ.*

![Separar PF de PJ quando a fraude usa empresas](../reports/05_interpretacao/figures/fraude_pj.png)

* **O ganho de 0,27 para 0,44 era real, mas dependia da hipótese do gerador.** Em sementes novas e
  sem empresas na fraude, ele se repete: 0,28 para 0,46 com Isolation Forest, nas 30 sementes. Com
  50% de PJ, a diferença é de +0,02 (p de Holm 0,98); com 100%, −0,10. Jogar as empresas para o fim
  da fila ("só PF") tem o mesmo defeito.
* **Padronizar os atributos dentro do tipo é mais seguro que reordenar a fila.** Com o DBSCAN, ganha
  da fila original em todas as frações, nas 30 sementes (+0,11 a +0,39). Com o Isolation Forest,
  ganha até 25% e perde um pouco com 100% (−0,05).
* **O 0,64 também é otimista.** No gerador, os comércios de verdade são todos parecidos, então uma
  empresa que repassa dinheiro salta aos olhos entre eles. Empresas reais variam muito mais. Essa
  variante foi destacada depois de ver os números, então falta confirmá-la em outras sementes.
* **O grafo recupera a vantagem com as duas correções juntas** (sem os Pix enviados por PJ e com a
  fila por tipo). Com Isolation Forest, vai de 0,02 para 0,39 sem fraude PJ e para 0,14 com metade,
  contra 0,09 e 0,04 do tabular com a mesma fila; vence em todas as frações (p de Holm ≤ 0,001). Com
  o DBSCAN, só vence sem fraude PJ; com 25% ou mais, empata
  ([`fraude_pj_conjuntos.csv`](../reports/05_interpretacao/results/fraude_pj_conjuntos.csv)). Isso
  corrige a conclusão do item 2.8, que só tinha testado a fila.

**2.11. Com a taxa real de golpes (dezembro de 2026).** O cenário `pix_real` leva o realista (BCB) até 4,7 golpes a cada
100 mil Pix, perto dos ~5 do Banco Central. Com DBSCAN, o tabular cai para 0,7 fraude entre as 50 contas mais
suspeitas, e o grafo com tempo (`completo_tempo`) acha **12,4 de ~15** (AP 0,22, cerca de 1.400 vezes o acaso, 10 redes).
O Isolation Forest não acha nenhuma. Os números são os mesmos no Windows e no Ubuntu
([rodadas nos três ambientes](rodadas-nos-tres-ambientes.md)).

### Quais atributos separam fraude de normal em cada cenário

[Delta de Cliff](glossario/delta-de-cliff.md) médio (fraude × normal) de cada atributo
([`cenarios_efeitos.csv`](../reports/04_avaliacao/results/cenarios_efeitos.csv)):

![Delta de Cliff por cenário](../reports/04_avaliacao/figures/cenarios_efeitos.png)

* `night_ratio` (0,67 → −0,11) e `account_age_days` (−0,71 → −0,02) perdem o efeito
  exatamente nos cenários que desligam o atalho correspondente. Isso confirma que esses
  sinais eram construídos. No `repasse_lento`, o `night_ratio` fica em 0,00: o cenário
  mede só o efeito da demora.
* Separam bem (|δ| ≥ 0,47) em **todos** os cenários: `clustering` (≈ −0,9),
  `avg_neighbor_degree`, `core_number`, `oddball_en` e `dwell_time_min`. O
  `max_amount_received` também, mas o sinal se inverte no `sem_valor` (as contas
  fraudulentas recebem poucos Pix, então o maior deles fica menor que o das pessoas comuns).

## 3. O gerador comparado com o Pix real

O [notebook 01](../notebooks/01_analise_exploratoria.ipynb) confronta o gerador com as
estatísticas abertas do Pix [`data/bcb/`](../data/README.md):

| | BCB (06/2025 a 04/2026) | Gerador |
|---|---|---|
| Pix de pessoa física para empresa | 49% | 40% |
| Ticket médio P2P / P2B | R$ 257 / R$ 114 | R$ 101 / R$ 99 |
| Golpes (contestações aceitas) a cada 100 mil Pix | ~5 | ~530 |
| Valor médio de um golpe | R$ 2.277 (~9x o P2P) | R$ 305 (~3x) |

Duas leituras importam para o resto do relatório:

* a taxa de fraude do gerador é ~110 vezes a real (de propósito, para haver exemplos); o
  cenário intermediário reduz isso só 3 vezes, então **todas as métricas aqui são otimistas**;
* o gerador **não exagera** o valor dos golpes: se algo, subestima. O cenário `sem_valor`
  já tinha mostrado que a vantagem do grafo não depende desse valor.

**Para onde vai o dinheiro dos golpes.** Das contestações aceitas, só **11% do valor volta**
à vítima pelo [MED](glossario/med.md). Metade (51%) não volta por **saldo insuficiente**, ou seja, o dinheiro
já tinha saído da conta, e outros 28% são o que faltou nas devoluções parciais. É esse
problema que a seção 5 mede.

## 4. Perfis: o que distingue cada papel, e quem os detectores encontram

No cenário `sem_atalhos` ([notebook 02](../notebooks/02_perfis_de_fraude.ipynb)):

| Papel | Assinatura (delta de Cliff contra as contas legítimas) |
|-------|--------------------------------------------------------|
| laranja | repassa quase na hora (tempo de permanência −1,00), `pass_through` +0,83, vizinhança em estrela (OddBall +0,84, agrupamento −0,82, k-núcleo −0,87) |
| intermediário | extremo em quase tudo: valores +0,98, `pass_through` +0,96, um único pagador (grau de entrada −0,99) |
| coletora | recebe muito (+0,97) e **não repassa** (`pass_through` −0,88) |
| vítima | não se distingue das pessoas comuns (todos os \|δ\| < 0,25) |

Fração de cada papel entre as *k* contas mais suspeitas (*k* = nº de fraudes):

| Conjunto e modelo | laranja | intermediário | coletora | vítima |
|---|:---:|:---:|:---:|:---:|
| tabular, Isolation Forest | 0% | 33% | 33% | 0% |
| grafo, DBSCAN | 25% | 100% | 100% | 0% |
| temporal, Isolation Forest | **79%** | 100% | 0% | 0% |
| completo, DBSCAN | 50% | 100% | 100% | 0% |

* os atributos de **grafo** encontram todos os intermediários e coletoras;
* as **laranjas são as mais difíceis**, e só os atributos **temporais** encontram a
  maioria. Isso importa porque a laranja é o primeiro salto: é nela que o dinheiro ainda
  pode ser bloqueado;
* **nenhum detector sinaliza vítimas**, o que é essencial para uso real.

## 5. Detecção a tempo: o dinheiro ainda estava lá?

Rodando os detectores a cada 6 horas (só com os Pix feitos até ali) e bloqueando cada
conta no corte em que ela é sinalizada
([`avaliar_deteccao_online.py`](../scripts/04_avaliacao/avaliar_deteccao_online.py), 3 sementes por
cenário). O "oráculo" sinaliza toda conta fraudulenta no primeiro corte depois do golpe:
é o teto imposto pela frequência dos cortes.

![Detecção a tempo](../reports/04_avaliacao/figures/online_deteccao.png)

No cenário `sem_atalhos` (43 contas fraudulentas e ~R$ 70 mil roubados por semente):

| Conjunto e modelo | detectadas em 72 h | atraso mediano | dinheiro retido (saque em 1 h) |
|---|:---:|:---:|:---:|
| tabular, DBSCAN | 46% | 22 h | 45% |
| grafo, DBSCAN | 64% | 13 h | 68% |
| temporal, DBSCAN | 87% | **3,0 h** | 83% |
| completo, DBSCAN | **93%** | 3,0 h | 82% |
| oráculo | 100% | 2,5 h | 90% |

* o **atraso** é o que separa as abordagens: com atributos tabulares, a conta só é
  sinalizada quase um dia depois do golpe, quando o dinheiro já saiu; com os temporais, em
  cerca de 3 horas, perto do teto de 2,5 h imposto pelos cortes de 6 h;
* mesmo o oráculo não retém 100% com saque em 1 h: as laranjas repassam em ~30 minutos,
  antes do primeiro corte. O que o bloqueio salva, em boa parte, são os **golpes
  seguintes** que chegariam à mesma conta;
* no intermediário tudo piora, e os atributos temporais passam à frente: o melhor detecta 65%
  em 72 h (temporal, Isolation Forest) e o melhor retém 59% do dinheiro (temporal,
  DBSCAN), contra 93% e 82% do `completo` no `sem_atalhos`;
* com 3 sementes, essas diferenças são descritivas: o menor p possível no teste pareado é
  0,25.

### 5.1. Olhar de hora em hora e contar rajadas dobra o dinheiro retido; os vizinhos suspeitos, não

**No realista (BCB), com DBSCAN, o dinheiro retido vai de 41% para 84%** quando a fila é refeita a cada
hora, em vez de a cada 6 h, e os atributos temporais ganham rajadas de 1 hora. A equipe quase não
trabalha mais: 30 contas diferentes revisadas, contra 26
([`avaliar_janelas_de_1h.py`](../scripts/04_avaliacao/avaliar_janelas_de_1h.py)). Foram testados dois
acréscimos ([`pixfraud.bursts`](../src/pixfraud/bursts.py)):

* **hora**: o máximo de pagadores diferentes em 1 hora, o máximo de pagadores que nunca tinham pago
  a conta e a fração dos Pix recebidos que vem de pagador novo;
* **grupo**: entre as 5% contas mais suspeitas numa primeira passada, quantas são vizinhas da conta,
  quantas ligações há entre elas e quantos ciclos curtos passam por ali.

**Ao longo do tempo** (10 sementes, atributos temporais, saque em 1 h). Cada lista tem k contas, o nº
de fraudes do mês
([`janelas_1h_online_resumo.csv`](../reports/04_avaliacao/results/janelas_1h_online_resumo.csv)):

| Dinheiro retido, DBSCAN | intermediário: original | + hora | + grupo | realista (BCB): original | + hora | + grupo |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| cortes de 6 h | 55% | 64% | 61% | 41% | 72% | 26% |
| cortes de 1 h | 75% | **82%** | 76% | 61% | **84%** | 36% |
| cortes de 1 h, lista 6 vezes menor | 15% | 7% | 8% | 0% | 1% | 15% |

![Janelas de 1 hora e atributos de grupo](../reports/04_avaliacao/figures/janelas_1h.png)

* **Refazer a fila a cada hora é o ganho mais seguro.** Com os atributos temporais originais, retém de
  0,19 a 0,23 a mais do dinheiro nos dois cenários e nos dois detectores, nas 10 sementes (p de Holm
  0,008), revisando só 2 a 4 contas diferentes a mais no mês. Quase não acha **mais** fraudes (+0,02 a
  +0,08): acha as mesmas **antes**.
* **Encurtar a lista na mesma proporção estraga tudo.** As mesmas poucas contas legítimas ficam no
  topo hora após hora e ocupam as vagas: no realista (BCB) com DBSCAN, só 3,5 contas diferentes aparecem
  no mês inteiro. Na prática, a conta já revisada e liberada deveria sair da lista, e isso não foi
  simulado.
* **As rajadas ajudam o DBSCAN e atrapalham o Isolation Forest.** No realista (BCB), com cortes de 1 h, o
  DBSCAN ganha +0,22 de dinheiro retido (p de Holm 0,03) e o Isolation Forest perde 0,29. A
  explicação provável é o comércio, que recebe de muita gente nova em 1 hora: no Isolation Forest,
  esses valores altos viram o principal sinal de estranheza.

**Com o mês inteiro** (30 sementes, AP;
[`janelas_1h_resumo.csv`](../reports/04_avaliacao/results/janelas_1h_resumo.csv)):

| Fila, conjunto e detector | intermediário: original | + hora | + grupo | realista (BCB): original | + hora | + grupo |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| normal, temporal, DBSCAN | 0,50 | **0,60** | 0,54 | 0,24 | **0,31** | 0,17 |
| normal, temporal, IF | **0,59** | 0,37 | 0,25 | **0,27** | 0,10 | 0,09 |
| normal, completo, DBSCAN | 0,52 | **0,57** | 0,53 | 0,14 | **0,21** | 0,13 |
| normal, completo, IF | 0,27 | **0,30** | 0,28 | 0,06 | **0,08** | 0,06 |
| por tipo de conta, completo, IF | 0,57 | **0,74** | 0,57 | 0,30 | **0,53** | 0,34 |

* **As rajadas melhoram 6 das 8 filas normais**, todas menos o `temporal` com Isolation Forest, e
  trocam quem é achado: no realista (BCB) com DBSCAN, o `temporal` passa de 0% para 78% das coletoras e
  de 2% para 59% dos intermediários, mas deixa de achar as laranjas (24% para 0%)
  ([`janelas_1h_papeis.csv`](../reports/04_avaliacao/results/janelas_1h_papeis.csv)).
* **O atributo de grupo não funcionou.** Na fila normal, só melhora o `temporal` com DBSCAN no
  intermediário (+0,04); no realista (BCB), piora o `temporal` nos dois detectores (−0,08 e −0,18). Ele depende da primeira passada: quando os
  mais suspeitos são comércios e assalariados, os vizinhos deles herdam a suspeita. H8 mostrou que a
  forma é marca do grupo, mas achar o grupo exige uma primeira fila melhor, ou contas já contestadas
  (seção 6).
* **Com a fila por tipo de conta**, `completo` + hora com Isolation Forest chega a 0,53 no
  realista (BCB), entre as maiores APs sem rótulo da pesquisa nesse cenário. Vale a ressalva da seção
  2.10: aqui nenhuma fraude é empresa.

## 6. Culpa por associação: usar as contestações que já existem

Se parte das contas fraudulentas já é conhecida (por contestações no MED), a
[propagação de risco](glossario/propagacao-de-risco.md) a partir delas
([`flow.propagate_risk`](../src/pixfraud/flow.py)) encontra as
demais? Avaliação **só nas contas ainda desconhecidas**, 10 sementes
([`avaliar_propagacao.py`](../scripts/04_avaliacao/avaliar_propagacao.py)):

| Cenário | Conhecidas | Propagação | `completo`/DBSCAN | Propagação + detector |
|---|:---:|:---:|:---:|:---:|
| `sem_atalhos` | 10% | 0,45 | 0,61 | 0,63 |
| `sem_atalhos` | 25% | 0,62 | 0,57 | **0,83** |
| intermediário | 10% | 0,55 | 0,48 | **0,70** |
| intermediário | 25% | 0,70 | 0,46 | **0,95** |

A combinação (média dos percentis dos dois escores) vence o detector sozinho em três dos quatro
casos (no `sem_atalhos` com 10%, +0,02 é empate, p de Holm 0,39), e com folga quando um quarto das fraudes já é conhecido: +0,26 no `sem_atalhos`
(9 de 10 sementes) e +0,49 no intermediário (10 de 10, p de Holm 0,006). Normalizar a
propagação pelo PageRank comum (`propagacao_relativa`) não ajudou.

Isso sugere um uso prático: as contestações que o banco já recebe podem alimentar a busca
pelo resto da quadrilha, sem precisar de rótulos novos.

## 7. Contribuição de cada atributo e o teto supervisionado

Tirando um atributo de cada vez do conjunto `completo`
([`avaliar_atributos.py`](../scripts/04_avaliacao/avaliar_atributos.py), 5 sementes):

![Ablação por atributo](../reports/04_avaliacao/figures/atributos_ablacao.png)

* os que mais fazem falta: **tempo de permanência** (queda de até 0,11 de AP),
  **k-núcleo** (0,09) e **OddBall de valor** (0,09);
* o **PageRank atrapalha o DBSCAN**: tirá-lo **melhora** a AP em 0,09 (`sem_atalhos`) e
  0,15 (intermediário). Ponderado pelo valor, ele tem cauda muito pesada e distorce as
  distâncias. Vale testar um conjunto `completo` sem ele;
* o grau de entrada atrapalha o Isolation Forest (melhora de 0,06 a 0,09 ao sair).

**Teto supervisionado.** Um [Random Forest](glossario/random-forest.md) treinado com os
rótulos ([validação cruzada](glossario/validacao-cruzada.md) de 5 partes) chega a AP 1,00
no `sem_atalhos` e 0,99 no intermediário com o conjunto `completo`,
contra 0,62 e 0,53 do melhor detector não supervisionado. A distância mostra quanto se
perde por não ter rótulos, e explica por que a seção 6 melhora tanto com poucos rótulos.
Mesmo supervisionado, o grafo supera o tabular (0,78 contra 0,66 no intermediário).

### 7.1. Decidir conta por conta, com a taxa de alarmes falsos controlada

**Dá para prometer "no máximo 10% de alarmes falsos" e cumprir, mas só um modelo treinado com
fraudes passadas acha quase tudo sob essa promessa. E basta 10% das fraudes antigas nunca terem sido
descobertas para ela custar caro.** A [detecção conformal](glossario/deteccao-conformal.md) dá a cada
conta um p-valor: a fração das contas de calibração, tidas como legítimas, com escore pelo menos tão
alto. O procedimento de Benjamini-Hochberg escolhe então quantas marcar para que, em média, no
máximo uma fração $q$ das marcadas seja legítima.

O teste imita um banco que tem os meses anteriores
([`avaliar_conformal.py`](../scripts/04_avaliacao/avaliar_conformal.py)): 30 meses de teste por
cenário, cada um calibrado com os 5 meses antes dele. O Random Forest aprende com outros 5 meses,
ainda mais antigos; os outros modelos não usam rótulo. Com $q$ = 10%
([`conformal_resumo.csv`](../reports/04_avaliacao/results/conformal_resumo.csv)):

| Modelo e atributos | Calibração | intermediário: alarmes falsos | fraudes achadas | realista (BCB): alarmes falsos | fraudes achadas |
|---|---|:---:|:---:|:---:|:---:|
| Random Forest, `completo` | só legítimas | 11% | **99%** | 9% | **98%** |
| Random Forest, `temporal` | só legítimas | 10% | 83% | 7% | 63% |
| Random Forest, `completo` | 10% das fraudes passadas escondidas | 3% | 61% | 1% | 61% |
| Random Forest, `completo` | 50% escondidas | 0% | 0% | 0% | 1% |
| Isolation Forest, `temporal` | só legítimas | 9% | 34% | 2% | 7% |
| Isolation Forest, `temporal` | só legítimas, PF com PF e PJ com PJ | 9% | **83%** | 6% | 19% |
| PCA, `completo` | só legítimas | 0% | 0% | 0% | 0% |
| PCA, `completo` | só legítimas, PF com PF e PJ com PJ | 7% | 39% | 8% | 19% |

*Cada mês tem ~13 fraudes em ~2100 contas no intermediário e ~15 em ~10500 no realista (BCB). Num mês sem
nenhuma conta marcada, os alarmes falsos contam como 0%.*

![Decisão conformal](../reports/04_avaliacao/figures/conformal.png)

* **A garantia se confirma.** Em nenhuma combinação com calibração limpa o IC 95% dos alarmes falsos
  fica todo acima do $q$ pedido (5%, 10% ou 20%). É uma garantia na **média** dos meses: num mês
  isolado, a fração varia (desvio de ~11 pontos no Random Forest do intermediário, com $q$ = 10%).
* **Sem rótulo, o detector quase não marca ninguém no realista (BCB).** Com poucas fraudes em muitas
  contas, uma conta só é marcada se quase nenhuma legítima da calibração for mais estranha que ela.
  Sempre há comércios e assalariados mais estranhos. Comparar cada conta só com as do mesmo tipo
  ajuda muito, com a ressalva da seção 2.10: aqui nenhuma fraude é empresa.
* **Fraude escondida na calibração não aumenta os alarmes falsos; apaga a detecção.** As fraudes
  passadas têm escore alto, então as novas deixam de parecer raras. Com 10% escondidas, o Random
  Forest cai de 98–99% para 61%; com metade, não acha quase nada. Limpar a calibração com as
  contestações do MED (Mecanismo Especial de Devolução) vale mais que trocar de modelo.
* **O tamanho da calibração tem um mínimo.** Para marcar 15 de 10500 contas com $q$ = 10%, mesmo um
  escore perfeito precisa de ~7 mil contas legítimas
  ([`conformal.calibration_needed`](../src/pixfraud/conformal.py)); para marcar uma só, ~105 mil.
* **Isto é otimista para o Pix real.** Os meses saem do mesmo gerador, com os mesmos golpes; a
  garantia supõe que o mês atual se parece com os anteriores. O Random Forest também aprendeu com
  **todas** as fraudes antigas rotuladas. Meses de teste vizinhos dividem parte da calibração, então
  os 30 não são totalmente independentes.

## 8. Validação externa: AMLworld

**Num dataset que não fomos nós que geramos, o grafo ajuda com o DBSCAN, mas não com o Isolation
Forest, e tudo fica muito mais difícil que no sintético.** O melhor resultado tem AP 0,072, cerca de 5
vezes o acaso.

É a mesma configuração, sem reajuste, sobre o AMLworld (HI-Small): transferências ACH e Wire, as mais
parecidas com o Pix, em **todas as moedas**, com os valores convertidos para dólar pelo câmbio do
próprio arquivo. São 4 janelas de 3 dias, de 49 mil a 206 mil contas cada
([`avaliar_externo.py`](../scripts/04_avaliacao/avaliar_externo.py)). Em média, 1,4% das contas de
uma janela estão envolvidas em lavagem
([`amlworld_pix_moedas_resumo.csv`](../reports/amlworld/results/amlworld_pix_moedas_resumo.csv)).

| Conjunto e modelo | AP média | vezes o acaso | AP antes, só com dólar |
|---|:---:|:---:|:---:|
| grafo_avancado, DBSCAN | **0,072** | 5,1 | 0,042 |
| grafo, DBSCAN | 0,071 | 5,0 | 0,038 |
| completo, DBSCAN | 0,065 | 4,6 | 0,041 |
| tabular, Isolation Forest | 0,056 | 3,9 | 0,029 |
| grafo, Isolation Forest | 0,052 | 3,7 | 0,039 |
| tabular, DBSCAN | 0,038 | 2,7 | 0,026 |
| temporal, Isolation Forest | 0,032 | 2,2 | 0,027 |
| temporal, DBSCAN | 0,030 | 2,1 | 0,024 |

* **Com o DBSCAN, o grafo supera o tabular nas 4 janelas** (+0,032 de AP, quase o dobro).
* **Com o Isolation Forest, empata**: −0,003 de AP, e o grafo vence em 2 das 4 janelas.
* **Com 4 janelas, o teste pareado não pode dar significativo**: o menor p possível é 0,125. As janelas
  de 1 dia, abaixo, resolvem isso
  ([`amlworld_pix_moedas_comparacoes.csv`](../reports/amlworld/results/amlworld_pix_moedas_comparacoes.csv)).
* **O conjunto temporal, o melhor no nosso realista (BCB), é o pior aqui.** Combina com o que os testes por
  padrão mostram abaixo: nesta lavagem, o dinheiro não sai depressa.
* **Por tipologia**, o `grafo` com DBSCAN acha 40% das contas de padrão aleatório, 35% dos ciclos e dos
  leques de saída e 33% do espalha-e-junta. Bipartido (13%) e pilha (11%) quase escapam
  ([`amlworld_pix_moedas_tipologias.csv`](../reports/amlworld/results/amlworld_pix_moedas_tipologias.csv)).

**O que mudou em 14/12/2026.** A tabela anterior usava só pagamentos em dólar. As tentativas de lavagem
usam várias moedas, e com uma só 14 das 370 ficavam inteiras; com todas, são 358
([`h8_recorte.csv`](../reports/amlworld/results/h8_recorte.csv)). Com as quadrilhas inteiras, a AP
sobe em todos os conjuntos da tabela. **Uma conclusão mudou:** antes o grafo vencia o tabular com os dois
detectores; agora só com o DBSCAN. No Isolation Forest, quem mais ganhou foi o tabular (de 0,029 para
0,056).

**Com janelas de 1 dia, o grafo vence o tabular nas 10 janelas, com os dois detectores.** São 10
repetições em vez de 4, e a diferença passa a ser significativa (Wilcoxon pareado, p de Holm 0,02 em
todas as linhas). O preço é a AP, que cai; uma explicação provável é que num dia só se vê um pedaço de cada lavagem, que
lá costuma durar cerca de 3 dias. A melhor
combinação (`grafo_avancado`, DBSCAN) fica em 0,030, 3,6 vezes o acaso, com 0,8% das contas envolvidas em
lavagem.

| Recorte de 1 dia | Isolation Forest: tabular → grafo | DBSCAN: tabular → grafo |
|---|:---:|:---:|
| todas as moedas ([`amlworld_pix_moedas_1dia_comparacoes.csv`](../reports/amlworld/results/amlworld_pix_moedas_1dia_comparacoes.csv)) | 0,020 → 0,029 (10 de 10) | 0,019 → 0,026 (10 de 10) |
| só dólar ([`amlworld_pix_1dia_comparacoes.csv`](../reports/amlworld/results/amlworld_pix_1dia_comparacoes.csv)) | 0,013 → 0,024 (10 de 10) | 0,014 → 0,017 (10 de 10) |

As 10 janelas são dias seguidos da mesma rede, com contas em comum, então não são tão independentes
quanto 10 redes sorteadas. O empate do Isolation Forest em 3 dias continua valendo para aquele tamanho de
janela, e não testamos por quê.

A distância para o sintético (AP de 0,5 a 0,8) tem explicações plausíveis, não testadas: o AMLworld
trata de lavagem, e não de golpes contra vítimas; as contas de lavagem têm bastante movimento comum; e
o rótulo marca como suspeita toda conta que tocou uma transação de lavagem.

**Os testes por padrão de fraude (H8) repetidos no AMLworld** usam o recorte em todas as moedas,
uma rede só de 253 mil contas
([`testes_por_padrao_externo.py`](../scripts/02_exploracao/testes_por_padrao_externo.py)). O que
se sustenta fora do nosso gerador:

* **Atravessar dinheiro é marca de lavagem; repassar rápido, não.** Contra contas legítimas com o
  mesmo nº de parceiros, quem está no meio da lavagem repassa uma fração maior do que recebe
  (delta de Cliff de +0,55 a +0,59 em 4 das 5 tipologias). Já o tempo de permanência do dinheiro
  não separa (de −0,33 a +0,01): no espalha-e-junta, o dinheiro fica ~2 dias, mais que nas
  legítimas. No sintético, esse tempo é o sinal mais forte, **porque nós o pusemos lá**.
* **Caminhos paralelos denunciam a origem do espalha-e-junta** quase sem erro (delta +0,99 contra
  contas de mesmo grau).
* **Forma é marca do grupo, não da conta**, como no sintético: os ciclos curtos são muito mais
  comuns que no acaso, mas uma conta de um ciclo não tem mais ciclos que uma legítima de mesmo
  grau (−0,01).
* **Os modelos acham de 7% a 57% de cada tipologia**, contra 2,2% num sorteio. PCA, kNN e DBSCAN
  acham mais da metade dos ciclos (54% a 57%) e 43% a 46% do espalha-e-junta. Bipartido (no máximo
  14%) e pilha (19%) são os que mais escapam.

Detalhes, tabela e ressalvas em [testes por padrão](testes-por-padrao.md).

**Com todas as formas de pagamento** (sem restringir a ACH/Wire; mesmas 4 janelas, agora
de 1 dia, por causa do tamanho — 100 a 134 mil contas cada), a fraude fica ainda mais rara
(0,33% das contas, contra 1,6% na versão só-transferências) e a AP cai junto: a melhor
combinação (`completo`, Isolation Forest) fica em 0,011, ainda assim **3,5 vezes o acaso**.
A vantagem do grafo fica mais fraca e menos consistente aqui: com o Isolation Forest,
`grafo` supera `tabular` nas 4 janelas (+0,006 de AP); com o DBSCAN, empata (2 de 4,
diferença de −0,001). Cheque, dinheiro em espécie e cartão parecem diluir o sinal
estrutural que as transferências eletrônicas preservam — mais um motivo para preferir
ACH/Wire como a comparação principal com o Pix. Este teste ainda é só com dólar, então sofre do
mesmo corte das quadrilhas.

## 9. FRAUDAR: blocos densos acham quadrilhas, mas não sozinhos

O [FRAUDAR](glossario/fraudar.md) procura, um depois do outro, os subgrafos mais densos,
com pesos que ignoram pagamentos a contas muito procuradas (camuflagem). Não usa rótulos
nem atributos, só a estrutura ([`avaliar_fraudar.py`](../scripts/04_avaliacao/avaliar_fraudar.py), 10
sementes). Cada conta recebe a densidade do bloco em que está; blocos com mais de 5% das
contas não pontuam, porque no Pix o primeiro "bloco" é quase a rede legítima inteira.

| AP média | `base` | `sem_atalhos` | `com_inativos` | intermediário |
|---|:---:|:---:|:---:|:---:|
| FRAUDAR | 0,55 | 0,54 | 0,15 | 0,04 |
| completo, DBSCAN | 0,78 | 0,63 | 0,42 | 0,50 |
| **combinado** (média dos percentis) | **0,89** | **0,82** | **0,52** | 0,35 |

* **Sozinho, perde** para o melhor detector em todos os cenários; no `sem_atalhos` a
  diferença não é significativa (vence em 4 das 10 sementes, p de Holm 0,28).
* **Combinado, ganha**: soma +0,12 no `base` e +0,19 no `sem_atalhos` sobre o DBSCAN
  (vence em 9 de 10 sementes, p de Holm 0,008). Estrutura densa e atributos erram em
  contas diferentes.
* **Quebra quando a rede legítima se parte**: com 30% de pessoas quase inativas
  (`com_inativos`, intermediário), sobram muitos círculos de contatos pequenos e densos, que
  competem com as quadrilhas. O FRAUDAR ainda cobre ~60% das fraudes, mas diluídas entre
  ~170 a 195 contas marcadas (contra ~35 no `base`). No intermediário, com só 2 quadrilhas, a
  combinação chega a piorar o DBSCAN (−0,15).

## 10. Redes neurais para grafos (GNN)

**Resumo:** sem rótulos, a GNN (DOMINANT) fica bem abaixo do DBSCAN. Com rótulos, a
GraphSAGE aprende sozinha, a partir só dos atributos tabulares, quase tudo o que os
atributos de grafo feitos à mão capturam. As duas coisas valem nas 10 sementes dos dois
cenários.

Avaliação decidida na [reunião de 24/09](reunioes/2026-09-24.md)
([`avaliar_gnn.py`](../scripts/04_avaliacao/avaliar_gnn.py), **10 sementes**,
[`gnn_resumo.csv`](../reports/04_avaliacao/results/gnn_resumo.csv); ver
[redes neurais para grafos](glossario/redes-neurais-para-grafos.md)). Duas perguntas
diferentes: a GNN acha fraude **sem** gabarito (não supervisionada)? E, **com** gabarito,
aprende algo que os atributos feitos à mão não dão?

| AP média (10 sementes) | `sem_atalhos` | intermediário |
|---|:---:|:---:|
| *não supervisionados* | | |
| completo, DBSCAN | 0,63 | 0,50 |
| DOMINANT, atributos completos | 0,35 | 0,25 |
| DOMINANT, atributos tabulares | 0,12 | 0,04 |
| *supervisionados (tetos, validação cruzada)* | | |
| Random Forest, tabular | 0,92 | 0,65 |
| **GraphSAGE, tabular** | **0,99** | **0,88** |
| Random Forest, completo | 1,00 | 0,99 |
| GraphSAGE, completo | 1,00 | 0,98 |

Ao acaso, a AP seria ~0,019 no `sem_atalhos` e ~0,006 no intermediário.

* **Sem rótulos, a GNN não ajuda (ainda).** O autoencoder DOMINANT fica abaixo do DBSCAN em
  19 das 20 combinações de cenário e semente: −0,28 de AP no `sem_atalhos` e −0,25 no
  intermediário (p de Holm 0,008 nos dois). Reconstruir a rede inteira não isola uma quadrilha
  pequena: o erro de reconstrução é dominado por contas normais atípicas.
* **Com rótulos, a GNN aprende sozinha o que os atributos de grafo capturam.** Vendo só os
  atributos tabulares, a GraphSAGE chega a 0,88 no intermediário, contra 0,65 do Random
  Forest com os mesmos atributos (+0,24, vence nas 10 sementes, p de Holm 0,008). Fica
  perto do teto com todos os atributos feitos à mão (0,99), sem que nenhum deles tenha sido
  calculado, mas ainda abaixo dele (−0,11, 10 de 10 sementes).
* Com todos os atributos, os dois tetos saturam (0,98 a 1,00) e empatam (p de Holm 0,72 no
  intermediário): não há espaço para a GNN mostrar ganho.

**O que mudou de 5 para 10 sementes (dezembro de 2026).** As médias mudaram no máximo 0,05
(DOMINANT completo no `sem_atalhos`, 0,30 → 0,35) e nenhuma conclusão mudou. Com 5
sementes, o menor p possível do Wilcoxon depois de Holm era 0,25, então nenhuma vitória
podia ser "significativa"; com 10, as vitórias de 10 em 10 dão p = 0,008.

**A GNN também está na vitrine de modelos.** A
[`avaliar_modelos.py`](../scripts/03_modelos/avaliar_modelos.py) compara todos os modelos
nas mesmas contas, com DOMINANT e GraphSAGE incluídos desde 12/10/2026 (10 sementes,
[`modelos_resumo.csv`](../reports/03_modelos/results/modelos_resumo.csv)). O quadro é o
mesmo: no intermediário, GraphSAGE 0,87, DOMINANT 0,26 e DBSCAN 0,49; no realista (BCB), o
DOMINANT (0,14) empata com o DBSCAN (0,13), e os dois ficam muito abaixo dos supervisionados.

**O que mudou com a grade de dezembro de 2026.** Com a mesma busca de hiperparâmetros para todos e os
supervisionados testados numa rede que não viram, a GraphSAGE fica em 0,98 no intermediário e 0,97 no realista (BCB), empatada com
o Random Forest (10 redes). A distância para os modelos sem rótulos encolheu: com os atributos em percentil dentro do tipo
de conta, o LOF chega a 0,99 no intermediário e o PCA a 0,83 no realista (BCB). O DOMINANT continua atrás (0,34 e 0,14)
([rodadas nos três ambientes](rodadas-nos-tres-ambientes.md)).

## 11. GNN com poucos rótulos: a vantagem da GraphSAGE não sobrevive

Na seção 10, a GraphSAGE treina com os rótulos de 80% das contas. No Pix, só parte das
fraudes vira conhecida (as contestações do MED) e todo o resto aparece como "não fraude".
Aqui, como na culpa por associação (seção 6),
10% ou 25% das contas fraudulentas são sorteadas como conhecidas; os modelos treinam só com
elas e a AP é medida **só nas contas restantes**
([`avaliar_gnn_rotulos.py`](../scripts/04_avaliacao/avaliar_gnn_rotulos.py), 10 sementes;
[`gnn.sage_known_fraud_scores`](../src/pixfraud/gnn.py) e
[`experiment.known_fraud_scores`](../src/pixfraud/experiment.py)).

| AP média (10 sementes) | `sem_atalhos` 10% | `sem_atalhos` 25% | intermediário 10% | intermediário 25% |
|---|:---:|:---:|:---:|:---:|
| completo, DBSCAN (sem rótulos) | 0,61 | 0,56 | 0,48 | 0,46 |
| propagação + DBSCAN (seção 6) | 0,63 | 0,83 | **0,70** | 0,95 |
| Random Forest, tabular | 0,43 | 0,64 | 0,22 | 0,41 |
| GraphSAGE, tabular | 0,46 | 0,71 | 0,29 | 0,43 |
| Random Forest, completo | **0,89** | **0,97** | 0,65 | **0,97** |
| GraphSAGE, completo | 0,65 | 0,87 | 0,55 | 0,65 |

* **A estrutura aprendida deixa de compensar.** Com os atributos tabulares, a GraphSAGE
  ainda fica um pouco acima do Random Forest (+0,02 a +0,07, vence em 6 ou 7 de 10
  sementes, sem significância), mas longe do salto de 0,65 → 0,88 da seção 10. Com poucos
  exemplos de fraude, a rede não tem de onde aprender o padrão da vizinhança.
* **Com todos os atributos, a GNN perde para o Random Forest** nos quatro casos (−0,10 a
  −0,31; perde em todas as sementes em três deles, p ≤ 0,016 com Holm). Os atributos de
  grafo feitos à mão carregam a estrutura de um jeito que pouco rótulo já basta para usar;
  a GraphSAGE mistura os atributos dos vizinhos, e as "fraudes não descobertas" rotuladas
  como normais contaminam essa mistura.
* **O método simples de grafo é o mais robusto sem atributos supervisionados**: a
  propagação de risco + DBSCAN supera a GraphSAGE completa no intermediário (0,70 contra 0,55
  com 10%; 0,95 contra 0,65 com 25%).
* A GraphSAGE completa ainda bate o DBSCAN sem rótulos (+0,31 no `sem_atalhos` com 25%,
  10 de 10 sementes): qualquer rótulo ajuda, mas não a coloca no topo.
* **Limite do desenho:** as contas não rotuladas contam como normais (a forma mais simples
  de aprendizado *positivo e não rotulado*). Uma perda própria para esse caso, ou a
  GraphSAGE partindo do escore da propagação, são o próximo teste natural.

## 12. Quantas sementes bastam? A AP média com 10, 100, 500 e 1000

Pedido da [reunião de 24/09](reunioes/2026-09-24.md): as seções 1 e 2 usavam 10 sementes por
chave (atributos, modelo); desde dezembro de 2026 usam 100, pela recomendação no fim desta seção. O cenário `base` foi repetido com **1000 sementes**
([`avaliar_sementes.py`](../scripts/04_avaliacao/avaliar_sementes.py), 4 processos, ~2 h;
[`sementes_convergencia.csv`](../reports/04_avaliacao/results/sementes_convergencia.csv),
[`sementes_sorteios.csv`](../reports/04_avaliacao/results/sementes_sorteios.csv) e
[`sementes_pareadas.csv`](../reports/04_avaliacao/results/sementes_pareadas.csv); Figura 15).

| AP média (IC 95%) | 10 sementes | 100 | 1000 |
|---|:---:|:---:|:---:|
| completo, DBSCAN | 0,776 ± 0,016 | 0,769 ± 0,005 | 0,770 ± 0,002 |
| tabular, DBSCAN | 0,755 ± 0,036 | 0,755 ± 0,010 | 0,753 ± 0,003 |
| completo, Isolation Forest | 0,576 ± 0,055 | 0,563 ± 0,013 | 0,561 ± 0,004 |
| grafo_avancado, Isolation Forest | 0,615 ± 0,033 | 0,593 ± 0,010 | 0,588 ± 0,004 |
| tabular, LOF | 0,513 ± 0,085 | 0,511 ± 0,026 | 0,518 ± 0,008 |

* **A média de 10 sementes já estava certa.** Nas 18 chaves, ela fica a no máximo 0,026 da
  média de 1000 (o pior caso é `grafo_avancado` com Isolation Forest, 0,615 contra 0,588), e
  sempre dentro do IC 95% das 10 sementes. Nenhuma conclusão das seções 1 e 2 muda de
  sentido.
* **O IC encolhe como $1/\sqrt n$** (Figura 15): de ±0,013–0,085 com 10 sementes para
  ±0,005–0,026 com 100 e ±0,001–0,008 com 1000. Cada fator 10 em sementes (e em tempo)
  deixa o IC só ~3 vezes mais estreito.
* **Sorteando 10 sementes quaisquer** entre as 1000 (2000 sorteios), a média do melhor
  detector (completo, DBSCAN) cai entre 0,754 e 0,783 em 95% das vezes; a do LOF tabular,
  a mais instável, entre 0,44 e 0,59. As 10 sementes apontam a mesma melhor chave que as
  1000 em 86% dos sorteios; nos outros, o empate é entre `completo` (0,770) e `tabular`
  (0,753) com DBSCAN.
* **O que decide o nº de sementes é o tamanho da diferença que se quer detectar.** Para um
  teste pareado com poder de 80%:

  | comparação (AP) | diferença média | sementes necessárias |
  |---|:---:|:---:|
  | grafo_avancado − grafo, Isolation Forest | +0,229 | 6 (o mínimo do Wilcoxon) |
  | completo − combinado, DBSCAN | +0,062 | 6 |
  | combinado − tabular, DBSCAN | −0,045 | 9 |
  | grafo_avancado − grafo, LOF | +0,015 | 26 |
  | **completo − tabular, DBSCAN** | **+0,017** | **68** |
  | grafo − tabular, Isolation Forest | −0,019 | 95 |
  | combinado − tabular, Isolation Forest | +0,006 | 584 |

  O único ponto da seção 1 que muda de status é `completo − tabular` com DBSCAN: com 10
  sementes, "não significativo (p = 0,46)"; com 1000, o `completo` vence em 61% das
  sementes e a diferença é real, mas de só **+0,017** de AP. Com sementes suficientes,
  qualquer diferença vira "significativa", e o que importa passa a ser o tamanho do efeito
  (diferença e IC), não o p-valor.
* **Mais sementes reduzem o acaso do sorteio, não o viés do gerador.** As 1000 sementes saem
  do mesmo simulador, com as mesmas hipóteses. A média fica precisa sobre o mundo
  sintético, mas não chega mais perto do Pix real; para isso servem os cenários (seção 2) e
  a validação externa (seção 8).

**Decisão** (adotada em 12/12/2026; falta confirmar com o orientador): 10 sementes para
explorar ideias, **100 nos números do relatório** (IC de ±0,005 a ±0,026) e, quando uma
comparação específica importar, o número dado pela coluna `sementes_necessarias`. Mil
sementes serviram uma vez, como referência. As seções 1 e 2 já foram refeitas com 100, e
os números bateram com a coluna "100" da tabela acima.

## 13. Tipo de rede, passeios aleatórios, cosseno e a coletora que esvazia o dinheiro

Pedidos da [reunião de 24/09](reunioes/2026-09-24.md): estudar o tipo de rede, a lei de
potência, o Barabási–Albert, a componente gigante, o passeio aleatório e a similaridade de
cosseno, e depois implementar; e aumentar a movimentação do vértice do coletor. Estudo no
[notebook 06](../estudos/06_tipo_de_rede.ipynb); código em
[`pixfraud.network`](../src/pixfraud/network.py) e [`algorithms`](../src/pixfraud/algorithms.py);
números de [`analisar_tipo_de_rede.py`](../scripts/02_exploracao/analisar_tipo_de_rede.py) (5 sementes por
cenário) e de `avaliar_cenarios.py --cenarios realista coletor_ativo --sementes 10`
(em `reports/coletor_ativo/`).

**Que tipo de rede é.** Semente 1 do `base`, a rede tratada como não direcionada, ao lado de
modelos com o mesmo nº de vértices e arestas:

| | rede Pix sintética | Erdős–Rényi | Barabási–Albert |
|---|:---:|:---:|:---:|
| grau máximo | 1573 | 48 | 278 |
| agrupamento médio | **0,25** | 0,01 | 0,04 |
| distância média | 2,2 | 2,7 | 2,6 |
| componente gigante | 100% | 100% | 100% |

* **As arestas são direcionadas, e isso muda a resposta.** O grau de **entrada** tem cauda
  de lei de potência com $\alpha = 2{,}0$ (KS ≈ 0,05, igual nos três cenários): são os
  comércios, sorteados com popularidade de Zipf. O grau de **saída** não tem cauda
  ($\alpha \approx 8$): ninguém paga milhares de contas. O $\alpha$ do grau total oscila
  entre 2 e 4 de uma semente para outra, porque mistura as duas distribuições; por isso
  ele não é reportado como "o" expoente da rede (Figura 16).
* A rede **não é um Barabási–Albert**: tem hubs de recebimento (grau máximo quase 6 vezes o
  do BA) e um agrupamento 6 vezes maior, que vem dos círculos de contatos. É uma mistura de
  cauda pesada nos recebimentos com comunidades, como em Watts–Strogatz.
* **Componente gigante:** a fraca tem todas as contas em todos os cenários. A **forte** (dá
  para ir e voltar seguindo o dinheiro) tem 95% no `base` e 85% no intermediário: quem só
  recebe fica fora: os 100 comércios e, no intermediário, ~230 pessoas (quase metade delas não
  fez nenhum Pix no mês, só recebeu; as outras não têm caminho de volta até elas a partir
  do núcleo da rede). As contas
  de fraude ficam dentro, por causa dos Pix de camuflagem.

**Passeios aleatórios que seguem o dinheiro** (20 por vítima, próximo Pix sorteado com
probabilidade proporcional ao valor):

* Os passeios **terminam** nos comércios (91 a 100%): eles nunca pagam ninguém, então são
  sorvedouros. Nenhum termina numa coletora, que também faz Pix de camuflagem.
* No caminho, **20 a 30% dos passeios passam por alguma coletora** (0,21 no `base`, 0,28 no
  intermediário, 0,30 no `coletor_ativo`), sendo que há só 2 a 6 coletoras entre ~2100
  contas. Por conta, um intermediário ou uma coletora recebe ~40 vezes mais visitas que uma
  pessoa comum (notebook 06). É a mesma intuição da culpa por associação (seção 6), agora
  partindo das vítimas e sem nenhum rótulo de fraude.

**Cosseno × Jaccard.** Para cada laranja, a fração de fraudes entre as 5 contas mais
parecidas com ela:

| | `base` | intermediário | `coletor_ativo` |
|---|:---:|:---:|:---:|
| Jaccard (só **quem** recebe) | 0,59 | 0,50 | 0,48 |
| **cosseno** (quem recebe **e quanto**) | **0,61** | **0,63** | **0,60** |

A similaridade de cosseno é o cosseno do ângulo entre os vetores de valores pagos por cada
conta. Ela acha mais "irmãs" fraudulentas, sobretudo nos cenários difíceis (+0,13 no
intermediário): as laranjas repassam quase tudo para o mesmo destino, e os Pix de camuflagem,
de valor pequeno, pesam pouco no ângulo, mas contam inteiros no Jaccard.

**A coletora que esvazia o dinheiro** (`collector_payouts = 20`, cenário `coletor_ativo`;
o parâmetro se chamava `collector_cashout` quando os resultados foram gerados, e foi
renomeado na integração de 29/09, porque o branch integrado já usava esse nome para o
saque numa corretora. O dataset gerado é o mesmo).
No gerador padrão a coletora só recebe. Com o parâmetro, ela repassa ~90% do recebido em
~20 Pix para pessoas e comércios (arestas com o rótulo `saida_coletor`).

* O grau de saída médio das coletoras vai de 3,4 para 22,2, e o `pass_through` (fração do
  recebido que sai) vai de 0,03 para 0,93: a coletora deixa de ser um sorvedouro e vira uma
  conta de passagem com muito dinheiro.
* **A detecção não piora.** A AP média sobe um pouco na maioria das combinações (+0,01 a
  +0,03) e fica igual no melhor detector (completo com DBSCAN: 0,50 nos dois). As vantagens
  do grafo sobre o tabular continuam significativas (Isolation Forest +0,13 e DBSCAN +0,10,
  p = 0,03 com Holm, nos dois cenários).
* As coletoras continuam, em média, acima do percentil 98,9 do escore nos dois cenários. Muda o
  detector que as põe no top-k: o DBSCAN perde um pouco (100% → 85% das coletoras) e o
  Isolation Forest ganha (10% → 25%). A amostra é pequena (20 coletoras em 10 sementes), e
  essa medida foi uma conferência avulsa, ainda fora de um script.
* Ressalva: ligar o parâmetro muda o sorteio das quadrilhas seguintes, então as sementes dos
  dois cenários não geram as mesmas contas. A comparação é entre médias, não pareada.

## 14. Cuidados na interpretação

* **A taxa de fraude é muito maior que a real** (seção 3), o que torna a tarefa mais fácil
  aqui do que num banco.
* **Os sinais que sobrevivem ainda são hipóteses do gerador**: as laranjas repassam em
  ~30 min, as vítimas de um mesmo golpe não se conhecem, a coletora não movimenta o
  dinheiro depois. O cenário `repasse_lento` testa a primeira e o `coletor_ativo` a
  terceira (seção 13); a segunda, não.
* **O MED é modelado de forma simples**: a recuperação depende do prazo de saque, que é um
  parâmetro nosso (1, 6 ou 24 h), e o bloqueio é instantâneo e perfeito.
* **O AMLworld também é sintético** e trata de lavagem; serve para testar o método, não
  para estimar desempenho no Pix.
* Nada aqui foi avaliado em dados reais de transações, que não são públicos.

## 15. Conclusão parcial

1. No dataset sintético, **a vantagem aparente dos atributos tabulares vinha de sinais que
   o próprio gerador embute**. Sem esses atalhos, o grafo vence o tabular nos dois detectores
   e a combinação de todos os grupos é a mais robusta. **Exceção importante:** no
   realista (BCB), o cenário mais próximo do Pix real, o grafo sozinho perde para o tabular, e
   só os atributos temporais se sustentam (seção 2.7). A causa são duas mudanças somadas: os
   salários e fornecedores confundem o grafo, e os valores reais dos golpes fortalecem o
   tabular (seção 2.8). O salário confunde a intermediação (2.9). Sem os Pix enviados por
   empresas e com a fila separada por tipo de conta, o grafo volta a vencer com Isolation Forest,
   mas o ganho encolhe quanto mais a fraude usa empresas (2.10).
2. **Grafo e tempo se complementam**: a estrutura denuncia intermediários e coletoras; o
   tempo de permanência denuncia as laranjas, que são as contas em que o dinheiro ainda
   pode ser bloqueado.
3. **Detectar não basta: é preciso detectar rápido.** Com atributos temporais, a conta é
   sinalizada ~3 h depois do golpe, contra quase um dia com os tabulares; isso muda o
   quanto do dinheiro ficaria retido. Refazer a fila de hora em hora e contar rajadas de
   pagadores novos leva o dinheiro retido no realista (BCB) de 41% para 84% com DBSCAN (seção 5.1).
4. **A promessa "no máximo 10% de alarmes falsos" pode ser cumprida** com a detecção conformal. Com
   fraudes passadas para treinar, ela ainda acha 98% das fraudes do realista (BCB); sem rótulo, de 0% a
   19%. Fraudes antigas não descobertas são o ponto fraco (seção 7.1).
5. **Poucos rótulos rendem muito**: com 25% das fraudes conhecidas, combinar a propagação
   de risco com o detector leva a AP de 0,46 para 0,95 no cenário mais difícil.
6. Fora do gerador, no AMLworld, a tarefa é bem mais difícil (AP 0,07, 5 vezes o acaso), e a
   vantagem do grafo só se mantém com o DBSCAN; com o Isolation Forest, empata com o tabular. Das marcas de fraude, atravessar dinheiro e ter caminhos paralelos se
   sustentam lá; repassar rápido, não (seção 8).
7. **Estrutura densa e atributos se complementam**: o FRAUDAR sozinho perde, mas combinado
   com o detector soma até +0,19 de AP, enquanto a rede legítima não se partir em círculos
   pequenos e densos (seção 9).
8. **Uma GNN supervisionada aprende a estrutura sozinha**: com só os atributos tabulares,
   chega a 0,88 de AP no intermediário, contra 0,65 do Random Forest (seção 10, 10 sementes). Sem rótulos,
   o autoencoder de grafo ainda não compete com os detectores.
9. **Mas a vantagem da GNN depende de muitos rótulos**: com só 10% ou 25% das fraudes
   conhecidas, a GraphSAGE fica abaixo do Random Forest com todos os atributos e da
   propagação de risco (seção 11). No cenário intermediário, o método simples de grafo
   ainda é o melhor.
10. **10 sementes bastavam para as conclusões**: com 1000, nenhuma muda de sentido, e o IC
   só encolhe como $1/\sqrt n$. Diferenças pequenas (~0,02 de AP) pedem ~70 a 100 sementes
   (seção 12). Por isso as seções 1 e 2 usam 100.
11. **A rede Pix sintética não é livre de escala**: só os recebimentos têm cauda de lei de
    potência. A similaridade de cosseno acha mais contas fraudulentas parecidas que o
    Jaccard, e uma coletora que esvazia o dinheiro continua no topo do ranking (seção 13).
12. **Na taxa real de golpes, o grafo com tempo ainda detecta e o tabular não** (seção 2.11), e a ordem dos
    modelos é a mesma no Windows, no Ubuntu e na nuvem
    ([rodadas nos três ambientes](rodadas-nos-tres-ambientes.md)).

## 16. Próximos passos

1. Testar o conjunto `completo` **sem o PageRank** (seção 7) e recalibrar o gerador com os
   números do BCB (`p_merchant` ≈ 0,49, valores de P2P e P2B separados).
2. Novas tipologias no gerador, guiadas pelo AMLworld: espalha e junta, ciclo e bipartido.
3. ~~Detecção em cortes de 1 h e rajadas de pagadores~~: feito em 13/12/2026 (seção 5.1). Falta
   tirar da lista a conta já revisada e liberada, e montar o atributo de grupo a partir das
   contestações, e não da primeira fila.
4. Aprofundar a culpa por associação: propagação com decaimento no tempo, e um cenário em
   que as contestações chegam com atraso, como no MED real.
5. GNN (já rodada com 10 sementes, seção 10): com poucos rótulos (seção 11), testar uma perda para
   aprendizado positivo e não rotulado e a GraphSAGE partindo do escore da propagação; e tentar um detector não supervisionado de grafo mais
   adequado a quadrilhas pequenas que o DOMINANT (por exemplo, contraste entre a conta e a
   vizinhança).
6. FRAUDAR: um critério de parada melhor que "5% das contas" e pesos que levem em conta o
   tempo (quadrilhas agem em poucas horas; círculos de contatos, ao longo do mês).
7. ~~Sementes: usar 100 nos números do relatório~~: feito em 12/12/2026 (seções 1 e 2).
8. Cosseno como atributo ou como propagação: similaridade de cada conta com as fraudes já
   conhecidas (seção 6), e passeios aleatórios a partir das vítimas como escore sem rótulo
   (seção 13).
9. Coletora ativa: levar a conferência por papel (percentil das coletoras) para um script, e
   decidir se `collector_payouts` passa a valer no gerador padrão.
10. Realista (BCB): ~~ver que atributos o salário confunde e pôr contas de fraude PJ no gerador~~,
    feito em 13/12/2026 (seções 2.9 e 2.10). Falta confirmar em sementes novas a padronização dos
    atributos por tipo com DBSCAN e dar variedade aos comércios do gerador, que hoje são
    parecidos demais entre si.
11. AMLworld: ~~refazer a tabela da seção 8 com todas as moedas e repetir em janelas de 1 dia~~, feito
    em 14/12/2026.
