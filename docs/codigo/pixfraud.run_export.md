---
tags: [codigo]
---

# `pixfraud.run_export`

> Nota gerada por [`documentar_codigo.py`](../../scripts/ferramentas/documentar_codigo.py) a partir das docstrings. Não edite à mão: mude a docstring no código e rode o script de novo.

Arquivo: [`src/pixfraud/run_export.py`](../../src/pixfraud/run_export.py) · [mapa do código](mapa-do-codigo.md)

Exporta as execuções de um estudo para um arquivo, que depois é importado no MLflow.

Cada linha do arquivo (JSONL) é uma execução. Quem roda o estudo só escreve no arquivo, sem rede e sem precisar do
MLflow instalado: funciona igual no Windows, no Linux (WSL) e na nuvem. Se o estudo for retomado e gravar a mesma
execução de novo, o `id` se repete e quem importa a reconhece.

## Classes e funções

### `environment` (função)

```python
def environment() -> str
```

O nome do ambiente em que o código está rodando.

### `RunExport` (classe)

```python
class RunExport
```

O arquivo em que uma rodada grava as suas execuções.

- `def __init__(self, path: str | Path, study: str, version: str='', where: str | None=None)`: `study` é o nome da rodada; `version` muda quando o código ou a configuração mudam.
- `def add(self, experiment: str, name: str, params: dict, metrics: dict, tags: dict | None=None, ended: float | None=None) -> None`: Grava uma execução terminada; `metrics["tempo_s"]`, se houver, dá o horário de início.
- `def progress(self, stage: str, done: int, total: int) -> None`: Atualiza o andamento de uma etapa, no experimento `andamento`.

## Quem usa este módulo

- [`scripts/04_avaliacao/comparar_dataset_realista.py`](scripts.04_avaliacao.md)
