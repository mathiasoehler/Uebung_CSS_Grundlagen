"""Zielbild oder eigenen Stand mit Chrome headless rendern.

Aufruf: py -I render.py <html-datei> <breite> <hoehe> <ausgabe.png>

Headless Chrome hat eine Mindestbreite von 512 Pixel. Schmalere Fenster werden
intern breiter gelegt und das Bild rechts abgeschnitten. Darum wird die Seite in
ein iframe mit der gewuenschten Breite gelegt und aus dem Screenshot ausgeschnitten.
"""
import pathlib, subprocess, sys, tempfile
from PIL import Image

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def render(html, w, h, out):
    html = pathlib.Path(html).resolve(); out = pathlib.Path(out).resolve()
    if w >= 520:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        f"--window-size={w},{h}", f"--screenshot={out}", html.as_uri()],
                       capture_output=True, timeout=90)
        return
    wrapper = html.with_name(f"_wrapper_{html.stem}.html")
    wrapper.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;background:#fff}}'
                       f'iframe{{display:block;border:0;width:{w}px;height:{h}px}}</style></head>'
                       f'<body><iframe src="{html.name}"></iframe></body></html>', encoding="utf-8")
    try:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        f"--window-size={max(w, 520)},{h}", f"--screenshot={out}", wrapper.as_uri()],
                       capture_output=True, timeout=90)
        Image.open(out).convert("RGB").crop((0, 0, w, h)).save(out)
    finally:
        wrapper.unlink(missing_ok=True)

if __name__ == "__main__":
    render(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    print("ok", sys.argv[4])
