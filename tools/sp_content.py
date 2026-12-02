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

# ---- 21–30 ----
C[21] = dict(
t=X("அகோரமானவர்களுக்கும், கோரமானவர்களுக்கும், கோரத்திலும் கோரமானவர்களுக்கும் – சர்வா, உன் எல்லா வடிவங்களுக்கும், எல்லா இடங்களிலும் உள்ள ருத்ர வடிவங்களுக்கும் வணக்கம்.",
    "Den Nicht-Schrecklichen, den Schrecklichen und den Allerschrecklichsten – dir, Śarva, in all deinen Gestalten, überall, Verehrung sei deinen Rudra-Formen.",
    "To the non-terrifying, to the terrifying and to the most terrifying – to you, Śarva, in all your forms everywhere, salutation be to your Rudra forms.",
    "Aux non-terribles, aux terribles et aux plus terribles – à toi, Śarva, dans toutes tes formes, partout, salut à tes formes de Rudra.",
    "A los no terribles, a los terribles y a los más terribles – a ti, Śarva, en todas tus formas, en todas partes, saludo a tus formas de Rudra."),
e=X("தைத்திரீய ஆரண்யகம் 10.45. பஞ்சப்பிரம்மத்தின் மூன்றாவது; தெற்கு நோக்கிய அகோர முகம், அக்னி தத்துவம். சிவனின் அமைதியான மற்றும் பயங்கரமான வடிவங்கள் அனைத்தும் ஒரே இறைவனே என்று சொல்கிறது.",
    "Taittirīya Āraṇyaka 10.45. Das dritte Pañcabrahma-Mantra; Aghora ist das nach Süden gewandte Gesicht, verbunden mit dem Feuer. Es sagt: Milde und furchterregende Formen Śivas sind alle der eine Gott.",
    "Taittirīya Āraṇyaka 10.45. The third Pañcabrahma mantra; Aghora is the south-facing face, linked with fire. It says that Śiva's gentle and fearsome forms are all the one God.",
    "Taittirīya Āraṇyaka 10.45. Le troisième mantra Pañcabrahma ; Aghora est le visage tourné vers le sud, lié au feu. Il dit que les formes douces et terribles de Śiva sont toutes le même Dieu.",
    "Taittirīya Āraṇyaka 10.45. El tercer mantra Pañcabrahma; Aghora es el rostro que mira al sur, ligado al fuego. Dice que las formas suaves y terribles de Śiva son todas el mismo Dios."),
w=W(("aghorebhyaḥ","அகோரமானவர்களுக்கு","den Nicht-Schrecklichen","to the non-terrifying","aux non-terribles","a los no terribles"),
    ("ghoraghoratarebhyaḥ","மிகக் கோரமானவர்களுக்கு","den Allerschrecklichsten","to the most terrifying","aux plus terribles","a los más terribles"),
    ("śarva","சர்வா","Śarva (Name Śivas)","Śarva (name of Śiva)","Śarva (nom de Śiva)","Śarva (nombre de Śiva)"),
    ("rudrarūpebhyaḥ","ருத்ர வடிவங்களுக்கு","den Rudra-Formen","to the Rudra forms","aux formes de Rudra","a las formas de Rudra")))

C[22] = dict(
t=X("அந்தப் பரம புருஷனை அறிவோமாக; மகாதேவனைத் தியானிப்போமாக. அந்த ருத்ரன் எங்களைத் தூண்டட்டும்.",
    "Jenen höchsten Puruṣa wollen wir erkennen, über Mahādeva wollen wir meditieren. Möge Rudra uns erleuchten.",
    "May we know that supreme Puruṣa, may we meditate on Mahādeva. May Rudra inspire us.",
    "Puissions-nous connaître ce Puruṣa suprême, méditer sur Mahādeva. Que Rudra nous inspire.",
    "Que conozcamos a ese Puruṣa supremo, que meditemos en Mahādeva. Que Rudra nos inspire."),
e=X("தைத்திரீய ஆரண்யகம் 10.46 – ருத்ர காயத்ரி. பஞ்சப்பிரம்மத்தின் நான்காவது; கிழக்கு நோக்கிய தத்புருஷ முகம், காற்று தத்துவம். காயத்ரி மந்திரத்தின் அமைப்பில் உள்ளது.",
    "Taittirīya Āraṇyaka 10.46 – die Rudra-Gāyatrī. Das vierte Pañcabrahma-Mantra; Tatpuruṣa ist das nach Osten gewandte Gesicht, verbunden mit der Luft. Es folgt dem Muster der Gāyatrī.",
    "Taittirīya Āraṇyaka 10.46 – the Rudra Gāyatrī. The fourth Pañcabrahma mantra; Tatpuruṣa is the east-facing face, linked with air. It follows the pattern of the Gāyatrī.",
    "Taittirīya Āraṇyaka 10.46 – la Rudra Gāyatrī. Le quatrième mantra Pañcabrahma ; Tatpuruṣa est le visage tourné vers l'est, lié à l'air. Il suit le modèle de la Gāyatrī.",
    "Taittirīya Āraṇyaka 10.46 – la Rudra Gāyatrī. El cuarto mantra Pañcabrahma; Tatpuruṣa es el rostro que mira al este, ligado al aire. Sigue el modelo de la Gāyatrī."),
w=W(("tatpuruṣāya","அந்தப் புருஷனுக்கு","jenem Puruṣa","to that Puruṣa","à ce Puruṣa","a ese Puruṣa"),
    ("vidmahe","அறிவோமாக","wir wollen erkennen","may we know","puissions-nous connaître","que conozcamos"),
    ("dhīmahi","தியானிப்போமாக","wir meditieren","may we meditate","méditons","meditemos"),
    ("pracodayāt","தூண்டட்டும்","möge erleuchten","may he inspire","qu'il inspire","que inspire")))

C[23] = dict(
t=X("எல்லா அறிவுகளுக்கும் ஈசானன், எல்லா உயிர்களுக்கும் ஈஸ்வரன், வேதத்தின் அதிபதி, பிரம்மாவின் அதிபதி – அந்தப் பிரம்மம், சிவன், எனக்கு அருள்புரிவானாக. ஓம் சதாசிவா.",
    "Herr aller Wissenschaften, Gebieter aller Wesen, Oberhaupt des Veda, Oberhaupt Brahmās – das Brahman, Śiva, sei mir gnädig. Om, Sadāśiva.",
    "Lord of all knowledge, ruler of all beings, overlord of the Veda, overlord of Brahmā – may Brahman, Śiva, be gracious to me. Om, Sadāśiva.",
    "Seigneur de tous les savoirs, souverain de tous les êtres, maître du Véda, maître de Brahmā – que le Brahman, Śiva, me soit propice. Om, Sadāśiva.",
    "Señor de todos los saberes, soberano de todos los seres, señor del Veda, señor de Brahmā – que el Brahman, Śiva, me sea propicio. Om, Sadāśiva."),
e=X("தைத்திரீய ஆரண்யகம் 10.47. பஞ்சப்பிரம்மத்தின் ஐந்தாவது; மேல்நோக்கிய ஈசான முகம், ஆகாச தத்துவம். ஐந்து முகங்களில் மிக உயர்ந்தது.",
    "Taittirīya Āraṇyaka 10.47. Das fünfte Pañcabrahma-Mantra; Īśāna ist das nach oben gewandte Gesicht, verbunden mit dem Raum (Ākāśa). Es ist das höchste der fünf Gesichter.",
    "Taittirīya Āraṇyaka 10.47. The fifth Pañcabrahma mantra; Īśāna is the upward-facing face, linked with space (ākāśa). It is the highest of the five faces.",
    "Taittirīya Āraṇyaka 10.47. Le cinquième mantra Pañcabrahma ; Īśāna est le visage tourné vers le haut, lié à l'espace (ākāśa). C'est le plus élevé des cinq visages.",
    "Taittirīya Āraṇyaka 10.47. El quinto mantra Pañcabrahma; Īśāna es el rostro que mira hacia arriba, ligado al espacio (ākāśa). Es el más alto de los cinco rostros."),
w=W(("īśānaḥ","ஈசானன்","Herr","lord","seigneur","señor"),
    ("sarvavidyānām","எல்லா அறிவுகளுக்கும்","aller Wissenschaften","of all knowledge","de tous les savoirs","de todos los saberes"),
    ("brahmādhipatiḥ","வேதத்தின் அதிபதி","Oberhaupt des Veda","overlord of the Veda","maître du Véda","señor del Veda"),
    ("śivo me astu","எனக்கு மங்களமாகட்டும்","sei mir gnädig","be gracious to me","me soit propice","me sea propicio")))

C[24] = dict(
t=X("செல்வம் அருள்பவர்களும் தேவர்களின் இதயமானவர்களுமான உங்களுக்கு வணக்கம். பாவத்தை அழிப்பவர்களுக்கு வணக்கம்; வேண்டியதைத் தேடித் தருபவர்களுக்கு வணக்கம்; பாவத்தை வெளியேற்றுபவர்களுக்கு வணக்கம்; எங்கும் நிறைந்தவர்களுக்கு வணக்கம்.",
    "Verehrung euch, den Schenkenden, den Herzen der Götter. Verehrung den Vernichtern der Sünde, Verehrung denen, die das Erwünschte herbeisuchen, Verehrung den Austreibern des Bösen, Verehrung den Allgegenwärtigen.",
    "Salutation to you, the givers, the hearts of the gods. Salutation to the destroyers of sin, to those who seek out what is wished for, to those who drive out evil, to the all-pervading ones.",
    "Salut à vous, les donateurs, les cœurs des dieux. Salut aux destructeurs du péché, à ceux qui cherchent ce qui est souhaité, à ceux qui chassent le mal, aux omniprésents.",
    "Saludo a vosotros, los dadores, los corazones de los dioses. Saludo a los destructores del pecado, a los que buscan lo deseado, a los que expulsan el mal, a los omnipresentes."),
e=X("தைத்திரீய சம்ஹிதை 4.5.9 – ஸ்ரீ ருத்ரம் (நமகம்), ஒன்பதாம் அனுவாகத்தின் முடிவு. ருத்ரனின் கருணையான வடிவங்களுக்கு வணக்கம் சொல்கிறது. சொற்களின் பொருள் பாரம்பரிய விளக்கவுரைகளைப் பின்பற்றுகிறது.",
    "Taittirīya Saṃhitā 4.5.9 – aus dem Śrī Rudram (Namakam), Ende des 9. Anuvāka. Es grüsst die gütigen Formen Rudras. Die Wortbedeutungen folgen den traditionellen Kommentaren.",
    "Taittirīya Saṃhitā 4.5.9 – from the Śrī Rudram (Namakam), end of the 9th anuvāka. It salutes Rudra's benevolent forms. The word meanings follow the traditional commentaries.",
    "Taittirīya Saṃhitā 4.5.9 – du Śrī Rudram (Namakam), fin du 9ᵉ anuvāka. Il salue les formes bienveillantes de Rudra. Le sens des mots suit les commentaires traditionnels.",
    "Taittirīya Saṃhitā 4.5.9 – del Śrī Rudram (Namakam), final del 9.º anuvāka. Saluda las formas benévolas de Rudra. El sentido de las palabras sigue los comentarios tradicionales."),
w=W(("kirikebhyaḥ","அருள்பவர்களுக்கு","den Schenkenden","to the givers","aux donateurs","a los dadores"),
    ("devānāṃ hṛdayebhyaḥ","தேவர்களின் இதயங்களுக்கு","den Herzen der Götter","to the hearts of the gods","aux cœurs des dieux","a los corazones de los dioses"),
    ("vikṣīṇakebhyaḥ","அழிப்பவர்களுக்கு","den Vernichtern","to the destroyers","aux destructeurs","a los destructores"),
    ("āmīvatkebhyaḥ","எங்கும் நிறைந்தவர்களுக்கு","den Allgegenwärtigen","to the all-pervading","aux omniprésents","a los omnipresentes")))

C[25] = dict(
t=X("பூமியில் உள்ள எண்ணற்ற ஆயிரக்கணக்கான ருத்ரர்கள் – அவர்களுடைய வில்களை ஆயிரம் யோசனை தொலைவுக்கு அப்பால் நாண் தளர்த்தி வைக்கிறோம்.",
    "Die unzähligen Tausende von Rudras auf der Erde – ihre Bogen entspannen wir in tausend Yojanas Entfernung.",
    "The countless thousands of Rudras upon the earth – their bows we unstring a thousand yojanas away.",
    "Les milliers innombrables de Rudras sur la terre – nous détendons leurs arcs à mille yojanas d'ici.",
    "Los miles incontables de Rudras sobre la tierra: destensamos sus arcos a mil yojanas de distancia."),
e=X("ஸ்ரீ ருத்ரம், தைத்திரீய சம்ஹிதை 4.5.11. ருத்ரனின் சக்திகள் எண்ணற்றவை; அவை எங்களைத் துன்புறுத்தாமல் தொலைவில் இருக்க வேண்டும் என்ற வேண்டுதல். ஒரு யோசனை சுமார் பத்து கிலோமீட்டர்.",
    "Śrī Rudram, Taittirīya Saṃhitā 4.5.11. Rudras Kräfte sind unzählbar; die Bitte ist, dass sie fern bleiben und niemandem schaden. Ein Yojana sind etwa zehn Kilometer.",
    "Śrī Rudram, Taittirīya Saṃhitā 4.5.11. Rudra's powers are countless; the prayer asks that they stay far away and harm no one. A yojana is roughly ten kilometres.",
    "Śrī Rudram, Taittirīya Saṃhitā 4.5.11. Les forces de Rudra sont innombrables ; on demande qu'elles restent au loin et ne blessent personne. Un yojana fait environ dix kilomètres.",
    "Śrī Rudram, Taittirīya Saṃhitā 4.5.11. Las fuerzas de Rudra son incontables; se pide que permanezcan lejos y no dañen a nadie. Un yojana son unos diez kilómetros."),
w=W(("asaṅkhyātā","எண்ணற்ற","unzählbar","countless","innombrables","incontables"),
    ("sahasrāṇi","ஆயிரக்கணக்கான","Tausende","thousands","milliers","miles"),
    ("adhi bhūmyām","பூமியில்","auf der Erde","on the earth","sur la terre","sobre la tierra"),
    ("dhanvāni tanmasi","வில்களை நாண் தளர்த்துகிறோம்","wir entspannen die Bogen","we unstring the bows","nous détendons les arcs","destensamos los arcos")))

C[26] = dict(
t=X("ருத்ரா, உன்னுடைய மங்களமான, பயமற்ற, புண்ணியத்தை வெளிப்படுத்தும் வடிவம் எதுவோ – மலையில் வசிப்பவனே, அந்த மிக அமைதியான வடிவத்துடன் எங்களைப் பார்த்தருள்வாயாக.",
    "Rudra, deine gütige, nicht schreckliche Gestalt, die nur Gutes offenbart – mit dieser friedvollsten Gestalt, Bergbewohner, blicke auf uns.",
    "Rudra, your auspicious form, not terrifying, revealing only goodness – with that most peaceful form, dweller of the mountain, look upon us.",
    "Rudra, ta forme propice, non terrible, qui ne révèle que le bien – avec cette forme très paisible, toi qui habites la montagne, regarde-nous.",
    "Rudra, tu forma propicia, no terrible, que solo revela el bien – con esa forma tan apacible, morador de la montaña, míranos."),
e=X("ஸ்ரீ ருத்ரம் 1, தைத்திரீய சம்ஹிதை 4.5.1. ருத்ரனின் அமைதியான ‘சிவ’ வடிவத்தை வேண்டுகிறது; ‘சிவன்’ என்ற பெயரின் வேர் இங்கேயே தெரிகிறது.",
    "Śrī Rudram 1, Taittirīya Saṃhitā 4.5.1. Es bittet um Rudras friedvolle, „śiva“ (gütige) Gestalt – hier sieht man die Wurzel des Namens Śiva.",
    "Śrī Rudram 1, Taittirīya Saṃhitā 4.5.1. It asks for Rudra's peaceful, “śiva” (auspicious) form – here you can see the root of the name Śiva.",
    "Śrī Rudram 1, Taittirīya Saṃhitā 4.5.1. Il demande la forme paisible, « śiva » (propice), de Rudra – on voit ici la racine du nom Śiva.",
    "Śrī Rudram 1, Taittirīya Saṃhitā 4.5.1. Pide la forma apacible, «śiva» (propicia), de Rudra; aquí se ve la raíz del nombre Śiva."),
w=W(("śivā tanūḥ","மங்கள வடிவம்","gütige Gestalt","auspicious form","forme propice","forma propicia"),
    ("aghorā","பயமற்ற","nicht schrecklich","not terrifying","non terrible","no terrible"),
    ("śantamayā","மிக அமைதியான","friedvollste","most peaceful","très paisible","muy apacible"),
    ("giriśanta","மலையில் வசிப்பவனே","Bergbewohner","mountain-dweller","habitant de la montagne","morador de la montaña"),
    ("abhicākaśīhi","பார்த்தருள்","blicke auf uns","look upon us","regarde-nous","míranos")))

C[27] = dict(
t=X("முதன்மையான தெய்வீக மருத்துவனான அவன் எங்களுக்காகப் பேசட்டும்; எல்லாப் பாம்புகளையும் எல்லாத் தீய சக்திகளையும் அழிக்கட்டும்.",
    "Er, der erste göttliche Arzt, trete für uns ein; er vernichte alle Schlangen und alle bösen Geister.",
    "May he, the first divine physician, speak up for us; may he crush all serpents and all evil spirits.",
    "Que lui, le premier médecin divin, parle en notre faveur ; qu'il écrase tous les serpents et tous les esprits malfaisants.",
    "Que él, el primer médico divino, hable en nuestro favor; que aplaste a todas las serpientes y a todos los espíritus malignos."),
e=X("ஸ்ரீ ருத்ரம் 1, தைத்திரீய சம்ஹிதை 4.5.1. ருத்ரன் ‘பிஷக்’ – குணப்படுத்துபவன் என்று போற்றப்படுகிறான்; நோயையும் அச்சத்தையும் நீக்குபவன்.",
    "Śrī Rudram 1, Taittirīya Saṃhitā 4.5.1. Rudra wird als „bhiṣak“, als Heiler, gepriesen – er nimmt Krankheit und Angst.",
    "Śrī Rudram 1, Taittirīya Saṃhitā 4.5.1. Rudra is praised as “bhiṣak”, the healer – he removes sickness and fear.",
    "Śrī Rudram 1, Taittirīya Saṃhitā 4.5.1. Rudra est loué comme « bhiṣak », le guérisseur – il ôte la maladie et la peur.",
    "Śrī Rudram 1, Taittirīya Saṃhitā 4.5.1. Rudra es alabado como «bhiṣak», el sanador: quita la enfermedad y el miedo."),
w=W(("adhivaktā","பரிந்து பேசுபவன்","Fürsprecher","advocate","avocat","abogado"),
    ("prathamaḥ","முதன்மையான","der erste","the first","le premier","el primero"),
    ("daivyo bhiṣak","தெய்வீக மருத்துவன்","göttlicher Arzt","divine physician","médecin divin","médico divino"),
    ("jambhayan","அழித்து","zermalmend","crushing","écrasant","aplastando")))

C[28] = dict(
t=X("நறுமணமுடையவனும் வளத்தைப் பெருக்குபவனுமான முக்கண்ணனை வழிபடுகிறோம். வெள்ளரிப் பழம் கொடியிலிருந்து விடுபடுவது போல, மரணத்திலிருந்து என்னை விடுவி; அமிர்தத்திலிருந்து அல்ல.",
    "Wir verehren den Dreiäugigen, den Duftenden, der Gedeihen mehrt. Wie die Gurke vom Stängel möge ich vom Tod befreit werden – nicht aber von der Unsterblichkeit.",
    "We worship the three-eyed one, the fragrant, who increases nourishment. Like a cucumber from its stem, may I be freed from death – but not from immortality.",
    "Nous adorons celui aux trois yeux, le parfumé, qui accroît la prospérité. Comme le concombre de sa tige, que je sois délivré de la mort – mais non de l'immortalité.",
    "Adoramos al de tres ojos, el fragante, que aumenta la prosperidad. Como el pepino de su tallo, que yo sea liberado de la muerte, pero no de la inmortalidad."),
e=X("ரிக் வேதம் 7.59.12; தைத்திரீய சம்ஹிதை 1.8.6 – மகா ம்ருத்யுஞ்ஜய மந்திரம். பழுத்த பழம் தானாகக் கொடியிலிருந்து விழுவது போல, இயல்பாக, அச்சமின்றி விடுதலை வேண்டப்படுகிறது.",
    "Ṛgveda 7.59.12; Taittirīya Saṃhitā 1.8.6 – das Mahāmṛtyuñjaya-Mantra. Wie eine reife Frucht sich von selbst löst, wird um eine natürliche, angstfreie Befreiung gebeten.",
    "Ṛgveda 7.59.12; Taittirīya Saṃhitā 1.8.6 – the Mahāmṛtyuñjaya mantra. Just as a ripe fruit falls away by itself, it asks for a natural, fearless liberation.",
    "Ṛgveda 7.59.12 ; Taittirīya Saṃhitā 1.8.6 – le mantra Mahāmṛtyuñjaya. Comme un fruit mûr se détache tout seul, on demande une libération naturelle, sans peur.",
    "Ṛgveda 7.59.12; Taittirīya Saṃhitā 1.8.6 – el mantra Mahāmṛtyuñjaya. Como una fruta madura se desprende sola, se pide una liberación natural y sin miedo."),
w=W(("tryambakam","முக்கண்ணனை","den Dreiäugigen","the three-eyed one","celui aux trois yeux","al de tres ojos"),
    ("sugandhim","நறுமணமுடையவனை","den Duftenden","the fragrant","le parfumé","al fragante"),
    ("puṣṭivardhanam","வளம் பெருக்குபவனை","der Gedeihen mehrt","who increases nourishment","qui accroît la prospérité","que aumenta la prosperidad"),
    ("urvārukam iva","வெள்ளரிப் பழம் போல","wie eine Gurke","like a cucumber","comme un concombre","como un pepino"),
    ("mṛtyor mukṣīya","மரணத்திலிருந்து விடுபடுவேனாக","möge ich vom Tod befreit werden","may I be freed from death","que je sois délivré de la mort","que sea liberado de la muerte")))

C[29] = dict(
t=X("உன் வில்லின் இரு முனைகளிலிருந்தும் நாணை விடுவி. பகவானே, உன் கையிலுள்ள அம்புகளை தூர எறிந்துவிடு.",
    "Löse die Sehne von beiden Enden deines Bogens. Und die Pfeile in deiner Hand, Erhabener, wirf sie weit fort.",
    "Release the string from both ends of your bow. And the arrows in your hand, O Lord, cast them far away.",
    "Libère la corde des deux extrémités de ton arc. Et les flèches dans ta main, ô Seigneur, jette-les au loin.",
    "Suelta la cuerda de ambos extremos de tu arco. Y las flechas de tu mano, oh Señor, arrójalas lejos."),
e=X("ஸ்ரீ ருத்ரம் 1, தைத்திரீய சம்ஹிதை 4.5.1. ருத்ரன் தன் ஆயுதங்களைக் கீழே வைத்து அமைதியான வடிவில் வர வேண்டும் என்ற வேண்டுதல்.",
    "Śrī Rudram 1, Taittirīya Saṃhitā 4.5.1. Die Bitte, dass Rudra seine Waffen ablegt und in friedlicher Gestalt kommt.",
    "Śrī Rudram 1, Taittirīya Saṃhitā 4.5.1. A prayer that Rudra lays down his weapons and comes in peaceful form.",
    "Śrī Rudram 1, Taittirīya Saṃhitā 4.5.1. La prière que Rudra dépose ses armes et vienne sous une forme paisible.",
    "Śrī Rudram 1, Taittirīya Saṃhitā 4.5.1. La súplica de que Rudra deje sus armas y venga en forma apacible."),
w=W(("pramuñca","விடுவி","löse","release","libère","suelta"),
    ("dhanvanaḥ","வில்லின்","des Bogens","of the bow","de l'arc","del arco"),
    ("jyām","நாணை","die Sehne","the string","la corde","la cuerda"),
    ("iṣavaḥ","அம்புகள்","die Pfeile","the arrows","les flèches","las flechas"),
    ("parā vapa","தூர எறி","wirf fort","cast away","jette au loin","arroja lejos")))

C[30] = dict(
t=X("அக்னியே, நீயே ருத்ரன், வானத்தின் பெரும் அசுரன் (வலிமை மிக்கவன்); மருத்துகளின் படையை நீ ஆள்கிறாய். செந்நிறக் காற்றுகளுடன் நீ செல்கிறாய்; நீயே பூஷன், உன்னை வணங்குபவனைக் காக்கிறாய். வேள்வியின் அரசனும், அழைப்பவனும், உண்மையாக வழிபடுபவனும், வானம் பூமி இரண்டிலும் இருப்பவனும், பொன் வடிவினனுமான ருத்ர அக்னியை, இடி இடிக்கும் முன்பே, உங்கள் பாதுகாப்புக்காக அழையுங்கள்.",
    "Du, Agni, bist Rudra, der gewaltige Herr des Himmels; du gebietest über die Schar der Maruts. Mit rötlichen Winden fährst du, segensreich; als Pūṣan schützt du den, der dich verehrt. Den König des Opfers, Rudra, den Rufer, der wahrhaft zwischen Himmel und Erde opfert, Agni von goldener Gestalt – ruft ihn zum Schutz, ehe der Donner unversehens kommt.",
    "You, Agni, are Rudra, mighty lord of heaven; you rule the host of the Maruts. You travel with ruddy winds, bringing blessing; as Pūṣan you protect the one who worships you. The king of the sacrifice, Rudra, the invoker who truly offers between heaven and earth, Agni of golden form – call him for protection before the thunder strikes unawares.",
    "Toi, Agni, tu es Rudra, puissant seigneur du ciel ; tu commandes la troupe des Maruts. Tu voyages avec les vents rougeoyants, porteur de bien ; comme Pūṣan tu protèges celui qui t'honore. Le roi du sacrifice, Rudra, l'invocateur qui offre en vérité entre ciel et terre, Agni à la forme d'or – appelez-le pour vous protéger avant que le tonnerre ne frappe à l'improviste.",
    "Tú, Agni, eres Rudra, poderoso señor del cielo; gobiernas la hueste de los Maruts. Viajas con vientos rojizos, trayendo bien; como Pūṣan proteges a quien te honra. Al rey del sacrificio, Rudra, el invocador que ofrece en verdad entre cielo y tierra, Agni de forma dorada: llamadlo para protegeros antes de que el trueno golpee de improviso."),
e=X("ரிக் வேதம் 2.1.6 மற்றும் தைத்திரீய சம்ஹிதை 1.3.14. அக்னியும் ருத்ரனும் ஒன்றே என்று இங்கு சொல்லப்படுகிறது. வரைவு; ஸ்வரங்களை நூலுடன் ஒப்பிட வேண்டும்.",
    "Ṛgveda 2.1.6 und Taittirīya Saṃhitā 1.3.14. Hier wird Agni mit Rudra gleichgesetzt. Entwurf; die Svaras bitte mit dem Buch vergleichen.",
    "Ṛgveda 2.1.6 and Taittirīya Saṃhitā 1.3.14. Here Agni is identified with Rudra. Draft; please compare the svaras with the book.",
    "Ṛgveda 2.1.6 et Taittirīya Saṃhitā 1.3.14. Agni y est identifié à Rudra. Brouillon ; comparez les svaras avec le livre.",
    "Ṛgveda 2.1.6 y Taittirīya Saṃhitā 1.3.14. Aquí Agni se identifica con Rudra. Borrador; compara los svaras con el libro."),
w=W(("tvam agne rudraḥ","அக்னியே நீ ருத்ரன்","du, Agni, bist Rudra","you, Agni, are Rudra","toi, Agni, tu es Rudra","tú, Agni, eres Rudra"),
    ("śardho mārutam","மருத்துகளின் படை","Schar der Maruts","host of the Maruts","troupe des Maruts","hueste de los Maruts"),
    ("hotāram","அழைப்பவனை","den Rufer","the invoker","l'invocateur","al invocador"),
    ("hiraṇyarūpam","பொன் வடிவினனை","von goldener Gestalt","of golden form","à la forme d'or","de forma dorada"),
    ("avase","பாதுகாப்புக்காக","zum Schutz","for protection","pour la protection","para protección")))

# ---- 31–40 ----
C[31] = dict(
t=X("சோமா, எல்லாத் திசைகளிலிருந்தும் உனக்கு வலிமை வந்து சேரட்டும்; நீ பெருகுவாயாக. வலிமை கூடும் இடத்தில் நீ இருப்பாயாக.",
    "Schwill an, Soma; von allen Seiten ströme dir Manneskraft zu. Sei da, wo Kraft sich sammelt.",
    "Swell, O Soma; may vigour come to you from every side. Be present where strength is gathered.",
    "Grandis, ô Soma ; que la vigueur te vienne de tous côtés. Sois présent là où la force se rassemble.",
    "Crece, oh Soma; que el vigor te llegue de todas partes. Está presente donde se reúne la fuerza."),
e=X("ரிக் வேதம் 1.91.16; தைத்திரீய சம்ஹிதை. ‘ஆப்யாயஸ்வ’ (பெருகு) என்ற சொல்லால் இது பால் அபிஷேகத்துக்கு ஓதப்படுகிறது – பஞ்சாமிர்த அபிஷேகத்தின் முதல் பொருள்.",
    "Ṛgveda 1.91.16; Taittirīya Saṃhitā. Wegen des Wortes „āpyāyasva“ (schwill an) wird es beim Abhiṣeka mit Milch rezitiert – der ersten Gabe des Pañcāmṛta.",
    "Ṛgveda 1.91.16; Taittirīya Saṃhitā. Because of the word “āpyāyasva” (swell), it is chanted for the abhiṣeka with milk – the first of the pañcāmṛta offerings.",
    "Ṛgveda 1.91.16 ; Taittirīya Saṃhitā. À cause du mot « āpyāyasva » (grandis), on le récite pour l'abhiṣeka au lait – la première offrande du pañcāmṛta.",
    "Ṛgveda 1.91.16; Taittirīya Saṃhitā. Por la palabra «āpyāyasva» (crece) se recita en el abhiṣeka con leche, la primera ofrenda del pañcāmṛta."),
w=W(("āpyāyasva","பெருகுவாயாக","schwill an","swell","grandis","crece"),
    ("sam etu","வந்து சேரட்டும்","ströme zu","may it come together","qu'elle afflue","que llegue"),
    ("viśvataḥ","எல்லாத் திசைகளிலிருந்தும்","von allen Seiten","from every side","de tous côtés","de todas partes"),
    ("vṛṣṇiyam","வலிமை","Manneskraft","vigour","vigueur","vigor"),
    ("vājasya saṅgathe","வலிமை கூடுமிடத்தில்","wo Kraft sich sammelt","where strength gathers","où la force se rassemble","donde se reúne la fuerza")))

C[32] = dict(
t=X("வெற்றி பெறும் விரைவான குதிரையான ததிக்ராவனைப் போற்றினேன். அவன் எங்கள் வாயை நறுமணமாக்கட்டும்; எங்கள் ஆயுளை நீட்டட்டும்.",
    "Ich habe Dadhikrāvan gepriesen, das siegreiche, schnelle Ross. Er mache unseren Mund duftend und verlängere unser Leben.",
    "I have praised Dadhikrāvan, the victorious, swift steed. May he make our mouths fragrant and lengthen our lives.",
    "J'ai loué Dadhikrāvan, le coursier rapide et victorieux. Qu'il rende nos bouches parfumées et prolonge nos vies.",
    "He alabado a Dadhikrāvan, el corcel veloz y victorioso. Que perfume nuestras bocas y alargue nuestras vidas."),
e=X("ரிக் வேதம் 4.39.6. ‘ததி’ (தயிர்) என்ற சொல் ஒலியால், தயிர் அபிஷேகத்துக்கு இது ஓதப்படுகிறது – பஞ்சாமிர்தத்தின் இரண்டாவது.",
    "Ṛgveda 4.39.6. Wegen des Anklangs an „dadhi“ (Joghurt) wird es beim Abhiṣeka mit Joghurt rezitiert – der zweiten Gabe des Pañcāmṛta.",
    "Ṛgveda 4.39.6. Because it echoes “dadhi” (curd), it is chanted for the abhiṣeka with curd – the second pañcāmṛta offering.",
    "Ṛgveda 4.39.6. Parce qu'il évoque « dadhi » (yaourt), on le récite pour l'abhiṣeka au yaourt – la deuxième offrande du pañcāmṛta.",
    "Ṛgveda 4.39.6. Porque evoca «dadhi» (cuajada), se recita en el abhiṣeka con cuajada, la segunda ofrenda del pañcāmṛta."),
w=W(("dadhikrāvṇaḥ","ததிக்ராவனை","Dadhikrāvan","Dadhikrāvan","Dadhikrāvan","Dadhikrāvan"),
    ("akāriṣam","போற்றினேன்","ich habe gepriesen","I have praised","j'ai loué","he alabado"),
    ("jiṣṇoḥ aśvasya","வெற்றி பெறும் குதிரையின்","des siegreichen Rosses","of the victorious steed","du coursier victorieux","del corcel victorioso"),
    ("surabhi mukhā","நறுமண வாய்","duftender Mund","fragrant mouth","bouche parfumée","boca fragante"),
    ("āyūṃṣi tāriṣat","ஆயுளை நீட்டட்டும்","verlängere das Leben","may he lengthen life","qu'il prolonge la vie","que alargue la vida")))

C[33] = dict(
t=X("நீ பிரகாசம், நீ ஒளி, நீ தேஜஸ். தேவனான சவிதா குறையற்ற வடிகட்டியாலும், வசுவான சூரியனின் கதிர்களாலும் உன்னைத் தூய்மைப்படுத்தட்டும்.",
    "Du bist das Leuchtende, du bist Licht, du bist Glanz. Der Gott Savitṛ läutere dich mit lückenlosem Sieb, mit den Strahlen der guten Sonne.",
    "You are the bright, you are light, you are radiance. May the god Savitṛ purify you with a flawless strainer, with the rays of the good sun.",
    "Tu es l'éclatant, tu es lumière, tu es splendeur. Que le dieu Savitṛ te purifie avec un filtre sans défaut, avec les rayons du bon soleil.",
    "Eres lo brillante, eres luz, eres esplendor. Que el dios Savitṛ te purifique con un colador sin falla, con los rayos del buen sol."),
e=X("தைத்திரீய சம்ஹிதை 1.1.10. யாகத்தில் நெய்யைத் தூய்மைப்படுத்தும் மந்திரம்; பூஜையில் நெய் அபிஷேகத்துக்கு – பஞ்சாமிர்தத்தின் மூன்றாவது.",
    "Taittirīya Saṃhitā 1.1.10. Ursprünglich das Mantra zur Läuterung des Ghee im Opfer; in der Puja beim Abhiṣeka mit Ghee – der dritten Gabe des Pañcāmṛta.",
    "Taittirīya Saṃhitā 1.1.10. Originally the mantra for purifying ghee in the sacrifice; in the puja it is used for the abhiṣeka with ghee – the third pañcāmṛta offering.",
    "Taittirīya Saṃhitā 1.1.10. À l'origine le mantra pour purifier le ghee dans le sacrifice ; dans la puja, pour l'abhiṣeka au ghee – la troisième offrande du pañcāmṛta.",
    "Taittirīya Saṃhitā 1.1.10. Originalmente el mantra para purificar el ghee en el sacrificio; en la puja, para el abhiṣeka con ghee, la tercera ofrenda del pañcāmṛta."),
w=W(("śukram asi","நீ பிரகாசம்","du bist das Leuchtende","you are the bright","tu es l'éclatant","eres lo brillante"),
    ("jyotir asi","நீ ஒளி","du bist Licht","you are light","tu es lumière","eres luz"),
    ("utpunātu","தூய்மைப்படுத்தட்டும்","läutere","may he purify","qu'il purifie","que purifique"),
    ("acchidreṇa pavitreṇa","குறையற்ற வடிகட்டியால்","mit lückenlosem Sieb","with a flawless strainer","avec un filtre sans défaut","con un colador sin falla"),
    ("raśmibhiḥ","கதிர்களால்","mit Strahlen","with rays","avec les rayons","con los rayos")))

C[34] = dict(
t=X("நறுமணத்தின் வாசலும், யாராலும் வெல்ல முடியாதவளும், என்றும் நிறைவானவளும், செழிப்பு மிக்கவளும், எல்லா உயிர்களுக்கும் தலைவியுமான ஸ்ரீதேவியை இங்கே அழைக்கிறேன்.",
    "Sie, deren Tor der Duft ist, die Unbezwingbare, stets Genährte, Reiche, die Herrin aller Wesen – Śrī rufe ich hierher.",
    "She whose door is fragrance, the invincible, ever nourished, abundant, ruler of all beings – Śrī I invite here.",
    "Elle dont la porte est le parfum, l'invincible, toujours nourrie, abondante, souveraine de tous les êtres – Śrī, je l'invite ici.",
    "Ella cuya puerta es la fragancia, la invencible, siempre nutrida, abundante, soberana de todos los seres: a Śrī invito aquí."),
e=X("ஸ்ரீ சூக்தம் 9 (ரிக் வேத கிலம்). ‘கந்த’ (நறுமணம்) என்ற சொல்லால் பூஜையில் சந்தனம் சமர்ப்பிக்கும்போது ஓதப்படுகிறது.",
    "Śrī Sūkta 9 (Ṛgveda-Khila). Wegen des Wortes „gandha“ (Duft) wird es in der Puja beim Darbringen von Sandelpaste rezitiert.",
    "Śrī Sūkta 9 (Ṛgveda Khila). Because of the word “gandha” (fragrance), it is chanted in the puja when sandal paste is offered.",
    "Śrī Sūkta 9 (Khila du Ṛgveda). À cause du mot « gandha » (parfum), on le récite dans la puja lors de l'offrande de pâte de santal.",
    "Śrī Sūkta 9 (Khila del Ṛgveda). Por la palabra «gandha» (fragancia) se recita en la puja al ofrecer pasta de sándalo."),
w=W(("gandhadvārām","நறுமணத்தின் வாசல்","deren Tor der Duft ist","whose door is fragrance","dont la porte est le parfum","cuya puerta es la fragancia"),
    ("durādharṣām","வெல்ல முடியாதவள்","die Unbezwingbare","invincible","invincible","invencible"),
    ("karīṣiṇīm","செழிப்பு மிக்கவள்","die Reiche","abundant","abondante","abundante"),
    ("īśvarīm","தலைவி","Herrin","ruler","souveraine","soberana"),
    ("upahvaye","அழைக்கிறேன்","ich rufe herbei","I invite","j'invite","invito")))

C[35] = dict(
t=X("வருணா, என் அழைப்பைக் கேள்; இன்று எனக்கு அருள். உன் பாதுகாப்பை வேண்டி உன்னை அழைக்கிறேன். மந்திரத்தால் வணங்கி அதையே உன்னிடம் வேண்டுகிறேன்; வழிபடுபவன் காணிக்கைகளால் அதையே வேண்டுகிறான். பரந்த புகழுடையவனே, கோபமின்றி இங்கே எங்களைக் கவனி; எங்கள் ஆயுளைப் பறிக்காதே.",
    "Höre, Varuṇa, diesen meinen Ruf und sei heute gnädig; Schutz suchend rufe ich dich. Darum bitte ich dich, mit heiligem Wort dich preisend; darum bittet der Opfernde mit seinen Gaben. Ohne Zorn achte hier auf uns, Weitgerühmter; raube uns nicht das Leben.",
    "Hear this call of mine, Varuṇa, and be gracious today; seeking protection I call on you. This I ask of you, praising you with sacred word; this the worshipper asks with his offerings. Without anger, take heed of us here, far-famed one; do not take away our life.",
    "Écoute mon appel, Varuṇa, et sois clément aujourd'hui ; cherchant ta protection, je t'invoque. Voilà ce que je te demande en te louant par la parole sacrée ; voilà ce que demande le fidèle par ses offrandes. Sans colère, prête-nous attention ici, toi au vaste renom ; ne nous ôte pas la vie.",
    "Escucha esta llamada mía, Varuṇa, y sé propicio hoy; buscando protección te invoco. Esto te pido, alabándote con la palabra sagrada; esto pide el devoto con sus ofrendas. Sin ira, atiéndenos aquí, oh de vasta fama; no nos quites la vida."),
e=X("ரிக் வேதம் 1.25.19 மற்றும் 1.24.11; தைத்திரீய சம்ஹிதை 2.1.11. நீரின் தேவனான வருணனை அழைக்கும் மந்திரம்; பூஜையில் கலசத்தில் வருணனை அழைக்கவும் நீர் அபிஷேகத்துக்கும் பயன்படுகிறது என்று கருதப்படுகிறது.",
    "Ṛgveda 1.25.19 und 1.24.11; Taittirīya Saṃhitā 2.1.11. Anrufung Varuṇas, des Herrn der Wasser; in der Puja wohl für die Anrufung im Wassergefäss (Kalaśa) und beim Wasser-Abhiṣeka.",
    "Ṛgveda 1.25.19 and 1.24.11; Taittirīya Saṃhitā 2.1.11. An invocation of Varuṇa, lord of the waters; in the puja probably used to invoke him in the water vessel (kalaśa) and for the water abhiṣeka.",
    "Ṛgveda 1.25.19 et 1.24.11 ; Taittirīya Saṃhitā 2.1.11. Invocation de Varuṇa, seigneur des eaux ; dans la puja, sans doute pour l'invoquer dans le vase d'eau (kalaśa) et pour l'abhiṣeka à l'eau.",
    "Ṛgveda 1.25.19 y 1.24.11; Taittirīya Saṃhitā 2.1.11. Invocación de Varuṇa, señor de las aguas; en la puja probablemente para invocarlo en el vaso de agua (kalaśa) y para el abhiṣeka con agua."),
w=W(("śrudhī havam","அழைப்பைக் கேள்","höre den Ruf","hear the call","écoute l'appel","escucha la llamada"),
    ("mṛḍaya","அருள்","sei gnädig","be gracious","sois clément","sé propicio"),
    ("avasyuḥ","பாதுகாப்பை வேண்டி","Schutz suchend","seeking protection","cherchant protection","buscando protección"),
    ("aheḍamānaḥ","கோபமின்றி","ohne Zorn","without anger","sans colère","sin ira"),
    ("mā pramoṣīḥ","பறிக்காதே","raube nicht","do not take away","n'ôte pas","no quites")))

C[36] = dict(
t=X("வீட்டின் தலைவனே, எங்களை உன்னவர்களாக ஏற்றுக்கொள்; நல்ல வசிப்பிடமும் நோயின்மையும் தா. நாங்கள் வேண்டுவதை ஏற்று, இருகால் உயிர்களுக்கும் நாற்கால் உயிர்களுக்கும் நன்மையாக இரு. உன் இனிய, மகிழ்ச்சியான, வளமான கூட்டுறவில் நாங்கள் இருப்போமாக; அமைதியிலும் முயற்சியிலும் எங்களைக் காப்பாய். பசுக்களாலும் குதிரைகளாலும் எங்களை வளர்ப்பவனாக இரு; தந்தை மகன்களை ஏற்பது போல எங்களை ஏற்றுக்கொள். நோய்களை அழிக்கும் வீட்டின் தலைவனே, எல்லா வடிவங்களிலும் நுழைந்து, எங்களுக்கு இனிய நண்பனாக இரு.",
    "Herr der Wohnstatt, erkenne uns als die Deinen; sei uns ein guter, krankheitsfreier Ort. Was wir von dir erbitten, das gewähre uns; sei Heil den Zweibeinern und Heil den Vierbeinern. Mit deiner freundlichen, frohen, reichen Gemeinschaft wollen wir verbunden sein; schütze uns in Ruhe und Tätigkeit. Sei uns Förderer, mehre uns an Rindern und Rossen; wie ein Vater die Söhne, nimm uns an. Krankheitsvertreiber, Herr der Wohnstatt, der du in alle Formen eingehst, sei uns ein gütiger Freund.",
    "Lord of the dwelling, acknowledge us as yours; be a good, sickness-free home to us. Grant us what we ask of you; be a blessing to two-footed and four-footed beings. May we share in your kind, joyful, rich company; protect us in rest and in work. Be our furtherer, increase us in cattle and horses; accept us as a father his sons. Remover of illness, lord of the dwelling, entering all forms, be a gracious friend to us.",
    "Seigneur de la demeure, reconnais-nous comme tiens ; sois pour nous un bon lieu, sans maladie. Accorde-nous ce que nous te demandons ; sois une bénédiction pour les bipèdes et les quadrupèdes. Puissions-nous partager ta compagnie bienveillante, joyeuse et riche ; protège-nous au repos et dans l'effort. Sois notre soutien, fais croître nos vaches et nos chevaux ; accepte-nous comme un père ses fils. Toi qui chasses la maladie, seigneur de la demeure, qui entres dans toutes les formes, sois pour nous un ami bienveillant.",
    "Señor de la morada, reconócenos como tuyos; sé para nosotros un buen hogar sin enfermedad. Concédenos lo que te pedimos; sé bendición para los bípedos y los cuadrúpedos. Que compartamos tu compañía amable, alegre y rica; protégenos en el reposo y en el trabajo. Sé nuestro impulsor, multiplica nuestras vacas y caballos; acéptanos como un padre a sus hijos. Tú que alejas la enfermedad, señor de la morada, que entras en todas las formas, sé para nosotros un amigo propicio."),
e=X("ரிக் வேதம் 7.54–55; தைத்திரீய சம்ஹிதை 3.4.10. வீட்டின் காவல் தேவனான வாஸ்தோஷ்பதியின் மந்திரங்கள்; பூஜை நடக்கும் இடத்தைத் தூய்மைப்படுத்தி காக்க ஓதப்படுகின்றன என்று கருதப்படுகிறது. இறுதியில் ‘பூர் புவஸ் ஸுவ:’ மூன்று முறை. வரைவு.",
    "Ṛgveda 7.54–55; Taittirīya Saṃhitā 3.4.10. Mantras an Vāstoṣpati, den Schutzgott des Hauses; vermutlich zur Heiligung und zum Schutz des Ortes der Puja. Am Schluss dreimal „bhūr bhuvas suvaḥ“. Entwurf.",
    "Ṛgveda 7.54–55; Taittirīya Saṃhitā 3.4.10. Mantras to Vāstoṣpati, the guardian of the house; probably chanted to sanctify and protect the place of the puja. They end with “bhūr bhuvas suvaḥ” three times. Draft.",
    "Ṛgveda 7.54–55 ; Taittirīya Saṃhitā 3.4.10. Mantras à Vāstoṣpati, gardien de la maison ; sans doute récités pour sanctifier et protéger le lieu de la puja. Ils se terminent par « bhūr bhuvas suvaḥ » trois fois. Brouillon.",
    "Ṛgveda 7.54–55; Taittirīya Saṃhitā 3.4.10. Mantras a Vāstoṣpati, guardián de la casa; probablemente se recitan para santificar y proteger el lugar de la puja. Terminan con «bhūr bhuvas suvaḥ» tres veces. Borrador."),
w=W(("vāstoṣpate","வீட்டின் தலைவனே","Herr der Wohnstatt","lord of the dwelling","seigneur de la demeure","señor de la morada"),
    ("anamīvaḥ","நோயற்ற","krankheitsfrei","free of sickness","sans maladie","sin enfermedad"),
    ("dvipade catuṣpade","இருகால் நாற்கால் உயிர்களுக்கு","Zwei- und Vierbeinern","to two- and four-footed","aux bipèdes et quadrupèdes","a bípedos y cuadrúpedos"),
    ("kṣeme yoge","அமைதியிலும் முயற்சியிலும்","in Ruhe und Tätigkeit","in rest and in work","au repos et dans l'effort","en reposo y en trabajo"),
    ("amīvahā","நோய் அழிப்பவன்","Krankheitsvertreiber","remover of illness","qui chasse la maladie","que aleja la enfermedad")))

C[37] = dict(
t=X("தூய்மையற்றவனோ தூய்மையானவனோ, எந்த நிலையில் இருந்தாலும், தாமரைக் கண்ணனை நினைப்பவன் உள்ளும் புறமும் தூய்மையாகிறான். பூர் புவஸ் ஸுவ:.",
    "Ob unrein oder rein, in welchem Zustand auch immer: Wer an den Lotusäugigen denkt, wird innen und aussen rein. Bhūr bhuvas suvaḥ.",
    "Whether impure or pure, in whatever state one may be: whoever remembers the lotus-eyed one becomes pure within and without. Bhūr bhuvas suvaḥ.",
    "Impur ou pur, dans quelque état que ce soit : celui qui se souvient de celui aux yeux de lotus devient pur au-dedans et au-dehors. Bhūr bhuvas suvaḥ.",
    "Impuro o puro, en cualquier estado que se esté: quien recuerda al de ojos de loto se vuelve puro por dentro y por fuera. Bhūr bhuvas suvaḥ."),
e=X("புராண ஸ்லோகம் (வேத மந்திரம் அல்ல; அதனால் ஸ்வரங்கள் இல்லை). பூஜைக்கு முன் தன்னையும் பொருட்களையும் நீர் தெளித்துத் தூய்மைப்படுத்தும்போது சொல்லப்படுகிறது.",
    "Ein purāṇischer Śloka (kein Vedamantra, darum ohne Svaras). Er wird gesprochen, wenn man sich und die Puja-Gegenstände vor der Puja mit Wasser besprengt und reinigt.",
    "A purāṇic śloka (not a Vedic mantra, so without svaras). It is spoken when one sprinkles water to purify oneself and the puja items before the puja.",
    "Un śloka purāṇique (pas un mantra védique, donc sans svaras). On le dit en aspergeant d'eau pour se purifier, soi et les objets de la puja, avant la puja.",
    "Un śloka purāṇico (no es un mantra védico, por eso sin svaras). Se dice al rociar agua para purificarse uno mismo y los objetos de la puja antes de la puja."),
w=W(("apavitraḥ pavitro vā","தூய்மையற்றவனோ தூய்மையானவனோ","unrein oder rein","impure or pure","impur ou pur","impuro o puro"),
    ("sarvāvasthām gataḥ","எந்த நிலையிலும்","in jedem Zustand","in any state","en tout état","en cualquier estado"),
    ("puṇḍarīkākṣam","தாமரைக் கண்ணனை","den Lotusäugigen","the lotus-eyed one","celui aux yeux de lotus","al de ojos de loto"),
    ("bāhyābhyantaraḥ śuciḥ","உள்ளும் புறமும் தூய்மை","innen und aussen rein","pure within and without","pur au-dedans et au-dehors","puro por dentro y por fuera")))

C[38] = dict(
t=X("நீ நுகத்தடி; தீங்கு செய்பவனைத் தடு; எங்களுக்குத் தீங்கு செய்பவனையும், நாங்கள் தடுக்க வேண்டியவனையும் தடு. தேவர்களைச் சுமப்பதில் சிறந்தவனும், மிகத் தூய்மையானவனும், மிக நிறைவானவனும், மிக விரும்பப்பட்டவனும், தேவர்களை அழைப்பதில் சிறந்தவனும் நீ. நீ வளையாதவன், காணிக்கையின் இருப்பிடம்; உறுதியாக இரு, அசையாதே. மித்ரனின் கண்ணால் உன்னைப் பார்க்கிறேன்; அஞ்சாதே, நடுங்காதே; உனக்குத் தீங்கு செய்யமாட்டேன்.",
    "Du bist das Joch; beuge den, der schädigt; beuge den, der uns schädigt, und den, den wir beugen. Du bist unter den Göttern der beste Träger, der Reinste, Vollste, Liebste, der beste Rufer der Götter. Du bist ungebeugt, Behälter der Gabe; sei fest, wanke nicht. Mit dem Auge Mitras sehe ich dich an; fürchte dich nicht, zittere nicht; ich will dir nicht schaden.",
    "You are the yoke; bend the one who harms; bend him who harms us and him whom we bend. Among the gods you are the best bearer, the purest, fullest, dearest, the best caller of the gods. You are unbent, the holder of the offering; be firm, do not waver. With the eye of Mitra I look at you; do not fear, do not tremble; I will not harm you.",
    "Tu es le joug ; courbe celui qui nuit ; courbe celui qui nous nuit et celui que nous courbons. Parmi les dieux, tu es le meilleur porteur, le plus pur, le plus plein, le plus cher, le meilleur appel des dieux. Tu es non courbé, réceptacle de l'offrande ; sois ferme, ne vacille pas. Avec l'œil de Mitra je te regarde ; ne crains pas, ne tremble pas ; je ne te ferai pas de mal.",
    "Eres el yugo; doblega al que daña; doblega al que nos daña y al que doblegamos. Entre los dioses eres el mejor portador, el más puro, el más pleno, el más querido, el mejor llamador de los dioses. Eres inflexible, receptáculo de la ofrenda; sé firme, no vaciles. Con el ojo de Mitra te miro; no temas, no tiembles; no te haré daño."),
e=X("தைத்திரீய சம்ஹிதை 1.1.4. யாகத்தில் வண்டியையும் காணிக்கைப் பாத்திரத்தையும் தொடும் மந்திரம். இந்தப் பூஜையில் எந்த உபசாரத்துக்கு இது ஓதப்படுகிறது என்பது தெளிவாக இல்லை. வரைவு.",
    "Taittirīya Saṃhitā 1.1.4. Im Opfer spricht man es beim Berühren des Karrens und des Gabengefässes. Bei welcher Handlung der Puja es hier steht, ist nicht eindeutig. Entwurf.",
    "Taittirīya Saṃhitā 1.1.4. In the sacrifice it is spoken while touching the cart and the offering vessel. Which step of the puja it accompanies here is not clear. Draft.",
    "Taittirīya Saṃhitā 1.1.4. Dans le sacrifice, on le dit en touchant le chariot et le récipient d'offrande. L'étape de la puja qu'il accompagne ici n'est pas claire. Brouillon.",
    "Taittirīya Saṃhitā 1.1.4. En el sacrificio se dice al tocar el carro y el recipiente de la ofrenda. No está claro a qué paso de la puja acompaña aquí. Borrador."),
w=W(("dhūr asi","நீ நுகத்தடி","du bist das Joch","you are the yoke","tu es le joug","eres el yugo"),
    ("dhūrva","தடு","beuge","bend","courbe","doblega"),
    ("devahūtamam","தேவர்களை அழைப்பதில் சிறந்தவன்","bester Rufer der Götter","best caller of gods","meilleur appel des dieux","mejor llamador de dioses"),
    ("havirdhānam","காணிக்கையின் இருப்பிடம்","Behälter der Gabe","holder of the offering","réceptacle de l'offrande","receptáculo de la ofrenda"),
    ("mitrasya cakṣuṣā","மித்ரனின் கண்ணால்","mit Mitras Auge","with Mitra's eye","avec l'œil de Mitra","con el ojo de Mitra")))

C[39] = dict(
t=X("ஜாதவேதா (அக்னியே), என் துன்பத்தை அழித்துப் பிரகாசி. எனக்குப் பசுக்களையும் எல்லாத் திசைகளிலிருந்தும் வாழ்வையும் கொண்டு வா. ஜாதவேதா, எங்கள் பசுவுக்கும் குதிரைக்கும் மனிதருக்கும் உலகுக்கும் தீங்கு செய்யாதே. அக்னியே, தாங்கிக்கொண்டு இங்கே வா; செல்வத்துடன் என்னைச் சூழ்ந்து காப்பாய்.",
    "Lodere auf, Jātavedas, und vertreibe mein Unheil. Bring mir Vieh und Leben aus allen Richtungen. Schade nicht, Jātavedas, unserer Kuh, unserem Pferd, den Menschen, der Welt. Komm, Agni, ohne zu verletzen; umgib mich schützend mit Glück.",
    "Blaze up, Jātavedas, and drive away my misfortune. Bring me cattle and life from every direction. Do not harm, Jātavedas, our cow, our horse, our people, the world. Come, Agni, without hurting; surround me with good fortune and protect me.",
    "Flamboie, Jātavedas, et chasse mon malheur. Apporte-moi bétail et vie de toutes les directions. Ne nuis pas, Jātavedas, à notre vache, à notre cheval, aux hommes, au monde. Viens, Agni, sans blesser ; entoure-moi de bonheur et protège-moi.",
    "Arde, Jātavedas, y aleja mi desgracia. Tráeme ganado y vida de todas las direcciones. No dañes, Jātavedas, a nuestra vaca, a nuestro caballo, a la gente, al mundo. Ven, Agni, sin herir; rodéame de fortuna y protégeme."),
e=X("தைத்திரீய ஆரண்யகம் 10 (மஹாநாராயண உபநிஷத்). அக்னியை அழைக்கும் இந்த மந்திரம் பூஜையில் தீபம் காட்டும்போது ஓதப்படுகிறது. வரைவு.",
    "Taittirīya Āraṇyaka 10 (Mahānārāyaṇa Upaniṣad). Diese Anrufung des Feuers wird in der Puja beim Darbringen der Lampe (Dīpa) rezitiert. Entwurf.",
    "Taittirīya Āraṇyaka 10 (Mahānārāyaṇa Upaniṣad). This invocation of fire is chanted in the puja when the lamp (dīpa) is offered. Draft.",
    "Taittirīya Āraṇyaka 10 (Mahānārāyaṇa Upaniṣad). Cette invocation du feu est récitée dans la puja lors de l'offrande de la lampe (dīpa). Brouillon.",
    "Taittirīya Āraṇyaka 10 (Mahānārāyaṇa Upaniṣad). Esta invocación del fuego se recita en la puja al ofrecer la lámpara (dīpa). Borrador."),
w=W(("ud dīpyasva","பிரகாசி","lodere auf","blaze up","flamboie","arde"),
    ("jātavedaḥ","ஜாதவேதா (அக்னி)","Jātavedas (Agni)","Jātavedas (Agni)","Jātavedas (Agni)","Jātavedas (Agni)"),
    ("nirṛtim","துன்பத்தை","Unheil","misfortune","malheur","desgracia"),
    ("mā hiṃsīt","தீங்கு செய்யாதே","schade nicht","do not harm","ne nuis pas","no dañes"),
    ("śriyā","செல்வத்துடன்","mit Glück","with good fortune","avec bonheur","con fortuna")))

C[40] = dict(
t=X("நியமத்தைப் பின்பற்றுபவனுக்குக் காற்றுகள் இனிமையைக் கொண்டு வருகின்றன; நதிகள் இனிமையைப் பொழிகின்றன; மூலிகைகள் எங்களுக்கு இனிமையாக இருக்கட்டும். இரவும் விடியலும் இனிமையாக இருக்கட்டும்; பூமியின் தூசியும் இனிமையாக இருக்கட்டும்; தந்தையான வானம் இனிமையாக இருக்கட்டும். மரங்கள் இனிமையாக இருக்கட்டும்; சூரியன் இனிமையாக இருக்கட்டும்; பசுக்கள் இனிமையைத் தரட்டும். தேன், தேன், தேன்.",
    "Süsses wehen die Winde dem, der der Ordnung folgt; Süsses strömen die Flüsse; süss seien uns die Kräuter. Süss sei die Nacht und die Morgenröte, süss der Staub der Erde, süss sei uns der Vater Himmel. Süss sei uns der Baum, süss sei die Sonne, süss seien uns die Kühe. Honig, Honig, Honig.",
    "Sweetness the winds blow for the one who follows the order; sweetness the rivers pour; may the herbs be sweet to us. Sweet be the night and the dawn, sweet the dust of the earth, sweet be father Heaven to us. Sweet be the tree to us, sweet be the sun, sweet be the cows to us. Honey, honey, honey.",
    "Les vents soufflent la douceur pour qui suit l'ordre ; les fleuves versent la douceur ; que les plantes nous soient douces. Douce soit la nuit et l'aurore, douce la poussière de la terre, doux nous soit le Ciel père. Doux nous soit l'arbre, doux le soleil, douces nous soient les vaches. Miel, miel, miel.",
    "Dulzura soplan los vientos para quien sigue el orden; dulzura vierten los ríos; que las hierbas nos sean dulces. Dulce sea la noche y la aurora, dulce el polvo de la tierra, dulce nos sea el padre Cielo. Dulce nos sea el árbol, dulce el sol, dulces nos sean las vacas. Miel, miel, miel."),
e=X("ரிக் வேதம் 1.90.6–8; தைத்திரீய சம்ஹிதை 4.2.9. ‘மது’ (தேன், இனிமை) என்ற சொல் நிறைந்த இந்த மந்திரம் பூஜையில் தேன் அபிஷேகத்துக்கும், நைவேத்தியத்துக்கும் ஓதப்படுகிறது.",
    "Ṛgveda 1.90.6–8; Taittirīya Saṃhitā 4.2.9. Voll vom Wort „madhu“ (Honig, Süsse) wird es beim Abhiṣeka mit Honig und auch beim Darbringen der Speise (Naivedya) rezitiert.",
    "Ṛgveda 1.90.6–8; Taittirīya Saṃhitā 4.2.9. Full of the word “madhu” (honey, sweetness), it is chanted for the abhiṣeka with honey and also when food (naivedya) is offered.",
    "Ṛgveda 1.90.6–8 ; Taittirīya Saṃhitā 4.2.9. Rempli du mot « madhu » (miel, douceur), on le récite pour l'abhiṣeka au miel et aussi lors de l'offrande de nourriture (naivedya).",
    "Ṛgveda 1.90.6–8; Taittirīya Saṃhitā 4.2.9. Lleno de la palabra «madhu» (miel, dulzura), se recita en el abhiṣeka con miel y también al ofrecer alimento (naivedya)."),
w=W(("madhu","தேன், இனிமை","Honig, Süsse","honey, sweetness","miel, douceur","miel, dulzura"),
    ("ṛtāyate","நியமத்தைப் பின்பற்றுபவனுக்கு","dem Ordnungstreuen","to the one who follows the order","à qui suit l'ordre","a quien sigue el orden"),
    ("sindhavaḥ","நதிகள்","Flüsse","rivers","fleuves","ríos"),
    ("oṣadhīḥ","மூலிகைகள்","Kräuter","herbs","plantes","hierbas"),
    ("vanaspatiḥ","மரம்","Baum","tree","arbre","árbol")))

# ---- 41–50 ----
C[48] = dict(
t=X("சிங்கத்திலும், புலியிலும், பாம்பிலும், அக்னியிலும், பிராமணனிலும், சூரியனிலும் உள்ள ஒளி – இந்திரனைப் பெற்ற அந்த நல்லருள் தேவி தன் ஒளியுடன் எங்களிடம் வரட்டும். அரசனிலும், முழங்கும் முரசிலும், குதிரையின் கனைப்பிலும், மனிதனின் கர்ஜனையிலும் உள்ள ஒளி – இந்திரனைப் பெற்ற அந்தத் தேவி தன் ஒளியுடன் எங்களிடம் வரட்டும்.",
    "Der Glanz, der im Löwen, im Tiger und in der Schlange ist, im Feuer, im Brāhmaṇa und in der Sonne – die glückbringende Göttin, die Indra gebar, komme zu uns, eins mit ihrem Glanz. Der im König, in der dröhnenden Trommel, im Wiehern des Pferdes und im Ruf des Mannes ist – die Göttin, die Indra gebar, komme zu uns, eins mit ihrem Glanz.",
    "The radiance that is in the lion, the tiger and the serpent, in fire, in the brāhmaṇa and in the sun – may the fortunate goddess who gave birth to Indra come to us, united with her radiance. That which is in the king, in the booming drum, in the neighing of the horse and in the shout of man – may the goddess who gave birth to Indra come to us, united with her radiance.",
    "L'éclat qui est dans le lion, le tigre et le serpent, dans le feu, dans le brāhmaṇa et dans le soleil – que la déesse bienheureuse qui enfanta Indra vienne à nous, unie à son éclat. Celui qui est dans le roi, dans le tambour qui gronde, dans le hennissement du cheval et dans le cri de l'homme – que la déesse qui enfanta Indra vienne à nous, unie à son éclat.",
    "El resplandor que hay en el león, el tigre y la serpiente, en el fuego, en el brāhmaṇa y en el sol – que la diosa afortunada que dio a luz a Indra venga a nosotros, unida a su resplandor. El que hay en el rey, en el tambor que retumba, en el relincho del caballo y en el grito del hombre – que la diosa que dio a luz a Indra venga a nosotros, unida a su resplandor."),
e=X("தைத்திரீய பிராமணம் 2.7.7 (அதர்வ வேதம் 6.38 இணை). ‘த்விஷி’ – எல்லா உயிர்களிலும் உள்ள தெய்வீக ஒளி – தேவியாகப் போற்றப்படுகிறது. இந்தப் பூஜையில் எந்த உபசாரத்துக்கு என்பது தெளிவாக இல்லை. வரைவு.",
    "Taittirīya Brāhmaṇa 2.7.7 (parallel Atharvaveda 6.38). „Tviṣi“, der göttliche Glanz in allen Wesen, wird als Göttin verehrt. Zu welcher Handlung der Puja es gehört, ist nicht eindeutig. Entwurf.",
    "Taittirīya Brāhmaṇa 2.7.7 (parallel Atharvaveda 6.38). “Tviṣi”, the divine radiance in all beings, is honoured as a goddess. Which step of the puja it belongs to is not clear. Draft.",
    "Taittirīya Brāhmaṇa 2.7.7 (parallèle Atharvaveda 6.38). « Tviṣi », l'éclat divin en tous les êtres, est honoré comme une déesse. L'étape de la puja à laquelle il appartient n'est pas claire. Brouillon.",
    "Taittirīya Brāhmaṇa 2.7.7 (paralelo Atharvaveda 6.38). «Tviṣi», el resplandor divino en todos los seres, es honrado como diosa. No está claro a qué paso de la puja pertenece. Borrador."),
w=W(("siṃhe vyāghre","சிங்கத்திலும் புலியிலும்","im Löwen und Tiger","in lion and tiger","dans le lion et le tigre","en el león y el tigre"),
    ("tviṣiḥ","ஒளி","Glanz","radiance","éclat","resplandor"),
    ("subhagā","நல்லருள் உடையவள்","die Glückbringende","the fortunate","la bienheureuse","la afortunada"),
    ("dundubhau","முரசில்","in der Trommel","in the drum","dans le tambour","en el tambor"),
    ("varcasā saṃvidānā","ஒளியுடன் இணைந்து","eins mit dem Glanz","united with radiance","unie à l'éclat","unida al resplandor")))

C[50] = dict(
t=X("கிருத்திகை நட்சத்திரத்துடன் அக்னி எங்களைக் காக்கட்டும். நட்சத்திரம் தெய்வீக ஆற்றல்; இது அவற்றில் தெளிவானது; இவர்களுக்குக் காணிக்கை அளியுங்கள். யாருடைய கதிர்கள் பிரகாசிக்கின்றனவோ, யாருடைய கொடிகள் விளங்குகின்றனவோ, யாருக்குள் இந்த எல்லா உலகங்களும் உள்ளனவோ – கிருத்திகைகளுடன் வசிக்கும் அந்த அக்னி தேவன் எங்களை நலத்தில் நிலைநிறுத்தட்டும்.",
    "Agni schütze uns mit den Kṛttikās. Das Gestirn ist göttliche Kraft; dies ist das klar Sichtbare unter ihnen; bringt ihnen die Gabe dar. Dessen Strahlen leuchten, dessen Banner scheinen, in dem alle diese Welten sind – der mit den Kṛttikās wohnende Gott Agni stelle uns ins Glück.",
    "May Agni protect us with the Kṛttikās. The star is divine power; this is the bright one among them; offer them the oblation. He whose rays shine, whose banners gleam, in whom all these worlds are – may the god Agni, dwelling with the Kṛttikās, set us in well-being.",
    "Qu'Agni nous protège avec les Kṛttikās. L'astre est force divine ; c'est le plus visible d'entre eux ; offrez-leur l'oblation. Lui dont les rayons brillent, dont les bannières resplendissent, en qui sont tous ces mondes – que le dieu Agni, demeurant avec les Kṛttikās, nous établisse dans le bonheur.",
    "Que Agni nos proteja con las Kṛttikās. La estrella es fuerza divina; esta es la más visible de ellas; ofrecedles la oblación. Aquel cuyos rayos brillan, cuyos estandartes resplandecen, en quien están todos estos mundos – que el dios Agni, que mora con las Kṛttikās, nos asiente en el bienestar."),
e=X("தைத்திரீய பிராமணம் 3.1.1 – நட்சத்திர சூக்தத்தின் முதல் மந்திரம் (கிருத்திகை, அதிபதி அக்னி). இந்தப் பூஜையில் நட்சத்திரங்களை வணங்கும் பகுதியாக இருக்கலாம். வரைவு.",
    "Taittirīya Brāhmaṇa 3.1.1 – das erste Mantra des Nakṣatra-Sūkta (Kṛttikā, Gottheit Agni). In der Puja gehört es vermutlich zur Verehrung der Gestirne. Entwurf.",
    "Taittirīya Brāhmaṇa 3.1.1 – the first mantra of the Nakṣatra Sūkta (Kṛttikā, deity Agni). In the puja it probably belongs to the honouring of the stars. Draft.",
    "Taittirīya Brāhmaṇa 3.1.1 – le premier mantra du Nakṣatra Sūkta (Kṛttikā, divinité Agni). Dans la puja, il appartient sans doute à l'hommage aux astres. Brouillon.",
    "Taittirīya Brāhmaṇa 3.1.1 – el primer mantra del Nakṣatra Sūkta (Kṛttikā, deidad Agni). En la puja probablemente forma parte del homenaje a las estrellas. Borrador."),
w=W(("kṛttikāḥ","கிருத்திகை","die Kṛttikās (Plejaden)","the Kṛttikās (Pleiades)","les Kṛttikās (Pléiades)","las Kṛttikās (Pléyades)"),
    ("nakṣatram","நட்சத்திரம்","Gestirn","star","astre","estrella"),
    ("raśmayaḥ","கதிர்கள்","Strahlen","rays","rayons","rayos"),
    ("bhuvanāni","உலகங்கள்","Welten","worlds","mondes","mundos"),
    ("suvite dadhātu","நலத்தில் நிலைநிறுத்தட்டும்","stelle ins Glück","set in well-being","établisse dans le bonheur","asiente en el bienestar")))

# ---- 51–60 ----
C[52] = dict(
t=X("தேனால் நிறைந்த பொன் பாத்திரத்தை அளிக்கிறான், ‘நான் இனிமை உடையவனாகட்டும்’ என்று. அதை ஒரே முறையில் பிராமணனுக்கு அளிக்கிறான்; அதனால் வழிபடுபவனில் ஆயுளையும் ஒளியையும் ஒருசேர நிலைநிறுத்துகிறான்.",
    "Er gibt ein goldenes Gefäss voll Honig, mit dem Gedanken: „Möge ich voll Süsse sein.“ In einem Zug reicht er es dem Brāhmaṇa; so legt er in den Opferherrn in einem Zug Leben und Glanz.",
    "He gives a golden vessel full of honey, thinking: “May I be full of sweetness.” In one go he hands it to the brāhmaṇa; thus he places life and radiance in the worshipper in one go.",
    "Il donne un vase d'or plein de miel, en pensant : « Puissé-je être plein de douceur. » D'un seul geste il le remet au brāhmaṇa ; ainsi il dépose d'un seul geste vie et éclat dans le sacrifiant.",
    "Da un vaso de oro lleno de miel, pensando: «Que yo sea pleno de dulzura». De una sola vez lo entrega al brāhmaṇa; así deposita de una sola vez vida y resplandor en el oferente."),
e=X("தைத்திரீய பிராமணப் பகுதி (பிராமண உரைநடை). தேன் நைவேத்தியம் அல்லது தானம் தொடர்பானதாகத் தெரிகிறது. நினைவிலிருந்து எழுதப்பட்டது, ஸ்வரங்கள் இல்லை; நூலுடன் ஒப்பிட வேண்டும்.",
    "Brāhmaṇa-Prosa (Taittirīya-Tradition). Sie scheint zur Darbringung oder Gabe von Honig zu gehören. Aus dem Gedächtnis gesetzt, ohne Svaras; bitte mit dem Buch abgleichen.",
    "Brāhmaṇa prose (Taittirīya tradition). It seems to belong to the offering or gift of honey. Set from memory, without svaras; please compare with the book.",
    "Prose de brāhmaṇa (tradition Taittirīya). Elle semble liée à l'offrande ou au don de miel. Écrit de mémoire, sans svaras ; à comparer avec le livre.",
    "Prosa de brāhmaṇa (tradición Taittirīya). Parece pertenecer a la ofrenda o el don de miel. Escrito de memoria, sin svaras; compáralo con el libro."),
w=W(("hiraṇyapātram","பொன் பாத்திரம்","goldenes Gefäss","golden vessel","vase d'or","vaso de oro"),
    ("madhoḥ pūrṇam","தேனால் நிறைந்த","voll Honig","full of honey","plein de miel","lleno de miel"),
    ("ekadhā","ஒரே முறையில்","in einem Zug","in one go","d'un seul geste","de una sola vez"),
    ("āyus tejaḥ","ஆயுளும் ஒளியும்","Leben und Glanz","life and radiance","vie et éclat","vida y resplandor")))

def _hota(n_ta, n_de, n_en, n_fr, n_es, iast, num):
    return dict(
    t=X(f"அவன் உண்மையில் ‘{n_ta}-ஹூதன்’ ({n_ta} முறை அழைக்கப்பட்டவன்) என்ற பெயருடையவன். அவ்வாறு இருப்பவனையே மறைமுகமாக ‘{n_ta}-ஹோதா’ என்று அழைக்கின்றனர்; ஏனெனில் தேவர்கள் மறைமுகமானதை விரும்புகின்றனர்.",
        f"Er heisst in Wahrheit „{iast}hūta“, der {n_de}fach Gerufene. Ihn, der so ist, nennt man verhüllt „{iast}hotṛ“; denn die Götter lieben gleichsam das Verhüllte.",
        f"His name is in truth “{iast}hūta”, the one called {n_en} times. Him who is so, people call indirectly “{iast}hotṛ”; for the gods, as it were, love the indirect.",
        f"Son nom est en vérité « {iast}hūta », celui appelé {n_fr} fois. Celui qui est tel, on l'appelle de façon voilée « {iast}hotṛ » ; car les dieux aiment pour ainsi dire ce qui est voilé.",
        f"Su nombre es en verdad «{iast}hūta», el llamado {n_es} veces. A quien es así se le llama de forma velada «{iast}hotṛ»; pues los dioses aman, por así decir, lo velado."),
    e=X(f"தைத்திரீய பிராமணம் 2.2 (ஹோதா மந்திரங்கள் பற்றிய பகுதி). ‘பரோக்ஷப்ரியா இவ ஹி தேவா:’ – தேவர்கள் நேரடியானதை விட மறைமுகமான பெயர்களை விரும்புகின்றனர் என்பது வேதத்தில் அடிக்கடி வரும் கருத்து. நினைவிலிருந்து, ஸ்வரங்கள் இல்லை.",
        f"Taittirīya Brāhmaṇa 2.2 (Abschnitt über die Hotṛ-Mantras). „Parokṣapriyā iva hi devāḥ“ – die Götter lieben verhüllte Namen mehr als direkte – ist ein häufiger Gedanke im Veda. Aus dem Gedächtnis, ohne Svaras.",
        f"Taittirīya Brāhmaṇa 2.2 (section on the Hotṛ mantras). “Parokṣapriyā iva hi devāḥ” – the gods prefer veiled names to direct ones – is a frequent idea in the Veda. From memory, without svaras.",
        f"Taittirīya Brāhmaṇa 2.2 (section sur les mantras Hotṛ). « Parokṣapriyā iva hi devāḥ » – les dieux préfèrent les noms voilés aux noms directs – est une idée fréquente dans le Véda. De mémoire, sans svaras.",
        f"Taittirīya Brāhmaṇa 2.2 (sección sobre los mantras Hotṛ). «Parokṣapriyā iva hi devāḥ» – los dioses prefieren los nombres velados a los directos – es una idea frecuente en el Veda. De memoria, sin svaras."),
    w=W((f"{iast}hūtaḥ",f"{n_ta} முறை அழைக்கப்பட்டவன்",f"der {n_de}fach Gerufene",f"called {n_en} times",f"appelé {n_fr} fois",f"llamado {n_es} veces"),
        ("nāmaiṣaḥ","இது அவன் பெயர்","das ist sein Name","this is his name","c'est son nom","este es su nombre"),
        ("parokṣeṇa","மறைமுகமாக","verhüllt","indirectly","de façon voilée","de forma velada"),
        ("parokṣapriyāḥ","மறைமுகத்தை விரும்புபவர்கள்","das Verhüllte liebend","fond of the veiled","aimant le voilé","amantes de lo velado"),
        ("devāḥ","தேவர்கள்","die Götter","the gods","les dieux","los dioses")))

C[53] = _hota("பத்து", "zehn", "ten", "dix", "diez", "daśa", 10)
C[54] = _hota("ஏழு", "sieben", "seven", "sept", "siete", "sapta", 7)
for _k in ("t", "e"):
    C[54][_k] = {l: v for l, v in C[54][_k].items()}
C[54]["t"] = X("அவனுக்கு ஏழாவதாக அழைக்கப்பட்டவன் பதில் சொன்னான்; அவன் ‘சப்த-ஹூதன்’ ஆனான். " + C[54]["t"]["ta"],
               "Ihm antwortete der als Siebter Gerufene; so wurde er „saptahūta“. " + C[54]["t"]["de"],
               "The one called seventh answered him; so he became “saptahūta”. " + C[54]["t"]["en"],
               "Celui appelé en septième lui répondit ; ainsi il devint « saptahūta ». " + C[54]["t"]["fr"],
               "El llamado en séptimo lugar le respondió; así se convirtió en «saptahūta». " + C[54]["t"]["es"])
C[55] = _hota("ஆறு", "sechs", "six", "six", "seis", "ṣaḍḍ", 6)
C[56] = _hota("ஐந்து", "fünf", "five", "cinq", "cinco", "pañca", 5)
C[57] = _hota("நான்கு", "vier", "four", "quatre", "cuatro", "catur", 4)

C[58] = dict(
t=X("எல்லாவற்றையும் அடைவதற்காக, எல்லாவற்றையும் வெல்வதற்காக. இதனால் அவன் எல்லாவற்றையும் அடைகிறான், எல்லாவற்றையும் வெல்கிறான்.",
    "Um alles zu erlangen, um alles zu gewinnen. Dadurch erlangt er alles und gewinnt alles.",
    "For the attaining of everything, for the winning of everything. Through this he attains everything and wins everything.",
    "Pour tout obtenir, pour tout gagner. Par cela il obtient tout et gagne tout.",
    "Para alcanzarlo todo, para ganarlo todo. Por ello lo alcanza todo y lo gana todo."),
e=X("தைத்திரீய பிராமணத்தில் அடிக்கடி வரும் முடிவு வாக்கியம். ஒரு சடங்கின் பலனை – முழுமையை – சொல்கிறது. நினைவிலிருந்து, ஸ்வரங்கள் இல்லை.",
    "Eine im Taittirīya Brāhmaṇa häufige Schlussformel. Sie nennt die Frucht einer Handlung: Ganzheit. Aus dem Gedächtnis, ohne Svaras.",
    "A closing formula frequent in the Taittirīya Brāhmaṇa. It states the fruit of a rite: completeness. From memory, without svaras.",
    "Une formule finale fréquente dans le Taittirīya Brāhmaṇa. Elle énonce le fruit d'un rite : la plénitude. De mémoire, sans svaras.",
    "Una fórmula final frecuente en el Taittirīya Brāhmaṇa. Expresa el fruto de un rito: la plenitud. De memoria, sin svaras."),
w=W(("sarvasya","எல்லாவற்றின்","von allem","of everything","de tout","de todo"),
    ("āptyai","அடைவதற்காக","zum Erlangen","for attaining","pour obtenir","para alcanzar"),
    ("jityai","வெல்வதற்காக","zum Gewinnen","for winning","pour gagner","para ganar"),
    ("āpnoti","அடைகிறான்","erlangt","attains","obtient","alcanza"),
    ("jayati","வெல்கிறான்","gewinnt","wins","gagne","gana")))

C[59] = dict(
t=X("அங்கே சூரியன் பிரகாசிப்பதில்லை, சந்திரனும் நட்சத்திரங்களும் இல்லை, இந்த மின்னல்களும் பிரகாசிப்பதில்லை; இந்த நெருப்பு எப்படி? அவன் பிரகாசிப்பதாலேயே எல்லாம் பிரகாசிக்கிறது; அவனுடைய ஒளியால் இவை அனைத்தும் விளங்குகின்றன.",
    "Dort leuchtet nicht die Sonne, nicht Mond und Sterne, nicht diese Blitze – wie dann dieses Feuer? Ihm, dem Leuchtenden, leuchtet alles nach; durch sein Licht erstrahlt dies alles.",
    "There the sun does not shine, nor moon and stars, nor these lightnings – how then this fire? All shines after him who shines; by his light all this is lit.",
    "Là ne brillent ni le soleil, ni la lune et les étoiles, ni ces éclairs – comment donc ce feu ? Tout brille à sa suite, lui qui brille ; par sa lumière tout cela resplendit.",
    "Allí no brilla el sol, ni la luna y las estrellas, ni estos relámpagos: ¿cómo entonces este fuego? Todo brilla tras él, que brilla; por su luz todo esto resplandece."),
e=X("கட உபநிஷத் 2.2.15 (முண்டக, ஸ்வேதாஸ்வதர உபநிஷத்துகளிலும் உண்டு). பூஜையில் கற்பூர ஆரத்தி (நீராஜனம்) காட்டும்போது ஓதப்படுகிறது: விளக்கின் ஒளியும் இறைவனின் ஒளியால்தான். ஸ்வரங்கள் இல்லாமல் ஓதப்படும்.",
    "Kaṭha Upaniṣad 2.2.15 (auch Muṇḍaka und Śvetāśvatara). In der Puja beim Schwenken des Kampferlichts (Nīrājana): Auch das Licht der Flamme leuchtet nur durch das Licht Gottes. Wird ohne Svaras rezitiert.",
    "Kaṭha Upaniṣad 2.2.15 (also Muṇḍaka and Śvetāśvatara). In the puja it accompanies the waving of the camphor light (nīrājana): even the flame's light shines only by God's light. Recited without svaras.",
    "Kaṭha Upaniṣad 2.2.15 (aussi Muṇḍaka et Śvetāśvatara). Dans la puja, il accompagne l'agitation de la lumière de camphre (nīrājana) : même la flamme ne brille que par la lumière de Dieu. Récité sans svaras.",
    "Kaṭha Upaniṣad 2.2.15 (también Muṇḍaka y Śvetāśvatara). En la puja acompaña el movimiento de la luz de alcanfor (nīrājana): incluso la llama brilla solo por la luz de Dios. Se recita sin svaras."),
w=W(("na tatra","அங்கே இல்லை","dort nicht","not there","là ne … pas","allí no"),
    ("candratārakam","சந்திரனும் நட்சத்திரங்களும்","Mond und Sterne","moon and stars","lune et étoiles","luna y estrellas"),
    ("vidyutaḥ","மின்னல்கள்","Blitze","lightnings","éclairs","relámpagos"),
    ("anubhāti","பின்தொடர்ந்து பிரகாசிக்கிறது","leuchtet nach","shines after","brille à sa suite","brilla tras"),
    ("bhāsā","ஒளியால்","durch das Licht","by the light","par la lumière","por la luz")))

C[60] = dict(
t=X("க்ஷத்திரியத்தைத் தாங்கும், வலிமை பெருகிய பிருஹத் சாமம்; த்ரிஷ்டுப் சந்தஸுடன் கூடிய ஒளிவீசும், வீரம் மிக்க சக்தி. இந்திரா, பதினைந்து பகுதித் துதியாலும் கடலுடன் கூடிய காற்றாலும் இந்த நடுப்பகுதியைக் காப்பாய்.",
    "Das Bṛhat-Sāman, Träger der Herrschaft, voll gewachsener Kraft; die Stärke mit der Triṣṭubh, strahlend, mit gewaltigen Helden. Indra, mit dem fünfzehnteiligen Lobgesang, mit dem Wind und dem Meer schütze diese Mitte.",
    "The Bṛhat Sāman, bearer of rulership, of grown might; the strength with the Triṣṭubh, shining, with mighty heroes. Indra, with the fifteen-fold hymn, with the wind and the ocean, guard this middle.",
    "Le Bṛhat Sāman, porteur de la souveraineté, à la force accrue ; la vigueur avec la Triṣṭubh, éclatante, aux puissants héros. Indra, avec l'hymne à quinze parties, avec le vent et l'océan, garde ce milieu.",
    "El Bṛhat Sāman, portador de la soberanía, de fuerza crecida; el vigor con la Triṣṭubh, resplandeciente, de poderosos héroes. Indra, con el himno de quince partes, con el viento y el océano, guarda este centro."),
e=X("தைத்திரீய சம்ஹிதை 4.4.12 பகுதி; திசைகளைக் காக்கும் மந்திரத் தொடரில் தெற்கு அல்லது நடுப்பகுதிக்கானது. பூஜையில் திசைகளைக் காப்பதற்கு அல்லது ஆரத்திக்கு ஓதப்படலாம். வரைவு.",
    "Aus Taittirīya Saṃhitā 4.4.12, aus einer Reihe von Schutzmantras für die Himmelsrichtungen (hier die Mitte bzw. der Süden). In der Puja vermutlich zum Schutz der Richtungen oder beim Lichterschwenken. Entwurf.",
    "From Taittirīya Saṃhitā 4.4.12, part of a series of protective mantras for the directions (here the middle or south). In the puja probably for protecting the directions or during the light waving. Draft.",
    "Extrait de Taittirīya Saṃhitā 4.4.12, d'une série de mantras de protection des directions (ici le milieu ou le sud). Dans la puja, sans doute pour protéger les directions ou lors de l'agitation de la lumière. Brouillon.",
    "De Taittirīya Saṃhitā 4.4.12, parte de una serie de mantras de protección de las direcciones (aquí el centro o el sur). En la puja probablemente para proteger las direcciones o durante el movimiento de la luz. Borrador."),
w=W(("bṛhat sāma","பிருஹத் சாமம்","das Bṛhat-Sāman","the Bṛhat Sāman","le Bṛhat Sāman","el Bṛhat Sāman"),
    ("kṣatrabhṛt","அரசைத் தாங்குவது","Träger der Herrschaft","bearer of rule","porteur de souveraineté","portador de soberanía"),
    ("triṣṭubh","த்ரிஷ்டுப் சந்தஸ்","Triṣṭubh-Versmass","Triṣṭubh metre","mètre Triṣṭubh","metro Triṣṭubh"),
    ("pañcadaśena stomena","பதினைந்து பகுதித் துதியால்","mit dem fünfzehnteiligen Lob","with the fifteen-fold hymn","avec l'hymne à quinze parties","con el himno de quince partes"),
    ("rakṣa","காப்பாய்","schütze","guard","garde","guarda")))

# ---- 61–70 ----
import ps_content as _ps
C[61] = dict(t=_ps.C["v14"]["t"], w=_ps.C["v14"]["w"],
e=X("புருஷ சூக்தம், தைத்திரீய ஆரண்யகம் 3.12 (ரிக் வேதம் 10.90.13). பிரபஞ்ச புருஷனிடமிருந்து சந்திரன், சூரியன், இந்திரன், அக்னி, வாயு தோன்றினர். இந்தப் பூஜையில் மந்திரபுஷ்பப் பகுதியில் இது வருகிறது என்று தெரிகிறது.",
    "Puruṣa Sūktam, Taittirīya Āraṇyaka 3.12 (Ṛgveda 10.90.13). Aus dem kosmischen Puruṣa gehen Mond, Sonne, Indra, Agni und Vāyu hervor. In dieser Puja steht es offenbar im Abschnitt des Mantrapuṣpa.",
    "Puruṣa Sūktam, Taittirīya Āraṇyaka 3.12 (Ṛgveda 10.90.13). From the cosmic Puruṣa come moon, sun, Indra, Agni and Vāyu. In this puja it apparently belongs to the mantrapuṣpa section.",
    "Puruṣa Sūktam, Taittirīya Āraṇyaka 3.12 (Ṛgveda 10.90.13). Du Puruṣa cosmique naissent la lune, le soleil, Indra, Agni et Vāyu. Dans cette puja, il semble appartenir à la partie du mantrapuṣpa.",
    "Puruṣa Sūktam, Taittirīya Āraṇyaka 3.12 (Ṛgveda 10.90.13). Del Puruṣa cósmico nacen la luna, el sol, Indra, Agni y Vāyu. En esta puja parece pertenecer a la sección del mantrapuṣpa."))

C[63] = dict(
t=X("அரசர்க்கரசனும், எல்லாவற்றையும் வெல்பவனுமான வைஸ்ரவணனுக்கு நாங்கள் வணக்கம் செய்கிறோம். ஆசைகளின் தலைவனான அந்த வைஸ்ரவணன், ஆசைகொண்ட எனக்கு என் விருப்பங்களை அருளட்டும். வைஸ்ரவணனான குபேரனுக்கு, மகாராஜனுக்கு வணக்கம்.",
    "Dem König der Könige, der mit Macht siegt, Vaiśravaṇa, bringen wir Verehrung dar. Er, der Herr der Wünsche, Vaiśravaṇa, gewähre mir, der ich wünsche, meine Wünsche. Kubera, dem Vaiśravaṇa, dem grossen König, Verehrung.",
    "To the king of kings, who conquers with might, to Vaiśravaṇa we offer salutation. May he, the lord of wishes, Vaiśravaṇa, grant my wishes to me who desire. To Kubera Vaiśravaṇa, the great king, salutation.",
    "Au roi des rois, qui vainc par la force, à Vaiśravaṇa nous rendons hommage. Que lui, le seigneur des désirs, Vaiśravaṇa, m'accorde mes désirs, à moi qui désire. À Kubera Vaiśravaṇa, le grand roi, salut.",
    "Al rey de reyes, que vence con poder, a Vaiśravaṇa rendimos homenaje. Que él, señor de los deseos, Vaiśravaṇa, me conceda mis deseos a mí que deseo. A Kubera Vaiśravaṇa, el gran rey, saludo."),
e=X("தைத்திரீய ஆரண்யகம் 1.31. செல்வத்தின் தேவனான குபேரனுக்கு வணக்கம்; பூஜையின் இறுதியில் மந்திரபுஷ்பத்தின் ஒரு பகுதியாக ஓதப்படுகிறது.",
    "Taittirīya Āraṇyaka 1.31. Verehrung Kuberas, des Gottes des Reichtums; gegen Ende der Puja als Teil des Mantrapuṣpa rezitiert.",
    "Taittirīya Āraṇyaka 1.31. A salutation to Kubera, god of wealth; recited near the end of the puja as part of the mantrapuṣpa.",
    "Taittirīya Āraṇyaka 1.31. Hommage à Kubera, dieu de la richesse ; récité vers la fin de la puja dans le mantrapuṣpa.",
    "Taittirīya Āraṇyaka 1.31. Saludo a Kubera, dios de la riqueza; se recita hacia el final de la puja como parte del mantrapuṣpa."),
w=W(("rājādhirājāya","அரசர்க்கரசனுக்கு","dem König der Könige","to the king of kings","au roi des rois","al rey de reyes"),
    ("prasahyasāhine","வலிமையால் வெல்பவனுக்கு","der mit Macht siegt","who conquers with might","qui vainc par la force","que vence con poder"),
    ("vaiśravaṇāya","வைஸ்ரவணனுக்கு","Vaiśravaṇa","to Vaiśravaṇa","à Vaiśravaṇa","a Vaiśravaṇa"),
    ("kāmeśvaraḥ","ஆசைகளின் தலைவன்","Herr der Wünsche","lord of wishes","seigneur des désirs","señor de los deseos"),
    ("dadātu","அருளட்டும்","gewähre","may he grant","qu'il accorde","que conceda")))

C[64] = dict(t=_ps.C["v18"]["t"], w=_ps.C["v18"]["w"],
e=X("புருஷ சூக்தம், தைத்திரீய ஆரண்யகம் 3.12 (ரிக் வேதம் 10.90.16). மந்திரபுஷ்பத்தில் அடிக்கடி ஓதப்படும் மந்திரம்: தேவர்கள் யாகத்தால் யாகத்தை வழிபட்டனர்.",
    "Puruṣa Sūktam, Taittirīya Āraṇyaka 3.12 (Ṛgveda 10.90.16). Ein häufiges Mantra im Mantrapuṣpa: Die Götter verehrten das Opfer durch das Opfer.",
    "Puruṣa Sūktam, Taittirīya Āraṇyaka 3.12 (Ṛgveda 10.90.16). A frequent mantra in the mantrapuṣpa: the gods worshipped the sacrifice through the sacrifice.",
    "Puruṣa Sūktam, Taittirīya Āraṇyaka 3.12 (Ṛgveda 10.90.16). Un mantra fréquent du mantrapuṣpa : les dieux ont honoré le sacrifice par le sacrifice.",
    "Puruṣa Sūktam, Taittirīya Āraṇyaka 3.12 (Ṛgveda 10.90.16). Un mantra frecuente del mantrapuṣpa: los dioses honraron el sacrificio mediante el sacrificio."))

C[65] = dict(
t=X("மனிதர்களே, அறியாதவனுக்கு அறிவையும், வடிவமற்றதற்கு வடிவத்தையும் தந்து, விடியல்களுடன் நீ தோன்றினாய்.",
    "Licht schaffend dem Lichtlosen, Gestalt dem Gestaltlosen, ihr Menschen, bist du mit den Morgenröten geboren worden.",
    "Making light for the lightless, form for the formless, O mortals, you were born together with the dawns.",
    "Faisant la lumière pour ce qui est sans lumière, la forme pour ce qui est sans forme, ô mortels, tu es né avec les aurores.",
    "Dando luz a lo que no tiene luz, forma a lo que no tiene forma, oh mortales, naciste junto con las auroras."),
e=X("ரிக் வேதம் 1.6.3; தைத்திரீய சம்ஹிதை 7.4.20. சூரியனின் உதயத்தைப் பற்றியது; பூஜையில் தீபம் காட்டும்போது அல்லது கொடி ஏற்றும்போது ஓதப்படலாம்.",
    "Ṛgveda 1.6.3; Taittirīya Saṃhitā 7.4.20. Es spricht vom Aufgang des Lichts; in der Puja vermutlich beim Lichtopfer oder beim Hissen der Fahne.",
    "Ṛgveda 1.6.3; Taittirīya Saṃhitā 7.4.20. It speaks of the rising of light; in the puja probably used with the light offering or when raising the flag.",
    "Ṛgveda 1.6.3 ; Taittirīya Saṃhitā 7.4.20. Il parle du lever de la lumière ; dans la puja, sans doute lors de l'offrande de lumière ou du lever du drapeau.",
    "Ṛgveda 1.6.3; Taittirīya Saṃhitā 7.4.20. Habla del surgir de la luz; en la puja probablemente con la ofrenda de luz o al izar la bandera."),
w=W(("ketum","அறிவு, ஒளி","Licht, Erkenntnis","light, sign","lumière, signe","luz, señal"),
    ("aketave","ஒளியற்றதற்கு","dem Lichtlosen","for the lightless","pour ce qui est sans lumière","para lo que no tiene luz"),
    ("peśaḥ","வடிவம்","Gestalt","form","forme","forma"),
    ("apeśase","வடிவமற்றதற்கு","dem Gestaltlosen","for the formless","pour ce qui est sans forme","para lo sin forma"),
    ("uṣadbhiḥ","விடியல்களுடன்","mit den Morgenröten","with the dawns","avec les aurores","con las auroras")))

C[66] = dict(
t=X("வாயு தேவன் அவர்களை முதலில் விடுவிக்கட்டும்; பிரஜாபதி தன் படைப்புகளுடன் இணக்கமாக இருக்கட்டும். தேவர்களே, உலகத்தின் விதையை விடுவித்து, வழிபடுபவனுக்கு நல்ல வழியைத் தாருங்கள்.",
    "Vāyu, der Gott, löse sie zuerst, Prajāpati im Einklang mit seinen Geschöpfen. Ihr Götter, die ihr den Samen der Welt freigebt, schenkt dem Opfernden einen guten Weg.",
    "May the god Vāyu release them first, Prajāpati in harmony with his creatures. O gods, releasing the seed of the world, grant the worshipper a good path.",
    "Que le dieu Vāyu les délivre en premier, Prajāpati en accord avec ses créatures. Ô dieux, libérant la semence du monde, donnez au sacrifiant un bon chemin.",
    "Que el dios Vāyu los libere primero, Prajāpati en armonía con sus criaturas. Oh dioses, liberando la semilla del mundo, conceded al oferente un buen camino."),
e=X("தைத்திரீய சம்ஹிதை 3.1.4. பசு பந்த யாகத்திலிருந்து வரும் மந்திரம்; ‘பசுபதி’ தொடர்புடையதால் சிவபூஜையில் சேர்க்கப்பட்டிருக்கலாம். வரைவு.",
    "Taittirīya Saṃhitā 3.1.4. Ein Mantra aus dem Tieropfer-Ritual; wegen des Bezugs zu Paśupati, dem Herrn der Wesen, steht es vermutlich in der Śiva-Puja. Entwurf.",
    "Taittirīya Saṃhitā 3.1.4. A mantra from the animal-offering rite; probably included in the Śiva puja because of its link to Paśupati, lord of beings. Draft.",
    "Taittirīya Saṃhitā 3.1.4. Un mantra du rite de l'offrande animale ; sans doute repris dans la Śiva puja pour son lien avec Paśupati, seigneur des êtres. Brouillon.",
    "Taittirīya Saṃhitā 3.1.4. Un mantra del rito de la ofrenda animal; probablemente incluido en la Śiva puja por su relación con Paśupati, señor de los seres. Borrador."),
w=W(("vāyuḥ","வாயு","Vāyu, der Wind","Vāyu, the wind","Vāyu, le vent","Vāyu, el viento"),
    ("pramumoktu","விடுவிக்கட்டும்","löse","may he release","qu'il délivre","que libere"),
    ("prajāpatiḥ","பிரஜாபதி","Prajāpati","Prajāpati","Prajāpati","Prajāpati"),
    ("bhuvanasya retaḥ","உலகத்தின் விதை","Same der Welt","seed of the world","semence du monde","semilla del mundo"),
    ("gātum","வழி","Weg","path","chemin","camino")))

C[67] = dict(
t=X("அரசனாகவோ அரசுக்குத் தகுந்தவனாகவோ இருந்து சோம யாகம் செய்பவனின் அரசை சோமன் எடுத்துக்கொள்கிறான். இந்தக் காணிக்கைகள் ‘தேவசு’ (தேவர்களின் அபிஷேகம்) எனப்படும். தேவர்களின் அபிஷேகங்கள் இவ்வளவே. அவர்கள் அவனுக்கு இந்த அபிஷேகங்களை அளிக்கின்றனர்; அரசுக்காக அவனை மீண்டும் அபிஷேகம் செய்கின்றனர். தேவர்களால் அபிஷேகம் செய்யப்பட்ட அரசனாக அவன் ஆகிறான்.",
    "Soma nimmt die Herrschaft dessen an sich, der als König oder Thronanwärter mit Soma opfert. Diese Gaben heissen „Devasū“ (Weihen der Götter). So viele Weihen haben die Götter. Diese Weihen gewähren sie ihm; sie weihen ihn erneut zur Herrschaft. Er wird ein von den Göttern geweihter König.",
    "Soma takes to himself the rule of one who, being king or fit to be king, sacrifices with Soma. These offerings are called “Devasū” (consecrations of the gods). So many are the consecrations of the gods. They grant him these consecrations; they consecrate him again for rule. He becomes a king consecrated by the gods.",
    "Soma prend pour lui le règne de celui qui, roi ou digne de l'être, sacrifie avec le Soma. Ces offrandes s'appellent « Devasū » (consécrations des dieux). Telles sont les consécrations des dieux. Ils les lui accordent ; ils le consacrent de nouveau pour le règne. Il devient un roi consacré par les dieux.",
    "Soma toma para sí el reino de quien, siendo rey o digno de serlo, sacrifica con Soma. Estas ofrendas se llaman «Devasū» (consagraciones de los dioses). Tantas son las consagraciones de los dioses. Ellos se las conceden; lo consagran de nuevo para reinar. Se convierte en un rey consagrado por los dioses."),
e=X("தைத்திரீய பிராமணம் 1.7.4 (ராஜசூயம்). ‘அபிஷேகம்’ – புனித நீராட்டல் – என்ற கருத்தால் சிவனின் அபிஷேகத்துடன் தொடர்புபடுத்தப்படுகிறது என்று தோன்றுகிறது. வரைவு.",
    "Taittirīya Brāhmaṇa 1.7.4 (Königsweihe, Rājasūya). Über den Gedanken der Weihe, des heiligen Übergiessens, wird es wohl mit dem Abhiṣeka Śivas verbunden. Entwurf.",
    "Taittirīya Brāhmaṇa 1.7.4 (royal consecration, rājasūya). Through the idea of consecration by sacred pouring it is probably linked with Śiva's abhiṣeka. Draft.",
    "Taittirīya Brāhmaṇa 1.7.4 (consécration royale, rājasūya). Par l'idée de consécration par aspersion sacrée, il est sans doute lié à l'abhiṣeka de Śiva. Brouillon.",
    "Taittirīya Brāhmaṇa 1.7.4 (consagración real, rājasūya). Por la idea de la consagración mediante el vertido sagrado, probablemente se vincula con el abhiṣeka de Śiva. Borrador."),
w=W(("rājyam","அரசு","Herrschaft","rule","règne","reino"),
    ("devasuvām","தேவர்களின் அபிஷேகங்கள்","Weihen der Götter","consecrations of the gods","consécrations des dieux","consagraciones de los dioses"),
    ("savāḥ","அபிஷேகங்கள்","Weihen","consecrations","consécrations","consagraciones"),
    ("suvante","அபிஷேகம் செய்கின்றனர்","sie weihen","they consecrate","ils consacrent","consagran"),
    ("devasūḥ rājā","தேவர்களால் அபிஷேகம் செய்யப்பட்ட அரசன்","von Göttern geweihter König","god-consecrated king","roi consacré par les dieux","rey consagrado por los dioses")))

C[68] = dict(
t=X("பல பசுக்களும், பல குதிரைகளும், பல ஆடுகளும் செம்மறிகளும், பல நெல்லும் வாற்கோதுமையும், பல உளுந்தும் எள்ளும், பல பொன்னும், பல யானைகளும், பல பணியாளர்களும், செல்வமும் வளமும், பெருகும் செழிப்பும் உடையதாக (இந்தப் பூமி) அரசனுக்கு இருக்கட்டும்.",
    "Reich an Rindern, reich an Pferden, reich an Ziegen und Schafen, reich an Reis und Gerste, reich an Bohnen und Sesam, reich an Gold, reich an Elefanten, reich an Dienern, voll Reichtum und Gedeihen, reich an wachsendem Wohlstand sei sie dem König.",
    "Rich in cows, rich in horses, rich in goats and sheep, rich in rice and barley, rich in beans and sesame, rich in gold, rich in elephants, rich in helpers, full of wealth and prosperity, rich in growing abundance may it be for the king.",
    "Riche en vaches, riche en chevaux, riche en chèvres et brebis, riche en riz et en orge, riche en haricots et en sésame, riche en or, riche en éléphants, riche en serviteurs, pleine de richesse et de prospérité, riche d'une abondance croissante, qu'elle soit au roi.",
    "Rica en vacas, rica en caballos, rica en cabras y ovejas, rica en arroz y cebada, rica en frijoles y sésamo, rica en oro, rica en elefantes, rica en servidores, llena de riqueza y prosperidad, rica en abundancia creciente, que sea para el rey."),
e=X("தைத்திரீய பிராமணம் 3.8 (அஸ்வமேதப் பகுதி). நாட்டின் செழிப்புக்கான வேண்டுதல்; பூஜையின் இறுதியில் ஆசீர்வாதமாக ஓதப்படலாம். வரைவு.",
    "Taittirīya Brāhmaṇa 3.8 (Aśvamedha-Abschnitt). Eine Bitte um Wohlstand des Landes; gegen Ende der Puja vermutlich als Segen gesprochen. Entwurf.",
    "Taittirīya Brāhmaṇa 3.8 (aśvamedha section). A prayer for the land's prosperity; probably spoken as a blessing near the end of the puja. Draft.",
    "Taittirīya Brāhmaṇa 3.8 (section de l'aśvamedha). Une prière pour la prospérité du pays ; sans doute dite comme bénédiction vers la fin de la puja. Brouillon.",
    "Taittirīya Brāhmaṇa 3.8 (sección del aśvamedha). Una plegaria por la prosperidad del país; probablemente dicha como bendición hacia el final de la puja. Borrador."),
w=W(("bahugavai","பல பசுக்கள் உடையதற்கு","reich an Rindern","rich in cows","riche en vaches","rica en vacas"),
    ("bahvaśvāyai","பல குதிரைகள் உடையதற்கு","reich an Pferden","rich in horses","riche en chevaux","rica en caballos"),
    ("bahuvrīhiyavāyai","நெல்லும் வாற்கோதுமையும் நிறைந்ததற்கு","reich an Reis und Gerste","rich in rice and barley","riche en riz et orge","rica en arroz y cebada"),
    ("puṣṭimatyai","வளம் உடையதற்கு","voll Gedeihen","full of prosperity","pleine de prospérité","llena de prosperidad"),
    ("rājñe astu","அரசனுக்கு இருக்கட்டும்","sei dem König","may it be for the king","qu'elle soit au roi","que sea para el rey")))

C[69] = C[29]

C[70] = dict(
t=X("சல்லடையால் மாவைத் தூய்மைப்படுத்துவது போல, அறிவாளிகள் மனதால் சொல்லைத் தூய்மைப்படுத்தி உருவாக்கினர். அங்கே நண்பர்கள் நட்பை அறிகின்றனர்; அவர்களுடைய சொல்லில் மங்களமான லட்சுமி வசிக்கிறாள்.",
    "Wie man Mehl mit dem Sieb reinigt, so haben die Weisen mit dem Geist die Rede geschaffen. Da erkennen Freunde die Freundschaft; ihr glückverheissendes Zeichen wohnt in ihrer Rede.",
    "As one cleans flour with a sieve, so the wise shaped speech with their mind. There friends recognise friendship; an auspicious mark dwells in their speech.",
    "Comme on purifie la farine au tamis, les sages ont façonné la parole par l'esprit. Là, les amis reconnaissent l'amitié ; une marque propice habite leur parole.",
    "Como se limpia la harina con el tamiz, los sabios dieron forma a la palabra con la mente. Allí los amigos reconocen la amistad; una señal propicia habita en su palabra."),
e=X("ரிக் வேதம் 10.71.2 (ஞான சூக்தம்). தூய்மையான, சிந்தித்த சொல்லின் மேன்மையைச் சொல்கிறது; வேத ஓதலுக்கு முன் அல்லது பின் ஓதப்படலாம்.",
    "Ṛgveda 10.71.2 (Jñāna-Sūkta). Es preist die geläuterte, durchdachte Rede; vermutlich vor oder nach der Veda-Rezitation gesprochen.",
    "Ṛgveda 10.71.2 (Jñāna Sūkta). It praises purified, thoughtful speech; probably spoken before or after the Vedic recitation.",
    "Ṛgveda 10.71.2 (Jñāna Sūkta). Il loue la parole purifiée et réfléchie ; sans doute dit avant ou après la récitation védique.",
    "Ṛgveda 10.71.2 (Jñāna Sūkta). Alaba la palabra purificada y meditada; probablemente se dice antes o después de la recitación védica."),
w=W(("saktum","மாவு","Mehl","flour","farine","harina"),
    ("titaunā","சல்லடையால்","mit dem Sieb","with a sieve","au tamis","con el tamiz"),
    ("dhīrāḥ","அறிவாளிகள்","die Weisen","the wise","les sages","los sabios"),
    ("sakhyāni","நட்புகள்","Freundschaften","friendships","amitiés","amistades"),
    ("lakṣmīḥ","மங்கள அடையாளம்","Glückszeichen","auspicious mark","marque propice","señal propicia")))

# ---- 71–80 ----
C[72] = dict(
t=X("நிலத்தின் தலைவனின் துணையால், நண்பனின் துணையால் போல நாங்கள் வெற்றி பெறுவோம். பசுவையும் குதிரையையும் வளர்க்கும் அவன் இத்தகைய நிலையில் எங்களுக்கு அருள்புரிவானாக.",
    "Mit dem Herrn des Feldes wollen wir siegen wie mit einem Verbündeten. Er, der Rind und Ross gedeihen lässt, sei uns in solcher Lage gnädig.",
    "With the lord of the field we shall win, as with a friend. May he, who makes cow and horse thrive, be gracious to us in such a state.",
    "Avec le seigneur du champ nous vaincrons, comme avec un allié. Que lui, qui fait prospérer vache et cheval, nous soit clément en un tel état.",
    "Con el señor del campo venceremos, como con un aliado. Que él, que hace prosperar a la vaca y al caballo, nos sea propicio en tal estado."),
e=X("ரிக் வேதம் 4.57.1. ‘க்ஷேத்ரபதி’ – இடத்தின் காவல் தேவன். கோவில் மற்றும் பூஜை இடத்தின் காவலரை வணங்க ஓதப்படுகிறது என்று கருதப்படுகிறது.",
    "Ṛgveda 4.57.1. „Kṣetrapati“ ist der Schutzgott des Ortes. Vermutlich zur Verehrung des Hüters von Tempel und Puja-Platz rezitiert.",
    "Ṛgveda 4.57.1. “Kṣetrapati” is the guardian deity of the place. Probably recited to honour the guardian of the temple and puja space.",
    "Ṛgveda 4.57.1. « Kṣetrapati » est le dieu gardien du lieu. Sans doute récité pour honorer le gardien du temple et du lieu de la puja.",
    "Ṛgveda 4.57.1. «Kṣetrapati» es el dios guardián del lugar. Probablemente se recita para honrar al guardián del templo y del lugar de la puja."),
w=W(("kṣetrasya patinā","நிலத்தின் தலைவனுடன்","mit dem Herrn des Feldes","with the lord of the field","avec le seigneur du champ","con el señor del campo"),
    ("hiteneva","நண்பனுடன் போல","wie mit einem Verbündeten","as with a friend","comme avec un allié","como con un aliado"),
    ("jayāmasi","வெற்றி பெறுவோம்","wir siegen","we shall win","nous vaincrons","venceremos"),
    ("poṣayitnu","வளர்ப்பவன்","der gedeihen lässt","who makes thrive","qui fait prospérer","que hace prosperar"),
    ("mṛḍāti","அருள்புரிவான்","sei gnädig","may he be gracious","qu'il soit clément","que sea propicio")))

C[73] = dict(
t=X("ஈயத்தால் தறியையும், கம்பளி நூலால் மனதையும் கொண்டு அறிஞர்களான கவிகள் நெய்கின்றனர். அஸ்வினிகளும் சவிதாவும் சரஸ்வதியும் யாகத்தை நெய்தனர்; வருணன் இந்திரனின் வடிவத்தைக் குணப்படுத்தினான்.",
    "Mit Blei als Webstuhl, mit Wollfaden weben die Weisen mit dem Geist. Die Aśvins, Savitṛ und Sarasvatī wirkten das Opfer; Varuṇa heilte die Gestalt Indras.",
    "With lead as the loom, with woollen thread the wise poets weave with their mind. The Aśvins, Savitṛ and Sarasvatī wove the sacrifice; Varuṇa healed Indra's form.",
    "Avec le plomb pour métier, avec le fil de laine, les sages poètes tissent par l'esprit. Les Aśvins, Savitṛ et Sarasvatī tissèrent le sacrifice ; Varuṇa guérit la forme d'Indra.",
    "Con el plomo por telar, con hilo de lana, los sabios poetas tejen con la mente. Los Aśvins, Savitṛ y Sarasvatī tejieron el sacrificio; Varuṇa sanó la forma de Indra."),
e=X("வாஜசனேயி சம்ஹிதை 19.80; தைத்திரீய பிராமணம் 2.6.4 (சௌத்ராமணி). யாகம் நெசவாகவும், தேவர்கள் நெசவாளர்களாகவும் உருவகப்படுத்தப்படுகின்றனர்; பூஜையில் வஸ்திரம் சமர்ப்பிக்கும்போது ஓதப்படலாம். வரைவு.",
    "Vājasaneyi Saṃhitā 19.80; Taittirīya Brāhmaṇa 2.6.4 (Sautrāmaṇī). Das Opfer wird als Gewebe, die Götter als Weber gedacht; in der Puja vermutlich beim Darbringen des Gewandes (Vastra). Entwurf.",
    "Vājasaneyi Saṃhitā 19.80; Taittirīya Brāhmaṇa 2.6.4 (Sautrāmaṇī). The sacrifice is pictured as weaving, the gods as weavers; in the puja probably used when offering cloth (vastra). Draft.",
    "Vājasaneyi Saṃhitā 19.80 ; Taittirīya Brāhmaṇa 2.6.4 (Sautrāmaṇī). Le sacrifice est vu comme un tissage, les dieux comme des tisserands ; dans la puja, sans doute lors de l'offrande d'étoffe (vastra). Brouillon.",
    "Vājasaneyi Saṃhitā 19.80; Taittirīya Brāhmaṇa 2.6.4 (Sautrāmaṇī). El sacrificio se imagina como un tejido y los dioses como tejedores; en la puja probablemente al ofrecer la tela (vastra). Borrador."),
w=W(("sīsena","ஈயத்தால்","mit Blei","with lead","avec le plomb","con plomo"),
    ("tantram","தறி","Webstuhl","loom","métier à tisser","telar"),
    ("ūrṇāsūtreṇa","கம்பளி நூலால்","mit Wollfaden","with woollen thread","avec le fil de laine","con hilo de lana"),
    ("vayanti","நெய்கின்றனர்","sie weben","they weave","ils tissent","tejen"),
    ("bhiṣajyan","குணப்படுத்தி","heilend","healing","guérissant","sanando")))

C[74] = dict(
t=X("முதலில் தோன்றிய பிரம்மம் கிழக்கில் ஒளிரும் எல்லைகளிலிருந்து பிரகாசமாக வெளிப்பட்டது. அதன் ஆழத்திலிருந்து அதன் உயர்ந்த வடிவங்களையும், உள்ளதன் மூலத்தையும் இல்லாததன் மூலத்தையும் அது வெளிப்படுத்தியது.",
    "Das Brahman, im Anfang im Osten geboren, hat der Strahlende aus den leuchtenden Grenzen enthüllt. Er enthüllte seine tiefsten, höchsten Stätten, den Schoss des Seienden und des Nichtseienden.",
    "Brahman, born first in the east, the shining one revealed from the bright horizons. He revealed its deepest, highest abodes, the womb of the existent and of the non-existent.",
    "Le Brahman, né d'abord à l'est, l'être resplendissant l'a révélé depuis les horizons lumineux. Il a révélé ses demeures les plus profondes et les plus hautes, la matrice de l'être et du non-être.",
    "El Brahman, nacido primero en el este, el resplandeciente lo reveló desde los horizontes brillantes. Reveló sus moradas más profundas y altas, la matriz de lo existente y de lo no existente."),
e=X("தைத்திரீய சம்ஹிதை 4.2.8; அதர்வ வேதம் 4.1.1. படைப்பின் தொடக்கமும் பரம்பொருளும் பற்றிய மந்திரம்; பூஜையில் இறைவனின் ஆவாஹனம் அல்லது மந்திரபுஷ்பத்தில் ஓதப்படலாம்.",
    "Taittirīya Saṃhitā 4.2.8; Atharvaveda 4.1.1. Ein Mantra über den Anfang der Schöpfung und das Höchste; in der Puja vermutlich bei der Anrufung (Āvāhana) oder im Mantrapuṣpa.",
    "Taittirīya Saṃhitā 4.2.8; Atharvaveda 4.1.1. A mantra on the beginning of creation and the Supreme; in the puja probably at the invocation (āvāhana) or in the mantrapuṣpa.",
    "Taittirīya Saṃhitā 4.2.8 ; Atharvaveda 4.1.1. Un mantra sur le commencement de la création et le Suprême ; dans la puja, sans doute lors de l'invocation (āvāhana) ou dans le mantrapuṣpa.",
    "Taittirīya Saṃhitā 4.2.8; Atharvaveda 4.1.1. Un mantra sobre el comienzo de la creación y lo Supremo; en la puja probablemente en la invocación (āvāhana) o en el mantrapuṣpa."),
w=W(("brahma","பிரம்மம்","Brahman","Brahman","Brahman","Brahman"),
    ("jajñānam prathamam","முதலில் தோன்றியது","zuerst geboren","born first","né d'abord","nacido primero"),
    ("venaḥ","ஒளிர்பவன்","der Strahlende","the shining one","le resplendissant","el resplandeciente"),
    ("viṣṭhāḥ","இருப்பிடங்கள்","Stätten","abodes","demeures","moradas"),
    ("sataś ca asataś ca yonim","உள்ளதும் இல்லாததுமான மூலம்","Schoss von Sein und Nichtsein","womb of existent and non-existent","matrice de l'être et du non-être","matriz de lo existente y lo no existente")))

C[75] = dict(
t=X("கங்கையே, யமுனையே, சரஸ்வதியே, சுதுத்ரியே, பருஷ்ணியுடன் என் இந்தத் துதியை ஏற்றுக்கொள்ளுங்கள். அஸிக்னியுடன் மருத்வ்ருதையே, விதஸ்தாவுடனும் சுஷோமாவுடனும் ஆர்ஜீகீயையே, கேளுங்கள்.",
    "O Gaṅgā, Yamunā, Sarasvatī, Śutudrī, mit Paruṣṇī nehmt dieses mein Lied an. Mit Asiknī, o Marudvṛdhā, mit Vitastā, o Ārjīkīyā, mit Suṣomā – hört!",
    "O Gaṅgā, Yamunā, Sarasvatī, Śutudrī, with Paruṣṇī accept this hymn of mine. With Asiknī, O Marudvṛdhā, with Vitastā, O Ārjīkīyā, with Suṣomā – hear!",
    "Ô Gaṅgā, Yamunā, Sarasvatī, Śutudrī, avec Paruṣṇī, recevez mon hymne. Avec Asiknī, ô Marudvṛdhā, avec Vitastā, ô Ārjīkīyā, avec Suṣomā – écoutez !",
    "Oh Gaṅgā, Yamunā, Sarasvatī, Śutudrī, con Paruṣṇī, acoged este himno mío. Con Asiknī, oh Marudvṛdhā, con Vitastā, oh Ārjīkīyā, con Suṣomā: ¡escuchad!"),
e=X("ரிக் வேதம் 10.75.5 (நதி சூக்தம்). புனித நதிகளை அழைக்கும் மந்திரம்; பூஜையில் கலசத்து நீரில் புனித நதிகளை அழைக்கவும் அபிஷேக நீருக்கும் ஓதப்படுகிறது.",
    "Ṛgveda 10.75.5 (Nadī-Sūkta). Anrufung der heiligen Flüsse; in der Puja, um die Flüsse ins Wasser des Kalaśa zu rufen, und für das Abhiṣeka-Wasser.",
    "Ṛgveda 10.75.5 (Nadī Sūkta). An invocation of the holy rivers; in the puja it calls the rivers into the water of the kalaśa and is used for the abhiṣeka water.",
    "Ṛgveda 10.75.5 (Nadī Sūkta). Invocation des fleuves sacrés ; dans la puja, il appelle les fleuves dans l'eau du kalaśa et sert pour l'eau de l'abhiṣeka.",
    "Ṛgveda 10.75.5 (Nadī Sūkta). Invocación de los ríos sagrados; en la puja llama a los ríos al agua del kalaśa y se usa para el agua del abhiṣeka."),
w=W(("gaṅge yamune sarasvati","கங்கை, யமுனை, சரஸ்வதி","Gaṅgā, Yamunā, Sarasvatī","Gaṅgā, Yamunā, Sarasvatī","Gaṅgā, Yamunā, Sarasvatī","Gaṅgā, Yamunā, Sarasvatī"),
    ("stomam","துதி","Lied","hymn","hymne","himno"),
    ("sacata","ஏற்றுக்கொள்ளுங்கள்","nehmt an","accept","recevez","acoged"),
    ("śṛṇuhi","கேள்","höre","hear","écoute","escucha")))

C[76] = dict(
t=X("நீரைக் கொண்டு வருகிறான். நீர் சிரத்தை; சிரத்தையைப் பற்றிக்கொண்டே கொண்டு வந்து செயல்படுகிறான். நீர் யாகம்; யாகத்தைப் பற்றிக்கொண்டே செயல்படுகிறான். நீர் வஜ்ரம்; எதிரிகள் மீது வஜ்ரத்தை எறிந்தே செயல்படுகிறான். நீர் தீய சக்திகளை அழிப்பது; அவற்றை விரட்டவே. நீர் தேவர்களின் அன்பான இருப்பிடம்; அதையே கொண்டு வருகிறான். நீர் எல்லாத் தேவர்களும்; தேவர்களைப் பற்றிக்கொண்டே செயல்படுகிறான். நீர் அமைதியானது; அமைதியானவற்றால் அவனுடைய துன்பத்தைத் தணிக்கிறான். தேவனான சவிதா குறையற்ற வடிகட்டியாலும், சூரியனின் கதிர்களாலும் உங்களைத் தூய்மைப்படுத்தட்டும்.",
    "Er führt das Wasser herbei. Wasser ist Vertrauen (Śraddhā); am Vertrauen festhaltend handelt er. Wasser ist das Opfer; am Opfer festhaltend handelt er. Wasser ist der Donnerkeil; ihn gegen die Feinde schleudernd handelt er. Wasser vertreibt das Böse; zur Abwehr der Dämonen. Wasser ist die liebe Wohnstatt der Götter; diese führt er herbei. Wasser sind alle Götter; an den Göttern festhaltend handelt er. Wasser ist beruhigend; mit dem Beruhigenden stillt er seinen Schmerz. Der Gott Savitṛ läutere euch mit lückenlosem Sieb, mit den Strahlen der guten Sonne.",
    "He brings forward the water. Water is faith (śraddhā); holding on to faith he acts. Water is the sacrifice; holding on to the sacrifice he acts. Water is the thunderbolt; hurling it at the enemies he acts. Water drives away evil; for warding off demons. Water is the dear abode of the gods; that he brings forward. Water is all the gods; holding on to the gods he acts. Water is calming; with what calms he soothes his pain. May the god Savitṛ purify you with a flawless strainer, with the rays of the good sun.",
    "Il apporte l'eau. L'eau est la foi (śraddhā) ; tenant ferme à la foi, il agit. L'eau est le sacrifice ; tenant au sacrifice, il agit. L'eau est la foudre ; la lançant contre les ennemis, il agit. L'eau chasse le mal ; pour écarter les démons. L'eau est la demeure chère aux dieux ; c'est elle qu'il apporte. L'eau est tous les dieux ; tenant aux dieux, il agit. L'eau apaise ; par ce qui apaise il calme sa douleur. Que le dieu Savitṛ vous purifie avec un filtre sans défaut, avec les rayons du bon soleil.",
    "Trae el agua. El agua es fe (śraddhā); aferrado a la fe actúa. El agua es el sacrificio; aferrado al sacrificio actúa. El agua es el rayo; lanzándolo contra los enemigos actúa. El agua aleja el mal; para rechazar a los demonios. El agua es la morada querida de los dioses; esa trae. El agua son todos los dioses; aferrado a los dioses actúa. El agua calma; con lo que calma apacigua su dolor. Que el dios Savitṛ os purifique con un colador sin falla, con los rayos del buen sol."),
e=X("தைத்திரீய பிராமணம் 3.2.4 (பிரணீதா நீர்). யாகத்துக்கு நீரைக் கொண்டு வருவதன் பொருளை விளக்குகிறது. பூஜையில் அபிஷேகத்துக்கான நீரைத் தயாரிக்கும்போது ஓதப்படலாம். நினைவிலிருந்து, ஸ்வரங்கள் இல்லை.",
    "Taittirīya Brāhmaṇa 3.2.4 (Praṇītā-Wasser). Es erklärt den Sinn des Herbeiführens des Wassers zum Opfer; in der Puja vermutlich beim Bereiten des Abhiṣeka-Wassers. Aus dem Gedächtnis, ohne Svaras.",
    "Taittirīya Brāhmaṇa 3.2.4 (praṇītā water). It explains the meaning of bringing water to the sacrifice; in the puja probably when preparing the abhiṣeka water. From memory, without svaras.",
    "Taittirīya Brāhmaṇa 3.2.4 (eau praṇītā). Il explique le sens de l'apport de l'eau au sacrifice ; dans la puja, sans doute lors de la préparation de l'eau de l'abhiṣeka. De mémoire, sans svaras.",
    "Taittirīya Brāhmaṇa 3.2.4 (agua praṇītā). Explica el sentido de traer el agua al sacrificio; en la puja probablemente al preparar el agua del abhiṣeka. De memoria, sin svaras."),
w=W(("apaḥ praṇayati","நீரைக் கொண்டு வருகிறான்","er führt das Wasser herbei","he brings the water","il apporte l'eau","trae el agua"),
    ("śraddhā","சிரத்தை","Vertrauen","faith","foi","fe"),
    ("vajraḥ","வஜ்ரம்","Donnerkeil","thunderbolt","foudre","rayo"),
    ("rakṣoghnīḥ","தீய சக்திகளை அழிப்பவை","das Böse vertreibend","driving away evil","chassant le mal","que alejan el mal"),
    ("śāntāḥ","அமைதியானவை","beruhigend","calming","apaisantes","calmantes")))

C[77] = dict(
t=X("நீரே இவை அனைத்தும்; எல்லா உயிர்களும் நீரே. உயிர்மூச்சுகள் நீர்; விலங்குகள் நீர்; உணவு நீர்; அமிர்தம் நீர். பேரரசன் நீர், ஒளிரும் அரசன் நீர், தன்னரசன் நீர். சந்தஸ்கள் நீர், ஒளிகள் நீர், யஜுஸ்கள் நீர், சத்தியம் நீர். எல்லாத் தேவர்களும் நீர். பூர் புவஸ் ஸுவ: – நீர், ஓம்.",
    "Wasser ist all dies; alle Wesen sind Wasser. Die Lebenshauche sind Wasser, die Tiere Wasser, die Nahrung Wasser, das Unsterbliche Wasser. Wasser ist Allherrscher, Wasser strahlender Herrscher, Wasser Selbstherrscher. Wasser sind die Versmasse, Wasser die Lichter, Wasser die Opfersprüche, Wasser die Wahrheit. Wasser sind alle Götter. Bhūr bhuvas suvaḥ – Wasser, Om.",
    "Water is all this; all beings are water. The life-breaths are water, the animals water, food water, the immortal water. Water is the sovereign, water the radiant ruler, water the self-ruler. The metres are water, the lights water, the sacrificial formulas water, truth water. All the gods are water. Bhūr bhuvas suvaḥ – water, Om.",
    "L'eau est tout cela ; tous les êtres sont eau. Les souffles vitaux sont eau, les animaux eau, la nourriture eau, l'immortel eau. L'eau est souverain, souverain resplendissant, souverain de soi. Les mètres sont eau, les lumières eau, les formules sacrificielles eau, la vérité eau. Tous les dieux sont eau. Bhūr bhuvas suvaḥ – eau, Om.",
    "El agua es todo esto; todos los seres son agua. Los alientos vitales son agua, los animales agua, el alimento agua, lo inmortal agua. El agua es soberano, soberano resplandeciente, soberano de sí. Los metros son agua, las luces agua, las fórmulas sacrificiales agua, la verdad agua. Todos los dioses son agua. Bhūr bhuvas suvaḥ – agua, Om."),
e=X("தைத்திரீய ஆரண்யகம் 10.22 (மஹாநாராயண உபநிஷத்). நீரே எல்லாவற்றின் சாரம் என்று போற்றுகிறது; பூஜையில் அபிஷேகத்துக்கு அல்லது சுத்த நீர் சமர்ப்பிக்கும்போது ஓதப்படுகிறது. வரைவு.",
    "Taittirīya Āraṇyaka 10.22 (Mahānārāyaṇa Upaniṣad). Es preist das Wasser als Wesen von allem; in der Puja beim Abhiṣeka oder beim Darbringen reinen Wassers. Entwurf.",
    "Taittirīya Āraṇyaka 10.22 (Mahānārāyaṇa Upaniṣad). It praises water as the essence of everything; in the puja at the abhiṣeka or when pure water is offered. Draft.",
    "Taittirīya Āraṇyaka 10.22 (Mahānārāyaṇa Upaniṣad). Il loue l'eau comme l'essence de tout ; dans la puja, lors de l'abhiṣeka ou de l'offrande d'eau pure. Brouillon.",
    "Taittirīya Āraṇyaka 10.22 (Mahānārāyaṇa Upaniṣad). Alaba el agua como esencia de todo; en la puja, en el abhiṣeka o al ofrecer agua pura. Borrador."),
w=W(("āpaḥ","நீர்","Wasser","water","eau","agua"),
    ("viśvā bhūtāni","எல்லா உயிர்கள்","alle Wesen","all beings","tous les êtres","todos los seres"),
    ("prāṇāḥ","உயிர்மூச்சுகள்","Lebenshauche","life-breaths","souffles vitaux","alientos vitales"),
    ("amṛtam","அமிர்தம்","das Unsterbliche","the immortal","l'immortel","lo inmortal"),
    ("satyam","சத்தியம்","Wahrheit","truth","vérité","verdad")))

C[78] = C[34]

C[80] = dict(
t=X("விஷ்ணு இந்த உலகைக் கடந்து சென்றான்; மூன்று முறை தன் அடியை வைத்தான். அவனுடைய புழுதி நிறைந்த அடியில் இவை அனைத்தும் அடங்கியுள்ளன.",
    "Viṣṇu schritt durch diese Welt; dreifach setzte er seinen Fuss. In seinem staubigen Schritt ist das All gesammelt.",
    "Viṣṇu strode through this world; three times he set down his foot. In his dusty footprint all is gathered.",
    "Viṣṇu a parcouru ce monde ; trois fois il a posé son pied. Dans son pas poussiéreux, tout est rassemblé.",
    "Viṣṇu recorrió este mundo; tres veces puso su pie. En su huella polvorienta todo está reunido."),
e=X("ரிக் வேதம் 1.22.17. விஷ்ணுவின் மூன்று அடிகள் (திரிவிக்ரமன்). சிவபூஜையில் விஷ்ணுவும் வணங்கப்படுகிறார்; இது பூஜை இடத்தில் அல்லது ஆசனத்தில் ஓதப்படலாம்.",
    "Ṛgveda 1.22.17. Die drei Schritte Viṣṇus (Trivikrama). Auch in der Śiva-Puja wird Viṣṇu geehrt; vermutlich beim Bereiten des Sitzes oder des Platzes.",
    "Ṛgveda 1.22.17. Viṣṇu's three strides (Trivikrama). Viṣṇu is also honoured in the Śiva puja; probably when preparing the seat or the place.",
    "Ṛgveda 1.22.17. Les trois pas de Viṣṇu (Trivikrama). Viṣṇu est aussi honoré dans la Śiva puja ; sans doute lors de la préparation du siège ou du lieu.",
    "Ṛgveda 1.22.17. Los tres pasos de Viṣṇu (Trivikrama). También se honra a Viṣṇu en la Śiva puja; probablemente al preparar el asiento o el lugar."),
w=W(("idam","இதை","dies","this","ceci","esto"),
    ("vicakrame","கடந்து சென்றான்","schritt durch","strode through","a parcouru","recorrió"),
    ("tredhā","மூன்று முறை","dreifach","three times","trois fois","tres veces"),
    ("padam","அடி","Schritt","step","pas","paso"),
    ("pāṃsure","புழுதியில்","im Staub","in the dust","dans la poussière","en el polvo")))

# ---- 81–90 ----
C[81] = dict(
t=X("எங்கும் கண்களும், எங்கும் முகங்களும், எங்கும் கைகளும், எங்கும் கால்களும் உடைய ஒரே தேவன், வானையும் பூமியையும் படைக்கும்போது, தன் கைகளாலும் இறக்கைகளாலும் அவற்றை ஒன்றாக இணைக்கிறான்.",
    "Mit Augen überall, mit Gesichtern überall, mit Händen überall, mit Füssen überall – der eine Gott schmiedet Himmel und Erde zusammen mit Armen und Flügeln, während er sie erschafft.",
    "With eyes everywhere, faces everywhere, hands everywhere, feet everywhere – the one God forges heaven and earth together with arms and wings as he creates them.",
    "Avec des yeux partout, des visages partout, des mains partout, des pieds partout – le Dieu unique forge ensemble ciel et terre avec ses bras et ses ailes en les créant.",
    "Con ojos en todas partes, rostros en todas partes, manos en todas partes, pies en todas partes, el Dios único forja juntos el cielo y la tierra con brazos y alas al crearlos."),
e=X("ரிக் வேதம் 10.81.3; தைத்திரீய சம்ஹிதை 4.6.2 (விஸ்வகர்மா). எங்கும் நிறைந்த ஒரே இறைவனை விவரிக்கிறது; ஸ்வேதாஸ்வதர உபநிஷத்திலும் வருகிறது.",
    "Ṛgveda 10.81.3; Taittirīya Saṃhitā 4.6.2 (Viśvakarman). Es beschreibt den einen, allgegenwärtigen Gott; auch in der Śvetāśvatara Upaniṣad zitiert.",
    "Ṛgveda 10.81.3; Taittirīya Saṃhitā 4.6.2 (Viśvakarman). It describes the one all-present God; also quoted in the Śvetāśvatara Upaniṣad.",
    "Ṛgveda 10.81.3 ; Taittirīya Saṃhitā 4.6.2 (Viśvakarman). Il décrit le Dieu unique et omniprésent ; aussi cité dans la Śvetāśvatara Upaniṣad.",
    "Ṛgveda 10.81.3; Taittirīya Saṃhitā 4.6.2 (Viśvakarman). Describe al Dios único y omnipresente; también citado en la Śvetāśvatara Upaniṣad."),
w=W(("viśvataścakṣuḥ","எங்கும் கண்களுடையவன்","mit Augen überall","eyes everywhere","yeux partout","ojos en todas partes"),
    ("viśvatomukhaḥ","எங்கும் முகமுடையவன்","mit Gesichtern überall","faces everywhere","visages partout","rostros en todas partes"),
    ("bāhubhyām","கைகளால்","mit den Armen","with arms","avec les bras","con los brazos"),
    ("dyāvāpṛthivī","வானும் பூமியும்","Himmel und Erde","heaven and earth","ciel et terre","cielo y tierra"),
    ("deva ekaḥ","ஒரே தேவன்","der eine Gott","the one God","le Dieu unique","el Dios único")))

C[82] = dict(
t=X("நல்ல ஆடை அணிந்து, சூழப்பட்ட இளைஞன் வந்துள்ளான். பிறந்ததிலிருந்தே அவன் மேன்மேலும் சிறந்தவனாகிறான். தேவர்களை நாடும் மனமுடைய அறிவாளிகளான கவிகள் அவனை உயர்த்துகின்றனர்.",
    "Der Jüngling ist gekommen, schön gekleidet, umhüllt. Er wird immer herrlicher, während er geboren wird. Ihn erheben die Weisen, die Dichter, sinnend, mit gottzugewandtem Geist.",
    "The youth has come, well clothed, wrapped around. He becomes ever more glorious as he is born. The wise poets, thoughtful, with minds turned to the gods, lift him up.",
    "Le jeune homme est venu, bien vêtu, enveloppé. Il devient toujours plus glorieux en naissant. Les sages poètes, réfléchis, l'esprit tourné vers les dieux, l'élèvent.",
    "El joven ha venido, bien vestido, envuelto. Se vuelve cada vez más glorioso al nacer. Los sabios poetas, meditativos, con la mente vuelta a los dioses, lo elevan."),
e=X("ரிக் வேதம் 3.8.4. யூப ஸ்தம்பத்தைப் பற்றியது; ‘நல்ல ஆடை’ என்ற சொல்லால் பூஜையில் வஸ்திரம் (ஆடை) சமர்ப்பிக்கும்போது ஓதப்படுகிறது. உபநயனத்திலும் இது ஓதப்படுகிறது.",
    "Ṛgveda 3.8.4. Ursprünglich über den Opferpfosten; wegen „schön gekleidet“ beim Darbringen des Gewandes (Vastra) in der Puja rezitiert. Auch bei der Upanayana-Weihe gebräuchlich.",
    "Ṛgveda 3.8.4. Originally about the sacrificial post; because of “well clothed” it is chanted when cloth (vastra) is offered in the puja. Also used at the upanayana.",
    "Ṛgveda 3.8.4. À l'origine sur le poteau sacrificiel ; à cause de « bien vêtu », on le récite lors de l'offrande d'étoffe (vastra) dans la puja. Aussi utilisé à l'upanayana.",
    "Ṛgveda 3.8.4. Originalmente sobre el poste sacrificial; por «bien vestido» se recita al ofrecer la tela (vastra) en la puja. También se usa en el upanayana."),
w=W(("yuvā","இளைஞன்","Jüngling","youth","jeune homme","joven"),
    ("suvāsāḥ","நல்ல ஆடை அணிந்தவன்","schön gekleidet","well clothed","bien vêtu","bien vestido"),
    ("parivītaḥ","சூழப்பட்டவன்","umhüllt","wrapped around","enveloppé","envuelto"),
    ("śreyān","மேலும் சிறந்தவன்","herrlicher","more glorious","plus glorieux","más glorioso"),
    ("unnayanti","உயர்த்துகின்றனர்","sie erheben","they lift up","ils élèvent","elevan")))

C[84] = dict(
t=X("மண்ணே, நூறு கைகளுடைய கருப்பு வராகனால் நீ மேலே எடுக்கப்பட்டாய். நான் செய்த தீய செயலின் பாவத்தை அழி. மண்ணே, நீ பிரம்மாவால் அளிக்கப்பட்டவள், காஸ்யபரால் மந்திரிக்கப்பட்டவள். மண்ணே, எனக்கு வளம் தா; எல்லாம் உன்னில் நிலைத்துள்ளது. மண்ணே, எல்லாம் நிலைத்தவளே, என் துன்பத்தை நீக்கு; உன்னால் அழிக்கப்பட்ட பாவத்துடன் நான் உயர்ந்த நிலையை அடைவேனாக.",
    "Du bist emporgehoben vom schwarzen, hundertarmigen Eber, o Erde; vernichte meine Sünde, das Böse, das ich getan habe. Erde, von Brahmā gegeben bist du, von Kaśyapa geweiht. Erde, gib mir Gedeihen; in dir ruht alles. Erde, du Grund von allem, treibe es von mir fort; durch dich ist die Sünde getilgt, so gehe ich zum höchsten Ziel.",
    "You were lifted up by the black, hundred-armed boar, O earth; destroy my sin, the wrong I have done. Earth, you are given by Brahmā, consecrated by Kaśyapa. Earth, give me nourishment; everything rests in you. Earth, foundation of all, drive it away from me; with sin destroyed by you, I go to the highest goal.",
    "Tu as été soulevée par le sanglier noir aux cent bras, ô terre ; détruis mon péché, le mal que j'ai fait. Terre, tu es donnée par Brahmā, consacrée par Kaśyapa. Terre, donne-moi la prospérité ; tout repose en toi. Terre, fondement de tout, chasse-le loin de moi ; le péché détruit par toi, je vais au but suprême.",
    "Fuiste levantada por el jabalí negro de cien brazos, oh tierra; destruye mi pecado, el mal que he hecho. Tierra, eres dada por Brahmā, consagrada por Kaśyapa. Tierra, dame prosperidad; todo descansa en ti. Tierra, fundamento de todo, aléjalo de mí; destruido el pecado por ti, voy a la meta suprema."),
e=X("தைத்திரீய ஆரண்யகம் 10.1 (மஹாநாராயண உபநிஷத், ம்ருத்திகா ஸ்நானம்). புனித மண்ணைத் தன்மீது பூசித் தூய்மையாகும்போது ஓதப்படுகிறது; பூஜைக்கு முன் சுத்திக்காக. வரைவு.",
    "Taittirīya Āraṇyaka 10.1 (Mahānārāyaṇa Upaniṣad, Bad mit Erde). Gesprochen, wenn man sich mit heiliger Erde reinigt; als Reinigung vor der Puja. Entwurf.",
    "Taittirīya Āraṇyaka 10.1 (Mahānārāyaṇa Upaniṣad, bathing with earth). Spoken when one purifies oneself with holy earth; as purification before the puja. Draft.",
    "Taittirīya Āraṇyaka 10.1 (Mahānārāyaṇa Upaniṣad, bain de terre). Dit lorsqu'on se purifie avec la terre sacrée ; purification avant la puja. Brouillon.",
    "Taittirīya Āraṇyaka 10.1 (Mahānārāyaṇa Upaniṣad, baño con tierra). Se dice al purificarse con tierra sagrada; purificación antes de la puja. Borrador."),
w=W(("uddhṛtā","மேலே எடுக்கப்பட்டவள்","emporgehoben","lifted up","soulevée","levantada"),
    ("varāheṇa","வராகனால்","vom Eber","by the boar","par le sanglier","por el jabalí"),
    ("mṛttike","மண்ணே","o Erde","O earth","ô terre","oh tierra"),
    ("pāpam","பாவம்","Sünde","sin","péché","pecado"),
    ("paramāṃ gatim","உயர்ந்த நிலை","höchstes Ziel","highest goal","but suprême","meta suprema")))

C[86] = dict(
t=X("செல்வத்துக்காகப் பிறந்தான், செல்வத்துக்காகவே வெளிப்பட்டான்; போற்றுபவர்களுக்குச் செல்வத்தையும் வலிமையையும் தருகிறான். செல்வத்தை அணிந்தவர்கள் அமிர்தத்தை அடைந்தனர்; அளவாகச் செல்பவனின் துணைவர்களின் கூடுதல் உண்மையாகிறது.",
    "Zum Glanz geboren, zum Glanz ist er hervorgegangen; Glanz und Lebenskraft schenkt er den Sängern. In Glanz gekleidet erlangten sie Unsterblichkeit; wahr werden die Zusammenkünfte dessen, der gemessen schreitet.",
    "Born for glory, for glory he came forth; glory and vigour he gives to the singers. Clothed in glory they attained immortality; the gatherings of him who moves in measure come true.",
    "Né pour la gloire, pour la gloire il est apparu ; gloire et vigueur il donne aux chantres. Vêtus de gloire, ils ont atteint l'immortalité ; les assemblées de celui qui avance avec mesure deviennent vraies.",
    "Nacido para la gloria, para la gloria surgió; gloria y vigor da a los cantores. Vestidos de gloria alcanzaron la inmortalidad; las asambleas del que avanza con medida se vuelven verdaderas."),
e=X("ரிக் வேதம் 9.94.4. ‘ஸ்ரீ’ (செல்வம், பொலிவு) என்ற சொல் ஐந்து முறை வருகிறது; பூஜையில் ஆபரணம் அல்லது அலங்காரத்துக்கு ஓதப்படலாம்.",
    "Ṛgveda 9.94.4. Das Wort „śrī“ (Glanz, Glück) erscheint fünfmal; in der Puja vermutlich beim Darbringen von Schmuck oder beim Schmücken.",
    "Ṛgveda 9.94.4. The word “śrī” (glory, fortune) appears five times; in the puja probably when ornaments are offered or the deity is adorned.",
    "Ṛgveda 9.94.4. Le mot « śrī » (gloire, fortune) apparaît cinq fois ; dans la puja, sans doute lors de l'offrande de parures ou de la décoration.",
    "Ṛgveda 9.94.4. La palabra «śrī» (gloria, fortuna) aparece cinco veces; en la puja probablemente al ofrecer adornos o al adornar a la deidad."),
w=W(("śriye","செல்வத்துக்காக","zum Glanz","for glory","pour la gloire","para la gloria"),
    ("jaritṛbhyaḥ","போற்றுபவர்களுக்கு","den Sängern","to the singers","aux chantres","a los cantores"),
    ("vasānāḥ","அணிந்தவர்கள்","gekleidet","clothed","vêtus","vestidos"),
    ("amṛtatvam","அமிர்தத்தன்மை","Unsterblichkeit","immortality","immortalité","inmortalidad"),
    ("satyāḥ","உண்மையானவை","wahr","true","vraies","verdaderas")))

C[88] = dict(
t=X("இறுதியில் பூர்ணாஹுதியை அளிக்கிறான். பூர்ணாஹுதி என்பது எல்லாமே; எல்லாவற்றையும் அவன் அடைகிறான். மேலும் இந்தப் பூமியே பூர்ணாஹுதி; அவன் இதிலேயே நிலைபெறுகிறான்.",
    "Als Letztes bringt er die Vollopfergabe dar. Die Vollgabe ist das Ganze; das Ganze erlangt er. Und diese Erde ist die Vollgabe; auf ihr steht er fest.",
    "Last of all he offers the full oblation. The full oblation is the whole; the whole he attains. And this earth is the full oblation; on her he stands firm.",
    "En dernier il offre l'oblation complète. L'oblation complète est le tout ; le tout il l'obtient. Et cette terre est l'oblation complète ; sur elle il se tient ferme.",
    "Por último ofrece la oblación completa. La oblación completa es el todo; el todo alcanza. Y esta tierra es la oblación completa; sobre ella se afirma."),
e=X("தைத்திரீய பிராமணப் பகுதி. பூஜையின் அல்லது ஹோமத்தின் நிறைவில் அளிக்கப்படும் ‘பூர்ணாஹுதி’யின் பொருள். நினைவிலிருந்து, ஸ்வரங்கள் இல்லை.",
    "Taittirīya-Brāhmaṇa-Prosa. Sie erklärt die „Pūrṇāhuti“, die Vollgabe am Ende von Puja oder Homa. Aus dem Gedächtnis, ohne Svaras.",
    "Taittirīya Brāhmaṇa prose. It explains the “pūrṇāhuti”, the full offering at the end of the puja or homa. From memory, without svaras.",
    "Prose du Taittirīya Brāhmaṇa. Elle explique la « pūrṇāhuti », l'offrande complète à la fin de la puja ou du homa. De mémoire, sans svaras.",
    "Prosa del Taittirīya Brāhmaṇa. Explica la «pūrṇāhuti», la ofrenda completa al final de la puja o del homa. De memoria, sin svaras."),
w=W(("pūrṇāhutim","பூர்ணாஹுதி","Vollgabe","full oblation","oblation complète","oblación completa"),
    ("uttamām","இறுதியான","letzte","last","dernière","última"),
    ("sarvam","எல்லாம்","das Ganze","the whole","le tout","el todo"),
    ("iyam","இந்த (பூமி)","diese (Erde)","this (earth)","celle-ci (la terre)","esta (tierra)"),
    ("pratitiṣṭhati","நிலைபெறுகிறான்","steht fest","stands firm","se tient ferme","se afirma")))

# ---- 91–100 ----
C[92] = dict(
t=X("அவர்கள் உண்டு மகிழ்ந்தனர்; அன்புக்குரியவர்கள் தங்கள் உடலை அசைத்தனர். ஒளிவீசும் அறிஞர்கள் புதிய சிந்தனையால் போற்றினர். இந்திரா, இப்போது உன் இரு குதிரைகளைப் பூட்டு.",
    "Sie haben gegessen und sich erfreut, die Lieben haben sich geschüttelt. Die selbstleuchtenden Sänger lobten mit neuestem Gedanken. Schirr nun, Indra, deine beiden Falben an.",
    "They have eaten and rejoiced; the dear ones have shaken themselves. The self-luminous singers praised with newest thought. Now yoke your two bay horses, Indra.",
    "Ils ont mangé et se sont réjouis ; les bien-aimés se sont secoués. Les chantres lumineux ont loué par la pensée la plus neuve. Attelle maintenant, Indra, tes deux chevaux bais.",
    "Han comido y se han alegrado; los queridos se han sacudido. Los cantores luminosos alabaron con el pensamiento más nuevo. Unce ahora, Indra, tus dos caballos bayos."),
e=X("ரிக் வேதம் 1.82.2. ‘அவர்கள் உண்டு மகிழ்ந்தனர்’ – அதனால் நைவேத்தியத்துக்குப் பின் ஓதப்படுகிறது: இறைவன் உணவை ஏற்று மகிழ்ந்தான் என்ற பொருளில்.",
    "Ṛgveda 1.82.2. „Sie haben gegessen und sich erfreut“ – darum nach dem Naivedya rezitiert: Gott hat die Speise angenommen und sich gefreut.",
    "Ṛgveda 1.82.2. “They have eaten and rejoiced” – so it is chanted after the naivedya: God has accepted the food and is pleased.",
    "Ṛgveda 1.82.2. « Ils ont mangé et se sont réjouis » – on le récite donc après le naivedya : Dieu a accepté la nourriture et s'en réjouit.",
    "Ṛgveda 1.82.2. «Han comido y se han alegrado»: por eso se recita después del naivedya; Dios ha aceptado el alimento y se alegra."),
w=W(("akṣan","உண்டனர்","sie haben gegessen","they have eaten","ils ont mangé","han comido"),
    ("amīmadanta","மகிழ்ந்தனர்","sie erfreuten sich","they rejoiced","ils se sont réjouis","se alegraron"),
    ("viprāḥ","அறிஞர்கள்","die Sänger","the singers","les chantres","los cantores"),
    ("naviṣṭhayā matī","புதிய சிந்தனையால்","mit neuestem Gedanken","with newest thought","par la pensée la plus neuve","con el pensamiento más nuevo"),
    ("yojā harī","குதிரைகளைப் பூட்டு","schirr die Falben an","yoke the bays","attelle les bais","unce los bayos")))

C[94] = dict(
t=X("தேவனான சவிதாவின் தூண்டுதலில், அஸ்வினிகளின் கைகளாலும், பூஷனின் கைகளாலும் (உன்னை எடுக்கிறேன்).",
    "Auf Antrieb des Gottes Savitṛ, mit den Armen der Aśvins, mit den Händen Pūṣans (nehme ich dich).",
    "At the impulse of the god Savitṛ, with the arms of the Aśvins, with the hands of Pūṣan (I take you).",
    "Sur l'impulsion du dieu Savitṛ, avec les bras des Aśvins, avec les mains de Pūṣan (je te prends).",
    "Por impulso del dios Savitṛ, con los brazos de los Aśvins, con las manos de Pūṣan (te tomo)."),
e=X("தைத்திரீய சம்ஹிதை 1.1.4 முதலியவை. யாகத்தில் எந்தப் பொருளையும் கையில் எடுக்கும்போது சொல்லப்படும் சூத்திரம்: ‘என் கை அல்ல, தேவர்களின் கைகள் செயல்படுகின்றன.’ பூஜையில் பொருட்களை எடுக்கும்போது.",
    "Taittirīya Saṃhitā 1.1.4 u. ö. Die Formel beim Ergreifen jedes Gegenstandes im Opfer: „Nicht meine Hand – die Hände der Götter handeln.“ In der Puja beim Aufnehmen der Gaben.",
    "Taittirīya Saṃhitā 1.1.4 and elsewhere. The formula for taking up any object in the sacrifice: “Not my hand – the hands of the gods act.” In the puja when picking up the offerings.",
    "Taittirīya Saṃhitā 1.1.4 et ailleurs. La formule pour prendre tout objet dans le sacrifice : « Ce n'est pas ma main – ce sont les mains des dieux qui agissent. » Dans la puja, en prenant les offrandes.",
    "Taittirīya Saṃhitā 1.1.4 y otros lugares. La fórmula para tomar cualquier objeto en el sacrificio: «No es mi mano: actúan las manos de los dioses». En la puja, al tomar las ofrendas."),
w=W(("devasya savituḥ","தேவன் சவிதாவின்","des Gottes Savitṛ","of the god Savitṛ","du dieu Savitṛ","del dios Savitṛ"),
    ("prasave","தூண்டுதலில்","auf Antrieb","at the impulse","sur l'impulsion","por impulso"),
    ("aśvinoḥ bāhubhyām","அஸ்வினிகளின் கைகளால்","mit den Armen der Aśvins","with the arms of the Aśvins","avec les bras des Aśvins","con los brazos de los Aśvins"),
    ("pūṣṇaḥ hastābhyām","பூஷனின் கைகளால்","mit Pūṣans Händen","with Pūṣan's hands","avec les mains de Pūṣan","con las manos de Pūṣan")))

C[95] = dict(
t=X("இருளுக்கு அப்பால் உயர்ந்த ஒளியைக் கண்டு, தேவர்களில் தேவனான சூரியனை, மிக உயர்ந்த ஒளியை நாங்கள் அடைந்தோம்.",
    "Über die Finsternis hinaus das höhere Licht schauend, sind wir zur Sonne gelangt, dem Gott unter den Göttern, zum höchsten Licht.",
    "Beholding the higher light beyond the darkness, we have come to the sun, god among gods, to the highest light.",
    "Contemplant au-delà des ténèbres la lumière plus haute, nous sommes parvenus au soleil, dieu parmi les dieux, à la lumière suprême.",
    "Contemplando más allá de la oscuridad la luz superior, hemos llegado al sol, dios entre los dioses, a la luz suprema."),
e=X("ரிக் வேதம் 1.50.10; தைத்திரீய சம்ஹிதை. இருளிலிருந்து ஒளிக்கு; பூஜையில் கற்பூர ஆரத்தி அல்லது சூரியனை வணங்கும்போது ஓதப்படுகிறது.",
    "Ṛgveda 1.50.10; Taittirīya Saṃhitā. Aus der Finsternis zum Licht; in der Puja beim Kampferlicht oder bei der Verehrung der Sonne.",
    "Ṛgveda 1.50.10; Taittirīya Saṃhitā. From darkness to light; in the puja with the camphor light or when honouring the sun.",
    "Ṛgveda 1.50.10 ; Taittirīya Saṃhitā. Des ténèbres à la lumière ; dans la puja, avec la lumière de camphre ou en honorant le soleil.",
    "Ṛgveda 1.50.10; Taittirīya Saṃhitā. De la oscuridad a la luz; en la puja con la luz de alcanfor o al honrar al sol."),
w=W(("tamasaḥ pari","இருளுக்கு அப்பால்","über die Finsternis hinaus","beyond the darkness","au-delà des ténèbres","más allá de la oscuridad"),
    ("paśyantaḥ","காண்கின்றவர்களாய்","schauend","beholding","contemplant","contemplando"),
    ("jyotir uttaram","உயர்ந்த ஒளி","höheres Licht","higher light","lumière plus haute","luz superior"),
    ("aganma","அடைந்தோம்","wir sind gelangt","we have come","nous sommes parvenus","hemos llegado"),
    ("uttamam","மிக உயர்ந்த","höchstes","highest","suprême","suprema")))

C[96] = dict(
t=X("நூலை நெய்பவனாக, உலகின் ஒளியைப் பின்தொடர்ந்து செல்; அறிவால் அமைக்கப்பட்ட ஒளிமயமான பாதைகளைக் காப்பாய். பாடுபவர்களின் வேலையை முடிச்சின்றி நெய்யுங்கள்; மனுவாக இரு, தெய்வீக மக்களை உருவாக்கு.",
    "Den Faden spinnend, folge dem Licht des Raumes; schütze die lichten Pfade, die mit Weisheit gebahnt sind. Webt ohne Knoten das Werk der Sänger; sei Manu, bringe das göttliche Geschlecht hervor.",
    "Spinning the thread, follow the light of the sky; guard the luminous paths made by wisdom. Weave without knots the work of the singers; be Manu, bring forth the divine race.",
    "Filant le fil, suis la lumière de l'espace ; garde les chemins lumineux tracés par la sagesse. Tissez sans nœud l'œuvre des chantres ; sois Manu, fais naître la race divine.",
    "Hilando el hilo, sigue la luz del espacio; guarda los caminos luminosos trazados por la sabiduría. Tejed sin nudos la obra de los cantores; sé Manu, haz nacer la raza divina."),
e=X("ரிக் வேதம் 10.53.6. நெசவு என்ற உருவகம்; பூஜையில் யஜ்ஞோபவீதம் (பூணூல்) அல்லது வஸ்திரம் சமர்ப்பிக்கும்போது ஓதப்படலாம். ‘மனுர்பவ’ – மனிதனாக இரு – என்பது புகழ்பெற்ற வாக்கியம்.",
    "Ṛgveda 10.53.6. Das Bild des Webens; in der Puja vermutlich beim Darbringen der heiligen Schnur (Yajñopavīta) oder des Gewandes. „Manur bhava“ – sei Mensch – ist ein berühmter Ausspruch.",
    "Ṛgveda 10.53.6. The image of weaving; in the puja probably when the sacred thread (yajñopavīta) or cloth is offered. “Manur bhava” – be human – is a famous phrase.",
    "Ṛgveda 10.53.6. L'image du tissage ; dans la puja, sans doute lors de l'offrande du cordon sacré (yajñopavīta) ou de l'étoffe. « Manur bhava » – sois humain – est une parole célèbre.",
    "Ṛgveda 10.53.6. La imagen del tejido; en la puja probablemente al ofrecer el cordón sagrado (yajñopavīta) o la tela. «Manur bhava» – sé humano – es una frase célebre."),
w=W(("tantum tanvan","நூலை நெய்து","den Faden spinnend","spinning the thread","filant le fil","hilando el hilo"),
    ("rajasaḥ bhānum","உலகின் ஒளி","Licht des Raumes","light of the sky","lumière de l'espace","luz del espacio"),
    ("anulbaṇam","முடிச்சின்றி","ohne Knoten","without knots","sans nœud","sin nudos"),
    ("manur bhava","மனுவாக இரு","sei Manu, sei Mensch","be Manu, be human","sois Manu, sois humain","sé Manu, sé humano"),
    ("daivyaṃ janam","தெய்வீக மக்கள்","göttliches Geschlecht","divine race","race divine","raza divina")))

C[97] = dict(
t=X("நெய்யை அவர்கள் விரும்பினர்; நெய் அவனுடைய பிறப்பிடம்; நெய்யில் அவன் வசிக்கிறான்; நெய் அவனுடைய இருப்பிடம். உன் இயல்பின்படி (தேவர்களை) அழைத்து வா, மகிழ்வி; காளையே, ‘ஸ்வாஹா’ சொல்லப்பட்ட காணிக்கையைக் கொண்டு செல்.",
    "Ghee haben sie begehrt; Ghee ist sein Schoss; im Ghee ist er gegründet; Ghee ist seine Stätte. Nach deiner Art bring sie herbei, erfreue sie; trage, o Stier, die mit „svāhā“ geweihte Gabe.",
    "Ghee they desired; ghee is his womb; in ghee he rests; ghee is his abode. According to your nature bring them here, delight them; carry, O bull, the offering consecrated with “svāhā”.",
    "Le ghee, ils l'ont désiré ; le ghee est sa matrice ; dans le ghee il repose ; le ghee est sa demeure. Selon ta nature, amène-les, réjouis-les ; porte, ô taureau, l'offrande consacrée par « svāhā ».",
    "El ghee lo desearon; el ghee es su matriz; en el ghee descansa; el ghee es su morada. Según tu naturaleza, tráelos, alégralos; lleva, oh toro, la ofrenda consagrada con «svāhā»."),
e=X("ரிக் வேதம் 2.3.11. அக்னிக்கும் நெய்க்கும் உள்ள தொடர்பு; பூஜையில் நெய் அபிஷேகம், தீபம் அல்லது ஹோமத்துக்கு ஓதப்படலாம்.",
    "Ṛgveda 2.3.11. Über Agni und das Ghee; in der Puja vermutlich beim Ghee-Abhiṣeka, beim Licht oder beim Homa.",
    "Ṛgveda 2.3.11. About Agni and ghee; in the puja probably for the ghee abhiṣeka, the lamp or the homa.",
    "Ṛgveda 2.3.11. Sur Agni et le ghee ; dans la puja, sans doute pour l'abhiṣeka au ghee, la lampe ou le homa.",
    "Ṛgveda 2.3.11. Sobre Agni y el ghee; en la puja probablemente para el abhiṣeka con ghee, la lámpara o el homa."),
w=W(("ghṛtam","நெய்","Ghee","ghee","ghee","ghee"),
    ("mimikṣire","விரும்பினர்","sie begehrten","they desired","ils ont désiré","desearon"),
    ("yoniḥ","பிறப்பிடம்","Schoss","womb","matrice","matriz"),
    ("dhāma","இருப்பிடம்","Stätte","abode","demeure","morada"),
    ("svāhākṛtam","ஸ்வாஹா சொல்லப்பட்ட","mit svāhā geweiht","consecrated with svāhā","consacré par svāhā","consagrado con svāhā")))

C[99] = dict(
t=X("காப்பவனான இந்திரனை, உதவுபவனான இந்திரனை, ஒவ்வொரு அழைப்பிலும் எளிதில் வருபவனான வீர இந்திரனை, வல்லமை மிக்கவனும் பலரால் அழைக்கப்படுபவனுமான இந்திரனை அழைக்கிறேன். வள்ளலான இந்திரன் எங்களுக்கு நலம் தரட்டும்.",
    "Indra den Retter, Indra den Helfer, den bei jedem Ruf leicht Gerufenen, den Helden Indra, den Mächtigen, Vielgerufenen rufe ich an. Der freigebige Indra schenke uns Heil.",
    "Indra the rescuer, Indra the helper, the hero easily called at every call, the mighty, much-invoked Indra I call. May bountiful Indra grant us well-being.",
    "Indra le sauveur, Indra l'aide, le héros facile à appeler à chaque appel, le puissant Indra maintes fois invoqué, je l'appelle. Que le généreux Indra nous accorde le bien-être.",
    "A Indra el salvador, a Indra el ayudante, al héroe fácil de llamar en cada llamada, al poderoso Indra muy invocado, lo llamo. Que el generoso Indra nos conceda bienestar."),
e=X("ரிக் வேதம் 6.47.11; தைத்திரீய சம்ஹிதை 1.6.12. இந்திரனின் பாதுகாப்பை வேண்டுவது; பூஜையில் கிழக்குத் திசையின் காவலரை (இந்திரன்) வணங்கும்போது ஓதப்படலாம்.",
    "Ṛgveda 6.47.11; Taittirīya Saṃhitā 1.6.12. Bitte um Indras Schutz; in der Puja vermutlich bei der Verehrung des Hüters des Ostens (Indra).",
    "Ṛgveda 6.47.11; Taittirīya Saṃhitā 1.6.12. A prayer for Indra's protection; in the puja probably when honouring the guardian of the east (Indra).",
    "Ṛgveda 6.47.11 ; Taittirīya Saṃhitā 1.6.12. Une prière pour la protection d'Indra ; dans la puja, sans doute lors de l'hommage au gardien de l'est (Indra).",
    "Ṛgveda 6.47.11; Taittirīya Saṃhitā 1.6.12. Una plegaria por la protección de Indra; en la puja probablemente al honrar al guardián del este (Indra)."),
w=W(("trātāram","காப்பவனை","den Retter","the rescuer","le sauveur","al salvador"),
    ("avitāram","உதவுபவனை","den Helfer","the helper","l'aide","al ayudante"),
    ("havehave","ஒவ்வொரு அழைப்பிலும்","bei jedem Ruf","at every call","à chaque appel","en cada llamada"),
    ("puruhūtam","பலரால் அழைக்கப்படுபவனை","den Vielgerufenen","the much-invoked","le maintes fois invoqué","al muy invocado"),
    ("svasti","நலம்","Heil","well-being","bien-être","bienestar")))

C[100] = dict(
t=X("அக்னியே, அறிந்தவனான நீ, வருண தேவனின் கோபத்தை எங்களிடமிருந்து நீக்குவாயாக. மிகச் சிறந்த வழிபாட்டாளனும், சிறந்த சுமப்பவனும், ஒளிவீசுபவனுமான நீ, எல்லாப் பகைமைகளிலிருந்தும் எங்களை விடுவிப்பாயாக.",
    "Du, Agni, der Kundige, wende von uns den Zorn des Gottes Varuṇa ab. Als bester Opferer, bester Träger, Leuchtender, befreie uns von aller Feindschaft.",
    "You, Agni, the knowing one, turn away from us the anger of the god Varuṇa. Best of sacrificers, best of bearers, shining one, free us from all hostility.",
    "Toi, Agni, qui sais, détourne de nous la colère du dieu Varuṇa. Meilleur des sacrifiants, meilleur porteur, toi qui flamboies, libère-nous de toute hostilité.",
    "Tú, Agni, el que sabe, aparta de nosotros la ira del dios Varuṇa. El mejor de los oferentes, el mejor portador, resplandeciente, líbranos de toda hostilidad."),
e=X("ரிக் வேதம் 4.1.4; தைத்திரீய சம்ஹிதை 2.5.12. பிழைகளுக்கு மன்னிப்பு வேண்டும் மந்திரம்; பூஜையின் இறுதியில் குறைகளை நீக்க ஓதப்படலாம்.",
    "Ṛgveda 4.1.4; Taittirīya Saṃhitā 2.5.12. Eine Bitte um Vergebung von Fehlern; vermutlich gegen Ende der Puja, um Mängel zu tilgen.",
    "Ṛgveda 4.1.4; Taittirīya Saṃhitā 2.5.12. A prayer for forgiveness of faults; probably near the end of the puja to remove shortcomings.",
    "Ṛgveda 4.1.4 ; Taittirīya Saṃhitā 2.5.12. Une prière pour le pardon des fautes ; sans doute vers la fin de la puja pour effacer les manques.",
    "Ṛgveda 4.1.4; Taittirīya Saṃhitā 2.5.12. Una plegaria de perdón por las faltas; probablemente hacia el final de la puja para borrar las carencias."),
w=W(("vidvān","அறிந்தவன்","der Kundige","the knowing one","qui sait","el que sabe"),
    ("heḍaḥ","கோபம்","Zorn","anger","colère","ira"),
    ("ava yāsisīṣṭhāḥ","நீக்குவாயாக","wende ab","turn away","détourne","aparta"),
    ("dveṣāṃsi","பகைமைகள்","Feindschaften","hostilities","hostilités","hostilidades"),
    ("pra mumugdhi","விடுவி","befreie","free","libère","libera")))
