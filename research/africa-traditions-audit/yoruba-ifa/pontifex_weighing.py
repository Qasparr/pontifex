#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Africa Source 4, Yoruba: the Ifa
# corpus. MECHANISM: seat-words weighed in ordinal-25 (the
# tongue's dictionary order counted) and Agrippa-on-Yoruba,
# both DERIVED as a Yoruba bank (YI-30); the 256 architecture
# recomputed as arithmetic (16x16, 2^8, 16+240); English
# bridge in ordinal-26, DERIVED. DOCTRINE: convergences in a
# DERIVED bank are constructed-tier instruments, never
# attested antiquity; the binary architecture beside the
# house dial is correspondence, never doctrine (YI-13).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

from pathlib import Path

from yoruba_corpus import AGRIPPA, DISPLAY, ORDINAL, fold

HERE = Path(__file__).resolve().parent

SEATS = [
    "IFÁ", "ODÙ", "ẸSẸ", "Ọ̀RÚNMÌLÀ", "BABALÁWO", "ÌKÍN",
    "Ọ̀PẸ̀LẸ̀", "ẸBỌ", "ÈṢÙ", "ÀṢẸ", "ÒRÌṢÀ", "OLÓDÙMARÈ",
    "YORÙBÁ", "ÈDÈ", "ILÉ-IFẸ̀", "OGBÈ", "Ọ̀YẸ̀KÚ", "ÌWÒRÌ",
    "ÒDÍ", "ÌROSÙN", "Ọ̀WỌ́NRÍN", "Ọ̀BÀRÀ", "Ọ̀KÀNRÀN",
    "ÒGÚNDÁ", "Ọ̀SÁ", "ÌKÁ", "ÒTÚRÚPỌ̀N", "ÒTÚRÁ", "ÌRẸTẸ̀",
    "Ọ̀ṢẸ́", "ÒFÚN", "MẸ́RÌNDÍNLÓGÚN", "ÀMÚLÙ", "OJÚ",
    "ÌMỌ̀", "ỌGBỌ́N", "ÒYE",
]
BRIDGE = ["IFA", "ODU", "VERSE", "WISDOM", "PRIEST", "PALM",
          "CHAIN", "SIGN", "BINARY", "ORACLE"]


def weigh(word):
    """MECHANISM: ordinal-25 sum / Agrippa-on-Yoruba sum;
    W unseated in Agrippa prints UNSEATED, never zero."""
    folded = fold(word)
    ordinal = sum(ORDINAL[c] for c in folded)
    if any(c not in AGRIPPA for c in folded):
        agrippa = "UNSEATED"
    else:
        agrippa = sum(AGRIPPA[c] for c in folded)
    shown = "".join(DISPLAY.get(c, c) for c in folded)
    return shown, ordinal, agrippa


def main():
    lines = []

    def emit(s=""):
        lines.append(s)
        print(s)

    emit("ARCHITECTURE, recomputed: 16 principal x 16 = "
         f"{16*16}; 2^8 = {2**8}; 16 Meji + 240 Amulu = "
         f"{16+240}; 256 x 800 = {256*800} (UNESCO estimate "
         "arithmetic, YI-04/05)")
    emit("SEAT-WORDS ordinal-25 / Agrippa-on-Yoruba (DERIVED):")
    vals = {}
    for seat in SEATS:
        shown, ordinal, agrippa = weigh(seat)
        vals[seat] = (ordinal, agrippa)
        emit(f"  {seat} (folded {shown}): {ordinal}/{agrippa}")
    emit("ENGLISH BRIDGE ordinal-26 (DERIVED):")
    for word in BRIDGE:
        emit(f"  {word}: "
             f"{sum(ord(c) - 64 for c in word)}")
    # Convergences, found by the weighing, not asserted.
    for idx, bank in ((0, "ordinal-25"), (1, "Agrippa")):
        seen = {}
        for seat, pair in vals.items():
            v = pair[idx]
            if isinstance(v, int):
                seen.setdefault(v, []).append(seat)
        for v, seats in sorted(seen.items()):
            if len(seats) > 1:
                emit(f"CONVERGENCE {bank} {v}: "
                     f"{' = '.join(seats)}")
    (HERE / "pontifex_weighing_output.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    emit("WROTE pontifex_weighing_output.txt")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
