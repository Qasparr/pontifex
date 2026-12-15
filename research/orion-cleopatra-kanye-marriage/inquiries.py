# 93
# "Method of Science, Aim of Religion."
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# Scientific Illuminism — Enterprise, Educational, Research & Development
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
"""INQVIRIES — Full Inquiry footnotes I-01..I-14.

DOCTRINE: The founder's Orion Estate Arsenal README names Full Inquiries
I-01 to I-14 and states every source file ends citing them, but the
original inquiry text was NOT uploaded with the README. These fourteen
are therefore authored here at CONSTRUCTED tier. The original text is
NOT-SEATED; lift condition = founder uploads inquiries.py original,
whereupon these are marked superseded, never vanished.
MECHANISM: plain dict + lookup; no invention beyond this file.
"""

TIER = "CONSTRUCTED"
ORIGINAL_TEXT = "NOT-SEATED (lift: founder uploads original inquiries text)"

INQVIRIES = {
    "I-01": "Who measured, and by what instrument or eye?",
    "I-02": "What exactly was measured — direction, angle, time, or distance?",
    "I-03": "Where was the observer, and what horizon bound the seeing?",
    "I-04": "When — civil time, apparent solar time, and Thelemic face, each named?",
    "I-05": "Why is this seat claimed — correspondence, geometry, or attestation?",
    "I-06": "How would this claim be killed — what evidence falsifies it?",
    "I-07": "Which tier stands: attested, derived, constructed, or described?",
    "I-08": "What parted, and at what coordinate (zero-point) did it part?",
    "I-09": "Does the number travel with its method (Measurement Well)?",
    "I-10": "Is a single number being chosen where variance is the truth?",
    "I-11": "Is computed output ever printed as ephemeris (DE421) output?",
    "I-12": "Does the hash chain verify MEASURE -> SIGN -> VERIFY unbroken?",
    "I-13": "Whose coinage is this, and does the Flagpole stand on it?",
    "I-14": "What remains UNBUILT until a real night is logged and verified?",
}


def inquiry(code):
    """MECHANISM: exact lookup; unknown code raises, never invents."""
    return INQVIRIES[code]


def footnote(codes):
    """DOCTRINE: footnotes cite, they do not decorate."""
    return "\n".join(f"[{c}] {INQVIRIES[c]}" for c in codes)


# 93 — Live, Love, and let Love, Live.
