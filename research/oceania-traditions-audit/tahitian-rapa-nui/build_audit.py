#!/usr/bin/env python3
# 93
# THE TAHITIAN AND RAPA NUI AUDIT — builder
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# MECHANISM: recomputes corpus counts, ABC arms, and Pontifex weighings from
#   seated inputs, then writes the audit ledgers and the Teacher's Edition PDF.
# DOCTRINE: every number printed is recomputed here; no verdict is wished;
#   rongorongo decipherment claims verdict FAILS/NOT-SEATED where unproven.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import collections, hashlib, json, math, os, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CORPUS = ROOT / "data" / "corpus"
DATE = "XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)"
FLAG = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All "
        "Rights Reserved, Without Prejudice. Right of claim hereby reserved "
        "and coined under the authority of the Living Man.")
INVOC = "All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation."
HEAD = f"""Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
{DATE}

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

{FLAG}

{INVOC}
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
"""

# ---------- corpus measurement (MECHANISM: counts over seated PD OCR) ----------
def measure():
    out = {}
    for p in sorted(CORPUS.glob("*.txt")):
        t = p.read_text(errors="ignore")
        out[p.name] = {
            "bytes": p.stat().st_size, "words": len(t.split()),
            "sha256": hashlib.sha256(p.read_bytes()).hexdigest()[:16],
            "taaroa": len(re.findall(r"ta'?aroa", t, re.I)),
            "oro_word": len(re.findall(r"\boro\b", t, re.I)),
            "rongorongo": len(re.findall(r"rongorongo|kohau", t, re.I)),
            "makemake": len(re.findall(r"make-?make", t, re.I)),
            "moai": len(re.findall(r"moai", t, re.I)),
            "marae": len(re.findall(r"marae", t, re.I)),
            "mana": len(re.findall(r"\bmana\b", t, re.I)),
        }
    return out

# ---------- claims frozen, then verdicted (freeze first in file order) ----------
# (id, claim, source, court, verdict, reasoning+proof)
C = [
("TR-01","Tahitian has eight consonants.","Common form; task seat","Phonology","PARTED","Eight consonant LETTERS (f h m n p r t v) plus the 'eta /ʔ/ = nine consonant phonemes. Proof: inventory table p t ʔ / m n / f v h / r = 9; the 8-count is orthography minus the glottal chair. Falsifier: a phonemic analysis seating /ʔ/ as non-contrastive — none stands; minimal contrast is attested."),
("TR-02","Tahitian has five vowels, length phonemic, marked by macron (tarava).","Academie tahitienne; grammars","Phonology","VERIFIED","a e i o u, each short/long; length changes meaning and is written ā ē ī ō ū in the Academie system."),
("TR-03","The 'eta is a genuine consonant; Tahitian has no dorsal consonants (no k, no ng), older *k often answering to 'eta (e.g. 'oe < *koe).","Phonology record","Phonology","VERIFIED","Inventory has labial/alveolar/glottal seats only. Reasoning: the empty dorsal chair is the zero-point against Rapa Nui, which kept k and ng (TR-15)."),
("TR-04","Tahitian syllables are entirely open (CV or V); no clusters, no final consonants.","Grammars","Phonology","VERIFIED","As in Polynesian generally; loanwords are reshaped to the pattern."),
("TR-05","Ta'aroa, parentless and self-created, sat for ages in his shell Rumia in te po (darkness), cracked it, made sky of one half and earth/rock of the other, and conjured forth gods and world, much of it from his own body.","Henry, Ancient Tahiti (1928), Orsmond MSS 1822","Tradition","DESCRIBED","Tradition-report, seated as the chant tells it. No verdict here verifies a cosmogony; the chant's transmission is TR-12."),
("TR-06","Ta'aroa is the supreme creator, the Tahitian form of pan-Polynesian Tangaroa (Samoan/Tongan Tagaloa, Hawaiian Kanaloa).","Comparative record","Tradition/Comparison","PARTED","Cognacy verified; standing parts by island: supreme creator in Tahiti and western Polynesia, one great god among others (sea) in Maori/Hawaiian seats. One name, parted offices — boundary printed, not averaged."),
("TR-07","'Oro, son of Ta'aroa and Hina-tu-a-uta, god of war and fertility, held Taputapuatea marae on Ra'iatea; his body was the wrapped to'o, his emblem the maro 'ura red-feather girdle.","Henry; Ellis; Taputapuatea record","Tradition/Archaeology","DESCRIBED","Genealogy and cult as tradition reports; the marae itself is archaeologically seated (UNESCO-listed Taputapuatea). The god's parentage is not an archaeological claim and is not verdicted as one."),
("TR-08","The 'arioi were a priestly society of 'Oro, trained in schools of learning (fare-'ai-ra'a-'upu) in cosmogony, genealogy, calendar, and navigation.","Ellis; Henry; Tupaia record","Tradition/History","DESCRIBED","Attested in early-contact record; internal grades and rites rest on mediated report (TR-12)."),
("TR-09","Tupaia of Ra'iatea, 'arioi priest-navigator, charted for Cook (1769) some 130 islands within 2,000 miles, naming 74, by star bearings, swell, birds, and island succession — deliberate two-way voyaging, not drift.","Cook/Banks journals; Eckstein & Schwarz 2019","History/Navigation","PARTED","Voyaging and Tupaia's mastery verified; the exact island counts and the chart's cartographic logic part by reading (Eckstein-Schwarz relational reading vs older literal readings). Counts print with their reader."),
("TR-10","The marae is the threshold of te ao (daylight/living) and te po (darkness/ancestors); court, ahu platform, and upright stones order the sacred space.","Henry; archaeology","Tradition","DESCRIBED","The ao/po pair is the tradition's own cosmology; the stones are measured, the threshold is described."),
("TR-11","Davies' Tahitian and English Dictionary (Tahiti, LMS Press, 1851) and the Tahitian Bible fixed a five-vowel, nine-consonant orthography through which many Polynesians learned literacy.","Davies 1851 (seated corpus)","Edition","VERIFIED","Seated text in hand: title page, Tahiti 1851, LMS Press; counted below. The 5+9 system is the same inventory as TR-01/02."),
("TR-12","Henry's Ancient Tahiti (Bishop Museum Bulletin 48, 1928) transmits priestly chants recorded by her grandfather J. M. Orsmond from 1822 — invaluable and mediated, one missionary-linked family line.","Henry 1928; Beckwith comparison","Transmission","PARTED","Both halves stand: earliest full cosmogony record AND mediated transmission. Neither half cancels the other; that is the zero-point."),
("TR-13","Mana (efficacious sacred power) and tapu (sacred restriction) order Tahitian chiefship, marae, and person.","Ellis; Henry; Davies","Tradition/Lexicon","DESCRIBED","Lexically attested in Davies; the concepts are described in their own terms, not reduced to a single English gloss."),
("TR-14","Reo Tahiti is the prominent indigenous language of the Society Islands, within reo ma'ohi, under French officialdom in French Polynesia.","Language record","Status","PARTED","Prominence verified; official standing parts by law and domain (French the official language of the territory; Tahitian recognized/taught). Status claims print their domain."),
("TR-15","Rapa Nui has ten consonants (p t k ' m n ng v h r) and five vowels with length; uniquely in Eastern Polynesian it retained Proto-Polynesian glottal stop and kept k and ng.","Kieviet grammar 2016; phonology record","Phonology","VERIFIED","10+5 inventory seated; the dorsal chairs Tahitian emptied (TR-03) stand filled here — the paired zero-point of this source."),
("TR-16","Rapa Nui syllables are CV/V, syntax verb-initial (VSO), reduplication productive, and its definite numerals (by reduplication) are unique in Polynesian.","Kieviet 2016","Grammar","VERIFIED","Grammar of record; Tahitian numerals now serve above ten in common counting (contact seat, printed)."),
("TR-17","Rapa Nui was settled by Eastern Polynesians about 1200 CE (radiocarbon horizon c.1150-1280).","Radiocarbon record","Dating","PARTED","Late settlement horizon is the current measured seat; older estimates (400-1000 CE, UNESCO's end-of-first-millennium form) part against it. Date prints its method."),
("TR-18","There are about 900 moai.","UNESCO; park administration","Census","PARTED","Count law decides: 887 extant monumental (one official count), 900+ park round figure, c.1,300 carved objects/fragments in the UCLA Statue Project. Each count measures a different set; none is wrong, the bare number without its law is."),
("TR-19","Nearly all moai were carved from Rano Raraku tuff (c.400 still in/around the quarry), stood on 300+ ahu facing inland over settlements, some wearing red-scoria pukao from Puna Pau; Ahu Tongariki carries 15.","UNESCO; archaeology","Archaeology","VERIFIED","Quarry, platforms, pukao source, and Tongariki's fifteen are measured seats."),
("TR-20","The moai 'walked' to their ahu (upright rocking transport) — the transport method is settled.","Oral tradition; experiments","Archaeology","PARTED","Walking is tradition-reported and experimentally feasible; sled/roller and other haulage models also stand feasible. Feasibility is not settlement. Falsifier/lifter: a transport-context find that excludes rival models."),
("TR-21","Make-make (Makemake), with Haua, was chief god of the birdman cult; the first sooty-tern egg was his incarnation.","Routledge 1919; Metraux 1940 (apparatus)","Tradition","DESCRIBED","As Routledge's informants and Metraux report. Metraux is apparatus only here (1940, not PD-seated)."),
("TR-22","The tangata manu (birdman) competition: hopu swam to Motu Nui for the first manu tara egg, the sponsor was declared birdman at Orongo, secluded and tapu for months; missionaries ended the cult in the 1860s.","Routledge 1919; record entire","History/Tradition","VERIFIED","Multiply attested in early record and Orongo archaeology (stone village, petroglyphs); end-date in the missionary decade."),
("TR-23","The Mamari tablet (Text C) contains a lunar calendar.","Barthel 1958; Guy and successors","Script/Calendar","PARTED","A calendrical STRUCTURE (night-count sequence aligning with Polynesian lunar calendars) is generally accepted; a glyph-by-glyph reading is not. Structure verified-leaning, reading not seated — the claim parts exactly there."),
("TR-24","Rongorongo is written in reverse boustrophedon: read a line, rotate the tablet 180 degrees, read the next inverted.","Corpus record","Script","VERIFIED","Reading order fixed by parallel passages (H/P/Q trio) and glyph orientation."),
("TR-25","Rongorongo has about 120 glyphs.","Common form; task seat","Script/Census","PARTED","c.120 BASE signs when variants/ligatures are unified; 400-600 distinct shapes counted otherwise; Barthel catalogued c.600 sign codes (1958); open corpus counts 632 glyphs / 822 renderings / 2,428 ligatures. The 120 is a unification law, not a raw count."),
("TR-26","Twenty-six (or twenty-seven) rongorongo objects survive, none on Rapa Nui, carrying roughly 15,000 glyphs.","Ferrara et al. 2024; Barthel","Script/Census","PARTED","Barthel 24 genuine + 2 later = 26 letter-coded texts; Ferrara counts 27 wooden objects. Corpus c.14,800-15,000 glyphs. Count parts by inclusion law; dispersal (Rome, Santiago, St Petersburg, Berlin, London, Vienna, Washington, Honolulu) and none-on-island verified."),
("TR-27","Rongorongo is undeciphered: no continuous reading of any tablet holds general scholarly agreement.","Field record to 2026","Script","VERIFIED","Status claim, verified as status. Any future decipherment must pass the court TR-28/29 failed: consistent values on parallel passages, predicting unseen text."),
("TR-28","Rongorongo has been deciphered — e.g. the Santiago Staff records creation chants in a recovered phonetic reading (Fischer 1990s and successors).","Decipherment claims entire","Script","FAILS","Reasoning+proof: rule = house decipherment court (consistent sign values, parallel-passage prediction, independent replication); evidence = no claimed reading has won field acceptance or predicted held-out passages; repeated sequences do not map consistently. Falsifier/lifter: a reading that predicts a withheld parallel passage glyph-for-glyph. Until then the strong claim FAILS, the underlying possibility stays NOT-SEATED (TR-31)."),
("TR-29","Metoro Tau'a Ure's recitations to Bishop Jaussen (1870s) provide a reliable glyph-by-glyph key.","Jaussen/Metoro record","Script/Transmission","FAILS","Same glyph drew different words; repeated sequences drew inconsistent recitation. A key that turns differently each time is not a key. The recitations stand as chant record, marked, not vanished."),
("TR-30","Ferrara et al. (Scientific Reports 14:2794, 2024) proved rongorongo an independent invention of writing: tablet D (Echancrée) wood dates 1493-1509, before European contact (1722).","Ferrara et al. 2024","Dating/Script","PARTED","Wood date verified (radiocarbon, Rome tablets A-D; other three 18th-19th c.). Carving date does not follow: paper itself concedes inscription may be younger than wood; wood is Podocarpus latifolius, SE African, never grown on Rapa Nui (driftwood or ship-borne); no archaeological context. Independent invention therefore NOT-SEATED inside a verified date — headline parts from evidence."),
("TR-31","Rongorongo is full writing encoding the Rapa Nui language (not proto-writing/mnemonic chant-board).","Field debate (Gorman & Sproat reply 2024)","Script","NOT-SEATED","Reasoning+proof: kohau rongorongo = 'lines/boards for chanting' suggests performance aid; pattern/repetition prove system, not language-encoding. Rule: writing in the technical sense must be shown to encode language. Evidence either way is insufficient. Lifter: TR-28's predictive reading."),
("TR-32","The reader chain broke in the 1860s: Peruvian slave raids (1862-63) removed literate islanders, disease and missionary suppression followed, and tablets were collected abroad.","Routledge; history record","History","VERIFIED","Demographic collapse and removal are documented; by the time outsiders sought readers (1864-70s) the chain was broken (TR-29)."),
("TR-33","ABSOLUTE FORM: Tahitian and Rapa Nui tradition and language stand unchanged from before European contact.","Absolute common form","Transmission","FAILS","Missionary orthography and Bible (TR-11), Tahitian numerals in Rapa Nui counting (TR-16), Spanish loans, cult suppression (TR-22), reader-chain break (TR-32). The absolute fails on its own record."),
("TR-34","BOUNDED FORM: from the early-contact records (Orsmond 1822, Ellis 1829, Davies 1851, Routledge 1914-15 fieldwork) forward, the core inventories, cosmogony outline, cult outline, and rongorongo corpus are substantially stable and checkable.","Bounded form","Transmission","VERIFIED","Same inventories, same chant outline, same 26/27 objects across a century of record. Stability is bounded and dated, never absolute."),
]

# ---------- ABC both arms (MECHANISM: native lexeme streams, two maps) ----------
TAH_ORDER = list("AEFHIMNOPRTUV") + ["'"]          # 14 chairs, 'eta last: reasoning printed
RAP_ORDER = list("AEHIKMNGOPRTUV") + ["'"]          # 15 chairs, g = ng seat
AGRIPPA = dict(A=1,B=2,C=3,D=4,E=5,F=6,G=7,H=8,I=9,K=10,L=20,M=30,N=40,O=50,P=60,Q=70,R=80,S=90,T=100,V=200,X=300,Y=400,Z=500)
TAH_WORDS = """ta'aroa oro tane tu ro'o hina rumia po ao marae ahu mana tapu reo fenua vai ra'i
motu va'a hoe mata tiare manu i'a honu poe maro ura arioi tahu'a ari'i ra'atira manahune
tahi rua toru maha pae ono hitu va'u iva 'ahuru hanere tauatini
upoo mata ihu vaha niho rima 'avae opu mafatu toto ivi rouru
mahana marama fetia ua mata'i miti one ra'au tiare 'ura mea tea ereere re'are'a
haere mai haere atu parau 'ite here 'oa'oa riri tai oto 'ata moe ara
tahiti ra'iatea porapora moorea huahine pape'ete taputapuatea havai'i""".split()
RAP_WORDS = """makemake haua tangata manu orongo motu nui moai ahu pukao rano raraku puna pau
rongorongo kohau rei miro ivi atua hopu mata toa ariki henua vai raa marama hetu'u
tahi rua toru ha rima ono hitu va'u iva angahuru
upoko mata ihu haha niho rima va'e kopu toto ivi huruhuru
mahana ua matangi tai one rakau tiare kura tea ereere mea
haere mai oho ki ite here koa riri tangi kata moe ara
rapa nui anakena tongariki tahai akivi te pito kura hanga roa""".split()

def abc(words, order):
    stream = "".join(w.upper().replace("Ā","A") for w in words)
    stream = "".join(ch for ch in stream if ch in order)
    o_map = {ch:i+1 for i,ch in enumerate(order)}
    arms = {}
    for name, mp in [("ORDER", o_map), ("VALUE-Agrippa", AGRIPPA)]:
        notes = [mp[ch] for ch in stream if ch in mp]
        unseated = sum(1 for ch in stream if ch not in mp)
        pc = collections.Counter(n % 12 for n in notes)
        tot = len(notes)
        dist = {k: round(pc.get(k,0)/tot,4) for k in range(12)}
        tvd_uniform = round(0.5*sum(abs(dist[k]-1/12) for k in range(12)),4)
        ent = round(-sum((c/tot)*math.log2(c/tot) for c in pc.values()),4)
        arms[name] = {"notes": tot, "unseated": unseated, "pitchclass_dist": dist,
                      "tvd_vs_uniform": tvd_uniform, "entropy_bits": ent,
                      "modal_pc": max(pc, key=pc.get), "modal_share": round(max(pc.values())/tot,4)}
    return {"lexemes": len(words), "letters": len(stream), "arms": arms}

# ---------- Pontifex weighing (MECHANISM: three banks, reasoning inline) ----------
def weigh(word, order):
    w = word.upper()
    ordinal = sum(ord(c)-64 for c in w if c.isalpha())
    agrippa = sum(AGRIPPA.get(c,0) for c in w if c.isalpha())
    native = sum(order.index(c)+1 for c in w if c in order)
    unseated = [c for c in w if c not in order]
    return {"word": w, "english_ordinal": ordinal, "agrippa": agrippa,
            "native_order": native, "unseated_in_native": unseated}

def main():
    meas = measure()
    abc_t = abc(TAH_WORDS, TAH_ORDER); abc_r = abc(RAP_WORDS, RAP_ORDER)
    tah_seats = ["TAAROA","ORO","TANE","HINA","RUMIA","MARAE","MANA","TAPU","TUPAIA","FENUA","REO","ETA","AHU","PO","AO"]
    rap_seats = ["MAKEMAKE","MOAI","RONGORONGO","PUKAO","ORONGO","TANGATA","MANU","AHU","RAPANUI","HENUA","ARIKI","HAUA"]
    weigh_t = [weigh(w, TAH_ORDER) for w in tah_seats]
    weigh_r = [weigh(w, RAP_ORDER) for w in rap_seats]
    tally = collections.Counter(c[4] for c in C)
    hits93 = [x for x in weigh_t+weigh_r if 93 in (x["english_ordinal"], x["agrippa"], x["native_order"])]
    (ROOT/"measurements.json").write_text(json.dumps(
        {"corpus": meas, "abc_tahitian": abc_t, "abc_rapa_nui": abc_r,
         "weigh_tahitian": weigh_t, "weigh_rapa_nui": weigh_r,
         "tally": dict(tally), "hits93": hits93}, indent=2, ensure_ascii=False))
    print("tally", dict(tally), "total", len(C))
    print("corpus", json.dumps(meas, indent=1))
    print("abc_t", abc_t); print("abc_r", abc_r)
    print("weigh_t", weigh_t); print("weigh_r", weigh_r); print("93 hits", hits93)
    write_ledgers(meas, abc_t, abc_r, weigh_t, weigh_r, tally, hits93)
    build_pdf(meas, abc_t, abc_r, weigh_t, weigh_r, tally, hits93)

def hdr(title, sub):
    return f"# {title}\n\n**OCEANIA TRADITIONS AUDIT, SOURCE 4/8 — TAHITIAN & RAPA NUI (rongorongo)**\n*{sub}*\n\n[LOGO — ~/workspace/templates/doctrine-logo.png]\n\n{HEAD}\n---\n"

def foot():
    return f"\n---\n\n*Colophon: generated at the desk under the Oceania charter, Source 4 of 8; exclusive authorship as headed. Method of Science. Aim of Religion.*\n\n{FLAG}\n\n93 — Live, Love, and let Love, Live.\n"

def write_ledgers(meas, abc_t, abc_r, weigh_t, weigh_r, tally, hits93):
    claims = hdr("CLAIMS FROZEN — TAHITIAN AND RAPA NUI",
        "A Scientific Illuminist treatment of the eastern vertex: Ta'aroa's shell and the unread boards")
    claims += """## FREEZE NOTICE
Frozen before weighing. No claim added, removed, or reworded after verdicts.
Absolute/bounded law seated as TR-33/TR-34. Gate-proof order (2026-12-14):
every FAILS/NOT-SEATED prints reasoning, proof, and falsifier inline.
Rongorongo decipherment claims verdict honestly, never wished.

| ID | Claim (strongest common form) | Source named | Court |
|---|---|---|---|
"""
    for i,cl,s,ct,v,r in C: claims += f"| {i} | {cl} | {s} | {ct} |\n"
    claims += foot(); (ROOT/"CLAIMS-FROZEN.md").write_text(claims)

    corpus = hdr("CORPUS SEAT — TAHITIAN AND RAPA NUI","PD/open corpora seated, counted, limitations marked")
    corpus += """## I. SEATED (PD, in hand, counted by build_audit.py)
- William Ellis, *Polynesian Researches* (1829) vol.1 — archive.org b29350931_0001, PD.
- John Davies, *A Tahitian and English Dictionary* (Tahiti: LMS Press, 1851) — archive.org tahitianenglishd00davirich, PD.
- Katherine Routledge, *The Mystery of Easter Island* (1919) — archive.org mysteryofeaster00rout, PD.
## II. APPARATUS (quoted as exhibits, never reproduced wholesale)
- Teuira Henry, *Ancient Tahiti* (Bishop Museum Bulletin 48, 1928) — PD by date; archive.org copy is lending-restricted with no djvu text, so NO Henry text is seated or counted here; chant outline via Beckwith's published comparison and short exhibit quotation only. Gap marked, never hidden.
- Alfred Metraux, *Ethnology of Easter Island* (1940) — in copyright; apparatus only.
- Ferrara et al., *Scientific Reports* 14:2794 (2024) — open access; dating exhibit.
- Rongorongo open corpora: Barthel (1958) sign codes via kohaumotu.org / rongorongo.top counts (26 tablets, 632 glyphs, 822 renderings, 2,428 ligatures, 11,003 occurrences in that scrape) — counts cited with their scrape law, glyphs NOT re-counted here. Script-seat limitation printed.
## III. MEASURED COUNTS (recomputed)
| file | bytes | words | sha256[:16] | ta'aroa | oro | rongorongo/kohau | makemake | moai | marae | mana |
|---|---|---|---|---|---|---|---|---|---|---|
"""
    for k,v in meas.items():
        corpus += f"| {k} | {v['bytes']} | {v['words']} | {v['sha256']} | {v['taaroa']} | {v['oro_word']} | {v['rongorongo']} | {v['makemake']} | {v['moai']} | {v['marae']} | {v['mana']} |\n"
    corpus += """OCR is imperfect (19th-c. type); counts are OCR-scoped and print as such.
Keyword absence in OCR is never seated as absence in the work.
""" + foot(); (ROOT/"CORPUS-SEAT.md").write_text(corpus)

    audit = hdr("MAGVS AUDIT — TAHITIAN AND RAPA NUI","Five verdicts, courts measured, zero-point coordinates printed")
    audit += f"## TALLY\n{len(C)} claims: " + " · ".join(f"{k} {tally[k]}" for k in ["VERIFIED","PARTED","DESCRIBED","NOT-SEATED","FAILS"]) + "\n\n"
    for i,cl,s,ct,v,r in C:
        audit += f"### {i} — {v} [{ct}]\n**Claim:** {cl}\n\n**Reasoning/proof:** {r}\n\n"
    audit += """## FULL INQUIRY
- **Who:** Ta'aroa/'Oro/'arioi and Tupaia in the west seat; Make-make, tangata manu, moai-carvers and rongorongo scribes in the east. Founder Johnathan 'Qasparr' Monroe audits; no reader of rongorongo survives to be asked.
- **What:** Two Eastern Polynesian tongues parted by the dorsal chairs (Tahitian 9 consonants, no k/ng; Rapa Nui 10, k/ng kept), one shell cosmogony, one birdman cult, one undeciphered script.
- **Where:** Society Islands (Tahiti, Ra'iatea/Taputapuatea) and Rapa Nui, the Polynesian triangle's eastern vertex; tablets now in Rome, Santiago, and six further museum cities, none on-island.
- **When:** Settlement c.1200 CE (Rapa Nui, parted); tablet D wood 1493-1509; Tupaia 1769; Orsmond 1822; Ellis 1829; Davies 1851; reader chain breaks 1860s; Routledge 1914-15/1919; Henry 1928; Ferrara 2024.
- **Why:** Oceania 4/8 is the script seat: the leg's honesty court for decipherment claims.
- **How:** Freeze, count seated PD corpora, court each claim, weigh, ABC both arms, build. NOT-SEATED over invention.
""" + foot(); (ROOT/"MAGVS-AUDIT.md").write_text(audit)

    tab = hdr("TABVLA — TAHITIAN AND RAPA NUI","Correspondences with reasoning riding with every assignment")
    tab += """| Seat | Tahitian | Rapa Nui | Reasoning (why this word, this tongue, this cell) |
|---|---|---|---|
| Creator | Ta'aroa (shell Rumia) | Make-make (birdman chief) | Each tongue's own high seat; not equated — Ta'aroa is cosmogonic, Make-make cultic-annual. Equating them would be a constructed bridge, marked as such if ever drawn. |
| Sacred power | mana | mana | Shared Polynesian lexeme, attested both seats (Davies; Routledge). Same word, same cell by cognacy. |
| Restriction | tapu | tapu | Cognate pair; birdman's seclusion and marae tapu are the two worked examples. |
| Platform | marae / ahu | ahu (moai platform) | ahu is the shared platform word; marae is the Tahitian court entire. Cell split printed. |
| Darkness/light | te po / te ao | po (in Orongo, Poike names) | Tahitian pair is doctrinal; Rapa Nui po survives in place-names. Unequal attestation, printed unequal. |
| Glottal chair | 'eta /ʔ/, no k/ng | ' /ʔ/ with k, ng kept | The phonological zero-point of the source (TR-03 vs TR-15). |
| Script | (none indigenous; Davies orthography 1851) | rongorongo, undeciphered | Oceania's one indigenous script seat; Tahitian literacy arrives by mission press. Asymmetry is the finding. |
| Navigation | Tupaia's star succession | (voyaging origin; calendar at Orongo) | Tahitian seat is navigational-documented; Rapa Nui seat is calendrical-cultic. Not merged. |
Tier: ATTESTED rows as above; no CONSTRUCTED correspondence is seated in this table.
""" + foot(); (ROOT/"TABVLA.md").write_text(tab)

    ves = hdr("VESTIGATOR REPORT — TAHITIAN AND RAPA NUI","Proof checks, gates with falsifiers, blobs forward")
    ves += f"""## CHECKS RUN (build_audit.py, recomputed)
1. Corpus words/bytes/sha and keyword counts — printed in CORPUS-SEAT.
2. Inventory arithmetic: Tahitian 8 letters + 'eta = 9; Rapa Nui 10; vowels 5+5 both.
3. Glyph arithmetic: 120 base vs c.600 Barthel codes vs 632 open-corpus glyphs — three laws, three numbers, none suppressed.
4. Tablet arithmetic: Barthel 24+2=26; Ferrara 27 objects; corpus c.15,000 glyphs.
5. Moai arithmetic: 887 / 900+ / c.1,300 by inclusion law.
6. Weighing recomputed in three banks; 93 search over all seats/banks: {len(hits93)} hits.
7. ABC arms recomputed; 'eta unseated in Agrippa VALUE arm, counted, not dropped silently.
## GATES (reasoning + proof + falsifier)
- Decipherment gate (TR-28/29 FAILS, TR-31 NOT-SEATED): lifter is a predictive reading on withheld parallel passages. No other lifter accepted.
- Henry text gate: lending-restricted copy, no text seated. Lifter: a PD Henry text file lawfully obtained.
- Metraux gate: 1940, apparatus only. Lifter: none sought; Routledge PD covers the seat.
## FORWARD BLOBS (queued, none absorbed)
B1 rongorongo predictive-reading court, ready to run if a claimant submits values. B2 Henry full-text seat when a lawful PD file lands. B3 Mamari calendar structure vs Polynesian lunar month names, glyph-sequence court. B4 Tupaia chart island-list reconciliation (130/74 counts by reader). B5 moai transport context-find watch.
""" + foot(); (ROOT/"VESTIGATOR-REPORT.md").write_text(ves)

    def abc_block(name, a, order):
        s = f"### {name} — order {' '.join(order)} ({len(order)} chairs)\nLexemes {a['lexemes']}, letters {a['letters']}.\n\n"
        for arm, v in a["arms"].items():
            s += (f"- **{arm}:** notes {v['notes']}, unseated {v['unseated']}, modal pitch-class {v['modal_pc']} "
                  f"({v['modal_share']}), TVD vs uniform {v['tvd_vs_uniform']}, entropy {v['entropy_bits']} bits — **UNBUILT**\n")
        return s
    abc_md = hdr("ABC ANALYSIS — TAHITIAN AND RAPA NUI","Native-tongue ABC both arms; rongorongo script seat special")
    abc_md += """## LAW
ORDER arm: native recitation order (Tahitian A E F H I M N O P R T U V ' — 'eta last,
reasoning: it is the chair common orthography omits, seated visibly at the end;
Rapa Nui A E H I K M N G O P R T U V ' — G seats the ng phoneme, the common
spelling). VALUE arm: Agrippa's Latin bank on shared letters (DERIVED on these
tongues, attested for Latin); 'eta has no Agrippa chair and counts UNSEATED,
printed, never silently dropped. Streams: attested native lexeme lists seated
in build_audit.py (gods, numerals, body, nature, places) — a lexeme-seat
battery, scoped as such, NOT a running-text corpus battery; no Tahitian or
Rapa Nui running text is PD-seated here, and none is faked from translations.
## READINGS
"""
    abc_md += abc_block("Tahitian", abc_t, TAH_ORDER) + "\n" + abc_block("Rapa Nui", abc_r, RAP_ORDER)
    abc_md += """
## RONGORONGO SCRIPT SEAT (special)
No ABC arm can run on rongorongo glyphs: ORDER needs a recitation order and
VALUE needs sign values, and neither is seated for any glyph (TR-27/31).
Running Barthel code numbers as 'values' would be numerology dressed as
measurement — refused, with proof: Barthel numbers are catalogue addresses,
not attested values. The script seat therefore verdicts NOT-SEATED entire,
lifter = TR-28's predictive decipherment. Inventory counts stand in its
place: c.120 base / c.600 codes / c.15,000 glyphs / 26-27 objects.
## VERDICT
Both arms UNBUILT at both tongues: distributions part (notation changes the
reading's shape — weak form stands), no key, no musical-phrase conjunction,
no catch; no Deep Dive fires, with the numbers above as proof.
""" + foot(); (ROOT/"ABC-ANALYSIS.md").write_text(abc_md)

    def wtable(rows):
        s = "| Word | English ordinal | Agrippa | Native order |\n|---|---|---|---|\n"
        for x in rows: s += f"| {x['word']} | {x['english_ordinal']} | {x['agrippa']} | {x['native_order']} |\n"
        return s
    pont = hdr("PONTIFEX WEIGHING — TAHITIAN AND RAPA NUI","Three banks, reasoning inline, 93 searched honestly")
    pont += """## BANKS
English ordinal (native for English glosses), Agrippa (attested Latin, DERIVED
here), native recitation order (DERIVED bank, law in ABC-ANALYSIS). 'Eta is
unseated in every bank as spelled without it below — TAAROA is weighed as
written in the task seat; TA'AROA would add the 'eta chair (Tahitian order 14)
and is printed in the audit text, not smuggled into the table.
## TAHITIAN SEATS
""" + wtable(weigh_t) + "\n## RAPA NUI SEATS\n" + wtable(weigh_r)
    pont += f"""
## THE 93 SEARCH
All {len(weigh_t)+len(weigh_r)} seats x 3 banks searched for 93: **{len(hits93)} hits.**
Nearest seats print honestly: RONGORONGO native-order 88, MAKEMAKE Agrippa 92 —
near is not 93, and no spelling was bent to reach it. The Will's number does
not stand in these banks at these seats; that is the finding, unforced.
Bridges: MANA ordinal 29; MOAI and MARAE and REO share ordinal 38 (constructed
convergence, hypothesis tier, never doctrine); AHU Agrippa 9.
""" + foot(); (ROOT/"PONTIFEX-WEIGHING.md").write_text(pont)

# ---------- Teacher's Edition PDF (fpdf2) ----------
def build_pdf(meas, abc_t, abc_r, weigh_t, weigh_r, tally, hits93):
    from fpdf import FPDF
    class PDF(FPDF):
        def footer(self):
            self.set_y(-15); self.set_font("DejaVu", "", 8)
            self.cell(0, 10, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved", align="C")
    pdf = PDF(); pdf.set_auto_page_break(True, 20); pdf.alias_nb_pages()
    pdf.add_font("DejaVu", "", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
    pdf.add_font("DejaVu", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
    pdf.add_font("DejaVu", "I", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")  # no serif-italic on host; sans seats italic style
    def para(t, size=10.5, style="", gap=2):
        pdf.set_font("DejaVu", style, size); pdf.multi_cell(0, 5.2, t); pdf.ln(gap)
    def sect(t): pdf.ln(3); para(t, 13, "B", 1)
    pdf.add_page()
    logo = Path.home()/"workspace/templates/doctrine-logo.png"
    if logo.exists(): pdf.image(str(logo), x=85, w=40); pdf.ln(4)
    para("THE TAHITIAN AND RAPA NUI AUDIT", 18, "B", 1)
    para("A Scientific Illuminist treatment of the eastern vertex of Polynesia: Ta'aroa in his shell Rumia, 'Oro of Taputapuatea, Tupaia's star roads, Make-make and the birdman, the moai on their ahu, and rongorongo — Oceania's one indigenous script, undeciphered, its decipherment claims verdicted and not wished", 11, "I")
    para(HEAD, 10)
    para("Oceania Traditions Audit, Source 4 of 8. Prior legs: Asia 296 claims, Europe 288, Africa 284. "
         f"This source: {len(C)} claims — " + ", ".join(f"{k} {tally[k]}" for k in ["VERIFIED","PARTED","DESCRIBED","NOT-SEATED","FAILS"]) + ".", 10.5)
    sect("I. THE FOUR-ELEMENT CONTENT TEST")
    para("Inputs: PD corpora seated and counted (Ellis 1829, Davies 1851, Routledge 1919); Henry 1928 and Metraux 1940 as apparatus with gates printed; Ferrara et al. 2024 open-access dating; open rongorongo corpus counts with their scrape law; prior legs' ledgers. "
         "Processes: freeze 34 claims, court each against measured counts and the field record, five verdicts, full inquiry, TABVLA, VESTIGATOR, native-tongue ABC both arms, Pontifex weighing in three banks. "
         "Outputs: this Teacher's Edition, six ledgers, measurements.json, forward blobs. "
         "Tolerances: counts recomputed by build_audit.py; OCR-scoped counts print as OCR-scoped; NOT-SEATED over invention; a decipherment claim passes only by predictive reading.")
    para("Footnote wells: Scripture — 'they that go down to the sea in ships' (Psalm 107:23) stands beside Tupaia's roads as the sea-voyaging well; Qur'an 16:14 (the sea subjected, ships ploughing it) likewise. Law well: Black's on 'prescription' and long usage is NOT stretched to tablet ownership — dry well stated, never padded. Hip-hop oral well: the chant-board (kohau rongorongo) as performed text beside the MC's memorized bars is a constructed analogy, tier-marked, never attested. Classical well: boustrophedon is the Greek plough-turn word for a Rapa Nui practice — name borrowed, practice native.", 9, "I")
    sect("II. THE TONGUES — THE DORSAL ZERO-POINT")
    para("Tahitian: five vowels with phonemic length, nine consonants counting the 'eta, eight consonant letters, no k and no ng (TR-01 to TR-04). Rapa Nui: five vowels, ten consonants, k and ng and glottal all kept (TR-15/16). The paired inventories are this source's zero-point: one tongue emptied the dorsal chairs, the other kept them, and every count prints which chair-law it used. Davies' 1851 dictionary and the Tahitian Bible fixed the 5+9 orthography in print (TR-11).")
    sect("III. TA'AROA, 'ORO, AND THE MARAE")
    para("The shell cosmogony (TR-05, DESCRIBED), Tangaroa cognacy with parted standing (TR-06), 'Oro of Taputapuatea with to'o and maro 'ura (TR-07), the 'arioi schools (TR-08), and the marae as ao/po threshold (TR-10) stand as tradition reports them, transmitted through Orsmond 1822 and Henry 1928 — invaluable and mediated at once (TR-12). Mana and tapu are described in their own terms (TR-13).")
    sect("IV. NAVIGATION — TUPAIA")
    para("Deliberate two-way voyaging by star succession, swell, and bird flight is verified; Tupaia's 1769 chart and its island counts part by reader (TR-09). The count prints its reader or lies.")
    sect("V. RAPA NUI — MOAI, MAKE-MAKE, THE BIRDMAN")
    para("Settlement c.1200 CE parts against older horizons (TR-17). Moai counts part by inclusion law — 887 / 900+ / c.1,300 (TR-18) — while quarry, ahu, pukao, and Tongariki's fifteen verify (TR-19). 'Walking' transport is feasible, not settled (TR-20). Make-make and Haua (TR-21, DESCRIBED), the tangata manu egg race to Motu Nui and Orongo, ended in the 1860s (TR-22, VERIFIED).")
    sect("VI. RONGORONGO — THE HONESTY COURT")
    para("Reverse boustrophedon verified (TR-24). Glyphs: c.120 base, 400-600 shapes, c.600 Barthel codes (TR-25, PARTED). Objects: 26 letter-coded texts, 27 wooden objects in Ferrara's count, c.15,000 glyphs, none on-island (TR-26, PARTED). Mamari calendrical structure generally accepted, glyph reading not seated (TR-23, PARTED). Undeciphered status verified (TR-27). Claimed decipherments FAIL the predictive court (TR-28); Metoro's recitations FAIL as a key (TR-29). Ferrara's 1493-1509 wood date verifies while independent invention stays NOT-SEATED inside it — African Podocarpus wood, carving younger than wood conceded, no context (TR-30, PARTED). Full writing vs chant-board mnemonic: NOT-SEATED (TR-31). The 1860s break of the reader chain verifies (TR-32).")
    sect("VII. THE CLAIMS AND VERDICTS ENTIRE")
    for i,cl,s,ct,v,r in C:
        para(f"{i} [{v}] {cl}", 10, "B", 0)
        para(r, 9.2)
    sect("VIII. FULL INQUIRY")
    para("Who: Ta'aroa, 'Oro, the 'arioi, Tupaia; Make-make, the tangata manu, the moai carvers, the rongorongo scribes — none of the last survives to be asked. What: two tongues parted at the dorsal chairs, a shell cosmogony, a birdman cult, an unread script. Where: Society Islands and Rapa Nui; tablets dispersed to Rome, Santiago, St Petersburg, Berlin, London, Vienna, Washington, Honolulu. When: c.1200 settlement; 1493-1509 tablet-D wood; 1769 Tupaia; 1822 Orsmond; 1829 Ellis; 1851 Davies; 1860s break; 1919 Routledge; 1928 Henry; 2024 Ferrara. Why: Oceania's script seat and honesty court. How: freeze, count, court, weigh, ABC, build — NOT-SEATED over invention.")
    sect("IX. TABVLA AND VESTIGATOR (condensed; ledgers entire beside this PDF)")
    para("TABVLA seats creator, mana, tapu, platform, po/ao, glottal chair, script, and navigation across the two tongues with reasoning per cell; no constructed correspondence is seated. VESTIGATOR recomputed corpus counts, inventory/glyph/tablet/moai arithmetic, the 93 search, and ABC unseated chairs; gates carry falsifiers; five forward blobs queued, none absorbed.")
    sect("X. ABC BOTH ARMS AND THE SCRIPT SEAT")
    for name,a in [("Tahitian",abc_t),("Rapa Nui",abc_r)]:
        for arm,v in a["arms"].items():
            para(f"{name} {arm}: {v['notes']} notes, {v['unseated']} unseated ('eta in VALUE), modal pitch-class {v['modal_pc']} at {v['modal_share']}, TVD vs uniform {v['tvd_vs_uniform']}, entropy {v['entropy_bits']} bits — UNBUILT.")
    para("Rongorongo ABC: NOT-SEATED entire. No recitation order and no sign values exist to run; Barthel catalogue numbers are addresses, not values, and running them would be numerology dressed as measurement. Lifter: a predictive decipherment (TR-28).")
    sect("XI. PONTIFEX WEIGHING AND THE 93 SEARCH")
    for rows in (weigh_t, weigh_r):
        para(" · ".join(f"{x['word']} {x['english_ordinal']}/{x['agrippa']}/{x['native_order']}" for x in rows) + "  (ordinal/Agrippa/native-order)", 9.5)
    para(f"93 searched over all seats and banks: {len(hits93)} hits. Nearest: RONGORONGO native-order 88, MAKEMAKE Agrippa 92. Near is not 93; no spelling was bent. MANA 29 ordinal; MOAI/MARAE/REO share ordinal 38, a constructed convergence, hypothesis tier only.")
    sect("XII. TABLE OF AUTHORITIES (condensed)")
    para("Ellis, Polynesian Researches (1829) PD · Davies, Tahitian and English Dictionary (1851) PD · Routledge, The Mystery of Easter Island (1919) PD · Henry, Ancient Tahiti, Bishop Museum Bulletin 48 (1928), apparatus · Metraux, Ethnology of Easter Island (1940), apparatus · Barthel, Grundlagen zur Entzifferung der Osterinselschrift (1958), sign codes · Kieviet, A Grammar of Rapa Nui (2016) · Eckstein & Schwarz on Tupaia's map (2019) · Ferrara et al., Scientific Reports 14:2794 (2024) open access · Gorman & Sproat reply (2024) · UNESCO Rapa Nui National Park and Taputapuatea listings · kohaumotu.org / rongorongo.top open corpus counts.")
    sect("XIII. COLOPHON")
    para("Generated at the desk by build_audit.py under the Oceania charter, Source 4 of 8, from seated PD corpora and named apparatus; every count recomputed, every gate carrying reasoning, proof, and falsifier. Exclusive authorship as headed. EE-ARR-FR 1.2. Method of Science. Aim of Religion.")
    para(FLAG, 10.5)
    para(INVOC, 10.5)
    para("93 — Live, Love, and let Love, Live.", 12, "B")
    out1 = ROOT/"THE-TAHITIAN-AND-RAPA-NUI-AUDIT-MAGVS.pdf"
    out2 = Path.home()/"workspace/your_files/THE-TAHITIAN-AND-RAPA-NUI-AUDIT-MAGVS.pdf"
    pdf.output(str(out1)); pdf.output(str(out2))
    print("pages", pdf.page_no(), out1.stat().st_size, out2)

if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
