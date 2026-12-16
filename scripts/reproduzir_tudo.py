"""Refaz todos os resultados da pesquisa, na ordem certa.

Uso, na raiz do repositório:
    python scripts/reproduzir_tudo.py              # completo, com as sementes do relatório (algumas horas)
    python scripts/reproduzir_tudo.py --rapido     # poucas sementes, em reports_teste/: só confere que tudo roda
    python scripts/reproduzir_tudo.py --refazer    # não reaproveita o progresso salvo das avaliações longas
    python scripts/reproduzir_tudo.py --extras     # + rede, ilustrações, grafos e relatório; abre Graphify e Obsidian
    python scripts/reproduzir_tudo.py --etapas dataset experimento   # só algumas etapas
    python scripts/reproduzir_tudo.py --listar     # mostra as etapas, o tempo médio e os comandos, sem rodar

Com a configuração versionada, o modo completo reproduz os arquivos de reports/
(o dataset usa --seed 42 e as avaliações têm sementes fixas). Cada script grava um
*_meta.json com o commit e a configuração usados. O AMLworld só entra se já tiver sido
importado para data/external/ (ver data/README.md).

Tempo médio: cada execução anota a duração de cada etapa em data/tempos_reproduzir.csv
(fora do git, porque depende da máquina). A média sai desse histórico; sem histórico, vale
a duração gravada no *_meta.json da etapa e, por último, o tempo aproximado de
scripts/mapa-dos-scripts.md (só no modo completo).
"""

import argparse
import csv
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).parents[1]
RESULTADOS = ("dataset", "realismo", "inferencia", "padroes", "padroes_tempo", "otimizacao", "modelos",
              "experimento", "robustez",
              "cenarios", "pix_real", "online", "atributos", "propagacao", "fraudar", "conformal", "janelas_1h",
              "auditoria",
              "falsos_positivos", "calibrado", "salario", "fraude_pj", "gnn", "gnn_rotulos", "externo", "externo_h8")
EXTRAS = ("rede", "ilustracoes", "testes", "historico", "codigo", "notas", "graphify",
          "relatorio")
AMLWORLD = ("amlworld_pix_moedas", "amlworld_pix", "amlworld")
HISTORICO = ROOT / "data" / "tempos_reproduzir.csv"
# *_meta.json de cada etapa, relativo à pasta de saída (uma subpasta por etapa da pesquisa):
# dá o tempo quando ainda não há histórico
META = {
    "realismo": "01_dados/results/realismo_meta.json",
    "inferencia": "02_exploracao/results/inferencia_meta.json",
    "padroes": "02_exploracao/results/testes_padrao_meta.json",
    "padroes_tempo": "02_exploracao/results/padroes_tempo_meta.json",
    "otimizacao": "03_modelos/results/otimizacao_meta.json",
    "modelos": "03_modelos/results/modelos_meta.json",
    "experimento": "03_modelos/results/metricas_meta.json",
    "robustez": "04_avaliacao/results/robustez_meta.json",
    "cenarios": "04_avaliacao/results/cenarios_meta.json",
    "pix_real": "04_avaliacao/results/pix_real_meta.json",
    "online": "04_avaliacao/results/online_meta.json",
    "atributos": "04_avaliacao/results/atributos_meta.json",
    "propagacao": "04_avaliacao/results/propagacao_meta.json",
    "fraudar": "04_avaliacao/results/fraudar_meta.json",
    "conformal": "04_avaliacao/results/conformal_meta.json",
    "janelas_1h": "04_avaliacao/results/janelas_1h_meta.json",
    "gnn": "04_avaliacao/results/gnn_meta.json",
    "gnn_rotulos": "04_avaliacao/results/gnn_rotulos_meta.json",
    "auditoria": "01_dados/results/auditoria_meta.json",
    "falsos_positivos": "05_interpretacao/results/falsos_positivos_meta.json",
    "calibrado": "05_interpretacao/results/calibrado_meta.json",
    "salario": "05_interpretacao/results/salario_meta.json",
    "fraude_pj": "05_interpretacao/results/fraude_pj_meta.json",
    "externo_h8": "amlworld/results/h8_meta.json",
}
# tempo aproximado do modo completo (scripts/mapa-dos-scripts.md), para etapas sem *_meta.json nem histórico
APROXIMADO = {"dataset": 10, "online": 30 * 60, "fraudar": 17 * 60, "gnn": 25 * 60, "gnn_rotulos": 40 * 60,
              "rede": 60, "ilustracoes": 60, "testes": 60, "historico": 2, "codigo": 5, "notas": 5, "graphify": 30,
              "relatorio": 20}


def gnn_disponivel() -> bool:
    """O extra "gnn" está instalado e carrega? (o Windows pode bloquear uma DLL do torch)"""
    if not importlib.util.find_spec("torch"):
        return False
    from pixfraud import gnn

    return gnn.available()


def graphify() -> str | None:
    """O executável do Graphify (ver docs/obsidian.md), ou ``None`` se não estiver instalado."""
    local = Path(sys.executable).parent / ("graphify.exe" if os.name == "nt" else "graphify")
    return str(local) if local.exists() else shutil.which("graphify")


def plano(rapido: bool, refazer: bool, saida: str, dados: str) -> list[tuple[str, str, list[str]]]:
    """Todas as etapas, em ordem, como (nome, descrição, comando)."""
    py = sys.executable
    sementes = "2" if rapido else "10"
    poucas = "2" if rapido else "5"
    trinta = "2" if rapido else "30"
    processos = ["--processos", "1" if rapido else "8"]
    # seções 1 e 2 dos resultados: 100 sementes (docs/resultados.md, seção 12) e os três
    # detectores que elas comparam, para os números refeitos baterem com os publicados
    relatorio = "2" if rapido else "100"
    detectores = ["--modelos", "isolation_forest", "dbscan", "local_outlier_factor", "--processos",
                  "1" if rapido else "8"]
    cenarios = ["base", "sem_horario", "sem_idade", "sem_atalhos", "sem_valor", "com_inativos", "realista",
                "repasse_lento", "negativos_dificeis", "quadrilhas_realistas", "calibrado"]
    online = ["--cenarios", "realista", "--sementes", "1"] if rapido else ["--sementes", "3"]
    opcao_refazer = ["--refazer"] if refazer else []
    atributos = (Path(dados).parent / "processed" / "features.csv").as_posix()
    # cada etapa da pesquisa grava na sua pasta (reports/01_dados, 03_modelos...)
    dados_, exploracao, modelos, avaliacao, interpretacao = (
        f"{saida}/{etapa}" for etapa in ("01_dados", "02_exploracao", "03_modelos", "04_avaliacao", "05_interpretacao"))
    # no modo rápido, a otimização não sobrescreve a configuração versionada
    otimizada = f"{saida}/experimento_otimizado.yaml" if rapido else "configs/experimento_otimizado.yaml"
    pouca_busca = ["--cenarios", "realista", "--sementes", "1", "--rodadas", "1",
                   "--modelos", "isolation_forest", "dbscan"] if rapido else []
    vitrine = ["--cenarios", "realista", "--sem-gnn"] if rapido else []
    realistas = "configs/cenarios_pix_real.yaml"
    etapas = [
        ("dataset", "dataset sintético (semente 42)",
         [py, "scripts/01_dados/gerar_dataset.py", "--seed", "42", "--saida", dados]),
    ]
    if any((ROOT / "data" / "bcb").glob("transacoes_*.csv")):  # baixados por scripts/01_dados/baixar_dados_bcb.py
        etapas.append(("realismo", "o gerador comparado com o BCB",
                       [py, "scripts/01_dados/validar_realismo.py", "--arquivo-cenarios", realistas, "--cenarios",
                        "calibrado", "aleatorio", *(["empresas_reais"] if rapido else ["empresas_reais", "pix_real"]),
                        "--cenarios-nulos", "calibrado", "aleatorio", "empresas_reais", "--sementes", trinta,
                        "--saida", dados_]))
    etapas += [
        ("inferencia", "testes de hipótese sobre os atributos (sementes de validação)",
         [py, "scripts/02_exploracao/inferencia_atributos.py", "--sementes", poucas, "--saida", exploracao,
          *(["--cenarios", "realista"] if rapido else [])]),
        ("padroes", "testes de hipótese por padrão de fraude (marca na rede e o que os modelos acham)",
         [py, "scripts/02_exploracao/testes_por_padrao.py", "--sementes-validacao", poucas,
          "--sementes-teste", "1" if rapido else sementes, "--amostras-nulas", "10" if rapido else "50",
          "--saida", exploracao]),
        ("padroes_tempo", "as marcas dos padrões medidas em 24 horas, e de que parâmetro dependem",
         [py, "scripts/02_exploracao/padroes_no_tempo.py", "--sementes", "2" if rapido else "20", *processos,
          *(["--variantes", "aleatorio"] if rapido else []), "--saida", exploracao]),
        ("otimizacao", "otimização dos hiperparâmetros (sementes de validação)",
         [py, "scripts/03_modelos/otimizar_hiperparametros.py", *pouca_busca, "--saida", modelos,
          "--config-saida", otimizada]),
        ("modelos", "vitrine de todos os modelos, com Friedman e testes contra o acaso",
         [py, "scripts/03_modelos/avaliar_modelos.py", "--sementes", sementes, *vitrine, "--saida", modelos]),
        ("experimento", "uma rodada completa",
         [py, "scripts/03_modelos/rodar_experimento.py", "--dados", dados, "--atributos", atributos,
          "--saida", modelos]),
        ("robustez", f"robustez ({relatorio} sementes)",
         [py, "scripts/04_avaliacao/avaliar_robustez.py", "--sementes", relatorio, *detectores, "--saida", avaliacao]),
        ("cenarios", f"cenários de dificuldade ({relatorio} sementes)",
         [py, "scripts/04_avaliacao/avaliar_cenarios.py", "--sementes", relatorio, "--cenarios", *cenarios,
          *detectores, "--saida", avaliacao]),
        ("pix_real", "do calibrado aos números do Pix real: o que muda na detecção",
         [py, "scripts/04_avaliacao/comparar_dataset_realista.py", "--sementes", trinta, "--sementes-grandes",
          sementes, *processos, *(["--cenarios", "calibrado", "empresas_reais"] if rapido else []),
          "--saida", avaliacao]),
        ("online", "detecção a tempo",
         [py, "scripts/04_avaliacao/avaliar_deteccao_online.py", *online, "--saida", avaliacao, *opcao_refazer]),
        ("atributos", "ablação e teto supervisionado",
         [py, "scripts/04_avaliacao/avaliar_atributos.py", "--sementes", poucas, "--saida", avaliacao]),
        ("propagacao", "culpa por associação",
         [py, "scripts/04_avaliacao/avaliar_propagacao.py", "--sementes", sementes, "--saida", avaliacao]),
        ("fraudar", "FRAUDAR (blocos densos)",
         [py, "scripts/04_avaliacao/avaliar_fraudar.py", "--sementes", sementes, "--saida", avaliacao]),
        ("conformal", "decisão conta por conta com a taxa de alarmes falsos controlada",
         [py, "scripts/04_avaliacao/avaliar_conformal.py", "--sementes", trinta, *processos, "--saida", avaliacao]),
        ("janelas_1h", "janelas de 1 hora e atributos de grupo",
         [py, "scripts/04_avaliacao/avaliar_janelas_de_1h.py", "--sementes", trinta,
          "--sementes-online", sementes, *processos, *(["--cenarios", "realista"] if rapido else []),
          "--saida", avaliacao]),
        ("auditoria", "o papel de cada conta confere com o que ela fez?",
         [py, "scripts/01_dados/auditar_papeis.py", "--sementes", sementes, "--dados", dados, "--saida", dados_]),
        ("falsos_positivos", "quem são os falsos positivos no topo do risco",
         [py, "scripts/05_interpretacao/investigar_falsos_positivos.py", "--sementes", poucas, "--dados", dados,
          "--saida", interpretacao]),
        ("calibrado", "por que o grafo perde no cenário calibrado",
         [py, "scripts/05_interpretacao/investigar_calibrado.py", "--sementes", trinta, *processos,
          "--saida", interpretacao]),
        ("salario", "que atributos de grafo o salário confunde",
         [py, "scripts/05_interpretacao/investigar_salario.py", "--sementes", trinta, *processos,
          "--saida", interpretacao]),
        ("fraude_pj", "o ganho de separar PF de PJ quando a fraude usa empresas",
         [py, "scripts/05_interpretacao/avaliar_fraude_pj.py", "--sementes", trinta, *processos,
          "--saida", interpretacao]),
    ]
    if gnn_disponivel():  # dependência opcional: pip install -e ".[gnn]"
        etapas.append(("gnn", "redes neurais para grafos (DOMINANT e GraphSAGE)",
                       [py, "scripts/04_avaliacao/avaliar_gnn.py", "--sementes", sementes, "--saida", avaliacao]))
        etapas.append(("gnn_rotulos", "GraphSAGE com poucos rótulos",
                       [py, "scripts/04_avaliacao/avaliar_gnn_rotulos.py", "--sementes", sementes,
                        "--saida", avaliacao]))
    if not rapido:  # cada janela do AMLworld leva minutos
        for nome in AMLWORLD:
            if (ROOT / "data" / "external" / nome).exists():
                etapas.append(("externo", f"AMLworld ({nome})",
                               [py, "scripts/04_avaliacao/avaliar_externo.py", "--dados", f"data/external/{nome}",
                                "--modelos", "isolation_forest", "dbscan", "--saida", f"{saida}/amlworld",
                                *opcao_refazer]))
        if (ROOT / "data" / "external" / "amlworld_pix_moedas").exists():
            etapas.append(("externo_h8", "H8 no AMLworld (todas as moedas)",
                           [py, "scripts/02_exploracao/testes_por_padrao_externo.py",
                            "--saida", f"{saida}/amlworld"]))
    etapas += [
        ("rede", "página HTML da rede inteira",
         [py, "scripts/02_exploracao/visualizar_rede.py", "--dados", dados,
          "--saida", f"{saida}/estudos/rede_completa.html"]),
        ("ilustracoes", "ilustrações do README",
         [py, "scripts/ferramentas/gerar_ilustracoes.py", "--saida", f"{saida}/ilustracoes"]),
        ("testes", "figuras didáticas dos testes de hipótese, uma por etapa",
         [py, "scripts/ferramentas/ilustrar_testes.py", "--saida", saida,
          "--execucoes", f"{modelos}/results/modelos_execucoes.csv"]),
        ("historico", "histórico de mudanças (dos commits)", [py, "scripts/ferramentas/gerar_historico.py"]),
        ("codigo", "documentação do código (docs/codigo/)", [py, "scripts/ferramentas/documentar_codigo.py"]),
        ("notas", "grafo de notas do Obsidian", [py, "scripts/ferramentas/exportar_grafo_de_notas.py"]),
    ]
    exe = graphify()
    if exe:
        etapas.append(("graphify", "grafo do código (Graphify)", [exe, "update", "."]))
    etapas.append(("relatorio", "relatório (docx em relatorio/saida/)", [py, "scripts/ferramentas/gerar_relatorio.py"]))
    return etapas


def tempos_medios(modo: str, saida: str) -> dict[str, float]:
    """Duração média de cada etapa no histórico desta máquina; sem histórico, a do *_meta.json."""
    medias = dict(APROXIMADO) if modo == "completo" else {}
    for etapa, meta in META.items():
        path = ROOT / saida / meta
        if path.exists():
            duracao = json.loads(path.read_text(encoding="utf-8")).get("duracao_s")
            if duracao is not None:
                medias[etapa] = float(duracao)
    if HISTORICO.exists():
        vistas: dict[str, list[float]] = {}
        with HISTORICO.open(encoding="utf-8", newline="") as f:
            for linha in csv.DictReader(f):
                if linha["modo"] == modo:
                    vistas.setdefault(linha["etapa"], []).append(float(linha["duracao_s"]))
        medias.update({etapa: sum(v) / len(v) for etapa, v in vistas.items()})
    return medias


def formatar(segundos: float | None) -> str:
    """Duração legível: segundos, minutos ou horas e minutos."""
    if segundos is None:
        return "?"
    if segundos < 60:
        return f"{segundos:.0f} s"
    if segundos < 3600:
        return f"{segundos / 60:.0f} min"
    return f"{segundos // 3600:.0f} h {segundos % 3600 / 60:02.0f} min"


def anotar(modo: str, etapa: str, duracao: float) -> None:
    """Acrescenta a duração de uma etapa ao histórico (data/ não é versionado)."""
    novo = not HISTORICO.exists()
    HISTORICO.parent.mkdir(parents=True, exist_ok=True)
    with HISTORICO.open("a", encoding="utf-8", newline="") as f:
        escrita = csv.writer(f)
        if novo:
            escrita.writerow(["data", "modo", "etapa", "duracao_s"])
        escrita.writerow([datetime.now().isoformat(timespec="seconds"), modo, etapa, round(duracao)])


def abrir(alvo: str) -> None:
    """Abre um arquivo ou URI no programa padrão do sistema; se falhar, só avisa."""
    try:
        if sys.platform == "win32":
            os.startfile(alvo)
        else:
            subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", alvo], check=True)
    except (OSError, subprocess.CalledProcessError) as erro:
        print(f"não consegui abrir {alvo}: {erro}")


def para_abrir(saida: str) -> list[str]:
    """O que o --extras abre no fim: a rede, a página do Graphify e o cofre do Obsidian."""
    alvos = [ROOT / saida / "estudos" / "rede_completa.html", ROOT / "graphify-out" / "graph.html"]
    return [str(a) for a in alvos if a.exists()] + [f"obsidian://open?path={ROOT}"]


def main() -> None:
    """Ponto de entrada: lê os argumentos da linha de comando e roda o script (ver a docstring do módulo)."""
    parser = argparse.ArgumentParser(description="Refaz todos os resultados da pesquisa, na ordem certa.")
    parser.add_argument("--rapido", action="store_true", help="poucas sementes, em reports_teste/, sem AMLworld")
    parser.add_argument("--refazer", action="store_true", help="recalcula o progresso salvo das avaliações longas")
    parser.add_argument("--extras", action="store_true",
                        help="roda também rede, ilustrações, grafos e relatório, e abre Graphify e Obsidian no fim")
    parser.add_argument("--sem-abrir", action="store_true", help="com --extras, não abre nada no fim")
    parser.add_argument("--etapas", nargs="+", choices=RESULTADOS + EXTRAS, default=None,
                        help="roda só estas etapas (padrão: todas as de resultado, mais as extras com --extras)")
    parser.add_argument("--listar", action="store_true", help="mostra as etapas, o tempo médio e os comandos")
    parser.add_argument("--saida", default=None, help="pasta dos resultados (padrão: reports ou reports_teste)")
    parser.add_argument("--dados", default="data/synthetic", help="pasta do dataset sintético")
    args = parser.parse_args()

    saida = args.saida or ("reports_teste" if args.rapido else "reports")
    modo = "rapido" if args.rapido else "completo"
    escolhidas = args.etapas or list(RESULTADOS + (EXTRAS if args.extras else ()))
    etapas = [e for e in plano(args.rapido, args.refazer, saida, args.dados) if e[0] in escolhidas]
    nomes = [e[0] for e in etapas]
    if "externo" in escolhidas and "externo" not in nomes:
        print("AMLworld pulado: " + ("modo rápido (cada janela leva minutos)." if args.rapido
                                      else "não importado (ver data/README.md)."))
    if "gnn" in escolhidas and "gnn" not in nomes:
        print('GNN pulada: torch não instalado (pip install -e ".[gnn]").')
    if "graphify" in escolhidas and "graphify" not in nomes:
        print("Graphify não instalado: pulado (pip install graphifyy, ver docs/obsidian.md).")
    medias = tempos_medios(modo, saida)
    abre = args.extras and not args.sem_abrir

    if args.listar:
        for nome, descricao, comando in etapas:
            programa = "python" if comando[0] == sys.executable else Path(comando[0]).stem
            print(f"{nome:<12} {descricao:<38} ~{formatar(medias.get(nome)):<9} {programa} {' '.join(comando[1:])}")
        sem = [n for n in nomes if n not in medias]
        conhecido = sum(medias[n] for n in nomes if n in medias) if len(sem) < len(nomes) else None
        print(f"\ntotal estimado: ~{formatar(conhecido)}"
              + (f" (sem estimativa para: {', '.join(sem)})" if sem else ""))
        if abre:
            print("no fim, abre: " + ", ".join(para_abrir(saida)))
        return

    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    feitas = []
    for nome, descricao, comando in etapas:
        print(f"\n== {descricao} (média ~{formatar(medias.get(nome))})", flush=True)
        inicio = time.time()
        # o que decide é o código de saída: avisos no stderr (do SciPy, por exemplo) não são erro
        if subprocess.run(comando, cwd=ROOT, env=env).returncode != 0:
            sys.exit(f"falhou: {descricao} (etapa {nome})")
        duracao = time.time() - inicio
        anotar(modo, nome, duracao)
        feitas.append((nome, duracao))
        print(f"   pronto em {formatar(duracao)}", flush=True)

    medias = tempos_medios(modo, saida)
    print("\nTempo de cada etapa (desta vez / média nesta máquina):")
    for nome, duracao in feitas:
        print(f"   {nome:<12} {formatar(duracao):>9} / {formatar(medias.get(nome))}")
    print(f"   {'total':<12} {formatar(sum(d for _, d in feitas)):>9}")
    print(f"\nTudo pronto. Resultados em {saida}/.")
    if abre:
        for alvo in para_abrir(saida):
            abrir(alvo)


if __name__ == "__main__":
    main()
