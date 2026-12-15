---
tags: [resultado]
---

# Runs da nuvem para importar no MLflow

Uma run por rodada (cenário × modelo × atributos × variante) e divisão. `runs/<run_name>.json` traz
`params`, `metrics`, `metrics_por_semente` (AP de cada rede de teste) e `tags` (ambiente=nuvem, commit,
sementes, status e a máquina). `runs.csv` tem as mesmas runs numa tabela, com colunas `params.*`,
`metrics.*` e `tags.*`. O nome da run é estável: reimportar a mesma run não deve criar outra.
