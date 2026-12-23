#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  __INIT__.PY — TRITONAL ENCLAVE, HOUSE REDO, PUBLIC FACE
#  Tritonal Enclave, house redo (Slice C), 2026-12-23.
#
#  "Method of Science, Aim of Religion."
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational •
#  Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: re-exports the five redone modules' seats plus
#  firmware, registers, integration, and the gate apparatus.
#  The sealed repo (~/workspace/Tritonal-Enclave-MAGVS) is a
#  read-only source: read as text, never executed, never
#  modified, never imported. Hardware claims HELD; locked
#  SM-S166V refused; $QIRA real value gated (firmware.py).
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     as per each module. Processes: re-export only.
#    Outputs:    the public names below. Tolerances: per module.
# ═══════════════════════════════════════════════════════════════════

from .core import GateRefusal, MeasurementChain
from .enn_tritonal_triune_flow import (decode_flow192,
                                       decode_frame,
                                       decode_packed64,
                                       encode_flow192,
                                       encode_frame,
                                       encode_packed64)
from .firmware import (Channel, Gate, assert_flash_target_allowed,
                       assert_hardware_claim_measured,
                       assert_qira_value_allowed, cube_address,
                       pack_manifest, unpack_manifest)
from .integration import integration_record
from .registers import (generate_cube_map, generate_register8192,
                        register_counts, write_registers)
from .scalar_vector_matrix_enclave import (Scalar, Vector,
                                           exact_tone,
                                           panel_tone_matrix_exact,
                                           panel_tone_matrix_hz_rounded,
                                           rank_one_residual,
                                           transpose)
from .triune_tritonal_hexagram_trifold import (all_tones_hz,
                                               bin_of_seed,
                                               register_bin,
                                               seed_from_overlay,
                                               seed_overlay,
                                               tone_exact_hz)
from .tritonal_enclave_11cubed import (anchor_toggle,
                                       cube_to_index,
                                       index_to_cube, reflect_axis,
                                       rotate_axes,
                                       seated_domain_counts, signed)
from .tritonal_trinity_tridecim_64 import (bases32,
                                           bases32_to_word, decode,
                                           encode, rgba16,
                                           rgba16_to_word)

__all__ = [name for name in dir() if not name.startswith("_")]

# ── Colophon ───────────────────────────────────────────────────────
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
