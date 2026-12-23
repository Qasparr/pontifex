#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  BUILD_FIXED_PLATES.PY — PLATE III CORRECTED + 8 WORKING PLATES
#  Tritonal Enclave fixes (Slice C), 2026-12-23.
#  "Method of Science, Aim of Religion."
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational • Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: Teacher's Edition frame (logo, title block,
#  Flagpole front/back, SP-ARR-001 v1.2, four-element seat,
#  resolving footer) in Lex Stellarrvm Familia v4 faces.
#  Plate III field is the register itself: cell (row,col) =
#  index row*128+col coloured by index_to_colovr, solid cells,
#  no gridlines — crop FIELD_BOX and count: exactly 8192.
#  The 8 working plates carry their sealed seats (read plate by
#  plate) with correction/tier seats printed, never vanished.
#
#  DOCTRINE: sealed Plate III was a hue cycle, 2,878 colours
#  (FAILS, Slice A row 23); house redo Plate III was likewise a
#  constructed pattern, marked as such. This plate supersedes
#  both house-side; sealed plate stands as issued, untouched.
#
#  FOUR-ELEMENT: Inputs register formula + sealed plate seats.
#  Processes PIL redraw, Lex v4. Outputs 9 plates 2400x3000 +
#  raw 128x64 plate + Arsenal house JSON + audit-fixes.json.
#  Tolerances: field colours exact; titles/seats exact, tiered.
# ═══════════════════════════════════════════════════════════════════
import hashlib
import json
import os
import sys
import zipfile

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FIXES = os.path.dirname(HERE)
sys.path.insert(0, FIXES)
from fixes_house.register_plate import (index_to_colovr,  # noqa: E402
                                        plate_render_128x64,
                                        register_audit)

FONTDIR = "/tmp/lexv4/fonts"
if not os.path.isdir(FONTDIR):
    with zipfile.ZipFile(os.path.expanduser(
            "~/workspace/your_files/Lex-Stellarrvm-Familia-v4.zip")) as z:
        z.extractall("/tmp/lexv4")

W, H = 2400, 3000
OBS, GOLD, PURP, GRN, CREAM, MUT, PANEL, RED, BLUE = (
    (7, 5, 16), (212, 175, 55), (150, 120, 255), (46, 230, 168),
    (245, 240, 225), (185, 180, 200), (18, 14, 34),
    (240, 100, 100), (90, 160, 255))
DATE = ("XXIII day of December, dies mercurii, Sol in 1° 52' Capricorn, "
        "Luna in 26° 50' Gemini, Anno V:xii e.n. (2026 e.v.)")
FLAG = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
        "All Rights Reserved, Without Prejudice. Right of claim hereby "
        "reserved and coined under the authority of the Living Man.")
ARR = ["All Rights Reserved without Prejudice.",
       "Under the Authority of the Living Man, standing in his Reservation."]
# MECHANISM: the measurable seat. Crop this box, count colours = 8192.
FIELD_BOX = (240, 980, 240 + 128 * 15, 980 + 64 * 17)  # x0,y0,x1,y1


def F(name, size):
    return ImageFont.truetype(f"{FONTDIR}/LexStellarrvm-{name}.ttf", size)


def fit(d, text, name, size, maxw):
    while size > 18 and d.textlength(text, font=F(name, size)) > maxw:
        size -= 2
    return F(name, size)


def C(d, y, text, name="Sans", size=40, fill=CREAM, maxw=2100):
    d.text((W / 2, y), text, font=fit(d, text, name, size, maxw),
           fill=fill, anchor="ma")
    return y + size + 14


def wrap(d, text, name, size, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if d.textlength((cur + " " + w).strip(),
                        font=F(name, size)) > maxw and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def base(label, title, sub, subject):
    img = Image.new("RGB", (W, H), OBS)
    d = ImageDraw.Draw(img)
    d.rectangle([55, 55, W - 55, H - 55], outline=GOLD, width=5)
    d.rectangle([85, 85, W - 85, H - 85], outline=(120, 95, 30), width=2)
    logo = Image.open(os.path.expanduser(
        "~/workspace/templates/doctrine-logo.png")).convert("RGB") \
        .resize((250, 250))
    mask = Image.new("L", (250, 250), 0)
    ImageDraw.Draw(mask).ellipse([8, 8, 242, 242], fill=255)
    img.paste(logo, (W // 2 - 125, 95), mask)
    d.ellipse([W // 2 - 125, 95, W // 2 + 125, 345], outline=GOLD, width=4)
    y = 360
    y = C(d, y, label, "Sans", 42, PURP)
    y = C(d, y, title, "SerifBold", 88, GOLD)
    y = C(d, y, sub, "Sans", 44, GRN)
    y = C(d, y, f"A Scientific Illuminist treatment of {subject}",
          "Oblique", 38, CREAM)
    y = C(d, y, "Authorship attributed exclusively to Johnathan 'Qasparr' "
                "Monroe (Greek, -ARR, All Rights Reserved, Without "
                "Prejudice)", "Serif", 33, MUT, 2180)
    y = C(d, y, DATE, "Serif", 31, MUT, 2180)
    y = C(d, y, "Classification: Enterprise • Educational • Research & "
                "Development  ·  Method of Science, Aim of Religion",
          "Sans", 32, MUT, 2180)
    for ln in wrap(d, FLAG, "Serif", 30, 2050):
        y = C(d, y, ln, "Serif", 30, (220, 195, 120))
    d.line([300, y + 4, W - 300, y + 4], fill=GOLD, width=3)
    return img, d, y + 24


def foot(d, n, total, correction, ipot):
    y = 2410
    d.rounded_rectangle([180, y, W - 180, y + 190], radius=24,
                        fill=PANEL, outline=PURP, width=3)
    yy = y + 18
    for ln in wrap(d, "CORRECTION / TIER SEAT — " + correction,
                   "Sans", 31, 1950)[:3]:
        yy = C(d, yy, ln, "Sans", 31, CREAM, 1980)
    C(d, yy, ipot, "Sans", 29, GRN, 1980)
    y = 2630
    for ln in ARR:
        y = C(d, y, ln, "SerifBold", 36, GOLD)
    for ln in wrap(d, FLAG, "Serif", 27, 2050):
        y = C(d, y, ln, "Serif", 27, MUT)
    y = C(d, y, "93 — Live, Love, and let Love, Live.", "SerifBold", 36, PURP)
    C(d, H - 125, f"— {n} of {total} — | All Rights Reserved, Without "
                  "Prejudice | Flagpole of Claim and Coinage reserved",
      "Sans", 29, MUT)


IPOT = ("Inputs: sealed seat · Processes: house redraw, Lex v4 · "
        "Outputs: this plate · Tolerances: seats exact, claims tiered")


def rows_plate(fname, n, total, title, sub, subject, rows, correction):
    """Generic working plate: sealed seats as rows, tier printed."""
    img, d, top = base(f"WORKING PLATE {n} OF {total} · MAGVS TEACHER'S "
                       "REVISION — HOUSE FIXES", title, sub, subject)
    y = max(top + 10, 900)
    cols = [GOLD, PURP, GRN, BLUE, RED]
    rh = min(270, (2380 - y) // max(1, len(rows)))
    for i, (head, body) in enumerate(rows):
        d.rounded_rectangle([220, y, W - 220, y + rh - 18], radius=22,
                            fill=PANEL, outline=cols[i % len(cols)], width=4)
        d.text((270, y + 16), head, font=fit(d, head, "Sans", 42, 1850),
               fill=CREAM)
        d.text((270, y + rh - 62), body,
               font=fit(d, body, "Sans", 34, 1850), fill=MUT)
        y += rh
    foot(d, n, total, correction, IPOT)
    img.save(os.path.join(HERE, fname))
    return fname


def plate_iii():
    img, d, top = base("PLATE III · MAGVS · TEACHER'S REVISION — CORRECTED",
                       "8192 CODONS", "COLOVRS · 128 × 64 · THE REGISTER ITSELF",
                       "the 8192 register, rendered from its own rule")
    x0, y0, x1, y1 = FIELD_BOX
    cw, ch = (x1 - x0) // 128, (y1 - y0) // 64
    # MECHANISM: solid contiguous cells, no gridlines, no hue cycle.
    for row in range(64):
        for col in range(128):
            d.rectangle([x0 + col * cw, y0 + row * ch,
                         x0 + (col + 1) * cw - 1, y0 + (row + 1) * ch - 1],
                        fill=index_to_colovr(row * 128 + col))
    d.rectangle([x0 - 6, y0 - 6, x1 + 5, y1 + 5], outline=GOLD, width=5)
    y = y1 + 40
    y = C(d, y, "index = row × 128 + col · R4|G5|B4 = index13 · "
                "R8=R4×17, G8=round(G5×255/31), B8=B4×17", "Sans", 38, CREAM)
    y = C(d, y, "top-left #000000 (0) · bottom-right #FFFFFF (8191) · "
                "field colours counted: 8192 exact", "Sans", 38, GRN)
    y = C(d, y, "8192 = 2¹³ · codon : colovr : value, assigned in order",
          "SerifBold", 44, GOLD)
    foot(d, 3, 7, "Sealed Plate III FAILS as register (hue cycle, 2,878 "
                  "colours); house redo pattern likewise superseded. This "
                  "field IS the register: crop and count 8192.",
         "Inputs: register formula · Processes: cell=index colour · "
         "Outputs: plate + raw 128×64 · Tolerances: zero, enumerated")
    path = os.path.join(HERE, "PLATE-III-8192-CODONS-CORRECTED.png")
    img.save(path)
    return path


WORKING = [
    ("WORKING-1-27-HEXAGRAM-TRIFOLD.png", "27 TRIUNE HEXAGRAM",
     "8192 TRIFOLD · 3 PANELS · 9 TONES EACH", "the 27 hexagram trifold",
     [("I MARS · II CENTRE · III PALLOR",
       "432/611/864 · 648/916/1296 · 972/1375/1944 roots, fifths, octaves"),
      ("27 instances · 15 distinct pitches",
       "seams are fold overlaps; fold incidence 15×27, col sums all 1"),
      ("Archive 576 bit · Performance 192 bit",
       "9×64 archive; 3×64 packed panels, quantized shorthand"),
      ("27 bins × 303 = 8181 · remainder 11",
       "anchor remainder cells; 3⁶=729=27², form value 588"),
      ("LIMITS, SIGNED",
       "one hexagram realized, not all 729; names correspondence tier")],
     "Arithmetic VERIFIED (Slice A row 15); Mars/Pallor names HELD "
     "correspondence. No audio seat claimed; ear gate founder's."),
    ("WORKING-2-ENCLAVE-7-4-STACK.png", "ENCLAVE STACK REDRAWN",
     "LINUX 7.4 · AOSP 17 QPR2 · NDK r30 LTS", "the Enclave 7.4 stack",
     [("BLEATS OS · SCALAR VECTOR MATRIX", "NDK r30 arm64-v8a API 37 · r31 beta lane"),
      ("ENCLAVE AIDL HAL SERVICE", "AOSP Soong · SELinux · VINTF · SDK 37.2"),
      ("FORWARD-PORTED 1330 DRIVERS", "Tier 0 boot · Tier 1 daily · Tier 2 accelerators"),
      ("LINUX 7.4 MAINLINE KERNEL", "Binder · Binderfs · DMA-BUF heaps · Enclave built in"),
      ("s5e8535 · a14x SILICON", "boot, modem, TEE firmware stay vendor signed"),
      ("No 5.15 module loads on 7.4", "every driver ported or replaced — design seat")],
     "Pins VERIFIED current; stack DESCRIBED, not built. Binder symbol "
     "NOT-SEATED for 7.4 (no local 7.4 tree). Chamber ≠ founder handset."),
    ("WORKING-3-ENN-TRIUNE-FLOW.png", "ENN TRITONAL TRIUNE FLOW",
     "9 TONES · 3 FRAMES · 3 TONES EACH", "the Enn triune flow",
     [("432 · 611 · 864 Hz", "I Root frame; cube (3,6,3) (5,0,6) (7,1,6) q0"),
      ("648 · 916 · 1296 Hz", "II Crossing frame, fifths above Root"),
      ("972 · 1375 · 1944 Hz", "III Return frame; diagonal anchors 1·5·9"),
      ("Flow192 archive · Packed64 0x806209C0B744A194",
       "3×64 frames seed13+intensity8; 1+9×7 packed shorthand"),
      ("LIMITS, SIGNED", "Packed64 quantized: no seed, no intensity; Flow is archive")],
     "Arithmetic VERIFIED (Slice A row 14). 432 Engine seat 6B; no render "
     "or ear verdict seated by this plate."),
    ("WORKING-4-EXYNOS1330-DRIVER-MATRIX.png", "EXYNOS 1330 DRIVER MATRIX",
     "s5e8535 · a14x · PATHS A / B / C", "the Exynos 1330 driver matrix",
     [("Boot, Knox, TEE, modem — KEEP VENDOR", "official signed packages; Enclave reads state"),
      ("Kernel 5.15 GKI — UPDATE AUDIT", "module ABI must match exact build"),
      ("SoC clock/UFS/display/audio — KEEP + AUDIT", "re-verify every firmware base"),
      ("Mali-G68 GPU — UPDATE AS PAIR", "kernel + userspace blobs version-locked"),
      ("Audio / display HALs — ADAPTER UPDATE", "Resonantia above HAL, 48 kHz; Colovr above composer"),
      ("Camera/sensors/radio — KEEP BLOBS", "shims only when framework API moves"),
      ("Enclave misc driver — NEW, PATH B", "manifest ioctl, register, measured log"),
      ("Enclave AIDL HAL — NEW", "SELinux policy, VINTF entry; Bleats OS service in userspace")],
     "Matrix DESCRIBED; boundary VERIFIED. Path A only touches locked "
     "SM-S166V (userspace); B/C need unlocked test unit. Knox unspent."),
    ("WORKING-5-KON77-INTEGRATION.png", "KON77 INTEGRATION",
     "BTRUFS · TOR · $QIRA · ON LINUX 7.4", "Kon77 integration",
     [("KON 77 — KY ENCLAVE SEAL", "identity and seal layer, L1 pVM seat"),
      ("BTRUFS", "Btrfs on UFS + house pool; @qira-ledger @snapshots @pool @telemetry"),
      ("TOR", "native arm64 daemon seat; SOCKS5 9050 · onion node sync"),
      ("$QIRA 49M cap", "pool accounting seat; real value GATED, see tier seat"),
      ("Snapshot before OTA / driver / ledger seal",
       "dry-run planner built house-side; execution on device NOT-SEATED")],
     "$QIRA fees/settlement FAIL house law as seated: $0 doctrine + "
     "licensed gate. BTRVFS respelling founder pen. Daemons DESCRIBED."),
    ("WORKING-6-SCALAR-VECTOR-MATRIX.png", "SCALAR VECTOR MATRIX",
     "64-BIT TRIFOLD · 3×3×3 TENSOR", "the scalar-vector-matrix enclave",
     [("SCALAR", "seed13 + intensity8 = 21-bit slot"),
      ("VECTOR", "anchor + Root/Crossing/Return = 64-bit word"),
      ("MATRIX", "Enn panel 3×3 · archive 192 bit · packed 64 bit"),
      ("TRIFOLD TENSOR", "3 panels · 27 scalars · archive 576 bit"),
      ("T[p,f,s] = 432 × (3/2)^(p+f) × √2^s", "exact pitch matrix rank 1, outer product"),
      ("LIMITS, SIGNED", "rank-1 redundancy by design; mod 8192 ring, not field")],
     "VERIFIED arithmetic, PARTED determinant dress (small only "
     "relatively, Slice A row 16). Operators seat, not new data."),
    ("WORKING-7-8192-ON-11CUBED.png", "TRITONAL ENCLAVE 8192",
     "ON 11³ · ANCHORAGE ON THE 13TH", "8192 on the 11³ cube",
     [("1 SEED → 12 FOLDS 4096 → 13TH ANCHOR 8192 → 1331 CELLS",
       "4096 = 3×1331 + 103; 103 cells take a 4th stratum"),
      ("Address tuple (anchor13, stratum q, x, y, z)",
       "index = anchor×4096 + q×1331 + cell; cell=x×121+y×11+z"),
      ("432 → A0 q0 (3,6,3) · 611 → (5,0,6) · 864 → (7,1,6)",
       "signed −5..+5; centre (5,5,5) cell 665"),
      ("LIMITS, SIGNED", "cell alone many-to-one; cells 0..102 hold 8, others 6")],
     "'11³ folded twelve times' FAILS arithmetic (12×1331≠8192); true "
     "form printed. Reflect/rotate partial at q=3 remainder, named."),
    ("WORKING-8-TRINITY-TRIDECIM-64.png", "TRITONAL TRINITY TRIDECIM",
     "64-BIT NATIVE WORD · 13-BIT SEED PER TONE", "the trinity tridecim word",
     [("1 anchor + 21 + 21 + 21 = 64", "bit 63 anchor; slots 62-42 · 41-21 · 20-0"),
      ("432 ROOT · 611 TRITONE · 864 OCTAVE", "432×√2=610.94 log midpoint, octave doubled"),
      ("Example 0x86C3FC4C780360FF", "bases32 + RGBA16 readings recompute exact"),
      ("Trinity of readings, same bits", "TONE slots · CODON 32 bases · COLOVR RGBA16"),
      ("LIMITS, SIGNED", "width ≠ entropy; arithmetic BUILT, correspondence HELD")],
     "VERIFIED (Slice A row 13). 6-base register 'codon' ≠ house triplet "
     "codon; AUG mapping converges exact (U00 C01 A10 G11)."),
]


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    made = [plate_iii()]
    raw = os.path.join(HERE, "8192_Codons_Colovrs_Plate_128x64.png")
    plate_render_128x64(raw)
    made.append(raw)
    for i, (fname, title, sub, subject, rows, corr) in enumerate(WORKING, 1):
        made.append(os.path.join(
            HERE, rows_plate(fname, i, 8, title, sub, subject, rows, corr)))
    # Arsenal house JSON: sealed FAIL preserved, house seats corrected.
    house_csv = os.path.expanduser(
        "~/workspace/pontifex/research/tritonal-enclave-verification-"
        "2026-12-23/house/generated/8192_register_house.csv")
    arsenal = {
        "name": "8192 Codons Colovrs Register",
        "house_name": "Tridecim Codon Colovr Register 8192",
        "version": "1.1-house-fix",
        "status": "BUILT arithmetic / HELD correspondence",
        "binding": "EE-ARR-FR 1.2 (Source-Available, NOT Open-Source)",
        "invocation": ARR,
        "functions": ["index_to_codon", "codon_to_index",
                      "index_to_colovr", "colovr_to_index",
                      "index_to_256bit", "plate_render_128x64",
                      "register_audit"],
        "functions_seat": "fixes/fixes_house/register_plate.py, tested",
        "files": {
            "8192_register_house.csv": {
                "bytes": os.path.getsize(house_csv),
                "sha256": sha256(house_csv),
                "seat": "house register regenerated by formula"},
            "8192_Codons_Colovrs_Plate_128x64.png": {
                "bytes": os.path.getsize(raw), "sha256": sha256(raw),
                "seat": "house-generated raw register field, 128x64, "
                        "8192 colours counted"},
            "PLATE-III-8192-CODONS-CORRECTED.png": {
                "bytes": os.path.getsize(made[0]), "sha256": sha256(made[0]),
                "field_box": FIELD_BOX,
                "seat": "Teacher plate; crop field_box, count 8192"},
        },
        "dispositions": [
            {"seat": "sealed Arsenal plate reference",
             "sealed": "8192_Codons_Colovrs_Plate_128x64.png 4016 B "
                       "sha256 d4c07ba990ee0546a43a526e2d9f7500c1e0a2d004"
                       "d4b7e99bbfe173aa143827 — file absent, hash matches "
                       "nothing in sealed set",
             "verdict": "FAILS, preserved marked; house plate above is a "
                        "new seat and does not retroactively verify it"},
            {"seat": "sealed Plate III",
             "sealed": "hue-cycle field, 2878 colours",
             "verdict": "FAILS as register; corrected plate seated"},
            {"seat": "sealed register CSV reference",
             "sealed": "2225705 B sha256 ae1604f5... (verified in set)",
             "verdict": "sealed CSV stands; house CSV is its own seat"}],
    }
    with open(os.path.join(HERE, "House_Arsenal_8192_Codons_Colovrs_"
                                 "Entry.house.json"), "w") as fh:
        json.dump(arsenal, fh, indent=2)
    audit = {"register": register_audit(), "field_box": FIELD_BOX,
             "plates": {os.path.basename(p): {
                 "bytes": os.path.getsize(p), "sha256": sha256(p)}
                 for p in made}}
    with open(os.path.join(FIXES, "audit-fixes.json"), "w") as fh:
        json.dump(audit, fh, indent=2, default=str)
    for p in made:
        print(os.path.basename(p), os.path.getsize(p), sha256(p)[:16])


if __name__ == "__main__":
    main()

# Colophon: house fixes 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
