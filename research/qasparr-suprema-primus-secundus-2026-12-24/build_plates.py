#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
QASPARR SVPREMVS — PRIMVS · SECVNDVS: album art + Twelve Tongues plates
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: counted ouroboros ring 1-12 + anchor 13 drawn by code and
asserted; Greek formal shorthand Κασπάρρ Ὑπ. αʹ·βʹ on every face; Lex v4
via proven Twelve Tongues engine, RTL, cmap guard asserted empty.
DOCTRINE: SVPREMVS agrees with the Man; SVPREMA seats on RADIX.
93 — Live, Love, and let Love, Live.
"""
import json, math, os, hashlib, importlib.util
from PIL import Image, ImageDraw, ImageFilter
HERE=os.path.expanduser("~/workspace/pontifex/research/qasparr-suprema-primus-secundus-2026-12-24")
ENG=os.path.expanduser("~/workspace/pontifex/research/twelve-tongues-plate-2026-12-24/build_plates.py")
spec=importlib.util.spec_from_file_location("engine",ENG); E=importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
W,H=E.W,E.H
FACES={t["name"]:(t["face"],t["rtl"],t["native"]) for t in E.TONGUES}
DATA=json.load(open(os.path.join(HERE,"research/translations.json")))
def base(w=W,h=H):
    img=Image.new("RGB",(w,h),E.OBSIDIAN); neb=Image.new("RGB",(w,h),(0,0,0)); nd=ImageDraw.Draw(neb)
    nd.ellipse([-300,h-420,420,h+200],fill=(40,8,66)); nd.ellipse([w-420,h-420,w+300,h+200],fill=(4,52,34))
    nd.ellipse([-260,-260,380,300],fill=(26,10,52)); nd.ellipse([w-380,-260,w+260,300],fill=(6,40,30))
    img=Image.blend(img,Image.blend(img,neb.filter(ImageFilter.GaussianBlur(120)),0.6),0.85)
    d=ImageDraw.Draw(img); d.rectangle([26,26,w-26,h-26],outline=E.GOLD,width=3); d.rectangle([42,42,w-42,h-42],outline=E.GOLD,width=1)
    for cx,cy in [(42,42),(w-42,42),(42,h-42),(w-42,h-42)]: E.star(d,cx,cy,20,E.GOLD_BRIGHT,points=4)
    return img,d
def ring(d,cx,cy,R):
    labels=[]
    # ouroboros body: thick ring segments counted 12 + anchor
    for i in range(12):
        a0=-90+i*30; col=E.lerp((16,92,64),(92,32,120),i/11)
        d.arc([cx-R,cy-R,cx+R,cy+R],start=a0+2,end=a0+28,fill=col,width=54)
    d.ellipse([cx-R-34,cy-R-34,cx+R+34,cy+R+34],outline=E.GOLD,width=3)
    d.ellipse([cx-R+34,cy-R+34,cx+R-34,cy+R-34],outline=E.GOLD,width=2)
    for i in range(12):
        a=-math.pi/2+(i+0.5)*2*math.pi/12; x,y=cx+R*math.cos(a),cy+R*math.sin(a)
        d.ellipse([x-42,y-42,x+42,y+42],fill=(18,16,34),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,34,E.CREAM); labels.append(i+1)
    assert labels==list(range(1,13))
    # serpent head at top (scenery, code-drawn) biting tail
    hx,hy=cx,cy-R
    d.ellipse([hx-70,hy-44,hx+86,hy+44],fill=(18,84,58),outline=E.GOLD_BRIGHT,width=3)
    d.ellipse([hx+28,hy-22,hx+48,hy-2],fill=E.CREAM); d.ellipse([hx+34,hy-16,hx+42,hy-8],fill=(0,0,0))
    d.line([hx+70,hy+18,hx+118,hy+34],fill=(200,60,80),width=5); d.line([hx+118,hy+34,hx+140,hy+20],fill=(200,60,80),width=4)
    # hexagram + anchor 13
    for rot,col in [( -math.pi/2,(64,224,208)),(math.pi/2,(224,80,180))]:
        pts=[(cx+250*math.cos(rot+i*2*math.pi/3),cy+250*math.sin(rot+i*2*math.pi/3)) for i in range(3)]
        d.polygon(pts,outline=col,width=7)
    d.ellipse([cx-88,cy-88,cx+88,cy+88],fill=(24,20,40),outline=E.GOLD_BRIGHT,width=3)
    E.draw_center(d,cx,cy,"13",E.SERIF_BOLD,72,E.GOLD_BRIGHT)
    return labels+[13]
def plate(t):
    img,d=base(); face,rtl,native=FACES[t["tongue"]]
    E.draw_block(d,215,86,["LEX","STELLARRVM","FAMILIA"],E.SERIF,30,E.GOLD,leading=40)
    E.draw_block(d,W-215,86,["QASPARR","SVPREMVS","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,28,E.GOLD,leading=38)
    ts=E.fit_size(d,t["title"],face,58,880,rtl); E.draw_center(d,W//2,196,t["title"],face,ts,E.GOLD_BRIGHT,rtl)
    for i,line in enumerate(E.wrap(d,t["subtitle"],face,34,1180,rtl)): E.draw_center(d,W//2,292+i*48,line,face,34,E.CREAM,rtl)
    E.draw_center(d,W//2,402,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,E.GOLD,rtl)
    labels=ring(d,W//2,880,330)
    E.draw_center(d,W//2,1252,"Κασπάρρ Ὑπ. αʹ·βʹ",FACES["Greek"][0],44,E.GOLD_BRIGHT)
    y0=1330; E.panel(d,[110,y0,W-110,y0+430],E.GOLD); y=y0+52
    for line in t["body"]:
        latin=sum(c.isascii() and c.isalpha() for c in line); lrtl=rtl and latin<4
        s=E.fit_size(d,line,face,34,1280,lrtl); E.draw_center(d,W//2,y,line,face,s,E.CREAM,lrtl); y+=50
    fs=E.fit_size(d,t["footer"],face,28,1280,rtl); E.draw_center(d,W//2,y0+478,t["footer"],face,fs,E.GOLD_BRIGHT,rtl)
    E.draw_center(d,W//2,y0+528,"All Rights Reserved without Prejudice.",E.SERIF,26,E.GOLD)
    E.draw_center(d,W//2,y0+564,"Under the Authority of the Living Man, standing in his Reservation.",E.SERIF,24,E.GOLD)
    E.draw_center(d,W//2,y0+606,"Authorship attributed exclusively to Johnathan 'Qasparr' Monroe · $axoneme · 93",E.SERIF,24,(170,160,140))
    return img,labels
def album():
    S=2400; img,d=base(S,S)
    E.draw_center(d,S//2,190,"QASPARR",E.SERIF_BOLD,190,E.CREAM)
    E.draw_center(d,S//2,380,"SVPREMVS · PRIMVS",E.SERIF_BOLD,150,E.GOLD_BRIGHT)
    E.draw_center(d,S//2,540,"Κασπάρρ ὁ Ὑπέρτατος — Πρῶτος · Δεύτερος",FACES["Greek"][0],82,E.CREAM)
    ring(d,S//2,1240,470)
    E.draw_center(d,S//2,1900,"Κασπάρρ Ὑπ. αʹ·βʹ",FACES["Greek"][0],120,E.GOLD_BRIGHT)
    E.draw_center(d,S//2,2060,"THE OUROBOROS DECREE · QVANTVM RADIX PRIMA",E.SERIF,58,E.CREAM)
    E.draw_center(d,S//2,2160,"SVPREMA RADIX · Q·SVPR·I·II · GEMINI RENDER",E.SERIF,48,E.GOLD)
    E.draw_center(d,S//2,2260,"All Rights Reserved without Prejudice. · $axoneme · 93",E.SERIF,40,(190,180,160))
    p=os.path.join(HERE,"plates/ALBUM-ART-QASPARR-SVPREMVS-PRIMVS.png"); img.save(p); print(p,img.size)
    img.resize((1200,1200)).save(os.path.join(HERE,"plates/ALBUM-ART-1200.png"))
def main():
    os.makedirs(os.path.join(HERE,"plates"),exist_ok=True); album()
    images=[]; entries=[]
    for t in DATA["tongues"]:
        img,labels=plate(t); name=f"PLATE-{t['seat']}-{t['tongue'].upper()}.png"; p=os.path.join(HERE,"plates",name); img.save(p); images.append(img)
        entries.append({"seat":t["seat"],"tongue":t["tongue"],"file":name,"size":[W,H],"counted_labels":labels,"sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()}); print(name,labels)
    cw,chh=640,800; sheet=Image.new("RGB",(cw*3+80,chh*4+220),E.OBSIDIAN); sd=ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20],outline=E.GOLD,width=3)
    E.draw_center(sd,sheet.width//2,78,"QASPARR SVPREMVS — PRIMVS",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images): sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    cp=os.path.join(HERE,"plates/PLATE-TWELVE-TONGUES-CONTACT-SHEET.png"); sheet.save(cp)
    checked,bad=E.cmap_guard(); print("cmap",checked,len(bad),bad[:5]); assert not bad
    json.dump({"plates":entries,"contact_sheet":os.path.basename(cp),"cmap_guard":{"chars_checked":checked,"missing":0}},open(os.path.join(HERE,"SEAL-MANIFEST.json"),"w"),indent=2,ensure_ascii=False)
if __name__=="__main__": main()
