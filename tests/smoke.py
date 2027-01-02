"""Rauchtest für Nandi: öffnet jeden Text (erster Abschnitt und Gesamttext), prüft Suche, Offline-Laden
und dass keine JavaScript-Fehler auftreten. Aufruf: Server im Repo starten (python -m http.server 8765), dann
python tests/smoke.py [http://localhost:8765/index.html]"""
import asyncio, os, sys
from playwright.async_api import async_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8765/index.html"
CHROME = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None

async def main():
    fails = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        pg = await b.new_page(viewport={"width": 390, "height": 800})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.add_init_script("localStorage.setItem('nandi',JSON.stringify({v:2,gen:1,onb:1,l:'de',s:'deva'}))")
        await pg.goto(URL + "#start"); await pg.wait_for_timeout(1200)
        ids = await pg.evaluate("[...new Set([...document.querySelectorAll('#navg .item a')].map(a=>a.getAttribute('href').slice(1).split('-')[0]))]")
        if len(ids) < 20: fails.append(f"zu wenige Texte in der Bibliothek: {len(ids)}")
        for tid in ids:
            await pg.evaluate(f"location.hash='#{tid}-ganz'"); await pg.wait_for_timeout(300)
            if not await pg.evaluate("document.querySelectorAll('.full .fv').length"):
                fails.append(f"{tid}: Gesamttext leer")
            await pg.evaluate(f"location.hash='#{tid}'"); await pg.wait_for_timeout(250)
            if not await pg.evaluate("document.querySelectorAll('#main .verse, #main .cell').length"):
                fails.append(f"{tid}: erster Abschnitt leer")
            if tid.startswith("nam_"):  # Nāmāvali: keine Unterliste, direkt alle Namen, ein Name führt zur Erklärung
                if await pg.evaluate(f"!!document.querySelector('#navg [data-fold={tid}]')"): fails.append(f"{tid}: Unterliste in der Bibliothek")
                if not await pg.evaluate("document.querySelectorAll('.full .fv a').length"): fails.append(f"{tid}: Namen nicht direkt offen")
                else:
                    await pg.click(".full .fv a"); await pg.wait_for_timeout(250)
                    if not await pg.evaluate("document.querySelectorAll('#main .verse').length"): fails.append(f"{tid}: Name ohne Erklärung")
            if await pg.evaluate("document.querySelector('.loading[role=alert]')!==null"):
                fails.append(f"{tid}: Laden fehlgeschlagen")
        # Lesemodus: nur der Text, Prozent, Zeile markieren, schliessen
        await pg.evaluate("location.hash='#nam_ganesha16-ganz'"); await pg.wait_for_timeout(300)
        await pg.click("#rvgo"); await pg.wait_for_timeout(300)
        if await pg.evaluate("!!document.querySelector('.top').offsetHeight||!document.querySelector('#rvpc').textContent"): fails.append("Lesemodus: Kopfzeile sichtbar oder Prozent fehlt")
        await pg.click("#rvmk"); await pg.click("#main .fv .ln"); await pg.click("#rvx"); await pg.wait_for_timeout(300)
        if not await pg.evaluate("location.hash==='#nam_ganesha16-ganz'&&!!document.querySelector('.top').offsetHeight&&document.querySelectorAll('#main .fv .mk').length===1"): fails.append("Lesemodus: Schliessen oder Markierung")
        await pg.evaluate("location.hash='#start'"); await pg.wait_for_timeout(300)
        await pg.click("#hsearch"); await pg.fill("#sq", "Wasser"); await pg.wait_for_timeout(1500)
        if not await pg.evaluate("document.querySelectorAll('.sr').length"): fails.append("Suche ohne Treffer für 'Wasser'")
        await pg.keyboard.press("Escape")
        for h in ("ueber", "hilfe", "datenschutz"):
            await pg.evaluate(f"location.hash='#{h}'"); await pg.wait_for_timeout(500)
            if len(await pg.inner_text("#info")) < 800: fails.append(f"#{h}: Text fehlt")
        # Rundgang: alle Schritte, jede Stelle muss vorhanden sein
        await pg.evaluate("document.querySelector('#tagain').click()"); await pg.wait_for_timeout(200)
        steps = 0
        while await pg.evaluate("!document.querySelector('#tour').hidden") and steps < 60:
            await pg.wait_for_timeout(150); steps += 1
            if not await pg.evaluate("window.__h=document.querySelector('#trhole').getBoundingClientRect(),__h.width>20&&__h.height>20&&!!document.querySelector('#trp').textContent"):
                fails.append(f"Rundgang: Schritt {steps} ohne Stelle oder Text")
            # am Ende des wichtigsten Teils «Alles zeigen» wählen
            await pg.click("#trx" if await pg.evaluate("trx.textContent===%r" % "Alles zeigen") else "#trg")
        if steps < 20 or steps >= 60: fails.append(f"Rundgang: {steps} Schritte")
        # Einmaliger Neustart: alte Daten (ohne gen) werden ganz gelöscht, neue bleiben
        for gen, want in (("", [0, [], {}, False]), ("gen:1,", [1, ["gu"], {"gu": ["v1"]}, True])):
            c2 = await b.new_context(); p2 = await c2.new_page()
            await p2.goto(URL.rsplit("/", 1)[0] + "/version.json")
            await p2.evaluate("localStorage.setItem('nandi',JSON.stringify({v:2,%sonb:1,l:'de',s:'deva',fav:['gu'],prog:{gu:['v1']}}))" % gen)
            await p2.goto(URL + "#start"); await p2.wait_for_timeout(900)
            got = await p2.evaluate("(()=>{const o=JSON.parse(localStorage.nandi||'{}');return[o.onb||0,o.fav||[],o.prog||{},document.querySelector('#onb').hidden]})()")
            if got != want: fails.append(f"Neustart ({gen or 'alt'}): {got}")
            await c2.close()
        fails += [f"JS-Fehler: {e}" for e in errs]
        await b.close()
    if fails:
        print("FEHLER:\n- " + "\n- ".join(fails)); sys.exit(1)
    print(f"OK: {len(ids)} Texte geprüft")

asyncio.run(main())
