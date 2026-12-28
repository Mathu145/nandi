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
    ii = v.get("ii")
    d = {"id": ("s%d" if ii else "d%d") % v["n"], "n": ("II.%d" % v["n"]) if ii else v["n"], "g": None, "term": [t for _, t in segs],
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
    "மூலம்: „ஸகல தேவதா த்யான மஞ்ஜரீ“ (கிரந்த நூல், ஸ்ரீ ஜெயகாந்த குருக்கள் நினைவு வெளியீடு). உரை நூலிலிருந்து படிக்கப்பட்டு ஒவ்வொரு ஸ்லோகமாகச் சரிபார்க்கப்பட்டது; வெளிப்படையான அச்சுப் பிழைகள் திருத்தப்பட்டு விளக்கத்தில் குறிப்பிடப்பட்டுள்ளன. இரண்டாம் மூலம் இல்லாத இடங்களில் பக்கப் படத்துடனும் யாப்புடனும் சரிபார்க்கப்பட்டது. எண்ணுக்கு முன் „II.“ உள்ள ஸ்லோகங்கள் இரண்டாம் தொகுப்பான „தியான ஸ்லோகங்கள்“ இலிருந்து, அதன் எண்களுடன். மொழிபெயர்ப்பும் விளக்கமும் வரைவு.",
    "Vorlage: „Sakala Devatā Dhyāna Mañjarī“ (Grantha, Gedenkausgabe für Śrī Jeyakāndha Gurukkaḷ). Der Text wurde aus dem Buch gelesen und Vers für Vers geprüft; offensichtliche Druckfehler sind korrigiert und in der Erklärung genannt. Wo es keine zweite Quelle gibt, wurde am Seitenbild und am Versmass geprüft. Verse mit „II.“ vor der Nummer stammen aus der zweiten Sammlung „Dhyāna Ślokas“ (Dhyana Slogangal) und tragen deren Nummern. Übersetzung und Erklärung sind ein Entwurf.",
    "Source: “Sakala Devatā Dhyāna Mañjarī” (Grantha, memorial edition for Śrī Jeyakāndha Gurukkaḷ). The text was read from the book and checked verse by verse; obvious misprints are corrected and named in the explanation. Where no second source exists, it was checked against the page image and the metre. Verses whose number begins with “II.” come from the second collection “Dhyāna Ślokas” (Dhyana Slogangal) and keep its numbers. Translation and explanation are a draft.",
    "Source : « Sakala Devatā Dhyāna Mañjarī » (grantha, édition commémorative pour Śrī Jeyakāndha Gurukkaḷ). Le texte a été lu dans le livre et vérifié verset par verset ; les coquilles évidentes sont corrigées et signalées dans l’explication. Faute de seconde source, la vérification s’est faite sur l’image de la page et le mètre. Les versets dont le numéro commence par « II. » viennent de la deuxième collection « Dhyāna Ślokas » (Dhyana Slogangal) et en gardent les numéros. Traduction et explication sont un brouillon.",
    "Fuente: «Sakala Devatā Dhyāna Mañjarī» (grantha, edición conmemorativa para Śrī Jeyakāndha Gurukkaḷ). El texto se leyó del libro y se revisó verso por verso; las erratas evidentes están corregidas y se indican en la explicación. Donde no hay una segunda fuente, se revisó con la imagen de la página y la métrica. Los versos cuyo número empieza por «II.» proceden de la segunda colección «Dhyāna Ślokas» (Dhyana Slogangal) y conservan su numeración. Traducción y explicación son un borrador.")

# (Textdatei(en), Inhaltsdateien, id, Titel, Einleitung, Quellen, Tags). Textdatei: Name oder Liste von Namen
# (dann werden die Listen S aneinandergehängt, in dieser Reihenfolge).
TEXTS = [
 [
  [
   "ganapati",
   [
    "sl3_t",
    1,
    1
   ],
   [
    "sl3_t",
    14,
    14
   ],
   [
    "sl1_t",
    18,
    21
   ]
  ],
  [
   "gan_c1",
   "gan_c2",
   "gan_c3",
   "gan_c4",
   "sl1_c",
   "sl3_c"
  ],
  "dhy_ganapati",
  "Gaṇapati-Dhyānas",
  {
   "ta": "கணபதியின் 41 தியான ஸ்லோகங்கள்: பஞ்சமுக விநாயகர், ஸித்தி விநாயகர், ஸ்ரீதத்துவநிதியின் 32 கணபதி வடிவங்கள், மூஷிகம், கணநாயகர், கும்போதரர், பலிபீடம், அங்குசாஸ்திரம். இரண்டாம் தொகுப்பான „தியான ஸ்லோகங்கள்“ இலிருந்து: 16 கணபதி நாமங்கள் (II.1), விஜய கணபதி (வேறு பாடம், II.14), வல்லப கணபதி, மகா கணேசர், மகா கணபதி (II.18–21).",
   "de": "41 Dhyāna-Ślokas zu Gaṇapati: Pañcamukha- und Siddhi-Vināyaka, die 32 Gaṇapati-Formen des Śrītattvanidhi, die Maus (Mūṣika), Gaṇanāyaka, Kumbhodara, der Balipīṭha und das Aṅkuśāstra. Dazu aus der zweiten Sammlung „Dhyāna Ślokas“ (Nummern mit „II.“): die 16 Gaṇapati-Namen (II.1), Vijaya-Gaṇapati (abweichende Fassung, II.14), Vallabha-Gaṇapati, Mahā-Gaṇeśa und Mahā-Gaṇapati (II.18–21).",
   "en": "41 dhyāna ślokas on Gaṇapati: Pañcamukha and Siddhi Vināyaka, the 32 forms of Gaṇapati from the Śrītattvanidhi, the mouse (Mūṣika), Gaṇanāyaka, Kumbhodara, the Balipīṭha and the Aṅkuśāstra. Also from the second collection “Dhyāna Ślokas” (numbers marked “II.”): the 16 names of Gaṇapati (II.1), Vijaya Gaṇapati (variant version, II.14), Vallabha Gaṇapati, Mahā Gaṇeśa and Mahā Gaṇapati (II.18–21).",
   "fr": "41 dhyāna ślokas sur Gaṇapati : Pañcamukha et Siddhi Vināyaka, les 32 formes de Gaṇapati du Śrītattvanidhi, la souris (Mūṣika), Gaṇanāyaka, Kumbhodara, le Balipīṭha et l’Aṅkuśāstra. S’y ajoutent, de la deuxième collection « Dhyāna Ślokas » (numéros précédés de « II. ») : les 16 noms de Gaṇapati (II.1), Vijaya Gaṇapati (version divergente, II.14), Vallabha Gaṇapati, Mahā Gaṇeśa et Mahā Gaṇapati (II.18–21).",
   "es": "41 dhyāna ślokas sobre Gaṇapati: Pañcamukha y Siddhi Vināyaka, las 32 formas de Gaṇapati del Śrītattvanidhi, el ratón (Mūṣika), Gaṇanāyaka, Kumbhodara, el Balipīṭha y el Aṅkuśāstra. Además, de la segunda colección «Dhyāna Ślokas» (números con «II.»): los 16 nombres de Gaṇapati (II.1), Vijaya Gaṇapati (versión distinta, II.14), Vallabha Gaṇapati, Mahā Gaṇeśa y Mahā Gaṇapati (II.18–21)."
  },
  [
   [
    "https://en.wikipedia.org/wiki/Thirty-two_forms_of_Ganesha",
    "Wikipedia · Thirty-two forms of Ganesha (Śrītattvanidhi, Abgleich)"
   ],
   [
    "https://www.hindupedia.com/en/Dwatrimshath_Ganapathi_dhyanam",
    "Hindupedia · Dwatrimshath Ganapathi dhyanam (P. R. Ramachander)"
   ]
  ],
  [
   "Ganapati Dhyanam",
   "Ganesha",
   "Vinayaka",
   "Pillaiyar",
   "பிள்ளையார்",
   "விநாயகர்",
   "கணபதி",
   "32 Ganapati",
   "Dhyana Shloka",
   "தியானம்"
  ]
 ],
 [
  [
   "sub1_t",
   "sub2_t",
   "sub3_t",
   [
    "r14_t",
    270,
    270
   ],
   [
    "sl3_t",
    22,
    22
   ],
   [
    "sl1_t",
    26,
    33
   ]
  ],
  [
   "sub1_c",
   "sub2_c",
   "sub3_c",
   "r14_c",
   "sl1_c",
   "sl3_c"
  ],
  "dhy_subrahmanya",
  "Subrahmaṇya-Dhyānas",
  {
   "ta": "முருகனின் 38 தியான ஸ்லோகங்கள் (எண் 42–78, 270): ஞானசக்தி, ஸ்கந்தர், கார்த்திகேயர், ஷண்முகர், குகர், பாலசுப்பிரமணியர், வள்ளி கல்யாணம், வள்ளி, தேவசேனை, மயில், அஸ்திரம், இடும்பன் முதலியன; முருக பக்தரான அருணகிரிநாதரும் (270). இரண்டாம் தொகுப்பான „தியான ஸ்லோகங்கள்“ இலிருந்து: 16 ஸ்கந்த நாமங்கள் (II.22), கார்த்திகேயர், ஷண்முகர், சிகிவாகனர், தேவசேனை (II.26–33).",
   "de": "38 Dhyāna-Ślokas zu Subrahmaṇya/Murugan (Nr. 42–78, 270): Jñānaśakti, Skanda, Kārtikeya, Ṣaṇmukha, Guha, Bālasubrahmaṇya, Vallī-Kalyāṇa, Vallī und Devasenā, der Pfau, das Astra und Iḍumban, dazu Aruṇagirinātar, der Dichter der Tiruppugazh (270). Dazu aus der zweiten Sammlung „Dhyāna Ślokas“ (Nummern mit „II.“): die 16 Namen Skandas (II.22), Kārtikeya, Ṣaṇmukha, Śikhivāhana und Devasenā (II.26–33).",
   "en": "38 dhyāna ślokas on Subrahmaṇya/Murugan (nos. 42–78, 270): Jñānaśakti, Skanda, Kārtikeya, Ṣaṇmukha, Guha, Bālasubrahmaṇya, Vallī Kalyāṇa, Vallī and Devasenā, the peacock, the astra and Iḍumban, and Aruṇagirinātar, the poet of the Tiruppugazh (270). Also from the second collection “Dhyāna Ślokas” (numbers marked “II.”): the 16 names of Skanda (II.22), Kārtikeya, Ṣaṇmukha, Śikhivāhana and Devasenā (II.26–33).",
   "fr": "38 dhyāna ślokas sur Subrahmaṇya/Murugan (nos 42–78, 270) : Jñānaśakti, Skanda, Kārtikeya, Ṣaṇmukha, Guha, Bālasubrahmaṇya, Vallī Kalyāṇa, Vallī et Devasenā, le paon, l’astra et Iḍumban, ainsi qu’Aruṇagirinātar, le poète du Tiruppugazh (270). S’y ajoutent, de la deuxième collection « Dhyāna Ślokas » (numéros précédés de « II. ») : les 16 noms de Skanda (II.22), Kārtikeya, Ṣaṇmukha, Śikhivāhana et Devasenā (II.26–33).",
   "es": "38 dhyāna ślokas sobre Subrahmaṇya/Murugan (n.º 42–78, 270): Jñānaśakti, Skanda, Kārtikeya, Ṣaṇmukha, Guha, Bālasubrahmaṇya, Vallī Kalyāṇa, Vallī y Devasenā, el pavo real, el astra e Iḍumban, y Aruṇagirinātar, el poeta del Tiruppugazh (270). Además, de la segunda colección «Dhyāna Ślokas» (números con «II.»): los 16 nombres de Skanda (II.22), Kārtikeya, Ṣaṇmukha, Śikhivāhana y Devasenā (II.26–33)."
  },
  [
   [
    "https://sanskritdocuments.org/doc_subrahmanya/subrahmaNyadhyAnashlokampaLanIkShetra.html",
    "sanskritdocuments.org · Subrahmaṇya Dhyāna (Palani, Abgleich Nr. 58)"
   ],
   [
    "https://en.wikipedia.org/wiki/Idumban",
    "Wikipedia · Idumban"
   ],
   [
    "https://en.wikipedia.org/wiki/Arunagirinathar",
    "Wikipedia · Arunagirinathar"
   ]
  ],
  [
   "Subrahmanya Dhyanam",
   "Murugan",
   "Skanda",
   "Kartikeya",
   "முருகன்",
   "சுப்பிரமணியர்",
   "ஸ்கந்தர்",
   "Dhyana Shloka",
   "தியானம்",
   "Arunagirinathar",
   "அருணகிரிநாதர்"
  ]
 ],
 [
  [
   "siva1_t",
   "siva2_t",
   "siva3_t",
   "r01_t",
   [
    "r02_t",
    115,
    126
   ],
   [
    "r13_t",
    268,
    268
   ],
   [
    "r14_t",
    269,
    269
   ],
   [
    "r14_t",
    271,
    271
   ],
   [
    "r07_t",
    207,
    211
   ],
   [
    "r08_t",
    207,
    211
   ],
   [
    "r13_t",
    262,
    265
   ],
   [
    "r14_t",
    277,
    277
   ],
   [
    "sl3_t",
    34,
    35
   ],
   [
    "sl1_t",
    38,
    38
   ],
   [
    "sl3_t",
    40,
    40
   ],
   [
    "sl2_t",
    41,
    48
   ],
   [
    "sl2_t",
    51,
    51
   ],
   [
    "sl3_t",
    52,
    52
   ]
  ],
  [
   "siva1_c",
   "siva2_c",
   "siva3_c",
   "r01_c",
   "r02_c",
   "r13_c",
   "r14_c",
   "r07_c",
   "r08_c",
   "sl1_c",
   "sl2_c",
   "sl3_c"
  ],
  "dhy_siva",
  "Śiva-Dhyānas",
  {
   "ta": "சிவனின் 61 தியானங்கள் (எண் 79–126, 207–211, 262–265, 268, 269, 271, 277): லிங்கோத்பவர், உமாமகேஸ்வரர், ரிஷபாரூடர், நடராஜர், கல்யாணசுந்தரர், பிக்ஷாடனர், அர்த்தநாரீஸ்வரர், சோமாஸ்கந்தர், தக்ஷிணாமூர்த்தி, சரபர் முதலிய மூர்த்திகள்; பரிவார தேவதைகள் நந்தீஸ்வரர், மகாகாலர், துவாரபாலகர்கள் (207–211); சிவனடியார்களான சமயக் குரவர் நால்வர் (262–265); பன்னிரண்டு ஜோதிர்லிங்கங்கள், சரபேஸ்வரர், சிவசூர்யர், பாசுபதாஸ்திரம். இரண்டாம் தொகுப்பான „தியான ஸ்லோகங்கள்“ இலிருந்து: 25 மூர்த்திகளின் நாமாவளி (II.34), உமாமகேஸ்வரர் மற்றும் கல்யாணசுந்தரர் (வேறு பாடங்கள், II.35, II.40), நடராஜர், காமாரி, காலாரி, தக்ஷிணாமூர்த்தி, சரபமூர்த்தி, சோமாஸ்கந்தர், லிங்கோத்பவர், லிங்கம், சதாசிவர் (II.38–51), சிவனின் உடலாக விமானம் (II.52).",
   "de": "61 Dhyānas zu Śiva (Nr. 79–126, 207–211, 262–265, 268, 269, 271, 277): die Mūrtis Liṅgodbhava, Umāmaheśvara, Vṛṣabhārūḍha, Naṭarāja, Kalyāṇasundara, Bhikṣāṭana, Ardhanārīśvara, Somāskanda, Dakṣiṇāmūrti, Śarabha u. a.; Śivas Begleiter Nandīśvara, Mahākāla und die Torhüter (207–211); die vier Samayācāryas, Śivas grosse tamilische Verehrer (262–265); der Vers der zwölf Jyotirliṅgas, Śarabheśvara, Śivasūrya und Śivas Waffe Pāśupata. Dazu aus der zweiten Sammlung „Dhyāna Ślokas“ (Nummern mit „II.“): die Namensliste der 25 Mūrtis (II.34), Umāmaheśvara und Kalyāṇasundara in abweichender Fassung (II.35, II.40), Naṭarāja, Kāmāri, Kālāri, Dakṣiṇāmūrti, Śarabhamūrti, Somāskanda, Liṅgodbhava, Liṅga und Sadāśiva (II.38–51) sowie der Vimāna als Leib Śivas (II.52).",
   "en": "61 dhyānas on Śiva (nos. 79–126, 207–211, 262–265, 268, 269, 271, 277): the mūrtis Liṅgodbhava, Umāmaheśvara, Vṛṣabhārūḍha, Naṭarāja, Kalyāṇasundara, Bhikṣāṭana, Ardhanārīśvara, Somāskanda, Dakṣiṇāmūrti, Śarabha and others; Śiva’s attendants Nandīśvara, Mahākāla and the door guardians (207–211); the four Samayācāryas, Śiva’s great Tamil devotees (262–265); the verse of the twelve Jyotirliṅgas, Śarabheśvara, Śivasūrya and Śiva’s weapon Pāśupata. Also from the second collection “Dhyāna Ślokas” (numbers marked “II.”): the list of the 25 mūrtis (II.34), Umāmaheśvara and Kalyāṇasundara in variant versions (II.35, II.40), Naṭarāja, Kāmāri, Kālāri, Dakṣiṇāmūrti, Śarabhamūrti, Somāskanda, Liṅgodbhava, Liṅga and Sadāśiva (II.38–51), and the vimāna as Śiva’s body (II.52).",
   "fr": "61 dhyānas de Śiva (nos 79–126, 207–211, 262–265, 268, 269, 271, 277) : les mūrti Liṅgodbhava, Umāmaheśvara, Vṛṣabhārūḍha, Naṭarāja, Kalyāṇasundara, Bhikṣāṭana, Ardhanārīśvara, Somāskanda, Dakṣiṇāmūrti, Śarabha, etc. ; l’escorte de Śiva, Nandīśvara, Mahākāla et les gardiens des portes (207–211) ; les quatre Samayācārya, grands dévots tamouls de Śiva (262–265) ; le verset des douze Jyotirliṅga, Śarabheśvara, Śivasūrya et l’arme de Śiva, Pāśupata. S’y ajoutent, de la deuxième collection « Dhyāna Ślokas » (numéros précédés de « II. ») : la liste des 25 mūrti (II.34), Umāmaheśvara et Kalyāṇasundara en versions divergentes (II.35, II.40), Naṭarāja, Kāmāri, Kālāri, Dakṣiṇāmūrti, Śarabhamūrti, Somāskanda, Liṅgodbhava, le Liṅga et Sadāśiva (II.38–51), et le vimāna comme corps de Śiva (II.52).",
   "es": "61 dhyānas de Śiva (n.º 79–126, 207–211, 262–265, 268, 269, 271, 277): las mūrtis Liṅgodbhava, Umāmaheśvara, Vṛṣabhārūḍha, Naṭarāja, Kalyāṇasundara, Bhikṣāṭana, Ardhanārīśvara, Somāskanda, Dakṣiṇāmūrti, Śarabha, etc.; el séquito de Śiva, Nandīśvara, Mahākāla y los guardianes de las puertas (207–211); los cuatro Samayācāryas, grandes devotos tamiles de Śiva (262–265); el verso de los doce Jyotirliṅgas, Śarabheśvara, Śivasūrya y el arma de Śiva, Pāśupata. Además, de la segunda colección «Dhyāna Ślokas» (números con «II.»): la lista de las 25 mūrtis (II.34), Umāmaheśvara y Kalyāṇasundara en versiones distintas (II.35, II.40), Naṭarāja, Kāmāri, Kālāri, Dakṣiṇāmūrti, Śarabhamūrti, Somāskanda, Liṅgodbhava, el Liṅga y Sadāśiva (II.38–51), y el vimāna como cuerpo de Śiva (II.52)."
  },
  [
   [
    "https://en.wikipedia.org/wiki/Sharabha",
    "Wikipedia · Sharabha (Ikonografie Nr. 114)"
   ],
   [
    "https://en.wikipedia.org/wiki/Appar",
    "Wikipedia · Appar"
   ],
   [
    "https://sanskritdocuments.org/doc_shiva/sharabhasahasra.html",
    "sanskritdocuments.org · Śarabha-Sahasranāma (Abgleich II.44)"
   ]
  ],
  [
   "Shiva Dhyanam",
   "Shiva Murti",
   "Nataraja",
   "Dakshinamurti",
   "Jyotirlinga",
   "Sharabheshvara",
   "சிவன்",
   "நடராஜர்",
   "தக்ஷிணாமூர்த்தி",
   "Dhyana Shloka",
   "தியானம்",
   "Nandishvara",
   "Dvarapalaka",
   "Nayanmar",
   "Samayacharya",
   "Sambandar",
   "Appar",
   "Sundarar",
   "Manikkavasagar",
   "Pashupata",
   "நந்தீஸ்வரர்",
   "நால்வர்",
   "சம்பந்தர்",
   "அப்பர்",
   "சுந்தரர்",
   "மாணிக்கவாசகர்"
  ]
 ],
 [
  [
   [
    "r12_t",
    254,
    257
   ],
   [
    "r13_t",
    258,
    261
   ],
   [
    "r13_t",
    266,
    267
   ],
   [
    "sl2_t",
    49,
    49
   ]
  ],
  [
   "r12_c",
   "r13_c",
   "sl2_c"
  ],
  "dhy_bhairava",
  "Bhairava-Dhyānas",
  {
   "ta": "பைரவரின் 10 தியானங்கள் (எண் 254–261, 266, 267): அஷ்ட பைரவர்கள் (அசிதாங்கர், ருரு, சண்டர், க்ரோதனர், உன்மத்தர், கபாலர், பீஷணர், ஸம்ஹாரர்), ஸ்வர்ணாகர்ஷண பைரவர், இரு கை பைரவர். இரண்டாம் தொகுப்பான „தியான ஸ்லோகங்கள்“ இலிருந்து: பைரவர் (II.49).",
   "de": "10 Dhyānas zu Bhairava (Nr. 254–261, 266, 267): die acht Bhairavas (Asitāṅga, Ruru, Caṇḍa, Krodhana, Unmatta, Kapāla, Bhīṣaṇa, Saṃhāra), Svarṇākarṣaṇa-Bhairava und der zweiarmige Bhairava. Dazu aus der zweiten Sammlung „Dhyāna Ślokas“ (Nummern mit „II.“): ein weiterer Bhairava-Vers (II.49).",
   "en": "10 dhyānas on Bhairava (nos. 254–261, 266, 267): the eight Bhairavas (Asitāṅga, Ruru, Caṇḍa, Krodhana, Unmatta, Kapāla, Bhīṣaṇa, Saṃhāra), Svarṇākarṣaṇa Bhairava and the two-armed Bhairava. Also from the second collection “Dhyāna Ślokas” (numbers marked “II.”): another Bhairava verse (II.49).",
   "fr": "10 dhyānas sur Bhairava (nos 254–261, 266, 267) : les huit Bhairava (Asitāṅga, Ruru, Caṇḍa, Krodhana, Unmatta, Kapāla, Bhīṣaṇa, Saṃhāra), Svarṇākarṣaṇa Bhairava et le Bhairava à deux bras. S’y ajoutent, de la deuxième collection « Dhyāna Ślokas » (numéros précédés de « II. ») : un autre verset de Bhairava (II.49).",
   "es": "10 dhyānas sobre Bhairava (n.º 254–261, 266, 267): los ocho Bhairavas (Asitāṅga, Ruru, Caṇḍa, Krodhana, Unmatta, Kapāla, Bhīṣaṇa, Saṃhāra), Svarṇākarṣaṇa Bhairava y el Bhairava de dos brazos. Además, de la segunda colección «Dhyāna Ślokas» (números con «II.»): otro verso de Bhairava (II.49)."
  },
  [
   [
    "https://en.wikipedia.org/wiki/Ashta_Bhairava",
    "Wikipedia · Ashta Bhairava"
   ]
  ],
  [
   "Bhairava Dhyanam",
   "Ashta Bhairava",
   "Swarna Akarshana Bhairava",
   "பைரவர்",
   "அஷ்ட பைரவர்",
   "ஸ்வர்ணாகர்ஷண பைரவர்",
   "Dhyana Shloka",
   "தியானம்"
  ]
 ],
 [
  [
   [
    "r02_t",
    127,
    138
   ],
   [
    "r03_t",
    127,
    138
   ],
   "devi2_t"
  ],
  [
   "r02_c",
   "r03_c",
   "devi2_c"
  ],
  "dhy_durga",
  "Durgā-Dhyānas",
  {
   "ta": "துர்கையின் 23 தியானங்கள் (எண் 127–149): அக்னி, ஜய, விஷ்ணு, விந்த்யவாஸினி, வன, ருத்ராம்ச, சூலினி, ஷோடசபுஜ துர்கை, சண்டிகை, ரிபுமாரிணி, சாமுண்டேஸ்வரி, சைலபுத்ரி, நவதுர்கை வடிவங்கள் (பிரம்மசாரிணி, சந்திரகண்டை, ஸ்கந்தமாதா, கூஷ்மாண்டா, காத்யாயனி, காலராத்ரி, மகாகௌரி, ஸித்திதாத்ரி), கௌரி, திரிபுரபைரவி, அஷ்டபுஜ மகாகாளி.",
   "de": "23 Dhyānas zu Durgā (Nr. 127–149): Agni-, Jaya-, Viṣṇu-, Vindhyavāsinī-, Vana-, Rudrāṃśa-, Śūlinī- und sechzehnarmige Durgā, Caṇḍikā, Ripumāriṇī, Cāmuṇḍeśvarī, Śailaputrī, Formen der Navadurgā (Brahmacāriṇī, Candraghaṇṭā, Skandamātā, Kūṣmāṇḍā, Kātyāyanī, Kālarātrī, Mahāgaurī, Siddhidāyinī), Gaurī, Tripurabhairavī und die achtarmige Mahākālī.",
   "en": "23 dhyānas on Durgā (nos. 127–149): Agni, Jaya, Viṣṇu, Vindhyavāsinī, Vana, Rudrāṃśa, Śūlinī and sixteen-armed Durgā, Caṇḍikā, Ripumāriṇī, Cāmuṇḍeśvarī, Śailaputrī, forms of the Navadurgā (Brahmacāriṇī, Candraghaṇṭā, Skandamātā, Kūṣmāṇḍā, Kātyāyanī, Kālarātrī, Mahāgaurī, Siddhidāyinī), Gaurī, Tripurabhairavī and the eight-armed Mahākālī.",
   "fr": "23 dhyānas sur Durgā (nos 127–149) : Durgā Agni, Jaya, Viṣṇu, Vindhyavāsinī, Vana, Rudrāṃśa, Śūlinī et à seize bras, Caṇḍikā, Ripumāriṇī, Cāmuṇḍeśvarī, Śailaputrī, formes de la Navadurgā (Brahmacāriṇī, Candraghaṇṭā, Skandamātā, Kūṣmāṇḍā, Kātyāyanī, Kālarātrī, Mahāgaurī, Siddhidāyinī), Gaurī, Tripurabhairavī et Mahākālī à huit bras.",
   "es": "23 dhyānas sobre Durgā (n.º 127–149): Durgā Agni, Jaya, Viṣṇu, Vindhyavāsinī, Vana, Rudrāṃśa, Śūlinī y de dieciséis brazos, Caṇḍikā, Ripumāriṇī, Cāmuṇḍeśvarī, Śailaputrī, formas de la Navadurgā (Brahmacāriṇī, Candraghaṇṭā, Skandamātā, Kūṣmāṇḍā, Kātyāyanī, Kālarātrī, Mahāgaurī, Siddhidāyinī), Gaurī, Tripurabhairavī y la Mahākālī de ocho brazos."
  },
  [
   [
    "https://en.wikipedia.org/wiki/Navadurga",
    "Wikipedia · Navadurga"
   ]
  ],
  [
   "Durga Dhyanam",
   "Navadurga",
   "Kali",
   "துர்கை",
   "நவதுர்கை",
   "காளி",
   "Dhyana Shloka",
   "தியானம்"
  ]
 ],
 [
  [
   [
    "r03_t",
    150,
    160
   ],
   [
    "r04_t",
    150,
    160
   ]
  ],
  [
   "r03_c",
   "r04_c"
  ],
  "dhy_kali",
  "Kālī-Dhyānas",
  {
   "ta": "காளியின் 11 தியானங்கள் (எண் 150–160): மகாகாளி, பதினெட்டுக் கைகளுடைய பத்ரகாளி, ப்ரத்யங்கிரா, ருத்ரகாளி, த்ருஷ்டிகாளி, கங்காளி, தண்டகாளி, தர்சனகாளி, சண்டகாளி, சப்தமாத்ருகா காளி, அஷ்டமாத்ருகா காளி.",
   "de": "11 Dhyānas zu Kālī (Nr. 150–160): Mahākālī, die achtzehnarmige Bhadrakālī, Pratyaṅgirā, Rudra-, Dṛṣṭi-, Kaṅkā-, Daṇḍa-, Darśana- und Caṇḍakālī sowie die Sapta- und Aṣṭamātṛkā-Kālī.",
   "en": "11 dhyānas on Kālī (nos. 150–160): Mahākālī, the eighteen-armed Bhadrakālī, Pratyaṅgirā, Rudra, Dṛṣṭi, Kaṅkā, Daṇḍa, Darśana and Caṇḍa Kālī, and the Sapta- and Aṣṭamātṛkā Kālī.",
   "fr": "11 dhyānas sur Kālī (nos 150–160) : Mahākālī, Bhadrakālī à dix-huit bras, Pratyaṅgirā, Kālī Rudra, Dṛṣṭi, Kaṅkā, Daṇḍa, Darśana et Caṇḍa, ainsi que les Kālī Sapta- et Aṣṭamātṛkā.",
   "es": "11 dhyānas sobre Kālī (n.º 150–160): Mahākālī, la Bhadrakālī de dieciocho brazos, Pratyaṅgirā, Kālī Rudra, Dṛṣṭi, Kaṅkā, Daṇḍa, Darśana y Caṇḍa, y las Kālī Sapta- y Aṣṭamātṛkā."
  },
  [],
  [
   "Kali Dhyanam",
   "Mahakali",
   "Bhadrakali",
   "Pratyangira",
   "காளி",
   "பத்ரகாளி",
   "ப்ரத்யங்கிரா",
   "Dhyana Shloka",
   "தியானம்"
  ]
 ],
 [
  [
   [
    "r04_t",
    161,
    172
   ],
   [
    "r05_t",
    161,
    172
   ]
  ],
  [
   "r04_c",
   "r05_c"
  ],
  "dhy_lakshmi",
  "Lakṣmī-Dhyānas",
  {
   "ta": "லக்ஷ்மியின் 12 தியானங்கள் (எண் 161–172): மகாலக்ஷ்மி, ஆதிலக்ஷ்மி, தனலக்ஷ்மி, தான்யலக்ஷ்மி, வீரலக்ஷ்மி (எட்டு, நான்கு, இரண்டு கைகள்), விஜயலக்ஷ்மி, சந்தானலக்ஷ்மி, கஜலக்ஷ்மி, லிங்கலக்ஷ்மி.",
   "de": "12 Dhyānas zu Lakṣmī (Nr. 161–172): Mahālakṣmī, Ādi-, Dhana-, Dhānya-, Vīra- (mit acht, vier und zwei Armen), Vijaya-, Santāna-, Gaja- und Liṅgalakṣmī.",
   "en": "12 dhyānas on Lakṣmī (nos. 161–172): Mahālakṣmī, Ādi, Dhana, Dhānya, Vīra (with eight, four and two arms), Vijaya, Santāna, Gaja and Liṅga Lakṣmī.",
   "fr": "12 dhyānas sur Lakṣmī (nos 161–172) : Mahālakṣmī, Lakṣmī Ādi, Dhana, Dhānya, Vīra (à huit, quatre et deux bras), Vijaya, Santāna, Gaja et Liṅga.",
   "es": "12 dhyānas sobre Lakṣmī (n.º 161–172): Mahālakṣmī, Lakṣmī Ādi, Dhana, Dhānya, Vīra (de ocho, cuatro y dos brazos), Vijaya, Santāna, Gaja y Liṅga."
  },
  [
   [
    "https://en.wikipedia.org/wiki/Ashtalakshmi",
    "Wikipedia · Ashtalakshmi"
   ]
  ],
  [
   "Lakshmi Dhyanam",
   "Ashtalakshmi",
   "Mahalakshmi",
   "லக்ஷ்மி",
   "அஷ்டலக்ஷ்மி",
   "மகாலக்ஷ்மி",
   "Dhyana Shloka",
   "தியானம்"
  ]
 ],
 [
  [
   "lak2_t",
   [
    "r05_t",
    184,
    206
   ],
   [
    "r06_t",
    184,
    206
   ],
   [
    "r07_t",
    184,
    206
   ],
   [
    "sl1_t",
    37,
    37
   ],
   [
    "sl1_t",
    39,
    39
   ]
  ],
  [
   "lak2_c",
   "r05_c",
   "r06_c",
   "r07_c",
   "sl1_c"
  ],
  "dhy_devi",
  "Devī-Dhyānas",
  {
   "ta": "தேவியின் 34 தியானங்கள் (எண் 173–206): பூதேவி, திரிபுரசுந்தரி, துளசி, சப்தமாதர்கள், தாரிகா சண்டேஸ்வரி, பிராணசக்தி, பீடசக்தி, காயத்ரி, சாவித்ரி, சக்தித்ரயம், சரஸ்வதி, பாலா திரிபுரசுந்தரி, அன்னபூர்ணா, இந்திராக்ஷி, கங்கை, புவனேஸ்வரி, லகுசியாமளா, மனோன்மணி, வாகீஸ்வரி, பாலா, வாருணி, மாரி, சீதளா, சௌபாக்ய வடிவங்கள், கண்ணகி. இரண்டாம் தொகுப்பான „தியான ஸ்லோகங்கள்“ இலிருந்து: சந்திரசேகர தேவி (II.37), சிவகாமசுந்தரி (II.39).",
   "de": "34 Dhyānas zur Devī (Nr. 173–206): Bhūdevī, Tripurasundarī, Tulasī, die Mātṛkās, Dhārikā-Caṇḍeśvarī, Prāṇaśakti, Pīṭhaśakti, Gāyatrī, Sāvitrī, Śaktitraya, Sarasvatī, Bālātripurasundarī, Annapūrṇā, Indrākṣī, Gaṅgā, Bhuvaneśvarī, Laghuśyāmalā, Manonmanī, Vāgīśvarī, Bālā, Vāruṇī, Māri, Śītalā, die Saubhāgya-Formen und Kaṇṇakī. Dazu aus der zweiten Sammlung „Dhyāna Ślokas“ (Nummern mit „II.“): Candraśekhara-Devī (II.37) und Śivakāmasundarī (II.39).",
   "en": "34 dhyānas on the Devī (nos. 173–206): Bhūdevī, Tripurasundarī, Tulasī, the Mātṛkās, Dhārikā Caṇḍeśvarī, Prāṇaśakti, Pīṭhaśakti, Gāyatrī, Sāvitrī, Śaktitraya, Sarasvatī, Bālā Tripurasundarī, Annapūrṇā, Indrākṣī, Gaṅgā, Bhuvaneśvarī, Laghuśyāmalā, Manonmanī, Vāgīśvarī, Bālā, Vāruṇī, Māri, Śītalā, the Saubhāgya forms and Kaṇṇakī. Also from the second collection “Dhyāna Ślokas” (numbers marked “II.”): Candraśekhara Devī (II.37) and Śivakāmasundarī (II.39).",
   "fr": "34 dhyānas sur la Devī (nos 173–206) : Bhūdevī, Tripurasundarī, Tulasī, les Mātṛkā, Dhārikā Caṇḍeśvarī, Prāṇaśakti, Pīṭhaśakti, Gāyatrī, Sāvitrī, Śaktitraya, Sarasvatī, Bālā Tripurasundarī, Annapūrṇā, Indrākṣī, Gaṅgā, Bhuvaneśvarī, Laghuśyāmalā, Manonmanī, Vāgīśvarī, Bālā, Vāruṇī, Māri, Śītalā, les formes Saubhāgya et Kaṇṇakī. S’y ajoutent, de la deuxième collection « Dhyāna Ślokas » (numéros précédés de « II. ») : Candraśekhara Devī (II.37) et Śivakāmasundarī (II.39).",
   "es": "34 dhyānas sobre la Devī (n.º 173–206): Bhūdevī, Tripurasundarī, Tulasī, las Mātṛkās, Dhārikā Caṇḍeśvarī, Prāṇaśakti, Pīṭhaśakti, Gāyatrī, Sāvitrī, Śaktitraya, Sarasvatī, Bālā Tripurasundarī, Annapūrṇā, Indrākṣī, Gaṅgā, Bhuvaneśvarī, Laghuśyāmalā, Manonmanī, Vāgīśvarī, Bālā, Vāruṇī, Māri, Śītalā, las formas Saubhāgya y Kaṇṇakī. Además, de la segunda colección «Dhyāna Ślokas» (números con «II.»): Candraśekhara Devī (II.37) y Śivakāmasundarī (II.39)."
  },
  [
   [
    "https://en.wikipedia.org/wiki/Matrikas",
    "Wikipedia · Matrikas"
   ]
  ],
  [
   "Devi Dhyanam",
   "Matrika",
   "Saptamatrika",
   "Tulasi",
   "தேவி",
   "சப்தமாதர்",
   "துளசி",
   "Dhyana Shloka",
   "தியானம்"
  ]
 ],
 [
  [
   [
    "r08_t",
    212,
    218
   ],
   "r09_t",
   [
    "r10_t",
    228,
    236
   ],
   [
    "r11_t",
    239,
    240
   ],
   [
    "r11_t",
    244,
    245
   ],
   [
    "r12_t",
    248,
    253
   ]
  ],
  [
   "r08_c",
   "r09_c",
   "r10_c",
   "r11_c",
   "r12_c"
  ],
  "dhy_visnu",
  "Viṣṇu-Dhyānas",
  {
   "ta": "விஷ்ணுவின் 35 தியானங்கள் (எண் 212–236, 239, 240, 244, 245, 248–253): சூர்யநாராயணர், கேசவர் முதலிய பன்னிரண்டு நாமங்கள், நரசிம்மர், ராமர் மற்றும் பலராமர், கிருஷ்ணர், புத்தர், சுதர்சனர், வாசுதேவர், சங்கர்ஷணர், புருஷோத்தமர், ஜனார்த்தனர், ஹரி, கல்கி, தன்வந்திரி, லக்ஷ்மீநரசிம்மர், கார்த்தவீர்யர், தத்தாத்ரேயர், ஸ்ரீகரர்; பரிவாரம்: சங்கநிதி, பத்மநிதி, கருடன், விஷ்வக்சேனர்.",
   "de": "35 Dhyānas zu Viṣṇu (Nr. 212–236, 239, 240, 244, 245, 248–253): Sūryanārāyaṇa, die zwölf Namen von Keśava bis Dāmodara, Nṛsiṃha, Rāma mit Balarāma, Kṛṣṇa, Buddha, Sudarśana, Vāsudeva, Saṃkarṣaṇa, Puruṣottama, Janārdana, Hari, Kalki, Dhanvantari, Lakṣmīnarasiṃha, Kārtavīrya, Dattātreya und Śrīkara; dazu Viṣṇus Gefolge: Śaṅkhanidhi, Padmanidhi, Garuḍa und Viṣvaksena.",
   "en": "35 dhyānas on Viṣṇu (nos. 212–236, 239, 240, 244, 245, 248–253): Sūryanārāyaṇa, the twelve names from Keśava to Dāmodara, Nṛsiṃha, Rāma with Balarāma, Kṛṣṇa, Buddha, Sudarśana, Vāsudeva, Saṃkarṣaṇa, Puruṣottama, Janārdana, Hari, Kalki, Dhanvantari, Lakṣmīnarasiṃha, Kārtavīrya, Dattātreya and Śrīkara; and Viṣṇu’s retinue: Śaṅkhanidhi, Padmanidhi, Garuḍa and Viṣvaksena.",
   "fr": "35 dhyānas sur Viṣṇu (nos 212–236, 239, 240, 244, 245, 248–253) : Sūryanārāyaṇa, les douze noms de Keśava à Dāmodara, Nṛsiṃha, Rāma avec Balarāma, Kṛṣṇa, Buddha, Sudarśana, Vāsudeva, Saṃkarṣaṇa, Puruṣottama, Janārdana, Hari, Kalki, Dhanvantari, Lakṣmīnarasiṃha, Kārtavīrya, Dattātreya et Śrīkara ; et l’escorte de Viṣṇu : Śaṅkhanidhi, Padmanidhi, Garuḍa et Viṣvaksena.",
   "es": "35 dhyānas sobre Viṣṇu (n.º 212–236, 239, 240, 244, 245, 248–253): Sūryanārāyaṇa, los doce nombres de Keśava a Dāmodara, Nṛsiṃha, Rāma con Balarāma, Kṛṣṇa, Buddha, Sudarśana, Vāsudeva, Saṃkarṣaṇa, Puruṣottama, Janārdana, Hari, Kalki, Dhanvantari, Lakṣmīnarasiṃha, Kārtavīrya, Dattātreya y Śrīkara; y el séquito de Viṣṇu: Śaṅkhanidhi, Padmanidhi, Garuḍa y Viṣvaksena."
  },
  [
   [
    "https://en.wikipedia.org/wiki/Dashavatara",
    "Wikipedia · Dashavatara"
   ],
   [
    "https://en.wikipedia.org/wiki/Sudarshana_Chakra",
    "Wikipedia · Sudarshana Chakra"
   ],
   [
    "https://en.wikipedia.org/wiki/Vishvaksena",
    "Wikipedia · Vishvaksena"
   ]
  ],
  [
   "Vishnu Dhyanam",
   "Keshava",
   "Narayana",
   "Dashavatara",
   "Sudarshana",
   "விஷ்ணு",
   "நாராயணர்",
   "தசாவதாரம்",
   "சுதர்சனர்",
   "Dhyana Shloka",
   "தியானம்",
   "Dhanvantari",
   "Dattatreya",
   "Garuda",
   "Vishvaksena",
   "தன்வந்திரி",
   "தத்தாத்ரேயர்",
   "கருடன்"
  ]
 ],
 [
  [
   [
    "r11_t",
    241,
    243
   ],
   [
    "r14_t",
    278,
    278
   ]
  ],
  [
   "r11_c",
   "r14_c"
  ],
  "dhy_sasta",
  "Śāstā-Dhyānas",
  {
   "ta": "சாஸ்தாவின் (ஐயனார், ஐயப்பன்) 4 தியானங்கள் (எண் 241–243, 278): ஹரிஹரபுத்திரர், அவர் தேவியர் பூர்ணா, புஷ்கலா, மகாசாஸ்தா.",
   "de": "4 Dhyānas zu Śāstā (Ayyanār, Ayyappan) (Nr. 241–243, 278): Hariharaputra, seine Gefährtinnen Pūrṇā und Puṣkalā sowie Mahāśāstā.",
   "en": "4 dhyānas on Śāstā (Ayyanār, Ayyappan) (nos. 241–243, 278): Hariharaputra, his consorts Pūrṇā and Puṣkalā, and Mahāśāstā.",
   "fr": "4 dhyānas sur Śāstā (Ayyanār, Ayyappan) (nos 241–243, 278) : Hariharaputra, ses compagnes Pūrṇā et Puṣkalā, et Mahāśāstā.",
   "es": "4 dhyānas sobre Śāstā (Ayyanār, Ayyappan) (n.º 241–243, 278): Hariharaputra, sus consortes Pūrṇā y Puṣkalā, y Mahāśāstā."
  },
  [
   [
    "https://en.wikipedia.org/wiki/Ayyanar",
    "Wikipedia · Ayyanar"
   ]
  ],
  [
   "Sastha",
   "Ayyanar",
   "Ayyappan",
   "Hariharaputra",
   "சாஸ்தா",
   "ஐயனார்",
   "ஐயப்பன்",
   "Dhyana Shloka",
   "தியானம்"
  ]
 ],
 [
  [
   [
    "r11_t",
    246,
    247
   ]
  ],
  [
   "r11_c"
  ],
  "dhy_anjaneya",
  "Āñjaneya-Dhyānas",
  {
   "ta": "ஆஞ்சநேயரின் (அனுமன்) 2 தியானங்கள் (எண் 246, 247): ஆஞ்சநேயர், பஞ்சமுக ஆஞ்சநேயர்.",
   "de": "2 Dhyānas zu Āñjaneya (Hanumān) (Nr. 246, 247): Āñjaneya und der fünfgesichtige Pañcamukha-Āñjaneya.",
   "en": "2 dhyānas on Āñjaneya (Hanumān) (nos. 246, 247): Āñjaneya and the five-faced Pañcamukha Āñjaneya.",
   "fr": "2 dhyānas sur Āñjaneya (Hanumān) (nos 246, 247) : Āñjaneya et Pañcamukha Āñjaneya aux cinq visages.",
   "es": "2 dhyānas sobre Āñjaneya (Hanumān) (n.º 246, 247): Āñjaneya y Pañcamukha Āñjaneya, el de cinco rostros."
  },
  [
   [
    "https://sanskritdocuments.org/doc_hanumaana/panchamukha.html",
    "sanskritdocuments.org · Pañcamukha-Hanumat-Kavacam"
   ]
  ],
  [
   "Hanuman",
   "Anjaneya",
   "Panchamukha Hanuman",
   "அனுமன்",
   "ஆஞ்சநேயர்",
   "Dhyana Shloka",
   "தியானம்"
  ]
 ],
 [
  [
   [
    "r10_t",
    237,
    237
   ]
  ],
  [
   "r10_c"
  ],
  "dhy_indra",
  "Indra-Dhyāna",
  {
   "ta": "இந்திரனின் தியானம் (எண் 237).",
   "de": "Dhyāna zu Indra, dem König der Götter (Nr. 237).",
   "en": "Dhyāna on Indra, king of the gods (no. 237).",
   "fr": "Dhyāna sur Indra, roi des dieux (no 237).",
   "es": "Dhyāna sobre Indra, rey de los dioses (n.º 237)."
  },
  [],
  [
   "Indra",
   "இந்திரன்",
   "Dhyana Shloka",
   "தியானம்"
  ]
 ],
 [
  [
   [
    "r11_t",
    238,
    238
   ]
  ],
  [
   "r11_c"
  ],
  "dhy_manmatha",
  "Manmatha-Dhyāna",
  {
   "ta": "மன்மதனின் (காமன்) தியானம் (எண் 238).",
   "de": "Dhyāna zu Manmatha (Kāma), dem Gott der Liebe (Nr. 238).",
   "en": "Dhyāna on Manmatha (Kāma), the god of love (no. 238).",
   "fr": "Dhyāna sur Manmatha (Kāma), dieu de l’amour (no 238).",
   "es": "Dhyāna sobre Manmatha (Kāma), dios del amor (n.º 238)."
  },
  [],
  [
   "Manmatha",
   "Kama",
   "மன்மதன்",
   "காமன்",
   "Dhyana Shloka",
   "தியானம்"
  ]
 ],
 [
  [
   [
    "r14_t",
    272,
    272
   ],
   [
    "r14_t",
    274,
    276
   ]
  ],
  [
   "r14_c"
  ],
  "dhy_agni",
  "Agni-Dhyānas",
  {
   "ta": "அக்னியின் 4 தியானங்கள் (எண் 272, 274–276): பாலாக்னி, யௌவனாக்னி, வ்ருத்தாக்னி, அக்னிக்குரிய ஸ்ருக்-ஸ்ருவம் (யாகக் கரண்டிகள்).",
   "de": "4 Dhyānas zu Agni (Nr. 272, 274–276): Bālāgni, Yauvanāgni und Vṛddhāgni – das Feuer als Kind, Jüngling und Greis – sowie Sruk und Sruva, die Opferlöffel des Feuers.",
   "en": "4 dhyānas on Agni (nos. 272, 274–276): Bālāgni, Yauvanāgni and Vṛddhāgni – fire as child, youth and old man – and sruk and sruva, the sacrificial ladles of the fire.",
   "fr": "4 dhyānas sur Agni (nos 272, 274–276) : Bālāgni, Yauvanāgni et Vṛddhāgni – le feu enfant, jeune homme et vieillard – ainsi que sruk et sruva, les cuillers sacrificielles du feu.",
   "es": "4 dhyānas sobre Agni (n.º 272, 274–276): Bālāgni, Yauvanāgni y Vṛddhāgni – el fuego como niño, joven y anciano – y sruk y sruva, los cucharones del sacrificio del fuego."
  },
  [
   [
    "https://en.wikipedia.org/wiki/Agni",
    "Wikipedia · Agni"
   ]
  ],
  [
   "Agni Dhyanam",
   "Homa",
   "Yajna",
   "அக்னி",
   "ஹோமம்",
   "Dhyana Shloka",
   "தியானம்"
  ]
 ],
 [
  [
   [
    "r14_t",
    273,
    273
   ]
  ],
  [
   "r14_c"
  ],
  "dhy_vastu",
  "Vāstu-Brahmā-Dhyāna",
  {
   "ta": "வாஸ்து பிரம்மாவின் தியானம் (எண் 273).",
   "de": "Dhyāna zu Vāstubrahmā, dem Herrn des Bauplatzes (Nr. 273).",
   "en": "Dhyāna on Vāstubrahmā, lord of the building site (no. 273).",
   "fr": "Dhyāna sur Vāstubrahmā, seigneur du terrain à bâtir (no 273).",
   "es": "Dhyāna sobre Vāstubrahmā, señor del solar (n.º 273)."
  },
  [],
  [
   "Vastu",
   "Vastu Brahma",
   "வாஸ்து",
   "Dhyana Shloka",
   "தியானம்"
  ]
 ]
]


def texts():
    out = []
    for f, cfiles, tid, title, lede, src, tags in TEXTS:
        S = []
        for tf in ([f] if isinstance(f, str) else f):
            # Eintrag: Dateiname oder (Dateiname, von, bis) für einen Nummernbereich daraus
            name, lo, hi = (tf, 0, 10**6) if isinstance(tf, str) else tf
            ii = name.startswith("sl")   # zweite Sammlung „Dhyāna Ślokas“: Nummer „II.n“
            S += [dict(v, ii=ii) for v in _mod(name).S if lo <= v["n"] <= hi]
        S.sort(key=lambda v: (v["ii"], v["n"]))
        C, C2 = {}, {}
        for cf in cfiles:
            cm = _mod(cf)
            if cm: (C2 if cf.startswith("sl") else C).update(cm.C)
        units = [_unit(v, (C2 if v["ii"] else C).get(v["n"], {})) for v in S]
        assert len({u["id"] for u in units}) == len(units), tid
        out.append({"id": tid, "title": title, "unit": "dhy", "grp": "dhy", "lede": lede, "note": NOTE,
                    "src": src, "units": units, "tags": [title, *tags]})
    return out
