"""Génère le support de soutenance PROJET-13 — détection d'anomalies de prix."""

from lxml import etree
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# ── Palette ───────────────────────────────────────────────────────────────
BLUE_DARK = RGBColor(0x1A, 0x52, 0x76)
BLUE_MED = RGBColor(0x2E, 0x86, 0xC1)
BLUE_LIGHT = RGBColor(0xD6, 0xEA, 0xF8)
GRAY_BG = RGBColor(0xF2, 0xF2, 0xF2)
GRAY_TEXT = RGBColor(0x88, 0x88, 0x88)
GREEN = RGBColor(0x1E, 0x8A, 0x44)
RED = RGBColor(0xC0, 0x39, 0x2B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x1C, 0x1C, 0x1C)
DIVIDER = RGBColor(0xE4, 0xE4, 0xE6)
FONT = "Aptos Display"

# ── Dimensions ────────────────────────────────────────────────────────────
SLIDE_W = 33.87
SLIDE_H = 19.05
MARGIN = 2.0
CONTENT_W = SLIDE_W - 2 * MARGIN

GAP = 0.4
CHART_W = CONTENT_W * 0.6 - GAP / 2 + 2.0
TEXT_W = CONTENT_W * 0.4 - GAP / 2 - 2.0
TEXT_L = MARGIN + CHART_W + GAP

TITLE_TOP = 0.6
TITLE_H1 = 1.7
TITLE_H2 = 3.1
LISERET_H = 0.08
BEFORE_LIS = 0.8
AFTER_LIS = 1.0

BAND_H = 2.0
CORNER_ADJ = 0.06


# ── Primitives ────────────────────────────────────────────────────────────
def _no_border(shape):
    sp = shape._element
    spPr = sp.find(qn("p:spPr"))
    if spPr is None:
        return
    ln = spPr.find(qn("a:ln"))
    if ln is None:
        ln = etree.SubElement(spPr, qn("a:ln"))
    for child in list(ln):
        ln.remove(child)
    etree.SubElement(ln, qn("a:noFill"))


def _shadow(shape):
    sp = shape._element
    spPr = sp.find(qn("p:spPr"))
    effect_lst = etree.SubElement(spPr, qn("a:effectLst"))
    outer_shdw = etree.SubElement(effect_lst, qn("a:outerShdw"))
    outer_shdw.set("blurRad", "90000")
    outer_shdw.set("dist", "38000")
    outer_shdw.set("dir", "2700000")
    outer_shdw.set("rotWithShape", "0")
    clr = etree.SubElement(outer_shdw, qn("a:srgbClr"))
    clr.set("val", "1A1A1A")
    alpha = etree.SubElement(clr, qn("a:alpha"))
    alpha.set("val", "32000")


def _rect(slide, left, top, width, height, fill_color, rounded=False, shadow=False):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(shape_type, Cm(left), Cm(top), Cm(width), Cm(height))
    if rounded:
        shape.adjustments[0] = CORNER_ADJ
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    _no_border(shape)
    if shadow:
        _shadow(shape)
    return shape


def _v_center(text_frame):
    body_pr = text_frame._txBody.find(qn("a:bodyPr"))
    body_pr.set("anchor", "ctr")


def _set_run(run, text, size, bold, color):
    run.text = text
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color


def _textbox(
    slide,
    text,
    left,
    top,
    width,
    height,
    size=18,
    bold=False,
    color=DARK,
    align=PP_ALIGN.LEFT,
    v_center=False,
):
    txb = slide.shapes.add_textbox(Cm(left), Cm(top), Cm(width), Cm(height))
    tf = txb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    if v_center:
        _v_center(tf)
    p = tf.paragraphs[0]
    p.alignment = align
    _set_run(p.add_run(), text, size, bold, color)
    return txb


def _picture_fit(slide, path, left, top, max_w, max_h):
    from PIL import Image

    img = Image.open(path)
    iw, ih = img.size
    ratio = iw / ih
    if ratio > max_w / max_h:
        w, h = max_w, max_w / ratio
    else:
        h, w = max_h, max_h * ratio
    slide.shapes.add_picture(
        path, Cm(left + (max_w - w) / 2), Cm(top + (max_h - h) / 2), Cm(w), Cm(h)
    )


# ── Composants ────────────────────────────────────────────────────────────
def _blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def _add_page_number(slide, n, is_cover=False):
    color = WHITE if is_cover else GRAY_TEXT
    _textbox(
        slide,
        str(n),
        SLIDE_W - 2.2,
        SLIDE_H - 1.1,
        1.8,
        0.8,
        size=12,
        color=color,
        align=PP_ALIGN.RIGHT,
    )


def _add_title(slide, text):
    title_h = TITLE_H2 if len(text) > 46 else TITLE_H1
    lis_top = TITLE_TOP + title_h + BEFORE_LIS
    ct = lis_top + LISERET_H + AFTER_LIS
    ch = SLIDE_H - ct - 1.0
    _rect(slide, 0, 0, 0.12, SLIDE_H, BLUE_MED)
    txb = slide.shapes.add_textbox(
        Cm(MARGIN), Cm(TITLE_TOP), Cm(CONTENT_W), Cm(title_h)
    )
    tf = txb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    _set_run(p.add_run(), text, 36, True, DARK)
    _rect(slide, MARGIN, lis_top, CONTENT_W, LISERET_H, BLUE_DARK)
    return ct, ch


def add_kpi_box(slide, value, label, left, top, width, height, value_color=BLUE_MED):
    _rect(slide, left, top, width, height, GRAY_BG, rounded=True, shadow=True)
    pad = 0.4
    txb = slide.shapes.add_textbox(
        Cm(left + pad),
        Cm(top + pad),
        Cm(width - 2 * pad),
        Cm(height - 2 * pad),
    )
    tf = txb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    _v_center(tf)
    p_val = tf.paragraphs[0]
    p_val.alignment = PP_ALIGN.CENTER
    _set_run(p_val.add_run(), value, 40, True, value_color)
    p_lbl = tf.add_paragraph()
    p_lbl.alignment = PP_ALIGN.CENTER
    p_lbl.space_before = Pt(6)
    _set_run(p_lbl.add_run(), label, 13, False, GRAY_TEXT)


def add_card(slide, title, desc, left, top, width, height):
    _rect(slide, left, top, width, height, GRAY_BG, rounded=True, shadow=True)
    pad = 0.6
    txb = slide.shapes.add_textbox(
        Cm(left + pad),
        Cm(top + pad),
        Cm(width - 2 * pad),
        Cm(height - 2 * pad),
    )
    tf = txb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p_title = tf.paragraphs[0]
    _set_run(p_title.add_run(), title, 16, True, BLUE_DARK)
    p_title.space_after = Pt(10)
    p_desc = tf.add_paragraph()
    _set_run(p_desc.add_run(), desc, 15, False, DARK)


def add_section_divider(prs, title, subtitle, page_num):
    slide = _blank(prs)
    _rect(slide, 0, 0, SLIDE_W, SLIDE_H, BLUE_DARK)
    _textbox(
        slide,
        title,
        3.0,
        7.0,
        SLIDE_W - 6.0,
        3.0,
        size=44,
        bold=True,
        color=WHITE,
        align=PP_ALIGN.CENTER,
    )
    if subtitle:
        _textbox(
            slide,
            subtitle,
            3.0,
            10.5,
            SLIDE_W - 6.0,
            2.0,
            size=24,
            color=BLUE_LIGHT,
            align=PP_ALIGN.CENTER,
        )
    _add_page_number(slide, page_num, is_cover=True)
    return slide


def cover_slide(prs, title, subtitle, footer):
    slide = _blank(prs)
    _rect(slide, 0, 0, SLIDE_W, SLIDE_H, BLUE_DARK)
    _textbox(
        slide,
        title,
        MARGIN,
        6.5,
        SLIDE_W - 2 * MARGIN,
        3.5,
        size=50,
        bold=True,
        color=WHITE,
        align=PP_ALIGN.LEFT,
    )
    _textbox(
        slide,
        subtitle,
        MARGIN,
        10.3,
        SLIDE_W - 2 * MARGIN,
        2.5,
        size=28,
        color=BLUE_LIGHT,
        align=PP_ALIGN.LEFT,
    )
    _rect(slide, MARGIN, 13.2, CONTENT_W, 0.06, BLUE_MED)
    _textbox(
        slide,
        footer,
        MARGIN,
        SLIDE_H - 1.8,
        SLIDE_W - 2 * MARGIN,
        1.0,
        size=14,
        color=BLUE_LIGHT,
        align=PP_ALIGN.LEFT,
    )
    _add_page_number(slide, 1, is_cover=True)
    return slide


def cards_slide(prs, n, title, cards):
    slide = _blank(prs)
    ct, ch = _add_title(slide, title)
    nb, gap = len(cards), 0.6
    card_w = (CONTENT_W - gap * (nb - 1)) / nb
    for i, (head, desc) in enumerate(cards):
        add_card(slide, head, desc, MARGIN + i * (card_w + gap), ct, card_w, ch)
    _add_page_number(slide, n)
    return slide


def focus_slide(prs, n, title, stats, note=None):
    slide = _blank(prs)
    ct, ch = _add_title(slide, title)
    nb, gap = len(stats), 0.6
    card_w = (CONTENT_W - gap * (nb - 1)) / nb
    note_h = 1.6 if note else 0.0
    card_h = SLIDE_H - 1.5 - note_h - ct
    for i, (val, lbl, col) in enumerate(stats):
        add_kpi_box(
            slide, val, lbl, MARGIN + i * (card_w + gap), ct, card_w, card_h, col
        )
    if note:
        _textbox(
            slide,
            note,
            MARGIN,
            SLIDE_H - 1.5 - note_h + 0.4,
            CONTENT_W,
            note_h,
            size=14,
            color=GRAY_TEXT,
            align=PP_ALIGN.CENTER,
        )
    _add_page_number(slide, n)
    return slide


def content_slide(prs, n, title, image=None, kpis=None):
    slide = _blank(prs)
    ct, ch = _add_title(slide, title)
    if image:
        _picture_fit(slide, image, MARGIN, ct, CHART_W, ch)
    if kpis:
        gap_v = 0.8
        card_h = (ch - gap_v * (len(kpis) - 1)) / len(kpis)
        for i, (val, lbl, col) in enumerate(kpis):
            add_kpi_box(
                slide, val, lbl, TEXT_L, ct + i * (card_h + gap_v), TEXT_W, card_h, col
            )
    _add_page_number(slide, n)
    return slide


def table_slide(prs, n, title, headers, rows, col_weights=None):
    slide = _blank(prs)
    ct, ch = _add_title(slide, title)
    if col_weights is None:
        col_weights = [1 / len(headers)] * len(headers)
    col_left = [MARGIN]
    for w in col_weights:
        col_left.append(col_left[-1] + w * CONTENT_W)

    head_h = 1.3
    gap = 0.3
    body_top = ct + head_h + gap
    body_h = SLIDE_H - 1.0 - body_top
    row_h = body_h / len(rows)

    _rect(slide, MARGIN, ct, CONTENT_W, head_h, BLUE_DARK, rounded=True, shadow=True)
    for j, h in enumerate(headers):
        col_w = col_weights[j] * CONTENT_W
        align = PP_ALIGN.LEFT if j == 0 else PP_ALIGN.CENTER
        pad = 0.6 if j == 0 else 0.3
        _textbox(
            slide,
            h,
            col_left[j] + pad,
            ct,
            col_w - 2 * pad,
            head_h,
            size=13,
            bold=True,
            color=WHITE,
            align=align,
            v_center=True,
        )

    _rect(slide, MARGIN, body_top, CONTENT_W, body_h, WHITE, rounded=True, shadow=True)
    for i, row in enumerate(rows):
        row_top = body_top + i * row_h
        if i > 0:
            _rect(
                slide,
                MARGIN + 0.6,
                row_top,
                CONTENT_W - 1.2,
                0.02,
                DIVIDER,
            )
        for j, val in enumerate(row):
            col_w = col_weights[j] * CONTENT_W
            align = PP_ALIGN.LEFT if j == 0 else PP_ALIGN.CENTER
            pad = 0.6 if j == 0 else 0.3
            _textbox(
                slide,
                str(val),
                col_left[j] + pad,
                row_top,
                col_w - 2 * pad,
                row_h,
                size=13,
                bold=(j == 0),
                color=BLUE_DARK if j == 0 else DARK,
                align=align,
                v_center=True,
            )

    _add_page_number(slide, n)
    return slide


# ── Construction ──────────────────────────────────────────────────────────
prs = Presentation()
prs.slide_width = Cm(SLIDE_W)
prs.slide_height = Cm(SLIDE_H)

cover_slide(
    prs,
    "Détection d'anomalies de prix",
    "Amélioration critique et documentée du livrable Bottleneck (Projet 6)",
    "Josy Elices-Diez · Projet 13 · Août 2026",
)

cards_slide(
    prs,
    2,
    "Sommaire",
    [
        ("Contexte", "La limite du contrôle univarié déjà en place dans le notebook."),
        (
            "Veille technologique",
            "Isolation Forest vs Local Outlier Factor, décision argumentée.",
        ),
        (
            "Résultats empiriques",
            "28 anomalies contextuelles révélées, vérifiées dans le notebook.",
        ),
        ("Gestion de projet", "Backlog, risques maîtrisés, reproductibilité."),
    ],
)

focus_slide(
    prs,
    3,
    "Le contrôle actuel ne voit que le prix, isolément",
    [
        ("711", "produits dans le catalogue consolidé", BLUE_MED),
        ("31", "outliers détectés par Tukey (4,36 %)", BLUE_MED),
        ("1", "seule variable analysée : price", RED),
        ("0 %", "valeurs manquantes sur les variables retenues", GREEN),
    ],
    note="Étape 4.2 du notebook P6 : Z-score et intervalle interquartile de Tukey, appliqués uniquement à price.",
)

add_section_divider(
    prs, "Veille technologique", "Isolation Forest vs Local Outlier Factor", 4
)

table_slide(
    prs,
    5,
    "Comparaison sur 6 critères explicites",
    ["Critère", "Z-score / IQR (existant)", "Isolation Forest", "Local Outlier Factor"],
    [
        [
            "Qualité de détection",
            "Univarié, ignore le contexte",
            "Multivarié",
            "Multivarié, densités hétérogènes",
        ],
        [
            "Biais / robustesse",
            "Suppose une distribution normale",
            "Aucune hypothèse",
            "Sensible à n_neighbors",
        ],
        [
            "Coût de calcul",
            "Très faible",
            "Faible, quasi linéaire",
            "Plus coûteux, quasi quadratique",
        ],
        [
            "Reproductibilité",
            "Déterministe",
            "random_state fixé",
            "Déterministe à k fixé",
        ],
        [
            "Maintenabilité",
            "Formule lisible sans ML",
            "predict() réutilisable",
            "Pas de predict() en novelty=False",
        ],
    ],
    col_weights=[0.22, 0.26, 0.26, 0.26],
)

cards_slide(
    prs,
    6,
    "Décision : Isolation Forest retenu, LOF en comparaison",
    [
        (
            "Densités homogènes",
            "Le catalogue de vins n'a pas de groupes à densités très hétérogènes : l'avantage spécifique de LOF n'est pas déterminant ici.",
        ),
        (
            "predict() réutilisable",
            "Isolation Forest reste applicable à de nouveaux produits sans tout recalculer : maintenabilité jugée prioritaire.",
        ),
        (
            "Coût de calcul plus faible",
            "Complexité quasi linéaire, pertinent si le catalogue grossit. LOF reste implémenté pour objectiver l'écart, pas écarté sans preuve.",
        ),
    ],
)

add_section_divider(
    prs, "Résultats empiriques", "Vérifié dans le notebook, pas seulement affirmé", 7
)

content_slide(
    prs,
    8,
    "28 anomalies sur 31 échappent au contrôle univarié",
    image="figures/anomalies_scatter.png",
    kpis=[
        (
            "31 / 31 / 31",
            "anomalies détectées par méthode (calibré sur Tukey)",
            BLUE_MED,
        ),
        ("7", "anomalies confirmées par les 3 méthodes à la fois", RED),
        ("28", "anomalies contextuelles détectées uniquement par le ML", GREEN),
    ],
)

cards_slide(
    prs,
    9,
    "Gestion de projet et limites assumées",
    [
        (
            "5 lots livrés",
            "Cadrage, implémentation, gestion de projet, documentation, valorisation portfolio.",
        ),
        (
            "Risque maîtrisé",
            "Le seuil contamination est calibré, pas appris : documenté comme limite, pas présenté comme une vérité absolue.",
        ),
        (
            "Reproductible",
            "random_state=42, dépendances pinnées (uv.lock), notebook exécuté de bout en bout sans erreur.",
        ),
    ],
)

cards_slide(
    prs,
    10,
    "Synthèse : ce qui a été gardé, ce qui reste ouvert",
    [
        (
            "Gardé",
            "Tukey/Z-score en référence, Isolation Forest en complément, LOF en comparaison documentée.",
        ),
        (
            "Limites",
            "Pas de vérité terrain, sensibilité au choix des 3 variables non testée.",
        ),
        (
            "Impact métier",
            "Fichier enrichi : tri priorisé pour l'équipe pricing, pas une correction automatique.",
        ),
        (
            "Prochaines pistes",
            "Vérité terrain, test de sensibilité aux variables, LOF en mode novelty=True.",
        ),
    ],
)

prs.save("Elices-Diez_Josy_13_presentation_082026.pptx")
print(f"OK — {len(prs.slides)} slides")
