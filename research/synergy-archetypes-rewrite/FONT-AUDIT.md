# FONT AUDIT — Synergy of Archetypes Teacher's Revision

## Method

Every non-ASCII codepoint of `SYNERGY-OF-ARCHETYPES-REVISED.md` was checked
against the union of the registered Lex Stellarrvm faces (Serif, SerifBold,
Sans) via `fontTools` cmap, BEFORE the build. The build aborts on any unheld
codepoint; none was found. The celestial glyphs were additionally audited
face by face.

## Result: 27 non-ASCII codepoints, all held by the family union

Held codepoints include the Greek letters (φ µ λ π), the superscripts
(² ⁴), the operators (√ ≈ × − → ·), the punctuation (— ' ' " "), the degree
and prime marks (° ′), and the celestial glyphs below.

## Celestial glyphs — face by face

| Glyph | Codepoint | Serif | SerifBold | Sans | Symbols | Verdict |
|---|---|---|---|---|---|---|
| ☉ Sun | U+2609 | — | — | held | — | Set in Sans |
| ☽ Moon | U+263D | — | — | held | held | Set in Sans |
| ♈ Aries | U+2648 | — | — | held | held | Held (Sans) |
| ♉ Taurus | U+2649 | — | — | held | held | Held (Sans) |
| ♊ Gemini | U+264A | — | — | held | held | Held (Sans) |
| ♋ Cancer | U+264B | — | — | held | held | Held (Sans) |
| ♌ Leo | U+264C | — | — | held | held | Held (Sans) |
| ♍ Virgo | U+264D | — | — | held | held | Held (Sans) |
| ♎ Libra | U+264E | — | — | held | held | Held (Sans) |
| ♏ Scorpio | U+264F | — | — | held | held | Held (Sans) |
| ♐ Sagittarius | U+2650 | — | — | held | held | Held (Sans) |
| ♑ Capricorn | U+2651 | — | — | held | held | Held (Sans) |
| ♒ Aquarius | U+2652 | — | — | held | held | Held (Sans) |
| ♓ Pisces | U+2653 | — | — | held | held | Held (Sans) |
| ☿ Mercury | U+263F | held | held | held | held | Held everywhere |
| ♀ Venus | U+2640 | held | held | held | held | Held everywhere |
| ♂ Mars | U+2642 | held | held | held | held | Held everywhere |
| ♃ Jupiter | U+2643 | held | held | held | held | Held everywhere |
| ♄ Saturn | U+2644 | held | held | held | held | Held everywhere |

The other Lex faces (Arabic, Armenian, Coptic, Ethiopic, Georgian, Glagolitic,
Hebrew, ImperialAramaic, Japanese, Korean, Signs, Syriac, Oblique) hold none
of the celestial set except Japanese/Korean (☉ ♀ ♂ only) and Oblique
(☿ ♀ ♂ ♃ ♄ only).

## Composition decision

- The body faces (Serif / SerifBold) hold the planetary glyphs only — NOT
  ☉, ☽, or any zodiac sign.
- The family's **Sans** face holds the FULL celestial set.
- Therefore the date line's ☉ and ☽ are set in **Lex Stellarrvm-Sans**, a
  member of the same family. **No supplementary face was required**, and no
  codepoint was silently dropped. The composition is printed honestly in the
  colophon, per the founder's standing directive and the fonts README
  (supplementary faces renamed under the same family name, composition
  printed honestly).
- Zodiac glyphs are not used in the document body; sign names are spelled
  out (Sagittarius, Leo), per the doctrine date format skill's canonical form.
- One build warning was caught and fixed in the run: a bullet carrying ☉ ☽
  was first rendered in Serif (which lacks them); the builder now sets any
  glyph-carrying line in Sans. The final build prints no missing-glyph
  warning, and ☉ ☽ are present in the PDF text layer.
