"""Tirumurai (Tevāram, Tiruvācakam …) für Nandi, Bibliotheks-Gruppe "tm".

Je Patikam eine Datei tools/tm_data/pTTPP.py (TT = Tirumurai, PP = Patikam) mit der Liste S (ein Eintrag je Vers).
Ein Patikam ergibt einen Text in der Bibliothek; Einheit "pat" (Vers).
"""
import importlib.util, os
from aksharamukha import transliterate as _t

HERE = os.path.dirname(os.path.abspath(__file__))
ISO = lambda x: _t.process("Tamil", "ISO", x).strip() if x else x

NOTE = {
    "ta": "மூலம்: மதுரைத் திட்டம் (projectmadurai.org) பதிப்பு, எழுத்துக்கு எழுத்து ஒப்பிடப்பட்டது; thevaaram.org இல் சில இடங்களில் புணர்ச்சி எழுத்து வேறுபாடுகள் உள்ளன. பொருள் thevaaram.org உரைகளுடன் (பொழிப்புரை, குறிப்புரை) சரிபார்க்கப்பட்டது. மொழிபெயர்ப்பு, விளக்கம், சொல்லுக்குச் சொல் ஆகியவை செயற்கை நுண்ணறிவின் வரைவு; அறிஞர்களால் இன்னும் சரிபார்க்கப்படவில்லை.",
    "de": "Text nach der Ausgabe von Project Madurai, Buchstabe für Buchstabe abgeglichen; thevaaram.org schreibt einige Lautverbindungen (Sandhi) etwas anders. Bedeutungen mit den Kommentaren auf thevaaram.org (Poḻippurai, Kuṟippurai) geprüft. Übersetzung, Erklärung und Wort für Wort sind ein KI-Entwurf und noch nicht von Kennern geprüft.",
    "en": "Text from the Project Madurai edition, compared letter by letter; thevaaram.org writes a few sound junctions (sandhi) slightly differently. Meanings checked against the commentaries on thevaaram.org (Poḻippurai, Kuṟippurai). Translation, explanation and word by word are an AI draft, not yet checked by scholars.",
    "fr": "Texte d’après l’édition de Project Madurai, comparé lettre par lettre ; thevaaram.org écrit quelques liaisons (sandhi) un peu autrement. Sens vérifiés avec les commentaires de thevaaram.org (Poḻippurai, Kuṟippurai). Traduction, explication et mot à mot sont un brouillon d’IA, pas encore vérifié par des spécialistes.",
    "es": "Texto según la edición de Project Madurai, comparado letra por letra; thevaaram.org escribe algunas uniones fonéticas (sandhi) de forma algo distinta. Significados comprobados con los comentarios de thevaaram.org (Poḻippurai, Kuṟippurai). Traducción, explicación y palabra por palabra son un borrador de IA, aún sin revisar por especialistas.",
}
COMMON_TAGS = ["திருமுறை", "Tirumurai", "Thirumurai", "தேவாரம்", "Tevaram", "Thevaram", "Tēvāram", "சிவன்", "Shiva"]

# (Datei, id, Titel, Tamil-Titel, Tags, Einleitung, Quellen)
PATIKAMS = [
    ("p0101", "tm_1_1", "Tevāram 1.1 · Tōṭuṭaiya ceviyaṉ", "தோடுடைய செவியன்",
     ["Todudaiya Seviyan", "Thodudaiya Seviyan", "திருஞானசம்பந்தர்", "Sambandar", "Thirugnanasambandar", "Campantar",
      "சீர்காழி", "Sirkazhi", "Cīrkāḻi", "திருப்பிரமபுரம்", "Piramapuram", "Brahmapuram", "நட்டபாடை", "Nattapadai"],
     {"ta": "திருஞானசம்பந்தர் (ஏழாம் நூற்றாண்டு) பாடிய முதல் பதிகம், திருமுறையின் தொடக்கம். சீர்காழியில் (திருப்பிரமபுரம்) மூன்று வயதில் உமையம்மை ஊட்டிய ஞானப்பாலை உண்டபின் பாடியது. முதல் திருமுறை, பதிகம் 1, பண் நட்டபாடை, 11 பாடல்கள்.",
      "de": "Das erste Patikam des Tiruñāṉacampantar (Sambandar, 7. Jh.) und der Beginn der Tirumurai. Er sang es mit drei Jahren in Cīrkāḻi (Tirup Piramapuram), nachdem Umā ihm die Milch der Weisheit gegeben hatte. Erste Tirumurai, Patikam 1, Paṇ Naṭṭapāṭai, 11 Verse.",
      "en": "The first patikam of Tiruñāṉacampantar (Sambandar, 7th c.) and the opening of the Tirumurai. He sang it at the age of three in Cīrkāḻi (Tirup Piramapuram), after Umā had fed him the milk of wisdom. First Tirumurai, patikam 1, paṇ Naṭṭapāṭai, 11 verses.",
      "fr": "Le premier patikam de Tiruñāṉacampantar (Sambandar, VIIe s.) et l’ouverture de la Tirumurai. Il le chanta à trois ans à Cīrkāḻi (Tirup Piramapuram), après qu’Umā lui eut donné le lait de la sagesse. Première Tirumurai, patikam 1, paṇ Naṭṭapāṭai, 11 strophes.",
      "es": "El primer patikam de Tiruñāṉacampantar (Sambandar, s. VII) y el comienzo de la Tirumurai. Lo cantó a los tres años en Cīrkāḻi (Tirup Piramapuram), después de que Umā le diera la leche de la sabiduría. Primera Tirumurai, patikam 1, paṇ Naṭṭapāṭai, 11 estrofas."},
     [["https://www.projectmadurai.org/pm_etexts/utf8/pmuni0150.html", "Project Madurai · Tirumurai 1 (Tiruñāṉacampantar), Tamil-Text"],
      ["https://thevaaram.org/thirumurai_1/songview.php?thiru=1&Song_idField=1001&padhi=001", "thevaaram.org · 1.1 Tirup Piramapuram, Kommentar und englische Übersetzung (V. M. Subramanya Aiyar)"]]),
]


def _load(name):
    f = os.path.join(HERE, "tm_data", name + ".py")
    spec = importlib.util.spec_from_file_location(name, f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.S


def _unit(v):
    segs = [x.strip() for x in v["lines"]]
    d = {"id": "v%d" % v["n"], "n": v["n"], "g": None, "term": ["¶"] * len(segs),
         "l": {"taml": segs, "gran": segs, "deva": segs, "iast": [ISO(x) for x in segs]}}
    for k in ("t", "e"):
        if v.get(k): d[k] = v[k]
    if v.get("w"):
        d["w"] = [[{"taml": w, "gran": w, "deva": w, "iast": ISO(w)}, m] for w, m in v["w"]]
    if v.get("unsure"): d["unsure"] = True
    return d


def texts():
    out = []
    for f, tid, title, tamil, extra, lede, src in PATIKAMS:
        out.append({"id": tid, "title": title, "unit": "pat", "grp": "tm", "lang": "ta", "lede": lede, "note": NOTE,
                    "src": src, "units": [_unit(v) for v in _load(f)],
                    "tags": [title, tamil, *extra, *COMMON_TAGS]})
    return out
