"""Stotras für Nandi, Bibliotheks-Gruppe "stotra" (Stotram, direkt nach Dhyānam).

Je Stotra eine Textdatei tools/stotra_data/<name>.py (Liste S, Format wie bei den Dhyānas, "h" leer)
und eine Inhaltsdatei <name>_c.py (C[n] mit t, e, w; dazu LEDE und SRC). Eintrag in TEXTS.
"""
import importlib.util, os
from dhyana import _unit

HERE = os.path.dirname(os.path.abspath(__file__))


def _mod(name):
    f = os.path.join(HERE, "stotra_data", name + ".py")
    spec = importlib.util.spec_from_file_location("st_" + name, f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


L5 = lambda ta, de, en, fr, es: {"ta": ta, "de": de, "en": en, "fr": fr, "es": es}
NOTE = L5("உரை இணையத்திலுள்ள பல பதிப்புகளுடன் ஒப்பிடப்பட்டது; பாடபேதங்கள் விளக்கத்தில் குறிப்பிடப்பட்டுள்ளன. மொழிபெயர்ப்பும் விளக்கமும் வரைவு.",
          "Der Text ist mit mehreren Fassungen im Netz abgeglichen; Lesarten sind in der Erklärung genannt. Übersetzung und Erklärung sind ein Entwurf.",
          "The text is compared with several editions online; variant readings are named in the explanation. Translation and explanation are a draft.",
          "Le texte est comparé à plusieurs éditions en ligne ; les variantes sont signalées dans l’explication. Traduction et explication sont un brouillon.",
          "El texto se ha cotejado con varias ediciones en línea; las variantes se indican en la explicación. Traducción y explicación son un borrador.")

# (Datei, id, Titel, Tags)
TEXTS = [
    ("tandava", "st_sivatandava", "Śiva Tāṇḍava Stotram",
     ["Shiva Tandava Stotram", "Shiva Tandav", "Ravana", "Tandava", "சிவ தாண்டவ ஸ்தோத்திரம்", "ராவணன்", "Stotram", "ஸ்தோத்திரம்"]),
]


def texts():
    out = []
    for f, tid, title, tags in TEXTS:
        t, c = _mod(f), _mod(f + "_c")
        units = [_unit(v, c.C.get(v["n"], {})) for v in t.S]
        out.append({"id": tid, "title": title, "unit": "ver", "grp": "stotra", "lede": c.LEDE, "note": NOTE,
                    "src": c.SRC, "units": units, "tags": [title, *tags]})
    return out
