"""Baut index.html neu: Texte -> Schriften (Aksharamukha) -> Vorlage.
Aufruf:  pip install aksharamukha  &&  python tools/build.py
"""
import json, os, sys, warnings
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from aksharamukha import transliterate as t
import gu_text, gu_content, gu_ta, ps_text, ps_content, ns_text, ns_content, sp_text

SCRIPTS = {"gran": "Grantha", "taml": "Tamil", "deva": "Devanagari", "iast": "IAST"}
NUMS = {"gran": "௦௧௨௩௪௫௬௭௮௯", "taml": "௦௧௨௩௪௫௬௭௮௯", "deva": "०१२३४५६७८९", "iast": "0123456789"}

def convert(units):
    out = []
    for uid, n, g, lines, c in units:
        d = {"id": uid, "n": n, "g": g, "l": {}, "term": [x[1] for x in lines]}
        for k, s in SCRIPTS.items():
            d["l"][k] = [x[0] if s == "Devanagari" else t.process("Devanagari", s, x[0]).strip() for x in lines]
        d.update(c)
        if d.get("w"):
            ww = []
            for w, m in d["w"]:
                isdev = any("\u0900" <= ch <= "\u097F" for ch in w)
                src = "Devanagari" if isdev else "IAST"
                ww.append([{k: (w if s == src else t.process(src, s, w).strip()) for k, s in SCRIPTS.items()}, m])
            d["w"] = ww
        out.append(d)
    return out

# Ganapati Upanishad: Tamil einfügen
gu_units = []
for uid, n, lines in gu_text.U:
    c = gu_content.C[uid]; ta = gu_ta.TA[uid]
    c = {"t": dict(c["t"], ta=ta["t"]), "e": dict(c["e"], ta=ta["e"]),
         "w": [(w, dict(m, ta=ta["w"][i])) for i, (w, m) in enumerate(c["w"])]}
    g = "ph" if isinstance(n, int) and n > 10 else None
    gu_units.append((uid, n, g, lines, c))
ns_units = [(uid, n, g, lines, ns_content.C[uid]) for uid, n, g, lines in ns_text.U]
ps_units = [(uid, n, g, lines, ps_content.C[uid]) for uid, n, g, lines in ps_text.U]

import importlib, extra_texts
def _extra():
    out = []
    for m in extra_texts.ordered():
        tm = importlib.import_module(m["id"] + "_text"); cm = importlib.import_module(m["id"] + "_content")
        units = [(uid, n, g, lines, dict(cm.C.get(uid, {}))) for uid, n, g, lines in tm.U]
        out.append({"id": m["id"], "title": m["title"], "unit": m["unit"], "lede": m["lede"], "note": m["note"],
                    "src": m["src"], "units": convert(units)})
    return out
EXTRA = _extra()

TEXTS = [
 {"id": "gu", "title": "Gaṇapati Upaniṣad", "unit": "sec",
  "lede": {"ta": "கணபதியை பிரம்மமாகப் போற்றும் சிறிய உபநிஷத். கிருஷ்ண யஜுர் வேதத்தின் தைத்திரீய முறைப்படி ஸ்வரங்களுடன்.",
           "de": "Eine kurze Upanishad, die Ganapati als Brahman verehrt. Mit Svaras im Taittirīya-Stil des Krishna Yajur Veda.",
           "en": "A short Upanishad that honours Ganapati as Brahman. With svaras in the Taittirīya style of the Krishna Yajur Veda.",
           "fr": "Une courte Upanishad qui honore Ganapati comme Brahman. Avec svaras dans le style Taittirīya du Krishna Yajur Veda.",
           "es": "Un breve Upanishad que honra a Ganapati como Brahman. Con svaras al estilo Taittirīya del Krishna Yajur Veda."},
  "note": {"ta": "கணபதி உபநிஷத் (அதர்வசீர்ஷம்) அதர்வ வேதத்தைச் சேர்ந்தது; இங்கே தைத்திரீய மரபின் ஸ்வரங்களுடன் தரப்பட்டுள்ளது.",
           "de": "Die Ganapati Upanishad (Atharvaśīrṣa) wird dem Atharva Veda zugeordnet; hier steht sie mit den Svaras der Taittirīya-Tradition.",
           "en": "The Ganapati Upanishad (Atharvaśīrṣa) is assigned to the Atharva Veda; it is shown here with the svaras of the Taittirīya tradition.",
           "fr": "La Ganapati Upanishad (Atharvaśīrṣa) est rattachée à l'Atharva Veda ; elle est présentée ici avec les svaras de la tradition Taittirīya.",
           "es": "El Ganapati Upanishad (Atharvaśīrṣa) se atribuye al Atharva Veda; aquí aparece con los svaras de la tradición Taittirīya."},
  "src": [["https://sanskritdocuments.org/doc_veda/ganapatiaccent.html", "sanskritdocuments.org · sasvara"],
          ["https://ambuda.org/proofing/gnnptythrvshiirss/", "Sukthankar 1981 · ambuda.org"],
          ["https://en.wikipedia.org/wiki/Ganapati_Atharva%C5%9B%C4%ABr%E1%B9%A3a", "Wikipedia"]],
  "units": convert(gu_units)},
 {"id": "ps", "title": "Puruṣa Sūktam", "unit": "man",
  "lede": {"ta": "பிரபஞ்ச புருஷனைப் பற்றிய புகழ்பெற்ற சூக்தம், கிருஷ்ண யஜுர் வேதத்தின் தைத்திரீய ஆரண்யகப் பாடம், உத்தர நாராயணத்துடன்.",
           "de": "Der berühmte Hymnus an den kosmischen Purusha, in der Fassung des Taittirīya Āraṇyaka (Krishna Yajur Veda), mit dem Uttaranārāyaṇa.",
           "en": "The famous hymn to the cosmic Purusha, in the Taittirīya Āraṇyaka version (Krishna Yajur Veda), with the Uttaranārāyaṇa.",
           "fr": "Le célèbre hymne au Purusha cosmique, dans la version du Taittirīya Āraṇyaka (Krishna Yajur Veda), avec l'Uttaranārāyaṇa.",
           "es": "El célebre himno al Purusha cósmico, en la versión del Taittirīya Āraṇyaka (Krishna Yajur Veda), con el Uttaranārāyaṇa."},
  "note": {"ta": "புருஷ சூக்தம் ரிக் வேதத்திலும் (10.90) மற்ற வேதங்களிலும் சிறு வேறுபாடுகளுடன் உள்ளது; இங்கே தைத்திரீய ஆரண்யகப் பாடம் ஸ்வரங்களுடன்.",
           "de": "Das Purusha Suktam steht auch im Rig Veda (10.90) und, leicht abgewandelt, in den anderen Veden; hier die Fassung des Taittirīya Āraṇyaka mit Svaras.",
           "en": "The Purusha Suktam also appears in the Rig Veda (10.90) and, slightly varied, in the other Vedas; this is the Taittirīya Āraṇyaka version with svaras.",
           "fr": "Le Purusha Suktam figure aussi dans le Rig Veda (10.90) et, légèrement modifié, dans les autres Védas ; voici la version du Taittirīya Āraṇyaka avec svaras.",
           "es": "El Purusha Suktam aparece también en el Rig Veda (10.90) y, con ligeras variantes, en los demás Vedas; esta es la versión del Taittirīya Āraṇyaka con svaras."},
  "src": [["https://sanskritdocuments.org/doc_veda/puruSukta.html", "sanskritdocuments.org · sasvara (Rajagopal Iyer)"],
          ["https://en.wikipedia.org/wiki/Purusha_Sukta", "Wikipedia"]],
  "units": convert(ps_units)},
 {"id": "ns", "title": "Nārāyaṇa Sūktam", "unit": "man",
  "lede": {"ta": "இதயத்தில் வசிக்கும் பரம்பொருளைப் போற்றும் சூக்தம், கிருஷ்ண யஜுர் வேதத்தின் தைத்திரீய ஆரண்யகம் 10.13 இலிருந்து.",
           "de": "Der Hymnus an das höchste Wesen, das im Herzen wohnt, aus dem Taittirīya Āraṇyaka 10.13 (Krishna Yajur Veda).",
           "en": "The hymn to the Supreme who dwells in the heart, from the Taittirīya Āraṇyaka 10.13 (Krishna Yajur Veda).",
           "fr": "L'hymne au Suprême qui demeure dans le cœur, tiré du Taittirīya Āraṇyaka 10.13 (Krishna Yajur Veda).",
           "es": "El himno al Supremo que mora en el corazón, del Taittirīya Āraṇyaka 10.13 (Krishna Yajur Veda)."},
  "note": {"ta": "ஸ்வரங்கள்: ராஜகோபால் ஐயர்; சரிபார்ப்பு: ராஜகோபால் ஐயர், ஸ்வாமி மஹாயோகானந்தா (sanskritdocuments.org). அனுமதியுடன் பயன்படுத்தப்பட்டது.",
           "de": "Svaras gesetzt von Rajagopal Iyer, korrekturgelesen von Rajagopal Iyer und Swami Mahayogananda (sanskritdocuments.org). Mit Erlaubnis verwendet.",
           "en": "Accents encoded by Rajagopal Iyer, proofread by Rajagopal Iyer and Swami Mahayogananda (sanskritdocuments.org). Used with permission.",
           "fr": "Accents encodés par Rajagopal Iyer, relus par Rajagopal Iyer et Swami Mahayogananda (sanskritdocuments.org). Utilisé avec autorisation.",
           "es": "Acentos codificados por Rajagopal Iyer, revisados por Rajagopal Iyer y Swami Mahayogananda (sanskritdocuments.org). Usado con permiso."},
  "src": [["https://sanskritdocuments.org/doc_veda/narayanasukta.html", "sanskritdocuments.org · sasvara (Rajagopal Iyer)"],
          ["https://en.wikipedia.org/wiki/Narayana_sukta", "Wikipedia"]],
  "units": convert(ns_units)},
 *EXTRA,
 {"id": "sp", "title": "Śivapūjā Vedamantrāḥ", "unit": "man",
  "lede": {"ta": "சிவபூஜையில் ஓதப்படும் 176 வேத மந்திரங்கள், நூலில் உள்ள எண்ணிக்கைப்படி.",
           "de": "Die 176 Vedamantras der Shiva-Puja, nummeriert wie in der Vorlage.",
           "en": "The 176 Vedic mantras of the Shiva puja, numbered as in the source book.",
           "fr": "Les 176 mantras védiques de la Shiva puja, numérotés comme dans le livre source.",
           "es": "Los 176 mantras védicos de la Shiva puja, numerados como en el libro fuente."},
  "note": {"ta": "அச்சிட்ட கிரந்த நூலிலிருந்து (பக். 123–160) படிப்படியாக எழுதப்படுகிறது. வரைவு, இன்னும் சரிபார்க்கப்படவில்லை; மொழிபெயர்ப்புகள் பின்னர் வரும்.",
           "de": "Wird Schritt für Schritt aus der gedruckten Grantha-Vorlage (S. 123–160) übertragen. Entwurf, noch nicht geprüft; Übersetzungen folgen.",
           "en": "Being transcribed step by step from the printed Grantha source (pp. 123–160). Draft, not yet checked; translations will follow.",
           "fr": "Transcrit pas à pas d'après la source imprimée en grantha (p. 123–160). Brouillon, pas encore vérifié ; les traductions suivront.",
           "es": "Se transcribe paso a paso desde la fuente impresa en grantha (pp. 123–160). Borrador, aún sin revisar; las traducciones llegarán."},
  "src": [],
  "units": convert(sp_text.units())},
]
import unicodedata
def _ascii(x):
    x = x.replace("ś", "sh").replace("Ś", "Sh").replace("ṣ", "sh").replace("Ṣ", "Sh").replace("ṛ", "ri").replace("ṝ", "ri")
    return "".join(c for c in unicodedata.normalize("NFD", x) if unicodedata.category(c) != "Mn")
import tiruppugazh
TEXTS += tiruppugazh.texts()   # Gruppe "tp": Tiruppugazh
import tirumurai
TEXTS += tirumurai.texts()     # Gruppe "tm": Tirumurai (Tevāram …)
import dhyana
TEXTS += dhyana.texts()        # Gruppe "dhy": Dhyānam (Dhyāna-Ślokas je Gottheit)
import namavali
TEXTS += namavali.texts()      # Gruppe "nam": Nāmāvali (16, 108, 1000 Namen)
import stotra
TEXTS += stotra.texts()        # Gruppe "stotra": Stotram (Śiva Tāṇḍava …)
for _x in TEXTS:   # Standard-Tags: Name in allen Schriften + einfache Lateinschreibung
    _x.setdefault("grp", "veda")
    if _x.get("lang") == "ta":
        _tg = [_x["tags"][0], _ascii(_x["tags"][0])] + _x["tags"][1:]
    else:
        _tg = [_x["title"], _ascii(_x["title"])] + [t.process("IAST", SCRIPTS[_s], _x["title"]).strip() for _s in ("taml", "deva", "gran")] + _x.get("tags", [])[1:]
    _x["tags"] = list(dict.fromkeys(_tg))
# ---- Daten aufteilen: index.html enthält nur das Gerüst, Inhalte liegen in data/*.json
# (werden erst beim Öffnen eines Textes geladen; Dateinamen mit Inhalts-Hash, damit Caches nie Altes liefern)
import hashlib, shutil
DATA_DIR = os.path.join(HERE, "..", "data")
shutil.rmtree(DATA_DIR, ignore_errors=True); os.makedirs(DATA_DIR)
def _put(name, obj):
    raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    fn = "%s.%s.json" % (name, hashlib.sha1(raw.encode("utf-8")).hexdigest()[:10])
    open(os.path.join(DATA_DIR, fn), "w", encoding="utf-8").write(raw)
    return "data/" + fn
CONTENT_KEYS = ("l", "term", "t", "e", "w", "tp", "unsure")
LANGS = ("ta", "de", "en", "fr", "es")
FILES, SX, SL = {}, {s: {} for s in SCRIPTS if s != "iast"}, {L: {} for L in LANGS}
skel = []
for tx in TEXTS:
    FILES[tx["id"]] = _put(tx["id"], [{k: u[k] for k in CONTENT_KEYS if k in u} for u in tx["units"]])
    for s_ in SX: SX[s_][tx["id"]] = [" ".join(u["l"][s_]) for u in tx["units"]]
    for L in LANGS:
        SL[L][tx["id"]] = [[" ".join(u["l"]["iast"]), u["t"][L] if u.get("t") else "", u["e"][L] if u.get("e") else "",
                            [(w["iast"] if isinstance(w, dict) else w) + " – " + m[L] for w, m in u.get("w", [])]] for u in tx["units"]]
    skel.append({**{k: v for k, v in tx.items() if k != "units"},
                 "units": [{k: u[k] for k in ("id", "n", "g", "h") if u.get(k) is not None} for u in tx["units"]]})
import static_pages
print("Statische Seiten:", static_pages.build(os.path.join(HERE, ".."), TEXTS,
      {"man": "Mantra {n}", "sec": "Section {n}", "anu": "Anuvāka {n}", "pad": "Song {n}", "ver": "Verse {n}", "part": "Part {n}", "dhy": "Dhyāna {n}", "nam": "Name {n}", "pat": "Verse {n}"}))
SIDX = {"x": {s_: _put("s-x-" + s_, v) for s_, v in SX.items()}, "l": {L: _put("s-" + L, v) for L, v in SL.items()}}
data = json.dumps({"texts": skel, "nums": NUMS, "files": FILES, "sidx": SIDX}, ensure_ascii=False, separators=(",", ":"))
import know
tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
# Lange Texte der Seiten «Über Nandi», Hilfe und Datenschutz: je Sprache eine Datei, erst bei Bedarf geladen
import info_pages
INFO = info_pages.data()
INFO["know"], INFO["files"] = {L: know.K.get(L, know.K["en"])["h"] for L in LANGS}, {}
for L in LANGS:
    INFO["files"][L] = _put("info-" + L, {**{k: INFO["i"][L].pop(k) for k in ("P", "H", "F")}, "know": {**know.K.get(L, know.K["en"]), "srcs": know.SRC}})
open(os.path.join(HERE, "..", "index.html"), "w", encoding="utf-8").write(tpl.replace("__DATA__", data))
print("index.html gebaut:", ", ".join(f"{x['id']}={len(x['units'])}" for x in TEXTS))

# ---- Pañcāṅgam, Zeitzonen, Favicon
import re, urllib.parse
P = {
 "yr": "prabhava vibhava śukla pramoda prajotpatti āṅgīrasa śrīmukha bhava yuva dhātṛ īśvara bahudhānya pramāthi vikrama vṛṣa citrabhānu svabhānu tāraṇa pārthiva vyaya sarvajit sarvadhāri virodhi vikṛti khara nandana vijaya jaya manmatha durmukhi hevilambi vilambi vikāri śārvari plava śubhakṛt śobhakṛt krodhi viśvāvasu parābhava plavaṅga kīlaka saumya sādhāraṇa virodhikṛt paridhāvi pramādīca ānanda rākṣasa nala piṅgala kālayukti siddhārthi raudri durmati dundubhi rudhirodgāri raktākṣi krodhana akṣaya".split(),
 "ay": ["uttarāyaṇe", "dakṣiṇāyane"],
 "rtu": "vasanta grīṣma varṣa śarad hemanta śiśira".split(),
 "masa": "meṣa vṛṣabha mithuna karkaṭaka siṃha kanyā tulā vṛścika dhanus makara kumbha mīna".split(),
 "pk": ["śukla", "kṛṣṇa"],
 "ti": "prathamāyām dvitīyāyām tṛtīyāyām caturthyām pañcamyām ṣaṣṭhyām saptamyām aṣṭamyām navamyām daśamyām ekādaśyām dvādaśyām trayodaśyām caturdaśyām".split(),
 "vara": "bhānu indu bhauma saumya guru bhṛgu sthira".split(),
 "nk": ["aśvinī","bharaṇī","kṛttikā","rohiṇī","mṛgaśīrṣa","ārdrā","punarvasu","puṣya","āśleṣā","maghā","pūrva phalgunī","uttara phalgunī","hasta","citrā","svātī","viśākhā","anurādhā","jyeṣṭhā","mūla","pūrva āṣāḍhā","uttara āṣāḍhā","śravaṇa","dhaniṣṭhā","śatabhiṣaj","pūrva bhādrapadā","uttara bhādrapadā","revatī"],
 "yoga": "viṣkambha prīti āyuṣmān saubhāgya śobhana atigaṇḍa sukarman dhṛti śūla gaṇḍa vṛddhi dhruva vyāghāta harṣaṇa vajra siddhi vyatīpāta varīyas parigha śiva siddha sādhya śubha śukla brahma aindra vaidhṛti".split(),
 "kar": "bava bālava kaulava taitila gara vaṇija viṣṭi śakuni catuṣpāda nāga kiṃstughna".split(),
 "purn": "paurṇamāsyām", "ama": "amāvāsyāyām",
}
assert len(P["yr"]) == 60 and len(P["nk"]) == 27 and len(P["yoga"]) == 27 and len(P["kar"]) == 11
def tr(x, s): return x if s == "iast" else (t.process("IAST", SCRIPTS[s], x).strip() if isinstance(x, str) else [tr(y, s) for y in x])
PNAMES = {s: {k: tr(v, s) for k, v in P.items()} for s in SCRIPTS}
for _s in SCRIPTS: PNAMES[_s]["om"] = "oṃ namaḥ śivāya" if _s == "iast" else t.process("Devanagari", SCRIPTS[_s], "ॐ नमः शिवाय").strip()
def dm(c):
    sign = -1 if c[0] == "-" else 1; c = c[1:]
    return sign * (int(c[:2 if len(c) in (4, 6) else 3]) + int(c[(2 if len(c) in (4, 6) else 3):][:2]) / 60)
ZONES = {}
for line in open("/usr/share/zoneinfo/zone.tab", encoding="utf-8"):
    if line.startswith("#"): continue
    f = line.rstrip("\n").split("\t")
    m = re.match(r"([+-]\d+)([+-]\d+)", f[1])
    ZONES[f[2]] = [round(dm(m.group(1)), 2), round(dm(m.group(2)), 2), f[0]]
ALIAS = {}
for line in open("/usr/share/zoneinfo/tzdata.zi", encoding="utf-8"):
    if line.startswith("L "):
        _, target, alias = line.split()
        if target in ZONES and alias not in ZONES: ALIAS[alias] = target
chars = set(chr(c) for c in range(32, 127)) | set("ʼ꞉⁴²³‘’“”–—·…›↗ " + "ṃḥśṣṛṝḷṅñṭḍṇāīūēōĀĪŪŚṢṚṬḌṆṄṈ̃̍̎ͫ\u200b")
for tx in TEXTS:
    for u in tx["units"]:
        for x in u["l"]["iast"]: chars |= set(x)
        for w, m in u.get("w", []): chars |= set(w["iast"] if isinstance(w, dict) else w)
for v in PNAMES["iast"].values():
    chars |= set("".join(v) if isinstance(v, list) else v)
chars |= set("SaṃvatsaraAyanaṚtuMāsaPakṣaTithiVāraNakṣatra")
chars |= set(chr(c) for c in range(0xC0, 0x180)) | set("„“«»¡¿’'")

# Saṅkalpam: Kontinent → Land → Staat
import pycountry
SUB = {}
for _sd in pycountry.subdivisions:
    if getattr(_sd, "parent_code", None): continue
    SUB.setdefault(_sd.country_code, []).append(re.sub(r"\s*\[.*?\]", "", _sd.name).strip())
SUB = {k: sorted(set(v)) for k, v in SUB.items()}
SA = set("AR BO BR CL CO EC FK GF GY PE PY SR UY VE GS".split())
OVR = {"MU":"af","RE":"af","SC":"af","KM":"af","YT":"af","MG":"af","MV":"as","IO":"as","IS":"eu","FO":"eu","PT":"eu","CV":"af","BM":"na","SH":"af"}
REG = {"Europe":"eu","Asia":"as","Africa":"af","America":"na","Australia":"oc","Pacific":"oc","Indian":"as","Atlantic":"eu","Arctic":"eu"}
CONT = {}
for _z, (_a, _b, _cc) in ZONES.items():
    if _cc in CONT or _z.startswith("Antarctica"): continue
    CONT[_cc] = "sa" if _cc in SA else OVR.get(_cc) or REG[_z.split("/")[0]]
CONT.pop("AQ", None)
SKT = [["jambū-dvīpe","bhārata-varṣe","bhārata-khaṇḍe"],["krauñca-dvīpe","ramaṇaka-varṣe","aindra-khaṇḍe"],
       ["śāka-dvīpe","ānanda-varṣe","ānanda-khaṇḍe"],["śālmala-dvīpe","śveta-varṣe","śveta-khaṇḍe"],
       ["jambū-dvīpe","kimpuruṣa-varṣe","hari-khaṇḍe"],
       ["puṣkara-dvīpe","mahānasa-varṣe","mahānasa-khaṇḍe"],
       ["śālmali-dvīpe","sukodaya-varṣe","sukodaya-khaṇḍe"]]
SKW = ["deśe", "prānte", "nagare", "gṛhe"]
chars |= set("".join(SKW))
SKWS = {s: [x if s == "iast" else tr(x, s) for x in SKW] for s in SCRIPTS}
SK = {s: [[x if s == "iast" else tr(x.replace("-", ""), s) for x in row] for row in SKT] for s in SCRIPTS}
for row in SKT:
    for x in row: chars |= set(x)
serif_link = "https://fonts.googleapis.com/css2?family=Noto+Serif:ital@0;1&display=swap&text=" + urllib.parse.quote("".join(sorted(chars)), safe="")
fav = "data:image/svg+xml," + urllib.parse.quote(open(os.path.join(HERE, "..", "favicon.svg"), encoding="utf-8").read())
html = open(os.path.join(HERE, "..", "index.html"), encoding="utf-8").read()
html = (html.replace("__PANCHJS__", open(os.path.join(HERE, "panchanga.js"), encoding="utf-8").read())
            .replace("__PANCHNAMES__", json.dumps(PNAMES, ensure_ascii=False))
            .replace("__ZONES__", json.dumps(ZONES, separators=(",", ":")))
            .replace("__ZALIAS__", json.dumps(ALIAS, separators=(",", ":")))
            .replace("__FAVICON__", fav)
            .replace("__INFO__", json.dumps(INFO, ensure_ascii=False, separators=(",", ":")))
            .replace("__SKDATA__", json.dumps({"sub": SUB, "cont": CONT, "sk": SK, "w": SKWS}, ensure_ascii=False, separators=(",", ":"))))
import hashlib
VER = hashlib.sha1(html.encode("utf-8")).hexdigest()[:12]
html = html.replace("__VERSION__", VER)
open(os.path.join(HERE, "..", "version.json"), "w", encoding="utf-8").write(json.dumps({"v": VER}) + "\n")
open(os.path.join(HERE, "..", "index.html"), "w", encoding="utf-8").write(html)
print("Version:", VER)
print("Pañcāṅgam:", len(ZONES), "Zeitzonen mit Koordinaten")
print("Saṅkalpam:", len(CONT), "Länder,", sum(len(v) for v in SUB.values()), "Regionen")
