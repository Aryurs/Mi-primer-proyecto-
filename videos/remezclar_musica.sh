#!/bin/bash
# Rehace solo el audio (voz + música más alta) de un video ya armado, sin volver a generar la imagen.
# Uso: bash remezclar_musica.sh <video.mp4> <voz.mp3> <salida.mp4> [dB_musica=-13] [portada_seg=0.5]
set -e
V="$1"; VOZ="$2"; OUT="$3"; DB="${4:--13}"; PRE="${5:-0.5}"
M="$(dirname "$0")/musica/meditacion-432hz-piano-cuencos.mp3"
TOT=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
DUR=$(python3 -c "print(round($TOT - $PRE, 3))")
ffmpeg -y -v error -i "$V" -i "$VOZ" -i "$M" -filter_complex \
 "[1:a]apad=whole_dur=$DUR[v];[2:a]atrim=0:$DUR,asetpts=PTS-STARTPTS,volume=${DB}dB,afade=t=in:d=2,afade=t=out:st=$(python3 -c "print($DUR-3)"):d=3,aformat=channel_layouts=mono[m];[v][m]amix=inputs=2:duration=first:normalize=0,adelay=$(python3 -c "print(int($PRE*1000))"):all=1,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"
echo "listo $OUT"
