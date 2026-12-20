#!/usr/bin/env python3
"""Draw the guilty-cat entry image procedurally (supersampled, then shrunk)."""
from PIL import Image, ImageDraw, ImageFont
import math

S = 2                      # supersample factor
W = H = 1024 * S
img = Image.new("RGB", (W, H), (250, 238, 214))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(x0, y0, x1, y1, **kw):
    d.ellipse(box(x0, y0, x1, y1), **kw)


def poly(pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


def line(pts, fill, width):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=int(sc(width)), joint="curve")


def arc(x0, y0, x1, y1, a0, a1, fill, width):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=int(sc(width)))


INK = (58, 38, 28)
ORANGE = (243, 146, 55)
ORANGE_D = (214, 105, 32)
CREAM = (255, 226, 178)
COFFEE = (94, 52, 28)
COFFEE_L = (140, 84, 44)

# ---- room: wall + table -------------------------------------------------
for i in range(512):
    t = i / 512
    d.rectangle([0, sc(i * 1.35), W, sc((i + 1) * 1.35)],
                fill=(int(252 - 18 * t), int(240 - 22 * t), int(216 - 30 * t)))
d.rectangle(box(0, 690, 1024, 1024), fill=(168, 108, 66))          # tabletop
d.rectangle(box(0, 690, 1024, 716), fill=(196, 132, 84))
for x in range(-200, 1200, 150):                                    # wood grain
    line([(x, 1024), (x + 260, 716)], (150, 94, 55, 120), 5)
# picture frame on wall, crooked (collateral damage)
poly([(742, 84), (952, 58), (968, 238), (758, 264)], fill=(120, 76, 44), outline=INK, width=int(sc(6)))
poly([(766, 104), (930, 82), (942, 218), (778, 240)], fill=(198, 226, 232))
ell(806, 118, 868, 180, fill=(250, 204, 92))
poly([(778, 240), (848, 168), (900, 224), (942, 196), (942, 218)], fill=(110, 168, 110))

# ---- coffee spill (under everything on the table) -----------------------
ell(470, 838, 1010, 972, fill=COFFEE)
ell(520, 856, 940, 948, fill=COFFEE_L)
ell(600, 872, 830, 928, fill=(168, 106, 58))
for (x, y, r) in [(452, 880, 16), (986, 826, 12), (920, 978, 14), (560, 966, 10), (1010, 920, 9)]:
    ell(x - r, y - r // 2, x + r, y + r // 2, fill=COFFEE)
# splash arcs flying off the mug
for (x, y) in [(700, 700), (760, 660), (830, 690), (660, 740)]:
    ell(x - 9, y - 13, x + 9, y + 13, fill=COFFEE)

# ---- knocked-over mug (right, lying on its side) ------------------------
# body: rotated rounded shape approximated with polygons + ellipses
poly([(700, 742), (902, 700), (930, 838), (726, 884)], fill=(64, 140, 168), outline=INK, width=int(sc(7)))
ell(884, 696, 958, 846, fill=(38, 104, 132), outline=INK, width=int(sc(7)))   # open rim
ell(902, 716, 944, 826, fill=COFFEE)                                          # coffee inside rim
ell(676, 736, 748, 892, fill=(84, 164, 192), outline=INK, width=int(sc(7)))   # base
arc(756, 648, 884, 768, 180, 360, INK, 17)                                    # handle up
arc(756, 648, 884, 768, 180, 360, (64, 140, 168), 10)
# white stripe + heart on mug
poly([(742, 734), (776, 728), (792, 872), (758, 878)], fill=(240, 248, 250))
ell(800, 764, 838, 800, fill=(232, 84, 96))
ell(830, 764, 868, 800, fill=(232, 84, 96))
poly([(802, 788), (866, 788), (834, 838)], fill=(232, 84, 96))
# coffee pouring from rim to pool
poly([(918, 800), (952, 812), (966, 906), (924, 910)], fill=COFFEE)

# ---- paw-print trail from spill to the cat ------------------------------
def pawprint(cx, cy, s, ang):
    for (dx, dy, r) in [(0, 6, 13), (-16, -8, 7), (0, -14, 7), (16, -8, 7)]:
        ca, sa = math.cos(ang), math.sin(ang)
        x = cx + (dx * ca - dy * sa) * s
        y = cy + (dx * sa + dy * ca) * s
        ell(x - r * s, y - r * s, x + r * s, y + r * s, fill=(110, 64, 34, 220))

pawprint(612, 972, 1.15, -0.4)
pawprint(512, 992, 1.15, 0.3)

# ---- THE CAT (big, left-centre, sitting) --------------------------------
# tail curled around, tip twitching up
arc(60, 700, 470, 980, 20, 300, ORANGE_D, 58)
arc(60, 700, 470, 980, 20, 300, ORANGE, 44)
for a in range(40, 300, 42):
    x = 265 + 205 * math.cos(math.radians(a)); y = 840 + 140 * math.sin(math.radians(a))
    line([(x - 14, y), (x + 14, y)], ORANGE_D, 10)

# body
ell(120, 470, 520, 950, fill=ORANGE, outline=INK, width=int(sc(7)))
ell(205, 600, 435, 945, fill=CREAM)                                   # belly
for (x, y) in [(168, 560), (150, 650), (462, 560), (478, 660)]:       # body stripes
    line([(x, y), (x + (36 if x < 320 else -36), y + 16)], ORANGE_D, 13)
# haunches / feet
ell(96, 838, 268, 950, fill=ORANGE, outline=INK, width=int(sc(6)))
ell(372, 838, 544, 950, fill=ORANGE, outline=INK, width=int(sc(6)))
for fx in (150, 196, 426, 472):
    line([(fx, 900), (fx, 938)], INK, 5)
# front leg planted (left)
poly([(216, 630), (304, 630), (296, 920), (228, 920)], fill=ORANGE, outline=INK, width=int(sc(6)))
ell(206, 888, 322, 956, fill=CREAM, outline=INK, width=int(sc(6)))
for fx in (248, 278):
    line([(fx, 912), (fx, 942)], INK, 5)
# raised guilty paw (right), dripping coffee
poly([(392, 620), (452, 600), (540, 716), (492, 756)], fill=ORANGE, outline=INK, width=int(sc(6)))
ell(478, 682, 592, 792, fill=CREAM, outline=INK, width=int(sc(6)))
for (x, y, r) in [(508, 716, 13), (548, 706, 12), (534, 746, 15)]:    # toe beans, coffee-stained
    ell(x - r, y - r, x + r, y + r, fill=(196, 110, 110))
ell(522, 776, 546, 806, fill=COFFEE)                                  # drip on paw
poly([(528, 800), (542, 800), (535, 848)], fill=COFFEE)               # falling drip
ell(520, 852, 552, 868, fill=COFFEE)

# tail rising behind the left side, striped tip flicking
arc(-30, 560, 300, 960, 90, 265, INK, 54)
arc(-30, 560, 300, 960, 90, 265, ORANGE, 42)
ell(100, 538, 144, 584, fill=ORANGE)  # rounded tail tip
for a in range(120, 266, 36):
    x = 135 + 165 * math.cos(math.radians(a)); y = 760 + 200 * math.sin(math.radians(a))
    line([(x - 15, y), (x + 15, y)], ORANGE_D, 10)

for (x, y, r) in [(392, 640, 10), (420, 684, 7), (368, 700, 6), (404, 736, 5)]:
    ell(x - r, y - r, x + r, y + r, fill=COFFEE)

# flattened guilty ears (airplane ears, pinned sideways-down)
poly([(168, 300), (58, 392), (196, 420)], fill=ORANGE, outline=INK, width=int(sc(7)))
poly([(176, 332), (104, 388), (192, 402)], fill=(244, 164, 164))
poly([(452, 288), (578, 372), (438, 414)], fill=ORANGE, outline=INK, width=int(sc(7)))
poly([(446, 322), (530, 376), (434, 396)], fill=(244, 164, 164))

# head
ell(128, 196, 508, 596, fill=ORANGE, outline=INK, width=int(sc(8)))
# forehead stripes
for (x0, x1) in [(252, 246), (312, 312), (372, 380)]:
    line([(x0, 214), (x1, 282)], ORANGE_D, 15)
for (x, y, dx) in [(150, 420, 44), (156, 478, 40), (486, 420, -44), (480, 478, -40)]:
    line([(x, y), (x + dx, y + 10)], ORANGE_D, 12)
# muzzle
ell(218, 428, 428, 578, fill=CREAM)
# worried brows, slanted up-inward
line([(192, 358), (284, 318)], INK, 13)
line([(452, 358), (362, 318)], INK, 13)
# huge eyes glancing hard AWAY from the mug (up-left), whites showing
for cx in (248, 398):
    ell(cx - 56, 352, cx + 56, 462, fill=(255, 255, 255), outline=INK, width=int(sc(6)))
    ell(cx - 52, 358, cx - 2, 414, fill=(70, 150, 90))               # iris pinned top-left
    ell(cx - 40, 368, cx - 14, 404, fill=(20, 20, 20))
    ell(cx - 34, 372, cx - 22, 384, fill=(255, 255, 255))
# nose + tiny guilty "o" mouth, shifted as if mid-whistle
poly([(302, 466), (344, 466), (323, 492)], fill=(232, 110, 130), outline=INK, width=int(sc(4)))
ell(306, 512, 342, 552, fill=(120, 52, 52), outline=INK, width=int(sc(5)))
ell(316, 534, 334, 550, fill=(232, 130, 140))
# droopy whiskers
for (x0, y0, x1, y1) in [(232, 486, 96, 512), (236, 516, 110, 566), (414, 486, 548, 506), (410, 516, 534, 562)]:
    line([(x0, y0), ((x0 + x1) // 2, (y0 + y1) // 2 + 14), (x1, y1)], (90, 70, 60), 5)
# sweat drop of pure innocence
poly([(512, 262), (486, 322), (538, 322)], fill=(120, 196, 240))
ell(486, 306, 538, 352, fill=(120, 196, 240), outline=(70, 140, 190), width=int(sc(4)))
ell(498, 314, 514, 334, fill=(210, 240, 255))

# ---- caption bubble ------------------------------------------------------
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", int(sc(44)))
text = "I was nowhere near it."
tw = d.textlength(text, font=font) / S
bx0, by0, bx1, by1 = 36, 34, 36 + tw + 56, 128
d.rounded_rectangle(box(bx0, by0, bx1, by1), radius=sc(38), fill=(255, 255, 255), outline=INK, width=int(sc(6)))
poly([(210, 124), (262, 124), (222, 196)], fill=(255, 255, 255))
line([(210, 124), (222, 196)], INK, 6)
line([(262, 124), (222, 196)], INK, 6)
d.text((sc(bx0 + 28), sc(by0 + 22)), text, font=font, fill=INK)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("asset.png", optimize=True)
print("asset.png written")
