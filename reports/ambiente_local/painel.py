"""Painel das rodadas: ambiente, andamento e resultados do Windows, do Linux (WSL) e da nuvem. Só lê.

De onde vêm os dados:

* ambiente.csv (gerado por gerar_ambiente.py) e os rodada.log desta pasta: as rodadas do Windows;
* ambiente.csv e os rodada.log de reports/ambiente_linux: as rodadas do Ubuntu (WSL);
* o banco do MLflow (mlflow/mlflow.db), aberto só para leitura: as execuções dos três ambientes, que
  sincronizar_mlflow.py junta lá;
* a cópia local da branch resultados-nuvem (refs/remotes/origin/resultados-nuvem), que o sincronizador já baixa:
  o ambiente.csv da nuvem, lido com ``git show``, sem baixar nada nem mexer na árvore de trabalho;
* calibrado_30_sementes/results/calibrado_execucoes.csv de cada pasta, que não passa pelo MLflow.

A aba Comparação está em comparacao.py e lê as tabelas finais de cada rodada.

A nuvem publica uma linha de ambiente por combinação (cenário × modelo × atributos × variante); o painel as junta numa
rodada ``grade`` e usa o grade_por_semente.csv dela para os resultados. A variante ``percentil`` da grade local é o
percentil dentro do tipo de conta, por isso aparece como ``percentil_por_tipo``, o nome que a nuvem usa.

Os dados são lidos ao abrir a página e só mudam quando ela é recarregada (F5).

Uso, da raiz do repositório (o painel aceita a rede de casa; para só este PC, troque 0.0.0.0 por 127.0.0.1):
    python -m streamlit run reports/ambiente_local/painel.py --server.address 0.0.0.0 --server.port 8502
"""

import html
import io
import json
import re
import sqlite3
import subprocess
from datetime import datetime
from pathlib import Path

import altair as alt
import comparacao
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
LOCAL = ROOT / "reports" / "ambiente_local"
FOLDERS = {"Windows local": LOCAL, "Linux (WSL) local": ROOT / "reports" / "ambiente_linux"}
DB = LOCAL / "mlflow" / "mlflow.db"
CLOUD_REF = "refs/remotes/origin/resultados-nuvem"
ENVIRONMENTS = {"local": "Windows local"}  # a grade em andamento grava "local"; é o Windows
DIVISIONS = {"sem rótulos": "sem_rotulos", "redes separadas": "redes_separadas",
             "mesma rede (5 dobras)": "mesma_rede_5_dobras"}  # nomes da nuvem -> nomes da grade local
MAIN = ["sem_rotulos", "redes_separadas"]  # o resultado principal de cada modelo (os outros são controles)
# Cor de cada status, nos dois temas (contraste >= 4,5:1 com o fundo de cada um)
STATUS_COLORS = {
    "light": {"concluída": "#1e6b3f", "em andamento": "#0d5f66", "na fila": "#545d6b", "interrompida": "#8a4b00",
              "falhou": "#b3261e"},
    "dark": {"concluída": "#6fcf97", "em andamento": "#5cc8d0", "na fila": "#a3acb9", "interrompida": "#f0a850",
             "falhou": "#ff8a80"},
}
# Um acento (petróleo) para andamento e estado; o texto e o fundo seguem o tema claro ou escuro do Streamlit
STYLE = """<style>
/* Hallmark · checked: 2026-12-15 · genre: modern-minimal (inferred) · shape: app screen
 * floor: 0 FAIL · built: the project · redesign: polish · v2.0.0 */
:root {
  --color-muted: color-mix(in srgb, currentColor 68%, transparent);
  --color-rule: color-mix(in srgb, currentColor 16%, transparent);
  --color-panel: color-mix(in srgb, currentColor 4%, transparent);
  --font-ui: "Segoe UI Variable Text", "Segoe UI", system-ui, -apple-system, sans-serif;
}
html, body { overflow-x: clip; }
.stApp, .stApp p, .stApp label, .stApp li { font-family: var(--font-ui); }
.stApp h1, .stApp h2, .stApp h3 { text-wrap: balance; }
.stApp h1 { font-size: 1.6rem; font-weight: 600; letter-spacing: -0.01em; margin-bottom: 0.1rem; }
.stApp h2, .stApp h3 { font-size: 1.15rem; font-weight: 600; margin-top: 1.4rem; }
[data-testid="stMetric"] {
  background: var(--color-panel); border: 1px solid var(--color-rule); border-radius: 8px; padding: 0.55rem 0.9rem;
}
[data-testid="stMetricLabel"] p { font-size: 0.85rem; color: var(--color-muted); }
[data-testid="stMetricValue"] { font-size: 1.6rem; font-variant-numeric: tabular-nums; }
[data-testid="stProgress"] p { font-variant-numeric: tabular-nums; color: var(--color-muted); }
.rodada { display: flex; flex-wrap: wrap; gap: 0.25rem 0.75rem; align-items: baseline; margin: 0.9rem 0 0.15rem; }
.rodada b { font-size: 1rem; }
.rodada span { color: var(--color-muted); font-size: 0.9rem; }
.rodada span.status { font-weight: 600; }
.kpis { display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); border: 1px solid var(--color-rule);
  border-radius: 6px; margin: 0.4rem 0 1.4rem; }
.kpis.comparacao { grid-template-columns: repeat(auto-fit, minmax(13rem, 1fr)); }
.kpis.comparacao .v { font-size: 1.55rem; }
.legenda { display: flex; flex-wrap: wrap; gap: 0.3rem 1.2rem; font-size: 0.9rem; }
.legenda span { display: inline-flex; align-items: center; gap: 0.4rem; }
.legenda i { width: 11px; height: 11px; }
.kpi { padding: 0.75rem 1rem 0.8rem; border-left: 1px solid var(--color-rule); min-width: 0; }
.kpi:first-child { border-left: 0; }
.kpi .v { font-size: 1.9rem; font-weight: 600; line-height: 1.15; font-variant-numeric: tabular-nums; }
.kpi .l { font-size: 0.9rem; font-weight: 600; margin-top: 0.15rem; }
.kpi .s { font-size: 0.78rem; color: var(--color-muted); overflow-wrap: break-word; }
.kpi .bar { height: 4px; border-radius: 2px; background: var(--color-rule); margin-top: 0.45rem; overflow: hidden; }
.kpi .bar span { display: block; height: 100%; }
[data-baseweb="tag"] { background-color: color-mix(in srgb, currentColor 14%, transparent) !important; }
.stApp h5 { font-size: 1rem; font-weight: 600; margin: 0.6rem 0 0.2rem; }
@media (max-width: 60rem) { .kpis { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .kpi:nth-child(odd) { border-left: 0; } .kpi { border-top: 1px solid var(--color-rule); } }
@media (prefers-reduced-motion: reduce) { .stApp * { transition: none !important; animation: none !important; } }
</style>"""


@st.cache_data(show_spinner=False)
def environment_table() -> pd.DataFrame:
    """As rodadas do Windows, do Ubuntu e, se a nuvem já publicou, as dela."""
    tables = [pd.read_csv(folder / "ambiente.csv", dtype=str) for folder in FOLDERS.values()
              if (folder / "ambiente.csv").exists()]
    cloud = cloud_cells()
    if len(cloud):
        done = int((cloud["status"] == "concluída").sum())
        ended = pd.to_datetime(cloud["fim"], errors="coerce", utc=True)
        began = pd.to_datetime(cloud["inicio"], errors="coerce", utc=True)
        local = lambda t: t.tz_convert(None) + (datetime.now() - datetime.utcnow()) if pd.notna(t) else ""  # noqa: E731
        tables.append(pd.DataFrame([{
            "ambiente": "nuvem", "rodada": "grade", "tentativa": cloud["tentativa"].max(),
            "inicio": str(local(began.min()))[:19].replace(" ", "T"),
            "fim": str(local(ended.max()))[:19].replace(" ", "T") if done == len(cloud) else "",
            "status": "concluída" if done == len(cloud) else "em andamento", "commit": cloud["commit"].iloc[0],
            "mudancas_nao_commitadas": cloud["mudancas_nao_commitadas"].iloc[0],
            "sementes": json.dumps({"descricao": cloud["sementes"].iloc[0]}, ensure_ascii=False),
            "config": json.dumps({"combinacoes": len(cloud), "prontas": done,
                                  "cenarios": sorted(cloud["rodada"].str.split("__").str[0].unique())},
                                 ensure_ascii=False),
            **{k: cloud[k].iloc[0] for k in ("sistema", "cpu", "memoria_gb", "gpu", "python", "numpy", "pandas",
                                             "torch") if k in cloud},
            "nucleos_logicos": cloud["nucleos"].iloc[0] if "nucleos" in cloud else None,
            "gpu_usada": "não"}]))
    return pd.concat(tables, ignore_index=True) if tables else pd.DataFrame()


@st.cache_data(show_spinner=False)
def cloud_cells() -> pd.DataFrame:
    """O ambiente.csv da nuvem: uma linha por combinação, com a config completa de cada uma."""
    text = _git("show", f"{CLOUD_REF}:reports/nuvem/ambiente.csv")
    return pd.read_csv(io.StringIO(text), dtype=str) if text else pd.DataFrame()


@st.cache_data(show_spinner=False)
def cloud_results() -> pd.DataFrame:
    """AP de cada rede de teste da grade da nuvem."""
    text = _git("show", f"{CLOUD_REF}:reports/nuvem/grade_por_semente.csv")
    if not text:
        return pd.DataFrame()
    csv = pd.read_csv(io.StringIO(text))
    return pd.DataFrame({
        "ambiente": "nuvem", "rodada": "grade", "etapa": "teste", "cenario": csv["cenario"], "modelo": csv["modelo"],
        "atributos": csv["atributos"], "variante": csv["variante"], "protocolo": csv["divisao"].replace(DIVISIONS),
        "semente": csv["semente"].astype(str), "hiperparametros": "", "AP": csv["ap"], "P_at_k": csv["p_at_k"],
        "ROC_AUC": csv["roc_auc"]})


@st.cache_data(show_spinner=False)
def mlflow_runs() -> pd.DataFrame:
    """Todas as execuções ativas do MLflow local, uma linha cada, com parâmetros, métricas e etiquetas."""
    if not DB.exists():
        return pd.DataFrame()
    con = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True, timeout=10)
    try:
        runs = pd.read_sql("select r.run_uuid as id, r.name as nome, r.status, r.start_time, r.end_time, "
                           "e.name as experimento from runs r join experiments e using (experiment_id) "
                           "where r.lifecycle_stage = 'active' and e.lifecycle_stage = 'active'", con)
        parts = {prefix: pd.read_sql(f"select run_uuid as id, key, value from {table}", con)
                 for prefix, table in (("t_", "tags"), ("p_", "params"), ("m_", "latest_metrics"))}
    finally:
        con.close()
    for prefix, part in parts.items():
        if len(part):
            wide = part.pivot_table(index="id", columns="key", values="value", aggfunc="last")
            runs = runs.join(wide.add_prefix(prefix), on="id")
    return runs


def results(runs: pd.DataFrame) -> pd.DataFrame:
    """Uma linha por execução com AP, dos três ambientes, mais o CSV das 30 sementes quando ele existir."""
    rows = []
    if len(runs) and "m_AP" in runs:
        part = runs[runs["experimento"].ne("andamento") & runs["m_AP"].notna()].copy()
        get = lambda column: part.get(column, pd.Series(index=part.index, dtype=object))  # noqa: E731
        rodada = get("t_rodada").fillna(get("t_chave").notna().map({True: "grade", False: ""}))
        rows.append(pd.DataFrame({
            "ambiente": get("t_ambiente").replace(ENVIRONMENTS), "rodada": rodada, "etapa": get("t_etapa"),
            "cenario": get("p_cenario").fillna(part["experimento"]), "modelo": get("p_modelo"),
            "atributos": get("p_atributos"), "variante": get("p_variante").fillna("original"),
            "protocolo": get("p_protocolo").fillna("sem_rotulos"), "semente": get("p_semente"),
            "hiperparametros": get("t_hiperparametros").fillna(""),
            **{m: pd.to_numeric(get(f"m_{m}"), errors="coerce") for m in ("AP", "P_at_k", "ROC_AUC", "tempo_s")},
        }))
        grid = (rows[-1]["rodada"] == "grade") & (rows[-1]["ambiente"] != "nuvem")
        rows[-1].loc[grid, "variante"] = rows[-1].loc[grid, "variante"].replace({"percentil": "percentil_por_tipo"})
        rows[-1] = rows[-1][rows[-1]["ambiente"] != "nuvem"]  # a nuvem vem por semente, de cloud_results
    for place, folder in FOLDERS.items():
        path = folder / "calibrado_30_sementes" / "results" / "calibrado_execucoes.csv"
        if path.exists():
            csv = pd.read_csv(path)
            rows.append(pd.DataFrame({
                "ambiente": place, "rodada": "calibrado_30_sementes", "etapa": "teste",
                "cenario": csv["cenario"], "modelo": csv["modelo"], "atributos": csv["atributos"],
                "variante": csv["variante"], "protocolo": "sem_rotulos", "semente": csv["semente"].astype(str),
                "hiperparametros": "", "AP": csv["average_precision"]}))
    rows.append(cloud_results())
    rows = [r for r in rows if len(r)]
    return pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()


def progress(row: pd.Series) -> tuple[float, str]:
    """Fração pronta e uma frase, lidas do log da rodada."""
    if row["status"] == "concluída":
        return 1.0, "concluída"
    if row.get("ambiente") == "nuvem":
        config = _json(row.get("config"))
        done, total = config.get("prontas", 0), config.get("combinacoes", 0)
        return (done / total if total else 0.0), f"{done} de {total} combinações (atualiza a cada ~5 min)"
    if row["status"] in ("na fila", "interrompida", "falhou") or row.get("ambiente") not in FOLDERS:
        return 0.0, row["status"]
    log = FOLDERS[row["ambiente"]] / row["rodada"] / "rodada.log"
    text = log.read_text(encoding="utf-8", errors="replace") if log.exists() else ""
    seeds, config = _json(row.get("sementes")), _json(row.get("config"))
    if row["rodada"] == "grade":
        found = re.findall(r"^(busca|teste) (\d+)/(\d+)", text, re.M)
        if not found:
            return 0.0, "gerando as redes" if "redes prontas" not in text else "redes prontas"
        stage, done, total = found[-1][0], int(found[-1][1]), int(found[-1][2])
        share = done / total * (0.5 if stage == "busca" else 1) + (0.5 if stage == "teste" else 0)
        return share, f"etapa de {stage}: {done} de {total} jobs (a etapa de teste vem depois da busca)"
    if row["rodada"] == "calibrado_30_sementes":
        done, total = text.count("concluída"), len(config.get("cenarios", {})) * len(seeds.get("teste", []))
    else:
        big = set(config.get("redes_grandes", []))
        done = len(re.findall(r"^\w+: semente \d+", text, re.M))
        total = sum(len(seeds.get("teste_redes_grandes" if c in big else "teste", []))
                    for c in config.get("cenarios", {}))
    share = done / total if total else 0.0
    text = f"{done} de {total} redes"
    began = pd.to_datetime(row.get("inicio"), errors="coerce")
    if 0 < share < 1 and pd.notna(began):
        left = (datetime.now() - began) * (1 - share) / share
        text += f"; termina por volta de {(datetime.now() + left):%H:%M} (estimativa linear)"
    return share, text


def show_progress(table: pd.DataFrame, runs: pd.DataFrame) -> None:
    """Uma barra por rodada em andamento ou na fila, e o andamento que WSL e nuvem mandam pelo MLflow."""
    current = table[table["status"].isin(["em andamento", "na fila"])] if len(table) else table
    if not len(current):
        st.info("Nenhuma rodada em andamento ou na fila. Uma rodada aparece aqui assim que o ambiente.csv a "
                "registra; as que já terminaram estão na aba Ambiente e configuração.")
    for _, row in current.iterrows():
        share, text = progress(row)
        color = _status_colors().get(row["status"], "inherit")
        st.html(f'<div class="rodada"><b>{_esc(row["rodada"])}</b>'
                f'<span class="status" style="color:{color}">{_esc(row["status"])}</span>'
                f'<span>{_esc(row["ambiente"])}, tentativa {_esc(row["tentativa"])}</span></div>')
        st.progress(min(share, 1.0), text=f"{share:.0%}: {text}")
    if len(runs) and "m_porcento" in runs:
        # sem etiqueta de ambiente são da grade do Windows, que já aparece pela tabela de ambiente
        others = runs[(runs["experimento"] == "andamento") & runs["t_ambiente"].notna()
                      & runs["t_ambiente"].ne("local")]
        others = others[others["t_ambiente"].ne("Windows local") | others["nome"].str.startswith("pix_real")]
        if len(others):
            st.caption("Andamento registrado no MLflow (Windows, Ubuntu e nuvem)")
            st.dataframe(pd.DataFrame({
                "ambiente": others["t_ambiente"], "etapa": others["nome"].map(comparacao.scenario_name),
                "pronto": pd.to_numeric(others["m_porcento"]) / 100,
                "prontos": pd.to_numeric(others.get("m_prontos")), "total": pd.to_numeric(others.get("m_total")),
            }), hide_index=True, width="stretch",
                column_config={"pronto": st.column_config.ProgressColumn("pronto", format="percent")})


RUN_NAMES = {"grade": "Grade (8 modelos)", "calibrado_30_sementes": "30 sementes", "pix_real": "pix_real"}


def show_specs(table: pd.DataFrame) -> None:
    """Onde cada ambiente rodou (máquina e versões) e quanto cada rodada levou, do início ao fim registrados."""
    if not len(table):
        return
    st.markdown("##### Onde rodou")
    machine = table.drop_duplicates("ambiente", keep="last").set_index("ambiente")
    rows = []
    for place in ("Windows local", "Linux (WSL) local", "nuvem"):
        if place not in machine.index:
            continue
        m = machine.loc[place]
        get = lambda k: m.get(k) if pd.notna(m.get(k)) and str(m.get(k)).strip() else "sem registro"  # noqa: E731
        cores = f"{get('nucleos_logicos')} lógicos"
        cores = f"{get('nucleos_fisicos')} físicos, {cores}" if pd.notna(m.get("nucleos_fisicos")) else cores
        gpu = get("gpu")
        rows.append({"ambiente": comparacao.PLACE_NAMES.get(place, place),
                     "onde": "nuvem da Anthropic" if place == "nuvem" else "este PC",
                     "sistema": re.sub(r" \(.*\)$", "", str(get("sistema"))),
                     "CPU": re.sub(r"\(R\)| \d+-Core Processor| Processor", "", str(get("cpu"))), "núcleos": cores,
                     "memória": f"{float(m['memoria_gb']):.0f} GB" if pd.notna(m.get("memoria_gb")) else "sem registro",
                     "GPU": "sem GPU" if str(gpu).lower() in ("nenhuma", "") else gpu,
                     "Python": get("python"), "PyTorch": get("torch")})
    st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
    st.caption("No Windows, a GraphSAGE e o DOMINANT da grade rodaram num segundo ambiente Python, com o PyTorch "
               "para placa de vídeo (2.15.0+cu132); a tabela mostra o ambiente principal.")
    st.markdown("##### Quanto levou cada rodada")
    lines = []
    for run, label in RUN_NAMES.items():
        for place in ("Windows local", "Linux (WSL) local", "nuvem"):
            part = table[(table["ambiente"] == place) & (table["rodada"] == run)]
            if not len(part):
                lines.append({"rodada": label, "ambiente": comparacao.PLACE_NAMES.get(place, place),
                              "início": "não rodou", "fim": "", "duração": "", "GPU usada": "", "tentativas": ""})
                continue
            done = part[part["status"] == "concluída"]
            row = (done if len(done) else part).iloc[-1]
            began, ended = pd.to_datetime(row["inicio"], errors="coerce"), pd.to_datetime(row["fim"], errors="coerce")
            stamp = lambda t: f"{t:%d/%m %H:%M}" if pd.notna(t) else "sem registro"  # noqa: E731
            stopped = int((part["status"] == "interrompida").sum())
            lines.append({"rodada": label, "ambiente": comparacao.PLACE_NAMES.get(place, place),
                          "início": stamp(began),
                          "fim": stamp(ended) if row["status"] == "concluída" else row["status"],
                          "duração": _duration(ended - began) if pd.notna(began) and pd.notna(ended)
                          else "sem registro",
                          "GPU usada": row.get("gpu_usada") if pd.notna(row.get("gpu_usada")) else "sem registro",
                          "tentativas": f"{len(part)}" + (f" ({stopped} interrompida{'s' * (stopped > 1)})"
                                                         if stopped else "")})
    st.dataframe(pd.DataFrame(lines), hide_index=True, width="stretch")
    st.caption("Horário de Brasília. A duração vai do início ao fim da tentativa que terminou. Na nuvem, a grade são "
               "192 combinações rodadas em paralelo, do primeiro início ao último fim; o tempo de cada uma está na "
               "tabela de indicadores abaixo. \"Em parte\" na GPU quer dizer que só parte das redes "
               "neurais (GraphSAGE e DOMINANT) a usou.")


def show_environment(table: pd.DataFrame) -> None:
    """A tabela de ambiente, com o JSON completo da configuração escolhida."""
    if not len(table):
        st.info("Ainda não há ambiente.csv.")
        return
    view = table.copy()
    now = datetime.now()
    began, ended = pd.to_datetime(view["inicio"], errors="coerce"), pd.to_datetime(view["fim"], errors="coerce")
    view["duracao"] = [_duration((e if pd.notna(e) else now) - b) if pd.notna(b) else "" for b, e in zip(began, ended)]
    view["commit"] = view["commit"].fillna("").str[:7] + view["mudancas_nao_commitadas"].map(
        {"sim": " (+ mudanças)", "não": ""}).fillna("")
    view["sementes"] = view["sementes"].map(lambda s: _seeds(_json(s)))
    view["config"] = view["config"].map(lambda c: _config_summary(_json(c)))
    columns = ["ambiente", "rodada", "tentativa", "inicio", "fim", "duracao", "status", "commit", "sementes", "config"]
    st.dataframe(view[columns].style.map(lambda s: f"color: {_status_colors().get(s, 'inherit')}; font-weight: 600",
                                         subset=["status"]), hide_index=True, width="stretch")
    machine = [c for c in ("sistema", "cpu", "nucleos_fisicos", "nucleos_logicos", "memoria_gb", "gpu", "gpu_usada",
                           "python", "numpy", "pandas", "scikit-learn", "torch") if c in table]
    with st.expander("Máquina de cada ambiente"):
        st.dataframe(table.drop_duplicates("ambiente")[["ambiente", *machine]], hide_index=True, width="stretch")
    labels = [f"{r.ambiente}, {r.rodada}, tentativa {r.tentativa}" for r in table.itertuples()]
    chosen = st.selectbox("Configuração completa de", range(len(labels)), format_func=labels.__getitem__)
    with st.expander("config e sementes (JSON)"):
        if table.iloc[chosen]["ambiente"] == "nuvem":
            cells = cloud_cells()
            cell = st.selectbox("Combinação da nuvem", cells["rodada"])
            row = cells[cells["rodada"] == cell].iloc[0]
            st.json({"status": row["status"], "commit": row["commit"], "sementes": row["sementes"],
                     "config": _json(row["config"])}, expanded=1)
            return
        st.json({"commit": table.iloc[chosen]["commit"], "sementes": _json(table.iloc[chosen]["sementes"]),
                 "config": _json(table.iloc[chosen]["config"])}, expanded=1)


def show_results(data: pd.DataFrame) -> None:
    """AP média e desvio por ambiente × cenário × modelo × conjunto × variante, e a melhor forma de cada cenário."""
    if not len(data):
        st.info("Ainda não há execuções com AP. Os resultados aparecem aqui quando uma rodada grava no MLflow, quando "
                "a nuvem publica a branch resultados-nuvem ou quando as 30 sementes terminam.")
        return
    left, middle, right = st.columns(3)
    stages = sorted(data["etapa"].dropna().unique(), key=lambda s: s != "teste")
    stage = left.radio("Etapa", stages, horizontal=True,
                       help="busca: redes de validação, uma linha por configuração testada; teste: o resultado")
    protocols = sorted(data["protocolo"].dropna().unique())
    chosen = middle.multiselect("Protocolo", protocols, [p for p in MAIN if p in protocols],
                                help="sem_rotulos e redes_separadas são os principais; os outros são controles")
    places = sorted(data["ambiente"].dropna().unique())
    where = right.multiselect("Ambiente", places, places)
    part = data[(data["etapa"] == stage) & data["protocolo"].isin(chosen) & data["ambiente"].isin(where)]
    part = part.assign(cenario=part["cenario"].map(comparacao.scenario_name, na_action="ignore"))
    scenarios = sorted(part["cenario"].dropna().unique())
    picked = st.multiselect("Cenário", scenarios, scenarios[:6] if len(scenarios) > 6 else scenarios)
    part = part[part["cenario"].isin(picked)]
    if not len(part):
        st.warning("Nenhuma execução com esses filtros. Marque outro protocolo, ambiente ou cenário acima.")
        return
    keys = ["ambiente", "rodada", "cenario", "modelo", "atributos", "variante", "protocolo"]
    keys += ["hiperparametros"] if stage == "busca" else []
    table = part.groupby(keys, dropna=False).agg(
        AP_media=("AP", "mean"), AP_desvio=("AP", "std"), sementes=("semente", "nunique"),
        P_at_k=("P_at_k", "mean"), ROC_AUC=("ROC_AUC", "mean"), tempo_s=("tempo_s", "mean")).reset_index()
    best = table.loc[table.groupby(["ambiente", "cenario"])["AP_media"].idxmax()]
    st.subheader("Melhor forma em cada cenário")
    st.dataframe(_styled(best[["ambiente", "cenario", "modelo", "atributos", "variante", "protocolo", "AP_media",
                               "AP_desvio", "sementes"]]), hide_index=True, width="stretch")
    st.subheader("Todas as combinações")
    st.caption("Média e desvio entre sementes. Na etapa de busca, cada configuração testada tem a sua linha.")
    st.dataframe(_styled(table.sort_values("AP_media", ascending=False)), hide_index=True, width="stretch",
                 height=520)
    if stage == "teste" and part["variante"].nunique() > 1:
        st.subheader("AP média: modelo × conjunto (colunas: variante)")
        wide = part.pivot_table(index=["ambiente", "cenario", "modelo", "atributos"], columns="variante", values="AP",
                                aggfunc="mean")
        st.dataframe(wide.style.format("{:.3f}").background_gradient(cmap="Greens", vmin=0, vmax=1),
                     width="stretch")


@st.cache_data(show_spinner=False)
def cloud_file(path: str) -> str:
    """Um arquivo da branch da nuvem, ou vazio."""
    return _git("show", f"{CLOUD_REF}:{path}")


def _styled(table: pd.DataFrame):
    """Números com 3 casas e a AP média em tons de verde (0 a 1)."""
    numbers = {c: "{:.3f}" for c in ("AP_media", "AP_desvio", "P_at_k", "ROC_AUC") if c in table}
    return (table.style.format(numbers | {"tempo_s": "{:.1f}"} if "tempo_s" in table else numbers, na_rep="–")
            .background_gradient(subset=["AP_media"], cmap="Greens", vmin=0, vmax=1))


def _git(*args: str) -> str:
    """Saída de um comando do git que só lê, ou vazio se não houver (branch ainda inexistente)."""
    done = subprocess.run(["git", "--no-optional-locks", "-C", str(ROOT), *args], capture_output=True,
                          encoding="utf-8", stdin=subprocess.DEVNULL, timeout=30)
    return done.stdout if done.returncode == 0 else ""


def _json(text) -> dict:
    """Um texto JSON como dicionário (vazio se faltar)."""
    try:
        return json.loads(text) if isinstance(text, str) and text else {}
    except ValueError:
        return {}


def _seeds(seeds: dict) -> str:
    """As listas de sementes em faixas: ``teste 1–30``."""
    parts = []
    for name, values in seeds.items():
        if isinstance(values, list) and values:
            contiguous = values == list(range(values[0], values[0] + len(values)))
            parts.append(f"{name} {values[0]}–{values[-1]}" if contiguous and len(values) > 1 else
                         f"{name} {', '.join(map(str, values))}")
        else:
            parts.append(f"{name} {values}")
    return "; ".join(parts)


def _config_summary(config: dict) -> str:
    """Uma linha: cenários, modelos e se houve busca de hiperparâmetros."""
    if not config:
        return ""
    models = list((config.get("hiperparametros") or {}).get("testados") or {})
    search = "com busca" if (config.get("hiperparametros") or {}).get("busca") else "sem busca"
    return f"{len(config.get('cenarios', {}))} cenários, {len(models)} modelos ({search})"


def _status_colors() -> dict:
    """As cores de status do tema em uso (claro, se o navegador não disser)."""
    return STATUS_COLORS["dark" if getattr(st.context.theme, "type", None) == "dark" else "light"]


def _esc(value) -> str:
    """Texto seguro dentro do HTML do painel (os dados vêm de arquivos, inclusive da nuvem)."""
    return html.escape(str(value))


def _duration(delta) -> str:
    """Duração em horas e minutos."""
    minutes = int(delta.total_seconds() // 60)
    return f"{minutes // 60} h {minutes % 60:02d} min" if minutes >= 60 else f"{minutes} min"


def show_executive(table: pd.DataFrame, runs: pd.DataFrame) -> None:
    """Como foram as rodadas: faixa de KPIs, conclusões por hora, progresso, linha do tempo e totais."""
    if not len(table):
        st.info("Ainda não há ambiente.csv: as rodadas aparecem aqui assim que uma delas começa.")
        return
    colors = _status_colors()
    accent = colors["em andamento"]
    statuses = list(colors)
    status_scale = alt.Scale(domain=statuses, range=[colors[s] for s in statuses])
    now = datetime.now()
    cloud = cloud_cells()

    left, right = st.columns(2)
    places = sorted(table["ambiente"].dropna().unique())
    where = left.multiselect("Ambiente", places, places, key="rodadas_ambiente")
    names = sorted(table[table["ambiente"].isin(where)]["rodada"].dropna().unique())
    which = right.multiselect("Rodada", names, names, key="rodadas_rodada")
    view = table[table["ambiente"].isin(where) & table["rodada"].isin(which)]
    if not len(view):
        st.warning("Nenhuma rodada com esses filtros. Marque um ambiente e uma rodada acima.")
        return

    # A tentativa mais recente de cada rodada, com a fração pronta
    latest = view.assign(t=pd.to_numeric(view["tentativa"], errors="coerce")).sort_values("t")
    latest = latest.groupby(["ambiente", "rodada"], as_index=False).last()
    shares = [progress(row) for _, row in latest.iterrows()]
    latest["pronto"] = [share for share, _ in shares]
    latest["detalhe"] = [text for _, text in shares]
    latest["nome"] = latest["rodada"] + " (" + latest["ambiente"] + ")"
    overall = latest["pronto"].mean()
    counts = view["status"].value_counts()
    stopped = int(counts.get("interrompida", 0) + counts.get("falhou", 0))
    cloud_text = "sem dados"
    if len(cloud) and "nuvem" in where:
        done = int((cloud["status"] == "concluída").sum())
        cloud_text = f"{done}/{len(cloud)}"
    done_here = {p: latest[latest["ambiente"] == p]["status"].eq("concluída") for p in FOLDERS}
    here = {p: f"{int(s.sum())}/{len(s)}" if len(s) else "–" for p, s in done_here.items()}
    kpis = [
        (f"{overall:.0%}", "Andamento geral", "média das rodadas filtradas", overall),
        (str(int(counts.get("concluída", 0))), "Concluídas", "tentativas terminadas", None),
        (str(int(counts.get("em andamento", 0))), "Em andamento", f"{int(counts.get('na fila', 0))} na fila", None),
        (str(stopped), "Interrompidas", "pararam; podem ter sido refeitas", None),
        (here["Windows local"], "Windows local", "rodadas concluídas", None),
        (here["Linux (WSL) local"], "Ubuntu local (WSL)", "rodadas concluídas", None),
        (cloud_text, "Nuvem", "combinações concluídas", None),
    ]
    cells = "".join(
        f'<div class="kpi"><div class="v">{_esc(v)}</div><div class="l">{_esc(label)}</div>'
        f'<div class="s">{_esc(sub)}</div>'
        + (f'<div class="bar"><span style="width:{bar:.0%};background:{accent}"></span></div>' if bar is not None
           else "") + "</div>"
        for v, label, sub, bar in kpis)
    st.html(f'<div class="kpis">{cells}</div>')

    # Linha 1: conclusões por hora e progresso de cada rodada
    left, right = st.columns([3, 2], gap="large")
    with left:
        st.markdown("##### Execuções concluídas por hora")
        if len(runs) and "end_time" in runs:
            ended = runs[runs["experimento"].ne("andamento") & runs["end_time"].notna()].copy()
            ended["ambiente"] = ended["t_ambiente"].replace(ENVIRONMENTS)
            ended = ended[ended["ambiente"].isin(where)]
            ended["hora"] = (pd.to_datetime(ended["end_time"], unit="ms", utc=True).dt.tz_convert(None)
                             + (now - datetime.utcnow())).dt.floor("h")
            hourly = ended.groupby(["hora", "ambiente"]).size().reset_index(name="execucoes")
            chart = alt.Chart(hourly).mark_bar(width={"band": 0.8}).encode(
                x=alt.X("hora:T", title=None, axis=alt.Axis(format="%H:%M", labelAngle=0)),
                y=alt.Y("execucoes:Q", title="execuções (escala log)", stack=True,
                        scale=alt.Scale(type="symlog")),
                color=alt.Color("ambiente:N", legend=alt.Legend(orient="top", title=None),
                                scale=alt.Scale(range=[accent, "#9aa4b2", "#c9a227"])),
                tooltip=[alt.Tooltip("hora:T", format="%d/%m %H:%M"), "ambiente:N", "execucoes:Q"]).properties(
                height=230)
            st.altair_chart(chart, width="stretch")
            st.caption("Cada execução é um modelo avaliado numa rede, registrado no MLflow deste PC. A escala é "
                       "logarítmica, para as horas com poucas execuções aparecerem ao lado das cheias.")
        else:
            st.info("O MLflow ainda não tem execuções concluídas.")
    with right:
        st.markdown("##### Progresso por rodada")
        base = alt.Chart(latest.assign(inteiro=1.0)).encode(
            y=alt.Y("nome:N", title=None, sort="-x", axis=alt.Axis(labelLimit=260)),
            tooltip=[alt.Tooltip("nome:N", title="rodada"), "status:N", alt.Tooltip("pronto:Q", format=".0%"),
                     alt.Tooltip("detalhe:N", title="detalhe")])
        track = base.mark_bar(height=14, color="#8a94a3", opacity=0.18).encode(x="inteiro:Q")
        bars = base.mark_bar(height=14).encode(
            x=alt.X("pronto:Q", title=None, scale=alt.Scale(domain=[0, 1.18]),
                    axis=alt.Axis(format="%", values=[0, 0.5, 1])),
            color=alt.Color("status:N", scale=status_scale, legend=None))
        labels = base.mark_text(align="left", dx=4, color="#8a94a3").encode(
            x="pronto:Q", text=alt.Text("pronto:Q", format=".0%"))
        st.altair_chart((track + bars + labels).properties(height=230), width="stretch")

    # Linha 2: linha do tempo
    st.markdown("##### Linha do tempo das tentativas")
    times = view.assign(comeco=pd.to_datetime(view["inicio"], errors="coerce"),
                        termino=pd.to_datetime(view["fim"], errors="coerce"))
    times = times[times["comeco"].notna()].copy()
    if len(times):
        times["termino"] = times["termino"].fillna(pd.Timestamp(now))
        times["nome"] = (times["rodada"] + " (" + times["ambiente"] + ", tentativa "
                         + times["tentativa"].astype(str) + ")")
        times["duracao"] = [_duration(e - b) for b, e in zip(times["comeco"], times["termino"])]
        gantt = alt.Chart(times).mark_bar(height=14, cornerRadius=2).encode(
            x=alt.X("comeco:T", title=None, axis=alt.Axis(format="%d/%m %H:%M")), x2="termino:T",
            y=alt.Y("nome:N", title=None, sort=alt.EncodingSortField("comeco"), axis=alt.Axis(labelLimit=360)),
            color=alt.Color("status:N", scale=status_scale, legend=alt.Legend(orient="top", title=None)),
            tooltip=[alt.Tooltip("nome:N", title="rodada"), "status:N",
                     alt.Tooltip("comeco:T", title="início", format="%d/%m %H:%M"),
                     alt.Tooltip("termino:T", title="fim ou agora", format="%d/%m %H:%M"), "duracao:N"])
        rule = alt.Chart(pd.DataFrame({"agora": [pd.Timestamp(now)]})).mark_rule(strokeDash=[4, 3]).encode(
            x="agora:T", tooltip=[alt.Tooltip("agora:T", title="página aberta às", format="%H:%M")])
        st.altair_chart((gantt + rule).properties(height=36 * len(times) + 40), width="stretch")
    else:
        st.info("Nenhuma tentativa filtrada começou ainda.")

    # Linha 3: totais (os resultados estão na aba Comparação)
    st.markdown("##### Totais por ambiente")
    totals = view.groupby("ambiente").agg(tentativas=("rodada", "size"),
                                          concluidas=("status", lambda s: int((s == "concluída").sum())),
                                          andamento=("status", lambda s: int((s == "em andamento").sum())))
    if len(runs) and "t_ambiente" in runs:
        registered = runs[runs["experimento"].ne("andamento")]["t_ambiente"].replace(ENVIRONMENTS).value_counts()
        totals["execucoes_mlflow"] = registered.reindex(totals.index).fillna(0).astype(int)
    totals.loc["Total"] = totals.sum()
    st.dataframe(totals.reset_index(), hide_index=True, width="stretch",
                 column_config={"concluidas": "concluídas", "andamento": "em andamento",
                                "execucoes_mlflow": "execuções no MLflow"})


st.set_page_config(page_title="Rodadas da IC", page_icon=":material/monitoring:", layout="wide")
st.html(STYLE)
st.title("Rodadas da IC: Windows, Ubuntu e nuvem")
if "carregada" not in st.session_state:  # página nova (F5): relê tudo do disco; cliques nos filtros não releem
    st.cache_data.clear()
    st.session_state["carregada"] = datetime.now()


def page() -> None:
    """O painel inteiro, lido quando a página abre."""
    table = environment_table()
    try:
        runs = mlflow_runs()
    except sqlite3.Error as error:  # o banco pode estar ocupado por um instante
        st.warning(f"O MLflow não pôde ser lido agora ({error}). Aperte F5 em alguns segundos.")
        runs = pd.DataFrame()
    data = results(runs)
    st.caption(f"Dados lidos às {st.session_state['carregada']:%H:%M:%S}. Aperte F5 para atualizar. Só leitura: "
               "nada aqui mexe nas rodadas.")
    tabs = st.tabs(["Comparação", "Rodadas", "Andamento", "Resultados", "Ambiente e configuração"])
    with tabs[0]:
        show_specs(table)
        comparacao.show(cloud_file, getattr(st.context.theme, "type", None) == "dark")
    with tabs[1]:
        show_executive(table, runs)
    with tabs[2]:
        show_progress(table, runs)
    with tabs[3]:
        show_results(data)
    with tabs[4]:
        show_environment(table)
    if not _git("rev-parse", "--verify", "--quiet", CLOUD_REF):
        st.caption("Nuvem: a branch resultados-nuvem ainda não foi publicada.")


page()
