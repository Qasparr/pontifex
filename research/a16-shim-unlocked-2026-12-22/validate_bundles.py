#!/usr/bin/env python3
"""93 — A16 unlocked-variant shim bundle VALIDATOR. XXII Dec 2026 e.v.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause.
Source-Available, NOT Open-Source. Scientific Illuminism.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

MECHANISM: independent re-derivation, trusting nothing the packager
printed. (1) Manifest schema: every variant row carries model, market,
chipset, eligibility, unlock_road, image_format, warnings; eligibility
is one of the three seats; every warning key resolves in
common_warnings. (2) Construction refusal: no bundle directory may
exist for a DENY_LIST, REFUSED, NOT-SEATED, or unknown model — its
presence invalidates the whole tree. (3) Completeness: each eligible
model's bundle holds exactly BOOTAA64.EFI, policy.json,
README-<MODEL>.md, SHA256SUMS. (4) Hashes: SHA256SUMS re-derived byte
for byte; bundle EFI hash equals the chamber EFI of record and the
efi_sha256 seated in policy.json. (5) Content seats: policy.json
carries the never-tier vault rows and the boundary-op refusals; the
README carries the Knox/AVB/warranty warnings, the OEM-unlock road,
Odin/fastboot caveats, vbmeta risks, and rollback — a bundle missing
its warnings is not complete, however clean its hashes.

DOCTRINE: a measurement that does not agree exactly refuses (shim law
of record). Unknown is not pass; claimed is not verified. The founder's
SM-S166V bundle must not exist, and this validator is the proof seat
that it does not.

FOUR-ELEMENT TEST: Inputs — variants.json, bundles/, chamber EFI.
Processes — schema, census, hash re-derivation, content-seat checks.
Outputs — verdict dict (HOLDS/PARTS + per-check coordinates).
Tolerances — any single failure parts the whole; no partial pass.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import package_bundles as P

HERE = Path(__file__).resolve().parent
ELIGIBILITY_SEATS = {"ELIGIBLE-CONDITIONAL", "REFUSED", "NOT-SEATED"}
ROW_FIELDS = ("model", "market", "chipset", "eligibility",
              "unlock_road", "image_format", "warnings")
README_SEATS = ("KNOX", "AVB", "WARRANTY", "OEM unlocking", "Odin",
                "fastboot", "vbmeta", "Rollback", "SM-S166V",
                "sha256sum -c SHA256SUMS", "93 — Live, Love, and let Love, Live.")
POLICY_NEVER_LABELS = {"vault:keymint-keystore", "vault:tee-teegris",
                       "vault:knox-fuse", "vault:boot-chain",
                       "vault:hal-security-stack"}


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate(manifest_path: Path = P.DEFAULT_MANIFEST,
             efi_path: Path = P.DEFAULT_EFI,
             bundles_root: Path = P.DEFAULT_OUT) -> dict:
    checks: list[dict] = []

    def check(name: str, ok: bool, detail: str = ""):
        checks.append({"check": name, "ok": bool(ok), "detail": detail})

    manifest = P.load_manifest(manifest_path)
    variants = manifest.get("variants", [])
    models = [r.get("model") for r in variants]
    eligible = [r["model"] for r in variants
                if r.get("eligibility") == "ELIGIBLE-CONDITIONAL"]

    # §I manifest schema
    check("manifest:variants-present", bool(variants), f"{len(variants)} rows")
    check("manifest:models-unique", len(models) == len(set(models)),
          f"models={models}")
    for row in variants:
        missing = [f for f in ROW_FIELDS if not row.get(f)]
        check(f"manifest:{row.get('model')}:fields", not missing,
              f"missing={missing}")
        check(f"manifest:{row.get('model')}:eligibility-seat",
              row.get("eligibility") in ELIGIBILITY_SEATS,
              f"eligibility={row.get('eligibility')!r}")
        unresolved = [w for w in row.get("warnings", [])
                      if w not in manifest.get("common_warnings", {})]
        check(f"manifest:{row.get('model')}:warnings-resolve",
              not unresolved, f"unresolved={unresolved}")
    check("manifest:one-ui-8-warning-seated",
          bool(manifest.get("one_ui_8_warning")))
    check("manifest:founder-unit-refused",
          (P.variant_row(manifest, "SM-S166V") or {}).get("eligibility")
          == "REFUSED")
    check("manifest:deny-list-all-refused",
          all((P.variant_row(manifest, m) or {}).get("eligibility")
              == "REFUSED" for m in P.DENY_LIST),
          f"deny={sorted(P.DENY_LIST)}")

    # §II construction refusal: bundle dirs only for eligible models
    bundles_root = Path(bundles_root)
    present = sorted(d.name for d in bundles_root.iterdir() if d.is_dir()) \
        if bundles_root.is_dir() else []
    check("bundles:root-exists", bundles_root.is_dir(), str(bundles_root))
    check("bundles:only-eligible-seated", present == sorted(eligible),
          f"present={present} eligible={sorted(eligible)}")
    for model in sorted(P.DENY_LIST):
        check(f"bundles:refused-absent:{model}",
              not (bundles_root / model).exists(),
              "a bundle here invalidates the whole tree")

    # §III per-bundle completeness, hashes, content seats
    efi_path = Path(efi_path)
    source_sha = _sha(efi_path) if efi_path.is_file() else None
    check("efi:source-of-record-present", source_sha is not None,
          f"{efi_path} sha256={source_sha}")
    for model in eligible:
        bundle = bundles_root / model
        expected = {"BOOTAA64.EFI", "policy.json",
                    f"README-{model}.md", "SHA256SUMS"}
        actual = {p.name for p in bundle.iterdir()} if bundle.is_dir() else set()
        check(f"bundle:{model}:complete", actual == expected,
              f"actual={sorted(actual)}")
        if actual != expected:
            continue
        sums = {}
        for line in (bundle / "SHA256SUMS").read_text().splitlines():
            digest, _, name = line.partition("  ")
            sums[name.strip()] = digest.strip()
        check(f"bundle:{model}:sums-cover",
              set(sums) == expected - {"SHA256SUMS"},
              f"sums={sorted(sums)}")
        for name, digest in sorted(sums.items()):
            check(f"bundle:{model}:hash:{name}",
                  _sha(bundle / name) == digest)
        check(f"bundle:{model}:efi-is-chamber-binary",
              _sha(bundle / "BOOTAA64.EFI") == source_sha)
        policy = json.loads((bundle / "policy.json").read_text())
        check(f"bundle:{model}:policy-model", policy.get("model") == model)
        check(f"bundle:{model}:policy-efi-sha",
              policy.get("efi_sha256") == source_sha)
        never = {r["label"] for r in policy.get("policy_rows", [])
                 if r.get("tier") == "never" and r.get("action") == "never"}
        check(f"bundle:{model}:policy-never-tier",
              POLICY_NEVER_LABELS <= never, f"never={sorted(never)}")
        check(f"bundle:{model}:policy-boundary-ops",
              set(policy.get("boundary_ops_refused_by_shim", []))
              == set(P.BOUNDARY_OPS))
        readme = (bundle / f"README-{model}.md").read_text()
        for seat in README_SEATS:
            check(f"bundle:{model}:readme-seat:{seat[:24]}", seat in readme)
        check(f"bundle:{model}:readme-names-model", model in readme)

    failed = [c for c in checks if not c["ok"]]
    return {"verdict": "HOLDS" if not failed else "PARTS",
            "checks": len(checks), "failed": failed,
            "eligible": sorted(eligible), "present": present,
            "efi_sha256": source_sha}


if __name__ == "__main__":
    result = validate()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["verdict"] == "HOLDS" else 1)

# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
