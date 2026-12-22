#!/usr/bin/env python3
# ROTEIRO HISTÓRICO DE TESTE — NÃO É COPY APROVADA.
# CTA "Chama no direct" = CTA de teste, sem fluxo de venda ativo.
"""Pôster 3D longo v2 — Kit Banho de Ervas (5 cenas, ~34,6s, 1080x1920, 60fps).

Reaproveita camadas/helpers da v1 (render_poster.py) + close-ups gerados das
ervas. Renderiza vídeo MUDO; a narração placeholder + trilha são mixadas
depois (audio-v2/mixar.sh), para a voz do Levy entrar trocando um arquivo.
"""
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from render_poster import (  # noqa: E402
    CREAM, GOLD, GOLD_SOFT, H, SANS, SANS_BOLD, SERIF_BLACK, SERIF_BOLD_IT, W,
    build_background, build_shadow, clamp01, ease_out, paste_layer, seg,
    text_layer,
)

ASSETS = ROOT / "assets"
ASSETS2 = ROOT / "assets-v2"
OUT = ROOT / "output-v2"
OUT.mkdir(exist_ok=True)

FPS = 60
DUR = 34.6
NFRAMES = int(FPS * DUR)

# Timeline (voz placeholder speed 110 + atempo 1.07 na mixagem; respiro 0,4s)
# inícios da voz por cena e fronteiras visuais (meio do respiro)
VOICE_START = [0.35, 5.72, 11.26, 16.40, 22.22]
VOICE_DUR = [4.97, 5.14, 4.74, 5.42, 11.50]
BOUNDS = [0.0, 5.52, 11.06, 16.20, 22.02, DUR]


# --- cache de resize: escala quantizada evita redimensionar camadas
# grandes (fundo, close-ups, produto) a cada frame ---
_resize_cache = {}
_orig_paste = paste_layer

def paste_layer(canvas, layer, cx, cy, scale=1.0, alpha=1.0):
    if alpha <= 0.003:
        return
    qscale = round(scale / 0.004) * 0.004
    nw = max(1, round(layer.width * qscale))
    nh = max(1, round(layer.height * qscale))
    key = (id(layer), nw, nh)
    img = _resize_cache.get(key)
    if img is None:
        if len(_resize_cache) > 400:
            _resize_cache.clear()
        img = layer.resize((nw, nh), Image.BICUBIC)
        _resize_cache[key] = img
    if alpha < 0.999:
        img = img.copy()
        img.putalpha(img.getchannel("A").point(lambda v: int(v * alpha)))
    canvas.alpha_composite(img, (round(cx - nw / 2), round(cy - nh / 2)))

CAPTIONS = [
    ["Chegou em casa pesado,", "com a cabeça cheia?", "e aquele peso no corpo."],
    ["O Kit Banho de Ervas", "junta os dois banhos:", "limpeza e abertura de caminhos."],
    ["Primeiro a arruda:", "limpa, descarrega", "e tira esse peso do corpo."],
    ["Depois, alecrim e louro", "abrem caminhos:", "para abertura de caminhos, do jeito tradicional."],
    ["Ferveu, desligou,", "pôs as ervas,", "esperou amornar",
     "e jogou do pescoço para baixo.", "Limpeza primeiro,",
     "caminho aberto depois.", "Kit Banho de Ervas,", "do Toque de Axé.",
     "Chama no direct."],
]


def caption_windows():
    """Janelas (start,end,texto) proporcionais às palavras dentro da voz."""
    wins = []
    for si, chunks in enumerate(CAPTIONS):
        total = sum(len(c.split()) for c in chunks)
        t = VOICE_START[si]
        for c in chunks:
            d = VOICE_DUR[si] * len(c.split()) / total
            wins.append((t, t + d, c))
            t += d
    return wins


def cover(img, w=W, h=H):
    scale = max(w / img.width, h / img.height)
    return img.resize((round(img.width * scale), round(img.height * scale)),
                      Image.LANCZOS)


_GRAD = None

def gradient_top(canvas, height=760, strength=170):
    global _GRAD
    if _GRAD is None:
        grad = np.zeros((height, W, 4), dtype=np.uint8)
        grad[..., 3] = np.linspace(strength, 0, height).astype(np.uint8)[:, None]
        _GRAD = Image.fromarray(grad)
    canvas.alpha_composite(_GRAD, (0, 0))


def fade(t, a, b, c, d):
    """Sobe a->b, segura, desce c->d."""
    return seg(t, a, b) * (1 - seg(t, c, d))


class Scene:
    pass


def main():
    photo = Image.open(ASSETS / "foto-produto.png").convert("RGB")
    product = Image.open(ASSETS / "produto-rgba.png").convert("RGBA")
    product = product.crop(product.getchannel("A").getbbox())
    product = product.resize((900, round(product.height * 900 / product.width)),
                             Image.LANCZOS)
    # variante escura/dessaturada p/ cena 1 (o "peso")
    rgb = ImageEnhance.Color(product.convert("RGB")).enhance(0.45)
    rgb = ImageEnhance.Brightness(rgb).enhance(0.62)
    product_dark = rgb.convert("RGBA")
    product_dark.putalpha(product.getchannel("A"))

    bg = build_background(photo)
    shadow = build_shadow()
    arruda = cover(Image.open(
        ASSETS2 / "media-generation-close-arruda-0-df194df4-bcc0-4526-b066-e1bcb07061df.png"
    ).convert("RGBA"), 1180, 2100)
    alecrim = cover(Image.open(
        ASSETS2 / "media-generation-close-alecrim-louro-0-9bf5c82a-2395-426f-86b5-396c069dd447.png"
    ).convert("RGBA"), 1180, 2100)

    L = Scene()
    L.brand = text_layer("TOQUE DE AXÉ", SANS_BOLD, 44, GOLD, tracking=16)
    L.rule = Image.new("RGBA", (300, 4), GOLD + (255,))
    L.kit = text_layer("KIT", SANS_BOLD, 64, GOLD_SOFT, tracking=34)
    L.banho = text_layer("BANHO", SERIF_BLACK, 300, CREAM, tracking=2)
    L.banho_fit = 1006 / L.banho.width
    L.de_ervas = text_layer("de ervas", SERIF_BOLD_IT, 190, GOLD)
    L.support = text_layer("LIMPEZA E ABERTURA DE CAMINHOS", SANS_BOLD, 40,
                           CREAM, tracking=6)
    L.herbs = text_layer("arruda  ·  alecrim  ·  louro", SANS, 42,
                         (196, 205, 180))
    L.pesado = text_layer("PESADO?", SERIF_BLACK, 270, CREAM, tracking=2)
    L.pesado_fit = 1006 / L.pesado.width
    L.cabeca = text_layer("cabeça cheia?", SERIF_BOLD_IT, 150, GOLD)
    L.arruda_tag = text_layer("A R R U D A", SANS_BOLD, 46, GOLD, tracking=10)
    L.limpeza = text_layer("LIMPEZA", SERIF_BLACK, 250, CREAM, tracking=2)
    L.limpeza_fit = 1006 / L.limpeza.width
    L.descarrego = text_layer("e descarrego", SERIF_BOLD_IT, 140, GOLD)
    L.alecrim_tag = text_layer("ALECRIM + LOURO", SANS_BOLD, 46, GOLD,
                               tracking=10)
    L.caminhos = text_layer("CAMINHOS", SERIF_BLACK, 215, CREAM, tracking=2)
    L.caminhos_fit = 1006 / L.caminhos.width
    L.abertos = text_layer("abertos", SERIF_BOLD_IT, 170, GOLD)
    L.preparo = text_layer("PREPARO SIMPLES", SANS_BOLD, 48, GOLD, tracking=10)
    L.steps = [
        text_layer("1 · Ferve a água e desliga", SANS_BOLD, 52, CREAM),
        text_layer("2 · Põe as ervas,", SANS_BOLD, 52, CREAM),
        text_layer("     espera amornar", SANS_BOLD, 52, CREAM),
        text_layer("3 · Joga do pescoço", SANS_BOLD, 52, CREAM),
        text_layer("     para baixo", SANS_BOLD, 52, CREAM),
    ]
    L.tag1 = text_layer("Limpeza primeiro.", SERIF_BLACK, 118, CREAM)
    L.tag2 = text_layer("Caminho aberto depois.", SERIF_BOLD_IT, 104, GOLD)
    L.cta = text_layer("Chama no direct", SANS_BOLD, 58, (20, 26, 18))

    rng = np.random.default_rng(11)
    motes = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.2, 3.4),
              rng.uniform(6, 20), rng.uniform(0, 6.28)) for _ in range(90)]

    cap_layers = {}
    for _, _, txt in caption_windows():
        if txt not in cap_layers:
            cap_layers[txt] = text_layer(txt, SANS_BOLD, 46, (255, 250, 238),
                                         stroke=2, stroke_color=(10, 16, 12))

    def poster(canvas, t, lt, sway, prod_img, big, big_fit, front,
               show_brand=True, prod_cx=W / 2, prod_cy=1065, prod_scale=1.0,
               support=True):
        p = clamp01(lt / 6)
        if show_brand:
            a = seg(lt, 0.1, 0.9)
            paste_layer(canvas, L.brand, W / 2, 168 - 24 * (1 - a), alpha=a)
            paste_layer(canvas, L.rule, W / 2, 228, scale=0.4 + 0.6 * a,
                        alpha=a)
            a = seg(lt, 0.3, 1.1)
            paste_layer(canvas, L.kit, W / 2 + sway * 0.5, 322 - 30 * (1 - a),
                        alpha=a)
        a = seg(lt, 0.35, 1.3)
        paste_layer(canvas, big, W / 2 + sway * 0.7, 528 + 46 * (1 - a),
                    scale=big_fit * (0.94 + 0.05 * ease_out(p)) * (0.96 + 0.04 * a),
                    alpha=0.96 * a)
        a = seg(lt, 0.2, 1.2)
        float_y = math.sin(t * 1.15) * 9
        paste_layer(canvas, shadow, prod_cx, prod_cy + 560 * prod_scale,
                    scale=prod_scale * (1.0 - 0.03 * math.sin(t * 1.15)),
                    alpha=0.85 * a)
        paste_layer(canvas, prod_img, prod_cx - sway * prod_scale,
                    prod_cy + 60 * (1 - a) + float_y,
                    scale=prod_scale * (0.965 + 0.045 * ease_out(p)) * (0.97 + 0.03 * a),
                    alpha=a)
        a = seg(lt, 0.9, 1.9)
        fit = min(1.0, 990 / front.width)
        paste_layer(canvas, front, W / 2 - sway * 1.5, 1470 + 54 * (1 - a),
                    scale=fit * (1.10 - 0.10 * a), alpha=a)
        if support:
            a = seg(lt, 1.5, 2.3)
            paste_layer(canvas, L.support, W / 2, 1732 + 26 * (1 - a), alpha=a)
            a = seg(lt, 1.8, 2.6)
            paste_layer(canvas, L.herbs, W / 2, 1802 + 20 * (1 - a), alpha=a)

    def herb_scene(canvas, t, lt, sway, img, tag, big, big_fit, front,
                   dur):
        p = clamp01(lt / dur)
        paste_layer(canvas, img, W / 2 - sway * 0.6, H / 2 + 30,
                    scale=0.94 + 0.07 * ease_out(p))
        gradient_top(canvas)
        a = seg(lt, 0.15, 0.9)
        paste_layer(canvas, tag, W / 2, 300 - 26 * (1 - a), alpha=a)
        a = seg(lt, 0.35, 1.25)
        paste_layer(canvas, big, W / 2 + sway * 0.7, 500 + 44 * (1 - a),
                    scale=big_fit * (0.96 + 0.04 * a), alpha=0.97 * a)
        a = seg(lt, 0.95, 1.85)
        paste_layer(canvas, front, W / 2 - sway * 1.2, 690 + 40 * (1 - a),
                    scale=1.08 - 0.08 * a, alpha=a)

    def scene_frame(si, t):
        lt = t - BOUNDS[si]
        dur = BOUNDS[si + 1] - BOUNDS[si]
        sway = math.sin(t * 0.55) * 10
        canvas = Image.new("RGBA", (W, H), (8, 14, 11, 255))
        if si in (0, 1, 4):
            paste_layer(canvas, bg, W / 2 - sway * 0.4, H / 2,
                        scale=0.86 + 0.07 * ease_out(clamp01(lt / dur)))
        if si == 0:
            poster(canvas, t, lt, sway, product_dark, L.pesado, L.pesado_fit,
                   L.cabeca, support=False)
        elif si == 1:
            poster(canvas, t, lt, sway, product, L.banho, L.banho_fit,
                   L.de_ervas)
        elif si == 2:
            herb_scene(canvas, t, lt, sway, arruda, L.arruda_tag, L.limpeza,
                       L.limpeza_fit, L.descarrego, dur)
        elif si == 3:
            herb_scene(canvas, t, lt, sway, alecrim, L.alecrim_tag,
                       L.caminhos, L.caminhos_fit, L.abertos, dur)
        else:
            # Cena 5: passos (0-6,2s locais) -> frase (6,2-9,2) -> end card
            a_steps = fade(lt, 0.1, 0.8, 4.9, 5.5)
            a_tag = fade(lt, 5.2, 5.9, 7.2, 7.8)
            a_end = seg(lt, 7.5, 8.3)
            if a_steps > 0.003:
                a = seg(lt, 0.1, 0.8) * a_steps
                paste_layer(canvas, L.preparo, W / 2, 300, alpha=a)
                step_times = [(0.3, [0]), (1.2, [1, 2]), (3.4, [3, 4])]
                y = 560
                for st, idxs in step_times:
                    aa = seg(lt, st, st + 0.6) * a_steps
                    for ix in idxs:
                        lay = L.steps[ix]
                        paste_layer(canvas, lay, 110 + lay.width / 2, y,
                                    alpha=aa)
                        y += 92
                    y += 46
                paste_layer(canvas, shadow, 790, 1300 + 560 * 0.64,
                            scale=0.64, alpha=0.7 * a_steps)
                paste_layer(canvas, product, 790 - sway, 1300,
                            scale=0.64, alpha=a_steps)
            if a_tag > 0.003:
                poster(canvas, t, lt - 5.2, sway, product, L.banho,
                       L.banho_fit, L.de_ervas, support=False)
                paste_layer(canvas, L.tag1, W / 2, 1600,
                            scale=min(1.0, 980 / L.tag1.width), alpha=a_tag)
                paste_layer(canvas, L.tag2, W / 2, 1735,
                            scale=min(1.0, 980 / L.tag2.width), alpha=a_tag)
            if a_end > 0.003:
                end = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                poster(end, t, lt - 7.5, sway, product, L.banho,
                       L.banho_fit, L.de_ervas, support=False)
                # CTA em pílula dourada
                cta_y = 1760
                pill = Image.new("RGBA", (560, 116), (0, 0, 0, 0))
                pd = ImageDraw.Draw(pill)
                pd.rounded_rectangle([2, 2, 558, 114], radius=58,
                                     fill=GOLD + (255,))
                paste_layer(end, pill, W / 2, cta_y, alpha=1)
                paste_layer(end, L.cta, W / 2, cta_y + 4, alpha=1)
                a = seg(lt, 8.6, 9.4)
                paste_layer(end, L.herbs, W / 2, 1872, alpha=a)
                if a_end < 0.999:
                    al = end.getchannel("A").point(
                        lambda v: int(v * a_end))
                    end.putalpha(al)
                canvas.alpha_composite(end)
        return canvas

    wins = caption_windows()
    out_mp4 = OUT / "poster-longo-mudo.mp4"
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
           "-preset", "veryfast", "-profile:v", "high",
           "-movflags", "+faststart", str(out_mp4)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    for i in range(NFRAMES):
        t = i / FPS
        si = max(s for s in range(5) if t >= BOUNDS[s])
        canvas = scene_frame(si, t)
        # crossfade de entrada da cena
        lt = t - BOUNDS[si]
        if si > 0 and lt < 0.45:
            prev = scene_frame(si - 1, t)
            canvas = Image.blend(prev, canvas, ease_out(lt / 0.45))
        # poeira dourada
        sway = math.sin(t * 0.55) * 10
        d = ImageDraw.Draw(canvas)
        for x0, y0, r, speed, phase in motes:
            y = (y0 - t * speed) % H
            x = x0 + math.sin(t * 0.7 + phase) * 14 - sway * 1.8
            tw = 0.35 + 0.65 * abs(math.sin(t * 0.9 + phase))
            d.ellipse([x - r, y - r, x + r, y + r],
                      fill=(232, 200, 140, int(52 * tw)))
        # legenda queimada (pílula escura, centro-baixo)
        for a, b, txt in wins:
            if txt in ("Limpeza primeiro,", "caminho aberto depois.",
                       "Chama no direct."):
                continue  # texto já está grande na tela (tipografia cinética)
            if a <= t < b:
                lay = cap_layers[txt]
                fade_a = clamp01(min((t - a) / 0.12, (b - t) / 0.12, 1))
                pw, ph = lay.width + 56, lay.height + 30
                pill = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
                pd = ImageDraw.Draw(pill)
                pd.rounded_rectangle([1, 1, pw - 2, ph - 2], radius=ph // 2,
                                     fill=(6, 12, 9, int(168 * fade_a)))
                paste_layer(canvas, pill, W / 2, 1622)
                paste_layer(canvas, lay, W / 2, 1622, alpha=fade_a)
                break
        proc.stdin.write(canvas.convert("RGB").tobytes())
        if i % 300 == 0:
            print(f"frame {i}/{NFRAMES} t={t:.1f}", flush=True)

    proc.stdin.close()
    proc.wait()
    print("OK", out_mp4, "rc=", proc.returncode)


if __name__ == "__main__":
    main()
