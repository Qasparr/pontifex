#!/bin/bash
# merge_probe.sh — Blooming Lotus fold: merge each house fragment into a
# COPY of arm64 defconfig in /tmp, run olddefconfig, audit every drop.
# A Scientific Illuminist instrument of the Enclave kernel lanes.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
# Classification: Enterprise · Educational · Research & Development
# Method of Science, Aim of Religion.  93
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: merge_config.sh -m (merge only, no make in the tree)
#   folds defconfig + fragment into /tmp. Resolution is attempted
#   two ways, both recorded: (1) `make O=/tmp/... olddefconfig` —
#   refused on this desk because the 7.3-rc5 tree carries in-tree
#   build artifacts ("source tree is not clean", exit 2; the tree
#   is never mrproper'd by this probe — that would destroy the
#   built Image's seat); (2) the tree's own prebuilt kconfig `conf`
#   binary run --olddefconfig from a /tmp cwd with the env the
#   Makefile normally seats (srctree, SRCARCH, CC=clang,
#   CLANG_FLAGS=--target=aarch64-linux-gnu -fintegrated-as,
#   LD=ld.lld) and KCONFIG_CONFIG pointing into /tmp. Road 2 is
#   the same resolver make would invoke; it writes only in /tmp.
#   Then every requested seat is diffed against the resolved .config.
# DOCTRINE: the kernel tree is never modified (O= lives in /tmp,
#   the fragment merge lives in /tmp). A dropped seat is not hidden:
#   it prints with the value it fell to. Existence in Kconfig
#   (verify_fragments.py) is necessary, not sufficient — dependency
#   closure is the second court, and this script is its witness.
# Inputs: defconfig copy, house fragments, host clang/lld.
# Processes: merge -> olddefconfig -> per-symbol audit -> JSON + md.
# Outputs: merge-proof.json, merge-proof.md (beside this script);
#   scratch .config trees stay in /tmp (ephemeral by design).
# Tolerances: every requested symbol accounted for as KEPT or
#   DROPPED-TO-<value>; the script fails only if the machinery
#   itself fails, never to disguise a drop as a pass.
# Chamber boundary: config resolution only. No kernel is compiled,
# no image is booted, no handset is touched. Knox unspent.
set -u

HERE="$(cd "$(dirname "$0")" && pwd)"
KT="$HOME/workspace/avd/kernel/linux-7.3-rc5"
SCRATCH="/tmp/house-kernel-merge-probe"
rm -rf "$SCRATCH"; mkdir -p "$SCRATCH"

# --- toolchain census (printed, never assumed) ----------------------
{
  echo "host: $(uname -m)"
  echo "clang: $(command -v clang || echo ABSENT) $(clang --version 2>/dev/null | head -1)"
  echo "ld.lld: $(command -v ld.lld || echo ABSENT)"
  echo "gcc: $(command -v gcc || echo ABSENT)"
  echo "aarch64-linux-gnu-gcc: $(command -v aarch64-linux-gnu-gcc || echo ABSENT)"
  echo "rustc: $(command -v rustc || echo ABSENT)"
  echo "bindgen: $(command -v bindgen || echo ABSENT)"
  echo "ndk clang: $HOME/workspace/pqpe-ndk/ndk/android-ndk-r30/toolchains/llvm/prebuilt/linux-x86_64/bin/clang"
  echo "/dev/kvm: $(ls /dev/kvm 2>/dev/null || echo ABSENT)"
} > "$SCRATCH/toolchain.txt"
cat "$SCRATCH/toolchain.txt"

python3 - "$HERE" "$KT" "$SCRATCH" <<'PYEOF'
# MECHANISM: the audit half — shell merges, python courts the result.
# DOCTRINE: KEPT means the resolved .config carries the exact
#   requested value; anything else is DROPPED-TO its resolved value
#   (or ABSENT), printed by name. No rounding, no blob verdicts.
import json, os, pathlib, re, shutil, subprocess, sys

here, kt, scratch = (pathlib.Path(p) for p in sys.argv[1:4])
defconfig = kt / "arch/arm64/configs/defconfig"
results = {}

for frag_name in ["house-7.3.fragment", "house-7.4.fragment"]:
    lane = frag_name.replace("house-", "").replace(".fragment", "")
    out = scratch / lane
    out.mkdir(parents=True, exist_ok=True)
    # Fold: merge into a /tmp copy. -m = merge only; the tree's own
    # make is invoked separately with O= so the tree stays untouched.
    merge = subprocess.run(
        [str(kt / "scripts/kconfig/merge_config.sh"), "-m", "-O", str(out),
         str(defconfig), str(here / frag_name)],
        capture_output=True, text=True)
    (out / "merge.log").write_text(merge.stdout + merge.stderr)
    # Resolve road 1: make O= olddefconfig. Expected refusal on this
    # desk (in-tree artifacts); recorded verbatim, never hidden.
    make_attempt = subprocess.run(
        ["make", "-C", str(kt), f"O={out}", "ARCH=arm64", "LLVM=1",
         "olddefconfig"],
        capture_output=True, text=True, timeout=600)
    (out / "make-olddefconfig.log").write_text(
        make_attempt.stdout + make_attempt.stderr)
    # Resolve road 2: the tree's prebuilt conf, cwd in /tmp so its
    # cc-option probes (.tmp_$$) and generated headers land in /tmp.
    resolved_dir = out / "resolved"
    resolved_dir.mkdir(exist_ok=True)
    shutil.copy(out / ".config", resolved_dir / ".config")
    env = dict(os.environ, srctree=str(kt), SRCARCH="arm64", ARCH="arm64",
               CC="clang",
               CLANG_FLAGS="--target=aarch64-linux-gnu -fintegrated-as",
               LD="ld.lld", RUSTC="rustc", BINDGEN="bindgen",
               PAHOLE_VERSION="0", KERNELVERSION="7.3.0-rc5",
               KCONFIG_CONFIG=str(resolved_dir / ".config"))
    resolve = subprocess.run(
        [str(kt / "scripts/kconfig/conf"), "--olddefconfig",
         str(kt / "Kconfig")],
        capture_output=True, text=True, timeout=600,
        cwd=resolved_dir, env=env)
    (out / "olddefconfig.log").write_text(resolve.stdout + resolve.stderr)

    requested = {}
    for line in (here / frag_name).read_text().splitlines():
        m = re.match(r"^CONFIG_([A-Z0-9_]+)=(.*)$", line)
        if m:
            requested[m.group(1)] = m.group(2)
    resolved = {}
    cfg = out / "resolved" / ".config"
    if cfg.is_file():
        for line in cfg.read_text().splitlines():
            m = re.match(r"^CONFIG_([A-Z0-9_]+)=(.*)$", line)
            if m:
                resolved[m.group(1)] = m.group(2)
            m = re.match(r"^# CONFIG_([A-Z0-9_]+) is not set$", line)
            if m:
                resolved[m.group(1)] = "not set"
    kept, dropped = [], []
    for sym, val in sorted(requested.items()):
        got = resolved.get(sym, "ABSENT")
        (kept if got == val else dropped).append(
            {"symbol": sym, "requested": val, "resolved": got})
    results[frag_name] = {
        "merge_exit": merge.returncode,
        "make_olddefconfig_exit": make_attempt.returncode,
        "make_olddefconfig_tail":
            (make_attempt.stdout + make_attempt.stderr).splitlines()[-6:],
        "olddefconfig_exit": resolve.returncode,
        "olddefconfig_stderr": resolve.stderr.splitlines()[:20],
        "requested": len(requested), "kept": len(kept),
        "dropped": dropped,
        "merge_warnings": [ln for ln in (merge.stdout + merge.stderr).splitlines()
                           if "warn" in ln.lower() or "override" in ln.lower()
                           or "redefined" in ln.lower()][:40],
        "olddefconfig_tail": (resolve.stdout + resolve.stderr).splitlines()[-5:],
    }
    print(f"{frag_name}: merge_exit={merge.returncode} "
          f"make_olddefconfig_exit={make_attempt.returncode} "
          f"conf_olddefconfig_exit={resolve.returncode} "
          f"requested={len(requested)} kept={len(kept)} dropped={len(dropped)}")
    for d in dropped:
        print(f"  DROPPED CONFIG_{d['symbol']}: requested={d['requested']} "
              f"resolved={d['resolved']}")

proof = {"court": "merge + olddefconfig dependency court",
         "date": "2026-12-30", "kernel_tree": str(kt),
         "scratch": str(scratch),
         "toolchain": (scratch / "toolchain.txt").read_text().splitlines(),
         "lanes": results}
(here / "merge-proof.json").write_text(json.dumps(proof, indent=2) + "\n")

md = ["# Merge + olddefconfig court — proof", "",
      "All Rights Reserved without Prejudice.",
      "Under the Authority of the Living Man, standing in his Reservation.",
      "EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause", "",
      f"- Kernel tree (read-only, O= in /tmp): `{kt}`",
      f"- Scratch: `{scratch}` (ephemeral; proof lives here)", "",
      "## Toolchain census", ""]
md += [f"- {ln}" for ln in proof["toolchain"]]
for frag, r in results.items():
    md += ["", f"## {frag}", "",
           f"- merge_config.sh exit: {r['merge_exit']}",
           f"- make O= olddefconfig exit: {r['make_olddefconfig_exit']} "
           f"(refusal recorded in merge-proof.json; tree not clean, "
           f"never mrproper'd by this probe)",
           f"- conf --olddefconfig exit: {r['olddefconfig_exit']}",
           f"- Requested: {r['requested']} · Kept exact: {r['kept']} · "
           f"Dropped/changed: {len(r['dropped'])}", ""]
    if r["dropped"]:
        md.append("Dropped or changed seats (each with the value it fell to):")
        md.append("")
        for d in r["dropped"]:
            md.append(f"- `CONFIG_{d['symbol']}` requested `{d['requested']}` "
                      f"→ resolved `{d['resolved']}`")
        md.append("")
    if r["merge_warnings"]:
        md.append("Merge warnings (first 40):")
        md.append("")
        md += [f"- {w}" for w in r["merge_warnings"]]
        md.append("")
md += ["93 — Live, Love, and let Love, Live.", ""]
(here / "merge-proof.md").write_text("\n".join(md))
PYEOF
echo "PROBE-EXIT:$?"

# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.
# Method of Science. Aim of Religion.
