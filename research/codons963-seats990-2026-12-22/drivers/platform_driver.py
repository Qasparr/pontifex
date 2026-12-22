#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  PLATFORM_DRIVER.PY — CROSS-PLATFORM CAPABILITY SEATS (SLICE D)
#
#  "Method of Science, Aim of Religion."
#  XXII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism Doctrine: Enterprise • Educational •
#  Research & Development. Flagpole of Claim and Coinage:
#  Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without
#  Prejudice. Right of claim hereby reserved and coined under the
#  authority of the Living Man.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#
#  MECHANISM — COURT MARK: BUILT-NEW (no house equivalent to reuse
#  or rewrite). Slice D audit 2026-12-22: no platform registry
#  exists in resonance/ or pontifex/ (grep platform/sys.platform
#  found only rip/toc.py incidental use). Roadmap of record is
#  drivers-first cross-platform, then ARM silicon house firmware;
#  this driver is the seat where a machine declares what it can
#  actually do, so later firmware seats inherit measured facts,
#  not assumptions. Detection is stdlib platform/sys only;
#  capability seats are probed by import-spec and file existence,
#  never by importing heavy house modules (numpy beds) at detect
#  time. require() fails closed through policy.GateRefusal with
#  reasoning + proof + lift.
#
#  DOCTRINE: the same driver code runs on Linux, macOS, Windows,
#  Android/Termux and the future ARM seat; what differs is the
#  capability table, printed honest per machine. An absent seat
#  (no numpy, no Lex fonts, no house ABC writer) refuses its op
#  with a lift — it never silently degrades to a different
#  instrument. Architecture names are normalised (amd64=x86_64,
#  aarch64=arm64) so the ARM future and the x86 present speak one
#  register language; the raw machine string is kept beside it.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     the host machine itself; optional workspace root.
#    Processes:  OS/arch detection + normalisation, capability
#                probing (find_spec / path existence), require().
#    Outputs:    capability table dict; GateRefusal on absent seat.
#    Tolerances: exact — a seat is present only on positive probe
#                evidence, printed with the evidence.
#
#  WELLS: [Well: Measurement] every seat carries its probe
#  evidence string. [Well: Humanity] Termux on the founder's
#  phone is a first-class platform seat, not an afterthought —
#  the instrument must run where its author stands.
#
#  FULL INQUIRY: Who — founder, Slice D + firmware addition.
#  What — platform/capability driver. Where — drivers/, beside
#  policy.py whose allowlist gates platform_detect. When — XXII
#  Dec Anno V:xii. Why — cross-platform claims need measured
#  seats. How — stdlib probes, fail-closed require().
# ═══════════════════════════════════════════════════════════════════

from __future__ import annotations

import importlib.util
import os
import platform
import sys
from pathlib import Path

try:                                   # package import (tests, coordinator)
    from .policy import GateRefusal, request_op
except ImportError:                    # direct script import
    from policy import GateRefusal, request_op

# Architecture normalisation — reasoning inline per assignment:
# amd64 (Windows/BSD spelling) and x86_64 (Linux spelling) are one
# seat; aarch64 (Linux) and arm64 (Apple/Windows) are one seat, the
# roadmap's ARM silicon seat. Unknown machines keep their raw name
# and print as themselves — never forced into a known seat.
_ARCH_ALIASES = {
    "amd64": "x86_64", "x86_64": "x86_64",
    "aarch64": "arm64", "arm64": "arm64",
    "armv7l": "armv7", "armv6l": "armv6",
    "i386": "x86", "i686": "x86",
}


def house_workspace(start: Path | None = None) -> Path | None:
    """Locate the house workspace root, or None (printed, not guessed).

    MECHANISM: $HOUSE_WORKSPACE if set; else walk ancestors of this
    file for the pair (resonance/resonance/abc/writer.py,
    pontifex/pontifex/tables.py); else ~/workspace if it carries
    the pair. DOCTRINE: reuse seats must prove the house is
    actually present on this machine before any driver claims them.
    """
    candidates = []
    env = os.environ.get("HOUSE_WORKSPACE")
    if env:
        candidates.append(Path(env))
    here = (start or Path(__file__)).resolve()
    candidates.extend(here.parents)
    candidates.append(Path.home() / "workspace")
    for cand in candidates:
        if (cand / "resonance" / "resonance" / "abc" / "writer.py").is_file() \
                and (cand / "pontifex" / "pontifex" / "tables.py").is_file():
            return cand
    return None


def _spec_present(name: str) -> bool:
    try:
        return importlib.util.find_spec(name) is not None
    except (ImportError, ValueError):
        return False


def detect(workspace: Path | None = None) -> dict:
    """Measure this machine's platform + capability seats.

    Returns a plain dict (JSON-safe) — the table every other
    driver consults before claiming a reused seat.
    """
    request_op("platform_detect")
    raw_machine = platform.machine() or "unknown"
    system = platform.system() or "unknown"
    # Termux/Android seat: sys.platform is 'linux' there, so the
    # environment is the witness (TERMUX_VERSION / ANDROID_ROOT).
    is_termux = bool(os.environ.get("TERMUX_VERSION")
                     or "com.termux" in os.environ.get("PREFIX", ""))
    is_android = is_termux or bool(os.environ.get("ANDROID_ROOT"))
    ws = workspace if workspace is not None else house_workspace()

    def seat(present: bool, evidence: str, lift: str) -> dict:
        return {"present": bool(present), "evidence": evidence,
                "lift": lift}

    abc_writer = bool(ws) and (
        ws / "resonance" / "resonance" / "abc" / "writer.py").is_file()
    glag_table = bool(ws) and (
        ws / "pontifex" / "pontifex" / "tables.py").is_file()
    lex_glag = bool(ws) and (
        ws / "pontifex" / "fonts" / "lex-stellarrvm"
        / "LexStellarrvm-Glagolitic.ttf").is_file()
    lex_sans = bool(ws) and (
        ws / "pontifex" / "fonts" / "lex-stellarrvm"
        / "LexStellarrvm-Sans.ttf").is_file()
    numpy = _spec_present("numpy")
    solfeggio = bool(ws) and (
        ws / "resonance" / "resonance" / "studio"
        / "solfeggio_bed.py").is_file()

    return {
        "system": system,
        "release": platform.release(),
        "machine_raw": raw_machine,
        "arch": _ARCH_ALIASES.get(raw_machine.lower(), raw_machine.lower()),
        "python": platform.python_version(),
        "python_bits": 64 if sys.maxsize > 2 ** 32 else 32,
        "endian": sys.byteorder,
        "os_family": ("windows" if system == "Windows"
                      else "android-termux" if is_termux
                      else "android" if is_android
                      else "posix"),
        "house_workspace": str(ws) if ws else None,
        "capabilities": {
            "stdlib_drivers": seat(
                True, "policy/export/glyph drivers are stdlib-only",
                "n/a"),
            "abc_writer_reuse": seat(
                abc_writer,
                f"resonance abc/writer.py under {ws}" if abc_writer
                else "house resonance tree not found on this machine",
                "seat the house workspace (or $HOUSE_WORKSPACE)"),
            "glagolitic_table_reuse": seat(
                glag_table,
                f"pontifex tables.py under {ws}" if glag_table
                else "house pontifex tree not found on this machine",
                "seat the house workspace (or $HOUSE_WORKSPACE)"),
            "lex_glagolitic_font": seat(
                lex_glag,
                "LexStellarrvm-Glagolitic.ttf present" if lex_glag
                else "Lex Glagolitic face not found",
                "seat pontifex/fonts/lex-stellarrvm/"),
            "lex_sans_font": seat(
                lex_sans,
                "LexStellarrvm-Sans.ttf present (prime/crown seat)"
                if lex_sans else "Lex Sans face not found",
                "seat pontifex/fonts/lex-stellarrvm/"),
            "audio_bed_reuse": seat(
                numpy and solfeggio,
                f"numpy={'present' if numpy else 'absent'}, "
                f"solfeggio_bed.py={'present' if solfeggio else 'absent'}",
                "install numpy and seat the house resonance tree"),
            "wav_stdlib": seat(
                _spec_present("wave"), "stdlib wave module", "n/a"),
        },
    }


def require(capability: str, table: dict | None = None) -> dict:
    """Fail-closed capability gate. Returns the seat or refuses
    with reasoning + proof + lift (never a bare KeyError)."""
    table = table if table is not None else detect()
    seat = table["capabilities"].get(capability)
    if seat is None:
        raise GateRefusal(
            "platform_detect",
            f"capability {capability!r} has no seat in the table",
            f"seated capabilities: {sorted(table['capabilities'])}",
            "name a seated capability, or seat a new probe")
    if not seat["present"]:
        raise GateRefusal(
            "platform_detect",
            f"capability {capability!r} absent on this machine",
            seat["evidence"], seat["lift"])
    return seat


def report(table: dict | None = None) -> str:
    """Human-readable capability table for the court seat."""
    t = table if table is not None else detect()
    lines = [
        f"platform: {t['system']} {t['release']} "
        f"arch={t['arch']} (raw {t['machine_raw']}) "
        f"python={t['python']} {t['python_bits']}-bit {t['endian']}-endian "
        f"family={t['os_family']}",
        f"house_workspace: {t['house_workspace']}",
    ]
    for name, seat in t["capabilities"].items():
        mark = "SEATED " if seat["present"] else "ABSENT "
        lines.append(f"  [{mark}] {name}: {seat['evidence']}")
    return "\n".join(lines) + "\n"


__all__ = ["house_workspace", "detect", "require", "report"]
