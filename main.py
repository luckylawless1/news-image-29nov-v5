#!/usr/bin/env python3
"""Drawn to Spec — Sunday 29 November 2026 (news-image-20261129 v5).

Draws one 1024x1024 PNG summing up the day's world news as a
single sheet of blueprint paper, in the Lemo-Opuscar Blueprint
style: white technical line work on Prussian blue, figures in
drafting order, a parts list that indexes every story, and one
red rubber stamp carrying the day's verdict.

Python 3.13, standard library only. No network, no clock, no
unseeded randomness: the same bytes come out of every run.
"""
import os
import random
import struct
import zlib

from rundown import (BALLOONS, COASTS, HOURS, REGIONS, SPAIN,
                     SPAIN_MAJORITY, SPAIN_TOTAL, SPORT, THREADS)

SIDE = 1024

# --- palette (STYLE.md S3: blue and white, one red stamp) -------
DEEP = (24, 51, 107)        # #18336B sheet, shadow side
BRIGHT = (42, 88, 166)      # #2A58A6 sheet, lit side
INK = (231, 240, 249)       # #E7F0F9 line white
FAINT = (110, 143, 198)     # graticule / hair work, still blue
STAMP = (206, 44, 34)       # the one non-blue colour, used once

# --- canvas ------------------------------------------------------
_px = bytearray(SIDE * SIDE * 3)


def put(x, y, rgb):
    if 0 <= x < SIDE and 0 <= y < SIDE:
        i = (y * SIDE + x) * 3
        _px[i:i + 3] = bytes(rgb)


def rect(x, y, w, h, rgb):
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(SIDE, x + w), min(SIDE, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    row = bytes(rgb) * (x1 - x0)
    for yy in range(y0, y1):
        i = (yy * SIDE + x0) * 3
        _px[i:i + len(row)] = row


def frame(x, y, w, h, rgb, t=1):
    rect(x, y, w, t, rgb)
    rect(x, y + h - t, w, t, rgb)
    rect(x, y, t, h, rgb)
    rect(x + w - t, y, t, h, rgb)


def line(x0, y0, x1, y1, rgb, t=1):
    """Bresenham line, square-nibbed at weight t."""
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    off = t // 2
    while True:
        rect(x0 - off, y0 - off, t, t, rgb)
        if x0 == x1 and y0 == y1:
            return
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def dashed(x0, y0, x1, y1, rgb, dash=14, gap=6, t=1):
    """Centre-line dash: long dash, short gap, along a straight run."""
    steps = max(abs(x1 - x0), abs(y1 - y0))
    if steps == 0:
        return
    period = dash + gap
    for s in range(steps + 1):
        if s % period < dash:
            x = x0 + (x1 - x0) * s // steps
            y = y0 + (y1 - y0) * s // steps
            rect(x - t // 2, y - t // 2, t, t, rgb)


def ring(cx, cy, r, rgb, t=1):
    """Midpoint circle outline."""
    x, y, err = r, 0, 0
    while x >= y:
        for px, py in ((cx + x, cy + y), (cx + y, cy + x),
                       (cx - y, cy + x), (cx - x, cy + y),
                       (cx - x, cy - y), (cx - y, cy - x),
                       (cx + y, cy - x), (cx + x, cy - y)):
            rect(px - t // 2, py - t // 2, t, t, rgb)
        y += 1
        err += 1 + 2 * y
        if 2 * (err - x) + 1 > 0:
            x -= 1
            err += 1 - 2 * x


def disc(cx, cy, r, rgb):
    for yy in range(cy - r, cy + r + 1):
        span = int((r * r - (yy - cy) ** 2) ** 0.5)
        rect(cx - span, yy, 2 * span + 1, 1, rgb)


def hatch(x, y, w, h, rgb, step=7):
    """45-degree fine-line shading clipped to a rect (STYLE.md S2)."""
    for k in range(-h, w, step):
        for s in range(max(0, -k), min(w - k, h)):
            put(x + k + s, y + s, rgb)


def sheet():
    """The cyanotype paper: gradient, coating mottle, ruled grid."""
    rng = random.Random(20261129)
    mottle = [[rng.randint(-9, 9) for _ in range(32)] for _ in range(32)]
    for y in range(SIDE):
        t = y / SIDE
        base = tuple(int(DEEP[c] + (BRIGHT[c] - DEEP[c]) * t)
                     for c in range(3))
        mrow = mottle[y // 32]
        row = bytearray()
        for x in range(SIDE):
            m = mrow[x // 32]
            r, g, b = base[0] + m, base[1] + m, base[2] + m
            if x % 32 == 0 or y % 32 == 0:
                r, g, b = r + 14, g + 14, b + 12
            row += bytes((max(0, min(255, r)), max(0, min(255, g)),
                          max(0, min(255, b))))
        i = y * SIDE * 3
        _px[i:i + SIDE * 3] = row


def write_png(path):
    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        return out + struct.pack(">I", zlib.crc32(tag + data))

    raw = bytearray()
    stride = SIDE * 3
    for y in range(SIDE):
        raw.append(0)
        raw += _px[y * stride:(y + 1) * stride]
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", SIDE, SIDE, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


# --- hand lettering: a drawn 5x7 letter grid ---------------------
# Each glyph is 7 rows of 5 cells; '#' is ink. Lettering is the
# sheet's hand (STYLE.md S4): capitals, even weight, no serifs.
GLYPHS = {
    "A": (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "B": ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    "C": (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    "D": ("###..", "#..#.", "#...#", "#...#", "#...#", "#..#.", "###.."),
    "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    "F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    "G": (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    "H": ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "I": (".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "J": ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    "K": ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    "M": ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    "N": ("#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"),
    "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "P": ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    "Q": (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    "R": ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    "S": (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    "T": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "V": ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "W": ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    "X": ("#...#", ".#.#.", "..#..", "..#..", "..#..", ".#.#.", "#...#"),
    "Y": ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    "Z": ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    "0": (".###.", "#..##", "#.#.#", "##..#", "#...#", "#...#", ".###."),
    "1": ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "2": (".###.", "#...#", "....#", "..##.", ".#...", "#....", "#####"),
    "3": ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    "4": ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    "5": ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    "6": (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    "7": ("#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."),
    "8": (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    "9": (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    " ": (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    ".": (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ",": (".....", ".....", ".....", ".....", ".##..", ".##..", ".#..."),
    ":": (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    ";": (".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."),
    "'": (".##..", ".##..", ".#...", ".....", ".....", ".....", "....."),
    "-": (".....", ".....", ".....", "#####", ".....", ".....", "....."),
    "/": ("....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."),
    "(": ("...##", "..#..", ".#...", ".#...", ".#...", "..#..", "...##"),
    ")": (".##..", "...#.", "....#", "....#", "....#", "...#.", ".##.."),
    "+": (".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."),
    "%": ("##..#", "##.#.", "....#", "...#.", "..#..", ".#...", "#..##"),
    "$": ("..#..", ".####", "#.#..", ".###.", "..#.#", "####.", "..#.."),
    "&": (".##..", "#..#.", "#.#..", ".#...", "#.#.#", "#..#.", ".#.#."),
    "*": (".....", "#.#.#", ".###.", "#####", ".###.", "#.#.#", "....."),
    ">": ("#....", ".#...", "..#..", "...#.", "..#..", ".#...", "#...."),
    "=": (".....", ".....", "#####", ".....", "#####", ".....", "....."),
    "?": (".###.", "#...#", "....#", "..##.", "..#..", ".....", "..#.."),
}


def text_w(s, scale):
    return len(s) * 6 * scale - scale


def letter(x, y, s, scale, rgb):
    """Letter a string at (x, y); returns the x just past it."""
    for ch in s.upper():
        rows = GLYPHS.get(ch, GLYPHS["?"])
        for r, row in enumerate(rows):
            for c, cell in enumerate(row):
                if cell == "#":
                    rect(x + c * scale, y + r * scale, scale, scale, rgb)
        x += 6 * scale
    return x


def letter_r(x_right, y, s, scale, rgb):
    return letter(x_right - text_w(s, scale), y, s, scale, rgb)


def letter_c(x_mid, y, s, scale, rgb):
    return letter(x_mid - text_w(s, scale) // 2, y, s, scale, rgb)


def cut(s, max_chars):
    """Truncate at a word boundary, with a continuation mark."""
    if len(s) <= max_chars:
        return s
    keep = s[:max_chars - 1].rsplit(" ", 1)[0]
    return keep + " >"


# --- sheet furniture ----------------------------------------------
def border():
    frame(10, 10, SIDE - 20, SIDE - 20, INK, 3)
    frame(20, 20, SIDE - 40, SIDE - 40, INK, 1)
    for cx, cy in ((20, 20), (SIDE - 20, 20), (20, SIDE - 20),
                   (SIDE - 20, SIDE - 20)):
        line(cx - 7, cy, cx + 7, cy, INK, 1)
        line(cx, cy - 7, cx, cy + 7, INK, 1)


def header():
    letter(30, 32, "DWG NO. NI-20261129", 1, INK)
    letter_r(SIDE - 30, 32, "SHEET 1 OF 1 - REV 5", 1, INK)
    letter_c(512, 48, "THE WORLD IN ONE DAY", 5, INK)
    letter_c(512, 92, "SUNDAY 29 NOVEMBER 2026 - ALL TIMES UTC", 2, INK)
    line(30, 118, SIDE - 30, 118, INK, 2)


def title_block():
    y = 952
    line(30, y, SIDE - 30, y, INK, 2)
    line(30, 984, SIDE - 30, 984, INK, 2)
    cells = [
        (30, "TITLE: THE WORLD IN ONE DAY"),
        (330, "DATE: 29 NOV 2026"),
        (520, "SCALE: NTS"),
        (640, "DRAWN: LUCY 2.0"),
        (800, "STORIES: 56 + 4 SPORT"),
        (962, "REV: 5"),
    ]
    for x, _ in cells[1:]:
        line(x - 10, y, x - 10, 984, INK, 1)
    for x, s in cells:
        letter(x, y + 11, s, 1, INK)


# --- Fig. 1: the world ---------------------------------------------
MAP_X, MAP_Y = 40, 158
MAP_S = 1.772               # px per degree
LAT_TOP = 78


def project(lon, lat):
    return (int(MAP_X + (lon + 180) * MAP_S),
            int(MAP_Y + (LAT_TOP - lat) * MAP_S))


def fig_world():
    frame(30, 128, 658, 324, INK, 2)
    letter(38, 136, "FIG. 1 - THE WORLD, EQUIRECTANGULAR", 1, INK)
    letter_r(680, 136, "GRATICULE 30 DEG", 1, FAINT)
    # graticule, then the equator as a centre line
    for lon in range(-150, 151, 30):
        x0, _ = project(lon, 0)
        line(x0, MAP_Y, x0, MAP_Y + 254, FAINT, 1)
    for lat in range(-60, 61, 30):
        _, y0 = project(0, lat)
        line(MAP_X, y0, MAP_X + 638, y0, FAINT, 1)
    _, y_eq = project(0, 0)
    dashed(MAP_X, y_eq, MAP_X + 638, y_eq, INK, 16, 7, 1)
    # coasts: outline weight, painter's order over the graticule
    for coast in COASTS:
        pts = [project(lon, lat) for lon, lat in coast]
        for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
            line(ax, ay, bx, by, INK, 2)
    for name, lon, lat in REGIONS:
        x, y = project(lon, lat)
        letter_c(x, y, name, 1, FAINT)
    # open-water hatch patches, clear of every coast
    for lon0, lat0, lon1, lat1 in ((-25, -20, -5, -35),
                                   (55, -25, 100, -40),
                                   (-150, -15, -120, -30)):
        ax, ay = project(lon0, lat0)
        bx, by = project(lon1, lat1)
        hatch(ax, ay, bx - ax, by - ay, FAINT, 9)
    # story balloons: paper disc, ring, number
    for num, lon, lat in BALLOONS:
        x, y = project(lon, lat)
        disc(x, y, 9, DEEP)
        ring(x, y, 9, INK, 2)
        letter_c(x, y - 3, num, 1, INK)
    letter(38, 428, "BALLOON NUMBERS KEY TO THE PARTS LIST BELOW", 1, INK)
    letter_r(680, 428, "LEAD BALLOON: 20 - SPAIN", 1, INK)


# --- Fig. 2: Spain votes, section A-A ------------------------------
BAR_X, BAR_W = 744, 206     # 206 px carries 350 seats


def fig_spain():
    frame(700, 128, 294, 324, INK, 2)
    letter(708, 136, "FIG. 2 - SPAIN VOTES", 1, INK)
    letter(708, 148, "SECTION A-A - CONGRESO, 350 SEATS", 1, FAINT)
    for i, (party, seats) in enumerate(SPAIN):
        y = 172 + i * 32
        letter(708, y + 6, party, 1, INK)
        frame(BAR_X, y, BAR_W, 20, FAINT, 1)
        w = int(BAR_W * seats / SPAIN_TOTAL)
        hatch(BAR_X + 1, y + 1, w - 2, 18, INK, 5)
        frame(BAR_X, y, w, 20, INK, 1)
        letter_r(986, y + 6, str(seats), 1, INK)
    mx = BAR_X + int(BAR_W * SPAIN_MAJORITY / SPAIN_TOTAL)
    dashed(mx, 164, mx, 302, INK, 10, 5, 1)
    letter(708, 306, "DASHED LINE = MAJORITY 176", 1, INK)
    letter(708, 326, "RIGHT BLOC PP+VOX+UPN = 184 OF 350", 1, INK)
    letter(708, 340, "SANCHEZ CONCEDES - 8 YEARS END", 1, INK)
    letter(708, 354, "SEE PARTS LIST NO. 20 + 21", 1, FAINT)


def stamp():
    """The sheet's one non-blue mark, used once (STYLE.md S3)."""
    cx, cy = 847, 402
    frame(cx - 88, cy - 22, 176, 44, STAMP, 3)
    frame(cx - 82, cy - 16, 164, 32, STAMP, 1)
    letter_c(cx, cy - 10, "RESULT IN", 3, STAMP)


# --- Fig. 3: the day by the clock ----------------------------------
def fig_clock():
    frame(30, 464, 964, 76, INK, 2)
    letter(38, 470, "FIG. 3 - THE DAY BY THE CLOCK (UTC)", 1, INK)
    ax0, ax1, ay = 60, 964, 518
    line(ax0, ay, ax1, ay, INK, 2)
    for h in range(0, 25, 2):
        x = ax0 + h * (ax1 - ax0) // 24
        line(x, ay - 4, x, ay + 4, INK, 1)
        letter_c(x, 524, "%02d" % h, 1, FAINT)
    for i, (hour, label) in enumerate(HOURS):
        x = ax0 + hour * (ax1 - ax0) // 24
        top = 488 if i % 2 == 0 else 498
        line(x, top + 8, x, ay, INK, 1)
        letter_c(x, top - 2, label, 1, INK)


# --- the parts list --------------------------------------------------
def parts_column(x, threads, y):
    for name, rows in threads:
        letter(x, y, name, 1, INK)
        line(x + text_w(name, 1) + 8, y + 3, x + 470, y + 3, FAINT, 1)
        y += 10
        for num, head, tag in rows:
            letter(x, y, num, 1, FAINT)
            room = (470 - 18 - text_w(tag, 1) - 8) // 6
            letter(x + 18, y, cut(head, room), 1, INK)
            letter_r(x + 470, y, tag, 1, INK)
            y += 10
    return y


def parts_list():
    letter(30, 552, "PARTS LIST - 56 STORIES + 4 SPORT NOTES", 1, INK)
    letter_r(SIDE - 30, 552, "NUMBERS KEY TO FIG. 1", 1, FAINT)
    line(30, 566, SIDE - 30, 566, INK, 1)
    left = [t for t in THREADS if t[0] in ("GULF", "CONFLICT", "VOTES")]
    right = [t for t in THREADS if t[0] not in ("GULF", "CONFLICT", "VOTES")]
    sport = [("S%d" % (i + 1), head, tag) for i, (head, tag) in enumerate(SPORT)]
    right = right + [("SPORT", sport)]
    parts_column(30, left, 574)
    parts_column(524, right, 574)


def main():
    sheet()
    border()
    header()
    fig_world()
    fig_spain()
    fig_clock()
    parts_list()
    title_block()
    stamp()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    size = write_png(os.path.join(out_dir, "entry.png"))
    print("entry.png: %d bytes" % size)


if __name__ == "__main__":
    main()
