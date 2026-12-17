"""Aba Comparação do painel: os modelos lado a lado no Windows, no Ubuntu (WSL) e na nuvem. Só lê.

Os números vêm das tabelas finais de cada rodada, uma linha por rede de teste, e não do MLflow:

* Windows e Ubuntu: grade/execucoes.csv, pix_real/results/ e calibrado_30_sementes/results/ de cada pasta de ambiente;
* nuvem: grade_por_semente.csv e mlflow/runs.csv da branch resultados-nuvem, lidos com ``git show`` pelo painel.

Só se comparam configurações que existem em todos os ambientes da rodada. Por isso ``percentil_global``, que só a nuvem
testou, fica de fora, e ``percentil`` da grade local aparece como ``percentil_por_tipo``, o nome da nuvem.
"""

import html
import io
import re
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st
from scipy.stats import wilcoxon

REPORTS = Path(__file__).resolve().parents[1]
WINDOWS, UBUNTU, CLOUD = "Windows local", "Ubuntu local (WSL)", "Nuvem (Anthropic)"
PLACE_NAMES = {"Windows local": WINDOWS, "Linux (WSL) local": UBUNTU, "nuvem": CLOUD}  # nomes da tabela de ambiente
FOLDERS = {WINDOWS: REPORTS / "ambiente_local", UBUNTU: REPORTS / "ambiente_linux"}
PLACES = [WINDOWS, UBUNTU, CLOUD]
# Nomes que o painel mostra; as chaves de configs/cenarios.yaml e os arquivos continuam com os nomes antigos.
SCENARIO_NAMES = {"realista": "intermediário", "calibrado": "realista (BCB)"}


def scenario_name(text: str) -> str:
    """Troca as chaves `realista` e `calibrado` pelos nomes de tela, também nas variantes (`calibrado_sem_escala`
    vira "realista (BCB) sem escala"); nomes de pasta como `calibrado_30_sementes` ficam como estão."""
    return re.sub(r"\b(realista|calibrado)(?:_(sem|com)_(\w+))?\b", lambda m: SCENARIO_NAMES[m[1]] + (
        f" {m[2]} {m[3].replace('_', ' ')}" if m[2] else ""), str(text))
# Cor e forma seguem o ambiente: azul, laranja e verde, conferidos para daltonismo; a forma distingue sem a cor
COLORS = {"light": ["#2a78d6", "#eb6834", "#1baf7a"], "dark": ["#3987e5", "#d95926", "#199e70"]}
SHAPES = ["circle", "square", "triangle-up"]
ICONS = ["border-radius:50%", "", "clip-path:polygon(50% 0,100% 100%,0 100%)"]  # as mesmas formas, em CSS
LOCALE = {"number": {"decimal": ",", "thousands": ".", "grouping": [3], "currency": ["R$ ", ""]}}
RAMPS = {"light": ["#eaf2fc", "#0e3d7e"], "dark": ["#1b2838", "#84b9f3"]}
MODELS = {"random_forest": "Random Forest", "graphsage": "GraphSAGE", "pca": "PCA", "local_outlier_factor": "LOF",
          "dbscan": "DBSCAN", "knn": "KNN", "isolation_forest": "Isolation Forest", "dominant": "DOMINANT"}
SUPERVISED = {"random_forest", "graphsage"}
MAIN = {"sem_rotulos", "redes_separadas", "sem rótulos", "redes separadas"}  # fora os controles
CONFIG = ["modelo", "atributos", "variante"]
# Tiram ou rebaixam empresas sabendo que a fraude do gerador não as usa: explicam o erro, não são um detector
DIAGNOSTIC = {"so_pf", "sem_comercios", "sem_comercios_e_parecidas"}
BEST = "o melhor de cada modelo"
ROUNDS = {
    "Grade: 8 modelos, 3 ambientes": "grade",
    "pix_real: taxa real de golpes, Windows e Ubuntu": "pix_real",
    "30 sementes: 18 cenários, Windows e Ubuntu": "calibrado_30_sementes",
}
NOTES = {
    "grade": """
**Pode comparar entre os três ambientes:** a AP, as fraudes encontradas e a variação entre redes. As 10 redes de teste
são as mesmas (o PCA dá o mesmo valor, rede a rede, nos três), e os modelos com rótulos treinam numa rede e são
testados em outra.

**Compare com cuidado:**
- **Hiperparâmetros:** o PC testou 6 configurações por modelo e a nuvem até 8, em listas diferentes. Parte da diferença
  entre PC e nuvem vem da configuração escolhida, não da máquina.
- **GraphSAGE e DOMINANT:** rodaram na placa de vídeo no PC (parte do DOMINANT do Windows, no processador) e só no
  processador na nuvem. O sorteio do treino muda entre eles.
- **Atributos e forma escolhidos:** são os de maior AP nas próprias redes de teste, então o valor é um pouco otimista.

**Não compare:** o tempo da nuvem com o do PC. A nuvem mediu a combinação inteira (busca e 10 testes); o PC mediu cada
rede. `percentil_global` só existe na nuvem e ficou de fora.""",
    "pix_real": """
**Pode comparar:** Windows com Ubuntu, que usaram as mesmas redes e a mesma configuração. A nuvem não fez esta rodada.

**Não compare com a grade:** aqui os dois modelos usam a configuração padrão, sem busca de hiperparâmetros, e as redes
são outras. Uma AP menor que a da grade não quer dizer, sozinha, que o modelo piorou. Entre os cenários, a fraude fica
mais rara até chegar à taxa real, então olhe também quantas vezes a AP supera o acaso.""",
    "calibrado_30_sementes": """
**Pode comparar:** Windows com Ubuntu, nas mesmas 30 redes e com a mesma configuração. A nuvem não fez esta rodada.

**Não compare com a grade:** os dois modelos usam a configuração padrão, sem busca. Esta rodada gravou só a AP, sem
fraudes encontradas nem tempo por rede.

**Ficaram de fora três formas que são só diagnóstico** (`so_pf`, `sem_comercios` e `sem_comercios_e_parecidas`): elas
tiram ou rebaixam as empresas sabendo que a fraude do gerador não as usa.""",
}


def load(name: str, git) -> pd.DataFrame:
    """Uma linha por rede de teste e configuração da rodada ``name``; ``git`` lê um arquivo da branch da nuvem."""
    file = {"grade": "grade/execucoes.csv", "pix_real": "pix_real/results/pix_real_execucoes.csv",
            "calibrado_30_sementes": "calibrado_30_sementes/results/calibrado_execucoes.csv"}[name]
    tables = [pd.read_csv(folder / file).assign(ambiente=place) for place, folder in FOLDERS.items()
              if (folder / file).exists()]
    text = git("reports/nuvem/grade_por_semente.csv") if name == "grade" else ""
    if text:
        tables.append(pd.read_csv(io.StringIO(text)).assign(ambiente=CLOUD).rename(columns={
            "ap": "average_precision", "p_at_k": "precision_at_k", "divisao": "protocolo"}))
    if not tables:
        return pd.DataFrame()
    data = pd.concat(tables, ignore_index=True)
    if "protocolo" in data:
        data = data[data["protocolo"].isin(MAIN)]
    data["variante"] = data["variante"].replace({"percentil": "percentil_por_tipo"}) if "variante" in data \
        else "original"
    data = data[~data["variante"].isin(DIAGNOSTIC)]
    if "achadas_por_rede" in data:
        data["achadas"] = data["achadas_por_rede"]
    elif "precision_at_k" in data:
        data["achadas"] = data["precision_at_k"]
    if {"fraudes", "contas"} <= set(data):
        data["acaso"] = data["fraudes"] / data["contas"]
    elif "taxa_fraude" in data:  # a nuvem usa as mesmas redes, então vale a taxa medida no PC
        data["acaso"] = data.groupby(["cenario", "semente"])["taxa_fraude"].transform("first")
    data = data.reindex(columns=["ambiente", "cenario", "semente", *CONFIG, "average_precision", "achadas", "roc_auc",
                                 "acaso", "segundos"])
    # só o que todos os ambientes da rodada têm
    shared = data.groupby(["cenario", *CONFIG])["ambiente"].transform("nunique") == data["ambiente"].nunique()
    return data[shared].reset_index(drop=True)


def cloud_times(git) -> pd.DataFrame:
    """Segundos que a nuvem levou em cada combinação inteira (busca e testes)."""
    text = git("reports/nuvem/mlflow/runs.csv")
    if not text:
        return pd.DataFrame(columns=["cenario", *CONFIG, "combinacao_s"])
    runs = pd.read_csv(io.StringIO(text)).rename(columns={f"params.{c}": c for c in ("cenario", *CONFIG)})
    return runs.groupby(["cenario", *CONFIG], as_index=False)["metrics.segundos"].max().rename(
        columns={"metrics.segundos": "combinacao_s"})


def summarize(data: pd.DataFrame) -> pd.DataFrame:
    """Os KPIs de cada configuração em cada ambiente."""
    table = data.groupby(["cenario", *CONFIG, "ambiente"], as_index=False).agg(
        ap=("average_precision", "mean"), desvio=("average_precision", "std"), pior=("average_precision", "min"),
        maior=("average_precision", "max"), achadas=("achadas", "mean"), roc=("roc_auc", "mean"),
        acaso=("acaso", "mean"), tempo=("segundos", "mean"), redes=("semente", "nunique"))
    table["vezes_acaso"] = table["ap"] / table["acaso"]
    table["nome"] = table["modelo"].map(MODELS) + table["modelo"].map(
        lambda m: " (com rótulos)" if m in SUPERVISED else "")
    return table


def choose(table: pd.DataFrame, by: list[str]) -> pd.DataFrame:
    """A configuração de maior AP (média dos ambientes) em cada grupo, a mesma para todos os ambientes."""
    score = table.groupby(CONFIG, as_index=False)["ap"].mean()
    best = score.loc[score.groupby(by)["ap"].idxmax(), CONFIG]
    return table.merge(best, on=CONFIG)


def per_network(data: pd.DataFrame, row: pd.Series) -> pd.Series:
    """A AP de uma configuração em cada rede, na média dos ambientes."""
    part = data[(data[CONFIG] == row[CONFIG]).all(axis=1)]
    return part.groupby("semente")["average_precision"].mean()


def kpis(data: pd.DataFrame, best: pd.DataFrame, name: str) -> list[tuple[str, str, str]]:
    """As respostas principais: quem vence, com que folga, quanto encontra e quanto muda entre ambientes."""
    cards = []
    ranking = best.groupby(CONFIG, as_index=False)[["ap", "achadas", "vezes_acaso"]].mean().sort_values(
        "ap", ascending=False)
    for title, part in (("sem rótulos", ranking[~ranking["modelo"].isin(SUPERVISED)]),
                        ("com rótulos", ranking[ranking["modelo"].isin(SUPERVISED)])):
        if not len(part):
            continue
        first = part.iloc[0]
        note = f"AP {_number(first['ap'])}, {first['atributos']}, {first['variante']}"
        if len(part) > 1:
            gap = per_network(data, first) - per_network(data, part.iloc[1])
            wins, clear = int((gap > 1e-9).sum()), gap.abs().max() > 1e-9 and wilcoxon(gap).pvalue < 0.05
            note += (f". Supera {MODELS[part.iloc[1]['modelo']]} em {wins} de {len(gap)} redes"
                     + ("" if clear else "; diferença não conclusiva"))
        cards.append((MODELS[first["modelo"]], f"Maior AP {title}", note))
    top = ranking[~ranking["modelo"].isin(SUPERVISED)].iloc[0]
    if pd.notna(top["achadas"]):
        value = f"{top['achadas']:.0%}" if name == "grade" else _number(top["achadas"], 1)
        what = "fraudes encontradas" if name == "grade" else "fraudes em 50 contas"
        detail = "lista com tantas contas quantas são as fraudes" if name == "grade" else "média por rede"
        cards.append((value, f"{MODELS[top['modelo']]}: {what}", detail))
    if pd.notna(top["vezes_acaso"]):
        cards.append((f"{top['vezes_acaso']:,.0f}×".replace(",", "."), f"{MODELS[top['modelo']]} contra o acaso",
                      "AP dividida pela de um sorteio"))
    spread = best.groupby("nome")["ap"].agg(lambda s: s.max() - s.min())
    if best["ambiente"].nunique() > 1:
        cards.append((_number(spread.max(), 3), "Maior diferença entre ambientes",
                      f"{spread.idxmax()}, em AP média" if spread.max() >= 0.0005 else "AP média igual em todos"))
    return cards


def show(git, dark: bool) -> None:
    """A aba inteira: filtros, KPIs, gráficos, tabela e o que é comparável."""
    left, middle, right = st.columns([5, 3, 3])
    name = ROUNDS[left.selectbox("Rodada", list(ROUNDS))]
    data = load(name, git)
    if not len(data):
        st.info("Esta rodada ainda não tem tabela final em nenhum ambiente. Ela aparece aqui quando termina.")
        return
    scenarios = list(dict.fromkeys(data["cenario"]))
    start = "pix_real" if "pix_real" in scenarios else "calibrado"
    names = {scenario_name(s): s for s in scenarios}
    scenario = names[middle.selectbox("Cenário", list(names), index=scenarios.index(start), key=f"cenario_{name}")]
    sets = sorted(data["atributos"].unique())
    chosen = right.selectbox("Conjunto de atributos", [BEST, *sets], key=f"atributos_{name}")
    data = data[data["cenario"] == scenario]
    table = summarize(data)
    best = choose(table if chosen == BEST else table[table["atributos"] == chosen], ["modelo"])
    places = [p for p in PLACES if p in set(data["ambiente"])]
    missing = [p for p in PLACES if p not in places]
    if missing:
        st.caption(f"Sem dados desta rodada: {', '.join(missing)}.")

    cells = "".join(f'<div class="kpi"><div class="v">{html.escape(v)}</div><div class="l">{html.escape(label)}</div>'
                    f'<div class="s">{html.escape(note)}</div></div>' for v, label, note in kpis(data, best, name))
    st.html(f'<div class="kpis comparacao">{cells}</div>')

    order = best.groupby("nome")["ap"].mean().sort_values(ascending=False).index.tolist()
    theme = "dark" if dark else "light"
    color = alt.Color("ambiente:N", scale=alt.Scale(domain=PLACES, range=COLORS[theme]), legend=None)
    shape = alt.Shape("ambiente:N", scale=alt.Scale(domain=PLACES, range=SHAPES), legend=None)
    st.html('<div class="legenda">' + "".join(
        f'<span><i style="background:{COLORS[theme][i]};{ICONS[i]}"></i>'
        f"{html.escape(place)}</span>" for i, place in enumerate(PLACES) if place in places) + "</div>")
    base = alt.Chart(best).encode(
        y=alt.Y("nome:N", title=None, sort=order, axis=alt.Axis(labelLimit=220, grid=False, ticks=False)),
        yOffset=alt.YOffset("ambiente:N", sort=places, scale=alt.Scale(domain=places, paddingOuter=0.6)), color=color,
        tooltip=[alt.Tooltip("nome:N", title="modelo"), "ambiente:N", "atributos:N",
                 alt.Tooltip("variante:N", title="forma"), alt.Tooltip("ap:Q", title="AP média", format=".3f"),
                 alt.Tooltip("pior:Q", title="pior rede", format=".3f"),
                 alt.Tooltip("maior:Q", title="melhor rede", format=".3f"),
                 alt.Tooltip("desvio:Q", title="desvio", format=".3f"),
                 alt.Tooltip("redes:Q", title="redes de teste")])
    height = 80 + 18 * len(places) * len(order)  # 80 px são do eixo de baixo
    found = best["achadas"].notna().any()
    first, second = st.columns([3, 2], gap="large") if found else (st.container(), None)
    with first:
        st.markdown("##### Precisão de cada modelo")
        st.caption("O ponto é a AP média; a linha vai da pior à melhor rede. Linha curta quer dizer resultado estável.")
        ranges = base.mark_rule(strokeWidth=2, opacity=0.45).encode(
            x=alt.X("pior:Q", title="AP", scale=alt.Scale(domain=[0, 1]),
                    axis=alt.Axis(format=".1f", tickCount=5)), x2="maior:Q")
        points = base.mark_point(size=75, filled=True, opacity=1).encode(x="ap:Q", shape=shape)
        st.altair_chart((ranges + points).properties(height=height).configure(locale=LOCALE), width="stretch")
    if found:
        with second:
            st.markdown("##### Fraudes encontradas")
            grid = name == "grade"
            st.caption("Parte achada nas N contas mais suspeitas, com N fraudes." if grid else
                       "Média de fraudes entre as 50 contas mais suspeitas de cada rede.")
            axis = alt.X("achadas:Q", title="fraudes encontradas" if grid else "fraudes em 50 contas",
                         scale=alt.Scale(domain=[0, 1]) if grid else alt.Scale(zero=True),
                         axis=alt.Axis(format="%" if grid else ".0f", tickCount=5))
            st.altair_chart(base.mark_point(size=75, filled=True, opacity=1).encode(x=axis, shape=shape).properties(
                height=height).configure(locale=LOCALE), width="stretch")

    st.markdown("##### Efeito do conjunto de atributos")
    st.caption("AP média de cada modelo com cada conjunto, na melhor forma dos atributos.")
    heat = choose(table, ["modelo", "atributos"])
    order_all = heat.groupby("nome")["ap"].max().sort_values(ascending=False).index.tolist()
    ink = alt.condition("datum.ap > 0.5", alt.value("#0b0b0b" if dark else "#ffffff"),
                        alt.value("#efefef" if dark else "#191919"))
    for column, place in zip(st.columns(len(places), gap="medium"), places):
        tiles = alt.Chart(heat[heat["ambiente"] == place], title=alt.Title(place, anchor="start", fontSize=13)).encode(
            x=alt.X("atributos:N", title=None, axis=alt.Axis(
                labelAngle=-35 if len(sets) > 4 else 0, labelOverlap=False, labelFontSize=11, ticks=False)),
            y=alt.Y("nome:N", title=None, sort=order_all, axis=alt.Axis(labelLimit=200)),
            tooltip=[alt.Tooltip("nome:N", title="modelo"), "atributos:N", alt.Tooltip("variante:N", title="forma"),
                     alt.Tooltip("ap:Q", title="AP média", format=".3f")])
        rects = tiles.mark_rect(cornerRadius=2, stroke="#0e1117" if dark else "#ffffff", strokeWidth=2).encode(
            color=alt.Color("ap:Q", scale=alt.Scale(domain=[0, 1], range=RAMPS[theme]), legend=None))
        text = tiles.mark_text(fontSize=12).encode(text=alt.Text("ap:Q", format=".2f"), color=ink)
        column.altair_chart((rects + text).properties(
            height=(130 if len(sets) > 4 else 80) + 30 * len(order_all)).configure(locale=LOCALE), width="stretch")

    st.markdown("##### Todos os indicadores")
    view = best.merge(cloud_times(git), on=["cenario", *CONFIG], how="left") if name == "grade" \
        else best.assign(combinacao_s=float("nan"))
    view["tempo"] = [f"{_number(whole, 0)} s no total" if place == CLOUD and pd.notna(whole) else
                     f"{_number(each, 1)} s por rede" if pd.notna(each) else None
                     for place, whole, each in zip(view["ambiente"], view["combinacao_s"], view["tempo"])]
    view["ordem"] = view["nome"].map(order.index)
    view["lugar"] = view["ambiente"].map(PLACES.index)
    view["achadas"] = view["achadas"] * (100 if name == "grade" else 1)
    view = view.sort_values(["ordem", "lugar"])[[
        "nome", "ambiente", "atributos", "variante", "ap", "desvio", "pior", "achadas", "roc", "vezes_acaso", "tempo",
        "redes"]].dropna(axis=1, how="all")
    digits = {"ap": 3, "desvio": 3, "pior": 3, "roc": 3, "vezes_acaso": 0,
              "achadas": 0 if name == "grade" else 1}
    styled = view.style.format({c: f"{{:,.{n}f}}" + ("%" if c == "achadas" and name == "grade" else "")
                                for c, n in digits.items() if c in view}, decimal=",", thousands=".", na_rep="–")
    column = st.column_config.Column
    st.dataframe(styled, hide_index=True, width="stretch", height=38 + 35 * len(view), column_config={
        "nome": column("modelo", pinned=True), "variante": "forma",
        "ap": column("AP média", help="1 é perfeito; um sorteio dá a taxa de fraude"),
        "desvio": column("desvio da AP", help="entre as redes de teste; menor é mais estável"),
        "pior": "AP na pior rede",
        "achadas": "fraudes encontradas" if name == "grade" else "fraudes em 50 contas",
        "roc": "ROC-AUC", "vezes_acaso": "vezes o acaso",
        "tempo": column("tempo", help="no PC, treino e pontuação em uma rede; na nuvem, busca e 10 testes juntos. Não "
                        "compare um com o outro"),
        "redes": "redes"})

    st.markdown("##### O que dá para comparar")
    st.markdown(NOTES[name])


def _number(value: float, digits: int = 2) -> str:
    """Número com vírgula decimal."""
    return f"{value:.{digits}f}".replace(".", ",")
