---
tags: [resultado]
---

# Rodadas nos três ambientes

**Resumo:** as mesmas rodadas, feitas do zero no Windows, no Ubuntu e na nuvem, chegam às mesmas conclusões.
Entre Windows e Ubuntu, seis dos oito modelos dão praticamente o mesmo número, rede a rede, e só a GraphSAGE
muda de forma relevante. Dois achados importam para a pesquisa: com o percentil dentro do tipo de conta, o LOF e o PCA, **sem
rótulo nenhum**, chegam perto dos supervisionados no intermediário; e, na taxa real de golpes, o tabular quase não
acha fraude, enquanto o DBSCAN com grafo e tempo ainda acha 12 das 15 contas de fraude em 50 revisadas.

As rodadas são de 14 a 16/12/2026, um pedido do orientador. Nenhum resultado antigo foi reaproveitado. Os dados são
todos sintéticos.

Volta para o [índice da documentação](mapa-da-pesquisa.md).

## O que rodou

| Rodada | Pergunta | Tamanho | Ambientes |
|---|---|---|---|
| **grade** | qual modelo acha mais fraude, com que atributos, quando todos têm a mesma busca de hiperparâmetros? | 8 modelos, 4 conjuntos, 10 redes de teste, intermediário e realista (BCB) | Windows, Ubuntu e nuvem |
| **30 sementes** | o que muda do intermediário para o realista (BCB), e o que cada forma de tratar o tipo de conta corrige? | 2 modelos, 18 cenários, 7 variantes, 540 redes | Windows e Ubuntu |
| **pix_real** | a detecção resiste quando a taxa de golpes cai até a do Banco Central? | 2 modelos, 7 conjuntos, 5 cenários, 90 redes | Windows e Ubuntu |

Duas diferenças de desenho impedem comparar as rodadas entre si: a grade escolhe hiperparâmetros em redes de
validação (1001 a 1003), enquanto as 30 sementes e o `pix_real` usam a configuração padrão; e as redes são outras
(1 a 10 na grade, 1 a 30 nas 30 sementes, 201 a 230 no `pix_real`).

## Ambientes e tempos

| | Windows | Ubuntu (WSL 2) | Nuvem |
|---|---|---|---|
| Sistema | Windows 11 Pro | Ubuntu 26.04.1, no mesmo PC | Ubuntu 24.04.5, sessão do Claude |
| Processador | Ryzen 7 3800X, 8 núcleos | o mesmo | Xeon 2,1 GHz, 4 núcleos |
| Memória | 31,9 GB | 15,6 GB | 15,7 GB |
| Placa de vídeo | RTX 2060, só em 50 testes do DOMINANT | RTX 2060, em todo o DOMINANT e a GraphSAGE | nenhuma |
| Python | 3.14.7 | 3.14.4 | 3.13.18 |

| Rodada | Ambiente | Tentativa | Início | Fim | Duração | Status |
|---|---|:---:|---|---|---|---|
| pix_real | Windows | 1 | 14/12 16:14 | 14/12 19:24 | 3 h 10 | interrompida |
| 30 sementes | Windows | 1 | 14/12 19:19 | 14/12 19:24 | 5 min | interrompida |
| 30 sementes | Windows | 2 | 14/12 19:50 | 14/12 21:53 | 2 h 03 | concluída |
| grade | Windows | 1 | 14/12 20:14 | 15/12 11:39 | 15 h 25 | concluída |
| pix_real | Windows | 2 | 15/12 11:41 | 15/12 18:44 | 7 h 03 | concluída |
| grade | nuvem | 1 a 3 | 14/12 19:46 | 15/12 09:02 | 13 h 16 | concluída |
| grade | Ubuntu | 1 | 15/12 20:51 | 15/12 21:04 | 13 min | interrompida |
| grade | Ubuntu | 2 | 15/12 21:51 | 15/12 23:57 | 2 h 06 | concluída |
| 30 sementes | Ubuntu | 1 | 15/12 23:57 | 16/12 01:46 | 1 h 50 | concluída |
| pix_real | Ubuntu | 1 | 16/12 13:02 | 16/12 19:52 | 6 h 49 | concluída |

**Os tempos não medem qual sistema é mais rápido.** A grade do Windows dividiu o processador com outras rodadas e
treinou quase todo o DOMINANT no processador; a do Ubuntu teve o PC só para ela e usou a placa de vídeo. No
`pix_real`, o Windows calculou 4 redes grandes por vez e o Ubuntu, 3. A nuvem mediu cada combinação inteira, com a
busca, e não cada rede.

Commit, sementes, configuração e versões de cada tentativa:
[`ambiente.csv` do Windows](../reports/ambiente_local/ambiente.csv) e
[`ambiente.csv` do Ubuntu](../reports/ambiente_linux/ambiente.csv). Os da nuvem ficam em `reports/nuvem/`, na branch
`resultados-nuvem`, que não foi juntada a esta.

## O que caiu e foi refeito

| Quando | O que houve | O que se perdeu | O que foi feito |
|---|---|---|---|
| 14/12 19:24 | o PC reiniciou sozinho | no `pix_real`, 4 cenários prontos; nas 30 sementes, 5 minutos | as duas recomeçaram; o `pix_real` passou a salvar cada rede e cada cenário prontos |
| 15/12, de manhã | o DOMINANT no processador atrasava a grade do Windows | nada | a grade foi parada em 1.870 de 1.960 execuções; os 50 testes do DOMINANT que faltavam no realista (BCB) foram para a placa de vídeo, e o resto terminou |
| 15/12 21:04 | com 2,4 GB livres, o Claude Code encerrou suas tarefas em segundo plano | as redes em cálculo na hora | a grade do Ubuntu retomou às 21:51 do que estava salvo, com 3 processos em vez de 6 |
| 14 e 15/12, nuvem | 12 das 192 combinações, todas do DOMINANT no realista (BCB), precisaram de mais de uma tentativa (15 a mais) | os horários dessas tentativas, que a nuvem não gravou | refeitas até terminar |

A segunda tentativa das 30 sementes no Windows aproveitou 16 redes calculadas minutos antes, com o mesmo código.

## Windows e Ubuntu dão o mesmo resultado

| Rodada | Igual nos dois | Diferença |
|---|---|---|
| grade (1.960 execuções) | Random Forest, Isolation Forest, PCA, KNN e DBSCAN; LOF, até 0,0001 de AP | DOMINANT: 0,0001 em média, até 0,08; GraphSAGE: até 0,91 numa rede |
| 30 sementes (30.240) | Isolation Forest | DBSCAN: até 0,006 de AP |
| pix_real (1.260) | Isolation Forest; fraudes achadas, nos dois modelos | DBSCAN: AP diferente em 7 execuções, até 0,002 |

* **As conclusões não mudam.** Nenhuma das 1.008 comparações das 30 sementes nem das 120 do `pix_real` muda de
  lado do p = 0,05. Na grade, muda 1 das 64 entre percentil e original: a da GraphSAGE com atributos tabulares no
  realista (BCB).
* **A GraphSAGE muda porque o treino tem sorteio.** No Ubuntu ela treina na placa de vídeo, que sorteia outros
  números, e a busca escolheu outros hiperparâmetros em 82% das execuções. Com redes de treino e teste separadas e
  todos os atributos, a média fica perto (0,981 e 0,977 no intermediário; 0,967 e 0,979 no realista (BCB)). A diferença de
  0,91 aparece quando ela treina e é testada na mesma rede, um jeito que esta nota não usa como resultado.
* **As 30 sementes repetem a [seção 2.8 dos resultados](resultados.md)**: as 25.920 execuções em comum diferem no
  máximo 0,006 de AP.

## A nuvem confirma a ordem dos modelos

Melhor forma de cada modelo, sempre com o conjunto `completo`, em 10 redes. Os supervisionados treinam numa rede e
são testados em outra. Ao acaso, a AP seria 0,006 no intermediário e 0,0015 no realista (BCB).

| Modelo (forma dos atributos) | intermediário: Windows | Ubuntu | Nuvem | realista (BCB): Windows | Ubuntu | Nuvem |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| *com rótulos* | | | | | | |
| Random Forest (original; percentil no realista (BCB)) | 0,992 | 0,992 | 0,991 | 0,968 | 0,968 | 0,961 |
| GraphSAGE (original) | 0,981 | 0,977 | 0,987 | 0,967 | 0,979 | 0,990 |
| *sem rótulos* | | | | | | |
| LOF (percentil) | **0,987** | 0,987 | 0,987 | 0,794 | 0,794 | 0,794 |
| PCA (percentil) | 0,978 | 0,978 | 0,978 | **0,835** | 0,835 | 0,835 |
| DBSCAN (percentil) | 0,834 | 0,834 | 0,834 | 0,632 | 0,632 | 0,631 |
| KNN (percentil) | 0,749 | 0,749 | 0,835 | 0,631 | 0,631 | 0,632 |
| Isolation Forest (percentil) | 0,755 | 0,755 | 0,750 | 0,617 | 0,617 | 0,600 |
| DOMINANT (original) | 0,343 | 0,343 | 0,330 | 0,135 | 0,138 | 0,120 |

*"Percentil" é a posição da conta entre as do mesmo tipo (pessoa ou empresa), atributo por atributo.*

* **As redes são as mesmas:** o PCA dá o mesmo valor nos três ambientes, em todas as combinações.
* **PC e nuvem não são uma repetição exata.** O PC testou 6 configurações por modelo e a nuvem até 8, em listas
  diferentes. É o que pode explicar diferenças como a do KNN no intermediário (0,749 e 0,835); isso não foi testado à
  parte. Nas células comuns, a diferença média entre Windows e nuvem vai de 0 (PCA) a 0,07 (GraphSAGE).
* **Os dois primeiros lugares são empates.** Random Forest e GraphSAGE, e LOF e PCA no intermediário, não se separam com
  10 redes (p de Holm de 0,22 ou mais).
* **Os valores são um pouco otimistas:** o conjunto e a forma dos atributos foram escolhidos pela AP nas próprias
  redes de teste.

## O percentil por tipo muda o resultado sem rótulos

Trocar cada atributo pela posição da conta entre as do mesmo tipo leva, com o conjunto `completo` no realista (BCB)
(10 redes, Ubuntu):

| Modelo | AP original | AP com percentil por tipo |
|---|:---:|:---:|
| PCA | 0,40 | 0,83 |
| LOF | 0,24 | 0,79 |
| DBSCAN | 0,21 | 0,63 |
| KNN | 0,18 | 0,63 |
| Isolation Forest | 0,23 | 0,62 |
| DOMINANT | 0,14 | 0,03 |

O DOMINANT é a exceção: piora com o percentil.

O motivo é o mesmo das [seções 2.8 e 2.10 dos resultados](resultados.md): sem a correção, as empresas, que têm valores altos
por natureza, tomam o topo da fila. A ressalva de lá também vale aqui: no gerador, os comércios são parecidos demais
entre si, e a fraude da grade não usa empresas.

## Treinar em outra rede não piora os supervisionados

A grade conferiu se os supervisionados ganhavam pontos por treinar e testar na mesma rede. Não ganhavam. Com o
conjunto `completo` original, o Random Forest vai de 0,980 para 0,992 no intermediário e de 0,957 para 0,956 no
realista (BCB) ao passar para redes separadas. A GraphSAGE até melhora (no Windows, de 0,842 para 0,981 e de 0,687 para
0,967), porque passa a treinar com todas as fraudes de uma rede inteira.

Com os rótulos embaralhados, a AP no realista (BCB) cai ao nível do acaso (0,001 a 0,005). No intermediário, fica entre 0,008 e
0,023, um pouco acima do acaso de 0,006
([`vazamento.csv`](../reports/ambiente_linux/grade/vazamento.csv) e
[`execucoes.csv`](../reports/ambiente_linux/grade/execucoes.csv)).

## Na taxa real de golpes, o grafo e o tempo seguram a detecção

O `pix_real` parte do realista (BCB) (48 golpes a cada 100 mil Pix) e chega a 4,7, perto dos ~5 do Banco Central. A
taxa cai aumentando a rede, de 10,5 mil para 94,5 mil contas, e não tirando fraude: são sempre cerca de 15 contas
de fraude. Fraudes entre as 50 contas mais suspeitas, com DBSCAN (Ubuntu; igual no Windows):

| Atributos | realista (BCB) (30 redes) | `empresas_reais` (30) | `taxa_4x` (10) | `taxa_2x` (10) | `pix_real` (10) | AP no `pix_real` |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| completo_tempo | 10,4 | 12,8 | 13,4 | 10,2 | **12,4** | **0,223** (1.395 vezes o acaso) |
| temporal | 13,1 | 13,4 | 14,0 | 11,4 | 10,0 | 0,178 |
| completo | 8,5 | 11,8 | 10,4 | 7,8 | 9,4 | 0,154 |
| grafo_avancado | 7,3 | 11,3 | 9,9 | 8,8 | 8,9 | 0,130 |
| combinado | 2,9 | 6,6 | 5,3 | 3,6 | 4,6 | 0,067 |
| tabular | 3,9 | 2,0 | 1,1 | 0,6 | 0,7 | 0,020 |
| grafo | 0,1 | 2,7 | 0,9 | 0,5 | 0,0 | 0,007 |

* **O tabular deixa de servir:** cai de 3,9 para 0,7 fraudes em 50 contas. O `completo` ganha dele nas 10 redes (+0,13
  de AP, p de Holm 0,023).
* **O grafo simples sozinho não serve.** O que ajuda é o `grafo_avancado` e, mais ainda, somar o tempo.
* **Não dá para dizer qual é o melhor dos três primeiros:** `completo_tempo` contra `completo` tem p de Holm 0,055, e contra
  `temporal`, 0,160.
* **O Isolation Forest não resiste:** no `pix_real`, não põe nenhuma fraude entre as 50 contas, com nenhum conjunto. No
  realista (BCB), o melhor dele achava 8,0.
* **Falta testar com busca de hiperparâmetros e com o percentil por tipo**, as duas coisas que mais ajudaram na
  grade. Aqui os modelos usam a configuração padrão e os atributos originais.

## Como refazer

```powershell
# Windows: a grade, as 30 sementes e o pix_real
python reports/ambiente_local/grade/rodar_grade.py --processos 2
python scripts/05_interpretacao/investigar_calibrado.py --sementes 30 --processos 6 --saida reports/ambiente_local/calibrado_30_sementes
python scripts/04_avaliacao/comparar_dataset_realista.py --sementes 30 --sementes-grandes 10 --processos 6 --processos-grandes 4 --saida reports/ambiente_local/pix_real
```

No Ubuntu, [`rodar_tudo.py`](../reports/ambiente_linux/rodar_tudo.py) faz as três em fila, numa cópia do repositório no disco
do Linux, e grava a tabela de ambiente. Depois de uma queda, o mesmo comando retoma do que ficou salvo. Para não
disputar memória, só um dos dois sistemas roda por vez.

## Ver no painel

O painel local mostra estes resultados por rodada, cenário e conjunto de atributos, na aba **Comparação**. Para abrir,
clique duas vezes em [`abrir_painel.cmd`](../reports/ambiente_local/abrir_painel.cmd). Ele só lê arquivos, não tem senha e
aceita quem estiver na rede de casa.

As tabelas de cada rodada estão descritas no [mapa dos resultados](../reports/mapa-dos-resultados.md).
