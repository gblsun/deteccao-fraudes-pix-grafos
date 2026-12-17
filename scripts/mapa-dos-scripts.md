---
tags: [mapa]
---

# Scripts

Pontos de entrada da pesquisa. Rode sempre da **raiz do repositório**, com o ambiente
ativado (`.venv\Scripts\Activate.ps1`). Cada script tem `--help` e uma docstring no topo
com exemplos de uso.

## Mapa

As pastas seguem as etapas da pesquisa (ver [fluxo da pesquisa](../docs/fluxo-da-pesquisa.md));
os resultados de cada etapa vão para a pasta de mesmo nome em `reports/`.

### 1. Dados

[`01_dados/`](01_dados/): gerar a rede sintética, importar dados externos e conferir o gabarito.

| Script | O que faz | Lê | Grava | Tempo aprox. |
|--------|-----------|----|-------|--------------|
| [`gerar_dataset.py`](01_dados/gerar_dataset.py) | gera um dataset sintético novo a cada execução (semente sorteada, gravada em `dataset_meta.json`; `--seed N` reproduz; `--aleatorio` sorteia também o nº de quadrilhas, laranjas, vítimas e comércios) | `configs/experimento.yaml` | `data/synthetic/` + `dataset_meta.json` | segundos |
| [`auditar_papeis.py`](01_dados/auditar_papeis.py) | confere se o papel de cada conta bate com as transações dela (`simulation.audit_roles`), em todos os cenários | `configs/cenarios.yaml`, `data/synthetic/` | `reports/01_dados/results/auditoria_*` | ~1 min (14 cenários × 20 sementes) |
| [`validar_realismo.py`](01_dados/validar_realismo.py) | o gerador parece o Pix real? médias do gerador (IC 95% entre sementes) × agregados do BCB (P2B, valores médios, Pix de empresas, golpes), com teste de equivalência, e a estrutura da rede contra o modelo nulo de graus preservados | `data/bcb/`, `configs/cenarios_pix_real.yaml` | `reports/01_dados/results/realismo_*` | ~25 min (4 cenários × 30 sementes) |
| [`importar_dataset.py`](01_dados/importar_dataset.py) | converte AMLworld ou PaySim para o formato do projeto | `data/raw/` | `data/external/<nome>/` | ~1 min |
| [`baixar_dados_bcb.py`](01_dados/baixar_dados_bcb.py) | baixa estatísticas do Pix do Banco Central | API do BCB | `data/bcb/` | segundos |

### 2. Exploração

[`02_exploracao/`](02_exploracao/): a forma da rede e os atributos, antes dos modelos.

| Script | O que faz | Lê | Grava | Tempo aprox. |
|--------|-----------|----|-------|--------------|
| [`analisar_tipo_de_rede.py`](02_exploracao/analisar_tipo_de_rede.py) | tipo de rede: lei de potência, componente gigante, comparação com Erdős–Rényi e Barabási–Albert, passeios aleatórios a partir das vítimas, cosseno × Jaccard | `configs/cenarios.yaml` | `reports/02_exploracao/results/tipo_de_rede_*.csv`, `tipo_de_rede_graus.png` | ~2 min (3 cenários × 5 sementes) |
| [`inferencia_atributos.py`](02_exploracao/inferencia_atributos.py) | testes de hipótese sobre os atributos, nas sementes de validação: Mann-Whitney (fraude × legítima), Kruskal-Wallis + Dunn (6 papéis) e Fisher nas categóricas, com efeito e Holm | `configs/cenarios.yaml` | `reports/02_exploracao/results/inferencia_*`, `inferencia_papeis.png` | ~3 min (4 cenários × 5 sementes) |
| [`testes_por_padrao.py`](02_exploracao/testes_por_padrao.py) | testes de hipótese por padrão de fraude (golpe, repasse, ciclo, espalha-junta, bipartido, saída): Mann-Whitney unilateral contra as legítimas e contra um controle difícil, modelo nulo com graus preservados para as marcas estruturais e o recall de cada modelo por padrão; leitura em [testes por padrão](../docs/testes-por-padrao.md) | `configs/cenarios.yaml` | `reports/02_exploracao/results/testes_padrao_*` | ~30 min (5 sementes de validação + 10 de teste) |
| [`padroes_no_tempo.py`](02_exploracao/padroes_no_tempo.py) | a marca de cada padrão aparece quando os Pix precisam estar em ordem e caber em 24 horas? compara a marca antiga com a nova, contra legítimas e contra um controle difícil, com critério escrito antes de rodar | `configs/cenarios_pix_real.yaml` | `reports/02_exploracao/results/padroes_tempo_*`, `padroes_tempo.png` | ~2 min (4 variantes × 20 sementes, `--processos 6`) |
| [`testes_por_padrao_externo.py`](02_exploracao/testes_por_padrao_externo.py) | repete os testes por padrão no AMLworld, que rotula a tipologia de cada lavagem: marcas contra legítimas e contra legítimas de mesmo grau, modelo nulo e recall por tipologia | `data/external/amlworld_pix_moedas/`, `data/raw/amlworld/` | `reports/amlworld/results/h8_*`, `h8_marcas.png` | ~20 min (253 mil contas) |
| [`visualizar_rede.py`](02_exploracao/visualizar_rede.py) | página HTML da rede inteira, com filtros, linha do tempo e um seletor do modelo que pinta o risco (todos os modelos, separados em não supervisionados e supervisionados e ordenados pela AP) | `data/synthetic/` | `reports/estudos/rede_completa.html` | ~1 min |
| [`criar_grafo.py`](02_exploracao/criar_grafo.py) | grafos avulsos: padrões, CSVs quaisquer, trilha do dinheiro, fluxo | CSV ou padrão | o arquivo de `--saida` | segundos |

### 3. Modelos

[`03_modelos/`](03_modelos/): ajuste, otimização dos hiperparâmetros e a vitrine de todos os modelos.

| Script | O que faz | Lê | Grava | Tempo aprox. |
|--------|-----------|----|-------|--------------|
| [`rodar_experimento.py`](03_modelos/rodar_experimento.py) | uma rodada: grafo, atributos, 2 detectores × 6 conjuntos, figuras | `data/synthetic/` | `reports/03_modelos/results/metricas.csv`, `reports/03_modelos/figures/grafo_de_calor_*`, `heatmap_risco_*` | ~1 min |
| [`avaliar_modelos.py`](03_modelos/avaliar_modelos.py) | vitrine de todos os modelos nas mesmas contas: não supervisionados, só estrutura (FRAUDAR, node2vec), semi-supervisionados (PageRank, label spreading) e tetos (Random Forest, gradient boosting, GraphSAGE); `--config configs/experimento_otimizado.yaml` avalia os hiperparâmetros otimizados | `configs/cenarios.yaml` | `reports/03_modelos/results/modelos_*` (com Friedman, postos, testes contra o acaso e Kruskal-Wallis entre cenários), `modelos_*.png` (com o diagrama de diferença crítica) | ~35 min (5 cenários × 10 sementes, 4 processos) |
| [`otimizar_hiperparametros.py`](03_modelos/otimizar_hiperparametros.py) | busca em grade dos hiperparâmetros de cada modelo, em rodadas: quando o vencedor cai na ponta da grade, ela se amplia e testa de novo, até achar o melhor; escolhida em redes de **validação** (sementes 1001+, nunca usadas na avaliação) dos cenários realistas | `configs/busca_hiperparametros.yaml`, `configs/cenarios.yaml` | `reports/03_modelos/results/otimizacao_*`, `configs/experimento_otimizado.yaml` | ~1 h (3 cenários × 2 redes, 4 processos) |

### 4. Avaliação

[`04_avaliacao/`](04_avaliacao/): repetir com várias sementes e cenários e comparar com inferência.

| Script | O que faz | Lê | Grava | Tempo aprox. |
|--------|-----------|----|-------|--------------|
| [`avaliar_robustez.py`](04_avaliacao/avaliar_robustez.py) | repete com várias sementes; IC e testes pareados | configuração | `reports/04_avaliacao/results/robustez_*.csv`, `robustez_average_precision.png` | ~4 min (10 sementes) |
| [`avaliar_sementes.py`](04_avaliacao/avaliar_sementes.py) | quantas sementes bastam? AP média e IC 95% com 10, 100, 500 e 1000 sementes; variação da média de 10 sementes sorteadas | configuração | `reports/04_avaliacao/results/sementes_*.csv`, `sementes_convergencia.png` | ~1,5 h (1000 sementes, 4 processos) |
| [`avaliar_cenarios.py`](04_avaliacao/avaliar_cenarios.py) | repete em cada cenário de dificuldade | `configs/cenarios.yaml` | `reports/04_avaliacao/results/cenarios_*.csv`, `cenarios_*.png` | ~3 h (8 cenários × 100 sementes, 8 processos); o realista (BCB), com 10 mil pessoas, leva mais. `--acrescentar` junta um cenário novo aos já salvos sem refazer os outros |
| [`avaliar_deteccao_online.py`](04_avaliacao/avaliar_deteccao_online.py) | detecção ao longo do tempo: bloqueou a tempo? | `configs/cenarios.yaml` | `reports/04_avaliacao/results/online_*`, `online_deteccao.png` | dezenas de minutos |
| [`comparar_dataset_realista.py`](04_avaliacao/comparar_dataset_realista.py) | o que muda na detecção quando o dataset vai do realista (BCB) até os números do Pix real (empresas que pagam, taxa de golpes) | `configs/cenarios_pix_real.yaml` | `reports/04_avaliacao/results/pix_real_*`, `pix_real.png` | ~7 h (30 sementes, e 10 nas redes grandes) |
| [`avaliar_janelas_de_1h.py`](04_avaliacao/avaliar_janelas_de_1h.py) | rajadas de 1 hora, pagadores novos e vizinhos suspeitos ajudam a achar a quadrilha, e a achá-la a tempo? | `configs/cenarios.yaml` | `reports/04_avaliacao/results/janelas_1h_*`, `janelas_1h.png` | ~50 min (2 cenários × 30 sementes, mais 10 ao longo do tempo, `--processos 10`) |
| [`avaliar_conformal.py`](04_avaliacao/avaliar_conformal.py) | decide conta por conta com p-valor conformal e Benjamini-Hochberg: a taxa de alarmes falsos fica abaixo da pedida? E com fraudes escondidas na calibração? | `configs/cenarios.yaml` | `reports/04_avaliacao/results/conformal_*`, `conformal.png` | ~25 min (2 cenários × 30 meses de teste, `--processos 10`) |
| [`avaliar_atributos.py`](04_avaliacao/avaliar_atributos.py) | ablação por atributo e teto supervisionado (Random Forest com os rótulos) | `configs/cenarios.yaml` | `reports/04_avaliacao/results/atributos_*`, `atributos_*.png` | ~20 min (5 sementes) |
| [`avaliar_propagacao.py`](04_avaliacao/avaliar_propagacao.py) | culpa por associação: com parte das fraudes conhecidas, quanto se acha do resto? | `configs/cenarios.yaml` | `reports/04_avaliacao/results/propagacao_*`, `propagacao_average_precision.png` | ~10 min (10 sementes) |
| [`avaliar_fraudar.py`](04_avaliacao/avaliar_fraudar.py) | FRAUDAR: blocos densos (só estrutura) contra o melhor detector e combinados | `configs/cenarios.yaml` | `reports/04_avaliacao/results/fraudar_*`, `fraudar_average_precision.png` | ~15 min (10 sementes) |
| [`avaliar_gnn.py`](04_avaliacao/avaliar_gnn.py) | redes neurais para grafos: DOMINANT (não supervisionado) e GraphSAGE (teto supervisionado) contra DBSCAN e Random Forest; precisa de `pip install -e ".[gnn]"` | `configs/cenarios.yaml` | `reports/04_avaliacao/results/gnn_*`, `gnn_average_precision.png` | ~25 min (5 sementes) |
| [`avaliar_gnn_rotulos.py`](04_avaliacao/avaliar_gnn_rotulos.py) | GraphSAGE e Random Forest treinados só com 10% ou 25% das fraudes conhecidas, contra DBSCAN e culpa por associação; precisa do torch | `configs/cenarios.yaml` | `reports/04_avaliacao/results/gnn_rotulos_*`, `gnn_rotulos_average_precision.png` | ~40 min (10 sementes) |
| [`avaliar_externo.py`](04_avaliacao/avaliar_externo.py) | mesma configuração num dataset externo, por janelas; recall por tipologia | `data/external/<nome>/` | `reports/amlworld/` | minutos por janela |

### 5. Interpretação

[`05_interpretacao/`](05_interpretacao/): entender os erros dos modelos.

| Script | O que faz | Lê | Grava | Tempo aprox. |
|--------|-----------|----|-------|--------------|
| [`investigar_falsos_positivos.py`](05_interpretacao/investigar_falsos_positivos.py) | quem são as contas de maior risco que não são fraude, com o papel real e os atributos que as levam ao topo (reunião de 01/10) | `configs/cenarios.yaml`, `data/synthetic/` | `reports/05_interpretacao/results/falsos_positivos_*`, `falsos_positivos_comercio.png` | ~1 h (4 cenários × 10 sementes) |
| [`investigar_calibrado.py`](05_interpretacao/investigar_calibrado.py) | por que os atributos de grafo perdem no realista (BCB): quem está à frente das fraudes na fila, o efeito de separar PF de PJ e que mudança do cenário derruba o grafo | `configs/cenarios.yaml` | `reports/05_interpretacao/results/calibrado_*`, `calibrado_fila.png`, `calibrado_mudancas.png` | ~1 h (18 cenários × 30 sementes, `--processos 10`) |
| [`investigar_salario.py`](05_interpretacao/investigar_salario.py) | que atributos de grafo o salário confunde: a mesma rede com e sem os Pix de salário, um atributo de cada vez | `configs/cenarios.yaml` | `reports/05_interpretacao/results/salario_*`, `salario_atributos.png` | ~25 min (2 cenários × 30 sementes, `--processos 10`) |
| [`avaliar_fraude_pj.py`](05_interpretacao/avaliar_fraude_pj.py) | quanto do ganho de separar PF de PJ sobra quando a fraude também usa empresas de fachada, em sementes novas | `configs/cenarios.yaml` | `reports/05_interpretacao/results/fraude_pj_*`, `fraude_pj.png` | ~1 h (5 frações × 30 sementes, `--processos 10`) |

### Ferramentas

[`ferramentas/`](ferramentas/): busca, grafo de notas, ilustrações e relatório.

| Script | O que faz | Lê | Grava | Tempo aprox. |
|--------|-----------|----|-------|--------------|
| [`gerar_ilustracoes.py`](ferramentas/gerar_ilustracoes.py) | figuras explicativas do README: padrões, GIF da quadrilha e recorte da rede | configuração | `reports/ilustracoes/padroes_de_fraude.png`, `quadrilha.gif`, `rede_exemplo.png` | ~1 min |
| [`ilustrar_testes.py`](ferramentas/ilustrar_testes.py) | figuras didáticas dos testes, uma por etapa: a estatística sob H₀ com a zona crítica e o valor observado, e os dados contra a normal (histograma, Q-Q plot, Shapiro-Wilk) | rede de validação, `reports/03_modelos/results/modelos_execucoes.csv` | `reports/<etapa>/figures/testes_<etapa>.png` | ~1 min |
| [`documentar_codigo.py`](ferramentas/documentar_codigo.py) | documentação do código gerada das docstrings: uma nota por módulo (funções, assinaturas, quem usa), por pasta de scripts (opções de linha de comando) e por diretório; `--verificar` só confere | código de `src/`, `scripts/`, `app/` e `tests/` | `docs/codigo/` | segundos |
| [`exportar_grafo_de_notas.py`](ferramentas/exportar_grafo_de_notas.py) | grafo de notas do Obsidian em JSON, para agentes de IA (ver [obsidian.md](../docs/obsidian.md)) | notas `.md` do cofre | `docs/grafo-de-notas.json` | segundos |
| [`gerar_historico.py`](ferramentas/gerar_historico.py) | histórico de mudanças: o que foi criado e alterado em cada dia, lido dos commits; `--dia AAAA-MM-DD` mostra um dia só | commits do git | `docs/historico-de-mudancas.md` | segundos |
| [`buscar.py`](ferramentas/buscar.py) | busca única no código (Graphify) e no texto de todas as notas, sem acentos nem LLM; para agentes de IA (ver [obsidian.md](../docs/obsidian.md)) | `graphify-out/graph.json`, notas `.md`, `docs/grafo-de-notas.json` | só imprime | ~1 s |
| [`ilustrar_grafos_de_conhecimento.py`](ferramentas/ilustrar_grafos_de_conhecimento.py) | figuras do README: grafo de notas (cores do Obsidian) e mapa do código (Graphify) | `docs/grafo-de-notas.json`, `graphify-out/graph.json` | `reports/ilustracoes/grafo_de_notas.png`, `grafo_do_codigo.png` | segundos |

### Pipeline

raiz de `scripts/`: refaz tudo na ordem.

| Script | O que faz | Lê | Grava | Tempo aprox. |
|--------|-----------|----|-------|--------------|
| [`reproduzir_tudo.py`](reproduzir_tudo.py) | refaz todos os resultados na ordem certa (ver abaixo); [`reproduzir_tudo.ps1`](reproduzir_tudo.ps1) é um atalho para ele | configuração | `reports/` | algumas horas |

`avaliar_robustez.py`, `avaliar_cenarios.py`, `avaliar_propagacao.py` e `avaliar_modelos.py`
aceitam `--processos N` (sementes em paralelo; a memória cresce com N) e `--modelos` (só
alguns detectores), e usam 20 sementes por padrão. O `reproduzir_tudo.py` passa o nº de
sementes explicitamente, então esse padrão não muda a reprodução oficial.

As avaliações longas (`avaliar_externo.py`, `avaliar_deteccao_online.py` e `avaliar_sementes.py`) salvam cada
janela ou semente assim que terminam. Se forem interrompidas, rodar de novo continua de
onde parou; `--refazer` recalcula tudo. `investigar_salario.py`, `avaliar_fraude_pj.py`,
`avaliar_conformal.py` e `avaliar_janelas_de_1h.py` também retomam (`experiment.run_resumable`): cada rede
pronta fica em `reports/<etapa>/logs/` até o fim, e mudar o código ou a configuração descarta o que havia.

## Reproduzir os resultados

Um comando refaz tudo na ordem certa. Com a configuração versionada, os resultados saem
idênticos (as sementes são fixas):

```powershell
python scripts/reproduzir_tudo.py              # completo (algumas horas); o AMLworld entra se já tiver sido importado
python scripts/reproduzir_tudo.py --rapido     # poucas sementes, em reports_teste/: só confere que tudo roda
python scripts/reproduzir_tudo.py --refazer    # recalcula também o progresso salvo das avaliações longas
python scripts/reproduzir_tudo.py --etapas dataset experimento   # só algumas etapas, na ordem do pipeline
python scripts/reproduzir_tudo.py --extras     # + rede, ilustrações, grafos e relatório; abre Graphify e Obsidian no fim
python scripts/reproduzir_tudo.py --extras --sem-abrir   # os extras, sem abrir nada
python scripts/reproduzir_tudo.py --listar     # mostra as etapas, o tempo médio e os comandos, sem rodar
```

As etapas são `dataset`, `experimento`, `robustez`, `cenarios`, `online`, `atributos`,
`propagacao`, `fraudar`, `conformal`, `janelas_1h`, `calibrado`, `salario`, `fraude_pj`, `gnn` (pulada se o
torch não estiver instalado), `externo` e `externo_h8`. O dataset usa `--seed 42`, por isso o modo completo reproduz
`reports/`. Uma etapa que falha interrompe as seguintes. O `.\scripts\reproduzir_tudo.ps1`
continua funcionando (`-Rapido`, `-Refazer`) e só chama o `.py`.

**Extras** (`--extras`, ou escolhidas uma a uma em `--etapas`): `rede`
(`visualizar_rede.py`), `ilustracoes` (`gerar_ilustracoes.py`), `historico` (`gerar_historico.py`), `notas`
(`exportar_grafo_de_notas.py`), `graphify` (`graphify update .`, pulada se o Graphify não
estiver instalado) e `relatorio` (`gerar_relatorio.py`, docx em `relatorio/saida/`). No
fim, abre no navegador a página da rede e a do Graphify (`graphify-out/graph.html`) e
abre o cofre no Obsidian pela URI `obsidian://open?path=...`, que só funciona se o cofre
já tiver sido aberto uma vez no Obsidian. `--sem-abrir` desliga isso. Continuam manuais:
o download do BCB (instável, ver [data/README.md](../data/README.md)), o
`importar_dataset.py`, o `criar_grafo.py` e o explorador em Streamlit.

**Tempo médio de cada etapa.** Cada execução anota a duração de cada etapa em
`data/tempos_reproduzir.csv` (fora do git, porque depende da máquina), separada por modo
(completo ou rápido). O `--listar` e o início de cada etapa mostram a média desse
histórico. Enquanto não houver histórico, vale a `duracao_s` do `*_meta.json` da etapa e,
no modo completo, o tempo aproximado da tabela acima. No fim, sai o tempo de cada etapa
nesta execução, a média e o total.

Cada script de avaliação grava, ao lado dos resultados, um `*_meta.json` com o commit do
git, a configuração, as sementes, a duração e as versões dos pacotes usados. Se
`alteracoes_nao_commitadas` for `true`, o resultado foi gerado com código que ainda não
estava num commit.

O que cada arquivo gerado contém está em [`reports/mapa-dos-resultados.md`](../reports/mapa-dos-resultados.md).
