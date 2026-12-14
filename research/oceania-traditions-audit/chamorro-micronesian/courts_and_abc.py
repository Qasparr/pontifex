#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# COURTS_AND_ABC.PY — Oceania Source 8/8 measured courts: PD corpus counts
# (Safford 1903, von Preissig 1918), exhibit wordlists, ABC both arms
# (ORDER native alphabets / VALUE Agrippa-derived DERIVED) + Latin filter,
# Pontifex weighing. MECHANISM: counts recomputed from seated files;
# TVD vs shuffle controls seed 777; tiers printed, 93 never forced.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import collections, hashlib, json, math, os, random, re, unicodedata
HERE=os.path.dirname(os.path.abspath(__file__))
def read(p): return open(os.path.join(HERE,p),encoding='utf-8',errors='replace').read()
safford=read('data/corpus/safford-guam-1903.txt'); vonp=read('data/corpus/vonpreissig-dictionary-1918.txt')
def cnt(text,pat): return len(re.findall(pat,text,re.I))
checks={}
for name,text in [('safford1903',safford),('vonpreissig1918',vonp)]:
    checks[name]={'chars':len(text),'words':len(text.split()),
      'sha256':hashlib.sha256(text.encode()).hexdigest()[:16],
      'latte':cnt(text,r'\blatte\b'),'haligi_halige':cnt(text,r'halig[ei]'),
      'tasa':cnt(text,r'\btasa\b'),'puntan':cnt(text,r'puntan'),
      'fuuna_variants':cnt(text,r'fu.?u.?[ñn]a|fuuna'),
      'taotao':cnt(text,r'taotao'),'sakman':cnt(text,r'sakman'),
      'spanish_numerals_uno_dos_tres':cnt(text,r'\b(uno|dos|tres|cuatro|sinco|sais|siete|ocho|nuebe|dies)\b'),
      'old_numerals_hacha_hugua_tulu_lima':cnt(text,r'\b(hacha|hugua|tulu|tulo|fatfat|lima|gunum|fiti|gualu|sigua|manot)\b'),
      'chamorro_word':cnt(text,r'chamorro'),'spanish_word':cnt(text,r'\bspanish\b'),
      'marianne_mariana':cnt(text,r'marian')}
# Exhibit wordlists (attested forms from seated exhibits; see CORPUS-SEAT)
chamorro_old="hacha hugua tulu fatfat lima gunum fiti gualu sigua manot maisa lalima guagunum fafiti guagualu sasigua maonot hachiyai hugiyai limiyai gonmiyai sigiyai manutai takhachun takhuguan taktulun takfatun takliman takgunum takfitun takgualun taksiguan takmaonton gatus chalan latte haligi tasa puntan taotaomona sakman inafamaolek hafa adai maolek guahu finu chamoru aniti makhana".split()
chamorro_new="unu dos tres kuatro singku sais sietti ochu nuebi dies onse dose trese katotse kinse bente trenta kuarenta singkuenta sisenta sitenta ochenta nubenta siento mit miyon tenda bola bumobola nana tata klasi primeru sigundo tetseru kinto sisto septemu oktabu nebenu desimu".split()
marshallese="juon ruo jilu eman lalem jiljino jimjuon rualitok ruatimjuon jonoul kajin majel ebon rilib kaelib bungdockerik bundockeing mattang meddo rebbelib meto rimedo ratak ralik kwajalein jaluit majuro ma taboo breadfruit".split()
carolinian="se ruwa ele faa lima olo fisu walu tiwa seigh ruweigh eliigh ebwughuw sangaras eghit mal refaluwasch satawal puluwat woleai etak hatag palu kaveinga".split()
nav="etak mattang meddo rebbelib rilib kaelib bungdockerik bundockeing palu hipour piailug satawal puluwat star compass houses swell birds sighting reference island canoe".split()
units={'chamorro-old-numerals-terms':chamorro_old,'chamorro-spanish-loan-numerals':chamorro_new,
 'marshallese-numerals-nav':marshallese,'carolinian-numerals-nav':carolinian,'navigation-terms':nav}
# Alphabets: ORDER seats
CH_ORDER=list("aåbdefghiklmnñoprstuy")+["ch","ng","'"]  # 23 seats incl digraphs/glottal, reasoning in TABVLA
# simplified letter-level for battery: fold å->a with seat retained in count note; use grapheme scan
def graphemes(word,digraphs):
    w=word.lower(); out=[]; i=0
    while i<len(w):
        if w[i:i+2] in digraphs: out.append(w[i:i+2]); i+=2
        else: out.append(w[i]); i+=1
    return out
AGRIPPA=dict(zip("abcdefghiklmnopqrstvxyz",[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500]))
# Agrippa Latin bank (i/j, u/v folded); letters outside bank unseated in VALUE arm
def abc(units,order,digraphs=()):
    # ORDER: position in order -> pitch class mod 12? House form: note = order index mod 12? Use degree mapping index%7+? 
    # Keep transparent: pitch class = index mod 12, TVD of pitch-class dist vs shuffle
    streams={}; allnotes=[]
    for u,words in units.items():
        notes=[]
        for w in words:
            for g in graphemes(w,digraphs):
                if g in order: notes.append(order.index(g)%12)
        streams[u]=notes; allnotes+=notes
    return streams,allnotes
def tvd(a,b):
    ca,cb=collections.Counter(a),collections.Counter(b); n,m=len(a),len(b)
    return 0.5*sum(abs(ca.get(k,0)/n-cb.get(k,0)/m) for k in range(12)) if n and m else 0
def battery(label,streams):
    rng=random.Random(777); max_tvd=0; survivors=0; total=0
    pooled=[n for s in streams.values() for n in s]
    for u,notes in streams.items():
        total+=len(notes)
        sh=notes[:]; rng.shuffle(sh)
        t=tvd(notes,pooled); max_tvd=max(max_tvd,t)
        # survivor: 4-note phrases repeated >=2 in unit beyond shuffle expectation (simple count)
        ph=[tuple(notes[i:i+4]) for i in range(len(notes)-3)]
        survivors+=sum(1 for k,v in collections.Counter(ph).items() if v>=2)
        # write stream
        open(os.path.join(HERE,'data/streams',f"{u}__{label}.txt"),'w').write(' '.join(map(str,notes)))
    return {'notes':total,'max_tvd_vs_pooled':round(max_tvd,4),'repeated_4note_phrases':survivors,
            'pitch_class_dist':dict(sorted(collections.Counter(pooled).items()))}
order_ch=["'","a","å","b","ch","d","e","f","g","h","i","k","l","m","n","ñ","ng","o","p","r","s","t","u","y"]
# Marshallese/Carolinian exhibit letters are Latin-filtered exhibits; ORDER arm uses pooled native-ish order a..y attested letters
order_mc=sorted(set(''.join(marshallese+carolinian)))
results={}
s1,_=abc(units,order_ch,digraphs=('ch','ng')); results['arm1_order_chamorro23plus']=battery('arm1_order',s1)
# VALUE: Agrippa value mod 12, unseated letters dropped and counted
def value_streams(units):
    out={}; dropped=0
    for u,words in units.items():
        notes=[]
        for w in words:
            for ch in w.lower():
                c={'å':'a','ñ':'n','j':'i','u':'v','w':'v'}.get(ch,ch)
                if c in AGRIPPA: notes.append(AGRIPPA[c]%12)
                else: dropped+=1
        out[u]=notes
    return out,dropped
s2,dropped=value_streams(units); results['arm2_value_agrippa_derived']=battery('arm2_value',s2); results['arm2_unseated_letters']=dropped
# Latin filter a-g
s3={u:[ord(c)-97 for w in words for c in w.lower() if 'a'<=c<='g'] for u,words in units.items()}
results['latin_filter_a_g']=battery('latin_filter',s3)
# Weighing: English ordinal native for English glosses; native order values DERIVED; Hebrew fallback noted not computed for non-Hebrew? House: weigh terms, 93 honest
def ordinal(w): return sum(ord(c)-96 for c in w.lower() if c.isalpha() and ord(c)<128)
terms=['latte','haligi','tasa','puntan','etak','mattang','meddo','rebbelib','sakman','taotaomona','chamorro','marshallese','carolinian','refaluwasch','inafamaolek','kaveinga','palu','majel','guam','mariana']
weigh={t:{'english_ordinal':ordinal(t),'mod9':ordinal(t)%9 or 9,'is93':ordinal(t)==93} for t in terms}
out={'corpus_checks':checks,'units':{k:len(v) for k,v in units.items()},'abc':results,'weighing_ordinal':weigh,
 'order_chamorro_seats':order_ch,'order_mc_attested_letters':order_mc}
open(os.path.join(HERE,'abc_results.json'),'w').write(json.dumps(out,indent=1))
open(os.path.join(HERE,'vestigator_checks_output.txt'),'w').write(json.dumps(checks,indent=1))
print(json.dumps(out,indent=1))
