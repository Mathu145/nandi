"""Statische Seiten pro Text (t/<id>.html) und sitemap.xml, damit Suchmaschinen die Texte finden.
Die App selbst arbeitet mit #-Adressen, die Suchmaschinen nicht einzeln aufnehmen."""
import html, os, shutil, datetime

BASE = "https://mathu145.github.io/nandi/"
H = html.escape

def build(root, texts, ui_en_unit):
    out = os.path.join(root, "t")
    shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
    urls = [BASE]
    for tx in texts:
        native = "taml" if tx.get("lang") == "ta" else "deva"
        lang_native = "ta" if tx.get("lang") == "ta" else "sa"
        first = "ganz" if tx["grp"] == "nam" else tx["units"][0]["id"]  # Nāmāvali: direkt alle Namen
        parts = []
        for u in tx["units"]:
            if not u["l"]["iast"]: continue
            n = u["n"]
            label = ui_en_unit.get(tx["unit"], "{n}").replace("{n}", str(n)) if isinstance(n, int) else {"E": "Conclusion"}.get(n, "Shanti")
            if u.get("g"): label = u["g"].capitalize() + " · " + label
            tr = u.get("t", {}).get("en", "")
            parts.append(f'<section><h2><a href="../#{tx["id"]}-{u["id"]}">{H(label)}</a></h2>'
                         f'<p lang="{lang_native}" class="n">{H(" ".join(u["l"][native]))}</p>'
                         f'<p lang="{lang_native}-Latn" class="i">{H(" ".join(u["l"]["iast"]))}</p>'
                         + (f'<p lang="en">{H(tr)}</p>' if tr else "") + "</section>")
        desc = tx["lede"]["en"]
        url = BASE + "t/" + tx["id"] + ".html"
        urls.append(url)
        page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H(tx["title"])} – text, translation and explanation · Nandi</title>
<meta name="description" content="{H(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Nandi">
<meta property="og:title" content="{H(tx["title"])} · Nandi"><meta property="og:description" content="{H(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}og.png">
<link rel="icon" type="image/svg+xml" href="../favicon.svg"><link rel="stylesheet" href="../fonts/fonts.css">
<style>body{{margin:0 auto;max-width:760px;padding:24px 18px 60px;font:17px/1.6 Mukta,sans-serif;background:#f8f1e5;color:#2a1a12}}
h1{{font-family:'Noto Serif',serif;font-size:34px;margin:8px 0}}h2{{font-size:15px;margin:28px 0 6px;color:#86611a}}h2 a{{color:inherit}}
.n{{font-family:'Tiro Devanagari Sanskrit','Noto Serif Tamil',serif;font-size:21px;margin:4px 0}}.i{{font-family:'Noto Serif',serif;font-style:italic;color:#5a3d28;margin:4px 0}}
.open{{display:inline-block;margin:14px 0;padding:10px 18px;border-radius:999px;background:#b3262a;color:#fff;text-decoration:none;font-weight:600}}
footer{{margin-top:40px;font-size:14px;color:#5a3d28}}</style></head><body>
<p><a href="../">Nandi</a></p><h1>{H(tx["title"])}</h1><p>{H(desc)}</p>
<a class="open" href="../#{tx["id"]}-{first}">Open in Nandi – with explanation and word by word in five languages</a>
{"".join(parts)}
<footer><p>{H(tx["note"]["en"])}</p><p>Nandi is non-commercial. Made with the help of AI; errors are possible.</p></footer>
</body></html>"""
        open(os.path.join(out, tx["id"] + ".html"), "w", encoding="utf-8").write(page)
    today = datetime.date.today().isoformat()
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{u}</loc></url>" for u in urls]
    sm.append("</urlset>")
    open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
    return len(urls) - 1
