#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  AUDIO_DRIVER.PY — AUDIO RENDER DRIVER, REUSED BEDS (SLICE D)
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
#  MECHANISM — COURT MARK: BUILT-REUSED, deliberately not
#  rewritten. Founder addition: rewrite where legacy shape does
#  not fit the 963×990 structure. The audio beds' shape — render
#  a verified stereo bed to WAV — is unchanged by the codon
#  frame; solfeggio_bed.reading_bed / crown_pair and
#  tritonal_enclave.render_bed / write_bed_wav / verify_bed
#  already render AND measure themselves. Rewriting them would
#  duplicate house instruments and risk parting from their
#  verification seats, so this driver wraps them behind the
#  policy allowlist (audio_bed_reuse) + platform capability gate
#  (audio_bed_reuse seat: numpy + house tree present) and chains
#  the rendered WAV digest. Where the seat is absent (a machine
#  without numpy), the op REFUSES with a lift — no silent
#  pure-Python re-render pretending to be the house bed.
#
#  Boundary seats, printed honest: (1) no seat->frequency law is
#  seated here — tuning slice owns pitch; this driver renders
#  beds of record, it does not sonify seats by invented mapping
#  (policy invent_pitch_doctrine). Export pitch convention in
#  export_drivers is for ABC/MIDI interchange only. (2) No
#  hardware audio device driver: playback devices are platform
#  seats with no hardware seated for this instrument (policy
#  hardware_direct). WAV files travel; devices are the host's.
#
#  DOCTRINE: reuse where the shape fits, rewrite where it does
#  not, and mark which — that marking is the honesty the founder
#  addition demands. This file is the reuse exemplar; export
#  MIDI is the rewrite exemplar; both obey the same policy core.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     bed choice (reading/crown/tritonal), duration,
#                output WAV path; optional chain.
#    Processes:  policy + capability gate; delegate render to
#                house module; verify where house provides it;
#                digest + chain the WAV bytes.
#    Outputs:    dict(path, bed, digest, chain head, verify).
#    Tolerances: house verify_bed must pass for tritonal; digest
#                is of the exact bytes written.
#
#  WELLS: [Well: Measurement] house verify seats + chained
#  digest. No medical/therapeutic claim is made for any
#  frequency (house bed doctrine, carried through).
#
#  FULL INQUIRY: Who — founder Slice D. What — audio render
#  driver. Where — drivers/, delegating to resonance/studio.
#  When — XXII Dec Anno V:xii. Why — the plate's beds must
#  render identically cross-platform or refuse honestly.
#  How — policy gate, capability gate, delegate, chain.
# ═══════════════════════════════════════════════════════════════════

from __future__ import annotations

import sys
from pathlib import Path

try:
    from .policy import GateRefusal, MeasurementChain, request_op
    from .platform_driver import detect, house_workspace, require
except ImportError:
    from policy import GateRefusal, MeasurementChain, request_op
    from platform_driver import detect, house_workspace, require

BEDS = ("reading", "crown", "tritonal")


def _house_studio():
    """Import house bed modules or refuse with lift. Capability
    gate runs first: numpy absence is named before import error
    can masquerade as a code defect."""
    require("audio_bed_reuse", detect())
    ws = house_workspace()
    root = str(ws / "resonance")
    if root not in sys.path:
        sys.path.insert(0, root)
    try:
        from resonance.studio import solfeggio_bed, tritonal_enclave
    except ImportError as exc:
        raise GateRefusal(
            "audio_bed_reuse", "house bed modules failed to import",
            f"{type(exc).__name__}: {exc}",
            "repair house resonance tree / numpy seat") from exc
    return solfeggio_bed, tritonal_enclave


def render_bed(bed: str, path, duration: float | None = None,
               chain: MeasurementChain | None = None,
               _studio=None) -> dict:
    """Render a house bed to WAV, chained.

    bed: 'reading' | 'crown' (solfeggio_bed) | 'tritonal'
    (tritonal_enclave.render_bed, house-verified). Unknown bed
    refuses through the allowlist's spirit: named seats only.
    _studio is a test seam for the gate path, never a fork of
    the render itself.
    """
    request_op("audio_bed_reuse")
    if bed not in BEDS:
        raise GateRefusal(
            "audio_bed_reuse", f"bed {bed!r} is not a seated bed",
            f"seated beds: {list(BEDS)}",
            "name a seated bed, or seat a new bed in resonance")
    solfeggio_bed, tritonal_enclave = _studio or _house_studio()
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    verify = None
    if bed == "tritonal":
        tritonal_enclave.render_bed(path)
        verify = tritonal_enclave.verify_bed(path)
    elif bed == "reading":
        samples = solfeggio_bed.reading_bed(
            duration=duration if duration is not None else 60.0)
        tritonal_enclave.write_bed_wav(path, samples)
    else:  # crown
        samples = solfeggio_bed.crown_pair(
            duration=duration if duration is not None else 13.0)
        tritonal_enclave.write_bed_wav(path, samples)
    data = path.read_bytes()
    chain = chain if chain is not None else MeasurementChain()
    entry = chain.measure_artifact("audio_bed_reuse", data)
    return {"bed": bed, "path": str(path), "bytes": len(data),
            "digest": entry["digest"], "chain_head": entry["head"],
            "tier": entry["tier"], "verify": verify}


def sonify_seats(*args, **kwargs):
    """REFUSED seat, named at its coordinate: no seat->frequency
    law is seated (tuning slice owns pitch). Exists so callers
    meet the gate with reasoning/proof/lift, not an AttributeError
    they might route around with an invented mapping."""
    return request_op("invent_pitch_doctrine")


__all__ = ["BEDS", "render_bed", "sonify_seats"]
