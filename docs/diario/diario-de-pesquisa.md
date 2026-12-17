---
tags: [mapa]
---

# Diário de pesquisa

Uma nota por dia de trabalho, no formato `AAAA-MM-DD.md`, criada pelo comando de nota
diária do Obsidian (já configurado) a partir do [modelo de diário](../modelos/diario.md).

Volta para o [índice da documentação](../mapa-da-pesquisa.md).

## Para que serve

Na escrita do [relatório final](../../relatorio/mapa-do-relatorio.md), a justificativa de cada
escolha já está registrada com data: o que rodou, o que deu errado e por que se decidiu
assim. É o registro que nenhum resultado salvo em `reports/` guarda.

O diário diz **por quê**. **O que** foi criado e alterado em cada dia está no
[histórico de mudanças](../historico-de-mudancas.md), gerado dos commits.

## Notas

| Dia | O que ficou registrado |
|-----|------------------------|
| [2026-09-21](2026-09-21.md) | estrutura inicial do pacote `pixfraud`, grafos, padrões de fraude, material de estudo e os algoritmos mais avançados (temporal, comunidades, fluxo, estatística) |
| [2026-09-22](2026-09-22.md) | cenários de dificuldade, AMLworld, detecção a tempo, LOF, legibilidade do cofre do Obsidian, bibliografia e ideias futuras |
| [2026-09-26](2026-09-26.md) | regra da LGPD, dataset com semente sorteada, pipeline em um comando com tempo por etapa, FRAUDAR avaliado e primeira GNN (DOMINANT e GraphSAGE) |
| [2026-09-28](2026-09-28.md) | GraphSAGE com poucos rótulos: a vantagem da GNN não sobrevive, e a propagação de risco segue melhor |
| [2026-09-29](2026-09-29.md) | anotações da reunião de 24/09: 1000 sementes, tipo de rede, cosseno, passeios aleatórios e coletora ativa |
| [2026-10-08](2026-10-08.md) | kNN, k-means e PCA; modelos em pastas por tipo e família; todos os modelos nos cenários realistas; otimização de hiperparâmetros (validação × teste); explorador com escolha de semente; testes de hipótese |
| [2026-12-12](2026-12-12.md) | seções 1 e 2 com 100 sementes, GNN com 10, cenários de realismo: no `calibrado`, o grafo sozinho perde para o tabular |
| [2026-12-13](2026-12-13.md) | por que o grafo perde no `calibrado`: salários e fornecedores o confundem, valores do BCB ajudam o tabular; skill `/documentar`, teste do grafo do código e histórico de mudanças gerado dos commits; que atributos o salário confunde, fraude com empresas de fachada, H8 no AMLworld, detecção conformal e janelas de 1 hora |
| [2026-12-14](2026-12-14.md) | AMLworld em todas as moedas: o grafo vence com o DBSCAN e empata com o Isolation Forest; quadro das hipóteses H1 a H8; README com as descobertas |
| [2026-12-15](2026-12-15.md) | grade de 8 modelos refeita do zero no Windows e na nuvem; com o percentil por tipo, LOF e PCA sem rótulos chegam perto dos supervisionados; detecção na taxa real de golpes |
| [2026-12-16](2026-12-16.md) | as três rodadas repetidas no Ubuntu: nenhuma conclusão de detecção mudou |
| [2026-12-17](2026-12-17.md) | documentação das rodadas e painel com a comparação dos modelos nos três ambientes |

Cada nota diária deve apontar para o que ela menciona: a seção de
[resultados](../resultados.md), o script que rodou em [`scripts/`](../../scripts/mapa-dos-scripts.md)
ou a [leitura](../leituras/mapa-das-leituras.md) do dia.
