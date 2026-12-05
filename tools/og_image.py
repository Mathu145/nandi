"""Erzeugt og.png (1200x630) für Link-Vorschauen. Einmalig: python tools/og_image.py (braucht Playwright + Chrome)."""
import asyncio, os
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
HTML = """<!doctype html><html><head><link rel="stylesheet" href="fonts/fonts.css"><style>
body{margin:0;width:1200px;height:630px;display:flex;align-items:center;justify-content:center;gap:56px;background:#f8f1e5;font-family:Mukta,sans-serif;color:#2a1a12}
img{width:260px;height:260px}h1{font:400 150px/1 'Yatra One',serif;margin:0;color:#2a1a12}
p{font-size:34px;margin:18px 0 0;max-width:640px;color:#5a3d28}b{color:#86611a;font-weight:600}
.bar{position:absolute;left:0;right:0;bottom:0;height:16px;background:#b3262a}</style></head><body>
<img src="favicon.svg"><div><h1>Nandi</h1><p>Vedic mantras and <b>Tiruppugazh</b> – explained verse by verse, in five languages.</p></div><div class="bar"></div></body></html>"""
async def main():
    open(os.path.join(ROOT, "_og.html"), "w").write(HTML)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1200, "height": 630})
        await pg.goto("file://" + os.path.abspath(os.path.join(ROOT, "_og.html"))); await pg.wait_for_timeout(800)
        await pg.screenshot(path=os.path.join(ROOT, "og.png")); await b.close()
    os.remove(os.path.join(ROOT, "_og.html"))
asyncio.run(main())
