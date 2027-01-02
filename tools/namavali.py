"""Nāmāvalis für Nandi, Bibliotheks-Gruppe "nam" (Nāmāvali, direkt nach Dhyānam):
Ṣoḍaśa (16), Aṣṭottaraśata (108) und Sahasra (1000) Namen.

Je Nāmāvali ein Eintrag in TEXTS mit einer Liste von Namen:
(Name im Grundwort, Mantra ohne "oṃ … namaḥ" im Dativ, Übersetzung, Erklärung, Wort für Wort).
Ist nur die Deutung eines Namens offen, steht das in der Erklärung.
"""
from dhyana import _unit

L5 = lambda ta, de, en, fr, es: {"ta": ta, "de": de, "en": en, "fr": fr, "es": es}


def W(word, ta, de, en, fr, es): return [word, L5(ta, de, en, fr, es)]


NAMAH = W("namaḥ", "வணக்கம்", "Verehrung", "homage", "hommage", "reverencia")


def T(ta, de, en, fr, es):
    """Übersetzung: der Name im Satz «Om, Verehrung …»"""
    return L5("ஓம், " + ta + " வணக்கம்.", "Om, Verehrung " + de + ".", "Om, homage to " + en + ".",
              "Om, hommage à " + fr + ".", "Om, reverencia " + es + ".")


# Gaṇeśa, 16 Namen. Wortlaut nach der Vighneśvara-Pūjā der Ausgabe „Puja Vidhanam“ (stotrasamhita, Devanāgarī),
# Reihenfolge und Namen gleich wie „Gaṇapati Ṣoḍaśanāmāvaliḥ“ auf sanskritdocuments.org
# (dort Nr. 11 „bhālacandrāya“). Die Strophe „sumukhaś caikadantaś ca“ hat als Nr. 8 „gaṇādhipaḥ“.
GANESHA16 = [
 ("sumukha", "sumukhāya",
  T("அழகிய முகம் உடையவருக்கு", "dem mit dem schönen Antlitz", "the one with the beautiful face", "celui au beau visage", "al de hermoso rostro"),
  L5("„ஸு“ என்றால் நல்ல, அழகிய; „முக“ என்றால் முகம்.", "«Su» heisst schön, gut, «mukha» heisst Gesicht. Gemeint ist das freundliche, glückverheissende Antlitz.",
     "“Su” means beautiful, good; “mukha” means face. It refers to his kind, auspicious countenance.", "« Su » signifie beau, bon ; « mukha », le visage. Il s’agit de son visage bienveillant et de bon augure.",
     "«Su» significa hermoso, bueno; «mukha», rostro. Se refiere a su semblante amable y auspicioso."),
  [W("su", "அழகிய, நல்ல", "schön, gut", "beautiful, good", "beau, bon", "hermoso, bueno"), W("mukhāya", "முகம் உடையவருக்கு", "dem mit dem Antlitz", "to the one with the face", "à celui au visage", "al de rostro")]),
 ("ekadanta", "ekadantāya",
  T("ஒரே தந்தம் உடையவருக்கு", "dem mit dem einen Stosszahn", "the one with a single tusk", "celui qui n’a qu’une défense", "al de un solo colmillo"),
  L5("„ஏக“ என்றால் ஒன்று, „தந்த“ என்றால் தந்தம். மற்றொரு தந்தம் முறிந்திருக்கிறது; அது எப்படி முறிந்தது என்பதற்குப் பல கதைகள் உள்ளன.", "«Eka» heisst eins, «danta» heisst Zahn. Der andere Stosszahn ist abgebrochen; wie es dazu kam, erzählen mehrere Überlieferungen verschieden.",
     "“Eka” means one, “danta” means tooth or tusk. The other tusk is broken; different stories tell how this happened.", "« Eka » signifie un, « danta » la dent ou la défense. L’autre défense est brisée ; plusieurs récits l’expliquent de façons différentes.",
     "«Eka» significa uno, «danta», diente o colmillo. El otro colmillo está roto; varias historias cuentan de distinto modo cómo ocurrió."),
  [W("eka", "ஒன்று", "ein", "one", "un", "uno"), W("dantāya", "தந்தம் உடையவருக்கு", "dem mit dem Stosszahn", "to the one with the tusk", "à celui à la défense", "al del colmillo")]),
 ("kapila", "kapilāya",
  T("செம்பழுப்பு நிறம் உடையவருக்கு", "dem Rotbraunen", "the tawny one", "celui au teint fauve", "al de color leonado"),
  L5("„கபில“ என்பது செம்பழுப்பு நிறத்தைக் குறிக்கும்; இங்கே கணேசரின் நிறம்.", "«Kapila» bezeichnet eine rotbraune, rötliche Farbe; hier die Farbe Gaṇeśas.",
     "“Kapila” is a tawny, reddish-brown colour; here it describes Gaṇeśa’s complexion.", "« Kapila » désigne une couleur fauve, brun-rouge ; ici, le teint de Gaṇeśa.",
     "«Kapila» es un color leonado, pardo rojizo; aquí describe el color de Gaṇeśa."),
  [W("kapilāya", "செம்பழுப்பு நிறத்தவருக்கு", "dem Rotbraunen", "to the tawny one", "à celui au teint fauve", "al leonado")]),
 ("gajakarṇaka", "gajakarṇakāya",
  T("யானைக் காதுகள் உடையவருக்கு", "dem mit den Ohren eines Elefanten", "the one with the ears of an elephant", "celui aux oreilles d’éléphant", "al de orejas de elefante"),
  L5("„கஜ“ என்றால் யானை, „கர்ண“ என்றால் காது.", "«Gaja» heisst Elefant, «karṇa» heisst Ohr.", "“Gaja” means elephant, “karṇa” means ear.", "« Gaja » signifie éléphant, « karṇa » l’oreille.", "«Gaja» significa elefante, «karṇa», oreja."),
  [W("gaja", "யானை", "Elefant", "elephant", "éléphant", "elefante"), W("karṇakāya", "காதுகள் உடையவருக்கு", "dem mit den Ohren", "to the one with the ears", "à celui aux oreilles", "al de orejas")]),
 ("lambodara", "lambodarāya",
  T("பெரிய தொங்கும் வயிறு உடையவருக்கு", "dem mit dem grossen, herabhängenden Bauch", "the one with the large, hanging belly", "celui au grand ventre tombant", "al de vientre grande y colgante"),
  L5("„லம்ப“ (தொங்கும்) + „உதர“ (வயிறு) சேர்ந்து „லம்போதர“ ஆகிறது.", "«Lamba» (herabhängend) und «udara» (Bauch) verbinden sich zu «lambodara».", "“Lamba” (hanging) and “udara” (belly) join to form “lambodara”.", "« Lamba » (pendant) et « udara » (ventre) s’unissent en « lambodara ».", "«Lamba» (colgante) y «udara» (vientre) se unen en «lambodara»."),
  [W("lambodarāya", "தொங்கும் வயிறு உடையவருக்கு", "dem mit dem herabhängenden Bauch", "to the one with the hanging belly", "à celui au ventre tombant", "al de vientre colgante")]),
 ("vikaṭa", "vikaṭāya",
  T("மிகப் பெரிய, வியப்பூட்டும் உருவம் உடையவருக்கு", "dem Gewaltigen", "the mighty, formidable one", "celui à la stature formidable", "al formidable"),
  L5("„விகட“ என்றால் மிகப் பெரிய, அசாதாரணமான, அச்சமூட்டும் உருவம்.", "«Vikaṭa» heisst riesig, ungewöhnlich, auch furchterregend.", "“Vikaṭa” means huge, extraordinary, also fearsome.", "« Vikaṭa » signifie immense, extraordinaire, et aussi redoutable.", "«Vikaṭa» significa enorme, extraordinario y también temible."),
  [W("vikaṭāya", "மிகப் பெரியவருக்கு", "dem Gewaltigen", "to the formidable one", "à celui qui est formidable", "al formidable")]),
 ("vighnarāja", "vighnarājāya",
  T("தடைகளின் அரசருக்கு", "dem König der Hindernisse", "the king of obstacles", "celui qui règne sur les obstacles", "al rey de los obstáculos"),
  L5("„விக்ந“ என்றால் தடை, „ராஜ“ என்றால் அரசர். தடைகள் அவருடைய ஆட்சியில் உள்ளன; அவரால் அவற்றை நீக்க முடியும்.", "«Vighna» heisst Hindernis, «rāja» heisst König. Die Hindernisse unterstehen ihm, darum kann er sie auch beseitigen.",
     "“Vighna” means obstacle, “rāja” means king. Obstacles are under his rule, so he can also remove them.", "« Vighna » signifie obstacle, « rāja » roi. Les obstacles lui sont soumis ; il peut donc aussi les écarter.", "«Vighna» significa obstáculo, «rāja», rey. Los obstáculos le obedecen, por eso también puede apartarlos."),
  [W("vighna", "தடை", "Hindernis", "obstacle", "obstacle", "obstáculo"), W("rājāya", "அரசருக்கு", "dem König", "to the king", "au roi", "al rey")]),
 ("vināyaka", "vināyakāya",
  T("வழிநடத்துபவரான விநாயகருக்கு", "Vināyaka, dem Führenden", "Vināyaka, the one who leads", "Vināyaka, celui qui guide", "a Vināyaka, el que guía"),
  L5("„விநாயக“ என்பது வழிநடத்துபவர், தடைகளை நீக்குபவர் என்று விளக்கப்படுகிறது. இந்தப் பெயர்களைக் கூறும் ஸ்லோகத்தில் இந்த இடத்தில் „கணாதிப“ (கணங்களின் தலைவர்) என்று உள்ளது.", "«Vināyaka» wird als Führender und als Beseitiger der Hindernisse erklärt. In der Strophe, die diese Namen aufzählt, steht an dieser Stelle «gaṇādhipa», Herr der Gaṇas.",
     "“Vināyaka” is explained as the one who leads and as the remover of obstacles. The stanza listing these names has “gaṇādhipa”, lord of the gaṇas, in this place.", "« Vināyaka » est expliqué comme celui qui guide et qui écarte les obstacles. La strophe qui énumère ces noms porte ici « gaṇādhipa », seigneur des gaṇas.",
     "«Vināyaka» se explica como el que guía y el que aparta los obstáculos. La estrofa que enumera estos nombres tiene aquí «gaṇādhipa», señor de los gaṇas."),
  [W("vināyakāya", "விநாயகருக்கு", "Vināyaka (Dativ)", "to Vināyaka", "à Vināyaka", "a Vināyaka")]),
 ("dhūmaketu", "dhūmaketave",
  T("புகையைக் கொடியாகக் கொண்டவருக்கு", "dem, dessen Banner der Rauch ist", "the one whose banner is smoke", "celui dont la bannière est la fumée", "a aquel cuyo estandarte es el humo"),
  L5("„தூம“ என்றால் புகை, „கேது“ என்றால் கொடி அல்லது அடையாளம். இந்தச் சொல் வால்நட்சத்திரத்தையும் நெருப்பையும் குறிக்கும். சிலர் „புகை நிறத்தவர்“ என்று விளக்குகிறார்கள்.", "«Dhūma» heisst Rauch, «ketu» Banner oder Zeichen. Das Wort bezeichnet auch den Kometen und das Feuer. Manche erklären den Namen als «der Rauchfarbene».",
     "“Dhūma” means smoke, “ketu” banner or sign. The word is also used for a comet and for fire. Some explain the name as “the smoke-coloured one”.", "« Dhūma » signifie fumée, « ketu » bannière ou signe. Le mot désigne aussi la comète et le feu. Certains expliquent ce nom par « celui couleur de fumée ».",
     "«Dhūma» significa humo, «ketu», estandarte o señal. La palabra también designa al cometa y al fuego. Algunos explican el nombre como «el de color de humo»."),
  [W("dhūma", "புகை", "Rauch", "smoke", "fumée", "humo"), W("ketave", "கொடியாகக் கொண்டவருக்கு", "dem mit dem Banner", "to the one with the banner", "à celui à la bannière", "al del estandarte")]),
 ("gaṇādhyakṣa", "gaṇādhyakṣāya",
  T("கணங்களின் தலைவருக்கு", "dem Vorsteher der Gaṇas", "the overseer of the gaṇas", "celui qui préside aux gaṇas", "al que preside a los gaṇas"),
  L5("„கண“ என்பது சிவனின் பரிவாரக் கூட்டங்கள்; „அத்யக்ஷ“ என்றால் தலைவர், மேற்பார்வையாளர்.", "Die «gaṇas» sind die Scharen im Gefolge Śivas; «adhyakṣa» heisst Vorsteher, Aufseher.", "The “gaṇas” are the hosts attending Śiva; “adhyakṣa” means overseer, chief.", "Les « gaṇas » sont les troupes de la suite de Śiva ; « adhyakṣa » signifie celui qui préside, le chef.", "Los «gaṇas» son las huestes del séquito de Śiva; «adhyakṣa» significa el que preside, el jefe."),
  [W("gaṇādhyakṣāya", "கணங்களின் தலைவருக்கு", "dem Vorsteher der Gaṇas", "to the overseer of the gaṇas", "à celui qui préside aux gaṇas", "al que preside a los gaṇas")]),
 ("phālacandra", "phālacandrāya",
  T("நெற்றியில் சந்திரனை அணிந்தவருக்கு", "dem, der den Mond auf der Stirn trägt", "the one who bears the moon on his forehead", "celui qui porte la lune sur le front", "al que lleva la luna en la frente"),
  L5("„பால“ என்றால் நெற்றி, „சந்த்ர“ என்றால் சந்திரன். பாடபேதம்: „பாலசந்த்ராய“ (bhālacandrāya), அதே பொருள்.", "«Phāla» heisst Stirn, «candra» heisst Mond. Andere Fassungen lesen «bhālacandrāya»; die Bedeutung ist dieselbe.", "“Phāla” means forehead, “candra” means moon. Other versions read “bhālacandrāya”, with the same meaning.",
     "« Phāla » signifie front, « candra » lune. D’autres versions lisent « bhālacandrāya », de même sens.", "«Phāla» significa frente, «candra», luna. Otras versiones leen «bhālacandrāya», con el mismo sentido."),
  [W("phāla", "நெற்றி", "Stirn", "forehead", "front", "frente"), W("candrāya", "சந்திரனை அணிந்தவருக்கு", "dem mit dem Mond", "to the one with the moon", "à celui à la lune", "al de la luna")]),
 ("gajānana", "gajānanāya",
  T("யானை முகம் உடையவருக்கு", "dem mit dem Gesicht eines Elefanten", "the elephant-faced one", "celui au visage d’éléphant", "al de rostro de elefante"),
  L5("„கஜ“ (யானை) + „ஆநந“ (முகம்) சேர்ந்து „கஜாநந“ ஆகிறது.", "«Gaja» (Elefant) und «ānana» (Gesicht) verbinden sich zu «gajānana».", "“Gaja” (elephant) and “ānana” (face) join to form “gajānana”.", "« Gaja » (éléphant) et « ānana » (visage) s’unissent en « gajānana ».", "«Gaja» (elefante) y «ānana» (rostro) se unen en «gajānana»."),
  [W("gajānanāya", "யானை முகத்தவருக்கு", "dem Elefantengesichtigen", "to the elephant-faced one", "à celui au visage d’éléphant", "al de rostro de elefante")]),
 ("vakratuṇḍa", "vakratuṇḍāya",
  T("வளைந்த துதிக்கை உடையவருக்கு", "dem mit dem gebogenen Rüssel", "the one with the curved trunk", "celui à la trompe recourbée", "al de trompa curva"),
  L5("„வக்ர“ என்றால் வளைந்த, „துண்ட“ என்றால் வாய்ப்பகுதி, துதிக்கை.", "«Vakra» heisst gebogen, «tuṇḍa» Schnauze oder Rüssel.", "“Vakra” means curved, “tuṇḍa” snout or trunk.", "« Vakra » signifie courbe, « tuṇḍa » museau ou trompe.", "«Vakra» significa curvo, «tuṇḍa», hocico o trompa."),
  [W("vakra", "வளைந்த", "gebogen", "curved", "courbe", "curvo"), W("tuṇḍāya", "துதிக்கை உடையவருக்கு", "dem mit dem Rüssel", "to the one with the trunk", "à celui à la trompe", "al de trompa")]),
 ("śūrpakarṇa", "śūrpakarṇāya",
  T("முறம் போன்ற காதுகள் உடையவருக்கு", "dem mit Ohren, breit wie Worfelkörbe", "the one with ears like winnowing baskets", "celui aux oreilles en forme de van", "al de orejas como aventadores"),
  L5("„சூர்ப“ என்றால் முறம், „கர்ண“ என்றால் காது. முறம் தானியத்தைப் பதரிலிருந்து பிரிக்கப் பயன்படும் தட்டு.", "«Śūrpa» ist der Worfelkorb, mit dem man das Korn von der Spreu trennt; «karṇa» heisst Ohr. Gemeint sind die breiten, flachen Elefantenohren.",
     "“Śūrpa” is the winnowing basket used to separate grain from chaff; “karṇa” means ear. It describes his broad, flat elephant ears.", "« Śūrpa » est le van, la corbeille qui sépare le grain de la balle ; « karṇa » signifie oreille. Il s’agit de ses larges oreilles plates d’éléphant.",
     "«Śūrpa» es el aventador, la cesta que separa el grano de la paja; «karṇa» significa oreja. Describe sus orejas de elefante, anchas y planas."),
  [W("śūrpa", "முறம்", "Worfelkorb", "winnowing basket", "van", "aventador"), W("karṇāya", "காதுகள் உடையவருக்கு", "dem mit den Ohren", "to the one with the ears", "à celui aux oreilles", "al de orejas")]),
 ("heramba", "herambāya",
  T("எளியோரைக் காக்கும் ஹேரம்பருக்கு", "Heramba, dem Beschützer der Schwachen", "Heramba, protector of the weak", "Heramba, protecteur des faibles", "a Heramba, protector de los débiles"),
  L5("பாரம்பரிய விளக்கம்: எளியோரைக் காப்பவர். இந்தப் பெயரின் சொற்பிறப்பு உறுதியாகத் தெரியவில்லை; வேறு விளக்கங்களும் உள்ளன.", "Die Überlieferung erklärt den Namen als «Beschützer der Schwachen». Die sprachliche Herkunft ist nicht sicher geklärt, es gibt auch andere Deutungen.",
     "Tradition explains the name as “protector of the weak”. Its origin is not certain, and there are other interpretations.", "La tradition explique ce nom par « protecteur des faibles ». Son origine n’est pas assurée et d’autres interprétations existent.", "La tradición explica el nombre como «protector de los débiles». Su origen no es seguro y existen otras interpretaciones."),
  [W("herambāya", "ஹேரம்பருக்கு", "Heramba (Dativ)", "to Heramba", "à Heramba", "a Heramba")]),
 ("skandapūrvaja", "skandapūrvajāya",
  T("ஸ்கந்தனின் அண்ணனுக்கு", "dem älteren Bruder Skandas", "the elder brother of Skanda", "celui qui est le frère aîné de Skanda", "al hermano mayor de Skanda"),
  L5("„பூர்வஜ“ என்றால் முன்பு பிறந்தவர், அண்ணன். ஸ்கந்தன் என்பது முருகனின் (சுப்ரமண்யரின்) பெயர்.", "«Pūrvaja» heisst der früher Geborene, also der ältere Bruder. Skanda ist ein Name von Murugan (Subrahmaṇya).", "“Pūrvaja” means born earlier, that is, elder brother. Skanda is a name of Murugan (Subrahmaṇya).",
     "« Pūrvaja » signifie né avant, donc le frère aîné. Skanda est un nom de Murugan (Subrahmaṇya).", "«Pūrvaja» significa nacido antes, es decir, el hermano mayor. Skanda es un nombre de Murugan (Subrahmaṇya)."),
  [W("skanda", "ஸ்கந்தன், முருகன்", "Skanda, Murugan", "Skanda, Murugan", "Skanda, Murugan", "Skanda, Murugan"), W("pūrvajāya", "முன்பு பிறந்தவருக்கு, அண்ணனுக்கு", "dem früher Geborenen", "to the one born earlier", "à celui né avant", "al nacido antes")]),
]
assert len(GANESHA16) == 16

TEXTS = [
 {"id": "nam_ganesha16", "title": "Gaṇeśa Ṣoḍaśanāmāvali", "names": GANESHA16,
  "lede": L5("கணேசரின் 16 திருநாமங்கள் (ஷோடச நாமாவளி), பூஜையில் அர்ச்சனைக்கு ஓதப்படுபவை.",
             "Die 16 Namen Gaṇeśas (ṣoḍaśa = sechzehn), wie sie in der Pūjā bei der Arcanā, der Verehrung mit Blumen, gesprochen werden.",
             "The 16 names of Gaṇeśa (ṣoḍaśa = sixteen) as recited in pūjā during the arcanā, the offering of flowers.",
             "Les 16 noms de Gaṇeśa (ṣoḍaśa = seize), récités dans la pūjā pendant l’arcanā, l’offrande de fleurs.",
             "Los 16 nombres de Gaṇeśa (ṣoḍaśa = dieciséis), recitados en la pūjā durante la arcanā, la ofrenda de flores."),
  "note": L5("பெயர்களும் வரிசையும் இரண்டு பதிப்புகளுடன் ஒப்பிடப்பட்டன. மொழிபெயர்ப்பும் விளக்கமும் வரைவு.",
             "Namen und Reihenfolge sind mit zwei Ausgaben abgeglichen. Übersetzung und Erklärung sind ein Entwurf.",
             "Names and order are compared with two editions. Translation and explanation are a draft.",
             "Les noms et leur ordre sont comparés à deux éditions. Traduction et explication sont un brouillon.",
             "Los nombres y su orden se han cotejado con dos ediciones. Traducción y explicación son un borrador."),
  "src": [["https://github.com/stotrasamhita/puja-vidhanam", "Stotra Samhita · Puja Vidhanam, Vighneśvara-Pūjā (Arcanā)"],
          ["https://sanskritdocuments.org/doc_ganesha/gaNapatiShoDashanAmAvaliH.html", "sanskritdocuments.org · Gaṇapati Ṣoḍaśanāmāvaliḥ"]],
  "tags": ["Ganesha", "Ganapati", "Vinayaka", "Pillaiyar", "கணேசர்", "விநாயகர்", "பிள்ளையார்", "16 names", "16 Namen", "Shodasha Namavali", "ஷோடச நாமாவளி", "Namavali", "நாமாவளி", "Archana", "அர்ச்சனை"]},
]


def texts():
    out = []
    for x in TEXTS:
        units = [_unit({"n": i, "h": h, "lines": ["oṃ " + m + " namaḥ ||"]}, {"t": t, "e": e, "w": w + [NAMAH]})
                 for i, (h, m, t, e, w) in enumerate(x["names"], 1)]
        out.append({"id": x["id"], "title": x["title"], "unit": "nam", "grp": "nam", "lede": x["lede"], "note": x["note"],
                    "src": x["src"], "units": units, "tags": [x["title"], *x["tags"]]})
    return out
