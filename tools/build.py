"""Baut index.html neu: Text -> alle Schriften (Aksharamukha) -> Vorlage.
Aufruf:  pip install aksharamukha  &&  python tools/build.py
"""
import json, os, sys, warnings
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from aksharamukha import transliterate as t
from gu_text import U
from gu_content import C

SCRIPTS = {"deva": "Devanagari", "taml": "Tamil", "telu": "Telugu", "knda": "Kannada",
           "mlym": "Malayalam", "gran": "Grantha", "iast": "IAST"}
NUMS = {"deva": "०१२३४५६७८९", "taml": "௦௧௨௩௪௫௬௭௮௯", "telu": "౦౧౨౩౪౫౬౭౮౯", "knda": "೦೧೨೩೪೫೬೭೮೯",
        "mlym": "൦൧൨൩൪൫൬൭൮൯", "gran": "௦௧௨௩௪௫௬௭௮௯", "iast": "0123456789"}

units = []
for uid, label, lines in U:
    d = {"id": uid, "n": label, "l": {}, "term": [x[1] for x in lines]}
    for k, s in SCRIPTS.items():
        d["l"][k] = [x[0] if s == "Devanagari" else t.process("Devanagari", s, x[0]).strip() for x in lines]
    d.update(C[uid])
    units.append(d)

data = json.dumps({"units": units, "nums": NUMS}, ensure_ascii=False)
tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
open(os.path.join(HERE, "..", "index.html"), "w", encoding="utf-8").write(tpl.replace("__DATA__", data))
print("index.html gebaut:", len(units), "Teile")
