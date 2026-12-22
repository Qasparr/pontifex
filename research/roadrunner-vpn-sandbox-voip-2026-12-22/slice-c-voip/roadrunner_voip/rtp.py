# 93
# "Method of Science, Aim of Religion."
# ROADRUNNER VoIP -- Slice C: RTP packets, G.711 codecs, jitter buffer seat.
# XXII day of December, Dies Martis, Sol in Capricorn, 2026 e.v.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: RFC 3550 RTP fixed-header build/parse (12-byte header, CSRC
# list, padding and extension refused-or-accounted, never misread), ITU-T
# G.711 mu-law (PCMU, payload type 0) and A-law (PCMA, payload type 8)
# companding implemented sample-by-sample, and a deterministic jitter
# buffer that reorders by 16-bit serial sequence arithmetic, drops
# duplicates and late packets, and declares loss only when depth demands.
# Pure stdlib, no sockets: packets are bytes in memory until a later,
# separately-authorized slice seats a transport.
#
# DOCTRINE: the media seat proves itself on vectors before it carries a
# voice -- silence codes, full-scale codes, monotonic decode, bounded
# round-trip error. Opus is seated in SDP (dynamic PT 111) but its codec
# is NOT-SEATED here: naming a codec in an offer is not implementing it,
# and the seat prints that difference instead of blurring it.
"""RTP packet builder/parser, G.711 mu-law/A-law, jitter buffer."""

from __future__ import annotations

import struct
from dataclasses import dataclass, field

# Payload types seated in the SDP offer (RFC 3551 static + one dynamic).
PT_PCMU = 0
PT_PCMA = 8
PT_OPUS = 111  # dynamic seat; codec NOT-SEATED in this slice


# --------------------------------------------------------------------------
# G.711 mu-law (PCMU)
# --------------------------------------------------------------------------
# MECHANISM: segment companding. Magnitude is biased by 132, the segment
# (exponent) is found against segment-end thresholds, four mantissa bits
# ride below it, and the transmitted byte is the complement of
# sign|exponent|mantissa. Silence therefore transmits 0xFF and full-scale
# positive 0x80 -- the classic vectors the tests pin.
_MULAW_BIAS = 0x84  # 132
_MULAW_CLIP = 32635
_MULAW_SEG_ENDS = (0xFF, 0x1FF, 0x3FF, 0x7FF, 0xFFF, 0x1FFF, 0x3FFF, 0x7FFF)


def mulaw_encode_sample(sample: int) -> int:
    """Encode one signed 16-bit PCM sample to a mu-law byte."""
    if not -32768 <= sample <= 32767:
        raise ValueError(f"PCM sample out of int16 range: {sample}")
    sign = 0x80 if sample < 0 else 0x00
    magnitude = min(abs(sample), _MULAW_CLIP) + _MULAW_BIAS
    exponent = next(
        i for i, end in enumerate(_MULAW_SEG_ENDS) if magnitude <= end
    )
    mantissa = (magnitude >> (exponent + 3)) & 0x0F
    return (~(sign | (exponent << 4) | mantissa)) & 0xFF


def mulaw_decode_sample(code: int) -> int:
    """Decode one mu-law byte to a signed 16-bit PCM sample."""
    if not 0 <= code <= 0xFF:
        raise ValueError(f"mu-law code out of byte range: {code}")
    code = (~code) & 0xFF
    sign = code & 0x80
    exponent = (code >> 4) & 0x07
    mantissa = code & 0x0F
    value = (((mantissa << 3) + _MULAW_BIAS) << exponent) - _MULAW_BIAS
    return -value if sign else value


# --------------------------------------------------------------------------
# G.711 A-law (PCMA)
# --------------------------------------------------------------------------
# MECHANISM: even bits are inverted on the wire (XOR 0x55) so silence is
# 0xD5, not a run of zeros a line could mistake for idle. In the
# un-inverted domain: sign, 3-bit exponent, 4-bit mantissa; the first two
# segments are linear (step 16), then the step doubles per segment.
_ALAW_SEG_ENDS = (256, 512, 1024, 2048, 4096, 8192, 16384, 32768)


def alaw_encode_sample(sample: int) -> int:
    """Encode one signed 16-bit PCM sample to an A-law byte."""
    if not -32768 <= sample <= 32767:
        raise ValueError(f"PCM sample out of int16 range: {sample}")
    sign = 0x80 if sample >= 0 else 0x00
    magnitude = abs(sample)
    exponent = next(
        i for i, end in enumerate(_ALAW_SEG_ENDS) if magnitude < end
    )
    if exponent == 0:
        mantissa = magnitude >> 4
    else:
        mantissa = (magnitude >> (exponent + 3)) - 16
    mantissa = min(mantissa, 0x0F)
    return (sign | (exponent << 4) | mantissa) ^ 0x55


def alaw_decode_sample(code: int) -> int:
    """Decode one A-law byte to a signed 16-bit PCM sample."""
    if not 0 <= code <= 0xFF:
        raise ValueError(f"A-law code out of byte range: {code}")
    code ^= 0x55
    sign = code & 0x80
    exponent = (code >> 4) & 0x07
    mantissa = code & 0x0F
    if exponent == 0:
        value = (mantissa << 4) + 8
    elif exponent == 1:
        value = (mantissa << 4) + 0x108
    else:
        value = ((mantissa << 4) + 0x108) << (exponent - 1)
    return value if sign else -value


# MECHANISM: frame helpers move whole 20 ms frames (160 samples at 8 kHz)
# between little-endian PCM16 and companded bytes. Odd-length PCM is
# refused: half a sample is a framing error, never padded silently.
def _pcm16_samples(data: bytes) -> tuple[int, ...]:
    if len(data) % 2:
        raise ValueError("PCM16 data must be an even number of bytes")
    return struct.unpack(f"<{len(data) // 2}h", data)


def mulaw_encode_pcm16(data: bytes) -> bytes:
    return bytes(mulaw_encode_sample(s) for s in _pcm16_samples(data))


def mulaw_decode_to_pcm16(data: bytes) -> bytes:
    return struct.pack(f"<{len(data)}h", *(mulaw_decode_sample(b) for b in data))


def alaw_encode_pcm16(data: bytes) -> bytes:
    return bytes(alaw_encode_sample(s) for s in _pcm16_samples(data))


def alaw_decode_to_pcm16(data: bytes) -> bytes:
    return struct.pack(f"<{len(data)}h", *(alaw_decode_sample(b) for b in data))


# --------------------------------------------------------------------------
# RTP packet (RFC 3550 §5.1)
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class RtpPacket:
    """One RTP packet. ``payload`` is codec bytes (e.g. 160 mu-law bytes)."""

    payload_type: int
    sequence: int
    timestamp: int
    ssrc: int
    payload: bytes
    marker: bool = False
    csrcs: tuple[int, ...] = ()

    def __post_init__(self) -> None:
        if not 0 <= self.payload_type <= 127:
            raise ValueError(f"payload type out of range: {self.payload_type}")
        if not 0 <= self.sequence <= 0xFFFF:
            raise ValueError(f"sequence out of range: {self.sequence}")
        if not 0 <= self.timestamp <= 0xFFFFFFFF:
            raise ValueError(f"timestamp out of range: {self.timestamp}")
        if not 0 <= self.ssrc <= 0xFFFFFFFF:
            raise ValueError(f"SSRC out of range: {self.ssrc}")
        if len(self.csrcs) > 15:
            raise ValueError("at most 15 CSRCs fit the 4-bit CC field")
        for csrc in self.csrcs:
            if not 0 <= csrc <= 0xFFFFFFFF:
                raise ValueError(f"CSRC out of range: {csrc}")

    def to_bytes(self) -> bytes:
        # V=2, P=0, X=0, CC=len(csrcs); M + PT; seq; timestamp; SSRC.
        first = 0x80 | len(self.csrcs)
        second = (0x80 if self.marker else 0x00) | self.payload_type
        header = struct.pack(
            "!BBHII", first, second, self.sequence, self.timestamp, self.ssrc
        )
        csrc_bytes = b"".join(struct.pack("!I", c) for c in self.csrcs)
        return header + csrc_bytes + self.payload

    @classmethod
    def from_bytes(cls, data: bytes) -> "RtpPacket":
        """Parse, refusing anything the seat cannot account for exactly."""
        if len(data) < 12:
            raise ValueError(f"RTP packet too short: {len(data)} bytes")
        first, second, sequence, timestamp, ssrc = struct.unpack(
            "!BBHII", data[:12]
        )
        version = first >> 6
        if version != 2:
            raise ValueError(f"RTP version must be 2, got {version}")
        has_padding = bool(first & 0x20)
        has_extension = bool(first & 0x10)
        cc = first & 0x0F
        offset = 12 + 4 * cc
        if len(data) < offset:
            raise ValueError("RTP packet truncated inside CSRC list")
        csrcs = tuple(
            struct.unpack("!I", data[12 + 4 * i : 16 + 4 * i])[0]
            for i in range(cc)
        )
        if has_extension:
            # MECHANISM: the extension header (profile + length in 32-bit
            # words) is skipped by its declared length and bounds-checked;
            # its contents are not interpreted by this seat.
            if len(data) < offset + 4:
                raise ValueError("RTP packet truncated inside extension header")
            ext_words = struct.unpack("!H", data[offset + 2 : offset + 4])[0]
            offset += 4 + 4 * ext_words
            if len(data) < offset:
                raise ValueError("RTP packet truncated inside extension body")
        payload = data[offset:]
        if has_padding:
            if not payload:
                raise ValueError("padded RTP packet with no padding count byte")
            pad = payload[-1]
            if pad == 0 or pad > len(payload):
                raise ValueError(f"invalid RTP padding count: {pad}")
            payload = payload[:-pad]
        return cls(
            payload_type=second & 0x7F,
            sequence=sequence,
            timestamp=timestamp,
            ssrc=ssrc,
            payload=payload,
            marker=bool(second & 0x80),
            csrcs=csrcs,
        )


def _serial_diff(a: int, b: int) -> int:
    """RFC 1982 serial difference a-b in 16-bit sequence space."""
    return ((a - b + 0x8000) & 0xFFFF) - 0x8000


# --------------------------------------------------------------------------
# Jitter buffer seat
# --------------------------------------------------------------------------
@dataclass
class JitterBuffer:
    """Reorder buffer: in-order packets out, loss declared, never invented.

    MECHANISM: the first packet seats ``expected``. push() files packets by
    sequence, refusing duplicates and late arrivals (already played past).
    pop() returns the expected packet if present; if it is missing but the
    buffer holds at least ``target_depth`` later packets, the missing
    sequence is declared lost (counted, expected advances) and pop returns
    None for that tick so the caller can conceal -- the buffer itself never
    fabricates audio. Wraparound at 65535 -> 0 is ordinary serial arithmetic.
    """

    target_depth: int = 3
    capacity: int = 50
    _buffer: dict[int, RtpPacket] = field(default_factory=dict)
    _expected: int | None = None
    received: int = 0
    duplicates: int = 0
    late: int = 0
    overflow_dropped: int = 0
    lost_declared: int = 0
    played: int = 0

    def push(self, packet: RtpPacket) -> bool:
        """File a packet; True if seated, False if dropped (and counted)."""
        self.received += 1
        if self._expected is None:
            self._expected = packet.sequence
        if packet.sequence in self._buffer:
            self.duplicates += 1
            return False
        if _serial_diff(packet.sequence, self._expected) < 0:
            self.late += 1
            return False
        if len(self._buffer) >= self.capacity:
            self.overflow_dropped += 1
            return False
        self._buffer[packet.sequence] = packet
        return True

    def pop(self) -> RtpPacket | None:
        """Next in-order packet, or None (waiting, or one tick of loss)."""
        if self._expected is None:
            return None
        packet = self._buffer.pop(self._expected, None)
        if packet is not None:
            self._expected = (self._expected + 1) & 0xFFFF
            self.played += 1
            return packet
        if len(self._buffer) >= self.target_depth:
            # Depth proves the missing packet is not merely reordered.
            self.lost_declared += 1
            self._expected = (self._expected + 1) & 0xFFFF
        return None

    def __len__(self) -> int:
        return len(self._buffer)


# 93 -- Live, Love, and let Love, Live.
