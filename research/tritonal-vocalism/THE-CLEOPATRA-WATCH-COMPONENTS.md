# THE CLEOPATRA WATCH — REAL-COMPONENT DOSSIER

## Seat 3 of 4 · The Watch on Real, Purchasable Components

**A Scientific Illuminist treatment of a wristwatch that teaches Tritonal Vocalism**

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
Date: 8 December 2026 e.v. — access date for every listing herein: **2026-12-08**

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

**Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.**

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

> DESIGN ONLY. Nothing in this dossier was purchased, ordered, or placed in any cart. Every price is a listing price read from a public vendor page on 2026-12-08. A part that could not be verified as listed for sale is printed **NOT-SOURCED**, with the search that was run — no part number, price, or listing is invented anywhere in this document.

---

## I. THE BUILD ROAD IN ONE PARAGRAPH

The watch is built on **one board that already carries the whole commission**: the **Waveshare ESP32-S3-Touch-LCD-1.46** (Waveshare SKU **29565**) — a 44.77 × 44.77 mm board with a **round** 1.46″ capacitive-touch LCD at **412 × 412, 16.7M colours**, an ESP32-S3R8 (240 MHz dual-core, 16 MB Flash, 8 MB PSRAM), an **onboard speaker, onboard amplifier chip, PCM5101 audio decoder and onboard microphone**, a **PCF85063 real-time clock**, a **TF (microSD) card slot** for lesson audio, a QMI8658 6-axis IMU (wake-on-wrist), and an MX1.25 2-pin 3.7 V lithium header with onboard charge management — reasoning: it is the only candidate weighed that is simultaneously *round* (the Cleopatra face is a circle; a square face crops the petals), *audio-native* (the teaching function needs speaker + amplifier + storage, all onboard), and *open* (Arduino IDE / ESP-IDF, LVGL). Around it sit four purchased seats — a 500 mAh LiPo cell, a 32 GB microSD card, a 22 mm purple silicone strap, and PETG filament for a printed case — and the case is the one seat that is **fabrication, not purchase**, printed honestly as such in §V.

---

## II. THE CANDIDATES WEIGHED — PARTINGS PRINTED

| Candidate | Round face? | Native audio? | Openness | Verdict |
|---|---|---|---|---|
| **Waveshare ESP32-S3-Touch-LCD-1.46** (SKU 29565) | **Yes — 412×412 round, 16.7M colour** | **Yes — speaker, amp, PCM5101 decoder, microphone onboard** | Arduino / ESP-IDF, LVGL | **THE ROAD** |
| Waveshare ESP32-S3-Touch-LCD-1.28 (SKU 25098) | Yes — 240×240 round, 65K colour | **No** — no speaker, no amp, no RTC, no TF slot on the board's documented resource list | Arduino / ESP-IDF | Parting: the cheaper, finer-known round board, but every teaching seat must be added (fallback amp/speaker/RTC sourced in §III for this road) |
| LILYGO T-Watch S3 (e.g. 868 MHz, SKU K215) | **No — 1.54″ square 240×240** | Yes — MAX98357A amp, microphone, speaker, PCF8563 RTC, 470 mAh cell, case + strap included | Arduino / ESP-IDF / MicroPython | Parting: the most complete *finished watch* weighed, and the strongest fallback if a square face were acceptable — it is not: a square panel letterboxes the circular petal dial and wastes its corners |
| PineTime (sealed), PINE64 | No — 1.3″ square 240×240 | **No — no speaker at all**; 512 KB Flash / 64 KB RAM cannot hold lesson audio | InfiniTime, open | Refused for this commission: no audio seat exists to add inside a sealed case |
| M5Stack Core2 (K010) | No — 2.0″ square 320×240 | Yes — NS4168 I2S amp, 1 W speaker, mic, microSD, BM8563 RTC, 500 mAh | Arduino / MicroPython | Parting: audio-complete but square, 54 mm, and the maker's own store marks Core2 v1.1 **EOL** — not a foundation to build a house watch on |

**The record did NOT force a parting from the commission.** The feared gap — *no round board with native audio* — does not exist: the 1.46″ Waveshare board is round **and** audio-native. The partings the record *did* force are smaller and are printed where they fall: the case (§V) and the exact-connector battery cell (§IV, §IX).

---

## III. THE COMPONENT TABLE

Access date for all listings: **2026-12-08**. Prices are the vendor's listed price at access; shipping and tax are not included anywhere.

| Seat | Part (maker) | Part no. / SKU | Vendor | Price (USD) | Listing URL | Status |
|---|---|---|---|---|---|---|
| (a) Compute + display core | Waveshare ESP32-S3-Touch-LCD-1.46, with protective cover glass — ESP32-S3R8, round 412×412 touch LCD, speaker, mic, PCM5101, PCF85063 RTC, TF slot, IMU | Waveshare **29565** / ESP32-S3-Touch-LCD-1.46 | RobotShop | **$31.76** | https://www.robotshop.com/products/waveshare-esp32-s3-146-round-touch-lcd-development-board-412412-speaker-microphone-imu-w-cover-glass | SOURCED |
| (b) Audio — onboard | Speaker + amplifier chip + PCM5101 audio decoder + microphone, all onboard the core board | Onboard the 29565 (no separate SKU) | — (included in core price) | $0.00 (included) | Same listing as core | SOURCED |
| (b) Audio — fallback amp (1.28 road only) | Adafruit I2S 3W Class D Amplifier Breakout — MAX98357A | Adafruit **3006** | Adafruit | $5.95 | https://www.adafruit.com/product/3006 | SOURCED (alternative road) |
| (b) Audio — fallback speaker (1.28 road only) | Adafruit Mini Oval Speaker — 8 Ω, 1 W, 30 × 20 × 5 mm | Adafruit **3923** | Adafruit | $1.95 | https://www.adafruit.com/product/3923 | SOURCED (alternative road) |
| (c) Power — cell | Adafruit Lithium Ion Polymer Battery — 3.7 V, **500 mAh**, 1.9 Wh, 29 × 36 × 4.75 mm, 10.5 g, protection circuit, 2-pin JST-PH lead | Adafruit **1578** | Adafruit | **$7.95** | https://www.adafruit.com/product/1578 | SOURCED — with connector caveat, §IV |
| (c) Power — charging seat | Onboard lithium charge/discharge management + USB Type-C port, on the core board; MX1.25 2-pin battery header | Onboard the 29565 | — (included) | $0.00 (included) | Same listing as core | SOURCED |
| (c) Power — exact-connector cell | Standalone 3.7 V cell pre-wired with an **MX1.25** plug, capacity + dimensions stated by the seller | — | — | — | — | **NOT-SOURCED** — §IX, item 2 |
| Storage — lesson audio | SparkFun microSD Card — 32 GB, Class 10 | SparkFun **COM-19041** | SparkFun | **$34.95** | https://www.sparkfun.com/microsd-card-32gb-class-10.html | SOURCED |
| (d) Strap | Purple Silicone Replacement 22 mm Watch Band, quick-release pins (house canon colour: purple) | NY Watch Store **#4054** / CUSTOM-BAND4054-22MM | NY Watch Store | **$19.95** | https://www.nywatchstore.com/purple--silicone-replacement-22mm-watch-band-strap-quick-release-pins-4054.html | SOURCED |
| (d) Case | Printed case — **FABRICATION SEAT, not a purchase**: PETG shell designed around the board's published outline (44.77 × 44.77 mm, 12.30 mm thick, M2 mounting, 23.54 mm hole spacing), with 22 mm strap lugs, speaker port, and USB-C cut-out | House fabrication (no SKU) | Printed in-house; filament in §VIII | — (filament counted under tools/consumables) | — | FABRICATION — purchasable case **NOT-SOURCED**, §IX, item 1 |
| (e) Timekeeping — RTC | PCF85063 RTC, onboard the core board (I2C, GPIO9/10/11 per maker's pin map), battery-backed through the main cell | Onboard the 29565 | — (included) | $0.00 (included) | Same listing as core | SOURCED |
| (e) Timekeeping — RTC backup cell | Rechargeable RTC backup cell on the board's SH1.0 RTC-battery header | — | — | — | — | **NOT-SOURCED** — §IX, item 4 |
| (e) RTC — fallback (1.28 road only) | Adafruit PCF8523 Real Time Clock Breakout — STEMMA QT / Qwiic (CR1220 not included) | Adafruit **5189** | Adafruit | $4.95 | https://www.adafruit.com/product/5189 | SOURCED (alternative road) |
| (f) Tool — soldering iron | PINE64 Pinecil V2 smart soldering iron (ST-B2 tip included; USB-C PD / DC5525, 100–400 °C, IronOS) | Pinecil V2 | ameriDroid | $41.95 | https://ameridroid.com/products/pinecil-v2-soldering-iron | SOURCED (tools) |
| (f) Consumable — solder | Adafruit Solder Spool — ¼ lb SAC305 lead-free, 0.031″ rosin-core | Adafruit **734** | Adafruit | $29.95 | https://www.adafruit.com/product/734 | SOURCED (tools) |
| (f) Consumable — programming/charge cable | Adafruit USB Type C Cable with Data/Charge Switch | Adafruit **4696** | Adafruit | $4.95 | https://www.adafruit.com/product/4696 | SOURCED (tools) |
| (f) Consumable — case filament | Prusament PETG, 1 kg spool (colour at founder's pick; spool serves many cases) | Prusament PETG 1 kg | Prusa Research store | $25.49 | https://www.prusa3d.com/category/filament/ | SOURCED (tools) |

**Reasoning, seat by seat (why this part serves the dial / the teaching):**

- **(a) Core — reasoning:** the dial is a circle of petals and the lesson is a voice; only this board holds both in one seat. 412 × 412 is 2.9× the pixels of the 240 × 240 round alternative, which is the difference between petal edges that read as petals and petal edges that read as steps. 16 MB Flash holds firmware + dial artwork; 8 MB PSRAM holds the decoded-audio and frame buffers; the TF slot, not the Flash, is where a curriculum lives.
- **(b) Audio — reasoning:** the teaching function is *audio lessons*, so the audio path is not an accessory, it is the function. On the chosen board the path is already soldered down: PCM5101 decoder → onboard amplifier → onboard speaker, with a hardware volume knob — no flying leads inside a 12.3 mm case to break at the wrist. The Adafruit MAX98357A + oval speaker pair is sourced and priced so the 1.28 fallback road is a real road, not a gesture.
- **(c) Power — reasoning:** 500 mAh at 3.7 V (1.9 Wh) is the largest class of cell the 1.28-class Waveshare guidance recommends and a sane fit under a 44.77 mm board; the chosen board's own charge management means the charging seat costs $0 and adds no board. **Caveat printed plain:** the Adafruit 1578 terminates in a **JST-PH** plug and the Waveshare header is **MX1.25** — the cell is right, the plug is not. The build must swap the lead to MX1.25 (a soldering task, hence the iron in seat (f)) and **verify polarity against the board's printed header markings before first plug-in** — LiPo polarity is not standardised across makers, and Adafruit itself warns of exactly this.
- **Storage — reasoning:** lessons are files, and files want a card that can be pulled, reloaded on a computer, and re-seated without reflashing firmware — the curriculum iterates faster than the firmware should. 32 GB Class 10 is vastly more than the curriculum needs (§VII), which is the point: the card is never the constraint.
- **(d) Strap — reasoning:** 22 mm quick-release is the most standard lug width in the trade, so the printed case's lugs are designed to 22 mm and any strap in that standard fits forever; purple is seated because purple is the house colour of record.
- **(e) RTC — reasoning:** a watch that loses the time when its cell is swapped is a lesson player, not a watch. The PCF85063 rides the main cell through the board's power management; the separate rechargeable RTC backup cell that would carry it through a cell *change* could not be sourced and is printed NOT-SOURCED rather than assumed.

---

## IV. THE DIAL-FACE SEAT — CLEOPATRA DIAL v3, PETALS, ON THIS DISPLAY

- **Panel of record:** 1.46″ round IPS LCD, **412 × 412 px**, display area 36.96 × 36.96 mm, **16.7M colours**, QSPI interface, SPD2010 display + touch controller, capacitive touch over I2C — all per the maker's documentation for SKU 29565.
- **The artwork:** Dial v3 is the **petal form** — per the founder's correction of 2026-12-08, the vowel architecture renders as **petals around the heart**, not the rings of v2. The v2 plate of record stands at `~/workspace/pontifex/research/vowel-circles/PLATE-CLEO-DIAL-V2-UPGRADED.png` (rings form, marked, never vanished), and the v3 petal render stands beside it at `~/workspace/pontifex/research/vowel-circles/PLATE-CLEO-DIAL-V3-PETALS.png`.
- **Image vs drawn — the seated method is HYBRID, and the reasoning is mechanical:** the petal artwork ships as a **full-screen 412 × 412 image** (authored at exactly panel resolution, stored in Flash / on the TF card, pushed through LVGL as the face background) — reasoning: petal curves, lettering, and the seal are artwork, and artwork rendered once at native resolution cannot alias differently on the device than it did on the desk. The **time itself is drawn, never baked into the image**: hour/minute hands (or the house's Thelemic/CLEO time readouts) are LVGL objects composited over the image and updated by the RTC — reasoning: an image-only face would need 720 pre-rendered frames for a 12-hour dial; drawn hands need two polygons and the truth from the PCF85063. Touch zones are invisible LVGL buttons over the petals — tap a petal, hear its vowel: **the dial face is the lesson index**, which is what makes this a teaching watch and not a watch with an audio player bolted on.
- **Colour depth note:** the panel's 16.7M colours against the 1.28 board's 65K is the second reason the 1.46 is the road — gold-on-purple gradients (the house colours) band visibly at 65K and do not at 16.7M.

---

## V. THE CASE SEAT — PRINTED HONESTLY

No purchasable case or watch housing for the ESP32-S3-Touch-LCD-1.46 board was found listed for sale (search of record in §IX). The case is therefore a **fabrication seat**: a two-part PETG shell printed in-house, designed from the maker's published outline drawing — 44.77 × 44.77 mm board, 12.30 mm thickness, M2 mounting screws at 23.54 mm spacing, display area 36.96 mm — with 22 mm strap lugs, a speaker port aligned to the onboard speaker, a microphone port, a USB-C cut-out, and clearance under the board for the 29 × 36 × 4.75 mm cell. PETG over PLA — reasoning: a wrist object lives in sun, sweat, and car dashboards; PETG's heat and moisture tolerance is the honest minimum. The printer itself is **not** costed into this build (it is a house/borrowed seat, not a watch part); the filament is costed in §VIII. Water resistance is **not claimed** — a printed, screwed case is splash-tolerant at best, and this dossier prints no rating it cannot prove.

---

## VI. THE TEACHING SEAT — HOW A LESSON PLAYS, END TO END

1. **Storage:** lesson audio (MP3/WAV) lives on the 32 GB microSD card in the board's TF slot, organised one folder per tongue-station / petal.
2. **Selection:** the wearer taps a petal on the Cleopatra face (§IV) or steps lessons with the programmable PWR button; LVGL on the ESP32-S3R8 reads the file from the card.
3. **Decode:** the ESP32-S3 streams the file over I2S (Speak_DIN GPIO47 / LRCK GPIO38 / BCK GPIO48, per the maker's pin map) to the **PCM5101 audio decoder**.
4. **Amplify + sound:** the PCM5101's output runs through the board's **onboard amplifier chip** to the **onboard speaker**; volume is set by the board's physical **volume adjustment knob** — a real control a thumb can find without looking, which matters for a lesson you are repeating along with.
5. **Repeat-back (the Tritonal exercise loop):** the **onboard microphone** (MIC_WS GPIO2 / SCK GPIO15 / SD GPIO39) lets firmware record the wearer's attempt for compare-and-repeat drills — the watch hears the tongue it teaches. *Printed honestly:* record/compare firmware is a software seat to be written; the hardware path (mic onboard, storage onboard) is fully sourced here.
6. **Honest audio limit, printed per the house rule on the stereo barrier:** this is a **single small onboard speaker** — speech lessons, vowel stations, and spoken tongue drills are exactly its native work; it is not an Atmos device and this dossier claims no wattage for it, because **the maker publishes no wattage or impedance figure for the onboard speaker** (§IX, item 3). Lesson audio should be mastered voice-forward, mono, and loudness-normalised for a small speaker.

---

## VII. BUDGETS — FROM THE PARTS' REAL SPECS

**Storage budget (arithmetic from sourced specs):**

| Item | Figure | Derivation |
|---|---|---|
| Lesson audio at 64 kbps mono MP3 (voice grade) | ≈ 28.8 MB per hour | 64,000 bit/s × 3,600 s ÷ 8 |
| Lesson capacity of the 32 GB card | **≈ 1,100 hours** | 32,000 MB ÷ 28.8 MB/h |
| Lesson audio at 128 kbps mono MP3 | ≈ 57.6 MB per hour → **≈ 550 hours** | same arithmetic |
| Firmware + dial artwork | within the 16 MB onboard Flash | face image at 412 × 412 is a fraction of 1 MB compressed; Flash is not the constraint — the card carries the curriculum |

**Power budget (cell of record: 500 mAh @ 3.7 V = 1.85 Wh, Adafruit 1578 spec):**

> Printed honestly: Waveshare publishes the board's regulator ceiling (MP1605, 3.3 V / 2 A max output) but **no measured whole-board current draw** for this board. The figures below are therefore labelled **ESTIMATE** — engineering estimates from the ESP32-S3 class, not maker specs — and the build's first bench task is to measure the real draw and replace them.

| Mode | Draw (ESTIMATE) | Runtime on 1.85 Wh (ESTIMATE) |
|---|---|---|
| Lesson playback (display on, speaker playing) | ~200–300 mA @ 3.7 V | **~1.7–2.5 hours continuous lessons** |
| Face on, idle (no audio) | ~80–120 mA | ~4–6 hours screen-on |
| Timekeeping (display duty-cycled by IMU wake-on-wrist, RTC always on) | low single-digit mA average | **days** — the only honest claim is "multi-day, to be measured at the bench" |

**Display budget:** 412 × 412 × 3 bytes ≈ 0.51 MB per full frame in PSRAM — the 8 MB PSRAM holds full-frame double buffers with room to spare; QSPI to the SPD2010 is the maker's chosen bus for this panel and LVGL is the maker's named GUI path.

**Weight budget (from sourced specs):** board 64 g (distributor figure) + cell 10.5 g + strap and printed case (fabrication, unweighed until printed) — the worn total will land in the 85–100 g class. Printed as a budget, not a promise.

---

## VIII. THE BUILD ESTIMATE

**Parts total — main road, sourced seats only** (fallback-road parts excluded; onboard seats included at $0):

| Seat | Price |
|---|---|
| Core board, Waveshare 29565 | $31.76 |
| Cell, Adafruit 1578 | $7.95 |
| microSD 32 GB, SparkFun COM-19041 | $34.95 |
| Strap, NY Watch Store #4054 | $19.95 |
| Audio / RTC / charging (onboard) | $0.00 |
| Case (fabrication — filament under tools) | $0.00 |
| **PARTS TOTAL** | **$94.61** |

**Tools + consumables total** (one-time bench seats, not per-watch):

| Item | Price |
|---|---|
| Pinecil V2 soldering iron, ameriDroid | $41.95 |
| Solder, Adafruit 734 | $29.95 |
| USB-C data/charge cable, Adafruit 4696 | $4.95 |
| Prusament PETG 1 kg | $25.49 |
| **TOOLS TOTAL** | **$102.34** |

**Fallback-road parts, sourced but NOT in the totals above:** MAX98357A amp $5.95 + oval speaker $1.95 + PCF8523 RTC $4.95 = $12.85, plus the 1.28 board itself — held priced so the parting in §II can be walked back at known cost if the founder's pen prefers it.

**First-watch all-in (parts + tools): $196.95.** Second watch: $94.61 (tools already on the bench). Shipping and tax excluded throughout — no vendor total including them was read, so none is printed.

**Skill seats the build needs:** (1) ESP32 firmware — ESP-IDF or Arduino, LVGL face, I2S audio playback, TF-card filesystem, PCF85063 RTC, deep-sleep + IMU wake; (2) light soldering — the MX1.25 battery-lead swap and polarity verification (§III); (3) CAD + FDM printing — the case of §V from the maker's outline drawing; (4) audio mastering for a small mono speaker — voice-forward lesson files (§VI); (5) artwork — the v3 petal face authored at exactly 412 × 412 (§IV). No skill seat requires a service, an account, or a third party.

**Four-element content test (Method of Science):** *Inputs* — the sourced parts of §III, the v3 petal artwork, lesson audio files. *Processes* — case printing, lead swap, firmware flash over USB-C, card loading, assembly on M2 screws. *Outputs* — a wristwatch telling Thelemic/CLEO time on the petal dial and playing Tritonal Vocalism lessons from its own speaker. *Tolerances* — face authored at exactly 412 × 412; cell polarity verified before first connection; runtime figures in §VII are estimates until bench-measured, and are printed as such.

---

## IX. THE NOT-SOURCED REGISTER — ENTIRE

1. **Purchasable case / watch housing for the ESP32-S3-Touch-LCD-1.46 board.** Search run: *"Waveshare ESP32-S3 Touch LCD 1.46 case enclosure buy"* — results returned the board itself and unrelated enclosures; no case for this board. Disposition: fabrication seat (§V), printed, never priced as a purchase.
2. **Standalone 3.7 V cell pre-wired with an MX1.25 plug, with seller-stated capacity and dimensions.** Search run: *"MX1.25 connector 3.7V lithium battery 500mAh buy Waveshare"* — results returned development boards with battery *options*, no standalone MX1.25 cell listing. Disposition: Adafruit 1578 sourced as the cell with the JST-PH → MX1.25 lead swap printed as a build task (§III).
3. **Onboard speaker wattage / impedance for the 29565.** The maker's documentation and the vendor listing confirm speaker, amplifier, and PCM5101 decoder onboard but publish no W / Ω figure. Disposition: no wattage is claimed anywhere in this dossier; the fallback road's speaker (Adafruit 3923, 8 Ω / 1 W) is fully specified precisely because it is a separate part.
4. **Rechargeable RTC backup cell for the PCF85063's SH1.0 RTC-battery header.** No separate listing was sourced in this pass. Disposition: the RTC runs backed by the main cell; time survives sleep and reset, and a main-cell swap may require a time re-set (or network re-sync over the board's Wi-Fi) until this seat is sourced.
5. **A round M5Stack watch-class unit.** Search run: *"M5Stack Core2 price specifications speaker"* and the candidates' weighing in §II — M5Stack's audio-complete unit is square and EOL; no round M5 watch unit was found listed. Disposition: printed as a parting in §II, not a build seat.

**Sourced vs NOT-SOURCED count:** seats sourced — core, onboard audio, fallback amp, fallback speaker, cell, charging, storage, strap, RTC, fallback RTC, iron, solder, cable, filament = **14 sourced listings**. Seats NOT-SOURCED = **3 build seats** (purchasable case, exact-connector MX1.25 cell, RTC backup cell) **+ 2 record gaps** (speaker wattage spec, round M5 unit) printed above.

---

## X. COLOPHON

Generated 2026-12-08 as Seat 3 of 4, the Cleopatra Watch real-component dossier, under the founder's commission of the same day. Design only — no purchase, no order, no account was used. All listings were read from public vendor pages on the access date; prices will move, and any future build should re-verify each line before money moves. Prior dial seats stand marked, never vanished: v2 rings plate of record, v3 petals the face of this watch.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

**93 — Live, Love, and let Love, Live.**

— End of dossier —
