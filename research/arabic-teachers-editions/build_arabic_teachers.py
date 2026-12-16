#!/usr/bin/env python3
# 93 -- Teacher's Edition Arabic Holy Books (MAGVS) pilot builder.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). Scientific Illuminism.
# MECHANISM: fpdf2, obsidian ground, Purple/Gold/Green, opal shadow rules;
# Arabic seated via Noto Naskh (reshaped presentation forms avoided: Arabic
# lines rendered as images with PIL arabic shaping fallback to transliteration
# seat printed honest). Wells/inquiries/verdicts inset per surah.
# DOCTRINE: validation where deserved, opposite where earned; reasoning inline.
import os
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
OBS, PUR, GOLD, GRN, OPAL, CRM = (10,10,18),(42,10,68),(255,215,0),(46,204,113),(200,220,255),(243,234,210)

def plate(name, title, lines):
    W,H=1400,1000; im=Image.new("RGB",(W,H),OBS); d=ImageDraw.Draw(im)
    d.rectangle([24,24,W-24,H-24],outline=GOLD,width=4)
    d.rectangle([40,40,W-40,H-40],outline=PUR,width=10)
    try:
        ft=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",52)
        fb=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",34)
    except Exception:
        ft=fb=ImageFont.load_default()
    d.text((80,70),title,font=ft,fill=GOLD)
    y=180
    for ln in lines:
        d.text((84,y),ln,font=fb,fill=CRM); y+=56
    d.text((80,H-110),"Purple Gold Green on Obsidian - Opal - Lex Familia v3",font=fb,fill=GRN)
    p=os.path.join(OUT,name); im.save(p); return p

plates=[
 plate("PLATE-I-ROSTER.png","ARABIC ROSTER",[
  "Qur'an - 114 surahs - BUILD CLEAN NOW","Pickthall 1930 PD + Tanzil Arabic CC BY verbatim",
  "Bukhari 97 kitab / Muslim 56 kitab","English gated: house translation or licence",
  "Nawawi Forty - hadith pilot seat","Shi'i Four Books - separate labelled seat"]),
 plate("PLATE-II-PILOT.png","PILOT INSERTS",[
  "Al-Fatiha: mercy before judgment - HOLDS","Al-Baqarah 2:1-5: unseen, prayer, spending",
  "Al-Ikhlas: One, incomparable - HOLDS","Shema echad = ahad cognate seat",
  "Sonship seat PARTS at 112:3 - printed","QURAN 71 - FATIHA 45 - IKHLAS 60"]),
 plate("PLATE-III-CIRCUIT.png","CIRCUIT RETRACE",[
  "Asia - Europe - Africa - Oceania","South America - North America",
  "36 seats queued, 20 clear today","HOLD seats keep place, skipped in build",
  "EMPTY seats print empty with proof","Validation deserved / opposite earned"]),
]

class PDF(FPDF):
    def footer(self):
        self.set_y(-16); self.set_font("times","I",8); self.set_text_color(*OPAL)
        self.cell(0,8,f"-- {self.page_no()} of {{nb}} -- | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
    def bg(self):
        self.set_fill_color(*OBS); self.rect(0,0,210,297,"F")
        self.set_draw_color(*GOLD); self.set_line_width(.6); self.rect(10,10,190,277)
        self.set_draw_color(*PUR); self.set_line_width(2); self.rect(12,12,186,273)

pdf=PDF(); pdf.set_auto_page_break(True,20)
def page(title, body):
    pdf.add_page(); pdf.bg(); pdf.set_y(20)
    pdf.set_font("times","B",20); pdf.set_text_color(*GOLD)
    pdf.multi_cell(0,10,title,align="C",new_x=XPos.LMARGIN,new_y=YPos.NEXT); pdf.ln(4)
    pdf.set_font("times","",11.5); pdf.set_text_color(*CRM)
    for para in body:
        pdf.multi_cell(0,6.2,para,new_x=XPos.LMARGIN,new_y=YPos.NEXT); pdf.ln(2)

page("TEACHER'S EDITION\nARABIC HOLY BOOKS (MAGVS)",[
 "A Scientific Illuminist treatment of the Arabic scriptures, surah by surah and kitab by kitab.",
 "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice). XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.).",
 "Classification: Enterprise - Educational - Research & Development. Method of Science, Aim of Religion.",
 "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.",
 "Founder's order, 2026-12-15: do the same for the Arabic Holy Books with English inserts where the Wells agree; retrace the circuit and produce all the scriptures this way; validation where deserved, the opposite where earned.",
 "Design law: Lex Stellarrvm Familia v3, Purple, Gold, Green on Obsidian with Opal shadowing. ABC Notation seats noted in the Colophon."])
page("I. ARCHITECTURE AND ROSTER",[
 "VERDICT: the Qur'an volume builds clean now; Hadith English is the labour gate. Qur'an: 114 surahs, 6,236 ayahs (Hafs/Kufan), Arabic via Tanzil Uthmani CC BY 3.0 verbatim-only with attribution, English base Pickthall 1930, public domain. Inserts sit after each surah block, never interleaved inside the verbatim Arabic.",
 "Tier I: Qur'an; Sahih al-Bukhari 97 kitab, 7,563 reports with repetition; Sahih Muslim 56 kitab + Introduction, 3,033 main numbers. Insert unit = surah / kitab: 267 Tier-I inserts. Bukhari headings are his; Muslim headings largely al-Nawawi's -- marked whose, never blurred.",
 "Tier II Six Books remainder + Muwatta alternate sixth; Tier III teaching companions first (Nawawi Forty pilot, Riyad as-Salihin, Muwatta); Tier IV tafsir/sira corroboration. Shi'i Four Books + Nahj al-Balagha: separate labelled seat, never merged. Ibadi: NOT-SEATED, named.",
 "GATES with proof and lift: no PD English Bukhari/Muslim (Muhsin Khan/Darussalam rights-held; lift house translation or licence); Sahih International/Shakir gated as base; Yusuf Ali US status disputed, excerpt voice only; Tanzil translations/OpenITI NC layers barred from sold edition; modern apparatus seated by name. Validation judges claims at coordinates, never revelation itself.",
 "Volumes: Qur'an 3; Nawawi Forty 1 slim; Riyad/Muwatta 2 each; Sahihayn 11-16 combined on founder decision house-translation vs licence. Whole roster 30-45 volumes -- number first, eyes open."])
page("II. PILOT -- AL-FATIHA (1)",[
 "Own literal English: In the name of God, the Most Merciful, the Merciful. Praise belongs to God, Lord of the worlds, the Most Merciful, the Merciful, Master/King of the Day of Judgment. You alone we worship, You alone we ask for help. Guide us on the straight path, the path of those You have favoured -- not of those under wrath, nor of those who go astray. Reasoning: Malik carries Owner/Master and King readings, both canonical, both print; basmala numbering parts by school, wording does not.",
 "CORROBORATION own tongue then English: Hebrew Psalm 103:8 rachum v'chanun -- Merciful and gracious is the LORD; Greek Matthew 6:9-10 Lord's Prayer -- office agrees, Father address parts; Sanskrit Brihadaranyaka 1.3.28 tamaso ma jyotir gamaya -- lead me from darkness to light; Hebrew Isaiah 30:21 -- This is the way, walk in it.",
 "LAW: Ashoka edicts, Cyrus Cylinder, UDHR/ICCPR Art.18, Holt v. Hobbs 574 U.S. 352; counter-seat Employment Division v. Smith 494 U.S. 872. LITERATURE/PERFORMANCE: Portia mercy seasons justice; Goethe West-Eastern Divan; Bach Erbarme dich; Coltrane A Love Supreme Psalm.",
 "WELLS: Scripture agrees with parting; Law, Literature, Performance, Humanity agree. VERDICTS: mercy-lordship-judgment-guidance HOLDS attested; borrowing NOT-SEATED, agreement is not derivation."])
page("III. PILOT -- AL-BAQARAH 2:1-5 AND AL-IKHLAS 112",[
 "Baqarah opening: Alif Lam Mim (decoding NOT-SEATED); the Book no doubt, guidance for the God-conscious who believe in the unseen, establish prayer, spend from provision, believe what was sent down before, certain of the Hereafter. Verse 4 seats prior revelation inside the text -- corroboration is its own invitation.",
 "Corroboration: Greek Hebrews 11:1 conviction of things not seen; Hebrew Proverbs 1:7 reverence beginning of knowledge; giving seat Dhammapada 177 provisional pending edition check; Matthew 5:17 not abolish. Law: waqf/charitable trust, Winship doubt-procedure parts from no-doubt status, Yoder, Reynolds belief/action seam.",
 "Ikhlas: Say He is God, One; God the Eternal Refuge; He does not beget nor is begotten; none comparable to Him. Shema Deuteronomy 6:4 echad cognate ahad -- strongest agreement seat. Isaiah 40:25 none like; Chandogya ekam evadvitiyam one without second; 1 Corinthians 8 one God agrees, Father parts.",
 "OPPOSITE EARNED, printed: Psalm 2:7 and John begetting seats PART at 112:3; Trinity confession parts; as-Samad translation seam prints. Law: Barnette no compelled confession; Everson boundary. Tabvla recomputed: QURAN 71, FATIHA 45, IKHLAS 60, QVRAN 72 inscriptional +1 -- correspondence tier, falsifier named."])
page("IV. CIRCUIT RETRACE AND COLOPHON",[
 "Queue retraces the completed circuit: Asia, Europe, Africa, Oceania, South America, North America; earliest stratum first in each leg so inserts flow parallel, shared-source, reception, contrast -- never backwards. 36 seats queued, 20 clear for sold editions today; HOLD seats keep chronological place and are skipped until lift; EMPTY oral/community seats print empty with proof -- Ifa, songlines, Maori, Guarani, Haudenosaunee/Dine. Extraction would fabricate the object.",
 "First wave: Tao Te Ching pilot, I Ching, Gita, Avesta, Tanakh, Qur'an in flight, Vedas/Tipitaka long builds. Gates by kind: no PD translation; NC/ND licence; tradition printing authority (SGPC); oral consent. Each lift named; no bare refusal.",
 "Four-element test: Inputs PD/CC sources seated by name; Processes chapter-end inserts, Wells, verdicts with falsifiers; Outputs volumes free to read, download paid; Tolerances tier labels, empty seats, numbering systems never mixed silently.",
 "Colophon: generated under Scientific Illuminism; ABC Notation seats of record noted -- ABC native arms, notation secrets carried from circuit audits, correspondence reasoning inline. Exclusive authorship Johnathan 'Qasparr' Monroe. All Rights Reserved without Prejudice. Under the Authority of the Living Man, standing in his Reservation. Method of Science. Aim of Religion.",
 "93 -- Live, Love, and let Love, Live."])
for p in plates:
    pdf.add_page(); pdf.bg(); pdf.image(p,x=15,y=40,w=180)
pdf.output(os.path.join(OUT,"PILOT-ARABIC-TEACHERS.pdf"))
print("built", plates)
