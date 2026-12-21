#!/usr/bin/env python3
# 93 — RECEIPT VERIFIER (Seat 5, VESTIGATOR P0). XXI Dec, Dies Lunae,
# Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, -ARR.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Scientific Illuminism — Method of Science, Aim of Religion.
# MECHANISM: given an Enclave visualization HTML and (optionally) its
# receipt JSON, recompute SHA-256 and byte count, census @font-face,
# external references (http/https src/href), data-URI plates, seal text
# (ANVBVS / TVRRIS VERITATIS / CLAVIS LINGVARVM / -ARR / Flagpole /
# canonical invocation), epoch labels, and ephemeris format marker;
# compare against the Correctio claim of record (3,831,167 bytes,
# SHA-256 57b02610...cf46092, cleo-desk-ephemeris/1) and print
# MEASURE / SIGN / VERIFY verdicts. Absent file = NOT-SEATED, printed,
# never guessed. Exit 0 only when every compared seat verifies.
# DOCTRINE: corrected by receipt, not by assertion. A hash over an
# absent file seats nothing; this instrument is the lift for C-10.
# Four-element test — Inputs: HTML path, optional receipt JSON.
# Processes: hash, census, compare. Outputs: verdict lines + JSON.
# Tolerances: hash/bytes exact; census counts exact.
import hashlib, json, pathlib, re, sys

CLAIM = {"bytes": 3831167,
         "sha256": "57b02610e46c1ed181efeb333052da3e34e195d13cd1da145eae7b776cf46092",
         "format": "cleo-desk-ephemeris/1"}
SEALS = ["ANVBVS", "TVRRIS VERITATIS", "CLAVIS LINGVARVM", "-ARR",
         "Flagpole of Claim and Coinage",
         "All Rights Reserved without Prejudice.",
         "Under the Authority of the Living Man, standing in his Reservation."]

def verify(html_path, receipt_path=None, claim=CLAIM):
    # MECHANISM: one pass, every seat printed; DOCTRINE: marks never vanish.
    out = {"file": str(html_path), "seats": {}}
    p = pathlib.Path(html_path)
    if not p.exists():
        out["verdict"] = "NOT-SEATED"
        out["seats"]["presence"] = "ABSENT — lift: seat the file (5A) or rebuild (5B)"
        return out
    data = p.read_bytes(); text = data.decode("utf-8", "replace")
    # Census the rendered surface, not commentary about it.
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    sha = hashlib.sha256(data).hexdigest()
    out["bytes"] = len(data); out["sha256"] = sha
    out["seats"]["bytes_vs_claim"] = "VERIFIED" if len(data) == claim["bytes"] else \
        f"PARTED ({len(data)} vs claim {claim['bytes']})"
    out["seats"]["sha256_vs_claim"] = "VERIFIED" if sha == claim["sha256"] else \
        "PARTED (hash parts from Correctio claim)"
    out["seats"]["font_face_count"] = len(re.findall(r"@font-face", text))
    ext = re.findall(r'(?:src|href)\s*=\s*["\']https?://[^"\']+', text)
    out["seats"]["external_refs"] = ext
    out["seats"]["sovereignty"] = "CLEAN (zero outside dependency)" if not ext else \
        f"LEAK ({len(ext)} external refs)"
    out["seats"]["data_uri_plates"] = len(re.findall(r"data:image/", text))
    out["seats"]["seals_present"] = {s: (s in text) for s in SEALS}
    out["seats"]["format_marker"] = claim["format"] if claim["format"] in text else \
        ("cleo-desk-ephemeris/2" if "cleo-desk-ephemeris/2" in text else "ABSENT")
    out["seats"]["epoch_labels"] = len(re.findall(r"epoch", text, re.I))
    if receipt_path:
        rp = pathlib.Path(receipt_path)
        if not rp.exists():
            out["seats"]["receipt"] = "NOT-SEATED (absent)"
        else:
            try:
                rec = json.loads(rp.read_text())
                out["seats"]["receipt"] = {
                    "parsed": True,
                    "sha_matches_file": rec.get("sha256") == sha,
                    "bytes_matches_file": rec.get("bytes") == len(data)}
            except Exception as e:  # printed, never swallowed
                out["seats"]["receipt"] = f"UNPARSEABLE: {e}"
    ok = (out["seats"]["bytes_vs_claim"] == "VERIFIED"
          and out["seats"]["sha256_vs_claim"] == "VERIFIED")
    out["verdict"] = "VERIFIED (claim seats entire)" if ok else \
        "PARTED from Correctio claim — coordinates above"
    return out

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: receipt_verifier.py FILE.html [receipt.json]"); sys.exit(2)
    r = verify(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print("MEASURE:", r.get("bytes", "absent"), "bytes")
    print("SIGN:", r.get("sha256", "absent"))
    print("VERIFY:", r["verdict"])
    print(json.dumps(r, indent=2))
    sys.exit(0 if r["verdict"].startswith("VERIFIED") else 1)
# Colophon: EE-ARR-FR 1.2. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
