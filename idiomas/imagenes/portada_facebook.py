"""Portadas de página de Facebook (1640x630) en español, inglés y portugués, hechas con el recuadro central
del banner (Biblia, manos y flores). El texto va arriba, para que la foto de perfil no lo tape en el teléfono.

Uso: python3 -I portada_facebook.py <carpeta_fuentes> <carpeta_salida>
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FUENTES, SALIDA = sys.argv[1:3]
AQUI = os.path.dirname(os.path.abspath(__file__))
TEXTOS = {"es": ("Oraciones: Mi Conexión Divina", "Unidos en oración"),
          "en": ("Prayers: My Divine Connection", "United in prayer"),
          "pt": ("Orações: Minha Conexão Divina", "Unidos em oração")}
GUION = os.path.join(FUENTES, "GreatVibes-Regular.ttf")

def sans(px, peso=700):
    f = ImageFont.truetype(os.path.join(FUENTES, "Mulish%5Bwght%5D.ttf"), px); f.set_variation_by_axes([peso]); return f

def ajustar(t, px, ancho):
    d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    while d.textlength(t, font=ImageFont.truetype(GUION, px)) > ancho: px -= 2
    return ImageFont.truetype(GUION, px)

def halo(base, xy, t, f, color, sombra, radio, fuerza, esp=0):
    capa = Image.new("RGBA", base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    if esp:
        ancho = sum(d.textlength(c, font=f) for c in t) + esp * (len(t) - 1); x = xy[0] - ancho / 2
        for c in t: d.text((x, xy[1]), c, font=f, fill=color, anchor="lm"); x += d.textlength(c, font=f) + esp
    else:
        d.text(xy, t, font=f, fill=color, anchor="mm")
    a = capa.getchannel("A"); s = Image.new("RGBA", base.size, sombra + (0,))
    s.putalpha(a.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(radio)).point(lambda v: min(255, int(v * fuerza))))
    base.alpha_composite(s); base.alpha_composite(capa)

src = Image.open(os.path.join(AQUI, "banner-original.jpg")).convert("RGB")
caja = src.crop((423, 283, 992, 497))                    # recuadro central sin su borde
W = 1640; H = round(W * caja.height / caja.width)
fondo = caja.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
os.makedirs(SALIDA, exist_ok=True)
for k, (titulo, lema) in TEXTOS.items():
    im = fondo.convert("RGBA")
    velo = Image.new("L", (W, H), 0); ImageDraw.Draw(velo).ellipse([W * .18, -H * .25, W * .82, H * .62], fill=120)
    claro = Image.new("RGBA", (W, H), (255, 252, 244, 0)); claro.putalpha(velo.filter(ImageFilter.GaussianBlur(60)))
    im.alpha_composite(claro)
    cx = W // 2
    halo(im, (cx, int(H * .20)), titulo, ajustar(titulo, 118, 980), (22, 42, 88, 255), (255, 252, 240), 12, 1.6)
    yl = int(H * .36); d = ImageDraw.Draw(im)
    d.line([(cx - 230, yl), (cx - 24, yl)], fill=(22, 42, 88, 230), width=3)
    d.line([(cx + 24, yl), (cx + 230, yl)], fill=(22, 42, 88, 230), width=3)
    halo(im, (cx, yl - 2), "♥", ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30), (22, 42, 88, 255), (255, 252, 240), 6, 1.2)
    halo(im, (cx, yl + 42), lema, sans(38), (30, 48, 80, 255), (255, 252, 240), 10, 1.6, esp=3)
    im.convert("RGB").save(os.path.join(SALIDA, f"portada-facebook-{k}.jpg"), quality=93)
    print("listo", k, im.size)
