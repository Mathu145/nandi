# Śivapūjā Vedamantrāḥ: Übersetzung (t), Erklärung (e), Wörter (w) in ta, de, en, fr, es. Entwurf.
def X(ta, de, en, fr, es): return dict(ta=ta, de=de, en=en, fr=fr, es=es)
def W(*rows): return [(r[0], X(*r[1:])) for r in rows]
C = {}

# ---- 1–10 ----
C[1] = dict(
t=X("கணங்களின் தலைவனே, ஞானிகளில் ஞானியே, ஒப்பற்ற புகழுடையவனே, உன்னை அழைக்கிறோம். மந்திரங்களின் மூத்த அரசனே, பிரம்மணஸ்பதியே, எங்கள் வேண்டுதலைக் கேட்டு உன் அருளுடன் இங்கே எழுந்தருள்வாயாக.",
    "Dich, den Herrn der Scharen, rufen wir an – den Weisen unter den Weisen, den Ruhmreichsten von allen. Ältester König der heiligen Worte, Brahmaṇaspati: Höre uns und nimm mit deiner Hilfe Platz an deinem Sitz.",
    "We call on you, lord of the hosts, the sage among sages, most glorious of all. Eldest king of sacred words, Brahmaṇaspati: hear us and come with your help to sit in your seat.",
    "Nous t'invoquons, seigneur des troupes, sage parmi les sages, le plus glorieux de tous. Roi aîné des paroles sacrées, Brahmaṇaspati : écoute-nous et viens avec ton aide t'asseoir à ta place.",
    "Te invocamos, señor de las huestes, sabio entre los sabios, el más glorioso de todos. Rey mayor de las palabras sagradas, Brahmaṇaspati: escúchanos y ven con tu ayuda a sentarte en tu asiento."),
e=X("ரிக் வேதம் 2.23.1. எந்தப் பூஜையும் கணபதியை அழைப்பதிலிருந்து தொடங்குகிறது; அதனால் இந்தத் தொகுப்பும் இந்த மந்திரத்துடன் தொடங்குகிறது. இங்கே பிரம்மணஸ்பதி எனப்படும் தேவன் பின்னர் கணபதியுடன் ஒன்றாகக் கருதப்பட்டார்.",
    "Ṛgveda 2.23.1. Jede Puja beginnt mit der Anrufung Gaṇapatis, darum steht dieses Mantra auch hier am Anfang. Der hier angerufene Brahmaṇaspati, Herr des heiligen Wortes, wurde später mit Gaṇapati gleichgesetzt.",
    "Ṛgveda 2.23.1. Every puja begins by invoking Gaṇapati, so this mantra opens the collection too. The Brahmaṇaspati addressed here, lord of the sacred word, was later identified with Gaṇapati.",
    "Ṛgveda 2.23.1. Toute puja commence par l'invocation de Gaṇapati ; ce mantra ouvre donc aussi ce recueil. Le Brahmaṇaspati invoqué ici, seigneur de la parole sacrée, fut plus tard identifié à Gaṇapati.",
    "Ṛgveda 2.23.1. Toda puja comienza invocando a Gaṇapati; por eso este mantra abre también la colección. El Brahmaṇaspati invocado aquí, señor de la palabra sagrada, fue identificado más tarde con Gaṇapati."),
w=W(("gaṇānām","கணங்களின்","der Scharen","of the hosts","des troupes","de las huestes"),
    ("gaṇapatim","கணபதியை","den Herrn der Scharen","the lord of hosts","le seigneur des troupes","al señor de las huestes"),
    ("havāmahe","அழைக்கிறோம்","wir rufen an","we invoke","nous invoquons","invocamos"),
    ("kavim kavīnām","ஞானிகளில் ஞானி","Weiser der Weisen","sage of sages","sage des sages","sabio de sabios"),
    ("jyeṣṭharājam","மூத்த அரசன்","ältester König","eldest king","roi aîné","rey mayor"),
    ("sīda sādanam","இருக்கையில் அமர்","setz dich an deinen Sitz","sit in your seat","assieds-toi à ta place","siéntate en tu asiento")))

C[2] = dict(
t=X("யாகத்தின் முன்னிற்கும் புரோகிதனும், யாகத்தின் தேவனும், பருவந்தோறும் வழிபடுபவனும், அழைப்பவனும், செல்வங்களை மிகுதியாக அளிப்பவனுமான அக்னியைப் போற்றுகிறேன்.",
    "Ich preise Agni, den Vorangestellten, den Gott des Opfers, den Priester zur rechten Zeit, den Rufer, der am reichsten Schätze schenkt.",
    "I praise Agni, the one placed in front, the god of the sacrifice, the priest of the right season, the invoker who most richly grants treasures.",
    "Je loue Agni, celui qui est placé devant, le dieu du sacrifice, le prêtre du temps juste, l'invocateur qui accorde le plus de trésors.",
    "Alabo a Agni, el colocado delante, el dios del sacrificio, el sacerdote del tiempo justo, el invocador que más tesoros concede."),
e=X("ரிக் வேதத்தின் முதல் மந்திரம் (1.1.1). பூஜையின் தொடக்கத்தில் நான்கு வேதங்களின் முதல் மந்திரங்கள் ஓதப்படுகின்றன; இது ரிக் வேதத்தைக் குறிக்கிறது. அக்னி தேவர்களுக்கும் மனிதர்களுக்கும் இடையிலான தூதுவன்.",
    "Das erste Mantra des Ṛgveda (1.1.1). Zu Beginn der Puja werden die Anfangsverse der vier Veden rezitiert; dieser steht für den Ṛgveda. Agni ist der Bote zwischen Menschen und Göttern.",
    "The very first mantra of the Ṛgveda (1.1.1). At the start of the puja the opening verses of the four Vedas are recited; this one stands for the Ṛgveda. Agni is the messenger between humans and gods.",
    "Le tout premier mantra du Ṛgveda (1.1.1). Au début de la puja, on récite les premiers versets des quatre Védas ; celui-ci représente le Ṛgveda. Agni est le messager entre les hommes et les dieux.",
    "El primer mantra del Ṛgveda (1.1.1). Al comienzo de la puja se recitan los versos iniciales de los cuatro Vedas; este representa al Ṛgveda. Agni es el mensajero entre los humanos y los dioses."),
w=W(("agnim","அக்னியை","Agni","Agni","Agni","a Agni"),
    ("īḷe","போற்றுகிறேன்","ich preise","I praise","je loue","alabo"),
    ("purohitam","முன்னிற்பவன்","den Vorangestellten","placed in front","placé devant","puesto delante"),
    ("ṛtvijam","பருவந்தோறும் வழிபடுபவன்","Priester der rechten Zeit","priest of the season","prêtre du temps juste","sacerdote del tiempo justo"),
    ("ratnadhātamam","செல்வம் மிகுதியாக அளிப்பவன்","reichster Schatzgeber","richest giver of treasures","plus grand donneur de trésors","el que más tesoros da")))

C[3] = dict(
t=X("உணவுக்காக உன்னை, வலிமைக்காக உன்னை (வெட்டுகிறேன்). நீங்கள் காற்றுகள், அருகில் வரும் காற்றுகள். தேவனான சவிதா உங்களை மிகச் சிறந்த செயலுக்கு அனுப்பட்டும்.",
    "Dich für die Nahrung, dich für die Kraft. Ihr seid die Winde, ihr seid die nahenden Winde. Der Gott Savitṛ führe euch zum vortrefflichsten Werk.",
    "You for food, you for strength. You are the winds, you are the approaching winds. May the god Savitṛ lead you to the finest work.",
    "Toi pour la nourriture, toi pour la force. Vous êtes les vents, vous êtes les vents qui s'approchent. Que le dieu Savitṛ vous conduise à l'œuvre la plus excellente.",
    "A ti para el alimento, a ti para la fuerza. Sois los vientos, sois los vientos que se acercan. Que el dios Savitṛ os lleve a la obra más excelente."),
e=X("கிருஷ்ண யஜுர் வேதம், தைத்திரீய சம்ஹிதை 1.1.1 – யஜுர் வேதத்தின் முதல் மந்திரம். பூஜையின் தொடக்கத்தில் இது யஜுர் வேதத்தைக் குறிக்கிறது. ‘மிகச் சிறந்த செயல்’ என்பது யாகம், இங்கே பூஜை.",
    "Krishna Yajur Veda, Taittirīya Saṃhitā 1.1.1 – das erste Mantra des Yajurveda. Am Anfang der Puja steht es für den Yajurveda. Das „vortrefflichste Werk“ ist das Opfer, hier die Puja selbst.",
    "Krishna Yajur Veda, Taittirīya Saṃhitā 1.1.1 – the first mantra of the Yajurveda. At the start of the puja it stands for the Yajurveda. The “finest work” is the sacrifice, here the puja itself.",
    "Krishna Yajur Veda, Taittirīya Saṃhitā 1.1.1 – le premier mantra du Yajurveda. Au début de la puja, il représente le Yajurveda. « L'œuvre la plus excellente » est le sacrifice, ici la puja elle-même.",
    "Krishna Yajur Veda, Taittirīya Saṃhitā 1.1.1 – el primer mantra del Yajurveda. Al comienzo de la puja representa al Yajurveda. La «obra más excelente» es el sacrificio, aquí la propia puja."),
w=W(("iṣe","உணவுக்காக","für die Nahrung","for food","pour la nourriture","para el alimento"),
    ("ūrje","வலிமைக்காக","für die Kraft","for strength","pour la force","para la fuerza"),
    ("vāyavaḥ","காற்றுகள்","Winde","winds","vents","vientos"),
    ("savitā","சவிதா (தூண்டும் தேவன்)","Savitṛ, der Antreiber","Savitṛ, the impeller","Savitṛ, l'incitateur","Savitṛ, el impulsor"),
    ("śreṣṭhatamāya karmaṇe","மிகச் சிறந்த செயலுக்கு","zum besten Werk","for the finest work","pour l'œuvre la meilleure","para la mejor obra")))

C[4] = dict(
t=X("அக்னியே, போற்றப்பட்டு, உணவு அருந்த வா; காணிக்கைகளை ஏற்க வா. அழைப்பவனாக தர்ப்பைப் புல்லில் அமர்வாயாக.",
    "Agni, komm, gepriesen, zum Mahl, um die Gaben zu empfangen. Setz dich als Rufer auf das Opfergras.",
    "Agni, come, being praised, to the feast, to receive the offerings. Sit down as the invoker on the sacred grass.",
    "Agni, viens, toi qu'on loue, au festin, pour recevoir les offrandes. Assieds-toi comme invocateur sur l'herbe sacrée.",
    "Agni, ven, alabado, al banquete, a recibir las ofrendas. Siéntate como invocador sobre la hierba sagrada."),
e=X("சாம வேதத்தின் முதல் மந்திரம் (ரிக் வேதம் 6.16.10). பூஜையின் தொடக்கத்தில் இது சாம வேதத்தைக் குறிக்கிறது. ‘பர்ஹிஸ்’ என்பது யாகத்தில் தேவர்களுக்காக விரிக்கப்படும் தர்ப்பைப் புல்.",
    "Das erste Mantra des Sāmaveda (auch Ṛgveda 6.16.10). Am Anfang der Puja steht es für den Sāmaveda. „Barhis“ ist das Opfergras, das für die Götter ausgebreitet wird.",
    "The first mantra of the Sāmaveda (also Ṛgveda 6.16.10). At the start of the puja it stands for the Sāmaveda. “Barhis” is the sacred grass spread out as a seat for the gods.",
    "Le premier mantra du Sāmaveda (aussi Ṛgveda 6.16.10). Au début de la puja, il représente le Sāmaveda. Le « barhis » est l'herbe sacrée étendue comme siège pour les dieux.",
    "El primer mantra del Sāmaveda (también Ṛgveda 6.16.10). Al comienzo de la puja representa al Sāmaveda. El «barhis» es la hierba sagrada extendida como asiento para los dioses."),
w=W(("agne","அக்னியே","o Agni","O Agni","ô Agni","oh Agni"),
    ("ā yāhi","வா","komm","come","viens","ven"),
    ("vītaye","உண்பதற்கு","zum Mahl","to the feast","au festin","al banquete"),
    ("havyadātaye","காணிக்கை அளிப்பதற்கு","zum Gabenempfang","for the giving of offerings","pour le don des offrandes","para la entrega de ofrendas"),
    ("barhiṣi","தர்ப்பைப் புல்லில்","auf dem Opfergras","on the sacred grass","sur l'herbe sacrée","sobre la hierba sagrada")))

C[5] = dict(
t=X("தெய்வீக நீர்கள் எங்களுக்கு நன்மையாக இருக்கட்டும்; உதவியாகவும் பருகுவதற்காகவும் இருக்கட்டும். நலமும் பாதுகாப்பும் எங்கள் மீது பொழியட்டும்.",
    "Die göttlichen Wasser seien uns heilsam, zur Hilfe und zum Trinken. Sie mögen Heil und Schutz auf uns strömen lassen.",
    "May the divine waters be kind to us, for help and for drinking. May they flow towards us with blessing and protection.",
    "Que les eaux divines nous soient bienfaisantes, pour l'aide et pour boire. Qu'elles fassent couler sur nous bonheur et protection.",
    "Que las aguas divinas nos sean propicias, para ayudarnos y para beber. Que hagan fluir hacia nosotros bienestar y protección."),
e=X("அதர்வ வேதத்தின் முதல் மந்திரம் (பைப்பலாத சாகை; சௌனக 1.6.1). பூஜையின் தொடக்கத்தில் இது அதர்வ வேதத்தைக் குறிக்கிறது. நீர் பூஜையின் அடிப்படை; அபிஷேகமும் நீரால்தான் தொடங்குகிறது.",
    "Das erste Mantra des Atharvaveda (Paippalāda; Śaunaka 1.6.1). Am Anfang der Puja steht es für den Atharvaveda. Wasser trägt die ganze Puja – auch das Abhiṣeka beginnt mit Wasser.",
    "The first mantra of the Atharvaveda (Paippalāda; Śaunaka 1.6.1). At the start of the puja it stands for the Atharvaveda. Water carries the whole puja – the abhiṣeka also begins with water.",
    "Le premier mantra de l'Atharvaveda (Paippalāda ; Śaunaka 1.6.1). Au début de la puja, il représente l'Atharvaveda. L'eau porte toute la puja – l'abhiṣeka commence aussi par l'eau.",
    "El primer mantra del Atharvaveda (Paippalāda; Śaunaka 1.6.1). Al comienzo de la puja representa al Atharvaveda. El agua sostiene toda la puja; también el abhiṣeka empieza con agua."),
w=W(("śam","நலம்","Heil","well-being","bonheur","bienestar"),
    ("devīḥ āpaḥ","தெய்வீக நீர்கள்","göttliche Wasser","divine waters","eaux divines","aguas divinas"),
    ("abhiṣṭaye","உதவிக்காக","zur Hilfe","for help","pour l'aide","para la ayuda"),
    ("pītaye","பருகுவதற்கு","zum Trinken","for drinking","pour boire","para beber"),
    ("abhi sravantu","பொழியட்டும்","mögen strömen","may they flow","qu'elles coulent","que fluyan")))

C[6] = dict(
t=X("அரசன் வருணன் உன்னை நிலையாக்கட்டும்; தேவன் பிருஹஸ்பதி நிலையாக்கட்டும்; இந்திரனும் அக்னியும் உன் அரசை உறுதியாகத் தாங்கட்டும்.",
    "Fest mache dich König Varuṇa, fest der Gott Bṛhaspati; fest mögen Indra und Agni deine Herrschaft tragen.",
    "May King Varuṇa make you firm, firm the god Bṛhaspati; may Indra and Agni hold your rule firmly.",
    "Que le roi Varuṇa te rende ferme, ferme le dieu Bṛhaspati ; qu'Indra et Agni soutiennent fermement ton règne.",
    "Que el rey Varuṇa te haga firme, firme el dios Bṛhaspati; que Indra y Agni sostengan con firmeza tu reino."),
e=X("ரிக் வேதம் 10.173.5. ‘த்ருவம்’ (நிலையானது) என்ற சொல் மீண்டும் மீண்டும் வருகிறது. பூஜையில் இறைவனை நிலையாக எழுந்தருளச் செய்யவும், வழிபடுபவருக்கு உறுதியை வேண்டவும் இது ஓதப்படுகிறது என்று கருதப்படுகிறது.",
    "Ṛgveda 10.173.5. Das Wort „dhruvam“ (fest, beständig) kehrt immer wieder. In der Puja dient es wohl dazu, die Gegenwart des Gottes zu festigen und um Beständigkeit für den Verehrer zu bitten.",
    "Ṛgveda 10.173.5. The word “dhruvam” (firm, lasting) returns again and again. In the puja it probably serves to make the deity's presence firm and to ask for steadiness for the worshipper.",
    "Ṛgveda 10.173.5. Le mot « dhruvam » (ferme, durable) revient sans cesse. Dans la puja, il sert sans doute à affermir la présence du dieu et à demander la stabilité pour le fidèle.",
    "Ṛgveda 10.173.5. La palabra «dhruvam» (firme, duradero) se repite una y otra vez. En la puja sirve probablemente para afianzar la presencia del dios y pedir firmeza para el devoto."),
w=W(("dhruvam","நிலையாக","fest","firm","ferme","firme"),
    ("rājā varuṇaḥ","அரசன் வருணன்","König Varuṇa","King Varuṇa","le roi Varuṇa","el rey Varuṇa"),
    ("bṛhaspatiḥ","பிருஹஸ்பதி","Bṛhaspati","Bṛhaspati","Bṛhaspati","Bṛhaspati"),
    ("rāṣṭram","அரசு","Herrschaft","rule, realm","règne","reino"),
    ("dhārayatām","தாங்கட்டும்","mögen tragen","may they uphold","qu'ils soutiennent","que sostengan")))

C[7] = dict(
t=X("தேவர்கள் தெய்வீக வாக்கைப் படைத்தனர்; பல வடிவ உயிர்கள் அனைத்தும் அதைப் பேசுகின்றன. இனிமையானவளும், உணவையும் வலிமையையும் கறப்பவளுமான அந்த வாக்கு, பசுவைப் போல, நன்கு போற்றப்பட்டு எங்களிடம் வரட்டும்.",
    "Die Götter erschufen die göttliche Rede; alle Wesen in jeder Gestalt sprechen sie. Sie, die liebliche, die Nahrung und Kraft spendet wie eine milchgebende Kuh, die Rede, komme wohlgepriesen zu uns.",
    "The gods created divine Speech; beings of every form speak her. May she, the delightful one who yields food and strength like a milch cow, Speech, come to us well praised.",
    "Les dieux ont créé la Parole divine ; les êtres de toute forme la parlent. Qu'elle, la charmante, qui donne nourriture et force comme une vache laitière, la Parole, vienne à nous bien louée.",
    "Los dioses crearon la Palabra divina; los seres de toda forma la hablan. Que ella, la deleitosa, que da alimento y fuerza como una vaca lechera, la Palabra, venga a nosotros bien alabada."),
e=X("ரிக் வேதம் 8.100.11. வாக் (சொல்) தேவியாகப் போற்றப்படுகிறாள். வேத மந்திரங்கள் ஓதப்படும் முன் வாக்கின் அருள் வேண்டப்படுகிறது.",
    "Ṛgveda 8.100.11. Die Rede (Vāc) wird als Göttin verehrt. Bevor die Vedamantras erklingen, wird um ihren Segen gebeten.",
    "Ṛgveda 8.100.11. Speech (Vāc) is honoured as a goddess. Before the Vedic mantras are chanted, her blessing is asked for.",
    "Ṛgveda 8.100.11. La Parole (Vāc) est honorée comme une déesse. Avant que les mantras védiques ne soient récités, on demande sa bénédiction.",
    "Ṛgveda 8.100.11. La Palabra (Vāc) es honrada como diosa. Antes de recitar los mantras védicos se pide su bendición."),
w=W(("devīm vācam","தெய்வீக வாக்கை","die göttliche Rede","divine Speech","la Parole divine","la Palabra divina"),
    ("ajanayanta","படைத்தனர்","erschufen","created","créèrent","crearon"),
    ("viśvarūpāḥ paśavaḥ","பல வடிவ உயிர்கள்","Wesen jeder Gestalt","beings of every form","êtres de toute forme","seres de toda forma"),
    ("dhenuḥ","பசு","Milchkuh","milch cow","vache laitière","vaca lechera"),
    ("suṣṭutā","நன்கு போற்றப்பட்டவள்","wohlgepriesen","well praised","bien louée","bien alabada")))

C[8] = dict(
t=X("பழையவர்களும் புதியவர்களும் வேதம் அறிந்தவனைச் சுற்றி நின்று பேசுகின்றனர்; அவர்கள் அனைவரும் உண்மையில் சூரியனையும், இரண்டாவதாக அக்னியையும், மூன்றாவதாக ஹம்ஸத்தையும் போற்றுகின்றனர். எத்தனை தேவர்கள் உள்ளனரோ அனைவரும் வேதம் அறிந்த பிராமணனில் வசிக்கின்றனர். ஆகவே நாள்தோறும் வேதம் அறிந்தவர்களை வணங்க வேண்டும்; இழிவான சொல் பேசக் கூடாது. இவ்வாறு அந்தத் தேவர்களே மகிழ்விக்கப்படுகின்றனர்.",
    "Ob Spätere oder Frühere: Die um den Vedakundigen herum reden, preisen in Wahrheit alle die Sonne, als Zweites Agni und als Drittes den Haṃsa. So viele Götter es gibt, sie alle wohnen im vedakundigen Brāhmaṇa. Darum soll man die Vedakundigen Tag für Tag ehren und nichts Unwürdiges reden. So erfreut man eben diese Götter.",
    "Whether later or earlier ones: those who speak around the knower of the Veda are all really praising the sun, secondly Agni and thirdly the Haṃsa. As many gods as there are, all dwell in the brāhmaṇa who knows the Veda. Therefore one should honour the knowers of the Veda day by day and speak nothing unworthy. In this way these very gods are pleased.",
    "Récents ou anciens : ceux qui parlent autour du connaisseur du Véda louent en vérité tous le soleil, en second Agni et en troisième le Haṃsa. Autant de dieux qu'il y a, tous demeurent dans le brāhmaṇa qui connaît le Véda. C'est pourquoi on doit honorer chaque jour les connaisseurs du Véda et ne rien dire d'indigne. Ainsi l'on réjouit ces mêmes dieux.",
    "Sean posteriores o anteriores: quienes hablan en torno al conocedor del Veda alaban en verdad todos al sol, en segundo lugar a Agni y en tercero al Haṃsa. Cuantos dioses hay, todos moran en el brāhmaṇa que conoce el Veda. Por eso hay que honrar día tras día a los conocedores del Veda y no decir nada indigno. Así se complace a esos mismos dioses."),
e=X("தைத்திரீய ஆரண்யகம் 2.15 (ஸ்வாத்யாய பிராமணம்). வேதம் கற்பவரும் ஓதுபவரும் தேவர்களின் இருப்பிடம் என்று போற்றப்படுகிறது. பூஜையில் வேதம் ஓதுபவர்களுக்கு மரியாதை செலுத்துவது இதனால் விளக்கப்படுகிறது. வரைவு; நூலுடன் ஒப்பிட வேண்டும்.",
    "Taittirīya Āraṇyaka 2.15 (über das Vedastudium). Wer den Veda lernt und rezitiert, gilt als Wohnstätte der Götter. Das begründet, warum man in der Puja die Rezitierenden ehrt. Entwurf; mit dem Buch abgleichen.",
    "Taittirīya Āraṇyaka 2.15 (on Vedic study). One who learns and recites the Veda is seen as the dwelling of the gods. This explains why the reciters are honoured in the puja. Draft; compare with the book.",
    "Taittirīya Āraṇyaka 2.15 (sur l'étude du Véda). Celui qui apprend et récite le Véda est vu comme la demeure des dieux. Cela explique pourquoi on honore les récitants dans la puja. Brouillon ; à comparer avec le livre.",
    "Taittirīya Āraṇyaka 2.15 (sobre el estudio del Veda). Quien aprende y recita el Veda es visto como la morada de los dioses. Esto explica por qué se honra a los recitadores en la puja. Borrador; compáralo con el libro."),
w=W(("vedaṃ vidvāṃsam","வேதம் அறிந்தவனை","den Vedakundigen","the knower of the Veda","le connaisseur du Véda","al conocedor del Veda"),
    ("ādityam","சூரியனை","die Sonne","the sun","le soleil","al sol"),
    ("haṃsam","ஹம்ஸம் (பரமாத்மா)","den Haṃsa (das höchste Selbst)","the Haṃsa (supreme self)","le Haṃsa (le Soi suprême)","el Haṃsa (el Ser supremo)"),
    ("namaskuryāt","வணங்க வேண்டும்","man soll ehren","one should honour","on doit honorer","se debe honrar"),
    ("prīṇāti","மகிழ்விக்கிறான்","erfreut","pleases","réjouit","complace")))

# ---- 11–20 ----
C[19] = dict(
t=X("சத்யோஜாதனை நான் சரணடைகிறேன்; சத்யோஜாதனுக்கு வணக்கம், வணக்கம். பிறவிதோறும் என்னைப் பிறவியில் தள்ளாதே; பிறவியைக் கடந்தவனாக எனக்கு அருள். பிறவிக்கு மூலமானவனுக்கு வணக்கம்.",
    "Zu Sadyojāta nehme ich Zuflucht; Sadyojāta sei Verehrung, Verehrung. Wirf mich nicht von Geburt zu Geburt; führe mich über die Geburt hinaus. Verehrung dem Ursprung allen Werdens.",
    "I take refuge in Sadyojāta; to Sadyojāta be salutation, salutation. Do not cast me from birth to birth; lead me beyond birth. Salutation to the source of all becoming.",
    "Je prends refuge en Sadyojāta ; à Sadyojāta salut, salut. Ne me jette pas de naissance en naissance ; mène-moi au-delà de la naissance. Salut à la source de tout devenir.",
    "Me refugio en Sadyojāta; a Sadyojāta saludo, saludo. No me arrojes de nacimiento en nacimiento; llévame más allá del nacimiento. Saludo al origen de todo devenir."),
e=X("தைத்திரீய ஆரண்யகம் 10.43 (மஹாநாராயண உபநிஷத்). சிவனின் ஐந்து முகங்களைப் போற்றும் பஞ்சப்பிரம்ம மந்திரங்களில் முதலாவது; மேற்கு நோக்கிய முகம், பூமி தத்துவத்துடன் தொடர்புடையது. பூஜையில் லிங்கத்தின் ஐந்து முகங்களுக்கும் இவை ஓதப்படுகின்றன.",
    "Taittirīya Āraṇyaka 10.43 (Mahānārāyaṇa Upaniṣad). Das erste der fünf Pañcabrahma-Mantras an die fünf Gesichter Śivas; Sadyojāta ist das nach Westen gewandte Gesicht, verbunden mit der Erde. In der Puja werden diese fünf Mantras an das Liṅga gerichtet.",
    "Taittirīya Āraṇyaka 10.43 (Mahānārāyaṇa Upaniṣad). The first of the five Pañcabrahma mantras to Śiva's five faces; Sadyojāta is the west-facing face, linked with earth. In the puja these five mantras are addressed to the liṅga.",
    "Taittirīya Āraṇyaka 10.43 (Mahānārāyaṇa Upaniṣad). Le premier des cinq mantras Pañcabrahma adressés aux cinq visages de Śiva ; Sadyojāta est le visage tourné vers l'ouest, lié à la terre. Dans la puja, ces cinq mantras s'adressent au liṅga.",
    "Taittirīya Āraṇyaka 10.43 (Mahānārāyaṇa Upaniṣad). El primero de los cinco mantras Pañcabrahma a los cinco rostros de Śiva; Sadyojāta es el rostro que mira al oeste, ligado a la tierra. En la puja estos cinco mantras se dirigen al liṅga."),
w=W(("sadyojātam","சத்யோஜாதனை","Sadyojāta, den sogleich Geborenen","Sadyojāta, the one born at once","Sadyojāta, le né à l'instant","Sadyojāta, el nacido al instante"),
    ("prapadyāmi","சரணடைகிறேன்","ich nehme Zuflucht","I take refuge","je prends refuge","me refugio"),
    ("bhave bhave","பிறவிதோறும்","in jeder Geburt","in birth after birth","de naissance en naissance","en cada nacimiento"),
    ("atibhave","பிறவிக்கு அப்பால்","über die Geburt hinaus","beyond birth","au-delà de la naissance","más allá del nacimiento"),
    ("bhavodbhavāya","பிறவிக்கு மூலமானவனுக்கு","dem Ursprung des Werdens","to the source of becoming","à la source du devenir","al origen del devenir")))

C[20] = dict(
t=X("வாமதேவனுக்கு வணக்கம்; மூத்தவனுக்கு வணக்கம்; சிறந்தவனுக்கு வணக்கம்; ருத்ரனுக்கு வணக்கம்; காலனுக்கு வணக்கம்; காலத்தைப் பிரிப்பவனுக்கு, வலிமைகளைப் பிரிப்பவனுக்கு, வலிமையானவனுக்கு, வலிமையை அடக்குபவனுக்கு, எல்லா உயிர்களையும் அடக்குபவனுக்கு, மனதை உயர்த்துபவனுக்கு வணக்கம்.",
    "Verehrung Vāmadeva, Verehrung dem Ältesten, Verehrung dem Besten, Verehrung Rudra, Verehrung Kāla, der Zeit; Verehrung dem, der die Teile der Zeit ordnet, der die Kräfte ordnet, dem Starken, dem Bezwinger der Kraft, dem Bändiger aller Wesen, dem, der den Geist emporhebt.",
    "Salutation to Vāmadeva, to the eldest, to the best, to Rudra, to Kāla, Time; salutation to the one who divides time, who divides the powers, to the mighty, to the subduer of might, to the tamer of all beings, to the one who lifts the mind on high.",
    "Salut à Vāmadeva, à l'aîné, au meilleur, à Rudra, à Kāla, le Temps ; salut à celui qui divise le temps, qui divise les forces, au puissant, au dompteur de la force, au maître de tous les êtres, à celui qui élève l'esprit.",
    "Saludo a Vāmadeva, al mayor, al mejor, a Rudra, a Kāla, el Tiempo; saludo al que divide el tiempo, al que divide las fuerzas, al poderoso, al que somete la fuerza, al que doma a todos los seres, al que eleva la mente."),
e=X("தைத்திரீய ஆரண்யகம் 10.44. பஞ்சப்பிரம்மத்தின் இரண்டாவது மந்திரம்; வடக்கு நோக்கிய வாமதேவ முகம், நீர் தத்துவம். ‘மனோன்மனன்’ என்பது மனதைக் கடந்த நிலைக்கு உயர்த்துபவன்.",
    "Taittirīya Āraṇyaka 10.44. Das zweite Pañcabrahma-Mantra; Vāmadeva ist das nach Norden gewandte Gesicht, verbunden mit dem Wasser. „Manonmana“ ist der, der den Geist über sich hinaushebt.",
    "Taittirīya Āraṇyaka 10.44. The second Pañcabrahma mantra; Vāmadeva is the north-facing face, linked with water. “Manonmana” is the one who lifts the mind beyond itself.",
    "Taittirīya Āraṇyaka 10.44. Le deuxième mantra Pañcabrahma ; Vāmadeva est le visage tourné vers le nord, lié à l'eau. « Manonmana » est celui qui élève l'esprit au-delà de lui-même.",
    "Taittirīya Āraṇyaka 10.44. El segundo mantra Pañcabrahma; Vāmadeva es el rostro que mira al norte, ligado al agua. «Manonmana» es quien eleva la mente más allá de sí misma."),
w=W(("vāmadevāya","வாமதேவனுக்கு","Vāmadeva","to Vāmadeva","à Vāmadeva","a Vāmadeva"),
    ("jyeṣṭhāya","மூத்தவனுக்கு","dem Ältesten","to the eldest","à l'aîné","al mayor"),
    ("kālāya","காலனுக்கு","der Zeit","to Time","au Temps","al Tiempo"),
    ("sarvabhūtadamanāya","எல்லா உயிர்களையும் அடக்குபவனுக்கு","dem Bändiger aller Wesen","to the tamer of all beings","au maître de tous les êtres","al que doma a todos los seres"),
    ("manonmanāya","மனதை உயர்த்துபவனுக்கு","dem Erheber des Geistes","to the one who lifts the mind","à celui qui élève l'esprit","al que eleva la mente")))
