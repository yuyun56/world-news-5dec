#!/usr/bin/env python3
"""World News in One Image - Saturday 5 December 2026.

A program that draws a newspaper front page summing up the day's world
news and writes it to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png).

Pure Python 3 standard library: the PNG is encoded by hand (zlib + struct),
the type is a hand-built 5x7 bitmap font, and every scene is drawn from
rectangles, lines and circles. No network, no files read, no time, no
randomness: two runs write byte-identical output.

Stories (wire reports, 5 Dec 2026):
  HERO   Russia's overnight strikes on Ukraine kill at least 12; missiles
         hit Kyiv and a dam on the Dnipro.
  HORMUZ A US F-16 goes down near the Strait of Hormuz; the pilot is
         rescued. Iran claims another US jet shot it down; unverified.
  FORT HOOD  The US military executes Nidal Hasan by firing squad - its
         first execution in over 60 years.
  SAROV  A blast at Russia's Sarov nuclear weapons centre kills five.
  SPACE  China's Tianwen-2 samples the asteroid Kamo'oalewa, the smallest
         body ever sampled.
  MARKETS  Nvidia misses its SEC filing deadline; US stocks slide.
         US jobs fall 6,000; unemployment 4.0%.
  ALSO   Bolton sentenced to 6 months; Reko Diq siege ends; Gaza meningitis
         outbreak four times larger; Seoul cuts Yoon's term to 23 years.
"""

import os
import struct
import zlib

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
W, H = 1024, 1024

PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (179, 38, 30)
BLUE = (31, 78, 121)
GOLD = (200, 164, 21)
GREY = (107, 107, 107)
LIGHT = (232, 222, 199)
SKY = (174, 205, 225)
SEA = (46, 111, 149)
DARK = (43, 33, 24)


# ---------------------------------------------------------------- PNG output

def write_png(path, rgb, w, h):
    """Write an RGB bytearray as a PNG (colour type 2, 8 bit)."""
    def chunk(kind, data):
        c = struct.pack(">I", len(data)) + kind + data
        return c + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    raw = bytearray()
    stride = w * 3
    for y in range(h):
        raw.append(0)
        raw += rgb[y * stride:(y + 1) * stride]
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


# ---------------------------------------------------------------- 5x7 font
# Each glyph: 7 rows, 5 bits (bit 4 = leftmost column). Uppercase only;
# lowercase input is uppercased by the text helpers.

FONT = {
    "A": (0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "B": (0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E),
    "C": (0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E),
    "D": (0x1E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x1E),
    "E": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F),
    "F": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10),
    "G": (0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F),
    "H": (0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "I": (0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "J": (0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C),
    "K": (0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11),
    "L": (0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F),
    "M": (0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11),
    "N": (0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11),
    "O": (0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "P": (0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10),
    "Q": (0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D),
    "R": (0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11),
    "S": (0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E),
    "T": (0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
    "U": (0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "V": (0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04),
    "W": (0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11),
    "X": (0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11),
    "Y": (0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04),
    "Z": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F),
    "0": (0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E),
    "1": (0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "2": (0x0E, 0x11, 0x01, 0x06, 0x08, 0x10, 0x1F),
    "3": (0x1F, 0x02, 0x04, 0x02, 0x01, 0x11, 0x0E),
    "4": (0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
    "5": (0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
    "6": (0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E),
    "7": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
    "8": (0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
    "9": (0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C),
    " ": (0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00),
    ".": (0x00, 0x00, 0x00, 0x00, 0x00, 0x0C, 0x0C),
    ",": (0x00, 0x00, 0x00, 0x00, 0x0C, 0x04, 0x08),
    ":": (0x00, 0x0C, 0x0C, 0x00, 0x0C, 0x0C, 0x00),
    ";": (0x00, 0x0C, 0x0C, 0x00, 0x0C, 0x04, 0x08),
    "'": (0x04, 0x04, 0x08, 0x00, 0x00, 0x00, 0x00),
    "-": (0x00, 0x00, 0x00, 0x0E, 0x00, 0x00, 0x00),
    "!": (0x04, 0x04, 0x04, 0x04, 0x04, 0x00, 0x04),
    "?": (0x0E, 0x11, 0x01, 0x06, 0x04, 0x00, 0x04),
    "(": (0x02, 0x04, 0x08, 0x08, 0x08, 0x04, 0x02),
    ")": (0x08, 0x04, 0x02, 0x02, 0x02, 0x04, 0x08),
    "$": (0x04, 0x0F, 0x14, 0x0E, 0x05, 0x1E, 0x04),
    "%": (0x19, 0x1A, 0x02, 0x04, 0x08, 0x0B, 0x13),
    "/": (0x01, 0x02, 0x02, 0x04, 0x08, 0x08, 0x10),
    "&": (0x0C, 0x12, 0x14, 0x08, 0x15, 0x12, 0x0D),
    "+": (0x00, 0x04, 0x04, 0x0E, 0x04, 0x04, 0x00),
    "=": (0x00, 0x00, 0x0E, 0x00, 0x0E, 0x00, 0x00),
    "*": (0x00, 0x15, 0x0E, 0x15, 0x00, 0x00, 0x00),
    '"': (0x0A, 0x0A, 0x00, 0x00, 0x00, 0x00, 0x00),
}


# ---------------------------------------------------------------- canvas

class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(w * h * 3)
        self.fill(bg)

    def fill(self, color):
        r, g, b = color
        for i in range(0, len(self.px), 3):
            self.px[i], self.px[i + 1], self.px[i + 2] = r, g, b

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = color

    def rect(self, x, y, w, h, color):
        for yy in range(max(0, y), min(self.h, y + h)):
            base = (yy * self.w + max(0, x)) * 3
            for xx in range(max(0, x), min(self.w, x + w)):
                self.px[base], self.px[base + 1], self.px[base + 2] = color
                base += 3

    def hline(self, x0, x1, y, color, thick=1):
        for t in range(thick):
            self.rect(x0, y + t, x1 - x0, 1, color)

    def vline(self, x, y0, y1, color, thick=1):
        for t in range(thick):
            self.rect(x + t, y0, 1, y1 - y0, color)

    def line(self, x0, y0, x1, y1, color):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, color):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, color)

    def ring(self, cx, cy, r, color, thick=2):
        for yy in range(cy - r - thick, cy + r + thick + 1):
            for xx in range(cx - r - thick, cx + r + thick + 1):
                d = ((xx - cx) ** 2 + (yy - cy) ** 2) ** 0.5
                if r - thick < d <= r:
                    self.set(xx, yy, color)

    def text(self, x, y, s, scale, color):
        """Draw uppercase text; returns width in pixels."""
        s = s.upper()
        cx = x
        for ch in s:
            glyph = FONT.get(ch)
            if glyph is None:
                cx += 6 * scale
                continue
            for row in range(7):
                bits = glyph[row]
                for col in range(5):
                    if bits & (1 << (4 - col)):
                        self.rect(cx + col * scale, y + row * scale,
                                  scale, scale, color)
            cx += 6 * scale
        return cx - x

    def text_w(self, s, scale):
        return len(s.upper()) * 6 * scale - scale

    def center(self, y, s, scale, color):
        w = self.text_w(s, scale)
        self.text((self.w - w) // 2, y, s, scale, color)

    def wrap(self, x, y, max_w, s, scale, color, leading=None):
        """Word-wrap text in a box; returns y after the last line."""
        if leading is None:
            leading = 7 * scale + 4
        words = s.upper().split(" ")
        lines, cur = [], ""
        for word in words:
            trial = (cur + " " + word).strip()
            if self.text_w(trial, scale) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        for line in lines:
            self.text(x, y, line, scale, color)
            y += leading
        return y


# ---------------------------------------------------------------- scenes

def draw_skyline(cv, x, y, w, h):
    """A city skyline at dusk with missile arcs and smoke, for the hero."""
    cv.rect(x, y, w, h, SKY)
    cv.circle(x + int(w * 0.80), y + 42, 26, (244, 224, 150))
    cv.rect(x, y + h - 58, w, 58, (52, 58, 66))
    # buildings (kept inside the scene: tops stay below its top edge)
    heights = [52, 78, 64, 92, 72, 100, 84, 58, 74, 96, 66, 54]
    bw = w // len(heights)
    for i, bh in enumerate(heights):
        bx = x + i * bw
        cv.rect(bx + 2, y + h - 58 - bh, bw - 4, bh, DARK)
        for wy in range(y + h - 52 - bh, y + h - 62, 16):
            for wx in range(bx + 7, bx + bw - 7, 12):
                cv.rect(wx, wy, 4, 6, GOLD)
    # dam wall across the lower right
    cv.rect(x + int(w * 0.55), y + h - 46, int(w * 0.45), 46, (90, 96, 104))
    cv.rect(x + int(w * 0.55), y + h - 46, int(w * 0.45), 5, LIGHT)
    for i in range(6):
        gx = x + int(w * 0.58) + i * 34
        cv.vline(gx, y + h - 41, y + h - 6, (60, 64, 72), 2)
    # river in front of the dam
    cv.rect(x, y + h - 14, int(w * 0.55), 14, SEA)
    # missile arcs with fire heads
    for (sx, sy, ex, ey) in ((x + 60, y + 10, x + 240, y + h - 90),
                             (x + 330, y + 4, x + 470, y + h - 120),
                             (x + 540, y + 12, x + 660, y + h - 80)):
        steps = 24
        for t in range(steps + 1):
            fx = sx + (ex - sx) * t / steps
            fy = sy + (ey - sy) * t / steps - 46 * (1 - (2 * t / steps - 1) ** 2)
            cv.circle(int(fx), int(fy), 2, RED if t > steps - 4 else (255, 220, 160))
        cv.circle(ex, ey, 7, (255, 120, 40))
        cv.circle(ex, ey, 3, (255, 230, 120))
    # smoke plumes
    for (cx, cy, r) in ((x + 250, y + h - 120, 16), (x + 480, y + h - 150, 13),
                        (x + 660, y + h - 110, 11)):
        cv.circle(cx, cy, r, (120, 120, 118))
        cv.circle(cx + 8, cy - 10, r - 4, (140, 140, 136))


def draw_jet_sea(cv, x, y, w, h):
    cv.rect(x, y, w, h, SKY)
    cv.rect(x, y + int(h * 0.62), w, h - int(h * 0.62), SEA)
    for i in range(8):
        wx = x + 12 + i * 40
        cv.line(wx, y + int(h * 0.62) + 12, wx + 22, y + int(h * 0.62) + 6, LIGHT)
    # jet diving, nose down (fuselage drawn thick, three parallel strokes)
    jx, jy = x + int(w * 0.42), y + int(h * 0.34)
    for off in (-2, 0, 2):
        cv.line(jx - 52, jy + 18 + off, jx + 44, jy - 22 + off, DARK)
    cv.line(jx - 52, jy + 18, jx - 52, jy + 30, DARK)
    cv.line(jx - 10, jy + 2, jx - 26, jy + 26, DARK)
    cv.line(jx - 10, jy + 2, jx + 6, jy + 22, DARK)
    cv.circle(jx + 44, jy - 22, 4, RED)
    # smoke trail
    for t in range(10):
        cv.circle(jx - 60 - t * 7, jy + 22 + t * 2, 6 - t // 3, (200, 200, 196))
    # rescue boat and ring
    bx, by = x + int(w * 0.66), y + int(h * 0.76)
    cv.rect(bx - 34, by, 68, 14, (255, 90, 40))
    cv.rect(bx - 20, by - 12, 26, 12, PAPER)
    cv.ring(bx + 4, by - 30, 10, RED, 3)
    cv.circle(bx + 4, by - 30, 3, RED)


def draw_columns(cv, x, y, w, h):
    cv.rect(x, y, w, h, LIGHT)
    cv.rect(x, y + h - 26, w, 26, DARK)
    for i in range(4):
        cx = x + 40 + i * 76
        cv.rect(cx - 16, y + 34, 32, h - 60, PAPER)
        cv.rect(cx - 20, y + 28, 40, 8, DARK)
        cv.rect(cx - 20, y + h - 34, 40, 8, DARK)
        cv.vline(cx - 6, y + 42, y + h - 34, GREY, 2)
        cv.vline(cx + 4, y + 42, y + h - 34, GREY, 2)
    cv.rect(x, y + 8, w, 16, DARK)
    cv.text(x + 14, y + 11, "JUSTICE", 1, GOLD)
    # scales of justice, small
    sx = x + w - 66
    cv.vline(sx, y + 40, y + 88, DARK, 3)
    cv.hline(sx - 26, sx + 26, y + 44, DARK, 3)
    cv.line(sx - 26, y + 44, sx - 36, y + 62, DARK)
    cv.line(sx + 26, y + 44, sx + 36, y + 62, DARK)
    cv.circle(sx - 36, y + 64, 6, GOLD)
    cv.circle(sx + 36, y + 64, 6, GOLD)


def draw_blast(cv, x, y, w, h):
    cv.rect(x, y, w, h, (38, 38, 44))
    cx, cy = x + w // 2, y + h // 2
    for r, col in ((42, (255, 120, 40)), (30, (255, 190, 60)), (18, (255, 240, 150))):
        cv.circle(cx, cy, r, col)
    import math
    for i in range(12):
        ang = i * 30 * 3.14159 / 180
        x1 = cx + int(52 * math.cos(ang))
        y1 = cy + int(52 * math.sin(ang))
        x2 = cx + int(32 * math.cos(ang))
        y2 = cy + int(32 * math.sin(ang))
        cv.line(x2, y2, x1, y1, (255, 190, 60))
    cv.rect(x, y + h - 30, w, 30, DARK)


def draw_asteroid(cv, x, y, w, h):
    cv.rect(x, y, w, h, (12, 14, 30))
    for (sx, sy) in ((x + 24, y + 20), (x + 90, y + 44), (x + 200, y + 18),
                     (x + 270, y + 60), (x + 40, y + 90), (x + 250, y + 120),
                     (x + 150, y + 26), (x + 300, y + 100)):
        cv.circle(sx, sy, 2, PAPER)
    cx, cy = x + w // 2, y + h // 2 - 6
    cv.circle(cx, cy, 40, (150, 140, 120))
    cv.circle(cx - 14, cy - 9, 9, (110, 102, 86))
    cv.circle(cx + 12, cy + 10, 7, (110, 102, 86))
    cv.circle(cx + 3, cy - 18, 5, (110, 102, 86))
    cv.ring(cx, cy, 46, GOLD, 2)
    # sampler arm reaching in from the right
    cv.line(cx + 46, cy - 26, cx + 96, cy - 54, LIGHT)
    cv.line(cx + 46, cy - 26, cx + 96, cy - 54, LIGHT)
    cv.rect(cx + 88, cy - 62, 18, 16, GOLD)
    cv.circle(cx + 40, cy - 22, 5, (255, 240, 150))
    cv.text(x + 12, y + 8, "KAMO'OALEWA", 2, GOLD)


def draw_chart(cv, x, y, w, h):
    cv.rect(x, y, w, h, PAPER)
    cv.hline(x + 10, x + w - 10, y + h - 34, INK, 2)
    cv.vline(x + 14, y + 14, y + h - 34, INK, 2)
    vals = [86, 92, 88, 96, 90, 78, 66, 60]
    bw = (w - 40) // len(vals)
    for i, v in enumerate(vals):
        bx = x + 22 + i * bw
        bh = int((h - 60) * v / 100)
        col = RED if i >= 5 else BLUE
        cv.rect(bx, y + h - 34 - bh, bw - 8, bh, col)
    cv.line(x + 22, y + 30, x + w - 22, y + h - 90, RED)
    cv.circle(x + w - 22, y + h - 90, 6, RED)
    cv.text(x + 12, y + h - 26, "-2.4% NASDAQ", 2, RED)


def kicker(cv, x, y, s, color=RED):
    cv.text(x, y, s, 2, color)
    return y + 22


def panel(cv, x, y, w, h):
    cv.rect(x, y, w, h, PAPER)
    cv.hline(x, x + w, y, INK, 3)
    cv.rect(x, y, w, h, PAPER)
    cv.hline(x, x + w, y, INK, 3)


def build():
    cv = Canvas(W, H, PAPER)
    # top rule + masthead
    cv.hline(24, W - 24, 10, INK, 4)
    cv.center(22, "THE WORLD", 8, INK)
    cv.hline(24, W - 24, 92, INK, 2)
    cv.text(24, 102, "SATURDAY, 5 DECEMBER 2026", 2, INK)
    right = "ONE DAY, ONE IMAGE"
    cv.text(W - 24 - cv.text_w(right, 2), 102, right, 2, RED)
    cv.hline(24, W - 24, 126, INK, 4)

    # ---- hero: Ukraine
    hx, hy, hw, hh = 24, 138, W - 48, 300
    panel(cv, hx, hy, hw, hh)
    draw_skyline(cv, hx + 2, hy + 2, hw - 4, 168)
    cv.text(hx + 16, hy + 182, "MISSILES RAIN ON KYIV", 4, INK)
    cv.text(hx + 16, hy + 222, "AS DAM IS HIT: 12 DEAD", 4, RED)
    cv.wrap(hx + 16, hy + 258, hw - 32,
            "123 DRONES AND 25 CRUISE MISSILES OVERNIGHT, UKRAINE SAYS. "
            "A KEY DAM ON THE DNIPRO IS DAMAGED.", 2, INK)

    # ---- row 1: Hormuz / Fort Hood / Sarov
    ry, rh = 452, 252
    pw = (W - 48 - 24) // 3
    scene_h = 104

    def story(px, scene_fn, kick, head, cap):
        panel(cv, px, ry, pw, rh)
        scene_fn(cv, px + 2, ry + 2, pw - 4, scene_h)
        kicker(cv, px + 12, ry + scene_h + 12, kick)
        end = cv.wrap(px + 12, ry + scene_h + 34, pw - 24, head, 3, INK)
        cv.wrap(px + 12, end + 6, pw - 24, cap, 2, GREY)

    # Hormuz
    story(24, draw_jet_sea, "STRAIT OF HORMUZ",
          "F-16 DOWN, PILOT RESCUED",
          "US PROBES FRIENDLY FIRE. IRAN BLAMES A US JET.")
    # Fort Hood
    story(24 + pw + 12, draw_columns, "FORT HOOD, TEXAS",
          "FIRING SQUAD EXECUTES GUNMAN",
          "FIRST US MILITARY EXECUTION IN 60+ YEARS.")
    # Sarov
    story(24 + 2 * (pw + 12), draw_blast, "SAROV, RUSSIA",
          "BLAST AT NUCLEAR CENTRE KILLS 5",
          "NO RADIATION RELEASE REPORTED.")

    # ---- row 2: asteroid / markets / also today
    ry2, rh2 = 718, 252

    def story2(px, scene_fn, kick, head, cap):
        panel(cv, px, ry2, pw, rh2)
        scene_fn(cv, px + 2, ry2 + 2, pw - 4, scene_h)
        kicker(cv, px + 12, ry2 + scene_h + 12, kick)
        end = cv.wrap(px + 12, ry2 + scene_h + 34, pw - 24, head, 3, INK)
        cv.wrap(px + 12, end + 6, pw - 24, cap, 2, GREY)

    # asteroid
    story2(24, draw_asteroid, "DEEP SPACE",
           "CHINA SAMPLES AN ASTEROID",
           "TIANWEN-2 TOUCHES KAMO'OALEWA.")
    # markets
    story2(24 + pw + 12, draw_chart, "MARKETS",
           "NVIDIA MISSES FILING DEADLINE",
           "DOW -0.8%. US JOBS -6,000; RATE 4.0%.")
    # also today
    px = 24 + 2 * (pw + 12)
    panel(cv, px, ry2, pw, rh2)
    cv.rect(px + 2, ry2 + 2, pw - 4, 30, INK)
    cv.text(px + 12, ry2 + 10, "ALSO TODAY", 2, GOLD)
    items = [
        "BOLTON: 6 MONTHS.",
        "REKO DIQ: 8 DEAD.",
        "GAZA MENINGITIS 4X.",
        "YOON: 23 YEARS.",
        "GAMBIA VOTES; 50 DEAD.",
        "HIV DRUG: $40/YEAR.",
    ]
    yy = ry2 + 44
    for it in items:
        yy = cv.wrap(px + 12, yy, pw - 24, "- " + it, 2, INK, leading=20)

    # footer
    cv.hline(24, W - 24, 986, INK, 2)
    cv.text(24, 996, "DRAWN FROM WIRE REPORTS, 6 DEC 2026. SCENES ARE ILLUSTRATIONS, NOT PHOTOGRAPHS.", 1, GREY)
    return cv


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    cv = build()
    write_png(os.path.join(OUT_DIR, "entry.png"), cv.px, W, H)


if __name__ == "__main__":
    main()
