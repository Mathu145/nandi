# Änderungsprotokoll – Nandi

Dieses Protokoll hält fest, was an Nandi **hinzugefügt**, **geändert** oder **entfernt** wurde und wo.
Es dient allen, die an der Seite arbeiten – Menschen wie KI-Werkzeugen –, damit nachvollziehbar bleibt, was wann und wo gemacht wurde.

> **Pflicht für alle, die hier arbeiten (Mensch oder KI):**
> Jede Änderung, die auf `main` gepusht wird, bekommt im selben Commit einen Eintrag in dieser Datei.
> Neueste Einträge stehen oben. Pro Tag ein Abschnitt; darin die Gruppen *Hinzugefügt*, *Geändert*, *Entfernt*.
> Jeder Punkt nennt kurz, **was** und **wo** (Datei oder Bereich der Seite). Siehe auch `AGENTS.md` und `CLAUDE.md`.

## 2027-01-02

### Hinzugefügt
- **Lesemodus** (`tools/template.html`, Adresse `#<text>-lesen`): Knopf mit offenem Buch im «Gesamttext». Zeigt nur den Text, der Bildschirm bleibt an (wo der Browser es kann), unten steht die Stelle in Prozent. Ein Tipp blendet die Leiste ein und aus: Schriftgrösse, IAST, hell/dunkel, Markieren, Schliessen. Beim Öffnen und Schliessen bleibt die Stelle erhalten.
- **Zeilen markieren** (`tools/template.html`): im Lesemodus mit dem Stift; sichtbar in allen Ansichten, gespeichert auf dem Gerät (`st.mk`), bleibt beim Zurücksetzen der Einstellungen erhalten.
- **Rundgang, Hilfe und Datenschutz** (`tools/template.html`, `tools/info_pages.py`): Schritt und Frage zum Lesemodus, Markierungen in der Liste der lokal gespeicherten Daten.
- **Gruppe «Nāmāvali»** (`tools/namavali.py`, `tools/template.html`): neuer Ordner nach Dhyānam für die 16, 108 und 1000 Namen der Gottheiten.
- **Gaṇeśa Ṣoḍaśanāmāvali** (`tools/namavali.py`): die 16 Namen mit Übersetzung, Erklärung und Wort für Wort in 5 Sprachen. Abgeglichen mit der Vighneśvara-Pūjā (Stotra Samhita) und sanskritdocuments.org. Bei Dhūmaketu und Heramba nennt die Erklärung, dass es mehrere Deutungen gibt.
- **Je 16 Namen von Subrahmaṇya (Murugan), Durgā und Viṣṇu** (`tools/namavali.py`): Murugan nach Skanda-Ṣaṣṭhī-Pūjā und Stotra (Śaṅkarasaṃhitā), Durgā nach dem Brahmavaivarta-Purāṇa (mit dessen eigenen Erklärungen), Viṣṇu nach Nāmāvali und Stotra (mit dem Anlass zu jedem Namen).
- **Zweite Murugan-Liste** (`tools/namavali.py`): «Subrahmaṇya Ṣoḍaśanāmāvali 2» (jñānaśaktidharaḥ skandaḥ …) nach sanskritdocuments.org.

### Geändert
- **Einmaliger Neustart für alle** (`tools/template.html`, `GEN`): Beim ersten Öffnen nach dieser Version werden alle auf dem Gerät gespeicherten Daten gelöscht (Einstellungen, Favoriten, Lesefortschritt, eigene Tags, Ort). Danach beginnen Einführung und Rundgang wie beim ersten Besuch. Entscheid des Inhabers.
- **Nāmāvali direkt offen** (`tools/template.html`): In der Bibliothek hat eine Nāmāvali keine Unterliste mehr. Ein Klick zeigt sofort alle Namen untereinander; ein Tipp auf einen Namen führt zu Bedeutung und Erklärung. Gilt auch für künftige 108 und 1008 Namen.
- **Namensformen nach Rückmeldung** (`tools/namavali.py`): Gaṇeśa Nr. 11 heisst jetzt Bhālacandra (vorher Phālacandra); Murugan Nr. 14 und 15 stehen wie in der Pūjā-Ausgabe (ṣaṇmāturāya, krauñcabhitre).

## 2027-01-01

### Geändert
- **Favoriten für einzelne Verse** (`tools/template.html`): Das Buch steht jetzt neben der Versüberschrift und speichert nur diesen Vers; im Gesamttext und in der Bibliothek speichert es den ganzen Text. Hat ein Vers einen eigenen Titel, erscheint er damit unter «Meine Bibliothek». Bestehende Favoriten bleiben als ganze Texte erhalten.
- **Rundgang und Hilfe** (`tools/template.html`, `tools/info_pages.py`): Favoriten in allen 5 Sprachen neu erklärt.

### Behoben
- **Saṃvatsara im Januar** (`tools/panchanga.js`): Vom 1. Januar bis Makara Saṅkrānti (Mitte Januar) zeigten Pañcāṅgam und Saṅkalpam schon das nächste Jahr. Neuer Test `tests/panchanga.js`, läuft auch in der automatischen Prüfung.

## 2026-12-31

### Hinzugefügt («Weiterlesen», Branch `fix/weiterlesen`)
- **Karte entfernen** (`tools/template.html`): × nimmt den Text aus «Weiterlesen», mit «Rückgängig» und «Nie mehr anzeigen»; der Lesefortschritt bleibt.
- **Schalter** (`tools/template.html`): Einstellungen → Schrift und Anzeige → «Weiterlesen» auf der Startseite. × ist auch im Rundgang erklärt.

### Behoben («Weiterlesen»)
- Nach dem Zurücksetzen des Fortschritts (ein Text oder alles) verschwindet «Weiterlesen»; der offene Vers wird nicht sofort wieder als gelesen vermerkt (`tools/template.html`).
- Lädt eine Schrift erst nach dem Text, werden die Zeilen neu eingepasst; bei grosser Schrift konnte sonst das Ende einer Zeile fehlen (`tools/template.html`).

### Hinzugefügt (Seite intuitiver, Branch `feat/intuitiver`)
- **Startseite** (`tools/template.html`): «Weiterlesen» mit der letzten Stelle (ist ein Text fertig, der nächste) und die Gruppen der Bibliothek als Kacheln; ein Tipp öffnet die Bibliothek bei dieser Gruppe.
- **Favorit beim Titel** (`tools/template.html`): Das Buch-Symbol steht jetzt auch beim Lesen neben dem Titel.
- **Wischen** (`tools/template.html`): links oder rechts zum nächsten oder vorherigen Vers.
- **Ende des Textes** (`tools/template.html`): zeigt, was noch offen ist, und führt zum nächsten Text.
- **Gesamttext zählt zum Fortschritt** (`tools/template.html`): Ein Vers zählt, wenn sein Ende 3 Sekunden sichtbar war; schnelles Scrollen zählt nicht.

### Geändert (Seite intuitiver)
- **Rundgang kürzer** (`tools/template.html`): das Wichtigste in 7 Schritten (Logo, Liṅga, Suche, Texte, Text auswählen, Weiterblättern, Einstellungen), danach auf Wunsch «Alles zeigen» mit weiteren 22 Schritten samt den neuen Funktionen.
- **Bibliothek und Favoriten** öffnen einen angefangenen Text an der letzten Stelle statt am Anfang.
- **Fortschritt eines Textes zurücksetzen** fragt zuerst nach.

### Behoben (Seite intuitiver)
- Auch bei der grössten Schrift ragt auf schmalen Handys nichts mehr über den Rand. «Wort für Wort» steht dort untereinander (`tools/template.html`).

### Hinzugefügt
- **Rundgang nach der Einführung** (`tools/template.html`): führt in 25 kurzen Schritten durch die echte Seite, geordnet in 5 Teile – Startseite (Logo, Liṅga, Suche, Über Nandi, Meine Bibliothek, Pañcāṅgam, Saṅkalpam), Bibliothek (Menü, Gruppen, Text, Verse), Lesen (Titel, Ansicht, Bedeutung, Weiterblättern, Tags), Menüleiste (Suche, Schriftgrösse, Zahnrad) und alle Bereiche der Einstellungen. Der rote Rahmen pocht bei jedem Schritt. Teile lassen sich überspringen, der Rundgang ist jederzeit beendbar und unter «Daten und Zurücksetzen» wieder startbar; nach dem Neuladen geht er beim selben Schritt weiter. Er verändert den Lesefortschritt nicht. 5 Sprachen.
- **Regel für neue Funktionen** (`AGENTS.md`, `CLAUDE.md`): Bei jeder neuen oder geänderten Funktion wird geprüft, ob sie in die Einführung oder in den Rundgang gehört.
- **Rauchtest erweitert** (`tests/smoke.py`): prüft auch Über Nandi, Hilfe, Datenschutz und jeden Schritt des Rundgangs.

### Geändert
- **Zurücksetzen der Einstellungen** (`tools/template.html`): schliesst alles und startet die Einführung; danach folgt immer der Rundgang. Eigene Tags bleiben neu erhalten.
- **Schneller** (`tools/build.py`, `tools/template.html`): Lange Texte von Über Nandi, Hilfe und Datenschutz liegen je Sprache in `data/info-*.json` und werden erst bei Bedarf geladen (im Leerlauf vorab, damit sie offline da sind). Verslisten zugeklappter Texte werden nicht mehr erzeugt. Beim Öffnen eines Textes springt der Inhalt nicht mehr.
- **Bibliothek klappt sich selbst zu** (`tools/template.html`): Offen bleibt nur der Ast, in dem man gerade liest (z. B. Veda › Bhāgya Sūktam › Mantra 7). Andere Gruppen und Texte lassen sich öffnen und schliessen sich wieder, sobald man weitergeht. Auf der Startseite ist alles geschlossen; die aktuelle Stelle bleibt sichtbar.
- **Lesefortschritt in Prozent** (`tools/template.html`): bei jedem angefangenen Text und jeder Gruppe in der Bibliothek, dazu unter dem Titel, in «Meine Bibliothek» und in der Suche.
- **Einführung einfacher** (`tools/template.html`): 4 statt 10 Schritte – Sprache; Schrift mit Hell/Dunkel; Pañcāṅgam mit automatisch erkanntem Ort; kurze Übersicht zu Bibliothek, Suche und Einstellungen samt Hinweis zum Datenschutz. Svaras, Ort, Aktualisierungen, App und Lern-Erinnerung stellt man in den Einstellungen ein. 5 Sprachen.
- **Einstellungen übersichtlich** (`tools/template.html`): statt 12 Abschnitten untereinander eine Übersicht mit 6 Bereichen (Sprache, Schrift und Anzeige, Pañcāṅgam und Ort, Lern-Erinnerung, App und Aktualisierung, Daten und Zurücksetzen), rechts jeweils die aktuelle Einstellung.
  - Beim Lesen öffnet das Zahnrad direkt «Schrift und Anzeige»; «Ort ändern» öffnet direkt «Pañcāṅgam und Ort».
  - Felder für Zeitzone, Kontinent, Land und Region erscheinen nur noch, wenn man sie ändern kann.
  - Kürzere Erklärungen; Zurücksetzen steht abgesetzt am Schluss. 5 Sprachen.

### Behoben
- **Lange Titel und Wörter** (`tools/template.html`): ragen auf schmalen Handys und bei grosser Schrift nicht mehr über den Rand (z. B. Puṇyāhavācanam, Tiruppugazh).
- **ॐ bei «Noch keine Favoriten»** (`tools/template.html`): war auf dem Handy abgeschnitten.
- **Zurück-Taste** (`tools/template.html`): schliesst offene Suche, Einstellungen und Bibliothek, statt sie über der neuen Seite stehen zu lassen.
- **Tastatur und Vorlesehilfen** (`tools/template.html`): erreichen verdeckte oder ausgeblendete Bereiche nicht mehr; nach dem Schliessen kehrt der Fokus zum Knopf zurück.
- **Beschädigte gespeicherte Daten** und **unbekannte Adressen** (`tools/template.html`): Die Seite startet trotzdem; unbekannte Adressen führen zur Startseite statt zu einem beliebigen Text.
- **Aktualisierung** lädt die Seite nicht mehr mitten in Einführung oder Rundgang neu.
- **Wörter nicht mehr mitten im Wort umgebrochen** (`tools/template.html`): Neuere Browser haben Grantha im Gesamttext und in langen Versen nach jeder Silbe umgebrochen. Jetzt bleibt jedes Wort zusammen, das auf eine Zeile passt.
- **Grantha-Schrift bei «Wort für Wort» und in Vers-Überschriften**: Die Schrift fehlte in der Schriftliste, der Browser nahm eine Ersatzschrift (schräg, gesperrt, evtl. leere Kästchen). Jetzt überall die mitgelieferte Grantha-Schrift.
- **Suche findet Wörter mit ṃ, ṣ, ṇ, ṭ, ḥ, ṛ auch ohne Sonderzeichen** (z. B. «narasimha», «vishnu», «krishna»).
- «Sonnenuntergang» im Pañcāṅgam ragte auf dem Handy aus dem Feld.

### Geändert
- **Benutzerfreundlichkeit, ganze Seite durchgesehen** (`tools/template.html`):
  - Startseite: Der Link «Über Nandi · Hindu-Dharma – oft gefragt» ist ganz unterstrichen.
  - Suche: Passende Texte stehen zuoberst (z. B. «rudram» → Śrī Rudram). Ohne Treffer gibt es einen Tipp und, bei der Suche in einem Text, den Knopf «In allen Texten suchen».
  - Lesen: Lange Einleitungen sind auf 3 Zeilen gekürzt («Mehr anzeigen»); Verse werden nie kleiner als 16 px; die Spalte mit den Bedeutungen bei «Wort für Wort» ist breiter.
  - Grössere Tippflächen (Logo, Fusszeile, «Bibliothek öffnen», «Ort ändern»); Pañcāṅgam-Auswahl in der Einführung besser lesbar.

### Entfernt
- Knopf «Rezitation: Aufnahme folgt» (erscheint wieder, sobald es eine Aufnahme gibt) und die Vorlese-Knöpfe samt Hinweis auf Geräten ohne passende Stimme.

### Hinzugefügt
- **Pendenzen** (`README.md`): YouTube-Links zum Lernen und Lern-Erinnerung direkt von Nandi aufgenommen.

### Hinzugefügt
- **Eigene Seite «Über Nandi»** (`#ueber`, `tools/template.html`): «Über Nandi» und «Hindu-Dharma – oft gefragt» samt Quellen stehen jetzt auf einer eigenen Seite. Links dazu unter der Suche auf der Startseite, in der Bibliothek unter «Start» und in der Fusszeile (5 Sprachen). Texte unverändert.

### Geändert
- **Startseite kürzer** (`tools/template.html`): nur noch Liṅga und Suche, Meine Bibliothek, Pañcāṅgam, Saṅkalpam und Fusszeile.
- In der Bibliothek ist «Start» auf den Infoseiten (Datenschutz, Hilfe, Rückmeldung) nicht mehr als aktuelle Seite markiert.

## 2026-12-29

### Geändert
- **Logo führt immer an den Anfang der Startseite** (`tools/template.html`): Ein Klick auf das Nandi-Logo in der Kopfzeile oder auf «Start» in der Bibliothek öffnet von jeder Seite aus sofort die Startseite ganz oben. Ist man schon auf der Startseite, scrollt sie sanft nach oben (vorher blieb sie stehen); bei `prefers-reduced-motion` ohne Bewegung.

### Hinzugefügt
- **LinkedIn-Link beim Namen** (`tools/info_pages.py`, `tools/template.html`): Der Name in der Fusszeile («Erstellt von …») und in der Datenschutzerklärung («Verantwortlich») führt jetzt zum LinkedIn-Profil des Inhabers (neuer Tab, alle 5 Sprachen).

### Behoben
- **Überschrift «Zurücksetzen» in den Einstellungen** (`tools/template.html`): Über den Knöpfen zum Zurücksetzen fehlte die Überschrift, weil die Kennung `sgp` doppelt vergeben war (auch bei «Pañcāṅgam»). Der Abschnitt hat jetzt die eigene Kennung `sgx`; die Überschrift erscheint in allen 5 Sprachen.

## 2026-12-28

### Behoben
- **Update-Hinweis wieder mittig** (`tools/template.html`): Auf dem Handy war der Hinweis „Nandi ist auf dem neuesten Stand.“ nach rechts verschoben und abgeschnitten, weil die Breite der Seitenleiste auch ohne Seitenleiste mitgerechnet wurde. Jetzt immer in der Bildschirmmitte.

### Geändert
- **Update-Hinweis unauffälliger** (`tools/template.html`): Die Meldung nach dem Tippen aufs Liṅga („Nandi ist auf dem neuesten Stand.“) ist jetzt ein kleiner, halbtransparenter Hinweis direkt unter der Kopfzeile (12,5 px, Punkt in Gold bzw. grau bei „Keine Verbindung“), blendet sanft ein und nach 1,8 s wieder aus; ohne Bewegung bei `prefers-reduced-motion`. Vorher dunkle Pille unten.
- **Einstellungen → App: Knopf je Gerät**: „Zum Home-Bildschirm hinzufügen“ (iPhone/iPad), „Zum Dock hinzufügen“ (Mac-Safari), sonst „Als App installieren“. Wo der Browser das Installieren erlaubt (Chrome, Edge, Android), startet der Knopf es direkt; sonst klappt er eine Schritt-für-Schritt-Anleitung für das Gerät auf (5 Sprachen). Gilt auch im Einführungsschritt.

### Hinzugefügt
- **Nandi als App installieren** (`manifest.webmanifest`, `icon-192.png`, `icon-512.png`, `icon-maskable-512.png`, `tools/template.html`): Web-App-Manifest mit Liṅga-Symbol; in den Einstellungen neuer Abschnitt „App“ mit Knopf „Als App installieren“ (Chrome, Edge, Android), Anleitung für iPhone/iPad („Zum Home-Bildschirm“) und Mac-Safari („Zum Dock hinzufügen“); als App gestartet zeigt Nandi „Nandi ist als App installiert“. `sw.js` speichert Manifest und Symbole für offline.
- **Lern-Erinnerung** (Einstellungen und neuer Schritt in der Einführung): bis zu 6 frei wählbare Uhrzeiten pro Tag; „Zum Kalender hinzufügen“ erstellt eine Kalenderdatei (`nandi-erinnerung.ics`) mit einem täglichen Termin samt Hinweis je Uhrzeit und Link zu Nandi. Kein Server, Uhrzeiten nur im Browser gespeichert (`st.rem`). 5 Sprachen.
- Datenschutzerklärung (`tools/info_pages.py`): Absatz „Lern-Erinnerung und App“ in 5 Sprachen.

### Geändert
- **Dhyānam nach Gottheiten geordnet** (`tools/dhyana.py`): Jeder Vers steht jetzt im Text seiner Gottheit; die Sammeltexte „Weitere Dhyānas“, „Heiligen-Dhyānas“, „Parivāra-Dhyānas“ und „Dhyāna-Ślokas (zweite Sammlung)“ gibt es nicht mehr.
  - Śiva-Dhyānas (vorher „Śiva-Mūrti-Dhyānas“) zusätzlich mit Nandīśvara, Mahākāla und den Torhütern (207–211), den vier Samayācāryas (262–265) und Pāśupata (277).
  - Aruṇagirinātar (270) bei Subrahmaṇya; Dhanvantari, Lakṣmīnarasiṃha, Kārtavīrya, Dattātreya, Śrīkara, Śaṅkhanidhi, Padmanidhi, Puruṣottama, Garuḍa und Viṣvaksena bei Viṣṇu.
  - Neue Texte: Śāstā (241–243, 278), Āñjaneya (246, 247), Indra (237), Manmatha (238), Vāstu-Brahmā (273); Agni-Dhyānas nur noch mit den Agni-Versen (272, 274–276).
  - Die 26 Texte der zweiten Sammlung stehen bei Gaṇapati, Subrahmaṇya, Śiva, Bhairava und Devī, mit der Nummer „II.n“ hinter den Buchversen; Hinweis in der Quellenangabe.
- Alte Links auf Dhyānam-Verse (z. B. `#dhy_anya-d246`, `#dhy_slokas-d38`) führen weiter zum Vers in seinem neuen Text (`tools/template.html`).
- `README.md` und `CLAUDE.md` nachgeführt.

### Hinzugefügt
- **Dhyāna-Ślokas (zweite Sammlung)** (`dhy_slokas`, `tools/dhy_data/sl1_*`, `sl2_*`): 19 Dhyānas aus der Sammlung „Dhyāna Ślokas“ (Dhyana Slogangal), die in der „Sakala Devatā Dhyāna Mañjarī“ nicht vorkommen – Gaṇapati (Vallabha, Mahā-Gaṇeśa, Mahā-Gaṇapati), Subrahmaṇya (Kārtikeya, Ṣaṇmukha, Śikhivāhana, Devasenā), Śiva-Formen und Devī (Candraśekhara-Devī, Naṭarāja, Śivakāmasundarī, Kāmāri, Kālāri, Dakṣiṇāmūrti, Śarabha, Somāskanda, Liṅgodbhava, Liṅga), Bhairava und Sadāśiva. Je Vers Text, Übersetzung, Erklärung und Wort für Wort in 5 Sprachen; Druckfehler in `fix`, unsichere Lesungen in `unsure`.
- Dazu aus derselben Sammlung (`sl3_*`): die abweichenden Fassungen Nr. 14 (zu Nandi Nr. 27), 35 (zu 80) und 40 (zu 83), die Namenslisten Nr. 1 (16 Gaṇeśa-Formen), 22 (16 Namen Skandas) und 34 (25 Mūrtis – gedruckt sind nur 16) sowie Nr. 52, die Beschreibung des Vimāna als Leib Śivas. Die übrigen 26 Texte der Sammlung waren schon auf Nandi.
- `README.md`: Inhalt nachgeführt.

## 2026-12-27

### Hinzugefügt
- **Dhyānam komplett (Nr. 219–278)** aus der „Sakala Devatā Dhyāna Mañjarī“, je Vers mit Text in Grantha/Tamil/Devanāgarī/IAST, Übersetzung, Erklärung und Wort für Wort in 5 Sprachen (`tools/dhy_data/r09_*` bis `r14_*`, `tools/dhyana.py`). Damit sind alle 278 Verse des Buchs auf der Seite. Neue Texte in der Gruppe Dhyānam:
  - **Bhairava-Dhyānas** (`dhy_bhairava`, Nr. 254–261, 266, 267), direkt nach den Śiva-Dhyānas
  - **Weitere Dhyānas** (`dhy_anya`, Nr. 237–253, 278: Indra, Manmatha, Dhanvantari, Lakṣmīnarasiṃha, Śāstā mit Pūrṇā und Puṣkalā, Kārtavīrya, Dattātreya, Āñjaneya, Śrīkara, Nidhis, Garuḍa, Viṣvaksena, Mahāśāstā)
  - **Heiligen-Dhyānas** (`dhy_arulalar`, Nr. 262–265, 270: Jñānasambandha, Appar, Sundarar, Māṇikkavācaka, Aruṇagirinātar)
  - **Agni- und Yajña-Dhyānas** (`dhy_agni`, Nr. 272–277)

### Geändert
- **Viṣṇu-Dhyānas** erweitert auf Nr. 212–236 (zwölf Namen, Nṛsiṃha, Rāma mit Balarāma, Kṛṣṇa, Buddha, Sudarśana, Vāsudeva bis Kalki); Einleitung angepasst.
- **Śiva-Dhyānas** um Nr. 268 (Vers der zwölf Jyotirliṅgas), 269 (Śarabheśvara) und 271 (Śivasūrya) ergänzt; Einleitung angepasst.
- Druckfehler des Buchs sind je Vers in `fix` und in der Erklärung genannt; unsichere Lesungen in `unsure`. Balarāma hat im Buch keine eigene Nummer und steht deshalb mit Rāma bei Nr. 226.
- `README.md`: Inhalt und Pendent nachgeführt.
- **Aktualisieren per Liṅga-Logo** (`tools/template.html`): Wer oben links (oder in der Seitenleiste) auf das Liṅga-Logo tippt, kommt wie bisher zur Startseite; zusätzlich sucht Nandi im Hintergrund nach einer neuen Version (`version.json`) und lässt den Service Worker nachladen. Gibt es eine, erscheint das bekannte Update-Banner (oder es wird je nach Einstellung direkt aktualisiert); sonst meldet kurz ein Hinweis «Nandi ist auf dem neuesten Stand» bzw. «Keine Verbindung» (5 Sprachen, `#toast`, `role="status"`). Kleine Tipp-Animation am Logo, abgeschaltet bei `prefers-reduced-motion`.
- Auch das grosse Liṅga der Puṣpāñjali sucht beim Tippen nach einer neuen Version: auf der Startseite mit demselben Hinweis wie beim Logo, im Textkopf still.

### Hinzugefügt (Branch `content/dhyanam-198-218-stotram`)
- Neue Bibliotheks-Gruppe **Stotram** (direkt nach Dhyānam) mit dem **Śiva Tāṇḍava Stotram** (Rāvaṇa zugeschrieben): 17 Strophen (15 + Phalaśruti) mit Übersetzung, Erklärung und Wort für Wort in fünf Sprachen; Wortlaut abgeglichen mit sanskritdocuments.org und shlokam.org, Versmass geprüft, Lesarten in den Erklärungen (`tools/stotra.py`, `tools/stotra_data/tandava*.py`, Gruppe in `tools/template.html`, `tools/build.py`).
- Devī-Dhyānas um Nr. 198–206 ergänzt (Bālā, Vāruṇī, Māri, Śītalā, vierarmige Annapūrṇā, Saubhāgya-Vāgīśvarī und -Bhuvaneśvarī, Kaṇṇakī, Sarasvatī); Nr. 199 mit dem Lalitopākhyāna abgeglichen (`tools/dhy_data/r07_*.py`).
- Neuer Text **Parivāra-Dhyānas**, Nr. 207–211 (Nandīśvara, Mahākāla, Dvārapālakas Ḍiṇḍī, Muṇḍī, Caṇḍa-Pracaṇḍa) (`r07_*.py`, `r08_*.py`).
- Neuer Text **Viṣṇu-Dhyānas**, Nr. 212–218 (Sūryanārāyaṇa, Keśava, Nārāyaṇa, Mādhava, Govinda, Viṣṇu, Madhusūdana) (`r08_*.py`).

### Geändert
- `tools/dhyana.py`: Name einer Einheit (`h`) ist jetzt optional.

## 2026-12-20 (2)

### Hinzugefügt (Dhyānam, Branch `content/dhyanam-167-197`)
- Lakṣmī-Dhyānas um Nr. 167–172 ergänzt (Vīralakṣmī mit 8/4/2 Armen, Santāna-, Gaja-, Liṅgalakṣmī); Nr. 170 mit dem Aṣṭalakṣmī-Mahāmantra abgeglichen (`tools/dhy_data/r05_*.py`).
- Devī-Dhyānas um Nr. 184–197 ergänzt (Pīṭhaśakti, Gāyatrī, Sāvitrī, Śaktitraya, Sarasvatī, Tripurasundarī, Bālātripurasundarī, Annapūrṇā, Indrākṣī, Gaṅgā, Bhuvaneśvarī, Laghuśyāmalā, Manonmanī, Vāgīśvarī); Nr. 195 mit der Śyāmalā-Stuti abgeglichen; Nr. 189 ist im Buch derselbe Vers wie Nr. 174 (`r05_*.py`, `r06_*.py`).

## 2026-12-20

### Hinzugefügt (Dhyānam, Branch `content/dhyanam-135-166`)
- Durgā-Dhyānas um Nr. 135–138 ergänzt (Caṇḍikā, Ripumāriṇī, Cāmuṇḍeśvarī, Śailaputrī); damit Nr. 127–149 vollständig (`tools/dhy_data/r03_*.py`).
- Neuer Text **Kālī-Dhyānas**, Nr. 150–160 (Mahākālī, achtzehnarmige Bhadrakālī, Pratyaṅgirā, Rudra-, Dṛṣṭi-, Kaṅkā-, Daṇḍa-, Darśana-, Caṇḍakālī, Sapta- und Aṣṭamātṛkā-Kālī) (`r03_*.py`, `r04_*.py`).
- Neuer Text **Lakṣmī-Dhyānas**, Nr. 161–166 (Mahā-, Ādi-, Dhana-, Dhānya-, Vīra-, Vijayalakṣmī) (`r04_*.py`).

## 2026-12-19

### Hinzugefügt (Dhyānam, Branch `content/dhyanam-115-134`)
- Śiva-Mūrti-Dhyānas um Nr. 115–126 ergänzt (Sadyojāta, Tripuratāṇḍava, Umātāṇḍava, Vāmadeva, Viṣāpahara, Brahmaśiraśchedaka, Kailāsa, Īśāna, Mallāriśiva, Medhā- und Yoga-Dakṣiṇāmūrti, Mahākailāsa); Nr. 115, 118, 122 mit dem Śiva-Kavaca, Nr. 123 mit dem Mallārimāhātmya abgeglichen. Nr. 120 steht im Buch wortgleich wie Nr. 106 (`tools/dhy_data/r01_*.py`, `r02_*.py`).
- Durgā-Dhyānas um Nr. 127–134 ergänzt (Agni-, Jaya-, Viṣṇu-, Vindhyavāsinī-, Vana-, Rudrāṃśa-, Śūlinī-, Ṣoḍaśabhuja-Durgā); Nr. 128 und 131 mit Fassungen auf sanskritdocuments.org abgeglichen.

### Geändert
- `tools/dhyana.py`: Textdateien können mit Nummernbereich eingetragen werden (`("r02_t", 115, 126)`), Verse werden nach Nummer sortiert.

## Aufbau des Projekts (Kurzüberblick)
- `index.html` – die fertige Seite (wird gebaut, nicht von Hand bearbeiten).
- `version.json` – Versionsnummer; löst bei den Nutzern „Neue Version verfügbar“ aus.
- `tools/template.html` – Oberfläche (HTML, CSS, JavaScript, Texte der Oberfläche in 5 Sprachen).
- `tools/build.py` – baut `index.html` (`python tools/build.py`).
- `tools/*_text.py` / `tools/*_content.py` – Vedatexte mit Svaras bzw. Übersetzung, Erklärung, Wort für Wort.
- `tools/extra_texts.py` – Liste und Reihenfolge der weiteren Texte (`ORDER`).
- `tools/info_pages.py` – Fusszeile, Datenschutz, Hilfe & Kontakt, Rückmeldung.
- `tools/panchanga.js` – Pañcāṅgam-Berechnung.

---

## 2026-12-18

### Hinzugefügt (Dhyānam, Branch `content/dhyanam-subrahmanya-2`)
- Dhyānam: neuer Text **Subrahmaṇya-Dhyānas**, Nr. 42–78 wie im Buch (Jñānaśakti, Skanda, Agnijāta, Saurabheya, Gāṅgeya, Brahmaśāstā, Kārtikeya, Kumāra, Ṣaṇmukha, Tārakāri, Guha, Brahmacārī, Deśika, Krauñcabhedana, Śaktyāyudha, Śaravaṇabhava, Senānī, Devasenādhipati, Śaktidhara, Gajavāhana, Śikhivāhana, Bāhuleya, Bālasubrahmaṇya, Vallīkalyāṇa, Mahāvallī, Devasenā, Mayūra, Sumitracaṇḍeśvara, Guhāstra, Iḍumba), mit Übersetzung, Erklärung und Wort für Wort in fünf Sprachen; Druckfehler korrigiert und je Vers genannt, unsichere Verse markiert (`tools/dhy_data/sub1–3_t.py`, `sub1–3_c.py`, eingetragen in `tools/dhyana.py`).

- Dhyānam: neuer Text **Śiva-Mūrti-Dhyānas**, Nr. 79–114 (Liṅgodbhava, Umāmaheśvara, Vṛṣabhārūḍha, Naṭarāja, Kalyāṇasundara, Bhikṣāṭana, Kāmadahana, Tripurāri, Jalandharahara, Kālasaṃhāra, Gajāsurasaṃhāra, Vīrabhadra, Ardhanārīśvara, Caṇḍeśvarānugraha, Kaṅkāla, Harihara, Ekapāda, Cakradāna, Somāskanda, Candraśekhara, Vighneśvaraprasanna, Vyākhyāna-Dakṣiṇāmūrti, Nīlakaṇṭha, Kirātārjuna, Sukhāsana, Ānandatāṇḍava, Bhava, Brahmaśiraśchedaka, Daśabhuja-Aghora, Gaurītāṇḍava, Kālikātāṇḍava, Maheśvara, Amṛtamṛtyuñjaya, Rudra, Sandhyātāṇḍava, Śarabha); Nr. 115–126 folgen (`tools/dhy_data/siva1–3_t.py`, `siva1–3_c.py`).
- Dhyānam: neuer Text **Durgā-Dhyānas**, Nr. 139–149 (Navadurgā-Formen, Gaurī, Tripurabhairavī, achtarmige Mahākālī); übrige Durgā-/Kālī-Verse folgen (`tools/dhy_data/devi2_t.py`, `devi2_c.py`).
- Dhyānam: neuer Text **Devī-Dhyānas**, Nr. 173–183 (Bhūdevī, Tripurasundarī, Tulasī, Mātṛkās, Dhārikā-Caṇḍeśvarī, Prāṇaśakti); übrige Devī-Verse folgen (`tools/dhy_data/lak2_t.py`, `lak2_c.py`).
- Alle neuen Dhyānas: lange Komposita in ihre Glieder getrennt wie im Buch; Druckfehler korrigiert und je Vers genannt; Verse ohne zweite Quelle als unsicher markiert.

### Geändert
- `tools/dhyana.py`: ein Text kann aus mehreren Textdateien bestehen; Hinweis zur Vorlage gilt jetzt für alle Dhyāna-Texte.

## 2026-12-17 (Abend)

### Geändert
- Gaṇapati-Dhyānas: lange Komposita für bessere Lesbarkeit in ihre Glieder getrennt, wie im gedruckten Buch (z. B. „karastha kadalī cūta panasekṣuka modakam“ statt eines einzigen Wortes); dort, wo zwei Glieder durch Sandhi verschmolzen sind, bleibt die Verbindung bestehen (`tools/dhy_data/ganapati.py`).

## 2026-12-17

### Hinzugefügt (Startseite)
- Startseite, Frage „Warum kein einzelnes Buch“: Übersicht der Aufteilung als Karten – **Śruti** (vier Veden, die vier Schichten Saṃhitā, Brāhmaṇa, Āraṇyaka, Upaniṣad), **Smṛti** (Vedāṅgas, Mahābhārata mit Bhagavad Gītā, Rāmāyaṇa, Purāṇas, Dharmaśāstras) und **Śaiva-Schriften** (Āgamas, Tirumurai), jeweils mit IAST, in fünf Sprachen. Antworten im Wissensblock können jetzt neben Absätzen auch einen solchen Baum enthalten (`tools/know.py`, `tools/template.html`).

### Hinzugefügt (Dhyānam, Branch `content/dhyanam-ganapati`)
- Neue, eigene Bibliotheks-Gruppe **Dhyānam** (direkt nach Veda) für die Dhyāna-Ślokas aus „Sakala Devatā Dhyāna Mañjarī“ (Grantha-PDF, Gedenkausgabe für Śrī Jeyakāndha Gurukkaḷ). Erster Text: **Gaṇapati-Dhyānas**, Nr. 1–41 wie im Buch (Pañcamukha, Siddhi, die 32 Formen des Śrītattvanidhi, Mūṣika, Gaṇanāyaka, Kumbhodara, Balipīṭha, Aṅkuśāstra), mit Übersetzung, Erklärung und Wort für Wort in fünf Sprachen. Druckfehler des Buchs sind korrigiert und je Vers in der Erklärung genannt (`fix`); unsicher markiert: 1, 19, 27, 37, 38, 40, 41.
- Neue Dateien: `tools/dhyana.py` (Texte, Einheit „Dhyāna {n}“), `tools/dhy_data/ganapati.py` (Text), `tools/dhy_data/gan_c1–c4.py` (Inhalte), `tools/dhy_pdf.py` (Hilfswerkzeug: liest die Grantha-Schrift „Kunchithapatham“ aus dem PDF und gibt IAST aus; nicht Teil des Builds).
- Einheiten können jetzt einen eigenen Namen haben (`h`, in allen Schriften); er erscheint statt „Mantra {n}“ im Inhaltsverzeichnis und über dem Vers (`tools/template.html`, `tools/build.py`).

### Geändert
- Eigene Tags eines Textes (Feld `tags`) bleiben jetzt auch bei Sanskrit-Texten erhalten (`tools/build.py`).
- Bibliothek: Hinweis „Mehr Texte folgen“ mit genügend Kontrast (`--lab2` statt `--lab3`).
- `CLAUDE.md`, `README.md`: Gruppe Dhyānam beschrieben, Pendent ergänzt.

## 2026-12-15

### Hinzugefügt (Tirumurai, Branch `content/tevaram-1-1`)
- Neue, eigene Bibliotheks-Gruppe **Tirumurai** (zwischen Veda und Tiruppugazh) mit dem ersten Text: **Tevāram 1.1 · Tōṭuṭaiya ceviyaṉ** von Tiruñāṉacampantar (Tirup Piramapuram/Cīrkāḻi, Paṇ Naṭṭapāṭai), alle 11 Verse mit Tamil-Text, Umschrift (ISO 15919), Übersetzung, Erklärung und Wort für Wort in ta/de/en/fr/es. Text nach Project Madurai, Buchstabe für Buchstabe abgeglichen (mit thevaaram.org und Tamil-Wikisource verglichen; dort nur Sandhi-Schreibvarianten). Bedeutungen mit Poḻippurai, Kuṟippurai und der Übersetzung von V. M. Subramanya Aiyar auf thevaaram.org geprüft, in eigenen Worten.
- Dateien: `tools/tirumurai.py` (Liste `PATIKAMS`, Quellen, Hinweis), `tools/tm_data/p0101.py` (Verse und Inhalte); eingebunden in `tools/build.py`.
- Neue Einheit „Vers {n}“ (`pat`) für Tevāram-Verse in 5 Sprachen (`tools/template.html`).

### Geändert
- Bibliothek: Liste `GRP` um „Tirumurai“ (திருமுறை) ergänzt (`tools/template.html`).
- Startseite, Favoriten: Die Zeile unter dem Titel zeigt jetzt die Gruppe des Textes statt immer „Veda“ (`tools/template.html`).
- Über die Texte: Quelle der Tirumurai-Texte ergänzt, 5 Sprachen (`tools/info_pages.py`).
- README (Inhalt, Geplant, Aufbau) und `CLAUDE.md` (Gruppen) um die Tirumurai ergänzt.

## 2026-12-13

### Geändert
- Lesen: IAST-Schalter direkt beim Text, rechts neben „Vers für Vers / Gesamttext“ (gefüllt = an, Umriss = aus). Wirkt in beiden Ansichten, ist mit dem Schalter in den Einstellungen verbunden und wird ausgeblendet, wenn IAST die gewählte Schrift ist (`tools/template.html`).
- Einstellungen: Der Schalter für IAST steht jetzt direkt unter der Schriftwahl („Zusätzlich IAST (Latein) zeigen“) statt unter „Anzeige“ und wird ausgeblendet, wenn IAST selbst die gewählte Schrift ist. In der Einführung erscheint er beim Schritt zur Schrift (`tools/template.html`).
- Startseite, Frage „Warum kein einzelnes Buch“: Śruti und Smṛti genauer beschrieben – vier Veden und ihre Schichten, apauruṣeya, mündliche Überlieferung (UNESCO 2003), Vedāṅgas, Epen, Purāṇas, Dharmaśāstras, Vorrang der Śruti; 28 Śaiva-Āgamas und Tirumantiram; Einordnung der Texte auf Nandi (Śrī Rudram TS 4.5/4.7, Śrī Sūktam als Khila, Datierung der Gaṇapati-Upaniṣad, Tiruppugazh). Sieben neue Quellen (`tools/know.py`).

## 2026-12-06

### Hinzugefügt
- Startseite, „Hindu-Dharma – oft gefragt“: achte Frage „Kann man zum Hindu-Dharma oder zum Śaivismus übertreten?“ (kein allgemein anerkannter Ritus; Supreme Court 1970 Perumal Nadar: Übertritt durch ernsthafte Absicht und Lebensführung, keine Zeremonie nötig; Śuddhi des Arya Samaj, ISKCON; sechs Schritte der Himalayan Academy mit Nāmakaraṇa; Samaya-Dīkṣā; praktischer Rat), vier neue Quellen (`tools/know.py`).
- Startseite: neuer Block **„Hindu-Dharma – oft gefragt“** (vor der Fusszeile) mit sechs aufklappbaren Fragen in ta/de/en/fr/es: Warum kein einzelnes Buch wie Bibel/Koran (Śruti, Smṛti, Āgamas, Tirumurai; Urteil des Supreme Court of India 1966), gibt es keine Gesetze (Dharma, Manusmṛti 2.12 und 10.63, Yoga-Sūtra 2.30, ehrlicher Hinweis auf zeitgebundene Regeln), kann ich leben wie ich will (Karma, vier Puruṣārthas), darf ich alles (Ahiṃsā, Svadharma, Gītā, Tirukkuṟaḷ), muss ein Hindu beten (kein einheitliches Pflichtgebet; Sandhyāvandana nach Upanayana; Gītā 9.26; vier Wege), woran hält sich ein Śaiva (vier Pādas, Veden/Āgamas/Tirumurai, Meykaṇṭār, Pañcākṣara aus Śrī Rudram TS 4.5.8.1). Quellenliste unter dem Block. Inhalt in `tools/know.py`, eingebunden über `__KNOW__` in `tools/build.py` und `tools/template.html`.
- Startseite: siebte Frage „Warum gibt es Brahmanen-Priester – und warum bleibt das Amt in der Familie?“ (Ādiśaivas, parārtha-/ātmārtha-pūjā, Vater als Dīkṣā-Guru, Urteile des Supreme Court 2002/2015, Priester aller Kasten in Tamil Nadu seit 2021, Tirukkuṟaḷ 972, Nāyaṉmār aus vielen Gemeinschaften; beide Sichtweisen, kein Urteil), fünf neue Quellen. Block steht jetzt direkt nach „Über Nandi“.

## 2026-12-05

### Hinzugefügt (Tiruppugazh 2, 5, 7, 8)
- Lieder 2 und 5 (Vināyakar Tuti) sowie 7 und 8 (Tirupparaṅkuṉṟam) freigegeben (`HOLD` in `tools/tiruppugazh.py` geleert). Vorher mit Quellen geprüft, da kaumaram.com nicht erreichbar war: mayuragiri.com (alle vier), Gopalasundaram über rangammalmanikkavel.blogspot.com bzw. murugaa.com (2, 5, 7). Korrigiert in `tools/tp_data/b01.py`, u. a.: Lied 2 „மணி“ = Glöckchen, Schluss als Anrede an Gaṇapati; Lied 5 zweite Hälfte = Kṛṣṇa stiehlt die Milch der Hirten, Gaṇapati vertreibt die Klagenden; Lied 7 „வழிவழி அடியவர்“ = Māṇikkavācakar unter dem Kuruntam-Baum, Ambalam = Chidambaram. Nicht belegbare Aussagen gestrichen. Alle vier bleiben wegen einzelner Wörter als „unsicher“ markiert; Lied 8 ist erst mit einer Quelle geprüft.

### Geändert (Audit-Massnahmen, Branch `perf/audit-massnahmen`)
- **Leistung:** `index.html` enthält nur noch das Gerüst (4,5 MB → 0,38 MB, komprimiert 1,18 MB → 0,12 MB). Inhalte je Text in `data/<id>.<hash>.json`, geladen beim Öffnen; Suchindex je Sprache/Schrift in `data/s-*.json`, geladen bei der ersten Suche. Gemessen (Handy-Simulation, 4× langsamere CPU): grösstes Element sichtbar nach 1,05 s statt 4,3 s. Anpassungen in `tools/build.py` und `tools/template.html` (Laden, Fehlermeldung mit „Nochmals versuchen“, 5 Sprachen).
- **Offline:** neuer Service Worker `sw.js`; gelesene Texte, Schriften und Seite funktionieren ohne Internet. Veraltete Daten werden automatisch aus dem Zwischenspeicher entfernt.
- **Datenschutz:** Schriften selbst gehostet (`fonts/`, `tools/fonts.py`), keine Verbindung mehr zu Google. Datenschutzerklärung angepasst (Schriften, Offline-Speicher, Verantwortlicher mit Kontakt über das Formular), „Über die Texte“ um die Tiruppugazh-Quelle ergänzt; Stand 5. Dezember 2026 (`tools/info_pages.py`).
- **Tiruppugazh-Anzeige:** Rāga/Tāḷa bzw. Santham erscheinen nur, wenn das Buch sie angibt (vorher leere „Rāga: · Tāḷa:“).
- **Barrierefreiheit (axe, WCAG 2 AA, hell/dunkel, Handy/Desktop: 0 Verstösse):** helles Gold dunkler (`#86611a`), Rot im dunklen Thema heller (`#f05a5c`) mit dunkler Schrift auf roten Knöpfen (`--ontint`), kleine Zusatztexte mit stärkerem Kontrast, Vor/Zurück-Knöpfe immer mit Namen, geschlossene Dialoge (Einstellungen, Textmenü) mit `inert`, Menüeintrag „Abbrechen“ mit Rolle.

### Hinzugefügt (Audit-Massnahmen)
- **Suchmaschinen:** Beschreibung, Canonical, Open-Graph- und Twitter-Angaben im Kopf; Vorschaubild `og.png`; statische Seite je Text `t/<id>.html` (Text in Originalschrift und IAST, englische Übersetzung, Link in die App) und `sitemap.xml` (`tools/static_pages.py`).
- **Prüfung:** Rauchtest `tests/smoke.py` (alle Texte, Gesamttext, Suche, JS-Fehler) und GitHub-Workflow `.github/workflows/check.yml` (Build aktuell + Rauchtest bei jedem Pull Request); `requirements.txt` mit festen Versionen.
- **Regeln:** Git-Ablauf mit Branch und Pull Request in `AGENTS.md` und `CLAUDE.md`; README-Abschnitt „Aufbau“ neu, Pendenzen ergänzt. Die Tiruppugazh ist ein gemeinfreies Werk; eine Erlaubnis für die Abschrift ist darum nicht als Pendenz aufgeführt.

### Hinzugefügt
- Neue, eigene Bibliotheks-Gruppe **Tiruppugazh** (getrennt von Veda): Vināyakar Tuti (Lieder 1, 3, 4), Nūl · Muttaittaru (6), Tirupparaṅkuṉṟam (9–20), Tiruccentūr (21–50) – 46 Lieder. Jedes Lied mit Rāgam, Tāḷam, Santham, Tamil-Text (Segmente wie im Buch), Umschrift (ISO 15919), Übersetzung, Erklärung und Wort für Wort in ta/de/en/fr/es. Text per Tamil-Texterkennung aus dem PDF von Ingersol erfasst und Stelle für Stelle am Seitenbild geprüft; Bedeutungen mit kaumaram.com u. a. abgeglichen, nicht belegbare Aussagen gestrichen, Zweifel als „unsicher“ markiert.
- Dateien: `tools/tiruppugazh.py` (Bündelung nach Ort, Tags, Quellen), `tools/tp_data/b01.py`–`b05.py` (je 10 Lieder). Lieder 2, 5, 7, 8 vorerst zurückgehalten (`HOLD`), bis sie mit einer Quelle geprüft sind.

### Geändert
- Bibliothek (`tools/template.html`): Gruppen werden jetzt dynamisch aus `GRP` erzeugt (Veda, Tiruppugazh), je mit eigener Zahl und eigenem Auf-/Zuklappen. Die Zeile über dem Titel zeigt die Gruppe des Textes.
- Leseansicht für Tamil-Texte (`lang: "ta"`): Rāgam/Tāḷam/Santham über dem Lied, Zeilenumbruch nach jeder Liedzeile, keine Daṇḍas; neue Einheit „Lied {n}“ (5 Sprachen).
- `tools/build.py`: Tiruppugazh-Texte eingebunden; Feld `grp` je Text; Tamil-Tags übernommen.
- `CLAUDE.md`: Regeln zu den Gruppen und „Wahrheit vor Vollständigkeit“. README: Inhalt, Pendent, Quellen.
- `.gitignore`: alle `__pycache__`-Ordner.

## 2026-12-04

### Hinzugefügt (abends, Tags)
- Tags (`tools/build.py`, `tools/template.html`): Jeder Text bekommt automatisch Standard-Tags mit seinem Namen in IAST, einfacher Lateinschreibung (z. B. „Sri Suktam“), Tamil, Devanagari und Grantha. Sie stehen unten bei jedem Text („Tags“). Eigene Tags lassen sich dort hinzufügen und wieder entfernen (gespeichert nur auf dem Gerät, Feld `tags`; reisen mit dem persönlichen Link mit). Tippen auf einen Tag startet die Suche über alle Texte.
- Suche findet Texte jetzt auch über Standard- und eigene Tags (Treffer-Art „Tag“). Hochgestellte Ziffern der Tamil-Umschrift (z. B. க³) werden beim Suchen ignoriert.
- Einführung: neuer Schritt „Suchen und Tags“ (jetzt 9 Schritte) und im letzten Schritt ein Hinweis, dass Nandi keine persönlichen Daten speichert, alles nur auf dem Gerät liegt und man für ein anderes Gerät den persönlichen Link braucht. 5 Sprachen.

### Geändert (abends)
- Knopf „Nach oben“ wird jetzt schon nach 5 Sekunden ohne Scrollen blass (vorher 10).
- Umschalter „Vers für Vers | Gesamttext“ ist jetzt auf allen Bildschirmgrössen mittig (CSS-Klasse `vseg`; vorher kollidierte `seg2` mit den Umschaltern in den Einstellungen).
- Knopf „Nach oben“ wird nach 10 Sekunden ohne Scrollen blass (30 % Deckkraft), bleibt aber sichtbar; beim Scrollen oder Darüberfahren wieder kräftig.

### Hinzugefügt (abends)
- Suche (`tools/template.html`): Lupe oben in der Leiste. In einem Text sucht sie nur in diesem Text, auf der Startseite (eigenes Suchfeld unter dem Logo) in allen Texten. Gesucht wird im Text (gewählte Schrift und IAST), in Übersetzung, Erklärung und Wort für Wort der eingestellten Sprache; Treffer mit Fundstelle, Art und hervorgehobenem Ausschnitt, Tippen springt zum Vers. Svaras und Diakritika werden ignoriert, „sh“/„ch“ und doppelte Vokale gelten wie einfache (z. B. „shiva“ findet „śiva“). Höchstens 150 Treffer werden gezeigt. 5 Sprachen.
- Knopf „Nach oben“: runder, halbtransparent roter Knopf mit Pfeil unten rechts, erscheint nach etwas Scrollen und bringt ganz nach oben.

### Geändert (später am Tag)
- Gesamttext (`tools/template.html`): Statt des Knopfs „Gesamttext lesen“ und des Menüeintrags gibt es unter der Textbeschreibung einen Umschalter „Vers für Vers | Gesamttext“ (5 Sprachen). „Vers für Vers“ führt zurück zum zuletzt gelesenen Vers dieses Textes (neu gespeichert pro Text in `vp`).
- Der Gesamttext gehört nicht mehr zur Versfolge: keine Vor/Zurück-Pfeile und keine Zählung „x von n“, kein Lesefortschritt, nicht per Pfeiltaste erreichbar. Adresse `#<text>-ganz`.
- Bibliothek: „Gesamttext“ steht als erster Eintrag unter jedem Text, mit eigenem Symbol und ohne Fortschritts-Häkchen.

### Hinzugefügt
- Leseansicht (`tools/template.html`): Knopf „Gesamttext lesen“ unter der Textbeschreibung springt direkt zum Gesamttext; im Gesamttext wird er zu „Zum Anfang“. Zusätzlich Eintrag „Gesamttext lesen“ im Menü des Texttitels. 5 Sprachen.
- Leseansicht (`tools/template.html`): Jeder Text hat am Schluss einen eigenen Abschnitt „Gesamttext“ (ta/de/en/fr/es). Er zeigt den ganzen Text am Stück, ohne Übersetzung, Erklärung oder Wort für Wort, in der gewählten Schrift; Svaras und IAST folgen den Einstellungen. Bei Śrī Rudram mit Zwischentiteln Namakam/Camakam; noch nicht übertragene Mantras werden übersprungen. Der Abschnitt wird automatisch für jeden Text erzeugt, auch für künftige, und zählt nicht zum Lesefortschritt.

## 2026-12-03

### Hinzugefügt (später am Tag)
- Neuer Text **Pavamāna Sūktam** (`tools/pavamana_text.py`, `tools/pavamana_content.py`): 14 Teile nach StotraSamhita, mit Svaras, Übersetzung, Erklärung und Wort für Wort in 5 Sprachen (Entwurf; Übersetzungen der gleichen Verse aus Puṇyāhavācanam und Pañca Śānti übernommen, Erklärungen eigens).
- Neuer Text **Varuṇa Sūktam** (`tools/varuna_text.py`, `tools/varuna_content.py`): 5 Mantras (TS 1.5.11, 1.2.8, 3.4.11, 1.5.11, 2.1.11) nach StotraSamhita, vollständig in 5 Sprachen (Entwurf).
- Reihenfolge (`tools/extra_texts.py` ORDER): beide unter „Śānti und Reinigung“ nach Prokṣaṇa und vor Puṇyāhavācanam; README „Inhalt“ ergänzt.

### Entfernt (später am Tag)
- Bibliothek (`tools/extra_texts.py`): Namakam und Camakam als eigene Einträge entfernt, weil Śrī Rudram beide vollständig enthält. Die Daten (`namakam_*.py`, `camakam_*.py`) bleiben, Śrī Rudram baut darauf auf.

### Geändert (später am Tag)
- Einführung (`tools/template.html`): neuer Schritt „Aktualisierungen“ mit dem Schalter „Hinweis bei neuer Version“ (jetzt 8 Schritte).
- Neue Version (`tools/template.html`): Die Hinweis-Meldung zählt jetzt 15 Sekunden herunter und aktualisiert die Seite danach von selbst, wenn man nicht vorher auf „Aktualisieren“ tippt.
- Einstellungen: neuer Bereich „Aktualisierungen“ mit dem Schalter „Hinweis bei neuer Version“ (Standard: ein; Feld `un` in den gespeicherten Einstellungen). Aus = die Seite aktualisiert sich bei einer neuen Version sofort ohne Hinweis. Texte in 5 Sprachen. Schutz gegen Endlos-Neuladen, falls der Browser noch die alte Seite aus dem Zwischenspeicher liefert (`sessionStorage` „nandiUpd“).
- Meldung „Neue Version verfügbar“ (`tools/template.html`): Die Seite dahinter wird jetzt unscharf (geblurt) und leicht abgedunkelt, bis man auf „Aktualisieren“ tippt.
- Vākya-Pañcāṅgam (`tools/panchanga.js`): Der Vākya-Tag zählt jetzt ab Sonnenaufgang in Laṅkā (≈ 5:30 IST = 0:00 UT) statt ab dem örtlichen Sonnenaufgang. Mit einem gedruckten tamilischen Vākya-Kalender (Dez. 2026, Zürcher Zeit) verglichen: Tithi- und Nakṣatra-Enden liegen jetzt höchstens etwa 20 Minuten daneben (vorher etwa 7 Stunden). Hinweistext dazu in 5 Sprachen angepasst (`tools/template.html`).
- Saṅkalpam (`tools/template.html`): Ort sowie Strasse und Nummer sind freiwillig. Bleiben sie leer, erscheinen sie auch nicht im Saṅkalpam; der Ort wird nicht mehr automatisch aus der Zeitzone eingesetzt. Sobald etwas eingetragen ist, wird der Saṅkalpam sofort aktualisiert.

### Hinzugefügt
- Einführung: eigener Schritt „Welches Pañcāṅgam?“ (Tirukkaṇita oder Vākya, mit kurzer Erklärung).
- Saṅkalpam-Ort: bei „automatisch“ kann Staat/Region selbst gewählt werden (Einstellungen und Einführung).
- Pañcāṅgam: rechts bei jedem Wert, bis wann er gilt (Uhrzeit, Wochentag oder Datum); für Tirukkaṇita und Vākya; Tirukkaṇita-Zeiten gegen Swiss Ephemeris geprüft (`tools/panchanga.js`, `tools/template.html`).
- Pañcāṅgam wählbar: **Tirukkaṇita** (Standard) oder **Vākya** – in den Einstellungen und in der Einführung; die Startseite zeigt, welches gewählt ist. Vākya nach dem klassischen Tabellenverfahren (Candravākyas, Sonnen-Vākyas), noch nicht mit gedrucktem Vākya-Pañcāṅgam geprüft (`tools/panchanga.js`, `tools/template.html`).
- Pañcāṅgam: Rāśi (Mond), Yoga und Karaṇa zum Sonnenaufgang sowie Lagna für die aktuelle Uhrzeit; geprüft gegen Swiss Ephemeris (`tools/panchanga.js`, `tools/build.py`, `tools/template.html`).
- `CHANGELOG.md` (diese Datei) und `AGENTS.md`: Pflicht, jede Änderung hier festzuhalten.
- Seite **Rückmeldung senden** (`#rueckmeldung`): Formular über Web3Forms mit hCaptcha, Link zu GitHub-Issues (`tools/info_pages.py`, `tools/template.html`).
- Seiten **Datenschutz** (`#datenschutz`) und **Hilfe & Kontakt** (`#hilfe`) in 5 Sprachen; Fusszeile auf der Startseite mit Zweck (nicht kommerziell), KI-Hinweis und „Erstellt von Mathusan Sharma Aiyadurai Iyer“.
- Hinweis „Neue Version verfügbar“ mit Knopf „Aktualisieren“; Einstellungen und Fortschritt bleiben erhalten (`version.json`, `tools/build.py`).
- Einstellungen: „Gesamten Lesefortschritt zurücksetzen“.
- Kopfzeile: A−/A+ für die Textgrösse auf jeder Textseite; wirkt auch auf Übersetzung, Erklärung, Wort für Wort.
- Vorlesen: runde Play/Pause-Knöpfe getrennt für Übersetzung und Erklärung.
- Neue Texte: Bhū Sūktam, Bhāgya Sūktam, Puṇyāhavācanam, Mantrapuṣpam, Ghoṣa Śānti, Navagraha Sūktam, Mṛttikā Sūktam, Medhā Sūktam.
- `CLAUDE.md`: Regeln für die thematische Reihenfolge neuer Texte.

### Geändert
- Saṅkalpam: Sri Lanka wie Indien (Jambū/Bhārata/Bhārata).
- Saṅkalpam: jetzt jeder Kontinent belegt – übriges Asien Jambū/Kimpuruṣa/Hari, Südamerika Puṣkara/Mahānasa/Mahānasa, Afrika Śālmali/Sukodaya/Sukodaya (Südamerika und Afrika nach Pure Sankalpa, vom Betreiber so gewählt); Hinweistext nennt die Quellen (`tools/build.py`, `tools/template.html`).
- Saṅkalpam: Zuordnung nach Kontinent – ganz Nordamerika (inkl. Mexiko, Mittelamerika, Karibik) Krauñca/Ramaṇaka/Aindra, ganz Ozeanien Śālmala/Śveta/Śveta (`skRow` in `tools/template.html`).
- Pañcāṅgam: Endzeiten im Format TT.MM.YY - HH:MM:SS (sekundengenau). Auf dem Handy eigene Darstellung: pro Eintrag Bezeichnung und Endzeit oben, Wert mit IAST darunter, Trennlinien (`tools/template.html`).
- Saṅkalpam-Ort: Wird das Land von Hand gewählt, wird nicht mehr die Stadt der Zeitzone (z. B. „Zurich“) als Ort übernommen (`skLoc` in `tools/template.html`).
- Kopfzeile: Nandi-Logo auf allen Bildschirmgrössen wie auf dem Handy (Menü, dann Logo); auf dem Computer nicht mehr in der Seitenleiste (`tools/template.html`).
- Bibliothek: Ordner „Veda“ grösser und hervorgehoben, mit Anzahl der Texte.
- Bibliothek thematisch geordnet: Anfang (Gaṇapati, Puruṣa, Nārāyaṇa) → weitere Gottheiten → Śiva → Devī → Grahas/Āyuṣya → Śānti und Reinigung → Mantrapuṣpam → Śivapūjā Vedamantrāḥ zuletzt (`tools/extra_texts.py`).
- Prokṣaṇa Mantrāḥ: vollständige Sammlung mit 10 Teilen statt nur „Āpo hi ṣṭhā“.
- Wort für Wort erscheint jetzt in der gewählten Schrift (vorher immer Devanagari) (`tools/build.py`).
- Vorlesen bevorzugt natürlichere Gerätestimmen.
- Einführung passt in den sichtbaren Bildschirm, Knöpfe immer sichtbar; Standard-Theme ist **Hell**.
- Einstellungen: Kopfzeile mit „Fertig“ bleibt beim Scrollen stehen.
- Śivapūjā-Mantra 84: Svaras nach Mahānārāyaṇa-Quelle.

### Entfernt
- Kopfzeile: Abschnittstitel (z. B. „Shanti-Mantra“) – ersetzt durch A−/A+.
- Knopf „Vers vorlesen“.
- Öffentliche E-Mail-Adresse auf „Hilfe & Kontakt“ (ersetzt durch Formular).

## 2026-12-02

### Hinzugefügt
- Neue Texte: Durgā Sūktam, Śrī Sūktam mit Śeṣam, Brahma Sūktam, Pañca Śānti, Āyuṣya Sūktam, Prokṣaṇa Mantra, Viṣṇu Sūktam, Rudra Sūktam, Namakam, Camakam, Śrī Rudram (vollständig).
- **Śivapūjā Vedamantrāḥ** (176 Nummern nach gedruckter Vorlage): 118 übertragen, mit Übersetzung, Erklärung, Wort für Wort; 58 noch offen (Liste im README unter „Pendent“).
- Startseite: Shiva-Yantra (Bindu, Ṣaṭkoṇa, 8-blättriger Lotus, Bhūpura mit 4 Toren).
- Design „Tempel“: warme Töne, Gold-Akzente, Serifen-Überschriften; Schriftzug „Nandi“ in Yatra One, Oberfläche in Mukta.
- „Meine Bibliothek“ mit Favoriten (Buch links antippen, ॐ erscheint rechts).
- Einführung für neue Besucher (Sprache, Schrift, Theme, Zeitzone/Ort, Anzeige, Favoriten).
- Saṅkalpam auf der Startseite: Dvīpa/Varṣa/Khaṇḍa nach Stotrasagar, dazu Land, Staat, Ort, Strasse; Ort automatisch aus der Zeitzone oder in den Einstellungen wählbar.
- README: Pendenzenliste.

### Geändert
- Fortschritt als Linie statt Ring; in der Bibliothek unter dem Titel.
- Startseite neu geordnet: Über Nandi → Meine Bibliothek → Pañcāṅgam → Saṅkalpam.

### Entfernt
- Karte „Weiterlesen“, Abschnitt „Bald verfügbar“ (als Plan ins README), Kolam-Ornament, Wörter „im Ausland“.
- `__pycache__` aus dem Repository.

## Vor dem 2026-12-02 (frühere Arbeit, zusammengefasst)
- Grundgerüst der Seite: Gaṇapati Upaniṣad, Puruṣa Sūktam, Nārāyaṇa Sūktam mit Svaras; Schriften Grantha, Tamil, Devanagari, IAST; Sprachen English, Tamil, Deutsch, Français, Español.
- Pañcāṅgam (Dṛk, Lahiri), Zeitzonen im Windows-Stil, Einstellungen pro Gerät mit Übertragungslink, Easter Egg am Liṅga, Favicon.
