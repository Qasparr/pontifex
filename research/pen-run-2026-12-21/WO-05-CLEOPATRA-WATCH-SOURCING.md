# WO-05 — Cleopatra watch 3 NOT-SOURCED seats re-courted (S24)

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

Specs/prices only. Nothing purchased, carted, or ordered. Search run
2026-12-21 against THE-CLEOPATRA-WATCH-COMPONENTS.md §IX (2026-12-08).
Verdict: 0/3 cleanly sourced for a US wrist build; 2 candidates with
named defects; 1 honest empty seat re-proven. Build still waits for
sourcing + his stamp (S24 lift unchanged).

## Seat 1 — purchasable case: STILL NOT-SOURCED (fabrication stands)
New find: "PowerDot" two-part printed case for Waveshare
ESP32-S3-Touch-LCD-1.46 SKU 29565, free model, front ring
51.1×51.1×13.9 mm + press-fit back, ABS 0.16 mm/10% infill, USB-C
opening aligned, no screws/glue. Defects for this build: desktop
monitor housing, no 22 mm strap lugs, no speaker port seat, ABS
shrinkage sizing (PLA will not fit cleanly). It proves a printable
enclosure geometry exists for the exact board; it is not a purchasable
watch case and does not replace the house fabrication seat — it can
seed its dimensions. https://makerworld.com/en/models/2959214-powerdot-victron-monitor-case-esp32-s3-1-46

## Seat 2 — exact-connector MX1.25 cell: CANDIDATE, defects named
(a) PiHut 500 mAh 3.7 V LiPo, PicoBlade/Molex 51021 1.25 mm 2-pin,
£6.30 — but lithium shipping England/Wales only. Fails US delivery.
https://thepihut.com/products/500mah-3-7v-lipo-battery-1-25mm-picoblade-connector
(b) YDL 602530 500 mAh 3.7 V, 6×25×32 mm, $3.12 listed, connector
configurable incl. "Molex 1.25-2P 51021-0200" — candidate only:
default is PH2.0, MOQ/shipping/polarity unverified, and MX1.25 vs
Molex 51021 mating must be verified against the board header before
any order (names part; pitch alone does not seat a connector).
https://ydlbattery.com/products/ydl-3-7v-500mah-602530-rechargeable-lipo-battery-with-jst-connector
Standing disposition unchanged: Adafruit 1578 cell + JST-PH→MX1.25
lead swap, polarity verified against header markings before plug-in.

## Seat 3 — RTC backup cell (SH1.0): NOT-SOURCED, re-proven
Board facts re-verified: PCF85063 RTC, SH1.0 rechargeable RTC-battery
header, MX1.25 main header (RobotShop 29565 listing; Waveshare docs
for the sibling 3.5 board print the same header pair). No standalone
rechargeable SH1.0 RTC cell listing was found in this pass — searches
return boards, not the cell. Spec for the lift: rechargeable (not
primary CR) cell, SH1.0 2-pin, voltage/charge regime matched to the
board's RTC charge circuit — that regime must be read from the 1.46
schematic before any candidate seats; guessing it risks the board.
Until then: RTC backed by main cell; cell swap may require time
re-set / network re-sync, as printed 2026-12-08.

Falsifier: a US-shippable listing for any seat meeting its spec
entire — then that seat flips to SOURCED by marked addition.
93 — Live, Love, and let Love, Live.
