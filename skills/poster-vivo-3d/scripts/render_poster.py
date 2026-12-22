#!/usr/bin/env python3
# Fontes: defina a variável de ambiente FONTES_DIR com a pasta de fontes
# da sua máquina (ex.: /usr/share/fonts/truetype/noto/ no Linux).
# Sem FONTES_DIR, o script procura nas pastas padrão do sistema.
"""Pôster 3D animado (réplica local do método banana3-3d-poster).

Camadas: fundo (plate escuro) -> tipografia atrás -> produto RGBA ->
tipografia na frente -> partículas. Parallax/dolly suave, 1080x1920, 60fps.
Código próprio; nenhum script do repositório é executado.
"""
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

W, H, FPS, DUR = 1080, 1920, 60, 7.0
NFRAMES = int(FPS * DUR)

FONTES_PADRAO = [
    "/usr/share/fonts/truetype/noto",  # Linux (Debian/Ubuntu)
    "/usr/share/fonts/noto",  # Linux (Fedora/Arch)
    "/usr/local/share/fonts/noto",
    "/Library/Fonts",  # macOS
    os.path.expanduser("~/Library/Fonts"),
    os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts"),  # Windows
]
FONTES_NECESSARIAS = ("NotoSerif-Black.ttf", "NotoSerif-BoldItalic.ttf",
                      "NotoSans-Bold.ttf", "NotoSans-Regular.ttf")


def localizar_fontes():
    """Pasta das fontes Noto: FONTES_DIR, ou a primeira pasta padrão que tenha todas."""
    env = os.environ.get("FONTES_DIR")
    if env:
        pasta = Path(env).expanduser()
        faltando = [f for f in FONTES_NECESSARIAS if not (pasta / f).is_file()]
        if faltando:
            sys.exit(f"ERRO: FONTES_DIR={env} não contém: {', '.join(faltando)}. "
                     "Aponte FONTES_DIR para a pasta onde estão as fontes Noto "
                     "(Noto Serif e Noto Sans).")
        return pasta
    for cand in FONTES_PADRAO:
        pasta = Path(cand)
        if all((pasta / f).is_file() for f in FONTES_NECESSARIAS):
            return pasta
    sys.exit("ERRO: fontes Noto não encontradas. Defina FONTES_DIR com a pasta "
             "que contém NotoSerif-Black.ttf, NotoSerif-BoldItalic.ttf, "
             "NotoSans-Bold.ttf e NotoSans-Regular.ttf (ex.: "
             "FONTES_DIR=/usr/share/fonts/truetype/noto), ou instale as fontes "
             "Noto. Pastas verificadas: " + ", ".join(FONTES_PADRAO))


FONTES = localizar_fontes()
SERIF_BLACK = str(FONTES / "NotoSerif-Black.ttf")
SERIF_BOLD_IT = str(FONTES / "NotoSerif-BoldItalic.ttf")
SANS_BOLD = str(FONTES / "NotoSans-Bold.ttf")
SANS = str(FONTES / "NotoSans-Regular.ttf")

CREAM = (243, 234, 214)
GOLD = (216, 178, 106)
GOLD_SOFT = (190, 158, 96)


def ease_out(t):
    return 1 - (1 - t) ** 3


def clamp01(t):
    return max(0.0, min(1.0, t))


def seg(t, a, b):
    """0 antes de a, 1 depois de b, ease-out entre."""
    return ease_out(clamp01((t - a) / (b - a)))


def text_layer(text, font_path, size, color, tracking=0, stroke=0, stroke_color=None):
    font = ImageFont.truetype(font_path, size)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    widths = []
    for ch in text:
        bbox = tmp.textbbox((0, 0), ch, font=font, stroke_width=stroke)
        widths.append(bbox[2] - bbox[0])
    total_w = sum(widths) + tracking * (len(text) - 1) + stroke * 2
    asc, desc = font.getmetrics()
    img = Image.new("RGBA", (total_w + 8, asc + desc + stroke * 2 + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x = 4 + stroke
    for ch, wch in zip(text, widths):
        bbox = tmp.textbbox((0, 0), ch, font=font, stroke_width=stroke)
        d.text((x - bbox[0], 4 + stroke), ch, font=font, fill=color + (255,),
               stroke_width=stroke, stroke_fill=(stroke_color or color) + (255,))
        x += wch + tracking
    return img


def build_background(photo):
    """Plate de fundo: foto escurecida, borrada e com vinheta (cover 1080x1920+)."""
    scale = max((W * 1.25) / photo.width, (H * 1.25) / photo.height)
    bg = photo.resize((round(photo.width * scale), round(photo.height * scale)),
                      Image.LANCZOS).convert("RGB")
    bg = bg.filter(ImageFilter.GaussianBlur(42))
    arr = np.asarray(bg).astype(np.float32)
    arr *= np.array([0.30, 0.40, 0.35], dtype=np.float32)  # escurece + tom verde
    # spotlight quente no topo-centro
    yy, xx = np.mgrid[0:bg.height, 0:bg.width]
    cx, cy = bg.width * 0.5, bg.height * 0.30
    dist = np.sqrt(((xx - cx) / (bg.width * 0.75)) ** 2 +
                   ((yy - cy) / (bg.height * 0.55)) ** 2)
    glow = np.clip(1 - dist, 0, 1) ** 2 * 46
    arr[..., 0] += glow
    arr[..., 1] += glow * 0.82
    arr[..., 2] += glow * 0.45
    # vinheta
    dist2 = np.sqrt(((xx - bg.width / 2) / (bg.width * 0.72)) ** 2 +
                    ((yy - bg.height / 2) / (bg.height * 0.62)) ** 2)
    arr *= np.clip(1.15 - 0.55 * dist2 ** 2, 0.35, 1.0)[..., None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")


def build_shadow(w=820, h=130):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([10, 10, w - 10, h - 10], fill=(0, 0, 0, 190))
    return img.filter(ImageFilter.GaussianBlur(28))


def paste_layer(canvas, layer, cx, cy, scale=1.0, alpha=1.0):
    if alpha <= 0.003:
        return
    nw, nh = max(1, round(layer.width * scale)), max(1, round(layer.height * scale))
    img = layer.resize((nw, nh), Image.BICUBIC)
    if alpha < 0.999:
        a = img.getchannel("A").point(lambda v: int(v * alpha))
        img.putalpha(a)
    canvas.alpha_composite(img, (round(cx - nw / 2), round(cy - nh / 2)))


def main():
    photo = Image.open(ASSETS / "foto-produto.png").convert("RGB")
    product = Image.open(ASSETS / "produto-rgba.png").convert("RGBA")
    # recorta bbox do produto e escala p/ largura-alvo
    bbox = product.getchannel("A").getbbox()
    product = product.crop(bbox)
    target_w = 900
    product = product.resize(
        (target_w, round(product.height * target_w / product.width)), Image.LANCZOS)
    print(f"produto recortado: {product.size}", flush=True)

    bg = build_background(photo)
    shadow = build_shadow()

    brand = text_layer("TOQUE DE AXÉ", SANS_BOLD, 44, GOLD, tracking=16)
    kit = text_layer("KIT", SANS_BOLD, 64, GOLD_SOFT, tracking=34)
    banho = text_layer("BANHO", SERIF_BLACK, 300, CREAM, tracking=2)
    banho_fit = 1006 / banho.width  # título inteiro dentro do quadro
    de_ervas = text_layer("de ervas", SERIF_BOLD_IT, 190, GOLD)
    support = text_layer("LIMPEZA E ABERTURA DE CAMINHOS", SANS_BOLD, 40, CREAM, tracking=6)
    herbs = text_layer("arruda  ·  alecrim  ·  louro", SANS, 42, (196, 205, 180))
    rule = Image.new("RGBA", (300, 4), GOLD + (255,))

    # partículas de poeira dourada
    rng = np.random.default_rng(7)
    motes = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.2, 3.4),
              rng.uniform(6, 20), rng.uniform(0, 6.28)) for _ in range(90)]

    # trilha ambiente original simples (pad senoidal, bem baixa)
    sr = 44100
    tt = np.arange(int(sr * DUR)) / sr
    audio = np.zeros_like(tt)
    for f, g in [(110.0, 0.30), (164.81, 0.20), (220.0, 0.16), (261.63, 0.10), (329.63, 0.07)]:
        audio += g * np.sin(2 * np.pi * f * tt) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.11 * tt + f))
    env = np.minimum(1, tt / 1.2) * np.minimum(1, (DUR - tt) / 1.6)
    audio = (audio * env * 0.16 * 32767).astype(np.int16)
    stereo = np.repeat(audio[:, None], 2, axis=1)
    wav_path = OUT / "trilha.wav"
    import wave
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(stereo.tobytes())

    out_mp4 = OUT / "poster-3d-60fps.mp4"
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", str(wav_path),
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17",
           "-preset", "medium", "-profile:v", "high",
           "-c:a", "aac", "-b:a", "128k", "-shortest",
           "-movflags", "+faststart", str(out_mp4)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    poster_frame = None
    for i in range(NFRAMES):
        t = i / FPS
        p = t / DUR  # progresso 0..1
        sway = math.sin(t * 0.55) * 10  # deriva lateral da "câmera"
        canvas = Image.new("RGBA", (W, H), (8, 14, 11, 255))

        # fundo: dolly-in lento
        paste_layer(canvas, bg, W / 2 - sway * 0.4, H / 2,
                    scale=0.86 + 0.07 * ease_out(p))

        # marca + KIT (atrás, topo)
        a_brand = seg(t, 0.15, 1.0)
        paste_layer(canvas, brand, W / 2, 168 - 24 * (1 - a_brand), alpha=a_brand)
        paste_layer(canvas, rule, W / 2, 228, scale=0.4 + 0.6 * a_brand, alpha=a_brand)
        a_kit = seg(t, 0.35, 1.2)
        paste_layer(canvas, kit, W / 2 + sway * 0.5, 322 - 30 * (1 - a_kit), alpha=a_kit)

        # BANHO gigante atrás do produto
        a_banho = seg(t, 0.45, 1.5)
        paste_layer(canvas, banho, W / 2 + sway * 0.7,
                    528 + 46 * (1 - a_banho),
                    scale=banho_fit * (0.94 + 0.05 * ease_out(p)) * (0.96 + 0.04 * a_banho),
                    alpha=0.96 * a_banho)

        # sombra + produto flutuando
        a_prod = seg(t, 0.25, 1.4)
        float_y = math.sin(t * 1.15) * 9
        prod_cy = 1065 + 60 * (1 - a_prod) + float_y
        paste_layer(canvas, shadow, W / 2, 1625,
                    scale=1.0 - 0.03 * math.sin(t * 1.15),
                    alpha=0.85 * a_prod)
        paste_layer(canvas, product, W / 2 - sway,
                    prod_cy,
                    scale=(0.965 + 0.045 * ease_out(p)) * (0.97 + 0.03 * a_prod),
                    alpha=a_prod)

        # "de ervas" na frente, sobre as ervas do kit
        a_front = seg(t, 1.05, 2.1)
        paste_layer(canvas, de_ervas, W / 2 - sway * 1.5,
                    1470 + 54 * (1 - a_front),
                    scale=1.10 - 0.10 * a_front, alpha=a_front)

        # apoio + ervas
        a_sup = seg(t, 1.7, 2.6)
        paste_layer(canvas, support, W / 2, 1732 + 26 * (1 - a_sup), alpha=a_sup)
        a_herb = seg(t, 2.0, 2.9)
        paste_layer(canvas, herbs, W / 2, 1802 + 20 * (1 - a_herb), alpha=a_herb)

        # poeira dourada
        d = ImageDraw.Draw(canvas)
        for x0, y0, r, speed, phase in motes:
            y = (y0 - t * speed) % H
            x = x0 + math.sin(t * 0.7 + phase) * 14 - sway * 1.8
            tw = 0.35 + 0.65 * abs(math.sin(t * 0.9 + phase))
            d.ellipse([x - r, y - r, x + r, y + r],
                      fill=(232, 200, 140, int(58 * tw * seg(t, 0.4, 1.6))))

        frame = canvas.convert("RGB")
        if abs(t - 4.5) < 1 / FPS:
            poster_frame = frame.copy()
        proc.stdin.write(frame.tobytes())
        if i % 60 == 0:
            print(f"frame {i}/{NFRAMES}", flush=True)

    proc.stdin.close()
    proc.wait()
    if poster_frame is not None:
        poster_frame.save(OUT / "poster-frame.png")
    print("OK", out_mp4, "rc=", proc.returncode)


if __name__ == "__main__":
    sys.exit(main())
