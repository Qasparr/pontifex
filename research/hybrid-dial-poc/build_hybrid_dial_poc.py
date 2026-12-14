#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: HORA CERTA · LITTERAE SEPARATAE · LVX RENATA — their first
# and third mottos (Hcc Laborie, Learning Latin, 2026-12-13) with our
# layer law seated between them, as the synergy seat proposed.
#
# BUILD_HYBRID_DIAL_POC.PY — the mosaic course dial, proof of concept.
# Founder's order 2026-12-14 16:57 EST: "Do it, credit their work along
# with our implementation of it and show them how it helped ours and
# how ours may help theirs? Use whatever visuals necessary."
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM:
#   GEAR 1 — SHADOW LAW (theirs, credited). Vertical south wall at
#     latitude phi: style parallel to earth's axis, 90-phi from wall;
#     hour lines tan(theta) = cos(phi) tan(H), H = 15 deg/hr apparent
#     solar time. Recomputed here, never copied from a render.
#   GEAR 2 — COURSE SELECTOR (ours, CONSTRUCTED tier). Eight arcs for
#     CLEO courses 6-13 inside the hour fan. POC law: course peaks at
#     the meridian — course_float = 6 + 7*(1 - |AST-12|/5), rounded,
#     clamped 6..13 — so the shadow line lights the noon course 13
#     (Sanskrit seat) and the fan-edge course 6 at VII and V. The law
#     is printed as constructed; a surveyed wall may re-seat it.
#   GEAR 3 — CLOCK CORRECTION. Apparent solar time to clock: equation
#     of time (standard approximation, +-1 min) + longitude inside the
#     zone (4 min/deg) + DST by statute. Printed on the instrument,
#     never hidden — solar honesty with its table beside it.
#   GEAR 4 — THELEMIC DATE CALIBRATION. Faces computed DE421 via the
#     house mechanism doctrine_date.py (skill doctrine-date-format,
#     Clock Alignment amendment) — Sol/Luna apparent ecliptic
#     longitude of date, 13 Moon / 28 Day count, Anno V:xii e.n.
#   GEAR 5 — TOLERANCE TEST. Invert the shadow angle under perturbed
#     phi (+-0.05 deg survey tolerance) and reading error (+-0.25 deg
#     mosaic edge) across the fan; recovered-time error in minutes
#     against the stated +-5 min apparent tolerance. Kill condition
#     stands from the synergy seat: >10 min at a solstice after EoT
#     correction on a surveyed build fails the instrument seat.
# DOCTRINE: credit entire both directions. Their wall gave our dial
#   a shadow law, legibility, and permanence; our courses give their
#   wall a teaching office, a date calibration, and a tolerance proof.
#   Neither instrument is claimed built. The POC proves geometry and
#   readout, not masonry.
# =====================================================================

import json
import math
import os
import sys
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.expanduser(
    "~/workspace/custom-skills/doctrine-date-format"))
from doctrine_date import doctrine_date  # noqa: E402  DE421 house road

from PIL import Image, ImageDraw, ImageFont  # noqa: E402
from fpdf import FPDF, XPos, YPos  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PLATES = os.path.join(HERE, "plates")
TZ = ZoneInfo("America/Detroit")
PHI = 42.29            # Kalamazoo latitude, founder's seat
LON = -85.58           # Kalamazoo longitude
TZ_MERIDIAN = -75.0    # EST meridian; EDT handled as +60 min statute
ROMAN = {7: "VII", 8: "VIII", 9: "IX", 10: "X", 11: "XI", 12: "XII",
         13: "I", 14: "II", 15: "III", 16: "IIII", 17: "V"}
COURSE_TONGUES = {6: "Arabic", 7: "course 7", 8: "course 8",
                  9: "course 9", 10: "course 10", 11: "course 11",
                  12: "course 12", 13: "Sanskrit"}
MOTTOS_THEIRS = ["HORA CERTA HOMO INCERTVS",
                 "PLVS QVAM HERI MINVS QVAM CRAS",
                 "POST TENEBRAS LVX RENATA",
                 "ROTA FORTVNAE NVNQVAM STAT"]
MOTTO_RING = "HORA CERTA · LITTERAE SEPARATAE · LVX RENATA"


# ---------------- GEARS 1-3: shadow law, selector, correction -------
def hour_angle_deg(ast_hours):
    """Shadow-line angle from noon line, degrees. tan th = cos phi tan H."""
    H = math.radians(15.0 * (ast_hours - 12.0))
    return math.degrees(math.atan(math.cos(math.radians(PHI)) * math.tan(H)))


def invert_theta(theta_deg, phi_deg=PHI):
    """Recover apparent solar time (hours) from a read shadow angle."""
    H = math.atan(math.tan(math.radians(theta_deg)) /
                  math.cos(math.radians(phi_deg)))
    return 12.0 + math.degrees(H) / 15.0


def eot_minutes(day_of_year):
    """Equation of time, apparent minus mean, standard approximation."""
    B = math.radians(360.0 / 365.0 * (day_of_year - 81))
    return 9.87 * math.sin(2 * B) - 7.53 * math.cos(B) - 1.5 * math.sin(B)


def clock_to_ast(dt_local):
    """Civil clock -> apparent solar time hours (EoT + longitude + DST)."""
    dst = 60.0 if dt_local.dst() and dt_local.dst() != timedelta(0) else 0.0
    corr_min = (eot_minutes(dt_local.timetuple().tm_yday)
                + 4.0 * (LON - TZ_MERIDIAN) - dst)
    clock_h = dt_local.hour + dt_local.minute / 60.0 + dt_local.second / 3600.0
    return clock_h + corr_min / 60.0, corr_min


def course_at(ast_hours):
    """POC selector law (CONSTRUCTED): 13 at meridian, 6 at fan edges."""
    f = 6.0 + 7.0 * max(0.0, 1.0 - abs(ast_hours - 12.0) / 5.0)
    return max(6, min(13, round(f))), round(f, 2)


def tolerance_test():
    """GEAR 5: recovered-time error under survey + reading perturbation."""
    rows, worst = [], 0.0
    for ast in [7 + 0.5 * i for i in range(21)]:       # VII..V half-hours
        th = hour_angle_deg(ast)
        errs = []
        for dphi in (-0.05, 0.05):
            errs.append(abs(invert_theta(th, PHI + dphi) - ast) * 60)
        for dth in (-0.25, 0.25):
            errs.append(abs(invert_theta(th + dth) - ast) * 60)
        worst = max(worst, max(errs))
        rows.append({"ast": ast, "theta_deg": round(th, 2),
                     "err_phi_min": round(max(errs[:2]), 2),
                     "err_read_min": round(max(errs[2:]), 2)})
    return rows, round(worst, 2)


# ---------------- presets: DE421 faces + readouts -------------------
PRESETS = [
    ("Today — build day", datetime(2026, 12, 14, 10, 30, tzinfo=TZ)),
    ("Today — meridian", datetime(2026, 12, 14, 12, 0, tzinfo=TZ)),
    ("Winter solstice 2026", datetime(2026, 12, 21, 12, 0, tzinfo=TZ)),
    ("Vernal equinox 2027", datetime(2027, 3, 20, 12, 0, tzinfo=TZ)),
    ("Summer solstice 2027", datetime(2027, 6, 21, 10, 30, tzinfo=TZ)),
    ("Their horizon — winter solstice 2027",
     datetime(2027, 12, 21, 12, 0, tzinfo=TZ)),
]


def preset_data():
    out = []
    for label, dt in PRESETS:
        ast, corr = clock_to_ast(dt)
        course, cf = course_at(ast)
        face = doctrine_date(dt)
        out.append({
            "label": label, "civil": dt.isoformat(),
            "ast_hours": round(ast, 3), "correction_min": round(corr, 1),
            "theta_deg": round(hour_angle_deg(ast), 2),
            "course": course, "course_float": cf,
            "thelemic_face": face["face"], "anno": face["anno"],
            "count": face["count"], "dies": face["dies"],
            "sol": face["sol"], "luna": face["luna"],
        })
    return out


# ---------------- plates (house-drawn; theirs credited, not copied) -
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def draw_dial(d, cx, cy, R, ast, course, title, subtitle, face_line):
    """One mosaic course dial: hour fan, course arcs, shadow, mottos."""
    # mosaic field
    d.rounded_rectangle([cx - R - 90, cy - R - 150, cx + R + 90,
                         cy + R + 240], 24, fill=(243, 236, 218),
                        outline=(120, 40, 40), width=6)
    d.rounded_rectangle([cx - R - 70, cy - R - 130, cx + R + 70,
                         cy + R + 220], 18, outline=(184, 134, 11), width=3)
    # course arcs 6..13 (concentric, selected lit)
    for i, c in enumerate(range(6, 14)):
        r = R * (0.42 + 0.075 * i)
        lit = (c == course)
        d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360,
              fill=(178, 34, 34) if lit else (150, 140, 120),
              width=14 if lit else 4)
        lx = cx + r * math.cos(math.radians(195))
        ly = cy + r * math.sin(math.radians(195))
        d.text((lx - 14, ly - 12), str(c), font=F(SANS, 26),
               fill=(178, 34, 34) if lit else (90, 80, 60))
    # hour fan VII..V
    for h in range(7, 18):
        th = math.radians(hour_angle_deg(h))
        x2, y2 = cx + R * math.sin(th), cy - R * math.cos(th)
        d.line([cx, cy, x2, y2], fill=(40, 35, 30), width=4)
        nx, ny = cx + (R + 38) * math.sin(th), cy - (R + 38) * math.cos(th)
        t = ROMAN[h]
        d.text((nx - 10 * len(t), ny - 16), t, font=F(SERIFB, 34),
               fill=(40, 35, 30))
    # shadow wedge at apparent time (clamped to fan)
    ast_c = max(7.0, min(17.0, ast))
    th = math.radians(hour_angle_deg(ast_c))
    for wdt, col in [(26, (60, 55, 70)), (10, (25, 22, 35))]:
        d.line([cx, cy, cx + R * 0.98 * math.sin(th),
                cy - R * 0.98 * math.cos(th)], fill=col, width=wdt)
    # gnomon root + Cleopatra 5 centre
    d.ellipse([cx - 46, cy - 46, cx + 46, cy + 46], fill=(184, 134, 11),
              outline=(90, 60, 10), width=4)
    for k, v in enumerate("AEIOU"):
        a = math.radians(-90 + 72 * k)
        d.text((cx + 28 * math.cos(a) - 9, cy + 28 * math.sin(a) - 13),
               v, font=F(SERIFB, 26), fill=(60, 40, 5))
    # titles, motto ring, face, credit
    d.text((cx, cy - R - 118), title, font=F(SERIFB, 40),
           fill=(90, 30, 30), anchor="ma")
    d.text((cx, cy + R + 62), MOTTO_RING, font=F(SERIFB, 34),
           fill=(90, 30, 30), anchor="ma")
    d.text((cx, cy + R + 108), subtitle, font=F(SANS, 27),
           fill=(50, 45, 40), anchor="ma")
    # face wraps on the comma before dies so nothing clips the field
    parts = face_line.split(", dies")
    d.text((cx, cy + R + 144), parts[0] + ",", font=F(SANS, 24),
           fill=(50, 45, 40), anchor="ma")
    if len(parts) > 1:
        d.text((cx, cy + R + 178), "dies" + parts[1], font=F(SANS, 24),
               fill=(50, 45, 40), anchor="ma")


def plate_for(p, idx):
    W, H = 1500, 1580
    img = Image.new("RGB", (W, H), (32, 28, 38))
    d = ImageDraw.Draw(img)
    ast = p["ast_hours"]
    hh, mm = int(ast), int(round((ast % 1) * 60))
    sub = (f"{p['label']} · apparent solar {hh:02d}:{mm:02d} · "
           f"course {p['course']} lit · correction {p['correction_min']:+.1f} min")
    draw_dial(d, W // 2, 720, 520, ast, p["course"],
              "THE MOSAIC COURSE DIAL — POC", sub, p["thelemic_face"])
    d.text((W // 2, H - 58),
           "Wall + mottos: Hcc Laborie (Learning Latin) · courses + "
           "calibration: house implementation",
           font=F(SANS, 24), fill=(220, 210, 190), anchor="ma")
    path = os.path.join(PLATES, f"PLATE-POC-{idx}-{p['label'].split(' ')[0].upper()}.png")
    img.save(path)
    return path


def plate_mutual():
    """Credit plate: how theirs helped ours / ours may help theirs."""
    W, H = 1500, 1100
    img = Image.new("RGB", (W, H), (243, 236, 218))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([30, 30, W - 30, H - 30], 24,
                       outline=(120, 40, 40), width=6)
    d.text((W // 2, 70), "CREDIT ENTIRE — TWO HOUSES, ONE WALL",
           font=F(SERIFB, 44), fill=(90, 30, 30), anchor="ma")
    left = ["THEIRS — Hcc Laborie, Learning Latin",
            "mosaic wall, hour fan VII–V,",
            "four Latin mottos, solstice horizon",
            "",
            "HOW THEIRS HELPED OURS",
            "· a shadow law our dial never had",
            "· single-glance legibility",
            "· wall permanence, solar honesty",
            "· motto integration as composition"]
    right = ["OURS — house implementation",
             "CLEO courses 6–13 as arcs,",
             "shadow as course selector,",
             "Thelemic date calibration ring",
             "",
             "HOW OURS MAY HELP THEIRS",
             "· a teaching office for the wall",
             "· date face: Sol · Luna · Moon/Day",
             "· tolerance proof, EoT table",
             "· surveyed geometry, kill condition"]
    for x, col in [(90, left), (790, right)]:
        y = 180
        for line in col:
            bold = line.isupper() and len(line) > 4
            d.text((x, y), line, font=F(SERIFB if bold else SANS, 32),
                   fill=(60, 30, 30) if bold else (50, 45, 40))
            y += 52
    d.text((W // 2, H - 110), MOTTO_RING, font=F(SERIFB, 36),
           fill=(90, 30, 30), anchor="ma")
    d.text((W // 2, H - 62),
           "Neither dial is claimed built. The POC proves geometry and readout.",
           font=F(SANS, 26), fill=(50, 45, 40), anchor="ma")
    path = os.path.join(PLATES, "PLATE-POC-CREDIT.png")
    img.save(path)
    return path


# ---------------- interactive HTML ----------------------------------
def build_html(presets, tol_rows, worst):
    data = json.dumps({"presets": presets, "phi": PHI, "lon": LON,
                       "worst_min": worst})
    html = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>The Mosaic Course Dial — Hybrid POC</title>
<style>
body{background:#201c26;color:#ece2cc;font-family:Georgia,serif;margin:0;padding:24px}
h1{color:#e8c87a;text-align:center} .sub{text-align:center;color:#cbb}
.wrap{display:flex;gap:24px;flex-wrap:wrap;justify-content:center}
.panel{background:#2c2636;border:1px solid #8a6d2f;border-radius:14px;padding:18px;max-width:520px}
button{background:#5a1e1e;color:#f3ecda;border:1px solid #b8860b;border-radius:8px;
 padding:8px 12px;margin:4px;cursor:pointer;font-family:Georgia,serif}
input[type=range]{width:100%} .read{font-size:1.05em;line-height:1.55}
.credit{font-size:.95em;line-height:1.5} b{color:#e8c87a}
</style></head><body>
<h1>THE MOSAIC COURSE DIAL — HYBRID PROOF OF CONCEPT</h1>
<p class="sub">HORA CERTA · LITTERAE SEPARATAE · LVX RENATA<br>
Wall, hour fan and mottos credited to <b>Hcc Laborie</b> (Learning Latin);
courses, selector and Thelemic calibration are the house implementation.</p>
<div class="wrap">
<div class="panel"><canvas id="dial" width="640" height="640"></canvas></div>
<div class="panel">
<div id="presets"></div>
<label>Hour of day (civil clock, America/Detroit)
<input id="hour" type="range" min="5" max="20" step="0.05" value="10.5"></label>
<label>Day of year <input id="doy" type="range" min="1" max="365" step="1" value="348"></label>
<div class="read" id="read"></div>
<hr><div class="credit">
<p><b>How theirs helped ours:</b> a shadow law our dial never had,
single-glance legibility, wall permanence, solar honesty, motto
integration as composition.</p>
<p><b>How ours may help theirs:</b> a teaching office for the wall —
the shadow selects the vowel course; a Thelemic date calibration
(Sol · Luna · dies · Moon/Day · Anno, DE421 faces on the presets);
an equation-of-time correction table; surveyed geometry with stated
tolerances and a kill condition.</p>
<p>Neither dial is claimed built. This POC proves geometry and
readout at Kalamazoo φ=42.29°, λ=−85.58°. Tolerance test worst
recovered-time error: <b id="worst"></b> min against ±5 min stated.</p>
<p>All Rights Reserved without Prejudice. Under the Authority of the
Living Man, standing in his Reservation. 93 — Live, Love, and let
Love, Live.</p></div></div></div>
<script>
const DATA = __DATA__;
const PHI=DATA.phi, LON=DATA.lon;
const ROMAN={7:'VII',8:'VIII',9:'IX',10:'X',11:'XI',12:'XII',13:'I',14:'II',15:'III',16:'IIII',17:'V'};
let faceLine = DATA.presets[0].thelemic_face;
function theta(ast){const H=15*(ast-12)*Math.PI/180;
 return Math.atan(Math.cos(PHI*Math.PI/180)*Math.tan(H))*180/Math.PI;}
function eot(doy){const B=2*Math.PI/365*(doy-81);
 return 9.87*Math.sin(2*B)-7.53*Math.cos(B)-1.5*Math.sin(B);}
function course(ast){const f=6+7*Math.max(0,1-Math.abs(ast-12)/5);
 return Math.max(6,Math.min(13,Math.round(f)));}
function fmt(h){const hh=Math.floor(h),mm=Math.round((h-hh)*60);
 return String(hh).padStart(2,'0')+':'+String(mm).padStart(2,'0');}
function draw(){
 const hour=parseFloat(document.getElementById('hour').value);
 const doy=parseInt(document.getElementById('doy').value);
 const dst=(doy>=70&&doy<=308)?60:0; // approx statute seat, labelled
 const corr=eot(doy)+4*(LON+75)-dst;
 const ast=hour+corr/60, c=course(ast);
 const cv=document.getElementById('dial'),x=cv.getContext('2d');
 x.clearRect(0,0,640,640);x.fillStyle='#f3ecda';
 x.beginPath();x.roundRect(20,20,600,600,24);x.fill();
 x.strokeStyle='#782828';x.lineWidth=5;x.stroke();
 const cx=320,cy=380,R=250;
 for(let i=0;i<8;i++){const r=R*(0.42+0.075*i),lit=(6+i===c);
  x.beginPath();x.arc(cx,cy,r,Math.PI,2*Math.PI);
  x.strokeStyle=lit?'#b22222':'#968c78';x.lineWidth=lit?12:3;x.stroke();
  x.fillStyle=lit?'#b22222':'#5a503c';x.font='20px Georgia';
  x.fillText(String(6+i),cx+r*Math.cos(3.4)-8,cy+r*Math.sin(3.4));}
 x.font='bold 26px Georgia';
 for(let h=7;h<=17;h++){const t=theta(h)*Math.PI/180;
  x.beginPath();x.moveTo(cx,cy);
  x.lineTo(cx+R*Math.sin(t),cy-R*Math.cos(t));
  x.strokeStyle='#28231e';x.lineWidth=3;x.stroke();
  x.fillStyle='#28231e';
  x.fillText(ROMAN[h],cx+(R+26)*Math.sin(t)-14,cy-(R+26)*Math.cos(t)+8);}
 const tc=theta(Math.max(7,Math.min(17,ast)))*Math.PI/180;
 x.beginPath();x.moveTo(cx,cy);
 x.lineTo(cx+R*0.98*Math.sin(tc),cy-R*0.98*Math.cos(tc));
 x.strokeStyle='rgba(30,26,45,.85)';x.lineWidth=16;x.stroke();
 x.beginPath();x.arc(cx,cy,40,0,7);x.fillStyle='#b8860b';x.fill();
 x.fillStyle='#3c2805';x.font='bold 20px Georgia';
 'AEIOU'.split('').forEach((v,k)=>{const a=-Math.PI/2+72*k*Math.PI/180;
  x.fillText(v,cx+24*Math.cos(a)-7,cy+24*Math.sin(a)+7);});
 x.fillStyle='#5a1e1e';x.font='bold 24px Georgia';x.textAlign='center';
 x.fillText('HORA CERTA · LITTERAE SEPARATAE · LVX RENATA',cx,600);
 x.textAlign='left';
 document.getElementById('read').innerHTML=
  'Civil clock <b>'+fmt(hour)+'</b> · correction <b>'+corr.toFixed(1)+
  ' min</b> (EoT + longitude + statute)<br>Apparent solar time <b>'+
  fmt(ast)+'</b> · shadow angle <b>'+theta(ast).toFixed(2)+'°</b><br>'+
  'Course lit by shadow: <b>'+c+'</b> of 6–13<br>Thelemic calibration: '+
  faceLine;
}
const box=document.getElementById('presets');
DATA.presets.forEach(p=>{const b=document.createElement('button');
 b.textContent=p.label;b.onclick=()=>{faceLine=p.thelemic_face;
  const d=new Date(p.civil);
  document.getElementById('hour').value=d.getHours()+d.getMinutes()/60;
  const start=new Date(d.getFullYear(),0,0);
  document.getElementById('doy').value=
   Math.floor((d-start)/86400000);draw();};box.appendChild(b);});
document.getElementById('worst').textContent=DATA.worst_min;
document.getElementById('hour').oninput=draw;
document.getElementById('doy').oninput=draw;
draw();
</script></body></html>"""
    html = html.replace("__DATA__", data)
    path = os.path.join(HERE, "hybrid-dial-poc.html")
    with open(path, "w") as f:
        f.write(html)
    return path


# ---------------- document (MD + Teacher's PDF) ---------------------
def sections(presets, tol_rows, worst):
    p0 = presets[0]
    tol_lines = "\n".join(
        f"- AST {r['ast']:.1f}h · θ {r['theta_deg']:+.2f}° · "
        f"φ-error {r['err_phi_min']:.2f} min · read-error "
        f"{r['err_read_min']:.2f} min" for r in tol_rows[::2])
    preset_lines = "\n".join(
        f"- {p['label']}: civil {p['civil'][:16]} · apparent solar "
        f"{p['ast_hours']:.2f}h · correction {p['correction_min']:+.1f} min "
        f"· θ {p['theta_deg']:+.2f}° · course {p['course']} · "
        f"{p['thelemic_face']}" for p in presets)
    return [
        ("I. THE COMMISSION AND THE CREDIT",
         "Founder's order, 2026-12-14 16:57 EST: build the hybrid dial "
         "proof of concept, credit their work along with our "
         "implementation, show how theirs helped ours and how ours may "
         "help theirs, visuals as necessary. CREDIT ENTIRE: the mosaic "
         "vertical wall sundial, its hour fan VII–V, its four Latin "
         "mottos (HORA CERTA HOMO INCERTVS · PLVS QVAM HERI MINVS QVAM "
         "CRAS · POST TENEBRAS LVX RENATA · ROTA FORTVNAE NVNQVAM STAT) "
         "and its winter-solstice-2027 build horizon are the work of "
         "Hcc Laborie, posted to the Learning Latin group 2026-12-13, "
         "audited in THEIR SUNDIAL VS OURS (pontifex 81bd377). The "
         "course arcs, shadow selector, Thelemic date calibration, "
         "tolerance proof and this POC are the house implementation "
         "under the founder's Flagpole. Neither dial is claimed built; "
         "the POC proves geometry and readout, not masonry."),
        ("II. HOW THEIRS HELPED OURS",
         "Our dial family (Final 13 Layer Dial, CLEO petals, Cleopatra "
         "watch) had layer law and 140 seats but NO shadow law at all — "
         "nothing on it was cast by the sun, printed plainly in the "
         "audit. Their wall supplies exactly the missing office: a "
         "gnomon style parallel to the earth's axis (47.71° from a "
         "Kalamazoo wall), hour lines by tan θ = cos φ · tan H, "
         "single-glance legibility in eleven numerals, motto "
         "integration as composition, and permanence no battery "
         "matches. The synergy seat exists because their instrument "
         "was honest about the sun."),
        ("III. HOW OURS MAY HELP THEIRS",
         "Their wall tells the hour and speaks in mottos; it does not "
         "teach, date, or prove. The house implementation offers: "
         "(1) a teaching office — eight arcs for CLEO courses 6–13 "
         "inside the hour fan, the shadow itself selecting the course "
         "of the hour, petal seats inlaid as mosaic cells; (2) a "
         "Thelemic date calibration ring — Sol and Luna apparent "
         "ecliptic longitude from DE421, dies, 13 Moon / 28 Day count, "
         "Anno V:xii e.n. — so the wall tells the day in full dress, "
         "not only the hour; (3) surveyed geometry with stated "
         "tolerances, an equation-of-time correction table inlaid "
         "beneath, and a falsifiable kill condition, seating the "
         "accuracy their render could not prove."),
        ("IV. THE POC AS BUILT — MECHANISM",
         "Live simulation at Kalamazoo φ=42.29°, λ=−85.58°, south wall, "
         "declination 0. Hour fan VII–V by shadow law; course arcs "
         "6–13 concentric inside the fan; selector law CONSTRUCTED: "
         "course_float = 6 + 7·(1 − |AST−12|/5), rounded, clamped — "
         "course 13 (Sanskrit seat) at the meridian, course 6 at the "
         "fan edges, the shadow line lighting the course of the hour. "
         "Clock correction printed on the instrument: equation of time "
         "±16.5 min across the year, longitude −42.3 min inside EST, "
         "DST by statute. Interactive HTML carries presets with "
         "DE421 Thelemic faces; plates strike six dated readouts.\n"
         + preset_lines),
        ("V. TOLERANCE TEST — PROOF, NOT CLAIM",
         f"Shadow angle inverted under survey perturbation φ ±0.05° "
         f"and mosaic reading error ±0.25° across the fan VII–V. "
         f"Worst recovered-time error {worst:.2f} minutes against the "
         f"stated ±5 min apparent tolerance — PASS with margin, the "
         f"reading edge, not the survey, being the binding term. Kill "
         f"condition stands: a surveyed build missing its hour line "
         f"by >10 min apparent at a solstice after EoT correction "
         f"fails as instrument and stands as mosaic only.\n"
         + tol_lines),
        ("VI. THELEMIC DATE CALIBRATION",
         f"Build-day face, DE421: {p0['thelemic_face']}. The "
         "calibration ring seats Sol sign and degree, Luna, dies, "
         "Moon/Day count and Anno beside the hour fan — their dial's "
         "mottos already keep heri/cras and tenebrae/lux, yesterday "
         "and tomorrow, darkness and light; the ring gives that "
         "calendar office computed coordinates. Count and body each "
         "tell their own truth (Clock Alignment amendment): the "
         "13×28 count does not claim Luna's phase; her body is "
         "carried by the ephemeris element."),
        ("VII. HOUSE ARSENAL SEAT",
         "DIAL gains a working shadow-selector simulation and the "
         "correction-table discipline executed, not only proposed. "
         "VESTIGATOR gains the tolerance-inversion test as a reusable "
         "instrument proof. TABVLA gains the course-selector row set "
         "keyed by apparent hour. KIT gains DE421 faces embedded in a "
         "standalone interactive plate. Honest empty seats: "
         "DENUNCIATION, WELLS and FAMILIA gain no new key, row or "
         "pairing from this strike — proof is §§II–VI, which seat no "
         "transform, well-key or branch."),
        ("VIII. DISPOSITION AND FORWARD SEATS",
         "POC seats as geometry-and-readout proof, CONSTRUCTED tier "
         "for the selector law, VERIFIED for the shadow law and "
         "tolerance arithmetic as computed. Forward seats: their "
         "φ/declination/gnomon or built photograph (seats their "
         "accuracy); a surveyed wall (seats the synergy as masonry); "
         "Cleopatra watch stamp (seats ours as built); author reply "
         "on the calibration offer. Nothing struck; dispositions "
         "marked, never vanished."),
    ]


def build_md(presets, tol_rows, worst):
    face = presets[0]["thelemic_face"]
    lines = [
        "[LOGO — ~/workspace/templates/doctrine-logo.png]", "",
        "**THE MOSAIC COURSE DIAL — HYBRID PROOF OF CONCEPT**",
        "*A Scientific Illuminist companion to Their Sundial vs Ours: "
        "Hcc Laborie's mosaic wall and mottos, credited entire, with "
        "the house course arcs, shadow selector and Thelemic date "
        "calibration implemented and tolerance-tested.*", "",
        "Authorship attributed exclusively to Johnathan 'Qasparr' "
        "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
        face + " (2026 e.v.)", "",
        "Classification: Enterprise • Educational • Research & "
        "Development", "Method of Science, Aim of Religion", "",
        "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
        "ARR, All Rights Reserved, Without Prejudice. Right of claim "
        "hereby reserved and coined under the authority of the "
        "Living Man.", "",
        "All Rights Reserved without Prejudice.",
        "Under the Authority of the Living Man, standing in his "
        "Reservation.", "", "---", "",
    ]
    for title, text in sections(presets, tol_rows, worst):
        lines += [f"## {title}", "", text, ""]
    lines += [
        "## THE FOUR-ELEMENT TEST", "",
        "Inputs: synergy seat (pontifex 81bd377); Kalamazoo φ/λ; "
        "DE421 via doctrine_date.py; their mottos and wall design "
        "credited. Processes: shadow law recomputed, selector law "
        "constructed and printed, tolerance inversion across the fan, "
        "plates house-drawn, interactive HTML standalone. Outputs: "
        "POC HTML, seven plates, this companion (MD + PDF), audit "
        "JSON, push, announcement with visuals and credit. "
        "Tolerances: φ ±0.05°, reading ±0.25°, recovered time "
        f"worst {worst:.2f} min vs ±5 stated; EoT approximation "
        "±1 min; DE421 faces exact to the arcminute convention.", "",
        "## COLOPHON", "",
        "Generated 2026-12-14 by the desk at the founder's order of "
        "16:57 EST. Their dial and mottos are Hcc Laborie's, credited "
        "entire; the implementation is the desk's work under the "
        "founder's Flagpole. EE-ARR-FR 1.2 — Free to Learn, Visible "
        "Credit, Billions Clause — Source-Available, NOT Open-Source. "
        "Method of Science. Aim of Religion.", "",
        "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
        "ARR, All Rights Reserved, Without Prejudice. Right of claim "
        "hereby reserved and coined under the authority of the "
        "Living Man.", "",
        "All Rights Reserved without Prejudice.",
        "Under the Authority of the Living Man, standing in his "
        "Reservation.", "",
        "93 — Live, Love, and let Love, Live.", "",
    ]
    path = os.path.join(HERE, "THE-HYBRID-DIAL-POC-MAGVS.md")
    with open(path, "w") as f:
        f.write("\n".join(lines))
    return path


class PDF(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font("dejavu", "I", 8)
        self.cell(0, 10, f"— {self.page_no()} of {{nb}} — | All Rights "
                         "Reserved, Without Prejudice | Flagpole of "
                         "Claim and Coinage reserved", align="C")


def build_pdf(presets, tol_rows, worst, plate_paths):
    pdf = PDF()
    pdf.add_font("dejavu", "", SERIF)
    pdf.add_font("dejavu", "B", SERIFB)
    pdf.add_font("dejavu", "I", SERIF)
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(True, 20)
    pdf.add_page()
    logo = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
    if os.path.exists(logo):
        pdf.image(logo, x=85, w=40)
        pdf.ln(42)
    pdf.set_font("dejavu", "B", 19)
    pdf.multi_cell(0, 10, "THE MOSAIC COURSE DIAL", align="C",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("dejavu", "B", 14)
    pdf.multi_cell(0, 8, "Hybrid Proof of Concept — a Teacher's Revision",
                   align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("dejavu", "I", 10.5)
    pdf.multi_cell(0, 6, "Hcc Laborie's mosaic wall and mottos, credited "
                          "entire, with house course arcs, shadow "
                          "selector and Thelemic date calibration",
                   align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(4)
    pdf.set_font("dejavu", "", 10.5)
    for line in [
            "Authorship attributed exclusively to Johnathan 'Qasparr' "
            "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
            presets[0]["thelemic_face"] + " (2026 e.v.)",
            "Classification: Enterprise - Educational - Research & "
            "Development",
            "Method of Science, Aim of Religion", "",
            "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
            "ARR, All Rights Reserved, Without Prejudice. Right of "
            "claim hereby reserved and coined under the authority of "
            "the Living Man.", "",
            "All Rights Reserved without Prejudice.",
            "Under the Authority of the Living Man, standing in his "
            "Reservation."]:
        pdf.multi_cell(0, 5.6, line, align="C",
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    for title, text in sections(presets, tol_rows, worst):
        pdf.ln(3)
        pdf.set_font("dejavu", "B", 13)
        pdf.multi_cell(0, 7, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("dejavu", "", 10.5)
        safe = text
        pdf.multi_cell(0, 5.6, safe, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    for p in plate_paths:
        pdf.add_page()
        pdf.image(p, x=15, w=180)
    pdf.add_page()
    pdf.set_font("dejavu", "", 10.5)
    pdf.multi_cell(0, 5.6,
                   "COLOPHON\nGenerated 2026-12-14 by the desk at the "
                   "founder's order of 16:57 EST. Their dial and mottos "
                   "are Hcc Laborie's, credited entire; the "
                   "implementation is the desk's work under the "
                   "founder's Flagpole. EE-ARR-FR 1.2 -- Free to Learn, "
                   "Visible Credit, Billions Clause -- Source-Available, "
                   "NOT Open-Source. Method of Science. Aim of Religion.\n\n"
                   "Flagpole of Claim and Coinage: Johnathan 'Qasparr' "
                   "Monroe, ARR, All Rights Reserved, Without Prejudice. "
                   "Right of claim hereby reserved and coined under the "
                   "authority of the Living Man.\n\n"
                   "All Rights Reserved without Prejudice.\n"
                   "Under the Authority of the Living Man, standing in "
                   "his Reservation.\n\n93 -- Live, Love, and let Love, Live.",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    path = os.path.join(HERE, "THE-HYBRID-DIAL-POC-MAGVS.pdf")
    pdf.output(path)
    return path, pdf.page_no()


def main():
    os.makedirs(PLATES, exist_ok=True)
    presets = preset_data()
    tol_rows, worst = tolerance_test()
    assert worst < 5.0, f"tolerance fails stated seat: {worst}"
    plate_paths = [plate_for(p, i + 1) for i, p in enumerate(presets)]
    credit_plate = plate_mutual()
    html_path = build_html(presets, tol_rows, worst)
    md_path = build_md(presets, tol_rows, worst)
    pdf_path, pages = build_pdf(presets, tol_rows, worst,
                                plate_paths + [credit_plate])
    audit = {
        "phi": PHI, "lon": LON, "style_from_wall_deg": round(90 - PHI, 2),
        "hour_angles_deg": {str(h): round(hour_angle_deg(h), 2)
                            for h in range(7, 18)},
        "presets": presets, "tolerance_rows": tol_rows,
        "tolerance_worst_min": worst, "tolerance_stated_min": 5.0,
        "tolerance_verdict": "PASS" if worst < 5.0 else "FAILS",
        "selector_law": "course=clamp(round(6+7*(1-|AST-12|/5)),6,13) "
                        "CONSTRUCTED",
        "credit": {"theirs": "Hcc Laborie, Learning Latin, mosaic wall "
                             "+ four mottos, solstice 2027 horizon",
                   "ours": "course arcs 6-13, shadow selector, Thelemic "
                           "date calibration DE421, tolerance proof"},
        "pdf_pages": pages,
    }
    with open(os.path.join(HERE, "audit.json"), "w") as f:
        json.dump(audit, f, indent=2, ensure_ascii=False)
    print(json.dumps({"html": html_path, "md": md_path, "pdf": pdf_path,
                      "pages": pages, "plates": plate_paths,
                      "credit_plate": credit_plate,
                      "worst_min": worst,
                      "face": presets[0]["thelemic_face"]}, indent=2))


if __name__ == "__main__":
    main()
