# Übergabe: Stand der Arbeit an Nandi (29.12.2026)

Für Claude Code und alle, die hier weiterarbeiten. Zuerst lesen: `CLAUDE.md`, `AGENTS.md`, `README.md` (Inhalt, Pendent) und die obersten Einträge in `CHANGELOG.md`.

## Projekt
- Nandi: Website für Śiva-Verehrer mit heiligen Texten (Veda, Dhyānam, Stotram, Tirumurai, Tiruppugazh) in Grantha, Tamil, Devanāgarī und IAST, mit Übersetzung, Erklärung und Wort für Wort in ta, de, en, fr, es.
- Live: https://mathu145.github.io/nandi/ · Repo: https://github.com/Mathu145/nandi (GitHub Pages, statisch).
- Gebaut mit `python tools/build.py` aus `tools/template.html` und den Datendateien in `tools/`.

## Arbeitsweise des Inhabers (unbedingt einhalten)
- **Sprache:** Antworten auf Deutsch, Schweizer Schreibweise (ss, nie ß), kurz und klar, Fachbegriffe erklären.
- **Wahrheit:** „Erfinde nichts, frag mich lieber.“ Fakten im Internet prüfen, in eigenen Worten schreiben, Unsicheres als `unsure` markieren und nachfragen. Keine Unwahrheiten auf der Seite.
- **Changelog:** jede Änderung im selben Commit in `CHANGELOG.md` (neueste oben, pro Tag, Hinzugefügt/Geändert/Behoben/Entfernt).
- **Git (Skill senior-web-expert):** nie auf `main`; Branch (`feat/…`, `fix/…`, `content/…`, `design/…`, `docs/…`), bauen, testen, committen inkl. generierter Dateien (`index.html`, `version.json`, `data/`, `t/`, `sitemap.xml`), pushen, Pull Request mit Zweck/Änderungen/Tests/Risiken. **Nie selbst mergen.** Vor Force-Push oder Umschreiben der Historie fragen. PRs bisher per `gh api repos/Mathu145/nandi/pulls -f title=… -f head=… -f base=main -F body=@datei` erstellt.
- **E-Mail-Adresse:** darf nirgends auf der Seite oder im Repo erscheinen; Kontakt nur über das Web3Forms-Formular, `EMAIL=""` in `tools/info_pages.py` bleibt leer. GitHub-Support-Bereinigung der alten Commits hat der Inhaber abgelehnt.
- **Inhalte in kleinen Runden:** grössere Inhaltsarbeiten blockweise (~10–20 Verse je Runde), danach PR und nachfragen, ob es weitergehen soll — ausser der Inhaber sagt ausdrücklich „mach alles fertig“.
- **Reihenfolge/Gruppen:** thematisch nach `CLAUDE.md`; Gruppen Veda, Dhyānam, Stotram, Tirumurai, Tiruppugazh getrennt; Śivapūjā Vedamantrāḥ immer zuletzt in Veda.

## Prüfen vor jedem PR
```bash
python tools/build.py
python3 -m http.server 8765 &   # im Repo-Ordner
python tests/smoke.py
```
Zusätzlich bei UI-Änderungen: Screenshots mit Playwright (hell/dunkel, 360–400 px und Desktop) und axe-core (WCAG 2 A/AA, Ziel 0 Verstösse). CI: `.github/workflows/check.yml` muss grün sein.

## Was zuletzt passiert ist (PRs #9–#24, alle gemergt)
- **Dhyānam komplett:** alle 278 Verse der „Sakala Devatā Dhyāna Mañjarī“ plus 26 Texte der zweiten Sammlung „Dhyāna Ślokas“ (Dhyana Slogangal; Nummern „II.n“, Id `s<n>`). Seit PR #21 ist jeder Vers seiner Gottheit zugeordnet (Gaṇapati, Subrahmaṇya, Śiva, Bhairava, Durgā, Kālī, Lakṣmī, Devī, Viṣṇu, Śāstā, Āñjaneya, Indra, Manmatha, Agni, Vāstu-Brahmā). Keine Sammeltexte mehr („Weitere“, „Heilige“ …). Alte Links werden in `tools/template.html` (`loc()`) weitergeleitet.
  - Dateien: `tools/dhyana.py` (TEXTS), `tools/dhy_data/*_t.py` (Text, `fix`, `unsure`) und `*_c.py` (Inhalt). PDF-Decoder: `tools/dhy_pdf.py`. Auftragsvorlagen für Teil-Agenten: `docs/dhyanam-auftrag.md`, `docs/dhyanam-auftrag-sammlung2.md`.
  - Von „Dhyana Slogangal“ (52 Texte) waren 26 schon im Buch; aufgenommen: 19 neue, 3 Varianten (II.14, II.35, II.40), 3 Namenslisten (II.1, II.22, II.34 – bei II.34 sind nur 16 von 25 Namen gedruckt), Vimāna-Beschreibung (II.52). Das andere mitgeschickte PDF war identisch mit dem Buch.
- **Stotram-Gruppe** mit Śiva Tāṇḍava Stotram (17 Strophen inkl. 2 Phalaśruti-Strophen – der Inhaber will sie behalten).
- **Liṅga tippen = Update suchen:** Logo (Kopf, Seitenleiste) und grosses Liṅga der Startseite prüfen `version.json`; kleiner Hinweis „Nandi ist auf dem neuesten Stand.“ unter der Kopfzeile (`#toast`, mittig, 1,8 s).
- **Web-App:** `manifest.webmanifest`, `icon-192.png`, `icon-512.png`, `icon-maskable-512.png`; Einstellungen → „App“ mit Knopf je Gerät (Installieren direkt in Chrome/Edge/Android, sonst Schritt-Anleitung für iPhone/iPad bzw. Mac-Safari); auch als Schritt in der Einführung.
- **Lern-Erinnerung (vorläufig):** Uhrzeiten (bis 6/Tag) in Einstellungen und Einführung; „Zum Kalender hinzufügen“ erzeugt eine `.ics`-Datei. Der Inhaber will das **nicht** im Kalender, sondern als Benachrichtigung direkt von Nandi (siehe offene Entscheidung).

## Offene Entscheidungen (Inhaber fragen)
1. **Erinnerungen direkt von Nandi:** Ohne Server unmöglich, wenn Nandi geschlossen ist (Notification Triggers nie eingeführt; Periodic Background Sync nur Chrome/Edge, installiert, Zeitpunkt bestimmt der Browser). Vorgeschlagen (Empfehlung): eigener Mini-Server mit **Cloudflare Workers** (gratis, Cron jede Minute, KV für Push-Abos + Uhrzeiten, VAPID-Web-Push; iPhone nur als Home-Bildschirm-App). Der Inhaber müsste ein Cloudflare-Konto anlegen und einen API-Token als GitHub-Secret `CLOUDFLARE_API_TOKEN` hinterlegen (nie im Chat). Alternativen: OneSignal (Fremdfirma, freie Uhrzeiten umständlich) oder echte App mit Capacitor und lokalen Benachrichtigungen (Google Play 25 $ einmalig, Apple 99 $/Jahr + Mac/Xcode). Antwort steht noch aus. Danach Kalender-Erinnerung entfernen und Datenschutzerklärung (`tools/info_pages.py`, 5 Sprachen) anpassen.
2. **Doppelte Buchverse** Nr. 120 (= Nr. 106, Brahmaśiraśchedaka) und Nr. 189 (= Nr. 174, Tripurasundarī): im Buch Wort für Wort gleich gedruckt. Frage an den Inhaber: zweite Fassung entfernen oder Hinweis „gleich wie Nr. …“ ergänzen?
3. **Unabhängige Prüfung aller Dhyānas** (Blöcke zu 10): vom Inhaber vorerst zurückgestellt („noch nicht“).

## Weitere offene Punkte
Siehe `README.md` → „Pendent“ (Search Console, Rechtsprüfung Kontakt, Tiruppugazh ab Lied 51, Śivapūjā-Nummern, Vākya-Pañcāṅgam-Feinjustierung, unsichere Dhyāna-Lesungen u. a.).

## Bekannte Kleinigkeit
- In `tools/template.html` kommt `id="sgp"` zweimal vor (älter, nicht von diesen PRs) – bei Gelegenheit prüfen.
