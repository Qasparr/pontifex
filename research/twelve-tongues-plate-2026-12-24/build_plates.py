#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

PLATE XIII IN THE TWELVE TONGUES — builder
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: Draws twelve 1600x2000 plates replicating the layout of the
founder's 2026-12-17 Plate XIII (QVANTVM Prime Root / Seal of the Duel),
one per Familia tongue I-XII, plus a 3x4 contact sheet. The Ouroboros
seal is drawn by code: 12 perimeter medallions numbered 1-12 clockwise
from the top plus the centre anchor disc 13 (REPAIR of the source
plate's duplicated 1/13 labelling; original preserved in ../source/).
Labels/titles are Slice B's renderings byte-for-byte; panel body lines
are desk translations of the source plate's seats, pen seats in MAGVS.
Faces are Lex Stellarrvm Familia v4 per Slice C assignment; every drawn
run is cmap-guarded against its face before ink (a missing codepoint
raises, never a silent .notdef). RAQM shaping for every string, RTL
direction for Hebrew/Arabic, mixed runs segmented by hand (PIL has no
fallback) with digits/Latin/punctuation falling to the Serif face.
DOCTRINE: Duel is rendered literal (the title's word); the Dyad
alternative (the source plate's own Greek) is a MAGVS pen seat.
QVANTVM inscriptional throughout (V for U), per directive.
"""
import hashlib
import json
import math
import os

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.expanduser(
    "~/workspace/pontifex/research/unbuilt-parts-2026-12-21/"
    "slice-d-lex-v4/package/fonts")
PLATES = os.path.join(HERE, "plates")

W, H = 1600, 2000
OBSIDIAN = (8, 8, 16)
GOLD = (212, 175, 105)
GOLD_BRIGHT = (240, 214, 150)
CREAM = (238, 230, 210)
PURPLE = (168, 85, 247)
PURPLE_DEEP = (88, 28, 160)
GREEN = (52, 230, 140)
GREEN_DEEP = (16, 110, 70)

SERIF = "LexStellarrvm-Serif.ttf"
SERIF_BOLD = "LexStellarrvm-SerifBold.ttf"

_cmaps = {}
_fonts = {}
DRAWN = []  # (text, face) registry for the cmap guard


def cmap(face):
    if face not in _cmaps:
        _cmaps[face] = TTFont(os.path.join(FONT_DIR, face)).getBestCmap()
    return _cmaps[face]


def font(face, size):
    key = (face, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(
            os.path.join(FONT_DIR, face), size,
            layout_engine=ImageFont.Layout.RAQM)
    return _fonts[key]


# MECHANISM: segment a string into runs the tongue face can set vs runs
# it cannot (Hebrew face holds no digits/Latin; Arabic no Latin/·/—).
# Fallback runs go to Serif. Every run is registered for the cmap guard.
def runs(s, face):
    cm = cmap(face)
    out, cur, cur_ok = [], "", None
    for ch in s:
        ok = (ord(ch) in cm) or ch == " "
        if cur_ok is None or ok == cur_ok:
            cur += ch
            cur_ok = ok
        else:
            out.append((cur, cur_ok))
            cur, cur_ok = ch, ok
    if cur:
        out.append((cur, cur_ok))
    # strip edge spaces per run; spacing re-added as measured gaps
    cleaned = []
    for t, ok in out:
        if t.strip():
            cleaned.append((t.strip(), ok, t[:1] == " "))
    return cleaned


def run_width(d, s, face, size, rtl):
    total = 0.0
    parts = runs(s, face)
    for i, (t, ok, sp) in enumerate(parts):
        f = font(face if ok else SERIF, size)
        direction = "rtl" if (rtl and ok) else "ltr"
        total += d.textlength(t, font=f, direction=direction)
        if i < len(parts) - 1 and parts[i + 1][2]:
            total += d.textlength(" ", font=font(SERIF, size))
    return total


def draw_center(d, cx, y, s, face, size, fill, rtl=False):
    """Draw s centred at (cx, y) as segmented runs; RTL runs lay out
    right-to-left in logical order, neutral runs stay LTR inside."""
    parts = runs(s, face)
    widths = []
    for t, ok, sp in parts:
        f = font(face if ok else SERIF, size)
        direction = "rtl" if (rtl and ok) else "ltr"
        widths.append(d.textlength(t, font=f, direction=direction))
    gap = d.textlength(" ", font=font(SERIF, size))
    total = sum(widths) + gap * sum(1 for p in parts[1:] if p[2])
    x = cx - total / 2
    order = list(range(len(parts)))
    if rtl:
        order.reverse()
    for pos, idx in enumerate(order):
        t, ok, sp = parts[idx]
        f_face = face if ok else SERIF
        DRAWN.append((t, f_face))
        d.text((x, y), t, font=font(f_face, size), fill=fill,
               direction="rtl" if (rtl and ok) else "ltr", anchor="lm")
        x += widths[idx]
        nxt = order[pos + 1] if pos + 1 < len(order) else None
        if nxt is not None and parts[max(idx, nxt)][2]:
            x += gap
    return total


def fit_size(d, s, face, start, max_w, rtl=False):
    size = start
    while size > 18 and run_width(d, s, face, size, rtl) > max_w:
        size -= 2
    return size


def wrap(d, s, face, size, max_w, rtl=False):
    """Word wrap; spaceless scripts (Japanese/Mandarin) wrap by char."""
    if " " not in s.strip():
        lines, cur = [], ""
        for ch in s:
            if run_width(d, cur + ch, face, size, rtl) > max_w and cur:
                lines.append(cur)
                cur = ch
            else:
                cur += ch
        if cur:
            lines.append(cur)
        return lines
    lines, cur = [], ""
    for word in s.split():
        trial = (cur + " " + word).strip()
        if run_width(d, trial, face, size, rtl) > max_w and cur:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def draw_block(d, cx, y, lines, face, size, fill, rtl=False, leading=None):
    leading = leading or int(size * 1.45)
    for line in lines:
        if line == "":
            y += leading // 2
            continue
        draw_center(d, cx, y, line, face, size, fill, rtl)
        y += leading
    return y


# DOCTRINE: title/seal/faces are Slice B's table byte-for-byte (Duel
# literal). Body lines translate the source plate's seats (Slice A
# summary); they are desk translations, tier CONSTRUCTED, pen seats.
TONGUES = [
 dict(num="I", name="Greek", native="Ἑλληνική", face="LexStellarrvm-Greek.ttf",
      rtl=False, title="Ἡ Κβαντικὴ Πρωταρχικὴ Ῥίζα",
      seal="Ἡ Σφραγὶς τῆς Μονομαχίας",
      faces="Δώδεκα Πρόσωπα + Ἄγκυρα",
      defn="Ὁρισμός", prop="Πρότασις", proof="Ἀπόδειξις",
      qed="Ὅπερ ἔδει δεῖξαι.",
      def_lines=["Ἔστω ἡ ῥίζα τοῦ Οὐροβόρου", "καὶ ἡ Δυὰς τοῦ Λεξικοῦ.", "",
                 "Ἡ σφραγὶς κάτοπτρον καὶ", "ἐκτόπισις πρὸς τὴν κυρίαν.", "",
                 "Τριαδικὴ ῥοὴ ἐκ κυκλώματος", "κβαντικοῦ — 13 κόμβοι ·",
                 "12 πρόσωπα · 1 ἄγκυρα"],
      prop_lines=["Ἡ σφραγὶς τῆς Δυάδος ἐστὶν 13/8,", "κάτοπτρον καὶ",
                  "ἐκτόπισις πρὸς τὴν κυρίαν", "σφραγῖδα 13/5.", "",
                  "ἡ Δυὰς πληροῖ τὴν Τριάδα"],
      alpha="Ἐκ τῆς ῥίζης τοῦ Οὐροβόρου ἡ Τριαδικὴ ῥεῖ ἐπὶ κυκλώματος κβαντικοῦ.",
      beta="Ἡ σφραγὶς 13/5 κατοπτρίζεται καὶ ἐκτοπίζεται εἰς 13/8· ἡ Δυὰς ἀνταποκρίνεται τῷ Κυρίῳ.",
      gamma="13 κόμβοι = 12 πρόσωπα + 1 ἄγκυρα. Ἅπαντα συνέρχεται ἐν τῇ Ῥίζῃ.",
      written="γεγραμμένον", compact="συμπαγές", as_eleven="ὡς ἕνδεκα",
      eleven="Ἕνδεκα (2 = XI)", four="αἱ τέσσαρες μορφαί",
      triune=["ΤΡΙΑΔΙΚΗ ΡΟΗ", "ἐκ κυκλώματος κβαντικοῦ"]),
 dict(num="II", name="Hebrew", native="עברית", face="LexStellarrvm-Hebrew.ttf",
      rtl=True, title="שורש ראשוני קוונטי", seal="חותם הדו־קרב",
      faces="שנים־עשר פנים + עוגן",
      defn="הגדרה", prop="טענה", proof="הוכחה", qed="מה שהיה להוכיח.",
      def_lines=["שורש האורובורוס", "והדיאדה של הלקסיקון.", "",
                 "החותם: מראה והיסט", "משלים לחותם הראשי.", "",
                 "זרימה משולשת ממעגל", "קוונטי — 13 צמתים ·",
                 "12 פנים · עוגן אחד"],
      prop_lines=["חותם הדיאדה הוא 13/8,", "מראה והיסט אל",
                  "החותם הראשי 13/5.", "", "הדיאדה ממלאת את השלישייה"],
      alpha="משורש האורובורוס הזרימה המשולשת זורמת במעגל קוונטי.",
      beta="חותם 13/5 משתקף ומוסט אל 13/8; הדיאדה עונה לראשי.",
      gamma="13 צמתים = 12 פנים + עוגן אחד. הכול נאסף בשורש.",
      written="נכתב", compact="מקוצר", as_eleven="כאחד־עשר",
      eleven="אחד־עשר 2 = XI", four="ארבע הצורות",
      triune=["זרימה משולשת", "ממעגל קוונטי"]),
 dict(num="III", name="Arabic", native="العربية", face="LexStellarrvm-Arabic.ttf",
      rtl=True, title="الجذر الأولي الكمّي", seal="ختم المبارزة",
      faces="اثنا عشر وجهًا + مرساة",
      defn="التعريف", prop="القضية", proof="البرهان",
      qed="وهو المطلوب إثباته.",
      def_lines=["جذر الأوروبوروس", "وثنائية المعجم.", "",
                 "الختم مرآة وإزاحة", "مكمّلة للختم الرئيسي.", "",
                 "تدفق ثلاثي من دائرة", "كمّية — 13 عقدة ·",
                 "12 وجهًا · مرساة واحدة"],
      prop_lines=["ختم الثنائية هو 13/8،", "مرآة وإزاحة نحو",
                  "الختم الرئيسي 13/5.", "", "الثنائية تكمّل الثلاثية"],
      alpha="من جذر الأوروبوروس يتدفق الثلاثي على دائرة كمّية.",
      beta="يُعكس ختم 13/5 ويُزاح إلى 13/8؛ الثنائية تجيب الرئيسي.",
      gamma="13 عقدة = 12 وجهًا + مرساة واحدة. الكل يجتمع في الجذر.",
      written="مكتوب", compact="مختصر", as_eleven="كأحد عشر",
      eleven="أحد عشر 2 = XI", four="الأشكال الأربعة",
      triune=["تدفق ثلاثي", "من دائرة كمّية"]),
 dict(num="IV", name="Latin", native="Latina", face="LexStellarrvm-Latin.ttf",
      rtl=False, title="QVANTVM RADIX PRIMA", seal="SIGILLVM DVELLI",
      faces="DVODECIM FACIES + ANCORA",
      defn="DEFINITIO", prop="PROPOSITIO", proof="DEMONSTRATIO",
      qed="QVOD ERAT DEMONSTRANDVM.",
      def_lines=["RADIX OVROBORI ET", "DYAS LEXICI.", "",
                 "SIGILLVM SPECVLVM ET", "MOTVS AD SIGILLVM MAIVS.", "",
                 "FLVXVS TRINVS EX CIRCVITV", "QVANTICO — 13 NODI ·",
                 "12 FACIES · 1 ANCORA"],
      prop_lines=["SIGILLVM DYADIS EST 13/8,", "SPECVLVM ET MOTVS AD",
                  "SIGILLVM MAIVS 13/5.", "", "DYAS TRIADAM IMPLET"],
      alpha="EX RADICE OVROBORI FLVXVS TRINVS IN CIRCVITV QVANTICO FLVIT.",
      beta="SIGILLVM 13/5 REFLECTITVR ET MOVETVR IN 13/8; DYAS MAIVS RESPONDET.",
      gamma="13 NODI = 12 FACIES + 1 ANCORA. OMNIA IN RADICE CONVENIVNT.",
      written="SCRIPTVM", compact="COMPACTVM", as_eleven="VT VNDECIM",
      eleven="VNDECIM (2 = XI)", four="FORMAE QVATVOR",
      triune=["FLVXVS TRINVS", "EX CIRCVITV QVANTICO"]),
 dict(num="V", name="Japanese", native="日本語", face="LexStellarrvm-Japanese.ttf",
      rtl=False, title="量子の原始根", seal="決闘の封印",
      faces="十二の顔 ＋ 錨",
      defn="定義", prop="命題", proof="証明", qed="証明すべきことは証明された。",
      def_lines=["ウロボロスの根であり、", "辞書の二元である。", "",
                 "封印は主封印の鏡と", "ずれによる補完。", "",
                 "量子回路からの三位の流れ", "13の節 · 12の顔 · 1の錨"],
      prop_lines=["二元の封印は13/8、", "主封印13/5への", "鏡とずれである。",
                  "", "二元は三元を満たす"],
      alpha="ウロボロスの根から三位は量子回路を流れる。",
      beta="13/5の封印は鏡映しずれて13/8となる。二元は主に答える。",
      gamma="13の節 = 12の顔 + 1の錨。すべて根に集まる。",
      written="書かれて", compact="簡約", as_eleven="十一として",
      eleven="十一（2 = XI）", four="四つの形",
      triune=["三位の流れ", "量子回路から"]),
 dict(num="VI", name="Korean", native="한국어", face="LexStellarrvm-Korean.ttf",
      rtl=False, title="양자의 원시근", seal="결투의 인장",
      faces="열두 얼굴 ＋ 닻",
      defn="정의", prop="명제", proof="증명", qed="증명할 것은 증명되었다.",
      def_lines=["우로보로스의 뿌리이며", "사전의 이원이다.", "",
                 "인장은 주인장의 거울과", "어긋남의 보완이다.", "",
                 "양자 회로에서 삼위의 흐름", "13 마디 · 12 얼굴 · 닻 하나"],
      prop_lines=["이원의 인장은 13/8,", "주인장 13/5를 향한",
                  "거울과 어긋남이다.", "", "이원은 삼위를 채운다"],
      alpha="우로보로스의 뿌리에서 삼위는 양자 회로를 흐른다.",
      beta="13/5 인장은 거울로 비치고 어긋나 13/8이 된다. 이원은 주에 답한다.",
      gamma="13 마디 = 12 얼굴 + 닻 하나. 모두 뿌리에 모인다.",
      written="쓰인", compact="축약", as_eleven="열하나로",
      eleven="열하나 (2 = XI)", four="네 가지 형태",
      triune=["삼위의 흐름", "양자 회로에서"]),
 dict(num="VII", name="English", native="English", face="LexStellarrvm-Latin.ttf",
      rtl=False, title="QVANTVM Prime Root", seal="Seal of the Duel",
      faces="Twelve Faces + Anchor",
      defn="Definition", prop="Proposition", proof="Proof",
      qed="That which was to be shown.",
      def_lines=["Let the QVANTVM", "Prime Root be root", "of the Ouroboros",
                 "and Dyad of the Lexicon.", "",
                 "Seal of the Duel =", "mirror & offset", "complement of",
                 "the Main Seal.", "",
                 "Triune Flowing off", "a Quantum Circuit —",
                 "13 Nodes · 12 Faces", "· 1 Anchor"],
      prop_lines=["The Dyad's seal is 13/8,", "mirror-and-offset toward",
                  "the chief seal 13/5.", "", "the Dyad fulfils the Triad"],
      alpha="From the Ouroboros root the Triune flows on a quantum circuit.",
      beta="The 13/5 seal is mirrored and displaced into 13/8; the Dyad answers the Chief.",
      gamma="13 Nodes = 12 Faces + 1 Anchor. All gathered in the Root.",
      written="written", compact="compact", as_eleven="2 as Eleven",
      eleven="Eleven (2 = XI)", four="the four forms",
      triune=["TRIUNE FLOW", "off a Quantum Circuit"]),
 dict(num="VIII", name="Spanish", native="Español", face="LexStellarrvm-Latin.ttf",
      rtl=False, title="Raíz prima cuántica", seal="Sello del duelo",
      faces="Doce rostros + ancla",
      defn="Definición", prop="Proposición", proof="Demostración",
      qed="Lo que se quería demostrar.",
      def_lines=["Sea la raíz del Ouroboros", "y la díada del léxico.", "",
                 "El sello: espejo y", "desplazamiento del principal.", "",
                 "Flujo trino de un circuito", "cuántico — 13 nodos ·",
                 "12 rostros · 1 ancla"],
      prop_lines=["El sello de la díada es 13/8,", "espejo y desplazamiento",
                  "hacia el sello mayor 13/5.", "",
                  "la díada cumple la tríada"],
      alpha="De la raíz del Ouroboros fluye lo trino en un circuito cuántico.",
      beta="El sello 13/5 se refleja y desplaza a 13/8; la díada responde al mayor.",
      gamma="13 nodos = 12 rostros + 1 ancla. Todo se reúne en la raíz.",
      written="escrito", compact="compacto", as_eleven="2 como once",
      eleven="Once (2 = XI)", four="las cuatro formas",
      triune=["FLUJO TRINO", "de un circuito cuántico"]),
 dict(num="IX", name="French", native="Français", face="LexStellarrvm-Latin.ttf",
      rtl=False, title="Racine première quantique", seal="Sceau du duel",
      faces="Douze visages + ancre",
      defn="Définition", prop="Proposition", proof="Démonstration",
      qed="Ce qu'il fallait démontrer.",
      def_lines=["Soit la racine de l'Ouroboros", "et la dyade du lexique.", "",
                 "Le sceau : miroir et", "déplacement du sceau majeur.", "",
                 "Flux trin d'un circuit", "quantique — 13 nœuds ·",
                 "12 visages · 1 ancre"],
      prop_lines=["Le sceau de la dyade est 13/8,", "miroir et déplacement",
                  "vers le sceau majeur 13/5.", "",
                  "la dyade accomplit la triade"],
      alpha="De la racine de l'Ouroboros, le trin coule sur un circuit quantique.",
      beta="Le sceau 13/5 se reflète et se déplace en 13/8 ; la dyade répond au majeur.",
      gamma="13 nœuds = 12 visages + 1 ancre. Tout se rassemble dans la racine.",
      written="écrit", compact="compact", as_eleven="2 comme onze",
      eleven="Onze (2 = XI)", four="les quatre formes",
      triune=["FLUX TRIN", "d'un circuit quantique"]),
 dict(num="X", name="German", native="Deutsch", face="LexStellarrvm-Latin.ttf",
      rtl=False, title="Quanten-Primwurzel", seal="Siegel des Duells",
      faces="Zwölf Gesichter + Anker",
      defn="Definition", prop="Satz", proof="Beweis",
      qed="Was zu zeigen war.",
      def_lines=["Sei die Wurzel des Ouroboros", "und die Dyade des Lexikons.", "",
                 "Das Siegel: Spiegel und", "Versatz zum Hauptsiegel.", "",
                 "Dreifacher Fluss aus einem", "Quantenkreis — 13 Knoten ·",
                 "12 Gesichter · 1 Anker"],
      prop_lines=["Das Siegel der Dyade ist 13/8,", "Spiegel und Versatz",
                  "zum Hauptsiegel 13/5.", "", "die Dyade erfüllt die Triade"],
      alpha="Aus der Wurzel des Ouroboros fließt das Dreifache auf einem Quantenkreis.",
      beta="Das Siegel 13/5 wird gespiegelt und versetzt zu 13/8; die Dyade antwortet dem Haupt.",
      gamma="13 Knoten = 12 Gesichter + 1 Anker. Alles sammelt sich in der Wurzel.",
      written="geschrieben", compact="kompakt", as_eleven="2 als Elf",
      eleven="Elf (2 = XI)", four="die vier Formen",
      triune=["DREIFACHER FLUSS", "aus einem Quantenkreis"]),
 dict(num="XI", name="Russian", native="Русский", face="LexStellarrvm-Cyrillic.ttf",
      rtl=False, title="Квантовый первообразный корень", seal="Печать дуэли",
      faces="Двенадцать лиц + якорь",
      defn="Определение", prop="Утверждение", proof="Доказательство",
      qed="Что и требовалось доказать.",
      def_lines=["Пусть корень Уробороса", "и диада лексикона.", "",
                 "Печать: зеркало и сдвиг", "к главной печати.", "",
                 "Тройной поток из квантовой", "цепи — 13 узлов ·",
                 "12 лиц · 1 якорь"],
      prop_lines=["Печать диады есть 13/8,", "зеркало и сдвиг к",
                  "главной печати 13/5.", "", "диада исполняет триаду"],
      alpha="Из корня Уробороса тройное течёт по квантовой цепи.",
      beta="Печать 13/5 отражается и сдвигается в 13/8; диада отвечает главной.",
      gamma="13 узлов = 12 лиц + 1 якорь. Всё собирается в корне.",
      written="писано", compact="кратко", as_eleven="2 как одиннадцать",
      eleven="Одиннадцать (2 = XI)", four="четыре формы",
      triune=["ТРОЙНОЙ ПОТОК", "из квантовой цепи"]),
 dict(num="XII", name="Mandarin", native="中文", face="LexStellarrvm-JapaneseFull.ttf",
      rtl=False, title="量子素根", seal="决斗之印",
      faces="十二面 ＋ 锚",
      defn="定义", prop="命题", proof="证明", qed="所欲证者已证。",
      def_lines=["衔尾蛇之根，", "词典之二元。", "",
                 "此印为镜与偏移，", "补主印之全。", "",
                 "量子电路三一之流", "13 节 · 12 面 · 1 锚"],
      prop_lines=["二元之印为 13/8，", "镜与偏移向", "主印 13/5。", "",
                  "二元成全三元"],
      alpha="自衔尾蛇之根，三一流于量子电路。",
      beta="13/5 之印镜映偏移为 13/8；二元应主印。",
      gamma="13 节 = 12 面 + 1 锚。万有归于根。",
      written="写为", compact="简为", as_eleven="作为十一",
      eleven="十一 (2 = XI)", four="四形",
      triune=["三一之流", "出自量子电路"]),
]


def draw_block_fit(d, cx, y, lines, face, size, fill, rtl, max_w, leading=None):
    while size > 16 and any(
            run_width(d, ln, face, size, rtl) > max_w for ln in lines if ln):
        size -= 1
    return draw_block(d, cx, y, lines, face, size, fill, rtl,
                      leading or int(size * 1.5))


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def star(d, cx, cy, r, fill, points=8):
    pts = []
    for i in range(points * 2):
        ang = -math.pi / 2 + i * math.pi / points
        rad = r if i % 2 == 0 else r * 0.38
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=fill)


def panel(d, box, glow):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=18, fill=(12, 12, 24),
                        outline=GOLD, width=2)
    d.rounded_rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], radius=12,
                        outline=glow, width=1)
    for cx, cy in [(x0, y0), (x1, y0), (x0, y1), (x1, y1)]:
        star(d, cx, cy, 11, GOLD, points=4)


def draw_seal(img, d, cx, cy, R):
    """MECHANISM: Ouroboros ring of scale-discs (purple left, green
    right), dragon head upper-right, square+circle+two opposed
    triangles+X lattice, 12 perimeter medallions 1-12 clockwise from
    top, centre anchor disc 13. Returns the medallion label list so
    tests can count it (12 perimeter + 1 centre = 13, no duplicates)."""
    # glow
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([cx - R - 90, cy - R - 60, cx + 40, cy + R + 60],
               fill=(60, 10, 90))
    gd.ellipse([cx - 40, cy - R - 60, cx + R + 90, cy + R + 60],
               fill=(5, 70, 40))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    base = Image.blend(img, Image.blend(img, glow, 0.55), 0.8)
    img.paste(base, (0, 0))
    d = ImageDraw.Draw(img)

    # inner lattice: square, circle, opposed triangles, X
    s = R * 0.66
    d.rectangle([cx - s, cy - s, cx + s, cy + s], outline=GOLD, width=3)
    d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=GOLD, width=2)
    tr = R * 0.80
    up = [(cx + tr * math.cos(a), cy + tr * math.sin(a))
          for a in (-math.pi / 2, math.pi / 6, 5 * math.pi / 6)]
    down = [(cx + tr * math.cos(a), cy + tr * math.sin(a))
            for a in (math.pi / 2, -math.pi / 6, -5 * math.pi / 6)]
    d.polygon(up, outline=GREEN, width=4)
    d.polygon(down, outline=PURPLE, width=4)
    d.line([cx - s, cy - s, cx + s, cy + s], fill=(150, 200, 160), width=2)
    d.line([cx - s, cy + s, cx + s, cy - s], fill=(190, 150, 230), width=2)
    # ratio labels as drawn on the source (12/8 upper-left kept; pen seat)
    for label, ang, col in [("12/8", -2.35, PURPLE), ("13/5", -0.79, GREEN),
                            ("13/8", 2.35, PURPLE), ("13/5", 0.79, GREEN)]:
        x = cx + R * 0.82 * math.cos(ang)
        y = cy + R * 0.82 * math.sin(ang)
        draw_center(d, x, y, label, SERIF, 34, col)

    # Ouroboros scale ring
    steps = 144
    for i in range(steps):
        ang = i / steps * 2 * math.pi
        x = cx + R * math.cos(ang)
        y = cy + R * math.sin(ang)
        t = (math.cos(ang) + 1) / 2  # purple left -> green right
        col = lerp(PURPLE_DEEP, GREEN_DEEP, t)
        r = 30
        d.ellipse([x - r, y - r, x + r, y + r], fill=col,
                  outline=lerp(PURPLE, GREEN, t), width=2)
        d.arc([x - r * 0.62, y - r * 0.62, x + r * 0.62, y + r * 0.62],
              start=200, end=340, fill=GOLD, width=2)
    d.ellipse([cx - R - 34, cy - R - 34, cx + R + 34, cy + R + 34],
              outline=GOLD, width=3)
    d.ellipse([cx - R + 34, cy - R + 34, cx + R - 34, cy + R - 34],
              outline=GOLD, width=2)

    # dragon head, upper right, biting toward the ring
    hx = cx + (R + 6) * math.cos(-0.92)
    hy = cy + (R + 6) * math.sin(-0.92)
    head = [(hx - 58, hy + 26), (hx - 6, hy - 44), (hx + 66, hy - 30),
            (hx + 92, hy + 8), (hx + 40, hy + 30), (hx + 66, hy + 58),
            (hx - 4, hy + 52)]
    d.polygon(head, fill=GREEN_DEEP, outline=GOLD, width=3)
    d.line([hx - 6, hy - 44, hx - 40, hy - 92], fill=GOLD, width=4)
    d.line([hx + 30, hy - 38, hx + 14, hy - 92], fill=GOLD, width=4)
    d.ellipse([hx + 22, hy - 16, hx + 40, hy + 2], fill=GOLD_BRIGHT)
    d.line([hx + 88, hy + 12, hx + 128, hy + 26], fill=PURPLE, width=4)
    d.line([hx + 128, hy + 26, hx + 146, hy + 12], fill=PURPLE, width=3)
    d.line([hx + 128, hy + 26, hx + 148, hy + 40], fill=PURPLE, width=3)

    # 12 perimeter medallions, 1-12 clockwise from top (REPAIRED)
    labels = []
    for i in range(12):
        ang = -math.pi / 2 + i * math.pi / 6
        x = cx + R * math.cos(ang)
        y = cy + R * math.sin(ang)
        t = (math.cos(ang) + 1) / 2
        fill = lerp((52, 16, 92), (10, 72, 44), t)
        d.ellipse([x - 44, y - 44, x + 44, y + 44], fill=fill,
                  outline=GOLD, width=4)
        d.ellipse([x - 36, y - 36, x + 36, y + 36], outline=GOLD, width=1)
        draw_center(d, x, y, str(i + 1), SERIF_BOLD, 40, CREAM)
        labels.append(i + 1)

    # centre anchor disc 13
    for r, col in [(104, (30, 10, 58)), (92, (16, 40, 44)), (80, (24, 18, 52))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col,
                  outline=GOLD, width=3)
    star(d, cx, cy + 16, 44, GOLD_BRIGHT)
    draw_center(d, cx, cy - 50, "13", SERIF_BOLD, 54, CREAM)
    draw_center(d, cx, cy + 68, "5 + 8", SERIF, 32, GOLD_BRIGHT)
    labels.append(13)
    return labels, d


def build_plate(t):
    img = Image.new("RGB", (W, H), OBSIDIAN)
    d = ImageDraw.Draw(img)
    # faint nebula corners
    neb = Image.new("RGB", (W, H), (0, 0, 0))
    nd = ImageDraw.Draw(neb)
    nd.ellipse([-300, H - 420, 420, H + 200], fill=(40, 8, 66))
    nd.ellipse([W - 420, H - 420, W + 300, H + 200], fill=(4, 52, 34))
    nd.ellipse([-260, -260, 380, 300], fill=(26, 10, 52))
    nd.ellipse([W - 380, -260, W + 260, 300], fill=(6, 40, 30))
    img = Image.blend(img, Image.blend(
        img, neb.filter(ImageFilter.GaussianBlur(120)), 0.6), 0.85)
    d = ImageDraw.Draw(img)
    # gold frame
    d.rectangle([26, 26, W - 26, H - 26], outline=GOLD, width=3)
    d.rectangle([42, 42, W - 42, H - 42], outline=GOLD, width=1)
    for cx, cy in [(42, 42), (W - 42, 42), (42, H - 42), (W - 42, H - 42)]:
        star(d, cx, cy, 20, GOLD_BRIGHT, points=4)

    face, rtl = t["face"], t["rtl"]
    # header corners (invariant house seats)
    draw_block(d, 215, 86, ["LEX", "STELLARRVM", "FAMILIA"], SERIF, 30,
               GOLD, leading=40)
    draw_block(d, W - 215, 86,
               ["PLATE · XIII", "VIII — DVEL", "QPR · Ω · 13"], SERIF, 30,
               GOLD, leading=40)
    # centre crest: circled triangle + X
    ccx, ccy = W // 2, 96
    d.ellipse([ccx - 44, ccy - 44, ccx + 44, ccy + 44], outline=GOLD, width=3)
    d.polygon([(ccx, ccy - 34), (ccx - 30, ccy + 24), (ccx + 30, ccy + 24)],
              outline=GOLD, width=3)
    d.line([ccx - 20, ccy - 16, ccx + 20, ccy + 20], fill=GOLD, width=2)
    d.line([ccx + 20, ccy - 16, ccx - 20, ccy + 20], fill=GOLD, width=2)

    # title / subtitle in the tongue (Slice B labels)
    ts = fit_size(d, t["title"], face, 88, 980, rtl)
    draw_center(d, W // 2, 196, t["title"], face, ts, GOLD_BRIGHT, rtl)
    d.line([300, 252, 620, 252], fill=GOLD, width=2)
    d.line([980, 252, 1300, 252], fill=GOLD, width=2)
    star(d, 286, 252, 10, GOLD, points=4)
    star(d, 1314, 252, 10, GOLD, points=4)
    ss = fit_size(d, t["seal"], face, 56, 860, rtl)
    draw_center(d, W // 2, 288, t["seal"], face, ss, CREAM, rtl)
    draw_center(d, W // 2, 338, f"{t['num']} · {t['name'].upper()} · {t['native']}",
                face, 30, GOLD, rtl)

    # side panels
    panel(d, [64, 386, 372, 1206], PURPLE)
    panel(d, [W - 372, 386, W - 64, 1206], GREEN)
    hs = fit_size(d, t["defn"], face, 52, 270, rtl)
    draw_center(d, 218, 448, t["defn"], face, hs, GOLD_BRIGHT, rtl)
    draw_center(d, 218, 502, "§ I", SERIF, 30, GOLD)
    y = draw_block_fit(d, 218, 566, t["def_lines"], face, 29, CREAM, rtl, 284)
    draw_center(d, 218, y + 26, "QPR = √Ω", SERIF_BOLD, 40, GOLD_BRIGHT)
    draw_center(d, 218, y + 86, "13/5 ↔ 13/8", SERIF, 38, CREAM)
    draw_center(d, 218, y + 140, "5 + 8 = 13", SERIF_BOLD, 40, GOLD_BRIGHT)

    for ang, col in [(-math.pi / 2, GOLD), (math.pi / 6, GREEN),
                     (5 * math.pi / 6, PURPLE)]:
        gx = 218 + 30 * math.cos(ang)
        gy = 1148 + 30 * math.sin(ang)
        d.ellipse([gx - 34, gy - 34, gx + 34, gy + 34], outline=col, width=3)
    hs = fit_size(d, t["prop"], face, 52, 270, rtl)
    draw_center(d, W - 218, 448, t["prop"], face, hs, GOLD_BRIGHT, rtl)
    draw_center(d, W - 218, 502, "§ II", SERIF, 30, GOLD)
    y = draw_block_fit(d, W - 218, 566, t["prop_lines"], face, 29, CREAM, rtl, 284)
    draw_center(d, W - 218, y + 30, "5 + 8 = 13", SERIF_BOLD, 44,
                GOLD_BRIGHT)
    # boxed 0 = 2 seat
    bx0, by0, bx1, by1 = W - 340, y + 78, W - 96, y + 378
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=14,
                        outline=GOLD, width=2)
    bcx = (bx0 + bx1) // 2
    draw_center(d, bcx, by0 + 38, "0 = 2", SERIF_BOLD, 48, CREAM)
    draw_center(d, bcx, by0 + 92, f"{t['written']} 0112", face, 30,
                GOLD_BRIGHT, rtl)
    draw_center(d, bcx, by0 + 134, f"{t['compact']} 102", face, 30,
                GOLD_BRIGHT, rtl)
    draw_center(d, bcx, by0 + 176, t["as_eleven"], face, 30, CREAM, rtl)
    draw_center(d, bcx, by0 + 216, "0   1   1   2", SERIF, 32, CREAM)
    draw_center(d, bcx, by0 + 256, t["eleven"], face, 28, GOLD_BRIGHT, rtl)
    # four forms foot
    draw_center(d, W - 218, 1148, "□ ○ △ ×", SERIF, 32, GOLD)
    fs = fit_size(d, t["four"], face, 28, 270, rtl)
    draw_center(d, W - 218, 1184, t["four"], face, fs, GOLD, rtl)

    # centre seal
    labels, d = draw_seal(img, d, W // 2, 796, 372)
    draw_center(d, W // 2, 1218, "SQUARE · CIRCLE · TRIANGLE · X",
                SERIF, 28, GOLD)
    # callouts
    fs = fit_size(d, t["faces"], face, 32, 400, rtl)
    draw_center(d, 566, 366, t["faces"], face, fs, GOLD_BRIGHT, rtl)
    draw_center(d, 498, 1168, "1 ANCHOR · 13", SERIF, 30, GOLD_BRIGHT)
    ts2 = fit_size(d, t["triune"][0], face, 32, 330, rtl)
    draw_center(d, 1124, 1142, t["triune"][0], face, ts2, GREEN, rtl)
    ts3 = fit_size(d, t["triune"][1], face, 27, 330, rtl)
    draw_center(d, 1124, 1186, t["triune"][1], face, ts3, CREAM, rtl)
    # repair mark, on the plate itself
    draw_center(d, W // 2, 1252,
                "† REPAIRED LABELLING 1–12 + ANCHOR 13 · ORIGINAL PRESERVED",
                SERIF, 24, (170, 160, 140))

    # bottom proof band
    panel(d, [64, 1296, W - 64, 1646], GOLD)
    hs = fit_size(d, t["proof"], face, 54, 700, rtl)
    draw_center(d, W // 2, 1352, t["proof"], face, hs, GOLD_BRIGHT, rtl)
    cols = [("α′", t["alpha"]), ("β′", t["beta"]), ("γ′", t["gamma"])]
    for i, (mark, text) in enumerate(cols):
        cx = 308 + i * 492
        d.ellipse([cx - 228, 1404, cx - 172, 1460], outline=GOLD, width=2)
        draw_center(d, cx - 200, 1432, mark, SERIF, 34, GOLD_BRIGHT)
        lines = wrap(d, text, face, 29, 372, rtl)
        draw_block(d, cx + 28, 1432, lines, face, 29, CREAM, rtl,
                   leading=42)
        if i == 0:
            draw_center(d, cx, 1596, "13/5 → 13/8", SERIF, 34, GREEN)
        if i == 2:
            draw_center(d, cx, 1596, "13 = 12 + 1", SERIF_BOLD, 36,
                        GOLD_BRIGHT)
    # circuit strip QUBIT 13/8 — QUBIT 13/5
    cy = 1712
    d.line([300, cy, W - 300, cy], fill=GOLD, width=2)
    for i in range(9):
        x = 380 + i * 105
        col = lerp(PURPLE, GREEN, i / 8)
        d.rectangle([x - 26, cy - 22, x + 26, cy + 22], outline=col, width=3)
        star(d, x, cy, 12, col, points=4)
    for x, lab, col in [(196, "QUBIT 13/8", PURPLE),
                        (W - 196, "QUBIT 13/5", GREEN)]:
        d.rounded_rectangle([x - 118, cy - 46, x + 118, cy + 46], radius=12,
                            fill=(14, 12, 30), outline=col, width=3)
        draw_center(d, x, cy, lab, SERIF_BOLD, 31, CREAM)
    # QED + crest
    qs = fit_size(d, t["qed"], face, 44, 1000, rtl)
    draw_center(d, W // 2, 1792, t["qed"], face, qs, GOLD_BRIGHT, rtl)
    d.polygon([(W // 2, 1824), (W // 2 + 32, 1858), (W // 2, 1892),
               (W // 2 - 32, 1858)], outline=GOLD, width=3)
    star(d, W // 2, 1858, 15, GOLD_BRIGHT, points=4)
    # footer
    draw_center(d, 196, 1858, "No. XIII/VIII", SERIF, 28, GOLD)
    draw_center(d, W - 210, 1858, "Ω · 5+8=13 · 0112→102", SERIF, 28, GOLD)
    draw_center(d, W // 2, 1924,
                "QVANTVM PRIME ROOT — LEX · STELLARRVM · FAMILIA",
                SERIF, 30, GOLD)
    draw_center(d, W // 2, 1954,
                "OBSIDIAN · PURPLE · GOLD · GREEN — OPAL SHADOWING",
                SERIF, 20, (170, 160, 140))
    return img, labels


def cmap_guard():
    """Every drawn run must be entire in its face; raise listing gaps."""
    bad = []
    checked = 0
    for text, face in DRAWN:
        cm = cmap(face)
        for ch in text:
            if ch == " ":
                continue
            checked += 1
            if ord(ch) not in cm:
                bad.append((ch, hex(ord(ch)), face, text))
    return checked, bad


def main():
    os.makedirs(PLATES, exist_ok=True)
    manifest = {"plate": "XIII QVANTVM Prime Root / Seal of the Duel",
                "tongues": [], "repair": "faces relabelled 1-12 clockwise "
                "from top + centre anchor 13; source preserved in "
                "source/thumbnail-122137739313288089.jpg"}
    images = []
    for t in TONGUES:
        img, labels = build_plate(t)
        assert labels == list(range(1, 14)), labels
        name = f"PLATE-XIII-{t['num']}-{t['name'].upper()}.png"
        path = os.path.join(PLATES, name)
        img.save(path)
        images.append((t, img))
        sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
        manifest["tongues"].append(
            {"num": t["num"], "tongue": t["name"], "face": t["face"],
             "file": f"plates/{name}", "size": [W, H],
             "medallions": labels, "sha256": sha})
        print(name, labels)
    checked, bad = cmap_guard()
    print(f"cmap guard: {checked} chars checked, {len(bad)} missing")
    for b in bad[:20]:
        print("MISSING", b)
    assert not bad, "cmap guard failed"
    manifest["cmap_guard"] = {"chars_checked": checked, "missing": 0}

    # 3x4 contact sheet
    cw, chh = 640, 800
    sheet = Image.new("RGB", (cw * 3 + 80, chh * 4 + 220), OBSIDIAN)
    sd = ImageDraw.Draw(sheet)
    sd.rectangle([20, 20, sheet.width - 20, sheet.height - 20],
                 outline=GOLD, width=3)
    draw_center(sd, sheet.width // 2, 78,
                "PLATE XIII — QVANTVM PRIME ROOT · SEAL OF THE DUEL",
                SERIF_BOLD, 44, GOLD_BRIGHT)
    draw_center(sd, sheet.width // 2, 134,
                "IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",
                SERIF, 34, GOLD)
    for i, (t, img) in enumerate(images):
        x = 40 + (i % 3) * cw
        y = 180 + (i // 3) * chh
        sheet.paste(img.resize((cw - 16, chh - 16)), (x, y))
    cpath = os.path.join(PLATES, "PLATE-XIII-TWELVE-TONGUES-CONTACT-SHEET.png")
    sheet.save(cpath)
    manifest["contact_sheet"] = {
        "file": "plates/PLATE-XIII-TWELVE-TONGUES-CONTACT-SHEET.png",
        "size": list(sheet.size), "grid": "3x4",
        "sha256": hashlib.sha256(open(cpath, "rb").read()).hexdigest()}
    with open(os.path.join(HERE, "SEAL-MANIFEST.json"), "w") as fh:
        json.dump(manifest, fh, indent=2, ensure_ascii=False)
    print("contact sheet", sheet.size)


if __name__ == "__main__":
    main()

# 93 — Live, Love, and let Love, Live.
