"""Tiruppugazh (Aruṇagirinātar) für Nandi.

Liedtexte und Inhalte liegen in tools/tp_data/bXX.py (Liste S, ein Eintrag je Lied).
Die Lieder werden nach Ort (Überschrift im PDF) zu Texten in der Bibliotheks-Gruppe "tp" gebündelt.
Vorlage: elektronische Sammlung von Ingersol (valluvarvallalarvattam.com), per Texterkennung erfasst und geprüft.
"""
import glob, importlib.util, os
from aksharamukha import transliterate as _t

HERE = os.path.dirname(os.path.abspath(__file__))
ISO = lambda x: _t.process("Tamil", "ISO", x).strip() if x else x

SRC = [["https://www.valluvarvallalarvattam.com", "Valluvar Vallalar Vattam · Tiruppugazh (Ingersol)"]]
NOTE = {
    "ta": "மூலம்: இங்கர்சால் தொகுத்த மின்னியல் திருப்புகழ் (valluvarvallalarvattam.com), எழுத்துணரியால் எடுத்துக் கையால் சரிபார்க்கப்பட்டது. மொழிபெயர்ப்பு, விளக்கம், சொல்லுக்குச் சொல் ஆகியவை செயற்கை நுண்ணறிவின் வரைவு; அறிஞர்களால் இன்னும் சரிபார்க்கப்படவில்லை.",
    "de": "Text nach der elektronischen Sammlung von Ingersol (valluvarvallalarvattam.com), per Texterkennung erfasst und von Hand geprüft. Übersetzung, Erklärung und Wort für Wort sind ein KI-Entwurf und noch nicht von Kennern geprüft.",
    "en": "Text from Ingersol's electronic collection (valluvarvallalarvattam.com), captured by OCR and checked by hand. Translation, explanation and word by word are an AI draft, not yet checked by scholars.",
    "fr": "Texte d’après la collection électronique d’Ingersol (valluvarvallalarvattam.com), saisi par OCR et vérifié à la main. Traduction, explication et mot à mot sont un brouillon d’IA, pas encore vérifié par des spécialistes.",
    "es": "Texto según la colección electrónica de Ingersol (valluvarvallalarvattam.com), captado por OCR y revisado a mano. Traducción, explicación y palabra por palabra son un borrador de IA, aún sin revisar por especialistas.",
}
COMMON_TAGS = ["திருப்புகழ்", "Tiruppugazh", "Thiruppugazh", "Tiruppukaḻ", "அருணகிரிநாதர்", "Arunagirinathar", "முருகன்", "Murugan"]

# Ort (Überschrift im PDF, ohne Leerzeichen) -> Text
PLACES = [
    ("விநாயகர்", "tp_vin", "Vināyakar Tuti", "விநாயகர் துதி", ["Vinayakar Thuthi", "Vinayagar", "Ganapati"], {
        "ta": "திருப்புகழின் தொடக்கத்தில் முருகனைப் பாடுமுன் விநாயகரைப் போற்றும் பாடல்கள்.",
        "de": "Lieder am Anfang der Tiruppugazh, die Vināyaka (Gaṇapati) preisen, bevor Murugan besungen wird.",
        "en": "Songs at the start of the Tiruppugazh that praise Vināyaka (Gaṇapati) before Murugan is sung.",
        "fr": "Chants du début de la Tiruppugazh qui louent Vināyaka (Gaṇapati) avant que Murugan ne soit chanté.",
        "es": "Cantos del comienzo de la Tiruppugazh que alaban a Vināyaka (Gaṇapati) antes de cantar a Murugan."}),
    ("நூல்", "tp_nul", "Nūl · Muttaittaru", "நூல் · முத்தைத்தரு", ["Muthai Tharu", "Muthaitharu", "Nool"], {
        "ta": "நூலின் முதற்பாடல் „முத்தைத்தரு“. மரபுப்படி முருகனே „முத்தை“ என்ற முதற்சொல்லை அருணகிரிநாதருக்கு அருளினார்.",
        "de": "Das erste Lied des eigentlichen Werks, „Muttaittaru“. Der Überlieferung nach gab Murugan selbst Aruṇagirinātar das Anfangswort „muttai“.",
        "en": "The first song of the work proper, “Muttaittaru”. Tradition holds that Murugan himself gave Aruṇagirinātar the opening word “muttai”.",
        "fr": "Le premier chant de l’œuvre proprement dite, « Muttaittaru ». Selon la tradition, Murugan donna lui-même à Aruṇagirinātar le mot initial « muttai ».",
        "es": "El primer canto de la obra propiamente dicha, «Muttaittaru». Según la tradición, el propio Murugan dio a Aruṇagirinātar la palabra inicial «muttai»."}),
    ("திருப்பரங்குன்றம்", "tp_tpk", "Tirupparaṅkuṉṟam", "திருப்பரங்குன்றம்", ["Thiruparankundram", "Tirupparankunram", "Thirupparankunram"], {
        "ta": "மதுரை அருகிலுள்ள திருப்பரங்குன்றத்து முருகன் மீதான பாடல்கள்; ஆறுபடைவீடுகளில் முதலாவது, தெய்வயானையை மணந்த தலம்.",
        "de": "Lieder an Murugan in Tirupparaṅkuṉṟam bei Madurai, dem ersten der sechs Hauptheiligtümer (Āṟupaṭaivīṭu), wo er Devayānai heiratete.",
        "en": "Songs to Murugan at Tirupparaṅkuṉṟam near Madurai, the first of the six abodes (Āṟupaṭaivīṭu), where he married Devayānai.",
        "fr": "Chants à Murugan à Tirupparaṅkuṉṟam près de Madurai, la première des six demeures (Āṟupaṭaivīṭu), où il épousa Devayānai.",
        "es": "Cantos a Murugan en Tirupparaṅkuṉṟam, cerca de Madurai, la primera de las seis moradas (Āṟupaṭaivīṭu), donde se casó con Devayānai."}),
    ("திருச்செந்தூர்", "tp_tcn", "Tiruccentūr", "திருச்செந்தூர்", ["Thiruchendur", "Tiruchendur", "Tiruchentur"], {
        "ta": "கடற்கரையிலுள்ள திருச்செந்தூர் முருகன் மீதான பாடல்கள்; ஆறுபடைவீடுகளில் இரண்டாவது, சூரபத்மனை வென்ற தலம்.",
        "de": "Lieder an Murugan in Tiruccentūr an der Küste, dem zweiten der sechs Hauptheiligtümer, wo er den Dämon Sūrapadman besiegte.",
        "en": "Songs to Murugan at Tiruccentūr on the coast, the second of the six abodes, where he defeated the demon Sūrapadman.",
        "fr": "Chants à Murugan à Tiruccentūr, sur la côte, la deuxième des six demeures, où il vainquit le démon Sūrapadman.",
        "es": "Cantos a Murugan en Tiruccentūr, en la costa, la segunda de las seis moradas, donde venció al demonio Sūrapadman."}),
]


def _key(place):
    p = place.replace(" ", "").replace("துதி", "")
    for k, *_ in PLACES:
        if p.startswith(k) or k.startswith(p):
            return k
    raise ValueError("Unbekannter Ort: " + place)


# Noch nicht mit einer Quelle geprüft (kaumaram.com war nicht erreichbar) -> erst nach Prüfung veröffentlichen
HOLD = {2, 5, 7, 8}


def _songs():
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, "tp_data", "b*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        out += m.S
    out = [s for s in out if s["n"] not in HOLD]
    out.sort(key=lambda s: s["n"])
    return out


def _unit(s):
    segs, term = [], []
    for line in s["lines"]:
        for j, seg in enumerate(line):
            segs.append(seg.strip()); term.append("¶" if j == len(line) - 1 else "")
    d = {"id": "p%d" % s["n"], "n": s["n"], "g": None, "term": term,
         "l": {"taml": segs, "gran": segs, "deva": segs, "iast": [ISO(x) for x in segs]},
         "tp": {"rg": s.get("raga", ""), "tl": s.get("tala", ""), "sn": s.get("santham", []),
                "rgi": ISO(s.get("raga", "")), "tli": ISO(s.get("tala", "")), "sni": [ISO(x) for x in s.get("santham", [])]}}
    if s.get("t"): d["t"] = s["t"]
    if s.get("e"): d["e"] = s["e"]
    if s.get("w"):
        d["w"] = [[{"taml": w, "gran": w, "deva": w, "iast": ISO(w)}, m] for w, m in s["w"]]
    if s.get("unsure"): d["unsure"] = True
    return d


def texts():
    by = {}
    for s in _songs():
        by.setdefault(_key(s["place"]), []).append(_unit(s))
    out = []
    for k, tid, title, tamil, extra, lede in PLACES:
        if k not in by: continue
        out.append({"id": tid, "title": title, "unit": "pad", "grp": "tp", "lang": "ta", "lede": lede, "note": NOTE,
                    "src": SRC, "units": by[k],
                    "tags": [title, tamil, *extra, *COMMON_TAGS]})
    return out
