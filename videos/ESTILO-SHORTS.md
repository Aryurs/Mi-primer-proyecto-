# Estilo fijo de los Shorts · Oraciones: Mi Conexión Divina

Elegido el 19 de noviembre de 2026, a partir de los Shorts anteriores del canal.

## Formato
- Vertical 1080×1920, 30 fps. Duración: la de la oración más 5 s de cierre (máximo 3 minutos).
- Voz completa de principio a fin. Música de fondo a volumen medio: unos 14 dB por debajo de la voz.
- Sin campana, sin líneas doradas, sin sello ni marca de agua.

## Portada (primer cuadro)
- Cada video lleva su portada vertical (1080×1920) como primer cuadro, durante 0,5 s.
- Sirve para elegirla como portada desde la app de YouTube en el teléfono: al editar la portada,
  arrastra el selector hasta el inicio del video. La voz y la música empiezan justo después.
- Estilo de la portada: foto con mucho cielo, «ORACIÓN DE…» pequeño en dorado y el tema grande
  (una palabra en dorado, el resto en blanco), en la parte de arriba y al centro.

## Inicio
- Título centrado sobre la primera foto mientras la voz dice la introducción:
  «ORACIÓN PARA» pequeño en dorado y debajo el tema en 3 o 4 líneas, con 1 o 2 palabras en dorado.
- Después, «O R E M O S» en dorado, con letras espaciadas.

## Subtítulos (dinámicos)
- Grupos de 1 a 3 palabras, en MAYÚSCULAS, letra Poppins ExtraBold, blanca, con sombra suave oscura.
- Una palabra clave por grupo en dorado (#FDB813): Dios, Señor, Jesús, Padre, Amén o la palabra con más peso.
- Las palabras aparecen **una por una, al ritmo de la voz**, con un pequeño efecto de entrada.
  El grupo se queda en pantalla hasta que empieza el siguiente. Ningún grupo cruza una pausa de la voz.
- Posición: un poco por debajo del centro de la pantalla.

## Imágenes
- Una foto por frase importante de la oración, entrando cuando la voz llega a esa frase, con fundido suave.
- Movimiento en todas: acercar, alejar o desplazar, alternando para que dos seguidas no se muevan igual.
- Polvo dorado flotante sobre todas las fotos.
- Agua en movimiento (ondulación y brillos) en las fotos de lagos, mar o ríos.
- Fotos verticales, sin textos, logos, banderas ni marcas visibles.

## Cierre
- Fondo oscurecido sobre la última foto, manos en oración en contorno dorado,
  «¿TE BENDIJO ESTA ORACIÓN?», botón rojo «SUSCRÍBETE» y botón blanco «DALE LIKE», que entran con un pequeño rebote.

## Cómo se hace
- `01-proteccion-manana/alinear.py`: sincroniza cada palabra con la voz usando sus pausas.
- `01-proteccion-manana/render_short.py`: arma el Short con este estilo.

## Llamado final (desde el video 08)
El cierre hablado se acorta (antes ~23 s, ahora ~11 s). La tarjeta final ya muestra los botones
(SUSCRÍBETE/SÍGUEME y DALE LIKE), así que la voz solo invita a escribir AMÉN y compartir:

> Gracias, Señor, porque tú tienes el control. En el nombre poderoso de Jesús. Amén.
>
> Si esta oración bendijo tu vida, escribe AMÉN, dale «Me gusta» y compártela. Así nos ayudas a llevar el mensaje de Dios a más corazones.
>
> ¡Dios te bendiga!

## Posición del título en la portada
Siempre en la parte de arriba o al centro, nunca abajo: YouTube tapa la parte de abajo con las vistas y el título
del video (aprendido con «No es tu destino», que tenía el título abajo).

## Tipo de imágenes (desde el video 08)
No tienen que ser solo de naturaleza. Cualquier imagen sirve si encaja con la frase y transmite paz, esperanza,
consuelo, fe, fortaleza, confianza, gratitud o aliento: naturaleza, Biblia, manos en oración, cruz, velas, luz en
una ventana, objetos cotidianos con sentido, personas de espaldas o en silueta en lugares tranquilos, etc.
Evitar: imágenes médicas, de dolor, caras tristes o perturbadoras, tatuajes, marcas o textos. Si alguna no le gusta
a la dueña, se cambia.

## Letra del título de la portada
Poppins ExtraBold, como siempre (se probó Oswald en el video 08 y la dueña prefirió Poppins). Si el título es
largo (3 líneas), bajar un poco el tamaño (~94 px) para que no ocupe tanto.

## Zona segura de la pantalla (desde el video 08)
YouTube (y Facebook/Instagram) tapan la mitad de abajo con el nombre del canal, el título, la descripción y los
botones (de ~45 % del alto hacia abajo) y la columna derecha con me gusta/comentarios. Por eso:
- **Subtítulos siempre en la parte de arriba** (entre 12 % y 40 % del alto), nunca abajo.
- **Tarjeta final** («¿Te bendijo esta oración?» y botones) también arriba (≈ 12 %–47 %).
- Títulos de portada y de apertura, arriba.

## Volumen de la música (desde el 6 de diciembre de 2026)
La dueña notó que casi no se escuchaba con -22 dB, pero lo principal es la voz: solo un poco más alta.
Ahora la música va a -19 dB antes de la mezcla (unos 10 dB por debajo de la voz; antes unos 12 dB).
**Confirmado por la dueña con «Vence el temor…»: este es el volumen fijo para todos los videos siguientes.**
**Actualización (diciembre de 2026):** con los doblajes la dueña pidió subirla «un poquitito más… no mucho»:
ahora la música va a **-13 dB** y lo aprobó («Así está bien el volumen»). Se usa en todos los videos nuevos,
en español y en los doblajes, desde «Estancamiento financiero» (10).
Para remezclar un video ya hecho sin volver a armarlo, se rehace solo el audio con el mismo filtro y se une con `-c:v copy`.

## Margen de arriba en la portada (desde el 7 de diciembre de 2026)
En la cuadrícula del canal, YouTube recorta un poco arriba y abajo de la portada. Con la etiqueta dorada a
y=170 (de 1920) quedaba pegada al borde («montada arriba»). Regla: la etiqueta dorada nunca más arriba de
y≈280, y el título grande empieza debajo, con su separación (como en «Tu enfermedad no define tu identidad»,
que se ve bien con la etiqueta a y=240 y el título en tres líneas desde ~y=330).
Además, el botón de tres puntos de la cuadrícula tapa la esquina superior derecha: con la etiqueta a y=330 y
de lado a lado («PRAYER FOR THE WEARY SOUL», 7 dic 2026) los puntos tocaban la última letra. Si la etiqueta es
larga, bajarla a y≈380 o achicarla para que deje ~90 px libres a cada lado.

## Estrategia Facebook EN/PT (desde la oración 12)

Revisión del 15 dic 2026 (páginas de 8 días): todo publicado bien y las vistas vienen de Recomendaciones,
pero la gente se va a los 5–7 s. Facebook empuja un Reel (~120 personas) y los siguientes casi no se muestran.
Por eso, desde la próxima oración, los Reels de Facebook en inglés y en portugués usan el estilo de la versión
de Instagram:
- sin portada fija al inicio;
- una pregunta gancho traducida desde el primer cuadro;
- la voz desde el inicio.
YouTube EN/PT se mantiene igual, con portada.
Actualización (oración 13): la usuaria prefiere los Reels de Facebook EN/PT normales, igual que antes:
render con `--facebook` solamente (título de apertura, sin gancho, botón azul FOLLOW/SIGA). No usar `--instagram` en EN/PT.

- Imágenes: incluir siempre varios paisajes naturales (montañas, lagos, bosques, amaneceres) alternados con las fotos de personas; la portada, de preferencia, un paisaje.
- Descripción en español: igual que en EN/PT, añadir después de «Imágenes tomadas de Unsplash y Pexels.» la línea «Este video fue hecho con la ayuda de herramientas de IA (voz y edición).» (desde la oración 14).
- Reel de Instagram (desde la oración 16): sin pregunta gancho. La usuaria revisó los números (1 ene 2027) y no ve que el gancho funcione; usar la misma apertura normal que Facebook (título de apertura) con el botón rosado SÍGUEME de Instagram. Adaptar render_short.py para que `--instagram` ya no muestre el GANCHO.
