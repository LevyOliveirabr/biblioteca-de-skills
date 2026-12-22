#!/usr/bin/env bash
# Troca a narração placeholder pela voz do Levy (gravada ou clonada no ElevenLabs).
# Uso: audio-v2/mixar-voz-levy.sh <narracao-levy.mp3> [saida.mp4]
# Sem [saida.mp4], grava em ${PROJETO_DIR:-.}/poster-3d-kit-banho-ervas-longo-voz-levy.mp4.
# Grave/cole o texto do roteiro mirando ~32-34s no total, com respiro curto
# entre as frases das cenas. As legendas queimadas seguem o ritmo do placeholder.
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
VOICE="${1:?informe o mp3 da narração do Levy}"
OUT="${2:-${PROJETO_DIR:-.}/poster-3d-kit-banho-ervas-longo-voz-levy.mp4}"  # saída padrão: pasta PROJETO_DIR (ou a pasta atual)
VIDEO_MUDO="$DIR/../output-v2/poster-longo-mudo.mp4"
TRILHA="$DIR/trilha-longo.wav"
[ -f "$VOICE" ] || { echo "ERRO: narração não encontrada: $VOICE" >&2; exit 1; }
[ -f "$VIDEO_MUDO" ] || { echo "ERRO: vídeo mudo não encontrado: $VIDEO_MUDO (renderize o render_v2.py antes)" >&2; exit 1; }
[ -f "$TRILHA" ] || { echo "ERRO: trilha não encontrada: $TRILHA" >&2; exit 1; }
VDUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VOICE")
python3 -c "
v=float('$VDUR')
print(f'Narração: {v:.1f}s (alvo 32-34s)')
if v > 34.0: print('AVISO: longa demais p/ o vídeo de 34,6s — regrave mais enxuto ou peça p/ alongar as cenas.')"
ffmpeg -y -v error -i "$VIDEO_MUDO" \
  -i "$VOICE" -i "$TRILHA" \
  -filter_complex "\
[1:a]aresample=48000,pan=stereo|c0=c0|c1=c0,adelay=350|350,volume=2dB,apad[voice];\
[2:a]aresample=48000,volume=-14dB[music];\
[voice][music]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.89[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 160k -t 34.6 \
  -movflags +faststart "$OUT"
echo "OK: $OUT"
