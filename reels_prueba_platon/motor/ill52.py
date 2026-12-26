# ill52.py: ilustraciones de los reels de prueba P·52 y P·53 (se cargan sobre arco.py)
PLATON = Image.open('/tmp/cser/platon.png').convert('RGBA').crop((104, 93, 1024, 1520))
def platon(img, S, x, base, h):
    w = int(PLATON.width * h / PLATON.height)
    img.alpha_composite(PLATON.resize((w * S, h * S), Image.LANCZOS), (int((x - w / 2) * S), (base - h) * S))
def globo(d, S, x0, y0, x1, y1, col=GOLD, lado='d', txt='?', sz=150, tcol=INK):
    d.rounded_rectangle(P(S, x0, y0, x1, y1), radius=36 * S, fill=col)
    if lado == 'd': d.polygon(P(S, x1 - 90, y1 - 4, x1 - 30, y1 - 4, x1 - 20, y1 + 50), fill=col)
    if lado == 'i': d.polygon(P(S, x0 + 30, y1 - 4, x0 + 90, y1 - 4, x0 + 20, y1 + 50), fill=col)
    if txt: d.text(((x0 + x1) / 2 * S, (y0 + y1) / 2 * S), txt, font=font(sz * S, w='SemiBold'), fill=tcol, anchor='mm')
def rollo(d, S, cx, cy, w, h, filas=6, oro=()):
    d.rectangle(P(S, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), fill=CREAM)
    for s in (-1, 1): d.ellipse(P(S, cx + s * w / 2 - 22, cy - h / 2 - 20, cx + s * w / 2 + 22, cy + h / 2 + 20), fill=DARK)
    for k in range(filas):
        y = cy - h / 2 + h * (k + 1) / (filas + 1)
        if k in oro: d.rectangle(P(S, cx - w / 2 + 40, y - 15, cx + w / 2 - 40, y + 15), fill=GOLD)
        d.line(P(S, cx - w / 2 + 50, y, cx + w / 2 - 50, y), fill=DARK, width=5 * S)
def ill_platon_globo(d, S, img):
    platon(img, S, 650, ARCH_BOT, 640); globo(ImageDraw.Draw(img), S, 200, 830, 410, 1010, lado='d')
def ill_libro_calla(d, S, img):
    floor(d, S, 1240); figure(d, S, 300, 1240, 330); rollo(d, S, 700, 1060, 330, 320)
    globo(d, S, 330, 720, 510, 870, lado='i', sz=120)
def ill_fedro(d, S, img):
    rollo(d, S, 540, 850, 460, 480, 8); greek(d, S, 540, 540, 'ΦΑΙΔΡΟΣ', 60)
def ill_lo_mismo(d, S, img):
    rollo(d, S, 700, 900, 340, 400, 6); figure(d, S, 260, 1160, 380)
    for i, y in enumerate((440, 560)): globo(d, S, 300 + i * 40, y, 420 + i * 40, y + 96, lado='', sz=80)
    for i, y in enumerate((440, 560)):
        d.rounded_rectangle(P(S, 580, y, 860, y + 90), radius=30 * S, fill=INK); d.line(P(S, 620, y + 45, 820, y + 45), fill=CREAM, width=7 * S)
def ill_lectores(d, S, img):
    for i in range(5):
        x = 200 + i * 170; figure(d, S, x, 1160, 330 + 25 * (i % 2)); scroll(d, S, x + 34, 960, 80, 60)
    rollo(d, S, 540, 580, 340, 230, 4)
def _temas(n):
    def f(d, S, img):
        c = [(330, 610), (750, 610), (330, 960), (750, 960)]
        for i, (x, y) in enumerate(c[:n]):
            globo(d, S, x - 160, y - 130, x + 160, y + 110, col=CREAM, lado='i' if i % 2 == 0 else 'd', txt='')
            if i == 0:
                r = 34; d.ellipse(P(S, x - 2 * r, y - 60, x + 4, y - 60 + 2 * r + 4), fill=(170, 60, 50)); d.ellipse(P(S, x - 4, y - 60, x + 2 * r, y - 60 + 2 * r + 4), fill=(170, 60, 50))
                d.polygon(P(S, x - 63, y - 10, x + 63, y - 10, x, y + 66), fill=(170, 60, 50))
            if i == 1:
                d.ellipse(P(S, x - 52, y - 84, x + 52, y + 20), fill=INK); d.rectangle(P(S, x - 28, y, x + 28, y + 56), fill=INK)
                for s in (-1, 1): d.ellipse(P(S, x + s * 22 - 14, y - 46, x + s * 22 + 14, y - 18), fill=CREAM)
                for s in (-10, 10): d.line(P(S, x + s, y + 28, x + s, y + 56), fill=CREAM, width=5 * S)
            if i == 2:
                for k in range(4): d.ellipse(P(S, x - 70, y + 30 - k * 34, x + 70, y + 74 - k * 34), fill=GOLD, outline=DARK, width=4 * S)
            if i == 3: throne(d, S, x, y + 80) if False else (figure(d, S, x, y + 84, 170), crown(d, S, x, y - 92, 62))
    return f
ill_tema1, ill_tema2, ill_tema3, ill_tema4 = _temas(1), _temas(2), _temas(3), _temas(4)
def ill_contesta(d, S, img):
    platon(img, S, 290, 1166, 640); rollo(ImageDraw.Draw(img), S, 750, 860, 340, 400, 7, oro=(3,))
def ill_no_escribio(d, S, img):
    platon(img, S, 290, 1166, 640); d = ImageDraw.Draw(img); rollo(d, S, 750, 860, 340, 400, 0)
    d.text((750 * S, 860 * S), '?', font=font(210 * S, w='SemiBold'), fill=DARK, anchor='mm')
ILL.update({k[4:]: v for k, v in list(globals().items()) if k.startswith('ill_')})
