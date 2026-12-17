"""Dhyāna-Ślokas für Nandi, Bibliotheks-Gruppe "dhy" (Dhyānam, direkt nach Veda).

Vorlage: „Sakala Devatā Dhyāna Mañjarī“ (Grantha). Je Gottheit eine Datei tools/dhy_data/<name>.py
mit der Liste S (Text in IAST, Nummern wie im Buch) und Inhaltsdateien <kurz>_cN.py mit C (t, e, w).
Ein Eintrag in TEXTS ergibt einen Text in der Bibliothek; Einheit "dhy" (Dhyāna {n}), Name je Vers in "h".
"""
import importlib.util, os
from aksharamukha import transliterate as _t

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = {"gran": "Grantha", "taml": "Tamil", "deva": "Devanagari", "iast": "IAST"}


def tr(x, s):
    return x if s == "iast" else _t.process("IAST", SCRIPTS[s], x).strip()


def _mod(name):
    f = os.path.join(HERE, "dhy_data", name + ".py")
    if not os.path.exists(f):
        return None
    spec = importlib.util.spec_from_file_location("dhy_" + name, f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def _split(line):
    line = line.strip()
    for d, term in (("||", "॥"), ("|", "।")):
        if line.endswith(d):
            return line[:-len(d)].strip(), term
    return line, ""


def _unit(v, c):
    segs = [_split(x) for x in v["lines"]]
    d = {"id": "d%d" % v["n"], "n": v["n"], "g": None, "term": [t for _, t in segs],
         "l": {k: [tr(x, k) for x, _ in segs] for k in SCRIPTS},
         "h": {k: tr(v["h"], k) for k in SCRIPTS}}
    for k in ("t", "e"):
        if c.get(k): d[k] = c[k]
    if c.get("w"):
        d["w"] = [[{k: tr(w, k) for k in SCRIPTS}, m] for w, m in c["w"]]
    if v.get("unsure"): d["unsure"] = True
    return d


L5 = lambda ta, de, en, fr, es: {"ta": ta, "de": de, "en": en, "fr": fr, "es": es}
NOTE = L5(
    "மூலம்: „ஸகல தேவதா த்யான மஞ்ஜரீ“ (கிரந்த நூல், ஸ்ரீ ஜெயகாந்த குருக்கள் நினைவு வெளியீடு). உரை நூலிலிருந்து படிக்கப்பட்டு ஒவ்வொரு ஸ்லோகமாகச் சரிபார்க்கப்பட்டது; வெளிப்படையான அச்சுப் பிழைகள் திருத்தப்பட்டு விளக்கத்தில் குறிப்பிடப்பட்டுள்ளன. 32 கணபதி வடிவங்கள் ஸ்ரீதத்துவநிதியுடன் ஒப்பிடப்பட்டன. மொழிபெயர்ப்பும் விளக்கமும் வரைவு.",
    "Vorlage: „Sakala Devatā Dhyāna Mañjarī“ (Grantha, Gedenkausgabe für Śrī Jeyakāndha Gurukkaḷ). Der Text wurde aus dem Buch gelesen und Vers für Vers geprüft; offensichtliche Druckfehler sind korrigiert und in der Erklärung genannt. Die 32 Gaṇapati-Formen wurden mit dem Śrītattvanidhi abgeglichen. Übersetzung und Erklärung sind ein Entwurf.",
    "Source: “Sakala Devatā Dhyāna Mañjarī” (Grantha, memorial edition for Śrī Jeyakāndha Gurukkaḷ). The text was read from the book and checked verse by verse; obvious misprints are corrected and named in the explanation. The 32 forms of Gaṇapati were compared with the Śrītattvanidhi. Translation and explanation are a draft.",
    "Source : « Sakala Devatā Dhyāna Mañjarī » (grantha, édition commémorative pour Śrī Jeyakāndha Gurukkaḷ). Le texte a été lu dans le livre et vérifié verset par verset ; les coquilles évidentes sont corrigées et signalées dans l’explication. Les 32 formes de Gaṇapati ont été comparées au Śrītattvanidhi. Traduction et explication sont un brouillon.",
    "Fuente: «Sakala Devatā Dhyāna Mañjarī» (grantha, edición conmemorativa para Śrī Jeyakāndha Gurukkaḷ). El texto se leyó del libro y se revisó verso por verso; las erratas evidentes están corregidas y se indican en la explicación. Las 32 formas de Gaṇapati se cotejaron con el Śrītattvanidhi. Traducción y explicación son un borrador.")

# (Datei, Inhaltsdateien, id, Titel, Einleitung, Quellen, Tags)
TEXTS = [
    ("ganapati", ["gan_c1", "gan_c2", "gan_c3", "gan_c4"], "dhy_ganapati", "Gaṇapati-Dhyānas",
     L5("கணபதியின் 41 தியான ஸ்லோகங்கள்: பஞ்சமுக விநாயகர், ஸித்தி விநாயகர், ஸ்ரீதத்துவநிதியின் 32 கணபதி வடிவங்கள், மூஷிகம், கணநாயகர், கும்போதரர், பலிபீடம், அங்குசாஸ்திரம்.",
        "41 Dhyāna-Ślokas zu Gaṇapati: Pañcamukha- und Siddhi-Vināyaka, die 32 Gaṇapati-Formen des Śrītattvanidhi, die Maus (Mūṣika), Gaṇanāyaka, Kumbhodara, der Balipīṭha und das Aṅkuśāstra.",
        "41 dhyāna ślokas on Gaṇapati: Pañcamukha and Siddhi Vināyaka, the 32 forms of Gaṇapati from the Śrītattvanidhi, the mouse (Mūṣika), Gaṇanāyaka, Kumbhodara, the Balipīṭha and the Aṅkuśāstra.",
        "41 dhyāna ślokas sur Gaṇapati : Pañcamukha et Siddhi Vināyaka, les 32 formes de Gaṇapati du Śrītattvanidhi, la souris (Mūṣika), Gaṇanāyaka, Kumbhodara, le Balipīṭha et l’Aṅkuśāstra.",
        "41 dhyāna ślokas sobre Gaṇapati: Pañcamukha y Siddhi Vināyaka, las 32 formas de Gaṇapati del Śrītattvanidhi, el ratón (Mūṣika), Gaṇanāyaka, Kumbhodara, el Balipīṭha y el Aṅkuśāstra."),
     [["https://en.wikipedia.org/wiki/Thirty-two_forms_of_Ganesha", "Wikipedia · Thirty-two forms of Ganesha (Śrītattvanidhi, Abgleich)"],
      ["https://www.hindupedia.com/en/Dwatrimshath_Ganapathi_dhyanam", "Hindupedia · Dwatrimshath Ganapathi dhyanam (P. R. Ramachander)"]],
     ["Ganapati Dhyanam", "Ganesha", "Vinayaka", "Pillaiyar", "பிள்ளையார்", "விநாயகர்", "கணபதி", "32 Ganapati", "Dhyana Shloka", "தியானம்"]),
]


def texts():
    out = []
    for f, cfiles, tid, title, lede, src, tags in TEXTS:
        m = _mod(f)
        C = {}
        for cf in cfiles:
            cm = _mod(cf)
            if cm: C.update(cm.C)
        units = [_unit(v, C.get(v["n"], {})) for v in m.S]
        out.append({"id": tid, "title": title, "unit": "dhy", "grp": "dhy", "lede": lede, "note": NOTE,
                    "src": src, "units": units, "tags": [title, *tags]})
    return out
