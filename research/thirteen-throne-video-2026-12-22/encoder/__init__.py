# 93
# encoder -- Resonantia in-house MP4 encoder seat (Slice B,
# Thirteen-Throne video, XXII December Anno V:xii e.n.).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
# MECHANISM: re-export the seat's public doors from encoder.py.
# DOCTRINE: honest labels only -- 5.1 channel bed, AmbiX
# ambisonics; no Atmos, no THX, no fake Vulkan.
from .encoder import (  # noqa: F401
    BED51_AZIMUTHS, BED51_ORDER, HOUSE, EncoderError,
    ambix_encode, bed51_gains,
    build_ffmpeg_args, claim_court, encode_test_mp4, label_guard,
    probe_toolchain, stereo_gains, verify_mp4, write_wav16,
)
# 93 -- Live, Love, and let Love, Live.
