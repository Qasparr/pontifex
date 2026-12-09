#!/usr/bin/env python3
# =============================================================================
# PONTIFEX — concordance_engine.py — the Twelve-Tongue Concordance engine
#
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# — the gematria bridge doctrine of this house (settled 2026-10-07).
#
# Thelemic date: VIII day of December, Dies Martis, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
#
# 93.
#
# Authorship: Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved,
# Without Prejudice). The doctrine is the author's; the mechanisms are the
# scribe's, open to the author's red pen.
#
# SCIENTIFIC ILLUMINISM — hypothesis -> method -> observation -> result:
#   Hypothesis: the covenant structure's thirteen load-bearing terms, taken
#   in the Familia's twelve core tongues and weighed each in its own bank,
#   will show a mappable frontier — where the twelve agree, and the exact
#   coordinate where they start to part.
#   Method: native words researched by three benches (returned unweighed);
#   every weighing run here, on the house engine of record
#   (pontifex.engine / pontifex.tables — one source of truth, never re-keyed);
#   agreements classed by bank independence (BRIDGE across independent
#   families, FAMILY inside the Latin-script family, FALLBACK where the
#   Hebrew fallback was the road); partings printed as coordinates.
#   Observation: concordance_output.json / .csv beside this file.
#   Result: delivered as findings, never doctrine.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# "Live, Love, and let Love, Live."
# =============================================================================
"""Weigh the covenant seats in the twelve core tongues and map the frontier.

DOCTRINE — THE BANKS, AND WHAT COUNTS AS AGREEMENT:
  * ATTESTED independent families: Hebrew (mispar hechrechi), Greek
    (isopsephy), Arabic (abjad), Cyrillic (Slavonic numerals — Russian's
    seat), and the Latin family (ordinal; Agrippa rides as Latin's second
    table, a within-tongue parting coordinate, never a second vote).
  * The Latin family seats five of the twelve (Latin, English, Spanish,
    French, German) on ONE table (Latin ordinal). Agreement among them is
    FAMILY agreement — real, but not a bridge: one bank cannot corroborate
    itself. English's seat in Latin ordinal is the audit's own ruling
    ("English's native bank"); Spanish/French/German ride DERIVED seats on
    the same table, their diacritics folded to base letters, foldings printed.
  * Japanese, Korean, Mandarin hold no attested letter-number bank (the
    twelve-tongues audits' checked negatives). Their words ride the house
    fallback: the romanized form transliterated into Hebrew letters by the
    house map and weighed in mispar hechrechi — form CONSTRUCTED, table
    ATTESTED. A fallback value can never make a bridge; where it lands on
    another seat's number it prints as FALLBACK agreement, a mark toward
    Hebrew's shore, not a crossing.
  * A word a tongue genuinely lacks prints NOT-SEATED; a letter a bank
    does not hold weighs SILENCE and the silence is printed per word
    (Russian's modern letters in the Slavonic bank are the standing case).

MECHANISM: DATA below is transcribed from the three bench returns seated
beside this file (bench-a/b/c .md) — the benches researched, this engine
weighs, and the two labours never mix. Phrases weigh as the sum of their
words; components are weighed separately where the benches supplied them.
"""

import csv
import json
import os
import sys
import unicodedata

# MECHANISM: the one source of truth — the house engine and its tables.
sys.path.insert(0, os.path.expanduser("~/workspace/pontifex"))
from pontifex import engine as P_engine          # noqa: E402
from pontifex import tables as P_tables          # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))

# -- The twelve core tongues, in the Familia upgrade's own listing order ----
# DOCTRINE: the roster of record (Familia Coverage Deep Dive, §"Changed —
# the roster"): six carried over (Greek, Hebrew, Arabic, Latin, Japanese,
# Korean), six new seats (English, Spanish, French, German, Russian,
# Mandarin). The parting scan walks the tongues in this order.
TONGUE_ORDER = ["Greek", "Hebrew", "Arabic", "Latin", "Japanese", "Korean",
                "English", "Spanish", "French", "German", "Russian",
                "Mandarin"]

# MECHANISM: bank family per tongue — the independence classes the map
# is drawn in. 'latin-family' is ONE family however many tongues ride it.
FAMILY = {
    "Hebrew": "hebrew", "Greek": "greek", "Arabic": "arabic",
    "Russian": "cyrillic",
    "Latin": "latin-family", "English": "latin-family",
    "Spanish": "latin-family", "French": "latin-family",
    "German": "latin-family",
    "Japanese": "fallback", "Korean": "fallback", "Mandarin": "fallback",
}

# -- The dataset -------------------------------------------------------------
# MECHANISM: (term, tongue, script_form, translit, gloss, register, source,
# role, note). role: primary | doublet | neighbour | phrase | component.
# English rows are the post's own seat-words (the audit's §VI/VII seats).
D = []
def row(term, tongue, form, translit, gloss, register, source, role, note=""):
    D.append(dict(term=term, tongue=tongue, form=form, translit=translit,
                  gloss=gloss, register=register, source=source, role=role,
                  note=note))

# === ENGLISH — the post's own words, English ordinal (Latin ordinal table) ==
for t, w in [("ENSHRINEMENT", "ENSHRINEMENT"), ("ARK", "ARK"),
             ("TOKEN", "TOKEN"), ("COVENANT", "COVENANT"), ("OATH", "OATH"),
             ("ACCOUNTING", "ACCOUNTING"), ("VERIFICATION", "VERIFICATION"),
             ("DISCHARGE", "DISCHARGE"), ("SETTLEMENT", "SETTLEMENT"),
             ("CUSTODY", "CUSTODY"), ("OWNERSHIP", "OWNERSHIP")]:
    row(t, "English", w, w.lower(), "the post's own seat-word",
        "the post's register", "the post (audit §VI–VII)", "primary")
row("DELEGATED AUTHORITY", "English", "DELEGATED AUTHORITY", "delegated authority",
    "the thesis pair, first limb", "the post's register",
    "the post (audit §I)", "phrase")
row("BENEFICIAL ENTITLEMENT", "English", "BENEFICIAL ENTITLEMENT",
    "beneficial entitlement", "the thesis pair, second limb",
    "the post's register", "the post (audit §I)", "phrase")

# === BENCH A — Hebrew · Greek · Arabic · Latin ==============================
# (transcribed from bench-a-he-gr-ar-la.md; Hebrew/Arabic forms unpointed)
A = [
 ("ENSHRINEMENT","Hebrew","משמרת","mishmeret","guard, charge, watch","biblical","BDB","primary","nearest biblical seat"),
 ("ENSHRINEMENT","Hebrew","שמירה","shemirah","guarding, preservation","biblical/rabbinic","BDB","doublet",""),
 ("ENSHRINEMENT","Greek","καθιέρωσις","kathierosis","consecration, dedication","classical/religious","LSJ","primary","sacred sense"),
 ("ENSHRINEMENT","Greek","διατήρησις","diateresis","preservation, keeping safe","classical","LSJ","doublet",""),
 ("ENSHRINEMENT","Arabic","صيانة","siyanah","protection, preservation","classical/legal","Lane","primary",""),
 ("ENSHRINEMENT","Arabic","حفظ","hifz","preservation, custody","classical/everyday","Lane","doublet",""),
 ("ENSHRINEMENT","Latin","SANCTIO","sanctio","making inviolable by law","legal","OLD","primary","rights-protection sense"),
 ("ENSHRINEMENT","Latin","CONSECRATIO","consecratio","consecration","classical/religious","OLD","doublet","sacred sense"),
 ("ARK","Hebrew","תבה","tevah","box-vessel, floating chest","biblical","BDB","primary","DOUBLET A: Noah's vessel"),
 ("ARK","Hebrew","ארון","aron","chest, coffer","biblical","BDB","doublet","DOUBLET B: the Exodus container"),
 ("ARK","Greek","κιβωτός","kibotos","wooden chest, box","biblical/classical","LSJ","primary","LXX: one word for both Hebrew arks"),
 ("ARK","Greek","λάρναξ","larnax","coffer, chest, urn","classical","LSJ","doublet",""),
 ("ARK","Arabic","تابوت","tabut","chest, coffer, ark","Qur'anic/classical","Lane","primary","DOUBLET A: Covenant container"),
 ("ARK","Arabic","سفينة","safinah","ship, vessel","Qur'anic/everyday","Lane","doublet","DOUBLET B: Noah's vessel"),
 ("ARK","Latin","ARCA","arca","chest, box, strong-box","classical/biblical","OLD","primary","Vulgate: both arks"),
 ("TOKEN","Hebrew","אות","oth","sign, token, mark","biblical","BDB","primary","the word of Gen 9:13"),
 ("TOKEN","Greek","σημεῖον","semeion","sign, mark, token","biblical/classical","LSJ","primary",""),
 ("TOKEN","Greek","τεκμήριον","tekmerion","sure sign, proof-token","classical","LSJ","doublet",""),
 ("TOKEN","Arabic","آية","ayah","sign, token, wonder-sign","Qur'anic/classical","Lane","primary",""),
 ("TOKEN","Arabic","علامة","alamah","mark, sign","classical/everyday","Lane","doublet",""),
 ("TOKEN","Latin","SIGNUM","signum","sign, mark, token","classical/legal","OLD","primary",""),
 ("TOKEN","Latin","TESSERA","tessera","token, tally evidencing a right","classical/legal","OLD","doublet",""),
 ("COVENANT","Hebrew","ברית","berith","covenant, binding agreement","biblical","BDB","primary",""),
 ("COVENANT","Greek","διαθήκη","diatheke","covenant, testament","biblical","LSJ","primary","LXX/NT word for berith"),
 ("COVENANT","Greek","συνθήκη","syntheke","agreement, treaty","classical","LSJ","doublet",""),
 ("COVENANT","Arabic","عهد","ahd","covenant, pledge, compact","Qur'anic/classical","Lane","primary",""),
 ("COVENANT","Arabic","ميثاق","mithaq","solemn covenant","Qur'anic","Lane","doublet",""),
 ("COVENANT","Latin","FOEDUS","foedus","treaty, covenant","classical/legal","OLD","primary","Vulgate covenant-word"),
 ("COVENANT","Latin","PACTUM","pactum","agreement, pact","classical/legal","OLD","doublet",""),
 ("OATH","Hebrew","שבועה","shevuah","oath, sworn statement","biblical","BDB","primary",""),
 ("OATH","Hebrew","אלה","alah","oath bound with a curse","biblical","BDB","doublet",""),
 ("OATH","Greek","ὅρκος","horkos","oath","biblical/classical","LSJ","primary",""),
 ("OATH","Arabic","يمين","yamin","oath (lit. right hand)","Qur'anic/classical/legal","Lane","primary",""),
 ("OATH","Arabic","قسم","qasam","oath, swearing","Qur'anic/classical","Lane","doublet",""),
 ("OATH","Latin","IUSIURANDUM","iusiurandum","oath, sworn right-formula","classical/legal","OLD","primary",""),
 ("OATH","Latin","SACRAMENTUM","sacramentum","military oath of allegiance","classical/legal","OLD","doublet",""),
 ("ACCOUNTING","Hebrew","חשבון","heshbon","account, reckoning","biblical/rabbinic","BDB","primary","Eccl 7:27"),
 ("ACCOUNTING","Greek","λόγος","logos","account, reckoning","biblical/classical","LSJ","primary","logon didonai = to render an account"),
 ("ACCOUNTING","Greek","λογισμός","logismos","reckoning, calculation","classical","LSJ","doublet",""),
 ("ACCOUNTING","Arabic","حساب","hisab","account, reckoning","Qur'anic/classical","Lane","primary",""),
 ("ACCOUNTING","Arabic","محاسبة","muhasabah","accounting, audit","legal/modern","Lane/Wehr","doublet",""),
 ("ACCOUNTING","Latin","RATIO","ratio","account, reckoning, ledger","classical/legal","OLD","primary",""),
 ("ACCOUNTING","Latin","COMPUTATIO","computatio","calculation of sums","legal","OLD","doublet",""),
 ("VERIFICATION","Hebrew","","—","—","biblical","BDB","not-seated","no biblical noun for verification as procedure"),
 ("VERIFICATION","Hebrew","בדיקה","bediqah","examination, inspection","rabbinic/legal","Jastrow","neighbour","nearest native neighbour"),
 ("VERIFICATION","Greek","δοκιμασία","dokimasia","testing proving genuine","classical/legal","LSJ","primary",""),
 ("VERIFICATION","Greek","ἐξέτασις","exetasis","examination, scrutiny","classical","LSJ","doublet",""),
 ("VERIFICATION","Arabic","تحقيق","tahqiq","verification, establishing as true","classical/legal","Lane","primary",""),
 ("VERIFICATION","Arabic","تدقيق","tadqiq","close checking, audit","legal/modern","Wehr","doublet",""),
 ("VERIFICATION","Latin","","—","—","classical","OLD","not-seated","VERIFICATIO is post-classical"),
 ("VERIFICATION","Latin","PROBATIO","probatio","proof, testing, approval","classical/legal","OLD","neighbour","nearest native neighbour"),
 ("VERIFICATION","Latin","COMPROBATIO","comprobatio","full confirmation","classical","OLD","doublet","second neighbour"),
 ("DISCHARGE","Hebrew","שמיטה","shemitah","release, remission of debts","biblical","BDB","primary","Deut 15"),
 ("DISCHARGE","Hebrew","פטור","petor","release, exemption","rabbinic/legal","Jastrow","doublet",""),
 ("DISCHARGE","Greek","ἄφεσις","aphesis","release, remission","biblical/classical","LSJ","primary",""),
 ("DISCHARGE","Greek","ἀπόλυσις","apolysis","release, dismissal","classical","LSJ","doublet",""),
 ("DISCHARGE","Arabic","إبراء","ibra","discharge, acquittance","legal (fiqh)","Lane/Wehr","primary",""),
 ("DISCHARGE","Arabic","تسديد","tasdid","payment in full","legal/modern","Wehr","doublet",""),
 ("DISCHARGE","Latin","SOLUTIO","solutio","payment discharging an obligation","legal","OLD","primary",""),
 ("DISCHARGE","Latin","LIBERATIO","liberatio","release from an obligation","legal","OLD","doublet",""),
 ("SETTLEMENT","Hebrew","פשרה","pesharah","compromise, negotiated settlement","rabbinic/legal","Jastrow","primary",""),
 ("SETTLEMENT","Hebrew","סלוק","silluq","payment off, clearing of a debt","rabbinic/legal","Jastrow","doublet",""),
 ("SETTLEMENT","Greek","συμβιβασμός","symbivasmos","settlement, compromise","classical/legal","LSJ","primary",""),
 ("SETTLEMENT","Greek","διαλλαγή","diallage","reconciliation","classical","LSJ","doublet",""),
 ("SETTLEMENT","Arabic","صلح","sulh","settlement, reconciliation","legal (fiqh)/classical","Lane","primary",""),
 ("SETTLEMENT","Arabic","تسوية","taswiyah","settlement, adjustment of account","legal/modern","Wehr","doublet",""),
 ("SETTLEMENT","Latin","TRANSACTIO","transactio","settlement by mutual concession","legal","OLD","primary",""),
 ("SETTLEMENT","Latin","COMPOSITIO","compositio","settlement, arrangement","classical/legal","OLD","doublet",""),
 ("CUSTODY","Hebrew","פקדון","piqqadon","a thing deposited in another's keeping","biblical","BDB","primary","Lev 6"),
 ("CUSTODY","Greek","παρακαταθήκη","parakatatheke","deposit entrusted","classical/legal/biblical","LSJ","primary","1 Tim 6:20"),
 ("CUSTODY","Greek","φυλακή","phylake","guarding, custody","classical/biblical","LSJ","doublet",""),
 ("CUSTODY","Arabic","وديعة","wadiah","deposit for safekeeping","legal (fiqh)/classical","Lane","primary",""),
 ("CUSTODY","Arabic","أمانة","amanah","trust, thing held in trust","Qur'anic/classical","Lane","doublet","Q 33:72"),
 ("CUSTODY","Latin","DEPOSITUM","depositum","thing deposited, returnable","legal","OLD","primary",""),
 ("CUSTODY","Latin","CUSTODIA","custodia","custody, guarding","classical/legal","OLD","doublet",""),
 ("OWNERSHIP","Hebrew","בעלות","baalut","ownership, proprietorship","rabbinic/legal","Jastrow","primary",""),
 ("OWNERSHIP","Hebrew","אחזה","ahuzzah","possession, landed property","biblical","BDB","doublet","Gen 17:8"),
 ("OWNERSHIP","Hebrew","קנין","qinyan","acquisition, title","rabbinic/legal","Jastrow","doublet",""),
 ("OWNERSHIP","Greek","κυριότης","kyriotes","lordship, ownership","classical/biblical","LSJ","primary",""),
 ("OWNERSHIP","Greek","κτῆσις","ktesis","possession, property","classical","LSJ","doublet",""),
 ("OWNERSHIP","Arabic","ملكية","milkiyyah","ownership, proprietorship","legal/classical","Lane","primary",""),
 ("OWNERSHIP","Arabic","ملك","milk","property, possession","Qur'anic/classical/legal","Lane","doublet",""),
 ("OWNERSHIP","Latin","DOMINIUM","dominium","ownership, property right","legal","OLD","primary",""),
 ("OWNERSHIP","Latin","PROPRIETAS","proprietas","ownership, being one's own","legal","OLD","doublet",""),
 ("DELEGATED AUTHORITY","Hebrew","יפוי כח","yippuy koah","power of attorney","rabbinic/legal","Jastrow","phrase","components: yippuy + koah"),
 ("DELEGATED AUTHORITY","Hebrew","שליחות","shelihut","agency, emissary's mission","rabbinic/legal","Jastrow","doublet",""),
 ("DELEGATED AUTHORITY","Greek","πληρεξούσιον","plerexousion","full power of attorney","legal (documentary)","LSJ","primary","pler-es + exousia"),
 ("DELEGATED AUTHORITY","Greek","ἐπιτροπή","epitrope","commission entrusted","classical","LSJ","doublet",""),
 ("DELEGATED AUTHORITY","Arabic","تفويض السلطة","tafwid as-sultah","delegation of authority","legal/modern","Wehr","phrase","components: tafwid + sultah"),
 ("DELEGATED AUTHORITY","Arabic","وكالة","wakalah","agency, power of attorney","legal (fiqh)","Lane","doublet",""),
 ("DELEGATED AUTHORITY","Latin","POTESTAS DELEGATA","potestas delegata","delegated power","legal","OLD","phrase","components: potestas + delegata"),
 ("DELEGATED AUTHORITY","Latin","MANDATUM","mandatum","mandate, commission","legal","OLD","doublet",""),
 ("BENEFICIAL ENTITLEMENT","Hebrew","זכות הנאה","zekhut hanaah","right of benefit/enjoyment","rabbinic/legal","Jastrow","phrase","components: zekhut + hanaah"),
 ("BENEFICIAL ENTITLEMENT","Greek","ἐπικαρπία","epikarpia","usufruct — right to fruits","classical/legal","LSJ","primary","epi + karpos"),
 ("BENEFICIAL ENTITLEMENT","Greek","δικαίωμα ἀπολαύσεως","dikaioma apolauseos","right of enjoyment","legal","LSJ","phrase","second candidate phrase"),
 ("BENEFICIAL ENTITLEMENT","Arabic","حق الانتفاع","haqq al-intifa","right of usufruct","legal","Wehr/Lane","phrase","components: haqq + intifa"),
 ("BENEFICIAL ENTITLEMENT","Latin","IUS FRUENDI","ius fruendi","right of enjoying the fruits","legal","OLD","phrase","components: ius + fruendi"),
 ("BENEFICIAL ENTITLEMENT","Latin","USUSFRUCTUS","ususfructus","usufruct","legal","OLD","doublet","usus + fructus"),
]
for r in A:
    row(*r)

# === BENCH B — Spanish · French · German · Russian ==========================
B = [
 ("ENSHRINEMENT","Spanish","consagración","consagracion","consecration; entrenchment of rights","legal/biblical","DLE","primary",""),
 ("ENSHRINEMENT","French","consécration","consecration","consecration; establishment of a right","legal/biblical","TLFi/Larousse","primary",""),
 ("ENSHRINEMENT","German","Verankerung","Verankerung","anchoring, entrenchment of rights","legal","Duden","primary",""),
 ("ENSHRINEMENT","Russian","освящение","osvyashchenie","consecration, holding sacred","biblical","Ozhegov","primary","modern letters: Ya"),
 ("ARK","Spanish","arca","arca","chest, coffer","biblical","DLE","primary",""),
 ("ARK","French","arche","arche","vessel, chest","biblical","TLFi/Larousse","primary",""),
 ("ARK","German","Lade","Lade","chest, coffer (Bundeslade)","biblical","Duden","primary","doublet: Arche = Noah's vessel only"),
 ("ARK","German","Arche","Arche","Noah's vessel","biblical","Duden","doublet",""),
 ("ARK","Russian","ковчег","kovcheg","ark, chest, vessel","biblical","Ozhegov/Dal","primary","modern letters: none"),
 ("TOKEN","Spanish","prenda","prenda","pledge, object given as proof","legal","DLE","primary",""),
 ("TOKEN","French","gage","gage","pledge evidencing an obligation","legal","TLFi/Larousse","primary",""),
 ("TOKEN","German","Pfand","Pfand","pledge held as proof/security","legal","Duden","primary",""),
 ("TOKEN","Russian","знак","znak","sign, token, mark","everyday/legal","Ozhegov","primary","doublet: zalog = pledge"),
 ("TOKEN","Russian","залог","zalog","pledge, security","legal","Ozhegov","doublet",""),
 ("COVENANT","Spanish","alianza","alianza","alliance, covenant","biblical/legal","DLE","primary",""),
 ("COVENANT","French","alliance","alliance","alliance, covenant","biblical/legal","TLFi/Larousse","primary",""),
 ("COVENANT","German","Bund","Bund","bond, covenant (Luther)","biblical","Duden","primary",""),
 ("COVENANT","Russian","завет","zavet","covenant, testament (Synodal)","biblical","Ozhegov/Dal","primary","modern letters: none"),
 ("OATH","Spanish","juramento","juramento","sworn oath","legal/biblical","DLE","primary",""),
 ("OATH","French","serment","serment","sworn oath","legal/biblical","TLFi/Larousse","primary",""),
 ("OATH","German","Eid","Eid","oath sworn formally","legal/biblical","Duden","primary",""),
 ("OATH","Russian","клятва","klyatva","oath, sworn vow","biblical/legal","Ozhegov","primary","modern letters: Ya"),
 ("ACCOUNTING","Spanish","contabilidad","contabilidad","bookkeeping, accounting","legal/everyday","DLE","primary",""),
 ("ACCOUNTING","French","comptabilité","comptabilite","bookkeeping, accounting","legal/everyday","TLFi/Larousse","primary",""),
 ("ACCOUNTING","German","Buchführung","Buchfuhrung","book-keeping","legal","Duden","primary",""),
 ("ACCOUNTING","Russian","учёт","uchyot","accounting, rendering of accounts","legal/everyday","Ozhegov","primary","yo folded to ye, printed"),
 ("VERIFICATION","Spanish","verificación","verificacion","checking, confirming as true","legal/everyday","DLE","primary",""),
 ("VERIFICATION","French","vérification","verification","checking, verification","legal/everyday","TLFi/Larousse","primary",""),
 ("VERIFICATION","German","Überprüfung","Uberprufung","checking, examination","legal/everyday","Duden","primary",""),
 ("VERIFICATION","Russian","проверка","proverka","checking, verification","everyday/legal","Ozhegov","primary","modern letters: none"),
 ("DISCHARGE","Spanish","descargo","descargo","release, exoneration","legal","DLE","primary",""),
 ("DISCHARGE","French","décharge","decharge","discharge, release, acquittance","legal","TLFi/Larousse","primary",""),
 ("DISCHARGE","German","Entlastung","Entlastung","relief, exoneration, discharge","legal","Duden","primary",""),
 ("DISCHARGE","Russian","освобождение","osvobozhdenie","release, discharge from obligation","legal","Ozhegov","primary","modern letters: Be, Zhe"),
 ("SETTLEMENT","Spanish","liquidación","liquidacion","settlement of an account in full","legal","DLE","primary",""),
 ("SETTLEMENT","French","règlement","reglement","settlement, payment of account","legal","TLFi/Larousse","primary",""),
 ("SETTLEMENT","German","Abrechnung","Abrechnung","settlement of account, reckoning","legal","Duden","primary",""),
 ("SETTLEMENT","Russian","расчёт","raschyot","reckoning, settlement, payment","legal/everyday","Ozhegov","primary","yo folded to ye, printed"),
 ("CUSTODY","Spanish","custodia","custodia","safekeeping, guardianship","legal/biblical","DLE","primary",""),
 ("CUSTODY","French","garde","garde","keeping, custody","legal/everyday","TLFi/Larousse","primary",""),
 ("CUSTODY","German","Verwahrung","Verwahrung","safekeeping of another's property","legal","Duden","primary",""),
 ("CUSTODY","Russian","опека","opeka","guardianship, custody","legal","Ozhegov","primary","doublet: khranenie = safekeeping of property"),
 ("CUSTODY","Russian","хранение","khranenie","safekeeping of property","legal","Ozhegov","doublet",""),
 ("OWNERSHIP","Spanish","propiedad","propiedad","property, ownership right","legal","DLE","primary",""),
 ("OWNERSHIP","French","propriété","propriete","property, ownership right","legal","TLFi/Larousse","primary",""),
 ("OWNERSHIP","German","Eigentum","Eigentum","property, ownership as right","legal","Duden","primary",""),
 ("OWNERSHIP","Russian","собственность","sobstvennost","property, ownership","legal","Ozhegov","primary","modern letters: Be, soft sign"),
 ("DELEGATED AUTHORITY","Spanish","poder de representación","poder de representacion","power of representation","legal","DLE","phrase","components: poder + representacion"),
 ("DELEGATED AUTHORITY","French","procuration","procuration","power of attorney","legal","TLFi/Larousse","primary",""),
 ("DELEGATED AUTHORITY","German","Vollmacht","Vollmacht","full power, power of attorney","legal","Duden","primary","voll + Macht"),
 ("DELEGATED AUTHORITY","Russian","доверенность","doverennost","power of attorney","legal","Ozhegov","primary","modern letters: soft sign"),
 ("BENEFICIAL ENTITLEMENT","Spanish","usufructo","usufructo","usufruct","legal","DLE","primary","phrase derecho de usufructo"),
 ("BENEFICIAL ENTITLEMENT","French","usufruit","usufruit","usufruct","legal","TLFi/Larousse","primary","phrase droit d'usufruit"),
 ("BENEFICIAL ENTITLEMENT","German","Nießbrauch","Niessbrauch","usufruct","legal","Duden","primary","eszett seated as ss, printed"),
 ("BENEFICIAL ENTITLEMENT","Russian","","pravo polzovaniya","right of use (phrase)","legal","Ozhegov","not-seated","NOT-SEATED as a single native word; phrase pravo pol'zovaniya; neighbour uzufrukt is a loan"),
 ("BENEFICIAL ENTITLEMENT","Russian","право пользования","pravo polzovaniya","right of use / enjoyment of benefit","legal","Ozhegov","phrase","the tongue's own phrase, weighed as phrase"),
]
for r in B:
    row(*r)

# === BENCH C — Japanese · Korean · Mandarin (fallback seats) ================
C = [
 ("ENSHRINEMENT","Japanese","鎮座","chinza","kami settled in its seat","religious (Shinto)","Kojien","primary",""),
 ("ENSHRINEMENT","Korean","봉안","bongan","reverently installing at rest","religious/formal","SKLD","primary",""),
 ("ENSHRINEMENT","Mandarin","供奉","gongfeng","to enshrine and make offerings","religious/everyday","Xiandai Hanyu Cidian","primary",""),
 ("ARK","Japanese","箱舟","hakobune","box-boat","biblical-translation","Shinkyodoyaku Seisho","primary",""),
 ("ARK","Korean","방주","bangju","square boat","biblical-translation","Gaeyeok Gaejeong","primary",""),
 ("ARK","Mandarin","方舟","fangzhou","square boat","biblical-translation","Chinese Union Version","primary",""),
 ("TOKEN","Japanese","しるし","shirushi","mark, sign standing as proof","biblical-translation/everyday","Shinkyodoyaku Seisho","primary","Gen 9:12-17; doublet shoko = evidence (legal)"),
 ("TOKEN","Korean","증거","jeunggeo","that on which a claim is proved","biblical-translation/legal","Gaeyeok Gaejeong","primary","Gen 9:12"),
 ("TOKEN","Mandarin","记号","jihao","a mark made to be remembered by","biblical-translation/everyday","Chinese Union Version","primary","Gen 9:12-17"),
 ("COVENANT","Japanese","契約","keiyaku","tally-bound promise","biblical-translation/legal","Shinkyodoyaku Seisho","primary",""),
 ("COVENANT","Korean","언약","eonyak","promise bound by the spoken word","biblical-translation","Gaeyeok Gaejeong","primary","everyday contract = gyeyak"),
 ("COVENANT","Mandarin","约","yue","to bind with cord; the covenant","biblical-translation","Chinese Union Version","primary",""),
 ("OATH","Japanese","誓い","chikai","a sworn vow","biblical-translation/everyday","Shinkyodoyaku Seisho","primary","formal doublet seiyaku"),
 ("OATH","Korean","맹세","maengse","a solemn sworn vow","biblical-translation/everyday","Gaeyeok Gaejeong","primary","doublet seoyak"),
 ("OATH","Mandarin","誓言","shiyan","the words of a sworn vow","biblical-translation/everyday","Chinese Union Version","primary",""),
 ("ACCOUNTING","Japanese","会計","kaikei","reckoning gathered accounts","legal/commercial","Kojien","primary",""),
 ("ACCOUNTING","Korean","회계","hoegye","gathered reckoning","legal/commercial","SKLD","primary",""),
 ("ACCOUNTING","Mandarin","会计","kuaiji","gathered reckoning of accounts","legal/commercial","Xiandai Hanyu Cidian","primary",""),
 ("VERIFICATION","Japanese","検証","kensho","examining so as to prove","legal/technical","Kojien","primary",""),
 ("VERIFICATION","Korean","검증","geomjeung","examining so as to prove","legal/technical","SKLD","primary",""),
 ("VERIFICATION","Mandarin","验证","yanzheng","testing so as to prove","legal/technical","Xiandai Hanyu Cidian","primary",""),
 ("DISCHARGE","Japanese","免責","menseki","release from liability","legal","Kojien","primary","sense 1: release"),
 ("DISCHARGE","Japanese","履行","riko","carrying a duty through","legal","Kojien","doublet","sense 2: performance"),
 ("DISCHARGE","Korean","면책","myeonchaek","release from liability","legal","SKLD","primary","sense 1: release"),
 ("DISCHARGE","Korean","이행","ihaeng","carrying a duty through","legal","SKLD","doublet","sense 2: performance"),
 ("DISCHARGE","Mandarin","免除","mianchu","removing a duty by release","legal","Xiandai Hanyu Cidian","primary","sense 1: release"),
 ("DISCHARGE","Mandarin","履行","luxing","carrying a duty through","legal","Xiandai Hanyu Cidian","doublet","sense 2: performance"),
 ("SETTLEMENT","Japanese","和解","wakai","untying a dispute into harmony","legal/everyday","Kojien","primary","sense 1: resolution"),
 ("SETTLEMENT","Japanese","決済","kessai","deciding-and-finishing a payment","legal/commercial","Kojien","doublet","sense 2: accounts"),
 ("SETTLEMENT","Korean","화해","hwahae","resolving into harmony","legal/everyday","SKLD","primary","sense 1: resolution"),
 ("SETTLEMENT","Korean","정산","jeongsan","exact reckoning-out of an account","legal/commercial","SKLD","doublet","sense 2: accounts"),
 ("SETTLEMENT","Mandarin","和解","hejie","resolving into harmony","legal/everyday","Xiandai Hanyu Cidian","primary","sense 1: resolution"),
 ("SETTLEMENT","Mandarin","结算","jiesuan","closing the reckoning","legal/commercial","Xiandai Hanyu Cidian","doublet","sense 2: accounts"),
 ("CUSTODY","Japanese","寄託","kitaku","lodging a thing with another by entrustment","legal","Kojien","primary","Civil Code deposit seat"),
 ("CUSTODY","Korean","임치","imchi","placing in another's charge","legal","SKLD","primary",""),
 ("CUSTODY","Mandarin","保管","baoguan","keeping safely under one's charge","legal/everyday","Xiandai Hanyu Cidian","primary",""),
 ("OWNERSHIP","Japanese","所有権","shoyuken","the right in what one holds","legal","Kojien","primary",""),
 ("OWNERSHIP","Korean","소유권","soyugwon","the right in what one holds","legal","SKLD","primary",""),
 ("OWNERSHIP","Mandarin","所有权","suoyouquan","the right in what one holds","legal","Xiandai Hanyu Cidian","primary",""),
 ("DELEGATED AUTHORITY","Japanese","代理権","dairiken","authority to act in another's place","legal","Kojien","primary","seat word; phrase inin sareta kengen"),
 ("DELEGATED AUTHORITY","Korean","대리권","daerigwon","authority to act in another's place","legal","SKLD","primary","seat word; phrase wiimdoen gwonhan"),
 ("DELEGATED AUTHORITY","Mandarin","代理权","dailiquan","authority to act in another's place","legal","Xiandai Hanyu Cidian","primary","seat word; phrase weituo shouquan"),
 ("BENEFICIAL ENTITLEMENT","Japanese","受益権","juekiken","the right to receive the benefit","legal","Kojien","primary","usufruct neighbour yoekiken flagged"),
 ("BENEFICIAL ENTITLEMENT","Korean","수익권","suikgwon","the right to receive the benefit","legal","SKLD","primary","usufruct neighbour yongikgwon flagged"),
 ("BENEFICIAL ENTITLEMENT","Mandarin","受益权","shouyiquan","the right to receive the benefit","legal","Xiandai Hanyu Cidian","primary","usufruct neighbour yongyiquan flagged"),
]
for r in C:
    row(*r)

TERMS = ["ENSHRINEMENT", "ARK", "TOKEN", "COVENANT", "OATH", "ACCOUNTING",
         "VERIFICATION", "DISCHARGE", "SETTLEMENT", "CUSTODY", "OWNERSHIP",
         "DELEGATED AUTHORITY", "BENEFICIAL ENTITLEMENT"]

# -- Weighing ----------------------------------------------------------------

def fold_latin_script(word):
    """Fold a Latin-script word to the A-Z the ordinal table holds.

    MECHANISM: NFKD decomposition, combining marks stripped (e-acute -> e,
    u-umlaut -> u), eszett -> SS (the German seat's own convention, printed),
    the rest uppercased. Every fold is a printed coordinate, never silent:
    the caller records folded != original.
    """
    w = word.replace("ß", "ss").replace("ẞ", "ss")
    w = unicodedata.normalize("NFKD", w)
    w = "".join(c for c in w if not unicodedata.combining(c))
    return w.upper()

def silent_letters(word, table, fold=None):
    """Letters of the (prepared) word the bank does not hold — the silences.

    DOCTRINE: a letter a bank cannot price weighs silence, and the silence
    is part of the measurement. This returns them so the map can print the
    exact seat where a weighing leaks.
    """
    w = fold(word) if fold else word
    return [c for c in w if c not in table and not c.isspace()]

def weigh_row(r):
    """Run one row through its tongue's bank on the house engine."""
    tongue, form = r["tongue"], r["form"]
    out = dict(r)
    out.update(value=None, bank="", breakdown=[], silences=[], folded="",
               hebrew_form="", tier="")
    if r["role"] == "not-seated" or not form:
        out["bank"] = "NOT-SEATED"
        out["tier"] = "NOT-SEATED"
        return out
    if tongue == "Hebrew":
        res = P_engine.weigh(form, "hebrew")
        out.update(value=res["value"], bank="Hebrew mispar hechrechi",
                   breakdown=res["breakdown"], tier="ATTESTED")
    elif tongue == "Greek":
        res = P_engine.weigh(form, "greek")
        out.update(value=res["value"], bank="Greek isopsephy",
                   breakdown=res["breakdown"], tier="ATTESTED")
    elif tongue == "Arabic":
        res = P_engine.weigh(form, "arabic_abjad")
        out.update(value=res["value"], bank="Arabic abjad",
                   breakdown=res["breakdown"], tier="ATTESTED")
        out["silences"] = silent_letters(form, P_tables.ARABIC_ABJAD)
    elif tongue == "Russian":
        w = form.replace("Ё", "Е").replace("ё", "е")
        if w != form:
            out["folded"] = "yo->ye folded: " + w
        res = P_engine.weigh(w, "cyrillic")
        out.update(value=res["value"], bank="Cyrillic (Slavonic numerals)",
                   breakdown=res["breakdown"], tier="ATTESTED")
        out["silences"] = silent_letters(w.upper(), P_tables.CYRILLIC)
    elif tongue == "Latin":
        folded = fold_latin_script(form)
        res = P_engine.weigh(folded, "latin_ordinal")
        res2 = P_engine.weigh(folded, "agrippa")
        out.update(value=res["value"], bank="Latin ordinal",
                   breakdown=res["breakdown"], tier="ATTESTED",
                   agrippa=res2["value"],
                   agrippa_breakdown=res2["breakdown"])
    elif tongue in ("English", "Spanish", "French", "German"):
        folded = fold_latin_script(form)
        if folded != form.upper().replace(" ", "") and " " not in form:
            out["folded"] = folded
        elif " " in form:
            out["folded"] = folded
        res = P_engine.weigh(folded, "latin_ordinal")
        out.update(value=res["value"], bank="Latin ordinal (Latin-script family)",
                   breakdown=res["breakdown"],
                   tier="ATTESTED table, native seat" if tongue == "English"
                        else "ATTESTED table, DERIVED seat")
    elif tongue in ("Japanese", "Korean", "Mandarin"):
        # DOCTRINE: the fallback — romanized form transliterated into Hebrew
        # letters by the house map, weighed in mispar hechrechi. Form
        # CONSTRUCTED, table ATTESTED; the split tier IS the honesty.
        roman = unicodedata.normalize("NFKD", r["translit"])
        roman = "".join(c for c in roman if not unicodedata.combining(c))
        roman = roman.lower().replace("'", "")
        res = P_engine.weigh_via_hebrew_fallback(roman)
        out.update(value=res["value"], bank="Hebrew fallback (transliterated form)",
                   breakdown=res["breakdown"], tier="CONSTRUCTED form / ATTESTED table",
                   hebrew_form=res.get("hebrew", res.get("rendering", "")),
                   mergers=res.get("mergers", []))
    return out

# -- The map -----------------------------------------------------------------

def analyse(rows):
    """Per term: agreement groups, the parting point, the shape.

    MECHANISM: primaries and phrases only (doublets/neighbours ride as
    printed alternatives, they do not vote). Agreement is counted across
    independent FAMILIES; the Latin family casts one vote however many of
    its tongues agree; fallback seats never vote — they mark.
    The parting scan walks TONGUE_ORDER: the agreement value is the value
    held by the largest independent-family group; the parting point is the
    first tongue in the walk whose seated weight departs from it, printed
    with both numbers.
    """
    prim = {}
    for r in rows:
        if r["role"] in ("primary", "phrase") and r["value"] is not None:
            seat = prim.setdefault(r["term"], {})
            # DOCTRINE: a tongue's seat is its primary word; a phrase holds
            # the seat only where no single-word primary stands (the Greek
            # BENEFICIAL ENTITLEMENT seat is epikarpia, 307 — the longer
            # phrase is a second candidate and must not outvote it).
            if r["tongue"] not in seat or r["role"] == "primary":
                seat[r["tongue"]] = r
    analysis = {}
    for term in TERMS:
        seats = prim.get(term, {})
        # value -> {family: [tongues]}
        by_value = {}
        for t, r in seats.items():
            fam = FAMILY[t]
            if fam == "fallback":
                continue
            by_value.setdefault(r["value"], {}).setdefault(fam, []).append(t)
        groups = []
        for v, fams in by_value.items():
            if len(fams) >= 2:  # agreement needs two independent families
                groups.append(dict(value=v, families=sorted(fams),
                                   tongues=sorted(t for ts in fams.values() for t in ts),
                                   n_families=len(fams)))
        groups.sort(key=lambda g: (-g["n_families"], g["value"]))
        agree_value = groups[0]["value"] if groups else None
        # the parting scan
        parting = None
        if agree_value is not None:
            for t in TONGUE_ORDER:
                r = seats.get(t)
                if r is None:
                    parting = dict(tongue=t, kind="not-seated",
                                   value=None, agree_value=agree_value)
                    break
                if FAMILY[t] == "fallback":
                    continue  # fallback seats mark; they do not part
                if r["value"] != agree_value:
                    parting = dict(tongue=t, kind="value", value=r["value"],
                                   agree_value=agree_value)
                    break
        # fallback marks: fallback values landing on any seated value
        marks = []
        seated_values = {r["value"]: t for t, r in seats.items()
                         if FAMILY[t] != "fallback"}
        for t, r in seats.items():
            if FAMILY[t] == "fallback" and r["value"] in seated_values:
                marks.append(dict(tongue=t, value=r["value"],
                                  lands_on=seated_values[r["value"]]))
        if groups and len(groups[0]["families"]) >= 4:
            shape = "FULL AGREEMENT (four or more independent families on one number)"
        elif groups:
            shape = "AGREEMENT WITH PARTINGS"
        else:
            shape = "NO AGREEMENT (a find, not a failure)"
        # DOCTRINE — THE PARTING AT THE ORIGIN AND THE NEAREST APPROACH.
        # Where no group agrees, the scan has no shore to part from: the
        # parting stands at the first seam of the walk, and the honest
        # coordinates are (a) that seam's two values and (b) the term's
        # NEAREST APPROACH — the two independent seats that come closest,
        # with the distance between them. A strait is charted by its
        # narrowest water, not by a verdict blob.
        indep = [(t, seats[t]["value"]) for t in TONGUE_ORDER
                 if t in seats and FAMILY[t] != "fallback"]
        nearest = None
        for i in range(len(indep)):
            for j in range(i + 1, len(indep)):
                if FAMILY[indep[i][0]] == FAMILY[indep[j][0]]:
                    continue  # one family cannot approach itself
                d = abs(indep[i][1] - indep[j][1])
                if nearest is None or d < nearest["distance"]:
                    nearest = dict(a=indep[i][0], a_value=indep[i][1],
                                   b=indep[j][0], b_value=indep[j][1],
                                   distance=d)
        origin = None
        if not groups and len(indep) >= 2:
            origin = dict(seam=[indep[0][0], indep[1][0]],
                          values=[indep[0][1], indep[1][1]])
        analysis[term] = dict(seats={t: r["value"] for t, r in seats.items()},
                              groups=groups, parting=parting, marks=marks,
                              shape=shape, nearest=nearest, origin=origin)
    return analysis

def bridge_scan(rows):
    """Every shared number in the grid, cross-term included.

    DOCTRINE: a bridge is a shared number across honest, independent banks.
    Same-family and fallback coincidences are printed in their own classes
    and never promoted.
    """
    pool = {}
    for r in rows:
        if r["role"] in ("primary", "phrase") and r["value"] is not None:
            pool.setdefault(r["value"], []).append(r)
    # MECHANISM: one vote per (term, tongue) — a primary and its phrase
    # candidate are one seat, not two (see analyse()).
    for v in pool:
        seen = {}
        for r in pool[v]:
            k = (r["term"], r["tongue"])
            if k not in seen or r["role"] == "primary":
                seen[k] = r
        pool[v] = list(seen.values())
    bridges, family_hits, fallback_hits = [], [], []
    for v, rs in sorted(pool.items()):
        if len(rs) < 2:
            continue
        fams = {FAMILY[r["tongue"]] for r in rs}
        entry = [dict(term=r["term"], tongue=r["tongue"], word=r["form"])
                 for r in rs]
        if "fallback" in fams and len(fams) == 1:
            continue
        if len(fams - {"fallback"}) >= 2:
            bridges.append(dict(value=v, seats=entry))
        elif "fallback" in fams:
            fallback_hits.append(dict(value=v, seats=entry))
        else:
            family_hits.append(dict(value=v, seats=entry))
    return bridges, family_hits, fallback_hits

def hybrid_scan(rows):
    """Hybrid seats touching the terms — for the Navigation section.

    MECHANISM: (1) Greek primaries whose normalized letters contain the
    Divine Nine hybrid seats EI or OY as adjacent pairs — the pair's
    letter-sum is compared with the hybrid seat's own value (EI=15,
    OY=470, of record); (2) shared-graph seats across Japanese/Korean/
    Mandarin (identical seat graphs in two or more of the three);
    (3) tongues whose bank is itself a received hybrid (Cyrillic: Greek
    values in Slavonic letters, of record in tables.py).
    """
    out = []
    for r in rows:
        if r["tongue"] == "Greek" and r["role"] in ("primary", "phrase"):
            norm = P_engine._normalize_greek(r["form"])
            for pair, seat in (("ει", 15), ("ου", 470)):
                if pair in norm:
                    letters = sum(dict(r["breakdown"]).get(c, 0) for c in pair) \
                        if r["breakdown"] else None
                    bd = dict(r["breakdown"])
                    letters = bd.get(pair[0], 0) + bd.get(pair[1], 0)
                    out.append(dict(kind="greek-hybrid-vowel", term=r["term"],
                                    word=r["form"], pair=pair.upper(),
                                    hybrid_seat=seat, letter_sum=letters,
                                    agrees=(letters == seat)))
    # shared graphs across the CJK seats
    by_term_graph = {}
    for r in rows:
        if r["tongue"] in ("Japanese", "Korean", "Mandarin") and \
                r["role"] in ("primary", "phrase"):
            by_term_graph.setdefault((r["term"], r["form"]), []).append(r["tongue"])
    for (term, graph), tongues in sorted(by_term_graph.items()):
        if len(tongues) >= 2:
            out.append(dict(kind="shared-graph", term=term, word=graph,
                            tongues=tongues))
    return out

def arabic_ta_sensitivity(rows):
    """The ta-marbuta sensitivity — a DERIVED print, never merged.

    DOCTRINE: the house abjad table as registered prices the ta-marbuta
    (and the hamza seats) as silence. Classical practice often prices
    ta-marbuta as ha = 5. The concordance prints both: the bank as
    registered governs; the sensitivity shows whether any bridge or
    parting would move if the seat were priced — and where a bridge
    DEPENDS on a silence (its turning coordinate), that dependence is
    printed at full size.
    """
    out = []
    for r in rows:
        if r["tongue"] == "Arabic" and "ة" in r["form"]:
            out.append(dict(term=r["term"], word=r["form"], role=r["role"],
                            as_registered=r["value"],
                            with_ta_as_ha=r["value"] + 5 * r["form"].count("ة")))
    return out

def main():
    rows = [weigh_row(r) for r in D]
    sensitivity = arabic_ta_sensitivity(rows)
    analysis = analyse(rows)
    bridges, family_hits, fallback_hits = bridge_scan(rows)
    hybrids = hybrid_scan(rows)
    payload = dict(tongue_order=TONGUE_ORDER, families=FAMILY, rows=rows,
                   analysis=analysis, bridges=bridges,
                   family_hits=family_hits, fallback_hits=fallback_hits,
                   hybrids=hybrids, ta_sensitivity=sensitivity)
    with open(os.path.join(HERE, "concordance_output.json"), "w",
              encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1, default=str)
    with open(os.path.join(HERE, "concordance_table.csv"), "w",
              encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["term", "tongue", "word", "translit", "gloss", "register",
                    "source", "role", "bank", "value", "agrippa", "tier",
                    "silences", "folded", "hebrew_form", "note"])
        for r in rows:
            w.writerow([r["term"], r["tongue"], r["form"], r["translit"],
                        r["gloss"], r["register"], r["source"], r["role"],
                        r["bank"], r["value"], r.get("agrippa", ""),
                        r["tier"], " ".join(r["silences"]), r["folded"],
                        r["hebrew_form"], r["note"]])
    # console summary — the map in one breath
    for term in TERMS:
        a = analysis[term]
        g = a["groups"][0] if a["groups"] else None
        p = a["parting"]
        print(term, "|", a["shape"],
              "| agree:", (g["value"], g["families"]) if g else None,
              "| parts first:", (p["tongue"], p["value"]) if p else None,
              "| fallback marks:", [(m["tongue"], m["value"]) for m in a["marks"]])
    print("\nBRIDGES (cross-family):")
    for b in bridges:
        print(" ", b["value"], [(s["term"], s["tongue"], s["word"]) for s in b["seats"]])
    print("\nHYBRIDS:")
    for h in hybrids:
        print(" ", h)
    print("\nNEAREST APPROACHES:")
    for term in TERMS:
        n = analysis[term]["nearest"]
        if n:
            print(" ", term, n["a"], n["a_value"], "<->", n["b"], n["b_value"],
                  "distance", n["distance"])
    print("\nTA-MARBUTA SENSITIVITY (as-registered -> with ta as ha=5):")
    for s in sensitivity:
        print(" ", s["term"], s["word"], s["as_registered"], "->",
              s["with_ta_as_ha"], s["role"])

if __name__ == "__main__":
    main()
