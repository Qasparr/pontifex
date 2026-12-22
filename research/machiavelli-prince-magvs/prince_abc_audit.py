#!/usr/bin/env python3
# 93
# Epigraph: "Method of Science, Aim of Religion."
# PRINCE_ABC_AUDIT.PY — ABC notation audit of Machiavelli, Il Principe /
# The Prince, Italian and English (Ricci) entire, 26 chapters each.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: A-G filter entire (house Whole-Book ABC Audit method):
# keep letters A-G/a-g, uppercase = notes. No key/rhythm/barline added;
# filter is experiment. Tests frozen before run: (1) key holds iff modal
# note modal in >=2/3 chapters AND share>=20%; (2) repeated >=8-note
# phrase whose occurrences come from different word cores = musical
# candidate; (3) distribution NOT tongue-frequency iff chi2 p<0.001
# (df6) AND TVD>=0.05 vs published English/Italian letter frequencies
# renormalized over A-G. Composition BUILT only if all three pass.
# DOCTRINE: negative at full size is honour; thresholds never tuned.
# Inputs: data/prince-ricci-en.txt (Gutenberg 57037, public domain),
# data/principe-it.html (Opera Omnia transcription, public-domain text).
# Processes: parse 26 chapters, filter, three tests, weighings.
# Outputs: audit.json. Tolerances: exact counts; chi2 via math.erfc series.
import re, json, math, html, hashlib, collections, pathlib
BASE=pathlib.Path(__file__).parent
EN_FREQ=dict(A=8.17,B=1.49,C=2.78,D=4.25,E=12.70,F=2.23,G=2.02)
IT_FREQ=dict(A=11.74,B=0.92,C=4.50,D=3.73,E=11.79,F=0.95,G=1.64)
def chi2_p(x,df=6):
    # regularized upper gamma Q(df/2,x/2), series/continued fraction
    a=df/2; xx=x/2
    if xx<a+1:
        s=1/a; t=s
        for n in range(1,200):
            t*=xx/(a+n); s+=t
        return 1-s*math.exp(-xx+a*math.log(xx)-math.lgamma(a))
    b=xx+1-a; c=1e300; d=1/b; h=d
    for i in range(1,200):
        an=-i*(i-a); b+=2; d=an*d+b
        if abs(d)<1e-300: d=1e-300
        c=b+an/c
        if abs(c)<1e-300: c=1e-300
        d=1/d; delta=d*c; h*=delta
        if abs(delta-1)<1e-12: break
    return math.exp(-xx+a*math.log(xx)-math.lgamma(a))*h
def stream(text): return ''.join(c.upper() for c in text if c.upper() in 'ABCDEFG' and c.isalpha())
def audit(chapters,freq):
    streams=[stream(c) for c in chapters]; whole=''.join(streams)
    counts=collections.Counter(whole); n=len(whole)
    tot=sum(freq.values()); exp={k:n*v/tot for k,v in freq.items()}
    chi=sum((counts[k]-exp[k])**2/exp[k] for k in 'ABCDEFG')
    tvd=0.5*sum(abs(counts[k]/n-freq[k]/tot) for k in 'ABCDEFG')
    modal=counts.most_common(1)[0]
    seg_modal=sum(1 for s in streams if s and collections.Counter(s).most_common(1)[0][0]==modal[0])
    # repeated 8-grams with word-core diversity (sample whole text words)
    words=re.findall(r"[A-Za-zÀ-ÿ']+",' '.join(chapters))
    # map note index to word index
    note_word=[]
    for wi,w in enumerate(words):
        note_word += [wi]*len(stream(w))
    grams=collections.defaultdict(list)
    for i in range(len(whole)-7): grams[whole[i:i+8]].append(i)
    reps={g:v for g,v in grams.items() if len(v)>=2}
    musical=0; examples=[]
    for g,idxs in reps.items():
        cores=set()
        for i in idxs[:20]:
            ws=[words[note_word[j]].lower() for j in range(i,i+8)]
            cores.add(' '.join(ws[1:-1]))
        if len(cores)>1:
            musical+=1
            if len(examples)<5: examples.append([g,len(idxs)])
    return dict(notes=n,counts={k:counts[k] for k in 'ABCDEFG'},
      pct={k:round(100*counts[k]/n,2) for k in 'ABCDEFG'},
      modal=modal[0],modal_share=round(modal[1]/n,4),
      chapters_modal_agree=f"{seg_modal}/{len(chapters)}",
      key_holds=bool(seg_modal>=2*len(chapters)/3 and modal[1]/n>=0.20),
      chi2=round(chi,1),p=chi2_p(chi),tvd=round(tvd,4),
      not_tongue_frequency=bool(chi2_p(chi)<0.001 and tvd>=0.05),
      repeated_8grams=len(reps),musical_candidates=musical,examples=examples,
      chapter_notes=[len(s) for s in streams],
      finalis=''.join(s[-1] for s in streams if s))
def weigh(w): return sum(ord(c)-64 for c in w.upper() if 'A'<=c<='Z')
en=(BASE/'data/prince-ricci-en.txt').read_text(encoding='utf-8-sig')
en_body=en.split('CHAPTER I',1)[1].split('\nTHE END',1)[0]
parts=re.split(r'\nCHAPTER (?:[IVX]+)\b',en_body)
en_chapters=parts[:26]
it_html=(BASE/'data/principe-it.html').read_text(encoding='utf-8',errors='ignore')
it=re.sub(r'<script.*?</script>|<style.*?</style>','',it_html,flags=re.S)
it=html.unescape(re.sub(r'<[^>]+>',' ',it))
it_body=re.split(r'Capitolo I\b',it,1)[1]
it_parts=re.split(r'Capitolo (?:[IVX]+)\b',it_body)
it_chapters=it_parts[:26]
terms=['MACHIAVELLI','PRINCE','PRINCIPE','VIRTV','VIRTU','FORTVNA','FORTUNA','FORTUNE','STATE','STATO','ARMS','ARMI','LAWS','LEGGI','FOX','VOLPE','LION','LEONE','FEAR','LOVE','CRUELTY','CRUDELTA','FAITH','FEDE','APPEARANCE','NECESSITY','NECESSITA','POWER','POTERE','PEOPLE','POPOLO','NOBLES','GRANDI','LIBERTY','LIBERTA','ITALY','ITALIA','FLORENCE','FIRENZE','MEDICI','CESARE','BORGIA','VALENTINO','SAVONAROLA','PROPHET','PROFETA','ENDS','MEANS','MERCENARY','MERCENARI','OWN','PROPRIE']
out=dict(sources={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in (BASE/'data').iterdir()},
 chapters_en=len(en_chapters),chapters_it=len(it_chapters),
 english=audit(en_chapters,EN_FREQ),italian=audit(it_chapters,IT_FREQ),
 weighings={t:weigh(t) for t in terms})
for lang in ('english','italian'):
    a=out[lang]; a['composition_built']=bool(a['key_holds'] and a['musical_candidates']>0 and a['not_tongue_frequency'])
(BASE/'audit.json').write_text(json.dumps(out,indent=1))
print(json.dumps(out,indent=1))
# 93 — Live, Love, and let Love, Live.
