#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
GYROSCOPIC PRECESSION — TWELVE TONGUES PLATES
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 — every Deep Dive plate in all
Twelve Tongues, exact seat-for-seat layout, Lex Stellarrvm Familia
v4 faces via the twelve-tongues engine (RAQM shaping, RTL verified
for Hebrew/Arabic only, cmap guard on every drawn run, missing=0).
Order asserted: I Greek II Hebrew III Arabic IV Latin V Japanese
VI Korean VII English VIII Spanish IX French X German XI Russian
XII Mandarin. Counted diagram drawn by code and asserted: ring
labels 1-12 + anchor 13 at the pivot. Schematic seats: axis cone,
spin arrow (omega), torque arrow (tau, perpendicular seat), L
vector along the axis, mg at the centre of mass, theta tilt.
Invariant lines on every face: Omega = mgr/(I omega);
tau = r x F = dL/dt; tabvla PRECESSION 123 = GYROSCOPE 123
(English ordinal bank, computed in code below, exact).
DOCTRINE: gravity does not pull the fast top down; its torque
turns L sideways, perpendicular to r and F, and the axis sweeps
a cone. The fast-top formula HOLDS as an approximation only —
nutation and friction are outside its seat. Translations tier
CONSTRUCTED, pen seats; no source-post art copied.
93 — Live, Love, and let Love, Live.
"""
import hashlib, importlib.util, json, math, os
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.expanduser("~/workspace/pontifex/research/"
    "twelve-tongues-plate-2026-12-24/build_plates.py")
spec = importlib.util.spec_from_file_location("engine", ENGINE)
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
W, H = E.W, E.H
assert (W, H) == (1600, 2000)
EXPECTED_ORDER = ["Greek", "Hebrew", "Arabic", "Latin", "Japanese",
                  "Korean", "English", "Spanish", "French", "German",
                  "Russian", "Mandarin"]
assert [t["name"] for t in E.TONGUES] == EXPECTED_ORDER
FACES = {t["name"]: (t["face"], t["rtl"], t["native"]) for t in E.TONGUES}
# MECHANISM: RTL verified at the seat, not assumed.
assert {n for n, (_, rtl, _) in FACES.items() if rtl} == {"Hebrew", "Arabic"}
SEATS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]

# MECHANISM: tabvla weighed in code, English ordinal bank A=1..Z=26.
def ordinal(word):
    return sum(ord(c) - 64 for c in word)
assert ordinal("PRECESSION") == 123 and ordinal("GYROSCOPE") == 123
assert len("QASPARR") == 7 and "QASPARR".count("R") == 2  # double R, seated
TABVLA = "PRECESSION 123 = GYROSCOPE 123"
FORMULA = "Ω = mgr / (Iω)"
TAU_LINE = "τ = r × F = dL/dt"

# DOCTRINE: desk translations, tier CONSTRUCTED (printed on plate).
# Seats per tongue: title / subtitle / body x3 / verdict / footer.
T = [
 dict(tongue="Greek", title="Γυροσκοπικὴ μετάπτωσις",
      subtitle="Ἡ ῥοπὴ στρέφει τὴν στροφορμὴν πλαγίως",
      body=["Ἡ βαρύτης ῥοπὴν δίδωσι τῷ κεκλιμένῳ ἄξονι.",
            "Τὸ L πρὸς τὴν ῥοπὴν στρέφεται, οὐ κάτω.",
            "Ὁ ἄξων κῶνον σαροῖ· αὕτη ἡ μετάπτωσις."],
      verdict="HOLDS ὡς προσέγγισις ταχέος στροβίλου· L ⊥ r, F",
      footer="Ὁ ἄξων πλαγίως ἀποκρίνεται."),
 dict(tongue="Hebrew", title="נקיפה גירוסקופית",
      subtitle="המומנט מסובב את התנע הזוויתי הצידה",
      body=["הכבידה מפעילה מומנט על הציר הנטוי.",
            "התנע L פונה אל המומנט, לא למטה.",
            "הציר סורק חרוט; זו הנקיפה."],
      verdict="HOLDS בקירוב סביבון מהיר; הכיוון ניצב",
      footer="הציר עונה הצידה."),
 dict(tongue="Arabic", title="المبادرة الجيروسكوبية",
      subtitle="العزم يدير الزخم الزاوي جانبيًا",
      body=["الجاذبية تبذل عزمًا على المحور المائل.",
            "الزخم L يتجه نحو العزم، لا إلى أسفل.",
            "المحور يمسح مخروطًا؛ هذه هي المبادرة."],
      verdict="HOLDS تقريبًا للدوار السريع؛ الاتجاه عمودي",
      footer="المحور يجيب جانبيًا."),
 dict(tongue="Latin", title="PRAECESSIO GYROSCOPICA",
      subtitle="MOMENTVM ANGULARE IN LATVS TORQVETVR",
      body=["GRAVITAS AXI INCLINATO MOMENTVM DAT.",
            "L AD MOMENTVM VERTITVR, NON DEORSVM.",
            "AXIS CONVM VERRIT; HAEC PRAECESSIO EST."],
      verdict="HOLDS VT APPROPINQVATIO TVRBINIS CELERIS; L ⊥ r, F",
      footer="AXIS IN LATVS RESPONDET."),
 dict(tongue="Japanese", title="ジャイロ歳差運動",
      subtitle="トルクは角運動量を横へ回す",
      body=["重力は傾いた軸にトルクを与える。",
            "Lは下ではなくトルクへ向かう。",
            "軸は円錐を掃く。これが歳差である。"],
      verdict="HOLDS：速いコマの近似として。L ⊥ r, F",
      footer="軸は横へ答える。"),
 dict(tongue="Korean", title="자이로 세차 운동",
      subtitle="토크는 각운동량을 옆으로 돌린다",
      body=["중력은 기울어진 축에 토크를 가한다.",
            "L은 아래가 아니라 토크 쪽으로 돈다.",
            "축은 원뿔을 쓸며 돈다. 이것이 세차이다."],
      verdict="HOLDS: 빠른 팽이의 근사로. L ⊥ r, F",
      footer="축은 옆으로 답한다."),
 dict(tongue="English", title="Gyroscopic Precession",
      subtitle="Torque turns angular momentum sideways",
      body=["Gravity torques the tilted axis.",
            "L turns toward the torque, not down.",
            "The axis sweeps a cone: precession."],
      verdict="HOLDS as fast-top approximation; L ⊥ r, F",
      footer="The axis answers sideways."),
 dict(tongue="Spanish", title="Precesión giroscópica",
      subtitle="El par gira el momento angular de lado",
      body=["La gravedad aplica un par al eje inclinado.",
            "L gira hacia el par, no hacia abajo.",
            "El eje barre un cono: la precesión."],
      verdict="HOLDS como aproximación de trompo rápido; L ⊥ r, F",
      footer="El eje responde de lado."),
 dict(tongue="French", title="Précession gyroscopique",
      subtitle="Le couple tourne le moment cinétique de côté",
      body=["La gravité exerce un couple sur l'axe incliné.",
            "L tourne vers le couple, non vers le bas.",
            "L'axe balaie un cône : la précession."],
      verdict="HOLDS en approximation de toupie rapide ; L ⊥ r, F",
      footer="L'axe répond de côté."),
 dict(tongue="German", title="Gyroskopische Präzession",
      subtitle="Das Drehmoment dreht den Drehimpuls seitwärts",
      body=["Die Schwerkraft wirkt auf die geneigte Achse.",
            "L dreht zum Drehmoment, nicht nach unten.",
            "Die Achse fegt einen Kegel: die Präzession."],
      verdict="HOLDS als Näherung des schnellen Kreisels; L ⊥ r, F",
      footer="Die Achse antwortet seitwärts."),
 dict(tongue="Russian", title="Гироскопическая прецессия",
      subtitle="Момент силы поворачивает момент импульса вбок",
      body=["Гравитация действует на наклонную ось.",
            "L поворачивается к моменту, а не вниз.",
            "Ось описывает конус: это прецессия."],
      verdict="HOLDS как приближение быстрого волчка; L ⊥ r, F",
      footer="Ось отвечает вбок."),
 dict(tongue="Mandarin", title="陀螺进动",
      subtitle="力矩使角动量侧向转动",
      body=["重力对倾斜的轴施加力矩。",
            "L转向力矩，而非向下。",
            "轴扫过一个圆锥：这就是进动。"],
      verdict="HOLDS：作为快速陀螺的近似。L ⊥ r, F",
      footer="轴侧向作答。"),
]
assert [t["tongue"] for t in T] == EXPECTED_ORDER
for i, t in enumerate(T):
    t["seat"] = SEATS[i]

def base():
    img = Image.new("RGB", (W, H), E.OBSIDIAN)
    neb = Image.new("RGB", (W, H), (0, 0, 0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300, H-420, 420, H+200], fill=(40, 8, 66))
    nd.ellipse([W-420, H-420, W+300, H+200], fill=(4, 52, 34))
    nd.ellipse([-260, -260, 380, 300], fill=(26, 10, 52))
    nd.ellipse([W-380, -260, W+260, 300], fill=(6, 40, 30))
    img = Image.blend(img, Image.blend(
        img, neb.filter(ImageFilter.GaussianBlur(120)), 0.6), 0.85)
    d = ImageDraw.Draw(img)
    d.rectangle([26, 26, W-26, H-26], outline=E.GOLD, width=3)
    d.rectangle([42, 42, W-42, H-42], outline=E.GOLD, width=1)
    for cx, cy in [(42,42),(W-42,42),(42,H-42),(W-42,H-42)]:
        E.star(d, cx, cy, 20, E.GOLD_BRIGHT, points=4)
    return img, d

def head(d, t):
    face, rtl, native = FACES[t["tongue"]]
    E.draw_block(d, 215, 86, ["LEX", "STELLARRVM", "FAMILIA"],
                 E.SERIF, 30, E.GOLD, leading=40)
    E.draw_block(d, W-215, 86, ["GYROSCOPIC", "TWELVE TONGUES",
                 f"{t['seat']} · {t['tongue'].upper()}"], E.SERIF, 30,
                 E.GOLD, leading=40)
    ts = E.fit_size(d, t["title"], face, 68, 1240, rtl)
    E.draw_center(d, W//2, 200, t["title"], face, ts, E.GOLD_BRIGHT, rtl)
    d.line([300, 258, 620, 258], fill=E.GOLD, width=2)
    d.line([980, 258, 1300, 258], fill=E.GOLD, width=2)
    E.star(d, 286, 258, 10, E.GOLD, points=4)
    E.star(d, 1314, 258, 10, E.GOLD, points=4)
    ss = E.fit_size(d, t["subtitle"], face, 36, 1240, rtl)
    E.draw_center(d, W//2, 308, t["subtitle"], face, ss, E.CREAM, rtl)
    E.draw_center(d, W//2, 372, f"{t['seat']} · {t['tongue'].upper()} · {native}",
                  face, 30, E.GOLD, rtl)
    E.draw_center(d, W//2, 420, "TIER: CONSTRUCTED", E.SERIF, 24,
                  (170, 160, 140))
    return face, rtl

def arrow(d, p0, p1, fill, width=6, head=20):
    d.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1]-p0[1], p1[0]-p0[0])
    for da in (2.65, -2.65):
        d.line([p1, (p1[0]+head*math.cos(ang+da),
                     p1[1]+head*math.sin(ang+da))], fill=fill, width=width)

def dashed(d, p0, p1, fill, width=3, dash=16, gap=12):
    total = math.hypot(p1[0]-p0[0], p1[1]-p0[1]); n = int(total//(dash+gap))+1
    for i in range(n):
        a, b = i*(dash+gap)/total, min(1.0, (i*(dash+gap)+dash)/total)
        d.line([(p0[0]+(p1[0]-p0[0])*a, p0[1]+(p1[1]-p0[1])*a),
                (p0[0]+(p1[0]-p0[0])*b, p0[1]+(p1[1]-p0[1])*b)],
               fill=fill, width=width)

def diagram(d):
    """MECHANISM: counted ring 1-12 + anchor 13 at the pivot; top
    schematic inside — cone, spin, torque, L. Returns labels."""
    cx, cy, R = W//2, 880, 360
    labels = []
    for i in range(12):
        a = -math.pi/2 + i*2*math.pi/12
        x, y = cx+R*math.cos(a), cy+R*math.sin(a)
        d.ellipse([x-38, y-38, x+38, y+38], fill=(28, 24, 40),
                  outline=E.GOLD, width=3)
        E.draw_center(d, x, y, str(i+1), E.SERIF_BOLD, 32, E.GOLD_BRIGHT)
        labels.append(i+1)
    assert labels == list(range(1, 13))
    d.ellipse([cx-R, cy-R, cx+R, cy+R], outline=(90, 78, 52), width=2)

    # MECHANISM: pivot = anchor seat; axis tilted theta=25 degrees.
    P = (cx, cy+140)
    th = math.radians(25)
    axis = (math.sin(th), -math.cos(th))       # spin-axis direction
    perp = (math.cos(th), math.sin(th))        # disc-plane direction
    def along(dist, base=P):
        return (base[0]+dist*axis[0], base[1]+dist*axis[1])
    A = along(340)                              # axis tip on the cone
    C = along(185)                              # centre of mass / disc
    # cone: tip circle projected as ellipse + faint generators
    d.ellipse([cx-(A[0]-cx), A[1]-34, cx+(A[0]-cx), A[1]+34],
              outline=E.PURPLE, width=3)
    dashed(d, P, (cx-(A[0]-cx), A[1]), (120, 90, 170), width=2)
    dashed(d, P, (cx, A[1]+34), (120, 90, 170), width=2)
    dashed(d, P, (cx, A[1]-40), E.GOLD, width=3)   # vertical (Omega seat)
    # precession arrow on the cone's front arc, moving rightward
    pts = []
    for k in range(41):
        a = math.radians(165 - k*(150/40))
        pts.append((cx+(A[0]-cx)*math.cos(a), A[1]+34*math.sin(a)))
    d.line(pts, fill=E.PURPLE, width=5)
    arrow(d, pts[-4], pts[-1], E.PURPLE, width=5, head=18)
    E.draw_center(d, cx-38, A[1]-72, "Ω", E.SERIF_BOLD, 40, E.PURPLE)
    # top body: disc perpendicular to the axis, stem, knob
    disc = []
    for k in range(73):
        a = 2*math.pi*k/72
        disc.append((C[0]+155*math.cos(a)*perp[0]+42*math.sin(a)*axis[0],
                     C[1]+155*math.cos(a)*perp[1]+42*math.sin(a)*axis[1]))
    d.polygon(disc, fill=(34, 28, 58), outline=E.GOLD_BRIGHT)
    d.line(disc+[disc[0]], fill=E.GOLD_BRIGHT, width=4)
    inner = [(C[0]+105*math.cos(2*math.pi*k/72)*perp[0]
              +28*math.sin(2*math.pi*k/72)*axis[0],
              C[1]+105*math.cos(2*math.pi*k/72)*perp[1]
              +28*math.sin(2*math.pi*k/72)*axis[1]) for k in range(73)]
    d.line(inner, fill=E.GOLD, width=2)
    d.line([P, A], fill=E.GOLD_BRIGHT, width=7)
    d.ellipse([A[0]-17, A[1]-17, A[0]+17, A[1]+17], fill=(40, 34, 22),
              outline=E.GOLD_BRIGHT, width=3)
    # spin arrow around the disc
    pts = []
    for k in range(51):
        a = -0.5 + k*(3.4/50)
        pts.append((C[0]+185*math.cos(a)*perp[0]+56*math.sin(a)*axis[0],
                    C[1]+185*math.cos(a)*perp[1]+56*math.sin(a)*axis[1]))
    d.line(pts, fill=E.GREEN, width=5)
    arrow(d, pts[-4], pts[-1], E.GREEN, width=5, head=18)
    E.draw_center(d, C[0]-225, C[1]-58, "ω", E.SERIF_BOLD, 42, E.GREEN)
    # L vector along the axis beyond the tip
    arrow(d, along(360), along(416), E.GOLD_BRIGHT, width=7, head=22)
    lp = along(434)
    E.draw_center(d, lp[0]-34, lp[1]+4, "L", E.SERIF_BOLD, 44, E.GOLD_BRIGHT)
    # torque arrow: tangent seat at the tip, perpendicular to L's plane
    t0 = (A[0]+26, A[1]+30); t1 = (A[0]+96, A[1]+128)
    arrow(d, t0, t1, (240, 120, 120), width=7, head=22)
    E.draw_center(d, t1[0]+34, t1[1]-52, "τ", E.SERIF_BOLD, 46,
                  (240, 120, 120))
    # gravity at the centre of mass + r seat along the stem
    arrow(d, (C[0]+6, C[1]+34), (C[0]+6, C[1]+138), E.CREAM, width=6, head=20)
    E.draw_center(d, C[0]+52, C[1]+92, "mg", E.SERIF_BOLD, 34, E.CREAM)
    rp = along(96)
    E.draw_center(d, rp[0]-52, rp[1]+6, "r", E.SERIF_BOLD, 36, E.CREAM)
    # theta arc drawn last over the disc so the tilt seat stays legible
    pts = [(P[0]+132*math.sin(math.radians(a)),
            P[1]-132*math.cos(math.radians(a))) for a in range(0, 26, 2)]
    d.line(pts, fill=E.CREAM, width=3)
    E.draw_center(d, P[0]+34, P[1]-150, "θ", E.SERIF_BOLD, 36, E.CREAM)
    # anchor 13 at the pivot
    d.ellipse([P[0]-58, P[1]-58, P[0]+58, P[1]+58], fill=(40, 34, 22),
              outline=E.GOLD, width=3)
    E.draw_center(d, P[0], P[1]-18, "13", E.SERIF_BOLD, 46, E.GOLD_BRIGHT)
    E.draw_center(d, P[0], P[1]+28, "ANCHOR", E.SERIF, 19, E.CREAM)
    E.draw_center(d, cx, cy+258, FORMULA, E.SERIF_BOLD, 38, E.CREAM)
    E.draw_center(d, cx, cy+302, TAU_LINE, E.SERIF, 30, E.GOLD_BRIGHT)
    return labels + [13]

def body_panel(d, t, face, rtl, y0=1330):
    E.panel(d, [110, y0, W-110, y0+430], E.GOLD)
    y = y0 + 54
    for line in t["body"]:
        s = E.fit_size(d, line, face, 35, 1280, rtl)
        E.draw_center(d, W//2, y, line, face, s, E.CREAM, rtl); y += 54
    vs = E.fit_size(d, t["verdict"], face, 34, 1280, rtl)
    E.draw_center(d, W//2, y+8, t["verdict"], face, vs, E.GREEN, rtl)
    E.draw_center(d, W//2, y+72, TABVLA, E.SERIF_BOLD, 34, E.GOLD_BRIGHT)
    E.draw_center(d, W//2, y+118,
                  "English ordinal bank · correspondence tier",
                  E.SERIF, 23, (170, 160, 140))
    fs = E.fit_size(d, t["footer"], face, 32, 1280, rtl)
    E.draw_center(d, W//2, y0+478, t["footer"], face, fs, E.GOLD_BRIGHT, rtl)
    E.draw_center(d, W//2, y0+528,
        "All Rights Reserved without Prejudice.", E.SERIF, 26, E.GOLD)
    E.draw_center(d, W//2, y0+564,
        "Under the Authority of the Living Man, standing in his Reservation.",
        E.SERIF, 24, E.GOLD)
    E.draw_center(d, W//2, y0+606,
        "© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93",
        E.SERIF, 24, (170, 160, 140))

def plate(t):
    img, d = base(); face, rtl = head(d, t)
    labels = diagram(d)
    body_panel(d, t, face, rtl)
    return img, labels

def contact(images, path):
    cw, chh = 640, 800
    sheet = Image.new("RGB", (cw*3+80, chh*4+220), E.OBSIDIAN)
    sd = ImageDraw.Draw(sheet)
    sd.rectangle([20, 20, sheet.width-20, sheet.height-20],
                 outline=E.GOLD, width=3)
    E.draw_center(sd, sheet.width//2, 78, "GYROSCOPIC PRECESSION",
                  E.SERIF_BOLD, 44, E.GOLD_BRIGHT)
    E.draw_center(sd, sheet.width//2, 134,
                  "IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",
                  E.SERIF, 34, E.GOLD)
    for i, img in enumerate(images):
        sheet.paste(img.resize((cw-16, chh-16)), (40+(i % 3)*cw, 180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out = os.path.join(HERE, "plates"); os.makedirs(out, exist_ok=True)
    manifest = {"policy": "Deep Dive plates in all Twelve Tongues "
                          "(founder order 2026-12-24)",
                "plate": "GYROSCOPIC PRECESSION",
                "verdict_line": "Fast-top formula HOLDS as approximation; "
                                "L turns perpendicular to r and F",
                "formula": FORMULA, "tau_line": TAU_LINE,
                "tabvla": {"PRECESSION": ordinal("PRECESSION"),
                           "GYROSCOPE": ordinal("GYROSCOPE"),
                           "bank": "English ordinal", "tier": "correspondence"},
                "translation_tier": "CONSTRUCTED",
                "order": EXPECTED_ORDER,
                "rtl_tongues": ["Hebrew", "Arabic"], "tongues": []}
    images = []
    for t in T:
        img, labels = plate(t)
        assert labels == list(range(1, 14)), labels
        name = f"PLATE-GYROSCOPIC-PRECESSION-{t['seat']}-{t['tongue'].upper()}.png"
        p = os.path.join(out, name); img.save(p); images.append(img)
        face, rtl, native = FACES[t["tongue"]]
        manifest["tongues"].append({"seat": t["seat"], "tongue": t["tongue"],
            "face": face, "rtl": rtl, "file": f"plates/{name}",
            "size": [W, H], "counted_labels": labels,
            "sha256": hashlib.sha256(open(p, "rb").read()).hexdigest()})
        print(name, labels)
    cname = "PLATE-GYROSCOPIC-PRECESSION-TWELVE-TONGUES-CONTACT-SHEET.png"
    size = contact(images, os.path.join(out, cname))
    manifest["contact_sheet"] = {"file": f"plates/{cname}", "size": list(size),
        "grid": "3x4",
        "sha256": hashlib.sha256(
            open(os.path.join(out, cname), "rb").read()).hexdigest()}
    checked, bad = E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing", bad[:10])
    assert not bad
    manifest["cmap_guard"] = {"chars_checked": checked, "missing": 0}
    json.dump(manifest, open(os.path.join(HERE, "SEAL-MANIFEST.json"), "w"),
              indent=2, ensure_ascii=False)
    print("sealed manifest written")

if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
