"""Imagen de bienvenida (1080x1350) para fijar en las páginas de Facebook en inglés y portugués.

Uso: python3 -I bienvenida.py <carpeta_fuentes> <carpeta_salida>
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

FUENTES, SALIDA = sys.argv[1:3]
AQUI = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
AZUL, TINTA = (22, 52, 140), (28, 32, 58)

TEXTOS = {
    "en": dict(
        titulo="Welcome", sub="to Prayers: My Divine Connection",
        parrafos=[
            "A space created to bring us closer to God through prayer, strengthen our faith, and find hope in each new day.",
            "Here we will share moments of prayer, gratitude, reflection, and trust in our heavenly Father.",
            "May every prayer be an opportunity to renew our faith and remember that we are never alone when we walk hand in hand with God.",
            "I invite you to follow the page, turn on notifications, and share this space with your loved ones.",
        ],
        gracias="Thank you for being part of this community.", bendicion="God bless you!",
        cuerpo=(33, 770, 45, 20)),
    "pt": dict(
        titulo="Bem-vindos", sub="Orações: Minha Conexão Divina",
        parrafos=[
            "Um espaço criado para nos aproximar de Deus por meio da oração, fortalecer a nossa fé e encontrar esperança a cada novo dia.",
            "Aqui vamos compartilhar momentos de oração, gratidão, reflexão e confiança no nosso Pai celestial.",
            "Que cada oração seja uma oportunidade de renovar a nossa fé e lembrar que nunca estamos sozinhos quando caminhamos de mãos dadas com Deus.",
            "Convido você a seguir a página, ativar as notificações e compartilhar este espaço com as pessoas que você ama.",
        ],
        gracias="Que alegria ter você nesta comunidade.", bendicion="Deus abençoe você!",
        cuerpo=(31, 780, 42, 16)),
}


def var(nombre, px, peso):
    f = ImageFont.truetype(os.path.join(FUENTES, nombre), px)
    try: f.set_variation_by_axes([peso])
    except Exception: pass
    return f


def envolver(d, texto, f, ancho):
    lineas, l = [], ""
    for p in texto.split():
        t = (l + " " + p).strip()
        if d.textlength(t, font=f) <= ancho: l = t
        else: lineas.append(l); l = p
    return lineas + [l]


def corazon(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx, cy], fill=AZUL); d.ellipse([cx, cy - r, cx + r, cy], fill=AZUL)
    d.polygon([(cx - r * .98, cy - r * .35), (cx + r * .98, cy - r * .35), (cx, cy + r * 1.15)], fill=AZUL)


def hacer(k, t, salida):
    im = Image.open(os.path.join(AQUI, "bienvenida-fondo.jpg")).convert("RGB").resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    ft = var("Lora%5Bwght%5D.ttf", 104, 700)
    fs = var("Lora-Italic%5Bwght%5D.ttf", 46, 400)
    fb = ImageFont.truetype(os.path.join(FUENTES, "Poppins-Regular.ttf"), t["cuerpo"][0])
    fg = var("Lora-Italic%5Bwght%5D.ttf", 36, 700)
    fbl = var("Lora-Italic%5Bwght%5D.ttf", 42, 700)
    # el título pequeño se ajusta al ancho
    while d.textlength(t["sub"], font=fs) > 860: fs = var("Lora-Italic%5Bwght%5D.ttf", fs.size - 2, 400)
    d.text((W / 2, 205), t["titulo"], font=ft, fill=AZUL, anchor="mm")
    d.text((W / 2, 290), t["sub"], font=fs, fill=TINTA, anchor="mm")
    y = 332
    d.line([(W / 2 - 240, y), (W / 2 - 40, y)], fill=AZUL, width=3); d.line([(W / 2 + 40, y), (W / 2 + 240, y)], fill=AZUL, width=3)
    corazon(d, W / 2, y + 2, 12)
    y = 384; lh = t["cuerpo"][2]
    for p in t["parrafos"]:
        for l in envolver(d, p, fb, t["cuerpo"][1]):
            d.text((W / 2, y), l, font=fb, fill=TINTA, anchor="mt"); y += lh
        y += t["cuerpo"][3]
    y += 6
    d.line([(W / 2 - 240, y), (W / 2 + 240, y)], fill=AZUL, width=3)
    y += 44
    while d.textlength(t["gracias"], font=fg) > 900: fg = var("Lora-Italic%5Bwght%5D.ttf", fg.size - 2, 700)
    d.text((W / 2, y), t["gracias"], font=fg, fill=TINTA, anchor="mm"); y += 54
    d.text((W / 2, y), t["bendicion"], font=fbl, fill=TINTA, anchor="mm"); y += 46
    corazon(d, W / 2, y, 13)
    print(k, "fin del texto en y =", y)
    im.save(salida, quality=94)


if __name__ == "__main__":
    os.makedirs(SALIDA, exist_ok=True)
    for k, t in TEXTOS.items():
        hacer(k, t, os.path.join(SALIDA, f"bienvenida-{k}.jpg"))
