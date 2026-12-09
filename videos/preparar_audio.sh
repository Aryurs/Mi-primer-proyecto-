#!/bin/bash
# Prepara la voz de un doblaje hecho con doblar.py: copia el audio, detecta pausas y fin de voz,
# guarda el fin en doblaje.json, regenera los scripts y alinea las palabras.
# Uso: bash preparar_audio.sh <carpeta> <en|pt> <audio.mp3>
set -e
cd "$(dirname "$0")"
D="$1"; LG="$2"; A="$3"
cp "$A" "$D/voz-$LG.mp3"
[ -f "$D/alinear_$LG.py" ] || cp "09-nueva-temporada/alinear_$LG.py" "$D/"
FIN=$(ffmpeg -i "$D/voz-$LG.mp3" -af silencedetect=n=-45dB:d=0.1 -f null - 2>&1 | grep -o "silence_start: [0-9.]*" | tail -1 | awk '{print $2}')
ffmpeg -i "$D/voz-$LG.mp3" -af silencedetect=n=-40dB:d=0.15 -f null - 2>&1 | grep -o "silence_\(start\|end\): [0-9.]*" | awk '{print $2}' | paste -sd' ' > "$D/pausas-$LG.txt"
python3 -I - "$D/doblaje.json" "$LG" "$FIN" <<'E'
import json, sys
p, lg, fin = sys.argv[1], sys.argv[2], float(sys.argv[3])
d = json.load(open(p, encoding="utf-8")); d[lg]["fin"] = fin
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
E
python3 -I doblar.py "$D" "$LG" > /dev/null
(cd "$D" && python3 -I "render_short_$LG.py" x x x x x --texto > "texto-$LG.txt" && python3 -I "alinear_$LG.py" "pausas-$LG.txt" "$FIN" "texto-$LG.txt" "palabras-$LG.json" | grep -v ritmo)
echo "duración $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$D/voz-$LG.mp3") s · fin de voz $FIN s"
