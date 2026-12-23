# Motor «estilo arco» (reconstruido 12/12/2026). Uso: python3 arco.py spec.json salida.mp4
import json, sys, math, random, subprocess, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import numpy as np

W, H, FPS = 1080, 1920, 30
FONT = '/tmp/font/x.ttf'; FONT_IT = '/tmp/font/it.ttf'
NIGHT_TOP, NIGHT_BOT = (12, 17, 42), (21, 31, 70)
TERRA_TOP, TERRA_BOT = (210, 132, 86), (150, 82, 48)
CREAM = (239, 230, 214); GOLD = (214, 178, 106); DIM = (92, 104, 140)
INK = (26, 20, 16); DARK = (58, 36, 22); PANEL = (236, 222, 202)
ARCH_X0, ARCH_X1, ARCH_TOP, ARCH_BOT = 128, 952, 600, 1332

def font(sz, it=False, w='Regular'):
    f = ImageFont.truetype(FONT_IT if it else FONT, sz)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f

def grad(c0, c1):
    t = np.linspace(0, 1, H)[:, None, None]
    a = np.array(c0)[None, None, :] * (1 - t) + np.array(c1)[None, None, :] * t
    return np.repeat(a, W, axis=1)

def night_bg(seed=3):
    a = grad(NIGHT_TOP, NIGHT_BOT)
    im = Image.fromarray(a.astype('uint8')).convert('RGBA')
    d = ImageDraw.Draw(im); r = random.Random(seed)
    for _ in range(170):
        x, y = r.randrange(W), r.randrange(H); s = r.choice([1, 1, 1, 2, 2, 3])
        c = r.randrange(120, 235); d.ellipse((x, y, x + s, y + s), fill=(c, c, min(255, c + 10), 255))
    return im

def terra_bg(seed=5):
    a = grad(TERRA_TOP, TERRA_BOT)
    n = np.random.default_rng(seed).normal(0, 3.0, (H, W, 1))
    im = Image.fromarray(np.clip(a + n, 0, 255).astype('uint8')).convert('RGBA')
    d = ImageDraw.Draw(im); r = random.Random(seed)
    for _ in range(90):
        x, y = r.randrange(W), r.randrange(H); s = r.choice([2, 3, 4])
        d.ellipse((x, y, x + s, y + s), fill=(120, 66, 38, 90))
    return im

def kicker(im, text, color=GOLD):
    d = ImageDraw.Draw(im); f = font(25, w='SemiBold')
    d.line((100, 214, 148, 214), fill=color, width=2)
    x = 166
    for ch in text.upper():
        d.text((x, 214), ch, font=f, fill=color, anchor='lm'); x += f.getlength(ch) + 5.5

def rich_line(d, x, y, line, sz, col, gold=GOLD, anchor='ls', center=False, alpha=255):
    # *palabra* -> cursiva en oro
    parts = re.split(r'(\*[^*]+\*)', line)
    fr, fi = font(sz), font(sz, True)
    segs = [(p[1:-1], fi, gold) if p.startswith('*') else (p, fr, col) for p in parts if p]
    total = sum(f.getlength(t) for t, f, c in segs)
    if center: x = x - total / 2
    for t, f, c in segs:
        d.text((x, y), t, font=f, fill=c + (alpha,), anchor=anchor); x += f.getlength(t)

def arch_mask(scale=1):
    m = Image.new('L', (W * scale, H * scale), 0); d = ImageDraw.Draw(m)
    r = (ARCH_X1 - ARCH_X0) / 2; cx = (ARCH_X0 + ARCH_X1) / 2; cy = ARCH_TOP + r
    s = scale
    d.ellipse(((cx - r) * s, ARCH_TOP * s, (cx + r) * s, (ARCH_TOP + 2 * r) * s), fill=255)
    d.rectangle((ARCH_X0 * s, cy * s, ARCH_X1 * s, ARCH_BOT * s), fill=255)
    d.rectangle((0, ARCH_BOT * s, W * s, H * s), fill=0)
    return m

def arch_layer(illus, t0=0, interior=None):
    S = 2
    lay = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
    # relleno
    top, bot = interior or ((207, 139, 91), (176, 104, 64))
    g = Image.fromarray(np.clip(np.array(Image.fromarray(grad(top, bot).astype('uint8')).resize((W * S, H * S))), 0, 255)).convert('RGBA')
    ill = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
    if illus: ILL[illus](ImageDraw.Draw(ill), S, ill)
    g.alpha_composite(ill)
    m = arch_mask(S)
    lay.paste(g, (0, 0), m)
    d = ImageDraw.Draw(lay)
    r = (ARCH_X1 - ARCH_X0) / 2; cx = (ARCH_X0 + ARCH_X1) / 2
    ins = 20
    d.arc(((cx - r + ins) * S, (ARCH_TOP + ins) * S, (cx + r - ins) * S, (ARCH_TOP + 2 * r - ins) * S), 180, 360, fill=(90, 50, 30, 200), width=2 * S)
    yc = (ARCH_TOP + r) * S
    d.line(((ARCH_X0 + ins) * S, yc, (ARCH_X0 + ins) * S, (ARCH_BOT - ins) * S), fill=(90, 50, 30, 200), width=2 * S)
    d.line(((ARCH_X1 - ins) * S, yc, (ARCH_X1 - ins) * S, (ARCH_BOT - ins) * S), fill=(90, 50, 30, 200), width=2 * S)
    d.line(((ARCH_X0 + ins) * S, (ARCH_BOT - ins) * S, (ARCH_X1 - ins) * S, (ARCH_BOT - ins) * S), fill=(90, 50, 30, 200), width=2 * S)
    sh = lay.split()[3].filter(ImageFilter.GaussianBlur(30))
    shadow = Image.new('RGBA', lay.size, (0, 0, 0, 0)); shadow.putalpha(sh.point(lambda v: v * 0.45))
    shadow.alpha_composite(lay)
    return shadow.resize((W, H), Image.LANCZOS)

def fret(d, y, S=1, col=DARK):
    h = 36; lw = 4
    d.line((0, (y - 6) * S, W * S, (y - 6) * S), fill=col, width=lw * S)
    d.line((0, (y + h + 6) * S, W * S, (y + h + 6) * S), fill=col, width=lw * S)
    u = 48; x = 8
    while x < W:
        p = [(x, y + h), (x, y), (x + u - 10, y), (x + u - 10, y + h - 14), (x + 12, y + h - 14), (x + 12, y + 12), (x + u - 22, y + 12)]
        d.line([(a * S, b * S) for a, b in p], fill=col, width=lw * S, joint='curve')
        x += u + 6

def terra_layer(illus, panel=None):
    # igual que los reels anteriores: ilustración directa sobre la terracota, sin panel
    S = 2
    lay = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); glow(gl, 540, 720, 520, (240, 172, 118), 1, 0.45)
    lay.alpha_composite(gl.resize((W * S, H * S)))
    d = ImageDraw.Draw(lay)
    d.rectangle((0, 1166 * S, W * S, 1196 * S), fill=(120, 66, 40, 70))
    ill = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
    if illus: ILL[illus](ImageDraw.Draw(ill), S, ill)
    clip = Image.new('L', ill.size, 0); ImageDraw.Draw(clip).rectangle((0, 330 * S, W * S, 1166 * S), fill=255)
    ill.putalpha(ImageChops.multiply(ill.split()[3], clip))
    lay.alpha_composite(ill)
    d = ImageDraw.Draw(lay)
    fret(d, 268, S); fret(d, 1206, S)
    return lay.resize((W, H), Image.LANCZOS)

# ---------- ilustraciones (coordenadas a escala 1; S = supersampling) ----------
def P(S, *xy): return [v * S for v in xy]
def glow(img, cx, cy, r, col, S, strength=0.8):
    g = Image.new('RGBA', img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse(P(S, cx - r, cy - r, cx + r, cy + r), fill=col + (int(255 * strength),))
    g = g.filter(ImageFilter.GaussianBlur(r * S * 0.45)); img.alpha_composite(g)
def figure(d, S, x, base, h=330, col=INK, face=0):
    w = h * 0.36; hr = h * 0.13
    d.rounded_rectangle(P(S, x - w / 2, base - h + hr * 1.6, x + w / 2, base), radius=w * S * 0.5, fill=col)
    d.rectangle(P(S, x - w / 2, base - h * 0.4, x + w / 2, base), fill=col)
    d.ellipse(P(S, x - hr, base - h, x + hr, base - h + 2 * hr), fill=col)
def eye(d, S, cx, cy, w, iris=INK, sun=False, img=None):
    pts = []
    for i in range(0, 361, 6):
        a = math.radians(i); pts.append((cx + w / 2 * math.cos(a), cy + w * 0.28 * math.sin(a) * (1 if i <= 180 else 1)))
    d.polygon([(a * S, b * S) for a, b in pts], fill=CREAM if sun else (250, 244, 232))
    d.line([(a * S, b * S) for a, b in pts + [pts[0]]], fill=INK, width=8 * S)
    r = w * 0.17
    if sun:
        glow(img, cx, cy, r * 2.2, GOLD, S, 0.9); d = ImageDraw.Draw(img)
        d.ellipse(P(S, cx - r, cy - r, cx + r, cy + r), fill=GOLD)
    else:
        d.ellipse(P(S, cx - r, cy - r, cx + r, cy + r), fill=iris)
        d.ellipse(P(S, cx - r * 0.3 + r * 0.25, cy - r * 0.55, cx + r * 0.2 + r * 0.25, cy - r * 0.1), fill=(250, 244, 232))
def amphora(d, S, cx, base, h=300, col=INK):
    w = h * 0.5
    d.ellipse(P(S, cx - w / 2, base - h * 0.78, cx + w / 2, base - h * 0.12), fill=col)
    d.rectangle(P(S, cx - w * 0.16, base - h, cx + w * 0.16, base - h * 0.6), fill=col)
    d.rectangle(P(S, cx - w * 0.26, base - h, cx + w * 0.26, base - h * 0.95), fill=col)
    d.polygon(P(S, cx - w * 0.2, base - h * 0.2, cx + w * 0.2, base - h * 0.2, cx + w * 0.28, base, cx - w * 0.28, base), fill=col)
    for sgn in (-1, 1):
        d.arc(P(S, cx + sgn * w * 0.08 - w * 0.22, base - h * 0.92, cx + sgn * w * 0.08 + w * 0.22, base - h * 0.55), 180 if sgn < 0 else 270, 270 if sgn < 0 else 360, fill=col, width=12 * S)
def sun(d, S, img, cx, cy, r, rays=True):
    glow(img, cx, cy, r * 2.4, GOLD, S, 0.55); d = ImageDraw.Draw(img)
    if rays:
        for i in range(12):
            a = math.radians(i * 30); d.line(P(S, cx + math.cos(a) * r * 1.35, cy + math.sin(a) * r * 1.35, cx + math.cos(a) * r * 1.8, cy + math.sin(a) * r * 1.8), fill=GOLD, width=7 * S)
    d.ellipse(P(S, cx - r, cy - r, cx + r, cy + r), fill=GOLD)
    return d
def greek(d, S, x, y, text, sz=46, col=DARK):
    f = font(sz * S, w='Medium'); d.text((x * S, y * S), text, font=f, fill=col, anchor='mm')
def candle(d, S, img, cx, base, h=170):
    glow(img, cx, base - h - 40, 230, GOLD, S, 0.55); d = ImageDraw.Draw(img)
    d.rectangle(P(S, cx - 22, base - h, cx + 22, base), fill=CREAM)
    d.line(P(S, cx, base - h, cx, base - h - 14), fill=INK, width=4 * S)
    d.polygon(P(S, cx, base - h - 90, cx + 20, base - h - 30, cx, base - h - 12, cx - 20, base - h - 30), fill=GOLD)
    d.polygon(P(S, cx, base - h - 60, cx + 9, base - h - 28, cx, base - h - 18, cx - 9, base - h - 28), fill=(250, 236, 200))
    return d
def garland(d, S, img, x0, x1, y, sag, n, r=9):
    pts = [(x0 + (x1 - x0) * i / 40, y + sag * math.sin(math.pi * i / 40)) for i in range(41)]
    d.line([(a * S, b * S) for a, b in pts], fill=INK, width=3 * S)
    for i in range(n):
        tt = (i + 0.5) / n; x = x0 + (x1 - x0) * tt; yy = y + sag * math.sin(math.pi * tt) + 14
        glow(img, x, yy, r * 3, GOLD, S, 0.6)
    d = ImageDraw.Draw(img)
    for i in range(n):
        tt = (i + 0.5) / n; x = x0 + (x1 - x0) * tt; yy = y + sag * math.sin(math.pi * tt) + 14
        d.ellipse(P(S, x - r, yy - r, x + r, yy + r), fill=GOLD)
    return d

def ill_velas(d, S, img):
    d.rectangle(P(S, 128, 1150, 952, 1332), fill=(120, 66, 40))
    d = candle(d, S, img, 540, 1150)
    amphora(d, S, 300, 1150, 230); d.ellipse(P(S, 700, 1080, 820, 1150), fill=INK)
    d.rectangle(P(S, 740, 1020, 780, 1090), fill=INK)
def ill_ojo_cosa(d, S, img):
    eye(d, S, 300, 740, 300); amphora(d, S, 780, 1060, 330)
    for x in range(470, 640, 26): d.ellipse(P(S, x, 736, x + 9, 745), fill=DARK)
def ill_luz_tercera(d, S, img):
    eye(d, S, 260, 860, 260); amphora(d, S, 830, 1090, 300)
    d = sun(d, S, img, 540, 560, 90); greek(d, S, 540, 730, 'ΦΩΣ')
    for (a, b) in ((470, 640), (610, 640)):
        pass
    d.line(P(S, 480, 650, 340, 800), fill=GOLD, width=6 * S); d.line(P(S, 600, 650, 760, 860), fill=GOLD, width=6 * S)
def ill_farol(d, S, img):
    d.rectangle(P(S, 0, 300, W, 1160), fill=(70, 46, 40))
    rr = random.Random(9)
    for _ in range(60):
        x, y = rr.randrange(W), rr.randrange(320, 700); d.ellipse(P(S, x, y, x + 3, y + 3), fill=(220, 210, 190))
    glow(img, 640, 820, 260, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    figure(d, S, 480, 1160, 420)
    d.line(P(S, 540, 900, 640, 790), fill=INK, width=14 * S)
    d.line(P(S, 640, 790, 640, 800), fill=INK, width=6 * S)
    d.rectangle(P(S, 610, 800, 670, 880), fill=GOLD, outline=INK, width=6 * S)
    d.polygon(P(S, 604, 800, 676, 800, 640, 770), fill=INK)
def ill_ojo_sol(d, S, img):
    eye(d, S, 540, 700, 620, sun=True, img=img); d = ImageDraw.Draw(img)
    greek(d, S, 540, 1000, 'ΗΛΙΟΕΙΔΗΣ', 54)
def ill_luces_dos(d, S, img):
    d.rectangle(P(S, 128, 1210, 952, 1332), fill=(120, 66, 40))
    d = garland(d, S, img, 150, 930, 760, 120, 11)
    figure(d, S, 360, 1210, 380); figure(d, S, 720, 1210, 380)

# ---------- ilustraciones de «Platón en Navidad» (N·02 a N·09) ----------
def star5(d, S, cx, cy, R, col=GOLD, inner=0.42):
    pts = [(cx + (R if k % 2 == 0 else R * inner) * math.sin(math.pi * k / 5), cy - (R if k % 2 == 0 else R * inner) * math.cos(math.pi * k / 5)) for k in range(10)]
    d.polygon([(a * S, b * S) for a, b in pts], fill=col)
def gstar(img, S, cx, cy, R, strength=0.55):
    glow(img, cx, cy, R * 2.6, GOLD, S, strength); d = ImageDraw.Draw(img); star5(d, S, cx, cy, R); return d
def floor(d, S, y, col=(120, 66, 40), x0=128, x1=952, y1=1332):
    d.rectangle(P(S, x0, y, x1, y1), fill=col)
def xtree(d, S, img, cx, top, h, w, inv=False, col=INK, bulbs=True, trunk=True):
    tiers = 3
    for k in range(tiers):
        f0 = k / tiers; f1 = (k + 1.25) / tiers
        ww = w * (0.45 + 0.55 * (k + 1) / tiers)
        y0 = top + h * 0.85 * f0; y1 = top + h * 0.85 * min(1, f1)
        if inv: y0, y1 = top + h - (y0 - top), top + h - (y1 - top)
        d.polygon(P(S, cx, y0, cx + ww / 2, y1, cx - ww / 2, y1), fill=col)
    if trunk:
        if inv: d.rectangle(P(S, cx - w * 0.06, top, cx + w * 0.06, top + h * 0.15 + 4), fill=col)
        else: d.rectangle(P(S, cx - w * 0.06, top + h * 0.85 - 4, cx + w * 0.06, top + h), fill=col)
    if bulbs:
        rr = random.Random(int(cx + top))
        pts = []
        for q in range(11):
            fy = 0.18 + 0.64 * (q + rr.uniform(0, 1)) / 11; y = top + h * 0.85 * fy if not inv else top + h - h * 0.85 * fy
            half = (w * (0.2 + 0.6 * fy)) / 2 * 0.8; x = cx + rr.uniform(-half, half); pts.append((x, y))
        for x, y in pts: glow(img, x, y, 22, GOLD, S, 0.55)
        d = ImageDraw.Draw(img)
        for x, y in pts: d.ellipse(P(S, x - 8, y - 8, x + 8, y + 8), fill=GOLD)
    return d
def roots(d, S, x, y, length, up=True, col=INK, spread=1.0, depth=4, wdt=12, seed=1):
    rr = random.Random(seed)
    def br(x0, y0, ang, L, wd, k):
        x1 = x0 + math.cos(ang) * L; y1 = y0 + math.sin(ang) * L
        d.line(P(S, x0, y0, x1, y1), fill=col, width=max(2, int(wd)) * S)
        if k > 0:
            for da in (-0.45 * spread, 0.4 * spread):
                br(x1, y1, ang + da + rr.uniform(-0.15, 0.15), L * 0.68, wd * 0.62, k - 1)
    base = -math.pi / 2 if up else math.pi / 2
    for a in (-0.35, 0, 0.35): br(x, y, base + a * spread, length * 0.45, wdt, depth)
def cave(d, S, img, cx, base, w, h, col=(52, 30, 20), light=True):
    d.ellipse(P(S, cx - w / 2 - 60, base - h - 70, cx + w / 2 + 60, base + h * 0.5), fill=(150, 92, 62))
    d.rectangle(P(S, cx - w / 2 - 60, base, cx + w / 2 + 60, base + h), fill=(0, 0, 0, 0))
    d.chord(P(S, cx - w / 2, base - h, cx + w / 2, base + h), 180, 360, fill=col)
    if light:
        glow(img, cx, base - h * 0.3, h * 0.55, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    return d
def manger(d, S, cx, base, col=INK):
    d.polygon(P(S, cx - 70, base - 60, cx + 70, base - 60, cx + 50, base - 10, cx - 50, base - 10), fill=col)
    d.line(P(S, cx - 45, base - 10, cx - 60, base), fill=col, width=8 * S); d.line(P(S, cx + 45, base - 10, cx + 60, base), fill=col, width=8 * S)
    d.ellipse(P(S, cx - 32, base - 84, cx + 32, base - 52), fill=CREAM)
def scales(d, S, cx, top, tilt=0.0, col=INK, lw='', rw=''):
    d.rectangle(P(S, cx - 8, top, cx + 8, top + 380), fill=col)
    d.polygon(P(S, cx - 80, top + 380, cx + 80, top + 380, cx + 40, top + 340, cx - 40, top + 340), fill=col)
    L = 230; dy = math.sin(tilt) * L
    d.line(P(S, cx - L, top + dy, cx + L, top - dy), fill=col, width=10 * S)
    for sx, yy, lab in ((cx - L, top + dy, lw), (cx + L, top - dy, rw)):
        d.line(P(S, sx, yy, sx - 70, yy + 150), fill=col, width=4 * S); d.line(P(S, sx, yy, sx + 70, yy + 150), fill=col, width=4 * S)
        d.chord(P(S, sx - 90, yy + 110, sx + 90, yy + 190), 0, 180, fill=col)
        if lab: greek(d, S, sx, yy + 240, lab, 34)
def crown(d, S, cx, cy, w=90, col=GOLD):
    h = w * 0.55
    d.polygon(P(S, cx - w / 2, cy + h / 2, cx + w / 2, cy + h / 2, cx + w / 2, cy - h / 2, cx + w / 4, cy, cx, cy - h / 2, cx - w / 4, cy, cx - w / 2, cy - h / 2), fill=col)
def throne(d, S, cx, base, col=INK):
    d.rectangle(P(S, cx - 110, base - 420, cx - 80, base), fill=col); d.rectangle(P(S, cx + 80, base - 420, cx + 110, base), fill=col)
    d.rectangle(P(S, cx - 110, base - 200, cx + 110, base - 160), fill=col); d.rectangle(P(S, cx - 110, base - 430, cx + 110, base - 390), fill=col)
    d.rectangle(P(S, cx - 110, base - 160, cx - 90, base), fill=col)
def gift(d, S, cx, base, w=220, h=180, col=INK):
    d.rectangle(P(S, cx - w / 2, base - h, cx + w / 2, base), fill=col)
    d.rectangle(P(S, cx - w / 2 - 14, base - h - 40, cx + w / 2 + 14, base - h), fill=col)
    d.rectangle(P(S, cx - 14, base - h - 40, cx + 14, base), fill=GOLD)
    d.ellipse(P(S, cx - 70, base - h - 90, cx - 4, base - h - 40), outline=GOLD, width=12 * S)
    d.ellipse(P(S, cx + 4, base - h - 90, cx + 70, base - h - 40), outline=GOLD, width=12 * S)
def robe(d, S, x, base, h=340, col=INK, hat=False, kneel=False, staff=False, crown_=False, child=False):
    if kneel:
        d.polygon(P(S, x - 70, base, x + 80, base, x + 60, base - h * 0.45, x - 10, base - h * 0.62, x - 60, base - h * 0.4), fill=col)
        d.ellipse(P(S, x - 10, base - h * 0.78, x + 50, base - h * 0.6), fill=col); return
    w = h * 0.34
    d.polygon(P(S, x - w * 0.62, base, x + w * 0.62, base, x + w * 0.32, base - h * 0.78, x - w * 0.32, base - h * 0.78), fill=col)
    r = h * 0.11; d.ellipse(P(S, x - r, base - h, x + r, base - h + 2 * r), fill=col)
    if hat: d.polygon(P(S, x - r * 1.1, base - h + r * 0.4, x + r * 1.1, base - h + r * 0.4, x, base - h - r * 1.8), fill=col)
    if crown_: crown(d, S, x, base - h - r * 0.2, r * 2.2)
    if staff:
        d.line(P(S, x + w * 0.55, base, x + w * 0.55, base - h * 1.05), fill=col, width=8 * S)
        d.arc(P(S, x + w * 0.55 - 40, base - h * 1.15, x + w * 0.55 + 10, base - h * 1.0), 180, 360, fill=col, width=8 * S)
def fire(d, S, img, cx, base, s=1.0):
    glow(img, cx, base - 60 * s, 140 * s, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    d.polygon(P(S, cx, base - 150 * s, cx + 50 * s, base - 40 * s, cx, base, cx - 50 * s, base - 40 * s), fill=GOLD)
    d.polygon(P(S, cx, base - 90 * s, cx + 22 * s, base - 30 * s, cx, base - 6 * s, cx - 22 * s, base - 30 * s), fill=(250, 236, 200))
    return d
def altar(d, S, cx, base, col=INK):
    d.rectangle(P(S, cx - 90, base - 180, cx + 90, base), fill=col); d.rectangle(P(S, cx - 115, base - 205, cx + 115, base - 180), fill=col)
def column(d, S, x, top, base, w=70, col=INK):
    d.rectangle(P(S, x - w / 2, top + 30, x + w / 2, base - 20), fill=col)
    d.rectangle(P(S, x - w * 0.75, top, x + w * 0.75, top + 30), fill=col); d.rectangle(P(S, x - w * 0.75, base - 20, x + w * 0.75, base), fill=col)

# N·02 árbol
def ill_hombre_raiz(d, S, img):
    floor(d, S, 1240); figure(d, S, 540, 1240, 380)
    roots(d, S, 540, 870, 250, True, INK, 1.0, 4, 11, 3)
def ill_planta_cielo(d, S, img):
    figure(d, S, 540, 1150, 400); roots(d, S, 540, 760, 420, True, INK, 1.0, 4, 12, 5)
    greek(d, S, 830, 560, 'ΦΥΤΟΝ', 50); greek(d, S, 830, 620, 'ΟΥΡΑΝΙΟΝ', 50)
def ill_arbusto(d, S, img):
    rr = random.Random(4)
    for _ in range(26):
        x = rr.uniform(330, 750); y = rr.uniform(760, 1060); r = rr.uniform(60, 110)
        d.ellipse(P(S, x - r, y - r, x + r, y + r), fill=INK)
    d.rectangle(P(S, 520, 1050, 560, 1160), fill=INK)
    figure(d, S, 170, 1160, 300, (120, 74, 50)); greek(d, S, 540, 580, 'ΘΑΜΝΟΣ', 56)
def ill_arbol_uno(d, S, img):
    d = sun(d, S, img, 540, 430, 70, rays=False)
    greek(d, S, 540, 432, 'ΕΝ', 54, INK)
    roots(d, S, 540, 500, 520, False, INK, 1.1, 5, 16, 7)
def ill_arbol_colgado(d, S, img):
    d.line(P(S, 540, 560, 540, 700), fill=INK, width=6 * S)
    d = xtree(d, S, img, 540, 700, 520, 470, inv=True)
    floor(d, S, 1240)

# N·03 belén
def ill_cueva_belen(d, S, img):
    floor(d, S, 1210)
    d = cave(d, S, img, 540, 1210, 560, 420)
    manger(d, S, 540, 1210); robe(d, S, 380, 1210, 260); robe(d, S, 700, 1210, 240, kneel=True)
def ill_gruta(d, S, img):
    d = cave(d, S, img, 540, 1160, 620, 520)
    figure(d, S, 820, 1160, 320); greek(d, S, 540, 560, 'ΣΠΗΛΑΙΟΝ', 54)
def ill_cueva_alma(d, S, img):
    d = cave(d, S, img, 540, 1160, 560, 470, light=False)
    figure(d, S, 540, 1160, 180, CREAM)
    for k in range(3): d.ellipse(P(S, 600 + k * 14, 1010 + k * 26, 610 + k * 14, 1024 + k * 26), fill=(120, 180, 220))
    greek(d, S, 540, 520, 'ΑΝΤΡΟΝ ΥΠΟΣΤΕΓΟΝ', 46)
def ill_caverna(d, S, img):
    d.rectangle(P(S, 0, 300, W, 1160), fill=(70, 46, 40))
    d.rectangle(P(S, 80, 420, 560, 900), fill=(110, 74, 58))
    for x in (200, 330, 460): figure(d, S, x, 880, 230, (40, 26, 22))
    d = fire(d, S, img, 900, 1100, 1.2)
    for x in (300, 470, 640): figure(d, S, x, 1160, 260); d.line(P(S, x - 70, 1080, x + 70, 1080), fill=GOLD, width=5 * S)
    greek(d, S, 540, 360, 'ΣΠΗΛΑΙΟΝ', 46, CREAM)
def ill_antro_ninfas(d, S, img):
    d = cave(d, S, img, 540, 1160, 680, 540, light=False)
    for x, col in ((380, CREAM), (700, GOLD)):
        d.rounded_rectangle(P(S, x - 70, 860, x + 70, 1160), radius=60 * S, fill=col)
    for x, y in ((380, 980), (700, 980)): figure(d, S, x, 1140, 150, INK)
    greek(d, S, 540, 500, 'ΑΝΤΡΟΝ ΝΥΜΦΩΝ', 50)
def ill_dios_baja(d, S, img):
    floor(d, S, 1210); d = cave(d, S, img, 540, 1210, 560, 420, light=False)
    d.line(P(S, 540, 660, 540, 1010), fill=GOLD, width=6 * S)
    d = gstar(img, S, 540, 1050, 46, 0.8)

# N·04 Papá Noel
def ill_regalo(d, S, img):
    floor(d, S, 1210); gift(d, S, 540, 1210, 280, 230)
    d = xtree(d, S, img, 800, 860, 350, 230); gift(d, S, 290, 1210, 150, 120)
def ill_comercio(d, S, img):
    column(d, S, 760, 620, 1160); column(d, S, 900, 620, 1160)
    d.polygon(P(S, 690, 620, 970, 620, 830, 540), fill=INK)
    altar(d, S, 830, 1160); figure(d, S, 380, 1160, 360); amphora(d, S, 560, 1060, 150)
    greek(d, S, 300, 560, 'ΕΜΠΟΡΙΚΗ', 54)
def ill_balanza(d, S, img):
    scales(d, S, 540, 620, 0.0, INK, 'ΘΕΟΙ', 'ΑΝΘΡΩΠΟΙ')
def ill_anillo(d, S, img):
    figure(d, S, 360, 1160, 400, (190, 150, 120))
    glow(img, 720, 760, 120, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    d.ellipse(P(S, 640, 680, 800, 840), outline=GOLD, width=26 * S)
    greek(d, S, 720, 980, 'ΓΥΓΗΣ', 56)
def ill_fuente(d, S, img):
    d.rectangle(P(S, 330, 1060, 750, 1160), fill=INK); d.rectangle(P(S, 520, 860, 560, 1060), fill=INK)
    d.chord(P(S, 420, 780, 660, 940), 0, 180, fill=INK)
    for k in range(-3, 4):
        d.arc(P(S, 540 + k * 50 - 120, 700, 540 + k * 50 + 120, 1160), 200, 270 if k < 0 else 340, fill=GOLD, width=6 * S)
    glow(img, 540, 760, 120, GOLD, S, 0.5); d = ImageDraw.Draw(img)
    greek(d, S, 540, 560, 'ΑΓΑΘΟΝ', 56)

# N·05 25 de diciembre
def ill_sol_nace(d, S, img):
    d = sun(d, S, img, 540, 1150, 120); floor(d, S, 1150, (90, 50, 30))
def ill_calendario(d, S, img):
    d.rectangle(P(S, 250, 470, 830, 1080), fill=(206, 186, 160)); d.rectangle(P(S, 250, 470, 830, 1080), outline=INK, width=6 * S)
    for i in range(7):
        for j in range(5):
            x, y = 285 + i * 78, 540 + j * 100
            d.rectangle(P(S, x, y, x + 60, y + 70), outline=DARK, width=3 * S)
    d = sun(d, S, img, 285 + 3 * 78 + 30, 540 + 3 * 100 + 35, 30, rays=False)
    greek(d, S, 540, 1120, 'ΗΛΙΟΣ ΑΝΙΚΗΤΟΣ', 46)
def ill_solsticio(d, S, img):
    d.line(P(S, 100, 1100, 980, 1100), fill=INK, width=8 * S)
    for k, h in enumerate((560, 420, 300)):
        col = GOLD if k == 2 else (150, 110, 90)
        d.arc(P(S, 140, 1100 - h, 940, 1100 + h), 180, 360, fill=col, width=5 * S)
    d = sun(d, S, img, 540, 800, 50, rays=False); figure(d, S, 540, 1100, 120)
    greek(d, S, 540, 1150 - 0, '', 1); greek(d, S, 860, 420, 'ΤΡΟΠΑΙ', 50)
def ill_medidas(d, S, img):
    d = sun(d, S, img, 540, 720, 100)
    for x in (300, 780):
        d.line(P(S, x, 500, x, 950), fill=INK, width=6 * S)
        for y in range(500, 951, 50): d.line(P(S, x - 20, y, x + 20, y), fill=INK, width=4 * S)
    greek(d, S, 540, 1060, 'ΜΕΤΡΑ', 58)
def ill_tiempo(d, S, img):
    d.ellipse(P(S, 220, 480, 860, 1100), outline=INK, width=6 * S)
    for k in range(12):
        a = math.radians(k * 30); d.line(P(S, 540 + 300 * math.cos(a), 790 + 300 * math.sin(a), 540 + 330 * math.cos(a), 790 + 330 * math.sin(a)), fill=INK, width=6 * S)
    d = sun(d, S, img, 540 + 318 * math.cos(-0.9), 790 + 318 * math.sin(-0.9), 40, rays=False)
    greek(d, S, 540, 760, 'ΑΙΩΝ', 64); greek(d, S, 540, 840, 'ΧΡΟΝΟΣ', 40, (120, 74, 50))
def ill_juliano(d, S, img):
    d = sun(d, S, img, 760, 560, 90)
    robe(d, S, 400, 1160, 420, crown_=True)
    d.line(P(S, 430, 860, 560, 720), fill=INK, width=18 * S); d.line(P(S, 370, 860, 290, 720), fill=INK, width=18 * S)
    greek(d, S, 760, 1060, 'ΒΑΣΙΛΕΥΣ ΗΛΙΟΣ', 44)

# N·06 hijos de dioses
def ill_madre_estrella(d, S, img):
    floor(d, S, 1210); robe(d, S, 540, 1210, 420)
    d.ellipse(P(S, 560, 900, 640, 960), fill=CREAM)
def ill_apologia(d, S, img):
    robe(d, S, 300, 1160, 380); robe(d, S, 700, 1160, 360, col=(120, 74, 50)); robe(d, S, 840, 1160, 330, col=(120, 74, 50))
    d.rectangle(P(S, 360, 820, 470, 900), fill=CREAM); greek(d, S, 540, 560, 'ΑΠΟΛΟΓΙΑ', 56)
def ill_danae(d, S, img):
    rr = random.Random(2)
    for _ in range(80):
        x = rr.uniform(300, 780); y = rr.uniform(330, 900); d.ellipse(P(S, x - 5, y - 5, x + 5, y + 5), fill=GOLD)
    glow(img, 540, 700, 220, GOLD, S, 0.35); d = ImageDraw.Draw(img)
    robe(d, S, 540, 1160, 380); greek(d, S, 540, 1110 - 0, '', 1); greek(d, S, 200, 1060, 'ΔΑΝΑΗ', 48)
def ill_heracles(d, S, img):
    figure(d, S, 480, 1160, 430)
    d.polygon(P(S, 560, 900, 600, 880, 760, 1150, 700, 1160), fill=INK)
    d = sun(d, S, img, 800, 520, 60, rays=True); greek(d, S, 260, 560, 'ΗΡΑΚΛΗΣ', 50)
def ill_edades(d, S, img):
    labs = ['ΧΡΥΣΟΥΝ', 'ΑΡΓΥΡΟΥΝ', 'ΧΑΛΚΕΟΝ', 'ΗΡΩΕΣ', 'ΣΙΔΗΡΕΟΝ']
    for k, lab in enumerate(labs):
        y = 470 + k * 135; col = GOLD if lab == 'ΗΡΩΕΣ' else (196, 170, 140)
        d.rectangle(P(S, 220 + k * 40, y, 860 - k * 40, y + 105), fill=col)
        greek(d, S, 540, y + 55, lab, 42)
def ill_heroe_eros(d, S, img):
    greek(d, S, 540, 640, 'ΗΡΩΣ', 110); greek(d, S, 540, 900, 'ΕΡΩΣ', 110, (150, 82, 48))
    d.line(P(S, 540, 710, 540, 820), fill=GOLD, width=8 * S)
    d.polygon(P(S, 515, 800, 565, 800, 540, 835), fill=GOLD)
def ill_apolo(d, S, img):
    d = sun(d, S, img, 540, 560, 80); robe(d, S, 540, 1160, 420)
    greek(d, S, 540, 1100 - 0, '', 1); greek(d, S, 840, 1060, 'ΑΠΟΛΛΩΝ', 44)

# N·07 inocentes
def ill_trono_vacio(d, S, img):
    floor(d, S, 1240); throne(d, S, 540, 1240); crown(d, S, 540, 1020, 110)
    glow(img, 540, 1020, 90, GOLD, S, 0.4)
def ill_arquelao(d, S, img):
    throne(d, S, 540, 1160); robe(d, S, 540, 1100, 380, crown_=True); greek(d, S, 540, 520, 'ΑΡΧΕΛΑΟΣ', 54)
def ill_feliz(d, S, img):
    robe(d, S, 300, 1160, 360); d.line(P(S, 340, 880, 520, 820), fill=INK, width=14 * S)
    robe(d, S, 760, 1160, 380, crown_=True); greek(d, S, 540, 540, 'ΕΥΔΑΙΜΩΝ;', 54)
def ill_peor(d, S, img):
    scales(d, S, 540, 620, -0.28, INK, 'ΑΔΙΚΕΙΝ', 'ΑΔΙΚΕΙΣΘΑΙ')
def ill_farao(d, S, img):
    d.polygon(P(S, 560, 1160, 940, 1160, 750, 760), fill=(170, 120, 80)); robe(d, S, 330, 1160, 400, crown_=True)
    for k in range(4): d.line(P(S, 80 + k * 260, 1130, 200 + k * 260, 1130), fill=(80, 110, 140), width=6 * S)
    greek(d, S, 540, 520, 'ΦΑΡΑΩ', 56)
def ill_ciego(d, S, img):
    eye(d, S, 540, 760, 460); d.line(P(S, 300, 760, 780, 760), fill=INK, width=14 * S)
    d.rectangle(P(S, 300, 660, 780, 758), fill=(236, 222, 202)); d.line(P(S, 310, 760, 770, 760), fill=INK, width=12 * S)
    greek(d, S, 540, 1000, 'ΝΗΠΙΟΣ', 60)
def ill_drama(d, S, img):
    d.rectangle(P(S, 180, 440, 900, 1140), fill=INK)
    d.rectangle(P(S, 220, 500, 860, 1100), fill=(196, 150, 110))
    for x0, x1 in ((220, 360), (720, 860)): d.polygon(P(S, x0, 500, x1, 500, (x0 + x1) / 2 + (30 if x0 < 500 else -30), 1100), fill=(120, 40, 40))
    for x in (440, 640): figure(d, S, x, 1100, 220)
    greek(d, S, 540, 400, 'ΔΡΑΜΑ', 52)

# N·08 estrella
def ill_estrellas_letras(d, S, img):
    rr = random.Random(11)
    for ch, (x, y) in zip('ΑΣΤΗΡ', ((280, 760), (420, 700), (540, 780), (660, 700), (800, 760))):
        greek(d, S, x, y, ch, 70, GOLD)
    for _ in range(40):
        x, y = rr.uniform(160, 920), rr.uniform(640, 1280); d.ellipse(P(S, x, y, x + 4, y + 4), fill=(230, 220, 200))
def ill_letras(d, S, img):
    d.rectangle(P(S, 0, 300, W, 1160), fill=(44, 52, 86))
    pts = [(260, 520), (420, 640), (560, 560), (700, 700), (840, 600)]
    d.line([(a * S, b * S) for a, b in pts], fill=(200, 190, 170), width=3 * S)
    for x, y in pts: d = gstar(img, S, x, y, 20, 0.5)
    greek(d, S, 540, 900, 'ΓΡΑΜΜΑΤΑ', 60, CREAM)
def ill_senal(d, S, img):
    for cx, r in ((470, 110), (600, 130), (720, 100)): d.ellipse(P(S, cx - r, 700 - r * 0.7, cx + r, 700 + r * 0.7), fill=(120, 110, 110))
    d = gstar(img, S, 280, 480, 40)
    greek(d, S, 600, 980, 'ΣΗΜΕΙΟΝ', 58)
def ill_piedra(d, S, img):
    glow(img, 540, 760, 260, GOLD, S, 0.7); d = ImageDraw.Draw(img)
    d.polygon(P(S, 420, 640, 640, 610, 720, 760, 650, 900, 450, 920, 380, 790), fill=(70, 46, 40))
    figure(d, S, 200, 1160, 300); greek(d, S, 540, 1050, 'ΛΙΘΟΣ ΔΙΑΠΥΡΟΣ', 46)
def ill_alma_estrella(d, S, img):
    d = gstar(img, S, 760, 470, 48); figure(d, S, 380, 1160, 380)
    for k in range(10):
        t0 = k / 10; t1 = t0 + 0.05
        d.line(P(S, 380 + (760 - 380) * t0, 790 + (470 - 790) * t0, 380 + (760 - 380) * t1, 790 + (470 - 790) * t1), fill=GOLD, width=5 * S)
    greek(d, S, 760, 1060, 'ΑΣΤΗΡ', 54)
def ill_ia(d, S, img):
    rr = random.Random(5)
    for i in range(5):
        for j in range(5):
            x, y = 200 + i * 140, 400 + j * 140
            d.rectangle(P(S, x, y, x + 120, y + 120), fill=(44, 52, 86))
            star5(d, S, x + 60 + rr.uniform(-25, 25), y + 60 + rr.uniform(-25, 25), 16, (230, 220, 200))
    d.rectangle(P(S, 200 + 2 * 140 - 6, 400 + 2 * 140 - 6, 200 + 2 * 140 + 126, 400 + 2 * 140 + 126), outline=GOLD, width=6 * S)
def ill_pastores_magos(d, S, img):
    floor(d, S, 1240); d = gstar(img, S, 540, 760, 50, 0.7)
    robe(d, S, 230, 1240, 270, staff=True); robe(d, S, 360, 1240, 240, staff=True)
    for x in (650, 760, 870): robe(d, S, x, 1240, 300, crown_=True)

# N·09 Reyes
def ill_magos_altar(d, S, img):
    floor(d, S, 1240); altar(d, S, 760, 1240); d = fire(d, S, img, 760, 1035, 0.8)
    for x in (260, 390, 520): robe(d, S, x, 1240, 320, hat=True)
def ill_seneca(d, S, img):
    column(d, S, 330, 560, 1160); column(d, S, 750, 560, 1160)
    d.rectangle(P(S, 250, 520, 830, 560), fill=INK)
    altar(d, S, 540, 1160); d = fire(d, S, img, 540, 955, 0.8); greek(d, S, 540, 470, 'ΠΛΑΤΩΝ', 48)
def ill_persia(d, S, img):
    d = fire(d, S, img, 540, 900, 1.3); altar(d, S, 540, 1160)
    for x in (230, 850): robe(d, S, x, 1160, 380, hat=True)
    greek(d, S, 540, 520, 'ΜΑΓΟΙ', 58)
def ill_principe(d, S, img):
    robe(d, S, 340, 1160, 420, hat=True); robe(d, S, 680, 1160, 250, crown_=True)
    d = fire(d, S, img, 860, 1160, 0.7); greek(d, S, 540, 540, 'ΖΩΡΟΑΣΤΡΟΥ ΜΑΓΕΙΑ', 44)
def ill_pitagoras(d, S, img):
    robe(d, S, 320, 1160, 400, hat=True); robe(d, S, 700, 1160, 380)
    d.polygon(P(S, 540, 600, 640, 780, 440, 780), outline=GOLD, width=6 * S)
    greek(d, S, 540, 520, 'ΠΥΘΑΓΟΡΑΣ', 52)
def ill_ejercito(d, S, img):
    d = sun(d, S, img, 860, 560, 70)
    for k, x in enumerate((160, 280, 400, 520)):
        figure(d, S, x, 1160, 300); d.line(P(S, x + 40, 1160, x + 40, 760), fill=INK, width=6 * S)
        d.polygon(P(S, x + 30, 770, x + 50, 770, x + 40, 730), fill=INK)
    greek(d, S, 760, 1060, 'ΠΕΡΣΙΣ', 54)

def ill_xtree(d, S, img):
    floor(d, S, 1240); d = xtree(d, S, img, 540, 700, 540, 440); gift(d, S, 300, 1240, 120, 90); gift(d, S, 780, 1240, 140, 100)
def ill_madre_nino(d, S, img):
    floor(d, S, 1240); d = gstar(img, S, 760, 760, 34)
    robe(d, S, 480, 1240, 420); d.ellipse(P(S, 500, 940, 590, 1000), fill=CREAM)
def ill_estrella_belen(d, S, img):
    floor(d, S, 1240, (60, 40, 40)); d = gstar(img, S, 540, 820, 90, 0.8)
    for k in range(5): d.line(P(S, 540, 900, 540 + (k - 2) * 120, 1240), fill=(214, 178, 106, 120), width=3 * S)
    d.polygon(P(S, 380, 1240, 380, 1150, 440, 1110, 500, 1150, 500, 1240), fill=INK)
def ill_reyes_camino(d, S, img):
    floor(d, S, 1240); d = gstar(img, S, 760, 760, 44, 0.7)
    for x, h in ((260, 330), (400, 310), (540, 320)): robe(d, S, x, 1240, h, crown_=True)


# ---------- serie C· (dic-2026) ----------
def hill(d, S, y=1160, col=(70, 40, 28)):
    d.chord(P(S, 60, y - 160, 1020, y + 160), 180, 360, fill=col); d.rectangle(P(S, 0, y, W, 1332), fill=col)
def stake(d, S, cx, base, h=520, col=INK, cross=True):
    d.rectangle(P(S, cx - 16, base - h, cx + 16, base), fill=col)
    if cross: d.rectangle(P(S, cx - 150, base - h + 90, cx + 150, base - h + 122), fill=col)
def ill_cruz_arco(d, S, img):
    glow(img, 540, 820, 300, GOLD, S, 0.55); d = ImageDraw.Draw(img)
    hill(d, S, 1180); stake(d, S, 540, 1100, 470)
def ill_glaucon(d, S, img):
    robe(d, S, 330, 1160, 400); robe(d, S, 720, 1160, 380, col=(120, 74, 50))
    d.line(P(S, 380, 880, 520, 800), fill=INK, width=14 * S); greek(d, S, 540, 540, 'ΠΟΛΙΤΕΙΑ', 56)
def ill_justo_injusto(d, S, img):
    glow(img, 540, 900, 160, GOLD, S, 0.5); d = ImageDraw.Draw(img)
    robe(d, S, 540, 1160, 400, col=CREAM)
    for x in (170, 290, 790, 910):
        robe(d, S, x, 1160, 330); d.line(P(S, x + (60 if x < 540 else -60), 900, x + (170 if x < 540 else -170), 860), fill=INK, width=12 * S)
    greek(d, S, 540, 520, 'ΔΙΚΑΙΟΣ', 58)
def ill_cadenas(d, S, img):
    robe(d, S, 540, 1160, 420)
    for k in range(7):
        x = 360 + k * 52; d.ellipse(P(S, x, 900, x + 60, 940), outline=CREAM, width=8 * S)
    greek(d, S, 540, 520, 'ΜΑΣΤΙΓΩΣΕΤΑΙ', 50)
def ill_madero(d, S, img):
    hill(d, S, 1170); stake(d, S, 540, 1110, 560)
    greek(d, S, 540, 470, 'ΞΥΛΟΝ', 58)
def ill_clemente(d, S, img):
    robe(d, S, 360, 1160, 420, hat=True)
    d.rectangle(P(S, 560, 760, 860, 960), fill=CREAM); d.rectangle(P(S, 560, 760, 860, 960), outline=INK, width=6 * S)
    for k in range(5): d.line(P(S, 590, 795 + k * 34, 830, 795 + k * 34), fill=DARK, width=4 * S)
    greek(d, S, 540, 520, 'ΚΛΗΜΗΣ', 56)
def ill_socrates_copa(d, S, img):
    robe(d, S, 540, 1160, 420)
    d.polygon(P(S, 620, 820, 700, 820, 680, 880, 640, 880), fill=GOLD); d.rectangle(P(S, 656, 880, 664, 930), fill=GOLD)
    greek(d, S, 540, 520, 'ΣΩΚΡΑΤΗΣ', 56)
# C·22 purgatorio
def ill_lago_arco(d, S, img):
    d.ellipse(P(S, 160, 940, 920, 1180), fill=(60, 86, 116))
    for x, y in ((330, 1040), (480, 1080), (620, 1030), (760, 1090)): glow(img, x, y, 40, (220, 235, 250), S, 0.7)
    d = ImageDraw.Draw(img)
    for x in (330, 480, 620, 760): figure(d, S, x, 1060 if x != 480 else 1100, 120, CREAM)
def ill_lago_almas(d, S, img):
    d.rectangle(P(S, 0, 300, W, 1160), fill=(40, 46, 70))
    d.ellipse(P(S, 140, 880, 940, 1120), fill=(70, 100, 130))
    for x, y in ((330, 960), (480, 1000), (620, 950), (760, 1010)):
        glow(img, x, y, 40, (200, 220, 240), S, 0.6)
    d = ImageDraw.Draw(img); greek(d, S, 540, 520, 'ΑΧΕΡΟΥΣΙΑΣ', 54, CREAM)
def ill_juez_tres(d, S, img):
    throne(d, S, 540, 1160); robe(d, S, 540, 1100, 360)
    for x, col in ((200, CREAM), (880, (60, 36, 26))): figure(d, S, x, 1160, 260, col)
    figure(d, S, 360, 1160, 230, (150, 110, 90)); figure(d, S, 720, 1160, 230, (150, 110, 90))
    greek(d, S, 540, 520, 'ΚΡΙΣΙΣ', 58)
def ill_morada_pura(d, S, img):
    glow(img, 540, 560, 240, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    column(d, S, 380, 520, 820); column(d, S, 700, 520, 820); d.rectangle(P(S, 320, 490, 760, 520), fill=INK)
    figure(d, S, 540, 1160, 240, CREAM); greek(d, S, 540, 870, 'ΚΑΘΑΡΑ ΟΙΚΗΣΙΣ', 44)
def ill_tartaro(d, S, img):
    d.polygon(P(S, 200, 600, 880, 600, 640, 1160, 440, 1160), fill=(30, 18, 14))
    fire(d, S, img, 540, 1150, 0.9); d = ImageDraw.Draw(img)
    greek(d, S, 540, 520, 'ΤΑΡΤΑΡΟΣ', 58)
def ill_concilio(d, S, img):
    for x in (200, 330, 460, 620, 750, 880): robe(d, S, x, 1160, 300, hat=True)
    d.rectangle(P(S, 400, 520, 680, 700), fill=CREAM); greek(d, S, 540, 610, 'ΔΟΓΜΑ', 52)
def ill_cura(d, S, img):
    scales(d, S, 540, 620, 0.25, INK, 'ΤΙΜΩΡΙΑ', 'ΙΑΣΙΣ')

# C·23 Agustín parte 3
def ill_agustin_libro(d, S, img):
    glow(img, 700, 760, 200, GOLD, S, 0.5); d = ImageDraw.Draw(img)
    robe(d, S, 360, 1160, 420, hat=True)
    d.polygon(P(S, 560, 900, 700, 860, 840, 900, 840, 1000, 700, 960, 560, 1000), fill=CREAM)
    d.line(P(S, 700, 860, 700, 960), fill=INK, width=4 * S)
def ill_logos_luz(d, S, img):
    d = sun(d, S, img, 540, 720, 110); greek(d, S, 540, 1020, 'ΛΟΓΟΣ', 72)
def ill_falta_frase(d, S, img):
    d.rectangle(P(S, 220, 480, 860, 1100), fill=(236, 222, 202)); d.rectangle(P(S, 220, 480, 860, 1100), outline=INK, width=6 * S)
    for k in range(9):
        y = 540 + k * 60
        if k == 5: d.rectangle(P(S, 270, y - 18, 810, y + 18), outline=GOLD, width=5 * S)
        else: d.line(P(S, 270, y, 810, y), fill=DARK, width=5 * S)
    greek(d, S, 540, 1040, 'Ο ΛΟΓΟΣ ΣΑΡΞ', 46, INK)
def ill_cruz_simple(d, S, img):
    floor(d, S, 1200); stake(d, S, 540, 1200, 560)
def ill_alma_sube(d, S, img):
    glow(img, 540, 450, 160, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    figure(d, S, 540, 1160, 300)
    for k in range(4): figure(d, S, 540, 820 - k * 90, 110 - k * 15, (236, 222, 202, 200 - k * 40))
def ill_sube_baja(d, S, img):
    d.line(P(S, 380, 1100, 380, 560), fill=CREAM, width=10 * S); d.polygon(P(S, 350, 580, 410, 580, 380, 520), fill=CREAM)
    d.line(P(S, 700, 520, 700, 1060), fill=GOLD, width=10 * S); d.polygon(P(S, 670, 1040, 730, 1040, 700, 1100), fill=GOLD)
    greek(d, S, 380, 1160, 'ΑΝΟΔΟΣ', 44, CREAM); greek(d, S, 700, 470, 'ΚΑΘΟΔΟΣ', 44, GOLD)
# C·24 daimon
def ill_daimon_arco(d, S, img):
    floor(d, S, 1240); figure(d, S, 460, 1240, 380)
    glow(img, 680, 820, 110, (240, 230, 210), S, 0.8); d = ImageDraw.Draw(img)
    d.ellipse(P(S, 650, 790, 710, 850), fill=CREAM)
def ill_voz_freno(d, S, img):
    robe(d, S, 420, 1160, 420)
    for k in range(3): d.arc(P(S, 560 + k * 50, 700 - k * 40, 680 + k * 70, 860 + k * 40), -60, 60, fill=CREAM, width=8 * S)
    d.rectangle(P(S, 780, 1000, 900, 1040), fill=(120, 40, 40)); greek(d, S, 540, 520, 'ΔΑΙΜΟΝΙΟΝ', 54)
def ill_eleccion(d, S, img):
    for k, x in enumerate((240, 420, 600, 780)):
        figure(d, S, x, 1160, 260, INK)
        glow(img, x + 40, 840, 40, GOLD, S, 0.6)
    d = ImageDraw.Draw(img); robe(d, S, 540, 700, 180, col=(120, 74, 50)); greek(d, S, 540, 470, 'ΛΑΧΕΣΙΣ', 54)
def ill_guia_juez(d, S, img):
    throne(d, S, 780, 1160); robe(d, S, 780, 1100, 340)
    figure(d, S, 360, 1160, 260, CREAM); glow(img, 470, 900, 50, (240, 230, 210), S, 0.8)
    d = ImageDraw.Draw(img); d.ellipse(P(S, 450, 880, 490, 920), fill=CREAM)
def ill_ninos_angel(d, S, img):
    floor(d, S, 1200)
    for x in (380, 520, 660): figure(d, S, x, 1200, 200)
    glow(img, 540, 620, 140, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    d.polygon(P(S, 540, 560, 420, 700, 540, 660, 660, 700), fill=CREAM)
def ill_dos_nombres(d, S, img):
    greek(d, S, 540, 680, 'ΔΑΙΜΩΝ', 100); greek(d, S, 540, 920, 'ΑΓΓΕΛΟΣ', 100, (150, 82, 48))
    d.line(P(S, 540, 740, 540, 840), fill=GOLD, width=8 * S); d.polygon(P(S, 515, 825, 565, 825, 540, 860), fill=GOLD)

# C·25 asemejarse a Dios
def ill_monte_sermon(d, S, img):
    glow(img, 540, 760, 260, GOLD, S, 0.5); d = ImageDraw.Draw(img)
    hill(d, S, 1120); robe(d, S, 540, 1000, 330, col=CREAM)
    for x in (230, 340, 740, 850): robe(d, S, x, 1220, 220)
def ill_huir_mundo(d, S, img):
    glow(img, 540, 520, 200, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    floor(d, S, 1200); figure(d, S, 540, 1200, 300)
    for k in range(4): d.line(P(S, 540, 860 - k * 70, 540, 820 - k * 70), fill=CREAM, width=8 * S)
    greek(d, S, 540, 470, 'ΦΥΓΗ', 64)
def ill_semejanza(d, S, img):
    glow(img, 720, 860, 200, GOLD, S, 0.7); d = ImageDraw.Draw(img)
    figure(d, S, 360, 1160, 320); figure(d, S, 720, 1160, 320, GOLD)
    greek(d, S, 540, 520, 'ΟΜΟΙΩΣΙΣ ΘΕΩ', 52)
def ill_theosis(d, S, img):
    glow(img, 540, 620, 180, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    for x in (300, 540, 780): robe(d, S, x, 1160, 340, hat=True)
    greek(d, S, 540, 520, 'ΘΕΩΣΙΣ', 64)
def ill_atanasio(d, S, img):
    d.line(P(S, 540, 520, 540, 760), fill=GOLD, width=10 * S); d.polygon(P(S, 510, 740, 570, 740, 540, 790), fill=GOLD)
    d.line(P(S, 540, 1000, 540, 820), fill=CREAM, width=10 * S); d.polygon(P(S, 510, 840, 570, 840, 540, 790), fill=CREAM)
    figure(d, S, 540, 1160, 150); greek(d, S, 540, 470, 'ΘΕΟΣ', 52, GOLD); greek(d, S, 540, 1210, 'ΑΝΘΡΩΠΟΣ', 44, CREAM)
# C·26 cuerpo de muerte
def ill_alma_carcel(d, S, img):
    glow(img, 540, 880, 150, (240, 230, 210), S, 0.8); d = ImageDraw.Draw(img)
    floor(d, S, 1240); figure(d, S, 540, 1240, 300, CREAM)
    for x in range(300, 800, 80): d.rectangle(P(S, x, 560, x + 18, 1240), fill=INK)
    d.rectangle(P(S, 290, 540, 800, 570), fill=INK)
def ill_soma_sema(d, S, img):
    greek(d, S, 540, 660, 'ΣΩΜΑ', 120); greek(d, S, 540, 960, 'ΣΗΜΑ', 120, (150, 82, 48))
    d.text((540 * S, 810 * S), '=', font=font(90 * S), fill=GOLD, anchor='mm')
def ill_alma_suelta(d, S, img):
    glow(img, 600, 600, 120, (240, 230, 210), S, 0.8); d = ImageDraw.Draw(img)
    robe(d, S, 460, 1160, 400); figure(d, S, 620, 720, 150, CREAM)
    greek(d, S, 540, 470, 'ΦΑΙΔΩΝ', 56)
def ill_barro_aliento(d, S, img):
    d.ellipse(P(S, 300, 1060, 780, 1180), fill=(110, 62, 40)); figure(d, S, 540, 1110, 340, (110, 62, 40))
    for k in range(3): d.arc(P(S, 600 + k * 30, 640 - k * 30, 800 + k * 60, 760 + k * 30), 160, 250, fill=CREAM, width=8 * S)
def ill_pablo_griego(d, S, img):
    robe(d, S, 400, 1160, 420, staff=True)
    d.rectangle(P(S, 600, 760, 860, 980), fill=CREAM); d.rectangle(P(S, 600, 760, 860, 980), outline=INK, width=6 * S)
    for k in range(5): d.line(P(S, 630, 800 + k * 36, 830, 800 + k * 36), fill=DARK, width=4 * S)
    greek(d, S, 540, 520, 'ΠΑΥΛΟΣ', 58)
# C·27 Juicio Final
def ill_juicio_arco(d, S, img):
    glow(img, 540, 800, 220, GOLD, S, 0.5); d = ImageDraw.Draw(img)
    throne(d, S, 540, 1160); robe(d, S, 540, 1100, 360)
    figure(d, S, 300, 1220, 220, CREAM); figure(d, S, 780, 1220, 220, CREAM)
def ill_juzgados_vestidos(d, S, img):
    throne(d, S, 780, 1160); robe(d, S, 780, 1100, 340)
    robe(d, S, 330, 1160, 400, col=(150, 82, 48), crown_=True)
    greek(d, S, 540, 470, 'ΖΩΝΤΕΣ', 56)
def ill_jueces_engano(d, S, img):
    eye(d, S, 540, 600, 300)
    robe(d, S, 340, 1160, 320, col=GOLD); robe(d, S, 540, 1160, 320, col=(150, 82, 48)); robe(d, S, 740, 1160, 320, col=(120, 74, 50))
def ill_zeus_reglas(d, S, img):
    glow(img, 540, 620, 200, GOLD, S, 0.5); d = ImageDraw.Draw(img)
    robe(d, S, 540, 1160, 440, crown_=True)
    d.polygon(P(S, 700, 560, 650, 700, 690, 700, 640, 840, 760, 660, 715, 660, 750, 560), fill=GOLD)
    greek(d, S, 540, 470, 'ΖΕΥΣ', 58)
def ill_alma_cicatrices(d, S, img):
    glow(img, 540, 860, 200, (240, 230, 210), S, 0.7); d = ImageDraw.Draw(img)
    figure(d, S, 540, 1160, 400, CREAM)
    for (x0, y0, x1, y1) in ((500, 900, 580, 860), (480, 1000, 560, 1050), (520, 1080, 600, 1040)): d.line(P(S, x0, y0, x1, y1), fill=(150, 40, 40), width=7 * S)
    greek(d, S, 540, 520, 'ΨΥΧΗ ΓΥΜΝΗ', 52)
def ill_trono_apocalipsis(d, S, img):
    glow(img, 540, 640, 240, GOLD, S, 0.7); d = ImageDraw.Draw(img)
    throne(d, S, 540, 960, GOLD)
    for x, h in ((200, 220), (320, 160), (440, 220), (640, 160), (760, 220), (880, 160)): figure(d, S, x, 1200, h)
# C·28 por qué creó Dios
def ill_demiurgo(d, S, img):
    glow(img, 540, 860, 200, GOLD, S, 0.7); d = ImageDraw.Draw(img)
    d.ellipse(P(S, 420, 760, 660, 1000), fill=(60, 86, 116)); d.ellipse(P(S, 420, 760, 660, 1000), outline=GOLD, width=6 * S)
    for k in (-1, 1): d.line(P(S, 540 + k * 220, 1150, 540 + k * 130, 960), fill=CREAM, width=20 * S)
def ill_genesis(d, S, img):
    d = sun(d, S, img, 540, 640, 80)
    d.rectangle(P(S, 0, 900, W, 1332), fill=(60, 86, 116)); d.ellipse(P(S, 300, 860, 780, 960), fill=(110, 62, 40))
def ill_timeo_bueno(d, S, img):
    d = sun(d, S, img, 540, 680, 110); greek(d, S, 540, 950, 'ΑΓΑΘΟΣ', 66); greek(d, S, 540, 1040, 'ΑΦΘΟΝΟΣ', 52, INK)
def ill_semejante_mundo(d, S, img):
    glow(img, 540, 580, 140, GOLD, S, 0.7); d = ImageDraw.Draw(img)
    d.ellipse(P(S, 490, 530, 590, 630), fill=GOLD)
    for x, y, r in ((300, 900, 40), (450, 980, 30), (620, 960, 36), (780, 880, 44), (540, 1100, 28)):
        glow(img, x, y, r * 2, GOLD, S, 0.4); d = ImageDraw.Draw(img); d.ellipse(P(S, x - r, y - r, x + r, y + r), fill=(236, 200, 140))
    greek(d, S, 540, 470, 'ΕΙΚΩΝ', 56)
def ill_teologos(d, S, img):
    for x in (300, 540, 780): robe(d, S, x, 1160, 380, hat=True)
    d.rectangle(P(S, 420, 560, 660, 700), fill=CREAM); greek(d, S, 540, 630, 'ΑΓΑΘΟΤΗΣ', 40, INK)
def ill_desborda(d, S, img):
    d.polygon(P(S, 400, 620, 680, 620, 640, 860, 440, 860), fill=GOLD)
    for x in (430, 540, 650): d.line(P(S, x, 620, x + (x - 540) * 0.6, 1100), fill=(236, 200, 140), width=14 * S)
# C·29 más allá del ser
def ill_dios_mas_alla(d, S, img):
    glow(img, 540, 620, 260, (250, 240, 220), S, 0.9); d = ImageDraw.Draw(img)
    floor(d, S, 1220); figure(d, S, 540, 1220, 260)
def ill_dionisio(d, S, img):
    robe(d, S, 400, 1160, 420, hat=True); robe(d, S, 720, 1160, 300, col=(120, 74, 50), staff=True)
    greek(d, S, 540, 470, 'ΔΙΟΝΥΣΙΟΣ', 56)
def ill_bien_sol(d, S, img):
    d = sun(d, S, img, 540, 640, 110)
    greek(d, S, 540, 920, 'ΕΠΕΚΕΙΝΑ', 62); greek(d, S, 540, 1010, 'ΤΗΣ ΟΥΣΙΑΣ', 56)
def ill_uno(d, S, img):
    glow(img, 540, 720, 240, GOLD, S, 0.8); d = ImageDraw.Draw(img)
    d.ellipse(P(S, 470, 650, 610, 790), fill=(250, 236, 200)); greek(d, S, 540, 1040, 'ΤΟ ΕΝ', 80)
def ill_teologia_negativa(d, S, img):
    for k, w in enumerate(('ΟΥ', 'ΟΥ', 'ΟΥ')):
        greek(d, S, 540, 560 + k * 150, w, 90, (120, 74, 50))
        d.line(P(S, 440, 560 + k * 150, 640, 560 + k * 150), fill=GOLD, width=8 * S)
    greek(d, S, 540, 1040, 'ΑΠΟΦΑΣΙΣ', 56)
# C·30 Celso
def ill_celso(d, S, img):
    robe(d, S, 380, 1160, 420)
    d.line(P(S, 450, 880, 640, 760), fill=INK, width=14 * S); d.ellipse(P(S, 630, 740, 680, 790), fill=INK)
    figure(d, S, 780, 1160, 240, CREAM)
def ill_celso_escribe(d, S, img):
    robe(d, S, 360, 1160, 400)
    d.rectangle(P(S, 560, 760, 860, 960), fill=CREAM); d.rectangle(P(S, 560, 760, 860, 960), outline=INK, width=6 * S)
    for k in range(5): d.line(P(S, 590, 795 + k * 34, 830, 795 + k * 34), fill=DARK, width=4 * S)
    greek(d, S, 540, 520, 'ΑΛΗΘΗΣ ΛΟΓΟΣ', 52)
def ill_camello(d, S, img):
    d.ellipse(P(S, 640, 480, 700, 640), outline=GOLD, width=10 * S); d.rectangle(P(S, 664, 640, 676, 860), fill=GOLD)
    d.ellipse(P(S, 260, 900, 520, 1060), fill=INK); d.ellipse(P(S, 330, 860, 430, 960), fill=INK)
    d.rectangle(P(S, 500, 860, 540, 960), fill=INK); d.ellipse(P(S, 500, 830, 580, 880), fill=INK)
    for x in (290, 340, 440, 490): d.rectangle(P(S, x, 1040, x + 20, 1180), fill=INK)
def ill_origenes(d, S, img):
    glow(img, 540, 760, 180, GOLD, S, 0.5); d = ImageDraw.Draw(img)
    robe(d, S, 540, 1160, 430, hat=True)
    for k in range(4): d.rectangle(P(S, 180 + k * 40, 820, 210 + k * 40, 1160), fill=(120, 74, 50))
    greek(d, S, 540, 470, 'ΩΡΙΓΕΝΗΣ', 56)
def ill_pocos_todos(d, S, img):
    glow(img, 300, 820, 120, GOLD, S, 0.5); glow(img, 780, 820, 220, GOLD, S, 0.5); d = ImageDraw.Draw(img)
    for x in (260, 340): figure(d, S, x, 1160, 220)
    for x in (620, 700, 780, 860, 940, 660, 820): figure(d, S, x, 1160 if x not in (660, 820) else 1220, 200)
    d.line(P(S, 540, 560, 540, 1220), fill=DARK, width=6 * S)
# C·31 Trinidad
def ill_tres_luces(d, S, img):
    for x, y in ((540, 800), (420, 1010), (660, 1010)): glow(img, x, y, 110, GOLD, S, 0.7)
    d = ImageDraw.Draw(img)
    for x, y in ((540, 800), (420, 1010), (660, 1010)): d.ellipse(P(S, x - 45, y - 45, x + 45, y + 45), fill=(250, 236, 200))
def ill_plotino(d, S, img):
    robe(d, S, 540, 1160, 440)
    greek(d, S, 540, 470, 'ΠΛΩΤΙΝΟΣ', 58)
def ill_tres_principios(d, S, img):
    for y, r, lab in ((600, 70, 'ΤΟ ΕΝ'), (830, 55, 'ΝΟΥΣ'), (1030, 42, 'ΨΥΧΗ')):
        glow(img, 400, y, r * 2, GOLD, S, 0.6); d = ImageDraw.Draw(img)
        d.ellipse(P(S, 400 - r, y - r, 400 + r, y + r), fill=(250, 236, 200)); greek(d, S, 680, y, lab, 50)
    d.line(P(S, 400, 670, 400, 775), fill=GOLD, width=6 * S); d.line(P(S, 400, 885, 400, 988), fill=GOLD, width=6 * S)
def ill_escalera_menos(d, S, img):
    for k, (x, y, r) in enumerate(((300, 640, 80), (540, 820, 60), (780, 1000, 42))):
        glow(img, x, y, r * 2, GOLD, S, 0.7 - k * 0.2); d = ImageDraw.Draw(img)
        d.ellipse(P(S, x - r, y - r, x + r, y + r), fill=(250, 236, 200))
    d.line(P(S, 220, 1120, 860, 1120), fill=DARK, width=6 * S)
def ill_tres_iguales(d, S, img):
    for x in (300, 540, 780): glow(img, x, 820, 120, GOLD, S, 0.7)
    d = ImageDraw.Draw(img)
    for x in (300, 540, 780): d.ellipse(P(S, x - 60, 760, x + 60, 880), fill=(250, 236, 200))
    greek(d, S, 540, 1060, 'ΟΜΟΟΥΣΙΟΣ', 62)
def ill_molde_roto(d, S, img):
    d.polygon(P(S, 300, 640, 530, 640, 500, 1100, 300, 1100), fill=(120, 74, 50))
    d.polygon(P(S, 570, 660, 790, 640, 790, 1100, 600, 1110), fill=(120, 74, 50))
    glow(img, 545, 870, 90, GOLD, S, 0.8)

# C·33 tirso (Orfeo)
def tirso(d, S, x, top, base, col=INK, gold=False):
    d.line(P(S, x, top + 60, x, base), fill=col, width=12 * S)
    c = GOLD if gold else (90, 110, 60)
    d.ellipse(P(S, x - 34, top, x + 34, top + 90), fill=c)
    for k in range(3): d.ellipse(P(S, x - 26 + k * 6, top + 90 + k * 40, x + 6 + k * 6, top + 110 + k * 40), fill=(90, 110, 60))
def ill_tirso_arco(d, S, img):
    glow(img, 540, 760, 160, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    for x in (240, 340, 440, 640, 740, 840): tirso(d, S, x, 820, 1300, INK)
    tirso(d, S, 540, 700, 1300, INK, gold=True)
def ill_orfeo_lira(d, S, img):
    robe(d, S, 420, 1160, 420, hat=True)
    d.arc(P(S, 560, 700, 760, 980), 200, 340, fill=GOLD, width=12 * S)
    d.line(P(S, 580, 760, 600, 980), fill=GOLD, width=10 * S); d.line(P(S, 740, 760, 720, 980), fill=GOLD, width=10 * S)
    d.line(P(S, 590, 980, 730, 980), fill=GOLD, width=10 * S)
    for k in range(4): d.line(P(S, 620 + k * 26, 800, 620 + k * 26, 975), fill=CREAM, width=3 * S)
    greek(d, S, 540, 520, 'ΟΡΦΕΥΣ', 58)
def ill_tirso_muchos(d, S, img):
    glow(img, 760, 800, 150, GOLD, S, 0.55); d = ImageDraw.Draw(img)
    for x in (180, 290, 400, 510, 620, 870):
        figure(d, S, x, 1160, 240); tirso(d, S, x + 50, 760, 1150)
    figure(d, S, 750, 1160, 260, CREAM); tirso(d, S, 805, 700, 1150, CREAM, gold=True)
    greek(d, S, 540, 520, 'ΘΥΡΣΟΣ', 58)
def ill_fango_dioses(d, S, img):
    glow(img, 760, 620, 170, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    column(d, S, 640, 520, 820); column(d, S, 880, 520, 820); d.rectangle(P(S, 600, 490, 920, 520), fill=INK)
    figure(d, S, 760, 820, 220, CREAM)
    d.ellipse(P(S, 120, 1040, 520, 1200), fill=(70, 48, 30))
    figure(d, S, 260, 1130, 160, INK); figure(d, S, 380, 1140, 140, INK)
    greek(d, S, 320, 880, 'ΒΟΡΒΟΡΟΣ', 46)
def ill_banquete(d, S, img):
    d.rectangle(P(S, 160, 960, 920, 1000), fill=INK); d.rectangle(P(S, 190, 1000, 220, 1160), fill=INK); d.rectangle(P(S, 860, 1000, 890, 1160), fill=INK)
    for x in (230, 330, 430, 650, 750, 850): figure(d, S, x, 960, 200)
    glow(img, 540, 860, 90, GOLD, S, 0.7); d = ImageDraw.Draw(img); figure(d, S, 540, 960, 210, CREAM)
    greek(d, S, 540, 520, 'ΚΛΗΤΟΙ · ΕΚΛΕΚΤΟΙ', 46)
# P·48 5.040
def ill_ciudad_5040(d, S, img):
    cx, cy, R = 540, 960, 330
    glow(img, cx, cy, 120, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    d.ellipse(P(S, cx - R, cy - R, cx + R, cy + R), outline=INK, width=10 * S)
    for k in range(12):
        a = math.radians(k * 30); d.line(P(S, cx, cy, cx + R * math.cos(a), cy + R * math.sin(a)), fill=INK, width=5 * S)
    d.ellipse(P(S, cx - 70, cy - 70, cx + 70, cy + 70), fill=INK)
    for k in range(12):
        a = math.radians(k * 30 + 15)
        for r in (150, 210, 270): d.rectangle(P(S, cx + r * math.cos(a) - 9, cy + r * math.sin(a) - 9, cx + r * math.cos(a) + 9, cy + r * math.sin(a) + 9), fill=DARK)
def ill_leyes_libro(d, S, img):
    robe(d, S, 360, 1160, 400)
    d.rectangle(P(S, 560, 760, 860, 960), fill=CREAM); d.rectangle(P(S, 560, 760, 860, 960), outline=INK, width=6 * S)
    for k in range(5): d.line(P(S, 590, 795 + k * 34, 830, 795 + k * 34), fill=DARK, width=4 * S)
    greek(d, S, 540, 520, 'ΝΟΜΟΙ', 60)
def ill_divisores(d, S, img):
    d.text((540 * S, 560 * S), '5.040', font=font(150 * S, w='SemiBold'), fill=INK, anchor='mm')
    for k in range(10):
        x = 230 + (k % 5) * 155; y = 820 + (k // 5) * 190
        glow(img, x, y, 60, GOLD, S, 0.5); d = ImageDraw.Draw(img)
        d.ellipse(P(S, x - 62, y - 62, x + 62, y + 62), outline=INK, width=5 * S)
        d.text((x * S, y * S), str(k + 1), font=font(70 * S, w='SemiBold'), fill=INK, anchor='mm')
def ill_tribus(d, S, img):
    for k in range(12):
        x = 210 + (k % 4) * 220; y = 520 + (k // 4) * 190
        for j in range(3): figure(d, S, x - 50 + j * 50, y + 120, 110, INK if k != 5 else CREAM)
    d.text((540 * S, 1080 * S), '12 × 420', font=font(80 * S, w='SemiBold'), fill=INK, anchor='mm')
def ill_factorial(d, S, img):
    glow(img, 540, 900, 260, GOLD, S, 0.45); d = ImageDraw.Draw(img)
    d.text((540 * S, 760 * S), '1·2·3·4·5·6·7', font=font(96 * S, w='SemiBold'), fill=INK, anchor='mm')
    d.text((540 * S, 960 * S), '= 5.040', font=font(130 * S, w='SemiBold'), fill=CREAM, anchor='mm')

# C·34 indulgencias
def coin(d, S, cx, cy, r=34, col=GOLD):
    d.ellipse(P(S, cx - r, cy - r, cx + r, cy + r), fill=col); d.ellipse(P(S, cx - r * 0.62, cy - r * 0.62, cx + r * 0.62, cy + r * 0.62), outline=DARK, width=3 * S)
def scroll(d, S, cx, cy, w=200, h=60, col=CREAM):
    d.rectangle(P(S, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), fill=col)
    for s in (-1, 1): d.ellipse(P(S, cx + s * w / 2 - 18, cy - h / 2 - 6, cx + s * w / 2 + 18, cy + h / 2 + 6), fill=DARK)
def ill_indulgencia_arco(d, S, img):
    glow(img, 540, 900, 200, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    d.rectangle(P(S, 380, 1060, 700, 1300), fill=INK); d.rectangle(P(S, 360, 1020, 720, 1070), fill=INK)
    d.rectangle(P(S, 500, 1036, 580, 1052), fill=GOLD)
    for k, (x, y) in enumerate(((540, 940), (500, 820), (585, 720), (530, 610))): coin(d, S, x, y, 40 - k * 3)
def ill_puerta_ricos(d, S, img):
    for x in (560, 900): column(d, S, x, 520, 1160)
    d.polygon(P(S, 500, 520, 960, 520, 730, 400), fill=INK)
    glow(img, 730, 860, 130, GOLD, S, 0.55); d = ImageDraw.Draw(img)
    d.rectangle(P(S, 650, 700, 810, 1160), fill=(70, 44, 28)); d.ellipse(P(S, 780, 920, 796, 936), fill=GOLD)
    robe(d, S, 300, 1160, 380, staff=True); robe(d, S, 450, 1160, 360)
    greek(d, S, 300, 600, 'ΑΓΥΡΤΑΙ', 50)
def ill_libros_orfeo(d, S, img):
    glow(img, 540, 900, 220, GOLD, S, 0.45); d = ImageDraw.Draw(img)
    for k, (x, y) in enumerate(((440, 1180), (640, 1180), (540, 1110), (420, 1040), (660, 1040), (540, 970), (540, 1250))):
        scroll(d, S, x, y, 220, 56)
    greek(d, S, 540, 620, 'ΟΡΦΕΥΣ · ΜΟΥΣΑΙΟΣ', 52)
def ill_sacrificio_monedas(d, S, img):
    altar(d, S, 360, 1160); d = fire(d, S, img, 360, 950, 1.1)
    robe(d, S, 760, 1160, 380, CREAM)
    for k in range(5): coin(d, S, 620 - k * 30, 1130 - k * 20, 26)
    greek(d, S, 540, 560, 'ΚΑΘΑΡΜΟΙ', 56)
def ill_justo_sobra(d, S, img):
    glow(img, 310, 760, 110, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    scales(d, S, 540, 620, 0.25, INK, '', 'ΔΙΚΗ')
    for k in range(4): coin(d, S, 310, 780 - k * 22, 36)
def ill_lutero_tesis(d, S, img):
    d.rectangle(P(S, 560, 560, 900, 1160), fill=(70, 44, 28)); d.rectangle(P(S, 540, 540, 920, 570), fill=INK)
    glow(img, 730, 820, 120, GOLD, S, 0.45); d = ImageDraw.Draw(img)
    d.rectangle(P(S, 640, 680, 820, 940), fill=CREAM)
    for k in range(6): d.line(P(S, 660, 715 + k * 34, 800, 715 + k * 34), fill=DARK, width=4 * S)
    d.text((730 * S, 1010 * S), '95', font=font(80 * S, w='SemiBold'), fill=GOLD, anchor='mm')
    robe(d, S, 330, 1160, 400)
    greek(d, S, 330, 640, '1517', 58)

# C·35 Agustín: pocas palabras, la patria y el camino
def ill_pocas_palabras(d, S, img):
    glow(img, 540, 860, 230, GOLD, S, 0.4); d = ImageDraw.Draw(img)
    d.rectangle(P(S, 300, 640, 780, 1120), fill=CREAM)
    for s in (-1, 1): d.ellipse(P(S, 540 + s * 240 - 22, 620, 540 + s * 240 + 22, 1140), fill=DARK)
    for k in range(8):
        y = 700 + k * 52; d.line(P(S, 350, y, 730, y), fill=DARK, width=5 * S)
    for k in (2, 5):
        y = 700 + k * 52; d.rectangle(P(S, 460, y - 16, 640, y + 16), fill=GOLD)
    greek(d, S, 540, 540, 'PAUCIS MUTATIS VERBIS', 44)
def ill_cumbre_patria(d, S, img):
    glow(img, 820, 620, 170, GOLD, S, 0.7); d = ImageDraw.Draw(img)
    for k, x in enumerate((760, 820, 880)):
        d.rectangle(P(S, x - 22, 560 - k % 2 * 40, x + 22, 680), fill=CREAM)
    d.polygon(P(S, 100, 1160, 560, 760, 760, 1160), fill=INK)
    for x in (230, 300, 600, 660):
        d.polygon(P(S, x - 40, 1100, x + 40, 1100, x, 960), fill=(60, 80, 50))
    figure(d, S, 560, 770, 130, INK)
    greek(d, S, 820, 440, 'PATRIA', 46)
def ill_sin_camino(d, S, img):
    glow(img, 860, 640, 140, GOLD, S, 0.6); d = ImageDraw.Draw(img)
    d.polygon(P(S, 100, 1160, 100, 820, 420, 820, 460, 1160), fill=INK)
    d.polygon(P(S, 980, 1160, 980, 760, 660, 760, 620, 1160), fill=INK)
    figure(d, S, 300, 820, 140, CREAM)
    for k in range(5): d.line(P(S, 420 + k * 50, 900 + k * 30, 450 + k * 50, 900 + k * 30), fill=GOLD, width=5 * S)
    d.text((540 * S, 1060 * S), '?', font=font(140 * S, w='SemiBold'), fill=GOLD, anchor='mm')
    greek(d, S, 540, 560, 'ITER', 56)

# C·36 «El justo al que todos creen malo»: escenas que crecen con cada frase
WINE = (112, 34, 44); XI, XJ, BASE = 300, 780, 1160
def _arm(d, S, x0, y0, x1, y1, col=INK, w=14): d.line(P(S, x0, y0, x1, y1), fill=col, width=w * S)
def _chain(d, S, x0, x1, y, col=GOLD):
    n = int((x1 - x0) / 44)
    for k in range(n): d.ellipse(P(S, x0 + k * 44, y, x0 + k * 44 + 54, y + 34), outline=col, width=8 * S)
def _fans(d, S, xs):
    for x in xs:
        robe(d, S, x, BASE, 210); _arm(d, S, x - 20, 1010, x - 46, 930, w=10); _arm(d, S, x + 20, 1010, x + 46, 930, w=10)
def _injusto(d, S, img, n, x=540):
    # n: 1 solo, 2 admiradores, 3 anillo, 4 monedas, 5 corona, 6 ofrendas
    robe(d, S, x, BASE, 430)
    if n >= 2: _fans(d, S, (x - 190, x + 190))
    if n >= 3: d.ellipse(P(S, x - 26, 880, x + 26, 932), outline=GOLD, width=10 * S)
    if n >= 4:
        for k in range(4): coin(d, S, x - 66 + k * 44, 1136 - (k % 2) * 26, 26)
    if n >= 5: crown(d, S, x, 712, 116)
    if n >= 6:
        glow(img, x, 560, 130, GOLD, S, 0.6); d = ImageDraw.Draw(img)
        for k in (-1, 0, 1): d.line(P(S, x + k * 50, 640, x + k * 80, 520), fill=GOLD, width=8 * S)
        crown(d, S, x, 712, 116)
    return d
def _medio(d, S): 
    for y in range(480, 1150, 36): d.line(P(S, 540, y, 540, y + 16), fill=DARK, width=4 * S)
def ill_dos_arco(d, S, img):
    glow(img, 370, 960, 190, GOLD, S, 0.55); d = ImageDraw.Draw(img); floor(d, S, 1240)
    robe(d, S, 370, 1240, 380); crown(d, S, 370, 842, 110); robe(d, S, 710, 1240, 380, col=CREAM); _chain(d, S, 610, 800, 1040, INK)
def ill_dos_iguales(d, S, img):
    _medio(d, S); robe(d, S, XI, BASE, 430); robe(d, S, XJ, BASE, 430)
def _inj(n):
    def f(d, S, img):
        d = _injusto(d, S, img, n); 
        greek(d, S, 540, 430, 'ΑΔΙΚΟΣ', 62)
    return f
for _n in range(1, 7): globals()[f'ill_inj{_n}'] = _inj(_n)
def _justo(d, S, img, acusado):
    glow(img, 540, 900, 170, GOLD, S, 0.45); d = ImageDraw.Draw(img); robe(d, S, 540, BASE, 430, col=CREAM); greek(d, S, 540, 540, 'ΔΙΚΑΙΟΣ', 62)
    if acusado:
        for x, s in ((150, 1), (290, 1), (790, -1), (930, -1)): robe(d, S, x, BASE, 300); _arm(d, S, x + s * 30, 940, x + s * 130, 900, w=12)
def ill_justo1(d, S, img): _justo(d, S, img, False)
def ill_justo2(d, S, img): _justo(d, S, img, True)
def _pena(n):
    def f(d, S, img):
        d = ImageDraw.Draw(img); robe(d, S, 540, BASE, 520, col=CREAM)
        for k in range(4): d.line(P(S, 486 + k * 8, 850 + k * 62, 596 - k * 4, 820 + k * 62), fill=WINE, width=9 * S)
        if n >= 2: _chain(d, S, 392, 690, 1064, INK)
        if n >= 3: d.rectangle(P(S, 474, 676, 606, 712), fill=INK)
    return f
for _n in (1, 2, 3): globals()[f'ill_pena{_n}'] = _pena(_n)
def ill_madero36(d, S, img):
    glow(img, 540, 760, 250, GOLD, S, 0.45); d = ImageDraw.Draw(img); hill(d, S, 1170); stake(d, S, 540, 1110, 560)
def _elige(q):
    def f(d, S, img):
        robe(d, S, XI - 20, BASE, 430); crown(d, S, XI - 20, 712, 116)
        for k in range(4): coin(d, S, XI - 86 + k * 44, 1136 - (k % 2) * 26, 26)
        robe(d, S, XJ + 20, BASE, 430, col=CREAM); _chain(d, S, XJ - 80, XJ + 130, 960, INK)
        if q: d.text((540 * S, 860 * S), '?', font=font(300 * S, w='SemiBold'), fill=GOLD, anchor='mm')
        else: _medio(d, S)
    return f
ill_elige1, ill_elige2 = _elige(False), _elige(True)
def ill_todos_primero(d, S, img):
    robe(d, S, 200, BASE, 430); crown(d, S, 200, 712, 116)
    for k, x in enumerate((420, 530, 640, 750)): robe(d, S, x, BASE, 270); _arm(d, S, x - 24, 960, x - 86, 930, w=11)
    robe(d, S, 950, BASE, 430, col=CREAM)
def ill_mascara(d, S, img):
    robe(d, S, 430, BASE, 540); _arm(d, S, 480, 830, 640, 740, w=18)
    glow(img, 690, 690, 130, GOLD, S, 0.5); d = ImageDraw.Draw(img)
    d.polygon([(a * S, b * S) for a, b in [(612, 600), (768, 600), (762, 710), (690, 800), (618, 710)]], fill=CREAM)
    for x in (654, 726): d.ellipse(P(S, x - 18, 650, x + 18, 672), fill=INK)
    d.arc(P(S, 648, 680, 732, 752), 20, 160, fill=INK, width=8 * S); greek(d, S, 690, 490, 'ΔΟΚΕΙΝ', 56)
def ill_platon_libro(d, S, img):
    robe(d, S, 230, BASE, 460); d.polygon(P(S, 196, 790, 264, 790, 230, 880), fill=CREAM)
    _arm(d, S, 270, 880, 390, 860)
    d.rectangle(P(S, 390, 760, 960, 960), fill=CREAM)
    for x in (390, 960): d.ellipse(P(S, x - 26, 744, x + 26, 976), fill=DARK)
    for r in range(4):
        for c in range(5): d.line(P(S, 440 + c * 100, 800 + r * 40, 516 + c * 100, 800 + r * 40), fill=DARK, width=6 * S)
    greek(d, S, 675, 640, 'ΠΟΛΙΤΕΙΑ', 60)
def _alma(n):
    def f(d, S, img):
        glow(img, XJ, 900, 150, GOLD, S, 0.7); d = ImageDraw.Draw(img)
        robe(d, S, XJ, BASE, 430, col=CREAM); _chain(d, S, XJ - 100, XJ + 110, 1070, INK); d.ellipse(P(S, XJ - 34, 866, XJ + 34, 934), fill=GOLD)
        greek(d, S, XJ, 600, 'ΥΓΙΕΙΑ', 56)
        if n >= 2:
            robe(d, S, XI, BASE, 430); crown(d, S, XI, 712, 116); d.ellipse(P(S, XI - 34, 866, XI + 34, 934), fill=WINE)
            for a in range(0, 360, 60): d.line(P(S, XI, 900, XI + 58 * math.cos(math.radians(a)), 900 + 58 * math.sin(math.radians(a))), fill=WINE, width=7 * S)
            greek(d, S, XI, 600, 'ΝΟΣΟΣ', 56)
        if n >= 3: _fans(d, S, (XI - 180, XI + 180))
    return f
for _n in (1, 2, 3): globals()[f'ill_alma{_n}'] = _alma(_n)

ILL = {k[4:]: v for k, v in globals().items() if k.startswith('ill_')}

# ---------- subtítulos karaoke ----------
def chunks(words, maxc=13):
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        txt = ' '.join(words[j][0] for j in cur)
        if w[0][-1] in '.:?!' or (len(txt) > maxc * 2 - 8 and w[0][-1] == ',') or len(txt) > maxc * 2:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def wrap(ws, f, maxw):
    lines, cur = [], []
    for i in ws:
        test = cur + [i]
        if cur and f.getlength(' '.join(WORDS[j][0] for j in test)) > maxw: lines.append(cur); cur = [i]
        else: cur = test
    if cur: lines.append(cur)
    return lines

def draw_sub(im, t, ws_all, y0, light=True):
    d = ImageDraw.Draw(im); f = font(52)
    for ch in CHUNKS:
        if ch[0] not in ws_all: continue
        s, e = WORDS[ch[0]][1] - 0.05, WORDS[ch[-1]][2] + 0.35
        nxt = [c for c in CHUNKS if WORDS[c[0]][1] > WORDS[ch[0]][1]]
        if nxt: e = min(e, WORDS[nxt[0][0]][1] - 0.05)
        if not (s <= t < e): continue
        y = y0
        for line in wrap(ch, f, 880):
            x = 96
            for j in line:
                said = t >= WORDS[j][1]
                col = (CREAM if light else INK) if said else (DIM if light else (128, 74, 46))
                d.text((x, y), WORDS[j][0], font=f, fill=col + (255,), anchor='ls')
                x += f.getlength(WORDS[j][0] + ' ')
            y += 64

# ---------- render ----------
def main(spec_path, out):
    global WORDS, CHUNKS
    sp = json.load(open(spec_path))
    WORDS = sp['words']; CHUNKS = chunks(WORDS)
    dur = sp['duration']; NB, TB = night_bg(), terra_bg()
    cache = {}
    def scene_base(i):
        if i in cache: return cache[i]
        sc = sp['scenes'][i]; ty = sc['type']
        im = (NB if ty.startswith('night') else TB).copy()
        if ty == 'night_arch':
            if sc.get('star'):
                d0 = ImageDraw.Draw(im)
                lay = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); g = ImageDraw.Draw(lay)
                rr = (ARCH_X1 - ARCH_X0) / 2 + 26; cxa, cya = 540, ARCH_TOP + (ARCH_X1 - ARCH_X0) / 2
                wire = [(cxa + rr * math.cos(math.radians(a)), cya + rr * math.sin(math.radians(a))) for a in range(190, 351, 2)]
                g.line([(a * 2, b * 2) for a, b in wire], fill=(40, 30, 24, 255), width=4)
                bulbs = [(cxa + (rr + 12) * math.cos(math.radians(a)), cya + (rr + 12) * math.sin(math.radians(a))) for a in range(196, 345, 12) if abs(a - 270) > 9]
                for bx, by in bulbs: glow(lay, bx, by, 26, GOLD, 2, 0.55)
                g = ImageDraw.Draw(lay)
                for bx, by in bulbs: g.ellipse(((bx - 8) * 2, (by - 8) * 2, (bx + 8) * 2, (by + 8) * 2), fill=GOLD)
                cx, cy, R = 540, ARCH_TOP - 12, 40
                glow(lay, cx, cy, 100, GOLD, 2, 0.5); g = ImageDraw.Draw(lay)
                pts = [(cx + (R if k % 2 == 0 else R * 0.42) * math.sin(math.pi * k / 5), cy - (R if k % 2 == 0 else R * 0.42) * math.cos(math.pi * k / 5)) for k in range(10)]
                g.polygon([(a * 2, b * 2) for a, b in pts], fill=GOLD)
                im.alpha_composite(arch_layer(sc.get('illus')))
                im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
            else:
                im.alpha_composite(arch_layer(sc.get('illus')))
        elif ty == 'terra':
            im.alpha_composite(terra_layer(sc.get('illus'), tuple(sc.get('panel', PANEL))))
        kicker(im, sp['kicker'], GOLD if ty.startswith('night') else DARK)
        d = ImageDraw.Draw(im)
        if sc.get('motif'):
            fm = font(40, w='SemiBold'); x = 96
            for ch in sc['motif'].upper():
                d.text((x, 300), ch, font=fm, fill=GOLD + (255,), anchor='ls'); x += fm.getlength(ch) + 4
        if sc.get('title'):
            n = len(sc['title']); tsz = 90 if n <= 2 else 66
            while tsz > 56 and max(font(tsz).getlength(l.replace('*', '')) for l in sc['title']) > 900: tsz -= 2
            y0 = (360 if n <= 2 else 330) + (36 if sc.get('motif') else 0)
            for k, line in enumerate(sc['title']): rich_line(d, 96, y0 + k * int(tsz * 1.3), line, tsz, CREAM)
        cache[i] = im; return im
    cover = Image.open(sp['cover']).convert('RGBA') if sp.get('cover') else None
    def frame(t):
        if cover is not None and t < 0.8: return cover.copy()
        idx = max(i for i, sc in enumerate(sp['scenes']) if sc['start'] <= t)
        im = scene_base(idx).copy(); sc = sp['scenes'][idx]
        ws = set(range(len(WORDS)))
        if sc['type'] == 'night_arch': draw_sub(im, t, ws, 1420)
        elif sc['type'] == 'terra': draw_sub(im, t, ws, 1312, light=False)
        elif sc['type'] == 'night_text':
            d = ImageDraw.Draw(im)
            for ln in sc['lines']:
                a = min(1, max(0, (t - ln['t']) / 0.35))
                if a > 0:
                    sz = ln.get('size', 76)
                    while sz > 40 and font(sz).getlength(ln['text'].replace('*', '')) > 930: sz -= 2
                    rich_line(d, 540, ln['y'], ln['text'], sz, CREAM, center=True, alpha=int(255 * a))
        elif sc['type'] == 'closing':
            d = ImageDraw.Draw(im)
            for ln in sc['lines']:
                a = min(1, max(0, (t - ln['t']) / 0.35))
                if a > 0:
                    sz = ln['size']
                    while sz > 36 and font(sz, ln.get('it', False)).getlength(ln['text']) > 900: sz -= 2
                    f = font(sz, ln.get('it', False))
                    if ln.get('center'): d.text((540, ln['y']), ln['text'], font=f, fill=INK + (int(255 * a),), anchor='ms')
                    else: d.text((96, ln['y']), ln['text'], font=f, fill=INK + (int(255 * a),), anchor='ls')
        d = ImageDraw.Draw(im)
        if t < 1.0: d.text((1000, 585), sp['code'], font=font(50, w='SemiBold'), fill=GOLD + (255,), anchor='rs')
        # fundido entre escenas
        nxt = [s for s in sp['scenes'] if s['start'] > t]
        if idx > 0 and t - sc['start'] < 0.25:
            prev = frame_cache.get('last')
        return im
    frame_cache = {}
    import os
    if os.environ.get('STILLS'):
        ims = [frame(float(t)).convert('RGB').resize((360, 640)) for t in os.environ['STILLS'].split(',')]
        sheet = Image.new('RGB', (360 * min(6, len(ims)), 640 * ((len(ims) + 5) // 6)))
        for k, im in enumerate(ims): sheet.paste(im, ((k % 6) * 360, (k // 6) * 640))
        sheet.save(out); return
    n = int(dur * FPS)
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', sp['audio'], '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                          '-af', 'apad', '-t', str(dur), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    prev_im, prev_idx, switch_t = None, -1, 0
    for k in range(n):
        t = k / FPS
        im = frame(t)
        idx = max(i for i, sc in enumerate(sp['scenes']) if sc['start'] <= t)
        if idx != prev_idx:
            fade_from = prev_im; switch_t = t; prev_idx = idx
        if fade_from is not None and t - switch_t < 0.25:
            im = Image.blend(fade_from, im, (t - switch_t) / 0.25)
        else:
            prev_im = im
        if t - switch_t >= 0.25 or fade_from is None: prev_im = im
        p.stdin.write(im.convert('RGB').tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
