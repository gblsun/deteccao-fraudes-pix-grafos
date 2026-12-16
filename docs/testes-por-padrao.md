---
tags: [metodo]
---

# Testes de hipótese por padrão de fraude (H8)

O [plano de testes](plano-de-testes-estatisticos.md) compara fraude com legítima de uma vez só (H2; ver o [quadro das hipóteses](hipoteses.md)).
Esta nota separa as contas da quadrilha pelo **padrão** de que participaram e pergunta duas coisas.
A marca que a teoria dos grafos prevê para cada formato aparece na rede? E os modelos acham as
contas de cada formato?

- Análise completa, com figuras: [`notebooks/03_testes_por_padrao.ipynb`](../notebooks/03_testes_por_padrao.ipynb).
- Números: [`testes_por_padrao.py`](../scripts/02_exploracao/testes_por_padrao.py), que grava
  `reports/02_exploracao/results/testes_padrao_*.csv` (~35 min).
- Slides no formato da apresentação de IC: [`anexos/IC_H8_testes_por_padrao.pdf`](anexos/IC_H8_testes_por_padrao.pdf).

## Como foi testado

- **Rede**: cenário `aleatorio` com ~10 quadrilhas por rede, para cada padrão ter dezenas de contas.
  A inferência usa as sementes de validação 1001 a 1005; a detecção, as sementes de teste 1 a 10.
- **Quem é de qual padrão**: `patterns.pattern_members` lê a coluna `scenario` das transações. Golpe
  é a laranja que recebe; saída é a coletora que envia; os repasses incluem as duas pontas da quadrilha.
- **Teste**: Mann-Whitney unilateral (`stats.pattern_tests`), Holm por padrão, delta de Cliff com o
  sinal da H₁ (positivo = como previsto). São usadas duas referências: as contas legítimas e um
  **controle difícil**, o legítimo que faz o mesmo movimento (comércio para o golpe e a saída, quem
  repassa o salário para o repasse).
- **Modelo nulo** (`stats.null_model_tests`): 50 grafos com os mesmos graus, para os ciclos curtos
  (`patterns.cycles_through`), os caminhos paralelos (`patterns.parallel_paths`) e a densidade entre as
  contas do padrão.
- **Detecção**: recall no top-k (k = nº de contas da quadrilha) de cada modelo por padrão,
  hipergeométrico contra o acaso e Kruskal-Wallis + Dunn entre padrões.

## Resultados

| Padrão | Marca prevista | Contra as legítimas | Contra o controle difícil / acaso |
|---|---|---|---|
| Repasse | atravessa, fica pouco | confirmada (δ +0,70 a +0,78) | confirmada × repassa salário (δ +0,62 a +0,71) |
| Saída | concentra e tira | confirmada (δ +0,84 a +0,93) | confirmada × comércio (δ +0,66 a +0,96) |
| Bipartido | bloco denso, atravessa | fluxo sim (δ +0,81), caminhos não | densidade ≫ acaso (z ≈ 134) |
| Ciclo | ciclos curtos | ao contrário (δ −0,71) | acima do acaso (z ≈ 2,3; 3 de 5 sementes) |
| Espalha-junta | caminhos paralelos | ao contrário (δ −0,45) | acima do acaso (z ≈ 2,9; 3 de 5 sementes) |
| Golpe | muitos pagadores | fraca (δ +0,30) | ao contrário × comércio (δ −0,82) |

1. **Tempo e fluxo** são as marcas mais robustas: separam a quadrilha até do legítimo que imita o movimento.
2. As marcas de **forma** só aparecem contra o modelo nulo, e são marcas do **grupo**. Pessoas comuns
   vivem em círculos densos e fecham ciclos o tempo todo; olhar a conta sozinha não basta.
3. O **golpe** é o elo que mais escapa. O fan-in tem 2 a 4 pagadores e se confunde com o comércio,
   o mesmo motivo do falso positivo de H7.
4. Nos modelos, a saída é o padrão mais fácil e o golpe o mais difícil. No PCA: Kruskal-Wallis
   H = 36,4, p < 0,001, ε² = 0,65. Com rótulos, todos os padrões ficam acima de 0,85 de recall.

**Ressalvas**: poucas contas por padrão em cada rede (7 a 46). Os formatos vêm do gerador. Com 50
grafos nulos, o menor p empírico é ≈ 0,02.

## H8 fora do gerador: o AMLworld

**Atravessar dinheiro e ter caminhos paralelos se sustentam num dataset que não fomos nós que
geramos; repassar rápido, não.** O AMLworld diz a tipologia de cada tentativa de lavagem, então dá
para repetir os testes lá
([`testes_por_padrao_externo.py`](../scripts/02_exploracao/testes_por_padrao_externo.py); as
hipóteses foram escritas no código antes de ver os resultados).

Os dados são as transferências ACH e Wire em todas as moedas: 253 mil contas, 700 mil transações e
370 tentativas de lavagem. A primeira versão usava só dólar, e nela só 14 das 370 tentativas ficavam
inteiras; com todas as moedas, são 358.

Cada conta é comparada com duas referências: 2000 legítimas sorteadas e legítimas de **mesmo grau**
(nº de parceiros quase igual). A segunda é a que importa: contra as sorteadas, quase tudo separa,
porque uma conta legítima típica tem um parceiro só. Delta de Cliff, positivo = como previsto:

| Tipologia e posição | Marca prevista | × legítimas | × mesmo grau |
|---|---|:---:|:---:|
| espalha-e-junta, origem | caminhos paralelos | +1,00 | **+0,99** |
| espalha-e-junta, meio | atravessa | +0,93 | **+0,59** |
| espalha-e-junta, meio | fica pouco tempo | +0,75 | −0,33 |
| ciclo | atravessa | +0,93 | **+0,55** |
| ciclo | fica pouco tempo | +0,75 | −0,03 |
| ciclo | ciclos curtos | +0,31 | −0,01 |
| pilha, origem | caminhos paralelos | +0,77 | **+0,22** |
| pilha, meio | atravessa | +0,92 | **+0,58** |
| pilha, meio | fica pouco tempo | +0,83 | −0,21 |
| aleatório, meio | atravessa | +0,93 | **+0,56** |
| aleatório, meio | fica pouco tempo | +0,86 | −0,05 |
| junta-e-espalha, centro | atravessa | +0,87 | +0,18 |
| junta-e-espalha, centro | fica pouco tempo | +0,84 | +0,01 |

*Em negrito, p de Holm < 0,001 contra as de mesmo grau; as outras dessa coluna têm p ≥ 0,06. Contra
as legítimas sorteadas, todas têm p < 0,001. Leques e bipartidos só têm hipóteses de grau, todas
confirmadas contra as sorteadas (+0,54 a +0,99). Fonte:
[`h8_marcas.csv`](../reports/amlworld/results/h8_marcas.csv).*

![Marca prevista de cada tipologia no AMLworld](../reports/amlworld/figures/h8_marcas.png)

- **O tempo de permanência é o aviso mais importante.** Ele é o sinal mais forte no dataset
  sintético, onde as laranjas repassam em ~30 minutos por construção. No AMLworld, a lavagem dura
  dias. Golpe no Pix e lavagem bancária são coisas diferentes, então isso não prova que o sinal
  falha no Pix; prova que ele **depende de uma hipótese nossa**.
- **As marcas de forma continuam sendo do grupo.** Contra 50 redes sorteadas com os mesmos graus,
  caminhos paralelos, densidade e ciclos curtos são mais comuns nas 8 tipologias (p = 0,02, o
  menor possível com 50 redes). Mas o ciclo não distingue a conta da vizinha legítima de mesmo
  grau ([`h8_nulo.csv`](../reports/amlworld/results/h8_nulo.csv)).
- **Os modelos** (atributos `completo`, k = 5618 contas; um sorteio acharia 2,2% de cada tipologia):

  | Tipologia | PCA | kNN | DBSCAN | ECOD | Isolation Forest |
  |---|:---:|:---:|:---:|:---:|:---:|
  | ciclo | **57%** | 55% | 54% | 27% | 19% |
  | espalha-e-junta | **46%** | 43% | 44% | 25% | 20% |
  | aleatório | **40%** | 35% | 32% | 25% | 19% |
  | leque de saída | **31%** | 31% | 29% | 18% | 13% |
  | junta-e-espalha | 25% | **28%** | 28% | 15% | 11% |
  | leque de entrada | 25% | **26%** | 24% | 18% | 16% |
  | pilha | 19% | **19%** | 18% | 14% | 8% |
  | bipartido | **14%** | **14%** | 13% | 9% | 7% |

  Fonte: [`h8_modelos.csv`](../reports/amlworld/results/h8_modelos.csv).
- **O que mudou em 14/12/2026:** os valores passaram a entrar convertidos para dólar, e não mais somados
  entre moedas. A marca "atravessa" ficou bem mais forte (de +0,32 a +0,35 para +0,55 a +0,59), porque
  antes um repasse em outra moeda parecia perda ou sobra de dinheiro. O DBSCAN, que faltava, acompanha o
  kNN e o PCA. Nenhuma conclusão mudou.

**Ressalvas**: é uma rede só, sem repetição. As contas de uma mesma tentativa não são
independentes, então os p-valores saem menores do que deveriam; o tamanho do efeito é mais confiável.
O teste conta ciclos de até 5 contas, e 21 das 54 tentativas de ciclo são maiores.

## Próximos passos

- ~~Atributos de grupo: densidade e ciclos entre os vizinhos suspeitos~~: testados em 13/12/2026, não
  ajudam quando o grupo sai da própria fila de risco ([resultados, seção 5.1](resultados.md)). Falta
  tentar a partir das contas já contestadas.
- ~~Janelas de 1 hora e pagadores que nunca pagaram a conta antes~~: testados, ajudam com DBSCAN.
- ~~Repetir H8 no AMLworld~~: feito em 13/12/2026 (seção acima).
- No AMLworld, testar ciclos de mais de 5 contas. ~~Refazer a avaliação da seção 8 dos
  [resultados](resultados.md) com todas as moedas~~: feito em 14/12/2026.
- ~~Refazer a tabela dos modelos acima com os valores em dólar e com o DBSCAN~~: feito em 14/12/2026.
