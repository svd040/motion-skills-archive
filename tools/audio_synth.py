#!/usr/bin/env python3
"""Звук кодом: синтез SFX и музыкальной подложки, расстановка по пикам, микс.

Использование как библиотеки:
    from audio_synth import *
    mix = Mix(duration=20)
    mix.music(bpm=120, sections=[(0,3.6,'full'),(3.6,10,'light'),(10,14.4,'full'),(14.4,20,'outro')])
    mix.place(slam(), 1.0)          # пик звука попадёт ровно на 1.0 с
    mix.write('mix.wav')            # затем loudnorm(...) до -14 LUFS

Пик — максимум огибающей звука, а не начало файла: так удар совпадает с кадром события.
"""
import json, subprocess
import numpy as np
import wave

SR = 48000
rng = np.random.default_rng(7)


def _t(d):
    return np.arange(int(SR * d)) / SR


def env(d, a=0.005, r=None):
    t = _t(d)
    r = r or d
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / (r / 5))
    return e


def lp(x, cutoff):
    """Простой однополюсный ФНЧ (cutoff может быть массивом)."""
    cutoff = np.broadcast_to(np.asarray(cutoff, float), x.shape)
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)):
        s = (1 - a[i]) * x[i] + a[i] * s
        y[i] = s
    return y


def bp(x, f, q=2.0):
    """Полосовой фильтр (biquad) с изменяемой центральной частотой."""
    f = np.broadcast_to(np.asarray(f, float), x.shape)
    y = np.zeros_like(x); x1 = x2 = y1 = y2 = 0.0
    for i in range(len(x)):
        w = 2 * np.pi * f[i] / SR; al = np.sin(w) / (2 * q); c = np.cos(w); a0 = 1 + al
        b0, b2 = al / a0, -al / a0; a1, a2 = -2 * c / a0, (1 - al) / a0
        yi = b0 * x[i] + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, x[i], y1, yi
        y[i] = yi
    return y


def norm(x, peak=0.9):
    m = np.max(np.abs(x)) or 1
    return x / m * peak


# ---------------- SFX ----------------
def pop(f0=900, f1=280, d=0.09):
    t = _t(d); f = f0 * (f1 / f0) ** (t / d)
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(d, 0.002, d * 0.8))


def slam(d=0.35):
    t = _t(d); f = 140 * (45 / 140) ** (t / d)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(d, 0.002, d)
    click = lp(rng.standard_normal(len(t)), 3500) * env(d, 0.001, 0.04)
    return norm(body + 0.6 * click)


def whoosh(d=0.45, f0=300, f1=3000, rev=False):
    t = _t(d); n = rng.standard_normal(len(t))
    f = f0 * (f1 / f0) ** (t / d)
    sh = np.sin(np.pi * t / d) ** 2
    if rev:
        sh = (t / d) ** 2.5 * (t < d * 0.97)
    return norm(bp(n, f, 1.2) * sh)


def tick(f=3200, d=0.03):
    t = _t(d)
    return norm(np.sin(2 * np.pi * f * t) * env(d, 0.0005, d) + 0.3 * rng.standard_normal(len(t)) * env(d, 0.0005, 0.005))


def key():
    return norm(tick(2400 + rng.integers(-300, 300), 0.04) + 0.5 * pop(500, 200, 0.05)[: int(SR * 0.04)])


def pour(d=1.0):
    t = _t(d); n = rng.standard_normal(len(t))
    gurgle = 1 + 0.6 * np.sin(2 * np.pi * (7 + 3 * np.sin(2 * np.pi * 0.7 * t)) * t)
    x = bp(n, 900 + 500 * np.sin(2 * np.pi * 3 * t), 1.5) * gurgle
    fade = np.minimum(1, t / 0.08) * np.minimum(1, (d - t) / 0.15)
    return norm(x * fade, 0.7)


def drip():
    d = 0.12; t = _t(d); f = 900 * (2600 / 900) ** (t / d)
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(d, 0.002, 0.1))


def air(d=1.2):
    t = _t(d); x = lp(rng.standard_normal(len(t)), 1200)
    return norm(x * np.sin(np.pi * t / d), 0.5)


def chime(f=880, d=1.6):
    t = _t(d)
    x = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * (2 + m)) for m, a in [(1, 1), (2, .5), (3, .3), (4.2, .15)])
    return norm(x * np.minimum(1, t / 0.003))


def shards(d=1.4, n=30):
    out = np.zeros(int(SR * d))
    for k in range(n):
        s = tick(2000 + 3000 * rng.random(), 0.025) * (0.3 + 0.5 * rng.random())
        i = int(SR * (k / n) * d * 0.95)
        out[i:i + len(s)] += s[: len(out) - i]
    return norm(out, 0.6)


# ---------------- музыка ----------------
def kick():
    d = 0.4; t = _t(d); f = 110 * (42 / 110) ** np.minimum(1, t / 0.12)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


def hat():
    d = 0.06; t = _t(d)
    return bp(rng.standard_normal(len(t)), 8000, 0.8) * np.exp(-t * 70)


def note(f, d, kind='saw'):
    t = _t(d)
    if kind == 'saw':
        x = sum(np.sin(2 * np.pi * f * h * t) / h for h in range(1, 8))
    else:
        x = np.sin(2 * np.pi * f * t)
    return x * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.05)


class Mix:
    def __init__(self, duration):
        self.n = int(SR * duration); self.mus = np.zeros(self.n); self.fx = np.zeros(self.n)

    def _add(self, buf, x, start, gain):
        i = int(start * SR)
        if i < 0:
            x = x[-i:]; i = 0
        j = min(self.n, i + len(x))
        if j > i:
            buf[i:j] += x[: j - i] * gain

    def place(self, sfx, at, gain=0.5):
        """Ставит звук так, чтобы его ПИК пришёлся на время at."""
        e = np.abs(sfx); w = int(SR * 0.005)
        e = np.convolve(e, np.ones(w) / w, 'same')
        peak = np.argmax(e) / SR
        self._add(self.fx, sfx, at - peak, gain)

    def music(self, bpm, sections, chords=((220, 261.6, 329.6), (174.6, 220, 261.6), (261.6, 329.6, 392), (196, 246.9, 293.7))):
        B = 60 / bpm
        for (a, b, mode) in sections:
            nb = int(round((b - a) / B))
            for k in range(nb):
                t = a + k * B
                bar = int(t / (4 * B)) % len(chords)
                if mode in ('full',) or (mode == 'light' and k % 2 == 0):
                    self._add(self.mus, kick(), t, 0.9)
                if mode in ('full', 'light'):
                    self._add(self.mus, hat(), t + B / 2, 0.25)
                if mode != 'outro' or k < 2:
                    self._add(self.mus, lp(note(chords[bar][0] / 2, B * 0.9), 600), t, 0.35)
                if k % 4 == 0:
                    pad = sum(note(f, 4 * B, 'sine') for f in chords[bar])
                    self._add(self.mus, pad, t, 0.12 if mode != 'outro' else 0.16)

    def write(self, path, music_gain=0.55, fx_gain=1.0):
        x = self.mus * music_gain + self.fx * fx_gain
        x = x / max(1e-9, np.max(np.abs(x))) * 0.89
        st = np.stack([x, x], 1)
        with wave.open(path, 'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((st * 32767).astype('<i2').tobytes())


def loudnorm(src, dst, lufs=-14, tp=-1.0):
    """Двухпроходная нормализация громкости (по умолчанию -14 LUFS, пики ≤ -1 dBTP)."""
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', src, '-af', f'loudnorm=I={lufs}:TP={tp}:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    m = json.loads(r[r.rfind('{'):r.rfind('}') + 1])
    af = (f"loudnorm=I={lufs}:TP={tp}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', af, '-ar', str(SR), dst], check=True)
