"""Schriften selbst hosten (statt Google Fonts).

Einmalig bzw. bei Änderungen ausführen:  python tools/fonts.py <pfad-zu-node_modules/@fontsource>
Kopiert die benötigten woff2-Dateien nach fonts/ und schreibt fonts/fonts.css
(mit unicode-range, damit der Browser nur die gebrauchten Teile lädt).
Quelle der Dateien: npm-Pakete @fontsource/* (SIL Open Font License).
"""
import os, re, shutil, sys

FONTS = [  # (Paket, CSS-Dateien)
    ("tiro-devanagari-sanskrit", ["400.css"]),
    ("noto-serif-tamil", ["400.css"]),
    ("noto-sans-tamil", ["400.css", "600.css"]),
    ("noto-serif-grantha", ["400.css"]),
    ("yatra-one", ["400.css"]),
    ("mukta", ["400.css", "500.css", "600.css", "700.css"]),
    ("noto-serif", ["latin-400.css", "latin-ext-400.css", "latin-400-italic.css", "latin-ext-400-italic.css"]),
]

def main(root):
    out = os.path.join(os.path.dirname(__file__), "..", "fonts")
    os.makedirs(out, exist_ok=True)
    css = ["/* Selbst gehostete Schriften (SIL OFL), erzeugt von tools/fonts.py */"]
    for pkg, files in FONTS:
        for f in files:
            src = open(os.path.join(root, pkg, f)).read()
            src = re.sub(r",\s*url\(\./files/[^)]+\.woff\)\s*format\('woff'\)", "", src)
            for name in re.findall(r"url\(\./files/([^)]+\.woff2)\)", src):
                shutil.copy(os.path.join(root, pkg, "files", name), os.path.join(out, name))
            css.append(src.replace("./files/", ""))
    open(os.path.join(out, "fonts.css"), "w").write("\n".join(css))
    lic = os.path.join(root, "mukta", "LICENSE")
    if os.path.exists(lic): shutil.copy(lic, os.path.join(out, "LICENSE-fontsource.txt"))

if __name__ == "__main__":
    main(sys.argv[1])
