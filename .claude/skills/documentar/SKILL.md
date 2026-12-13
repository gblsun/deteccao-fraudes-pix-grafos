---
name: documentar
description: Documenta o trabalho feito neste repositório e deixa tudo em dia antes do commit - resultados, próximos passos, glossário, diário do dia, histórico de mudanças, docs/codigo, grafo de notas e grafo do Graphify. Use ao terminar uma mudança em código, experimento ou nota, ou quando o autor pedir para documentar, atualizar a documentação ou atualizar o Graphify.
---

# Documentar

Deixa a documentação contando o que mudou, por que mudou e o que se descobriu. As regras de
escrita, de LGPD e de git estão no `CLAUDE.md` e valem aqui; esta skill só dá a ordem do trabalho.

Os comandos rodam da raiz do repositório, com o Python do `.venv`.

## 1. Veja o que mudou

`git status -s`, `git diff` e `git diff --cached`. Se já houve commit da mudança sem
documentação, olhe também `git log` e `git show`. Arquivo modificado que não é desta tarefa
fica fora do commit; avise o autor.

## 2. Escreva só onde a mudança chega

| Mudou | Atualize |
|-------|----------|
| resultado em `reports/` | a seção em `docs/resultados.md`, e as conclusões se elas mudaram |
| pendência resolvida ou dúvida nova | `docs/proximos-passos.md` |
| função ou script | a docstring (é dela que sai `docs/codigo/`; não edite `docs/codigo/` à mão) |
| opção, etapa ou script novo | `scripts/mapa-dos-scripts.md` |
| parâmetro ou cenário | `configs/parametros-dos-experimentos.md` |
| modelo | `docs/modelos.md` e `src/pixfraud/models/mapa-dos-modelos.md` |
| termo técnico novo | uma nota em `docs/glossario/` e a linha em `glossario.md` |
| teste novo | `tests/mapa-dos-testes.md` |
| pasta nova | nota-mapa, `README.md`, `llms.txt` e `DIRECTORIES` em `documentar_codigo.py` |

**Diário:** em dia de trabalho com resultado ou decisão, escreva em `docs/diario/AAAA-MM-DD.md`
(modelo em `docs/modelos/diario.md`) e acrescente a linha em `diario-de-pesquisa.md`. Se a nota
do dia já existe, complete-a. Correção pequena não precisa de diário.

## 3. Confira cada número

Todo número escrito sai do CSV ou JSON de origem, lido agora, e nunca da memória. Isso inclui os
derivados ("mudou no máximo 0,02", "80 vezes o acaso"): calcule. Para comparar com a versão
anterior de um resultado, use `git show HEAD:caminho/do/arquivo.csv`.

Hipótese não testada é escrita como hipótese.

## 4. Regenere o que é gerado

Se mudou algum `.py`:

```powershell
.venv\Scripts\python scripts/reproduzir_tudo.py --etapas historico codigo notas graphify --extras --sem-abrir
```

Se mudaram só notas, deixe o Graphify de fora (o `graph.json` tem ~3 MB e cada versão pesa no
histórico do git): `--etapas historico codigo notas`.

A etapa `historico` refaz `docs/historico-de-mudancas.md` a partir dos commits. O commit que você está
preparando só aparece nele na próxima vez; é esperado, não faça um segundo commit só por isso.

- "Graphify não instalado: pulado" quer dizer que o grafo **não** foi atualizado:
  `.venv\Scripts\python -m pip install graphifyy` e rode de novo.
- Se o Graphify disser que nada mudou e o teste do passo 5 ainda acusar o grafo, o cache dele
  está à frente do `graph.json` (acontece depois de um `git restore`): rode
  `.venv\Scripts\graphify update . --force`.

## 5. Teste e só então faça o commit

1. `git add` dos arquivos desta tarefa, pelo nome. Faça isso **antes** dos testes: eles recusam
   link para nota que ainda não está no git.
2. `ruff check .`, `pytest tests/test_docs.py` e os testes do código que mudou. Leia o resultado
   inteiro: um `| tail` esconde o código de saída.
3. Se um teste falhar, corrija e repita. Não faça commit com teste falhando.
4. Um commit por assunto, seguindo a norma de commits do `CLAUDE.md`. Sem `git push`, a menos
   que o autor peça.

## 6. Conte o que fez

Em poucas linhas: o que foi documentado, o que se descobriu, o resultado dos testes e o que ficou
pendente.
