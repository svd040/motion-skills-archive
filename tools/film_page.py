#!/usr/bin/env python3
"""Снять HTML-страницу с часами seek(t) в видео: шаг часов → скриншот JPEG → ffmpeg.

Страница объявляет window.META = {W, H, FPS, DUR}, window.READY = true и
одну из функций: window.DEMO.seek(sec) (html-demo) или window.seek(sec).

    python film_page.py page.html out.mp4 [--audio a.wav] [--stills 1 5 9 --out dir]
"""
import argparse, os, subprocess, sys, time
from playwright.sync_api import sync_playwright

CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
SEEK = "(s)=>{(window.DEMO&&window.DEMO.seek)?window.DEMO.seek(s):window.seek(s)}"
IMGS = "()=>[...document.images].every(i=>i.complete&&i.naturalWidth>0)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html"); ap.add_argument("out", nargs="?")
    ap.add_argument("--audio"); ap.add_argument("--stills", nargs="*", type=float); ap.add_argument("--dir", default="stills")
    a = ap.parse_args()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None,
                              args=["--no-sandbox", "--allow-file-access-from-files"])
        meta0 = {"W": 1920, "H": 1080}
        pg = b.new_page(viewport={"width": meta0["W"], "height": meta0["H"]})
        pg.goto("file://" + os.path.abspath(a.html))
        pg.wait_for_function("window.READY === true", timeout=30000)
        m = pg.evaluate("window.META")

        def shot(t):
            pg.evaluate(SEEK, t)
            pg.wait_for_function(IMGS, timeout=10000)
            return pg.screenshot(type="jpeg", quality=92)

        if a.stills:
            os.makedirs(a.dir, exist_ok=True)
            for t in a.stills:
                open(os.path.join(a.dir, f"t{t:06.2f}.jpg"), "wb").write(shot(t))
            print("stills ->", a.dir)
        if a.out:
            n = round(m["DUR"] * m["FPS"])
            cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(m["FPS"]), "-c:v", "mjpeg", "-i", "-"]
            if a.audio:
                cmd += ["-i", a.audio, "-c:a", "aac", "-b:a", "192k", "-shortest"]
            cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.out]
            ff = subprocess.Popen(cmd, stdin=subprocess.PIPE); t0 = time.time()
            for k in range(n):
                ff.stdin.write(shot(k / m["FPS"]))
                if k % 90 == 0:
                    print(f"  кадр {k}/{n} {time.time()-t0:.0f}s", file=sys.stderr)
            ff.stdin.close(); ff.wait(); print("video ->", a.out)
        b.close()


if __name__ == "__main__":
    main()
