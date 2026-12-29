#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
DAMN NFO VIEWER — TWELVE TONGUES PLATES
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 — plates in all Twelve Tongues,
exact seat-for-seat layout, Lex Stellarrvm Familia v4 via the
twelve-tongues engine (RAQM, RTL Hebrew/Arabic, cmap guard missing=0).
Counted diagram by code: 10x8 = 80 cells (the .nfo column law),
ring stations 1-12 for the tongues, anchor seat at the heart.
DOCTRINE: SM-S166V excluded, Knox unspent, Vulkan userspace only.
Translations CONSTRUCTED; weighings English ordinal, correspondence.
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
EXPECTED_ORDER = ["Greek","Hebrew","Arabic","Latin","Japanese","Korean",
                  "English","Spanish","French","German","Russian","Mandarin"]
assert [t["name"] for t in E.TONGUES] == EXPECTED_ORDER
FACES = {t["name"]: (t["face"], t["rtl"], t["native"]) for t in E.TONGUES}
assert {n for n,(_,r,_) in FACES.items() if r} == {"Hebrew","Arabic"}
SEATS = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"]
def ordinal(w): return sum(ord(c)-64 for c in w)
# Reasoning inline: ASCII 41 = HOME 41 (the grid is a home for glyphs);
# DAMN 32 = CELL 32 = LABEL 32 (the viewer is cells, honestly labelled);
# KNOX 64 = SERIAL 64 (boundary and UART share the seat, correspondence).
assert ordinal("ASCII")==41 and ordinal("HOME")==41
assert ordinal("DAMN")==32 and ordinal("CELL")==32 and ordinal("LABEL")==32
assert ordinal("KNOX")==64 and ordinal("SERIAL")==64
assert ordinal("ANSI")==43 and ordinal("UART")==60 and ordinal("NFO")==35
TABVLA = "ASCII 41 = HOME · DAMN 32 = CELL · KNOX 64 = SERIAL"
FORMULA = "80 cols · CP437 · ANSI SGR · UART 115200 8N1"
PATHS = "SM-S166V EXCLUDED · KNOX UNSPENT · CHAMBER ONLY"

T = [
 dict(tongue="Greek", title="DAMN NFO Viewer", subtitle="ASCII · ANSI · UART · Vulkan", body=["Ογδόντα στήλες, ένα πλέγμα κελιών.","Το SM-S166V εξαιρείται.","Το Knox μένει αδαπάνητο."], verdict="chamber HOLDS · handset EXCLUDED", footer="Το όριο είναι ο νόμος."),
 dict(tongue="Hebrew", title="DAMN NFO Viewer", subtitle="ASCII · ANSI · UART · Vulkan", body=["שמונים עמודות, רשת תאים אחת.","ה-SM-S166V מוחרג.","ה-Knox נשאר לא מנוצל."], verdict="chamber HOLDS · handset EXCLUDED", footer="הגבול הוא החוק."),
 dict(tongue="Arabic", title="DAMN NFO Viewer", subtitle="ASCII · ANSI · UART · Vulkan", body=["ثمانون عمودا، شبكة خلايا واحدة.","يُستبعد SM-S166V.","يبقى Knox غير منفق."], verdict="chamber HOLDS · handset EXCLUDED", footer="الحد هو القانون."),
 dict(tongue="Latin", title="DAMN NFO VIEWER", subtitle="ASCII · ANSI · UART · VVLGKANVS", body=["LXXX COLVMNAE, VNA TABVLA CELLARVM.","SM-S166V EXCLVDITVR.","KNOX INTACTVS MANET."], verdict="CAMERA HOLDS · MANVS EXCLVSA", footer="FINIS EST LEX."),
 dict(tongue="Japanese", title="DAMN NFO Viewer", subtitle="ASCII・ANSI・UART・Vulkan", body=["80列、一つのセル格子。","SM-S166Vは除外される。","Knoxは未使用のまま。"], verdict="chamber HOLDS · handset EXCLUDED", footer="境界が法である。"),
 dict(tongue="Korean", title="DAMN NFO Viewer", subtitle="ASCII · ANSI · UART · Vulkan", body=["80열, 하나의 셀 격자.","SM-S166V는 제외된다.","Knox는 쓰이지 않은 채 남는다."], verdict="chamber HOLDS · handset EXCLUDED", footer="경계가 법이다."),
 dict(tongue="English", title="DAMN NFO Viewer", subtitle="ASCII · ANSI · UART · Vulkan-Knox NDK", body=["80 columns, one 2D cell grid.","SM-S166V excluded by construction.","Knox unspent; Vulkan userspace only."], verdict="Chamber HOLDS · handset EXCLUDED", footer="The boundary is the law."),
 dict(tongue="Spanish", title="DAMN NFO Viewer", subtitle="ASCII · ANSI · UART · Vulkan", body=["80 columnas, una rejilla de celdas.","SM-S166V excluido por construcción.","Knox sin gastar; Vulkan en usuario."], verdict="chamber HOLDS · handset EXCLUDED", footer="El límite es la ley."),
 dict(tongue="French", title="DAMN NFO Viewer", subtitle="ASCII · ANSI · UART · Vulkan", body=["80 colonnes, une grille de cellules.","SM-S166V exclu par construction.","Knox intact ; Vulkan en espace usager."], verdict="chamber HOLDS · handset EXCLUDED", footer="La limite est la loi."),
 dict(tongue="German", title="DAMN NFO Viewer", subtitle="ASCII · ANSI · UART · Vulkan", body=["80 Spalten, ein Zellengitter.","SM-S166V per Bau ausgeschlossen.","Knox unberührt; Vulkan im Userspace."], verdict="chamber HOLDS · handset EXCLUDED", footer="Die Grenze ist das Gesetz."),
 dict(tongue="Russian", title="DAMN NFO Viewer", subtitle="ASCII · ANSI · UART · Vulkan", body=["80 столбцов, одна сетка ячеек.","SM-S166V исключён по построению.","Knox не тронут; Vulkan в userspace."], verdict="chamber HOLDS · handset EXCLUDED", footer="Граница — закон."),
 dict(tongue="Mandarin", title="DAMN NFO Viewer", subtitle="ASCII·ANSI·UART·Vulkan", body=["80列，一个二维单元格网格。","SM-S166V按构造排除。","Knox未动；Vulkan仅用户空间。"], verdict="chamber HOLDS · handset EXCLUDED", footer="边界即法。"),
]
assert [t["tongue"] for t in T] == EXPECTED_ORDER
for i,t in enumerate(T): t["seat"] = SEATS[i]

def base():
    img = Image.new("RGB",(W,H),E.OBSIDIAN)
    neb = Image.new("RGB",(W,H),(0,0,0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300,H-420,420,H+200],fill=(8,40,66))
    nd.ellipse([W-420,H-420,W+300,H+200],fill=(4,52,34))
    nd.ellipse([-260,-260,380,300],fill=(10,26,52))
    nd.ellipse([W-380,-260,W+260,300],fill=(6,40,30))
    img = Image.blend(img, Image.blend(img, neb.filter(ImageFilter.GaussianBlur(120)),0.6),0.85)
    d = ImageDraw.Draw(img)
    d.rectangle([26,26,W-26,H-26],outline=E.GOLD,width=3)
    d.rectangle([42,42,W-42,H-42],outline=E.GOLD,width=1)
    for cx,cy in [(42,42),(W-42,42),(42,H-42),(W-42,H-42)]:
        E.star(d,cx,cy,20,E.GOLD_BRIGHT,points=4)
    return img,d

def head(d,t):
    face,rtl,native = FACES[t["tongue"]]
    E.draw_block(d,215,86,["LEX","STELLARRVM","FAMILIA"],E.SERIF,30,E.GOLD,leading=40)
    E.draw_block(d,W-215,86,["DAMN NFO VIEWER","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
    ts = E.fit_size(d,t["title"],face,68,1240,rtl)
    E.draw_center(d,W//2,200,t["title"],face,ts,E.GOLD_BRIGHT,rtl)
    d.line([300,258,620,258],fill=E.GOLD,width=2)
    d.line([980,258,1300,258],fill=E.GOLD,width=2)
    E.star(d,286,258,10,E.GOLD,points=4); E.star(d,1314,258,10,E.GOLD,points=4)
    ss = E.fit_size(d,t["subtitle"],face,36,1240,rtl)
    E.draw_center(d,W//2,308,t["subtitle"],face,ss,E.CREAM,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,E.GOLD,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED · CHAMBER BUILD",E.SERIF,24,(170,160,140))
    return face,rtl

def diagram(d):
    """Counted: 10x8=80 cells (the .nfo column law in miniature),
    ring stations 1-12, anchor 80 at the heart."""
    cx, cy, R = W//2, 830, 330
    # cell grid 10 cols x 8 rows = 80, centred
    gw, gh, cw, chh = 640, 384, 64, 48
    x0, y0 = cx-gw//2, cy-gh//2
    cells = 0
    glyphs = "DAMNNFOASCIIANSIUARTVULKANKNOXNDK2DGRID"
    for r in range(8):
        for c in range(10):
            x, y = x0+c*cw, y0+r*chh
            filled = (r*10+c) % 3 == 0
            d.rectangle([x+2,y+2,x+cw-2,y+chh-2],
                        fill=(16,44,40) if filled else (18,16,28),
                        outline=(90,80,55),width=1)
            if filled:
                E.draw_center(d,x+cw//2,y+chh//2,glyphs[(r*10+c)%len(glyphs)],
                              E.SERIF_BOLD,26,E.GREEN)
            cells += 1
    assert cells == 80
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=E.GOLD,width=3)
    labels=[]
    for i in range(12):
        a = -math.pi/2 + i*2*math.pi/12
        x, y = int(cx+R*math.cos(a)), int(cy+R*math.sin(a))
        d.ellipse([x-34,y-34,x+34,y+34],fill=(30,24,40),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,28,E.GOLD_BRIGHT); labels.append(i+1)
    assert labels==list(range(1,13))
    E.draw_center(d,cx,1252,FORMULA,E.SERIF_BOLD,36,E.CREAM)
    E.draw_center(d,cx,1298,PATHS,E.SERIF,29,E.GOLD_BRIGHT)
    return labels, cells

def body_panel(d,t,face,rtl,y0=1330):
    E.panel(d,[110,y0,W-110,y0+430],E.GOLD)
    y=y0+54
    for line in t["body"]:
        s=E.fit_size(d,line,face,35,1280,rtl)
        E.draw_center(d,W//2,y,line,face,s,E.CREAM,rtl); y+=54
    vs=E.fit_size(d,t["verdict"],face,34,1280,rtl)
    E.draw_center(d,W//2,y+8,t["verdict"],E.SERIF if rtl else face,vs,E.GREEN,False)
    E.draw_center(d,W//2,y+72,TABVLA,E.SERIF_BOLD,34,E.GOLD_BRIGHT)
    E.draw_center(d,W//2,y+118,"English ordinal bank · correspondence tier",E.SERIF,23,(170,160,140))
    fs=E.fit_size(d,t["footer"],face,32,1280,rtl)
    E.draw_center(d,W//2,y0+478,t["footer"],face,fs,E.GOLD_BRIGHT,rtl)
    E.draw_center(d,W//2,y0+528,"All Rights Reserved without Prejudice.",E.SERIF,26,E.GOLD)
    E.draw_center(d,W//2,y0+564,"Under the Authority of the Living Man, standing in his Reservation.",E.SERIF,24,E.GOLD)
    E.draw_center(d,W//2,y0+606,"© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93",E.SERIF,24,(170,160,140))

def plate(t):
    img,d=base(); face,rtl=head(d,t); labels,cells=diagram(d); body_panel(d,t,face,rtl)
    return img,labels,cells

def contact(images,path):
    cw,chh=640,800
    sheet=Image.new("RGB",(cw*3+80,chh*4+220),E.OBSIDIAN)
    sd=ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20],outline=E.GOLD,width=3)
    E.draw_center(sd,sheet.width//2,78,"DAMN NFO VIEWER",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"DAMN NFO VIEWER — ASCII ANSI UART 2D, VULKAN-KNOX NDK",
      "verdict_line":PATHS,"formula":FORMULA,"paths":PATHS,
      "counted_diagram":"10x8=80 cells, ring stations 1-12",
      "tabvla":{"ASCII":41,"HOME":41,"DAMN":32,"CELL":32,"KNOX":64,"SERIAL":64,
                "ANSI":43,"UART":60,"NFO":35,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels,cells=plate(t); assert labels==list(range(1,13)) and cells==80
        name=f"PLATE-DAMN-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "counted_cells":cells,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels,cells)
    cname="PLATE-DAMN-TWELVE-TONGUES-CONTACT-SHEET.png"
    size=contact(images,os.path.join(out,cname))
    manifest["contact_sheet"]={"file":f"plates/{cname}","size":list(size),"grid":"3x4",
      "sha256":hashlib.sha256(open(os.path.join(out,cname),"rb").read()).hexdigest()}
    checked,bad=E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing",bad[:10]); assert not bad
    manifest["cmap_guard"]={"chars_checked":checked,"missing":0}
    json.dump(manifest,open(os.path.join(HERE,"SEAL-MANIFEST.json"),"w"),indent=2,ensure_ascii=False)
    print("sealed manifest written")

if __name__=="__main__": main()
# 93 — Live, Love, and let Love, Live.
