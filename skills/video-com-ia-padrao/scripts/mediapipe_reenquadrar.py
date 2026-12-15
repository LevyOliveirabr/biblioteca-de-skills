#!/usr/bin/env python3
"""Reenquadra vídeo vertical pelo rosto com MediaPipe Face Landmarker.

Uso:
  python mediapipe_reenquadrar.py VIDEO MODELO.task SAIDA.mp4 \
      [--inicio 0] [--fim SEGUNDOS] [--stats estatisticas.json]

A saída é vídeo sem áudio em 720x1280. Muxe depois com o áudio original
do mesmo trecho. Processa localmente; nenhum frame sai da máquina.
"""
import argparse
import json
import math
import statistics
import time
from pathlib import Path

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("video")
    parser.add_argument("modelo")
    parser.add_argument("saida")
    parser.add_argument("--inicio", type=float, default=0.0)
    parser.add_argument("--fim", type=float, default=None)
    parser.add_argument("--stats", default=None)
    parser.add_argument("--zoom", type=float, default=0.82,
                        help="largura do recorte como fração do original")
    args = parser.parse_args()

    cap = cv2.VideoCapture(args.video)
    if not cap.isOpened():
        raise SystemExit(f"Não abriu o vídeo: {args.video}")
    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    if fps <= 0 or width <= 0 or height <= 0:
        raise SystemExit("Metadados de vídeo inválidos")

    options = vision.FaceLandmarkerOptions(
        base_options=python.BaseOptions(model_asset_path=args.modelo),
        running_mode=vision.RunningMode.VIDEO,
        num_faces=1,
        min_face_detection_confidence=0.5,
        min_face_presence_confidence=0.5,
        min_tracking_confidence=0.5,
    )

    step = max(1, round(fps / 10))  # 10 amostras/s
    rows = []
    centers = {}
    mouth_y = {}
    start = time.time()
    frame_idx = 0
    with vision.FaceLandmarker.create_from_options(options) as landmarker:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            if frame_idx % step == 0:
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
                result = landmarker.detect_for_video(
                    image, int(frame_idx * 1000 / fps))
                t = frame_idx / fps
                if result.face_landmarks:
                    lm = result.face_landmarks[0]
                    xs = [p.x for p in lm]
                    ys = [p.y for p in lm]
                    centers[frame_idx] = ((min(xs) + max(xs)) / 2,
                                          (min(ys) + max(ys)) / 2)
                    mouth_y[frame_idx] = (lm[13].y + lm[14].y) / 2
                    rows.append({"tempo_s": round(t, 3), "detectado": 1,
                                 "pontos": len(lm),
                                 "centro_x": centers[frame_idx][0],
                                 "centro_y": centers[frame_idx][1],
                                 "boca_y": mouth_y[frame_idx]})
                else:
                    rows.append({"tempo_s": round(t, 3), "detectado": 0,
                                 "pontos": 0})
            frame_idx += 1
    cap.release()
    elapsed = time.time() - start
    detected = [r for r in rows if r["detectado"]]
    if not detected:
        raise SystemExit("Nenhum rosto detectado; não reenquadrar às cegas")

    sample_frames = sorted(centers)
    sample_centers = np.array([centers[i] for i in sample_frames], dtype=float)
    smooth = {}
    sx = sy = None
    for idx in range(total):
        cx = float(np.interp(idx, sample_frames, sample_centers[:, 0]))
        cy = float(np.interp(idx, sample_frames, sample_centers[:, 1]))
        if sx is None:
            sx, sy = cx, cy
        else:
            alpha = 0.08
            sx = alpha * cx + (1 - alpha) * sx
            sy = alpha * cy + (1 - alpha) * sy
        smooth[idx] = (sx, sy)

    crop_w = min(width, max(2, int(width * args.zoom)))
    crop_h = min(height, int(crop_w * 16 / 9))
    if crop_h >= height:
        crop_h = height
        crop_w = min(width, int(crop_h * 9 / 16))

    def reframed(frame, idx):
        cx, cy = smooth[idx]
        center_x = cx * width
        center_y = cy * height + crop_h * 0.08  # rosto acima do centro
        x0 = int(np.clip(center_x - crop_w / 2, 0, width - crop_w))
        y0 = int(np.clip(center_y - crop_h / 2, 0, height - crop_h))
        crop = frame[y0:y0 + crop_h, x0:x0 + crop_w]
        return cv2.resize(crop, (720, 1280), interpolation=cv2.INTER_CUBIC)

    fim = args.fim if args.fim is not None else total / fps
    Path(args.saida).parent.mkdir(parents=True, exist_ok=True)
    writer = cv2.VideoWriter(
        args.saida, cv2.VideoWriter_fourcc(*"mp4v"), fps, (720, 1280))
    cap = cv2.VideoCapture(args.video)
    frame_idx = 0
    written = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        t = frame_idx / fps
        if args.inicio <= t <= fim:
            writer.write(reframed(frame, frame_idx))
            written += 1
        frame_idx += 1
    cap.release()
    writer.release()

    jumps = []
    for a, b in zip(detected, detected[1:]):
        if b["tempo_s"] - a["tempo_s"] <= 0.25:
            jumps.append(math.hypot(b["centro_x"] - a["centro_x"],
                                    b["centro_y"] - a["centro_y"]))
    stats = {
        "video": args.video,
        "duracao_s": total / fps,
        "resolucao": [width, height],
        "fps": fps,
        "amostras": len(rows),
        "detectadas": len(detected),
        "taxa_deteccao": len(detected) / len(rows) if rows else 0,
        "falhas_tempos_s": [r["tempo_s"] for r in rows if not r["detectado"]],
        "tempo_analise_s": elapsed,
        "pontos_por_deteccao": sorted(set(r["pontos"] for r in detected)),
        "salto_centro_mediano": statistics.median(jumps) if jumps else None,
        "salto_centro_max": max(jumps) if jumps else None,
        "trecho_saida_s": [args.inicio, fim],
        "frames_saida": written,
        "saida": args.saida,
    }
    if args.stats:
        Path(args.stats).write_text(
            json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
