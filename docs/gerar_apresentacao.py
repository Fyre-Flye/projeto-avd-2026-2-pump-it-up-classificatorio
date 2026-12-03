"""Gera a apresentacao em PDF widescreen 16:9 (docs/APRESENTACAO_AVD_G6.pdf).

# [IA] Gemini / Claude Code – script auxiliar de diagramacao editorial offline em PDF 16:9 (tipografia Montserrat e identidade visual Secao 2.1)
# Alinhada integralmente ao relatorio.pdf, a Parte Especifica (Pump it Up) e a Parte Comum (Wine Quality, UCI 186).

Regra de diagramacao: um grafico por slide, em tamanho grande, com no maximo 3 destaques curtos ao lado.
O detalhe de cada slide fica na fala (docs/ROTEIRO_APRESENTACAO.md), nao no slide.

Execucao, a partir da raiz do repositorio:
    python docs/gerar_apresentacao.py
"""

import io
from pathlib import Path
# Biblioteca auxiliar usada apenas para diagramacao offline HTML -> PDF (nao usada na analise nem no dashboard).
import pymupdf


ROOT = Path(__file__).resolve().parent.parent
OUT_ESP = ROOT / "out" / "parte_especifica"
OUT_COM = ROOT / "out" / "parte_comum" / "wine_quality"
DESTINO_PDF = ROOT / "docs" / "APRESENTACAO_AVD_G6.pdf"
WIN_FONTS = Path(r"C:\Windows\Fonts")
DIR_FONTES = ROOT / "src" / "parte_especifica" / "static" / "fonts"
TEM_MONTSERRAT = all((DIR_FONTES / f"Montserrat-{p}.ttf").exists() for p in ("Regular", "Bold", "SemiBold", "Italic"))
TEM_CONSOLAS = (WIN_FONTS / "consola.ttf").exists()

SLIDE_W = 960.0
SLIDE_H = 540.0
MARGEM_X = 46.0
LARGURA_UTIL = SLIDE_W - 2 * MARGEM_X  # 868 pt
AZUL = (15 / 255, 98 / 255, 254 / 255)
CINZA_NOTA = (111 / 255, 111 / 255, 111 / 255)

SEC_COMUM = "Parte Comum · Wine Quality e K-Means"
SEC_ESP = "Parte Específica · Pump it Up (Tanzânia)"

FONT_FACES = ""
if TEM_MONTSERRAT:
    FONT_FACES += """
  @font-face { font-family: 'Montserrat'; src: url('src/parte_especifica/static/fonts/Montserrat-Regular.ttf'); font-weight: normal; font-style: normal; }
  @font-face { font-family: 'Montserrat'; src: url('src/parte_especifica/static/fonts/Montserrat-Bold.ttf'); font-weight: bold; font-style: normal; }
  @font-face { font-family: 'Montserrat'; src: url('src/parte_especifica/static/fonts/Montserrat-Italic.ttf'); font-weight: normal; font-style: italic; }
  @font-face { font-family: 'MontserratSB'; src: url('src/parte_especifica/static/fonts/Montserrat-SemiBold.ttf'); font-weight: normal; font-style: normal; }
  @font-face { font-family: 'MontserratSB'; src: url('src/parte_especifica/static/fonts/Montserrat-Bold.ttf'); font-weight: bold; font-style: normal; }
"""
if TEM_CONSOLAS:
    FONT_FACES += """
  @font-face { font-family: 'Consolas'; src: url('consola.ttf'); font-weight: normal; font-style: normal; }
"""

FAMILIA_SANS = "'Montserrat', Helvetica, Arial, sans-serif" if TEM_MONTSERRAT else "Helvetica, Arial, sans-serif"
FAMILIA_SB = "'MontserratSB', Helvetica, Arial, sans-serif" if TEM_MONTSERRAT else "Helvetica, Arial, sans-serif"
FAMILIA_MONO = "'Consolas', Courier, monospace" if TEM_CONSOLAS else "Courier, monospace"


CSS_BASE = f"""
<style>
  {FONT_FACES}
  body {{
    font-family: {FAMILIA_SANS};
    font-size: 13pt;
    color: #161616;
    line-height: 1.4;
    margin: 0;
    padding: 0;
  }}
  .slide-kicker {{
    font-family: {FAMILIA_SB};
    font-size: 9.6pt;
    color: #0F62FE;
    margin: 0 0 5pt 0;
  }}
  h1 {{
    font-size: 22pt;
    font-weight: bold;
    color: #000000;
    margin: 0;
    line-height: 1.18;
  }}
  h2 {{
    font-size: 13.4pt;
    font-weight: bold;
    color: #0F62FE;
    margin: 0 0 6pt 0;
  }}
  p {{ margin: 0 0 7pt 0; }}
  b {{ font-weight: bold; }}
  ul, ol {{ margin: 2pt 0 4pt 15pt; padding: 0; }}
  li {{ margin-bottom: 8pt; }}
  .corpo {{ margin-top: 16pt; }}
  .origem {{ font-size: 11.4pt; color: #393939; margin: 7pt 0 0 0; }}
  .origem b {{ color: #0F62FE; }}
  table.layout {{ width: 100%; border-collapse: collapse; border: none; }}
  table.layout td {{ border: none; vertical-align: top; padding: 0; }}
  /* Destaque lateral: numero grande + frase curta, com filete azul (ou laranja no alerta) */
  table.tk {{ width: 100%; border-collapse: collapse; margin-bottom: 16pt; }}
  table.tk td.txt {{ padding: 2pt 0 2pt 12pt; border-left: 4pt solid #0F62FE; }}
  table.tk td.txt.alerta {{ border-left: 4pt solid #D55E00; }}
  .tk-n {{ font-size: 24pt; font-weight: bold; color: #0F62FE; line-height: 1.08; }}
  .tk-n.alerta {{ color: #D55E00; }}
  .tk-t {{ font-size: 11.2pt; color: #393939; line-height: 1.34; margin-top: 3pt; }}
  .legenda {{ font-size: 9.4pt; color: #6F6F6F; margin-top: 5pt; line-height: 1.32; }}
  .banner-azul {{
    background-color: #0F62FE;
    color: #FFFFFF;
    padding: 14pt 18pt;
    font-size: 14pt;
    line-height: 1.42;
  }}
  .box-azul {{ background-color: #EAF2FF; padding: 13pt 15pt; }}
  .box-azul .titulo, .card .titulo {{ color: #0F62FE; font-weight: bold; font-size: 12pt; margin-bottom: 4pt; }}
  .card {{ background-color: #F4F7FB; padding: 14pt 16pt; font-size: 12.6pt; line-height: 1.4; }}
  .ordem {{ font-size: 22pt; font-weight: bold; color: #0F62FE; line-height: 1; }}
  .celtxt {{ font-size: 14.4pt; line-height: 1.42; color: #161616; }}
  table.layout td.cel {{ background-color: #F4F7FB; padding: 15pt 17pt; font-size: 13pt; line-height: 1.42; }}
  table.layout td.cel .titulo {{ color: #0F62FE; font-weight: bold; font-size: 15.4pt; margin-bottom: 5pt; }}
  table.layout td.cel.azul {{ background-color: #EAF2FF; }}
  .kpi {{ background-color: #EAF2FF; padding: 15pt 16pt; }}
  .kpi.forte {{ background-color: #0F62FE; }}
  .kpi.alerta {{ background-color: #D55E00; }}
  .kpi-n {{ font-size: 30pt; font-weight: bold; color: #0F62FE; line-height: 1.05; }}
  .kpi-t {{ font-size: 11.6pt; color: #393939; margin-top: 4pt; line-height: 1.32; }}
  .kpi.forte .kpi-n, .kpi.forte .kpi-t, .kpi.alerta .kpi-n, .kpi.alerta .kpi-t {{ color: #FFFFFF; }}
  table.dados {{ width: 100%; border-collapse: collapse; font-size: 13.4pt; }}
  table.dados th {{ background-color: #0F62FE; color: #FFFFFF; padding: 10pt 12pt; text-align: left; border: none; font-weight: bold; }}
  table.dados td {{ padding: 11pt 12pt; border: none; border-bottom: 0.8pt solid #E0E0E0; }}
  table.dados tr.destaque td {{ background-color: #EAF2FF; }}
  table.dados td.chave {{ color: #0F62FE; font-weight: bold; }}
  table.dados td.num, table.dados th.num {{ text-align: right; }}
  code {{ font-family: {FAMILIA_MONO}; font-size: 0.9em; color: #0043CE; }}
  .banner-azul code, .kpi.forte code {{ color: #FFFFFF; }}
</style>
"""

CSS_AZUL = f"""
<style>
  {FONT_FACES}
  body {{ font-family: {FAMILIA_SANS}; color: #FFFFFF; margin: 0; }}
  .kicker {{ font-family: {FAMILIA_SB}; font-size: 11pt; color: #FFFFFF; margin: 0 0 16pt 0; }}
  h1 {{ font-size: 40pt; font-weight: bold; color: #FFFFFF; line-height: 1.1; margin: 0 0 18pt 0; }}
  .sub {{ font-size: 15pt; color: #FFFFFF; line-height: 1.5; margin: 0 0 48pt 0; }}
  .meta {{ font-size: 10.8pt; color: #FFFFFF; line-height: 1.6; }}
  .parte {{ font-family: {FAMILIA_SB}; font-size: 13pt; color: #FFFFFF; margin: 0 0 10pt 0; }}
  .quem {{ font-size: 12pt; color: #FFFFFF; margin-top: 30pt; }}
  b {{ font-weight: bold; }}
</style>
"""


def criar_archive() -> pymupdf.Archive:
    arch = pymupdf.Archive()
    arch.add(str(ROOT))
    if TEM_CONSOLAS:
        arch.add(str(WIN_FONTS))
    return arch


def img(caminho: Path, max_w: float, max_h: float) -> str:
    """Imagem no maior tamanho que cabe em max_w x max_h, sem distorcer a proporcao."""
    if not caminho.exists():
        return '<div class="box-azul"><div class="titulo">Imagem pendente</div>Arquivo não encontrado: ' + caminho.name + "</div>"
    pix = pymupdf.Pixmap(str(caminho))
    esc = min(max_w / pix.width, max_h / pix.height)
    rel = caminho.relative_to(ROOT).as_posix()
    return f'<img src="{rel}" style="width:{pix.width * esc:.0f}pt; height:{pix.height * esc:.0f}pt;"/>'


def tk(numero: str, texto: str, alerta: bool = False) -> str:
    """Destaque lateral: numero grande e frase curta."""
    a = " alerta" if alerta else ""
    return (
        f'<table class="tk"><tr><td class="txt{a}">'
        f'<div class="tk-n{a}">{numero}</div><div class="tk-t">{texto}</div></td></tr></table>'
    )


def kpi(numero: str, texto: str, estilo: str = "") -> str:
    return f'<div class="kpi {estilo}"><div class="kpi-n">{numero}</div><div class="kpi-t">{texto}</div></div>'


def grade(celulas: list[str], colunas: int, gap: float = 14.0) -> str:
    """Grade de cartoes com larguras em pt (o MuPDF ignora % em celulas)."""
    larg = (LARGURA_UTIL - gap * (colunas - 1)) / colunas
    linhas = []
    for i in range(0, len(celulas), colunas):
        tds = []
        for j, c in enumerate(celulas[i:i + colunas]):
            pad_r = gap if j < colunas - 1 else 0
            tds.append(f'<td style="width:{larg:.0f}pt; padding:0 {pad_r:.0f}pt {gap:.0f}pt 0;">{c}</td>')
        linhas.append("<tr>" + "".join(tds) + "</tr>")
    return '<table class="layout">' + "".join(linhas) + "</table>"


def cartoes(celulas: list[str], colunas: int, gap: float = 14.0, classe: str = "cel") -> str:
    """Cartoes com fundo no proprio td: todos da mesma linha ficam com a mesma altura.
    O espaco entre eles e uma borda branca (o MuPDF nao suporta border-spacing)."""
    meio = gap / 2
    larg = (LARGURA_UTIL + gap) / colunas - gap - 34  # 34 = padding horizontal do td.cel
    linhas = []
    for i in range(0, len(celulas), colunas):
        tds = "".join(
            f'<td class="{classe}" style="width:{larg:.0f}pt; border:{meio:.0f}pt solid #FFFFFF;"><div class="celtxt">{c}</div></td>'
            for c in celulas[i:i + colunas]
        )
        linhas.append("<tr>" + tds + "</tr>")
    return f'<table class="layout" style="margin:-{meio:.0f}pt;">' + "".join(linhas) + "</table>"


def fig_lado(figura: str, lado: str, larg_fig: float, legenda: str = "", gap: float = 26.0) -> str:
    """Grafico grande a esquerda e coluna estreita de destaques a direita."""
    larg_lado = LARGURA_UTIL - larg_fig - gap
    leg = f'<div class="legenda">{legenda}</div>' if legenda else ""
    return (
        '<table class="layout"><tr>'
        f'<td style="width:{larg_fig - 0:.0f}pt; padding-right:{gap:.0f}pt;">{figura}{leg}</td>'
        f'<td style="width:{larg_lado:.0f}pt; padding-top:6pt;">{lado}</td>'
        "</tr></table>"
    )


def _doc(conteudo: str) -> str:
    return f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"/>{CSS_BASE}</head><body>{conteudo}</body></html>'


def pagina(kicker: str, titulo: str, corpo: str, origem: str = "") -> tuple[str, str]:
    """Devolve (cabecalho, corpo) em HTMLs separados: o corpo e posicionado depois, na altura que sobra."""
    o = f'<p class="origem">{origem}</p>' if origem else ""
    return _doc(f'<div class="slide-kicker">{kicker}</div><h1>{titulo}</h1>{o}'), _doc(corpo)


def pagina_azul(corpo: str) -> str:
    return f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"/>{CSS_AZUL}</head><body>{corpo}</body></html>'


def montar_slides() -> list[tuple]:
    """Retorna lista de (tipo, html, secao). tipo in {'azul', 'conteudo'}."""
    S: list[tuple[str, str, str]] = []

    def add(html, secao: str = "", tipo: str = "conteudo"):
        S.append((tipo, html, secao))

    # ==================================================================
    # CAPA
    # ==================================================================
    add(pagina_azul("""
      <div class="kicker">Avaliação II (AV2) · AVD 2026.2 · Grupo 06</div>
      <h1>Agrupamento, EDA e<br/>Dashboard Interativo</h1>
      <div class="sub">
        <b>Parte Comum:</b> Qualidade de Vinhos e K-Means (Wine Quality, UCI 186)<br/>
        <b>Parte Específica:</b> Pontos d'Água da Tanzânia (Pump it Up, DrivenData)
      </div>
      <div class="meta">
        <b>Integrantes:</b> Gustavo Henrique Cruz de Oliveira · Arthur de Assis Borges · João Vitor do Sacramento Bezerra da Cunha<br/>
        <b>Instituição:</b> CESAR School · <b>Professora:</b> Maira Lira · <b>Apresentação:</b> 03/12/2026
      </div>"""), tipo="azul")

    # ==================================================================
    # PARTE COMUM
    # ==================================================================
    add(pagina_azul("""
      <div class="parte">Parte 1</div>
      <h1>Parte Comum:<br/>Qualidade de Vinhos e K-Means</h1>
      <div class="sub">Wine Quality combinado (UCI 186): EDA, escolha de k, duas passadas do K-Means<br/>e comparação dos clusters com as notas reais.</div>
      <div class="quem">Apresentam: <b>Arthur de Assis Borges</b> e <b>João Vitor do Sacramento Bezerra da Cunha</b></div>"""), tipo="azul")

    add(pagina(
        "Parte Comum · O Dataset", "6.497 Vinhos, e 3 em Cada 4 Têm Nota 5 ou 6",
        fig_lado(
            img(OUT_COM / "distribuicao_quality.png", 600, 400),
            tk("6.497", "vinhos portugueses: 4.898 brancos e 1.599 tintos")
            + tk("13 colunas", "11 físico-químicas, <code>wine_type</code> e a nota <code>quality</code> (3 a 9)")
            + tk("76,6%", "das notas são 5 (32,9%) ou 6 (43,7%); a nota 9 tem só 5 vinhos", alerta=True),
            600,
        ),
    ), SEC_COMUM)

    add(pagina(
        "Parte Comum · EDA: Faltantes e Outliers", "Nenhum Faltante; Outliers Reais Foram Mantidos",
        fig_lado(
            img(OUT_COM / "box_citric_acid.png", 600, 330),
            tk("0 nulos", "nas 13 colunas")
            + tk("151 zeros", "em <code>citric acid</code>: medições válidas, não faltantes")
            + tk("1.177", "duplicatas (18,12%) mantidas: vinhos diferentes podem ter a mesma medição"),
            600,
            "Outliers pelo IQR, todos mantidos: citric acid 7,83%, volatile acidity 5,80%, fixed acidity 5,49%.",
        ),
    ), SEC_COMUM)

    add(pagina(
        "Parte Comum · EDA Relacional e Padronização", "Álcool Sobe com a Nota, e as Escalas Exigem Padronizar",
        fig_lado(
            img(OUT_COM / "relacao_alcohol.png", 590, 390),
            tk("+0,44", "correlação de <code>alcohol</code> com a nota")
            + tk("−0,31 · −0,27", "<code>density</code> e <code>volatile acidity</code> caem com a nota")
            + '<div class="box-azul"><div class="titulo">StandardScaler obrigatório</div>'
              'Sem padronizar, <code>total sulfur dioxide</code> dominaria <code>density</code> e <code>chlorides</code> '
              'na distância euclidiana. <code>quality</code> fica fora do treino.</div>',
            590,
        ),
    ), SEC_COMUM)

    add(pagina(
        "Parte Comum · Escolha de k", "Duas Escolhas de k: o Cotovelo (k = 3) e as 7 Notas (k = 7)",
        fig_lado(
            img(OUT_COM / "metodo_cotovelo.png", 620, 400),
            tk("k = 3", "Passada 1: cotovelo da inércia (−18,7% de k = 2 para k = 3)")
            + tk("k = 7", "Passada 2: fixo, um cluster para cada nota real (3 a 9)", alerta=True),
            620,
        ),
    ), SEC_COMUM)

    add(pagina(
        "Parte Comum · Passada 1 (k = 3, livre)", "Passada 1: Três Grupos Físico-Químicos",
        fig_lado(
            img(OUT_COM / "clusters_livre.png", 580, 390),
            tk("45.875,7", "inércia")
            + tk("0,252", "Silhouette")
            + tk("1,420", "Davies-Bouldin"),
            580,
            "Clusters projetados em PCA 2D (52,8% da variância).",
        ),
    ), SEC_COMUM)

    add(pagina(
        "Parte Comum · Passada 2 (k = 7, fixo)", "Passada 2: Sete Grupos, Mais Sobrepostos",
        fig_lado(
            img(OUT_COM / "clusters_fixo.png", 580, 390),
            tk("34.418,2", "inércia (menor que na Passada 1)")
            + tk("0,182", "Silhouette (pior)", alerta=True)
            + tk("1,598", "Davies-Bouldin (pior)", alerta=True),
            580,
            "Mesma projeção PCA 2D da Passada 1.",
        ),
    ), SEC_COMUM)

    add(pagina(
        "Parte Comum · Mapeamento Cluster → Nota", "Cada Cluster Recebe a Nota Mais Frequente Entre Seus Vinhos",
        '<div class="banner-azul"><b>Regra da classe majoritária:</b> o K-Means não vê <code>quality</code>. Depois do agrupamento, '
        'cada cluster recebe a nota real mais frequente entre os seus vinhos. Com esse rótulo montamos a matriz de confusão '
        'e calculamos coincidência, precisão e recall por nota.</div>'
        '<table class="dados" style="margin-top:16pt;">'
        '<thead><tr><th>Passada</th><th>Clusters → nota 5</th><th>Clusters → nota 6</th><th>Notas 3, 4, 7, 8 e 9</th></tr></thead>'
        '<tbody>'
        '<tr><td class="chave">Passada 1 (k = 3)</td><td>2</td><td>0 e 1</td><td>nenhum cluster</td></tr>'
        '<tr class="destaque"><td class="chave">Passada 2 (k = 7)</td><td>0, 1 e 5</td><td>2, 3, 4 e 6</td><td>nenhum cluster</td></tr>'
        '</tbody></table>'
        '<p style="margin-top:16pt;">As notas 5 e 6 somam 76,6% dos vinhos e são maioria em todos os clusters. As outras notas nunca '
        'viram rótulo, por isso ficam com precisão e recall de 0,0% (<code>zero_division=0</code>).</p>',
    ), SEC_COMUM)

    add(pagina(
        "Parte Comum · Avaliação da Passada 1", "Passada 1: 44,47% de Coincidência com a Nota Real",
        fig_lado(
            img(OUT_COM / "matriz_confusao_livre.png", 470, 400),
            tk("44,47%", "coincidência (não é acerto de um modelo preditivo)")
            + tk("13,37%", "Macro F1")
            + tk("42,87% / 31,90%", "nota 5: precisão / recall")
            + tk("44,99% / 77,82%", "nota 6: precisão / recall"),
            470,
        ),
    ), SEC_COMUM)

    add(pagina(
        "Parte Comum · Avaliação da Passada 2", "Passada 2: 45,67%, Só 1,2 Ponto a Mais",
        fig_lado(
            img(OUT_COM / "matriz_confusao_fixo.png", 470, 400),
            tk("45,67%", "coincidência (+1,20 pp)")
            + tk("14,69%", "Macro F1")
            + tk("46,74% / 53,32%", "nota 5: precisão / recall")
            + tk("45,02% / 64,42%", "nota 6: precisão / recall"),
            470,
        ),
    ), SEC_COMUM)

    add(pagina(
        "Parte Comum · Discussão Crítica (1 de 2)", "k = 3 Forma Grupos Mais Coerentes que k = 7",
        '<table class="dados">'
        '<thead><tr><th>Métrica</th><th class="num">Passada 1 (k = 3)</th><th class="num">Passada 2 (k = 7)</th></tr></thead>'
        '<tbody>'
        '<tr><td class="chave">Silhouette (maior é melhor)</td><td class="num"><b>0,252</b></td><td class="num">0,182</td></tr>'
        '<tr><td class="chave">Davies-Bouldin (menor é melhor)</td><td class="num"><b>1,420</b></td><td class="num">1,598</td></tr>'
        '<tr><td class="chave">Inércia</td><td class="num">45.875,7</td><td class="num">34.418,2</td></tr>'
        '<tr><td class="chave">Coincidência com a nota</td><td class="num">44,47%</td><td class="num"><b>45,67%</b></td></tr>'
        '<tr><td class="chave">Macro F1</td><td class="num">13,37%</td><td class="num"><b>14,69%</b></td></tr>'
        '</tbody></table>'
        '<div class="banner-azul" style="margin-top:18pt;">Forçar k = 7 piora a coesão dos grupos e ganha só <b>+1,20 pp</b> de '
        'coincidência, pouco acima da frequência da nota 6 sozinha (<b>43,65%</b>).</div>',
    ), SEC_COMUM)

    add(pagina(
        "Parte Comum · Discussão Crítica (2 de 2)", "7 Notas Sensoriais Não Formam 7 Grupos no Espaço Químico",
        cartoes([
            '<div><div class="titulo">Notas ordinais e desbalanceadas</div>'
            'As notas 5 e 6 concentram 76,6% dos vinhos e têm perfis físico-químicos muito próximos entre notas vizinhas.</div>',
            '<div><div class="titulo">Efeito do tipo de vinho</div>'
            'Incluir <code>wine_type_red</code> puxa os centroides para separar tinto de branco, mais do que separar notas.</div>',
        ], 2, gap=18)
        + '<div class="banner-azul" style="margin-top:22pt; font-size:16pt; padding:18pt 22pt;"><b>Conclusão:</b> o K-Means encontra perfis '
          'físico-químicos naturais, mas não substitui um classificador supervisionado para distinguir notas finas como 5, 6 e 7.</div>',
    ), SEC_COMUM)

    # ==================================================================
    # PARTE ESPECIFICA
    # ==================================================================
    add(pagina_azul("""
      <div class="parte">Parte 2</div>
      <h1>Parte Específica:<br/>Pontos d'Água da Tanzânia</h1>
      <div class="sub">Pump it Up (DrivenData): EDA, storytelling, classificador supervisionado<br/>e dashboard interativo em Streamlit.</div>
      <div class="quem">Apresenta: <b>Gustavo Henrique Cruz de Oliveira</b></div>"""), tipo="azul")

    add(pagina(
        "Parte Específica · Problema e Pergunta", "Quais Pontos d'Água Falham, e Dá para Prever Quais?",
        '<div class="box-azul"><div class="titulo">Pergunta de pesquisa</div>'
        '<span style="font-size:14pt; color:#000000;">"Quais características de um ponto d\'água se associam ao seu estado '
        'operacional (funcional, precisando de reparo ou não funcional) e em que medida esses atributos permitem '
        'classificar/identificar corretamente bombas com necessidade de manutenção ou inoperantes?"</span></div>'
        '<p style="margin:16pt 0 16pt 0;"><b>Público-alvo:</b> gestores do Ministério de Águas da Tanzânia, que priorizam '
        'manutenção preventiva e alocam equipes em campo.</p>'
        + grade([
            kpi("59.333", "pontos d'água na base limpa"),
            kpi("45,7%", "inoperantes (38,4%) ou precisando de reparo (7,3%)", "alerta"),
            kpi("21", "regiões administrativas"),
        ], 3),
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · O Dataset", "Pump it Up: 59.400 Registros e 41 Colunas",
        grade([
            kpi("59.400", "linhas na base bruta"),
            kpi("41", "colunas: 40 atributos e o alvo <code>status_group</code>"),
            kpi("3 classes", "functional 54,3% · non functional 38,4% · needs repair 7,3%", "alerta"),
            kpi("99,95%", "dos registros entre 2011 e 2013"),
        ], 4, gap=12)
        + '<ul style="margin-top:6pt;">'
          '<li><b>Fonte:</b> competição <i>Pump it Up</i> (DrivenData), com dados da Taarifa e do Ministério da Água da Tanzânia.</li>'
          '<li><b>Tipos misturados:</b> numéricas (altitude, população, ano de construção), categóricas simples e categóricas '
          'com milhares de valores (<code>wpt_name</code> com cerca de 37 mil, <code>subvillage</code> com cerca de 19 mil).</li>'
          '<li><b>A Parte 2 usa classificação supervisionada</b> (Árvore de Decisão e Random Forest), não agrupamento.</li>'
          '</ul>',
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · Dificuldades com o Dataset", "O Que Tornou Esta Base Difícil",
        cartoes([
            '<div><div class="ordem">1</div><div class="titulo" style="margin-top:6pt;">Zeros que escondem faltantes</div>'
            '<code>population</code> (36,0%), <code>construction_year</code> (34,9%) e <code>gps_height</code> (34,4%) '
            'têm zeros que não são medidas, concentrados em 6 regiões.</div>',
            '<div><div class="ordem">2</div><div class="titulo" style="margin-top:6pt;">Nomes sem padrão</div>O mesmo instalador '
            'escrito de várias formas; <code>strip().lower()</code> só reduziu <code>installer</code> (2.145 → 1.935) e '
            '<code>scheme_name</code> (2.695 → 2.576).</div>',
            '<div><div class="ordem">3</div><div class="titulo" style="margin-top:6pt;">Colunas redundantes</div>'
            '<code>recorded_by</code> tem um único valor; <code>region_code</code> não bate com <code>region</code> '
            '(7 regiões com mais de um código). Ficamos com as versões generalizadas.</div>',
            '<div><div class="ordem">4</div><div class="titulo" style="margin-top:6pt;">Registros inconsistentes</div>'
            '36 linhas duplicadas ignorando o <code>id</code> e 9 idades negativas, todas nos 31 registros de 2002 e 2004.</div>',
            '<div><div class="ordem">5</div><div class="titulo" style="margin-top:6pt;">Alta cardinalidade</div>'
            '<code>lga</code>, <code>ward</code>, <code>funder</code> e <code>installer</code> inviabilizam o One-Hot; '
            'usamos Target Encoding ajustado só no treino.</div>',
            '<div><div class="ordem">6</div><div class="titulo" style="margin-top:6pt;">Classe rara</div>'
            '<code>functional needs repair</code> é só 7,3% da base, e é justamente a classe mais difícil de acertar.</div>',
        ], 3, gap=14),
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · EDA: Valores Faltantes", "Os Faltantes se Concentram em 6 Regiões (MAR)",
        fig_lado(
            img(OUT_ESP / "02_ausencia_por_regiao.png", 460, 400),
            tk("88,6% a 100%", "de zeros em <code>construction_year</code> em Dodoma, Kagera, Mbeya, Tabora, Shinyanga e Mwanza", alerta=True)
            + tk("&lt; 7,3%", "nas outras 15 regiões")
            + tk("0,91 a 0,93", "coocorrência dos zeros entre <code>population</code>, <code>construction_year</code> e <code>gps_height</code>")
            + '<p style="font-size:11.4pt; color:#393939;">A ausência depende de uma variável observada (<code>region</code>): '
              'mecanismo MAR (Aula 09), e não MCAR.</p>',
            460,
        ),
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · EDA: Tratamento dos Faltantes", "Imputar, Não Apagar: Mediana em Cascata",
        '<div class="banner-azul" style="margin-bottom:16pt;">Apagar esses registros cortaria cerca de 1/3 da base e quase 100% '
        'de 6 regiões inteiras, criando um viés pesado.</div>'
        + cartoes([
            '<div><div class="ordem">1</div><div class="titulo" style="margin-top:6pt;">Zeros viram NaN</div>'
            'E cada coluna ganha uma flag <code>ausente_*</code>, que guarda onde o valor era real.</div>',
            '<div><div class="ordem">2</div><div class="titulo" style="margin-top:6pt;">Mediana em cascata</div>'
            '<code>lga</code> → <code>region</code> → <code>basin</code>. 4 regiões não têm nenhum ano válido; as 9 bacias têm '
            'pelo menos 988 valores válidos.</div>',
            '<div><div class="ordem">3</div><div class="titulo" style="margin-top:6pt;">Categóricas vazias</div>'
            '<code>funder</code>, <code>installer</code>, <code>scheme_management</code>, <code>permit</code> e '
            '<code>public_meeting</code> viram "desconhecido".</div>',
        ], 3, gap=16),
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · EDA: Outliers", "Erros de Domínio Saem; Extremos Plausíveis Ficam",
        '<div style="text-align:center;">' + img(OUT_ESP / "05_boxplots_outliers_1.png", 720, 240) + "</div>"
        + '<div class="legenda" style="text-align:center; margin-bottom:12pt;">Boxplots das quantitativas na base bruta (critério IQR).</div>'
        + cartoes([
            '<div><div class="titulo">Removidos</div>36 duplicadas e as 31 linhas de 2002/2004, '
            'que levam junto as 9 idades negativas.</div>',
            '<div><div class="titulo">Corrigidos</div>1.496 altitudes negativas no litoral '
            '(mediana −18 m) viram 0 depois da imputação.</div>',
            '<div><div class="titulo">Mantidos</div><code>amount_tsh</code> (18,8% pelo IQR) e '
            '<code>population</code> (7,4%): plausíveis, e árvores são robustas a outliers.</div>',
        ], 3, gap=14),
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · Exploratória 1", "Quase Metade dos Pontos d'Água Não Funciona Bem",
        fig_lado(
            img(OUT_ESP / "07_expl_01_distribuicao_status.png", 620, 390),
            tk("45,7%", "inoperantes ou precisando de reparo", alerta=True)
            + tk("7,3%", "<code>functional needs repair</code> (4.313 pontos): exige precisão, recall e F1 por classe"),
            620,
            "Base limpa, n = 59.333.",
        ),
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · Exploratória 2", "Sem Água, Quase Tudo Falha; Sem Pagamento, Falha Mais",
        fig_lado(
            img(OUT_ESP / "07_expl_02_status_por_categoria.png", 590, 405),
            tk("97%", "de falha nos pontos secos (<code>dry</code>)", alerta=True)
            + tk("48% vs. 18%", "inoperância em <code>never pay</code> (42,7% da rede) contra pagamento anual"),
            590,
        ),
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · Exploratória 3", "A Falha Muda Muito de Região para Região",
        fig_lado(
            img(OUT_ESP / "07_expl_03_contraste_regional_mapa.png", 620, 405),
            tk("19,5% · 26,3%", "Iringa e Arusha: menor inoperância")
            + tk("64,2% · 62,4%", "Lindi e Mtwara: mais da metade parada", alerta=True)
            + tk("54,4%", "Tabora", alerta=True),
            620,
        ),
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · Exploratória 4", "Com Água Suficiente, a Tecnologia Ainda Faz Diferença",
        fig_lado(
            img(OUT_ESP / "07_expl_04_heatmap_quantity_extraction.png", 630, 405),
            tk("90% a 100%", "de falha em quase todas as tecnologias quando o ponto está seco", alerta=True)
            + '<div class="box-azul"><div class="titulo">Ponte para a Explanatória 1</div>Na coluna <code>enough</code>, '
              'a falha muda muito conforme a tecnologia de extração.</div>',
            630,
        ),
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · Storytelling", "Big Idea",
        '<div class="banner-azul" style="font-size:19pt; line-height:1.45; padding:22pt 26pt;">'
        'Os pontos d\'água da Tanzânia falham principalmente quando há escassez de água, quando são mais antigos ou quando '
        'usam tecnologias motorizadas em vez de sistemas mais simples (como gravidade e bombas manuais), que se mantêm mais '
        'funcionais mesmo quando há água disponível.</div>'
        '<p style="margin:16pt 0 10pt 0; color:#393939;"><b>Público:</b> gestores do Ministério de Águas. Cada parte da '
        'mensagem tem uma origem na exploração:</p>'
        + cartoes([
            '<div><div class="titulo">Escassez de água</div>Exploratórias 2 e 4: pontos secos falham 90% a 100%.</div>',
            '<div><div class="titulo">Idade</div>Explanatória 2A, a partir dos boxplots por classe da EDA.</div>',
            '<div><div class="titulo">Tecnologia</div>Explanatória 1, a partir da Exploratória 4.</div>',
        ], 3, gap=14),
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · Explanatória 1", "Mesmo com Água Suficiente, Bombas Motorizadas Falham 2,5x Mais",
        fig_lado(
            img(OUT_ESP / "08_explan_01_tecnologia_com_agua.png", 650, 370),
            tk("45,9%", "<code>motorpump</code> inoperantes (n = 1.539), +27,4 pp acima de <code>gravity</code>", alerta=True)
            + tk("18,4% · 23,5%", "<code>gravity</code> e <code>handpump</code>")
            + '<p style="font-size:10.6pt; color:#6F6F6F;">Ressalva: <code>wind-powered</code> (44,1%) tem n = 59.</p>',
            650,
        ),
        origem='<b>Nasce da Exploratória 4</b> (heatmap <code>quantity</code> × <code>extraction_type_class</code>): '
               'recorte só da coluna <code>enough</code>.',
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · Explanatória 2A", "Bombas com Mais de 30 Anos Falham 60,8%; as Novas, 23,9%",
        fig_lado(
            img(OUT_ESP / "08_explan_02a_idade_vs_falha.png", 650, 370),
            tk("18 vs. 9 anos", "mediana de idade das inoperantes contra as funcionais", alerta=True)
            + tk("38.674", "pontos com ano real (sem os 34,8% imputados por MAR)")
            + '<p style="font-size:11.2pt; color:#393939;"><b>Ação:</b> vistorias preventivas acima de 20 anos.</p>',
            650,
        ),
        origem='<b>Nasce da análise relacional da EDA</b> (boxplots das quantitativas por classe): a idade separou as 3 classes '
               '(9, 14 e 18 anos); a população, não (150 nas duas).',
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · Explanatória 2B", "Random Forest Acerta 80,6%, mas Erra Muito no Reparo",
        '<div style="text-align:center;">' + img(OUT_ESP / "08_explan_02b_classificador_metricas.png", 868, 365) + "</div>",
        origem='<b>Nasce da Exploratória 1</b>: com só 7,3% em <code>needs repair</code>, a acurácia sozinha esconderia erros, '
               'então avaliamos precisão e recall por classe.',
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · Classificador", "Random Forest Supera a Árvore, mas o Reparo Segue Difícil",
        grade([
            kpi("80,58%", "acurácia do Random Forest no teste (n = 11.867)", "forte"),
            kpi("67,64%", "Macro F1 do Random Forest"),
            kpi("27,0%", "recall em <code>functional needs repair</code>", "alerta"),
        ], 3, gap=14)
        + '<table class="dados" style="margin-top:4pt;">'
          '<thead><tr><th>Modelo (split 80/20 estratificado)</th><th class="num">Acurácia</th><th class="num">Macro F1</th>'
          '<th class="num">Recall functional</th><th class="num">Recall needs repair</th></tr></thead>'
          '<tbody>'
          '<tr><td class="chave">Árvore de Decisão (<code>max_depth=15</code>)</td><td class="num">75,33%</td><td class="num">62,82%</td>'
          '<td class="num">85,28%</td><td class="num">26,88%</td></tr>'
          '<tr class="destaque"><td class="chave">Random Forest (200 árvores)</td><td class="num"><b>80,58%</b></td>'
          '<td class="num"><b>67,64%</b></td><td class="num"><b>91,02%</b></td><td class="num"><b>27,00%</b></td></tr>'
          '</tbody></table>'
          '<p style="margin-top:12pt; font-size:11.4pt; color:#393939;">Encoding (Target + One-Hot) e imputação dentro do '
          '<code>Pipeline</code>, ajustados só no treino: sem data leakage. A Árvore fica como baseline auditável.</p>',
    ), SEC_ESP)

    add(pagina(
        "Parte Específica · Dashboard Streamlit", "Demonstração do Dashboard",
        '<p style="color:#525252; font-size:11pt; margin-bottom:14pt;">Comando: <code>streamlit run src/parte_especifica/dashboard.py</code></p>'
        + cartoes([
            '<div><div class="ordem">1</div><div class="titulo" style="margin-top:6pt;">Filtros e KPIs</div>'
            'Filtrar <code>Lindi</code> e <code>enough</code> e ver KPIs e gráficos recalcularem.</div>',
            '<div><div class="ordem">2</div><div class="titulo" style="margin-top:6pt;">Exploração</div>'
            'Comparador de 2 regiões (Iringa vs. Lindi) e heatmap livre de 2 variáveis.</div>',
            '<div><div class="ordem">3</div><div class="titulo" style="margin-top:6pt;">Classificador</div>'
            'Sortear bombas reais e abrir a trilha <code>decision_path</code> da Árvore.</div>',
            '<div><div class="ordem">4</div><div class="titulo" style="margin-top:6pt;">Parte Comum</div>'
            'Animação da Passada 1 para a Passada 2 do K-Means em PCA 2D.</div>',
        ], 2, gap=16),
    ), SEC_ESP)

    add(pagina(
        "Fechamento · Grupo 06", "Conclusões",
        cartoes([
            '<div><div class="titulo">Pump it Up</div>Escassez de água, bombas com mais de '
            '20 anos e tecnologias motorizadas concentram as falhas. O Random Forest (80,6%) apoia a triagem em escala; a Árvore '
            '(75,3%) permite auditar as regras.</div>',
            '<div><div class="titulo">Dashboard</div>Junta o storytelling, a exploração livre '
            '(inclusive de quaisquer 2 variáveis), a auditoria do classificador e a transição animada do K-Means.</div>',
            '<div><div class="titulo">Wine Quality</div>Mostra o papel do '
            '<code>StandardScaler</code> e por que 7 notas sensoriais desbalanceadas não viram 7 clusters puros.</div>',
        ], 3, gap=16),
    ), SEC_ESP)

    add(pagina(
        "Fechamento · Grupo 06", "Limitações",
        '<ul style="font-size:15pt; line-height:1.45;">'
        '<li><b>MAR em 6 regiões:</b> 34,8% sem ano real, excluídos da análise de idade.</li>'
        '<li><b>Classe minoritária:</b> recall de 27,0% em <code>functional needs repair</code> pede inspeção preventiva complementar.</li>'
        '<li><b>Amostras e unidades:</b> cautela com <code>wind-powered</code> (n = 59) e com unidades não declaradas '
        '(<code>amount_tsh</code>, <code>gps_height</code>).</li>'
        '<li><b>Wine Quality:</b> 18,1% de duplicatas mantidas e efeito de <code>wine_type_red</code> nos centroides.</li>'
        '</ul>'
        '<div class="banner-azul" style="margin-top:20pt;"><b>Obrigado!</b> Repositório: '
        '<code>github.com/Fyre-Flye/projeto-avd-2026-2-pump-it-up-classificatorio</code></div>',
    ), SEC_ESP)

    return S


def gerar_apresentacao():
    slides = montar_slides()
    arch = criar_archive()
    mediabox = pymupdf.Rect(0, 0, SLIDE_W, SLIDE_H)
    bio = io.BytesIO()
    writer = pymupdf.DocumentWriter(bio)

    for idx, (tipo, html, _secao) in enumerate(slides, start=1):
        dev = writer.begin_page(mediabox)
        if tipo == "azul":
            story = pymupdf.Story(html=html, archive=arch)
            more, _ = story.place(pymupdf.Rect(64, 112, SLIDE_W - 64, SLIDE_H - 40))
            story.draw(dev)
        else:
            cab, corpo = html
            story = pymupdf.Story(html=cab, archive=arch)
            more, usado = story.place(pymupdf.Rect(MARGEM_X, 36, SLIDE_W - MARGEM_X, SLIDE_H - 34))
            usado = pymupdf.Rect(usado)
            story.draw(dev)
            area = pymupdf.Rect(MARGEM_X, usado.y1 + 16, SLIDE_W - MARGEM_X, SLIDE_H - 34)
            story = pymupdf.Story(html=corpo, archive=arch)
            more, usado = story.place(area)
            usado = pymupdf.Rect(usado)
            folga = area.y1 - usado.y1
            if not more and folga > 24:
                # Centraliza opticamente (40% da folga acima, 60% abaixo)
                story = pymupdf.Story(html=corpo, archive=arch)
                more, _ = story.place(pymupdf.Rect(area.x0, area.y0 + folga * 0.4, area.x1, area.y1))
            story.draw(dev)
        if more:
            print(f"[AVISO] Slide {idx} teve conteudo excedente; verifique o layout.")
        writer.end_page()

    writer.close()

    doc = pymupdf.open("pdf", bio.getvalue())
    total = len(doc)
    font_reg = str(DIR_FONTES / "Montserrat-Regular.ttf") if TEM_MONTSERRAT else None

    for idx, page in enumerate(doc):
        tipo, _html, secao = slides[idx]
        if TEM_MONTSERRAT:
            page.insert_font(fontname="mont_r", fontfile=font_reg)
            fn_r = "mont_r"
            largura = pymupdf.Font(fontfile=font_reg).text_length
        else:
            fn_r = "helv"
            largura = lambda txt, fontsize: pymupdf.get_text_length(txt, fontname="helv", fontsize=fontsize)

        if tipo == "azul":
            # Capa e aberturas de parte: fundo azul-principal inteiro (identidade da Secao 2.1)
            shape = page.new_shape()
            shape.draw_rect(mediabox)
            shape.finish(fill=AZUL, color=None)
            shape.commit(overlay=False)
            continue

        # Faixa azul fina no topo, comum a todos os slides de conteudo
        shape = page.new_shape()
        shape.draw_rect(pymupdf.Rect(0, 0, SLIDE_W, 5))
        shape.finish(fill=AZUL, color=None)
        shape.commit()

        # Rodape minimo: secao a esquerda e numero a direita, em cinza
        rodape = f"{secao}  ·  Projeto Final AVD 2026.2 · Grupo 6" if secao else "Projeto Final AVD 2026.2 · Grupo 6"
        page.insert_text((MARGEM_X, SLIDE_H - 16), rodape, fontsize=7.6, fontname=fn_r, color=CINZA_NOTA)
        num_txt = f"{idx + 1} / {total}"
        page.insert_text(
            (SLIDE_W - MARGEM_X - largura(num_txt, fontsize=7.6), SLIDE_H - 16),
            num_txt, fontsize=7.6, fontname=fn_r, color=CINZA_NOTA,
        )

    doc.save(str(DESTINO_PDF), garbage=4, deflate=True, deflate_images=True, clean=True)
    doc.close()
    print(f"Apresentacao gerada com sucesso: {DESTINO_PDF} ({total} slides, {DESTINO_PDF.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    gerar_apresentacao()
