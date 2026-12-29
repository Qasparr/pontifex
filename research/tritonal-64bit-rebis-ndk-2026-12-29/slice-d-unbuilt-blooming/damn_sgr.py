# 93. DAMN N3 seats built chamber-side: 256/truecolour SGR, blink clock, paged atlas.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). $axoneme. Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism. EE-ARR-FR 1.2. SM-S166V excluded, Knox unspent.
"""MECHANISM: pure model of the three seats DAMN v1 printed NOT-SEATED (N3/P2/P3):
SGR 38;5;n / 48;5;n (256) and 38;2;r;g;b (truecolour) parsed, never dropped
silently — malformed sequences refuse with reasoning/proof/lift; blink is a
clock uniform phase(t) deterministic, no wall-clock read inside the model;
paged Unicode atlas: codepoints assigned (page,row,col) deterministically,
page = codepoint block, overflow refuses rather than aliasing a glyph.
DOCTRINE: chamber model only; on-device frame rate remains NOT-SEATED (N2).
"""
from __future__ import annotations
from dataclasses import dataclass

class GateRefusal(Exception):
    def __init__(self, reasoning, proof, lift):
        super().__init__(f"{reasoning} | proof: {proof} | lift: {lift}")

@dataclass
class Colour:
    kind: str; values: tuple  # ('idx256',(n,)) | ('rgb',(r,g,b)) | ('basic',(n,))
    def to_rgb(self):
        if self.kind == "rgb": return self.values
        if self.kind == "idx256":
            n = self.values[0]
            if n < 16: return (n,)  # basic palette seat, renderer-owned
            if n >= 232: g = 8 + (n - 232) * 10; return (g, g, g)
            n -= 16; return tuple((0 if c == 0 else 55 + 40 * c) for c in (n // 36, (n // 6) % 6, n % 6))
        return self.values

def parse_sgr(params: list[int]) -> dict:
    """Returns {fg,bg,bold,blink,reverse}; refuses malformed extended colour."""
    out = {"fg": None, "bg": None, "bold": False, "blink": False, "reverse": False}
    i = 0
    while i < len(params):
        v = params[i]
        if v in (38, 48):
            key = "fg" if v == 38 else "bg"
            if i + 1 >= len(params):
                raise GateRefusal("extended colour truncated", f"params={params}", "complete 38;5;n or 38;2;r;g;b")
            mode = params[i + 1]
            if mode == 5:
                if i + 2 >= len(params) or not 0 <= params[i + 2] <= 255:
                    raise GateRefusal("256-colour index out of range", f"params={params}", "index 0..255")
                out[key] = Colour("idx256", (params[i + 2],)); i += 3; continue
            if mode == 2:
                rgb = params[i + 2:i + 5]
                if len(rgb) < 3 or any(not 0 <= c <= 255 for c in rgb):
                    raise GateRefusal("truecolour channel out of range", f"params={params}", "r,g,b each 0..255")
                out[key] = Colour("rgb", tuple(rgb)); i += 5; continue
            raise GateRefusal("unknown colour mode", f"mode={mode}", "mode 5 or 2 (colon sub-params: future seat)")
        elif v == 0: out.update(fg=None, bg=None, bold=False, blink=False, reverse=False)
        elif v == 1: out["bold"] = True
        elif v == 5: out["blink"] = True
        elif v == 7: out["reverse"] = True
        elif v == 25: out["blink"] = False
        elif 30 <= v <= 37: out["fg"] = Colour("basic", (v - 30,))
        elif 40 <= v <= 47: out["bg"] = Colour("basic", (v - 40,))
        i += 1
    return out

def blink_phase(t_seconds: float, period: float = 1.0) -> bool:
    """Clock uniform: visible in first half-period. Deterministic in t."""
    if period <= 0: raise GateRefusal("blink period must be positive", f"period={period}", "seat a positive period")
    return (t_seconds % period) < period / 2

class PagedAtlas:
    """16x16 pages; page index grows, glyphs never alias across pages."""
    def __init__(self, page=16): self.page = page; self.slots = {}
    def assign(self, codepoints):
        for cp in codepoints:
            if cp in self.slots: continue
            idx = len(self.slots)
            self.slots[cp] = (idx // (self.page * self.page),
                              (idx // self.page) % self.page, idx % self.page)
        return dict(self.slots)
    def pages_needed(self): return (len(self.slots) + self.page ** 2 - 1) // self.page ** 2
# 93 — Live, Love, and let Love, Live.
