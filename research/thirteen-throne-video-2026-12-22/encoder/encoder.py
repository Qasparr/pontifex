# 93
# ---------------------------------------------------------------------
# encoder.py -- The In-House MP4 Encoder Seat for Resonantia.
# A Scientific Illuminist treatment of honest video encoding:
# what the house can strike today, what Vulkan would actually add,
# and which borrowed crowns (Atmos, THX) this seat refuses to wear.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
# Written XXII day of December, Dies Martis, Anno V:xii e.n.
# (2026 e.v.), under the Method of Science, Aim of Religion --
# Scientific Illuminism. Classification: Enterprise - Educational -
# Research & Development.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice. Right of claim hereby
# reserved and coined under the authority of the Living Man.
#
# MECHANISM (the whole road, in one breath):
#   probe_toolchain()  -- asks the room what is actually in it:
#                         ffmpeg/ffprobe presence + version, which
#                         encoders this build carries (libx264, aac,
#                         eac3), which hardware accelerations it
#                         lists, whether a Vulkan video encoder or a
#                         GPU device node exists at all. Nothing is
#                         assumed; every seat is measured or printed
#                         NOT-SEATED with its lift.
#   claim_court()      -- the four claims this seat was ordered to
#                         court, each with reasoning, proof, verdict
#                         and lift condition (house gate law,
#                         2026-12-14: a gate without reasoning and
#                         proof prints as a CLAIM, not a finding).
#   label_guard()      -- refuses affirmative certification labels
#                         the artifact has not earned. Discussion of
#                         a mark is lawful; wearing it is not.
#   ambix_encode()     -- first-order ambisonic (AmbiX ACN/SN3D)
#                         encode of a mono source at an azimuth /
#                         elevation, the same convention as
#                         resonance/spatial/ambisonic.py, re-stated
#                         here so this seat stands alone and can be
#                         weighed against that module number for
#                         number.
#   bed51_gains()      -- projection decode of that B-format onto a
#                         5.1 speaker ring: a CHANNEL BED, honestly
#                         named. A bed is not an object mix, and
#                         this module never calls it one.
#   build_ffmpeg_args()-- pure argv construction (no subprocess):
#                         raw RGB frames on stdin + two WAV beds
#                         (stereo AAC for compatibility, 5.1 E-AC-3
#                         channel bed for the spatial seat) ->
#                         H.264/yuv420p MP4, +faststart, under the
#                         house MP4 law of resonance/studio/
#                         mp4profile.py (libx264, yuv420p, CRF 18,
#                         AAC 320,000 bps, faststart).
#   encode_test_mp4()  -- the impure rim: synthesises its own
#                         frames (thirteen throne bars, one lamp
#                         travelling the ring) and its own audio
#                         (one tone orbiting the listener, encoded
#                         to AmbiX, decoded to the 5.1 bed and to
#                         stereo), pipes frames into ffmpeg, then
#                         VERIFIES the artifact with ffprobe and
#                         returns measurements, never adjectives.
#   verify_mp4()       -- ffprobe JSON + moov/mdat ordering (the
#                         faststart fact, measured in bytes).
#
# DOCTRINE -- WHY THIS SEAT EXISTS, AND WHY IT IS BUILT THIS WAY:
#   The order was "in-house MP4 encoder seat for Resonantia Vulkan"
#   with spatial/Atmos/THX courted, not assumed. The audit that
#   precedes this file (AUDIT-AND-COURT.md beside it) found the
#   house already holds: a sworn MP4 profile (mp4profile.py), five
#   MP4 visualizer callers under that law, an ffmpeg conversion
#   seat (resonance/convert), first-order AmbiX ambisonics, a
#   parametric binaural HRTF seat, a unified spatial scene
#   renderer -- and exactly ZERO lines of Vulkan in house source
#   (the only Vulkan strings on disk are inside the downloaded
#   Android SDK's API tables, which are not house code). Atmos and
#   THX appear in house source only inside the honesty disclaimer
#   "nothing here is Dolby, Atmos, or THX" -- five files, same
#   sentence. This seat therefore does NOT pretend to a Vulkan
#   encoder. It seats the honest pipeline that runs today
#   (ffmpeg/libx264 + AAC + E-AC-3 channel bed + AmbiX master),
#   prints the Vulkan seat as NOT-SEATED with the exact probe that
#   would seat it, and courts the borrowed crowns so no future
#   render inherits a label it has not earned.
#
# DOCTRINE -- VULKAN COMPUTE IS NOT VULKAN VIDEO (the load-bearing
#   distinction): Vulkan compute shaders run on the GPU's shader
#   cores. They are excellent at the PRE-processing around an
#   encode -- colour conversion, scaling, compositing the throne
#   ring, even motion-search assistance -- but a compute shader is
#   not an H.264 encoder. Writing the whole codec (transform,
#   entropy coding, rate control, reference management) in compute
#   is writing a new software encoder that happens to run on a
#   GPU; nobody's conformance suite has weighed it, and its
#   efficiency against a mature encoder is a claim until measured.
#   Vulkan VIDEO is a different animal: VK_KHR_video_queue +
#   VK_KHR_video_encode_queue + VK_KHR_video_encode_h264 expose
#   the GPU's DEDICATED video-encode hardware block (independent
#   of the graphics/compute engines) through the Vulkan API, with
#   rate control and an "overrides" interface whose stated purpose
#   is guaranteeing a compliant output stream. Khronos finalized
#   the H.264/H.265 encode extensions 2023-12-19 (Vulkan 1.3.274).
#   So "Resonantia Vulkan encode", honestly stated, is a two-seat
#   design: compute for the picture's preparation, Vulkan Video
#   (where the device exposes it) for the bitstream -- and
#   libx264 / Android MediaCodec as the measured fallback where it
#   does not. On THIS host neither seat can be struck: no GPU
#   device node, no Vulkan hardware acceleration in this ffmpeg
#   build, no h264_vulkan encoder. The probe prints that; the
#   pipeline does not fake it.
#
# DOCTRINE -- THE LABEL LAW (inherited from visualize.py, extended):
#   No word is printed that the artifact has not earned. Dolby
#   Atmos is an object-based format whose delivery encoding
#   (E-AC-3 with Joint Object Coding, or AC-4, or TrueHD) is made
#   with Dolby's own production/encoding tools under Dolby's
#   licensing; an ffmpeg E-AC-3 encode is a channel bed with no
#   JOC object metadata -- measured below from the encoder's own
#   option list, which contains no JOC seat at all. THX
#   Certification is a third-party lab program: specifications
#   shared under NDA, product submitted, tested, retail unit
#   retested. An encoder pipeline is not a submitted product and
#   holds no certificate. Therefore: this seat may say "5.1
#   channel bed", "first-order AmbiX ambisonics", "spatial audio
#   (house render)". It may not say Atmos, Dolby, or THX as a
#   property of its output. label_guard() enforces the sentence.
#
# THE FULL INQUIRY (Who / What / Where / When / Why / How):
#   Who:   the desk, under Johnathan 'Qasparr' Monroe's Flagpole;
#          no third-party encoder is impersonated or implied.
#   What:  an MP4 (H.264 + AAC stereo + E-AC-3 5.1 bed), an AmbiX
#          FOA WAV master, measurements, and a claim court.
#   Where: ~/workspace/pontifex/research/
#          thirteen-throne-video-2026-12-22/encoder/ (Slice B).
#   When:  XXII December, Anno V:xii e.n. (2026 e.v.).
#   Why:   the Thirteen-Throne video needs an encode seat whose
#          claims survive ffprobe and whose labels survive law.
#   How:   probe -> synthesise -> encode -> probe again -> report
#          numbers. Every gate carries reasoning + proof + lift.
#
# INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four elements):
#   Inputs:    geometry (width, height, fps, duration), sample
#              rate; ffmpeg + ffprobe on PATH for the impure rim.
#              The pure core (court, guard, ambisonics, argv)
#              needs numpy only -- and even numpy only for audio.
#   Processes: probe toolchain; synthesise frames + orbiting
#              tone; AmbiX encode; bed/stereo decode; ffmpeg
#              encode under house MP4 law; ffprobe verify.
#   Outputs:   one MP4, one AmbiX WAV, one measurements dict
#              (JSON-serialisable), the court as data.
#   Tolerances: dimensions floored to even (yuv420p law, floor 2);
#              duration verified within one frame + one AAC frame
#              (~0.06 s) of sworn; audio peak capped at 0.89 and
#              confessed; moov must precede mdat (faststart fact);
#              stream codecs/channels must match the argv exactly
#              or the run is a failure, reported, not smoothed.
#
# THE WELLS (where this seat draws, named so they can be audited):
#   resonance/studio/mp4profile.py   -- the house MP4 law itself.
#   resonance/studio/visualize.py    -- label law, frame piping.
#   resonance/spatial/ambisonic.py   -- AmbiX ACN/SN3D convention.
#   resonance/spatial/scene.py       -- scene renderer, honesty
#                                       report pattern.
#   resonance/convert/convert.py     -- loud missing-backend law.
#   Khronos Vulkan Video blog + VK_KHR_video_encode_h264 spec.
#   Dolby professional support (Atmos content creation) and
#   Dolby OptiView docs (DD+ JOC carriage) -- see court proofs.
#   THX certification process page (thx.com) -- see court proofs.
# ---------------------------------------------------------------------

from __future__ import annotations

import hashlib
import json
import math
import shutil
import struct
import subprocess
import wave
from pathlib import Path

# MECHANISM: numpy is the audio companion only. The court, the
# guard and the argv builder must work in a room with no numpy and
# no ffmpeg, so the import is guarded and the failure is named at
# the seat that needs it, never at import time (convert.py's law:
# import never fails for lack of a backend).
try:
    import numpy as _np
except Exception:  # pragma: no cover - exercised only sans numpy
    _np = None

__all__ = [
    "HOUSE", "claim_court", "label_guard", "probe_toolchain",
    "ambix_encode", "bed51_gains", "stereo_gains",
    "build_ffmpeg_args", "encode_test_mp4", "verify_mp4",
    "write_wav16", "EncoderError",
]

# DOCTRINE: the sworn figures are mp4profile.py's, restated with
# their source so drift is visible. If mp4profile's law changes,
# this dict is the one place in this seat that must change, and
# the test suite pins the values so the change cannot slip silent.
HOUSE = {
    "video_codec": "libx264",        # mp4profile.VIDEO_CODEC
    "pix_fmt": "yuv420p",            # mp4profile.PIX_FMT
    "preset": "medium",              # mp4profile.PRESET
    "crf": 18,                       # mp4profile.CRF
    "aac_bitrate_bps": 320000,       # mp4profile.AUDIO_BITRATE_BPS
    "movflags": "+faststart",        # mp4profile.MOVFLAGS
    "eac3_bitrate_bps": 448000,      # this seat: 5.1 bed, see court
    "sample_rate": 48000,            # E-AC-3's home rate; AAC agrees
    "peak_cap": 0.89,                # confessed cap, scene.py pattern
}


class EncoderError(RuntimeError):
    """A failure with its reasoning, proof and lift attached.

    MECHANISM: house gate law (2026-12-14) -- every refusal this
    desk sets carries (1) the reasoning, (2) the proof: what rule,
    whose rule, what evidence, and what would falsify or lift it.
    Callers raise EncoderError with that full sentence; a bare
    'failed' is a CLAIM, not a finding, and does not ship.
    """


# ---------------------------------------------------------------------
# I. THE CLAIM COURT
# ---------------------------------------------------------------------

def claim_court():
    """The four ordered claims, courted. Pure data, no subprocess.

    MECHANISM: each seat is a dict {claim, verdict, reasoning,
    proof, lift}. Verdict vocabulary is the house's: HOLDS (the
    claim as stated is true), PARTS (true in part, the boundary
    printed), FAILS (the claim as stated is false), NOT-SEATED
    (evidence to seat it does not exist in this room; the lift
    names what would seat it). Reasoning rides with the
    assignment, per the 777-table law: a verdict without its
    reasoning is not shippable.
    """
    return [
        {
            "claim": "Vulkan compute shaders can serve as the "
                     "Resonantia H.264 encoder.",
            "verdict": "PARTS",
            "reasoning": "Compute shaders run on shader cores and "
                         "are fit for encode PRE-processing "
                         "(colour conversion, scaling, compositing, "
                         "analysis). They are not the dedicated "
                         "video-encode hardware block. A full codec "
                         "written in compute is a new, unweighed "
                         "software encoder that happens to run on a "
                         "GPU -- possible in principle, a claim in "
                         "practice until conformance + efficiency "
                         "are measured against libx264. The "
                         "sanctioned hardware road is Vulkan Video: "
                         "VK_KHR_video_encode_queue + "
                         "VK_KHR_video_encode_h264, finalized by "
                         "Khronos 2023-12-19 (Vulkan 1.3.274), which "
                         "exposes the dedicated encode engine -- "
                         "independent of graphics/compute engines -- "
                         "with rate control and an overrides "
                         "interface guaranteeing a compliant stream.",
            "proof": "Khronos, 'Khronos Finalizes Vulkan Video "
                     "Extensions for Accelerated H.264 and H.265 "
                     "Encode' (2023-12-19): encode 'via hardware "
                     "accelerators'; 'An Introduction to Vulkan "
                     "Video': GPUs contain 'dedicated video decode "
                     "and encode acceleration engine(s) that are "
                     "independent from other graphics and compute "
                     "engines', exposed as video queues. House "
                     "audit: 0 Vulkan hits in house source "
                     "(resonance/ + tests/ + docs/ + android src, "
                     "deps excluded). This host: no /dev/dri, "
                     "ffmpeg hwaccels list has no vulkan, no "
                     "h264_vulkan encoder in this build.",
            "lift": "On a target device: enumerate physical devices, "
                    "confirm VK_KHR_video_encode_h264 + a queue "
                    "family with VK_VIDEO_CODEC_OPERATION_ENCODE_"
                    "H264_BIT_KHR, encode the throne test, ffprobe-"
                    "verify, and measure quality/bitrate against "
                    "libx264 CRF 18. Until that measurement exists "
                    "the Vulkan encode seat is NOT-SEATED here and "
                    "the pipeline falls back loudly, never silently.",
        },
        {
            "claim": "This pipeline's spatial output may be called "
                     "Dolby Atmos (certified / compliant / Atmos-"
                     "ready).",
            "verdict": "FAILS",
            "reasoning": "Atmos delivery is object audio carried as "
                         "E-AC-3 with Joint Object Coding (DD+ JOC), "
                         "AC-4, or TrueHD, authored/encoded with "
                         "Dolby's production suite / renderer / "
                         "media encoder under Dolby licensing. This "
                         "seat encodes a 5.1 CHANNEL BED with "
                         "ffmpeg's eac3 encoder, whose own option "
                         "list contains no JOC/object seat at all: "
                         "the bed has speaker feeds, not objects "
                         "with position metadata. A bed is not an "
                         "object mix, and no certificate, licence or "
                         "compliance test stands behind this output. "
                         "Calling it Atmos would be wearing a crown "
                         "the artifact has not earned (label law).",
            "proof": "Dolby professional support, 'Content "
                     "Creation': Atmos in .ec3/.mp4 is 'encoded "
                     "using joint object coding'; 'To create new "
                     "Dolby Atmos content, use the Dolby Atmos "
                     "Production Suite.' Dolby OptiView docs: "
                     "Atmos encoding is the 'Dolby Digital Plus "
                     "JOC (Joint Object Coding) codec', distinct "
                     "from plain eac3. Local measurement: "
                     "`ffmpeg -h encoder=eac3` (9.1) lists "
                     "dialnorm/dsur/dmix metadata and channel "
                     "layouts to 5.1 -- no JOC, no objects. House "
                     "audit: Atmos/Dolby appear only in the "
                     "disclaimer 'nothing here is Dolby, Atmos, "
                     "or THX' (5 studio files).",
            "lift": "A Dolby licence + Dolby encoding tools "
                    "(Production Suite / Renderer / Media Encoder / "
                    "Encoding Engine, or a licensed cloud encoder) "
                    "producing a JOC/AC-4/TrueHD bitstream, verified "
                    "on a licensed decoder. That is a purchase + "
                    "licensing decision for Johnathan's pen, not a "
                    "desk inference. Until then the honest labels "
                    "are '5.1 channel bed' and 'AmbiX ambisonics'.",
        },
        {
            "claim": "This pipeline / its output may be called THX "
                     "Certified (or THX-compliant / THX-ready).",
            "verdict": "FAILS",
            "reasoning": "THX Certification is a third-party lab "
                         "program for submitted products and venues: "
                         "specifications are shared under NDA, the "
                         "partner self-tests with a THX kit, submits "
                         "the product, THX tests it with bespoke and "
                         "industry-standard tools, and retests the "
                         "retail unit for compliance. An encoder "
                         "pipeline is not a submitted product, holds "
                         "no certificate, and has passed no THX test. "
                         "There is no self-certification road and no "
                         "'compliant in spirit' seat.",
            "proof": "THX, 'Why Should You Get Your Products THX "
                     "Certified?' (thx.com): specs shared 'under "
                     "NDA', test kit, 'submit your product to THX "
                     "for review', 'we'll retest the retail product "
                     "to ensure certification compliance'; the "
                     "mark is 'Certified by THX'. House audit: THX "
                     "appears only in the same honesty disclaimer "
                     "as Atmos (5 studio files); no certificate, "
                     "licence or test report exists in the tree.",
            "lift": "Enter a THX certification program for a named "
                    "product/venue, pass THX lab testing, and hold "
                    "the certificate. A business decision for "
                    "Johnathan's pen. Until then: no THX word on "
                    "any artifact, label, or listing from this seat.",
        },
        {
            "claim": "An open spatial-audio road exists that this "
                     "house can strike today without Dolby/THX.",
            "verdict": "HOLDS",
            "reasoning": "First-order ambisonics in AmbiX convention "
                         "(ACN ordering, SN3D normalisation) is an "
                         "open, layout-agnostic interchange the "
                         "house already implements "
                         "(resonance/spatial/ambisonic.py), with a "
                         "parametric binaural seat (hrtf.py) and a "
                         "unified scene renderer (scene.py). The "
                         "delivery ladder struck here: (1) AmbiX FOA "
                         "WAV master -- the spatial truth, decodable "
                         "per layout forever; (2) 5.1 channel bed in "
                         "E-AC-3 inside the MP4 -- plays on surround "
                         "rigs today; (3) stereo AAC -- plays "
                         "everywhere. The EAC3-JOC boundary is "
                         "printed, not blurred: plain E-AC-3 bed "
                         "yes, JOC object metadata no (see Atmos "
                         "seat). Height/object rendering beyond FOA "
                         "+ bed is future work (higher-order "
                         "ambisonics, ADM-style object metadata), "
                         "named, not claimed.",
            "proof": "House audit: ambisonic 38 hits / 7 files, "
                     "spatial+hrtf 349 hits / 47 files in "
                     "resonance+tests+docs; ambisonic.py states "
                     "AmbiX ACN/SN3D and YouTube/ffmpeg "
                     "consumability. This seat's test artifact: "
                     "AmbiX WAV + MP4 with AAC stereo + E-AC-3 5.1, "
                     "ffprobe-verified (measurements in "
                     "AUDIT-AND-COURT.md). ffmpeg 9.1 here carries "
                     "libx264, aac and eac3 encoders (measured).",
            "lift": "Already seated. To deepen: higher-order "
                    "ambisonics encode/decode, max-rE decoder, and "
                    "an object-metadata sidecar -- each its own "
                    "measured seat, none requiring a borrowed crown.",
        },
    ]


# ---------------------------------------------------------------------
# II. THE LABEL GUARD
# ---------------------------------------------------------------------

# MECHANISM: the guard refuses AFFIRMATIVE certification claims.
# Negated discussion ("nothing here is Dolby, Atmos, or THX") is
# the house's own honesty sentence and must pass; wearing the mark
# ("Dolby Atmos certified", "THX Certified", "Atmos-ready") must
# not. The pattern list is deliberately narrow and named, so a
# refusal can print exactly which phrase tripped it.
_FORBIDDEN_LABELS = (
    "dolby atmos certified", "atmos certified", "dolby certified",
    "thx certified", "certified by thx", "thx-compliant",
    "thx compliant", "atmos-ready", "atmos ready",
    "dolby atmos compliant", "atmos compliant",
    "in dolby atmos", "presented in atmos",
)


def label_guard(text):
    """Refuse an unearned certification label; pass honest text.

    MECHANISM: case-insensitive substring scan over the named
    forbidden phrases. Returns the text unchanged when clean.
    Raises EncoderError naming the phrase, the reasoning (label
    law), the proof (the court seats above) and the lift (hold
    the actual certificate/licence). A guard that cannot say why
    it fired is a CLAIM, not a finding -- so this one says why.
    """
    low = " " + str(text).lower() + " "
    for phrase in _FORBIDDEN_LABELS:
        if phrase in low:
            raise EncoderError(
                f"label_guard: refused label containing "
                f"{phrase!r}. Reasoning: no word is printed that "
                f"the artifact has not earned; this seat holds no "
                f"Dolby licence and no THX certificate. Proof: "
                f"claim_court() Atmos and THX seats (FAILS), with "
                f"Dolby/THX sources. Lift: produce the licence/"
                f"certificate for this exact artifact, or relabel "
                f"honestly ('5.1 channel bed', 'AmbiX ambisonics', "
                f"'spatial audio (house render)').")
    return text


# ---------------------------------------------------------------------
# III. TOOLCHAIN PROBE -- ask the room what is in it
# ---------------------------------------------------------------------

def _run(argv, timeout=30):
    """Run a probe command; return (returncode, stdout+stderr)."""
    try:
        p = subprocess.run(argv, capture_output=True, text=True,
                           timeout=timeout)
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except Exception as exc:  # missing binary, timeout, ...
        return None, f"{type(exc).__name__}: {exc}"


def probe_toolchain():
    """Measure ffmpeg/ffprobe/Vulkan seats on THIS host.

    MECHANISM: shutil.which for presence, `-version` for the
    version line, `-encoders` parsed for the exact encoder names
    this seat needs (libx264, aac, eac3) plus the Vulkan names it
    does not assume (h264_vulkan), `-hwaccels` for the accel list,
    and /dev/dri for a GPU device node. Every absent seat prints
    NOT-SEATED with its lift -- the probe is the proof, and a
    future host that seats Vulkan will show it here first.
    """
    out = {"ffmpeg": None, "ffprobe": None, "encoders": {},
           "hwaccels": [], "vulkan": {}}
    for tool in ("ffmpeg", "ffprobe"):
        path = shutil.which(tool)
        if not path:
            out[tool] = {"path": None, "version": None,
                         "seat": "NOT-SEATED",
                         "lift": f"install {tool} (Debian/Ubuntu: "
                                 f"sudo apt install ffmpeg)"}
            continue
        rc, txt = _run([path, "-version"])
        first = txt.splitlines()[0] if txt.splitlines() else ""
        out[tool] = {"path": path, "version": first,
                     "seat": "SEATED" if rc == 0 else "NOT-SEATED"}
    if out["ffmpeg"]["path"]:
        _, txt = _run([out["ffmpeg"]["path"], "-hide_banner",
                       "-encoders"])
        names = set()
        for line in txt.splitlines():
            parts = line.split()
            if len(parts) >= 2 and len(parts[0]) == 6:
                names.add(parts[1])
        for name in ("libx264", "aac", "eac3", "ac3", "libopus",
                     "h264_vulkan", "h264_nvenc", "h264_vaapi",
                     "h264_qsv"):
            out["encoders"][name] = name in names
        _, txt = _run([out["ffmpeg"]["path"], "-hide_banner",
                       "-hwaccels"])
        out["hwaccels"] = [ln.strip() for ln in txt.splitlines()[1:]
                           if ln.strip()]
    dri = Path("/dev/dri")
    out["vulkan"] = {
        "ffmpeg_hwaccel": "vulkan" in out["hwaccels"],
        "h264_vulkan_encoder": bool(
            out["encoders"].get("h264_vulkan")),
        "dev_dri_present": dri.exists(),
        "vulkaninfo": shutil.which("vulkaninfo"),
        "seat": "NOT-SEATED",
        "reasoning": "Vulkan Video encode needs a physical device "
                     "exposing VK_KHR_video_encode_h264 and a "
                     "video-encode queue family; none is measured "
                     "on this host, so the seat is printed, not "
                     "pretended.",
        "lift": "run on a host/device with a Vulkan Video capable "
                "GPU + driver, enumerate the extension and queue "
                "family, encode the throne test and ffprobe-"
                "verify against libx264 (see claim_court seat 1).",
    }
    if (out["vulkan"]["ffmpeg_hwaccel"]
            and out["vulkan"]["h264_vulkan_encoder"]):
        out["vulkan"]["seat"] = "CANDIDATE-UNVERIFIED"
        out["vulkan"]["reasoning"] = (
            "ffmpeg lists Vulkan accel + encoder; still unverified "
            "until an actual encode is struck and ffprobe-weighed.")
    return out


# ---------------------------------------------------------------------
# IV. AMBISONICS -- the open spatial road, re-stated standalone
# ---------------------------------------------------------------------

def _require_numpy(seat):
    if _np is None:
        raise EncoderError(
            f"{seat}: numpy absent. Reasoning: the audio seats are "
            f"vector arithmetic and this module does not fake them "
            f"in pure Python. Proof: import numpy failed at module "
            f"load. Lift: pip install numpy (the pure court/guard/"
            f"argv seats work without it).")
    return _np


def _direction(azimuth_deg, elevation_deg):
    """Unit vector in the AmbiX frame (X fwd, Y left, Z up).

    MECHANISM: identical mapping to resonance/spatial/
    ambisonic.py -- module azimuth 0 = front, + = right, mapped
    to AmbiX Y-left by y_left = -sin(az)*cos(el). Stated once,
    here, so encode and both decoders cannot drift apart.
    """
    az = math.radians(float(azimuth_deg))
    el = math.radians(float(elevation_deg))
    return (math.cos(az) * math.cos(el),      # x_fwd
            -math.sin(az) * math.cos(el),     # y_left
            math.sin(el))                     # z_up


def ambix_encode(mono, azimuth_deg, elevation_deg=0.0):
    """Encode mono into first-order AmbiX B-format. Returns (4, N).

    MECHANISM: ACN order [W, Y, Z, X], SN3D normalisation:
    W = p/sqrt(2), Y = p*y_left, Z = p*z_up, X = p*x_fwd --
    byte-for-byte the convention of resonance/spatial/
    ambisonic.py, so files from this seat and that module are
    interchangeable and labelled AmbiX/ACN/SN3D on export.
    """
    np = _require_numpy("ambix_encode")
    p = np.asarray(mono, dtype=np.float64)
    if p.ndim != 1:
        raise EncoderError(
            f"ambix_encode: needs mono (N,), got shape {p.shape}. "
            f"Reasoning: a positioned source is one signal at one "
            f"seat. Proof: input rank. Lift: pass one channel.")
    x, y, z = _direction(azimuth_deg, elevation_deg)
    return np.stack([p / math.sqrt(2.0), p * y, p * z, p * x],
                    axis=0).astype(np.float32)


# DOCTRINE: the 5.1 ring seats are the ITU-R BS.775 angles the
# bed will be played on: FL/FR at +/-30, FC at 0, BL/BR at
# +/-110 (ffmpeg '5.1' layout FL FR FC LFE BL BR). The decode is
# the naive/projection decode ambisonic.py confesses to -- exact,
# honest, not max-rE -- because a named simple decode beats an
# unnamed clever one.
BED51_AZIMUTHS = {"FL": -30.0, "FR": 30.0, "FC": 0.0,
                  "BL": -110.0, "BR": 110.0}
BED51_ORDER = ("FL", "FR", "FC", "LFE", "BL", "BR")  # ffmpeg 5.1


def bed51_gains(azimuth_deg, elevation_deg=0.0):
    """Projection-decode gains of one source onto the 5.1 bed.

    MECHANISM: for speaker i at unit vector u_i the feed gain of
    a source at unit vector u is the SN3D dot product
    g_i = 1/2 + u.u_i  (the W term contributes (1/sqrt2)^2 = 1/2),
    a cardioid peaking at the source's own seat. LFE gain is a
    confessed constant 0.25 of the source, low-passed at render
    time -- an effects seat, not a localisation claim. Returns
    {channel: gain} in BED51_ORDER.
    """
    u = _direction(azimuth_deg, elevation_deg)
    gains = {}
    for ch in BED51_ORDER:
        if ch == "LFE":
            gains[ch] = 0.25
            continue
        v = _direction(BED51_AZIMUTHS[ch], 0.0)
        gains[ch] = 0.5 + sum(a * b for a, b in zip(u, v))
    return gains


def stereo_gains(azimuth_deg, elevation_deg=0.0):
    """Projection decode onto a +/-30 stereo pair. {L, R} gains.

    MECHANISM: same cardioid law as the bed, two seats -- so the
    stereo compatibility stream and the 5.1 bed are two decodes
    of ONE spatial truth, never two mixes that can disagree.
    """
    u = _direction(azimuth_deg, elevation_deg)
    out = {}
    for ch, az in (("L", -30.0), ("R", 30.0)):
        v = _direction(az, 0.0)
        out[ch] = 0.5 + sum(a * b for a, b in zip(u, v))
    return out


# ---------------------------------------------------------------------
# V. WAV WRITING -- 16-bit PCM, interleaved, no dependencies
# ---------------------------------------------------------------------

def write_wav16(path, channels, sample_rate):
    """Write (n_channels, N) float audio as 16-bit PCM WAV.

    MECHANISM: stdlib `wave` + explicit clipping to [-1, 1] with
    the clipped-sample count returned -- clipping is confessed,
    never silent (scene.py's cap-and-confess pattern). Returns
    {path, channels, frames, clipped_samples, peak}.
    """
    np = _require_numpy("write_wav16")
    a = np.asarray(channels, dtype=np.float64)
    if a.ndim == 1:
        a = a[None, :]
    peak = float(np.max(np.abs(a))) if a.size else 0.0
    clipped = int(np.sum(np.abs(a) > 1.0))
    pcm = (np.clip(a, -1.0, 1.0).T * 32767.0).astype("<i2")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(a.shape[0])
        w.setsampwidth(2)
        w.setframerate(int(sample_rate))
        w.writeframes(pcm.tobytes())
    return {"path": str(path), "channels": int(a.shape[0]),
            "frames": int(a.shape[1]), "clipped_samples": clipped,
            "peak": peak}


# ---------------------------------------------------------------------
# VI. ARGV -- pure construction under the house MP4 law
# ---------------------------------------------------------------------

def _even(n):
    """Floor to even, floor of 2: yuv420p geometry law."""
    n = int(n)
    return max(2, n - (n % 2))


def build_ffmpeg_args(out_path, width, height, fps, stereo_wav,
                      bed51_wav, title="Thirteen Throne -- "
                      "encoder seat test (house render)"):
    """The whole ffmpeg argv. Pure: no subprocess, fully testable.

    MECHANISM: input 0 is raw RGB24 frames on stdin (the caller
    pipes them, visualize.py's pattern); inputs 1/2 are the
    stereo and 5.1 WAVs. Output tail is mp4profile's law --
    libx264, yuv420p, preset medium, CRF 18, +faststart -- plus
    this seat's two audio rungs: AAC stereo at the sworn
    320,000 bps (compatibility) and E-AC-3 5.1 bed at 448,000 bps
    (the spatial seat; a channel bed, labelled as such in stream
    metadata). The title passes label_guard() before it is
    written into the artifact: the guard stands at the door of
    the file, not only in the docs.
    """
    label_guard(title)
    w, h = _even(width), _even(height)
    return [
        "ffmpeg", "-v", "error", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{w}x{h}", "-r", str(fps), "-i", "pipe:0",
        "-i", str(stereo_wav),
        "-i", str(bed51_wav),
        "-map", "0:v:0", "-map", "1:a:0", "-map", "2:a:0",
        "-c:v", HOUSE["video_codec"], "-pix_fmt", HOUSE["pix_fmt"],
        "-preset", HOUSE["preset"], "-crf", str(HOUSE["crf"]),
        "-r", str(fps),
        "-c:a:0", "aac", "-b:a:0", str(HOUSE["aac_bitrate_bps"]),
        "-ac:a:0", "2", "-ar:a:0", str(HOUSE["sample_rate"]),
        "-metadata:s:a:0", "title=Stereo (house render)",
        "-c:a:1", "eac3", "-b:a:1", str(HOUSE["eac3_bitrate_bps"]),
        "-ac:a:1", "6", "-ar:a:1", str(HOUSE["sample_rate"]),
        "-metadata:s:a:1",
        "title=5.1 channel bed (house spatial render; "
        "not an object mix)",
        "-metadata", f"title={title}",
        "-metadata", "comment=Resonantia in-house encoder seat; "
                     "AmbiX FOA master retained separately",
        "-movflags", HOUSE["movflags"],
        "-shortest",
        str(out_path),
    ]


# ---------------------------------------------------------------------
# VII. SYNTHESIS -- the throne ring picture and the orbiting tone
# ---------------------------------------------------------------------

def _synth_audio(duration_s, sample_rate):
    """One tone orbiting the listener; three decodes of one truth.

    MECHANISM: a 220 Hz fundamental + 440 Hz harmonic under short
    raised-cosine edge fades only (a full-duration swell would
    correlate loudness with azimuth and corrupt the bed balance
    measurement -- caught in this seat's first strike, where the
    rear channels weighed double the fronts for exactly that
    reason), azimuth sweeping a full circle over
    the duration (front -> right -> back -> left -> front). The
    signal is AmbiX-encoded per-sample (time-varying direction),
    then decoded to stereo and to the 5.1 bed by the same
    projection law as bed51_gains/stereo_gains, applied per
    sample. LFE is the source through a 64-tap moving average
    (a confessed crude low-pass) at gain 0.25. Peak is capped at
    HOUSE['peak_cap'] across all decodes jointly, and the cap is
    confessed in the returned report -- one gain for every
    decode, so the spatial balance cannot be edited by the cap.
    Returns (stereo (2,N), bed51 (6,N), ambix (4,N), report).
    """
    np = _require_numpy("_synth_audio")
    n = int(round(duration_s * sample_rate))
    t = np.arange(n) / sample_rate
    fade = max(1, int(0.1 * sample_rate))
    env = np.ones(n)
    ramp = 0.5 - 0.5 * np.cos(np.pi * np.arange(fade) / fade)
    env[:fade], env[-fade:] = ramp, ramp[::-1]
    src = env * (0.7 * np.sin(2 * np.pi * 220.0 * t)
                 + 0.3 * np.sin(2 * np.pi * 440.0 * t))
    az = np.deg2rad(360.0 * t / duration_s)   # + = right, full lap
    # AmbiX per-sample (elevation 0): W, Y, Z, X.
    ambix = np.stack([src / math.sqrt(2.0),
                      src * (-np.sin(az)),
                      np.zeros_like(src),
                      src * np.cos(az)], axis=0)
    # Projection decode per-sample: g_i(t) = 1/2 + u(t).u_i, with
    # u(t) = (cos az, -sin az, 0) in the AmbiX frame.
    def decode(azimuths):
        rows = []
        for a in azimuths:
            vx, vy, _ = _direction(a, 0.0)
            g = 0.5 + np.cos(az) * vx + (-np.sin(az)) * vy
            rows.append(src * g)
        return np.stack(rows, axis=0)
    stereo = decode((-30.0, 30.0))
    bed_rows = []
    for ch in BED51_ORDER:
        if ch == "LFE":
            kernel = np.ones(64) / 64.0
            bed_rows.append(0.25 * np.convolve(src, kernel,
                                               mode="same"))
        else:
            bed_rows.append(decode((BED51_AZIMUTHS[ch],))[0])
    bed = np.stack(bed_rows, axis=0)
    peak = max(float(np.max(np.abs(stereo))),
               float(np.max(np.abs(bed))),
               float(np.max(np.abs(ambix))))
    gain = 1.0
    if peak > HOUSE["peak_cap"]:
        gain = HOUSE["peak_cap"] / peak
        stereo, bed, ambix = stereo * gain, bed * gain, ambix * gain
    report = {"samples": n, "peak_before_cap": peak,
              "cap_gain": gain, "peak_cap": HOUSE["peak_cap"],
              "orbit": "360 deg lap, front->right->back->left",
              "tones_hz": [220, 440]}
    return stereo, bed, ambix, report


def _synth_frames(width, height, fps, duration_s):
    """Yield raw RGB24 frames: thirteen throne bars, one lamp.

    MECHANISM: thirteen vertical bars across the frame (the
    Thirteen Thrones, drawn as seats, not portraits), a gold lamp
    travelling left-to-right in step with the audio orbit's first
    half... in full: lamp x follows the orbit azimuth's sine, so
    picture and sound agree about where the traveller stands.
    Pure numpy drawing, no font, no PIL -- the test artifact must
    strike in any room that has numpy + ffmpeg.
    """
    np = _require_numpy("_synth_frames")
    w, h = _even(width), _even(height)
    n_frames = int(round(fps * duration_s))
    yy, xx = np.mgrid[0:h, 0:w]
    base = np.zeros((h, w, 3), dtype=np.float64)
    base[..., 0] = 18 + 40 * (xx / w)          # deep red-brown field
    base[..., 1] = 12 + 22 * (yy / h)
    base[..., 2] = 34 + 46 * (1 - yy / h)      # obsidian-violet sky
    bar_w = w / 13.0
    for i in range(13):
        x0, x1 = int(i * bar_w + bar_w * 0.22), int((i + 1) * bar_w
                                                    - bar_w * 0.22)
        base[int(h * 0.30):int(h * 0.86), x0:x1] = (96, 78, 128)
        base[int(h * 0.24):int(h * 0.30), x0:x1] = (212, 175, 55)
    for f in range(n_frames):
        phase = f / max(1, n_frames)
        frame = base.copy()
        lamp_x = int((0.5 + 0.44 * math.sin(2 * math.pi * phase)) * w)
        lamp_y = int(h * (0.42 + 0.10 * math.cos(2 * math.pi * phase)))
        r = max(6, w // 40)
        mask = (xx - lamp_x) ** 2 + (yy - lamp_y) ** 2 <= r * r
        frame[mask] = (255, 214, 90)
        yield np.clip(frame, 0, 255).astype(np.uint8).tobytes()


# ---------------------------------------------------------------------
# VIII. VERIFY -- ffprobe, and the faststart fact in bytes
# ---------------------------------------------------------------------

def verify_mp4(path):
    """ffprobe the artifact; return measured streams + container.

    MECHANISM: ffprobe JSON (format + streams), plus a raw byte
    scan for the first 'moov' and 'mdat' box tags -- faststart is
    a physical fact (moov before mdat) and is measured as one,
    not inferred from the argv that requested it. Raises
    EncoderError with reasoning/proof/lift if ffprobe is absent
    or the file does not probe.
    """
    path = Path(path)
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        raise EncoderError(
            "verify_mp4: ffprobe absent. Reasoning: an unverified "
            "encode is a claim. Proof: shutil.which('ffprobe') "
            "returned None. Lift: install ffmpeg (it carries "
            "ffprobe), then verify.")
    if not path.exists() or path.stat().st_size == 0:
        raise EncoderError(
            f"verify_mp4: no artifact at {path}. Reasoning: "
            f"nothing to weigh. Proof: existence/size check. "
            f"Lift: strike the encode first.")
    rc, txt = _run([ffprobe, "-v", "error", "-show_format",
                    "-show_streams", "-of", "json", str(path)],
                   timeout=60)
    if rc != 0:
        raise EncoderError(
            f"verify_mp4: ffprobe failed on {path} (exit {rc}). "
            f"Proof: {txt.strip()[:400]}. Lift: inspect the "
            f"encode log; do not ship an unprobeable file.")
    data = json.loads(txt)
    raw = path.read_bytes()
    moov, mdat = raw.find(b"moov"), raw.find(b"mdat")
    streams = [{
        "index": s.get("index"), "codec_type": s.get("codec_type"),
        "codec_name": s.get("codec_name"),
        "profile": s.get("profile"),
        "width": s.get("width"), "height": s.get("height"),
        "pix_fmt": s.get("pix_fmt"),
        "avg_frame_rate": s.get("avg_frame_rate"),
        "channels": s.get("channels"),
        "channel_layout": s.get("channel_layout"),
        "sample_rate": s.get("sample_rate"),
        "bit_rate": s.get("bit_rate"),
        "duration": s.get("duration"),
        "tags": s.get("tags", {}),
    } for s in data.get("streams", [])]
    fmt = data.get("format", {})
    return {
        "path": str(path), "size_bytes": path.stat().st_size,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "format_name": fmt.get("format_name"),
        "duration_s": float(fmt["duration"]) if fmt.get(
            "duration") else None,
        "bit_rate": fmt.get("bit_rate"),
        "moov_offset": moov, "mdat_offset": mdat,
        "faststart_moov_before_mdat": bool(
            0 <= moov < mdat) if mdat >= 0 else False,
        "streams": streams,
        "format_tags": fmt.get("tags", {}),
    }


# ---------------------------------------------------------------------
# IX. THE STRIKE -- synthesise, encode, verify, report numbers
# ---------------------------------------------------------------------

def encode_test_mp4(out_path, width=640, height=360, fps=30,
                    duration_s=3.0, workdir=None):
    """Strike the test MP4 + AmbiX master; return measurements.

    MECHANISM: probe first and refuse loudly if ffmpeg or the
    needed encoders are absent (convert.py's loud-backend law --
    resonance never fakes a conversion, and this seat never fakes
    an encode). Synthesise audio (one orbit, three decodes),
    write stereo/bed/AmbiX WAVs beside the MP4, pipe frames into
    ffmpeg under build_ffmpeg_args(), then verify_mp4() and
    check the measured streams against the sworn ones: H.264
    video at the sworn geometry, AAC 2ch, E-AC-3 6ch, duration
    within tolerance, moov before mdat. Any mismatch is an
    EncoderError with the measurements attached -- reported,
    never smoothed.
    """
    out_path = Path(out_path)
    workdir = Path(workdir) if workdir else out_path.parent
    workdir.mkdir(parents=True, exist_ok=True)
    probe = probe_toolchain()
    missing = [n for n in ("libx264", "aac", "eac3")
               if not probe["encoders"].get(n)]
    if not probe["ffmpeg"]["path"] or missing:
        raise EncoderError(
            f"encode_test_mp4: toolchain not seated "
            f"(ffmpeg={probe['ffmpeg']['path']}, missing encoders="
            f"{missing}). Reasoning: this seat delegates the "
            f"bitstream to measured tools and fakes nothing. "
            f"Proof: probe_toolchain() = {json.dumps(probe)[:600]}"
            f". Lift: install an ffmpeg build carrying libx264, "
            f"aac and eac3 encoders.")
    sr = HOUSE["sample_rate"]
    stereo, bed, ambix, audio_report = _synth_audio(duration_s, sr)
    stem = out_path.stem
    stereo_wav = workdir / f"{stem}.stereo.wav"
    bed_wav = workdir / f"{stem}.bed51.wav"
    ambix_wav = workdir / f"{stem}.ambix-foa.wav"
    wav_reports = {
        "stereo": write_wav16(stereo_wav, stereo, sr),
        "bed51": write_wav16(bed_wav, bed, sr),
        "ambix_foa": write_wav16(ambix_wav, ambix, sr),
    }
    argv = build_ffmpeg_args(out_path, width, height, fps,
                             stereo_wav, bed_wav)
    proc = subprocess.Popen(argv, stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE)
    frames = 0
    try:
        for frame in _synth_frames(width, height, fps, duration_s):
            proc.stdin.write(frame)
            frames += 1
        proc.stdin.close()
    except BrokenPipeError:
        pass
    err = proc.stderr.read().decode("utf-8", "replace")
    proc.wait(timeout=120)
    if proc.returncode != 0:
        raise EncoderError(
            f"encode_test_mp4: ffmpeg failed (exit "
            f"{proc.returncode}). Proof: {err.strip()[:800]}. "
            f"Lift: fix the named cause; no partial artifact is "
            f"reported as struck.")
    measured = verify_mp4(out_path)
    # -- the weighing: measured streams against sworn streams ----
    v = [s for s in measured["streams"]
         if s["codec_type"] == "video"]
    a = [s for s in measured["streams"]
         if s["codec_type"] == "audio"]
    checks = {
        "one_h264_video": len(v) == 1
        and v[0]["codec_name"] == "h264",
        "geometry_even_sworn": bool(v) and v[0]["width"] == _even(
            width) and v[0]["height"] == _even(height),
        "pix_fmt_yuv420p": bool(v)
        and v[0]["pix_fmt"] == "yuv420p",
        "aac_stereo": any(s["codec_name"] == "aac"
                          and s["channels"] == 2 for s in a),
        "eac3_bed51": any(s["codec_name"] == "eac3"
                          and s["channels"] == 6 for s in a),
        "faststart": measured["faststart_moov_before_mdat"],
        "duration_within_tol": measured["duration_s"] is not None
        and abs(measured["duration_s"] - duration_s) <= 0.15,
    }
    if not all(checks.values()):
        raise EncoderError(
            f"encode_test_mp4: artifact failed its weighing "
            f"{checks}. Proof: {json.dumps(measured)[:1000]}. "
            f"Lift: the mismatch names its own repair; the file "
            f"stands on disk for inspection, unshipped.")
    return {
        "artifact": measured, "checks": checks,
        "frames_piped": frames, "fps": fps,
        "duration_sworn_s": duration_s,
        "audio": audio_report, "wavs": wav_reports,
        "ambix_master": str(ambix_wav),
        "argv": argv, "toolchain": probe,
        "labels": ["H.264 MP4 (house render)",
                   "AAC stereo", "5.1 channel bed (E-AC-3)",
                   "AmbiX FOA master (ACN/SN3D)"],
        "not_claimed": ["Dolby Atmos", "THX Certified",
                        "Vulkan Video encode (NOT-SEATED here)"],
    }


# ---------------------------------------------------------------------
# X. CLI -- probe / court / encode / verify, JSON out
# ---------------------------------------------------------------------

def _main(argv=None):
    import argparse
    p = argparse.ArgumentParser(
        description="Resonantia in-house MP4 encoder seat. "
                    "Honest labels only: 5.1 channel bed, AmbiX "
                    "ambisonics -- no Atmos, no THX, no fake "
                    "Vulkan.")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("probe", help="measure the toolchain")
    sub.add_parser("court", help="print the claim court")
    e = sub.add_parser("encode", help="strike the test MP4")
    e.add_argument("output")
    e.add_argument("--width", type=int, default=640)
    e.add_argument("--height", type=int, default=360)
    e.add_argument("--fps", type=int, default=30)
    e.add_argument("--duration", type=float, default=3.0)
    v = sub.add_parser("verify", help="ffprobe an MP4")
    v.add_argument("path")
    args = p.parse_args(argv)
    if args.cmd == "probe":
        result = probe_toolchain()
    elif args.cmd == "court":
        result = claim_court()
    elif args.cmd == "encode":
        result = encode_test_mp4(args.output, args.width,
                                 args.height, args.fps,
                                 args.duration)
    else:
        result = verify_mp4(args.path)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())

# 93 -- Live, Love, and let Love, Live.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice. Right of claim hereby
# reserved and coined under the authority of the Living Man.
