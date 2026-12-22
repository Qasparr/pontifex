# 93
# ---------------------------------------------------------------------
# test_encoder.py -- weighing the encoder seat.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
# Written XXII day of December, Dies Martis, Anno V:xii e.n.
# (2026 e.v.), under the Method of Science, Aim of Religion --
# Scientific Illuminism.
#
# MECHANISM: two rings of tests. The pure ring (court, guard,
# ambisonics, gains, argv) runs with no ffmpeg in the room -- the
# law can be weighed anywhere. The impure ring strikes a real 1 s
# MP4 and ffprobe-weighs it, skipped loudly (not silently) when
# ffmpeg/libx264/aac/eac3 are absent.
# DOCTRINE: a test that cannot fail is a claim, not a proof. Each
# test names the falsifier it stands against.
# Inputs: encoder.py. Processes: pytest. Outputs: pass/fail with
#   coordinates. Tolerances: float gains exact to 1e-9 (closed
#   form), duration within 0.15 s (frame + AAC frame), geometry
#   exact integers.
# ---------------------------------------------------------------------

import math
import shutil
import subprocess

import pytest

import encoder as enc


# -- the court -------------------------------------------------------

def test_court_has_four_seats_with_reasoning_proof_lift():
    court = enc.claim_court()
    assert len(court) == 4
    for seat in court:
        assert seat["verdict"] in ("HOLDS", "PARTS", "FAILS",
                                   "NOT-SEATED")
        for key in ("claim", "reasoning", "proof", "lift"):
            assert len(seat[key]) > 40, (seat["claim"], key)


def test_court_verdicts_are_the_honest_ones():
    verdicts = [s["verdict"] for s in enc.claim_court()]
    # Vulkan compute = PARTS; Atmos label = FAILS; THX = FAILS;
    # open spatial road = HOLDS. Order is the ordered order.
    assert verdicts == ["PARTS", "FAILS", "FAILS", "HOLDS"]


# -- the label guard -------------------------------------------------

@pytest.mark.parametrize("bad", [
    "Now in Dolby Atmos", "THX Certified sound",
    "Atmos-ready mix", "certified by THX",
    "Dolby Atmos compliant render",
])
def test_label_guard_refuses_unearned_crowns(bad):
    with pytest.raises(enc.EncoderError) as e:
        enc.label_guard(bad)
    assert "Lift:" in str(e.value)  # gate carries its lift


@pytest.mark.parametrize("good", [
    "5.1 channel bed (house spatial render)",
    "nothing here is Dolby, Atmos, or THX",
    "AmbiX FOA ambisonics, ACN/SN3D",
    "spatial audio (house render)",
])
def test_label_guard_passes_honest_labels(good):
    assert enc.label_guard(good) == good


# -- ambisonics: the convention, weighed -----------------------------

def test_ambix_front_source():
    np = pytest.importorskip("numpy")
    b = enc.ambix_encode(np.ones(4), azimuth_deg=0.0)
    w, y, z, x = [float(v) for v in b[:, 0]]
    assert w == pytest.approx(1 / math.sqrt(2))
    assert y == pytest.approx(0.0, abs=1e-7)   # front: no Y
    assert z == pytest.approx(0.0, abs=1e-7)
    assert x == pytest.approx(1.0)             # all forward


def test_ambix_right_source_y_is_negative():
    # AmbiX Y points LEFT; a right source must weigh negative Y.
    # This is the sign error that corrupts every render if flipped.
    np = pytest.importorskip("numpy")
    b = enc.ambix_encode(np.ones(2), azimuth_deg=90.0)
    assert float(b[1, 0]) == pytest.approx(-1.0, abs=1e-6)
    assert float(b[3, 0]) == pytest.approx(0.0, abs=1e-6)


def test_ambix_rejects_non_mono():
    np = pytest.importorskip("numpy")
    with pytest.raises(enc.EncoderError):
        enc.ambix_encode(np.ones((2, 8)), 0.0)


def test_bed51_cardioid_peaks_at_own_seat():
    g = enc.bed51_gains(azimuth_deg=30.0)      # at FR's seat
    assert g["FR"] == pytest.approx(1.5)       # 1/2 + cos(0)
    assert g["FR"] > g["FC"] > g["FL"] > g["BL"]
    assert g["LFE"] == 0.25                    # confessed constant
    assert list(g) == list(enc.BED51_ORDER)


def test_stereo_gains_mirror():
    left = enc.stereo_gains(-90.0)
    right = enc.stereo_gains(90.0)
    assert left["L"] == pytest.approx(right["R"])
    assert left["L"] > left["R"]


# -- argv: the house law, pinned -------------------------------------

def test_argv_carries_house_mp4_law():
    argv = enc.build_ffmpeg_args("out.mp4", 641, 361, 30,
                                 "s.wav", "b.wav")
    joined = " ".join(argv)
    assert "libx264" in argv and "yuv420p" in argv
    assert argv[argv.index("-crf") + 1] == "18"
    assert argv[argv.index("-b:a:0") + 1] == "320000"
    assert argv[argv.index("-b:a:1") + 1] == "448000"
    assert "+faststart" in argv
    assert "640x360" in argv          # odd geometry floored to even
    assert "eac3" in argv and "aac" in argv
    assert "channel bed" in joined    # bed labelled as a bed
    enc.label_guard(joined)           # argv wears no crown


def test_argv_title_passes_through_guard():
    with pytest.raises(enc.EncoderError):
        enc.build_ffmpeg_args("o.mp4", 640, 360, 30, "s", "b",
                              title="THX Certified edition")


def test_house_figures_pinned_to_mp4profile():
    # If mp4profile's law changes, this test is the bell.
    assert enc.HOUSE["video_codec"] == "libx264"
    assert enc.HOUSE["crf"] == 18
    assert enc.HOUSE["aac_bitrate_bps"] == 320000
    assert enc.HOUSE["movflags"] == "+faststart"


# -- probe: structure, whatever the host -----------------------------

def test_probe_reports_every_seat():
    probe = enc.probe_toolchain()
    assert set(probe["encoders"]) >= {"libx264", "aac", "eac3",
                                      "h264_vulkan"}
    assert probe["vulkan"]["seat"] in ("NOT-SEATED",
                                       "CANDIDATE-UNVERIFIED")
    assert "lift" in probe["vulkan"]


# -- the impure ring: a real encode, ffprobe-weighed -----------------

def _toolchain_seated():
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        return False
    out = subprocess.run(["ffmpeg", "-hide_banner", "-encoders"],
                         capture_output=True, text=True).stdout
    return all(n in out for n in ("libx264", " aac ", " eac3 "))


@pytest.mark.skipif(not _toolchain_seated(),
                    reason="ffmpeg with libx264/aac/eac3 absent -- "
                           "impure ring NOT-SEATED on this host")
def test_real_encode_and_verify(tmp_path):
    pytest.importorskip("numpy")
    out = tmp_path / "seat-test.mp4"
    result = enc.encode_test_mp4(out, width=320, height=180,
                                 fps=30, duration_s=1.0)
    assert all(result["checks"].values()), result["checks"]
    art = result["artifact"]
    codecs = [(s["codec_type"], s["codec_name"], s["channels"])
              for s in art["streams"]]
    assert ("video", "h264", None) in codecs
    assert ("audio", "aac", 2) in codecs
    assert ("audio", "eac3", 6) in codecs
    assert art["faststart_moov_before_mdat"]
    assert abs(art["duration_s"] - 1.0) <= 0.15
    assert result["frames_piped"] == 30
    # The AmbiX master stands beside the MP4, 4 channels.
    import wave
    with wave.open(result["ambix_master"]) as w:
        assert w.getnchannels() == 4
        assert w.getframerate() == 48000


@pytest.mark.skipif(not shutil.which("ffprobe"),
                    reason="ffprobe absent")
def test_verify_refuses_missing_file(tmp_path):
    with pytest.raises(enc.EncoderError):
        enc.verify_mp4(tmp_path / "nope.mp4")

# 93 -- Live, Love, and let Love, Live.
