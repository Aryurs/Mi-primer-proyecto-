# Cómo continuar en un chat nuevo

Mensaje para pegar al abrir un chat nuevo de Claude Code con este repositorio:

> Sigue con el proyecto de las oraciones (canal «Oraciones Mi Conexión Divina»). Trabaja en la rama
> `ccr-ebbba567-e5r590` (haz `git fetch` y `git checkout` de esa rama si hace falta). Lee primero `CONTINUAR.md`,
> `videos/ESTILO-SHORTS.md` e `idiomas/GUIA-IDIOMAS.md`, y aplica todas las reglas anotadas. Háblame siempre en español.

## Qué hay en el proyecto

| Archivo o carpeta | Para qué sirve |
|---|---|
| `videos/ESTILO-SHORTS.md` | Reglas fijas de los videos: subtítulos y tarjeta final arriba, música a -19 dB, portada, cierre corto, fotos. |
| `idiomas/GUIA-IDIOMAS.md` | Canales y páginas en inglés y portugués, voces, Biblias, créditos de la descripción. |
| `videos/PLAN-PROXIMOS.md` | Lo que viene: oraciones de finanzas, de gratitud, doblajes. |
| `videos/PLAN-SANIDAD.md` | Serie de sanidad y el video largo pendiente. |
| `videos/NN-nombre/` | Cada oración: texto, fotos, voz, `render_short*.py`, `miniatura_short*.py`, `alinear*.py`, `palabras*.json`. |
| `videos/musica/` | Música de fondo fija (meditación 432 Hz, piano y cuencos). |
| `videos/fuentes/` | Letras usadas (Poppins ExtraBold en subtítulos y portadas). |
| `idiomas/imagenes/` | Perfil, banner, portadas de Facebook y bienvenida en inglés y portugués. |

Los videos terminados (mp4) no se guardan en el repositorio: pesan mucho. Se rehacen con los scripts.

## Cómo se hace un video (resumen)

1. Revisar el texto: sin promesas médicas ni económicas; duración de 2 minutos o menos.
2. Lista de imágenes con términos de búsqueda; la dueña las busca en Unsplash o Pexels y las envía.
3. Portada con el título arriba y la línea dorada con margen (no tapada por los tres puntos de YouTube).
4. Cuando llega la voz de ElevenLabs (MP3 192 kbps): pausas con
   `ffmpeg -i voz.mp3 -af silencedetect=n=-38dB:d=0.25 -f null -`, sincronizar con `alinear*.py`,
   revisar que ninguna palabra quede en el tramo equivocado, y renderizar:
   `python3 -I render_short*.py <fotos> <voz.mp3> videos/musica/meditacion-432hz-piano-cuencos.mp3 videos/fuentes <salida.mp4> --portada <portada.jpg> [--facebook]`
5. Dos versiones: Short de YouTube (botón rojo) y Reel de Facebook (botón azul). Revisar cuadros sueltos antes de enviar.
6. Dar título, descripción y hashtags listos para copiar. Hacer commit y push.

## Estado (7 de diciembre de 2026)

- Español: videos 01 a 08 publicados.
- Inglés y portugués: «Ven a descansar» (03) hecho y publicado en YouTube y Facebook.
  Voces: español **Jhenny - Gentle, Soothing and Meditative**; inglés **Lauren - Mystery Storyteller**; portugués **Angel - Warm & Soothing** (acento brasileño).
  Instagram solo en español.
- Páginas de Facebook en inglés y portugués creadas, con su publicación de bienvenida fijada.

## Pendiente

- Doblar al inglés y al portugués los demás videos (02, 04 a 08), usando `03-ven-a-descansar/render_short_en.py` y
  `render_short_pt.py` como base.
- Tres oraciones de finanzas (cuidar la política de YouTube), luego varias de gratitud (las de gratitud funcionan muy bien).
- Video largo horizontal de la serie de sanidad cuando la dueña diga que está completa.
