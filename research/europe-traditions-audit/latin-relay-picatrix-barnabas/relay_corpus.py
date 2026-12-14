#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# RELAY_CORPUS.PY — Europe Source 5 corpus machinery.
# MECHANISM: Ragg 1907 prints Italian (even pages) facing
# English (odd pages); the djvu OCR interleaves them page by
# page. Paragraphs in the parallel-text span are classified
# Italian vs English by stopword score with 5-paragraph
# smoothing (pages are runs of paragraphs), published entire
# below so any hand recomputes the seat. DOCTRINE: the seat
# is classifier-extracted Italian OCR, scoped as such in
# CORPUS-SEAT — never dressed as a clean transcription.
# OCR noise (he for e, chrissto, iessu) stands as seated.
# Picatrix Latin corpus: NOT-SEATED (LR-18 gate) — no code
# path seats Pingree; the refusal is structural, printed.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 39' Sagittarius, Luna in 23° 31' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib, pathlib, re, unicodedata
HERE = pathlib.Path(__file__).resolve().parent
IT21 = "ABCDEFGHILMNOPQRSTUVZ"   # Italian order, JKWXY foreign
AGRIPPA = dict(zip("ABCDEFGHIKLMNOPQRSTVXYZ",
    [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500]))
AGRIPPA.update({"J":9,"U":200,"W":None})
ORDINAL = {c:i+1 for i,c in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ")}
IT_STOP = set("che il di he non per con la le li lo della delle del dei in una uno sono dio iessu iessa chrissto maria disse rispose allora quando questo questa quello quelli tutti ogni molto grande santo profeta signore loro suo sua mio mia tuo nostro voi noi io tu egli ma se come anche piu ne ci si al alla dal nel nella era fu ha hanno cho qnello qnelli qnal quale quali perche imperoche azioche chome homo homeni uerita nerita satana gabrielo angelo langelo uergine fiolo figliolo popullo legie cuore anima spirito mondo tera cielo uita morte peccato".split())
EN_STOP = set("the and of to that he was for it with as his they at be this have from or one had by but not what all were we when your can said there use an each which she do how their if will up other about out many then them these so some her would make like him into time has look two more go see no way could people my than first been call who its now find long down day did get come made may god jesus christ mary answered then".split())
def words_of(text):
    return re.findall(r"[A-Za-zÀ-ÿ']+", text)
def fold(word):
    # MECHANISM: strip accents, uppercase, keep A-Z; Italian
    # folding only — u/v, i/j stand as OCR prints them (the
    # Vienna scribe's glyphs are the seat, Source 4 precedent
    # parted here with reasoning in CORPUS-SEAT).
    w = unicodedata.normalize("NFD", word.upper())
    return "".join(c for c in w if "A" <= c <= "Z")
def italian_paragraphs():
    lines = (HERE/"data/corpus/ragg1907.txt").read_text(
        encoding="utf-8", errors="ignore").splitlines()
    # Parallel-text span: title line to "Fine dello euangelio".
    start = next(i for i,l in enumerate(lines)
                 if "Vero  euangelio" in l)
    end = next(i for i,l in enumerate(lines)
               if "Fine  dello  euangelio" in l)
    paras, cur = [], []
    for l in lines[start:end+1]:
        if l.strip(): cur.append(l.strip())
        elif cur: paras.append(" ".join(cur)); cur=[]
    if cur: paras.append(" ".join(cur))
    def diff(p):
        w = [x.lower() for x in words_of(p)]
        return sum(x in IT_STOP for x in w) - sum(x in EN_STOP for x in w)
    ds = [diff(p) for p in paras]
    sm = [sum(ds[j] for j in range(max(0,i-2), min(len(paras),i+3)))
          for i in range(len(paras))]
    # Running heads ("4 THE GOSPEL OF BARNABAS") are the
    # edition's furniture, not the Vienna text: dropped,
    # counted in CORPUS-SEAT, never silently.
    it = [p for p,s in zip(paras,sm) if s > 0
          and not (len(words_of(p)) <= 7 and
                   ("GOSPEL" in p.upper() or "BABNABAS" in p.upper()
                    or "BASNABAS" in p.upper()))]
    return it, paras, start, end
def load_units(n_units=12):
    # MECHANISM: sequential blocks of Italian paragraphs,
    # word-balanced; segments = paragraph-quarters per block.
    it,_,_,_ = italian_paragraphs()
    total = sum(len(words_of(p)) for p in it)
    target, units, cur, curw = total/n_units, [], [], 0
    for p in it:
        cur.append(p); curw += len(words_of(p))
        if curw >= target and len(units) < n_units-1:
            units.append(cur); cur, curw = [], 0
    if cur: units.append(cur)
    out=[]
    for i,block in enumerate(units,1):
        bounds=[round(j*len(block)/4) for j in range(5)]
        segs=[(f"Barnabas-IT block {i} quarter {j+1}",
               [w for p in block[bounds[j]:bounds[j+1]]
                for w in words_of(p)]) for j in range(4)
              if block[bounds[j]:bounds[j+1]]]
        out.append({"label":f"Barnabas-IT block {i}",
                    "group":"barnabas_it","segments":segs,
                    "paragraphs":len(block)})
    return out
if __name__=="__main__":
    it,paras,s,e = italian_paragraphs()
    print(s,e,len(paras),len(it),
          len(words_of(" ".join(it))))
# 93 — Live, Love, and let Love, Live.
