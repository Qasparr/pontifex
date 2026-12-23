#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  RESONANTIA_REGISTRY.PY — RESONANTIA NDK MODULE REGISTRY / ROADMAP
#  Tritonal Enclave fixes (Slice C), 2026-12-23.
#  "Method of Science, Aim of Religion."
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational • Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: registry of the 8 sealed NDK modules with
#  placement (L0 realtime / L2 render), dependencies, and a
#  topological build order. A module may print BUILT only with
#  an artifact hash seated — registry refuses the upgrade
#  without evidence (built != described, 2026-12-22 repair).
#  DOCTRINE: Resonantia NDK DESCRIBED (Slice A row 27); house
#  Resonantia exists Python/Android-suite side. 432 Engine /
#  Tritonal Master, 440 elsewhere (seat 6B) — sealed
#  '440-illusion' dress not carried. Ear verdict founder's.
#  FOUR-ELEMENT: Inputs module seats. Processes validate/order.
#  Outputs roadmap. Tolerances: no BUILT without hash.
# ═══════════════════════════════════════════════════════════════════

from dataclasses import dataclass

PLACEMENTS = ("L0-realtime", "L2-render", "L0+L2")


@dataclass(frozen=True)
class Module:
    name: str
    placement: str
    depends: tuple = ()
    status: str = "DESCRIBED"       # DESCRIBED | BUILT | NOT-SEATED
    artifact_sha256: str = None

    def __post_init__(self):
        if self.placement not in PLACEMENTS:
            raise ValueError(f"placement seat {PLACEMENTS}")
        if self.status == "BUILT" and not self.artifact_sha256:
            raise ValueError(
                f"{self.name}: BUILT requires artifact hash seat; "
                "described is not built (lift: build + hash it)")


MODULES = (
    Module("libresonantia_engine.so", "L0-realtime"),
    Module("autotune-pitch", "L0-realtime", ("libresonantia_engine.so",)),
    Module("equilibrivm-eq", "L0-realtime", ("libresonantia_engine.so",)),
    Module("spatial-binaural", "L0+L2", ("libresonantia_engine.so",)),
    Module("mastering-chain", "L2-render",
           ("equilibrivm-eq", "spatial-binaural")),
    Module("stem-split-karaoke", "L2-render", ("libresonantia_engine.so",)),
    Module("tagger-id3v4", "L2-render"),
    Module("visualizer-vulkan", "L2-render", ("libresonantia_engine.so",)),
)
AUDIO_SEAT = {"api": "Oboe over AAudio", "rate_hz": 48000,
              "mode": "exclusive low-latency MMAP",
              "mix_bus": "64-bit float", "tuning": "432 Engine/"
              "Tritonal Master, 440 elsewhere (seat 6B)"}
BUILD_LANES = {"ndk_pin": "r30 LTS 30.0.16248370", "abi": "arm64-v8a",
               "api": 37, "cmake": "NOT-SEATED", "android_bp": "NOT-SEATED"}


def roadmap(modules=MODULES):
    """Topological order; cycle or unknown dep refuses."""
    names = {m.name for m in modules}
    order, done = [], set()
    pending = list(modules)
    while pending:
        ready = [m for m in pending
                 if all(d in done for d in m.depends)]
        if not ready:
            raise ValueError(f"cycle/unknown dep among "
                             f"{[m.name for m in pending]} "
                             f"(known seats {sorted(names)})")
        for m in ready:
            order.append(m.name); done.add(m.name); pending.remove(m)
    return order


def audit(modules=MODULES):
    return {"modules": len(modules),
            "built": sum(1 for m in modules if m.status == "BUILT"),
            "described": sum(1 for m in modules
                             if m.status == "DESCRIBED"),
            "order": roadmap(modules), "audio": AUDIO_SEAT,
            "build_lanes": BUILD_LANES}

# Colophon: house fixes 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
