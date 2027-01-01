/* Prüft das Pañcāṅgam Tag für Tag: Ein Wert darf nur wechseln, wenn sein angegebenes Ende erreicht ist.
   Aufruf: node tests/panchanga.js */
const fs = require("fs"), path = require("path");
const src = fs.readFileSync(path.join(__dirname, "../tools/panchanga.js"), "utf8");
const PN = new Function(src + ";return PN")();
const DAY = 864e5, KEYS = ["yi", "ay", "rtu", "masa", "pk", "ti", "nk", "yg", "cr"], errors = [];
for (const [sys, tz, lat, lon] of [["drk", "Europe/Zurich", 47.37, 8.54], ["vakya", "Asia/Kolkata", 13.08, 80.27]]) {
  let prev = null;
  for (let i = 0, t0 = Date.UTC(2026, 11, 1, 12); i < 500; i++) {
    const now = new Date(t0 + i * DAY), r = PN.compute(tz, lat, lon, now, sys);
    if (prev) for (const k of KEYS) {
      const due = !!prev.end[k] && prev.end[k] <= r.inst;
      if ((r[k] !== prev[k]) !== due) errors.push(`${sys} ${now.toISOString().slice(0, 10)} ${k}: ${prev[k]} -> ${r[k]}`);
    }
    prev = r;
  }
}
// 2026/27 = Parābhava (39), ab Mitte April 2027 = Plavaṅga (40); Zählung ab Prabhava = 0
for (const [d, yi] of [["2026-12-31", 39], ["2027-01-01", 39], ["2027-01-20", 39], ["2027-04-20", 40]]) {
  const got = PN.compute("Europe/Zurich", 47.37, 8.54, new Date(d + "T12:00:00Z")).yi;
  if (got !== yi) errors.push(`Saṃvatsara am ${d}: ${got} statt ${yi}`);
}
if (errors.length) { console.error(errors.slice(0, 20).join("\n")); process.exit(1); }
console.log("OK: Pañcāṅgam geprüft");
