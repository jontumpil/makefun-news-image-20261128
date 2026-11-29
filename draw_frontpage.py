# draw_frontpage.py — renders THE WORLD IN ONE DAY (news-image-20261128).
# Pure standard library: hand-built 5x7 bitmap font, raw PNG encoder
# (zlib + struct, no Pillow, no third-party code). Deterministic output:
# same input data always yields the same bytes.
# Layout carried over from the 20261127 r7 page: stories in 5
# balanced columns, labeled fields (markets + numbers + technology /
# late-results tickers under the title; quote / sport / weather /
# weekend panels above the stories), picture tiles 30px.
# Readability pass (a reader said the type looked stacked): story
# text runs at an 8px line pitch, header bars grew to 11-12px so
# their letters no longer touch the edges, bold no longer stamps
# into the next cell (that filled the counters of A/D/O/R and merged
# letters), and scene art is clipped to its area above each card's
# banner band so no star or shape can reach the banner text.
# 20261128 changes: all 13 scene subjects redrawn for Saturday's
# stories — the four top cards now show the drone barrage over
# Ukraine, the Kunar school blast, Taiwan's ballot and Victoria's
# election; the nine picture tiles gain vote, missile, flood and
# gavel scenes for Spain, Riyadh, El Nino and the Kenya verdict.
# Two r7 rendering bugs fixed: the card banners used the
# page-centering helper and overdrew each other (now centered per
# card), and _sin/_cos diverged at large starburst angles, throwing
# ~130px stray rays across the cards (now range-reduced).
# Late revision (47 stories, 24 fields): a third ticker row carries
# the TECHNOLOGY and LATE RESULTS fields; top cards slimmed to 66px
# and desk panels to 28px (their texts now fit two lines); the two
# 1px story gaps were dropped so all 47 stories fit the columns at
# the same 8px pitch; scene banners and tile captions now carry a
# key fact each (the Kunar toll, the referendum share, the 123).

import struct
import zlib

from stories import (
    DATE_CHECK,
    FIELD_NAMES,
    LATE_TICKER,
    MARKETS,
    NUMBERS,
    PICTURES,
    QUOTE,
    REGIONS,
    SPORT_TEXT,
    STORIES,
    TECH_TICKER,
    TIMELINE,
    TITLE,
    TOP_STORIES,
    WEATHER_TEXT,
    WEEKEND_TEXT,
)

W = 1024
H = 1024

PAPER = (247, 242, 231)
INK = (20, 20, 20)
GREY = (90, 86, 78)
RED = (163, 18, 18)
BLUE = (29, 78, 137)
GOLD = (198, 158, 40)
DARK = (24, 28, 36)
LIGHT = (232, 226, 214)
GREEN = (31, 94, 58)

# ---------------------------------------------------------------- 5x7 font
# Each glyph is 7 rows of 5 cells ('#' = on). Lowercase letters sit on
# rows 2..6 with descenders on row 6, like a real newspaper face.
_G = {}


def _g(ch, rows):
    _G[ch] = rows


_g("A", [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"])
_g("B", ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."])
_g("C", [".####", "#....", "#....", "#....", "#....", "#....", ".####"])
_g("D", ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."])
_g("E", ["#####", "#....", "#....", "####.", "#....", "#....", "#####"])
_g("F", ["#####", "#....", "#....", "####.", "#....", "#....", "#...."])
_g("G", [".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."])
_g("H", ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"])
_g("I", [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."])
_g("J", ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."])
_g("K", ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"])
_g("L", ["#....", "#....", "#....", "#....", "#....", "#....", "#####"])
_g("M", ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"])
_g("N", ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"])
_g("O", [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."])
_g("P", ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."])
_g("Q", [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"])
_g("R", ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"])
_g("S", [".####", "#....", "#....", ".###.", "....#", "....#", "####."])
_g("T", ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."])
_g("U", ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."])
_g("V", ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."])
_g("W", ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"])
_g("X", ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"])
_g("Y", ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."])
_g("Z", ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"])
_g("a", [".....", ".....", ".###.", "....#", ".####", "#...#", ".####"])
_g("b", ["#....", "#....", "####.", "#...#", "#...#", "#...#", "####."])
_g("c", [".....", ".....", ".####", "#....", "#....", "#....", ".####"])
_g("d", ["....#", "....#", ".####", "#...#", "#...#", "#...#", ".####"])
_g("e", [".....", ".....", ".###.", "#...#", "#####", "#....", ".###."])
_g("f", ["..##.", ".#...", ".#...", "#####", ".#...", ".#...", ".#..."])
_g("g", [".....", ".....", ".####", "#...#", "#...#", ".###.", "....#"])
_g("h", ["#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"])
_g("i", [".....", "..#..", ".....", ".##..", "..#..", "..#..", ".###."])
_g("j", ["...#.", ".....", "...#.", "...#.", "...#.", "...#.", "..##."])
_g("k", ["#....", "#....", "#...#", "#..#.", "#.#..", "##...", "#..#."])
_g("l", ["..#..", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."])
_g("m", [".....", ".....", "##.#.", "#.#.#", "#.#.#", "#...#", "#...#"])
_g("n", [".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"])
_g("o", [".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."])
_g("p", [".....", ".....", "####.", "#...#", "#...#", "####.", "#...."])
_g("q", [".....", ".....", ".####", "#...#", "#...#", ".####", "....#"])
_g("r", [".....", ".....", "#.##.", "##...", "#....", "#....", "#...."])
_g("s", [".....", ".....", ".####", "#....", ".###.", "....#", "####."])
_g("t", [".#...", ".#...", "#####", ".#...", ".#...", ".#...", ".#..."])
_g("u", [".....", ".....", "#...#", "#...#", "#...#", "#..##", ".##.#"])
_g("v", [".....", ".....", "#...#", "#...#", "#...#", ".#.#.", "..#.."])
_g("w", [".....", ".....", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."])
_g("x", [".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"])
_g("y", [".....", ".....", "#...#", "#...#", ".####", "....#", "..##."])
_g("z", [".....", ".....", "#####", "...#.", "..#..", ".#...", "#####"])
_g("0", [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."])
_g("1", ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."])
_g("2", [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"])
_g("3", ["####.", "....#", "....#", ".###.", "....#", "....#", "####."])
_g("4", ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."])
_g("5", ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."])
_g("6", [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."])
_g("7", ["#####", "....#", "...#.", "...#.", "..#..", "..#..", "..#.."])
_g("8", [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."])
_g("9", [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."])
_g(" ", [".....", ".....", ".....", ".....", ".....", ".....", "....."])
_g(".", [".....", ".....", ".....", ".....", ".....", ".##..", ".##.."])
_g(",", [".....", ".....", ".....", ".....", ".....", ".##..", ".#..."])
_g(":", [".....", ".##..", ".....", ".##..", ".....", ".##..", "....."])
_g(";", [".....", ".##..", ".....", ".##..", ".....", ".##..", ".#..."])
_g("'", ["..#..", "..#..", ".#...", ".....", ".....", ".....", "....."])
_g("-", [".....", ".....", ".....", "#####", ".....", ".....", "....."])
_g("(", ["...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."])
_g(")", [".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."])
_g("%", ["#...#", "#..#.", "...#.", "..#..", ".#...", "#..#.", "#...#"])
_g("/", ["....#", "...#.", "...#.", "..#..", ".#...", "#....", "#...."])
_g("?", [".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."])
_g("!", ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."])
_g("$", ["..#..", ".####", "#.#..", ".###.", "..#.#", "####.", "..#.."])
_g("+", [".....", ".....", "..#..", ".###.", "..#..", ".....", "....."])
_g("=", [".....", ".....", "#####", ".....", "#####", ".....", "....."])
_g('"', [".#.#.", ".#.#.", ".#.#.", ".....", ".....", ".....", "....."])
_g("&", [".###.", "#...#", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"])
_g("[", [".###.", ".#...", ".#...", ".#...", ".#...", ".#...", ".###."])
_g("]", [".###.", "...#.", "...#.", "...#.", "...#.", "...#.", ".###."])
_g("|", ["..#..", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."])

_MISSING = _G["?"]
_NORMALIZE = {
    "\u2013": "-",
    "\u2014": "-",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\u20ac": "E",
    "\u00a0": " ",
}


def _clean(text):
    return "".join(_NORMALIZE.get(ch, ch) for ch in text)


def text_width(text, scale=1, adv=5):
    return len(_clean(text)) * adv * scale


def wrap_text(text, max_chars):
    """Greedy word wrap; returns a list of lines, each <= max_chars."""
    words = _clean(text).split(" ")
    lines = []
    cur = ""
    for word in words:
        if not cur:
            cur = word
        elif len(cur) + 1 + len(word) <= max_chars:
            cur = cur + " " + word
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.buf = bytearray(bg * (w * h))
        self.clip = None

    def _idx(self, x, y):
        return (y * self.w + x) * 3

    def set_clip(self, x, y, w, h):
        """Restrict all drawing to the given rectangle until it is
        cleared. Scene painters use it to keep art in its own area."""
        self.clip = (x, y, x + w, y + h)

    def clear_clip(self):
        self.clip = None

    def px(self, x, y, color):
        if self.clip is not None:
            cx0, cy0, cx1, cy1 = self.clip
            if not (cx0 <= x < cx1 and cy0 <= y < cy1):
                return
        if 0 <= x < self.w and 0 <= y < self.h:
            i = self._idx(x, y)
            self.buf[i:i + 3] = bytes(color)

    def rect(self, x, y, w, h, color):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + w)
        y1 = min(self.h, y + h)
        if self.clip is not None:
            cx0, cy0, cx1, cy1 = self.clip
            x0 = max(x0, cx0)
            y0 = max(y0, cy0)
            x1 = min(x1, cx1)
            y1 = min(y1, cy1)
            if x1 <= x0 or y1 <= y0:
                return
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            self.buf[base:(base + (x1 - x0) * 3)] = bytes(color) * (x1 - x0)

    def hline(self, x, y, w, color):
        self.rect(x, y, w, 1, color)

    def vline(self, x, y, h, color):
        self.rect(x, y, 1, h, color)

    def line(self, x0, y0, x1, y1, color):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.px(x0, y0, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, color, fill=True):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                d = (xx - cx) ** 2 + (yy - cy) ** 2
                if fill:
                    if d <= r * r:
                        self.px(xx, yy, color)
                elif r * r - 2 * r <= d <= r * r:
                    self.px(xx, yy, color)

    def star(self, cx, cy, r, color):
        # 8-point starburst for explosions / stars.
        for k in range(8):
            ang = k * 3.14159 / 4.0
            x1 = int(cx + r * _cos(ang))
            y1 = int(cy + r * _sin(ang))
            self.line(cx, cy, x1, y1, color)
        self.circle(cx, cy, max(1, r // 3), color)

    def text(self, x, y, s, scale=1, color=INK, adv=5, bold=False):
        s = _clean(s)
        cx = x
        for ch in s:
            rows = _G.get(ch, _MISSING)
            for ry, row in enumerate(rows):
                for rx, cell in enumerate(row):
                    if cell == "#":
                        if scale == 1:
                            self.px(cx + rx, y + ry, color)
                            if bold and rx + 1 < 5 and row[rx + 1] == ".":
                                # Thicken only into an empty cell of
                                # the same glyph: stamping into the
                                # next letter filled counters (A, D,
                                # O, R) and merged adjacent letters.
                                self.px(cx + rx + 1, y + ry, color)
                        else:
                            self.rect(
                                cx + rx * scale, y + ry * scale,
                                scale, scale, color,
                            )
            cx += adv * scale
        return cx - x

    def text_center(self, y, s, scale=1, color=INK, adv=5, bold=False):
        w = text_width(s, scale, adv)
        return self.text((self.w - w) // 2, y, s, scale, color, adv, bold)


def _cos(a):
    # Cosine via the sine series on a shifted angle, so both share
    # the range reduction in _sin (the bare Taylor series diverges
    # for the starburst angles near 7*pi/4 and throws rays ~130px).
    return _sin(a + 1.5708)


def _sin(a):
    # Taylor sine, with the angle first folded into [-pi/2, pi/2]
    # by symmetry; outside that range the bare series is unusable.
    while a > 3.14159:
        a -= 2 * 3.14159
    while a < -3.14159:
        a += 2 * 3.14159
    if a > 1.5708:
        a = 3.14159 - a
    elif a < -1.5708:
        a = -3.14159 - a
    a2 = a * a
    return a - a * a2 / 6 + a * a2 * a2 / 120


# --------------------------------------------------------------------- PNG
def encode_png(canvas):
    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        return out

    raw = bytearray()
    for y in range(canvas.h):
        raw.append(0)
        start = y * canvas.w * 3
        raw += canvas.buf[start:start + canvas.w * 3]
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", canvas.w, canvas.h,
                                      8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    return png


# ------------------------------------------------------------------- scenes
def draw_drones(cv, x, y, w, h):
    cv.set_clip(x, y, w, h - 14)
    cv.rect(x, y, w, h, (16, 22, 38))
    for bx in range(x, y + h - 14, 3):
        pass
    # City skyline.
    heights = [16, 22, 12, 26, 18, 24, 14, 20, 11, 24, 16, 19]
    bx = x + 4
    for i, bh in enumerate(heights):
        bw = max(8, (w - 8) // len(heights) - 2)
        cv.rect(bx, y + h - bh - 8, bw, bh, (38, 44, 66))
        for wy in range(y + h - bh - 4, y + h - 10, 6):
            cv.rect(bx + 2, wy, 2, 2, (240, 200, 90))
        bx += bw + 2
    cv.rect(x, y + h - 8, w, 8, (10, 12, 20))
    # Explosions (kept clear of the banner band at the bottom).
    for ex, ey, r in [(x + 40, y + 12, 8), (x + w - 46, y + 11, 6)]:
        cv.star(ex, ey, r, (255, 170, 40))
        cv.star(ex, ey, r // 2, (255, 230, 120))
    # Drones: small crosses with rotor discs.
    for dx, dy in [(x + w // 2 - 30, y + 14), (x + w // 2 + 12, y + 22),
                   (x + w // 2 + 44, y + 10)]:
        cv.rect(dx - 7, dy - 1, 14, 2, (200, 205, 215))
        cv.rect(dx - 1, dy - 5, 2, 10, (200, 205, 215))
        cv.circle(dx - 8, dy - 6, 3, (200, 205, 215), fill=False)
        cv.circle(dx + 8, dy - 6, 3, (200, 205, 215), fill=False)
        cv.px(dx, dy, (255, 80, 60))
    cv.clear_clip()
    cv.rect(x, y + h - 14, w, 14, RED)
    label = "1,246 CLAIMED DOWNED"
    cv.text(x + (w - text_width(label, 1, 5)) // 2, y + h - 12,
            label, scale=1, color=(255, 255, 255), adv=5, bold=True)


def draw_school(cv, x, y, w, h):
    # Asadabad, Kunar: a schoolhouse under a dust cloud after the
    # depot blast next door. Shapes stay flat and bold.
    cv.set_clip(x, y, w, h - 14)
    cv.rect(x, y, w, h, (150, 190, 220))
    # School building, left of centre.
    bx, by = x + 26, y + 8
    cv.rect(bx, by + 6, 74, 12, (245, 240, 220))
    for rx in range(bx - 3, bx + 74, 6):
        cv.rect(rx, by + 3, 5, 3, (150, 60, 40))
    cv.rect(bx + 32, by + 11, 10, 7, (120, 80, 40))
    for wx in (bx + 8, bx + 56):
        cv.rect(wx, by + 9, 8, 5, (90, 130, 170))
    cv.rect(bx + 30, by - 2, 2, 5, (120, 80, 40))
    cv.rect(bx + 32, by - 2, 10, 4, RED)
    # Dust cloud and debris burst, right side.
    for cx, cy, r in [(x + w - 52, y + 10, 8), (x + w - 40, y + 7, 10),
                      (x + w - 28, y + 11, 7)]:
        cv.circle(cx, cy, r, (168, 160, 148))
    cv.star(x + w - 62, y + 13, 6, (255, 170, 40))
    cv.star(x + w - 62, y + 13, 3, (255, 230, 120))
    cv.rect(x, y + h - 8, w, 8, (96, 88, 76))
    cv.clear_clip()
    cv.rect(x, y + h - 14, w, 14, (24, 28, 36))
    label = "10 DEAD, 110 HURT"
    cv.text(x + (w - text_width(label, 1, 5)) // 2, y + h - 12,
            label, scale=1, color=(255, 255, 255), adv=5, bold=True)


def draw_ballot(cv, x, y, w, h):
    # Taiwan votes: a ballot box and paper, warplanes overhead.
    cv.set_clip(x, y, w, h - 14)
    cv.rect(x, y, w, h, (24, 28, 36))
    # Ballot box, centre-left.
    bx, by = x + 62, y + 9
    cv.rect(bx, by, 66, 11, (245, 242, 235))
    cv.hline(bx + 10, by + 3, 46, INK)
    cv.rect(bx + 28, y + 1, 12, 8, (255, 255, 255))
    cv.px(bx + 32, y + 4, RED)
    cv.px(bx + 35, y + 5, RED)
    # Warplanes: three dart silhouettes top-right.
    for px, py in [(x + w - 74, y + 4), (x + w - 48, y + 8),
                   (x + w - 24, y + 3)]:
        cv.line(px, py, px + 12, py + 3, (200, 205, 215))
        cv.line(px + 12, py + 3, px, py + 6, (200, 205, 215))
        cv.line(px + 3, py + 1, px + 3, py + 5, (200, 205, 215))
    cv.clear_clip()
    cv.rect(x, y + h - 14, w, 14, GOLD)
    label = "REFERENDUM: 62.79% IN"
    cv.text(x + (w - text_width(label, 1, 5)) // 2, y + h - 12,
            label, scale=1, color=INK, adv=5, bold=True)


def draw_victoria(cv, x, y, w, h):
    # Victoria votes: Southern Cross over a ballot box.
    cv.set_clip(x, y, w, h - 14)
    cv.rect(x, y, w, h, (18, 52, 110))
    # Ballot box, left.
    bx, by = x + 22, y + 9
    cv.rect(bx, by, 58, 11, (245, 242, 235))
    cv.hline(bx + 9, by + 3, 40, INK)
    cv.rect(bx + 24, y + 1, 11, 8, (255, 255, 255))
    cv.px(bx + 27, y + 4, BLUE)
    cv.px(bx + 30, y + 5, BLUE)
    # Southern Cross: five white stars, right side.
    for sx, sy, r in [(x + w - 30, y + 3, 3), (x + w - 38, y + 9, 2),
                      (x + w - 24, y + 10, 2), (x + w - 33, y + 15, 2),
                      (x + w - 44, y + 5, 2)]:
        cv.star(sx, sy, r, (255, 255, 255))
    cv.clear_clip()
    cv.rect(x, y + h - 14, w, 14, (24, 28, 36))
    label = "12 YEARS OF LABOR END"
    cv.text(x + (w - text_width(label, 1, 5)) // 2, y + h - 12,
            label, scale=1, color=(255, 255, 255), adv=5, bold=True)


SCENES = {
    "drones": draw_drones,
    "school": draw_school,
    "ballot": draw_ballot,
    "victoria": draw_victoria,
}

# ------------------------------------------- picture-desk mini scenes
# Nine small panorama tiles (about 106x22) for the DAY IN PICTURES band.
# Same primitives as the big scenes; shapes stay bold and simple so they
# read at tile size.


def draw_storm(cv, x, y, w, h):
    cv.rect(x, y, w, h, (34, 40, 58))
    for cx, cy, r in [(x + 16, y + 5, 6), (x + 30, y + 4, 7),
                      (x + w - 30, y + 4, 7), (x + w - 16, y + 5, 6)]:
        cv.circle(cx, cy, r, (92, 98, 112))
    mx = x + w // 2
    cv.line(mx, y + 3, mx - 4, y + 11, GOLD)
    cv.line(mx - 4, y + 11, mx + 1, y + 11, GOLD)
    cv.line(mx + 1, y + 11, mx - 5, y + h - 2, GOLD)
    for rx in range(x + 6, x + w - 4, 12):
        cv.line(rx, y + h - 7, rx - 2, y + h - 3, (140, 165, 200))
    cv.rect(x, y + h - 2, w, 2, (10, 12, 20))


def draw_parade(cv, x, y, w, h):
    cv.rect(x, y, w, h, (165, 200, 232))
    cv.circle(x + 28, y + 10, 9, RED)
    cv.vline(x + 24, y + 2, 16, (255, 255, 255))
    cv.vline(x + 32, y + 2, 16, (255, 255, 255))
    cv.line(x + 24, y + 17, x + 27, y + h - 3, INK)
    cv.line(x + 32, y + 17, x + 29, y + h - 3, INK)
    cv.rect(x + 25, y + h - 4, 7, 3, (120, 80, 40))
    cv.circle(x + w - 24, y + 8, 6, GOLD)
    cv.line(x + w - 27, y + 13, x + w - 25, y + h - 3, INK)
    cv.line(x + w - 21, y + 13, x + w - 23, y + h - 3, INK)
    cv.rect(x + w - 28, y + h - 4, 7, 3, (120, 80, 40))
    cv.rect(x, y + h - 2, w, 2, (90, 95, 105))


def draw_tanker(cv, x, y, w, h):
    cv.rect(x, y, w, h, (150, 190, 220))
    cv.rect(x, y + h - 8, w, 8, (28, 74, 118))
    cv.rect(x + 14, y + h - 12, w - 28, 4, (30, 30, 34))
    for i, col in enumerate([RED, BLUE, GOLD, GREEN]):
        cv.rect(x + 20 + i * 12, y + h - 16, 10, 4, col)
    cv.vline(x + w // 2, y + 3, 8, (30, 30, 34))
    mx, my = x + w - 18, y + h - 5
    cv.circle(mx, my, 3, INK)
    for dx, dy in [(-5, 0), (5, 0), (0, -5), (-4, -4), (4, -4)]:
        cv.line(mx, my, mx + dx, my + dy, INK)
    for wx in range(x + 4, x + w - 8, 16):
        cv.hline(wx, y + h - 3, 7, (200, 225, 245))


def draw_virus(cv, x, y, w, h):
    cv.rect(x, y, w, h, (44, 32, 44))
    cx, cy = x + w // 2, y + h // 2
    for k in range(8):
        ang = k * 3.14159 / 4.0
        x1 = int(cx + 11 * _cos(ang))
        y1 = int(cy + 9 * _sin(ang))
        cv.line(cx, cy, x1, y1, (120, 170, 80))
        cv.circle(x1, y1, 2, (120, 170, 80))
    cv.circle(cx, cy, 6, (120, 170, 80))
    cv.circle(cx - 2, cy - 1, 2, (70, 110, 50))
    cv.rect(x + w - 13, y + 3, 7, 2, (235, 235, 235))
    cv.rect(x + w - 11, y + 1, 2, 7, (235, 235, 235))


def draw_chart(cv, x, y, w, h):
    cv.rect(x, y, w, h, DARK)
    cv.vline(x + 6, y + 2, h - 4, GREY)
    cv.hline(x + 6, y + h - 3, w - 10, GREY)
    for i, bh in enumerate([4, 7, 10, 14]):
        cv.rect(x + 12 + i * 16, y + h - 3 - bh, 9, bh, GREEN)
    pts = [(x + 16, y + h - 8), (x + 32, y + h - 11),
           (x + 48, y + h - 14), (x + 64, y + h - 18),
           (x + 84, y + 4)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        cv.line(ax, ay, bx, by, GOLD)
    cv.line(x + 84, y + 4, x + 78, y + 5, GOLD)
    cv.line(x + 84, y + 4, x + 83, y + 10, GOLD)


def draw_flood(cv, x, y, w, h):
    # El Nino floods: houses standing in water.
    cv.rect(x, y, w, h, (150, 190, 220))
    cv.rect(x, y + h - 7, w, 7, (28, 74, 118))
    cv.rect(x + 16, y + 4, 17, 8, (245, 240, 220))
    cv.line(x + 14, y + 4, x + 24, y + 1, (150, 60, 40))
    cv.line(x + 24, y + 1, x + 35, y + 4, (150, 60, 40))
    cv.rect(x + 22, y + 7, 4, 5, (120, 80, 40))
    cv.rect(x + w - 34, y + 6, 13, 6, (232, 226, 214))
    cv.line(x + w - 36, y + 6, x + w - 27, y + 3, (150, 60, 40))
    cv.line(x + w - 27, y + 3, x + w - 19, y + 6, (150, 60, 40))
    for wx in range(x + 5, x + w - 10, 15):
        cv.hline(wx, y + h - 4, 8, (200, 225, 245))


def draw_vote(cv, x, y, w, h):
    # Spain votes Sunday: a ballot box with a paper going in.
    cv.rect(x, y, w, h, (232, 226, 214))
    bx = x + w // 2
    cv.rect(bx - 14, y + 7, 28, 8, (24, 28, 36))
    cv.hline(bx - 8, y + 9, 16, GOLD)
    cv.rect(bx - 4, y + 1, 9, 6, (255, 255, 255))
    cv.px(bx - 1, y + 3, RED)
    cv.px(bx + 1, y + 4, RED)
    cv.rect(x + 8, y + 11, 12, 2, RED)
    cv.rect(x + w - 20, y + 11, 12, 2, GOLD)


def draw_missile(cv, x, y, w, h):
    # Riyadh intercept: a missile streaking up into a burst.
    cv.rect(x, y, w, h, (34, 40, 58))
    for off in (0, 1):
        cv.line(x + 16, y + h - 3 + off, x + w - 32, y + 3 + off,
                (200, 205, 215))
    cv.rect(x + w - 34, y + 1, 5, 4, RED)
    cv.line(x + 16, y + h - 3, x + 10, y + h - 6, (255, 170, 40))
    cv.line(x + 17, y + h - 4, x + 12, y + h - 1, (255, 170, 40))
    cv.star(x + w - 18, y + 5, 6, GOLD)
    cv.star(x + w - 18, y + 5, 3, (255, 230, 120))


def draw_gavel(cv, x, y, w, h):
    # Kenya verdict: a judge's gavel over its sound block.
    cv.rect(x, y, w, h, (206, 196, 168))
    cv.rect(x + 26, y + 2, 20, 5, (120, 80, 40))
    cv.rect(x + 24, y + 1, 3, 7, (96, 64, 32))
    cv.rect(x + 45, y + 1, 3, 7, (96, 64, 32))
    cv.line(x + 36, y + 7, x + 50, y + 13, (120, 80, 40))
    cv.line(x + 37, y + 7, x + 51, y + 13, (120, 80, 40))
    cv.rect(x + 56, y + 12, 22, 3, (96, 64, 32))
    cv.line(x + 18, y + 3, x + 14, y + 1, INK)
    cv.line(x + 54, y + 3, x + 58, y + 1, INK)


MINIS = {
    "storm": draw_storm,
    "parade": draw_parade,
    "tanker": draw_tanker,
    "virus": draw_virus,
    "chart": draw_chart,
    "vote": draw_vote,
    "missile": draw_missile,
    "flood": draw_flood,
    "gavel": draw_gavel,
}

# ------------------------------------------------------------- map + layout
# Schematic continents as (x, y, w, h) blocks on a 360x64 map.
CONTINENTS = [
    (8, 10, 62, 26),    # North America
    (30, 38, 26, 22),   # South America
    (168, 8, 30, 20),   # Europe
    (172, 30, 34, 26),  # Africa
    (206, 8, 110, 30),  # Asia
    (300, 44, 34, 14),  # Oceania
]
MAP_DOTS = [
    (182, 16), (120, 22), (60, 24), (188, 40), (250, 22),
    (292, 26), (316, 50), (150, 14), (230, 34), (270, 18),
]


def story_height(story, text_w):
    chars = text_w // 5
    hl = wrap_text(story["headline"], chars)
    sm = wrap_text(story["summary"], chars)
    # Headline lines at an 8px pitch (7px glyphs + 1px of air),
    # summary lines at an 8px pitch, and the source line in an 8px
    # slot. The old 7px pitch left no leading at all, so the lines
    # touched and read as one stacked block. The late revision
    # dropped the extra 1px gaps around the summary so 47 stories
    # fit at this pitch.
    return len(hl) * 8 + len(sm) * 8 + 8


def _adjusted_heights(stories, text_w):
    """Per-story height plus 12px for the region header of each region's
    first story, so the partition accounts for headers too. The renderer
    draws a header exactly for those stories (see render_page)."""
    heights = []
    prev = None
    for s in stories:
        h = story_height(s, text_w)
        if s["region"] != prev:
            h += 12
            prev = s["region"]
        heights.append(h)
    return heights


def balance_columns(stories, ncols, text_w):
    """Contiguous partition into ncols columns minimising the tallest
    column (dynamic programming). A greedy cut overshoots by a whole
    story; the DP keeps the max column at ceil(total / ncols)."""
    heights = _adjusted_heights(stories, text_w)
    n = len(heights)
    prefix = [0]
    for h in heights:
        prefix.append(prefix[-1] + h)
    inf = float("inf")
    # dp[k][i] = min possible max column height for first i stories in k cols.
    dp = [[inf] * (n + 1) for _ in range(ncols + 1)]
    cut = [[0] * (n + 1) for _ in range(ncols + 1)]
    dp[0][0] = 0
    for k in range(1, ncols + 1):
        for i in range(1, n + 1):
            for j in range(k - 1, i):
                if dp[k - 1][j] == inf:
                    continue
                cand = max(dp[k - 1][j], prefix[i] - prefix[j])
                if cand < dp[k][i]:
                    dp[k][i] = cand
                    cut[k][i] = j
    cols = []
    i = n
    for k in range(ncols, 0, -1):
        j = cut[k][i]
        cols.append([(stories[t], heights[t]) for t in range(j, i)])
        i = j
    cols.reverse()
    return cols


def render_page():
    cv = Canvas(W, H, PAPER)
    # Thin outer frame.
    cv.rect(0, 0, W, 3, INK)
    cv.rect(0, H - 3, W, 3, INK)
    cv.rect(0, 0, 3, H, INK)
    cv.rect(W - 3, 0, 3, H, INK)

    # --- Masthead -------------------------------------------------------
    cv.rect(8, 6, W - 16, 30, DARK)
    cv.text_center(7, "THE WORLD IN ONE DAY", scale=4, color=(255, 255, 255),
                   adv=6)

    # --- Title formula line (carries the date, so no separate dateline) --
    y = 40
    for line in wrap_text(TITLE, 166):
        cv.text(12, y, line, scale=1, color=INK, adv=6, bold=True)
        y += 9

    # --- Desk tickers: MARKETS AT A GLANCE + THE DAY IN NUMBERS ---------
    cv.rect(12, y, W - 24, 11, DARK)
    lx = cv.text(16, y + 2, "MARKETS AT A GLANCE", scale=1, color=GOLD,
                 adv=5, bold=True)
    cv.text(16 + lx + 10, y + 2, "  |  ".join(
        name + " " + value for name, value in MARKETS),
        scale=1, color=(255, 255, 255), adv=5)
    y += 12
    cv.rect(12, y, W - 24, 11, LIGHT)
    cv.rect(12, y, W - 24, 1, INK)
    cv.rect(12, y + 10, W - 24, 1, INK)
    lx = cv.text(16, y + 2, "THE DAY IN NUMBERS", scale=1, color=RED,
                 adv=5, bold=True)
    cv.text(16 + lx + 10, y + 2, "  |  ".join(NUMBERS), scale=1,
            color=INK, adv=5)
    y += 12
    # --- Third ticker row: TECHNOLOGY + LATE RESULTS fields ------------
    cv.rect(12, y, W - 24, 11, LIGHT)
    cv.rect(12, y, W - 24, 1, INK)
    cv.rect(12, y + 10, W - 24, 1, INK)
    lx = cv.text(16, y + 2, "TECHNOLOGY", scale=1, color=RED,
                 adv=5, bold=True)
    cv.text(16 + lx + 10, y + 2, "  |  ".join(TECH_TICKER), scale=1,
            color=INK, adv=5)
    lx = cv.text(520, y + 2, "LATE RESULTS", scale=1, color=RED,
                 adv=5, bold=True)
    cv.text(520 + lx + 10, y + 2, "  |  ".join(LATE_TICKER), scale=1,
            color=INK, adv=5)
    y += 12

    # --- Top illustrated cards ------------------------------------------
    card_y = y
    card_h = 66
    card_w = (W - 24 - 3 * 6) // 4
    for i, top in enumerate(TOP_STORIES):
        cx = 12 + i * (card_w + 6)
        cv.rect(cx, card_y, card_w, card_h, (255, 255, 255))
        cv.rect(cx, card_y, card_w, 1, INK)
        cv.rect(cx, card_y + card_h - 1, card_w, 1, INK)
        cv.rect(cx, card_y, 1, card_h, INK)
        cv.rect(cx + card_w - 1, card_y, 1, card_h, INK)
        SCENES[top["scene"]](cv, cx + 3, card_y + 3, card_w - 6, 30)
        cv.text(cx + 4, card_y + 38, top["kicker"], scale=1, color=RED,
                adv=5, bold=True)
        hy = card_y + 48
        for line in wrap_text(top["headline"], (card_w - 8) // 5):
            cv.text(cx + 4, hy, line, scale=1, color=INK, adv=5, bold=True)
            hy += 9
        cv.text(cx + 4, hy, top["caption"], scale=1, color=GREY, adv=5)
    y = card_y + card_h

    # --- DATE CHECK + map + timeline strip -------------------------------
    strip_y = y
    strip_h = 68
    cv.rect(12, strip_y, W - 24, strip_h, LIGHT)
    cv.rect(12, strip_y, W - 24, 1, INK)
    cv.rect(12, strip_y + strip_h - 1, W - 24, 1, INK)
    # DATE CHECK text, left ~640px.
    dx = 20
    dy = strip_y + 6
    cv.text(dx, dy, "DATE CHECK", scale=1, color=RED, adv=5, bold=True)
    dy += 10
    for line in wrap_text(DATE_CHECK, 118):
        cv.text(dx, dy, line, scale=1, color=INK, adv=5)
        dy += 8
    # Timeline, below the date check.
    dy += 2
    cv.text(dx, dy, "UTC TIMELINE", scale=1, color=RED, adv=5, bold=True)
    dy += 9
    tline = "  |  ".join(t + " " + label for t, label in TIMELINE)
    for line in wrap_text(tline, 118):
        cv.text(dx, dy, line, scale=1, color=INK, adv=5)
        dy += 8
    # Schematic world map, right ~330px.
    mx = W - 12 - 350
    my = strip_y + 3
    cv.text(mx, my, "WORLD MAP - 11 REGIONS", scale=1, color=INK, adv=5,
            bold=True)
    my += 8
    for (cx0, cy0, cw, ch) in CONTINENTS:
        cv.rect(mx + cx0, my + cy0, cw, ch, (150, 180, 205))
    for (px, py) in MAP_DOTS:
        cv.circle(mx + px, my + py, 2, RED)
    cv.text(mx, my + 57, "RED DOTS: TOP STORY REGIONS", scale=1,
            color=GREY, adv=5)
    y = strip_y + strip_h + 1

    # --- DAY IN PICTURES band: 9 mini scenes ----------------------------
    band_y = y
    cv.text(12, band_y, "THE DAY IN PICTURES", scale=1, color=RED, adv=5,
            bold=True)
    note = "13 DRAWN SCENES IN ALL: 4 CARDS + 9 TILES"
    cv.text(W - 12 - text_width(note, 1, 5), band_y, note, scale=1,
            color=GREY, adv=5)
    tile_y = band_y + 9
    tile_w = (W - 16 - 8 * 2) // 9
    tile_h = 28
    for i, (key, caption) in enumerate(PICTURES):
        tx = 8 + i * (tile_w + 2)
        cv.rect(tx, tile_y, tile_w, tile_h, (255, 255, 255))
        cv.rect(tx, tile_y, tile_w, 1, INK)
        cv.rect(tx, tile_y + tile_h - 1, tile_w, 1, INK)
        cv.rect(tx, tile_y, 1, tile_h, INK)
        cv.rect(tx + tile_w - 1, tile_y, 1, tile_h, INK)
        # Mini scenes are clipped to their 16px area, so a spike or
        # ray can never reach the caption band below them.
        cv.set_clip(tx + 2, tile_y + 2, tile_w - 4, 16)
        MINIS[key](cv, tx + 2, tile_y + 2, tile_w - 4, 16)
        cv.clear_clip()
        cv.rect(tx + 1, tile_y + tile_h - 11, tile_w - 2, 10, DARK)
        cw = text_width(caption, 1, 5)
        cv.text(tx + (tile_w - cw) // 2, tile_y + tile_h - 9, caption,
                scale=1, color=(255, 255, 255), adv=5, bold=True)
    y = tile_y + tile_h

    # --- Desk field panels: quote, sport, weather, weekend --------------
    panels = [
        ("QUOTE OF THE DAY", '"' + QUOTE[0] + '" - ' + QUOTE[1]),
        ("SPORT", SPORT_TEXT),
        ("WEATHER WATCH", WEATHER_TEXT),
        ("THE WEEKEND AHEAD", WEEKEND_TEXT),
    ]
    panel_w = (W - 16 - 3 * 2) // 4
    panel_h = 28
    for i, (label, body) in enumerate(panels):
        px0 = 8 + i * (panel_w + 2)
        cv.rect(px0, y, panel_w, panel_h, (255, 255, 255))
        cv.rect(px0, y, panel_w, 1, INK)
        cv.rect(px0, y + panel_h - 1, panel_w, 1, INK)
        cv.rect(px0, y, 1, panel_h, INK)
        cv.rect(px0 + panel_w - 1, y, 1, panel_h, INK)
        cv.rect(px0, y, panel_w, 11, DARK)
        cv.text(px0 + 4, y + 2, label, scale=1, color=(255, 255, 255),
                adv=5, bold=True)
        ty = y + 12
        for line in wrap_text(body, (panel_w - 8) // 5):
            cv.text(px0 + 4, ty, line, scale=1, color=INK, adv=5)
            ty += 8
    y += panel_h

    # --- Stories in 5 balanced columns -----------------------------------
    stories_top = y
    stories_h = H - 7 - stories_top
    ncols = 5
    col_w = (W - 16 - (ncols - 1) * 2) // ncols
    text_w = col_w - 4
    cols = balance_columns(STORIES, ncols, text_w)
    max_h = 0
    # prev_region is NOT reset per column: a column that starts mid-region
    # draws no header, exactly matching the +12 in _adjusted_heights.
    prev_region = None
    for ci, col in enumerate(cols):
        cx = 8 + ci * (col_w + 2)
        cy = stories_top
        for story, sh in col:
            if story["region"] != prev_region:
                cv.rect(cx, cy, col_w, 12, DARK)
                cv.text(cx + 3, cy + 2, story["region"], scale=1,
                        color=(255, 255, 255), adv=5, bold=True)
                cy += 12
                prev_region = story["region"]
            hy = cy
            for line in wrap_text(story["headline"], text_w // 5):
                cv.text(cx + 2, hy, line, scale=1, color=INK, adv=5,
                        bold=True)
                hy += 8
            for line in wrap_text(story["summary"], text_w // 5):
                cv.text(cx + 2, hy, line, scale=1, color=INK, adv=5)
                hy += 8
            cv.text(cx + 2, hy, story["source"] + " - " + story["tag"],
                    scale=1, color=GREY, adv=5)
            hy += 8
            cy = hy
        max_h = max(max_h, cy - stories_top)

    stats = {
        "stories": len(STORIES),
        "regions": len({s["region"] for s in STORIES}),
        "fields": len(FIELD_NAMES),
        "cards": len(TOP_STORIES),
        "scenes": len(TOP_STORIES) + len(PICTURES),
        "max_column_height": max_h,
        "stories_area_height": stories_h,
        "overflow": max_h > stories_h,
    }
    return encode_png(cv), stats


if __name__ == "__main__":
    from stories import check

    check()
    png, stats = render_page()
    print(stats)
    print("png bytes:", len(png))
    assert len(png) <= 1048576, len(png)
    assert not stats["overflow"], stats
