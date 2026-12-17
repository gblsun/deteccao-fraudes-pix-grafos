---
tags: [resultado]
---

# As hipóteses se confirmam?

**Em parte. Das oito hipóteses, quatro se confirmam (H2, H3, H4 e H7), uma quase toda (H6) e três só
em parte (H1, H5 e H8).** A mais importante, "o grafo detecta melhor que a tabela" (H5), depende do
cenário: vale em 7 dos 11, mas se inverte no mais parecido com o Pix real.

H1 a H7 são as hipóteses da apresentação de outubro de 2026; H8 veio depois
([testes por padrão](testes-por-padrao.md)). Os números abaixo foram conferidos nos CSVs em
14/12/2026, e por isso diferem dos slides onde a pesquisa avançou. Que teste usar em cada caso está no
[plano de testes](plano-de-testes-estatisticos.md).

Volta para o [índice da documentação](mapa-da-pesquisa.md).

## Quadro

| | Hipótese | Veredito | Evidência principal |
|---|---|---|---|
| H1 | O dataset sintético reproduz as estatísticas do Pix publicadas pelo Banco Central | **em parte** | no realista (BCB), valores médios e fração para empresas erram menos de 1%; mas há 10 vezes mais golpes que no Pix real |
| H2 | Os atributos das contas diferem entre fraude e legítima, e entre os papéis da quadrilha | **confirmada** | no realista (BCB), 10 dos 20 atributos separam fraude de legítima em todas as 5 redes; os 20 diferem entre os papéis |
| H3 | Os modelos detectam fraude melhor que o acaso | **confirmada** | 17 dos 19 modelos no `base` e no realista (BCB), 16 no intermediário |
| H4 | Os modelos não são todos equivalentes | **confirmada** | Friedman com p < 0,001 nos 3 cenários; W de Kendall de 0,91 a 0,95 |
| H5 | Atributos de grafo detectam melhor que os tabulares | **em parte** | vence em 7 dos 11 cenários com Isolation Forest e DBSCAN; perde no `base` e no realista (BCB) |
| H6 | Poucos rótulos conhecidos melhoram a detecção | **confirmada em 3 de 4 casos** | +0,22 a +0,49 de AP; com 10% das fraudes conhecidas no `sem_atalhos`, empata |
| H7 | Os falsos positivos se concentram nos comércios | **confirmada** | 35 de 36 combinações de modelo e cenário, em todas as 5 redes |
| H8 | Cada padrão de fraude deixa a marca prevista pela teoria dos grafos | **em parte** | o dinheiro que atravessa a conta denuncia; a forma é marca do grupo, não da conta |

AP é a [average precision](glossario/average-precision.md): 1 é a lista perfeita, e o acaso dá a taxa
de fraude (0,0015 a 0,02 aqui).

## O que cada veredito quer dizer

**H1, em parte.** No realista (BCB) (10 redes), 48,5% dos Pix de pessoas vão para empresas, contra 48,7% no
Banco Central, e os valores médios erram menos de 1%. Com exceção do valor do golpe, o intervalo de
confiança é tão estreito que não inclui o número exato do Banco Central: a igualdade estrita é
rejeitada, e o que se atende é a tolerância de erro. A taxa de golpes é 10 vezes a real de propósito, para haver exemplos. Isso torna a tarefa
mais fácil do que seria num banco
([`realismo_comparacao.csv`](../reports/01_dados/results/realismo_comparacao.csv)).

**H2, confirmada.** Os maiores efeitos no realista (BCB) são dinheiro demais para a vizinhança (OddBall de
valor, delta de Cliff +1,00) e pouco tempo de permanência do dinheiro (−0,99). Horário e idade da
conta não separam: eram atalhos do gerador
([`inferencia_fraude.csv`](../reports/02_exploracao/results/inferencia_fraude.csv),
[`inferencia_papeis.csv`](../reports/02_exploracao/results/inferencia_papeis.csv)).

**H3, confirmada.** Um modelo conta como melhor que o acaso se o teste de permutação der p < 0,05 em
pelo menos 9 das 10 redes. Falham em todos os cenários o FRAUDAR sozinho e o node2vec com Isolation
Forest, e no intermediário também o label spreading (8 de 10)
([`modelos_acaso.csv`](../reports/03_modelos/results/modelos_acaso.csv)).

**H4, confirmada.** A ordem dos 19 modelos quase não muda de uma rede para outra
([`modelos_friedman.csv`](../reports/03_modelos/results/modelos_friedman.csv)). Com 10 redes, porém, dois
modelos só se distinguem se os postos médios diferirem em mais de 8,9 posições, então modelos vizinhos no
ranking podem empatar.

**H5, em parte: é a que mais mudou.** Com 100 redes por cenário, a diferença de AP `grafo − tabular`
([`cenarios_comparacoes.csv`](../reports/04_avaliacao/results/cenarios_comparacoes.csv)):

- **confirma** nos 7 cenários sem os atalhos do gerador, do `sem_atalhos` ao `quadrilhas_realistas`:
  +0,04 a +0,27 com Isolation Forest e +0,01 a +0,26 com DBSCAN;
- **inverte** no `base` (−0,03 e −0,32), onde o tabular usa os atalhos, e no realista (BCB) (−0,05 e
  −0,06), onde o pagamento de salário confunde os atributos de grafo;
- **nos outros dois** (`sem_horario`, `sem_idade`), depende do detector;
- **com o LOF, perde nos 11.** O resultado vale para os dois detectores principais, não para qualquer um.

Nos slides, H5 aparece como "10 de 10 redes, +0,10 a +0,28". Isso valia para os cenários de outubro; o
realista (BCB) veio depois. A leitura que se sustenta é **juntar ganha de escolher**: com o DBSCAN, o
conjunto com todos os atributos (tabela, grafo e tempo) vence o tabular nos 11 cenários; com o
Isolation Forest, em 10, com empate no realista (BCB).

**No AMLworld**, que não fomos nós que geramos, H5 também fica pela metade: com o DBSCAN, o grafo vence
nas 4 janelas (+0,032 de AP, quase o dobro do tabular); com o Isolation Forest, empata (−0,003). Com 4
janelas, nenhum teste pode dar significativo ([resultados, seção 8](resultados.md)).

**H6, confirmada em 3 de 4 casos.** Juntar ao detector a propagação de risco a partir das fraudes já
contestadas leva a AP de 0,46 para 0,95 no intermediário, com 25% delas conhecidas (10 redes, p de Holm
0,006). Com 10% conhecidas, ganha no intermediário (+0,22) e empata no `sem_atalhos` (+0,02, p 0,39). Não
foi testada no realista (BCB)
([`propagacao_comparacoes.csv`](../reports/04_avaliacao/results/propagacao_comparacoes.csv)).

**H7, confirmada.** Um comércio tem dezenas de vezes mais chance de aparecer por engano no topo da fila,
porque recebe de muita gente, como uma coletora. A exceção é o autoencoder no `base`
([`falsos_positivos_testes.csv`](../reports/05_interpretacao/results/falsos_positivos_testes.csv)).

**H8, em parte.** Repasse e saída deixam a marca prevista até contra contas legítimas que fazem o mesmo
movimento. Ciclo, espalha-e-junta e bipartido só aparecem quando se olha o grupo inteiro, e o golpe se
confunde com o comércio. No AMLworld, atravessar dinheiro e ter caminhos paralelos se repetem;
**repassar rápido, não** ([testes por padrão](testes-por-padrao.md)).

## O que isso não prova

- Tudo vem de dados sintéticos: os nossos e o AMLworld. Não há dado real de Pix, que é protegido por
  sigilo.
- As marcas mais fortes (repasse em ~30 minutos, vítimas que não se conhecem) são suposições do nosso
  gerador. Confirmar uma hipótese aqui mostra que o método acha a marca **quando ela existe**.
- Com 5 redes, como em H2 e H7, o que se conta é em quantas redes o resultado se repete.
