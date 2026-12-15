#!/usr/bin/env python3
"""Primeiro corte de pausas com auto-editor, calibrando o limiar.

Uso:
  python auto_editor_primeiro_corte.py VIDEO SAIDA.mp4 \
      [--auto-editor CAMINHO] [--limiar 0.10] [--margem 0.25]

Sem --limiar, testa limiares em modo preview e escolhe o menor limiar
que reduz pelo menos 5% sem passar de 15% de redução; se nenhum servir,
para e mostra a tabela para decisão humana. Nunca usa o padrão cego:
em take externo com ruído ambiente ele pode não cortar nada.
"""
import argparse
import re
import shutil
import subprocess
import sys


def duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def preview(binary, video, threshold, margin):
    cmd = [binary, video, "--edit", f"audio:threshold={threshold}",
           "--margin", f"{margin}s", "--preview"]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    text = proc.stdout + proc.stderr
    # auto-editor 31 imprime: "- output:    0:01:07.31  (2020) 89.98%"
    match = re.search(r"-\s*output:\s*(?:(\d+):)?(\d+):(\d+(?:\.\d+)?)", text)
    if match:
        hours = int(match.group(1) or 0)
        predicted = hours * 3600 + int(match.group(2)) * 60 + float(match.group(3))
        return text.strip(), predicted
    return text.strip(), None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("video")
    parser.add_argument("saida")
    parser.add_argument("--auto-editor", default=shutil.which("auto-editor"))
    parser.add_argument("--limiar", type=float, default=None)
    parser.add_argument("--margem", type=float, default=0.25)
    args = parser.parse_args()
    if not args.auto_editor:
        raise SystemExit("auto-editor não encontrado; instale isolado ou passe --auto-editor")

    original = duration(args.video)
    threshold = args.limiar
    if threshold is None:
        print(f"Duração original: {original:.2f}s")
        chosen = None
        for candidate in (0.06, 0.08, 0.10, 0.12):
            text, predicted = preview(
                args.auto_editor, args.video, candidate, args.margem)
            print(f"\nlimiar {candidate:.2f}: {text[-500:]}")
            if predicted:
                reduction = 1 - predicted / original
                print(f"previsto {predicted:.2f}s, redução {reduction:.1%}")
                if chosen is None and 0.05 <= reduction <= 0.15:
                    chosen = candidate
        if chosen is None:
            raise SystemExit(
                "Nenhum limiar caiu na faixa segura de 5–15%; "
                "decida ouvindo o take e rode com --limiar")
        threshold = chosen
    print(f"Renderizando com limiar {threshold:.2f}, margem {args.margem:.2f}s")
    cmd = [args.auto_editor, args.video,
           "--edit", f"audio:threshold={threshold}",
           "--margin", f"{args.margem}s",
           "-c:v", "libx264", "--preset", "veryfast", "-crf", "20",
           "--pix-fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
           "-o", args.saida]
    proc = subprocess.run(cmd)
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)
    final = duration(args.saida)
    print(f"Original {original:.2f}s -> {final:.2f}s "
          f"({original - final:.2f}s removidos, {(1 - final / original):.1%})")
    print("Confira transcrição e ouça os cortes antes de usar.")


if __name__ == "__main__":
    main()
