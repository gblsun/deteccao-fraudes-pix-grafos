---
tags: [codigo]
---

# `scripts/02_exploracao/`

> Nota gerada por [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py) a partir das docstrings. Não edite à mão: mude a docstring no código e rode o script de novo.

Etapa 2: forma da rede, inferência sobre os atributos e visualização. Guia da pasta: [README.md](../../scripts/02_exploracao/README.md) · [mapa do código](mapa-do-codigo.md)

## [`analisar_tipo_de_rede.py`](../../scripts/02_exploracao/analisar_tipo_de_rede.py)

Que tipo de rede é a do Pix sintético? E o que passeios e cosseno dizem sobre as fraudes?

Pedido da reunião de 24/09 (estudar tipo de rede, lei de potência, Barabási–Albert,
componente gigante, passeio aleatório e similaridade de cosseno, depois implementar).
Para cada cenário e semente, gera o dataset e mede (`pixfraud.network`):

* **componentes**: fração das contas na componente gigante fraca e na forte;
* **lei de potência**: expoente `alpha`, `k_min` e distância KS da cauda dos graus
  (total, de entrada e de saída);
* **passeios aleatórios** que seguem o dinheiro a partir das vítimas: em que papel de
  conta eles terminam e que fração passa pelas coletoras;
* **cosseno × Jaccard**: para cada laranja, que fração das 5 contas mais parecidas com
  ela (pelos valores pagos, `cosine_out`, ou só pelos parceiros, `jaccard_out`) também
  é fraudulenta.

Na primeira semente do primeiro cenário, compara ainda a rede com um Erdős–Rényi e um
Barabási–Albert do mesmo tamanho (`compare_network_models`).

Saídas em reports/02_exploracao/results/:
    tipo_de_rede_execucoes.csv  uma linha por (cenário, semente)
    tipo_de_rede_resumo.csv     média e desvio por cenário
    tipo_de_rede_modelos.csv    rede × Erdős–Rényi × Barabási–Albert
    tipo_de_rede_passeios.csv   onde terminam os passeios que saem das vítimas, por papel
    tipo_de_rede_meta.json      como o resultado foi gerado
e a figura reports/02_exploracao/figures/tipo_de_rede_graus.png.

Uso:
    python scripts/02_exploracao/analisar_tipo_de_rede.py
    python scripts/02_exploracao/analisar_tipo_de_rede.py --cenarios base coletor_ativo --sementes 10

**Opções de linha de comando**

| Opção | Padrão | Para quê |
|---|---|---|
| `--config` | `'configs/experimento.yaml'` |  |
| `--arquivo-cenarios` | `'configs/cenarios.yaml'` |  |
| `--cenarios` | `['base', 'realista', 'coletor_ativo']` |  |
| `--sementes` | `5` |  |
| `--passeios` | `20` | passeios por vítima |
| `--saida` | `'reports/02_exploracao'` |  |

**Funções**

- `def main() -> None`: Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo).
- `def _measure(graph: nx.DiGraph, accounts: pd.DataFrame, walks_per_start: int, seed: int)`: As medidas de uma semente: componentes, lei de potência, passeios e cosseno × Jaccard.
- `def _degree_graphs(graph: nx.DiGraph, seed: int) -> dict[str, nx.Graph]`: A rede e dois grafos aleatórios de mesmo tamanho (Erdős–Rényi e Barabási–Albert).
- `def _ccdf(degrees: np.ndarray) -> tuple[np.ndarray, np.ndarray]`: Distribuição acumulada complementar dos graus positivos: P(grau ≥ k).
- `def _plot_degrees(graphs: dict[str, nx.Graph], graph: nx.DiGraph, path: Path, scenario: str) -> None`: Acumulada complementar dos graus (log-log) em dois painéis.

## [`criar_grafo.py`](../../scripts/02_exploracao/criar_grafo.py)

Cria, resume e salva grafos sem precisar escrever código.

O formato de saída vem da extensão: .png/.svg/.pdf (imagem), .html (interativo,
abre no navegador) ou .gexf/.graphml (para o Gephi).

Exemplos:
    # padrões de fraude prontos (fan_in, fan_out, chain, cycle, scatter_gather, mule_ring)
    python scripts/02_exploracao/criar_grafo.py padrao mule_ring --saida reports/estudos/anel.png
    python scripts/02_exploracao/criar_grafo.py padrao chain --tamanho 6 --saida reports/estudos/cadeia.html

    # qualquer CSV de transações (colunas de origem, destino e, opcionalmente, valor)
    python scripts/02_exploracao/criar_grafo.py csv estudos/dados/exemplo_transacoes.csv --contas estudos/dados/exemplo_contas.csv --saida reports/estudos/exemplo.png

    # o caminho do dinheiro em volta de uma conta do dataset sintético
    python scripts/02_exploracao/criar_grafo.py csv data/synthetic/transactions.csv --conta C000167 --saltos 2 --direcao tras --saida reports/estudos/trilha.html

    # só os Pix em ordem cronológica, com no máximo 2h de espera em cada conta
    python scripts/02_exploracao/criar_grafo.py csv data/synthetic/transactions.csv --conta C000167 --temporal --espera 2h --saltos 4 --saida trilha_temporal.png

    # cores pelos grupos (comunidades de Louvain) em vez dos papéis
    python scripts/02_exploracao/criar_grafo.py csv estudos/dados/exemplo_transacoes.csv --cor grupo --saida grupos.png

    # fluxo máximo e o que bloquear entre contas de origem e um destino
    python scripts/02_exploracao/criar_grafo.py fluxo estudos/dados/exemplo_transacoes.csv --de carla fabio --para conta_z --saida fluxo.png

**Opções de linha de comando**

| Opção | Padrão | Para quê |
|---|---|---|
| `nome` | obrigatória |  |
| `--tamanho` | — | nº de vítimas, contas na cadeia etc. (depende do padrão) |
| `arquivo` | obrigatória |  |
| `--origem` | `'sender'` | coluna da conta pagadora |
| `--destino` | `'receiver'` | coluna da conta recebedora |
| `--valor` | `'amount'` | coluna do valor (opcional) |
| `--contas` | — | CSV com account_id e role, para colorir por papel (padrão: accounts.csv na mesma pasta, se existir) |
| `--conta` | — | recorta o grafo em volta desta conta |
| `--saltos` | `2` | alcance do recorte (padrão: 2) |
| `--direcao` | `'ambos'` | frente = para onde o dinheiro foi; tras = de onde veio |
| `--temporal` | desligada | com --conta: só segue Pix em ordem cronológica (precisa da coluna timestamp) |
| `--espera` | — | com --temporal: tempo máximo parado em cada conta, ex.: 30min, 2h, 1D |
| `--cor` | `'papel'` | papel (padrão) ou grupo = comunidades de Louvain |
| `arquivo` | obrigatória |  |
| `--de` | — | conta(s) de origem |
| `--para` | — | conta de destino |
| `--contas` | — | CSV com account_id e role, para colorir por papel |
| `--saida` | — | arquivo de saída (.png, .svg, .pdf, .html, .gexf, .graphml) |

**Funções**

- `def main() -> None`: Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo).
- `def _attach_roles(graph: nx.DiGraph, accounts_path: str | None, transactions_path: Path) -> None`: Copia o papel de cada conta (de accounts.csv) para os vértices do grafo, se houver.

## [`inferencia_atributos.py`](../../scripts/02_exploracao/inferencia_atributos.py)

Inferência sobre os atributos, antes dos modelos: o que distingue as contas fraudulentas?

Etapa 2 do fluxo da pesquisa (ver docs/plano-de-testes-estatisticos.md). Roda
nas **sementes de validação** (1001, 1002...), as mesmas da otimização dos
hiperparâmetros, para não tocar nas redes de teste (sementes 1 a 10).

Para cada cenário e semente:

* **fraude × legítima** (2 grupos): Mann-Whitney com delta de Cliff e Holm
  (`stats.compare_groups`);
* **entre os 6 papéis** (normal, comércio, vítima, laranja, intermediário,
  coletor): Kruskal-Wallis com ε² e Holm (`stats.kruskal_groups`) e, nos
  atributos com efeito pelo menos médio na primeira semente, o teste de Dunn
  para saber que pares de papéis diferem (`stats.dunn_posthoc`);
* **variáveis categóricas × fraude** (conta de empresa, conta nova, recebeu Pix
  de madrugada): qui-quadrado, Fisher exato e razão de chances
  (`stats.contingency_test`).

O resumo diz, para cada atributo, o efeito médio entre as sementes e em quantas
delas o teste deu significativo depois do Holm: um efeito que só aparece numa
semente não é um efeito.

Saídas em reports/02_exploracao/results/:
    inferencia_fraude.csv        (cenário, atributo): delta de Cliff médio, IC 95% e sementes significativas
    inferencia_papeis.csv        (cenário, atributo): ε² médio, IC 95%, sementes significativas e papel de maior mediana
    inferencia_dunn.csv          (cenário, atributo, par de papéis): z, p de Holm, na primeira semente
    inferencia_categoricas.csv   (cenário, variável): V de Cramér, razão de chances e sementes significativas
    inferencia_execucoes.csv     uma linha por (cenário, semente, teste, atributo): tudo o que foi calculado
    inferencia_meta.json         como o resultado foi gerado
e a figura reports/02_exploracao/figures/inferencia_papeis.png (ε² atributo × cenário).

Uso:
    python scripts/02_exploracao/inferencia_atributos.py
    python scripts/02_exploracao/inferencia_atributos.py --cenarios calibrado --sementes 5

**Opções de linha de comando**

| Opção | Padrão | Para quê |
|---|---|---|
| `--config` | `'configs/experimento.yaml'` |  |
| `--arquivo-cenarios` | `'configs/cenarios.yaml'` |  |
| `--cenarios` | `['realista', 'negativos_dificeis', 'cal…` |  |
| `--sementes` | `5` | sementes de validação: 1001, 1002, ... |
| `--saida` | `'reports/02_exploracao'` |  |

**Funções**

- `def main() -> None`: Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo).
- `def categorical_variables(accounts: pd.DataFrame, tx: pd.DataFrame) -> dict[str, pd.Series]`: Variáveis sim/não de cada conta, para cruzar com o gabarito.
- `def summarize(runs: pd.DataFrame) -> pd.DataFrame`: Por (cenário, atributo): efeito médio, IC 95% t entre as sementes e em quantas o p de Holm < alfa.
- `def _plot_roles(summary: pd.DataFrame, names: list, n: int, path: Path) -> None`: Matriz atributo × cenário do ε² médio do Kruskal-Wallis entre os papéis.

## [`padroes_no_tempo.py`](../../scripts/02_exploracao/padroes_no_tempo.py)

H8 medido no tempo: a marca de cada padrão aparece quando os Pix precisam caber em 24 horas e em ordem?

Em `testes_por_padrao.py`, as marcas de forma só denunciavam o grupo, e não a conta. Um motivo possível é a
medida: um ciclo conta mesmo que um Pix seja do dia 3 e o outro do dia 28, e pessoas comuns fecham muitos ciclos
assim num mês. Este script compara cada marca **antiga** com a mesma marca **no tempo**:

* ciclo: `ciclos_curtos` × `voltas_24h` (o dinheiro sai e volta em 24 horas);
* espalha-e-junta e bipartido: `caminhos_paralelos` × `paralelos_24h`;
* golpe: `max_daily_in_degree` × `estranhos_e_sai` (recebe de pagadores novos numa hora e manda embora).

Duas referências: uma amostra das legítimas e um **controle difícil** (comércios para o golpe; legítimas com os
mesmos graus de entrada e saída para as formas).

**Critério, escrito antes de rodar:** a marca conta como confirmada se, contra as **duas** referências, o delta
de Cliff médio passar de 0,33 (efeito médio) e o p de Holm ficar abaixo de 0,05 em pelo menos 80% das redes.

As variantes mostram de que parâmetro o resultado depende: a estrutura sorteada de antes (`aleatorio`), a
mesma com as empresas pagando como no Pix real (`aleatorio_empresas`) e, nesta, repasses mais lentos.

Saídas em reports/02_exploracao/results/: padroes_tempo_execucoes.csv (um teste por linha),
padroes_tempo_resumo.csv (média das redes e o veredito) e padroes_tempo_meta.json; figura padroes_tempo.png.

Uso:
    python scripts/02_exploracao/padroes_no_tempo.py --sementes 20 --processos 8

**Opções de linha de comando**

| Opção | Padrão | Para quê |
|---|---|---|
| `--config` | `'configs/experimento.yaml'` |  |
| `--arquivo-cenarios` | `'configs/cenarios_pix_real.yaml'` |  |
| `--variantes` | `list(VARIANTS)` |  |
| `--quadrilhas` | `10` | nº médio por rede, como em testes_por_padrao.py |
| `--sementes` | `20` |  |
| `--primeira-semente` | `3001` | sementes não usadas em outro estudo |
| `--processos` | `1` |  |
| `--saida` | `'reports/02_exploracao'` |  |

**Funções**

- `def main() -> None`: Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo).
- `def one_network(variant: str, simulation) -> list[dict]`: Os testes de uma rede: cada marca, antiga e no tempo, contra as legítimas e contra o controle difícil.
- `def verdicts(tests: pd.DataFrame) -> pd.DataFrame`: Média das redes por marca e referência, e se a marca passa no critério contra as duas referências.
- `def _plot(summary: pd.DataFrame, path: Path) -> None`: Delta de Cliff contra o controle difícil, marca antiga e no tempo, um painel por variante.

## [`testes_por_padrao.py`](../../scripts/02_exploracao/testes_por_padrao.py)

Testes de hipótese por padrão de fraude: cada formato deixa a marca prevista, e os modelos o acham?

Complementa `inferencia_atributos.py`. Aquele script compara fraude com legítima
e os papéis entre si; este separa as contas da quadrilha pelo **padrão** de que
participaram (`patterns.pattern_members`): golpe (fan-in na laranja), repasse
(laranja -> cadeia -> coletora), ciclo, espalha-junta, bipartido e saída da
coletora. Hipóteses e leitura: docs/testes-por-padrao.md e
notebooks/03_testes_por_padrao.ipynb.

Cenário `aleatorio` com mais quadrilhas (`--quadrilhas`, 10 por padrão), para
que cada padrão tenha contas suficientes em cada semente.

1. **A marca existe?** Sementes de validação (1001, 1002...):
   * Mann-Whitney unilateral, padrão × contas legítimas e padrão × um controle
     difícil (o legítimo que imita o padrão: comércios para o fan-in e a saída,
     quem repassa o salário para o repasse), com delta de Cliff e Holm por
     padrão (`stats.pattern_tests`);
   * modelo nulo com graus preservados (`stats.null_model_tests`) para as
     marcas estruturais: ciclos curtos (ciclo), caminhos paralelos
     (espalha-junta e bipartido) e densidade entre as contas do padrão.
     Contas de grau baixo quase nunca fecham ciclos por acaso; a pergunta certa
     é "mais do que o acaso com estes graus?", e não "mais do que uma pessoa
     comum, que vive numa comunidade densa?".
2. **Os modelos acham?** Sementes de teste (1 a 10): todos os modelos do
   explorador (`exploration.all_model_scores`, atributos `completo`); para
   cada padrão, o recall no top-k (k = nº de fraudes) e o teste hipergeométrico
   contra um top-k sorteado.

Saídas em reports/02_exploracao/results/:
    testes_padrao_mw.csv        (semente, padrão, referência, atributo): medianas, p, p de Holm, delta de Cliff
    testes_padrao_nulo.csv      (semente, padrão, estatística): observado, média e desvio nulos, z, p empírico
    testes_padrao_membros.csv   (semente, padrão, papel): nº de contas
    testes_padrao_modelos.csv   (semente, modelo, padrão): contas, achadas no top-k, recall, esperado e p
    testes_padrao_meta.json     como o resultado foi gerado

Uso:
    python scripts/02_exploracao/testes_por_padrao.py
    python scripts/02_exploracao/testes_por_padrao.py --sementes-validacao 2 --sementes-teste 3 --amostras-nulas 20

**Opções de linha de comando**

| Opção | Padrão | Para quê |
|---|---|---|
| `--config` | `'configs/experimento.yaml'` |  |
| `--arquivo-cenarios` | `'configs/cenarios.yaml'` |  |
| `--cenario` | `'aleatorio'` |  |
| `--quadrilhas` | `10` | nº (médio) de quadrilhas por rede |
| `--sementes-validacao` | `5` | 1001, 1002, ...: a marca existe? |
| `--sementes-teste` | `10` | 1, 2, ...: os modelos acham? (0 = pular) |
| `--amostras-nulas` | `50` |  |
| `--saida` | `'reports/02_exploracao'` |  |

**Funções**

- `def main() -> None`: Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo).
- `def marks(prepared, accounts: pd.DataFrame, tx: pd.DataFrame, members: pd.DataFrame, seed: int) -> list[dict]`: Os testes de Mann-Whitney de uma semente, contra as legítimas e contra o controle difícil.
- `def structural_null(graph: nx.DiGraph, members: pd.DataFrame, n_samples: int, seed: int) -> list[dict]`: As marcas estruturais de cada padrão contra grafos aleatórios com os mesmos graus.
- `def found_by_models(scores: dict, labels: pd.Series, members: pd.DataFrame, seed: int) -> list[dict]`: Para cada modelo e padrão: quantas contas do padrão estão no top-k, contra um sorteio de k contas.

## [`testes_por_padrao_externo.py`](../../scripts/02_exploracao/testes_por_padrao_externo.py)

H8 fora do gerador: os padrões de lavagem do AMLworld deixam a marca prevista, e os modelos os acham?

Repete `testes_por_padrao.py` num dataset que não fomos nós que geramos e que diz a tipologia de cada
tentativa de lavagem. A rede é uma só (o período inteiro), então não há repetição por semente: o tamanho
da amostra é o nº de contas de cada padrão. As hipóteses (`HYPOTHESES`) foram escritas antes de ver
qualquer resultado, a partir do desenho de cada tipologia.

Cada hipótese vale para uma **posição** (`pixfraud.external.pattern_positions`): no leque de entrada, o
centro é quem recebe; as pontas são contas comuns que fizeram um Pix.

1. **A marca existe?** Mann-Whitney unilateral com Holm por padrão e delta de Cliff (positivo = como
   previsto), contra duas referências:
   * `legitimas`: uma amostra das contas sem lavagem;
   * `mesmo_grau`: legítimas com grau de entrada e de saída quase iguais. É o controle difícil: diz se
     sobra alguma marca além de "tem muitos parceiros". As hipóteses de grau não são testadas aqui.
2. **A forma é mais comum que o acaso?** Modelo nulo com os mesmos graus, para ciclos curtos, caminhos
   paralelos e densidade entre as contas do padrão.
3. **Os modelos acham?** Recall no top-k (k = nº de contas com lavagem) por tipologia e teste
   hipergeométrico contra um sorteio, com os atributos `completo`.

4. **E no tempo?** As marcas de ciclo e de caminhos paralelos contam o período inteiro. `TIME_HYPOTHESES`
   repete as duas exigindo que os Pix estejam em ordem e caibam em 24 horas, a janela de
   `padroes_no_tempo.py`, e em 72 horas, porque aqui uma lavagem dura dias. Sai em `h8_tempo.csv`;
   `--so-tempo` roda só esta parte.

**O recorte importa.** As tentativas de lavagem usam várias moedas. Só com dólar (`amlworld_pix`), a
maioria fica partida e a forma some; por isso o padrão aqui é ACH e Wire em todas as moedas. As marcas
usadas são contagens, tempos e razões dentro da conta, que não dependem da moeda. O quanto de cada
tentativa sobrou sai em `h8_recorte.csv`.

Saídas em reports/amlworld/results/ (com `--nome` no lugar de h8): h8_marcas.csv, h8_tempo.csv, h8_nulo.csv,
h8_modelos.csv, h8_contas.csv (nº de contas por tipologia e posição), h8_recorte.csv e h8_meta.json;
figura reports/amlworld/figures/h8_marcas.png.

Uso:
    python scripts/02_exploracao/testes_por_padrao_externo.py --dados data/external/amlworld_pix_moedas \
        --padroes data/raw/amlworld/HI-Small_Patterns.txt

**Opções de linha de comando**

| Opção | Padrão | Para quê |
|---|---|---|
| `--config` | `'configs/experimento.yaml'` |  |
| `--dados` | `'data/external/amlworld_pix_moedas'` |  |
| `--padroes` | `'data/raw/amlworld/HI-Small_Patterns.tx…` |  |
| `--amostra-legitimas` | `2000` |  |
| `--vizinhas` | `5` | legítimas de mesmo grau por conta do padrão |
| `--amostras-nulas` | `50` |  |
| `--modelos` | `MODELS` | vazio = pular |
| `--so-tempo` | desligada | só as marcas em 24 e 72 horas (parte 4) |
| `--semente` | `42` |  |
| `--nome` | `'h8'` | prefixo dos arquivos de saída |
| `--saida` | `'reports/amlworld'` |  |

**Funções**

- `def main() -> None`: Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo).
- `def _kept(patterns: pd.DataFrame, tx: pd.DataFrame) -> pd.DataFrame`: Quanto de cada tipologia sobrou no recorte: transações e tentativas inteiras.
- `def _marks(accounts, tx, graph, labels, members, args) -> pd.DataFrame`: Mann-Whitney de cada hipótese, contra a amostra de legítimas e contra as de mesmo grau.
- `def _time_marks(accounts, tx, graph, labels, members, args) -> pd.DataFrame`: Ciclo e caminhos paralelos no período inteiro e nas janelas de `TIME_WINDOWS`, contra as duas referências.
- `def _references(features, labels, members, args) -> tuple[pd.Index, dict[str, pd.Index]]`: Uma amostra das legítimas e, para cada padrão, as legítimas de grau de entrada e de saída mais parecido.
- `def _null(graph, members, args) -> pd.DataFrame`: As marcas de forma de cada tipologia contra redes sorteadas com os mesmos graus.
- `def _models(accounts, tx, config, members, models) -> pd.DataFrame`: Recall no top-k de cada tipologia, por modelo, contra um sorteio de k contas.
- `def _plot(marks: pd.DataFrame, path: Path) -> None`: Delta de Cliff de cada hipótese contra as legítimas e contra as legítimas de mesmo grau.

## [`visualizar_rede.py`](../../scripts/02_exploracao/visualizar_rede.py)

Gera o explorador interativo da rede inteira (HTML).

A página mostra todas as contas e relações, com busca, filtros por papel, cor
por papel / risco / grupo (Louvain), clique para ver a vizinhança e uma linha
do tempo dia a dia. O risco vem de **todos os modelos**, e um seletor na página
escolhe qual deles pinta as contas, com a lista separada em não
supervisionados e supervisionados (os que usam os rótulos, com validação
cruzada: cada conta recebe o escore de um modelo treinado sem ela). Em cada
grupo, os modelos vêm do mais eficaz ao menos, pela average precision (AP)
que tiveram nesta rede, mostrada ao lado do nome. As redes
neurais para grafos (DOMINANT e GraphSAGE) entram só se o extra `gnn`
estiver instalado. Com `--modelo`, a página usa um detector só, como antes.

Uso:
    python scripts/02_exploracao/visualizar_rede.py
    python scripts/02_exploracao/visualizar_rede.py --modelo isolation_forest --atributos grafo_avancado --saida reports/estudos/rede_if.html

**Opções de linha de comando**

| Opção | Padrão | Para quê |
|---|---|---|
| `--config` | `'configs/experimento.yaml'` |  |
| `--dados` | `'data/synthetic'` |  |
| `--modelo` | — | usa só este detector (padrão: todos os modelos, com seletor na página) |
| `--atributos` | `'completo'` |  |
| `--seed` | `42` | semente dos modelos supervisionados e das GNN |
| `--saida` | `'reports/estudos/rede_completa.html'` |  |

**Funções**

- `def main() -> None`: Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo).
