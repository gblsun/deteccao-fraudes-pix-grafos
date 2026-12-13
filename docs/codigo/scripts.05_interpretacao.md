---
tags: [codigo]
---

# `scripts/05_interpretacao/`

> Nota gerada por [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py) a partir das docstrings. Não edite à mão: mude a docstring no código e rode o script de novo.

Etapa 5: os erros dos modelos. Guia da pasta: [README.md](../../scripts/05_interpretacao/README.md) · [mapa do código](mapa-do-codigo.md)

## [`investigar_calibrado.py`](../../scripts/05_interpretacao/investigar_calibrado.py)

Por que os atributos de grafo perdem no cenário `calibrado`? (resultados, seção 2.7)

No `realista`, o grafo vence os atributos tabulares; no `calibrado`, o cenário mais
próximo do Pix real, perde e mal passa do acaso. O script responde três perguntas:

1. **Quem está na frente das fraudes na fila?** Conta as legítimas com escore maior que o da
   fraude mediana e diz de que grupo são: comércio, organizador de vaquinha, quem repassa o
   salário, vítima, assalariado ou pessoa comum. O grupo vem do gerador; o detector não o vê.
2. **Comparar cada conta só com as do mesmo tipo resolve?** Usa o tipo da conta (PF ou PJ), que
   um banco conhece, e não o papel na fraude. Variantes da fila:

   * `original`: como nos outros estudos;
   * `fila_por_tipo`: o mesmo escore, trocado pelo percentil entre as contas do mesmo tipo;
   * `atributos_por_tipo`: cada atributo padronizado dentro do tipo, antes do detector;
   * `so_pf`: detector treinado e avaliado só nas PF. **Otimista**: no gerador nenhuma fraude
     é PJ, então tirar as PJ não custa nada; na vida real custaria;
   * `sem_comercios` e `sem_comercios_e_parecidas`: diagnósticos, não usáveis na prática. O
     escore original, sem contar na avaliação os comércios (e quem organiza vaquinha ou repassa
     o salário). Mostram quanto da perda vem desses grupos.

3. **Que mudança derruba o grafo?** Liga no `realista`, uma de cada vez, e desliga do
   `calibrado`, uma de cada vez, as mudanças que separam os dois (`GROUPS`).

A average precision (AP) cai sozinha quando a fraude fica mais rara. Por isso há também a
`ap_mesma_taxa`: a AP que a mesma fila teria se as fraudes fossem `--taxa` das contas
(cada legítima ganha um peso).

Saídas em reports/05_interpretacao/results/:
    calibrado_execucoes.csv     (cenário, semente, atributos, modelo, variante): AP nas duas taxas
    calibrado_resumo.csv        média e IC 95% de cada métrica
    calibrado_comparacoes.csv   pareado por semente: grafo × tabular em cada variante
    calibrado_variantes.csv     pareado por semente: cada variante × original
    calibrado_fila.csv          quem está à frente da fraude mediana, por grupo
    calibrado_meta.json         como o resultado foi gerado
e as figuras calibrado_fila.png e calibrado_mudancas.png em reports/05_interpretacao/figures/.

Uso:
    python scripts/05_interpretacao/investigar_calibrado.py --sementes 30 --processos 8

**Opções de linha de comando**

| Opção | Padrão | Para quê |
|---|---|---|
| `--config` | `'configs/experimento.yaml'` |  |
| `--arquivo-cenarios` | `'configs/cenarios.yaml'` |  |
| `--sementes` | `30` | nº de repetições por cenário (sementes 1, 2, ...) |
| `--taxa` | `0.006` | taxa de fraude comum da ap_mesma_taxa |
| `--processos` | `1` | sementes rodando ao mesmo tempo (memória!) |
| `--saida` | `'reports/05_interpretacao'` |  |

**Funções**

- `def main() -> None`: Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo).
- `def _scenarios(saved: dict[str, dict]) -> dict[str, dict]`: `realista` e `calibrado`, mais cada grupo de `GROUPS` ligado no primeiro e desligado do segundo.
- `def _one_network(name, simulation, config, seed, rate)`: Gera uma rede e mede a fila de cada (atributos, modelo): AP por variante e quem está na frente.
- `def _legit_group(accounts: pd.DataFrame, tx: pd.DataFrame) -> pd.Series`: O grupo de cada conta, do mais específico para o mais geral (uma conta pode caber em vários).
- `def _standardize_by_type(table: pd.DataFrame, company: pd.Series) -> pd.DataFrame`: Cada atributo, em log, com média 0 e desvio 1 entre as contas do mesmo tipo (PF ou PJ).
- `def _shares(queues: pd.DataFrame) -> pd.DataFrame`: Fração de cada grupo entre as legítimas à frente da fraude mediana (média das sementes).
- `def _plot_queue(queues: pd.DataFrame, path: Path, n: int) -> None`: Barras empilhadas: de que grupo são as legítimas à frente da fraude mediana, com o grafo.
- `def _plot_changes(summary: pd.DataFrame, path: Path, n: int, rate: float) -> None`: AP na mesma taxa de fraude, grafo × tabular, ligando e desligando cada mudança do `calibrado`.

## [`investigar_falsos_positivos.py`](../../scripts/05_interpretacao/investigar_falsos_positivos.py)

Quem são as contas no topo do risco que não são fraude? (reunião de 01/10)

Na reunião, contas de comércio apareceram com "percentil de risco 100%" no
explorador da rede. Este script responde, para cada detector:

* quais contas ficam no topo do risco e qual é o **papel real** de cada uma
  (vindo do gerador: o modelo não prevê papel nenhum, só dá um escore);
* quantos falsos positivos há entre as k primeiras (k = nº de fraudes), e de
  que papel eles são: comércio, vítima ou conta normal;
* que atributos levam esses falsos positivos ao topo (percentil de cada
  atributo da conta entre todas as contas);
* se isso muda nos cenários em que o comércio também paga (salários,
  fornecedores), como `negativos_dificeis`, `calibrado` e `aleatorio`.

A primeira semente de cada cenário é a do YAML (42), a do dataset em
`data/synthetic` e do explorador mostrado na reunião; o script confere se o
dataset gravado é mesmo esse.

Saídas em reports/05_interpretacao/results/:
    falsos_positivos_papeis.csv     uma linha por (cenário, semente, modelo): papéis no top-k
    falsos_positivos_top.csv        as `--top` contas de maior risco de cada modelo (semente 42)
    falsos_positivos_atributos.csv  percentil de cada atributo dessas contas
    falsos_positivos_testes.csv     (cenário, modelo): o modelo confunde comércio com fraude? (Fisher
                                    "no top-k" × "é comércio", só nas legítimas) e o escore ordena os
                                    papéis? (Kruskal-Wallis do escore por papel, com ε²)
    falsos_positivos_dunn.csv       que pares de papéis o escore separa (teste de Dunn, semente do YAML)
    falsos_positivos_meta.json      como o resultado foi gerado
e a figura reports/05_interpretacao/figures/falsos_positivos_comercio.png.

Uso:
    python scripts/05_interpretacao/investigar_falsos_positivos.py
    python scripts/05_interpretacao/investigar_falsos_positivos.py --cenarios base --sementes 1 --top 30

**Opções de linha de comando**

| Opção | Padrão | Para quê |
|---|---|---|
| `--config` | `'configs/experimento.yaml'` |  |
| `--arquivo-cenarios` | `'configs/cenarios.yaml'` |  |
| `--cenarios` | `['base', 'negativos_dificeis', 'calibra…` |  |
| `--sementes` | `10` | a do YAML e mais sementes 1, 2, ... |
| `--conjunto` | `'completo'` |  |
| `--top` | `20` | contas listadas por modelo na semente do YAML |
| `--dados` | `'data/synthetic'` | dataset gravado, conferido contra a semente do YAML |
| `--saida` | `'reports/05_interpretacao'` |  |

**Funções**

- `def main() -> None`: Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo).
- `def _tests_table(runs: pd.DataFrame, alpha: float=0.05) -> pd.DataFrame`: Por (cenário, modelo): razão de chances mediana do comércio no top-k, em quantas sementes o Fisher deu p < alfa, e o ε² médio do Kruskal-Wallis do escore entre os papéis.
- `def _check_saved_dataset(base, data_dir: str) -> None`: Avisa se `data_dir` não é o dataset da semente do YAML (o do explorador da reunião).
- `def _plot_share(share: pd.DataFrame, n: int, path: Path) -> None`: Mapa de calor: fração das k primeiras contas de cada modelo que são comércios.
