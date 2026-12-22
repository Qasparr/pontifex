#!/usr/bin/env python3
# 93 — "Method of Science, Aim of Religion."
# Plate I builder, Mosaic Course Dial Deep Dive, 2026-12-22.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# MECHANISM: original house plate drawn entirely in PIL (no source
# image copied or traced): 13 mosaic courses x 13 sectors, golden
# gnomon + golden shadow wedge, Sol/Luna, exactly 13 stars, black
# cat silhouette, obsidian/purple/gold/green. Supersampled 2x.
# DOCTRINE: the shadow chooses one course-sector; XIII crowns the dial.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2                      # supersample factor
W, H = 1600, 2000
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "plate-i-mosaic-course-dial.png")
SVG = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "plate-i-mosaic-course-dial.svg")

OBS   = (10, 8, 18)        # obsidian
OBS2  = (22, 16, 38)
PURP  = (74, 32, 120)
PURP2 = (106, 54, 160)
PURP3 = (48, 22, 84)
GOLD  = (212, 175, 55)
GOLD2 = (244, 214, 110)
GOLD3 = (150, 116, 28)
GREEN = (22, 122, 82)
GREEN2= (46, 174, 116)
GREEN3= (12, 74, 54)
CREAM = (240, 230, 200)
BLACK = (4, 4, 8)
PALETTE = [PURP, GREEN3, PURP3, GREEN, PURP2, OBS2, GREEN2, PURP]

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF   = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B  = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

def F(path, size): return ImageFont.truetype(path, int(size * S))
def P(x, y): return (x * S, y * S)
def box(cx, cy, r): return [ (cx-r)*S, (cy-r)*S, (cx+r)*S, (cy+r)*S ]

img = Image.new("RGB", (W*S, H*S), OBS)
d = ImageDraw.Draw(img, "RGBA")

# --- obsidian ground: subtle radial violet wash + mosaic speckle ---
for r in range(1150, 0, -12):
    t = r / 1150
    col = tuple(int(OBS[i] + (OBS2[i]-OBS[i]) * (1-t)) for i in range(3))
    d.ellipse(box(800, 1000, r), fill=col)
rng = random.Random(36913)
for _ in range(2600):
    x, y = rng.uniform(40, W-40), rng.uniform(40, H-40)
    c = rng.choice([PURP, GREEN3, GOLD3, PURP3])
    s = rng.uniform(1.5, 4.5)
    d.rectangle([x*S, y*S, (x+s)*S, (y+s)*S], fill=c + (70,))

# --- borders ---
d.rectangle([36*S, 36*S, (W-36)*S, (H-36)*S], outline=GOLD, width=4*S)
d.rectangle([52*S, 52*S, (W-52)*S, (H-52)*S], outline=GOLD3, width=2*S)
for cx, cy in [(36,36),(W-36,36),(36,H-36),(W-36,H-36)]:   # corner diamonds
    pts = [P(cx, cy-20), P(cx+20, cy), P(cx, cy+20), P(cx-20, cy)]
    d.polygon(pts, fill=GOLD, outline=OBS)
    d.ellipse(box(cx, cy, 5), fill=GREEN2)

def centered(text, y, font, fill, tracking=0):
    if tracking:
        widths = [d.textlength(ch, font=font) for ch in text]
        total = sum(widths) + tracking*S*(len(text)-1)
        x = (W*S - total) / 2
        for ch, w in zip(text, widths):
            d.text((x, y*S), ch, font=font, fill=fill, anchor="la")
            x += w + tracking*S
    else:
        d.text((W*S/2, y*S), text, font=font, fill=fill, anchor="ma")

def star(cx, cy, r, fill=GOLD2, points=5, rot=-90):
    pts = []
    for i in range(points*2):
        rr = r if i % 2 == 0 else r*0.45
        a = math.radians(rot + i*180/points)
        pts.append(P(cx + rr*math.cos(a), cy + rr*math.sin(a)))
    d.polygon(pts, fill=fill, outline=GOLD3)

# --- header: ARCHIVE 013 / 369 / XIII ---
hf = F(SANS_B, 34)
d.text(P(110, 92), "ARCHIVE 013", font=hf, fill=GREEN2, anchor="la")
d.text(P(W-110, 92), "XIII", font=hf, fill=GREEN2, anchor="ra")
d.polygon([P(800,94),P(812,112),P(800,130),P(788,112)], fill=GOLD)
d.text(P(800, 140), "369", font=F(SERIF_B, 40), fill=GOLD2, anchor="ma")
d.line([P(110, 205), P(W-110, 205)], fill=GOLD3, width=2*S)
for x in (110, W-110):
    d.polygon([P(x, 196), P(x+9, 205), P(x, 214), P(x-9, 205)], fill=GOLD)

centered("THE SHADOW CHOOSES", 228, F(SERIF_B, 76), GOLD2, tracking=4)
centered("HORA CERTA  ·  LITTERAE SEPARATAE  ·  LVX RENATA",
         322, F(SANS_B, 27), CREAM, tracking=2)

# --- Sol (left) and Luna (right) ---
def sol(cx, cy):
    for i in range(16):
        a = math.radians(i*22.5)
        r1, r2 = (62, 96) if i % 2 == 0 else (60, 80)
        d.line([P(cx+r1*math.cos(a), cy+r1*math.sin(a)),
                P(cx+r2*math.cos(a), cy+r2*math.sin(a))],
               fill=GOLD, width=6*S)
    d.ellipse(box(cx, cy, 58), fill=GOLD, outline=GOLD2, width=3*S)
    d.ellipse(box(cx, cy, 44), outline=GOLD3, width=2*S)
    for ex in (-16, 16):   # closed, solemn eyes
        d.arc([ (cx+ex-11)*S, (cy-20)*S, (cx+ex+11)*S, (cy+2)*S ],
              20, 160, fill=OBS, width=4*S)
    d.line([P(cx-13, cy+24), P(cx+13, cy+24)], fill=OBS, width=4*S)
    d.text(P(cx, cy+112), "SOL", font=F(SANS_B, 26), fill=GOLD2, anchor="ma")

def luna(cx, cy):
    d.ellipse(box(cx, cy, 58), fill=(226, 232, 214), outline=GREEN2, width=3*S)
    d.ellipse(box(cx+30, cy-14, 50), fill=OBS)          # crescent bite
    d.ellipse(box(cx+34, cy+34, 6), fill=GREEN2)
    d.text(P(cx, cy+112), "LVNA", font=F(SANS_B, 26), fill=GREEN2, anchor="ma")

sol(205, 470); luna(W-205, 470)

# --- exactly 13 stars in an arc over the dial ---
CX, CY, R = 800, 1010, 500
for i in range(13):
    a = math.radians(195 + i*(150/12))          # arc across the top
    sx, sy = CX + 618*math.cos(a), CY + 618*math.sin(a)
    star(sx, sy, 19 if i == 6 else 14,
         fill=GOLD2 if i % 2 == 0 else GREEN2)

# --- the dial: 13 mosaic courses, tessera by tessera ---
R_IN = 92
course = (R - R_IN) / 13
for c in range(13):
    r_out = R - c*course
    r_in  = r_out - course
    tiles = max(13, int(2*math.pi*((r_out+r_in)/2) / 34))
    off = (c % 2) * (360/tiles/2)
    for t in range(tiles):
        a0 = off + t*360/tiles + 0.7
        a1 = off + (t+1)*360/tiles - 0.7
        col = PALETTE[(t + c*3) % len(PALETTE)]
        if (t*7 + c*13) % 17 == 0: col = GOLD3      # sparse gold tesserae
        if (t*5 + c*11) % 23 == 0: col = GOLD
        d.pieslice(box(CX, CY, r_out), a0, a1, fill=col)
    d.ellipse(box(CX, CY, r_in), fill=OBS)           # grout reveal per course
# re-lay inner field (the loop's last grout disc covers the centre)
d.ellipse(box(CX, CY, R_IN), fill=PURP3, outline=GOLD, width=3*S)

# 13 sector divisions + chosen sector (shadow's seat, NE)
CHOSEN = 2                                            # sector index from top, cw
sec = 360/13
a_chosen = -90 + CHOSEN*sec                           # centre angle, degrees
glow = Image.new("RGBA", img.size, (0,0,0,0)); gd = ImageDraw.Draw(glow)
gd.pieslice(box(CX, CY, R-4), a_chosen-sec/2, a_chosen+sec/2,
            fill=(255, 205, 70, 120))
glow = glow.filter(ImageFilter.GaussianBlur(10*S))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0,0))
d = ImageDraw.Draw(img, "RGBA")
for i in range(13):
    a = math.radians(-90 + i*sec - sec/2)
    d.line([P(CX+R_IN*math.cos(a), CY+R_IN*math.sin(a)),
            P(CX+R*math.cos(a), CY+R*math.sin(a))],
           fill=GOLD + (200,), width=2*S)
d.ellipse(box(CX, CY, R), outline=GOLD, width=6*S)
d.ellipse(box(CX, CY, R+16), outline=GOLD3, width=2*S)
d.ellipse(box(CX, CY, R_IN), outline=GOLD, width=3*S)

# numerals I..XIII around the rim
NUM = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII"]
for i, n in enumerate(NUM):
    a = math.radians(-90 + i*sec)
    x, y = CX + (R+52)*math.cos(a), CY + (R+52)*math.sin(a)
    col = GOLD2 if i == CHOSEN else CREAM
    d.ellipse(box(x, y, 30), fill=OBS2, outline=GOLD if i == CHOSEN else GOLD3,
              width=2*S)
    d.text(P(x, y), n, font=F(SERIF_B, 27 if len(n) < 4 else 21),
           fill=col, anchor="mm")

# --- golden gnomon + its golden shadow ---
a = math.radians(a_chosen)
tip = (CX + (R-26)*math.cos(a), CY + (R-26)*math.sin(a))
perp = a + math.pi/2
base_w = 34
shadow = [P(CX+base_w*math.cos(perp), CY+base_w*math.sin(perp)),
          P(*tip),
          P(CX-base_w*math.cos(perp), CY-base_w*math.sin(perp))]
d.polygon(shadow, fill=(255, 205, 70, 235), outline=GOLD2)
d.line([P(CX, CY), P(*tip)], fill=(255, 240, 180), width=5*S)
d.ellipse(box(tip[0], tip[1], 17), fill=(255,240,180), outline=GOLD, width=3*S)
# gnomon blade: upright triangle at centre, gold-edged obsidian
gn = [P(CX-58, CY+52), P(CX+58, CY+52), P(CX, CY-118)]
d.polygon(gn, fill=(18, 12, 30), outline=GOLD2)
d.line([gn[2], P(CX, CY+52)], fill=GOLD, width=3*S)
d.ellipse(box(CX, CY+52, 13), fill=GOLD, outline=GOLD2, width=2*S)
d.text(P(CX, CY+78), "369", font=F(SERIF_B, 30), fill=GOLD2, anchor="ma")

# --- black cat silhouette on a green/gold medallion, dial's foot ---
MX, MY, MR = 800, 1658, 130
d.ellipse(box(MX, MY, MR), fill=GREEN3, outline=GOLD, width=5*S)
d.ellipse(box(MX, MY, MR-16), outline=GOLD3, width=2*S)
d.ellipse(box(MX-88, MY-84, 5), fill=GOLD2); d.ellipse(box(MX+92, MY-70, 4), fill=GOLD2)

def cat(cx, cy, s=1.0):
    """Sitting cat in profile facing left, pure silhouette union."""
    def q(x, y): return P(cx + x*s, cy + y*s)
    # tail: thick curling arc around the base
    tail = [q(58, 78), q(96, 84), q(112, 62), q(104, 34), q(84, 44)]
    d.line(tail, fill=BLACK, width=int(20*s)*S, joint="curve")
    d.ellipse(box(cx+84*s, cy+44*s, 11*s), fill=BLACK)
    # haunch + back + chest as one smooth body polygon
    body = [q(-52, 88), q(-58, 30), q(-50, -18), q(-34, -52),
            q(-6, -72), q(30, -66), q(58, -34), q(72, 14),
            q(70, 62), q(56, 88)]
    d.polygon(body, fill=BLACK)
    d.ellipse([ (cx-62*s)*S, (cy+58*s)*S, (cx+72*s)*S, (cy+96*s)*S ], fill=BLACK)
    # head + ears
    d.ellipse(box(cx-34*s, cy-82*s, 34*s), fill=BLACK)
    d.polygon([q(-62, -96), q(-58, -132), q(-38, -108)], fill=BLACK)
    d.polygon([q(-30, -110), q(-14, -138), q(-4, -104)], fill=BLACK)
    # front leg + paw
    d.polygon([q(-58, 20), q(-40, 20), q(-42, 86), q(-74, 90), q(-74, 78),
               q(-56, 74)], fill=BLACK)
    # one gold eye: the watcher
    d.ellipse(box(cx-48*s, cy-86*s, 4.5*s), fill=GOLD2)

cat(MX, MY+6, 1.0)
d.line([P(240, MY), P(MX-MR-36, MY)], fill=GOLD3, width=2*S)
d.line([P(MX+MR+36, MY), P(W-240, MY)], fill=GOLD3, width=2*S)
for x in (240, W-240):
    d.polygon([P(x, MY-9), P(x+9, MY), P(x, MY+9), P(x-9, MY)], fill=GOLD)

# --- footer ---
centered("PLATE I  ·  THE MOSAIC COURSE DIAL  ·  XIII COURSES",
         1806, F(SANS_B, 28), CREAM, tracking=2)
centered("Johnathan 'Qasparr' Monroe", 1850, F(SERIF_B, 30), GOLD2)
centered("All Rights Reserved without Prejudice.", 1890, F(SERIF, 25), CREAM)
centered("Under the Authority of the Living Man, standing in his Reservation.",
         1920, F(SERIF, 23), CREAM)

img = img.resize((W, H), Image.LANCZOS)
img.save(OUT)
print(f"{OUT}  {img.width}x{img.height}")

# --- SVG companion: same geometry, vector tesserae (coarser) ---
def hexc(c): return "#%02x%02x%02x" % c[:3]
def pt(x, y): return f"{x:.1f},{y:.1f}"
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="{hexc(OBS)}"/>',
         f'<rect x="36" y="36" width="{W-72}" height="{H-72}" fill="none" '
         f'stroke="{hexc(GOLD)}" stroke-width="4"/>']
for c in range(13):
    r_out = R - c*course; r_in = r_out - course
    tiles = max(13, int(2*math.pi*((r_out+r_in)/2) / 46))
    for t in range(tiles):
        a0 = math.radians(t*360/tiles + 0.8); a1 = math.radians((t+1)*360/tiles - 0.8)
        col = PALETTE[(t + c*3) % len(PALETTE)]
        if (t*7 + c*13) % 17 == 0: col = GOLD3
        p = [pt(CX+r_out*math.cos(a0), CY+r_out*math.sin(a0)),
             pt(CX+r_out*math.cos(a1), CY+r_out*math.sin(a1)),
             pt(CX+r_in*math.cos(a1), CY+r_in*math.sin(a1)),
             pt(CX+r_in*math.cos(a0), CY+r_in*math.sin(a0))]
        parts.append(f'<polygon points="{" ".join(p)}" fill="{hexc(col)}"/>')
a = math.radians(a_chosen)
tip = (CX+(R-26)*math.cos(a), CY+(R-26)*math.sin(a)); perp = a + math.pi/2
parts.append(f'<polygon points="{pt(CX+34*math.cos(perp), CY+34*math.sin(perp))} '
             f'{pt(*tip)} {pt(CX-34*math.cos(perp), CY-34*math.sin(perp))}" '
             f'fill="#ffcd46" fill-opacity="0.92"/>')
parts.append(f'<polygon points="{pt(CX-58,CY+52)} {pt(CX+58,CY+52)} {pt(CX,CY-118)}" '
             f'fill="#120c1e" stroke="{hexc(GOLD2)}" stroke-width="3"/>')
for i in range(13):  # stars + numerals
    aa = math.radians(195 + i*(150/12))
    sx, sy = CX+618*math.cos(aa), CY+618*math.sin(aa)
    sp = " ".join(pt(sx+(19 if j%2==0 else 8.5)*math.cos(math.radians(-90+j*36)),
                     sy+(19 if j%2==0 else 8.5)*math.sin(math.radians(-90+j*36)))
                  for j in range(10))
    parts.append(f'<polygon points="{sp}" fill="{hexc(GOLD2 if i%2==0 else GREEN2)}"/>')
    na = math.radians(-90 + i*sec)
    nx, ny = CX+(R+52)*math.cos(na), CY+(R+52)*math.sin(na)
    parts.append(f'<circle cx="{nx:.0f}" cy="{ny:.0f}" r="30" fill="{hexc(OBS2)}" '
                 f'stroke="{hexc(GOLD3)}" stroke-width="2"/>'
                 f'<text x="{nx:.0f}" y="{ny+9:.0f}" text-anchor="middle" '
                 f'font-family="serif" font-weight="bold" font-size="24" '
                 f'fill="{hexc(CREAM)}">{NUM[i]}</text>')
parts += [
 f'<circle cx="205" cy="470" r="58" fill="{hexc(GOLD)}"/>'
 f'<text x="205" y="604" text-anchor="middle" font-family="sans-serif" '
 f'font-weight="bold" font-size="26" fill="{hexc(GOLD2)}">SOL</text>',
 f'<path d="M {W-205+58} 470 A 58 58 0 1 0 {W-205+58} 471 A 50 50 0 1 1 '
 f'{W-205+58} 470" fill="#e2e8d6"/>'
 f'<text x="{W-205}" y="604" text-anchor="middle" font-family="sans-serif" '
 f'font-weight="bold" font-size="26" fill="{hexc(GREEN2)}">LVNA</text>',
 f'<circle cx="{MX}" cy="{MY}" r="{MR}" fill="{hexc(GREEN3)}" '
 f'stroke="{hexc(GOLD)}" stroke-width="5"/>',
 # cat silhouette (same union, path form)
 f'<g fill="{hexc(BLACK)}"><ellipse cx="{MX-34}" cy="{MY-76}" rx="34" ry="34"/>'
 f'<polygon points="{MX-62},{MY-90} {MX-58},{MY-126} {MX-38},{MY-102}"/>'
 f'<polygon points="{MX-30},{MY-104} {MX-14},{MY-132} {MX-4},{MY-98}"/>'
 f'<path d="M {MX-52} {MY+94} L {MX-58} {MY+36} L {MX-50} {MY-12} '
 f'L {MX-34} {MY-46} L {MX-6} {MY-66} L {MX+30} {MY-60} L {MX+58} {MY-28} '
 f'L {MX+72} {MY+20} L {MX+70} {MY+68} L {MX+56} {MY+94} Z"/>'
 f'<ellipse cx="{MX+5}" cy="{MY+83}" rx="67" ry="19"/>'
 f'<path d="M {MX+58} {MY+84} Q {MX+112} {MY+92} {MX+104} {MY+40}" '
 f'fill="none" stroke="{hexc(BLACK)}" stroke-width="20" stroke-linecap="round"/></g>'
 f'<circle cx="{MX-48}" cy="{MY-80}" r="4.5" fill="{hexc(GOLD2)}"/>',
]
def txt(x, y, s, size, fill, anchor="middle", fam="serif", bold="bold"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" '
            f'font-weight="{bold}" font-size="{size}" fill="{hexc(fill)}">{s}</text>')
parts += [
 txt(110, 122, "ARCHIVE 013", 34, GREEN2, "start", "sans-serif"),
 txt(W-110, 122, "XIII", 34, GREEN2, "end", "sans-serif"),
 txt(800, 178, "369", 40, GOLD2),
 txt(800, 292, "THE SHADOW CHOOSES", 76, GOLD2),
 txt(800, 348, "HORA CERTA · LITTERAE SEPARATAE · LVX RENATA", 27, CREAM,
     fam="sans-serif"),
 txt(800, 1834, "PLATE I · THE MOSAIC COURSE DIAL · XIII COURSES", 28, CREAM,
     fam="sans-serif"),
 txt(800, 1880, "Johnathan 'Qasparr' Monroe", 30, GOLD2),
 txt(800, 1914, "All Rights Reserved without Prejudice.", 25, CREAM, bold="normal"),
 txt(800, 1944, "Under the Authority of the Living Man, standing in his Reservation.",
     25, CREAM, bold="normal"),
 "</svg>"]
with open(SVG, "w") as fh: fh.write("\n".join(parts))
print(f"{SVG}  {os.path.getsize(SVG)} bytes")
# 93 — Live, Love, and let Love, Live.
