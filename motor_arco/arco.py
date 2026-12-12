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
    h = 34; d.line((0, (y - 4) * S, W * S, (y - 4) * S), fill=col, width=3 * S)
    d.line((0, (y + h + 4) * S, W * S, (y + h + 4) * S), fill=col, width=3 * S)
    u = 34; x = 4
    while x < W:
        p = [(x, y + h), (x, y), (x + u - 6, y), (x + u - 6, y + h - 10), (x + 10, y + h - 10), (x + 10, y + 10), (x + u - 16, y + 10)]
        d.line([(a * S, b * S) for a, b in p], fill=col, width=3 * S, joint='curve')
        x += u + 4

def terra_layer(illus, panel=PANEL):
    S = 2
    lay = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rectangle((0, 300 * S, W * S, 1160 * S), fill=panel + (255,))
    d.rectangle((0, 1160 * S, W * S, 1196 * S), fill=(196, 184, 170, 255))
    ill = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
    if illus: ILL[illus](ImageDraw.Draw(ill), S, ill)
    lay.alpha_composite(ill)
    d = ImageDraw.Draw(lay)
    d.rectangle((0, 254 * S, W * S, 300 * S), fill=(0, 0, 0, 0))
    fret(d, 258, S); fret(d, 1202, S)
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

ILL = {k[4:]: v for k, v in globals().items() if k.startswith('ill_')}

# ---------- subtítulos karaoke ----------
def chunks(words, maxc=30):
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
    d = ImageDraw.Draw(im); f = font(44)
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
                col = (CREAM if light else INK) if said else (DIM if light else (150, 96, 64))
                d.text((x, y), WORDS[j][0], font=f, fill=col + (255,), anchor='ls')
                x += f.getlength(WORDS[j][0] + ' ')
            y += 56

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
                garland(g, 2, lay, 150, 930, 560, 70, 13, 8)
                cx, cy, R = 540, 520, 46
                glow(lay, cx, cy, 120, GOLD, 2, 0.5); g = ImageDraw.Draw(lay)
                pts = [(cx + (R if k % 2 == 0 else R * 0.42) * math.sin(math.pi * k / 5), cy - (R if k % 2 == 0 else R * 0.42) * math.cos(math.pi * k / 5)) for k in range(10)]
                g.polygon([(a * 2, b * 2) for a, b in pts], fill=GOLD)
                im.alpha_composite(arch_layer(sc.get('illus'), interior=sc.get('interior')))
                im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
            else:
                im.alpha_composite(arch_layer(sc.get('illus'), interior=sc.get('interior')))
        elif ty == 'terra':
            im.alpha_composite(terra_layer(sc.get('illus'), tuple(sc.get('panel', PANEL))))
        kicker(im, sp['kicker'], GOLD if ty.startswith('night') else DARK)
        d = ImageDraw.Draw(im)
        if sc.get('title'):
            for k, line in enumerate(sc['title']): rich_line(d, 96, 380 + k * 96, line, 72, CREAM)
        cache[i] = im; return im
    def frame(t):
        idx = max(i for i, sc in enumerate(sp['scenes']) if sc['start'] <= t)
        im = scene_base(idx).copy(); sc = sp['scenes'][idx]
        ws = set(range(len(WORDS)))
        if sc['type'] == 'night_arch': draw_sub(im, t, ws, 1430)
        elif sc['type'] == 'terra': draw_sub(im, t, ws, 1290, light=False)
        elif sc['type'] == 'night_text':
            d = ImageDraw.Draw(im)
            for ln in sc['lines']:
                a = min(1, max(0, (t - ln['t']) / 0.35))
                if a > 0: rich_line(d, 540, ln['y'], ln['text'], ln.get('size', 76), CREAM, center=True, alpha=int(255 * a))
        elif sc['type'] == 'closing':
            d = ImageDraw.Draw(im)
            for ln in sc['lines']:
                a = min(1, max(0, (t - ln['t']) / 0.35))
                if a > 0:
                    f = font(ln['size'], ln.get('it', False))
                    if ln.get('center'): d.text((540, ln['y']), ln['text'], font=f, fill=INK + (int(255 * a),), anchor='ms')
                    else: d.text((96, ln['y']), ln['text'], font=f, fill=INK + (int(255 * a),), anchor='ls')
        d = ImageDraw.Draw(im)
        if t < 1.0: d.text((977, 586), sp['code'], font=font(50, w='SemiBold'), fill=GOLD + (255,), anchor='rs')
        if t >= 3.0:
            a = min(0.5, (t - 3) * 1.0)
            d.text((W - 44, 120), sp['code'], font=font(30), fill=(255, 255, 255, int(255 * a)), anchor='ra')
        # fundido entre escenas
        nxt = [s for s in sp['scenes'] if s['start'] > t]
        if idx > 0 and t - sc['start'] < 0.25:
            prev = frame_cache.get('last')
        return im
    frame_cache = {}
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
