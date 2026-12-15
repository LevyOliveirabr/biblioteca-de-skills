#!/usr/bin/env python3
"""Trilhas originais sintetizadas localmente para o Caso 001 (custo zero)."""
import wave
from pathlib import Path
import numpy as np

SR = 48000
OUT = Path(__file__).resolve().parent
rng = np.random.default_rng(20261214)

def envelope(n, attack=0.01, release=0.25):
    t = np.arange(n) / SR
    env = np.minimum(1, t / max(attack, 1e-6))
    tail = np.clip((n / SR - t) / max(release, 1e-6), 0, 1)
    return env * tail

def add(buf, start, sound, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sound))
    if j <= i:
        return
    left = np.cos((pan + 1) * np.pi / 4)
    right = np.sin((pan + 1) * np.pi / 4)
    buf[i:j, 0] += sound[:j-i] * gain * left
    buf[i:j, 1] += sound[:j-i] * gain * right

def tone(freq, dur, kind='sine', decay=2.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    if kind == 'triangle':
        x = 2 * np.arcsin(np.sin(2*np.pi*freq*t)) / np.pi
    elif kind == 'felt':
        x = (np.sin(2*np.pi*freq*t) + .35*np.sin(4*np.pi*freq*t) + .12*np.sin(6*np.pi*freq*t)) / 1.47
    else:
        x = np.sin(2*np.pi*freq*t)
    return x * np.exp(-decay*t) * envelope(n, .008, min(.35, dur*.6))

def noise(dur, lowpass=18):
    n = int(dur * SR)
    x = rng.normal(0, 1, n)
    # média móvel simples = ruído mais macio, parecido com papel
    kernel = np.ones(lowpass) / lowpass
    x = np.convolve(x, kernel, mode='same')
    x /= max(1e-9, np.max(np.abs(x)))
    return x * envelope(n, .01, dur*.75)

def hit(dur=.22, freq=82):
    return tone(freq, dur, 'sine', 9) + .45*noise(dur, 8)

def finish(buf, name):
    peak = np.max(np.abs(buf)) or 1
    buf = buf / peak * .78
    pcm = (np.clip(buf, -1, 1) * 32767).astype('<i2')
    with wave.open(str(OUT / name), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(name, len(buf)/SR)

# Vox: cama baixa, impacto por cena, elevação final
buf = np.zeros((30*SR, 2))
for f, gain in [(110,.16),(164.81,.10),(220,.07)]:
    t = np.arange(len(buf))/SR
    add(buf, 0, np.sin(2*np.pi*f*t) * (0.75+0.25*np.sin(2*np.pi*.07*t)), gain)
for i in range(10):
    add(buf, i*3+.02, hit(.3, 76+i*3), .55, -.15 if i%2 else .15)
    add(buf, i*3+.08, noise(.16, 14), .16, .2 if i%2 else -.2)
for i, f in enumerate([220,261.63,329.63,440,523.25]):
    add(buf, 26.7+i*.42, tone(f, 1.4, 'felt', 1.5), .28, -.3+i*.15)
finish(buf, 'vox.wav')

# Papercraft: piano de feltro esparso + flaps de papel nos cues
buf = np.zeros((12*SR, 2))
notes = [261.63,329.63,392,493.88,587.33,659.25,783.99]
for i, start in enumerate(np.arange(.35, 11.4, .78)):
    add(buf, start, tone(notes[i % len(notes)], 1.7, 'felt', 1.35), .30, -.35+(i%5)*.17)
    if i % 2 == 0:
        add(buf, start+.39, tone(notes[(i+2) % len(notes)]/2, 1.9, 'felt', 1.1), .16, .25)
for start in [.25,1.15,2.35,3.45,4.75,6.0,7.2,8.6,10.2]:
    add(buf, start, noise(.34, 22), .22, rng.uniform(-.45,.45))
add(buf, 10.65, tone(523.25, 1.5, 'felt', 1.2), .34)
add(buf, 10.65, tone(783.99, 1.5, 'felt', 1.2), .20, .3)
finish(buf, 'papercraft.wav')

# One Take: poucos eventos, silêncio visual/sonoro perto dos 13–15 s
buf = np.zeros((18*SR, 2))
for start, freq, gain in [(0.12,196,.22),(1.15,98,.5),(2.1,261.63,.28),(4.25,329.63,.28),
                          (7.15,392,.28),(8.15,493.88,.24),(15.5,523.25,.34),
                          (15.82,587.33,.34),(16.14,659.25,.38),(16.45,783.99,.3)]:
    add(buf, start, tone(freq, 1.25, 'felt', 1.8), gain, -.15)
for start in [10.45,11.05,11.65,12.25]:
    add(buf, start, hit(.16, 132), .34, .18)
    add(buf, start+.03, tone(880, .35, 'sine', 5), .12, .3)
add(buf, 13.3, noise(1.8, 60), .035)  # vapor quase inaudível
finish(buf, 'onetake.wav')
