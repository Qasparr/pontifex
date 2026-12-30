#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
AVF VIRTUAL HARDWARE — THE UNBUILT BUILT AT THE DEVICE SEAT — TWELVE TONGUES PLATES
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 — plates in all Twelve Tongues,
exact seat-for-seat layout, Lex Stellarrvm Familia v4 via the
twelve-tongues engine (RAQM, RTL Hebrew/Arabic, cmap guard
missing=0). Counted diagram by code: twenty-two seat stations
1-22 on one ring, gold 1-10 built v0.27.0, green 11-19 built
v0.26, violet 20-22 hardware fail-closed ABSENT, REBIS 53 anchor
at the heart, EVOKE 58 chord. Translations CONSTRUCTED;
founder dictation 2026-12-29 seating of record. Jung credited
Psychological Types 1921, attestation not theft.
DOCTRINE: REBIS 53, EVOKE 58, TACTVS 85=CONVOKE 85,
AUDITVS 96/AVDITVS 97 never merged, LAIR 40.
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
SEAT_N = list(range(1,23))
VIRTUAL_SEATS = {4,20,21,22}
def company(n):
    return "VIRTUAL" if n in VIRTUAL_SEATS else "BUILT"
def ordinal(w): return sum(ord(c)-64 for c in w)
assert ordinal("REBIS")==53 and ordinal("VIRTIO")==93 and ordinal("TACTVS")==85 and ordinal("BLOOMING")==87 and ordinal("LOTUS")==87 and ordinal("MANIFEST")==87 and ordinal("SENSOR")==90 and ordinal("QASPARR")==90 and len(SEAT_N)==22 and len(VIRTUAL_SEATS)==4
TABVLA = "VIRTIO 93 · BLOOMING 87 · REBIS 53"
FORMULA = "4 VIRTUAL DEVICES · SENSED: NONE"
PATHS = "179/179 · v0.28.0 · AVF"

T = [
 dict(tongue="Greek", title="Εἰκονικὰ ὄργανα AVF", subtitle="ODORATVS · GVSTVS · RSV-T3 · TACTVS", body=["Τέσσαρα ὄργανα εἰκονικὰ ἐκτίσθησαν.","Αἴσθησις οὐδεμία· τὸ εἰκονικὸν τίμιον.","Ὁ θάλαμος κλείει, ἡ σφραγὶς ἀδαπάνητος."], verdict="VIRTIO 93 · BLOOMING 87", footer="ὄσφρησις, γεῦσις, σῶμα, ἁφή."),
 dict(tongue="Hebrew", title="חומרה וירטואלית AVF", subtitle="ODORATVS · GVSTVS · RSV-T3 · TACTVS", body=["ארבעה מכשירים וירטואליים נבנו.","אין חישה; הווירטואלי ביושר.","התא סגור, החותם לא הוצא."], verdict="VIRTIO 93 · BLOOMING 87", footer="ריח, טעם, גוף, מגע."),
 dict(tongue="Arabic", title="عتاد افتراضي AVF", subtitle="ODORATVS · GVSTVS · RSV-T3 · TACTVS", body=["بُنيت أربعة أجهزة افتراضية.","لا إحساس؛ الافتراضي بأمانة.","الحجرة مغلقة والختم لم يُنفق."], verdict="VIRTIO 93 · BLOOMING 87", footer="شم، ذوق، جسد، لمس."),
 dict(tongue="Latin", title="INSTRVMENTA VIRTUALIA AVF", subtitle="ODORATVS · GVSTVS · RSV-T3 · TACTVS", body=["QVATTVOR INSTRVMENTA VIRTUALIA.","NVLLVS SENSVS; VIRTUALE HONESTVM.","CAMERA CLAVSA, KNOX INTACTVS."], verdict="VIRTIO 93 · BLOOMING 87", footer="ODORATVS · GVSTVS · TACTVS."),
 dict(tongue="Japanese", title="AVF仮想ハードウェア", subtitle="ODORATVS・GVSTVS・RSV-T3・TACTVS", body=["仮想装置、四つ建った。","感覚なし。仮想は正直に。","室は閉じ、封は未使用。"], verdict="VIRTIO 93 · BLOOMING 87", footer="嗅覚、味覚、身体、触覚。"),
 dict(tongue="Korean", title="AVF 가상 하드웨어", subtitle="ODORATVS · GVSTVS · RSV-T3 · TACTVS", body=["가상 장치 넷이 세워졌다.","감각 없음; 가상은 정직하게.","방은 닫히고 봉인은 미사용."], verdict="VIRTIO 93 · BLOOMING 87", footer="후각, 미각, 몸, 촉각."),
 dict(tongue="English", title="AVF Virtual Hardware", subtitle="Odoratvs · Gvstvs · Rsv-T3 · Tactvs", body=["Four virtual devices built, 179/179.","No sense claimed — VIRTUAL, honest.","Chamber closed; Knox unspent."], verdict="VIRTIO 93 · BLOOMING 87", footer="Smell, taste, body, touch."),
 dict(tongue="Spanish", title="Hardware virtual AVF", subtitle="ODORATVS · GVSTVS · RSV-T3 · TACTVS", body=["Cuatro dispositivos virtuales.","Sin sentido reclamado; virtual honesto.","Cámara cerrada; Knox intacto."], verdict="VIRTIO 93 · BLOOMING 87", footer="Olfato, gusto, cuerpo, tacto."),
 dict(tongue="French", title="Matériel virtuel AVF", subtitle="ODORATVS · GVSTVS · RSV-T3 · TACTVS", body=["Quatre appareils virtuels construits.","Aucun sens réclamé; virtuel honnête.","Chambre fermée; Knox intact."], verdict="VIRTIO 93 · BLOOMING 87", footer="Odorat, goût, corps, toucher."),
 dict(tongue="German", title="Virtuelle Hardware AVF", subtitle="ODORATVS · GVSTVS · RSV-T3 · TACTVS", body=["Vier virtuelle Geräte gebaut.","Kein Sinn behauptet; virtuell ehrlich.","Kammer geschlossen; Knox unberührt."], verdict="VIRTIO 93 · BLOOMING 87", footer="Geruch, Geschmack, Körper, Tasten."),
 dict(tongue="Russian", title="Виртуальное железо AVF", subtitle="ODORATVS · GVSTVS · RSV-T3 · TACTVS", body=["Четыре виртуальных устройства.","Чувства нет; виртуально честно.","Камера закрыта; Knox цел."], verdict="VIRTIO 93 · BLOOMING 87", footer="Обоняние, вкус, тело, осязание."),
 dict(tongue="Mandarin", title="AVF虚拟硬件", subtitle="ODORATVS·GVSTVS·RSV-T3·TACTVS", body=["四台虚拟设备已建。","不称感觉；虚拟诚实。","室已闭，封未用。"], verdict="VIRTIO 93 · BLOOMING 87", footer="嗅觉、味觉、身体、触觉。"),
]
assert [t["tongue"] for t in T] == EXPECTED_ORDER
for i,t in enumerate(T): t["seat"] = SEATS[i]

def base():
    img = Image.new("RGB",(W,H),E.OBSIDIAN)
    neb = Image.new("RGB",(W,H),(0,0,0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300,H-420,420,H+200],fill=(40,8,66))
    nd.ellipse([W-420,H-420,W+300,H+200],fill=(4,52,34))
    nd.ellipse([-260,-260,380,300],fill=(26,10,52))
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
    E.draw_block(d,W-215,86,["AVF VIRTUAL","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
    ts = E.fit_size(d,t["title"],face,68,960,rtl)
    E.draw_center(d,W//2,200,t["title"],face,ts,E.GOLD_BRIGHT,rtl)
    d.line([300,258,620,258],fill=E.GOLD,width=2)
    d.line([980,258,1300,258],fill=E.GOLD,width=2)
    E.star(d,286,258,10,E.GOLD,points=4); E.star(d,1314,258,10,E.GOLD,points=4)
    ss = E.fit_size(d,t["subtitle"],face,36,1240,rtl)
    E.draw_center(d,W//2,308,t["subtitle"],face,ss,E.CREAM,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,E.GOLD,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED",E.SERIF,24,(170,160,140))
    return face,rtl

def diagram(d):
    """Counted: 22 seat stations 1-22, three companies, heart anchor."""
    cx, cy, R = W//2, 830, 330
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=E.GOLD,width=3)
    d.ellipse([cx-R+46,cy-R+46,cx+R-46,cy+R-46],outline=(90,80,60),width=1)
    cols = {"BUILT": E.GREEN, "VIRTUAL": (170,130,240)}
    pts, labels = [], []
    for i,n in enumerate(SEAT_N):
        a = -math.pi/2 + i*2*math.pi/22
        pts.append((int(cx+R*math.cos(a)), int(cy+R*math.sin(a))))
    # chords: seat 4 TACTVS - seat 7 CONVOKE (both 85); 11-19 built arc inner
    d.line([pts[3],pts[6]],fill=(150,110,220),width=4)
    for i in range(10,18):
        d.line([pts[i],pts[i+1]],fill=E.GREEN,width=3)
    for i,(x,y) in enumerate(pts):
        n = SEAT_N[i]; col = cols[company(n)]
        d.ellipse([x-36,y-36,x+36,y+36],fill=(30,24,40),outline=col,width=3)
        E.draw_center(d,x,y-2,str(n),E.SERIF_BOLD,30,col)
        labels.append(n)
    d.ellipse([cx-118,cy-118,cx+118,cy+118],fill=(90,20,40),outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy-52,"REBIS",E.SERIF_BOLD,32,E.GOLD_BRIGHT)
    E.draw_center(d,cx,cy+2,"53",E.SERIF_BOLD,52,E.CREAM)
    E.draw_center(d,cx,cy+56,"VIRTIO 93",E.SERIF,26,E.GOLD_BRIGHT)
    assert labels==list(range(1,23)) and len(labels)==22
    assert [company(n) for n in labels].count("VIRTUAL")==4
    assert [company(n) for n in labels].count("BUILT")==18
    E.draw_center(d,cx,1252,FORMULA,E.SERIF_BOLD,36,E.CREAM)
    E.draw_center(d,cx,1298,PATHS,E.SERIF,29,E.GOLD_BRIGHT)
    return labels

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
    img,d=base(); face,rtl=head(d,t); labels=diagram(d); body_panel(d,t,face,rtl)
    return img,labels

def contact(images,path):
    cw,chh=640,800
    sheet=Image.new("RGB",(cw*3+80,chh*4+220),E.OBSIDIAN)
    sd=ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20],outline=E.GOLD,width=3)
    E.draw_center(sd,sheet.width//2,78,"AVF VIRTUAL HARDWARE — DEVICE SEAT BUILT",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"AVF VIRTUAL HARDWARE — DEVICE SEAT BUILT",
      "verdict_line":"YES at device seat, NO at transduction: 4 virtual devices BUILT/WIRED/VERIFIED 179/179 v0.28.0, VIRTUAL never SENSED, literal ABSENT proven, pVM ARM64/test-unit only, SM-S166V excluded Knox unspent",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"22 seat stations 1-22 counted by code: violet 4/20/21/22 VIRTUAL devices, green 18 built seats; chord seat4-seat7 (TACTVS=CONVOKE=85), REBIS 53 heart, VIRTIO 93",
      "tabvla":{v:ordinal(v) for v in ["REBIS","VIRTIO","BLOOMING","LOTUS","MANIFEST","SENSOR","QASPARR","TACTVS","ODORATVS","GVSTVS","VSOCK","VIRTUAL"]},
      "bank":"English ordinal","tier":"correspondence",
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,23))
        name=f"PLATE-AVFVIRTUAL-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-AVFVIRTUAL-TWELVE-TONGUES-CONTACT-SHEET.png"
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
