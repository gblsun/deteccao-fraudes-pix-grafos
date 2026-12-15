# Resultados da grade rodada na nuvem (Anthropic)

Rodada de 14/12/2026, gerada do zero (nenhum CSV antigo reaproveitado), com o mesmo ajuste de hiperparâmetros
para todos os modelos. Esta pasta é atualizada a cada ~5 minutos enquanto a grade roda; não misture com os
resultados do PC (ambiente local), que ficam em outra pasta.

| Arquivo | O que tem |
|---|---|
| `grade_resumo.csv` | AP média, desvio, precision@k e ROC-AUC por ambiente, cenário, modelo, atributos, variante e divisão (10 redes de teste) |
| `grade_por_semente.csv` | as mesmas métricas em cada rede de teste |
| `grade_busca_hiperparametros.csv` | todos os candidatos testados e a AP de validação de cada um |
| `ambiente.csv` | uma linha por rodada: ambiente, rodada, tentativa, inicio, fim, status, commit, sementes, config, e a máquina |
| `ambiente_maquina.json` | sistema, kernel, CPU, núcleos, memória, GPU, versões de Python e bibliotecas, commit |
| `grade_meta.json` | desenho da grade: sementes, espaços de busca, parâmetros fixos, observações |
| `mlflow/runs/*.json`, `mlflow/runs.csv` | as mesmas rodadas no formato de runs do MLflow, para importar no PC (ver `mlflow/LEIA-ME.md`) |

Desenho: redes de teste 1 a 10 (as mesmas para todos), validação 1001 a 1003 (só para escolher
hiperparâmetros, até 8 candidatos por modelo), treino dos supervisionados 2001 a 2010 (rede separada da de
teste). Divisões: `sem rótulos` (não supervisionados), `redes separadas` (supervisionado treinado numa rede e
testado em outra: é a que vale) e `mesma rede (5 dobras)` (só para comparar com o jeito antigo).
Os scripts que rodaram a grade ficaram fora do repositório; o hash deles está em `ambiente_maquina.json`.
