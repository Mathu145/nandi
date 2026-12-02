# Nandi

Die heiligen Schriften der Shiva-Bhaktas – Vers für Vers, mit verständlicher Erklärung.

**Website:** https://mathu145.github.io/nandi/

## Was die Seite kann
- Originaltext in Devanagari, Tamil, Telugu, Kannada, Malayalam, Grantha und IAST
- Übersetzung, Erklärung und „Wort für Wort“ auf Deutsch, Englisch, Französisch und Spanisch
- Svaras im Taittirīya-Stil (Krishna Yajur Veda), ein- und ausblendbar
- Vorlesen der Erklärungen mit der Stimme des Geräts; Platz für echte Rezitationen (`audio/`)

## Inhalt
- **Veda**
  - Gaṇapati Upaniṣad (Shanti, Abschnitte 1–14, Schlussgebet)

## Aufbau
| Datei | Zweck |
|---|---|
| `index.html` | die fertige Seite (wird erzeugt) |
| `tools/gu_text.py` | Sanskrit-Text mit Svaras |
| `tools/gu_content.py` | Übersetzungen, Erklärungen, Wörter |
| `tools/template.html` | Design und Logik der Seite |
| `tools/build.py` | baut `index.html` neu |
| `audio/` | Rezitationen (MP3) |

Neu bauen:
```
pip install aksharamukha
python tools/build.py
```

## Quellen und Hinweise
- Sanskrit-Text: [sanskritdocuments.org](https://sanskritdocuments.org/doc_veda/ganapatiaccent.html). Die Seite bittet darum, ihre Texte nicht ohne Erlaubnis weiterzuveröffentlichen – die Erlaubnis ist noch einzuholen.
- Umschrift: [Aksharamukha](https://github.com/virtualvinodh/aksharamukha)
- Übersetzungen und Erklärungen sind ein Entwurf und noch nicht von Gelehrten geprüft.
