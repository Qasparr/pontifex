#!/usr/bin/env python3
# =====================================================================
# AUDIT — recompute-or-refuse inventory of the A16/Knox/Enclave seats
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
# MECHANISM: every seat label carries a path; hashes recomputed at
# run; a missing path parts the audit (label without path = CLAIM).
# CAN'T seats carry reasoning/proof/lift inline (2026-12-14 law).
# 93 — Live, Love, and let Love, Live.
# =====================================================================
import hashlib, json
from pathlib import Path
H=Path.home()
SEATS=[
 ("variant-guard (silicon ruler)","BUILT","workspace/samsungknoxxxedtf-out/toolbox/variant-guard/variant_guard.py"),
 ("mouth-block manifest+scripts","BUILT","workspace/samsungknoxxxedtf-out/toolbox/mouth-block/packages.tsv"),
 ("keystore client (Java, source-reviewed)","BUILT-SOURCE","workspace/samsungknoxxxedtf-out/toolbox/keystore-client/android/PqvtpmKeystoreClient.java"),
 ("keystore bench (labelled stand-in)","BUILT","workspace/samsungknoxxxedtf-out/toolbox/keystore-client/bench/keystore_bench.py"),
 ("knox platform wrappers (compile)","BUILT","workspace/samsungknoxxxedtf-out/knox-ndk-toolbox/wrappers/java/com/qasparr/knoxbridge/PlatformPolicyReader.java"),
 ("knox room wrappers (Samsung JAR)","ACCOUNT-GATED","workspace/samsungknoxxxedtf-out/knox-ndk-toolbox/wrappers/java/com/qasparr/knoxbridge/KnoxPolicyReader.java"),
 ("provisioning manifest builder","BUILT","workspace/samsungknoxxxedtf-out/knox-ndk-toolbox/provisioning/provision-manifest.py"),
 ("A16X bring-up pack (parts census)","BUILT","workspace/s5e8535/A16X-BRINGUP-PACK.md"),
 ("prior slice Knox shim spec instrument","BUILT-SPEC","workspace/pontifex/research/arsenal-slice-a-enclave-spec-2026-12-21/knox_shim_spec.py"),
 ("this slice enrollment join","BUILT","workspace/pontifex/research/a16-unbuilt-2026-12-21/enrollment.py"),
]
CANT=[
 ("shim running on A16 / PQVTPM hardware quote","UNBUILT","TEEGRIS closed, no open TA tooling; ML-DSA/ML-KEM library not seated","enclave record; prior slice §II.1","Samsung dev program + attestation round-trip on unit; PQ library seated"),
 ("Knox SDK compile/run, license activation, Samsung attestation","ACCOUNT-GATED","SDK distributed under Samsung license via Knox Partner Program","knox-ndk-toolbox README gate","founder Samsung account + KPE key + seated JAR"),
 ("mouth-block apply / permission audit on unit","DEVICE-GATED","pm disable-user for other packages needs ADB/host; desk does not flip phone settings","toolbox README device ledger","founder host+cable+word; plan+undo already proven dry-run"),
 ("keystore client on device","DEVICE-GATED","needs build/deploy to unit; word of record is 'strike'","keystore-client README","founder word + Android build road"),
 ("Enclave OS on physical A16","BOUNDARY","locked Verizon bootloader; root/unlock spends Knox fuse, Vault dies","GOAL.md paper-target seat; enclave record","no lift on this unit; Enclave OS seats on AVD/host nodes"),
 ("camera CIS / panel vendor / 24 I2C seats","NOT-SEATED","export names no CIS model; addresses unidentified","A16X bring-up pack open seats","readout from a unit probing those seats"),
 ("enclave master zip pull","DEVICE-GATED","sole copy on phone; Termux server not up at probe","enclave record 2026-11-15","founder says 'up' with server awake; verify size+hash, Git LFS"),
]
def run():
    seats=[]
    for name,label,rel in SEATS:
        p=H/rel
        if not p.is_file(): raise SystemExit(f"AUDIT PARTS: {name} path missing {rel} — label was a CLAIM")
        seats.append({"seat":name,"label":label,"path":rel,
                      "sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size})
    cant=[{"seat":s,"label":l,"reasoning":r,"proof":p,"lift":lift} for s,l,r,p,lift in CANT]
    return {"device":"Galaxy A16 5G SM-S166V Exynos 1330 (s5e8535/a16x)","seats":seats,"cant":cant,
            "counts":{"seats":len(seats),"cant":len(cant)}}
if __name__=="__main__":
    out=run(); Path(__file__).with_name("audit.json").write_text(json.dumps(out,indent=1))
    print(json.dumps(out["counts"])); [print(s["label"],s["seat"],s["sha256"][:12]) for s in out["seats"]]
