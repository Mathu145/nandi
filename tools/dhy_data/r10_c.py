def L(ta, de, en, fr, es): return {"ta": ta, "de": de, "en": en, "fr": fr, "es": es}
def W(word, ta, de, en, fr, es): return [word, L(ta, de, en, fr, es)]

# Häufige Wörter der Viṣṇu-Verse
def _kare(): return W("kare", "கையில்", "in der Hand", "in the hand", "dans la main", "en la mano")
def _vu(): return W("vāmordhva", "இடது மேல்", "oben links", "upper left", "en haut à gauche", "superior izquierda")
def _vu2(): return W("vāmordhve", "இடது மேல் (கையில்)", "oben links", "in the upper left", "en haut à gauche", "en la superior izquierda")
def _va(): return W("vāmādhaḥ", "இடது கீழ்", "unten links", "lower left", "en bas à gauche", "inferior izquierda")
def _du(): return W("dakṣordhva", "வலது மேல்", "oben rechts", "upper right", "en haut à droite", "superior derecha")
def _du2(): return W("dakṣordhve", "வலது மேல் (கையில்)", "oben rechts", "in the upper right", "en haut à droite", "en la superior derecha")
def _da(): return W("dakṣādhaḥ", "வலது கீழ்", "unten rechts", "lower right", "en bas à droite", "inferior derecha")
def _sk(): return W("śaṅkhaṃ", "சங்கை", "die Muschel", "the conch", "la conque", "la caracola")
def _ck(): return W("cakraṃ", "சக்கரத்தை", "den Diskus", "the discus", "le disque", "el disco")
def _pd(): return W("padmaṃ", "தாமரையை", "den Lotos", "the lotus", "le lotus", "el loto")
def _ga(): return W("gadā", "கதை", "die Keule", "the mace", "la massue", "la maza")
def _gd(): return W("gadādhāriṇam", "கதையை ஏந்தியவனை", "die Keule tragend", "holding the mace", "tenant la massue", "que sostiene la maza")
def _cd(): return W("cakra dhāriṇam", "சக்கரத்தை ஏந்தியவனை", "den Diskus tragend", "holding the discus", "tenant le disque", "que sostiene el disco")
def _sab(): return W("sarvālaṅkāra bhūṣitam", "எல்லா அணிகலன்களாலும் அலங்கரிக்கப்பட்டவனை", "mit allem Schmuck geschmückt", "adorned with all ornaments", "paré de tous les ornements", "adornado con todos los ornamentos")
def _kir(): return W("kirīṭa makuṭa", "கிரீடம் மகுடம்", "Krone und Diadem", "crown and diadem", "couronne et diadème", "corona y diadema")

C = {
 228: {
  "t": L(
   "காவி ஆடை அணிந்தவர், தோளில் சீவரம் (துறவியின் மேலாடை) படிந்தவர், பத்மாசனத்தில் அமர்ந்தவர், இரு கைகள் உடையவர் — இவ்வாறு புத்தர் தியானிக்கத் தக்கவர் என்று கூறப்படுகிறது.",
   "Gehüllt in ein ockerrotes Gewand, die Mönchsrobe (cīvara) an der Schulter, im Lotossitz sitzend, zweiarmig: so ist Buddha zu meditieren, wird gelehrt.",
   "Clad in an ochre-red garment, the monk's robe (cīvara) clinging to his shoulder, seated in the lotus posture, two-armed: thus Buddha is to be meditated upon, it is declared.",
   "Vêtu d'un habit ocre rouge, la robe monastique (cīvara) sur l'épaule, assis en posture du lotus, à deux bras : c'est ainsi que Buddha doit être médité, est-il enseigné.",
   "Vestido con un hábito ocre rojizo, el manto monástico (cīvara) sobre el hombro, sentado en la postura del loto, de dos brazos: así ha de meditarse a Buddha, se enseña."),
  "e": L(
   "இது புத்தரின் தியானம்; இந்நூலில் அவர் விஷ்ணுவின் அவதாரங்களின் வரிசையில், பலராமன், கிருஷ்ணன் ஆகியோருக்குப் பின்னும் கல்கிக்கு முன்னும் வருகிறார். அவர் காவி ஆடை, தோளில் சீவரம் அணிந்து, பத்மாசனத்தில் அமர்ந்த இரு கை வடிவினராக விவரிக்கப்படுகிறார்.",
   "Dhyāna des Buddha; im Buch steht er in der Reihe der Avatāras Viṣṇus, nach Balarāma und Kṛṣṇa und vor Kalki. Er wird zweiarmig beschrieben, in ockerrotem Gewand mit der Mönchsrobe an der Schulter, im Lotossitz.",
   "Dhyāna of the Buddha; in the book he stands in the series of Viṣṇu's avatāras, after Balarāma and Kṛṣṇa and before Kalki. He is described as two-armed, in an ochre-red garment with the monk's robe on his shoulder, seated in the lotus posture.",
   "Dhyāna du Buddha ; dans le livre, il figure dans la série des avatāras de Viṣṇu, après Balarāma et Kṛṣṇa et avant Kalki. Il est décrit à deux bras, vêtu d'un habit ocre rouge, la robe monastique sur l'épaule, assis en posture du lotus.",
   "Dhyāna del Buddha; en el libro figura en la serie de los avatāras de Viṣṇu, después de Balarāma y Kṛṣṇa y antes de Kalki. Se le describe de dos brazos, con un hábito ocre rojizo y el manto monástico sobre el hombro, sentado en la postura del loto."),
  "w": [
   W("kaṣāya vastra", "காவி ஆடையால்", "mit ockerrotem Gewand", "with an ochre-red garment", "d'un habit ocre rouge", "con un hábito ocre rojizo"),
   W("saṃvītaḥ", "போர்த்தப்பட்டவர்", "umhüllt", "clad", "vêtu", "vestido"),
   W("skandha", "தோளில்", "an der Schulter", "on the shoulder", "sur l'épaule", "sobre el hombro"),
   W("saṃsakta", "படிந்த", "anliegend", "clinging", "posée", "adherido"),
   W("cīvaraḥ", "சீவரம் (துறவி மேலாடை) உடையவர்", "mit der Mönchsrobe", "with the monk's robe", "avec la robe monastique", "con el manto monástico"),
   W("padmāsana stho", "பத்மாசனத்தில் அமர்ந்தவர்", "im Lotossitz sitzend", "seated in the lotus posture", "assis en posture du lotus", "sentado en la postura del loto"),
   W("dvibhujo", "இரு கைகள் உடையவர்", "zweiarmig", "two-armed", "à deux bras", "de dos brazos"),
   W("dhyeyo", "தியானிக்கத் தக்கவர்", "zu meditieren", "to be meditated upon", "à méditer", "ha de meditarse"),
   W("buddhaḥ", "புத்தர்", "Buddha", "Buddha", "Buddha", "Buddha"),
   W("prakīrtitaḥ", "என்று கூறப்படுகிறது", "wird gelehrt", "is declared", "est-il enseigné", "se enseña")]},
 229: {
  "t": L(
   "சங்கு, சக்கரம், பாசம், கோடரி, வாள், அம்பு, சூலம், வில், அங்குசம், அக்னி, வஜ்ரம், கேடயம், கலப்பை, உலக்கை, கதை, ஈட்டி ஆகியவற்றை ஏந்தியவரை, மிகக் கொடிய கோரைப் பற்கள் உடையவரை, தீச்சுவாலை போன்ற கேசம், மூன்று கண்கள் உடையவரை, எரியும் நெருப்புக்கு ஒப்பானவரை, மாலை தோள்வளை அணிந்தவரை, அறுகோணத்தில் நிற்பவரை, எல்லாப் பகைவர்களின் உயிரையும் அழிக்கும் சக்கரத்தை (சுதர்சனரை) தியானிக்க வேண்டும்.",
   "Man meditiere ihn, der Muschel, Diskus, Schlinge, Axt, Schwert, Pfeil, Dreizack, Bogen, Elefantenhaken und Feuer trägt, Donnerkeil, Schild, Pflug, Stössel, Keule und Speer, mit überaus furchtbaren Hauern, mit flammendem Haar, dreiäugig, gleich lodernd brennendem Feuer, geschmückt mit Halskette und Armreifen, im Sechseck stehend: den Diskus, der allen Feinden das Leben nimmt.",
   "One should meditate on him who bears conch, discus, noose, axe, sword, arrow, trident, bow, goad and fire, thunderbolt, shield, plough, pestle, mace and spear, with exceedingly fierce tusks, with flaming hair, three-eyed, like a blazing fire, adorned with necklace and armlets, standing in the hexagon: the discus that destroys the life of all enemies.",
   "Que l'on médite celui qui porte conque, disque, lacet, hache, épée, flèche, trident, arc, aiguillon et feu, foudre, bouclier, charrue, pilon, massue et lance, aux crocs extrêmement terribles, aux cheveux de flammes, à trois yeux, semblable à un feu ardent, paré de collier et de bracelets, se tenant dans l'hexagone : le disque qui ôte la vie à tous les ennemis.",
   "Medítese al que lleva caracola, disco, lazo, hacha, espada, flecha, tridente, arco, aguijón y fuego, rayo, escudo, arado, mano de mortero, maza y lanza, de colmillos sumamente terribles, de cabellos de llama, de tres ojos, semejante a un fuego ardiente, adornado con collar y brazaletes, situado en el hexágono: el disco que quita la vida a todos los enemigos."),
  "e": L(
   "இது சுதர்சனரின் (விஷ்ணுவின் சக்கரம், உருவமாக) தியானம்; பரவலாக அறியப்பட்ட சுலோகம், யாப்பு ஸ்ரக்தரா. அவர் பதினாறு ஆயுதங்களை ஏந்தி, தீச்சுவாலைக் கேசம், மூன்று கண்கள், கோரைப் பற்களுடன் அறுகோணத்தில் நிற்கிறார். இந்நூலில் வில்லும் பாசமும் வழக்கமான பாடத்திலிருந்து இடம் மாறியுள்ளன. அச்சில் உள்ள „bibhrattaṃ“ சரியான சொல் வடிவம் அல்ல; வழக்கமான பாடத்தின்படி „bibhrāṇaṃ“ (ஏந்தியவரை) என்று திருத்தப்பட்டது.",
   "Dhyāna des Sudarśana, des personifizierten Diskus Viṣṇus; ein weit verbreiteter Vers im Versmass Sragdharā. Er hält sechzehn Waffen, hat flammendes Haar, drei Augen und Hauer und steht in einem Sechseck. Im Buch sind Bogen und Schlinge gegenüber der geläufigen Fassung vertauscht. Das gedruckte „bibhrattaṃ“ ist keine richtige Form und wurde nach der geläufigen Fassung zu „bibhrāṇaṃ“ (tragend) korrigiert.",
   "Dhyāna of Sudarśana, Viṣṇu's discus in personified form; a widely known verse in the Sragdharā metre. He holds sixteen weapons, has flaming hair, three eyes and tusks, and stands in a hexagon. In the book bow and noose are swapped compared with the common version. The printed “bibhrattaṃ” is not a correct form and was corrected to “bibhrāṇaṃ” (bearing) following the common version.",
   "Dhyāna de Sudarśana, le disque de Viṣṇu personnifié ; un vers très répandu, au mètre Sragdharā. Il tient seize armes, a des cheveux de flammes, trois yeux et des crocs, et se tient dans un hexagone. Dans le livre, l'arc et le lacet sont intervertis par rapport à la version courante. Le « bibhrattaṃ » imprimé n'est pas une forme correcte et a été corrigé en « bibhrāṇaṃ » (portant) selon la version courante.",
   "Dhyāna de Sudarśana, el disco de Viṣṇu personificado; un verso muy difundido, en el metro Sragdharā. Sostiene dieciséis armas, tiene cabellos de llama, tres ojos y colmillos, y se halla en un hexágono. En el libro el arco y el lazo están intercambiados respecto a la versión común. El «bibhrattaṃ» impreso no es una forma correcta y se corrigió en «bibhrāṇaṃ» (que lleva) según la versión común."),
  "w": [
   W("śaṅkhaṃ", "சங்கை", "die Muschel", "the conch", "la conque", "la caracola"),
   W("cakrañ ca", "சக்கரத்தையும்", "und den Diskus", "and the discus", "et le disque", "y el disco"),
   W("pāśaṃ", "பாசத்தை", "die Schlinge", "the noose", "le lacet", "el lazo"),
   W("paraśum", "கோடரியை", "die Axt", "the axe", "la hache", "el hacha"),
   W("asim", "வாளை", "das Schwert", "the sword", "l'épée", "la espada"),
   W("iṣuṃ", "அம்பை", "den Pfeil", "the arrow", "la flèche", "la flecha"),
   W("śūla cāpāṅkuśāgniṃ", "சூலம், வில், அங்குசம், அக்னியை", "Dreizack, Bogen, Elefantenhaken und Feuer", "trident, bow, goad and fire", "trident, arc, aiguillon et feu", "tridente, arco, aguijón y fuego"),
   W("bibhrāṇaṃ", "ஏந்தியவரை", "tragend", "bearing", "portant", "que lleva"),
   W("vajra kheṭaṃ", "வஜ்ரமும் கேடயமும்", "Donnerkeil und Schild", "thunderbolt and shield", "foudre et bouclier", "rayo y escudo"),
   W("hala musala gadā kuntam", "கலப்பை, உலக்கை, கதை, ஈட்டி", "Pflug, Stössel, Keule und Speer", "plough, pestle, mace and spear", "charrue, pilon, massue et lance", "arado, mano de mortero, maza y lanza"),
   W("atyugra daṃṣṭram", "மிகக் கொடிய கோரைப் பற்கள் உடையவரை", "mit überaus furchtbaren Hauern", "with exceedingly fierce tusks", "aux crocs extrêmement terribles", "de colmillos sumamente terribles"),
   W("jvālā keśaṃ", "தீச்சுவாலை போன்ற கேசம் உடையவரை", "mit flammendem Haar", "with flaming hair", "aux cheveux de flammes", "de cabellos de llama"),
   W("trinetraṃ", "மூன்று கண்கள் உடையவரை", "dreiäugig", "three-eyed", "à trois yeux", "de tres ojos"),
   W("jvalad anala nibhaṃ", "எரியும் நெருப்புக்கு ஒப்பானவரை", "gleich lodernd brennendem Feuer", "like a blazing fire", "semblable à un feu ardent", "semejante a un fuego ardiente"),
   W("hāra keyūra bhūṣaṃ", "மாலையும் தோள்வளையும் அணிந்தவரை", "mit Halskette und Armreifen geschmückt", "adorned with necklace and armlets", "paré de collier et de bracelets", "adornado con collar y brazaletes"),
   W("dhyāyet", "தியானிக்க வேண்டும்", "man meditiere", "one should meditate", "que l'on médite", "medítese"),
   W("ṣaṭkoṇa saṃsthaṃ", "அறுகோணத்தில் நிற்பவரை", "im Sechseck stehend", "standing in the hexagon", "se tenant dans l'hexagone", "situado en el hexágono"),
   W("sakala ripu jana", "எல்லாப் பகைவர்களின்", "aller Feinde", "of all enemies", "de tous les ennemis", "de todos los enemigos"),
   W("prāṇa saṃhāra", "உயிரை அழிக்கும்", "das Leben vernichtend", "destroying the life", "qui ôte la vie", "que quita la vida"),
   W("cakram", "சக்கரத்தை", "den Diskus", "the discus", "le disque", "el disco")]},
 230: {
  "t": L(
   "சிவந்த வடிவுடையவரை, மிகக் கொடியவரை, பகைவர்களை அழிப்பதற்குக் காரணமானவரை, ஒளி மண்டலத்தால் சூழப்பட்டவரை, நான்கு கைகள் உடையவரை, (நான்கு கைகளுடன் சக்கரமும், நரசிம்மனின் வடிவமும் உடையவரை — பொருள் உறுதியில்லை) — சக்கரேசுவரரான இந்தத் தேவனைத் தியானித்து, அறிஞன் அவரை அங்க தேவதைகளுடன் பூஜிக்க வேண்டும்.",
   "Ihn von roter Gestalt, überaus furchtbar, Ursache der Vernichtung der Feinde, verbunden mit einem Lichtkreis, vierarmig, (vierhändig, mit dem Diskus und mit der Gestalt des Nṛsiṃha; Sinn unsicher): nachdem der Weise diesen Gott, den Herrn des Diskus, meditiert hat, verehre er ihn samt seinen Gliedgottheiten.",
   "Him of red form, exceedingly fierce, the cause of the destruction of enemies, joined with a circle of light, four-armed, (four-handed, with the discus and with the form of Nṛsiṃha; sense uncertain): having meditated on this god, the lord of the discus, the wise one should worship him together with his subsidiary deities.",
   "Lui, de forme rouge, extrêmement terrible, cause de la destruction des ennemis, joint à un cercle de lumière, à quatre bras, (à quatre mains, avec le disque et la forme de Nṛsiṃha ; sens incertain) : après avoir médité ce dieu, seigneur du disque, que le sage le vénère avec ses divinités subsidiaires.",
   "A él, de forma roja, sumamente terrible, causa de la destrucción de los enemigos, unido a un círculo de luz, de cuatro brazos, (de cuatro manos, con el disco y con la forma de Nṛsiṃha; sentido incierto): tras meditar a este dios, señor del disco, el sabio debe venerarlo junto con sus deidades subsidiarias."),
  "e": L(
   "இது சுதர்சனரின் இரண்டாவது தியானம்; இதில் அவர் சக்கரேசுவரர் (சக்கரத்தின் தலைவர்) என அழைக்கப்படுகிறார். அவர் சிவந்த நிறம், நான்கு கைகள், ஒளி மண்டலம் உடையவர்; மூன்றாம் வரி நரசிம்மனின் வடிவைக் குறிப்பிடுகிறது, ஆனால் அதன் சொல் அமைப்பு தெளிவில்லை. அச்சில் „vraktākāraṃ“, „mahāhoraṃ“ என்று உள்ளவை யாப்பு, பொருளின்படி „raktākāraṃ“, „mahāghoraṃ“ என்று படிக்கப்பட்டன; இது ஒரு ஊகம்.",
   "Zweites Dhyāna des Sudarśana, hier „Herr des Diskus“ (cakreśvara) genannt. Er ist rot, vierarmig und von einem Lichtkreis umgeben; die dritte Zeile nennt die Gestalt des Nṛsiṃha, ihr Satzbau ist aber unklar. Gedrucktes „vraktākāraṃ“ und „mahāhoraṃ“ wurden nach Versmass und Sinn als „raktākāraṃ“ und „mahāghoraṃ“ gelesen; das ist eine Vermutung.",
   "Second dhyāna of Sudarśana, here called “lord of the discus” (cakreśvara). He is red, four-armed and surrounded by a circle of light; the third line mentions the form of Nṛsiṃha, but its construction is unclear. The printed “vraktākāraṃ” and “mahāhoraṃ” were read as “raktākāraṃ” and “mahāghoraṃ” by metre and sense; this is a conjecture.",
   "Second dhyāna de Sudarśana, appelé ici « seigneur du disque » (cakreśvara). Il est rouge, à quatre bras et entouré d'un cercle de lumière ; la troisième ligne mentionne la forme de Nṛsiṃha, mais sa construction est obscure. Les formes imprimées « vraktākāraṃ » et « mahāhoraṃ » ont été lues « raktākāraṃ » et « mahāghoraṃ » selon le mètre et le sens ; c'est une conjecture.",
   "Segundo dhyāna de Sudarśana, aquí llamado «señor del disco» (cakreśvara). Es rojo, de cuatro brazos y rodeado de un círculo de luz; la tercera línea menciona la forma de Nṛsiṃha, pero su construcción no es clara. Las formas impresas «vraktākāraṃ» y «mahāhoraṃ» se leyeron como «raktākāraṃ» y «mahāghoraṃ» por el metro y el sentido; es una conjetura."),
  "w": [
   W("raktākāraṃ", "சிவந்த வடிவுடையவரை", "von roter Gestalt", "of red form", "de forme rouge", "de forma roja"),
   W("mahāghoraṃ", "மிகக் கொடியவரை", "überaus furchtbar", "exceedingly fierce", "extrêmement terrible", "sumamente terrible"),
   W("śatru saṃhāra", "பகைவர்களை அழிப்பதற்கு", "der Vernichtung der Feinde", "of the destruction of enemies", "de la destruction des ennemis", "de la destrucción de los enemigos"),
   W("kāraṇam", "காரணமானவரை", "Ursache", "the cause", "cause", "causa"),
   W("jyotir maṇḍala", "ஒளி மண்டலத்தால்", "mit einem Lichtkreis", "with a circle of light", "d'un cercle de lumière", "con un círculo de luz"),
   W("saṃyuktaṃ", "கூடியவரை", "verbunden", "joined", "joint", "unido"),
   W("caturbhuja samanvitam", "நான்கு கைகள் உடையவரை", "mit vier Armen versehen", "endowed with four arms", "doté de quatre bras", "dotado de cuatro brazos"),
   W("catur hastau", "நான்கு கைகள் (பொருள் உறுதியில்லை)", "vier Hände (unsicher)", "four hands (uncertain)", "quatre mains (incertain)", "cuatro manos (incierto)"),
   W("ca", "மேலும்", "und", "and", "et", "y"),
   W("cakrañ ca", "சக்கரத்தையும்", "und den Diskus", "and the discus", "et le disque", "y el disco"),
   W("nṛsiṃhasya", "நரசிம்மனின்", "des Nṛsiṃha", "of Nṛsiṃha", "de Nṛsiṃha", "de Nṛsiṃha"),
   W("rūpakam", "வடிவத்தை", "die Gestalt", "the form", "la forme", "la forma"),
   W("dhyātvā", "தியானித்து", "nachdem er meditiert hat", "having meditated", "après avoir médité", "tras meditar"),
   W("cakreśvaraṃ", "சக்கரேசுவரரை", "den Herrn des Diskus", "the lord of the discus", "le seigneur du disque", "al señor del disco"),
   W("devaṃ", "தேவனை", "den Gott", "the god", "le dieu", "al dios"),
   W("sāṅgaṃ", "அங்க தேவதைகளுடன்", "samt den Gliedgottheiten", "with the subsidiary deities", "avec ses divinités subsidiaires", "con sus deidades subsidiarias"),
   W("saṃpūjayed", "பூஜிக்க வேண்டும்", "verehre er", "should worship", "qu'il vénère", "debe venerar"),
   W("budhaḥ", "அறிஞன்", "der Weise", "the wise one", "le sage", "el sabio")]},
 231: {
  "t": L(
   "வெண்ணிறமானவனை, வெண்மையானவனை, சாந்தமானவனை, தாமரை ஆசனத்தில் அமர்ந்தவனை, (இரண்டாம் வரி: யோக வடிவில், தலையுடன் — பொருள் உறுதியில்லை), நான்கு கைகள் உடையவனை, வலது மேல் கையில் சங்கு, வலது கீழ் கையில் கதை ஏந்தியவனை, இடது மேல் கையில் சங்கு, இடது கீழ் கையில் சக்கரம் உடையவனை (தியானிக்கிறேன்).",
   "Ihn, weiss von Farbe, weiss, friedvoll, auf einem Lotossitz thronend, (Zeile 2 unsicher: etwa in Yoga-Gestalt, mit dem Haupt …), vierarmig, oben rechts in der Hand die Muschel, unten rechts die Keule tragend, oben links in der Hand die Muschel, unten links den Diskus in der Hand (meditiere ich).",
   "Him, white in colour, white, peaceful, seated on a lotus seat, (line 2 uncertain: roughly in yogic form, with the head …), four-armed, with the conch in the upper right hand, holding the mace in the lower right, with the conch in the upper left hand and the discus in the lower left (I meditate upon).",
   "Lui, blanc de couleur, blanc, paisible, assis sur un siège de lotus, (ligne 2 incertaine : à peu près en forme de yoga, avec la tête …), à quatre bras, la conque dans la main en haut à droite, tenant la massue en bas à droite, la conque dans la main en haut à gauche et le disque en bas à gauche (je médite).",
   "A él, de color blanco, blanco, sereno, sentado en un asiento de loto, (línea 2 incierta: más o menos en forma yóguica, con la cabeza …), de cuatro brazos, con la caracola en la mano superior derecha, sosteniendo la maza en la inferior derecha, con la caracola en la mano superior izquierda y el disco en la inferior izquierda (medito)."),
  "e": L(
   "இது வாசுதேவனின் தியானம்; இந்நூலில் விஷ்ணுவின் இருபத்து நான்கு பெயர் வடிவங்களின் வரிசையில் இது வருகிறது. அவன் வெண்ணிறம், சாந்த வடிவம், தாமரை ஆசனத்தில் அமர்ந்த நான்கு கை உடையவன். அச்சில் சங்கு இரு முறை (வலது மேல், இடது மேல்) குறிப்பிடப்படுகிறது, ஒரு ஆயுதம் (ஒருவேளை தாமரை) விடுபட்டுள்ளது; சரியான அமைப்பு தெரியாததால் மாற்றப்படவில்லை. இரண்டாம் வரியின் பொருள் உறுதியில்லை.",
   "Dhyāna des Vāsudeva; im Buch gehört es zur Reihe der vierundzwanzig Namensformen Viṣṇus. Er ist weiss, friedvoll, sitzt auf einem Lotos und hat vier Arme. Der Druck nennt die Muschel zweimal (oben rechts und oben links), ein Attribut (wohl der Lotos) fehlt; da die richtige Verteilung nicht bekannt ist, wurde nichts geändert. Die Bedeutung der zweiten Zeile ist nicht sicher.",
   "Dhyāna of Vāsudeva; in the book it belongs to the series of the twenty-four name forms of Viṣṇu. He is white, peaceful, seated on a lotus and four-armed. The print names the conch twice (upper right and upper left) and one attribute (probably the lotus) is missing; since the correct distribution is not known, nothing was changed. The meaning of the second line is not certain.",
   "Dhyāna de Vāsudeva ; dans le livre, il appartient à la série des vingt-quatre formes nominales de Viṣṇu. Il est blanc, paisible, assis sur un lotus et à quatre bras. L'impression nomme deux fois la conque (en haut à droite et en haut à gauche) et un attribut (sans doute le lotus) manque ; la répartition correcte n'étant pas connue, rien n'a été changé. Le sens de la deuxième ligne n'est pas sûr.",
   "Dhyāna de Vāsudeva; en el libro pertenece a la serie de las veinticuatro formas nominales de Viṣṇu. Es blanco, sereno, está sentado sobre un loto y tiene cuatro brazos. La impresión nombra dos veces la caracola (superior derecha y superior izquierda) y falta un atributo (probablemente el loto); como no se conoce la distribución correcta, no se cambió nada. El sentido de la segunda línea no es seguro."),
  "w": [
   W("śveta varṇaṃ", "வெண்ணிறமானவனை", "weiss von Farbe", "white in colour", "blanc de couleur", "de color blanco"),
   W("sitaḥ", "வெண்மையானவன்", "weiss", "white", "blanc", "blanco"),
   W("śāntaṃ", "சாந்தமானவனை", "friedvoll", "peaceful", "paisible", "sereno"),
   W("kamalāsana saṃsthitam", "தாமரை ஆசனத்தில் அமர்ந்தவனை", "auf einem Lotossitz thronend", "seated on a lotus seat", "assis sur un siège de lotus", "sentado en un asiento de loto"),
   W("yoga", "யோக (பொருள் உறுதியில்லை)", "Yoga (unsicher)", "yoga (uncertain)", "yoga (incertain)", "yoga (incierto)"),
   W("mūrye va", "பொருள் தெளிவில்லை", "Sinn unklar", "sense unclear", "sens obscur", "sentido oscuro"),
   W("śirasaṃ", "தலையுடையவனை (உறுதியில்லை)", "mit dem Haupt (unsicher)", "with the head (uncertain)", "avec la tête (incertain)", "con la cabeza (incierto)"),
   W("caturbhuja samanvitam", "நான்கு கைகள் உடையவனை", "mit vier Armen versehen", "endowed with four arms", "doté de quatre bras", "dotado de cuatro brazos"),
   _du(), _kare(), _sk(),
   W("dakṣādho", "வலது கீழ்", "unten rechts", "lower right", "en bas à droite", "inferior derecha"),
   _gd(),
   _vu(), _kare(), _sk(),
   W("vāmādhaś", "இடது கீழ்", "unten links", "lower left", "en bas à gauche", "inferior izquierda"),
   W("cakra pāṇinam", "சக்கரத்தைக் கையில் உடையவனை", "den Diskus in der Hand", "with the discus in hand", "le disque en main", "con el disco en la mano")]},
 232: {
  "t": L(
   "வெண்ணிறமானவனை, தாமரைக் கண்ணனை, மகாப்பிரபுவான சங்கர்ஷணனை, வலது மேல் கையில் சங்கு, இடது மேல் கையில் தாமரை ஏந்தியவனை, இடது கீழ் கையில் சக்கரம், வலது (கீழ்) கையில் கதை ஏந்தியவனை, எல்லா ஆபரணங்களும் அணிந்தவனை, சாந்த வடிவினனை நான் வணங்குகிறேன்.",
   "Ihn, weiss von Farbe, lotosäugig, Saṃkarṣaṇa, den grossen Herrn, oben rechts in der Hand die Muschel, oben links den Lotos tragend, unten links in der Hand den Diskus, in der rechten (unteren) Hand die Keule tragend, mit allem Schmuck versehen, von friedvoller Gestalt: ihn verehre ich.",
   "Him, white in colour, lotus-eyed, Saṃkarṣaṇa, the great lord, with the conch in the upper right hand, holding the lotus in the upper left, with the discus in the lower left hand, holding the mace in the right (lower) hand, endowed with all ornaments, of peaceful form: to him I bow.",
   "Lui, blanc de couleur, aux yeux de lotus, Saṃkarṣaṇa, le grand seigneur, la conque dans la main en haut à droite, tenant le lotus en haut à gauche, le disque dans la main en bas à gauche, tenant la massue dans la main droite (inférieure), pourvu de tous les ornements, de forme paisible : je le salue.",
   "A él, de color blanco, de ojos de loto, Saṃkarṣaṇa, el gran señor, con la caracola en la mano superior derecha, sosteniendo el loto en la superior izquierda, con el disco en la mano inferior izquierda, sosteniendo la maza en la mano derecha (inferior), provisto de todos los ornamentos, de forma serena: ante él me inclino."),
  "e": L(
   "இது சங்கர்ஷணனின் தியானம்; விஷ்ணுவின் இருபத்து நான்கு பெயர் வடிவங்களில் ஒன்று. அவன் வெண்ணிறம், தாமரைக் கண்கள், சாந்த வடிவம் உடையவன்; நான்கு கைகளில் சங்கு, தாமரை, சக்கரம், கதை. அச்சில் உள்ள „namāṃyaham“ என்பது „namāmy aham“ என்று திருத்தப்பட்டது.",
   "Dhyāna des Saṃkarṣaṇa, einer der vierundzwanzig Namensformen Viṣṇus. Er ist weiss, lotosäugig und von friedvoller Gestalt; seine vier Hände halten Muschel, Lotos, Diskus und Keule. Das gedruckte „namāṃyaham“ wurde zu „namāmy aham“ korrigiert.",
   "Dhyāna of Saṃkarṣaṇa, one of the twenty-four name forms of Viṣṇu. He is white, lotus-eyed and of peaceful form; his four hands hold conch, lotus, discus and mace. The printed “namāṃyaham” was corrected to “namāmy aham”.",
   "Dhyāna de Saṃkarṣaṇa, l'une des vingt-quatre formes nominales de Viṣṇu. Il est blanc, aux yeux de lotus et de forme paisible ; ses quatre mains tiennent conque, lotus, disque et massue. Le « namāṃyaham » imprimé a été corrigé en « namāmy aham ».",
   "Dhyāna de Saṃkarṣaṇa, una de las veinticuatro formas nominales de Viṣṇu. Es blanco, de ojos de loto y de forma serena; sus cuatro manos sostienen caracola, loto, disco y maza. El «namāṃyaham» impreso se corrigió en «namāmy aham»."),
  "w": [
   W("śveta varṇaṃ", "வெண்ணிறமானவனை", "weiss von Farbe", "white in colour", "blanc de couleur", "de color blanco"),
   W("padma nayanaṃ", "தாமரைக் கண்ணனை", "lotosäugig", "lotus-eyed", "aux yeux de lotus", "de ojos de loto"),
   W("saṃkarṣaṇaṃ", "சங்கர்ஷணனை", "Saṃkarṣaṇa", "Saṃkarṣaṇa", "Saṃkarṣaṇa", "a Saṃkarṣaṇa"),
   W("mahāprabhum", "மகாப்பிரபுவை", "den grossen Herrn", "the great lord", "le grand seigneur", "el gran señor"),
   _du(), _kare(), _sk(),
   _vu2(),
   W("padma dhāriṇam", "தாமரையை ஏந்தியவனை", "den Lotos tragend", "holding the lotus", "tenant le lotus", "que sostiene el loto"),
   _va(), _kare(), _ck(),
   W("dakṣa haste", "வலது கையில்", "in der rechten Hand", "in the right hand", "dans la main droite", "en la mano derecha"),
   W("gadādharam", "கதையை ஏந்தியவனை", "die Keule tragend", "bearing the mace", "portant la massue", "que lleva la maza"),
   W("sarvābharaṇa saṃyuktaṃ", "எல்லா ஆபரணங்களும் உடையவனை", "mit allem Schmuck versehen", "endowed with all ornaments", "pourvu de tous les ornements", "provisto de todos los ornamentos"),
   W("śānta rūpaṃ", "சாந்த வடிவினனை", "von friedvoller Gestalt", "of peaceful form", "de forme paisible", "de forma serena"),
   W("namāmy aham", "நான் வணங்குகிறேன்", "verehre ich", "I bow", "je salue", "me inclino")]},
 233: {
  "t": L(
   "பொன்னிறமானவனை, மகாதேவனை, கிரீடம் மகுடத்தால் ஒளிர்பவனை, இடது மேல் கையில் சங்கு, இடது கீழ் கையில் கதை ஏந்தியவனை, வலது கீழ் கையில் சக்கரம், வலது மேல் கையில் தாமரை உடையவனை, எல்லா நல்லிலக்கணங்களும் பொருந்திய புருஷோத்தமனை வணங்குகிறேன்.",
   "Ihn, goldfarben, den grossen Gott, strahlend mit Krone und Diadem, oben links in der Hand die Muschel, unten links die Keule tragend, unten rechts in der Hand den Diskus, oben rechts den Lotos in der Hand, mit allen glückverheissenden Merkmalen versehen: Puruṣottama verehre ich.",
   "Him, gold-coloured, the great god, shining with crown and diadem, with the conch in the upper left hand, holding the mace in the lower left, with the discus in the lower right hand and the lotus in the upper right hand, endowed with all auspicious marks: to Puruṣottama I bow.",
   "Lui, couleur d'or, le grand dieu, resplendissant de couronne et de diadème, la conque dans la main en haut à gauche, tenant la massue en bas à gauche, le disque dans la main en bas à droite et le lotus en haut à droite, pourvu de tous les signes propices : je salue Puruṣottama.",
   "A él, de color dorado, el gran dios, resplandeciente de corona y diadema, con la caracola en la mano superior izquierda, sosteniendo la maza en la inferior izquierda, con el disco en la mano inferior derecha y el loto en la superior derecha, provisto de todas las marcas auspiciosas: ante Puruṣottama me inclino."),
  "e": L(
   "இது புருஷோத்தமனின் தியானம்; விஷ்ணுவின் இருபத்து நான்கு பெயர் வடிவங்களில் ஒன்று. அவன் பொன்னிறம், கிரீடம் மகுடம் அணிந்தவன்; நான்கு கைகளில் சங்கு, கதை, சக்கரம், தாமரை. அச்சில் உள்ள „makuṭojvalaṃ“ என்பது „makuṭojjvalam“ (ஒளிர்பவன்) என்று திருத்தப்பட்டது.",
   "Dhyāna des Puruṣottama, einer der vierundzwanzig Namensformen Viṣṇus. Er ist goldfarben und trägt Krone und Diadem; seine vier Hände halten Muschel, Keule, Diskus und Lotos. Das gedruckte „makuṭojvalaṃ“ wurde zu „makuṭojjvalam“ (strahlend) korrigiert.",
   "Dhyāna of Puruṣottama, one of the twenty-four name forms of Viṣṇu. He is gold-coloured and wears crown and diadem; his four hands hold conch, mace, discus and lotus. The printed “makuṭojvalaṃ” was corrected to “makuṭojjvalam” (shining).",
   "Dhyāna de Puruṣottama, l'une des vingt-quatre formes nominales de Viṣṇu. Il est couleur d'or et porte couronne et diadème ; ses quatre mains tiennent conque, massue, disque et lotus. Le « makuṭojvalaṃ » imprimé a été corrigé en « makuṭojjvalam » (resplendissant).",
   "Dhyāna de Puruṣottama, una de las veinticuatro formas nominales de Viṣṇu. Es de color dorado y lleva corona y diadema; sus cuatro manos sostienen caracola, maza, disco y loto. El «makuṭojvalaṃ» impreso se corrigió en «makuṭojjvalam» (resplandeciente)."),
  "w": [
   W("svarṇa varṇaṃ", "பொன்னிறமானவனை", "goldfarben", "gold-coloured", "couleur d'or", "de color dorado"),
   W("mahādevaṃ", "மகாதேவனை", "den grossen Gott", "the great god", "le grand dieu", "al gran dios"),
   W("kirīṭa makuṭojjvalam", "கிரீடம் மகுடத்தால் ஒளிர்பவனை", "strahlend mit Krone und Diadem", "shining with crown and diadem", "resplendissant de couronne et de diadème", "resplandeciente de corona y diadema"),
   _vu(), _kare(), _sk(),
   W("vāmādho", "இடது கீழ்", "unten links", "lower left", "en bas à gauche", "inferior izquierda"),
   _gd(),
   _da(), _kare(), _ck(),
   _du2(),
   W("padma hastakam", "தாமரையைக் கையில் உடையவனை", "den Lotos in der Hand", "with the lotus in hand", "le lotus en main", "con el loto en la mano"),
   W("sarva lakṣaṇa saṃyuktaṃ", "எல்லா நல்லிலக்கணங்களும் பொருந்தியவனை", "mit allen glückverheissenden Merkmalen versehen", "endowed with all auspicious marks", "pourvu de tous les signes propices", "provisto de todas las marcas auspiciosas"),
   W("namāmi", "வணங்குகிறேன்", "ich verehre", "I bow to", "je salue", "me inclino ante"),
   W("puruṣottamam", "புருஷோத்தமனை", "Puruṣottama", "Puruṣottama", "Puruṣottama", "Puruṣottama")]},
 234: {
  "t": L(
   "சிவந்த நிறத்தவனை, சாந்த வடிவினனை, எல்லா அணிகலன்களாலும் அலங்கரிக்கப்பட்டவனை, இடது கீழ் கையில் சங்கு, இடது கீழ் கையில் கதை (இவற்றில் ஒன்று இடது மேல் கையாக இருக்க வேண்டும்), வலது கீழ் கையில் தாமரை, வலது மேல் கையில் சக்கரம் ஏந்தியவனை, கிரீடம் மகுடம் அணிந்த ஜனார்த்தனனை நான் வழிபடுகிறேன்.",
   "Ihn, rot von Farbe, von friedvoller Gestalt, mit allem Schmuck geschmückt, unten links in der Hand die Muschel, unten links in der Hand die Keule (eine davon gehört in die obere linke Hand), unten rechts in der Hand den Lotos, oben rechts den Diskus tragend, mit Krone und Diadem versehen: Janārdana verehre ich.",
   "Him, red in colour, of peaceful form, adorned with all ornaments, with the conch in the lower left hand, the mace in the lower left hand (one of them belongs in the upper left), the lotus in the lower right hand, holding the discus in the upper right, wearing crown and diadem: Janārdana I worship.",
   "Lui, rouge de couleur, de forme paisible, paré de tous les ornements, la conque dans la main en bas à gauche, la massue dans la main en bas à gauche (l'une des deux appartient à la main en haut à gauche), le lotus dans la main en bas à droite, tenant le disque en haut à droite, portant couronne et diadème : j'adore Janārdana.",
   "A él, de color rojo, de forma serena, adornado con todos los ornamentos, con la caracola en la mano inferior izquierda, la maza en la mano inferior izquierda (una de ellas corresponde a la superior izquierda), el loto en la mano inferior derecha, sosteniendo el disco en la superior derecha, con corona y diadema: a Janārdana adoro."),
  "e": L(
   "இது ஜனார்த்தனனின் தியானம்; விஷ்ணுவின் இருபத்து நான்கு பெயர் வடிவங்களில் ஒன்று. அவன் சிவந்த நிறம், சாந்த வடிவம், கிரீடம் மகுடம் உடையவன்; கைகளில் சங்கு, கதை, தாமரை, சக்கரம். அச்சில் „vāmādhaḥ“ (இடது கீழ்) இரு முறை உள்ளது; ஒன்று இடது மேல் கையாக இருக்க வேண்டும், எது என்று தீர்மானிக்க முடியாது. „dakṣārdhve“ என்பது „dakṣordhve“ என்று திருத்தப்பட்டது.",
   "Dhyāna des Janārdana, einer der vierundzwanzig Namensformen Viṣṇus. Er ist rot, von friedvoller Gestalt und trägt Krone und Diadem; seine Hände halten Muschel, Keule, Lotos und Diskus. Der Druck hat zweimal „vāmādhaḥ“ (unten links); eine der beiden Angaben gehört in die obere linke Hand, welche, lässt sich nicht entscheiden. „dakṣārdhve“ wurde zu „dakṣordhve“ korrigiert.",
   "Dhyāna of Janārdana, one of the twenty-four name forms of Viṣṇu. He is red, of peaceful form and wears crown and diadem; his hands hold conch, mace, lotus and discus. The print has “vāmādhaḥ” (lower left) twice; one of the two belongs to the upper left hand, but which one cannot be decided. “dakṣārdhve” was corrected to “dakṣordhve”.",
   "Dhyāna de Janārdana, l'une des vingt-quatre formes nominales de Viṣṇu. Il est rouge, de forme paisible et porte couronne et diadème ; ses mains tiennent conque, massue, lotus et disque. L'impression a deux fois « vāmādhaḥ » (en bas à gauche) ; l'une des deux indications appartient à la main en haut à gauche, sans qu'on puisse dire laquelle. « dakṣārdhve » a été corrigé en « dakṣordhve ».",
   "Dhyāna de Janārdana, una de las veinticuatro formas nominales de Viṣṇu. Es rojo, de forma serena y lleva corona y diadema; sus manos sostienen caracola, maza, loto y disco. La impresión tiene dos veces «vāmādhaḥ» (inferior izquierda); una de las dos corresponde a la mano superior izquierda, pero no se puede decidir cuál. «dakṣārdhve» se corrigió en «dakṣordhve»."),
  "w": [
   W("rakta varṇaṃ", "சிவந்த நிறத்தவனை", "rot von Farbe", "red in colour", "rouge de couleur", "de color rojo"),
   W("śānta rūpaṃ", "சாந்த வடிவினனை", "von friedvoller Gestalt", "of peaceful form", "de forme paisible", "de forma serena"),
   _sab(),
   _va(), _kare(), _sk(),
   _va(), _kare(), _ga(),
   _da(), _kare(), _pd(),
   _du2(), _cd(),
   W("kirīṭa makuṭopetaṃ", "கிரீடம் மகுடம் அணிந்தவனை", "mit Krone und Diadem versehen", "wearing crown and diadem", "portant couronne et diadème", "con corona y diadema"),
   W("janārdanam", "ஜனார்த்தனனை", "Janārdana", "Janārdana", "Janārdana", "a Janārdana"),
   W("ahaṃ", "நான்", "ich", "I", "je", "yo"),
   W("bhaje", "வழிபடுகிறேன்", "verehre", "worship", "adore", "adoro")]},
 235: {
  "t": L(
   "பொன்னிறம் போல் ஒளிரும் ஹரியை, எல்லா அணிகலன்களாலும் அலங்கரிக்கப்பட்டவனை, வலது கீழ் கையில் சங்கு, வலது மேல் கையில் சக்கரம் ஏந்தியவனை, இடது மேல் கையில் தாமரை, இடது கீழ் கையில் கதை உடையவனை, துளசி மாலை அணிந்தவனை, ரத்தின குண்டலங்களை அணிகலனாகக் கொண்டவனை (தியானிக்கிறேன்).",
   "Hari, golden schimmernd, mit allem Schmuck geschmückt, unten rechts in der Hand die Muschel, oben rechts den Diskus tragend, oben links in der Hand den Lotos, unten links in der Hand die Keule, mit einem Tulasī-Kranz versehen, mit Juwelenohrringen als Schmuck (meditiere ich).",
   "Hari, shining like gold, adorned with all ornaments, with the conch in the lower right hand, holding the discus in the upper right, with the lotus in the upper left hand and the mace in the lower left hand, wearing a garland of tulasī, with jewelled earrings as ornament (I meditate upon).",
   "Hari, brillant comme l'or, paré de tous les ornements, la conque dans la main en bas à droite, tenant le disque en haut à droite, le lotus dans la main en haut à gauche et la massue dans la main en bas à gauche, portant une guirlande de tulasī, orné de boucles d'oreilles de joyaux (je médite).",
   "A Hari, brillante como el oro, adornado con todos los ornamentos, con la caracola en la mano inferior derecha, sosteniendo el disco en la superior derecha, con el loto en la mano superior izquierda y la maza en la inferior izquierda, con una guirnalda de tulasī, adornado con pendientes de joyas (medito)."),
  "e": L(
   "இது ஹரியின் தியானம். அவன் பொன்னிறம், துளசி மாலை, ரத்தின குண்டலங்கள் அணிந்தவன்; நான்கு கைகளில் சங்கு, சக்கரம், தாமரை, கதை. அச்சுப் பிழைகள் திருத்தப்பட்டன: „dakṣārdhve“ என்பது „dakṣordhve“, „duḷasī“ என்பது „tulasī“ (துளசி).",
   "Dhyāna des Hari. Er ist goldfarben und trägt einen Tulasī-Kranz und Juwelenohrringe; seine vier Hände halten Muschel, Diskus, Lotos und Keule. Korrigierte Druckfehler: „dakṣārdhve“ zu „dakṣordhve“ und „duḷasī“ zu „tulasī“ (Basilikum).",
   "Dhyāna of Hari. He is gold-coloured and wears a garland of tulasī and jewelled earrings; his four hands hold conch, discus, lotus and mace. Printing errors corrected: “dakṣārdhve” to “dakṣordhve” and “duḷasī” to “tulasī” (holy basil).",
   "Dhyāna de Hari. Il est couleur d'or et porte une guirlande de tulasī et des boucles d'oreilles de joyaux ; ses quatre mains tiennent conque, disque, lotus et massue. Fautes d'impression corrigées : « dakṣārdhve » en « dakṣordhve » et « duḷasī » en « tulasī » (basilic sacré).",
   "Dhyāna de Hari. Es de color dorado y lleva una guirnalda de tulasī y pendientes de joyas; sus cuatro manos sostienen caracola, disco, loto y maza. Erratas corregidas: «dakṣārdhve» en «dakṣordhve» y «duḷasī» en «tulasī» (albahaca sagrada)."),
  "w": [
   W("hariṃ", "ஹரியை", "Hari", "Hari", "Hari", "a Hari"),
   W("kanaka varṇābhaṃ", "பொன்னிறம் போல் ஒளிர்பவனை", "golden schimmernd", "shining like gold", "brillant comme l'or", "brillante como el oro"),
   _sab(),
   _da(), _kare(), _sk(),
   _du2(), _cd(),
   W("vāmocca", "இடது மேல்", "oben links", "upper left", "en haut à gauche", "superior izquierda"),
   _kare(), _pd(),
   _va(), _kare(), _ga(),
   W("tulasī dāma", "துளசி மாலையால்", "mit einem Tulasī-Kranz", "with a garland of tulasī", "d'une guirlande de tulasī", "con una guirnalda de tulasī"),
   W("saṃyuktaṃ", "கூடியவனை", "versehen", "endowed", "pourvu", "provisto"),
   W("ratna kuṇḍala", "ரத்தின குண்டலங்கள்", "Juwelenohrringe", "jewelled earrings", "boucles d'oreilles de joyaux", "pendientes de joyas"),
   W("bhūṣaṇam", "அணிகலனாக உடையவனை", "als Schmuck tragend", "having as ornament", "ayant pour parure", "que tiene por adorno")]},
 236: {
  "t": L(
   "வாளை உயர்த்திய கையுடையவர், சினம் கொண்டவர், குதிரை மீது ஏறியவர், பெரும் வலிமை உடையவர், மிலேச்சர்களை அழிப்பவர், இரு கைகள் உடையவர் — இவ்வாறு கல்கி கூறப்படுகிறார்.",
   "Mit zum Schlag erhobenem Schwert in der Hand, zornig, auf einem Pferd reitend, von grosser Kraft, Vernichter der Mlecchas (Barbaren), zweiarmig: so wird Kalki beschrieben.",
   "With a sword raised in his hand, wrathful, mounted on a horse, of great strength, destroyer of the mlecchas (barbarians), two-armed: thus Kalki is described.",
   "La main levant l'épée, courroucé, monté sur un cheval, d'une grande force, destructeur des mlecchas (barbares), à deux bras : c'est ainsi qu'est décrit Kalki.",
   "Con la espada alzada en la mano, airado, montado a caballo, de gran fuerza, destructor de los mlecchas (bárbaros), de dos brazos: así se describe a Kalki."),
  "e": L(
   "இது கல்கியின் தியானம்; விஷ்ணுவின் வரவிருக்கும் கடைசி அவதாரமாகக் கல்கி கருதப்படுகிறார். இந்தச் சுலோகம் அவரைக் குதிரை மீது அமர்ந்து, கையில் வாளை உயர்த்திய, சினம் கொண்ட இரு கை வடிவினராகக் காட்டுகிறது.",
   "Dhyāna des Kalki, der als letzter, noch kommender Avatāra Viṣṇus gilt. Der Vers zeigt ihn zweiarmig und zornig, auf einem Pferd reitend, mit erhobenem Schwert, als Vernichter der Mlecchas.",
   "Dhyāna of Kalki, who is regarded as the last, still-to-come avatāra of Viṣṇu. The verse shows him two-armed and wrathful, riding a horse, with sword raised, as destroyer of the mlecchas.",
   "Dhyāna de Kalki, considéré comme le dernier avatāra de Viṣṇu, encore à venir. Le vers le montre à deux bras et courroucé, monté sur un cheval, l'épée levée, comme destructeur des mlecchas.",
   "Dhyāna de Kalki, considerado el último avatāra de Viṣṇu, aún por venir. El verso lo muestra de dos brazos y airado, montado a caballo, con la espada alzada, como destructor de los mlecchas."),
  "w": [
   W("khaḍgodyata", "வாளை உயர்த்திய", "das Schwert erhoben", "with sword raised", "levant l'épée", "con la espada alzada"),
   W("karaḥ", "கையுடையவர்", "in der Hand", "in hand", "de la main", "en la mano"),
   W("kruddho", "சினம் கொண்டவர்", "zornig", "wrathful", "courroucé", "airado"),
   W("hayārūḍho", "குதிரை மீது ஏறியவர்", "auf einem Pferd reitend", "mounted on a horse", "monté sur un cheval", "montado a caballo"),
   W("mahābalaḥ", "பெரும் வலிமை உடையவர்", "von grosser Kraft", "of great strength", "d'une grande force", "de gran fuerza"),
   W("mleccha", "மிலேச்சர்களை", "der Mlecchas (Barbaren)", "of the mlecchas (barbarians)", "des mlecchas (barbares)", "de los mlecchas (bárbaros)"),
   W("ccheda karaḥ", "அழிப்பவர்", "Vernichter", "destroyer", "destructeur", "destructor"),
   W("kalkī", "கல்கி", "Kalki", "Kalki", "Kalki", "Kalki"),
   W("dvibhujaḥ", "இரு கைகள் உடையவர்", "zweiarmig", "two-armed", "à deux bras", "de dos brazos"),
   W("parikīrtitaḥ", "என்று கூறப்படுகிறார்", "wird beschrieben", "is described", "est décrit", "se describe")]},
 237: {
  "t": L(
   "ஆயிரம் கண்கள் உடைய, மஞ்சள் நிறமும் நான்கு கைகளும் கொண்ட இந்திரனை, வலது கையில் அபயமும், இடது கையில் வரதமும், வலது கையில் வஜ்ரமும், மற்றதில் அங்குசமும் உடையவனை, ரத்தினம், கௌஸ்துபம், மாணிக்கம் முதலிய தெய்வீக அணிகலன்களால் அலங்கரிக்கப்பட்டவனை, குண்டலமும் பூணூலும் அணிந்தவனை, தெய்வீக ஒளியுடையவனை, ஐராவத யானை மீது ஏறியவனை, சசியின் கணவனை நான் வணங்குகிறேன்.",
   "Indra, tausendäugig, gelb von Farbe und vierarmig, in der rechten Hand die Geste der Schutzgewährung, in der linken Hand die Geste der Wunschgewährung, rechts den Donnerkeil, in der anderen den Elefantenhaken, geschmückt mit göttlichem Schmuck aus Juwelen, Kaustubha und Rubinen, Ohrringe und die heilige Schnur tragend, von göttlichem Glanz, auf dem Elefanten Airāvata reitend, den Gemahl der Śacī: ihn verehre ich.",
   "Indra, thousand-eyed, yellow in colour and four-armed, with the gesture of granting protection in the right hand and the gesture of granting boons in the left hand, the thunderbolt on the right and the goad in the other, adorned with divine ornaments of jewels, Kaustubha and rubies, wearing earrings and the sacred thread, of divine radiance, mounted on the elephant Airāvata, the beloved of Śacī: to him I bow.",
   "Indra, aux mille yeux, jaune de couleur et à quatre bras, le geste qui accorde la protection dans la main droite et le geste qui accorde les faveurs dans la main gauche, la foudre à droite et l'aiguillon dans l'autre, paré d'ornements divins de joyaux, de Kaustubha et de rubis, portant boucles d'oreilles et cordon sacré, d'un éclat divin, monté sur l'éléphant Airāvata, l'époux de Śacī : je le salue.",
   "A Indra, de mil ojos, de color amarillo y de cuatro brazos, con el gesto que concede protección en la mano derecha y el gesto que concede dones en la mano izquierda, el rayo a la derecha y el aguijón en la otra, adornado con ornamentos divinos de joyas, Kaustubha y rubíes, que lleva pendientes y el cordón sagrado, de resplandor divino, montado en el elefante Airāvata, el amado de Śacī: ante él me inclino."),
  "e": L(
   "இது தேவர்களின் அரசனான இந்திரனின் தியானம். அவன் ஆயிரம் கண்கள், மஞ்சள் நிறம், நான்கு கைகள் உடையவன்; கைகளில் அபயம், வரதம், வஜ்ரம், அங்குசம்; ஐராவத யானை மீது ஏறி, சசியின் (இந்திராணி) கணவனாக விவரிக்கப்படுகிறான். அச்சுப் பிழைகள் திருத்தப்பட்டன: „caturtabhujaṃ“ என்பது „catur bhujam“, „kaustuṃbha“ என்பது „kaustubha“, „erāvata“ என்பது „airāvata“.",
   "Dhyāna des Indra, des Königs der Götter. Er ist tausendäugig, gelb und vierarmig; seine Hände zeigen Schutz- und Wunschgewährung und halten Donnerkeil und Elefantenhaken; er reitet auf dem Elefanten Airāvata und wird als Gemahl der Śacī (Indrāṇī) genannt. Korrigierte Druckfehler: „caturtabhujaṃ“ zu „catur bhujam“, „kaustuṃbha“ zu „kaustubha“ und „erāvata“ zu „airāvata“.",
   "Dhyāna of Indra, the king of the gods. He is thousand-eyed, yellow and four-armed; his hands show the gestures of protection and of granting boons and hold thunderbolt and goad; he rides the elephant Airāvata and is named as the husband of Śacī (Indrāṇī). Printing errors corrected: “caturtabhujaṃ” to “catur bhujam”, “kaustuṃbha” to “kaustubha” and “erāvata” to “airāvata”.",
   "Dhyāna d'Indra, le roi des dieux. Il a mille yeux, est jaune et à quatre bras ; ses mains font les gestes de protection et de don et tiennent la foudre et l'aiguillon ; il monte l'éléphant Airāvata et est nommé l'époux de Śacī (Indrāṇī). Fautes d'impression corrigées : « caturtabhujaṃ » en « catur bhujam », « kaustuṃbha » en « kaustubha » et « erāvata » en « airāvata ».",
   "Dhyāna de Indra, el rey de los dioses. Tiene mil ojos, es amarillo y de cuatro brazos; sus manos hacen los gestos de protección y de conceder dones y sostienen el rayo y el aguijón; monta el elefante Airāvata y se le nombra esposo de Śacī (Indrāṇī). Erratas corregidas: «caturtabhujaṃ» en «catur bhujam», «kaustuṃbha» en «kaustubha» y «erāvata» en «airāvata»."),
  "w": [
   W("indraṃ", "இந்திரனை", "Indra", "Indra", "Indra", "a Indra"),
   W("sahasra netrañ ca", "ஆயிரம் கண்கள் உடையவனும்", "und tausendäugig", "and thousand-eyed", "et aux mille yeux", "y de mil ojos"),
   W("pīta varṇaṃ", "மஞ்சள் நிறத்தவனை", "gelb von Farbe", "yellow in colour", "jaune de couleur", "de color amarillo"),
   W("catur bhujam", "நான்கு கைகள் உடையவனை", "vierarmig", "four-armed", "à quatre bras", "de cuatro brazos"),
   W("abhayaṃ", "அபய முத்திரையை", "die Geste der Schutzgewährung", "the gesture of protection", "le geste de protection", "el gesto de protección"),
   W("dakṣiṇe haste", "வலது கையில்", "in der rechten Hand", "in the right hand", "dans la main droite", "en la mano derecha"),
   W("varadaṃ", "வரத முத்திரையை", "die Geste der Wunschgewährung", "the gesture of granting boons", "le geste qui accorde les faveurs", "el gesto que concede dones"),
   W("vāma hastake", "இடது கையில்", "in der linken Hand", "in the left hand", "dans la main gauche", "en la mano izquierda"),
   W("kuliśaṃ", "வஜ்ரத்தை", "den Donnerkeil", "the thunderbolt", "la foudre", "el rayo"),
   W("dakṣiṇe", "வலது (கையில்)", "rechts", "on the right", "à droite", "a la derecha"),
   W("hy", "மேலும்", "ja", "indeed", "en effet", "en efecto"),
   W("aṅkuśaṃ", "அங்குசத்தை", "den Elefantenhaken", "the goad", "l'aiguillon", "el aguijón"),
   W("tu", "ஆனால்", "aber", "but", "mais", "pero"),
   W("tathetare", "அவ்வாறே மற்றதில்", "ebenso in der anderen", "likewise in the other", "de même dans l'autre", "asimismo en la otra"),
   W("ratna kaustubha māṇikya", "ரத்தினம், கௌஸ்துபம், மாணிக்கம்", "Juwelen, Kaustubha und Rubine", "jewels, Kaustubha and rubies", "joyaux, Kaustubha et rubis", "joyas, Kaustubha y rubíes"),
   W("divyābharaṇa bhūṣitam", "தெய்வீக அணிகலன்களால் அலங்கரிக்கப்பட்டவனை", "mit göttlichem Schmuck geschmückt", "adorned with divine ornaments", "paré d'ornements divins", "adornado con ornamentos divinos"),
   W("kuṇḍalaṃ", "குண்டலத்தை", "Ohrringe", "earrings", "boucles d'oreilles", "pendientes"),
   W("yajña sūtrañ ca", "பூணூலையும்", "und die heilige Schnur", "and the sacred thread", "et le cordon sacré", "y el cordón sagrado"),
   W("dadhānaṃ", "அணிந்தவனை", "tragend", "wearing", "portant", "que lleva"),
   W("divya tejasam", "தெய்வீக ஒளியுடையவனை", "von göttlichem Glanz", "of divine radiance", "d'un éclat divin", "de resplandor divino"),
   W("airāvata gajārūḍhaṃ", "ஐராவத யானை மீது ஏறியவனை", "auf dem Elefanten Airāvata reitend", "mounted on the elephant Airāvata", "monté sur l'éléphant Airāvata", "montado en el elefante Airāvata"),
   W("śacī kāntaṃ", "சசியின் கணவனை", "den Gemahl der Śacī", "the beloved of Śacī", "l'époux de Śacī", "el amado de Śacī"),
   W("namāmy aham", "நான் வணங்குகிறேன்", "verehre ich", "I bow", "je salue", "me inclino")]},
}
