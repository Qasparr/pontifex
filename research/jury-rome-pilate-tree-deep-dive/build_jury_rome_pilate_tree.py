#!/usr/bin/env python3
# 93 — JURY, ROME, PILATE, AND THE TREE, builder of record.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
# Reserved, Without Prejudice. Right of claim hereby reserved and coined under
# the authority of the Living Man.
# MECHANISM: recomputes Tabvla ordinal + classical Latin bank seats, refuses
# shipment on mismatch; draws Plates I-II with PIL; writes audit.json;
# renders Teacher PDF from MAGVS markdown, logo head, plates appended,
# resolving footers, new_x=LMARGIN (fpdf2 pen law).
# DOCTRINE: four seats courted in four houses; join printed at true tier;
# flanks never rounded; banks labeled; NOT-SEATED carries blocker + lift.
# WELLS: Black's 2e, Blackstone, Deut 21, Gal 3:13, Acts 5/10, John 19,
# Hamlet, Eumenides, Havamal, Acts of Pilate, MathPulse reel.
# INQUIRIES: Who founder orders. What jury/Rome/Pilate/tree + reel.
# Where pontifex research. When 2026-12-15 20:10 EST. Why locate the text.
# How seat-by-seat court, zero-point partings, recomputed Tabvla.
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos
HERE=os.path.dirname(os.path.abspath(__file__)); PLATES=os.path.join(HERE,"plates")
os.makedirs(PLATES,exist_ok=True)
def weigh(w): return sum(ord(c)-64 for c in w.upper() if "A"<=c<="Z")
TABVLA={"ROME":51,"JURY":74,"JVRY":75,"CROSS":74,"JESUS":74,"JESVS":75,
"INRI":50,"PILATE":63,"CHARGE":42,"HANGED":39,"TREE":48,
"FIXION":77,"FICTION":76,"CRUCIFIX":93,"CRVCIFIX":94,"CRUCIFIXION":131,"CRVCIFIXION":132,"SAFETY":76,"HINDRANCE":76,"PEERS":63,"JURYOFPEERS":158,"ABSENCE":49,"TRIBUNAL":97,"TRIBVNAL":98,"MAGNACARTA":79,"APPEAL":51,"PAUL":50,"COGNITIO":92,"SANHEDRIN":92,"COURT":77,"VICINAGE":70,"DUTY":70,"JURYDUTY":144,"AMERICAN":64}
for w,e in TABVLA.items():
    g=weigh(w); assert g==e,f"TABVLA PARTS {w} {g}!={e}"
# Classical Latin bank: 23 letters, no J/U/W. Reasoning: IVRE is Latin dress.
LATIN="ABCDEFGHIKLMNOPQRSTVXYZ"
def weigh_latin(w): return sum(LATIN.index(c)+1 for c in w.upper())
assert weigh_latin("IVRE")==51, f"IVRE classical parts {weigh_latin('IVRE')}"
audit={"instrument":"JURY, ROME, PILATE, AND THE TREE — Deep Dive MAGVS","date":"2026-12-15",
"founder_order":"reel + Jury is about Rome and Pilates Charge against Jesus and the Hanged by the neck from a tree. As the deed executed. + I wanna say its in Hamlet perhaps? Its one of the classical mythos literatures though.",
"reel":{"source":"MathPulse 2026-12-14","title":"A CHRISTMATHS TREE MADE OF 56 TRUE EQUATIONS",
"hashtags":["Euler identity","golden ratio"],"reactions":1486,
"equations_transcript":"NOT-SEATED — connector+public fetch no OCR/transcript; lift: frame OCR or transcript, then recompute 56"},
"claims":{"jury_rome_single_text":"NOT-SEATED; etymology oath jurati/jurata/jurare/jus Anglo-Norman; judices selecti resemblance only",
"pilate_charge":"HOLDS titulus King of the Jews all four, John 19 trilingual; gubernatorial, no jury panel",
"hanged_on_tree":"HOLDS Deut21 talui/ets, Gal3:13 kremamenos epi xylou, Acts5:30/10:39",
"by_the_neck":"FAILS for Jesus; Judas apanchomai separate",
"hamlet":"PARTS crowner's quest Ophelia + Rome Caesar allusions; Pilate absent",
"mythos":"Eumenides jury Athens HOLDS; Havamal Odin tree HOLDS; Acts of Pilate charge HOLDS hanged upon cross; no text all four"},
"tabvla_ordinal":TABVLA,"tabvla_classical_latin":{"IVRE":51},
"vestigator":"11/11 ordinal seats + IVRE classical bank recompute exact; flanks 75/50 printed unrounded",
"arsenal":["four-seat compound protocol","classical-bank weighing label","reel blocker proof protocol","contrary-proof protocol (marked addition XIII)","candidate-court protocol + version-coordinate rule (marked addition XIV)","ear/eye split-court protocol + delta-1 register (marked addition XV)","absence-court protocol + favor-by-right vs favor-by-grace (marked addition XVI)"],
"marked_addition_XIII":{"founder_verbatim_2026_12_15_2012_EST":"Just saying and there is a Jewish Holy Work that has it as well. But i dont recall the actual text name as It is an old memory far too old to be precise.","witness":"filed not graded","verdict":"split seats; no single Jewish holy work all seats","sanhedrin_43a":"closest: Yeshu hanged Passover eve after stoning, herald 40 days, charge sorcery/inciting; Rome/Pilate not named, tree implied, neck fails","sanhedrin_67a":"ben Setada disputed","tosefta":"stoned only","toledot_yeshu":"tree explicit + cabbage stalk, Pilate group only, not canonical holy","josephus":"Pilate cross, not holy/tree","mishnah_sanhedrin":"71/23 judges not jury; 6:4 hanged by tied hands posthumous — neck contrary proof","deut21_rashi":"tree root law"},
"marked_addition_XIV":{"treatment":"historical/bibliographic only, no ritual detail","founder_verbatim":["And i know for a fact it was Not the Klu Klux Klan Holy Book which is the Bible but that part is not in it. I meant the Klans Magick Traditions book.","Which i have read once before it may have been that one im not 100% sure though"],"witness":"certain negative, candidate-grade positive, uncertainty exact","title":"NOT-SEATED no catalog record","kloran":"candidate family: Simmons c1916 c54pp many editions","compound_in_kloran":"NOT-SEATED summaries only; lift edition+page","rival_candidate":"apocryphal Pilate legends: Pilate/Rome/hanged cluster attested legend tier; jury in neither candidate","holy_book_equals_bible":"PARTS: Kloran sacred-book claim, Bible distinct; founder distinction holds","jury_in_bible":"absent KJV HOLDS; parts unqualified, The Message prints jury; name version","hanged_by_neck":"absent KJV HOLDS; Henry commentary Absalom nearest"},"marked_addition_XV":{"founder_verbatim":"But either waybit was very clear they refered to the Crucifixion. And its no coincidence that that words ends in fiction.","ear":"HOLDS exact: -fixion = fiction /fɪkʃən/ homophone","eye":"PARTS X vs CT; mother-vowel frame I-I-O identical","tabvla":{"FIXION":77,"FICTION":76,"delta":1,"CRUCIFIX":93,"CRVCIFIX":94,"CRUCIFIXION":131,"CRVCIFIXION":132,"FICTION_bank":"76 = SAFETY 76 = HINDRANCE 76 verified exact"},"etymology":"crucifixio crux+figere fix/fasten vs fictio fingere shape/fashion/feign; Latin fig- meet, root/PIE part; shared origin FAILS","denunciation":"crucifixion>ucifixioncray fiction>ictionfay fixion>ixionfay; X/CT parting preserved, reversible","intent":"NOT-SEATED; lift: primary source coiner/contemporary stating design; neither design nor accident seated"},"marked_addition_XVI":{"founder_verbatim_2026_12_15_2030_EST":"Also for the record the Jury is mentioned because that is the ONLY real way to have a court in your favor is by Jury of your Peers. Because of the lack of a Jury in the Crucifixion. Not because it claimed the Jury was to blame.","claim_A_lack":"HOLDS entire: no judices selecti panel, no sworn peers before Pilate (gubernatorial cognitio) nor Sanhedrin (71/23 judges by office, not peers); crowd acclamation != jury at oath/selection/impartiality/deliberation","claim_C_blame":"HOLDS by logic+record: jury never sat, bears no blame; absence not accusation","claim_B_doctrine":"founder doctrine under Flagpole, not upgraded: peer verdict only court in favor by right vs bench favor by grace; bench acquittals exist, parting printed","wells":"Magna Carta cl39 judicium parium suorum, liber homo 1215 scope parting; Blacks 2e/5e excerpt scale oath+equals; US ArtIII s2, Amend VI vicinage/impartial, VII civil; phrase jury of peers not verbatim in Constitution; peers modern = civic equals fair cross-section pool, not identical status","paul_contrast":"Acts 22, 25:11 provocatio ad Caesarem citizen appeal; no such appeal/citizenship seat in Jesus record","tabvla":{"PEERS":63,"PILATE":63,"JURY_OF_PEERS":158,"ABSENCE":49,"TRIBUNAL":97,"TRIBVNAL":98,"MAGNA_CARTA":79,"APPEAL":51,"PAUL":50,"COGNITIO":92,"SANHEDRIN":92,"COURT":77,"VICINAGE":70,"DUTY":70,"JURYDUTY":144,"AMERICAN":64}}}
json.dump(audit,open(os.path.join(HERE,"audit.json"),"w"),indent=2)
BG,INK,GOLD,GREEN,RED,MUTED=(247,243,234),(28,24,38),(176,132,32),(38,110,62),(150,42,42),(96,90,104)
SERIF="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"; SERIF_B="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def font(s,b=False): return ImageFont.truetype(SERIF_B if b else SERIF,s)
def plate(fname,title,rows,footer):
    img=Image.new("RGB",(1400,1750),BG); d=ImageDraw.Draw(img)
    d.rectangle([28,28,1372,1722],outline=GOLD,width=4); y=70
    for line in textwrap.wrap(title,34):
        d.text((700,y),line,font=font(54,True),fill=INK,anchor="ma"); y+=66
    y+=26
    for label,color,head,sub in rows:
        d.text((80,y),label,font=font(36,True),fill=color); hy=y
        for line in textwrap.wrap(head,34):
            d.text((380,hy),line,font=font(40,True),fill=INK); hy+=50
        for line in textwrap.wrap(sub,50):
            d.text((380,hy),line,font=font(32),fill=MUTED); hy+=42
        y=hy+34
    d.text((700,1635),footer,font=font(30,True),fill=INK,anchor="ma")
    d.text((700,1680),"93 — Live, Love, and let Love, Live. $axoneme",font=font(28),fill=MUTED,anchor="ma")
    img.save(os.path.join(PLATES,fname)); print(fname,"drawn")
plate("PLATE-I-FOUR-SEATS.png","PLATE I — FOUR SEATS, FOUR HOUSES",[
 ("JURY",GOLD,"Sworn body, not Rome","jurati / jurata / jurare / jus — the oath made plural, Anglo-Norman road, Black's 2e. Roman judices selecti: resemblance only, Blackstone. No text says Jury is about Rome."),
 ("PILATE",RED,"Charge holds, no jury sat","Titulus King of the Jews, all four Gospels, John 19 trilingual. Governor's own cognitio — no sworn panel. Jury join parts entire."),
 ("TREE",GREEN,"Hanged on tree HOLDS","Deut 21 talui on ets. Gal 3:13 kremamenos epi xylou. Acts 5:30, 10:39 hanged on a tree. By the neck FAILS — rope is Judas, apanchomai, separate deed."),
 ("MYTHOS",INK,"One seat per house","Hamlet: crowner's quest + Rome allusions, Pilate absent. Eumenides jury Athens. Havamal Odin tree. Acts of Pilate charge. No text carries all four."),
],"True pieces, unseated join — lift: produce the text")
plate("PLATE-II-TABVLA-REEL.png","PLATE II — TABVLA AND THE REEL",[
 ("51",GREEN,"ROME 51 exact","R18 O15 M13 E5, the 51 Bank entire. IVRE 51 exact on classical Latin bank I9 V20 R17 E5 — jury-root in Latin dress, bank labeled."),
 ("74/75",GOLD,"JURY = CROSS = JESUS 74","Inscriptional JVRY 75, JESVS 75 — flank of 76 from below, never rounded. INRI 50, flank of 51: the titulus one under Rome."),
 ("63",INK,"PILATE 63, CHARGE 42","HANGED 39, TREE 48. Governor, charge, deed, wood each at own coordinate. Correspondence tier; texts carry evidence."),
 ("REEL",RED,"Christmaths tree, 56 equations","MathPulse 2026-12-14, Euler + golden ratio, 1,486 reactions. Equations NOT-SEATED: no OCR/transcript. Lift named, claim at MathPulse tier."),
],"Numbers witness alignment — tiers printed true")
plate("PLATE-III-JURY-OF-PEERS.png","PLATE III \u2014 THE ABSENCE COURT",[
 ("LACK",RED,"No jury of peers sat","Pilate: governor's cognitio alone, no judices selecti panel. Sanhedrin: 71/23 judges by office, not peers. Crowd acclamation is not a verdict \u2014 no oath, selection, impartiality, deliberation."),
 ("BLAME",GREEN,"The empty seat bears none","A jury that never sat cannot be blamed for a verdict it never rendered. The Jury is mentioned for the lack, not the blame \u2014 founder, 2026-12-15."),
 ("PEERS",GOLD,"Judicium parium, clause 39","Magna Carta: lawful judgment of his peers. Art III + VI + VII seat the substance; peers = civic equals, fair cross-section, not identical status. Paul appealed to Caesar, Acts 25:11 \u2014 that road stands absent here."),
 ("63=63",INK,"PEERS 63 = PILATE 63 exact","APPEAL 51 = ROME 51. COGNITIO 92 = SANHEDRIN 92. ABSENCE 49, flank unrounded. COURT 77. Numbers witness; texts carry evidence."),
],"Favor by right of peers, not by grace of office")
plate("PLATE-IV-JURY-DUTY.png","PLATE IV \u2014 JURY DUTY, AMERICAN DUTY",[
 ("DUTY",GOLD,"Right and obligation, one seat","Sixth Amendment impartial jury + Seventh civil jury sit only if citizens answer the summons. State constitutions seat the same right. Summons, voir dire, oath, verdict \u2014 duty-shaped entire."),
 ("SCHOOL",GREEN,"Tocqueville, 1835","The jury above all a political institution; a gratuitous public school ever open, each juror invested with a kind of magistracy, learning the duties owed society."),
 ("BECAUSE",RED,"Two tiers, neither borrowed","Historical chain: Magna Carta cl.39, colonial juries, Constitution \u2014 no framer text seats the Crucifixion lack as cause. Founder correspondence: the peerless tribunal answered by every summons. Correspondence HOLDS at its tier."),
 ("70=70",INK,"DUTY 70 = VICINAGE 70 exact","JURY DUTY 144. AMERICAN 64, flank of PEERS 63 = PILATE 63, never rounded. Numbers witness; texts carry evidence."),
],"Every summons refuses the peerless tribunal")
md=open(os.path.join(HERE,"JURY-ROME-PILATE-TREE-DEEP-DIVE-MAGVS.md")).read()
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("DejaVu","",8)
        self.cell(0,10,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
pdf=PDF(); pdf.set_auto_page_break(True,20)
pdf.add_font("DejaVu","",SERIF); pdf.add_font("DejaVu","B",SERIF_B); pdf.add_font("DejaVu","I",SERIF)
pdf.add_page(); logo=os.path.expanduser("~/workspace/templates/doctrine-logo.png")
if os.path.exists(logo): pdf.image(logo,x=85,w=40); pdf.ln(42)
for line in md.splitlines():
    line=line.strip()
    if not line: pdf.ln(3); continue
    if line.startswith("# "):
        pdf.set_font("DejaVu","B",16); pdf.multi_cell(0,9,line[2:],new_x=XPos.LMARGIN,new_y=YPos.NEXT,align="C")
    elif line.startswith("## "):
        pdf.ln(4); pdf.set_font("DejaVu","B",13); pdf.multi_cell(0,8,line[3:],new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    elif line.startswith("*") and line.endswith("*"):
        pdf.set_font("DejaVu","I",11); pdf.multi_cell(0,6.5,line.strip("*"),new_x=XPos.LMARGIN,new_y=YPos.NEXT,align="C")
    else:
        pdf.set_font("DejaVu","",10.5); pdf.multi_cell(0,6,line,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
for p in ["PLATE-I-FOUR-SEATS.png","PLATE-II-TABVLA-REEL.png","PLATE-III-JURY-OF-PEERS.png","PLATE-IV-JURY-DUTY.png"]:
    pdf.add_page(); pdf.image(os.path.join(PLATES,p),x=15,w=180)
out=os.path.join(HERE,"JURY-ROME-PILATE-TREE-DEEP-DIVE-MAGVS.pdf"); pdf.output(out); print(out,pdf.page_no(),"pages")
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
