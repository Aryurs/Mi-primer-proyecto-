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

## Estado (9 de diciembre de 2026)

- Español: videos 01 a 09 publicados (09 con la introducción más pausada: `voz-original.mp3` es la de ElevenLabs).
- Inglés y portugués: «Ven a descansar» (03) y «Nueva temporada de provisión» (09) hechos.
  Voces: español **Jhenny - Gentle, Soothing and Meditative**; inglés **Clara - Relaxing, Calm and Soothing** (desde el 09;
  el 03 quedó con Lauren y no se rehace); portugués **Aninha - Warm, Calm and Soothing** desde el 9 dic (Angel - Warm & Soothing quedó en 03 y 09; Miranda se probó y se descartó).
  Base para doblar: `09-nueva-temporada/render_short_en.py` / `render_short_pt.py` (aceptan `--fin`). En PT detectar pausas
  con `silencedetect=n=-40dB:d=0.15` (con d=0.25 se pierden pausas y la alineación se corre).
- Instagram (solo en español, @oracionesmiconexiondivina) creado el 3 dic 2026. Estadísticas de «Deposito en ti mi dolor»
  (9 dic): 70 vistas, 98,6 % no seguidores, 91 % desde la pestaña Reels, 3 seguidores nuevos; 56 % de omisiones
  (se van en los primeros 3 s) pero ~20 % ve casi toda la oración. Idea propuesta: versión para Instagram sin la portada
  fija de 0,5 s, con frase gancho y voz desde el primer instante. Se hará con la PRÓXIMA oración (no se sube doble la del 09).
- Páginas de Facebook en inglés y portugués creadas, con su publicación de bienvenida fijada.

## Pendiente

- Doblajes EN/PT: 03, 06 y 09 entregados. 02, 04, 05, 07 (versión 2) y 08: guiones, renders y portadas listos con
  `videos/doblar.py` (datos en `NN/doblaje.json`); falta que la dueña genere los audios. Al recibir cada audio:
  copiar a `voz-<lg>.mp3`, pausas con `silencedetect=n=-40dB:d=0.15` → `pausas-<lg>.txt`, fin de voz con -45dB,
  `alinear_<lg>.py` (copiar de 09), poner `fin` en doblaje.json o pasar `--fin`, revisar tramos, renderizar con
  `--fotos` de doblaje.json (07 usa fotos-v2). La dueña los guarda en el teléfono y los sube los días sin video nuevo.
- 01 no tiene las fotos en el proyecto (solo las tenía la dueña): para doblarlo hay que pedirle las fotos otra vez.
- Tres oraciones de finanzas (cuidar la política de YouTube), luego varias de gratitud (las de gratitud funcionan muy bien).
- Video largo horizontal de la serie de sanidad cuando la dueña diga que está completa.
