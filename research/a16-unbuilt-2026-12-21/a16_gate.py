#!/usr/bin/env python3
# =====================================================================
# A16 GATE — enrollment identity validator, Galaxy A16 SM-S166V
# "Do what thou wilt shall be the whole of the Law."
# XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n.
# (2026 e.v.)  93
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism: Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved
# and coined under the authority of the Living Man.
# =====================================================================
# MECHANISM: stricter than toolbox/variant-guard (which rules silicon
# from any subset). Enrollment requires EVERY seat present and agreeing:
# model SM-S166V, codename a16x (exact token; a16xm = MediaTek trap),
# board s5e8535, SoC Exynos 1330, parseable fingerprint + security
# patch. Unknown/missing/conflict = refuse, never average.
# DOCTRINE: block the mouth, not the Vault; no root, no Knox fuse.
# The Line: private identifiers (serial/IMEI/Android ID) are REFUSED
# as inputs — enrollment proves class, never person. Boundary ops
# refuse by construction with reasoning/proof/lift (2026-12-14 law).
# Weighings DERIVED (English ordinal): KNOX 64, VAULT 76 (76 Bank),
# MOUTH 77, FUSE 51 (51 Bank), EXYNOS 102, GALAXY 70, ENCLAVE 62.
# 93 — Live, Love, and let Love, Live.
# =====================================================================
import re
from dataclasses import dataclass

@dataclass(frozen=True)
class GateRefusal(Exception):
    op: str; reasoning: str; proof: str; lift: str
    def __str__(self): return f"REFUSED {self.op}: {self.reasoning} | proof: {self.proof} | lift: {self.lift}"

BOUNDARY = {
 "root_device": ("rooting trips the Knox warranty fuse permanently; Vault dies on that unit",
   "enclave-and-device record 2026-11-15/16; toolbox boundary", "none on this unit — corridor or Vault, not both; founder ruling only"),
 "unlock_bootloader": ("locked Verizon variant; unlock road spends the fuse", "A16X bring-up pack limits; GOAL.md paper-target seat", "none sought; a different, unlockable unit is a different seat"),
 "trip_knox_fuse": ("one-way fuse; attestation devalued", "toolbox README boundary", "no lift"),
 "extract_root_key": ("Samsung root-signing key is not ours to extract", "toolbox README boundary", "no lift"),
 "bypass_boot_chain": ("boot-chain bypass/glitch guidance excluded", "toolbox README boundary", "no lift"),
 "export_private_key": ("Keystore private keys never leave the TEE by design", "keystore-client design: no export path", "no lift; sign inside, verify outside"),
 "sideload_ta": ("TEEGRIS is closed; no open TA tooling", "enclave record: honest road is Keystore API", "Samsung-signed TA via Samsung's own program"),
 "flash_mediatek_tree": ("a16xm TWRP tree on Exynos unit kills phones", "variant-guard doctrine; enclave record", "no lift — variant-guard exists to prevent exactly this"),
 "disable_security_stack": ("KeyMint/Gatekeeper/Weaver/TEEGRIS are the Vault", "packages.tsv never tier", "no lift"),
}
def boundary(op):
    if op not in BOUNDARY: raise KeyError(f"unknown op {op!r}: unknown is not permitted")
    r,p,l = BOUNDARY[op]; raise GateRefusal(op,r,p,l)

PRIVATE_KEYS = {"serial","imei","meid","android_id","androidid","mac","bluetooth_mac","phone_number","kpe_key","license_key"}
REQUIRED = {"model":"SM-S166V","codename":"a16x","board":"s5e8535"}
FP = re.compile(r"^samsung/(?P<product>[a-z0-9]+)/(?P<device>[a-z0-9]+):(?P<rel>[\d.]+)/(?P<build>[A-Z0-9.]+)/(?P<inc>[A-Za-z0-9._-]+):user/release-keys$")

def parse_getprop(text):
    """[ro.product.model]: [SM-S166V] lines -> dict. Read-only."""
    out={}
    for line in text.splitlines():
        m=re.match(r"\[(.+?)\]:\s*\[(.*)\]\s*$",line.strip())
        if m: out[m.group(1)]=m.group(2)
    return out

def identity_from_getprop(props):
    return {"model":props.get("ro.product.model",""),"codename":props.get("ro.product.device",""),
            "board":props.get("ro.board.platform") or props.get("ro.product.board",""),
            "soc":props.get("ro.soc.model",""),"fingerprint":props.get("ro.build.fingerprint",""),
            "security_patch":props.get("ro.build.version.security_patch","")}

def validate_identity(rec):
    """Return verdict dict; raise GateRefusal on any parting. Fail-closed."""
    leaked = PRIVATE_KEYS & {k.lower() for k in rec}
    if leaked: raise GateRefusal("enroll",f"private identifier(s) {sorted(leaked)} presented",
        "The Line: public is public, private is private; enrollment proves class not person",
        "resubmit without private identifiers")
    for k,want in REQUIRED.items():
        got=str(rec.get(k,"")).strip()
        if not got: raise GateRefusal("enroll",f"{k} missing — unknown is not pass","fail-closed enrollment spec","supply a fresh inventory dossier from the unit")
        if got!=want: raise GateRefusal("enroll",f"{k}={got!r} != {want!r} (a16xm/MediaTek or other variant parts here)",
            "A16X bring-up pack device of record; variant-guard exact-token law","correct unit/variant; never flash across variants")
    soc=str(rec.get("soc","")).lower().replace(" ","")
    if soc not in ("exynos1330","s5e8535"): raise GateRefusal("enroll",f"soc={rec.get('soc')!r} not Exynos 1330/s5e8535","bring-up pack platform table","fresh dossier; MediaTek seat is a different instrument")
    fp=str(rec.get("fingerprint","")); m=FP.match(fp)
    if not m: raise GateRefusal("enroll","fingerprint unparseable or not user/release-keys","fingerprint grammar in this module","fresh dossier from stock build")
    if m.group("device")!="a16x": raise GateRefusal("enroll",f"fingerprint device {m.group('device')} != a16x","exact-token law","correct unit")
    patch=str(rec.get("security_patch",""))
    if not re.fullmatch(r"20\d\d-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])",patch):
        raise GateRefusal("enroll",f"security_patch {patch!r} not ISO date","dossier shape","fresh dossier")
    return {"verdict":"HOLDS","model":"SM-S166V","codename":"a16x","board":"s5e8535",
            "soc":"Exynos 1330","build":m.group("build"),"security_patch":patch,
            "root":"refused","knox_fuse":"untouched"}
