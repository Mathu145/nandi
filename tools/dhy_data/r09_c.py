def L(ta, de, en, fr, es): return {"ta": ta, "de": de, "en": en, "fr": fr, "es": es}
def W(word, ta, de, en, fr, es): return [word, L(ta, de, en, fr, es)]

# Häufige Wörter der Viṣṇu-Verse
def _kare(): return W("kare", "கையில்", "in der Hand", "in the hand", "dans la main", "en la mano")
def _kara(): return W("kara", "கையில்", "in der Hand", "in the hand", "dans la main", "en la mano")
def _vu(): return W("vāmordhva", "இடது மேல்", "oben links", "upper left", "en haut à gauche", "superior izquierda")
def _vc(): return W("vāmocca", "இடது மேல்", "oben links", "upper left", "en haut à gauche", "superior izquierda")
def _va(): return W("vāmādhaḥ", "இடது கீழ்", "unten links", "lower left", "en bas à gauche", "inferior izquierda")
def _du(): return W("dakṣordhva", "வலது மேல்", "oben rechts", "upper right", "en haut à droite", "superior derecha")
def _dc(): return W("dakṣocca", "வலது மேல்", "oben rechts", "upper right", "en haut à droite", "superior derecha")
def _da(): return W("dakṣādhaḥ", "வலது கீழ்", "unten rechts", "lower right", "en bas à droite", "inferior derecha")
def _sk(): return W("śaṅkhaṃ", "சங்கை", "die Muschel", "the conch", "la conque", "la caracola")
def _ckm(): return W("cakraṃ", "சக்கரத்தை", "den Diskus", "the discus", "le disque", "el disco")
def _pdm(): return W("padmaṃ", "தாமரையை", "den Lotos", "the lotus", "le lotus", "el loto")
def _pk(): return W("padmakam", "தாமரையை", "den Lotos", "the lotus", "le lotus", "el loto")
def _gdm(): return W("gadāṃ", "கதையை", "die Keule", "the mace", "la massue", "la maza")
def _gdn(): return W("gadā", "கதை", "die Keule", "the mace", "la massue", "la maza")
def _ca(): return W("ca", "மேலும்", "und", "and", "et", "y")
def _ccb(): return W("cakra śaṅkha gadābjabhṛt", "சக்கரம், சங்கு, கதை, தாமரை ஏந்தியவர்", "Diskus, Muschel, Keule und Lotos tragend", "bearing discus, conch, mace and lotus", "portant disque, conque, massue et lotus", "que lleva disco, caracola, maza y loto")

C = {
 219: {
  "t": L(
   "திரிவிக்கிரமர் சிவந்த நிறத்தவர், சங்கு, சக்கரம், கதை, தாமரை ஏந்தியவர்; கிரீடம், மாலை, தோள்வளை, குண்டலங்களால் ஒளிர்கிறார்; இடது கீழ் கையில் சங்கு, வலது கீழ் கையில் தாமரை, வலது மேல் கையில் கதை, இடது மேல் கையில் சக்கரம் ஏந்தியவரை (தியானிக்க வேண்டும்).",
   "Trivikrama ist von roter Farbe und trägt Muschel, Diskus, Keule und Lotos; er strahlt mit Krone, Halskette, Oberarmreifen und Ohrringen; in der unteren linken Hand die Muschel, unten rechts den Lotos, in der oberen rechten Hand die Keule und oben links den Diskus tragend.",
   "Trivikrama is red in colour and bears conch, discus, mace and lotus; he shines with crown, necklace, armlets and earrings; in the lower left hand the conch, in the lower right the lotus, in the upper right hand the mace, and in the upper left holding the discus.",
   "Trivikrama est de couleur rouge et porte conque, disque, massue et lotus ; il resplendit de sa couronne, de son collier, de ses bracelets de bras et de ses boucles d'oreilles ; dans la main inférieure gauche la conque, en bas à droite le lotus, dans la main supérieure droite la massue, et en haut à gauche tenant le disque.",
   "Trivikrama es de color rojo y lleva caracola, disco, maza y loto; resplandece con corona, collar, brazaletes y pendientes; en la mano inferior izquierda la caracola, abajo a la derecha el loto, en la mano superior derecha la maza, y arriba a la izquierda sosteniendo el disco."),
  "e": L(
   "இது விஷ்ணுவின் நாமங்களில் ஒன்றான திரிவிக்கிரமரின் (மூன்று அடிகளால் உலகை அளந்தவர்) தியானம்: சிவந்த நிறம், கிரீடம் முதலிய அணிகள், நான்கு கைகளில் ஆயுதங்களின் இடம் கூறப்படுகிறது. அச்சில் „vāmordhvaḥ ga“ என உள்ளது; இங்கு „vāmordhvaga“ (இடது மேலில் உள்ள) எனப் படிக்கப்பட்டது, இது உறுதியில்லை.",
   "Dhyāna des Trivikrama, eines der Namen Viṣṇus (der die Welt mit drei Schritten durchmass): rote Farbe, Krone und Schmuck, dazu der Platz der vier Attribute in den Händen. Der Druck hat „vāmordhvaḥ ga“; hier als „vāmordhvaga“ („oben links befindlich“) gelesen, das ist nicht sicher.",
   "Dhyāna of Trivikrama, one of the names of Viṣṇu (he who measured the world in three strides): red colour, crown and ornaments, and the place of the four attributes in the hands. The print has “vāmordhvaḥ ga”; here read as “vāmordhvaga” (“placed upper left”), which is not certain.",
   "Dhyāna de Trivikrama, l'un des noms de Viṣṇu (celui qui mesura le monde en trois pas) : couleur rouge, couronne et parures, et la place des quatre attributs dans les mains. L'imprimé a « vāmordhvaḥ ga » ; lu ici « vāmordhvaga » (« situé en haut à gauche »), ce qui n'est pas certain.",
   "Dhyāna de Trivikrama, uno de los nombres de Viṣṇu (el que midió el mundo en tres pasos): color rojo, corona y adornos, y el lugar de los cuatro atributos en las manos. La impresión tiene «vāmordhvaḥ ga»; aquí se lee «vāmordhvaga» («situado arriba a la izquierda»), lo cual no es seguro."),
  "w": [
   W("trivikramo", "திரிவிக்கிரமர்", "Trivikrama", "Trivikrama", "Trivikrama", "Trivikrama"),
   W("rakta varṇaḥ", "சிவந்த நிறத்தவர்", "von roter Farbe", "red in colour", "de couleur rouge", "de color rojo"),
   W("śaṅkha cakra gadābjabhṛt", "சங்கு, சக்கரம், கதை, தாமரை ஏந்தியவர்", "Muschel, Diskus, Keule und Lotos tragend", "bearing conch, discus, mace and lotus", "portant conque, disque, massue et lotus", "que lleva caracola, disco, maza y loto"),
   W("kirīṭa hāra keyūra kuṇḍalaiś", "கிரீடம், மாலை, தோள்வளை, குண்டலங்களால்", "mit Krone, Halskette, Oberarmreifen und Ohrringen", "with crown, necklace, armlets and earrings", "avec couronne, collier, bracelets de bras et boucles d'oreilles", "con corona, collar, brazaletes y pendientes"),
   _ca(),
   W("virājate", "ஒளிர்கிறார்", "strahlt", "shines", "resplendit", "resplandece"),
   _va(), _kare(), _sk(),
   _da(), _kara(), _pk(),
   _du(), _kare(), _gdm(), _ca(),
   W("vāmordhvaga", "இடது மேலில் உள்ள", "oben links befindlich", "placed upper left", "situé en haut à gauche", "situado arriba a la izquierda"),
   W("cakra dhāriṇam", "சக்கரத்தை ஏந்தியவரை", "den Diskus tragend", "holding the discus", "tenant le disque", "que sostiene el disco"),
  ]},
 220: {
  "t": L(
   "வாமனர் முல்லைப் பூ போன்ற வெண்ணிறத்தவர், வெண்டாமரை போல் நீண்ட கண்களை உடையவர்; இவர் கைகளில் சங்கு, கதை, சக்கரம், தாமரை ஆகியவற்றைத் தாங்குகிறார்; வலது கீழ் கையில் சங்கு, வலது மேல் கையில் சக்கரம், இடது மேல் கையில் கதை, இடது கீழ் கையில் தாமரை.",
   "Vāmana sei weiss wie Jasmin (kunda), mit Augen lang wie weisse Lotosblüten; er trägt in seinen Armen Muschel, Keule, Diskus und Lotos; in der unteren rechten Hand die Muschel, in der oberen rechten Hand den Diskus, in der oberen linken Hand die Keule und unten links den Lotos.",
   "Vāmana is to be white like jasmine (kunda), with eyes long like white lotuses; he bears in his arms conch, mace, discus and lotus; in the lower right hand the conch, in the upper right hand the discus, in the upper left hand the mace, and in the lower left the lotus.",
   "Vāmana est blanc comme le jasmin (kunda), aux yeux allongés comme des lotus blancs ; il porte en ses bras conque, massue, disque et lotus ; dans la main inférieure droite la conque, dans la main supérieure droite le disque, dans la main supérieure gauche la massue, et en bas à gauche le lotus.",
   "Vāmana es blanco como el jazmín (kunda), con ojos alargados como lotos blancos; lleva en sus brazos caracola, maza, disco y loto; en la mano inferior derecha la caracola, en la mano superior derecha el disco, en la mano superior izquierda la maza, y abajo a la izquierda el loto."),
  "e": L(
   "இது விஷ்ணுவின் நாமமான வாமனரின் (குள்ள வடிவினர்) தியானம்: முல்லை போன்ற வெண்மை, தாமரைக் கண்கள், நான்கு ஆயுதங்களின் இடம் கூறப்படுகிறது. அச்சில் „bibhatyasau“ என உள்ளது; „bibharty asau“ (இவர் தாங்குகிறார்) எனத் திருத்தப்பட்டது. கடைசிச் சொல்லின் பின் உள்ள மிகை விசர்க்கமும் நீக்கப்பட்டது.",
   "Dhyāna des Vāmana, eines der Namen Viṣṇus (der Zwerggestaltige): jasminweiss, mit Lotosaugen; der Vers nennt den Platz der vier Attribute. Der Druck hat „bibhatyasau“; korrigiert zu „bibharty asau“ („er trägt“). Ein überzähliger Visarga nach dem letzten Wort (padmakamḥ) ist weggelassen.",
   "Dhyāna of Vāmana, one of the names of Viṣṇu (the dwarf-formed one): white as jasmine, with lotus eyes; the verse names the place of the four attributes. The print has “bibhatyasau”; corrected to “bibharty asau” (“he bears”). A superfluous visarga after the last word (padmakamḥ) is dropped.",
   "Dhyāna de Vāmana, l'un des noms de Viṣṇu (celui à forme de nain) : blanc comme le jasmin, aux yeux de lotus ; le vers indique la place des quatre attributs. L'imprimé a « bibhatyasau » ; corrigé en « bibharty asau » (« il porte »). Un visarga superflu après le dernier mot (padmakamḥ) est supprimé.",
   "Dhyāna de Vāmana, uno de los nombres de Viṣṇu (el de forma de enano): blanco como el jazmín, con ojos de loto; el verso indica el lugar de los cuatro atributos. La impresión tiene «bibhatyasau»; corregido a «bibharty asau» («él lleva»). Se omite un visarga sobrante tras la última palabra (padmakamḥ)."),
  "w": [
   W("vāmanaḥ", "வாமனர்", "Vāmana", "Vāmana", "Vāmana", "Vāmana"),
   W("kunda varṇaḥ", "முல்லை நிறத்தவர்", "jasminfarben (weiss)", "jasmine-coloured (white)", "couleur de jasmin (blanc)", "de color de jazmín (blanco)"),
   W("syāt", "ஆவார்", "sei", "is to be", "soit", "sea"),
   W("puṇḍarīkāyatekṣaṇaḥ", "வெண்டாமரை போல் நீண்ட கண்களை உடையவர்", "mit Augen lang wie weisse Lotosblüten", "with eyes long like white lotuses", "aux yeux allongés comme des lotus blancs", "con ojos alargados como lotos blancos"),
   W("dorbhiś", "கைகளால்", "mit den Armen", "with his arms", "de ses bras", "con sus brazos"),
   _sk(), _gdm(), _ckm(), _pdm(),
   W("caiva", "மேலும்", "und auch", "and also", "et aussi", "y también"),
   W("bibharty", "தாங்குகிறார்", "trägt", "bears", "porte", "lleva"),
   W("asau", "இவர்", "er", "he", "il", "él"),
   _da(), _kare(), _sk(),
   _dc(), _kare(), _ckm(),
   _vc(), _kare(), _gdm(), _ca(),
   _va(), _kara(), _pk(),
  ]},
 221: {
  "t": L(
   "ஸ்ரீதரர் வெண்டாமரை போன்ற ஒளியுடையவர், சக்கரம், சங்கு, கதை, தாமரை ஏந்தியவர்; செந்தாமரைக் கண்களை உடையவர், முத்து மணிகளால் அணிசெய்யப்பட்டவர்; இடது கீழ் கையில் சங்கு, வலது கீழ் கையில் தாமரை, வலது மேல் கையில் சக்கரம், இடது மேல் கையில் கதை.",
   "Śrīdhara glänzt wie ein weisser Lotos und trägt Diskus, Muschel, Keule und Lotos; er hat Augen wie rote Lotosblüten und ist mit Perlen geschmückt; in der unteren linken Hand die Muschel, den Lotos in der unteren rechten Hand, in der oberen rechten Hand den Diskus und in der oberen linken Hand die Keule.",
   "Śrīdhara shines like a white lotus and bears discus, conch, mace and lotus; he has eyes like red lotuses and is adorned with pearls; in the lower left hand the conch, the lotus in the lower right hand, in the upper right hand the discus, and in the upper left hand the mace.",
   "Śrīdhara brille comme un lotus blanc et porte disque, conque, massue et lotus ; il a des yeux comme des lotus rouges et est paré de perles ; dans la main inférieure gauche la conque, le lotus dans la main inférieure droite, dans la main supérieure droite le disque, et dans la main supérieure gauche la massue.",
   "Śrīdhara brilla como un loto blanco y lleva disco, caracola, maza y loto; tiene ojos como lotos rojos y está adornado con perlas; en la mano inferior izquierda la caracola, el loto en la mano inferior derecha, en la mano superior derecha el disco, y en la mano superior izquierda la maza."),
  "e": L(
   "இது விஷ்ணுவின் நாமமான ஸ்ரீதரரின் (ஸ்ரீ எனும் லக்ஷ்மியைத் தாங்குபவர்) தியானம்: வெண்டாமரை ஒளி, செந்தாமரைக் கண்கள், முத்து அணிகள், நான்கு ஆயுதங்களின் இடம். அச்சில் „muktāma“ என ஒரு அசை குறைவாக உள்ளது; பொருளுக்கும் யாப்புக்கும் ஏற்ப „muktāmaṇi“ (முத்து மணி) எனத் திருத்தப்பட்டது; „muktādāma“ (முத்து மாலை) என்பதும் இயலும், இது உறுதியில்லை.",
   "Dhyāna des Śrīdhara, eines der Namen Viṣṇus („der Śrī trägt“, d. h. Lakṣmī): Glanz eines weissen Lotos, rote Lotosaugen, Perlenschmuck und der Platz der vier Attribute. Der Druck hat „muktāma“, eine Silbe zu wenig; nach Sinn und Versmass zu „muktāmaṇi“ („Perlen“) ergänzt; ebenso möglich wäre „muktādāma“ („Perlenkette“), das ist nicht sicher.",
   "Dhyāna of Śrīdhara, one of the names of Viṣṇu (“bearer of Śrī”, i.e. Lakṣmī): the radiance of a white lotus, red lotus eyes, pearl ornaments and the place of the four attributes. The print has “muktāma”, one syllable short; completed to “muktāmaṇi” (“pearls”) by sense and metre; “muktādāma” (“pearl garland”) would also be possible, so this is not certain.",
   "Dhyāna de Śrīdhara, l'un des noms de Viṣṇu (« porteur de Śrī », c'est-à-dire Lakṣmī) : éclat d'un lotus blanc, yeux de lotus rouge, parures de perles et place des quatre attributs. L'imprimé a « muktāma », une syllabe de moins ; complété en « muktāmaṇi » (« perles ») selon le sens et le mètre ; « muktādāma » (« guirlande de perles ») serait aussi possible, ce n'est donc pas certain.",
   "Dhyāna de Śrīdhara, uno de los nombres de Viṣṇu («portador de Śrī», es decir, Lakṣmī): brillo de un loto blanco, ojos de loto rojo, adornos de perlas y el lugar de los cuatro atributos. La impresión tiene «muktāma», con una sílaba de menos; completado como «muktāmaṇi» («perlas») por el sentido y el metro; también sería posible «muktādāma» («guirnalda de perlas»), por lo que no es seguro."),
  "w": [
   W("śrīdharaḥ", "ஸ்ரீதரர்", "Śrīdhara", "Śrīdhara", "Śrīdhara", "Śrīdhara"),
   W("puṇḍarīkābhaḥ", "வெண்டாமரை போன்ற ஒளியுடையவர்", "glänzend wie ein weisser Lotos", "shining like a white lotus", "brillant comme un lotus blanc", "que brilla como un loto blanco"),
   _ccb(),
   W("raktāravinda nayano", "செந்தாமரைக் கண்களை உடையவர்", "mit Augen wie rote Lotosblüten", "with eyes like red lotuses", "aux yeux comme des lotus rouges", "con ojos como lotos rojos"),
   W("muktāmaṇi vibhūṣitaḥ", "முத்து மணிகளால் அணிசெய்யப்பட்டவர்", "mit Perlen geschmückt", "adorned with pearls", "paré de perles", "adornado con perlas"),
   _va(), _kare(), _sk(),
   _pdm(),
   _da(),
   W("hastake", "கையில்", "in der Hand", "in the hand", "dans la main", "en la mano"),
   _du(), _kare(), _ckm(),
   _vc(), _kare(), _gdn(),
  ]},
 222: {
  "t": L(
   "ஹ்ருஷீகேசர் மின்னல் நிறத்தவர், சக்கரம், சங்கு, கதை, தாமரை ஏந்தியவர்; சிவந்த மாலையும் ஆடையும் அணிந்தவர், வெண்டாமரையைக் காதணியாக உடையவர்; இடது கீழ் கையில் சங்கு, தாமரை, வலது கீழ் கையில் கதை; வலது மேல் கையில் சக்கரம், இடது மேல் தாமரை, „dhadā“ (பொருள் தெளிவில்லை).",
   "Hṛṣīkeśa hat die Farbe des Blitzes und trägt Diskus, Muschel, Keule und Lotos; er trägt rote Kränze und Gewänder und einen weissen Lotos als Ohrschmuck; in der unteren linken Hand die Muschel, den Lotos, in der unteren rechten Hand die Keule; in der oberen rechten Hand den Diskus, oben links den Lotos, „dhadā“ (Bedeutung unklar).",
   "Hṛṣīkeśa has the colour of lightning and bears discus, conch, mace and lotus; he wears red garlands and garments and a white lotus as ear ornament; in the lower left hand the conch, the lotus, in the lower right hand the mace; in the upper right hand the discus, upper left the lotus, “dhadā” (meaning unclear).",
   "Hṛṣīkeśa a la couleur de l'éclair et porte disque, conque, massue et lotus ; il porte guirlandes et vêtements rouges et un lotus blanc comme ornement d'oreille ; dans la main inférieure gauche la conque, le lotus, dans la main inférieure droite la massue ; dans la main supérieure droite le disque, en haut à gauche le lotus, « dhadā » (sens obscur).",
   "Hṛṣīkeśa tiene el color del relámpago y lleva disco, caracola, maza y loto; lleva guirnaldas y vestidos rojos y un loto blanco como adorno de oreja; en la mano inferior izquierda la caracola, el loto, en la mano inferior derecha la maza; en la mano superior derecha el disco, arriba a la izquierda el loto, «dhadā» (sentido poco claro)."),
  "e": L(
   "இது விஷ்ணுவின் நாமமான ஹ்ருஷீகேசரின் (புலன்களின் தலைவர்) தியானம்: மின்னல் நிறம், சிவந்த மாலையும் ஆடையும், வெண்டாமரைக் காதணி. அச்சில் ஆயுதங்களின் இடம் முரண்படுகிறது: தாமரை இருமுறை வருகிறது; கடைசிச் சொல் „dhadā“ அறியப்பட்ட சொல் அல்ல (ஒருவேளை „gadā“ - கதை என்பதன் அச்சுப்பிழை). ஆகவே கைகளின் பகிர்வு உறுதியில்லை.",
   "Dhyāna des Hṛṣīkeśa, eines der Namen Viṣṇus (Herr der Sinne): blitzfarben, mit roten Kränzen und Gewändern und einem weissen Lotos als Ohrschmuck. Die Verteilung der Attribute ist im Druck widersprüchlich: der Lotos steht zweimal, und das letzte Wort „dhadā“ ist kein bekanntes Wort (vielleicht ein Druckfehler für „gadā“, Keule). Die Zuordnung zu den Händen ist darum nicht sicher.",
   "Dhyāna of Hṛṣīkeśa, one of the names of Viṣṇu (lord of the senses): lightning-coloured, with red garlands and garments and a white lotus as ear ornament. The distribution of the attributes is contradictory in the print: the lotus appears twice, and the last word “dhadā” is not a known word (perhaps a misprint for “gadā”, mace). The assignment to the hands is therefore not certain.",
   "Dhyāna de Hṛṣīkeśa, l'un des noms de Viṣṇu (seigneur des sens) : couleur d'éclair, guirlandes et vêtements rouges, un lotus blanc comme ornement d'oreille. La répartition des attributs est contradictoire dans l'imprimé : le lotus apparaît deux fois, et le dernier mot « dhadā » n'est pas un mot connu (peut-être une coquille pour « gadā », massue). L'attribution aux mains n'est donc pas certaine.",
   "Dhyāna de Hṛṣīkeśa, uno de los nombres de Viṣṇu (señor de los sentidos): color de relámpago, guirnaldas y vestidos rojos y un loto blanco como adorno de oreja. La distribución de los atributos es contradictoria en la impresión: el loto aparece dos veces y la última palabra «dhadā» no es una palabra conocida (quizá una errata por «gadā», maza). Por eso la asignación a las manos no es segura."),
  "w": [
   W("vidyud varṇo", "மின்னல் நிறத்தவர்", "von der Farbe des Blitzes", "of the colour of lightning", "de la couleur de l'éclair", "del color del relámpago"),
   W("hṛṣīkeśaḥ", "ஹ்ருஷீகேசர்", "Hṛṣīkeśa", "Hṛṣīkeśa", "Hṛṣīkeśa", "Hṛṣīkeśa"),
   _ccb(),
   W("rakta mālyāmbara dharaḥ", "சிவந்த மாலையும் ஆடையும் அணிந்தவர்", "rote Kränze und Gewänder tragend", "wearing red garlands and garments", "portant guirlandes et vêtements rouges", "que lleva guirnaldas y vestidos rojos"),
   W("puṇḍarīkāvataṃsakaḥ", "வெண்டாமரையைக் காதணியாக உடையவர்", "mit einem weissen Lotos als Ohrschmuck", "with a white lotus as ear ornament", "avec un lotus blanc comme ornement d'oreille", "con un loto blanco como adorno de oreja"),
   _va(), _kare(), _sk(), _pdm(),
   _da(), _kare(), _gdn(),
   _du(), _kare(), _ckm(),
   _vu(), _pdm(),
   W("dhadā", "(பொருள் தெளிவில்லை; ஒருவேளை கதை)", "(unklar; vielleicht Keule)", "(unclear; perhaps mace)", "(obscur ; peut-être massue)", "(poco claro; quizá maza)"),
  ]},
 223: {
  "t": L(
   "இந்திரநீல மணி போன்ற ஒளியுடையவரை, சக்கரம், சங்கு, தாமரை, கதை ஏந்தியவரை; பத்மநாபர் மஞ்சள் ஆடை அணிந்தவர், பலவண்ண மாலைகளும் நறுமணப் பூச்சும் உடையவர்; வலது கீழ் கையில் சங்கு, வலது மேல் கையில் தாமரை, இடது மேல் கையில் சக்கரம், இடது கீழ் கையில் கதை.",
   "Ihn, der dem Saphir (indranīla) gleicht, der Diskus, Muschel, Lotos und Keule trägt: Padmanābha ist gelb gekleidet, mit bunten Kränzen und Salben; in der unteren rechten Hand die Muschel, oben rechts den Lotos, in der oberen linken Hand den Diskus und in der unteren linken Hand die Keule.",
   "Him who resembles the sapphire (indranīla), who bears discus, conch, lotus and mace: Padmanābha is clad in yellow, with many-coloured garlands and unguents; in the lower right hand the conch, upper right the lotus, in the upper left hand the discus, and in the lower left hand the mace.",
   "Celui qui ressemble au saphir (indranīla), qui porte disque, conque, lotus et massue : Padmanābha est vêtu de jaune, avec des guirlandes et des onguents de toutes couleurs ; dans la main inférieure droite la conque, en haut à droite le lotus, dans la main supérieure gauche le disque, et dans la main inférieure gauche la massue.",
   "Aquel que se asemeja al zafiro (indranīla), que lleva disco, caracola, loto y maza: Padmanābha viste de amarillo, con guirnaldas y ungüentos de muchos colores; en la mano inferior derecha la caracola, arriba a la derecha el loto, en la mano superior izquierda el disco, y en la mano inferior izquierda la maza."),
  "e": L(
   "இது விஷ்ணுவின் நாமமான பத்மநாபரின் (நாபியில் தாமரை உடையவர்) தியானம்: இந்திரநீல மணி போன்ற நீல ஒளி, மஞ்சள் ஆடை, பலவண்ண மாலைகள், நான்கு ஆயுதங்களின் இடம். முதல் வரி இரண்டாம் வேற்றுமையிலும் இரண்டாம் வரி முதல் வேற்றுமையிலும் உள்ளன; அச்சில் உள்ளபடியே.",
   "Dhyāna des Padmanābha, eines der Namen Viṣṇus (mit dem Lotos im Nabel): saphirblau, gelb gekleidet, mit bunten Kränzen, dazu der Platz der vier Attribute. Zeile 1 steht im Akkusativ, Zeile 2 im Nominativ; so im Druck.",
   "Dhyāna of Padmanābha, one of the names of Viṣṇu (with the lotus in his navel): sapphire-blue, clad in yellow, with many-coloured garlands, and the place of the four attributes. Line 1 is in the accusative, line 2 in the nominative; so in the print.",
   "Dhyāna de Padmanābha, l'un des noms de Viṣṇu (au lotus dans le nombril) : bleu saphir, vêtu de jaune, avec des guirlandes de toutes couleurs, et la place des quatre attributs. La ligne 1 est à l'accusatif, la ligne 2 au nominatif ; ainsi dans l'imprimé.",
   "Dhyāna de Padmanābha, uno de los nombres de Viṣṇu (con el loto en el ombligo): azul zafiro, vestido de amarillo, con guirnaldas de muchos colores, y el lugar de los cuatro atributos. La línea 1 está en acusativo, la línea 2 en nominativo; así en la impresión."),
  "w": [
   W("indranīla nibhaṃ", "இந்திரநீல மணி போன்றவரை", "dem Saphir gleich", "resembling the sapphire", "semblable au saphir", "semejante al zafiro"),
   W("cakraṃ", "சக்கரம்", "Diskus", "discus", "disque", "disco"),
   W("śaṅkha padma gadādharam", "சங்கு, தாமரை, கதை ஏந்தியவரை", "Muschel, Lotos und Keule tragend", "bearing conch, lotus and mace", "portant conque, lotus et massue", "que lleva caracola, loto y maza"),
   W("padmanābhaḥ", "பத்மநாபர்", "Padmanābha", "Padmanābha", "Padmanābha", "Padmanābha"),
   W("pītavāsaḥ", "மஞ்சள் ஆடை அணிந்தவர்", "gelb gekleidet", "clad in yellow", "vêtu de jaune", "vestido de amarillo"),
   W("citra mālyānulepanaḥ", "பலவண்ண மாலைகளும் நறுமணப் பூச்சும் உடையவர்", "mit bunten Kränzen und Salben", "with many-coloured garlands and unguents", "aux guirlandes et onguents de toutes couleurs", "con guirnaldas y ungüentos de muchos colores"),
   _da(), _kare(), _sk(),
   _du(), _kara(), _pk(),
   _vu(), _kare(), _ckm(),
   _va(), _kare(), _gdn(),
  ]},
 224: {
  "t": L(
   "தாமோதரரை, மகாதேவரை, கருநிற வடிவினரை; வலது மேல் கையில் சங்கு, இடது மேல் கையில் கதை, வலது கீழ் கையில் தாமரை, இடது (கீழ்) கையில் சக்கரம் ஏந்தியவரை; மஞ்சள் ஆடை உடையவரை, அகன்ற கண்களை உடையவரை, பல ரத்தினங்களால் அணிசெய்யப்பட்டவரை (தியானிக்க வேண்டும்).",
   "Dāmodara, den grossen Gott, von dunkler Gestalt; in der oberen rechten Hand die Muschel, in der oberen linken Hand die Keule, in der unteren rechten Hand den Lotos und links (unten) den Diskus tragend; gelb gekleidet, mit grossen Augen, mit vielerlei Edelsteinen geschmückt.",
   "Dāmodara, the great god, of dark form; in the upper right hand the conch, in the upper left hand the mace, in the lower right hand the lotus, and on the left (below) holding the discus; clad in yellow, large-eyed, adorned with many kinds of jewels.",
   "Dāmodara, le grand dieu, de forme sombre ; dans la main supérieure droite la conque, dans la main supérieure gauche la massue, dans la main inférieure droite le lotus, et à gauche (en bas) tenant le disque ; vêtu de jaune, aux grands yeux, paré de pierreries de toutes sortes.",
   "Dāmodara, el gran dios, de forma oscura; en la mano superior derecha la caracola, en la mano superior izquierda la maza, en la mano inferior derecha el loto, y a la izquierda (abajo) sosteniendo el disco; vestido de amarillo, de grandes ojos, adornado con joyas de muchas clases."),
  "e": L(
   "இது விஷ்ணுவின் நாமமான தாமோதரரின் (இடுப்பில் கயிற்றால் கட்டப்பட்டவர்) தியானம்: கருநிறம், மஞ்சள் ஆடை, அகன்ற கண்கள், ரத்தின அணிகள், நான்கு ஆயுதங்களின் இடம். அச்சில் „dāmodharaṃ“ என உள்ளது; „dāmodaraṃ“ எனத் திருத்தப்பட்டது.",
   "Dhyāna des Dāmodara, eines der Namen Viṣṇus (mit einem Strick um den Leib): dunkelfarben, gelb gekleidet, grossäugig, mit Edelsteinschmuck, dazu der Platz der vier Attribute. Der Druck hat „dāmodharaṃ“; korrigiert zu „dāmodaraṃ“.",
   "Dhyāna of Dāmodara, one of the names of Viṣṇu (with a rope round his waist): dark-coloured, clad in yellow, large-eyed, with jewelled ornaments, and the place of the four attributes. The print has “dāmodharaṃ”; corrected to “dāmodaraṃ”.",
   "Dhyāna de Dāmodara, l'un des noms de Viṣṇu (une corde autour de la taille) : de couleur sombre, vêtu de jaune, aux grands yeux, paré de joyaux, et la place des quatre attributs. L'imprimé a « dāmodharaṃ » ; corrigé en « dāmodaraṃ ».",
   "Dhyāna de Dāmodara, uno de los nombres de Viṣṇu (con una cuerda alrededor de la cintura): de color oscuro, vestido de amarillo, de grandes ojos, con adornos de joyas, y el lugar de los cuatro atributos. La impresión tiene «dāmodharaṃ»; corregido a «dāmodaraṃ»."),
  "w": [
   W("dāmodaraṃ", "தாமோதரரை", "Dāmodara", "Dāmodara", "Dāmodara", "Dāmodara"),
   W("mahādevaṃ", "மகாதேவரை", "den grossen Gott", "the great god", "le grand dieu", "el gran dios"),
   W("śyāma varṇa svarūpakam", "கருநிற வடிவினரை", "von dunkler Gestalt", "of dark form", "de forme sombre", "de forma oscura"),
   _du(), _kare(), _sk(),
   _vu(), _kare(), _gdn(),
   _da(), _kare(), _pdm(),
   W("vāme", "இடது (கையில்)", "links", "on the left", "à gauche", "a la izquierda"),
   W("cakrañ", "சக்கரம்", "den Diskus", "the discus", "le disque", "el disco"),
   _ca(),
   W("dhāriṇam", "ஏந்தியவரை", "tragend", "holding", "tenant", "que sostiene"),
   W("pīta vastraṃ", "மஞ்சள் ஆடை உடையவரை", "gelb gekleidet", "clad in yellow", "vêtu de jaune", "vestido de amarillo"),
   W("viśālākṣaṃ", "அகன்ற கண்களை உடையவரை", "mit grossen Augen", "large-eyed", "aux grands yeux", "de grandes ojos"),
   W("nānā ratna vibhūṣitam", "பல ரத்தினங்களால் அணிசெய்யப்பட்டவரை", "mit vielerlei Edelsteinen geschmückt", "adorned with many kinds of jewels", "paré de pierreries de toutes sortes", "adornado con joyas de muchas clases"),
  ]},
 225: {
  "t": L(
   "எரியும் நெருப்பு போன்ற தோற்றமுடையவரை, சிங்க முகமும் மனித உடலும் உடையவரை; கோரைப் பற்களால் அச்சம் தரும் முகமுடையவரை, அசையும் நாக்கால் மிகவும் பயங்கரமானவரை; வட்ட முகமுடையவரை, சடையுடையவரை, சினமுற்றவரை, ஆலீட நிலையில் நிற்பவரை, பருத்த மார்புடையவரை; கதையும் சக்கரமும் ஏந்திய தேவனான நரசிம்மப் பெருமானை வணங்க வேண்டும்.",
   "Ihn, der aussieht wie loderndes Feuer, mit Löwengesicht und Menschengestalt; mit einem durch Fangzähne schrecklichen Antlitz, mit zuckender Zunge, überaus furchterregend; mit rundem Gesicht, mit Flechten, zornig, in der Ālīḍha-Stellung, mit breiter Brust; den Gott, der Keule und Diskus trägt, den Herrn Nṛsiṃha soll man verehren.",
   "Him who looks like blazing fire, with lion's face and human form; with a face terrible with fangs, with darting tongue, exceedingly fearsome; round-faced, with matted locks, wrathful, in the ālīḍha stance, broad-chested; the god who bears mace and discus, the lord Nṛsiṃha, one should worship.",
   "Celui qui a l'aspect d'un feu flamboyant, au visage de lion et à forme humaine ; au visage terrible de crocs, à la langue frémissante, extrêmement effrayant ; au visage rond, aux cheveux nattés, courroucé, dans la posture ālīḍha, à la large poitrine ; le dieu qui porte massue et disque, le seigneur Nṛsiṃha, on doit le vénérer.",
   "Aquel que parece fuego ardiente, con rostro de león y forma humana; con un rostro terrible por los colmillos, con lengua agitada, sumamente temible; de rostro redondo, con cabellos enmarañados, airado, en la postura ālīḍha, de pecho ancho; al dios que lleva maza y disco, al señor Nṛsiṃha, se debe venerar."),
  "e": L(
   "இது நரசிம்மரின் (பாதி மனிதர், பாதி சிங்கம்) தியானம்: நெருப்பு போன்ற ஒளி, சிங்க முகம், கோரைப் பற்கள், அசையும் நாக்கு, சடை, ஆலீட நிலை (ஒரு காலை முன்வைத்த போர் நிலை), கதையும் சக்கரமும். அச்சுப்பிழைகள் திருத்தப்பட்டன: „daṃṣṭākarāḍa“ → „daṃṣṭrā karāla“, „krūddham“ → „kruddham“, „gadacakra“ → „gadā cakra“; „ālīḍhaṃ“, „narātmakam“ ஆகியவை அச்சுப் படத்திலிருந்து பொருளுக்கு ஏற்பப் படிக்கப்பட்டன, இவை முழு உறுதியில்லை.",
   "Dhyāna des Nṛsiṃha (halb Mensch, halb Löwe): feuergleich, mit Löwengesicht, Fangzähnen, zuckender Zunge, Flechten, in der Ālīḍha-Stellung (Kampfstellung mit vorgestelltem Bein), mit Keule und Diskus. Druckfehler korrigiert: „daṃṣṭākarāḍa“ → „daṃṣṭrā karāla“, „krūddham“ → „kruddham“, „gadacakra“ → „gadā cakra“. „ālīḍhaṃ“ und „narātmakam“ sind nach Seitenbild und Sinn gelesen und nicht ganz sicher.",
   "Dhyāna of Nṛsiṃha (half man, half lion): fire-like, with lion's face, fangs, darting tongue, matted locks, in the ālīḍha stance (fighting stance with one leg forward), with mace and discus. Misprints corrected: “daṃṣṭākarāḍa” → “daṃṣṭrā karāla”, “krūddham” → “kruddham”, “gadacakra” → “gadā cakra”. “ālīḍhaṃ” and “narātmakam” are read from the page image and the sense and are not fully certain.",
   "Dhyāna de Nṛsiṃha (mi-homme, mi-lion) : semblable au feu, au visage de lion, aux crocs, à la langue frémissante, aux cheveux nattés, dans la posture ālīḍha (posture de combat, une jambe en avant), avec massue et disque. Coquilles corrigées : « daṃṣṭākarāḍa » → « daṃṣṭrā karāla », « krūddham » → « kruddham », « gadacakra » → « gadā cakra ». « ālīḍhaṃ » et « narātmakam » sont lus d'après l'image de la page et le sens, et ne sont pas entièrement sûrs.",
   "Dhyāna de Nṛsiṃha (mitad hombre, mitad león): semejante al fuego, con rostro de león, colmillos, lengua agitada, cabellos enmarañados, en la postura ālīḍha (postura de combate con una pierna adelantada), con maza y disco. Erratas corregidas: «daṃṣṭākarāḍa» → «daṃṣṭrā karāla», «krūddham» → «kruddham», «gadacakra» → «gadā cakra». «ālīḍhaṃ» y «narātmakam» se leen según la imagen de la página y el sentido, y no son del todo seguros."),
  "w": [
   W("jvalad agni samākāraṃ", "எரியும் நெருப்பு போன்ற தோற்றமுடையவரை", "aussehend wie loderndes Feuer", "looking like blazing fire", "à l'aspect d'un feu flamboyant", "que parece fuego ardiente"),
   W("siṃha vaktraṃ", "சிங்க முகமுடையவரை", "mit Löwengesicht", "lion-faced", "au visage de lion", "con rostro de león"),
   W("narātmakam", "மனித உடலுடையவரை", "mit Menschengestalt", "of human form", "à forme humaine", "de forma humana"),
   W("daṃṣṭrā karāla vadanaṃ", "கோரைப் பற்களால் அச்சம் தரும் முகமுடையவரை", "mit durch Fangzähne schrecklichem Antlitz", "with a face terrible with fangs", "au visage terrible de crocs", "con rostro terrible por los colmillos"),
   W("lola jihvā subhīṣaṇam", "அசையும் நாக்கால் மிகவும் பயங்கரமானவரை", "mit zuckender Zunge überaus furchterregend", "exceedingly fearsome with darting tongue", "extrêmement effrayant à la langue frémissante", "sumamente temible con lengua agitada"),
   W("vṛttāsyaṃ", "வட்ட முகமுடையவரை", "mit rundem Gesicht", "round-faced", "au visage rond", "de rostro redondo"),
   W("jaṭilaṃ", "சடையுடையவரை", "mit Flechten", "with matted locks", "aux cheveux nattés", "con cabellos enmarañados"),
   W("kruddham", "சினமுற்றவரை", "zornig", "wrathful", "courroucé", "airado"),
   W("ālīḍhaṃ", "ஆலீட நிலையில் நிற்பவரை", "in der Ālīḍha-Stellung", "in the ālīḍha stance", "dans la posture ālīḍha", "en la postura ālīḍha"),
   W("pīna vakṣasam", "பருத்த மார்புடையவரை", "mit breiter Brust", "broad-chested", "à la large poitrine", "de pecho ancho"),
   W("gadā cakra dharaṃ", "கதையும் சக்கரமும் ஏந்தியவரை", "Keule und Diskus tragend", "bearing mace and discus", "portant massue et disque", "que lleva maza y disco"),
   W("devaṃ", "தேவனை", "den Gott", "the god", "le dieu", "al dios"),
   W("nṛsiṃhaṃ", "நரசிம்மரை", "Nṛsiṃha", "Nṛsiṃha", "Nṛsiṃha", "Nṛsiṃha"),
   W("praṇamet", "வணங்க வேண்டும்", "soll man verehren", "one should worship", "on doit vénérer", "se debe venerar"),
   W("prabhum", "பெருமானை", "den Herrn", "the lord", "le seigneur", "al señor"),
  ]},
 226: {
  "t": L(
   "இளைஞர், மலர்ந்த முகமுடையவர், சிங்கம் போன்ற தோள்களும் சிவந்த கண்களும் உடையவர்; முழங்கால் வரை நீண்ட கைகளுடன், அம்பும் வில்லும் ஏந்தியவராக ராமரை (உருவமைக்க) வேண்டும். (பலராமர்:) பால் போன்ற வெண்ணிறத்தவரை, மாவீரரை, இரு கைகளும் இரு கண்களும் உடையவரை, எல்லா நல்லிலக்கணங்களும் பொருந்தியவரை, கலப்பையும் உலக்கையும் ஏந்தியவரை (தியானிக்க வேண்டும்).",
   "Jung, mit heiterem Antlitz, mit Löwenschultern und rötlichen Augen, mit bis zu den Knien reichenden Armen, Pfeil und Bogen tragend: so ist Rāma darzustellen. (Balarāma:) Ihn, milchweiss, den grossen Helden, zweiarmig und zweiäugig, mit allen guten Merkmalen versehen, Pflug und Mörserkeule tragend.",
   "Young, with a serene face, lion-shouldered and with reddish eyes, with arms reaching to the knees, bearing arrow and bow: thus is Rāma to be represented. (Balarāma:) Him, milk-white, the great hero, two-armed and two-eyed, endowed with all good marks, holding plough and pestle.",
   "Jeune, au visage serein, aux épaules de lion et aux yeux rougeâtres, aux bras descendant jusqu'aux genoux, portant flèche et arc : ainsi doit-on représenter Rāma. (Balarāma :) Lui, blanc comme le lait, le grand héros, à deux bras et deux yeux, doté de tous les bons signes, tenant la charrue et le pilon.",
   "Joven, de rostro sereno, con hombros de león y ojos rojizos, con brazos que llegan a las rodillas, que lleva flecha y arco: así se ha de representar a Rāma. (Balarāma:) A él, blanco como la leche, el gran héroe, de dos brazos y dos ojos, dotado de todas las buenas marcas, que sostiene el arado y la maja."),
  "e": L(
   "இங்கு இரண்டு தியானங்கள் உள்ளன. முதலாவது ராமரின் தியானம் (எண் 226): இளமை, சிங்கத் தோள்கள், முழங்கால் வரை கைகள், வில்லும் அம்பும்; „kartavyaḥ“ (உருவமைக்க வேண்டும்) என்பது இது சிற்ப விதி என்பதைக் காட்டுகிறது. இரண்டாவது பலராமரின் தியானம்: பால் வெண்மை, இரு கைகள், கலப்பையும் உலக்கையும். நூலின் உரைப்பகுதியில் பலராமருக்குத் தனித் தலைப்பு உண்டு, ஆனால் எண் இல்லை (பொருளடக்கத்தில் தனி எண் உண்டு); ஆகவே இங்கு 226 இல் சேர்க்கப்பட்டது.",
   "Hier stehen zwei Dhyānas. Zuerst Rāma (Nr. 226): jung, mit Löwenschultern, Armen bis zu den Knien, Bogen und Pfeil; „kartavyaḥ“ („ist darzustellen“) zeigt, dass es eine Bildvorschrift ist. Dann Balarāma: milchweiss, zweiarmig, mit Pflug und Mörserkeule. Im Haupttext hat Balarāma eine eigene Überschrift, aber keine Nummer (das Inhaltsverzeichnis zählt ihn eigens); darum steht er hier unter 226.",
   "Two dhyānas stand here. First Rāma (no. 226): young, lion-shouldered, arms reaching to the knees, bow and arrow; “kartavyaḥ” (“is to be represented”) shows it is an iconographic rule. Then Balarāma: milk-white, two-armed, with plough and pestle. In the main text Balarāma has his own heading but no number (the table of contents counts him separately); therefore he is placed here under 226.",
   "Deux dhyānas figurent ici. D'abord Rāma (n° 226) : jeune, aux épaules de lion, aux bras jusqu'aux genoux, avec arc et flèche ; « kartavyaḥ » (« doit être représenté ») montre qu'il s'agit d'une règle iconographique. Puis Balarāma : blanc comme le lait, à deux bras, avec la charrue et le pilon. Dans le texte principal, Balarāma a son propre titre mais pas de numéro (la table des matières le compte à part) ; c'est pourquoi il figure ici sous le 226.",
   "Aquí hay dos dhyānas. Primero Rāma (n.º 226): joven, con hombros de león, brazos hasta las rodillas, arco y flecha; «kartavyaḥ» («se ha de representar») muestra que es una regla iconográfica. Después Balarāma: blanco como la leche, de dos brazos, con arado y maja. En el texto principal Balarāma tiene su propio título pero no número (el índice lo cuenta aparte); por eso aparece aquí bajo el 226."),
  "w": [
   W("yuvā", "இளைஞர்", "jung", "young", "jeune", "joven"),
   W("prasanna vadanaṃ", "மலர்ந்த முகமுடையவர்", "mit heiterem Antlitz", "with a serene face", "au visage serein", "de rostro sereno"),
   W("siṃha skandho", "சிங்கம் போன்ற தோள்களுடையவர்", "mit Löwenschultern", "lion-shouldered", "aux épaules de lion", "con hombros de león"),
   W("'ruṇekṣaṇaḥ", "சிவந்த கண்களுடையவர்", "mit rötlichen Augen", "with reddish eyes", "aux yeux rougeâtres", "de ojos rojizos"),
   W("ājānu bāhuḥ", "முழங்கால் வரை நீண்ட கைகளுடையவர்", "mit Armen bis zu den Knien", "with arms reaching to the knees", "aux bras descendant jusqu'aux genoux", "con brazos que llegan a las rodillas"),
   W("kartavyaḥ", "உருவமைக்க வேண்டும்", "ist darzustellen", "is to be represented", "doit être représenté", "se ha de representar"),
   W("rāmo", "ராமர்", "Rāma", "Rāma", "Rāma", "Rāma"),
   W("bāṇa dhanurdharaḥ", "அம்பும் வில்லும் ஏந்தியவர்", "Pfeil und Bogen tragend", "bearing arrow and bow", "portant flèche et arc", "que lleva flecha y arco"),
   W("kṣīra varṇaṃ", "பால் நிறத்தவரை", "milchweiss", "milk-white", "blanc comme le lait", "blanco como la leche"),
   W("mahāvīraṃ", "மாவீரரை", "den grossen Helden", "the great hero", "le grand héros", "el gran héroe"),
   W("dvibhujañ", "இரு கைகளுடையவரை", "zweiarmig", "two-armed", "à deux bras", "de dos brazos"),
   _ca(),
   W("dvilocanam", "இரு கண்களுடையவரை", "zweiäugig", "two-eyed", "à deux yeux", "de dos ojos"),
   W("sarva lakṣaṇa saṃyuktaṃ", "எல்லா நல்லிலக்கணங்களும் பொருந்தியவரை", "mit allen guten Merkmalen versehen", "endowed with all good marks", "doté de tous les bons signes", "dotado de todas las buenas marcas"),
   W("sīraṃ", "கலப்பையை", "den Pflug", "the plough", "la charrue", "el arado"),
   W("musalañ", "உலக்கையை", "die Mörserkeule", "the pestle", "le pilon", "la maja"),
   _ca(),
   W("dhāriṇam", "ஏந்தியவரை", "tragend", "holding", "tenant", "que sostiene"),
  ]},
 227: {
  "t": L(
   "கிருஷ்ண தேவரை, மாவீரரை, ஹம்ஸனை அழித்த தலைவரை; இரு கைகளுடையவர், கருநிறத்தவர், சங்கும் சக்கரமும் ஏந்திய மங்கலமானவரை (தியானிக்க வேண்டும்).",
   "Den Gott Kṛṣṇa, den grossen Helden, den Anführer, der Haṃsa bezwang; zweiarmig, dunkelfarben, den Glückverheissenden, der Muschel und Diskus trägt.",
   "The god Kṛṣṇa, the great hero, the leader who crushed Haṃsa; two-armed, dark-coloured, the auspicious one who bears conch and discus.",
   "Le dieu Kṛṣṇa, le grand héros, le chef qui écrasa Haṃsa ; à deux bras, de couleur sombre, l'auspicieux qui porte conque et disque.",
   "El dios Kṛṣṇa, el gran héroe, el caudillo que aplastó a Haṃsa; de dos brazos, de color oscuro, el auspicioso que lleva caracola y disco."),
  "e": L(
   "இது கிருஷ்ணரின் தியானம்: இரு கைகள், கருநிறம், சங்கும் சக்கரமும். அச்சில் „haṃsamardhana“ என உள்ளது; „mardana“ (அழித்தவர்) எனத் திருத்தப்பட்டது. ஹரிவம்சத்தில் கிருஷ்ணர் ஹம்ஸன் என்ற அரசனை வென்றதாகக் கூறப்படுகிறது; ஆனால் இது „kaṃsa mardana“ (கம்சனை அழித்தவர்) என்பதன் அச்சுப்பிழையாகவும் இருக்கலாம், இது உறுதியில்லை.",
   "Dhyāna des Kṛṣṇa: zweiarmig, dunkelfarben, mit Muschel und Diskus. Der Druck hat „haṃsamardhana“; korrigiert zu „mardana“ („Bezwinger“). Nach dem Harivaṃśa besiegte Kṛṣṇa einen König namens Haṃsa; es kann aber auch ein Druckfehler für „kaṃsa mardana“ („Bezwinger des Kaṃsa“) sein, das ist nicht sicher.",
   "Dhyāna of Kṛṣṇa: two-armed, dark-coloured, with conch and discus. The print has “haṃsamardhana”; corrected to “mardana” (“crusher”). According to the Harivaṃśa Kṛṣṇa defeated a king named Haṃsa; but it may also be a misprint for “kaṃsa mardana” (“crusher of Kaṃsa”), which is not certain.",
   "Dhyāna de Kṛṣṇa : à deux bras, de couleur sombre, avec conque et disque. L'imprimé a « haṃsamardhana » ; corrigé en « mardana » (« celui qui écrase »). Selon le Harivaṃśa, Kṛṣṇa vainquit un roi nommé Haṃsa ; mais ce peut aussi être une coquille pour « kaṃsa mardana » (« celui qui écrasa Kaṃsa »), ce n'est pas certain.",
   "Dhyāna de Kṛṣṇa: de dos brazos, de color oscuro, con caracola y disco. La impresión tiene «haṃsamardhana»; corregido a «mardana» («el que aplasta»). Según el Harivaṃśa, Kṛṣṇa venció a un rey llamado Haṃsa; pero también puede ser una errata por «kaṃsa mardana» («el que aplastó a Kaṃsa»), lo cual no es seguro."),
  "w": [
   W("kṛṣṇa devaṃ", "கிருஷ்ண தேவரை", "den Gott Kṛṣṇa", "the god Kṛṣṇa", "le dieu Kṛṣṇa", "al dios Kṛṣṇa"),
   W("mahāvīraṃ", "மாவீரரை", "den grossen Helden", "the great hero", "le grand héros", "el gran héroe"),
   W("haṃsa mardana", "ஹம்ஸனை அழித்தவர்", "Bezwinger des Haṃsa", "crusher of Haṃsa", "qui écrasa Haṃsa", "que aplastó a Haṃsa"),
   W("nāyakam", "தலைவரை", "den Anführer", "the leader", "le chef", "el caudillo"),
   W("dvibhujaḥ", "இரு கைகளுடையவர்", "zweiarmig", "two-armed", "à deux bras", "de dos brazos"),
   W("śyāma varṇañ", "கருநிறத்தவரை", "dunkelfarben", "dark-coloured", "de couleur sombre", "de color oscuro"),
   _ca(),
   W("śaṅkha cakra dharaṃ", "சங்கும் சக்கரமும் ஏந்தியவரை", "Muschel und Diskus tragend", "bearing conch and discus", "portant conque et disque", "que lleva caracola y disco"),
   W("śubham", "மங்கலமானவரை", "den Glückverheissenden", "the auspicious one", "l'auspicieux", "el auspicioso"),
  ]},
}
