# Nandi

Die heiligen Schriften der Shiva-Bhaktas – Vers für Vers, mit verständlicher Erklärung.

**Website:** https://mathu145.github.io/nandi/

## Was die Seite kann
- Originaltext in Grantha (Standard), Tamil, Devanagari und IAST
- Übersetzung, Erklärung und „Wort für Wort“ auf Tamil (Standard), Deutsch, Englisch, Französisch und Spanisch
- Helles (weiss/rot) oder dunkles (schwarz/rot) Erscheinungsbild
- Startseite: Über Nandi, Meine Bibliothek, Pañcāṅgam des Tages und Saṅkalpam (Dvīpa, Varṣa, Khaṇḍa nach Stotrasagar, dazu Land, Staat, Ort, Strasse). Der Ort folgt automatisch der Zeitzone und lässt sich in den Einstellungen ändern.
- Meine Bibliothek: Tippt man in der Bibliothek auf das Buch neben einem Text, wird er zum Favoriten: ganz rechts erscheint ein ॐ in der gewählten Schrift, und der Text steht auf der Startseite
- Einführung beim ersten Besuch: Sprache, Schrift, Erscheinungsbild, Zeitzone und Ort (je automatisch vom Gerät oder selbst gewählt), Anzeige, Favoriten (in den Einstellungen erneut aufrufbar)
- Einstellungen und Fortschritt werden pro Gerät gespeichert; Übertragung per Link
- Lesefortschritt pro Text, Bibliothek ein- und ausblendbar
- Svaras im Taittirīya-Stil (Krishna Yajur Veda), ein- und ausblendbar
- Vorlesen der Erklärungen mit der Stimme des Geräts; Platz für echte Rezitationen (`audio/`)

## Änderungen
Alle Änderungen stehen in [CHANGELOG.md](CHANGELOG.md). Wer an Nandi arbeitet (Mensch oder KI), trägt jede Änderung dort ein – siehe [AGENTS.md](AGENTS.md).

## Inhalt
- **Veda** (geordnet: Gaṇapati, Puruṣa/Nārāyaṇa und weitere Gottheiten, Śiva, Devī, Grahas und Āyuṣya, Śānti und Reinigung, Mantrapuṣpam, zuletzt Śivapūjā)
  - Gaṇapati Upaniṣad (Shanti, Abschnitte 1–14, Schlussgebet)
  - Puruṣa Sūktam, Taittirīya Āraṇyaka (Shanti, Mantras 1–18, Uttaranārāyaṇa 1–6, Shanti)
  - Nārāyaṇa Sūktam, Taittirīya Āraṇyaka 10.13 (Shanti, Mantras 1–14)
  - Viṣṇu Sūktam (3 Teile)
  - Brahma Sūktam, Taittirīya Brāhmaṇa 2.8.8 (4 Teile)
  - Rudra Sūktam (5 Teile)
  - Śrī Rudram (Namakam und Camakam vollständig)
  - Durgā Sūktam, Taittirīya Āraṇyaka 10.2 (Mantras 1–7, Durgā-Gāyatrī)
  - Śrī Sūktam (Mantras 1–16 sasvara, Śeṣam 1–11)
  - Bhū Sūktam, Taittirīya Saṃhitā 1.5.3 (3 Teile)
  - Medhā Sūktam, Taittirīya Āraṇyaka 10.41–44 (3 Teile)
  - Bhāgya Sūktam (Mantras 1–8)
  - Navagraha Sūktam (9 Grahas mit Adhi- und Pratyadhidevatā, Schluss)
  - Āyuṣya Sūktam (Mantras 1–10)
  - Pañca Śānti (5 Śānti-Mantras)
  - Ghoṣa Śānti (5 Teile)
  - Prokṣaṇa Mantrāḥ (Āpo hi ṣṭhā, 5× Devasya tvā, Drupadād iva, Āpo vā idaṃ sarvam; 10 Teile)
  - Pavamāna Sūktam (Tac chaṃ yor, Dadhikrāvṇo, Āpo hi ṣṭhā, 4 Hiraṇyavarṇīya-Verse, Pavamānaḥ suvarjanaḥ in 6 Teilen, Śānti; 14 Teile)
  - Varuṇa Sūktam (5 Mantras aus der Taittirīya Saṃhitā)
  - Puṇyāhavācanam (Āpastamba-Prayoga: Varuṇa-Āvāhana, Vācanam, Hiraṇyavarṇīya, Pavamāna, Prokṣaṇa, Prāśana; 27 Teile)
  - Mṛttikā Sūktam, Mahānārāyaṇa Upaniṣad (4 Mantras)
  - Mantrapuṣpam, Taittirīya Āraṇyaka 1.22 (Śānti, 7 Āyatana-Teile, Rājādhirājāya)
  - Śivapūjā Vedamantrāḥ, 176 Mantras nach der Druckvorlage (Entwurf, 118 übertragen)
- **Tiruppugazh** (eigene Gruppe; Aruṇagirinātar, Lied-Nummern nach der Sammlung von Ingersol)
  - Vināyakar Tuti (Lieder 1, 3, 4)
  - Nūl · Muttaittaru (Lied 6)
  - Tirupparaṅkuṉṟam (Lieder 9–20)
  - Tiruccentūr (Lieder 21–50)

## Pendent
- Tiruppugazh: Lieder 2, 5, 7, 8 sind fertig vorbereitet, aber noch nicht mit einer Quelle geprüft (kaumaram.com war nicht erreichbar) und darum zurückgehalten (`HOLD` in `tools/tiruppugazh.py`). Danach Lieder 51 ff. in Blöcken zu 10 bis 1326.
- Vākya-Pañcāṅgam: mit gedrucktem tamilischem Vākya-Kalender (Dez. 2026) abgeglichen, Abweichung ≤ ~20 Min. Restabweichung (wächst gegen Neumond) eventuell später feinjustieren.
- Śivapūjā Vedamantrāḥ, noch nicht übertragen (Grantha-Druck nicht sicher lesbar, keine Vedastelle zugeordnet): 9–18, 41–47, 49, 51, 62, 71, 79, 83, 85, 87, 89–91, 93, 98, 101, 102, 107, 116, 118, 122–129, 140, 142–144, 147, 148, 151, 152, 156, 162, 165, 166, 168, 171, 176. Hilfe: pro Nummer die ersten Worte angeben.
- Śivapūjā Vedamantrāḥ, als unsicher markiert und mit dem Buch zu prüfen: 8, 30, 36, 38, 39, 48, 50, 52–58, 60, 66–68, 73, 76, 77, 84, 88, 109, 115, 119–121, 132–134, 136, 139, 141, 150, 153, 154, 160, 163, 164, 169, 174, 175.

## Geplant
- Purāṇa (beginnend mit dem Śiva Purāṇa)
- Tirumurai (Tevaram, Tiruvacakam …)
- Itihāsa: Rāmāyaṇam, Mahābhāratam
- Bhagavad Gītā
- Rezitationen (Audio) für alle Texte

## Aufbau
| Datei | Zweck |
|---|---|
| `index.html` | die fertige Seite (wird erzeugt) |
| `tools/gu_text.py`, `tools/ps_text.py`, `tools/ns_text.py` | Sanskrit-Text mit Svaras |
| `tools/gu_content.py`, `tools/gu_ta.py`, `tools/ps_content.py`, `tools/ns_content.py` | Übersetzungen, Erklärungen, Wörter |
| `tools/template.html` | Design und Logik der Seite |
| `tools/build.py` | baut `index.html` neu |
| `audio/` | Rezitationen (MP3) |

Neu bauen:
```
pip install aksharamukha
python tools/build.py
```

## Quellen und Hinweise
- Sanskrit-Text: sanskritdocuments.org ([Ganapati Upanishad](https://sanskritdocuments.org/doc_veda/ganapatiaccent.html), [Purusha Suktam](https://sanskritdocuments.org/doc_veda/puruSukta.html), [Narayana Suktam](https://sanskritdocuments.org/doc_veda/narayanasukta.html)). Verwendet mit Erlaubnis; Svaras u. a. von Rajagopal Iyer, Korrektur u. a. Swami Mahayogananda.
- Tiruppugazh: Text nach der elektronischen Sammlung von Ingersol ([valluvarvallalarvattam.com](https://www.valluvarvallalarvattam.com)), per Texterkennung erfasst und am Seitenbild geprüft. Bedeutungen geprüft u. a. mit [kaumaram.com](https://kaumaram.com) (in eigenen Worten).
- Umschrift: [Aksharamukha](https://github.com/virtualvinodh/aksharamukha)
- Übersetzungen und Erklärungen sind ein Entwurf und noch nicht von Gelehrten geprüft.
