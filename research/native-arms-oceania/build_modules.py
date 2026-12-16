#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
BUILD_MODULES.PY -- generates the eleven per-tongue native-arm modules
from the SPECS seated below. MECHANISM: spec literal (chair, ABC token,
reasoning) -> annotated module file importing native_arm_engine.
DOCTRINE: reasoning rides with every assignment (777 law); a chair
without its why is not shippable, and the engine refuses duplicates.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism -- Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Inputs: phonology seats from the Oceania audit of record (TABVLA /
ABC-ANALYSIS per source). Processes: generate modules. Outputs:
<tongue>_native_arm.py x11. Tolerances: engine uniqueness proof.
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent

# Vowel anchors shared: a A,, e B,, i C,, o D,, u E,, (sub-anchor band,
# traversal open->front-mid->front-close->back-mid->back-close as the
# recitation a e i o u seats them). Macron = same anchor duration 2.
V = [("a", "A,,", "open vowel anchor, lowest mother"),
     ("e", "B,,", "front-mid vowel anchor"),
     ("i", "C,,", "front-close vowel anchor"),
     ("o", "D,,", "back-mid rounded vowel anchor"),
     ("u", "E,,", "back-close rounded vowel anchor")]
MACRON = {"a": "ā", "e": "ē", "i": "ī", "o": "ō", "u": "ū"}


def vowels(macrons=True, extra=()):
    out = list(V) + list(extra)
    if macrons:
        for ch, note, why in V:
            out.append((MACRON[ch], note + "2",
                        f"long {ch}: same anchor held twice -- phonemic "
                        "length is duration, never folded to short"))
    return out


# Each spec: module, tongue, title, glottal chair (or None), source seat,
# sample (attested words), chairs [(chair, token, reasoning)].
SPECS = [
 dict(module="nyungar_grey", tongue="Nyungar (Grey 1841 chairs)",
      title="Nyungar -- Grey chairs native arm", glottal=None,
      source="aboriginal-australian (Grey 1841 headwords, 23 chairs)",
      sample="ngalle nganya yoongar boola wommerra kalla meerra",
      caveat="Grey's 23 orthographic chairs, NOT a modern phoneme "
             "inventory: B/P, D/T, G/K are doubled chairs for single "
             "phonemes (voicing not contrastive), five vowel letters "
             "for three vowels, one L/R for lateral/rhotic forests "
             "(TABVLA II). The arm sounds the chairs as seated, "
             "voiced dress low register beside voiceless mid, so the "
             "parting itself is audible and roundtrip exact. Modern "
             "community orthographies (Warlpiri, Pitjantjatjara seats) "
             "are NOT built here -- no lawful corpus seated, community "
             "gate stands; lift: community-seated text + inventory.",
      chairs=vowels(macrons=False) + [
        ("b", "C,", "bilabial stop, voiced dress of the p/b phoneme: low beside p"),
        ("p", "C", "bilabial stop, voiceless dress: mid register, place C"),
        ("d", "D,", "alveolar stop, voiced dress of d/t: low beside t"),
        ("t", "D", "alveolar stop, voiceless dress: mid, place D"),
        ("ch", "E", "palatal stop (c only before h, Grey's rule): place E, one chair"),
        ("j", "E,", "palatal stop through English ears (Jeena/Tjeena): low beside ch"),
        ("g", "F,", "velar stop, voiced dress of g/k (hard g always): low beside k"),
        ("k", "F", "velar stop, voiceless dress: mid, place F"),
        ("q", "^F", "Grey: 'does not belong, but rather kw' -- labialized velar, sharpened"),
        ("m", "A,", "bilabial nasal: nasal class A, low seat"),
        ("n", "A", "alveolar nasal: class A, mid seat"),
        ("ng", "a", "velar nasal, Grey's distinct letter, one chair: class A high"),
        ("l", "B,", "lateral seat (one chair for the lateral forest): liquid class B low"),
        ("r", "b", "rhotic seat (flap/trill/approximant in one chair): class B high"),
        ("w", "_B,", "labial-velar glide leaning to u: flattened, liquid side low"),
        ("y", "_a", "palatal glide leaning to i: flattened, class A high"),
        ("h", "^G", "rare glottal fricative (final, after c/vowel): sharpened glottal G"),
        ("v", "^C,", "labial fricative dress, 14 letters in witness: sharpened labial, voiced low"),
      ]),
 dict(module="chamorro", tongue="Chamorro (CHamoru)",
      title="Chamorro -- native arm", glottal="'",
      source="chamorro-micronesian (23 seats incl. ch/ng/glottal)",
      sample="håfa adai maolek guahu finu' chamoru inafamaolek taotaomo'na",
      caveat="Gemination and stress are not separate chairs in the "
             "seated orthography; doubled letters sound as two notes, "
             "preserved, not folded. Marshallese/Carolinian seats in "
             "the same source print CAN'T in ROSTER (no inventory or "
             "lawful running text seated; exhibit letters only).",
      chairs=vowels(macrons=False,
                    extra=[("å", "F,,", "a-ring vowel /ae/-like, sixth vowel "
                            "anchor past u: its own seat, never folded to a")]) + [
        ("b", "C,", "voiced bilabial stop: place C, low register"),
        ("p", "C", "voiceless bilabial stop: place C, mid"),
        ("d", "D,", "voiced alveolar stop: place D, low"),
        ("t", "D", "voiceless alveolar stop: place D, mid"),
        ("ch", "^E", "alveolar affricate /ts/: sharpened at postalveolar class E"),
        ("g", "F,", "voiced velar stop: place F, low"),
        ("k", "F", "voiceless velar stop: place F, mid"),
        ("'", "G", "glottal stop: place G, the back seat entire"),
        ("f", "^C", "labiodental fricative: sharpened labial class C"),
        ("s", "^D", "alveolar fricative: sharpened class D"),
        ("h", "^G", "glottal fricative: sharpened class G, breath beside the stop"),
        ("m", "A,", "bilabial nasal: class A low"),
        ("n", "A", "alveolar nasal: class A mid"),
        ("ñ", "a", "palatal nasal: class A high, place ascent"),
        ("ng", "^a", "velar nasal, one chair: fourth nasal, sharpened high A"),
        ("l", "B,", "lateral: liquid class B low"),
        ("r", "b", "tap/trill rhotic: class B high"),
        ("y", "_a", "palatal glide leaning to i: flattened high A"),
      ]),
 dict(module="fijian", tongue="Fijian (Standard / Bauan)",
      title="Fijian -- native arm", glottal=None,
      source="fijian-melanesian (23-letter alphabet, FM-07..16)",
      sample="ni sa bula vinaka vakalevu vanua tabu mana yaqona",
      caveat="Alphabet 23 + dr chair (prenasalized postalveolar, FM-07) "
             "+ macron long vowels (FM-10/11: length phonemic, usually "
             "unmarked -- unmarked text under-specifies, printed; "
             "doubled vowels sound as two chairs, not folded). p/f/j "
             "are loan chairs (FM-16), seated because the alphabet "
             "seats them, tier printed. No running PD text seated "
             "(Gate 1): instrument BUILT, composition NOT-SEATED.",
      chairs=vowels() + [
        ("b", "^c", "prenasalized bilabial [mb]: sharpened place C high, nasal onset lifts -- bula is [mbula]"),
        ("d", "^d", "prenasalized alveolar [nd]: sharpened place D high, nasal onset lifts"),
        ("dr", "^e", "prenasalized postalveolar [ndr]: sharpened place E high, one chair"),
        ("q", "^f", "prenasalized velar [ng-g]: sharpened place F high, nasal onset lifts"),
        ("p", "C", "voiceless bilabial stop, loan chair: place C mid"),
        ("t", "D", "voiceless alveolar stop: place D mid"),
        ("k", "F", "voiceless velar stop: place F mid"),
        ("j", "^E", "postalveolar affricate, loan chair: sharpened E mid, below prenasal dr"),
        ("c", "^D,", "voiced dental fricative [dh]: sharpened D, voiced low beside s"),
        ("f", "^C,", "labiodental fricative, loan chair: sharpened C low (no native pair)"),
        ("v", "^C,,", "voiced bilabial fricative [beta]: sharpened C sub-low, apart from f"),
        ("s", "^D", "alveolar fricative: sharpened D mid"),
        ("m", "A,", "bilabial nasal: class A low"),
        ("n", "A", "alveolar nasal: class A mid"),
        ("g", "a", "velar nasal [ng] in g dress: class A high -- letter is not English g"),
        ("l", "B,", "lateral: liquid class B low"),
        ("r", "b", "trill rhotic: class B high"),
        ("w", "_B,", "labial-velar glide to u: flattened B low"),
        ("y", "_a", "palatal glide to i: flattened A high"),
      ]),
 dict(module="hawaiian", tongue="Hawaiian (olelo Hawaii)",
      title="Hawaiian -- native arm", glottal="ʻ",
      source="hawaiian (ORDER-13, Kumulipo 16 wa)",
      sample="aloha kākou ʻāina kai mauna wai ola",
      caveat="13 chairs + kahako long vowels: length duration 2, never "
             "folded (the audit folded macrons; this arm refuses). "
             "w [w~v] allophony is one chair, preserved as seated.",
      chairs=vowels() + [
        ("p", "C", "voiceless bilabial stop: place C mid"),
        ("k", "F", "voiceless velar stop (no t chair native): place F mid"),
        ("ʻ", "G", "okina, glottal stop: place G -- dropped by VALUE, sounded here"),
        ("h", "^G", "glottal fricative: sharpened G, breath beside okina"),
        ("m", "A,", "bilabial nasal: class A low"),
        ("n", "A", "alveolar nasal: class A mid"),
        ("l", "B,", "lateral: liquid class B low"),
        ("w", "_B,", "labial-velar glide to u: flattened B low -- unseated in VALUE, seated here"),
      ]),
 dict(module="maori", tongue="Maori (te reo Maori)",
      title="Maori -- native arm", glottal=None,
      source="maori (modern 15 chairs, Grey 1854 + mi-witness)",
      sample="whakapapa ranginui aotearoa māori marae tapu",
      caveat="15 chairs + macron long vowels (witness seat; Grey 1854 "
             "unmarked, under-specification printed). wh /f/ one chair, "
             "ng /ng/ one chair -- VALUE dropped wh entire; here both sound.",
      chairs=vowels() + [
        ("p", "C", "voiceless bilabial stop: place C mid"),
        ("t", "D", "voiceless alveolar stop: place D mid"),
        ("k", "F", "voiceless velar stop: place F mid"),
        ("wh", "^C", "labiodental fricative /f/, one chair: sharpened labial C"),
        ("h", "^G", "glottal fricative: sharpened G"),
        ("m", "A,", "bilabial nasal: class A low"),
        ("n", "A", "alveolar nasal: class A mid"),
        ("ng", "a", "velar nasal, one chair: class A high"),
        ("r", "b", "tap rhotic: liquid class B high (no l chair native)"),
        ("w", "_B,", "labial-velar glide to u: flattened B low"),
      ]),
 dict(module="tok_pisin", tongue="Tok Pisin",
      title="Tok Pisin -- native arm", glottal=None,
      source="papuan-new-guinea (21-letter inventory + ng)",
      sample="tok pisin gutpela moning tenkyu long singsing",
      caveat="21 inventory letters + ng digraph chair (/ng/ in long, "
             "singsing; spelling seats it, inventory list parted -- "
             "printed). Battery units are the audit's six wiki "
             "exhibits, mixed-topic; foreign letters counted.",
      chairs=vowels(macrons=False) + [
        ("b", "C,", "voiced bilabial stop: place C low"),
        ("p", "C", "voiceless bilabial stop: place C mid"),
        ("d", "D,", "voiced alveolar stop: place D low"),
        ("t", "D", "voiceless alveolar stop: place D mid"),
        ("j", "E,", "voiced postalveolar affricate: place E low"),
        ("g", "F,", "voiced velar stop: place F low"),
        ("k", "F", "voiceless velar stop: place F mid"),
        ("v", "^C,", "voiced labiodental fricative: sharpened C low"),
        ("s", "^D", "alveolar fricative: sharpened D"),
        ("h", "^G", "glottal fricative: sharpened G"),
        ("m", "A,", "bilabial nasal: class A low"),
        ("n", "A", "alveolar nasal: class A mid"),
        ("ng", "a", "velar nasal digraph, one chair: class A high"),
        ("l", "B,", "lateral: liquid class B low"),
        ("r", "b", "rhotic: class B high"),
        ("w", "_B,", "labial-velar glide to u: flattened B low"),
        ("y", "_a", "palatal glide to i: flattened A high"),
      ]),
 dict(module="rotokas", tongue="Rotokas (Central)",
      title="Rotokas -- native arm (inventory seat)", glottal=None,
      source="papuan-new-guinea (12 letters, 11 phonemes, inventory math)",
      sample="rotokas",
      caveat="INSTRUMENT ONLY: inventory seated in audit, no Rotokas "
             "corpus claimed or seated -- composition NOT-SEATED, "
             "lift: lawful Rotokas text. s/t are allographs of one "
             "phoneme /t/ (s before i/e): same pitch class D, register "
             "marks the dress, spelling roundtrips exact. Sample is "
             "the tongue's name only; no words invented.",
      chairs=vowels(macrons=False) + [
        ("p", "C", "voiceless bilabial stop: place C mid"),
        ("t", "D", "voiceless alveolar stop /t/: place D mid"),
        ("s", "D,", "s-dress of /t/ before i/e: same class D, low register marks allograph"),
        ("k", "F", "voiceless velar stop: place F mid"),
        ("g", "F,", "voiced velar fricative/stop: place F low beside k"),
        ("v", "^C,", "voiced bilabial fricative: sharpened C low"),
        ("r", "b", "rhotic/lateral liquid: class B high"),
      ]),
 dict(module="samoan", tongue="Samoan (gagana Samoa)",
      title="Samoan -- native arm", glottal="'",
      source="samoan-tongan (Pratt 14 + break, Tusi Paia 1887)",
      sample="talofa lava fa'afetai samoa gagana matai",
      caveat="14 proper letters + break + macron long vowels (modern "
             "seat; 1887 text unmarked, printed). g is /ng/, never "
             "English g. No h/k native chairs; foreign counted.",
      chairs=vowels() + [
        ("p", "C", "voiceless bilabial stop: place C mid"),
        ("t", "D", "voiceless alveolar stop: place D mid"),
        ("'", "G", "break (koma liliu), glottal stop: place G, fifteenth seat sounded"),
        ("f", "^C", "labiodental fricative: sharpened C mid"),
        ("v", "^C,", "voiced labiodental fricative: sharpened C low beside f"),
        ("s", "^D", "alveolar fricative: sharpened D"),
        ("l", "B,", "lateral: liquid class B low"),
        ("m", "A,", "bilabial nasal: class A low"),
        ("n", "A", "alveolar nasal: class A mid"),
        ("g", "a", "velar nasal /ng/ in g dress: class A high"),
      ]),
 dict(module="tongan", tongue="Tongan (lea faka-Tonga)",
      title="Tongan -- native arm", glottal="'",
      source="samoan-tongan (Churchward 17, Gifford 1924)",
      sample="malo e lelei fakamolemole tonga tuitonga pulotu",
      caveat="17 chairs (ng one letter, fakau'a last) + macron long "
             "vowels. Lone g is foreign/OCR, counted, never sounded.",
      chairs=vowels() + [
        ("p", "C", "voiceless bilabial stop: place C mid"),
        ("t", "D", "voiceless alveolar stop: place D mid"),
        ("k", "F", "voiceless velar stop: place F mid"),
        ("'", "G", "fakau'a, glottal stop: place G -- VALUE dropped it, here it sounds"),
        ("f", "^C", "labiodental fricative: sharpened C mid"),
        ("v", "^C,", "voiced labiodental fricative: sharpened C low beside f"),
        ("s", "^D", "alveolar fricative: sharpened D"),
        ("h", "^G", "glottal fricative: sharpened G"),
        ("l", "B,", "lateral: liquid class B low"),
        ("m", "A,", "bilabial nasal: class A low"),
        ("n", "A", "alveolar nasal: class A mid"),
        ("ng", "a", "velar nasal, one letter: class A high"),
      ]),
 dict(module="tahitian", tongue="Tahitian (reo Tahiti)",
      title="Tahitian -- native arm", glottal="'",
      source="tahitian-rapa-nui (14 chairs, 'eta last; lexeme exhibit)",
      sample="ta'aroa marae mana tapu fenua vai ra'i",
      caveat="14 chairs + macron long vowels. No k/ng dorsal chairs -- "
             "the source's zero-point. Lexeme exhibit only, no running "
             "PD text seated: instrument BUILT, composition NOT-SEATED.",
      chairs=vowels() + [
        ("p", "C", "voiceless bilabial stop: place C mid"),
        ("t", "D", "voiceless alveolar stop: place D mid"),
        ("'", "G", "'eta, glottal stop where k/ng parted away: place G"),
        ("f", "^C", "labiodental fricative: sharpened C mid"),
        ("v", "^C,", "voiced labiodental fricative: sharpened C low beside f"),
        ("h", "^G", "glottal fricative: sharpened G"),
        ("r", "b", "tap/trill rhotic: liquid class B high"),
        ("m", "A,", "bilabial nasal: class A low"),
        ("n", "A", "alveolar nasal: class A mid"),
      ]),
 dict(module="rapa_nui", tongue="Rapa Nui",
      title="Rapa Nui -- native arm", glottal="'",
      source="tahitian-rapa-nui (15 chairs, g = ng seat; lexeme exhibit)",
      sample="makemake moai rongorongo tangata henua ariki",
      caveat="15 chairs + macron long vowels; k/ng kept where Tahitian "
             "parted. Rongorongo glyphs print CAN'T (undeciphered, "
             "ROSTER) -- this arm sounds the spoken tongue's chairs, "
             "never Barthel catalogue numbers. Lexeme exhibit only: "
             "composition NOT-SEATED.",
      chairs=vowels() + [
        ("p", "C", "voiceless bilabial stop: place C mid"),
        ("t", "D", "voiceless alveolar stop: place D mid"),
        ("k", "F", "voiceless velar stop, kept seat: place F mid"),
        ("'", "G", "glottal stop: place G beside k, both dorsals seated"),
        ("v", "^C,", "voiced labiodental fricative: sharpened C low"),
        ("h", "^G", "glottal fricative: sharpened G"),
        ("r", "b", "tap rhotic: liquid class B high"),
        ("m", "A,", "bilabial nasal: class A low"),
        ("n", "A", "alveolar nasal: class A mid"),
        ("g", "a", "velar nasal /ng/ in g dress, kept seat: class A high"),
      ]),
]

TEMPLATE = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
{mod_upper}_NATIVE_ARM.PY -- phonology-native ABC arm for {tongue}.
MECHANISM: SPEC below (chair -> ABC token, reasoning inline per chair)
seated on native_arm_engine axes: place -> pitch class, manner ->
register/accidental, vowel -> sub-anchor band, length -> duration.
DOCTRINE: ORDER mod7 / VALUE Agrippa parted from this tongue (foreign
bank, chairs dropped/folded); this arm is dug from its own phonology.
Source seat: {source}.
Caveat of record: {caveat}
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism -- Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Inputs: UTF-8 {tongue} text. Processes: longest-match chairs, ABC
encode, exact decode. Outputs: ABC 2.1, chairs, stats. Tolerances:
roundtrip exact; foreign counted, never sounded or vanished.
"""
from native_arm_engine import NativeArm

# MECHANISM: chair -> (ABC token, reasoning). DOCTRINE: every chair
# seated, every assignment reasoned; engine proves tokens unique.
SPEC = {{
{spec_lines}
}}

ARM = NativeArm({tongue!r}, {title!r}, SPEC, glottal={glottal!r})
SAMPLE = {sample!r}
encode, decode, tokenize, stats = ARM.encode, ARM.decode, ARM.tokenize, ARM.stats
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
'''


def main():
    for s in SPECS:
        lines = "\n".join(
            f"    {ch!r}: ({note!r}, {why!r})," for ch, note, why in s["chairs"])
        text = TEMPLATE.format(
            mod_upper=s["module"].upper(), tongue=s["tongue"],
            source=s["source"], caveat=s["caveat"], spec_lines=lines,
            title=s["title"], glottal=s["glottal"], sample=s["sample"])
        out = HERE / f"{s['module']}_native_arm.py"
        out.write_text(text, encoding="utf-8")
        print(out.name, len(s["chairs"]), "chairs")


if __name__ == "__main__":
    main()
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
