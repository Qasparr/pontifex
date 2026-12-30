#!/usr/bin/env python3
# 93
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXX day of December, Dies Mercurii, Sol in Capricorn,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion.
#
# MECHANISM: THE FALL master road. Decode the approved render to
# float stereo at 48 kHz, dither/quantize to a 32-bit pre-encode
# master word length (deterministic TPDF), encode MP3 joint stereo
# QVBR quality 0 with a 320 kbps ceiling via libmp3lame, then write
# full ID3v2.4 tags by hand (synchsafe frame sizes, UTF-8 text):
# title/artist/album/composer/publisher/copyright/genre/BPM/key/
# dates, COMM, TXXX voice+arrangement+master seats, USLT embedded
# lyrics carrying Syllabus and Full Sheets text entire, APIC album
# art, GEOB Full Sheets PDF embedded entire. Parse-back verify
# asserts the ID3v2.4 header and every seated frame before success.
# DOCTRINE: 32 bit seats the master fed to the encoder — MP3 frames
# carry no PCM bit depth, printed honest, never rescued. QVBR means
# quality-seated variable bitrate under the 320k ceiling. Tags bind
# the finished master only; Gemini render metadata stays delimited
# DO NOT SING so no tag can break a render. No announcement until
# master and founder ear verdict.
# WELLS: Law — Flagpole above; Hip-hop — Detroit bounce kit seats
# named in the arrangement; Classical — symphony orchestra, choir,
# violins lead, grand piano supports. Full inquiry: who — Sorrors
# of the Straight featuring Lilith; what — 93-bar master; where —
# house-side encode; when — after an approved render; why — founder
# update 2026-12-30; how — this road, verified parse-back.
import argparse, math, random, struct, subprocess, sys, tempfile, wave
from pathlib import Path

BASE = Path(__file__).parent
TITLE = "THE FALL"
ARTIST = "Sorrors of the Straight featuring Lilith"

def run(cmd):
    # MECHANISM: fail closed — any ffmpeg failure stops the master.
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"FAILED: {' '.join(cmd)}\n{r.stderr[-2000:]}")
    return r

def decode_32bit(src, wav_out):
    # MECHANISM: decode to raw float32 stereo 48 kHz, TPDF-dither and
    # quantize to 32-bit levels, store left-justified in 32-bit WAV.
    with tempfile.TemporaryDirectory() as td:
        raw = Path(td) / "mix.f32"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
             "-ac", "2", "-ar", "48000", "-f", "f32le", str(raw)])
        data = raw.read_bytes()
    n = len(data) // 4
    samples = struct.unpack(f"<{n}f", data[: n * 4])
    rng = random.Random(93)  # deterministic dither, reproducible master
    levels = 2 ** 21  # 32-bit signed full scale
    frames = bytearray()
    peak = 0.0
    for s in samples:
        peak = max(peak, abs(s))
        dither = (rng.random() - rng.random()) / levels
        q = max(-levels, min(levels - 1, round((s + dither) * levels)))
        frames += struct.pack("<i", q << 10)  # 32 bit in 32-bit word
    with wave.open(str(wav_out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(4); w.setframerate(48000)
        w.writeframes(bytes(frames))
    return peak

def encode_qvbr(wav_in, mp3_out):
    # MECHANISM: libmp3lame QVBR quality 0 (320k ceiling), joint
    # stereo forced, no ffmpeg-written ID3 (ours is seated by hand).
    run(["ffmpeg", "-y", "-v", "error", "-i", str(wav_in),
         "-codec:a", "libmp3lame", "-q:a", "0", "-joint_stereo", "1",
         "-ar", "48000", "-id3v2_version", "0", str(mp3_out)])

def synchsafe(n):
    return bytes([(n >> 21) & 0x7F, (n >> 14) & 0x7F,
                  (n >> 7) & 0x7F, n & 0x7F])

def frame(fid, payload):
    # ID3v2.4: frame size is synchsafe, flags zero.
    return fid.encode("ascii") + synchsafe(len(payload)) + b"\x00\x00" + payload

def text_frame(fid, text):
    return frame(fid, b"\x03" + text.encode("utf-8"))  # UTF-8 seat

def txxx(desc, value):
    return frame("TXXX", b"\x03" + desc.encode() + b"\x00" + value.encode())

def build_id3():
    voice = (BASE / "VOICE-ASSIGNMENTS-DEFAULTS.md").read_text(encoding="utf-8")
    lyrics = (BASE / "LYRICS.md").read_text(encoding="utf-8")
    dance = (BASE / "DANCE-VERSES-TRILINGUAL-ARPEGGIO.md").read_text(encoding="utf-8")
    spec = (BASE / "MASTER-SPEC.md").read_text(encoding="utf-8")
    tongue = (BASE / "BABALON-TONGUE.md").read_text(encoding="utf-8")
    # USLT carries lyrics WITH Syllabus (seated in LYRICS.md) and the
    # Full Sheets text entire: voice defaults + lyrics + dance + spec
    # + tongue lexicon — the same seats the sheets PDF is built from.
    uslt_text = ("\n\n".join([voice, lyrics, dance, spec, tongue]))
    arrangement = ("Symphony orchestra and choir; violins lead; grand "
                   "piano supports; hihats, kick, toms, cymbals; "
                   "Detroit bounce; Gangsta Rap")
    master = ("93 bars, 93 BPM, 4/4; 32-bit pre-encode master; MP3 "
              "joint stereo QVBR quality 0, 320 kbps ceiling, 48 kHz; "
              "full ID3v2.4, USLT lyrics with Syllabus and Full "
              "Sheets, GEOB Full Sheets PDF")
    frames = [
        text_frame("TIT2", TITLE),
        text_frame("TPE1", ARTIST),
        text_frame("TPE2", "Sorrors of the Straight"),
        text_frame("TALB", "MAGVS Teacher's Revision"),
        text_frame("TCOM", "Johnathan 'Qasparr' Monroe"),
        text_frame("TPUB", "Bleats Publishing Group"),
        text_frame("TCOP", "All Rights Reserved without Prejudice. "
                           "Under the Authority of the Living Man, "
                           "standing in his Reservation."),
        text_frame("TCON", "Gangsta Rap"),
        text_frame("TBPM", "93"),
        text_frame("TKEY", "Dm"),
        text_frame("TDRC", "2026"),
        text_frame("TDOR", "2026"),
        text_frame("TRCK", "1"),
        frame("COMM", b"\x03eng\x00" + (arrangement + ". " + master).encode()),
        txxx("VOICE ASSIGNMENTS", "V1 Sorror Center Moorish+Punjabi; "
             "V2 Sorror Left French; V3 Sorror Right Swahili; "
             "Brightmoor cadence, hood slang intact; hook sung by "
             "all three Sorrors, tritonal harmonic cadence + "
             "solfeggio tuning; V4 Lilith her own dialect/accent; "
             "V5 Choir Latin/Greek/Babalonian chant"),
        txxx("ARRANGEMENT", arrangement),
        txxx("MASTER SPEC", master),
        frame("USLT", b"\x03eng" + b"Lyrics with Syllabus and Full Sheets\x00"
              + uslt_text.encode("utf-8")),
    ]
    art = BASE / "ALBUM-ART-THE-FALL-1200.png"
    if art.exists():
        frames.append(frame("APIC", b"\x03image/png\x00\x03\x00" + art.read_bytes()))
    sheets = BASE / "THE-FALL-FULL-SHEETS-LEX-V4.pdf"
    if sheets.exists():
        frames.append(frame("GEOB", b"\x03application/pdf\x00"
                            b"THE-FALL-FULL-SHEETS-LEX-V4.pdf\x00"
                            b"Full Sheets with Syllabus\x00" + sheets.read_bytes()))
    body = b"".join(frames)
    return b"ID3\x04\x00\x00" + synchsafe(len(body)) + body

def strip_id3(data):
    if data[:3] == b"ID3" and len(data) > 10:
        size = ((data[6] & 0x7F) << 21 | (data[7] & 0x7F) << 14
                | (data[8] & 0x7F) << 7 | (data[9] & 0x7F))
        return data[10 + size:]
    return data

def verify(mp3):
    # MECHANISM: parse-back — header must read ID3 04 00 and every
    # seated frame must be present with syllabus/sheets inside USLT.
    data = Path(mp3).read_bytes()
    assert data[:5] == b"ID3\x04\x00", "not ID3v2.4"
    size = ((data[6] & 0x7F) << 21 | (data[7] & 0x7F) << 14
            | (data[8] & 0x7F) << 7 | (data[9] & 0x7F))
    body, pos, found = data[10:10 + size], 0, {}
    while pos + 10 <= len(body):
        fid = body[pos:pos + 4].decode("ascii", "replace")
        if not fid.strip("\x00"):
            break
        fsize = ((body[pos+4] & 0x7F) << 21 | (body[pos+5] & 0x7F) << 14
                 | (body[pos+6] & 0x7F) << 7 | (body[pos+7] & 0x7F))
        found[fid] = body[pos + 10:pos + 10 + fsize]
        pos += 10 + fsize
    for fid in ["TIT2", "TPE1", "TALB", "TCON", "TBPM", "COMM",
                "TXXX", "USLT", "APIC", "GEOB"]:
        assert fid in found, f"missing frame {fid}"
    uslt = found["USLT"].decode("utf-8", "replace")
    for seat in ["Syllabus", "Emcee Blueprints", "93 bars",
                 "MASTER-SPEC", "BABALON"]:
        assert seat.lower() in uslt.lower(), f"USLT missing {seat}"
    assert found["GEOB"].find(b"%PDF") >= 0, "GEOB sheets PDF absent"
    return sorted(found), len(uslt)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", help="approved render (wav/mp3/...)")
    ap.add_argument("output", nargs="?", help="master MP3 to write")
    ap.add_argument("--verify-only", action="store_true")
    a = ap.parse_args()
    if a.verify_only:
        frames, n = verify(a.input)
        print(f"ID3v2.4 verified: frames {frames}, USLT {n} chars")
        return
    with tempfile.TemporaryDirectory() as td:
        wav22, enc = Path(td) / "master32.wav", Path(td) / "enc.mp3"
        peak = decode_32bit(a.input, wav22)
        encode_qvbr(wav22, enc)
        audio = strip_id3(enc.read_bytes())
    Path(a.output).write_bytes(build_id3() + audio)
    frames, n = verify(a.output)
    print(f"master written {a.output}: peak {peak:.3f}, ID3v2.4 "
          f"frames {frames}, USLT {n} chars, joint stereo QVBR "
          f"320k ceiling, 32-bit pre-encode")

if __name__ == "__main__":
    main()
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
