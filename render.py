"""Render entry.png: rain starts the second the laundry goes out.

One frame, one joke: a single smug storm cloud has clearly been
waiting. The sun is shining everywhere else in the yard, the cat is
bone dry in the sunbeam, and the only rain in the whole picture is a
curtain falling exactly on the fresh laundry -- and on the forehead
of the woman who has just pinned up the very last shirt, basket now
empty on her hip, face turned up in the exact second of realisation.

Drawn procedurally with Pillow at 2x and downscaled to 1024x1024.
Big shapes, thick outlines, no text: the joke must read at thumbnail
size. Deterministic (seeded rain).
"""
import math
import random

from PIL import Image, ImageDraw

S = 2                      # supersample factor
W = H = 1024 * S
INK = (38, 44, 66)         # outline navy
rng = random.Random(64)    # seeded: same rain every run

img = Image.new("RGB", (W, H), (168, 216, 240))
d = ImageDraw.Draw(img, "RGBA")


def X(v):
    return v * S


def box(x0, y0, x1, y1):
    return [X(x0), X(y0), X(x1), X(y1)]


def ell(x0, y0, x1, y1, fill, outline=None, w=5):
    d.ellipse(box(x0, y0, x1, y1), fill=fill,
              outline=outline, width=X(w) if outline else 1)


def poly(pts, fill, outline=INK, w=5):
    p = [(X(x), X(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=X(w), joint="curve")


def line(pts, fill, w=5):
    d.line([(X(x), X(y)) for x, y in pts], fill=fill,
           width=X(w), joint="curve")


def rrect(x0, y0, x1, y1, r, fill, outline=INK, w=5):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=X(r), fill=fill,
                        outline=outline, width=X(w))


# ---------------------------------------------------------------- sky
for i in range(0, 760, 4):                     # soft vertical gradient
    t = i / 760
    c = (int(146 + 70 * t), int(205 + 38 * t), int(238 + 12 * t))
    d.rectangle(box(0, i, 1024, i + 4), fill=c)

# sun, top-left, doing absolutely nothing to help
for a in range(0, 360, 30):
    r0, r1 = 92, 128
    cx, cy = 138, 138
    line([(cx + r0 * math.cos(math.radians(a)),
           cy + r0 * math.sin(math.radians(a))),
          (cx + r1 * math.cos(math.radians(a)),
           cy + r1 * math.sin(math.radians(a)))], (250, 190, 60), 13)
ell(58, 58, 218, 218, (255, 214, 84), INK, 6)
ell(112, 112, 128, 134, INK)                   # sun eyes, looking away
ell(152, 112, 168, 134, INK)
d.arc(box(112, 128, 168, 168), 15, 165, fill=INK, width=X(6))

# small innocent white clouds, far from the crime scene
for cx, cy, s in [(330, 120, 1.0), (905, 300, 0.8)]:
    for dx, dy, r in [(-52, 8, 34), (0, -14, 46), (54, 8, 36), (0, 14, 40)]:
        ell(cx + (dx - r) * s, cy + (dy - r * 0.72) * s,
            cx + (dx + r) * s, cy + (dy + r * 0.72) * s, (255, 255, 255))
    d.arc(box(cx - 60 * s, cy - 6 * s, cx + 60 * s, cy + 44 * s),
          0, 180, fill=(170, 205, 228), width=X(5))

# ---------------------------------------------------------------- yard
d.rectangle(box(0, 748, 1024, 1024), fill=(112, 190, 96))
d.rectangle(box(0, 748, 1024, 768), fill=(88, 166, 76))
for _ in range(90):                            # grass tufts
    gx, gy = rng.uniform(8, 1016), rng.uniform(790, 1006)
    line([(gx, gy), (gx - 5, gy - 16)], (74, 150, 64), 4)
    line([(gx + 6, gy), (gx + 10, gy - 14)], (74, 150, 64), 4)

# fence along the back
for fx in range(6, 1024, 64):
    poly([(fx, 700), (fx + 22, 672), (fx + 44, 700), (fx + 44, 768),
          (fx, 768)], (196, 152, 104), INK, 4)
d.rectangle(box(0, 706, 1024, 722), fill=(176, 132, 86))
d.rectangle(box(0, 742, 1024, 758), fill=(176, 132, 86))

# sunny dry patch on the left where nothing bad ever happens
ell(28, 812, 330, 948, (250, 226, 130, 120))

# ---------------------------------------------------------------- poles + line
for px in (128, 896):
    line([(px, 352), (px, 812)], (120, 84, 52), 16)
    line([(px - 44, 392), (px + 44, 392)], (120, 84, 52), 12)
# sagging line, two spans
def line_y(x):
    t = (x - 128) / (896 - 128)
    return 392 + 46 * math.sin(math.pi * t)

pts = [(x, line_y(x)) for x in range(128, 897, 16)]
line(pts, INK, 5)

# ---------------------------------------------------------------- laundry
def pin(x, y, c=(240, 90, 80)):
    rrect(x - 7, y - 16, x + 7, y + 16, 5, c, INK, 3)


def wet_spots(cx, cy, spread, n=7):
    for _ in range(n):
        sx = cx + rng.uniform(-spread, spread)
        sy = cy + rng.uniform(-spread * 0.7, spread * 0.9)
        r = rng.uniform(9, 20)
        ell(sx - r, sy - r * 0.75, sx + r, sy + r * 0.75,
            (90, 140, 195, 78))


def drip(x, y):
    poly([(x, y), (x - 7, y + 20), (x, y + 30), (x + 7, y + 20)],
         (96, 168, 232), INK, 3)


# white shirt (the victim, centre stage, wet spots spreading)
sx, sy = 428, line_y(476)
poly([(sx, sy + 6), (sx + 34, sy - 8), (sx + 66, sy - 8), (sx + 100, sy + 6),
      (sx + 132, sy + 62), (sx + 96, sy + 82), (sx + 96, sy + 196),
      (sx + 4, sy + 196), (sx + 4, sy + 82), (sx - 32, sy + 62)],
     (252, 252, 250), INK, 6)
d.arc(box(sx + 34, sy - 22, sx + 66, sy + 16), 0, 180, fill=INK, width=X(5))
wet_spots(sx + 50, sy + 110, 34, 9)
pin(sx + 8, sy + 2); pin(sx + 92, sy + 2, (70, 150, 230))
drip(sx + 22, sy + 198); drip(sx + 78, sy + 198)

# red dress, left
dx, dy = 196, line_y(240)
poly([(dx, dy), (dx + 56, dy), (dx + 44, dy + 78), (dx + 84, dy + 198),
      (dx - 28, dy + 198), (dx + 12, dy + 78)], (232, 72, 76), INK, 6)
for i in range(5):
    ell(dx - 6 + i * 18, dy + 168, dx + 8 + i * 18, dy + 182,
        (255, 220, 220))
wet_spots(dx + 28, dy + 120, 26, 5)
pin(dx + 4, dy - 2, (250, 200, 60)); pin(dx + 52, dy - 2)
drip(dx + 6, dy + 200); drip(dx + 52, dy + 200)

# blue trousers, right of the shirt
tx, ty = 622, line_y(660)
poly([(tx, ty), (tx + 88, ty), (tx + 96, ty + 208), (tx + 54, ty + 208),
      (tx + 44, ty + 84), (tx + 34, ty + 208), (tx - 8, ty + 208)],
     (64, 110, 196), INK, 6)
line([(tx + 2, ty + 26), (tx + 86, ty + 26)], INK, 4)
wet_spots(tx + 44, ty + 120, 28, 6)
pin(tx + 8, ty - 2); pin(tx + 80, ty - 2, (250, 200, 60))
drip(tx + 14, ty + 210); drip(tx + 74, ty + 210)

# yellow towel, far right, already sagging with water
wx, wy = 764, line_y(812)
poly([(wx, wy), (wx + 96, wy), (wx + 92, wy + 168), (wx + 48, wy + 184),
      (wx + 4, wy + 168)], (250, 196, 64), INK, 6)
line([(wx + 6, wy + 138), (wx + 90, wy + 138)], (232, 150, 50), 8)
wet_spots(wx + 48, wy + 84, 30, 6)
pin(wx + 8, wy - 2, (70, 150, 230)); pin(wx + 88, wy - 2)
drip(wx + 26, wy + 176); drip(wx + 70, wy + 182)

# striped socks, far left, small and doomed
for i, (ox, c1) in enumerate([(330, (90, 190, 160)), (382, (240, 130, 180))]):
    oy = line_y(ox + 16)
    poly([(ox, oy), (ox + 34, oy), (ox + 34, oy + 66), (ox + 52, oy + 92),
          (ox + 34, oy + 112), (ox, oy + 96)], (252, 252, 250), INK, 5)
    for j in range(3):
        line([(ox + 2, oy + 16 + j * 16), (ox + 32, oy + 16 + j * 16)], c1, 8)
    pin(ox + 17, oy - 2, (240, 90, 80))
    drip(ox + 16, oy + 100)

# ---------------------------------------------------------------- the cloud
# one charcoal cloud parked exactly over the line, smug about it
cloud = [(300, 250, 96), (410, 196, 118), (545, 178, 128), (680, 196, 116),
         (782, 248, 92), (470, 252, 110), (620, 252, 108)]
for cx, cy, r in cloud:
    ell(cx - r, cy - r * 0.78, cx + r, cy + r * 0.78, (74, 82, 108))
for cx, cy, r in cloud:                        # belly shading
    ell(cx - r * 0.8, cy + r * 0.18, cx + r * 0.8, cy + r * 0.74,
        (58, 65, 92))
# short ink ticks under the belly bumps, not one long smile-line
for cx, cy, r in cloud[4:]:
    d.arc(box(cx - r * 0.72, cy - r * 0.5, cx + r * 0.72, cy + r * 0.8),
          25, 155, fill=INK, width=X(6))
# narrowed eyes glancing down at the laundry: it waited for this
for ex in (492, 586):
    ell(ex - 30, 222, ex + 30, 262, (255, 255, 255), INK, 5)
    ell(ex - 4, 240, ex + 18, 262, INK)        # pupils low, on the laundry
    line([(ex - 34, 220), (ex + 34, 232)], INK, 9)   # heavy lids
d.arc(box(514, 246, 584, 300), 15, 130, fill=INK, width=X(7))  # smug smirk

# ---------------------------------------------------------------- rain
# a curtain ONLY under the cloud, only over the laundry
for _ in range(210):
    rx = rng.uniform(232, 858)
    top = 322 + 26 * math.sin((rx - 232) / 626 * math.pi)
    ry = rng.uniform(top, 800)
    ln = rng.uniform(30, 54)
    line([(rx, ry), (rx - 9, ry + ln)], (70, 140, 220, 205), 6)
for _ in range(30):                            # fat first drops
    rx, ry = rng.uniform(250, 840), rng.uniform(430, 760)
    poly([(rx, ry - 18), (rx - 7, ry + 6), (rx, ry + 13), (rx + 7, ry + 6)],
         (110, 185, 245), INK, 3)
# splash crowns where drops land on garments / ground
for sxp, syp in [(300, 640), (502, 642), (668, 652), (812, 622),
                 (392, 872), (560, 902), (724, 878)]:
    for a in (-50, -18, 18, 50):
        line([(sxp, syp), (sxp + 22 * math.sin(math.radians(a)),
                            syp - 24 * math.cos(math.radians(a)))],
             (70, 140, 220), 6)
    ell(sxp - 26, syp - 4, sxp + 26, syp + 8, (120, 190, 240, 160))

# puddle forming under the line, nowhere else
ell(300, 856, 790, 936, (110, 180, 238, 190), (70, 140, 220), 5)
for rx, ry, rr in [(430, 892, 34), (580, 902, 44), (690, 888, 28)]:
    d.ellipse(box(rx - rr, ry - rr * 0.32, rx + rr, ry + rr * 0.32),
              outline=(220, 242, 255), width=X(5))

# ---------------------------------------------------------------- owner
# just pinned the last shirt: arm still up at the pin, empty basket on
# her hip, head tipped back, first fat drop bursting on her forehead.
ox, oy = 516, 622                              # head centre
# legs / skirt / torso (foreground, big)
poly([(ox - 66, 872), (ox + 66, 872), (ox + 44, 742), (ox - 44, 742)],
     (96, 170, 150), INK, 6)                   # skirt
line([(ox - 34, 872), (ox - 38, 952)], (244, 196, 160), 30)   # legs
line([(ox + 34, 872), (ox + 40, 952)], (244, 196, 160), 30)
ell(ox - 66, 944, ox - 8, 972, (232, 72, 76), INK, 5)         # shoes
ell(ox + 14, 944, ox + 72, 972, (232, 72, 76), INK, 5)
poly([(ox - 52, 748), (ox + 52, 748), (ox + 40, 656), (ox - 40, 656)],
     (250, 150, 90), INK, 6)                   # top
# raised arm, hand still on the clothespin of the white shirt
line([(ox + 42, 676), (ox + 96, 560), (sx + 92, sy + 10)],
     (244, 196, 160), 30)
ell(sx + 76, sy - 8, sx + 110, sy + 26, (244, 196, 160), INK, 5)
ell(ox + 18, 640, ox + 78, 700, (250, 150, 90), INK, 5)   # raised sleeve
ell(ox - 78, 640, ox - 18, 700, (250, 150, 90), INK, 5)   # other sleeve
# other arm down to the empty basket on her hip
line([(ox - 42, 676), (ox - 108, 748)], (244, 196, 160), 30)
bx, by = ox - 196, 736
poly([(bx, by), (bx + 128, by), (bx + 112, by + 92), (bx + 16, by + 92)],
     (214, 164, 96), INK, 6)
for i in range(1, 5):
    line([(bx + i * 26, by + 4), (bx + 14 + i * 24, by + 88)],
         (170, 122, 64), 6)
line([(bx + 4, by + 34), (bx + 124, by + 34)], (170, 122, 64), 6)
d.arc(box(bx + 10, by - 66, bx + 118, by + 40), 180, 360,
      fill=INK, width=X(7))                    # basket handle, empty inside
ell(ox - 128, 730, ox - 92, 766, (244, 196, 160), INK, 5)     # hand
# head, tipped up at the cloud
ell(ox - 58, oy - 62, ox + 58, oy + 62, (244, 196, 160), INK, 6)
ell(ox - 62, oy - 74, ox + 62, oy - 6, (96, 58, 40))          # hair cap
ell(ox - 26, oy - 108, ox + 26, oy - 58, (96, 58, 40), INK, 5)  # bun
ell(ox - 58, oy - 30, ox - 34, oy + 34, (96, 58, 40))         # side hair
# eyes wide, pupils up at the cloud; brows up; mouth a small o
for ex in (ox - 26, ox + 24):
    ell(ex - 15, oy - 22, ex + 15, oy + 12, (255, 255, 255), INK, 4)
    ell(ex - 6, oy - 22, ex + 8, oy - 6, INK)
    d.arc(box(ex - 18, oy - 48, ex + 18, oy - 18), 200, 340,
          fill=INK, width=X(6))
ell(ox - 13, oy + 26, ox + 13, oy + 52, (146, 62, 58), INK, 5)  # o mouth
ell(ox - 52, oy + 14, ox - 28, oy + 34, (250, 160, 150, 150))   # cheeks
ell(ox + 30, oy + 14, ox + 54, oy + 34, (250, 160, 150, 150))
# THE first fat drop, bursting on her forehead
fx, fy = ox + 34, oy - 58
for a in range(0, 360, 45):
    line([(fx, fy), (fx + 30 * math.cos(math.radians(a)),
                      fy + 30 * math.sin(math.radians(a)))],
         (70, 140, 220), 7)
ell(fx - 15, fy - 15, fx + 15, fy + 15, (140, 205, 250), INK, 4)
poly([(fx + 44, fy - 66), (fx + 33, fy - 34), (fx + 44, fy - 26),
      (fx + 55, fy - 34)], (110, 185, 245), INK, 3)  # next one incoming

# ---------------------------------------------------------------- cat
# bone dry in the sunbeam, watching. Of course.
cx, cy = 168, 862
ell(cx - 58, cy - 6, cx + 58, cy + 74, (244, 150, 70), INK, 6)   # body
ell(cx - 40, cy - 66, cx + 40, cy + 8, (244, 150, 70), INK, 6)   # head
poly([(cx - 38, cy - 52), (cx - 30, cy - 88), (cx - 8, cy - 62)],
     (244, 150, 70), INK, 5)
poly([(cx + 38, cy - 52), (cx + 30, cy - 88), (cx + 8, cy - 62)],
     (244, 150, 70), INK, 5)
for ex in (cx - 18, cx + 18):                  # half-lidded, unimpressed
    line([(ex - 11, cy - 34), (ex + 11, cy - 34)], INK, 6)
    ell(ex - 4, cy - 32, ex + 4, cy - 22, INK)
poly([(cx - 6, cy - 18), (cx + 6, cy - 18), (cx, cy - 10)],
     (220, 110, 120), INK, 3)
d.arc(box(cx - 16, cy - 18, cx + 16, cy + 2), 20, 160, fill=INK, width=X(4))
for i in range(3):                             # stripes
    line([(cx - 30 + i * 30, cy + 18), (cx - 24 + i * 30, cy + 44)],
         (200, 104, 44), 8)
d.arc(box(cx + 18, cy + 2, cx + 104, cy + 86), 290, 140,
      fill=(244, 150, 70), width=X(20))        # tail curled round, attached
ell(cx - 44, cy + 64, cx - 8, cy + 84, (244, 150, 70), INK, 5)   # paws
ell(cx + 8, cy + 64, cx + 44, cy + 84, (244, 150, 70), INK, 5)

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("wrote entry.png 1024x1024")
