# Auftrag: Dhyāna-Ślokas für Nandi (ein Block)

> Vorlage für Teil-Aufträge (je Block ~10 Verse). Die Block-Dateien (`/tmp/dy/blocks/*.json`) und PDFs sind nicht im Repo; sie entstehen mit `tools/dhy_pdf.py` aus dem Buch-PDF, das der Inhaber bereitstellt.

Repo: Wurzel dieses Repos (Regeln in CLAUDE.md lesen, v. a. „Wahrheit vor Vollständigkeit“). Kein git, kein Build, nur deine zwei Dateien schreiben.

## Eingabe
- Deine Block-Datei /tmp/dy/blocks/<BLOCK>.json: Verse aus dem Buch „Sakala Devatā Dhyāna Mañjarī“ (Grantha). Je Vers: num_guess (Nummer, oft richtig, manchmal leer/verschoben), pdftoppm_page (Seite im PDF), head (Überschrift), lines (maschinell gelesene IAST-Zeilen).
- Das Buch: <Buch-PDF>. Seitenbild erzeugen: `pdftoppm -r 200 -f P -l P -png <Buch-PDF> /tmp/<BLOCK>_p` (P = pdftoppm_page). Jede PDF-Seite zeigt zwei Buchseiten (links/rechts); Nummern stehen vor den Überschriften. Mit dem Read-Werkzeug ansehen (zuschneiden mit PIL, wenn nötig).
- Inhaltsverzeichnis des Buchs (Nummern): PDF-Seiten 3–5 (pdftoppm). Die Nummer im Buch hat Vorrang vor num_guess.
- Muster für fertige Dateien: ./tools/dhy_data/ganapati.py (Text) und gan_c1.py (Inhalt).

## Hinweise zum maschinellen Lesen
Der Leser macht typische Fehler: „ḍ“ steht oft für ḷ/l (kāḍī = kālī, mauḍi = mauli, śyāmaḍā = śyāmalā), „brhma“ = brahma, „{œ}“ nach ḍ meist ī (kāḍa{œ} = kālī), Zeichen in {…} sind ungelesen, Leerzeichen fehlen oft, „hra“ steht für hṛ. Ausserdem hat das Buch echte Druckfehler. Prüfe jeden Vers am Seitenbild, am Versmass und an Quellen im Netz (WebSearch/WebFetch: z. B. sanskritdocuments.org, Wikipedia, Hindupedia, Śrītattvanidhi, Āgama-Ausgaben) und schreibe den richtigen Text in IAST mit Wortabständen und Sandhi wie üblich, Zeilenende mit „|“ bzw. „||“.

## Ausgabe 1: ./tools/dhy_data/<BLOCK>_t.py
```
S = [
{"n": 42, "h": "jñānaśaktisubrahmaṇya", "lines": ["… |", "… ||"],
 "fix": [["Buchlesung", "korrigiert"]],      # nur wenn das Buch einen Druckfehler hat
 "unsure": ["Grund"]},                       # nur wenn Lesung/Bedeutung nicht sicher
...]
```
h = Name ohne „śrī“ und ohne „dhyānam“, in IAST (z. B. „naṭarājamūrti“). Reihenfolge wie im Buch.

## Ausgabe 2: ./tools/dhy_data/<BLOCK>_c.py
```
def L(ta, de, en, fr, es): return {"ta": ta, "de": de, "en": en, "fr": fr, "es": es}
def W(word, ta, de, en, fr, es): return [word, L(ta, de, en, fr, es)]
C = { 42: {"t": L(...), "e": L(...), "w": [W("ekavaktram", ...), ...]}, ... }
```
- t: getreue Übersetzung in Tamil (natürliches modernes Tamil), Deutsch (Schweizer Schreibweise, ss statt ß), Englisch, Französisch, Spanisch.
- e: 2–4 Sätze je Sprache: welche Gottheit/Form, was der Vers beschreibt (Farbe, Arme, Attribute). NUR was der Vers sagt oder eine Quelle bestätigt (Quelle in eigenen Worten). Keine erfundene Symbolik. Bei fix: den Druckfehler und die Korrektur nennen. Bei unsure: sagen, was unsicher ist.
- w: Wort für Wort in Versreihenfolge, alle Wörter, Bedeutung in allen 5 Sprachen.
Keine Markdown/HTML in den Texten.

## Abschluss
`python3 -c "import sys;sys.path.insert(0,'./tools/dhy_data');import <BLOCK>_t,<BLOCK>_c;print(len(<BLOCK>_t.S),len(<BLOCK>_c.C))"` muss laufen; jede n in S braucht einen Eintrag in C mit allen Sprachen. Dann kurz melden: Nummernbereich, Korrekturen, unsichere Punkte.

## Nachtrag: Wortabstände
Lange Komposita in den Zeilen in ihre Glieder trennen (mit Leerzeichen, wie im gedruckten Buch), z. B. „karastha kadalī cūta panasekṣuka modakam“. Wo Glieder durch Vokal-Sandhi verschmolzen sind, zusammen lassen.
