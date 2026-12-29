#!/usr/bin/env python3
# 93. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EVOKE audible response — CONSTRUCTED prototype, tier marked, revisable.
# MECHANISM: deterministic 3-note motif rooted at MIDI 58 (= EVOKE ordinal
# 58, computed in weigh.py), sine+harmonic, exp decay, peak capped 0.5,
# rendered through Resonantia's own resonance.core.io.write_wav.
# DOCTRINE: fail-closed — no authority-presence record (seat 7) or no
# opt-in (seat 10 lift = founder order) => silence + refusal record,
# never a sound. No sensor, no voice, no claim of hearing.
# Method of Science, Aim of Religion.
import sys, json, math
sys.path.insert(0, "/home/hatch/workspace/resonance")
import numpy as np
from resonance.core.io import write_wav, read_wav
from resonance.core.notes import note_to_midi  # noqa: F401  (house pitch seat)

SR, PEAK_CAP, DUR_CAP = 44100, 0.5, 2.0
ROOT_MIDI = 58  # EVOKE = 58 ordinal; Bb3

def evoke(event, authority_record=None, opt_in=False):
    """Return (buffer float32 mono, record dict). Fail-closed."""
    rec = {"seat": 10, "verb": "EVOKE", "event": event, "tier": "CONSTRUCTED"}
    if not opt_in:
        return np.zeros(0, np.float32), {**rec, "verdict": "REFUSED",
               "reason": "opt_in absent; lift = founder order (seat 10)"}
    if not authority_record or "presence" not in authority_record:
        return np.zeros(0, np.float32), {**rec, "verdict": "REFUSED",
               "reason": "authority-presence unrecorded (seat 7 synergy default)"}
    notes = [ROOT_MIDI, ROOT_MIDI + 7, ROOT_MIDI + 12]  # root, fifth, octave
    seg = int(0.45 * SR); buf = np.zeros(seg * 3, np.float64)
    for i, m in enumerate(notes):
        f = 440.0 * 2 ** ((m - 69) / 12)
        t = np.arange(seg) / SR
        tone = np.sin(2*np.pi*f*t) + 0.3*np.sin(4*np.pi*f*t)
        buf[i*seg:(i+1)*seg] += tone * np.exp(-t/0.18) * (1-np.exp(-t/0.005))
    buf *= PEAK_CAP / max(1e-9, np.max(np.abs(buf)))
    assert len(buf)/SR <= DUR_CAP and np.max(np.abs(buf)) <= PEAK_CAP + 1e-9
    return buf.astype(np.float32), {**rec, "verdict": "SOUNDED",
           "presence": authority_record["presence"], "notes_midi": notes,
           "duration_s": round(len(buf)/SR, 3),
           "peak": round(float(np.max(np.abs(buf))), 4),
           "rms": round(float(np.sqrt(np.mean(buf**2))), 4)}

if __name__ == "__main__":
    tests = []
    b, r = evoke("test-no-optin"); tests.append(("no opt-in => silence", len(b) == 0 and r["verdict"] == "REFUSED"))
    b, r = evoke("test-no-authority", opt_in=True); tests.append(("no authority => silence", len(b) == 0))
    b, r = evoke("seat-10-demo", {"presence": "recorded-synergy-default"}, opt_in=True)
    tests.append(("opt-in+authority => sounded", len(b) > 0 and r["peak"] <= PEAK_CAP))
    write_wav("/tmp/slice-b/evoke-demo.wav", b, SR)
    back, sr = read_wav("/tmp/slice-b/evoke-demo.wav")
    tests.append(("wav round-trip via Resonantia io", sr == SR and len(back) == len(b)))
    print(json.dumps(r, indent=1))
    for name, ok in tests: print(("PASS " if ok else "FAIL ") + name)
    assert all(ok for _, ok in tests)
