# Hinweise für die Arbeit an Nandi

## Reihenfolge der Bibliothek (gilt für jeden neuen Text)
Neue Texte werden thematisch eingeordnet, nicht einfach hinten angehängt.
1. Anfang: Gaṇapati Upaniṣad, Puruṣa Sūktam, Nārāyaṇa Sūktam
2. Weitere Gottheiten (z. B. Viṣṇu, Brahma, Sūrya …)
3. Śiva (Rudra Sūktam, Śrī Rudram, Namakam, Camakam …)
4. Devī (Durgā, Śrī, Bhū, Medhā, Bhāgya …)
5. Grahas und langes Leben (Navagraha, Āyuṣya …)
6. Śānti und Reinigung (Pañca Śānti, Ghoṣa Śānti, Prokṣaṇa, Puṇyāhavācanam, Mṛttikā …)
7. Abschluss: Mantrapuṣpam
8. Ganz am Schluss: Śivapūjā Vedamantrāḥ

Die Reihenfolge steht in `tools/extra_texts.py` (ORDER) bzw. in `tools/build.py`; das README "Inhalt" in derselben Reihenfolge halten.

## Gruppen der Bibliothek
- Die Bibliothek hat getrennte Gruppen: **Veda**, **Dhyānam**, **Stotram**, **Tirumurai** und **Tiruppugazh** (Feld `grp` je Text, Liste `GRP` in `tools/template.html`). Tiruppugazh gehört nie in die Veda-Gruppe.
- Dhyānam (direkt nach Veda): je Gottheit eine Textdatei `tools/dhy_data/<name>.py` (Liste `S`: `n` wie im Buch, `h` Name, `lines` in IAST, `fix` = Druckfehler [Buch, korrigiert], `unsure`) und Inhaltsdateien `<kurz>_cN.py` (`C[n]` mit t, e, w); eingetragen in `tools/dhyana.py` (`TEXTS`). Vorlage: „Sakala Devatā Dhyāna Mañjarī“ (Grantha-PDF). Jede Korrektur am Buchtext in `fix` und in der Erklärung nennen. Jeder Vers gehört in den Text seiner Gottheit (keine Sammeltexte wie „Weitere“ oder „Heilige“; Heilige und Begleiter zur Gottheit, der sie zugeordnet sind). Verse der zweiten Sammlung „Dhyāna Ślokas“ stehen in `sl*_t.py`/`sl*_c.py`; `texts()` gibt ihnen die Nummer „II.n“ und die Id `s<n>` und stellt sie hinter die Buchverse.
- Stotram (nach Dhyānam): je Stotra `tools/stotra_data/<name>.py` (Liste `S` wie bei Dhyānam, `h` leer) und `<name>_c.py` (`C`, dazu `LEDE` und `SRC`); eingetragen in `tools/stotra.py` (`TEXTS`). Wortlaut mit mindestens zwei Quellen abgleichen.
- Tirumurai: je Patikam eine Datei `tools/tm_data/pTTPP.py` (TT = Tirumurai, PP = Patikam), eingetragen in `tools/tirumurai.py` (`PATIKAMS`, Reihenfolge wie in der Tirumurai). Textvorlage: Project Madurai, Bedeutungen mit thevaaram.org prüfen.
- Tiruppugazh: Liedtexte und Inhalte in `tools/tp_data/bXX.py` (10 Lieder je Datei), gebündelt nach Ort in `tools/tiruppugazh.py` (`PLACES`, Reihenfolge wie im Buch). Textvorlage: PDF von Ingersol (valluvarvallalarvattam.com), Lied-Nummern wie dort.

## Wahrheit vor Vollständigkeit
- Nichts erfinden. Jede Übersetzung, Erklärung und Wortbedeutung muss geprüft sein, bei Bedarf mit Quellen aus dem Internet (in eigenen Worten, nicht abschreiben). Was sich nicht bestätigen lässt, weglassen oder als unsicher markieren (`unsure`, Grund in `doubt`) und den Nutzer fragen.

## Allgemein
- **Pflicht:** Jede Änderung bekommt im selben Commit einen Eintrag in `CHANGELOG.md` (neueste oben, pro Tag, Hinzugefügt/Geändert/Entfernt, was und wo). Gilt für jede Person und jedes KI-Werkzeug. Siehe `AGENTS.md`.
- **Pflicht:** Bei jeder neuen oder geänderten Funktion prüfen, ob sie in die Einführung oder in den Rundgang gehört (Pflicht 3 in `AGENTS.md`).
- Jeder Text: sasvara-Text, Übersetzung, Erklärung und Wort für Wort in ta, de, en, fr, es.
- **Git (seit 5.12.2026, Skill senior-web-expert):** nie direkt auf `main`. Eigener Branch, `python tools/build.py`, `python tests/smoke.py` (Server: `python -m http.server 8765`), committen (inkl. `index.html`, `version.json`, `data/`, `t/`, `sitemap.xml`), Branch pushen, Pull Request erstellen. Nie selbst mergen; vor Force-Push oder Umschreiben der Historie immer fragen. `version.json` löst nach dem Merge bei den Nutzern „Neue Version verfügbar“ aus.
- **Aufbau:** `index.html` ist nur das Gerüst. Die Inhalte jedes Textes liegen in `data/<id>.<hash>.json` und werden erst beim Öffnen geladen; Suchindex in `data/s-*.json`. `sw.js` macht Gelesenes offline verfügbar. Schriften liegen in `fonts/` (selbst gehostet, `tools/fonts.py`), nie wieder von Google laden. `t/<id>.html` und `sitemap.xml` sind statische Seiten für Suchmaschinen (`tools/static_pages.py`).
- **Barrierefreiheit:** Kontrast mindestens 4,5:1 (helles Gold `--gold:#86611a`, dunkles Rot `--tint:#f05a5c`), Knöpfe immer mit Namen, geschlossene Dialoge `inert`.
- Offene Punkte stehen im README unter "Pendent".

- Jeder Text bekommt automatisch einen letzten Abschnitt „Gesamttext“ (virtuelle Einheit `ganz` in `tools/template.html`). Nichts dafür von Hand anlegen.
