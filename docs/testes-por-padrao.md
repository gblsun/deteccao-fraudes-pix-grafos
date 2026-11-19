---
tags: [metodo]
---

# Testes de hipótese por padrão de fraude (H8)

O [plano de testes](plano-de-testes-estatisticos.md) compara fraude com legítima de uma vez só (H2).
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

## Próximos passos

- Atributos de grupo: densidade e ciclos entre os vizinhos suspeitos.
- Para o golpe: janelas de 1 hora e pagadores que nunca pagaram a conta antes.
- Repetir H8 no AMLworld, que rotula a tipologia de cada caso.
