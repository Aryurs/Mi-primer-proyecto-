"""Foto de perfil (800x800) y banner (2560x1440) de los canales en inglés y portugués,
a partir de las imágenes originales sin texto del canal en español.

Uso: python3 -I hacer_imagenes.py <carpeta_fuentes> <carpeta_salida>
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FUENTES, SALIDA = sys.argv[1:3]
AQUI = os.path.dirname(os.path.abspath(__file__))
IDIOMAS = {
    "en": ("Prayers: My Divine Connection", "United in prayer"),
    "pt": ("Orações: Minha Conexão Divina", "Unidos em oração"),
}
GUION = os.path.join(FUENTES, "GreatVibes-Regular.ttf")


def sans(px, peso=600):
    f = ImageFont.truetype(os.path.join(FUENTES, "Mulish%5Bwght%5D.ttf"), px); f.set_variation_by_axes([peso]); return f


def ajustar(texto, ruta, px, ancho_max):
    d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    while px > 20:
        f = ImageFont.truetype(ruta, px)
        if d.textlength(texto, font=f) <= ancho_max: return f
        px -= 2
    return ImageFont.truetype(ruta, px)


def texto_con_halo(base, xy_centro, texto, fuente, color, halo, radio, fuerza=1.0, espaciado=0):
    """Dibuja texto centrado con un halo suave detrás para que se lea sobre la foto."""
    capa = Image.new("RGBA", base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    if espaciado:
        ancho = sum(d.textlength(c, font=fuente) for c in texto) + espaciado * (len(texto) - 1)
        x = xy_centro[0] - ancho / 2
        for c in texto:
            d.text((x, xy_centro[1]), c, font=fuente, fill=color, anchor="lm"); x += d.textlength(c, font=fuente) + espaciado
    else:
        d.text(xy_centro, texto, font=fuente, fill=color, anchor="mm")
    a = capa.getchannel("A")
    sombra = Image.new("RGBA", base.size, halo + (0,))
    sombra.putalpha(a.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(radio)).point(lambda v: min(255, int(v * fuerza))))
    base.alpha_composite(sombra); base.alpha_composite(capa)


def perfil(titulo, lema, salida):
    im = Image.open(os.path.join(AQUI, "perfil-original.jpg")).convert("RGB")
    cx, cy, r = 687, 391, 362                               # círculo de la imagen original
    im = im.crop((cx - r, cy - r, cx + r, cy + r)).resize((800, 800), Image.LANCZOS).convert("RGBA")
    # Velo oscuro abajo, como en el canal en español, para que el texto blanco se lea
    velo = Image.new("L", (800, 800), 0); dv = ImageDraw.Draw(velo)
    for y in range(500, 800): dv.line([(0, y), (800, y)], fill=int(150 * min(1, (y - 500) / 170)))
    mask = Image.new("L", (800, 800), 0); ImageDraw.Draw(mask).ellipse([0, 0, 799, 799], fill=255)
    oscuro = Image.new("RGBA", (800, 800), (20, 24, 60, 0)); oscuro.putalpha(Image.composite(velo, Image.new("L", (800, 800), 0), mask))
    im.alpha_composite(oscuro)
    partes = titulo.split(": ")
    f1 = ajustar(partes[0] + ":", GUION, 96, 560); f2 = ajustar(partes[1], GUION, 92, 620)
    texto_con_halo(im, (400, 588), partes[0] + ":", f1, (255, 255, 255, 255), (10, 14, 40), 6, 1.4)
    texto_con_halo(im, (400, 660), partes[1], f2, (255, 255, 255, 255), (10, 14, 40), 6, 1.4)
    d = ImageDraw.Draw(im); d.line([(300, 712), (500, 712)], fill=(255, 236, 190, 220), width=2)
    texto_con_halo(im, (400, 736), lema, sans(26, 600), (255, 246, 225, 255), (10, 14, 40), 4, 1.2, espaciado=1)
    out = Image.new("RGB", (800, 800), (255, 255, 255)); out.paste(im.convert("RGB"), (0, 0))
    out.save(salida, quality=95)


def banner(titulo, lema, salida):
    im = Image.open(os.path.join(AQUI, "banner-original.jpg")).convert("RGB").resize((2560, 1440), Image.LANCZOS).convert("RGBA")
    # Recuadro central de la imagen original (zona segura que se ve en el teléfono)
    x0, y0, x1, y1 = 781, 521, 1851, 930
    cx = (x0 + x1) // 2
    f = ajustar(titulo, GUION, 120, (x1 - x0) - 90)
    texto_con_halo(im, (cx, y0 + 125), titulo, f, (22, 42, 88, 255), (255, 252, 240), 14, 1.6)
    d = ImageDraw.Draw(im)
    yl = y0 + 205
    d.line([(cx - 260, yl), (cx - 22, yl)], fill=(22, 42, 88, 230), width=3)
    d.line([(cx + 22, yl), (cx + 260, yl)], fill=(22, 42, 88, 230), width=3)
    texto_con_halo(im, (cx, yl - 2), "♥", ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30), (22, 42, 88, 255), (255, 252, 240), 6, 1.2)
    texto_con_halo(im, (cx, yl + 46), lema, sans(40, 700), (30, 48, 80, 255), (255, 252, 240), 10, 1.5, espaciado=3)
    im.convert("RGB").save(salida, quality=92)


if __name__ == "__main__":
    os.makedirs(SALIDA, exist_ok=True)
    for k, (t, l) in IDIOMAS.items():
        perfil(t, l, os.path.join(SALIDA, f"perfil-{k}.jpg"))
        banner(t, l, os.path.join(SALIDA, f"banner-{k}.jpg"))
        print("listo", k)
