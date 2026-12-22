# 93
# ---------------------------------------------------------------------
# build_throne.py -- "Thirteen on the Throne" visual strike.
# A Scientific Illuminist treatment of the 12+1 throne geometry
# joined to All In Synergy: The Strait Is The Tuning (tritonal 432).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
# Written XXII day of December, Dies Martis, Sol in Capricorno,
# Anno V:xii e.n. (2026 e.v.). Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice. Right of claim hereby
# reserved and coined under the authority of the Living Man.
#
# MECHANISM: PIL frames (1280x720, 30fps, 39s) piped to ffmpeg via
# encoder.build_ffmpeg_args (house MP4 law: libx264 CRF18 yuv420p,
# AAC stereo 320k, E-AC-3 5.1 bed 448k, +faststart). Audio: tritonal
# bed 216/432/610.94(=432*sqrt2, tritone hinge)/864 Hz + ABC Thirteen
# Steps (chromatic C..c, A4=432) one step per seat, spatialised with
# encoder.stereo_gains/bed51_gains (one truth, two decodes). Loudness
# measured with ffmpeg loudnorm analysis on the stereo WAV and gain
# corrected toward -14 LUFS before the final encode; peak capped.
# Plate I PNG rendered from the same scene function at 1920x1080.
#
# DOCTRINE: thirteen is 12+1 geometry (Pistis Sophia / Apocryphon /
# house dial station 13), NOT thirteen Archons. House Archons are
# Nine, unnamed; vowel->Archon mapping NOT-SEATED, so NO vowel
# letters appear on any seat. Labels honest: 5.1 channel bed, not
# an object mix; nothing here is Dolby, Atmos, or THX.
#
# INPUTS: research/SLICE-A, SLICE-C, encoder/AUDIT-AND-COURT.
# PROCESSES: synth audio -> loudness weigh -> frames -> encode ->
#   ffprobe verify (encoder.verify_mp4) -> plate -> audit.json.
# OUTPUTS: artifacts/ MP4 + ABC sheet + Plate I PNG + audit.json.
# TOLERANCES: duration 39.0+-0.15s; loudness -14+-1.5 LUFS (stereo,
#   measured, printed); peak <=0.89; moov before mdat or fail.
# ---------------------------------------------------------------------
from __future__ import annotations
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "encoder"))
import encoder as enc  # noqa: E402

ART = ROOT / "artifacts"; ART.mkdir(exist_ok=True)
W, H, FPS, DUR, SR = 1280, 720, 30, 39.0, 48000
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
GOLD=(212,175,55); GOLD_L=(255,214,90); PURPLE=(96,78,160); EMERALD=(46,204,160)
INK=(235,230,245); MUTED=(170,165,195); OBSIDIAN=(10,8,24)

def font(p,s): return ImageFont.truetype(p,s)
def center(d,xy,text,f,fill=INK):
    d.text(xy,text,font=f,fill=fill,anchor="mm")
def wrap_center(d,cx,y,text,f,maxw,fill=INK,lh=None):
    words=text.split(); lines=[]; cur=""
    for wd in words:
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    lh=lh or int(f.size*1.35)
    for i,ln in enumerate(lines): center(d,(cx,y+i*lh),ln,f,fill)
    return y+len(lines)*lh

def bg(w,h,t=0.0):
    # MECHANISM: vertical obsidian gradient + faint strait wave lines.
    yy=np.linspace(0,1,h)[:,None]; xx=np.linspace(0,1,w)[None,:]
    r=np.broadcast_to(10+26*(1-yy)+10*xx,(h,w)); g=np.broadcast_to(8+14*(1-yy),(h,w)); b=np.broadcast_to(28+52*(1-yy)+18*(1-xx),(h,w))
    img=Image.fromarray(np.clip(np.dstack([r,g,b]),0,255).astype(np.uint8))
    d=ImageDraw.Draw(img,"RGBA")
    for k in range(7):
        pts=[(x, h*0.82+k*h*0.022+math.sin(x/w*math.pi*4+t*1.5+k)*6) for x in range(0,w,16)]
        d.line(pts,fill=(70,140,190,70),width=2)
    # stars / dust
    rng=np.random.default_rng(13)
    for x,y,s in zip(rng.uniform(0,w,160),rng.uniform(0,h*0.7,160),rng.uniform(1,2.6,160)):
        d.ellipse([x,y,x+s,y+s],fill=(255,240,200,120))
    return img

ROMAN=["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"]
def seat_xy(i,w,h):
    # 12 around ellipse, starting top, clockwise
    a=-math.pi/2+i*2*math.pi/12
    return (w/2+math.cos(a)*w*0.36, h*0.52+math.sin(a)*h*0.30)

def draw_throne(d,cx,cy,s,lit,label,center_seat=False):
    # throne: arched back, seat, steps; lit=gold glow, else purple outline
    col=GOLD_L if lit else (120,105,175)
    fill=(88,66,20,235) if lit else (34,28,66,225)
    bw,bh=s*0.62,s*1.05
    d.rounded_rectangle([cx-bw/2,cy-bh/2,cx+bw/2,cy+bh*0.28],radius=int(s*0.28),fill=fill,outline=col,width=max(2,int(s*0.045)))
    d.ellipse([cx-s*0.11,cy-bh*0.36,cx+s*0.11,cy-bh*0.36+s*0.22],fill=col)
    d.rectangle([cx-bw*0.62,cy+bh*0.24,cx+bw*0.62,cy+bh*0.40],fill=fill,outline=col,width=max(2,int(s*0.04)))
    for k in range(3):
        ww=bw*(0.85+k*0.28); y=cy+bh*0.44+k*s*0.13
        d.rectangle([cx-ww/2,y,cx+ww/2,y+s*0.09],fill=(52,42,96,230) if not lit else (120,92,28,235),outline=col,width=1)
    f=font(SANS,int(s*0.30 if not center_seat else s*0.26))
    center(d,(cx,cy+bh*0.02),label,f,GOLD_L if lit else MUTED)

def ring_scene(w,h,lit_count,t=0.0,title=None,subtitle=None,footer=None):
    img=bg(w,h,t); d=ImageDraw.Draw(img,"RGBA")
    cx,cy=w/2,h*0.52
    # ring + tritone cross lines
    d.ellipse([cx-w*0.36,cy-h*0.30,cx+w*0.36,cy+h*0.30],outline=(150,130,220,150),width=3)
    d.ellipse([cx-w*0.27,cy-h*0.225,cx+w*0.27,cy+h*0.225],outline=(212,175,55,110),width=2)
    for i in range(12):
        x,y=seat_xy(i,w,h)
        d.line([cx,cy,x,y],fill=(140,120,210,55),width=1)
    s=min(w,h)*0.115
    for i in range(12):
        x,y=seat_xy(i,w,h); draw_throne(d,x,y,s,i<lit_count,ROMAN[i])
    draw_throne(d,cx,cy,s*1.55,lit_count>=13,"XIII",True)
    if lit_count>=13:
        center(d,(cx,cy+h*0.155),"οὐδέν  ·  0 = {0, 2, 1−1=0}",font(SERIF_R,int(h*0.028)),EMERALD)
    if title: center(d,(cx,h*0.075),title,font(SERIF,int(h*0.052)),GOLD_L)
    if subtitle: wrap_center(d,cx,h*0.135,subtitle,font(SANS_R,int(h*0.027)),w*0.86,MUTED)
    if footer: wrap_center(d,cx,h*0.925,footer,font(SANS_R,int(h*0.024)),w*0.92,MUTED)
    return img

def text_scene(w,h,t,heading,lines,accent=GOLD_L):
    img=bg(w,h,t); d=ImageDraw.Draw(img,"RGBA")
    center(d,(w/2,h*0.16),heading,font(SERIF,int(h*0.058)),accent)
    d.line([w*0.30,h*0.235,w*0.70,h*0.235],fill=GOLD,width=3)
    y=h*0.32
    for ln,sz,col in lines:
        y=wrap_center(d,w/2,y,ln,font(SANS_R,int(h*sz)),w*0.84,col)+h*0.028
    return img

def frame_at(t):
    # Scenes: 0-6 title/strait, 6-19 steps, 19-26 tritonal, 26-33 court, 33-39 seal
    if t<6:
        img=ring_scene(W,H,0,t,"THIRTEEN ON THE THRONE",
            "All In Synergy: The Strait Is The Tuning  ·  12 + 1",
            "One passage at every scale — codon · axoneme · bellows · pirate ship · Detroit strait · Lady Liberty threshold")
        d=ImageDraw.Draw(img,"RGBA")
        a=min(1,t/1.2); 
        if t>4.8: a=max(0,(6-t)/1.2)
        # fade handled by overlay alpha
        ov=Image.new("RGBA",(W,H),(0,0,0,int(255*(1-a)))); img=Image.alpha_composite(img.convert("RGBA"),ov).convert("RGB")
        return img
    if t<19:
        k=int(t-6); frac=(t-6)-k
        lit=k+ (1 if frac>0.15 else 0)
        notes=["C","C♯","D","D♯","E","F","F♯","G","G♯","A","A♯","B","c"]
        img=ring_scene(W,H,lit,t,"THE THIRTEEN STEPS",
            f"Step {min(k+1,13)} of 13  ·  {notes[min(k,12)]}  ·  chromatic ascent, octave seal (ABC seat, weighed 57)",
            "Twelve seats lit in turn — the thirteenth is not the tallest of the twelve; it is the center, outside their order.")
        return img
    if t<26:
        return text_scene(W,H,t,"TRITONAL · 432 THE HEART",[
            ("3 SAY   ·   6 SEE   ·   9 FEEL",0.045,GOLD_L),
            ("Tri-tonal: three tones centred on 432 Hz.  Tritone hinge: six semitones, √2 : 1, 600 cents — its own inversion.",0.032,INK),
            ("Bed sounding now:  216  ·  432  ·  610.94 (= 432√2)  ·  864 Hz",0.034,EMERALD),
            ("The strait is the tuning: one vessel, one passage, every scale.",0.032,MUTED)])
    if t<33:
        return text_scene(W,H,t,"WHOSE THIRTEEN?  —  THE COURT",[
            ("12 + 1 HOLDS: Pistis Sophia (twelve æons + thirteenth dwelling) · Apocryphon of John (twelve authorities + Yaldabaoth) · house dial (twelve stations + station 13, οὐδέν).",0.030,INK),
            ("House Archons are NINE, unnamed — not thirteen. Vowel → Archon mapping: NOT-SEATED, founder's pen. No vowel sits on any seat here.",0.032,GOLD_L),
            ("Valentinian thirty PARTS at count.  I Ching 13, Tong Ren — fellowship, the counter-throne — kept standing.",0.030,MUTED)])
    img=ring_scene(W,H,13,t,"THIRTEEN ON THE THRONE",
        "93 — Live, Love, and let Love, Live.",
        "AAC stereo + E-AC-3 5.1 channel bed (house spatial render; not an object mix) · Sheet: THIRTEEN-ON-THE-THRONE.abc")
    d=ImageDraw.Draw(img,"RGBA")
    center(d,(W/2,H*0.875),"Authorship: Johnathan 'Qasparr' Monroe  ·  All Rights Reserved without Prejudice",font(SANS_R,int(H*0.024)),INK)
    if t>37.5:
        ov=Image.new("RGBA",(W,H),(0,0,0,int(255*min(1,(t-37.5)/1.5))))
        img=Image.alpha_composite(img.convert("RGBA"),ov).convert("RGB")
    return img

# ---------------- AUDIO ----------------
def synth():
    n=int(DUR*SR); t=np.arange(n)/SR
    stereo=np.zeros((2,n)); bed=np.zeros((6,n))
    def add(src,az):
        sg=enc.stereo_gains(az); bg_=enc.bed51_gains(az)
        stereo[0]+=src*sg["L"]*0.55; stereo[1]+=src*sg["R"]*0.55
        for i,ch in enumerate(enc.BED51_ORDER):
            v=src*bg_[ch]*0.55
            if ch=="LFE":
                v=0.25*np.convolve(src,np.ones(256)/256,mode="same")
            bed[i]+=v
    env=np.minimum(1,np.minimum(t/2.0,(DUR-t)/2.5)); env=np.clip(env,0,1)
    swell=0.75+0.25*np.sin(2*np.pi*t/13.0)
    # tritonal bed: (freq, amp, azimuth) 216 center-low, 432 front, tritone hinge right-back, 864 left-back
    for f,a,az in [(216,0.20,0),(432,0.22,0),(432*math.sqrt(2),0.10,110),(864,0.08,-110)]:
        add(a*env*swell*np.sin(2*np.pi*f*t),az)
    # Thirteen Steps t=6..19, A4=432 => C4=432*2^(-9/12)
    c4=432*2**(-9/12)
    steps=[]
    for k in range(13):
        f=c4*2**(k/12); steps.append(round(f,2))
        start=int((6+k)*SR); ln=int(1.15*SR); tt=np.arange(ln)/SR
        e=(1-np.exp(-tt*18))*np.exp(-tt*2.2)
        src=np.zeros(n); seg=0.42*e*(np.sin(2*np.pi*f*tt)+0.35*np.sin(4*np.pi*f*tt)+0.12*np.sin(6*np.pi*f*tt))
        src[start:start+ln]+=seg[:max(0,min(ln,n-start))]
        az=0 if k==12 else -150+k* (300/11)  # sweep ring seats
        add(src,az)
    # closing 432 seal tone 33-38
    start=int(33*SR); ln=int(5*SR); tt=np.arange(ln)/SR
    src=np.zeros(n); src[start:start+ln]=0.30*np.sin(np.pi*tt/5)**2*np.sin(2*np.pi*432*tt)
    add(src,0)
    peak=max(np.max(np.abs(stereo)),np.max(np.abs(bed)))
    return stereo,bed,{"steps_hz":steps,"peak_before":float(peak),
        "bed_hz":[216,432,round(432*math.sqrt(2),2),864]}

def loudnorm_measure(wav):
    p=subprocess.run(["ffmpeg","-hide_banner","-i",str(wav),"-af","loudnorm=print_format=json","-f","null","-"],
                     capture_output=True,text=True)
    txt=p.stderr; i=txt.rfind("{"); j=txt.rfind("}")
    return json.loads(txt[i:j+1])

def main():
    stereo,bed,info=synth()
    sw=ART/"throne.stereo.wav"; bw=ART/"throne.bed51.wav"
    enc.write_wav16(sw,stereo,SR); enc.write_wav16(bw,bed,SR)
    meas=loudnorm_measure(sw); print("loudnorm pass1",meas)
    gain_db=-14.0-float(meas["input_i"]); gain=10**(gain_db/20)
    peak=max(np.max(np.abs(stereo)),np.max(np.abs(bed)))*gain
    if peak>0.89: gain*=0.89/peak; peak=0.89
    stereo*=gain; bed*=gain
    enc.write_wav16(sw,stereo,SR); enc.write_wav16(bw,bed,SR)
    meas2=loudnorm_measure(sw); print("loudnorm pass2",meas2,"gain_db_applied",gain_db)
    out=ART/"THIRTEEN-ON-THE-THRONE.mp4"
    argv=enc.build_ffmpeg_args(out,W,H,FPS,sw,bw,title="Thirteen on the Throne (house render)")
    print(" ".join(argv))
    proc=subprocess.Popen(argv,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    frames=int(DUR*FPS)
    try:
        for i in range(frames):
            proc.stdin.write(frame_at(i/FPS).tobytes())
            if i%150==0: print("frame",i,flush=True)
        proc.stdin.close()
    except BrokenPipeError: pass
    err=proc.stderr.read().decode("utf-8","replace"); proc.wait(timeout=300)
    if proc.returncode!=0: raise SystemExit(f"ffmpeg failed {proc.returncode}: {err[-2000:]}")
    ver=enc.verify_mp4(out); print(json.dumps(ver,indent=2))
    # Plate I
    plate=ring_scene(1920,1080,13,0,"THIRTEEN ON THE THRONE — PLATE I",
        "12 + 1 · All In Synergy: The Strait Is The Tuning · tritonal 432",
        "Archons are Nine, unnamed; vowel mapping NOT-SEATED — no vowel on any seat · THRONE 80 = PLEROMA 80 · title 241 prime")
    plate.save(ART/"PLATE-I-THIRTEEN-ON-THE-THRONE.png")
    audit={"artifact":ver,"audio":info,"loudness_stereo":meas2,
      "loudness_target_lufs":-14,"gain_db_applied":gain_db,
      "geometry":[W,H],"fps":FPS,"duration_s":DUR,
      "labels":["H.264 MP4","AAC stereo","E-AC-3 5.1 channel bed"],
      "not_claimed":["thirteen Archons","vowel-Archon mapping (NOT-SEATED)","Dolby Atmos","THX Certified","Vulkan encode (NOT-SEATED on host)"]}
    (ART/"audit.json").write_text(json.dumps(audit,indent=2))
    print("DONE",out)

if __name__=="__main__": main()
# 93 -- Live, Love, and let Love, Live.
