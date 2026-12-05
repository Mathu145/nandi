# Hinweise für alle, die an Nandi arbeiten (Menschen und KI-Werkzeuge)

**Pflicht 1 – Changelog:** Jede Änderung bekommt im selben Commit einen Eintrag in `CHANGELOG.md`
(neueste oben, ein Abschnitt pro Tag, Gruppen *Hinzugefügt* / *Geändert* / *Entfernt*, jeweils was und wo).
Das gilt für jede Person und jedes Werkzeug, ohne Ausnahme.

**Pflicht 2 – Git-Ablauf:** Nie direkt auf `main` committen oder pushen. Jede Änderung auf einem eigenen Branch
(`feat/…`, `fix/…`, `content/…`, `docs/…`, `perf/…`), Commits nach Conventional Commits, dann ein Pull Request mit
Zweck, Änderungen, Testschritten und Risiken. Zusammengeführt wird nur vom Projektinhaber nach dem Review.
Der Workflow `.github/workflows/check.yml` (Build + Rauchtest) muss grün sein.

Weitere Regeln (Reihenfolge der Bibliothek, Gruppen, Wahrheit vor Vollständigkeit, Inhalte in 5 Sprachen, Bauen) stehen in `CLAUDE.md` und gelten genauso.
