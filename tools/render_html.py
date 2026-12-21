#!/usr/bin/env python3
"""Рендер HTML-анимации (seek(t) / frameJPEG(n)) в MP4 или в стоп-кадры.

Страница должна объявить:
  window.META = {W, H, FPS, DUR}
  window.frameJPEG(n) -> dataURL JPEG кадра n
  window.READY = true, когда шрифты загружены

Примеры:
  python render_html.py page.html --stills 1.0 4.5 9.8 --out stills/
  python render_html.py page.html --video out.mp4
  python render_html.py page.html --video out.mp4 --audio mix.wav
"""
import argparse, base64, os, subprocess, sys, time
from playwright.sync_api import sync_playwright

CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")


def open_page(p, html):
    b = p.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None,
                          args=["--no-sandbox", "--allow-file-access-from-files"])
    meta_page = b.new_page(viewport={"width": 1080, "height": 1920})
    meta_page.goto("file://" + os.path.abspath(html))
    meta_page.wait_for_function("window.READY === true", timeout=30000)
    return b, meta_page


def decode(data_url):
    return base64.b64decode(data_url.split(",", 1)[1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--stills", nargs="*", type=float, help="времена стоп-кадров в секундах")
    ap.add_argument("--out", default="stills")
    ap.add_argument("--video")
    ap.add_argument("--audio")
    ap.add_argument("--crf", default="18")
    a = ap.parse_args()

    with sync_playwright() as p:
        b, page = open_page(p, a.html)
        meta = page.evaluate("window.META")
        fps = meta["FPS"]
        if a.stills:
            os.makedirs(a.out, exist_ok=True)
            for t in a.stills:
                n = round(t * fps)
                with open(os.path.join(a.out, f"t{t:06.2f}.jpg"), "wb") as f:
                    f.write(decode(page.evaluate(f"window.frameJPEG({n})")))
            print("stills ->", a.out)
        if a.video:
            total = round(meta["DUR"] * fps)
            cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps),
                   "-c:v", "mjpeg", "-i", "-"]
            if a.audio:
                cmd += ["-i", a.audio, "-c:a", "aac", "-b:a", "192k", "-shortest"]
            cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", a.crf, "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", a.video]
            ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
            t0 = time.time()
            for n in range(total):
                ff.stdin.write(decode(page.evaluate(f"window.frameJPEG({n})")))
                if n % 60 == 0:
                    print(f"  кадр {n}/{total}  {time.time()-t0:.0f}s", file=sys.stderr)
            ff.stdin.close(); ff.wait()
            print("video ->", a.video)
        b.close()


if __name__ == "__main__":
    main()
