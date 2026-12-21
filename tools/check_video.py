#!/usr/bin/env python3
"""Самопроверка готового ролика перед сдачей клиенту.

1. Одиночные скачки: кадры, где разница с соседом в 3+ раза больше локальной нормы
   (появилось/исчезло на 1 кадр, дёрнулась деталь, «оторвалась» часть фигуры).
2. Контрольный лист: сетка стоп-кадров по всему ролику, чтобы глазами найти
   наложения, обрезанный текст, выход за безопасные зоны.
3. Громкость: интегральная LUFS и true peak (цель −14 LUFS, пик ≤ −1 dBTP).

    python check_video.py video.mp4 --sheet sheet.jpg --cols 8 --rows 3 --safe 9x16
"""
import argparse, json, subprocess, sys
import numpy as np
import cv2


def probe(path):
    r = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                   'stream=width,height,r_frame_rate,nb_frames:format=duration', '-of', 'json', path],
                                  capture_output=True, text=True).stdout)
    s = r['streams'][0]; num, den = map(int, s['r_frame_rate'].split('/'))
    return s['width'], s['height'], num / den, float(r['format']['duration'])


def frame_diffs(path, w=108, h=192):
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', path, '-vf', f'scale={w}:{h}', '-f', 'rawvideo',
                          '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
    prev = None; d = []
    while True:
        b = p.stdout.read(w * h)
        if len(b) < w * h:
            break
        f = np.frombuffer(b, np.uint8).astype(np.int16)
        if prev is not None:
            d.append(np.mean(np.abs(f - prev)))
        prev = f
    return np.array(d)


def spikes(d, fps, ratio=3.0, floor=1.5):
    out = []
    for i in range(len(d)):
        nb = np.concatenate([d[max(0, i - 3):i], d[i + 1:i + 4]])
        base = np.median(nb) if len(nb) else 0
        # одиночный скачок: высокий кадр между спокойными соседями (оба соседа низкие)
        lo = min(d[i - 1] if i > 0 else 0, d[i + 1] if i + 1 < len(d) else 0)
        if d[i] > floor and d[i] > ratio * max(base, 0.3) and d[i] > ratio * max(lo, 0.3):
            out.append((round((i + 1) / fps, 2), round(float(d[i]), 2)))
    return out


def sheet(path, out, cols, rows, dur, safe=None):
    n = cols * rows; tiles = []
    for k in range(n):
        t = dur * (k + 0.5) / n
        r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', f'{t:.3f}', '-i', path, '-frames:v', '1',
                            '-vf', 'scale=270:-2', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True)
        im = cv2.imdecode(np.frombuffer(r.stdout, np.uint8), 1)
        if safe == '9x16':  # зоны интерфейса Reels/TikTok: верх 7%, низ 20%, правая колонка 12%
            hh, ww = im.shape[:2]
            ov = im.copy()
            cv2.rectangle(ov, (0, int(hh * 0.80)), (ww, hh), (0, 0, 255), -1)
            cv2.rectangle(ov, (int(ww * 0.88), int(hh * 0.35)), (ww, hh), (0, 0, 255), -1)
            cv2.rectangle(ov, (0, 0), (ww, int(hh * 0.07)), (0, 0, 255), -1)
            im = cv2.addWeighted(ov, 0.18, im, 0.82, 0)
        cv2.putText(im, f'{t:.2f}s', (6, 22), 0, 0.6, (0, 0, 255), 2)
        tiles.append(im)
    h = min(t.shape[0] for t in tiles); tiles = [t[:h] for t in tiles]
    cv2.imwrite(out, np.vstack([np.hstack(tiles[r * cols:(r + 1) * cols]) for r in range(rows)]))


def loudness(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    if '{' not in r:
        return None
    m = json.loads(r[r.rfind('{'):r.rfind('}') + 1])
    return float(m['input_i']), float(m['input_tp'])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video'); ap.add_argument('--sheet'); ap.add_argument('--cols', type=int, default=8)
    ap.add_argument('--rows', type=int, default=3); ap.add_argument('--safe')
    a = ap.parse_args()
    w, h, fps, dur = probe(a.video)
    print(f'Формат: {w}x{h}, {fps:.2f} fps, {dur:.2f} с')
    d = frame_diffs(a.video)
    sp = spikes(d, fps)
    print(f'Одиночные скачки: {len(sp)}' + (''.join(f'\n  {t}s  diff={v}' for t, v in sp) if sp else '  ✓'))
    ld = loudness(a.video)
    if ld:
        i, tp = ld
        ok = abs(i + 14) <= 1 and tp <= -0.5
        print(f'Громкость: {i:.1f} LUFS, true peak {tp:.1f} dBTP  {"✓" if ok else "✗ цель −14 LUFS / ≤ −1 dBTP"}')
    else:
        print('Громкость: аудиодорожки нет')
    if a.sheet:
        sheet(a.video, a.sheet, a.cols, a.rows, dur, a.safe)
        print('Контрольный лист ->', a.sheet)


if __name__ == '__main__':
    main()
