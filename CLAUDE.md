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

## Allgemein
- **Pflicht:** Jede Änderung bekommt im selben Commit einen Eintrag in `CHANGELOG.md` (neueste oben, pro Tag, Hinzugefügt/Geändert/Entfernt, was und wo). Gilt für jede Person und jedes KI-Werkzeug. Siehe `AGENTS.md`.
- Jeder Text: sasvara-Text, Übersetzung, Erklärung und Wort für Wort in ta, de, en, fr, es.
- Nach jeder fertigen Änderung selbstständig `python tools/build.py`, testen, committen (inkl. `index.html` und `version.json`) und auf main pushen. `version.json` löst bei den Nutzern den Hinweis „Neue Version verfügbar“ aus.
- Offene Punkte stehen im README unter "Pendent".

- Jeder Text bekommt automatisch einen letzten Abschnitt „Gesamttext“ (virtuelle Einheit `ganz` in `tools/template.html`). Nichts dafür von Hand anlegen.
