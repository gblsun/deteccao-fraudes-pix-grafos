---
tags: [ideia]
---

# Detecção conformal com controle de alarmes falsos

Volta para as [ideias futuras](ideias-futuras.md).

**Implementada em 13/12/2026:** [`pixfraud.conformal`](../../src/pixfraud/conformal.py) e
[`avaliar_conformal.py`](../../scripts/04_avaliacao/avaliar_conformal.py), com os números na
[seção 7.1 dos resultados](../resultados.md). Abaixo, a ideia como foi escrita e o que ainda falta.

## A ideia

Hoje cada modelo devolve uma fila de risco, e a decisão de quantas contas investigar (o
top-k) é arbitrária. A [detecção conformal](../glossario/deteccao-conformal.md) transforma
o escore de **qualquer** modelo num p-valor por conta ("quão estranha é esta conta perto das
normais?"), e a correção de Benjamini-Hochberg escolhe quantas marcar com uma garantia
operacional: **no máximo q% das contas marcadas são alarmes falsos**.

É a resposta à pergunta "existe teste de hipótese para dizer se a conta é fraude?" (conversa
de 08/10, ver o [diário](../diario/2026-10-08.md)): o
[Kruskal-Wallis](../glossario/kruskal-wallis.md) compara grupos e não classifica; o p-valor
conformal testa conta por conta.

## Como se encaixaria

- Uma camada sobre `pixfraud.models` (por exemplo, `pixfraud/models/conformal.py`), sem
  mudar os modelos: recebe os escores e um conjunto de calibração e devolve p-valores e a
  marcação com FDR controlada.
- **Calibração:** contas sabidamente legítimas (na rede sintética, uma parte das legítimas
  sorteada; no Pix real, contas antigas sem contestação), separadas das contas avaliadas.
- **Avaliação:** a FDR observada fica abaixo de q? Quantas fraudes são achadas com q = 5%,
  10% e 20%? Comparar entre PCA, kNN, autoencoder e "PageRank relativo + DBSCAN", nos
  cenários realistas.
- No [explorador](../../app/guia-do-explorador.md), q substituiria o top-k como controle:
  "investigue estas contas; no máximo 10% são alarmes falsos".

## O que falta

- ~~Decidir de onde vem a calibração~~: dos meses anteriores, com as fraudes já confirmadas fora.
- ~~Conferir a garantia com fraudes escondidas~~: os alarmes falsos não passam do limite, mas a
  detecção desaba (de 98% para 61% com 10% escondidas, no realista (BCB)).
- Usar os escores para limpar a calibração antes de calcular os p-valores, e medir o que acontece
  quando o golpe muda de um mês para o outro.
- Trocar o top-k do [explorador](../../app/guia-do-explorador.md) pelo $q$.
- Referências: Vovk, Gammerman e Shafer (2005), *Algorithmic Learning in a Random World*;
  Bates et al. (2023), "Testing for outliers with conformal p-values"; Benjamini e Hochberg
  (1995). Ainda sem fichamento em [`leituras/`](../leituras/mapa-das-leituras.md).
