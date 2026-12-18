"""Prepara un video ya hecho en español para los canales en inglés (en) y portugués de Brasil (pt).

Lee <carpeta>/doblaje.json y crea, para el idioma pedido:
  - en.md / pt.md: guion para ElevenLabs, título, descripción y textos de pantalla.
  - render_short_<idioma>.py: el render del video en español con el texto traducido, los subtítulos y la tarjeta
    final en la zona segura de arriba, y SUBSCRIBE/FOLLOW · INSCREVA-SE/SIGA.
  - miniatura_short_<idioma>.py: la portada con la etiqueta y el titular traducidos.

Uso: python3 -I doblar.py <carpeta> <en|pt>

doblaje.json:
  render, miniatura, foto_portada: archivos del video en español.
  fotos: foto que entra con cada frase (null = sigue la anterior), en el mismo orden en los dos idiomas.
  <idioma>: frases, titulo_apertura (python), portada (python, dos líneas), clave (palabras doradas),
            titulo, descripcion, hashtags, notas.
"""
import sys, os, re, json

CARPETA, LG = sys.argv[1], sys.argv[2]
D = json.load(open(os.path.join(CARPETA, "doblaje.json"), encoding="utf-8"))
C = D[LG]

COMUN = {
 "en": dict(
  oremos='OREMOS = capa_texto([[("L E T   U S   P R A Y", True)]], 66, H * .24)',
  pregunta='[("DID", False), ("THIS", False), ("PRAYER", False), ("BLESS", False), ("YOU?", False)]',
  fb="FOLLOW", yt="SUBSCRIBE", like="LIKE",
  cierre=["Thank you, Lord, because you are in control.", "In the mighty name of Jesus.", "Amen.",
          "If this prayer blessed your life, write AMEN, give it a like and share it.",
          "This way you help us carry God's message to more hearts.", "God bless you!"],
  vacias="a an the and or but of to in on for from with by at as is are be we you your our us it its that this those "
         "these my me i not do does more than all each every over into who will can because while about so has have "
         "been what were their they them must may no nor any had".split(),
  clave_base={"god", "lord", "jesus", "christ", "father", "amen", "control", "hearts", "bless"},
  md_guion="## Script for ElevenLabs", md_titulo="## Title", md_desc="## Description", md_pantalla="## Screen texts",
  credito="Scripture quotations taken from The Holy Bible, New International Version® NIV® Copyright © 1973, 1978, "
          "1984, 2011 by Biblica, Inc.™ Used by permission. All rights reserved worldwide.",
  fotos_credito="Images from Unsplash and Pexels.",
  ia="This video was made with the help of AI tools (voice and editing).",
  voz="Clara - Relaxing, Calm and Soothing", biblia="NIV", idioma="English (YouTube Shorts / Facebook Reels)"),
 "pt": dict(
  oremos='OREMOS = capa_texto([[("O R E M O S", True)]], 80, H * .24)',
  pregunta='[("ESSA", False), ("ORAÇÃO", False), ("TE", False), ("ABENÇOOU?", False)]',
  fb="SIGA", yt="INSCREVA-SE", like="CURTIR",
  cierre=["Nós te agradecemos, Senhor, porque tu estás no controle.", "No poderoso nome de Jesus.", "Amém.",
          "Se esta oração abençoou a sua vida, escreva AMÉM, deixe o seu like e compartilhe.",
          "Assim você nos ajuda a levar a mensagem de Deus a mais corações.", "Deus abençoe você!"],
  vacias="a o os as um uma de do da dos das e ou mas que se te ti tu nos nós vos eu em no na nas num numa por para "
         "com ao à aos pois porque meu minha teu tua teus tuas seu sua seus suas nossa nossas nosso nossos não mais "
         "quem quando todo todos toda todas esta este essa esse é sob pela pelo pelas pelos foi tem há lhes nem".split(),
  clave_base={"deus", "senhor", "jesus", "cristo", "pai", "amém", "controle", "corações", "abençoe"},
  md_guion="## Texto para o ElevenLabs", md_titulo="## Título", md_desc="## Descrição", md_pantalla="## Textos da tela",
  credito="Texto bíblico: Almeida Revista e Corrigida (ARC), © Sociedade Bíblica do Brasil.",
  fotos_credito="Imagens do Unsplash e do Pexels.",
  ia="Este vídeo foi feito com a ajuda de ferramentas de IA (voz e edição).",
  voz="Aninha - Warm, Calm and Soothing", biblia="ARC", idioma="Português do Brasil (YouTube Shorts / Reels do Facebook)"),
}[LG]

frases = C["frases"] + COMUN["cierre"]
fotos = D["fotos"] + (D.get("fotos_cierre") or [D["foto_gracias"], D["foto_nombre"], None, None, None, None])
assert len(C["frases"]) == len(D["fotos"]), (len(C["frases"]), len(D["fotos"]))

# ---------- Guion (en.md / pt.md) ----------
# párrafos: [intro] [Oremos] cuerpo cortado después de las frases de C["parrafos"] (índices desde 0) [gracias+nombre+amén] [llamado] [bendición]
cortes = sorted(set(C.get("parrafos", [])) | {0, 1, len(C["frases"]) - 1})
parrafos, ini = [], 0
for c in cortes: parrafos.append(" ".join(C["frases"][ini:c + 1])); ini = c + 1
ci = COMUN["cierre"]; parrafos += [" ".join(ci[:3]), " ".join(ci[3:5]), ci[5]]
md = [f"# {C['nombre']} · {COMUN['idioma']}", "",
      f"Bible / Bíblia: {COMUN['biblia']}. {C.get('notas', '')}".strip(),
      f"Mismas fotos y mismo orden que el video en español. Voz: {COMUN['voz']} (s50, sim75, v4).", "",
      COMUN["md_guion"], ""]
for p in parrafos: md += [p, ""]
md += [COMUN["md_titulo"], "", C["titulo"], "", COMUN["md_desc"], ""]
for p in C["descripcion"]: md += [p, ""]
md += [COMUN["credito"], "", COMUN["fotos_credito"], "", COMUN["ia"], "", C["hashtags"], "",
       COMUN["md_pantalla"], ""] + [f"- {x}" for x in C["pantalla"]] + [""]
open(os.path.join(CARPETA, f"{LG}.md"), "w", encoding="utf-8").write("\n".join(md))

# ---------- render_short_<lg>.py ----------
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a)); return s.replace(a, b)

s = open(os.path.join(CARPETA, D["render"]), encoding="utf-8").read()
s = re.sub(r'^""".*$', f'"""Short vertical «{C["nombre"]}» ({LG}), hecho con doblar.py desde {D["render"]}.', s, count=1, flags=re.M)
s = re.sub(r"^FIN_VOZ = .*$", f'FIN_VOZ = float(sys.argv[sys.argv.index("--fin") + 1]) if "--fin" in sys.argv else {C.get("fin", 0)}',
           s, flags=re.M)
a = s.index("FRASES = ["); b = s.index("\n]\n", a)
s = s[:a] + "FRASES = [  # (texto, foto que entra con la frase)\n" + "\n".join(f" ({t!r}, {f!r})," for t, f in zip(frases, fotos)) + s[b:]
s = re.sub(r'"palabras[-\w]*\.json"', f'"palabras-{LG}.json"', s)
s = re.sub(r"^VACIAS = .*$", lambda m: "VACIAS = set(" + repr(" ".join(COMUN["vacias"])) + ".split())", s, flags=re.M)
a = s.index("CLAVE_FIJA = {"); b = s.index("}", a) + 1
s = s[:a] + "CLAVE_FIJA = " + repr(sorted(COMUN["clave_base"] | set(C["clave"]))).replace("[", "{").replace("]", "}") + s[b:]
# subtítulos arriba (zona segura)
if "SUB_Y = {" in s:
    a = s.index("SUB_Y = {"); b = s.index("}", a) + 1
    d = eval(s[a + 8:b]); d = {k: (v if v <= .40 else .22) for k, v in d.items()}
    s = s[:a] + "SUB_Y = " + repr(d) + s[b:]
    s = re.sub(r"return H \* SUB_Y\.get\(c\[-1\] if c else None, \.55\)",
               "return H * min(.40, SUB_Y.get(c[-1] if c else None, .30))   # zona segura: YouTube tapa la mitad de abajo", s)
else:   # estilo más antiguo: subtítulos fijos al centro
    s = s.replace("H * .55", "H * .30")
a = s.index("TITULO.alpha_composite("); b = s.index("\n", s.index("OREMOS = capa_texto"))
gancho = ""
if "GANCHO = " in s[a:b]:   # versión con frase gancho (Instagram, y desde la oración 12 los Reels de Facebook EN/PT)
    gancho = "GANCHO = " + C["gancho"] + "\nFIN_GANCHO = 2.6\n"
s = s[:a] + C["titulo_apertura"] + "\n" + gancho + COMUN["oremos"] + s[b:]
s = re.sub(r"volume=-\d+dB,afade=t=in", "volume=-13dB,afade=t=in", s)   # música de fondo audible en el teléfono
s = s.replace("(W - icono.width) // 2, 650)", "(W - icono.width) // 2, 230)")
s = re.sub(r'\[\("¿TE", False\), \("BENDIJO", False\), \("ESTA", False\), \("ORACIÓN\?", False\)\]\], 50, \d+\)',
           COMUN["pregunta"] + "], 50, 560)", s)
s = s.replace("botones.append((b1, 1085))", "botones.append((b1, 640))").replace("botones.append((b2, 1250))", "botones.append((b2, 800))")
s = s.replace(' else ("SÍGUEME", (221, 42, 123)) if INSTAGRAM', '')   # EN/PT: con --instagram --facebook sale FOLLOW/SIGA en azul
s = rep(s, '("SÍGUEME", (24, 119, 242)) if FACEBOOK else ("SUSCRÍBETE", (232, 52, 28))',
        f'("{COMUN["fb"]}", (24, 119, 242)) if FACEBOOK else ("{COMUN["yt"]}", (232, 52, 28))')
s = rep(s, '"DALE LIKE"', f'"{COMUN["like"]}"', 2)
assert "1085))" not in s and "1250))" not in s and "// 2, 650)" not in s
open(os.path.join(CARPETA, f"render_short_{LG}.py"), "w", encoding="utf-8").write(s)

# ---------- miniatura_short_<lg>.py ----------
m = open(os.path.join(CARPETA, D["miniatura"]), encoding="utf-8").read()
lineas = [l for l in m.split("\n") if l.startswith("im.alpha_composite(texto(")]
assert lineas, lineas
m = m.replace(lineas[0], "\n".join(C["portada"]))   # la portada puede tener una o varias líneas de texto
for l in lineas[1:]: m = m.replace(l + "\n", "", 1)
m = re.sub(r'^""".*$', f'"""Portada vertical del Short «{C["nombre"]}» ({LG}), hecha con doblar.py.', m, count=1, flags=re.M)
open(os.path.join(CARPETA, f"miniatura_short_{LG}.py"), "w", encoding="utf-8").write(m)
print("listo", CARPETA, LG, f"{len(frases)} frases")
