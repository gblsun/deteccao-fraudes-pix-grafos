"""Gera o histórico de mudanças: o que foi criado e alterado em cada dia, lido dos commits.

Grava docs/historico-de-mudancas.md, com uma seção por dia, do mais novo para o mais antigo. Cada
commit vira um item com o título, o link para o GitHub e a contagem de arquivos novos, alterados e
apagados por tipo (código, figura, resultado, nota...). Não usa LLM: só lê o git.

O histórico diz **o que** mudou; o **porquê** fica no diário (docs/diario/), para onde cada dia
aponta quando há nota. Ficam de fora os commits de merge, que só repetem o conteúdo de outros, e os
arquivos que os próprios scripts regeneram (``GENERATED``).

Um commit não consegue listar a si mesmo, então o mais recente entra na próxima atualização.

Exemplos:
    python scripts/ferramentas/gerar_historico.py                    # grava docs/historico-de-mudancas.md
    python scripts/ferramentas/gerar_historico.py --dia 2026-12-13   # só mostra um dia, sem gravar
"""

import argparse
import re
import subprocess
import sys
from itertools import groupby
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).parents[2]
SAIDA = ROOT / "docs" / "historico-de-mudancas.md"
COMMIT_URL = "https://github.com/gblsun/deteccao-fraudes-pix-grafos/commit/"
GENERATED = ("docs/codigo/", "graphify-out/", "docs/grafo-de-notas.json", "docs/historico-de-mudancas.md")
MAX_NAMES = 3  # com mais arquivos novos de um tipo que isso, só a contagem
KINDS = {  # tipo -> (singular, plural), na ordem em que aparecem
    "codigo": ("arquivo de código", "arquivos de código"),
    "teste": ("arquivo de teste", "arquivos de teste"),
    "notebook": ("notebook", "notebooks"),
    "figura": ("figura", "figuras"),
    "resultado": ("arquivo de resultado", "arquivos de resultado"),
    "nota": ("documento", "documentos"),
    "outro": ("outro arquivo", "outros arquivos"),
}
ACTIONS = {"A": "Novos", "M": "Alterados", "R": "Renomeados", "D": "Apagados"}
HEADER = """---
tags: [diario]
---

# Histórico de mudanças

O que foi criado e alterado em cada dia, do mais novo para o mais antigo. O porquê de cada mudança
está no [diário de pesquisa](diario/diario-de-pesquisa.md).

> Nota gerada por [`gerar_historico.py`](../scripts/ferramentas/gerar_historico.py) a partir dos
> commits; não edite à mão. O commit mais recente só entra na atualização seguinte. Merges e arquivos
> regenerados por script ficam de fora.

Volta para o [índice da documentação](mapa-da-pesquisa.md).
"""


def kind_of(path: str) -> str:
    """Tipo do arquivo (chave de ``KINDS``), pela pasta e pela extensão."""
    suffix = PurePosixPath(path).suffix.lower()
    if path.startswith("tests/") and suffix == ".py":
        return "teste"
    if suffix in {".py", ".ps1"}:
        return "codigo"
    if suffix == ".ipynb":
        return "notebook"
    if suffix in {".png", ".gif", ".svg"}:
        return "figura"
    if suffix in {".md", ".pdf", ".bib", ".txt"}:
        return "nota"
    return "resultado" if path.startswith("reports/") else "outro"


def read_commits(root: Path = ROOT, tip: str = "HEAD") -> list[dict]:
    """Commits sem os merges, do mais novo para o mais antigo: hash, dia, título e (ação, caminho) dos arquivos."""
    log = subprocess.run(
        ["git", "-c", "core.quotepath=off", "log", "--no-merges", "--name-status", "-M", "--date=short",
         "--format=%x1e%H%x1f%ad%x1f%s", tip],
        cwd=root, check=True, capture_output=True).stdout.decode("utf-8")
    commits = []
    for block in log.split("\x1e")[1:]:
        head, *lines = block.strip().splitlines()
        sha, day, title = head.split("\x1f")
        files = []
        for line in filter(None, lines):
            status, *paths = line.split("\t")
            action = status[0] if status[0] in ACTIONS else "M"
            if not paths[-1].startswith(GENERATED) and not paths[-1].endswith(".gitkeep"):
                files.append((action, paths[-1]))
        commits.append({"hash": sha, "dia": day, "titulo": title, "arquivos": files})
    return commits


def _short_name(path: str) -> str:
    """Nome do arquivo; com a pasta junto quando o nome sozinho não diz nada."""
    p = PurePosixPath(path)
    return f"{p.parent.name}/{p.name}" if p.name in {"README.md", "__init__.py"} and p.parent.name else p.name


def describe_files(files: list[tuple[str, str]]) -> list[str]:
    """Uma linha por ação: "Novos: 1 arquivo de código (`x.py`), 6 arquivos de resultado"."""
    lines = []
    for action, label in ACTIONS.items():
        parts = []
        for kind, (singular, plural) in KINDS.items():
            paths = sorted(p for a, p in files if a == action and kind_of(p) == kind)
            if paths:
                text = f"{len(paths)} {singular if len(paths) == 1 else plural}"
                if action == "A" and len(paths) <= MAX_NAMES:
                    text += " (" + ", ".join(f"`{_short_name(p)}`" for p in paths) + ")"
                parts.append(text)
        if parts:
            lines.append(f"{label}: " + ", ".join(parts))
    return lines


def render_day(day: str, commits: list[dict], root: Path = ROOT) -> str:
    """Seção de um dia, com o link para o diário se a nota daquele dia existir."""
    year, month, number = day.split("-")
    text = f"## {number}/{month}/{year}\n\n"
    if (root / "docs" / "diario" / f"{day}.md").exists():
        text += f"Por quê: [diário do dia](diario/{day}.md).\n\n"
    for commit in commits:
        title = re.sub(r"([\\`*\[\]<>])", r"\\\1", commit["titulo"])
        sha = commit["hash"]
        text += f"- **{title}** ([{sha[:7]}]({COMMIT_URL}{sha[:12]}))\n"
        text += "".join(f"  - {line}\n" for line in describe_files(commit["arquivos"]))
    return text


def days_of(commits: list[dict]) -> list[tuple[str, list[dict]]]:
    """Commits agrupados por dia, do mais novo para o mais antigo (a ordem dentro do dia é a do git)."""
    ordered = sorted(commits, key=lambda c: c["dia"], reverse=True)
    return [(day, list(group)) for day, group in groupby(ordered, key=lambda c: c["dia"])]


def build_history(root: Path = ROOT) -> str:
    """O texto inteiro da nota."""
    return HEADER + "".join("\n" + render_day(day, commits, root) for day, commits in days_of(read_commits(root)))


def is_shallow(root: Path = ROOT) -> bool:
    """O clone só tem parte dos commits (``git clone --depth``)?"""
    done = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=root, capture_output=True, text=True)
    return done.stdout.strip() == "true"


def main() -> None:
    """Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo)."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--saida", type=Path, default=SAIDA, help="nota de saída")
    parser.add_argument("--dia", default=None, help="mostra só este dia (AAAA-MM-DD), sem gravar")
    args = parser.parse_args()

    if is_shallow():
        sys.exit("clone parcial: o histórico sairia cortado (rode git fetch --unshallow)")
    days = days_of(read_commits())
    if args.dia:
        commits = dict(days).get(args.dia)
        print(render_day(args.dia, commits) if commits else f"nenhum commit em {args.dia}")
        return
    args.saida.write_text(build_history(), encoding="utf-8", newline="\n")
    print(f"{sum(len(c) for _, c in days)} commits em {len(days)} dias -> {args.saida}")


if __name__ == "__main__":
    main()
