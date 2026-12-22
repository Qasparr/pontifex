# The In-House MP4 Encoder Seat — Audit and Court

*A Scientific Illuminist treatment of honest video encoding for Resonantia*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
All Rights Reserved, Without Prejudice).
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
Written XXII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.),
under the Method of Science, Aim of Religion — Scientific Illuminism.
Classification: Enterprise · Educational · Research & Development.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

**Slice B of the Thirteen-Throne video.** No posting, no push — this seat
stands in the research tree for the parent strike to wire.

**Inputs:** `~/workspace/resonance` source; this host's ffmpeg/ffprobe.
**Processes:** audit → court → build → strike → ffprobe-weigh.
**Outputs:** `encoder.py`, `test_encoder.py`, `__init__.py`, `artifacts/`
(test MP4 + stereo/5.1-bed/AmbiX WAVs + `measurements.json`), this record.
**Tolerances:** geometry exact-even; duration ±0.15 s; codecs/channels exact
or the run fails by name; every gate carries reasoning + proof + lift.

---

## I. The Audit — what the house already holds (measured)

Scope, stated so the boundary is visible: text files (`.py/.md/.txt/.toml/
.kt/.java/.xml/.json/.sh/.kts/.gradle`, ≤1.5 MB) under `resonance/` +
`tests/` + `docs/` (346 files scanned) and `android/` excluding the
downloaded `deps/` SDK tree (143 files). Run-artifact trees
(`studio-runs/`, `scores/`, binaries) were **not** scanned — a named
boundary, not a silent one.

| Seat | resonance+tests+docs | android src | Reading |
|---|---|---|---|
| Vulkan | **0 hits / 0 files** | **0 / 0** | No Vulkan in house source. The only Vulkan strings on disk are inside the downloaded Android SDK API tables (`android/deps/.../api-versions.xml`, `features.txt`) — not house code. |
| MP4 / mp4profile | 208 / 30 | 18 / 5 | A real MP4 path exists. |
| H.264 / libx264 | 25 / 16 | 3 / 1 | Software encode via ffmpeg. |
| AAC | 31 / 9 | 3 / 3 | House fallback rung, 320,000 bps sworn. |
| E-AC-3 / JOC | **0 / 0** | **0 / 0** | No surround-bed or object encode anywhere before this seat. |
| Ambisonic | 38 / 7 | 6 / 2 | FOA AmbiX seated. |
| Spatial / HRTF / binaural | 349 / 47 | 146 / 16 | Deep spatial bench. |
| ffmpeg / ffprobe | 372 / 49 | 148 / 14 | The lab bridge everywhere. |
| Atmos / Dolby | 11 / 6 | 1 / 1 | Only the honesty disclaimer + "atmospheric" (distance.py). |
| THX | 5 / 5 | 0 / 0 | Only the honesty disclaimer. |
| MediaCodec / MediaMuxer | 4 / 1 (docs) | 12 / 2 | **Decode only** (`PlaybackEngine.java`: `createDecoderByType`). No Android encoder, no muxer. |

The load-bearing existing seats, by name:

- **`resonance/studio/mp4profile.py`** (146 lines) — the house MP4 law,
  stated once: libx264, yuv420p, preset medium, CRF 18, ≤1920×1080
  never-upscale even geometry, sealed-master audio copied with AAC
  320,000 bps as the one reported fallback, `+faststart`. This seat
  inherits those figures verbatim (pinned by test).
- **Five MP4 callers under that law** — `visualize.py` (622 lines),
  `pyramidasphere.py`, `primecollapse.py`, `helixview.py`, `twinrails.py`,
  `borromeanscene.py`, `playerviz.py`, `sheetembed.py` (MP4 covr/lyrics
  embed by stream copy). Frame-piping into ffmpeg is the house pattern.
- **`resonance/spatial/`** — `ambisonic.py` (133 lines, AmbiX ACN/SN3D
  FOA encode + naive/projection decode, confessed as not max-rE),
  `hrtf.py` (372, parametric duplex ITD/ILD, confessed as not measured
  HRTF), `distance.py`, `orbit.py`, `scene.py` (unified scene renderer,
  cap-and-confess report pattern this seat copies).
- **`resonance/convert/convert.py`** (396 lines) — ffmpeg delegation with
  the loud-missing-backend law: import never fails, absence refuses by
  name with install roads. This seat's probe/refusals follow it.
- **The label law** already stands in five studio files, same sentence:
  *"nothing here is Dolby, Atmos, or THX."* This seat extends it from a
  comment into an enforced guard (`label_guard()`).

**Zero-point of the audit:** the house is *deep* in spatial audio and
*honest* in MP4, and has *no* Vulkan, *no* surround/object encode, and
*no* Android encode path. The encoder seat therefore had to be built, not
found — and built without pretending the missing seats exist.

## II. The Court — four claims, reasoning and proof inline

The court also lives as data in `encoder.claim_court()` (tested), so no
future render can inherit a verdict without its reasoning.

### Seat 1 — "Vulkan compute shaders can serve as the H.264 encoder" — **PARTS**

Compute shaders run on shader cores: fit for encode *pre-processing*
(colour conversion, scaling, compositing the throne ring, analysis). They
are not the dedicated video-encode hardware block. A full codec in compute
is a new, unweighed software encoder that happens to run on a GPU —
possible in principle, a claim until conformance + efficiency are measured
against libx264. The sanctioned hardware road is **Vulkan Video**:
`VK_KHR_video_queue` + `VK_KHR_video_encode_queue` +
`VK_KHR_video_encode_h264`, finalized by Khronos 2023-12-19 (Vulkan
1.3.274), exposing the dedicated encode engine — independent of the
graphics/compute engines — with rate control and an *overrides* interface
whose stated purpose is guaranteeing a compliant stream [1][2][3].

**On this host the Vulkan seat is NOT-SEATED, measured:** no `/dev/dri`,
ffmpeg 9.1 hwaccels = `vdpau cuda vaapi qsv drm opencl` (no vulkan), no
`h264_vulkan` encoder in this build, no `vulkaninfo`. (NVENC/VAAPI/QSV
encoders are listed by the build but no GPU device stands behind them
here — listed ≠ seated.) **Lift:** on a target device, enumerate physical
devices, confirm `VK_KHR_video_encode_h264` + a queue family with
`VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, strike the throne test,
ffprobe-verify, and measure quality/bitrate against libx264 CRF 18.
Design consequence, printed plainly: *Resonantia Vulkan encode = compute
for picture preparation + Vulkan Video (where exposed) for the bitstream +
libx264 / Android MediaCodec-encoder as the measured fallback.* The
Android fallback is itself unbuilt today (decode-only MediaCodec, §I) —
a named next seat, not a silent assumption.

### Seat 2 — "This output may be called Dolby Atmos" — **FAILS**

Atmos delivery is object audio carried as E-AC-3 with **Joint Object
Coding** (DD+ JOC), AC-4, or TrueHD, authored/encoded with Dolby's
production suite / renderer / media encoder under Dolby licensing [4][5].
This seat encodes a **5.1 channel bed** with ffmpeg's `eac3` encoder,
whose own option list (`ffmpeg -h encoder=eac3`, 9.1, measured) contains
dialnorm/dsur/dmix metadata and layouts to 5.1 — **no JOC seat, no
objects, no position metadata**. A bed is not an object mix; no licence,
certificate, or compliance test stands behind this output. Note the
boundary precisely: ffmpeg can *preserve* JOC signalling (`dec3`) when
copying a licensed stream — preservation is not encoding, and neither is
a licence. **Lift:** Dolby licence + Dolby encoding tools (or a licensed
cloud encoder) producing a JOC/AC-4/TrueHD bitstream verified on a
licensed decoder — a purchase/licensing decision for Johnathan's pen.
Until then the honest labels are "5.1 channel bed" and "AmbiX ambisonics".

### Seat 3 — "This output may be called THX Certified" — **FAILS**

THX Certification is a third-party lab program for submitted products and
venues: specifications shared under NDA, partner self-tests with a THX
kit, product submitted, THX tests with bespoke and industry-standard
tools, retail unit retested for compliance [6]. An encoder pipeline is
not a submitted product, holds no certificate, has passed no THX test.
No self-certification road exists. **Lift:** enter a THX program for a
named product/venue and hold the certificate — Johnathan's pen. Until
then: no THX word on any artifact, label, or listing from this seat.

### Seat 4 — "An open spatial road exists that the house can strike today" — **HOLDS**

First-order ambisonics (AmbiX ACN/SN3D) is open, layout-agnostic
interchange the house already implements, with binaural and scene seats
beside it. The delivery ladder struck here: **(1)** AmbiX FOA WAV master —
the spatial truth, decodable per layout forever; **(2)** 5.1 channel bed
in E-AC-3 inside the MP4 — plays on surround rigs today; **(3)** stereo
AAC — plays everywhere. The EAC3-JOC boundary is printed, not blurred:
plain E-AC-3 bed yes, JOC object metadata no. Deepening roads (named,
not claimed): higher-order ambisonics, max-rE decode, object-metadata
sidecar — none requiring a borrowed crown.

## III. The Build — what stands in this directory

- **`encoder.py`** (~1,040 lines, house code law: thelemic form,
  MECHANISM/DOCTRINE, full inquiry, four elements, Wells named) —
  `probe_toolchain()` (measures ffmpeg/ffprobe/encoders/hwaccels/Vulkan
  seats, NOT-SEATED with lifts), `claim_court()`, `label_guard()`
  (refuses affirmative Atmos/THX certification labels with
  reasoning/proof/lift; passes honest text incl. the house disclaimer),
  `ambix_encode()` (ACN/SN3D, convention-identical to
  `resonance/spatial/ambisonic.py`), `bed51_gains()` / `stereo_gains()`
  (projection/cardioid decode, BS.775 ring ±30/0/±110, LFE confessed
  constant), `build_ffmpeg_args()` (pure argv under mp4profile law),
  `encode_test_mp4()` (synthesise → encode → ffprobe-weigh, mismatch =
  named failure), `verify_mp4()` (ffprobe JSON + moov/mdat byte order),
  CLI `probe|court|encode|verify`.
- **`test_encoder.py`** — 22 tests, two rings: pure (court verdicts,
  guard both directions, AmbiX sign law — right source ⇒ negative Y,
  cardioid peak, argv law pinned, probe structure) and impure (real 1 s
  encode, ffprobe-weighed, skipped loudly sans toolchain).
  **Result: 22 passed** (system python3.12 + numpy 1.26.4, pytest from
  the house trvvth venv on PYTHONPATH; system python alone has no
  pytest — named, not hidden).
- **`artifacts/`** — the struck test artifact and its measurements.

One defect caught by the seat's own weighing and repaired in the open:
the first strike's full-duration loudness swell correlated gain with
azimuth, doubling rear-channel RMS (0.268 vs 0.130 front) — an envelope
artifact dressed as spatial balance. Replaced with 0.1 s edge fades;
re-struck; bed RMS now symmetric (below). The repair is confessed in
`_synth_audio`'s docstring where the next reader will meet it.

## IV. The Strike — exact measurements (ffprobe-verified)

Artifact: `artifacts/thirteen-throne-encoder-test.mp4`
(thirteen throne bars, gold lamp travelling with the audio orbit;
220+440 Hz tone, one 360° lap front→right→back→left, 90 frames piped).

| Measure | Value |
|---|---|
| Size | 321,274 bytes |
| SHA-256 | `87f05a40a254e856a98d67cbf0cb2c086a621c1c208de492412cd996afa5768d` |
| Container | `mov,mp4,m4a,3gp,3g2,mj2`, major brand `isom`, duration **3.000000 s**, overall bitrate 856,730 bps |
| Faststart | **moov at byte 40, mdat at byte 5,285** — moov before mdat, measured |
| Stream 0 video | h264 **High**, 640×360, yuv420p, 30/1 fps, 71,090 bps, 3.000000 s, encoder tag `Lavc63.24.100 libx264` |
| Stream 1 audio | aac **LC**, 2 ch stereo, 48,000 Hz, 319,220 bps (sworn 320,000), 3.000000 s, title *Stereo (house render)* |
| Stream 2 audio | eac3, **6 ch, layout reported `5.1(side)`**, 48,000 Hz, 448,000 bps, 3.000000 s, title *5.1 channel bed (house spatial render; not an object mix)* |
| Checks | all 7 true (h264, geometry, yuv420p, AAC stereo, E-AC-3 6ch, faststart, duration) |
| Audio synthesis | 144,000 samples @48k; peak before cap 1.3002, cap gain 0.68452, cap 0.89 confessed; clipped samples **0** in all WAVs |

Spatial WAVs beside the MP4 (16-bit PCM, 144,000 frames @48,000 Hz):

| File | Channels | Peak | Per-channel RMS |
|---|---|---|---|
| `…test.stereo.wav` | 2 (L R) | 0.8899 | 0.3023, 0.3023 |
| `…test.bed51.wav` | 6 (FL FR FC LFE BL BR) | 0.8900 | 0.3023, 0.3023, 0.2987, 0.0740, 0.3190, 0.3190 |
| `…test.ambix-foa.wav` | 4 (W Y Z X, ACN/SN3D) | 0.5933 | 0.2552, 0.2606, **0.0000** (Z: orbit in the horizontal plane, exact), 0.2496 |

Boundaries confessed: the bed was authored at BS.775 angles (rears
±110°) but the E-AC-3-in-MP4 container reports layout `5.1(side)` —
forcing `-channel_layout 5.1` was tested and the report does not change;
players map the pair to their surround seats either way. The decode is
naive/projection (cardioid), not max-rE — exact and named, per the house
ambisonic seat. LFE is a 64-tap moving-average low-pass at gain 0.25 —
an effects seat, not a localisation claim. The video bitrate (71 kbps)
reflects a near-static synthetic picture at CRF 18, not a quality claim
for throne footage.

Toolchain measured on this host: ffmpeg/ffprobe **9.1** at `/usr/bin`;
encoders libx264 ✓, aac ✓, eac3 ✓, ac3 ✓, libopus ✓, h264_vulkan ✗
(NVENC/VAAPI/QSV listed, no GPU behind them); hwaccels vdpau/cuda/vaapi/
qsv/drm/opencl; `/dev/dri` absent; `vulkaninfo` absent. **Vulkan encode
seat: NOT-SEATED here**, lift in Seat 1.

## V. House Arsenal seat (vigilance, per standing order)

Synergies found in the work, for the parent strike: (1) `label_guard()`
is reusable by every visualizer/listing path — the disclaimer comment
becomes an enforced door; (2) `probe_toolchain()` is the general
"ask the room" seat the convert/burn backends each hand-roll — candidate
for promotion into `resonance/` proper; (3) the AmbiX→bed/stereo
one-truth-three-decodes ladder gives `spatial/scene.py` a delivery road
it currently lacks (scene renders binaural only); (4) mp4profile's law
now has a second consumer pinning its figures by test, so drift in
either seat rings a bell. No gain-of-function claim beyond these is
made; the Vulkan and Android-encode seats are the named unbuilt roads.

## VI. Sources

[1] Khronos, *Khronos Finalizes Vulkan Video Extensions for Accelerated
H.264 and H.265 Encode* (2023-12-19) —
https://www.khronos.org/blog/khronos-finalizes-vulkan-video-extensions-for-accelerated-h.264-and-h.265-encode
[2] Khronos, *An Introduction to Vulkan Video* —
https://www.khronos.org/blog/an-introduction-to-vulkan-video
[3] `VK_KHR_video_encode_h264` specification —
https://docs.vulkan.org/refpages/latest/refpages/source/VK_KHR_video_encode_h264.html
[4] Dolby Professional Support, *App Development for Automotive —
Content Creation* —
https://professionalsupport.dolby.com/s/article/App-Development-for-Automotive-Content-Creation?language=en_US
[5] Dolby OptiView, *Up-Converting Ads to Dolby Vision and Atmos*
(DD+ JOC carriage) — https://optiview.dolby.com/docs/ad-engine/how-to/upconvert-to-vision-atmos/
[6] THX, *Why Should You Get Your Products THX Certified?* —
https://www.thx.com/blog/certified-products/

House sources: `~/workspace/resonance/resonance/studio/mp4profile.py`,
`.../studio/visualize.py`, `.../spatial/ambisonic.py`, `.../spatial/scene.py`,
`.../convert/convert.py`, `~/workspace/resonance/android/playerapp/.../PlaybackEngine.java`.

---

93 — Live, Love, and let Love, Live.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined
under the authority of the Living Man.
