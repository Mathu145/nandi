# Varuṇa Sūktam: Übersetzung (t), Erklärung (e), Wörter (w) in ta, de, en, fr, es. Entwurf.
# Mantra 5 übernimmt Übersetzung und Wörter aus punyaha_content.py (gleicher Vers).
import punyaha_content
def X(ta, de, en, fr, es): return dict(ta=ta, de=de, en=en, fr=fr, es=es)
def W(*rows): return [(r[0], X(*r[1:])) for r in rows]
C = {}

C["v1"] = dict(
t=X("வருணா, மேலுள்ள கயிற்றை எங்களிடமிருந்து மேலே அவிழ்த்துவிடு; கீழுள்ளதைக் கீழே, நடுவிலுள்ளதைத் தளர்த்திவிடு. அப்போது, ஆதித்யனே, உன் நியமத்தில் நாங்கள் குற்றமற்றவர்களாய் அதிதிக்கு (எல்லையற்ற சுதந்திரத்திற்கு) உரியவர்களாவோமாக.",
    "Löse, Varuṇa, die obere Fessel von uns nach oben, die untere nach unten, die mittlere lockere. Dann wollen wir, o Āditya, in deiner Ordnung schuldlos sein und der Aditi (der Ungebundenheit) gehören.",
    "Loosen, Varuṇa, the upper fetter from us upward, the lower one downward, untie the middle one. Then, O Āditya, may we be sinless under your law and belong to Aditi (boundless freedom).",
    "Délie de nous, Varuṇa, le lien supérieur vers le haut, l'inférieur vers le bas, desserre celui du milieu. Alors, ô Āditya, puissions-nous être sans faute dans ta loi et appartenir à Aditi (la liberté sans limite).",
    "Desata de nosotros, Varuṇa, el lazo superior hacia arriba, el inferior hacia abajo, afloja el del medio. Entonces, oh Āditya, seamos sin culpa en tu ley y pertenezcamos a Aditi (la libertad sin límites)."),
e=X("தைத்திரீய சம்ஹிதை 1.5.11 (ரிக் வேதம் 1.24.15). வருணன் ‘பாசம்’ (கயிறு) ஏந்தியவன்: தவறுகள் மனிதனைக் கட்டும் கயிறுகளாகக் கருதப்படுகின்றன. மூன்று கயிறுகளும் அவிழ்ந்தால் மனிதன் ‘அதிதி’க்கு – கட்டற்ற நிலைக்கு – உரியவனாகிறான். அவப்ருத ஸ்நானம், சந்தியாவந்தனம் போன்றவற்றிலும் இந்த மந்திரம் வருகிறது.",
    "Taittirīya Saṃhitā 1.5.11 (vgl. Ṛgveda 1.24.15). Varuṇa trägt die Schlinge (pāśa): Verfehlungen gelten als Fesseln, die den Menschen binden. Sind alle drei gelöst, gehört er »Aditi« – wörtlich der Ungebundenheit. Der Vers kommt auch beim Avabhṛtha-Bad und in anderen Riten vor.",
    "Taittirīya Saṃhitā 1.5.11 (cf. Ṛgveda 1.24.15). Varuṇa holds the noose (pāśa): wrongdoings are seen as fetters that bind a person. Once all three are loosened, one belongs to 'Aditi' – literally the unbound. The verse also occurs at the avabhṛtha bath and in other rites.",
    "Taittirīya Saṃhitā 1.5.11 (cf. Ṛgveda 1.24.15). Varuṇa tient le lien (pāśa) : les fautes sont vues comme des liens qui enchaînent l'homme. Quand les trois sont défaits, on appartient à « Aditi » – littéralement le non-lié. Le verset revient aussi au bain avabhṛtha et dans d'autres rites.",
    "Taittirīya Saṃhitā 1.5.11 (cf. Ṛgveda 1.24.15). Varuṇa sostiene el lazo (pāśa): las faltas se ven como ataduras que sujetan al ser humano. Desatadas las tres, uno pertenece a «Aditi», literalmente lo no atado. El verso aparece también en el baño avabhṛtha y en otros ritos."),
w=W(("उत् उत्तमम्", "மேலுள்ளதை மேலே", "die obere nach oben", "the upper one upward", "le supérieur vers le haut", "el superior hacia arriba"),
    ("वरुण", "வருணா", "o Varuṇa", "O Varuṇa", "ô Varuṇa", "oh Varuṇa"),
    ("पाशम्", "கயிற்றை", "die Fessel", "the fetter", "le lien", "el lazo"),
    ("अस्मत्", "எங்களிடமிருந்து", "von uns", "from us", "de nous", "de nosotros"),
    ("अव अधमम्", "கீழுள்ளதைக் கீழே", "die untere nach unten", "the lower one downward", "l'inférieur vers le bas", "el inferior hacia abajo"),
    ("वि मध्यमम् श्रथाय", "நடுவிலுள்ளதைத் தளர்த்து", "lockere die mittlere", "loosen the middle one", "desserre celui du milieu", "afloja el del medio"),
    ("अथ वयम्", "அப்போது நாங்கள்", "dann wir", "then we", "alors nous", "entonces nosotros"),
    ("आदित्य व्रते तव", "ஆதித்யனே, உன் நியமத்தில்", "o Āditya, in deiner Ordnung", "O Āditya, in your law", "ô Āditya, dans ta loi", "oh Āditya, en tu ley"),
    ("अनागसः", "குற்றமற்றவர்களாய்", "schuldlos", "sinless", "sans faute", "sin culpa"),
    ("अदितये स्याम", "அதிதிக்கு உரியவர்களாவோமாக", "mögen wir Aditi gehören", "may we belong to Aditi", "puissions-nous appartenir à Aditi", "pertenezcamos a Aditi")))

C["v2"] = dict(
t=X("வலிமைமிக்க காளையைப் போன்ற வருணன் வானத்தைத் தாங்கி நிறுத்தினான், இடைவெளியையும் பூமியின் அகலத்தையும் அளந்தான். பேரரசனாக எல்லா உலகங்களிலும் அமர்ந்தான்; இவை அனைத்தும் வருணனின் நியமங்களே.",
    "Der Stier stützte den Himmel und den Luftraum, er maß die Weite der Erde aus. Als Allherrscher ließ er sich in allen Welten nieder – all dies sind Varuṇas Satzungen.",
    "The bull propped up the sky and the mid-space, he measured out the breadth of the earth. As universal ruler he took his seat over all worlds – all these are Varuṇa's ordinances.",
    "Le taureau a soutenu le ciel et l'espace intermédiaire, il a mesuré l'étendue de la terre. Souverain universel, il a pris place sur tous les mondes – tout cela, ce sont les lois de Varuṇa.",
    "El toro sostuvo el cielo y el espacio intermedio, midió la anchura de la tierra. Como soberano universal se asentó sobre todos los mundos: todo esto son las leyes de Varuṇa."),
e=X("தைத்திரீய சம்ஹிதை 1.2.8 (ரிக் வேதம் 8.42.1). வருணன் பிரபஞ்ச ஒழுங்கின் (ருதம், வ்ரதம்) காவலன்: வானம், இடைவெளி, பூமி – எல்லாம் அவன் வகுத்த நியதிப்படி நிலைத்திருக்கின்றன. ‘ரிஷபம்’ (காளை) வலிமையைக் குறிக்கிறது.",
    "Taittirīya Saṃhitā 1.2.8 (vgl. Ṛgveda 8.42.1). Varuṇa ist der Hüter der Weltordnung (ṛta, vrata): Himmel, Luftraum und Erde bestehen nach den Regeln, die er gesetzt hat. »Stier« (ṛṣabha) steht für seine Kraft.",
    "Taittirīya Saṃhitā 1.2.8 (cf. Ṛgveda 8.42.1). Varuṇa is the guardian of cosmic order (ṛta, vrata): sky, mid-space and earth endure by the rules he laid down. 'Bull' (ṛṣabha) stands for his strength.",
    "Taittirīya Saṃhitā 1.2.8 (cf. Ṛgveda 8.42.1). Varuṇa est le gardien de l'ordre cosmique (ṛta, vrata) : ciel, espace intermédiaire et terre subsistent selon les règles qu'il a posées. « Taureau » (ṛṣabha) désigne sa force.",
    "Taittirīya Saṃhitā 1.2.8 (cf. Ṛgveda 8.42.1). Varuṇa es el guardián del orden cósmico (ṛta, vrata): cielo, espacio intermedio y tierra perduran según las reglas que él estableció. «Toro» (ṛṣabha) expresa su fuerza."),
w=W(("अस्तभ्नात् द्याम्", "வானத்தைத் தாங்கினான்", "stützte den Himmel", "propped up the sky", "a soutenu le ciel", "sostuvo el cielo"),
    ("ऋषभः", "காளை (வலியவன்)", "der Stier", "the bull", "le taureau", "el toro"),
    ("अन्तरिक्षम्", "இடைவெளியை", "den Luftraum", "the mid-space", "l'espace intermédiaire", "el espacio intermedio"),
    ("अमिमीत वरिमाणम् पृथिव्याः", "பூமியின் அகலத்தை அளந்தான்", "maß die Weite der Erde", "measured the breadth of the earth", "a mesuré l'étendue de la terre", "midió la anchura de la tierra"),
    ("आसीदत्", "அமர்ந்தான்", "ließ sich nieder", "took his seat", "a pris place", "se asentó"),
    ("विश्वा भुवनानि", "எல்லா உலகங்களிலும்", "über alle Welten", "over all worlds", "sur tous les mondes", "sobre todos los mundos"),
    ("सम्राट्", "பேரரசன்", "der Allherrscher", "universal ruler", "souverain universel", "soberano universal"),
    ("विश्वा इत् तानि", "இவை அனைத்தும்", "all dies", "all these", "tout cela", "todo esto"),
    ("वरुणस्य व्रतानि", "வருணனின் நியமங்கள்", "Varuṇas Satzungen", "Varuṇa's ordinances", "les lois de Varuṇa", "las leyes de Varuṇa")))

C["v3"] = dict(
t=X("வருணா, மனிதர்களாகிய நாங்கள் தேவர்களுக்கு எதிராகச் செய்யும் எந்தத் துரோகமும், அறியாமையால் உன் தர்மத்தை மீறியதும் – அந்தப் பாவத்திற்காக, தேவனே, எங்களைத் துன்புறுத்தாதே. சூதாடிகள் போல் ஏமாற்றியதோ, உண்மையில் செய்ததோ, அறியாமல் செய்ததோ – அவை அனைத்தையும் தளர்ந்த கயிறு போல் அவிழ்த்துவிடு, தேவா; அப்போது, வருணா, நாங்கள் உனக்குப் பிரியமானவர்களாவோமாக.",
    "Was immer wir Menschen, Varuṇa, gegen das göttliche Volk an Kränkung begehen, wenn wir aus Unachtsamkeit deine Gesetze verletzt haben – für diese Schuld, Gott, schädige uns nicht. Was Spieler beim Würfelspiel betrügerisch taten, was wir wirklich getan haben und was wir nicht wissen: all das löse wie Lockeres, o Gott; dann wollen wir dir lieb sein, Varuṇa.",
    "Whatever offence we humans, Varuṇa, commit against the divine folk, if through heedlessness we have broken your laws – for that sin, O god, do not harm us. What gamblers cheated at play, what we truly did, and what we do not know: loosen all that like something slack, O god; then may we be dear to you, Varuṇa.",
    "Quelque offense que nous, humains, Varuṇa, commettions envers le peuple divin, si par inattention nous avons violé tes lois – pour cette faute, ô dieu, ne nous nuis pas. Ce que des joueurs ont triché au jeu, ce que nous avons vraiment fait et ce que nous ignorons : délie tout cela comme une chose lâche, ô dieu ; alors puissions-nous t'être chers, Varuṇa.",
    "Cualquier ofensa que los humanos, Varuṇa, cometamos contra el pueblo divino, si por descuido hemos quebrantado tus leyes, por esa culpa, oh dios, no nos dañes. Lo que tramposos hicieron en el juego, lo que de verdad hicimos y lo que no sabemos: desata todo eso como algo flojo, oh dios; entonces seamos queridos para ti, Varuṇa."),
e=X("தைத்திரீய சம்ஹிதை 3.4.11 (ரிக் வேதம் 7.89.5 மற்றும் 5.85.8). இது பாவ மன்னிப்பு வேண்டும் பிரார்த்தனை: தெரிந்து செய்த தவறு, அறியாமல் செய்த தவறு, ஏமாற்று – எல்லாவற்றையும் வருணன் அவிழ்க்க வேண்டுகிறோம். முடிவில் வருணனின் அன்பைப் பெற விரும்புகிறோம்.",
    "Taittirīya Saṃhitā 3.4.11 (vgl. Ṛgveda 7.89.5 und 5.85.8). Eine Bitte um Vergebung: bewusste und unbewusste Verfehlungen und Betrug soll Varuṇa lösen wie eine lockere Schnur. Am Ende steht der Wunsch, Varuṇa lieb zu sein – nicht nur Strafe abzuwenden.",
    "Taittirīya Saṃhitā 3.4.11 (cf. Ṛgveda 7.89.5 and 5.85.8). A prayer for forgiveness: Varuṇa is asked to undo conscious and unconscious wrongs and deceit like a slack cord. It ends with the wish to be dear to Varuṇa – not merely to avoid punishment.",
    "Taittirīya Saṃhitā 3.4.11 (cf. Ṛgveda 7.89.5 et 5.85.8). Une prière de pardon : on demande à Varuṇa de défaire, comme une corde lâche, les fautes conscientes et inconscientes et la tromperie. Elle s'achève sur le souhait d'être cher à Varuṇa – pas seulement d'éviter la punition.",
    "Taittirīya Saṃhitā 3.4.11 (cf. Ṛgveda 7.89.5 y 5.85.8). Una oración de perdón: se pide a Varuṇa que deshaga, como una cuerda floja, las faltas conscientes e inconscientes y el engaño. Termina con el deseo de ser querido por Varuṇa, no solo de evitar el castigo."),
w=W(("यत् किं च इदम्", "எதுவாயினும் இது", "was immer", "whatever", "quoi que ce soit", "cualquier cosa"),
    ("दैव्ये जने", "தேவ மக்களுக்கு எதிராக", "gegen das göttliche Volk", "against the divine folk", "envers le peuple divin", "contra el pueblo divino"),
    ("अभिद्रोहम्", "துரோகம்", "Kränkung", "offence", "offense", "ofensa"),
    ("मनुष्याः चरामसि", "மனிதர்களாகிய நாங்கள் செய்கிறோம்", "wir Menschen begehen", "we humans commit", "nous, humains, commettons", "los humanos cometemos"),
    ("अचित्ती", "அறியாமையால்", "aus Unachtsamkeit", "through heedlessness", "par inattention", "por descuido"),
    ("तव धर्मा युयोपिम", "உன் தர்மங்களை மீறினோம்", "deine Gesetze verletzten", "broke your laws", "avons violé tes lois", "quebrantamos tus leyes"),
    ("मा नः ... रीरिषः", "எங்களைத் துன்புறுத்தாதே", "schädige uns nicht", "do not harm us", "ne nous nuis pas", "no nos dañes"),
    ("तस्मात् एनसः देव", "அந்தப் பாவத்திற்காக, தேவா", "für diese Schuld, Gott", "for that sin, O god", "pour cette faute, ô dieu", "por esa culpa, oh dios"),
    ("कितवासः", "சூதாடிகள்", "Spieler", "gamblers", "des joueurs", "tramposos"),
    ("रिरिपुः न दीवि", "சூதாட்டத்தில் ஏமாற்றினர்", "betrogen beim Spiel", "cheated at play", "ont triché au jeu", "engañaron en el juego"),
    ("सत्यम् उत यत् न विद्म", "உண்மையில் செய்ததும் அறியாததும்", "wirklich Getanes und was wir nicht wissen", "what we truly did and what we do not know", "ce que nous avons fait vraiment et ce que nous ignorons", "lo que de verdad hicimos y lo que no sabemos"),
    ("सर्वा ता वि ष्य शिथिरा इव", "அவை அனைத்தையும் தளர்ந்ததுபோல் அவிழ்", "löse all das wie Lockeres", "loosen all that like something slack", "délie tout cela comme une chose lâche", "desata todo eso como algo flojo"),
    ("अथ ते स्याम वरुण प्रियासः", "அப்போது, வருணா, உனக்குப் பிரியமானவர்களாவோமாக", "dann wollen wir dir lieb sein, Varuṇa", "then may we be dear to you, Varuṇa", "alors puissions-nous t'être chers, Varuṇa", "entonces seamos queridos para ti, Varuṇa")))

C["v4"] = dict(
t=X("வருணா, உன் கோபத்தை வணக்கங்களாலும் யாகங்களாலும் ஹவிஸ்ஸுகளாலும் தணிக்க வேண்டுகிறோம். ஞானமுள்ள அசுரனே (வலியவனே), அரசனே, எங்களுக்காக இங்கு வசித்து, நாங்கள் செய்த பாவங்களைத் தளர்த்திவிடு.",
    "Deinen Zorn, Varuṇa, bitten wir mit Verneigungen fort, mit Opfern und mit Gaben. Weiser Asura (Mächtiger), König, walte hier für uns und löse die Sünden, die wir begangen haben.",
    "Your anger, Varuṇa, we pray away with salutations, with sacrifices and with offerings. Wise Asura (mighty one), king, abide here for us and loosen the sins we have committed.",
    "Ta colère, Varuṇa, nous l'écartons par nos prières, par des hommages, des sacrifices et des offrandes. Sage Asura (puissant), roi, demeure ici pour nous et défais les péchés que nous avons commis.",
    "Tu ira, Varuṇa, la apartamos con reverencias, sacrificios y ofrendas. Sabio Asura (poderoso), rey, mora aquí por nosotros y desata los pecados que hemos cometido."),
e=X("தைத்திரீய சம்ஹிதை 1.5.11 (ரிக் வேதம் 1.24.14). ‘அசுர’ என்ற சொல் இங்கு பழைய பொருளில் – ‘வல்லமை உடையவன்’ – வருணனைக் குறிக்கிறது. வணக்கம் (நமஸ்), யாகம், ஹவிஸ் மூலம் இறைவனின் கோபத்தைத் தணித்து மன்னிப்பு வேண்டுகிறோம்.",
    "Taittirīya Saṃhitā 1.5.11 (vgl. Ṛgveda 1.24.14). »Asura« hat hier die alte Bedeutung »der Machtvolle« und ist ein Ehrenname Varuṇas. Mit Verneigung (namas), Opfer und Gaben wird um Besänftigung und Vergebung gebeten.",
    "Taittirīya Saṃhitā 1.5.11 (cf. Ṛgveda 1.24.14). 'Asura' here has its old meaning 'the mighty one' and is an honorific of Varuṇa. With salutation (namas), sacrifice and offerings one asks for appeasement and forgiveness.",
    "Taittirīya Saṃhitā 1.5.11 (cf. Ṛgveda 1.24.14). « Asura » a ici son sens ancien de « puissant » et est un titre d'honneur de Varuṇa. Par l'hommage (namas), le sacrifice et les offrandes, on demande apaisement et pardon.",
    "Taittirīya Saṃhitā 1.5.11 (cf. Ṛgveda 1.24.14). «Asura» tiene aquí su sentido antiguo de «el poderoso» y es un título de honor de Varuṇa. Con reverencia (namas), sacrificio y ofrendas se pide apaciguamiento y perdón."),
w=W(("अव ते हेडः", "உன் கோபத்தை விலக்க", "deinen Zorn fort", "your anger away", "ta colère, loin", "tu ira, lejos"),
    ("वरुण", "வருணா", "o Varuṇa", "O Varuṇa", "ô Varuṇa", "oh Varuṇa"),
    ("नमोभिः", "வணக்கங்களால்", "mit Verneigungen", "with salutations", "par des hommages", "con reverencias"),
    ("यज्ञेभिः", "யாகங்களால்", "mit Opfern", "with sacrifices", "par des sacrifices", "con sacrificios"),
    ("ईमहे", "வேண்டுகிறோம்", "bitten wir", "we pray", "nous prions", "pedimos"),
    ("हविर्भिः", "ஹவிஸ்ஸுகளால்", "mit Gaben", "with offerings", "par des offrandes", "con ofrendas"),
    ("क्षयन् अस्मभ्यम्", "எங்களுக்காக வசித்து", "für uns waltend", "abiding for us", "demeurant pour nous", "morando por nosotros"),
    ("असुर प्रचेतः", "ஞானமுள்ள வலியவனே", "weiser Mächtiger", "wise mighty one", "sage puissant", "sabio poderoso"),
    ("राजन्", "அரசனே", "o König", "O king", "ô roi", "oh rey"),
    ("एनांसि शिश्रथः कृतानि", "செய்த பாவங்களைத் தளர்த்து", "löse die begangenen Sünden", "loosen the sins committed", "défais les péchés commis", "desata los pecados cometidos")))

_p = punyaha_content.C["v2"]
C["v5"] = dict(
t={l: _p["t"][l] + {"ta": " ஓம் சாந்தி, சாந்தி, சாந்தி.", "de": " Om, Friede, Friede, Friede.", "en": " Om, peace, peace, peace.",
                     "fr": " Om, paix, paix, paix.", "es": " Om, paz, paz, paz."}[l] for l in _p["t"]},
e=X("தைத்திரீய சம்ஹிதை 2.1.11 (ரிக் வேதம் 1.24.11). வேதச் சொல்லுடன் வருணனை அணுகி, நீண்ட ஆயுளை வேண்டுகிறோம். இதே மந்திரத்தால் புண்யாஹவாசனத்தில் கலசத்தில் வருணன் ஆவாஹனம் செய்யப்படுகிறான். சாந்தி மந்திரத்துடன் சூக்தம் நிறைவடைகிறது.",
    "Taittirīya Saṃhitā 2.1.11 (vgl. Ṛgveda 1.24.11). Mit heiligem Wort tritt man vor Varuṇa und bittet um ungeschmälertes Leben. Mit demselben Vers wird Varuṇa beim Puṇyāhavācanam in den Wassertopf (kalaśa) eingeladen. Das Sūktam schliesst mit dem Friedensruf.",
    "Taittirīya Saṃhitā 2.1.11 (cf. Ṛgveda 1.24.11). With sacred word one approaches Varuṇa and asks for undiminished life. With the same verse Varuṇa is invited into the water pot (kalaśa) at the Puṇyāhavācanam. The sūktam closes with the call for peace.",
    "Taittirīya Saṃhitā 2.1.11 (cf. Ṛgveda 1.24.11). Par la parole sacrée on s'approche de Varuṇa et on demande une vie non diminuée. Avec ce même verset, Varuṇa est invité dans le pot d'eau (kalaśa) lors du Puṇyāhavācanam. Le sūkta se termine par l'appel à la paix.",
    "Taittirīya Saṃhitā 2.1.11 (cf. Ṛgveda 1.24.11). Con la palabra sagrada uno se acerca a Varuṇa y pide una vida no disminuida. Con este mismo verso se invita a Varuṇa a la vasija de agua (kalaśa) en el Puṇyāhavācanam. El sūkta termina con la invocación de paz."),
w=list(_p["w"]) + W(("ॐ शान्तिः शान्तिः शान्तिः", "ஓம் சாந்தி சாந்தி சாந்தி", "Om, Friede, Friede, Friede", "Om, peace, peace, peace", "Om, paix, paix, paix", "Om, paz, paz, paz")))
