"""Testes do histórico de mudanças (scripts/ferramentas/gerar_historico.py), num repositório git pequeno."""

import importlib.util
import os
import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
SPEC = importlib.util.spec_from_file_location("historico", ROOT / "scripts" / "ferramentas" / "gerar_historico.py")
historico = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(historico)


def _commit(root: Path, day: str, title: str, files: dict[str, str]) -> None:
    for name, text in files.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, encoding="utf-8")
    env = {**os.environ, "GIT_AUTHOR_DATE": f"{day}T12:00:00", "GIT_COMMITTER_DATE": f"{day}T12:00:00"}
    subprocess.run(["git", "add", "-A"], cwd=root, check=True, capture_output=True)
    subprocess.run(["git", "-c", "user.name=teste", "-c", "user.email=teste@example.invalid",
                    "-c", "commit.gpgsign=false", "commit", "-q", "-m", title],
                   cwd=root, check=True, capture_output=True, env=env)


@pytest.fixture
def repo(tmp_path):
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True, capture_output=True)
    _commit(tmp_path, "2026-01-01", "Começa a análise", {"src/a.py": "x = 1\n", "docs/diario/2026-01-01.md": "oi\n"})
    _commit(tmp_path, "2026-01-02", "Muda *a* e grava resultados", {
        "src/a.py": "x = 2\n", "reports/fig.png": "f", "graphify-out/graph.json": "{}",
        **{f"reports/r{i}.csv": str(i) for i in range(4)}})
    return tmp_path


def test_history_lists_each_day_with_what_was_created_and_changed(repo):
    text = historico.build_history(repo)
    assert re.findall(r"^## (.+)$", text, re.MULTILINE) == ["02/01/2026", "01/01/2026"]  # o mais novo primeiro
    newest, oldest = text.split("## 01/01/2026")
    assert r"**Muda \*a\* e grava resultados**" in newest
    # até 3 arquivos: com o nome; mais que isso, só a contagem; o grafo regenerado não conta
    assert "  - Novos: 1 figura (`fig.png`), 4 arquivos de resultado\n  - Alterados: 1 arquivo de código\n" in newest
    assert "graph.json" not in text
    assert "diário do dia" not in newest and "[diário do dia](diario/2026-01-01.md)" in oldest


@pytest.mark.parametrize("path, kind", [
    ("src/pixfraud/flow.py", "codigo"), ("tests/test_flow.py", "teste"), ("notebooks/01.ipynb", "notebook"),
    ("reports/x/figures/a.png", "figura"), ("reports/x/results/a.csv", "resultado"),
    ("reports/mapa-dos-resultados.md", "nota"), ("configs/cenarios.yaml", "outro")])
def test_kind_of_file(path, kind):
    assert historico.kind_of(path) == kind


def test_saved_history_matches_the_commits():
    """A nota versionada lista todos os commits até o mais novo que ela conhece, e não está velha demais.

    Alguma folga é normal: um commit não lista a si mesmo, e nem toda correção pequena regenera a nota."""
    if not (ROOT / ".git").exists() or historico.is_shallow(ROOT):
        pytest.skip("sem o histórico completo do git (o CI baixa só o último commit)")
    listed = re.findall(r"/commit/([0-9a-f]{12})\)", historico.SAIDA.read_text(encoding="utf-8"))
    actual = [c["hash"][:12] for c in historico.read_commits(ROOT)]
    command = "rode python scripts/ferramentas/gerar_historico.py"
    assert not set(listed) - set(actual), f"o histórico cita commit que não existe mais: {command}"
    missing = [sha for sha in actual if sha not in set(listed)]
    assert len(missing) <= 10, f"faltam {len(missing)} commits no histórico: {command}"
