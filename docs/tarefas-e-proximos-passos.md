---
tags: [pesquisa]
---

# IC fraudes PIX: tarefas e próximos passos

Atualizado em 17/12/2026, com os números do PC das 18h39 de 17/12.

## Rodadas concluídas

Todas as rodadas terminaram sem falhas nos três ambientes, e Windows e Ubuntu chegaram às mesmas conclusões.

| Rodada | Windows (PC) | Ubuntu (WSL, PC) | Nuvem |
| --- | --- | --- | --- |
| Grade (1.960 execuções) | 15/12 11h39 | 15/12 23h57 | 192/192, 15/12 9h03 |
| 30 sementes do calibrado | 15/12 21h53 | 16/12 1h46 (540 redes) | não rodou |
| pix\_real (90 redes) | 15/12 18h44, 7h03 | 16/12 19h52, 6h49 | não rodou |

- [x] Calibrado, sem rótulos: o melhor é o PCA, com AP 0,83 nos três ambientes.
- [x] Calibrado, com rótulos: GraphSAGE e Random Forest empatam, com AP de 0,96 a 0,99.
- [x] 30 sementes: o percentil por tipo de conta levou a AP do Isolation Forest com todos os atributos de 0,065 para 0,474.
- [x] pix\_real, na taxa real de golpes: o DBSCAN com grafo e tempo acha 12,4 fraudes nas 50 contas mais suspeitas, contra 0,7 do tabular (configuração padrão).
- [x] Ubuntu x Windows: nenhuma das 1.008 comparações das 30 sementes e das 120 do pix\_real muda de conclusão. Só a GraphSAGE varia na grade.
- [x] Resultados na branch resultados-locais no GitHub (último commit 7afa51d, 17/12), com a nota docs/rodadas-nos-tres-ambientes.md. O main não mudou.
- [x] Painel local com a aba Comparação dos três ambientes (17/12).

## Decisões pendentes

- [ ] Decidir se o PC encerra os 6 processos Python parados de testes antigos (cerca de 1,8 GB de memória).
- [x] Instalar python3-venv e as bibliotecas no WSL para a rodada no Ubuntu (feito, com GPU).
- [ ] Decidir os nomes dos cenários na tela: hoje o “realista” é o intermediário e o “calibrado” (com números do Banco Central) é o mais realista. Sugestão: “intermediário” e “calibrado (BCB)”, sem mudar os arquivos.
- [ ] Decidir se troca o nome do repositório (opções: pixgraph-fraud, grafos-fraude-pix, pix-fraud-gnn). Fazer só depois das rodadas.
- [ ] Decidir se cria um repositório separado só para os resultados, no lugar da branch resultados-nuvem. Fazer junto com a troca de nome.
- [ ] Decidir se vale criar um GitHub Project (quadro com Ideias, A fazer, Rodando, Analisar, Feito).

## Skills no PC

- [ ] Instalar as 5 skills dos repositórios originais: Cloudflare security-audit, Matt Pocock, Impeccable, Ponytail e Hallmark (em andamento; os 5 repositórios foram conferidos e nenhum é fork).
- [ ] Dar estrela nos 5 repositórios.
- [ ] Rodar a auditoria de segurança no repositório da IC, sem corrigir nada sem a sua aprovação.
- [x] Melhorar o design do painel com Impeccable e Hallmark (feito em 17/12, só com as orientações escritas, sem baixar o motor do Impeccable).

## Ferramentas para a pesquisa

- [ ] Zotero com o plugin Better BibTeX, para organizar as referências e exportar para o LaTeX.
- [ ] Elicit e Semantic Scholar, para achar e resumir artigos.
- [ ] Overleaf, para escrever o texto e mostrar à orientação.

## Próximos passos depois das rodadas

- [x] Juntar os resultados do Windows e da nuvem e conferir a H1 no calibrado (grafo contra tabular, com e sem percentil).
- [x] Resumir o por\_que.log: não há vazamento, o gerador deixa a fraude fácil (oddball\_ew e dwell\_time\_min muito fortes sozinhos).
- [x] Rodar tudo de novo no Ubuntu (WSL, com GPU), só depois que o Windows terminar e nunca ao mesmo tempo.
- [ ] Rodar o pix\_real com busca de hiperparâmetros e com percentil por tipo de conta (na grade, isso levou o PCA de 0,40 para 0,83).
- [ ] Ampliar as faixas de busca em que o melhor valor ficou na ponta, como no DOMINANT.
- [ ] Repetir a GraphSAGE com vários sorteios de treino.
- [ ] Levar ao orientador o resultado do pix\_real na taxa real de golpes.
- [ ] Abrir o PR final, só com a sua confirmação.
- [ ] Criar atributos de mudança de comportamento: comparar cada conta com o próprio histórico (por exemplo, uma conta quieta que de repente recebe de muitos pagadores).
- [ ] Avaliar uma nota por transação, além da nota por conta, usando valor, horário e quem recebe cada Pix.
- [ ] Gerar dados cadastrais sintéticos (renda ou faturamento declarado, mudanças recentes de chave, e-mail, telefone ou aparelho, tempo e ramo do CNPJ), com distribuições de fontes públicas (IBGE, Receita, Banco Central), sobreposição entre laranjas e contas legítimas e força do sinal fraca, média e forte. Comparar sempre com e sem esses dados e deixar de fora dados pessoais sensíveis.
