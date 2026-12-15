#!/usr/bin/env python3
"""Transcreve um vídeo em português com timestamps por palavra.

Uso:
  ~/workspace/.venv-whisper/bin/python transcrever.py VIDEO.mp4 [saida.json]

Extrai o áudio com ffmpeg para float32 cru e alimenta o faster-whisper
com um array numpy, evitando o bug de decode do PyAV. O modelo small
fica em ~/workspace/models (baixa na primeira vez).
"""
import glob
import json
import subprocess
import sys
import tempfile

import numpy as np
from faster_whisper import WhisperModel


def main() -> None:
    video = sys.argv[1]
    saida = sys.argv[2] if len(sys.argv) > 2 else "transcricao.json"
    with tempfile.NamedTemporaryFile(suffix=".raw") as tmp:
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", video, "-vn",
             "-ac", "1", "-ar", "16000", "-f", "f32le", tmp.name],
            check=True,
        )
        audio = np.fromfile(tmp.name, dtype=np.float32)
    modelos = glob.glob(
        "/home/hatch/workspace/models/models--Systran--faster-whisper-small/snapshots/*"
    )
    modelo = WhisperModel(
        modelos[0] if modelos else "small",
        device="cpu",
        compute_type="int8",
        download_root="/home/hatch/workspace/models",
    )
    segmentos, _ = modelo.transcribe(
        audio, language="pt", vad_filter=True, word_timestamps=True
    )
    resultado = []
    for seg in segmentos:
        palavras = [
            {"inicio": round(w.start, 2), "fim": round(w.end, 2),
             "palavra": w.word.strip()}
            for w in seg.words
        ]
        print(f"[{seg.start:6.2f} -> {seg.end:6.2f}] {seg.text.strip()}")
        resultado.append({
            "inicio": round(seg.start, 2),
            "fim": round(seg.end, 2),
            "texto": seg.text.strip(),
            "palavras": palavras,
        })
    with open(saida, "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=1)
    print(f"Salvo em {saida}")


if __name__ == "__main__":
    main()
