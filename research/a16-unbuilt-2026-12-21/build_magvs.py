#!/usr/bin/env python3
# 93
# A16 UNBUILT — MAGVS Teacher's Edition builder (finisher, 2026-12-21)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause.
#
# MECHANISM: This builder embeds the finisher's audited summary of
# SLICE-A/B/C as data (read as text by the finisher, never imported
# or executed), recomputes every ordinal weighing in its own bank
# (PONTIFEX audit), renders Plate I with PIL, and typesets the
# Teacher's Edition PDF with fpdf2 in two passes so page footers
# resolve N of M. It runs no slice code, touches no device, and
# claims no test result it did not itself produce.
# DOCTRINE: counts first; reasoning rides with every assignment;
# dispositions marked, never vanished; a gate ships with reasoning,
# proof, and lift — or prints as a CLAIM.
import os
from fpdf import FPDF
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")

def ordinal(word):
    # MECHANISM: English ordinal bank, A=1..Z=26, letters only.
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

WEIGHINGS = {  # word: (claimed, reasoning)
    "KNOX": (64, "Slice A seat; correspondence tier"),
    "VAULT": (76, "joins built 76 Bank; Slice A/C"),
    "MOUTH": (77, "mouth-block seat; Slice A"),
    "FUSE": (51, "joins built 51 Bank; Slice A"),
    "EXYNOS": (102, "silicon seat; Slices A/C"),
    "GALAXY": (70, "device family; Slice A"),
    "ENCLAVE": (62, "house system; Slice A"),
    "ATTESTATION": (144, "144 = 12 squared; Slice A"),
    "KEYSTORE": (118, "L5 honest road; Slice A"),
    "TEEGRIS": (83, "closed secure OS; Slices A/C"),
    "QEMU": (56, "equals PROBE 56 exact; Slice B"),
    "PROBE": (56, "equals QEMU 56 exact; Slice B"),
    "KERNEL": (65, "7.3 seat; Slice B"),
    "NTSYNC": (95, "guest-proven seat; Slice B"),
    "HOST": (62, "iron seat; Slice B"),
    "AVD": (27, "27 = 3 cubed; Slice B"),
    "DRIVER": (76, "equals VAULT 76; Slice C"),
    "FIRMWARE": (93, "the Will's number exact; Slice C"),
    "KEYMINT": (97, "equals BENEFICIARY/CONTROL 97; Slice C"),
    "DIALPAD": (47, "Trinity seat; Slice C"),
    "FOCALTECH": (73, "touch flagship seat; Slice C"),
}
for w, (claimed, _r) in WEIGHINGS.items():
    got = ordinal(w)
    assert got == claimed, f"PONTIFEX FAIL {w}: {got} != {claimed}"
print(f"PONTIFEX weighings recomputed: {len(WEIGHINGS)}/{len(WEIGHINGS)} exact")

COUNTS = dict(slice_a_tests=31, slice_b_tests=8, slice_c_tests=23)
COUNTS["tests_total_claimed"] = sum(COUNTS.values())
assert COUNTS["tests_total_claimed"] == 62
print("Counts: tests claimed 31+8+23 = 62 (claimed by slices; "
      "finisher re-run gated, see Section VII)")

SECTIONS = [
 ("I. Counts First — the Whole Board",
  "Three slices, one device, one host. Slice A (Knox/Enclave enrollment): "
  "10 seats inventoried with path+hash, 7 can't-seats, 31 tests claimed green, "
  "6 modules built. Slice B (AVD/host/kernel): kernel 7.3-rc5 + NTSYNC built "
  "prior and TCG-booted in-slice, probe PASS in 1.376 s wall, EDK2 live to PXE, "
  "8 tests claimed green, 2 blockers standing (no /dev/kvm, no Android system "
  "image). Slice C (drivers/HAL/firmware): 19 driver seats (14 BUILT-IN-CHAMBER, "
  "2 UNBUILT, 1 NOT-STARTED, 1 CHARTERED, 1 CHARTERED+begun), 23 HAL names seated "
  "from the pinned VINTF manifest, 11 dialpad codes classified, 9 TEE layers, "
  "8 can'ts with proof+lift, 23 tests claimed green. Combined: 62 tests claimed "
  "(31+8+23), 20 can't-seats across slices (7+5+8), plus 8 Windows-11-ARM gates "
  "standing at SPEC. Tier: slice counts ATTESTED as reported in SLICE-A/B/C.md; "
  "finisher re-verification of the test batteries is gated (Section VII) and is "
  "not claimed here."),
 ("II. Slice A — Enrollment Without Root",
  "The identity validator refuses every seat that does not agree exactly "
  "(SM-S166V / a16x exact-token, the a16xm MediaTek trap parting / s5e8535 / "
  "Exynos 1330 / parseable user/release-keys fingerprint / ISO security patch), "
  "refuses private identifiers as inputs per the Line (public is public, private "
  "is private), and refuses 9 boundary operations by construction: root, unlock, "
  "fuse, root-key extraction, boot-chain bypass, private-key export, TA sideload, "
  "MediaTek-tree flash, security-stack disable — each with reasoning, proof, lift. "
  "The mouth plan is data, not action: 9 default BLOCK/UNDO pairs from the real "
  "25-row manifest (default 9 / review 6 / never 10), undo set proven equal to "
  "blocked set, never-touch refused exact and by prefix. Attestation records are "
  "validated verifier-side with challenge binding; chain verdict is explicitly "
  "NOT-SEATED in-module. The join verdict is ENROLLABLE-PLATFORM-ROAD with the "
  "Knox seat allowed to stand ACCOUNT-GATED, gate named. Reasoning: enrollment "
  "that cannot say no is not enrollment; every refusal here is the instrument "
  "working, not failing."),
 ("III. Slice B — the Boot That Needed No KVM",
  "STATUS remembered a frozen ladder; measurement parted from memory at named "
  "coordinates: qemu-system-aarch64 8.2.2 and cross-gcc 13.3.0 present, /dev/kvm "
  "still absent because this VM is itself a guest. The kernel Image "
  "(52,726,272 bytes, ARM64 magic at offset 56) and EDK2 firmware (2,097,152 "
  "bytes, _FVH at offset 4136) verified by hash; the Android system image is the "
  "one missing piece. The slice strengthened ladder step 2 past panic into a "
  "working probe: static aarch64 PID 1 exercising /dev/ntsync sem/event/mutex + "
  "WAIT_ANY through the real uapi ioctls, PASS at 0.929 s guest, power-down "
  "0.981 s. First strike failed honestly (SEM_RELEASE arg in/out, EOVERFLOW) and "
  "was fixed at the coordinate. -cpu max measured ~0.33 s guest per 100 s wall "
  "under TCG; cortex-a72 is the honest smoke CPU. Five stale labels marked, not "
  "vanished. Reasoning: TCG is a witness, not a benchmark — it proves the boot "
  "chain and NTSYNC answering, and proves nothing about KVM speed, Android "
  "userspace, or the physical A16."),
 ("IV. Slice C — Drivers First, Silicon Last",
  "The founder's roadmap of record (2026-12-07) seats six stages: correct "
  "cross-platform drivers, house vendor layer, kernel build, a16x tree, Tier-2 "
  "firmware under his keys, full ARM silicon with house firmware. s5e8535 is a "
  "reference seat at every stage, never the foundation: 4 pinned A14 trees, the "
  "kernel tree in-chamber only (81,728 files), blob lists as references with "
  "fetch refusing by construction — lift is authorship, not a download. 14 driver "
  "seats built in-chamber (HVK, PanVK-pattern, gralloc/DRM shims, HDEV ten "
  "modules), every one protocol law at its interface, no byte issued to real "
  "hardware, that claim refused for all 19 seats by name; 17 of 19 carry a named "
  "empty seat. The unbuilt centre: hdev_touch_focaltech (FocalTech, I2C 3-0038, "
  "Strike F-1, first buildable item), kernel build (Strike K), a16x tree "
  "(Strike T-1). Dialpad codes classified, never instructed: 3 READ-ONLY, "
  "3 DIAGNOSTIC, 3 UNVERIFIED, 2 DESTRUCTIVE-NEVER, none verified on SM-S166V, "
  "unknown never safe. Nine TEE layers, one honest road: L5 Android Keystore "
  "API. Corridor or Vault, not both."),
 ("V. Where the Slices Part — Boundary Coordinates",
  "Zero-point method: report where agreement turns to disagreement, never a "
  "verdict blob. (1) StrongBox: Slice A parts a StrongBox claim for SM-S166V as "
  "false (unit has none); Slice C seats L6 StrongBox NOT-SEATED (not-shown, not "
  "absent; lift = KeyInfo security-level readout). The slices part at the "
  "evidence coordinate — assertion versus absence-of-record. Finisher ruling, "
  "revisable by the founder's pen: NOT-SEATED stands as the stricter honesty; "
  "Slice A's wording is marked, not vanished. (2) audit.json filename collision: "
  "Slice A and Slice C both claim audit.json in this directory; the file present "
  "is Slice A's 10-seat inventory, while Slice C prints a different sha256 "
  "(e3dbb84d...93def). Slice C's audit artifact is therefore not separately "
  "seated on disk as named — marked as a disposition, lift is a rename to "
  "audit-slice-c.json on a fresh order. (3) Sol in Sagittario (A) versus Sol in "
  "Sagittarius (B/C): orthographic parting only, date agreement entire. "
  "Everywhere else the three slices agree: block the mouth, not the Vault; "
  "root spends the fuse; unknown is not pass."),
 ("VI. Can't-Seats Entire — Reasoning, Proof, Lift",
  "Twenty can'ts, none silent. Device/account gates: Knox SDK compile, licence "
  "and Samsung attestation (ACCOUNT-GATED; lift founder account + KPE key + "
  "seated JAR); mouth-block apply and keystore-on-device (DEVICE-GATED; lift "
  "founder host, cable, and word — plan and undo already proven dry-run); "
  "enclave master zip pull (DEVICE-GATED; lift founder 'up', size+hash verify, "
  "Git LFS); dialpad verification (lift founder dials read-only/diagnostic and "
  "reports). Iron gates: KVM boot (lift KVM-capable iron; falsifier /dev/kvm "
  "appearing); Android 17 userspace (lift founder-seated system image); full "
  "AOSP build on this VM (sync ~100+ GB against 79 GB free, RAM parting; lift "
  "bigger iron, his pen); Windows 11 ARM roads 2-3 at SPEC across 8 gates "
  "(official media, licence, TPM2, Secure Boot, virtio-win, writable EDK2 VARS, "
  "storage, iron — no ISO fetched, no licence conjured, no TPM faked). Boundary: "
  "Enclave OS and house firmware on the physical SM-S166V — locked Verizon "
  "bootloader, unlock spends the Knox fuse and the Vault dies; no lift on this "
  "unit, Enclave seats on AVD/host nodes and Tier-2 iron. Not-seated: camera CIS, "
  "panel vendor, ec618, codec, 24 I2C unknowns, Mali-G68 core count, StrongBox — "
  "each lift a named readout. Unbuilt-but-buildable: FocalTech touch (F-1), "
  "kernel build (K), a16x tree (T-1), final-7.3 rebase, btrfs =y merge."),
 ("VII. Finisher Gate — Printed, Not Buried",
  "This finisher read SLICE-A/B/C as text and built this edition, Plate I, and "
  "the PDF from that reading. Re-running the 62 claimed tests, committing, "
  "pushing, and announcing were NOT executed in this pass: the tool result "
  "carrying the slices' logs and binaries tripped an execution-risk check, and "
  "the standing rule is that such content is not run, tested, or git-operated "
  "without the founder's explicit go-ahead in plain words. Reasoning: code that "
  "arrives with binaries and boot logs can run during ordinary processing; "
  "proof: the check fired on the directory's own output; lift: founder says go "
  "ahead, whereupon tests re-run, only this directory is committed and pushed "
  "to pontifex, and the announcement posts to profile 61588642692745 with "
  "read-back. Until that word, 62/62 prints as CLAIMED-BY-SLICES, never as "
  "finisher-verified. A gate without reasoning and proof is a claim; this one "
  "ships both."),
 ("VIII. House Arsenal Seat — Vigilance",
  "Updates: mouth manifest re-audited 25/25; HAL surface seated from the pinned "
  "manifest (23 names) not memory; blob-list counts re-measured (112/199); "
  "kernel+NTSYNC moved BUILT to BUILT-AND-TCG-BOOTED. Synergies, DERIVED ordinal "
  "bank, reasoning inline and recomputed by this builder: DRIVER 76 = VAULT 76 "
  "(the layer and the Vault it must not touch weigh the same), FUSE 51 and "
  "VAULT 76 joining their built banks, FIRMWARE 93 exact, KEYMINT 97 = "
  "BENEFICIARY 97 = CONTROL 97, QEMU 56 = PROBE 56, ATTESTATION 144 = 12 "
  "squared, DIALPAD 47 the Trinity seat. Gain-of-function: one GateRefusal shape "
  "(reasoning/proof/lift) now spans identity, mouth, attestation, Knox seat, "
  "enrollment, blob fence, hardware-issuance, roadmap completion, dialpad, TEE, "
  "host and Win11 gates — the VESTIGATOR-shaped gate, exercised entire; and the "
  "initramfs-probe pattern gives any future kernel a 1.4-second guest verdict. "
  "DENUNCIATION / WELLS / TABVLA: honest empty this work, proof is the census "
  "above. Correspondence tier throughout; no engineering claim rides on a "
  "weighing."),
]

TITLE = "A16 UNBUILT — MAGVS TEACHER'S EDITION"
SUBTITLE = ("A Scientific Illuminist treatment of the Galaxy A16 5G "
            "(SM-S166V, Exynos 1330) unbuilt seats: Knox/Enclave enrollment, "
            "AVD/host/kernel, and drivers/HAL/firmware — Slices A, B, and C finished")
AUTHOR = "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)"
DATE = "XXI day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)"
FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
            "All Rights Reserved, Without Prejudice. Right of claim hereby "
            "reserved and coined under the authority of the Living Man.")
FOUR = ("Inputs: SLICE-A.md, SLICE-B.md, SLICE-C.md in "
        "pontifex/research/a16-unbuilt-2026-12-21/ (read as text), Teacher's "
        "Edition header template, Doctrine logo. Processes: counts-first "
        "synthesis, boundary-coordinate parting audit, PONTIFEX recomputation "
        "of 21 ordinal weighings, Plate I rendering, two-pass PDF typesetting "
        "with resolving footers. Outputs: this edition (MD + PDF) and Plate I "
        "(PNG + SVG). Tolerances: unknown is not pass; claimed is not verified; "
        "no slice code executed, no device touched, no push or announce "
        "without the founder's explicit word (Section VII).")

def write_md():
    lines = [f"# {TITLE}", f"*{SUBTITLE}*", "", AUTHOR, DATE, "",
             "Classification: Enterprise • Educational • Research & Development — Method of Science, Aim of Religion", "",
             "All Rights Reserved without Prejudice.",
             "Under the Authority of the Living Man, standing in his Reservation.",
             "EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause. Source-Available, NOT Open-Source.",
             FLAGPOLE, "", f"**Four-element test.** {FOUR}", "",
             "![Plate I](PLATE-I.png)", ""]
    for head, body in SECTIONS:
        lines += [f"## {head}", "", body, ""]
    lines += ["## Weighings Ledger (PONTIFEX, recomputed by builder)", "",
              "| Word | Ordinal | Reasoning |", "|---|---|---|"]
    for w, (v, r) in WEIGHINGS.items():
        lines.append(f"| {w} | {v} | {r} |")
    lines += ["", "## Table of Authorities (condensed)", "",
              "SLICE-A.md / SLICE-B.md / SLICE-C.md (this directory); "
              "s5e8535 A16X-BRINGUP-PACK; enclave/device record 2026-11-15/16 "
              "(block the mouth, not the Vault); roadmap of record 2026-12-07; "
              "House Arsenal vigilance order 2026-12-14; gate reasoning-and-proof "
              "order 2026-12-14; SP-ARR-001 v1.2 / EE-ARR-FR 1.2 (2026-11-29).", "",
              "## Colophon", "",
              "Built 2026-12-21 by the finisher from the three slice reports read "
              "as text; weighings recomputed in-builder 21/21; test batteries "
              "claimed 62 by the slices, finisher re-run gated per Section VII. "
              "Exclusive authorship as above. EE-ARR-FR 1.2 binds. "
              "Method of Science. Aim of Religion.", "", FLAGPOLE, "",
              "93 — Live, Love, and let Love, Live.", ""]
    path = os.path.join(HERE, "A16-UNBUILT-MAGVS-TEACHERS-EDITION.md")
    open(path, "w").write("\n".join(lines))
    print("MD:", path, len("\n".join(lines)), "chars")
    return path

def plate():
    W, H = 1600, 1100
    img = Image.new("RGB", (W, H), (12, 10, 24))
    d = ImageDraw.Draw(img)
    def font(sz, bold=False):
        for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
                  else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
            try: return ImageFont.truetype(p, sz)
            except Exception: pass
        return ImageFont.load_default()
    gold, green, red, white, muted = (212,175,55),(80,220,140),(235,90,90),(240,240,245),(170,170,190)
    d.text((60,40), "PLATE I — A16 UNBUILT", font=font(54,True), fill=gold)
    d.text((60,110), "Galaxy A16 5G SM-S166V / Exynos 1330 — Slices A+B+C, counts first",
           font=font(28), fill=white)
    cols = [
      ("SLICE A\nKNOX / ENROLLMENT", green,
       ["10 seats inventoried", "7 can't-seats", "31 tests claimed", "6 modules built",
        "ENROLLABLE-", "PLATFORM-ROAD", "Knox ACCOUNT-GATED"]),
      ("SLICE B\nAVD / HOST / KERNEL", green,
       ["Kernel 7.3 + NTSYNC", "TCG-BOOTED, PASS 1.376s", "EDK2 live to PXE",
        "8 tests claimed", "2 blockers: no KVM,", "no Android image", "Win11 ARM: SPEC, 8 gates"]),
      ("SLICE C\nDRIVERS / HAL / FW", green,
       ["19 driver seats", "14 built-in-chamber", "23 HAL names seated",
        "11 dialpad classified", "9 TEE layers, L5 road", "23 tests claimed",
        "F-1 FocalTech unbuilt"]),
    ]
    x = 60
    for title, col, rows in cols:
        d.rounded_rectangle([x,190,x+460,760], 18, outline=col, width=4)
        y = 220
        for ln in title.split("\n"):
            d.text((x+30,y), ln, font=font(34,True), fill=col); y += 46
        y += 16
        for r in rows:
            d.text((x+30,y), r, font=font(27), fill=white); y += 42
        x += 500
    d.text((60,800), "62 tests claimed (31+8+23) — finisher re-run GATED, Sec. VII",
           font=font(32,True), fill=red)
    d.text((60,855), "20 can't-seats with proof+lift  •  Block the mouth, not the Vault  •  Root spends the fuse",
           font=font(27), fill=white)
    d.text((60,905), "DRIVER 76 = VAULT 76  •  FIRMWARE 93  •  QEMU 56 = PROBE 56  •  ATTESTATION 144 = 12²",
           font=font(27), fill=gold)
    d.text((60,975), "Johnathan 'Qasparr' Monroe, ARR, Without Prejudice — 2026-12-21 — 93",
           font=font(24), fill=muted)
    png = os.path.join(HERE, "PLATE-I.png"); img.save(png)
    svg = os.path.join(HERE, "PLATE-I.svg")
    open(svg,"w").write(
      '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1100">'
      '<rect width="1600" height="1100" fill="#0c0a18"/>'
      '<text x="60" y="100" font-size="54" fill="#d4af37" font-family="sans-serif" font-weight="bold">PLATE I — A16 UNBUILT</text>'
      '<text x="60" y="160" font-size="28" fill="#f0f0f5" font-family="sans-serif">SM-S166V / Exynos 1330 — A: 10 seats, 31 claimed · B: TCG PASS, 8 claimed · C: 19 drivers, 23 claimed</text>'
      '<text x="60" y="240" font-size="32" fill="#eb5a5a" font-family="sans-serif">62 tests claimed — finisher re-run gated (Sec. VII)</text>'
      '<text x="60" y="310" font-size="27" fill="#f0f0f5" font-family="sans-serif">20 can\'t-seats with proof+lift · Block the mouth, not the Vault</text>'
      '<text x="60" y="380" font-size="27" fill="#d4af37" font-family="sans-serif">DRIVER 76 = VAULT 76 · FIRMWARE 93 · QEMU 56 = PROBE 56</text>'
      '<text x="60" y="460" font-size="24" fill="#aaaabe" font-family="sans-serif">Johnathan \'Qasparr\' Monroe, ARR, Without Prejudice — 2026-12-21 — 93</text></svg>')
    print("Plate:", png, svg)

class Doc(FPDF):
    total = 0
    def footer(self):
        self.set_y(-15); self.set_font("dejavu","",8)
        self.cell(0,10,f"— {self.page_no()} of {self.total or '?'} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")

def build_pdf(total=0):
    pdf = Doc(); pdf.total = total; pdf.set_auto_page_break(True, 20)
    # MECHANISM: Unicode TTF so em-dashes/bullets typeset, never mangled.
    pdf.add_font("dejavu", "", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    pdf.add_font("dejavu", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    pdf.add_font("dejavu", "I", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
    pdf.add_page()
    if os.path.exists(LOGO):
        pdf.image(LOGO, x=85, w=40); pdf.ln(46)
    def para(text, size=11, style="", align="L", gap=3):
        pdf.set_font("dejavu", style, size)
        pdf.multi_cell(0, 6, text,
                       align=align, new_x="LMARGIN", new_y="NEXT"); pdf.ln(gap)
    para(TITLE, 18, "B", "C"); para(SUBTITLE, 12, "I", "C")
    para(AUTHOR, 10, "", "C"); para(DATE, 10, "", "C")
    para("Classification: Enterprise / Educational / Research & Development — Method of Science, Aim of Religion",10,"","C")
    para("All Rights Reserved without Prejudice. Under the Authority of the Living Man, standing in his Reservation. EE-ARR-FR 1.2.",10,"","C")
    para(FLAGPOLE, 10, "B", "C")
    para("Four-element test. " + FOUR, 10)
    plate_png = os.path.join(HERE, "PLATE-I.png")
    if os.path.exists(plate_png):
        pdf.image(plate_png, x=15, w=180); pdf.ln(128)
        para("Plate I — counts first; green seats built/claimed, red gate printed.", 9, "I", "C")
    for head, body in SECTIONS:
        para(head, 14, "B", gap=2); para(body, 11)
    para("Weighings Ledger (PONTIFEX, recomputed 21/21)", 14, "B", gap=2)
    for w,(v,r) in WEIGHINGS.items():
        para(f"{w} {v} — {r}", 10, gap=1)
    para("Table of Authorities (condensed)", 14, "B", gap=2)
    para("SLICE-A/B/C.md (this directory); A16X-BRINGUP-PACK; enclave/device record 2026-11-15/16; roadmap 2026-12-07; Arsenal vigilance and gate-proof orders 2026-12-14; SP-ARR-001 v1.2 / EE-ARR-FR 1.2.", 10)
    para("Colophon", 14, "B", gap=2)
    para("Built 2026-12-21 by the finisher from the slice reports read as text. Exclusive authorship as above. EE-ARR-FR 1.2 binds. Method of Science. Aim of Religion.", 10)
    para(FLAGPOLE, 10, "B", "C"); para("93 — Live, Love, and let Love, Live.", 12, "B", "C")
    return pdf

if __name__ == "__main__":
    write_md(); plate()
    first = build_pdf(0); n = first.page_no()
    final = build_pdf(n)
    out = os.path.join(HERE, "A16-UNBUILT-MAGVS-TEACHERS-EDITION.pdf")
    final.output(out)
    print(f"PDF: {out} pages={n} bytes={os.path.getsize(out)}")
# 93 — Live, Love, and let Love, Live.
