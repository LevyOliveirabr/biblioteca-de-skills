#!/usr/bin/env bash
# Mixa narração (ex.: mp3 do ElevenLabs com a voz clonada do Levy) + trilha
# original sobre o vídeo mudo renderizado pelo Remotion.
#
# Uso (a partir de ~/workspace/teste-motion-design/):
#   scripts/mixar-audio.sh <video-mudo.mp4> <narracao.mp3> <saida.mp4> [duracao_segundos]
#
# Exemplo (voz clonada, versão 20s):
#   scripts/mixar-audio.sh out/reel-contador-20s-mudo.mp4 audio/voz-levy-contador.mp3 \
#     ~/workspace/your_files/teste-motion-design/reel-contador-20s-voz-levy.mp4 20
#
# A narração é centralizada no vídeo (silêncio curto no início/fim).
# Se a narração for mais longa que o vídeo, o script avisa e para —
# nesse caso, alongue duracaoSegundos/limitesCenas no variants/*.json.
set -euo pipefail
VIDEO="${1:?informe o vídeo mudo}"
VOICE="${2:?informe o mp3 da narração}"
OUT="${3:?informe o arquivo de saída}"
DUR="${4:-20}"
DIR="$(cd "$(dirname "$0")/.." && pwd)"
MUSIC="$DIR/audio/trilha-${DUR}s.wav"
[ -f "$MUSIC" ] || MUSIC="$DIR/audio/trilha.wav"
[ -f "$MUSIC" ] || MUSIC="$DIR/audio/trilha-original.wav"
[ -f "$MUSIC" ] || { echo "ERRO: nenhuma trilha encontrada em $DIR/audio/ (procurei trilha-${DUR}s.wav, trilha.wav e trilha-original.wav)" >&2; exit 1; }

VOICE_DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VOICE")
DELAY_MS=$(python3 -c "
dur=float('$DUR'); v=float('$VOICE_DUR')
if v > dur - 0.4:
    raise SystemExit(f'ERRO: narração de {v:.2f}s não cabe em vídeo de {dur:.0f}s. Alongue o template ou encurte o roteiro.')
print(max(300, int((dur - v) / 2 * 1000)))
")
FADE_OUT_START=$(python3 -c "print(float('$DUR') - 0.8)")
echo "Narração: ${VOICE_DUR}s | atraso inicial: ${DELAY_MS}ms | trilha: $MUSIC"

ffmpeg -y -v error -i "$VIDEO" -i "$VOICE" -stream_loop -1 -i "$MUSIC" \
  -filter_complex "[1:a]aresample=48000,pan=stereo|c0=c0|c1=c0,adelay=${DELAY_MS}|${DELAY_MS},volume=3dB,apad[voice];[2:a]atrim=0:${DUR},volume=-21dB,afade=t=in:st=0:d=0.3,afade=t=out:st=${FADE_OUT_START}:d=0.8[music];[voice][music]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.89[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 160k -t "$DUR" -movflags +faststart \
  "$OUT"
echo "OK: $OUT"
