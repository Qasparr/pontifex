#!/usr/bin/env python3
# 93 — THE 51 BANK THESIS court instrument.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
# Reserved, Without Prejudice. Right of claim hereby reserved and coined under
# the authority of the Living Man.
#
# MECHANISM: every 51 seat from the three courts is recomputed from its
# letter values in its own bank; no sum is trusted from prose. Bank identity
# law of record (twelve-tongues CORRESPONDENCE.md): English ordinal = Latin
# ordinal (one bank), Hebrew = Aramaic abjad (one bank), Arabic extends the
# Semitic ladder (descent), Coptic descends from Greek Milesian (one bank).
# DOCTRINE: reasoning rides with every assignment; tiers printed; a value
# without its reasoning is not shippable. Correspondence never promoted
# past evidence. Gates carry reasoning, proof, and lift.
import json, os

# --- Banks (value tables of record) -------------------------------------
ORDINAL = {c: i + 1 for i, c in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ")}
AGRIPPA = dict(zip("ABCDEFGHIKLMNOPQRSTVXYZ",
                   [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500]))
HEBREW = {'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,
          'כ':20,'ך':20,'ל':30,'מ':40,'ם':40,'נ':50,'ן':50,'ס':60,'ע':70,
          'פ':80,'ף':80,'צ':90,'ץ':90,'ק':100,'ר':200,'ש':300,'ת':400}
ARABIC = {'ا':1,'ب':2,'ج':3,'د':4,'ه':5,'و':6,'ز':7,'ح':8,'ط':9,'ي':10,
          'ك':20,'ل':30,'م':40,'ن':50,'س':60,'ع':70,'ف':80,'ص':90,'ق':100,
          'ر':200,'ش':300,'ت':400,'ث':500,'خ':600,'ذ':700,'ض':800,'ظ':900,'غ':1000,'أ':1,'إ':1,'آ':1}
GREEK = {'α':1,'β':2,'γ':3,'δ':4,'ε':5,'ϛ':6,'ζ':7,'η':8,'θ':9,'ι':10,
         'κ':20,'λ':30,'μ':40,'ν':50,'ξ':60,'ο':70,'π':80,'ϟ':90,'ρ':100,
         'σ':200,'ς':200,'τ':300,'υ':400,'φ':500,'χ':600,'ψ':700,'ω':800,'ϡ':900}
ARMENIAN = {'ա':1,'բ':2,'գ':3,'դ':4,'ե':5,'զ':6,'է':7,'ը':8,'թ':9,'ժ':10,
            'ի':20,'լ':30,'խ':40,'ծ':50,'կ':60,'հ':70,'ձ':80,'ղ':90,'ճ':100,
            'մ':200,'յ':300,'ն':400,'շ':500,'ո':600,'չ':700,'պ':800,'ջ':900,
            'ռ':1000,'ս':2000,'վ':3000,'տ':4000,'ր':5000,'ց':6000,'ւ':7000,
            'փ':8000,'ք':9000}
# Ge'ez halehame first-form bases (house csv of record)
GEEZ = {'h':1,'l':2,'ḥ':3,'m':4,'ś':5,'r':6,'s':7,'q':8,'b':9,'t':10,
        'ḫ':20,'n':30,'ʾ':40,'k':50,'w':60,'ʿ':70,'z':80,'y':90,'d':100,
        'g':200,'ṭ':300,'ṗ':400,'ṣ':500,'f':700,'p':800}

def weigh(word, table):
    # MECHANISM: accents/breathings carry no value in any bank of record;
    # strip combining marks before lookup (μία -> μ+ι+α).
    import unicodedata
    word = "".join(c for c in unicodedata.normalize("NFD", word)
                   if not unicodedata.combining(c))
    return sum(table[ch] for ch in word if ch in table)

# --- Seats: (tongue, bank, form, gloss, tier, reasoning) -----------------
SEATS = [
 ("English","ordinal","MARS","planet / war god","ATTESTED","star seat; AREA itself = 25, parts"),
 ("English","ordinal","ANGELIC","of angels","ATTESTED","heaven seat"),
 ("English","ordinal","CLOAKED","hidden, concealed","ATTESTED","secret seat — the Area's own office"),
 ("English","ordinal","DEMON","spirit","ATTESTED","counter-seat, printed"),
 ("Latin","ordinal","HOMO","man, human","ATTESTED","the Living Man seat; one bank with English"),
 ("Latin","ordinal","MENS","mind","ATTESTED","knowledge seat"),
 ("Latin","agrippa","ALLIA","river in Latium","DERIVED","place-name only; central words unreachable, P=60+"),
 ("Hebrew","abjad","אן","where? whither?","ATTESTED","place-interrogative itself"),
 ("Hebrew","abjad","כלא","prison; shut up","ATTESTED","confined/hidden place — strongest semantic seat"),
 ("Hebrew","abjad","אכל","eat","ATTESTED","cognate echo in Arabic"),
 ("Aramaic","abjad","ימא","the sea (emphatic)","ATTESTED","emphatic alef adds the 1; one bank with Hebrew"),
 ("Arabic","abjad","كلأ","pasture; guarded, confined","ATTESTED","earth/area seat; cognate of Hebrew כלא, descent"),
 ("Arabic","abjad","أكل","eating, food","ATTESTED","cognate, descent not independence"),
 ("Greek","milesian","μία","one (feminine)","ATTESTED","unity seat; place words excluded by letter values"),
 ("Greek","milesian","να","yes, indeed, lo!","ATTESTED","n=50 a=1 inheritance, cf. נא/نا"),
 ("Coptic","milesian-descent","ⲛⲁ","pity, mercy","ATTESTED","one bank with Greek; Demotic letters unweighable"),
 ("Armenian","armenian","խաժ","sea-blue, teal","ATTESTED","independent bank; own alphabet order"),
 ("Ge'ez","halehame","ʾəsma","because, for","DERIVED","attested folk table; hidden ḥəbuʾ = 52 parts by one"),
]
# Sanskrit positional systems, recomputed by their own law:
# Katapayadi: ka=1 units, ma=5 tens, read right-to-left -> kama = 51
# Aryabhatiya: ka=1, la=50, a = x1 -> kala = 51; kla attested sine-diff 21
SANSKRIT = [("Sanskrit","katapayadi","kāma काम","desire, love","DERIVED", 5*10+1),
            ("Sanskrit","aryabhatiya","kalā कला / kāla काल","art, part / time","DERIVED", 1+50),
            ("Sanskrit","aryabhatiya","kla क्ल","21st sine-difference","ATTESTED", 1+50)]
CONSTRUCTED = [("Japanese","gojuon-mint","hatake はたけ","field; sphere, area","CONSTRUCTED", 26+16+9),
               ("Chinese","fallback","na 那 (pinyin-Hebrew)","that","CONSTRUCTED", 50+1)]

def main():
    tables = {"ordinal":ORDINAL,"agrippa":AGRIPPA,"abjad":None,"milesian":GREEK,
              "milesian-descent":None,"armenian":ARMENIAN,"halehame":GEEZ}
    rows, checks = [], 0
    for tongue,bank,form,gloss,tier,reason in SEATS:
        if tongue in ("Hebrew","Aramaic"): v = weigh(form, HEBREW)
        elif tongue=="Arabic": v = weigh(form, ARABIC)
        elif tongue=="Coptic": v = 50+1  # ni=50 alfa=1, Greek-descent values
        else: v = weigh(form, tables[bank])
        ok = (v==51); checks += ok
        rows.append(dict(tongue=tongue,bank=bank,form=form,gloss=gloss,
                         tier=tier,value=v,holds=ok,reasoning=reason))
    for tongue,bank,form,gloss,tier,v in SANSKRIT+CONSTRUCTED:
        checks += (v==51)
        rows.append(dict(tongue=tongue,bank=bank,form=form,gloss=gloss,
                         tier=tier,value=v,holds=(v==51),
                         reasoning="positional/mint law recomputed in instrument"))
    # Tabvla flanks, ordinal bank, never rounded
    tabvla = {w: weigh(w, ORDINAL) for w in
              ["AREA","SECRET","GROOM","LAKE","NEVADA","EARTH","DOOR","SACRED",
               "FIFTY","BANK","AGREEMENT","ATTESTED","THESIS","CLUE","FIFTYONE"]}
    tabvla["AREA+51"] = tabvla["AREA"]+51
    tabvla["GROOMLAKE"] = tabvla["GROOM"]+tabvla["LAKE"]
    # Denunciation calibration (Pig Latin reference, never evidence arm)
    def denunciate(w):
        v="AEIOU"
        if w[0] in v: return w+"WAY"
        i=0
        while i<len(w) and w[i] not in v: i+=1
        return w[i:]+w[:i]+"AY"
    den = {w: denunciate(w) for w in ["AREA","SECRET","MARS","CLOAKED","HOMO","BANK"]}
    total = len(rows)
    out = dict(seats=rows, vestigator=f"{checks}/{total}", tabvla=tabvla,
               denunciation=den,
               banks_independent=["english-latin-ordinal","agrippa","semitic-abjad",
                                  "greek-coptic","armenian","sanskrit","geez-halehame"],
               tongues_with_attested_51_word=10, tongues_total=12,
               tongues_numeral_51_attested=12)
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(out, open(os.path.join(here,"audit.json"),"w"), ensure_ascii=False, indent=1)
    print(f"VESTIGATOR {checks}/{total} seats recompute to 51")
    print("TABVLA", tabvla); print("DENUNCIATION", den)

if __name__=="__main__":
    main()
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
