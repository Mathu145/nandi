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
         }
    if v.get("h"): d["h"] = {k: tr(v["h"], k) for k in SCRIPTS}
    for k in ("t", "e"):
        if c.get(k): d[k] = c[k]
    if c.get("w"):
        d["w"] = [[{k: tr(w, k) for k in SCRIPTS}, m] for w, m in c["w"]]
    if v.get("unsure"): d["unsure"] = True
    return d


L5 = lambda ta, de, en, fr, es: {"ta": ta, "de": de, "en": en, "fr": fr, "es": es}
NOTE = L5(
    "மூலம்: „ஸகல தேவதா த்யான மஞ்ஜரீ“ (கிரந்த நூல், ஸ்ரீ ஜெயகாந்த குருக்கள் நினைவு வெளியீடு). உரை நூலிலிருந்து படிக்கப்பட்டு ஒவ்வொரு ஸ்லோகமாகச் சரிபார்க்கப்பட்டது; வெளிப்படையான அச்சுப் பிழைகள் திருத்தப்பட்டு விளக்கத்தில் குறிப்பிடப்பட்டுள்ளன. இரண்டாம் மூலம் இல்லாத இடங்களில் பக்கப் படத்துடனும் யாப்புடனும் சரிபார்க்கப்பட்டது. மொழிபெயர்ப்பும் விளக்கமும் வரைவு.",
    "Vorlage: „Sakala Devatā Dhyāna Mañjarī“ (Grantha, Gedenkausgabe für Śrī Jeyakāndha Gurukkaḷ). Der Text wurde aus dem Buch gelesen und Vers für Vers geprüft; offensichtliche Druckfehler sind korrigiert und in der Erklärung genannt. Wo es keine zweite Quelle gibt, wurde am Seitenbild und am Versmass geprüft. Übersetzung und Erklärung sind ein Entwurf.",
    "Source: “Sakala Devatā Dhyāna Mañjarī” (Grantha, memorial edition for Śrī Jeyakāndha Gurukkaḷ). The text was read from the book and checked verse by verse; obvious misprints are corrected and named in the explanation. Where no second source exists, it was checked against the page image and the metre. Translation and explanation are a draft.",
    "Source : « Sakala Devatā Dhyāna Mañjarī » (grantha, édition commémorative pour Śrī Jeyakāndha Gurukkaḷ). Le texte a été lu dans le livre et vérifié verset par verset ; les coquilles évidentes sont corrigées et signalées dans l’explication. Faute de seconde source, la vérification s’est faite sur l’image de la page et le mètre. Traduction et explication sont un brouillon.",
    "Fuente: «Sakala Devatā Dhyāna Mañjarī» (grantha, edición conmemorativa para Śrī Jeyakāndha Gurukkaḷ). El texto se leyó del libro y se revisó verso por verso; las erratas evidentes están corregidas y se indican en la explicación. Donde no hay una segunda fuente, se revisó con la imagen de la página y la métrica. Traducción y explicación son un borrador.")

# (Textdatei(en), Inhaltsdateien, id, Titel, Einleitung, Quellen, Tags). Textdatei: Name oder Liste von Namen
# (dann werden die Listen S aneinandergehängt, in dieser Reihenfolge).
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
    (["sub1_t", "sub2_t", "sub3_t"], ["sub1_c", "sub2_c", "sub3_c"], "dhy_subrahmanya", "Subrahmaṇya-Dhyānas",
     L5("முருகனின் 37 தியான ஸ்லோகங்கள் (எண் 42–78): ஞானசக்தி, ஸ்கந்தர், கார்த்திகேயர், ஷண்முகர், குகர், பாலசுப்பிரமணியர், வள்ளி கல்யாணம், வள்ளி, தேவசேனை, மயில், அஸ்திரம், இடும்பன் முதலியன.",
        "37 Dhyāna-Ślokas zu Subrahmaṇya/Murugan (Nr. 42–78): Jñānaśakti, Skanda, Kārtikeya, Ṣaṇmukha, Guha, Bālasubrahmaṇya, Vallī-Kalyāṇa, Vallī und Devasenā, der Pfau, das Astra und Iḍumban.",
        "37 dhyāna ślokas on Subrahmaṇya/Murugan (nos. 42–78): Jñānaśakti, Skanda, Kārtikeya, Ṣaṇmukha, Guha, Bālasubrahmaṇya, Vallī Kalyāṇa, Vallī and Devasenā, the peacock, the astra and Iḍumban.",
        "37 dhyāna ślokas sur Subrahmaṇya/Murugan (nos 42–78) : Jñānaśakti, Skanda, Kārtikeya, Ṣaṇmukha, Guha, Bālasubrahmaṇya, Vallī Kalyāṇa, Vallī et Devasenā, le paon, l’astra et Iḍumban.",
        "37 dhyāna ślokas sobre Subrahmaṇya/Murugan (n.º 42–78): Jñānaśakti, Skanda, Kārtikeya, Ṣaṇmukha, Guha, Bālasubrahmaṇya, Vallī Kalyāṇa, Vallī y Devasenā, el pavo real, el astra e Iḍumban."),
     [["https://sanskritdocuments.org/doc_subrahmanya/subrahmaNyadhyAnashlokampaLanIkShetra.html", "sanskritdocuments.org · Subrahmaṇya Dhyāna (Palani, Abgleich Nr. 58)"],
      ["https://en.wikipedia.org/wiki/Idumban", "Wikipedia · Idumban"]],
     ["Subrahmanya Dhyanam", "Murugan", "Skanda", "Kartikeya", "முருகன்", "சுப்பிரமணியர்", "ஸ்கந்தர்", "Dhyana Shloka", "தியானம்"]),
    (["siva1_t", "siva2_t", "siva3_t", "r01_t", ("r02_t", 115, 126), ("r13_t", 268, 268), ("r14_t", 269, 269), ("r14_t", 271, 271)], ["siva1_c", "siva2_c", "siva3_c", "r01_c", "r02_c", "r13_c", "r14_c"], "dhy_siva", "Śiva-Mūrti-Dhyānas",
     L5("சிவனின் 51 தியானங்கள் (எண் 79–126, 268, 269, 271): லிங்கோத்பவர், உமாமகேஸ்வரர், ரிஷபாரூடர், நடராஜர், கல்யாணசுந்தரர், பிக்ஷாடனர், அர்த்தநாரீஸ்வரர், சோமாஸ்கந்தர், தக்ஷிணாமூர்த்தி, சரபர், பன்னிரண்டு ஜோதிர்லிங்கங்கள், சரபேஸ்வரர், சிவசூர்யர் முதலியன.",
        "51 Dhyānas zu Śiva (Nr. 79–126, 268, 269, 271): Liṅgodbhava, Umāmaheśvara, Vṛṣabhārūḍha, Naṭarāja, Kalyāṇasundara, Bhikṣāṭana, Ardhanārīśvara, Somāskanda, Dakṣiṇāmūrti, Śarabha, dazu der Vers der zwölf Jyotirliṅgas, Śarabheśvara und Śivasūrya u. a.",
        "51 dhyānas on Śiva (nos. 79–126, 268, 269, 271): Liṅgodbhava, Umāmaheśvara, Vṛṣabhārūḍha, Naṭarāja, Kalyāṇasundara, Bhikṣāṭana, Ardhanārīśvara, Somāskanda, Dakṣiṇāmūrti, Śarabha, the verse of the twelve Jyotirliṅgas, Śarabheśvara, Śivasūrya and others.",
        "51 dhyānas de Śiva (nos 79–126, 268, 269, 271) : Liṅgodbhava, Umāmaheśvara, Vṛṣabhārūḍha, Naṭarāja, Kalyāṇasundara, Bhikṣāṭana, Ardhanārīśvara, Somāskanda, Dakṣiṇāmūrti, Śarabha, le verset des douze Jyotirliṅga, Śarabheśvara, Śivasūrya, etc.",
        "51 dhyānas de Śiva (n.º 79–126, 268, 269, 271): Liṅgodbhava, Umāmaheśvara, Vṛṣabhārūḍha, Naṭarāja, Kalyāṇasundara, Bhikṣāṭana, Ardhanārīśvara, Somāskanda, Dakṣiṇāmūrti, Śarabha, el verso de los doce Jyotirliṅgas, Śarabheśvara, Śivasūrya, etc."),
     [["https://en.wikipedia.org/wiki/Sharabha", "Wikipedia · Sharabha (Ikonografie Nr. 114)"]],
     ["Shiva Dhyanam", "Shiva Murti", "Nataraja", "Dakshinamurti", "Jyotirlinga", "Sharabheshvara", "சிவன்", "நடராஜர்", "தக்ஷிணாமூர்த்தி", "Dhyana Shloka", "தியானம்"]),
    ([("r12_t", 254, 257), ("r13_t", 258, 261), ("r13_t", 266, 267)], ["r12_c", "r13_c"], "dhy_bhairava", "Bhairava-Dhyānas",
     L5("பைரவரின் 10 தியானங்கள் (எண் 254–261, 266, 267): அஷ்ட பைரவர்கள் (அசிதாங்கர், ருரு, சண்டர், க்ரோதனர், உன்மத்தர், கபாலர், பீஷணர், ஸம்ஹாரர்), ஸ்வர்ணாகர்ஷண பைரவர், இரு கை பைரவர்.",
        "10 Dhyānas zu Bhairava (Nr. 254–261, 266, 267): die acht Bhairavas (Asitāṅga, Ruru, Caṇḍa, Krodhana, Unmatta, Kapāla, Bhīṣaṇa, Saṃhāra), Svarṇākarṣaṇa-Bhairava und der zweiarmige Bhairava.",
        "10 dhyānas on Bhairava (nos. 254–261, 266, 267): the eight Bhairavas (Asitāṅga, Ruru, Caṇḍa, Krodhana, Unmatta, Kapāla, Bhīṣaṇa, Saṃhāra), Svarṇākarṣaṇa Bhairava and the two-armed Bhairava.",
        "10 dhyānas sur Bhairava (nos 254–261, 266, 267) : les huit Bhairava (Asitāṅga, Ruru, Caṇḍa, Krodhana, Unmatta, Kapāla, Bhīṣaṇa, Saṃhāra), Svarṇākarṣaṇa Bhairava et le Bhairava à deux bras.",
        "10 dhyānas sobre Bhairava (n.º 254–261, 266, 267): los ocho Bhairavas (Asitāṅga, Ruru, Caṇḍa, Krodhana, Unmatta, Kapāla, Bhīṣaṇa, Saṃhāra), Svarṇākarṣaṇa Bhairava y el Bhairava de dos brazos."),
     [["https://en.wikipedia.org/wiki/Ashta_Bhairava", "Wikipedia · Ashta Bhairava"]],
     ["Bhairava Dhyanam", "Ashta Bhairava", "Swarna Akarshana Bhairava", "பைரவர்", "அஷ்ட பைரவர்", "ஸ்வர்ணாகர்ஷண பைரவர்", "Dhyana Shloka", "தியானம்"]),
    ([("r02_t", 127, 138), ("r03_t", 127, 138), "devi2_t"], ["r02_c", "r03_c", "devi2_c"], "dhy_durga", "Durgā-Dhyānas",
     L5("துர்கையின் 23 தியானங்கள் (எண் 127–149): அக்னி, ஜய, விஷ்ணு, விந்த்யவாஸினி, வன, ருத்ராம்ச, சூலினி, ஷோடசபுஜ துர்கை, சண்டிகை, ரிபுமாரிணி, சாமுண்டேஸ்வரி, சைலபுத்ரி, நவதுர்கை வடிவங்கள் (பிரம்மசாரிணி, சந்திரகண்டை, ஸ்கந்தமாதா, கூஷ்மாண்டா, காத்யாயனி, காலராத்ரி, மகாகௌரி, ஸித்திதாத்ரி), கௌரி, திரிபுரபைரவி, அஷ்டபுஜ மகாகாளி.",
        "23 Dhyānas zu Durgā (Nr. 127–149): Agni-, Jaya-, Viṣṇu-, Vindhyavāsinī-, Vana-, Rudrāṃśa-, Śūlinī- und sechzehnarmige Durgā, Caṇḍikā, Ripumāriṇī, Cāmuṇḍeśvarī, Śailaputrī, Formen der Navadurgā (Brahmacāriṇī, Candraghaṇṭā, Skandamātā, Kūṣmāṇḍā, Kātyāyanī, Kālarātrī, Mahāgaurī, Siddhidāyinī), Gaurī, Tripurabhairavī und die achtarmige Mahākālī.",
        "23 dhyānas on Durgā (nos. 127–149): Agni, Jaya, Viṣṇu, Vindhyavāsinī, Vana, Rudrāṃśa, Śūlinī and sixteen-armed Durgā, Caṇḍikā, Ripumāriṇī, Cāmuṇḍeśvarī, Śailaputrī, forms of the Navadurgā (Brahmacāriṇī, Candraghaṇṭā, Skandamātā, Kūṣmāṇḍā, Kātyāyanī, Kālarātrī, Mahāgaurī, Siddhidāyinī), Gaurī, Tripurabhairavī and the eight-armed Mahākālī.",
        "23 dhyānas sur Durgā (nos 127–149) : Durgā Agni, Jaya, Viṣṇu, Vindhyavāsinī, Vana, Rudrāṃśa, Śūlinī et à seize bras, Caṇḍikā, Ripumāriṇī, Cāmuṇḍeśvarī, Śailaputrī, formes de la Navadurgā (Brahmacāriṇī, Candraghaṇṭā, Skandamātā, Kūṣmāṇḍā, Kātyāyanī, Kālarātrī, Mahāgaurī, Siddhidāyinī), Gaurī, Tripurabhairavī et Mahākālī à huit bras.",
        "23 dhyānas sobre Durgā (n.º 127–149): Durgā Agni, Jaya, Viṣṇu, Vindhyavāsinī, Vana, Rudrāṃśa, Śūlinī y de dieciséis brazos, Caṇḍikā, Ripumāriṇī, Cāmuṇḍeśvarī, Śailaputrī, formas de la Navadurgā (Brahmacāriṇī, Candraghaṇṭā, Skandamātā, Kūṣmāṇḍā, Kātyāyanī, Kālarātrī, Mahāgaurī, Siddhidāyinī), Gaurī, Tripurabhairavī y la Mahākālī de ocho brazos."),
     [["https://en.wikipedia.org/wiki/Navadurga", "Wikipedia · Navadurga"]],
     ["Durga Dhyanam", "Navadurga", "Kali", "துர்கை", "நவதுர்கை", "காளி", "Dhyana Shloka", "தியானம்"]),
    ([("r03_t", 150, 160), ("r04_t", 150, 160)], ["r03_c", "r04_c"], "dhy_kali", "Kālī-Dhyānas",
     L5("காளியின் 11 தியானங்கள் (எண் 150–160): மகாகாளி, பதினெட்டுக் கைகளுடைய பத்ரகாளி, ப்ரத்யங்கிரா, ருத்ரகாளி, த்ருஷ்டிகாளி, கங்காளி, தண்டகாளி, தர்சனகாளி, சண்டகாளி, சப்தமாத்ருகா காளி, அஷ்டமாத்ருகா காளி.",
        "11 Dhyānas zu Kālī (Nr. 150–160): Mahākālī, die achtzehnarmige Bhadrakālī, Pratyaṅgirā, Rudra-, Dṛṣṭi-, Kaṅkā-, Daṇḍa-, Darśana- und Caṇḍakālī sowie die Sapta- und Aṣṭamātṛkā-Kālī.",
        "11 dhyānas on Kālī (nos. 150–160): Mahākālī, the eighteen-armed Bhadrakālī, Pratyaṅgirā, Rudra, Dṛṣṭi, Kaṅkā, Daṇḍa, Darśana and Caṇḍa Kālī, and the Sapta- and Aṣṭamātṛkā Kālī.",
        "11 dhyānas sur Kālī (nos 150–160) : Mahākālī, Bhadrakālī à dix-huit bras, Pratyaṅgirā, Kālī Rudra, Dṛṣṭi, Kaṅkā, Daṇḍa, Darśana et Caṇḍa, ainsi que les Kālī Sapta- et Aṣṭamātṛkā.",
        "11 dhyānas sobre Kālī (n.º 150–160): Mahākālī, la Bhadrakālī de dieciocho brazos, Pratyaṅgirā, Kālī Rudra, Dṛṣṭi, Kaṅkā, Daṇḍa, Darśana y Caṇḍa, y las Kālī Sapta- y Aṣṭamātṛkā."),
     [],
     ["Kali Dhyanam", "Mahakali", "Bhadrakali", "Pratyangira", "காளி", "பத்ரகாளி", "ப்ரத்யங்கிரா", "Dhyana Shloka", "தியானம்"]),
    ([("r04_t", 161, 172), ("r05_t", 161, 172)], ["r04_c", "r05_c"], "dhy_lakshmi", "Lakṣmī-Dhyānas",
     L5("லக்ஷ்மியின் 12 தியானங்கள் (எண் 161–172): மகாலக்ஷ்மி, ஆதிலக்ஷ்மி, தனலக்ஷ்மி, தான்யலக்ஷ்மி, வீரலக்ஷ்மி (எட்டு, நான்கு, இரண்டு கைகள்), விஜயலக்ஷ்மி, சந்தானலக்ஷ்மி, கஜலக்ஷ்மி, லிங்கலக்ஷ்மி.",
        "12 Dhyānas zu Lakṣmī (Nr. 161–172): Mahālakṣmī, Ādi-, Dhana-, Dhānya-, Vīra- (mit acht, vier und zwei Armen), Vijaya-, Santāna-, Gaja- und Liṅgalakṣmī.",
        "12 dhyānas on Lakṣmī (nos. 161–172): Mahālakṣmī, Ādi, Dhana, Dhānya, Vīra (with eight, four and two arms), Vijaya, Santāna, Gaja and Liṅga Lakṣmī.",
        "12 dhyānas sur Lakṣmī (nos 161–172) : Mahālakṣmī, Lakṣmī Ādi, Dhana, Dhānya, Vīra (à huit, quatre et deux bras), Vijaya, Santāna, Gaja et Liṅga.",
        "12 dhyānas sobre Lakṣmī (n.º 161–172): Mahālakṣmī, Lakṣmī Ādi, Dhana, Dhānya, Vīra (de ocho, cuatro y dos brazos), Vijaya, Santāna, Gaja y Liṅga."),
     [["https://en.wikipedia.org/wiki/Ashtalakshmi", "Wikipedia · Ashtalakshmi"]],
     ["Lakshmi Dhyanam", "Ashtalakshmi", "Mahalakshmi", "லக்ஷ்மி", "அஷ்டலக்ஷ்மி", "மகாலக்ஷ்மி", "Dhyana Shloka", "தியானம்"]),
    (["lak2_t", ("r05_t", 184, 206), ("r06_t", 184, 206), ("r07_t", 184, 206)], ["lak2_c", "r05_c", "r06_c", "r07_c"], "dhy_devi", "Devī-Dhyānas",
     L5("தேவியின் 34 தியானங்கள் (எண் 173–206): பூதேவி, திரிபுரசுந்தரி, துளசி, சப்தமாதர்கள், தாரிகா சண்டேஸ்வரி, பிராணசக்தி, பீடசக்தி, காயத்ரி, சாவித்ரி, சக்தித்ரயம், சரஸ்வதி, பாலா திரிபுரசுந்தரி, அன்னபூர்ணா, இந்திராக்ஷி, கங்கை, புவனேஸ்வரி, லகுசியாமளா, மனோன்மணி, வாகீஸ்வரி, பாலா, வாருணி, மாரி, சீதளா, சௌபாக்ய வடிவங்கள், கண்ணகி.",
        "34 Dhyānas zur Devī (Nr. 173–206): Bhūdevī, Tripurasundarī, Tulasī, die Mātṛkās, Dhārikā-Caṇḍeśvarī, Prāṇaśakti, Pīṭhaśakti, Gāyatrī, Sāvitrī, Śaktitraya, Sarasvatī, Bālātripurasundarī, Annapūrṇā, Indrākṣī, Gaṅgā, Bhuvaneśvarī, Laghuśyāmalā, Manonmanī, Vāgīśvarī, Bālā, Vāruṇī, Māri, Śītalā, die Saubhāgya-Formen und Kaṇṇakī.",
        "34 dhyānas on the Devī (nos. 173–206): Bhūdevī, Tripurasundarī, Tulasī, the Mātṛkās, Dhārikā Caṇḍeśvarī, Prāṇaśakti, Pīṭhaśakti, Gāyatrī, Sāvitrī, Śaktitraya, Sarasvatī, Bālā Tripurasundarī, Annapūrṇā, Indrākṣī, Gaṅgā, Bhuvaneśvarī, Laghuśyāmalā, Manonmanī, Vāgīśvarī, Bālā, Vāruṇī, Māri, Śītalā, the Saubhāgya forms and Kaṇṇakī.",
        "34 dhyānas sur la Devī (nos 173–206) : Bhūdevī, Tripurasundarī, Tulasī, les Mātṛkā, Dhārikā Caṇḍeśvarī, Prāṇaśakti, Pīṭhaśakti, Gāyatrī, Sāvitrī, Śaktitraya, Sarasvatī, Bālā Tripurasundarī, Annapūrṇā, Indrākṣī, Gaṅgā, Bhuvaneśvarī, Laghuśyāmalā, Manonmanī, Vāgīśvarī, Bālā, Vāruṇī, Māri, Śītalā, les formes Saubhāgya et Kaṇṇakī.",
        "34 dhyānas sobre la Devī (n.º 173–206): Bhūdevī, Tripurasundarī, Tulasī, las Mātṛkās, Dhārikā Caṇḍeśvarī, Prāṇaśakti, Pīṭhaśakti, Gāyatrī, Sāvitrī, Śaktitraya, Sarasvatī, Bālā Tripurasundarī, Annapūrṇā, Indrākṣī, Gaṅgā, Bhuvaneśvarī, Laghuśyāmalā, Manonmanī, Vāgīśvarī, Bālā, Vāruṇī, Māri, Śītalā, las formas Saubhāgya y Kaṇṇakī."),
     [["https://en.wikipedia.org/wiki/Matrikas", "Wikipedia · Matrikas"]],
     ["Devi Dhyanam", "Matrika", "Saptamatrika", "Tulasi", "தேவி", "சப்தமாதர்", "துளசி", "Dhyana Shloka", "தியானம்"]),
    ([("r07_t", 207, 211), ("r08_t", 207, 211)], ["r07_c", "r08_c"], "dhy_parivara", "Parivāra-Dhyānas",
     L5("கோயில் பரிவார தேவதைகளின் 5 தியானங்கள் (எண் 207–211): நந்தீஸ்வரர், மகாகாலர், துவாரபாலகர்கள் டிண்டி, முண்டி, சண்ட-ப்ரசண்டர்.",
        "5 Dhyānas zu den Begleit- und Torgottheiten des Tempels (Nr. 207–211): Nandīśvara, Mahākāla und die Dvārapālakas Ḍiṇḍī, Muṇḍī und Caṇḍa-Pracaṇḍa.",
        "5 dhyānas on the temple’s attendant and door deities (nos. 207–211): Nandīśvara, Mahākāla and the Dvārapālakas Ḍiṇḍī, Muṇḍī and Caṇḍa-Pracaṇḍa.",
        "5 dhyānas sur les divinités d’escorte et gardiennes des portes du temple (nos 207–211) : Nandīśvara, Mahākāla et les Dvārapālaka Ḍiṇḍī, Muṇḍī et Caṇḍa-Pracaṇḍa.",
        "5 dhyānas sobre las deidades acompañantes y guardianas de las puertas del templo (n.º 207–211): Nandīśvara, Mahākāla y los Dvārapālakas Ḍiṇḍī, Muṇḍī y Caṇḍa-Pracaṇḍa."),
     [],
     ["Nandi", "Nandishvara", "Dvarapalaka", "நந்தி", "நந்தீஸ்வரர்", "துவாரபாலகர்", "Dhyana Shloka", "தியானம்"]),
    ([("r08_t", 212, 218), "r09_t", ("r10_t", 228, 236)], ["r08_c", "r09_c", "r10_c"], "dhy_visnu", "Viṣṇu-Dhyānas",
     L5("விஷ்ணுவின் 25 தியானங்கள் (எண் 212–236): சூர்யநாராயணர், கேசவர் முதலிய பன்னிரண்டு நாமங்கள், நரசிம்மர், ராமர் மற்றும் பலராமர், கிருஷ்ணர், புத்தர், சுதர்சனர், வாசுதேவர், சங்கர்ஷணர், புருஷோத்தமர், ஜனார்த்தனர், ஹரி, கல்கி.",
        "25 Dhyānas zu Viṣṇu (Nr. 212–236): Sūryanārāyaṇa, die zwölf Namen von Keśava bis Dāmodara, Nṛsiṃha, Rāma mit Balarāma, Kṛṣṇa, Buddha, Sudarśana, Vāsudeva, Saṃkarṣaṇa, Puruṣottama, Janārdana, Hari und Kalki.",
        "25 dhyānas on Viṣṇu (nos. 212–236): Sūryanārāyaṇa, the twelve names from Keśava to Dāmodara, Nṛsiṃha, Rāma with Balarāma, Kṛṣṇa, Buddha, Sudarśana, Vāsudeva, Saṃkarṣaṇa, Puruṣottama, Janārdana, Hari and Kalki.",
        "25 dhyānas sur Viṣṇu (nos 212–236) : Sūryanārāyaṇa, les douze noms de Keśava à Dāmodara, Nṛsiṃha, Rāma avec Balarāma, Kṛṣṇa, Buddha, Sudarśana, Vāsudeva, Saṃkarṣaṇa, Puruṣottama, Janārdana, Hari et Kalki.",
        "25 dhyānas sobre Viṣṇu (n.º 212–236): Sūryanārāyaṇa, los doce nombres de Keśava a Dāmodara, Nṛsiṃha, Rāma con Balarāma, Kṛṣṇa, Buddha, Sudarśana, Vāsudeva, Saṃkarṣaṇa, Puruṣottama, Janārdana, Hari y Kalki."),
     [["https://en.wikipedia.org/wiki/Dashavatara", "Wikipedia · Dashavatara"], ["https://en.wikipedia.org/wiki/Sudarshana_Chakra", "Wikipedia · Sudarshana Chakra"]],
     ["Vishnu Dhyanam", "Keshava", "Narayana", "Dashavatara", "Sudarshana", "விஷ்ணு", "நாராயணர்", "தசாவதாரம்", "சுதர்சனர்", "Dhyana Shloka", "தியானம்"]),
    ([("r10_t", 237, 237), "r11_t", ("r12_t", 248, 253), ("r14_t", 278, 278)], ["r10_c", "r11_c", "r12_c", "r14_c"], "dhy_anya", "Weitere Dhyānas",
     L5("மற்ற தேவதைகளின் 18 தியானங்கள் (எண் 237–253, 278): இந்திரன், மன்மதன், தன்வந்திரி, லக்ஷ்மீநரசிம்மர், ஹரிஹரபுத்திரர் (சாஸ்தா) பூர்ணா, புஷ்கலா தேவியருடன், கார்த்தவீர்யர், தத்தாத்ரேயர், ஆஞ்சநேயர், பஞ்சமுக ஆஞ்சநேயர், ஸ்ரீகரர், சங்கநிதி, பத்மநிதி, புருஷோத்தமர், கருடன், விஷ்வக்சேனர், மகாசாஸ்தா.",
        "18 Dhyānas zu weiteren Gottheiten (Nr. 237–253, 278): Indra, Manmatha, Dhanvantari, Lakṣmīnarasiṃha, Hariharaputra (Śāstā) mit Pūrṇā und Puṣkalā, Kārtavīrya, Dattātreya, Āñjaneya, Pañcamukha-Āñjaneya, Śrīkara, Śaṅkhanidhi, Padmanidhi, Puruṣottama, Garuḍa, Viṣvaksena und Mahāśāstā.",
        "18 dhyānas on further deities (nos. 237–253, 278): Indra, Manmatha, Dhanvantari, Lakṣmīnarasiṃha, Hariharaputra (Śāstā) with Pūrṇā and Puṣkalā, Kārtavīrya, Dattātreya, Āñjaneya, Pañcamukha Āñjaneya, Śrīkara, Śaṅkhanidhi, Padmanidhi, Puruṣottama, Garuḍa, Viṣvaksena and Mahāśāstā.",
        "18 dhyānas sur d’autres divinités (nos 237–253, 278) : Indra, Manmatha, Dhanvantari, Lakṣmīnarasiṃha, Hariharaputra (Śāstā) avec Pūrṇā et Puṣkalā, Kārtavīrya, Dattātreya, Āñjaneya, Pañcamukha Āñjaneya, Śrīkara, Śaṅkhanidhi, Padmanidhi, Puruṣottama, Garuḍa, Viṣvaksena et Mahāśāstā.",
        "18 dhyānas sobre otras deidades (n.º 237–253, 278): Indra, Manmatha, Dhanvantari, Lakṣmīnarasiṃha, Hariharaputra (Śāstā) con Pūrṇā y Puṣkalā, Kārtavīrya, Dattātreya, Āñjaneya, Pañcamukha Āñjaneya, Śrīkara, Śaṅkhanidhi, Padmanidhi, Puruṣottama, Garuḍa, Viṣvaksena y Mahāśāstā."),
     [["https://en.wikipedia.org/wiki/Ayyanar", "Wikipedia · Ayyanar"], ["https://en.wikipedia.org/wiki/Vishvaksena", "Wikipedia · Vishvaksena"]],
     ["Hanuman", "Anjaneya", "Dhanvantari", "Dattatreya", "Garuda", "Sastha", "Ayyappan", "ஆஞ்சநேயர்", "ஐயனார்", "சாஸ்தா", "கருடன்", "Dhyana Shloka", "தியானம்"]),
    ([("r13_t", 262, 265), ("r14_t", 270, 270)], ["r13_c", "r14_c"], "dhy_arulalar", "Heiligen-Dhyānas",
     L5("அருளாளர்களின் 5 தியானங்கள் (எண் 262–265, 270): சமயக் குரவர் நால்வர் – திருஞானசம்பந்தர், திருநாவுக்கரசர் (வாகீசர்), சுந்தரர், மாணிக்கவாசகர் – மற்றும் அருணகிரிநாதர்.",
        "5 Dhyānas zu tamilischen Heiligen (Nr. 262–265, 270): die vier Samayācāryas Jñānasambandha, Vāgīśa (Appar), Sundaramūrti und Māṇikkavācaka sowie Aruṇagirinātar.",
        "5 dhyānas on Tamil saints (nos. 262–265, 270): the four Samayācāryas Jñānasambandha, Vāgīśa (Appar), Sundaramūrti and Māṇikkavācaka, and Aruṇagirinātar.",
        "5 dhyānas sur des saints tamouls (nos 262–265, 270) : les quatre Samayācārya Jñānasambandha, Vāgīśa (Appar), Sundaramūrti et Māṇikkavācaka, ainsi qu’Aruṇagirinātar.",
        "5 dhyānas sobre santos tamiles (n.º 262–265, 270): los cuatro Samayācāryas Jñānasambandha, Vāgīśa (Appar), Sundaramūrti y Māṇikkavācaka, y Aruṇagirinātar."),
     [["https://en.wikipedia.org/wiki/Appar", "Wikipedia · Appar"], ["https://en.wikipedia.org/wiki/Arunagirinathar", "Wikipedia · Arunagirinathar"]],
     ["Nayanmar", "Samayacharya", "Sambandar", "Appar", "Sundarar", "Manikkavasagar", "Arunagirinathar", "நால்வர்", "சம்பந்தர்", "அப்பர்", "சுந்தரர்", "மாணிக்கவாசகர்", "அருணகிரிநாதர்", "Dhyana Shloka", "தியானம்"]),
    ([("r14_t", 272, 277)], ["r14_c"], "dhy_agni", "Agni- und Yajña-Dhyānas",
     L5("அக்னி, வாஸ்து, யாக உபகரணங்கள் பற்றிய 6 தியானங்கள் (எண் 272–277): பாலாக்னி, வாஸ்து பிரம்மா, யௌவனாக்னி, வ்ருத்தாக்னி, ஸ்ருக்-ஸ்ருவம், பாசுபதம்.",
        "6 Dhyānas zu Feuer, Ort und Opfergerät (Nr. 272–277): Bālāgni, Vāstubrahmā, Yauvanāgni, Vṛddhāgni, Sruk und Sruva (die Opferlöffel) und Pāśupata.",
        "6 dhyānas on fire, site and ritual implements (nos. 272–277): Bālāgni, Vāstubrahmā, Yauvanāgni, Vṛddhāgni, sruk and sruva (the sacrificial ladles) and Pāśupata.",
        "6 dhyānas sur le feu, le lieu et les instruments du rite (nos 272–277) : Bālāgni, Vāstubrahmā, Yauvanāgni, Vṛddhāgni, sruk et sruva (les cuillers sacrificielles) et Pāśupata.",
        "6 dhyānas sobre el fuego, el lugar y los utensilios del rito (n.º 272–277): Bālāgni, Vāstubrahmā, Yauvanāgni, Vṛddhāgni, sruk y sruva (los cucharones del sacrificio) y Pāśupata."),
     [["https://en.wikipedia.org/wiki/Agni", "Wikipedia · Agni"]],
     ["Agni Dhyanam", "Vastu", "Homa", "Yajna", "Pashupata", "அக்னி", "வாஸ்து", "ஹோமம்", "Dhyana Shloka", "தியானம்"]),
    (["sl1_t", "sl2_t", "sl3_t"], ["sl1_c", "sl2_c", "sl3_c"], "dhy_slokas", "Dhyāna-Ślokas (zweite Sammlung)",
     L5("„தியான ஸ்லோகங்கள்“ என்ற இரண்டாம் தொகுப்பிலிருந்து 26 பாடங்கள்: சகலதேவதா தியான மஞ்சரியில் இல்லாத 19 தியானங்கள், அங்குள்ள மூன்று ஸ்லோகங்களின் வேறு பாடங்கள் (14, 35, 40), மூன்று நாமாவளிகள் (1, 22, 34) மற்றும் விமான வர்ணனை (52). எண்கள் அந்தத் தொகுப்பின்படி.",
        "26 Texte aus der zweiten Sammlung „Dhyāna Ślokas“ (Dhyana Slogangal): 19 Dhyānas, die in der „Sakala Devatā Dhyāna Mañjarī“ nicht vorkommen, drei abweichende Fassungen von Versen, die dort stehen (14, 35, 40), drei Namenslisten (1, 22, 34) und die Beschreibung des Vimāna als Leib Śivas (52). Die Nummern folgen dieser Sammlung.",
        "26 texts from the second collection “Dhyāna Ślokas” (Dhyana Slogangal): 19 dhyānas not found in the Sakala Devatā Dhyāna Mañjarī, three variant versions of verses found there (14, 35, 40), three lists of names (1, 22, 34) and the description of the vimāna as Śiva’s body (52). The numbers follow that collection.",
        "26 textes de la deuxième collection « Dhyāna Ślokas » (Dhyana Slogangal) : 19 dhyānas absents de la Sakala Devatā Dhyāna Mañjarī, trois versions divergentes de versets qui s’y trouvent (14, 35, 40), trois listes de noms (1, 22, 34) et la description du vimāna comme corps de Śiva (52). Les numéros suivent cette collection.",
        "26 textos de la segunda colección «Dhyāna Ślokas» (Dhyana Slogangal): 19 dhyānas que no están en la Sakala Devatā Dhyāna Mañjarī, tres versiones distintas de versos que sí están (14, 35, 40), tres listas de nombres (1, 22, 34) y la descripción del vimāna como cuerpo de Śiva (52). Los números siguen esa colección."),
     [["https://sanskritdocuments.org/doc_shiva/sharabhasahasra.html", "sanskritdocuments.org · Śarabha-Sahasranāma (Dhyāna, Nr. 44)"]],
     ["Dhyana Shloka", "Dhyana Slogangal", "Ganapati", "Subrahmanya", "Nataraja", "Dakshinamurti", "Somaskanda", "Lingodbhava", "Bhairava", "Sadashiva", "தியானம்", "தியான ஸ்லோகங்கள்"]),
]


def texts():
    out = []
    for f, cfiles, tid, title, lede, src, tags in TEXTS:
        S = []
        for tf in ([f] if isinstance(f, str) else f):
            # Eintrag: Dateiname oder (Dateiname, von, bis) für einen Nummernbereich daraus
            name, lo, hi = (tf, 0, 10**6) if isinstance(tf, str) else tf
            S += [v for v in _mod(name).S if lo <= v["n"] <= hi]
        S.sort(key=lambda v: v["n"])
        C = {}
        for cf in cfiles:
            cm = _mod(cf)
            if cm: C.update(cm.C)
        units = [_unit(v, C.get(v["n"], {})) for v in S]
        out.append({"id": tid, "title": title, "unit": "dhy", "grp": "dhy", "lede": lede, "note": NOTE,
                    "src": src, "units": units, "tags": [title, *tags]})
    return out
