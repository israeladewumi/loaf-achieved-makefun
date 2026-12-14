"""Compose 'Loaf Achieved' entry.png procedurally with PIL.

A tiny flour-dusted kitchen robot hoists a lopsided sourdough overhead.
Rendered at 2048 and downscaled to 1024 for clean edges.
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample
W = 1024 * S
rng = random.Random(42)

def C(hexs, a=255):
    h = hexs.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (a,)

INK = C('#4a2c1a')

img = Image.new('RGBA', (W, W), C('#f7d9a8'))
d = ImageDraw.Draw(img, 'RGBA')

def sc(box): return [v * S for v in box]
def rr(box, r, **kw): d.rounded_rectangle(sc(box), radius=r * S, **kw)
def el(box, **kw): d.ellipse(sc(box), **kw)
def line(pts, **kw):
    kw['width'] = kw.get('width', 4) * S
    d.line([(x * S, y * S) for x, y in pts], joint='curve', **kw)
def poly(pts, **kw): d.polygon([(x * S, y * S) for x, y in pts], **kw)
def arc(box, a0, a1, **kw):
    kw['width'] = kw.get('width', 4) * S
    d.arc(sc(box), a0, a1, **kw)
def pieslice(box, a0, a1, **kw): d.pieslice(sc(box), a0, a1, **kw)

def layer():
    im = Image.new('RGBA', (W, W), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im, 'RGBA')

def paste_blur(im, radius):
    img.alpha_composite(im.filter(ImageFilter.GaussianBlur(radius * S)))

# ---------- background: warm kitchen ----------
# vertical gradient
for y in range(0, 1024, 4):
    t = y / 1024
    top, bot = (250, 222, 168), (233, 154, 96)
    col = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,)
    d.rectangle([0, y * S, W, (y + 4) * S], fill=col)
# big arch window glow behind robot
glow, gd = layer()
gd.rounded_rectangle(sc([212, 60, 812, 900]), radius=300 * S, fill=C('#fff3d6', 235))
paste_blur(glow, 6)
rr([212, 60, 812, 900], 300, outline=C('#d98a4e', 160), width=6 * S)
# window panes
# sun disc
# side shelves with jars (low contrast, uncluttered)
for sx in (36, 884):
    rr([sx, 330, sx + 104, 346], 6, fill=C('#a85f35', 200))
    for i, (jw, jh, jc) in enumerate([(30, 62, '#7fb5a3'), (26, 48, '#e2725b'), (30, 70, '#e9b44c')]):
        jx = sx + 6 + i * 34
        rr([jx, 330 - jh, jx + jw, 330], 8, fill=C(jc, 190))
        rr([jx + 3, 330 - jh - 10, jx + jw - 3, 330 - jh + 2], 4, fill=C('#8a4b28', 200))
# hanging lamp
line([(140, 0), (140, 92)], fill=INK, width=5)
poly([(96, 150), (184, 150), (162, 92), (118, 92)], fill=C('#2e7d74'), outline=INK, width=4 * S)
el([122, 140, 158, 176], fill=C('#ffe9a3'))
lampglow, lg = layer(); lg.ellipse(sc([70, 110, 210, 250]), fill=C('#ffe9a3', 90)); paste_blur(lampglow, 30)
# bunting top right
pts = [(700 + i * 8, 40 + int(26 * math.sin(i / 5))) for i in range(41)]
line(pts, fill=C('#8a4b28'), width=3)
for i, col in enumerate(['#e2725b', '#2e7d74', '#e9b44c', '#e2725b', '#2e7d74']):
    bx = 716 + i * 62; by = 40 + int(26 * math.sin((bx - 700) / 40))
    poly([(bx, by), (bx + 44, by + 6), (bx + 20, by + 52)], fill=C(col), outline=C('#8a4b28', 120), width=2 * S)

# counter
d.rectangle(sc([0, 880, 1024, 1024]), fill=C('#8a4b28'))
d.rectangle(sc([0, 880, 1024, 902]), fill=C('#b06a38'))
for x in range(60, 1024, 150):
    line([(x, 910), (x - 24, 1024)], fill=C('#74401f', 140), width=4)
# soft shadow under robot
sh, sd = layer(); sd.ellipse(sc([250, 905, 790, 985]), fill=C('#3d1e0c', 120)); paste_blur(sh, 18)

# ---------- arms (behind board, in front of body later redrawn hands) ----------
def arm(side):
    # shoulder -> elbow out -> hand up to board underside
    if side < 0:
        pts = [(372, 730), (282, 640), (268, 490), (292, 350)]
    else:
        pts = [(652, 730), (742, 640), (756, 500), (724, 394)]
    line(pts, fill=INK, width=52)
    line(pts, fill=C('#7fb5a3'), width=40)
    line(pts, fill=C('#a8d3c4'), width=16)
    # elbow joint
    ex, ey = pts[1]
    el([ex - 30, ey - 30, ex + 30, ey + 30], fill=C('#e9b44c'), outline=INK, width=5 * S)
    el([ex - 10, ey - 10, ex + 10, ey + 10], fill=C('#8a4b28'))

arm(-1); arm(1)

# ---------- robot body ----------
rr([352, 640, 672, 940], 90, fill=C('#5da893'), outline=INK, width=7 * S)
rr([352, 640, 672, 760], 90, fill=C('#7fb5a3', 160))
# belly light
el([472, 872, 552, 932], fill=C('#ffe9a3'), outline=INK, width=5 * S)
# apron
poly([(412, 668), (612, 668), (648, 920), (376, 920)], fill=C('#fff6e3'), outline=INK, width=6 * S)
line([(412, 668), (470, 612)], fill=C('#e2725b'), width=14)
line([(612, 668), (554, 612)], fill=C('#e2725b'), width=14)
rr([412, 668, 612, 706], 16, fill=C('#e2725b'))
# apron pocket + wheat sprig
rr([452, 800, 572, 892], 18, fill=C('#f3e2c2'), outline=C('#c9a86a'), width=4 * S)
line([(512, 884), (512, 818)], fill=C('#c98a2e'), width=5)
for i in range(4):
    yy = 872 - i * 15
    line([(512, yy), (488, yy - 14)], fill=C('#e9b44c'), width=7)
    line([(512, yy), (536, yy - 14)], fill=C('#e9b44c'), width=7)
# flour handprint + dust on apron
for (hx, hy, hr) in [(438, 748, 26), (600, 770, 20), (512, 726, 16)]:
    el([hx - hr, hy - hr * 0.7, hx + hr, hy + hr * 0.7], fill=C('#ffffff', 215))
for _ in range(20):
    x, y = rng.uniform(390, 634), rng.uniform(680, 915)
    r = rng.uniform(2, 7)
    el([x - r, y - r, x + r, y + r], fill=C('#ffffff', rng.randint(90, 200)))
# feet
rr([392, 926, 492, 972], 22, fill=C('#e2725b'), outline=INK, width=6 * S)
rr([532, 926, 632, 972], 22, fill=C('#e2725b'), outline=INK, width=6 * S)

# ---------- head ----------
# ears / side dials
el([286, 500, 356, 584], fill=C('#e9b44c'), outline=INK, width=6 * S)
el([668, 500, 738, 584], fill=C('#e9b44c'), outline=INK, width=6 * S)
el([306, 522, 336, 562], fill=C('#8a4b28'))
el([688, 522, 718, 562], fill=C('#8a4b28'))
# head shell
rr([322, 396, 702, 672], 110, fill=C('#fdf3dd'), outline=INK, width=8 * S)
rr([322, 396, 702, 520], 110, fill=C('#ffffff', 120))
# face screen
rr([362, 440, 662, 632], 84, fill=C('#26343d'), outline=C('#17222a'), width=6 * S)
# screen sheen
sheen, shd = layer()
shd.polygon([(x * S, y * S) for x, y in [(400, 632), (520, 440), (600, 440), (480, 632)]], fill=C('#ffffff', 26))
img.alpha_composite(sheen)
# eyes: left big glowing, right squinting with pride (arc)
eg, ed = layer(); ed.ellipse(sc([408, 486, 500, 578]), fill=C('#ffb43a', 110)); paste_blur(eg, 16)
el([424, 500, 484, 564], fill=C('#ffcf5e'), outline=C('#ff9d2e'), width=5 * S)
el([442, 516, 466, 544], fill=C('#5a3410'))
el([450, 510, 464, 526], fill=C('#ffffff'))
arc([548, 500, 628, 566], 200, 340, fill=C('#ffcf5e'), width=13)
# brows raised proud
arc([416, 462, 492, 512], 210, 325, fill=C('#ffcf5e'), width=9)
arc([552, 462, 624, 512], 215, 330, fill=C('#ffcf5e'), width=9)
# proud open smile
pieslice([474, 548, 552, 622], 15, 165, fill=C('#ff9d7a'), outline=C('#ffcf5e'), width=5 * S)
arc([474, 548, 552, 622], 15, 165, fill=C('#ffcf5e'), width=7)
# cheeks
el([392, 556, 452, 596], fill=C('#ff8f7a', 170))
el([574, 556, 634, 596], fill=C('#ff8f7a', 170))
# flour dust on face/head: white cap patch + speckles (over screen edge too)
for (cx, cy, r) in [(392, 430, 58), (470, 418, 66), (556, 424, 58), (636, 436, 48),
                    (430, 452, 40), (596, 456, 36)]:
    el([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62], fill=C('#ffffff', 225))
for (cx, cy, r) in [(452, 478, 16), (612, 482, 13)]:  # flour drips
    el([cx - r, cy - r * 1.7, cx + r, cy + r * 1.7], fill=C('#ffffff', 210))
for (cx, cy, r) in [(632, 592, 30), (610, 610, 20), (648, 572, 18)]:  # cheek smear
    el([cx - r, cy - r * 0.8, cx + r, cy + r * 0.8], fill=C('#ffffff', 195))
for _ in range(34):
    x, y = rng.uniform(330, 694), rng.uniform(400, 520)
    r = rng.uniform(2, 5)
    el([x - r, y - r, x + r, y + r], fill=C('#ffffff', rng.randint(70, 190)))
# ---------- board + lopsided loaf (tilted group) ----------
grp, g = layer()
def grr(box, r, **kw): g.rounded_rectangle(sc(box), radius=r * S, **kw)
def gel(box, **kw): g.ellipse(sc(box), **kw)
def gline(pts, **kw):
    kw['width'] = kw.get('width', 4) * S
    g.line([(x * S, y * S) for x, y in pts], joint='curve', **kw)
def gpoly(pts, **kw): g.polygon([(x * S, y * S) for x, y in pts], **kw)
def garc(box, a0, a1, **kw):
    kw['width'] = kw.get('width', 4) * S
    g.arc(sc(box), a0, a1, **kw)

# loaf shadow on board
gel([318, 300, 716, 356], fill=C('#7a4416', 110))
# board
grr([196, 316, 828, 366], 24, fill=C('#c98a4b'), outline=INK, width=7 * S)
grr([196, 316, 828, 340], 24, fill=C('#e0aa68'))
for yy in (334, 350):
    gline([(230, yy), (794, yy)], fill=C('#a86a32', 160), width=4)
gel([776, 328, 804, 354], fill=C('#8a4b28'), outline=INK, width=4 * S)  # handle hole
# loaf: one bold boule, proud dome sagging into a droop over the board edge
def bez(p0, p1, p2, p3, n=24):
    pts = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        pts.append((u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
                    u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]))
    return pts
outline = (bez((336, 330), (330, 220), (410, 148), (512, 150)) +
           bez((512, 150), (618, 152), (688, 214), (708, 300)) +
           bez((708, 300), (720, 356), (692, 396), (640, 394)) +
           bez((640, 394), (606, 392), (600, 352), (556, 340)) +
           [(400, 336), (336, 330)])
gpoly(outline, fill=C('#dd9238'), outline=INK, width=7 * S)
# darker crust band along the base (same outline, shifted down, clipped by redraw trick)
band, bnd = layer()
bnd.polygon([(x * S, (y + 34) * S) for x, y in outline], fill=C('#b96a24', 130))
mask = Image.new('L', (W, W), 0); md = ImageDraw.Draw(mask)
md.polygon([(x * S, y * S) for x, y in outline], fill=255)
grp.alpha_composite(Image.composite(band, Image.new('RGBA', (W, W), (0, 0, 0, 0)), mask))
g = ImageDraw.Draw(grp, 'RGBA')
# soft golden sheen, upper left
sheen2, s2 = layer(); s2.ellipse(sc([372, 168, 560, 268]), fill=C('#ffd08a', 130))
grp.alpha_composite(Image.composite(sheen2.filter(ImageFilter.GaussianBlur(18 * S)),
                                    Image.new('RGBA', (W, W), (0, 0, 0, 0)), mask))
g = ImageDraw.Draw(grp, 'RGBA')
# droop fold lines
for (x0, y0, x1, y1) in [(648, 306, 664, 380), (684, 316, 694, 372)]:
    gline([(x0, y0), ((x0 + x1) // 2 + 10, (y0 + y1) // 2), (x1, y1)], fill=C('#a85a1e', 190), width=6)
# scored slashes: three pale curved cuts with a dark lip
for (cx, cy, ang) in [(420, 224, -28), (508, 204, -16), (590, 228, -4)]:
    dx, dy = 36 * math.cos(math.radians(ang)), 36 * math.sin(math.radians(ang))
    gline([(cx - dx, cy - dy + 7), (cx, cy + 14), (cx + dx, cy + dy + 7)], fill=C('#8a4b16'), width=15)
    gline([(cx - dx, cy - dy), (cx, cy + 7), (cx + dx, cy + dy)], fill=C('#ffe9bb'), width=14)
# flour dusting: soft blurred patches, not dots
dust, dd = layer()
for (cx, cy, r) in [(440, 190, 52), (548, 182, 44), (636, 236, 36), (386, 252, 34)]:
    dd.ellipse(sc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55]), fill=C('#fff6e3', 120))
grp.alpha_composite(Image.composite(dust.filter(ImageFilter.GaussianBlur(12 * S)),
                                    Image.new('RGBA', (W, W), (0, 0, 0, 0)), mask))
g = ImageDraw.Draw(grp, 'RGBA')
# steam curls
for (sx, ph) in [(452, 0), (556, 1.8)]:
    pts = [(sx + 18 * math.sin(ph + i / 5), 132 - i * 8) for i in range(10)]
    gline(pts, fill=C('#ffffff', 90), width=19)
    gline(pts, fill=C('#ffffff', 170), width=9)
grp = grp.rotate(-6, resample=Image.BICUBIC, center=(512 * S, 340 * S))
img.alpha_composite(grp)
d = ImageDraw.Draw(img, 'RGBA')

# hands gripping board underside (after tilt, approximate positions)
for (hx, hy) in [(292, 350), (724, 394)]:
    el([hx - 34, hy - 26, hx + 34, hy + 30], fill=C('#5da893'), outline=INK, width=6 * S)
    for f in (-18, 0, 18):
        line([(hx + f, hy - 22), (hx + f, hy + 6)], fill=INK, width=5)
    el([hx - 18, hy - 20, hx + 20, hy - 2], fill=C('#ffffff', 170))  # floury fingers

# ---------- flour fight aftermath ----------
# tipped flour bag bottom-left
bag, bd = layer()
bd.rounded_rectangle(sc([64, 760, 236, 948]), radius=26 * S, fill=C('#f3e2c2'), outline=INK, width=6 * S)
bd.rectangle(sc([64, 760, 236, 812]), fill=C('#e2725b'))
bd.ellipse(sc([104, 830, 196, 922]), fill=C('#ffffff'), outline=C('#c9a86a'), width=4 * S)
bd.line([(150 * S, 908 * S), (150 * S, 848 * S)], fill=C('#c98a2e'), width=5 * S)
for i in range(3):
    yy = 896 - i * 15
    bd.line([(150 * S, yy * S), (130 * S, (yy - 13) * S)], fill=C('#e9b44c'), width=7 * S)
    bd.line([(150 * S, yy * S), (170 * S, (yy - 13) * S)], fill=C('#e9b44c'), width=7 * S)
bag = bag.rotate(16, resample=Image.BICUBIC, center=(150 * S, 940 * S))
img.alpha_composite(bag); d = ImageDraw.Draw(img, 'RGBA')
# flour spill piles + puffs
for (cx, cy, r) in [(262, 946, 60), (206, 962, 44), (800, 950, 52), (512, 966, 82)]:
    for (ox, oy, orr) in [(0, 0, r), (-r * 0.55, 6, r * 0.6), (r * 0.55, 5, r * 0.65), (r * 0.15, -7, r * 0.55)]:
        el([cx + ox - orr, cy + oy - orr * 0.3, cx + ox + orr, cy + oy + orr * 0.3], fill=C('#ffffff', 232))
for (cx, cy, r, a) in [(238, 720, 38, 95), (786, 710, 44, 90), (168, 560, 30, 75),
                       (856, 540, 34, 75)]:
    puff, pd = layer()
    for (ox, oy, orr) in [(0, 0, r), (-r * 0.6, 8, r * 0.65), (r * 0.6, 8, r * 0.7)]:
        pd.ellipse(sc([cx + ox - orr, cy + oy - orr * 0.75, cx + ox + orr, cy + oy + orr * 0.75]),
                   fill=C('#ffffff', a))
    paste_blur(puff, 7)
d = ImageDraw.Draw(img, 'RGBA')
# rolling pin bottom-right
pin, pnd = layer()
pnd.rounded_rectangle(sc([772, 872, 946, 920]), radius=24 * S, fill=C('#e0aa68'), outline=INK, width=6 * S)
pnd.rounded_rectangle(sc([730, 884, 778, 908]), radius=12 * S, fill=C('#a85f35'), outline=INK, width=5 * S)
pnd.rounded_rectangle(sc([940, 884, 988, 908]), radius=12 * S, fill=C('#a85f35'), outline=INK, width=5 * S)
for _ in range(26):
    x, y = rng.uniform(790, 930), rng.uniform(880, 912); r = rng.uniform(2, 6)
    pnd.ellipse(sc([x - r, y - r, x + r, y + r]), fill=C('#ffffff', rng.randint(100, 200)))
pin = pin.rotate(-9, resample=Image.BICUBIC, center=(860 * S, 896 * S))
img.alpha_composite(pin); d = ImageDraw.Draw(img, 'RGBA')
# sparkles of pride
for (cx, cy, r) in [(196, 250, 22), (838, 210, 26), (876, 392, 18), (150, 420, 16), (250, 140, 16)]:
    poly([(cx, cy - r), (cx + r * 0.28, cy - r * 0.28), (cx + r, cy), (cx + r * 0.28, cy + r * 0.28),
          (cx, cy + r), (cx - r * 0.28, cy + r * 0.28), (cx - r, cy), (cx - r * 0.28, cy - r * 0.28)],
         fill=C('#ffd873'), outline=C('#e09a2e'), width=3 * S)
# warm vignette
vig, vd = layer()
vd.ellipse(sc([-260, -260, 1284, 1284]), outline=C('#7a3a12', 130), width=180 * S)
paste_blur(vig, 60)

out = img.convert('RGB').resize((1024, 1024), Image.LANCZOS)
out.save('entry.png', optimize=True)
print('entry.png', out.size)
