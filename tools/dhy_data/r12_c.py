def L(ta, de, en, fr, es): return {"ta": ta, "de": de, "en": en, "fr": fr, "es": es}
def W(word, ta, de, en, fr, es): return [word, L(ta, de, en, fr, es)]

def _ca(): return W("ca", "மேலும்", "und", "and", "et", "y")
def _cañ(w): return W(w, "மேலும்", "und", "and", "et", "y")
def _tu(): return W("tu", "(அழுத்தம்)", "(Betonung)", "(emphasis)", "(insistance)", "(énfasis)")
def _db(): return W("dvibhujañ", "இரு கைகள் உடையவரை", "zweiarmig", "two-armed", "à deux bras", "de dos brazos")
def _dn(w="dvinetrañ"): return W(w, "இரு கண்கள் உடையவரை", "zweiäugig", "two-eyed", "à deux yeux", "de dos ojos")
def _kir(): return W("kirīṭa makuṭojjvalam", "கிரீடம், மகுடத்தால் ஒளிர்பவரை", "strahlend mit Krone und Diadem", "shining with crown and diadem", "resplendissant de couronne et de diadème", "resplandeciente con corona y diadema")
def _sls(): return W("sarva lakṣaṇa sampannaṃ", "எல்லா நல்லிலக்கணங்களும் நிறைந்தவரை", "mit allen guten Merkmalen versehen", "endowed with all auspicious marks", "doté de tous les signes favorables", "dotado de todas las marcas propicias")
def _sab(): return W("sarvābharaṇa śobhitam", "எல்லா அணிகலன்களாலும் அழகுபெற்றவரை", "mit allem Schmuck geziert", "adorned with all ornaments", "orné de toutes les parures", "adornado con todas las joyas")
def _kub(): return W("kuberañ", "குபேரனை", "Kubera", "Kubera", "Kubera", "Kubera")
def _dsn(): return W("dhana sampada nāyakam", "செல்வம், வளத்தின் தலைவரை", "den Herrn über Reichtum und Wohlstand", "the lord of wealth and prosperity", "le seigneur de la richesse et de la prospérité", "el señor de la riqueza y la prosperidad")
def _tn(): return W("trinetraṃ", "முக்கண்ணரை", "dreiäugig", "three-eyed", "aux trois yeux", "de tres ojos")
def _vd(): return W("varadaṃ", "வரம் அருள்பவரை", "Gaben gewährend", "granting boons", "accordant des faveurs", "que concede dones")
def _sh(): return W("śāntaṃ", "அமைதியானவரை", "friedvoll", "peaceful", "paisible", "sereno")
def _kum(): return W("kumārañ", "இளமை வடிவினரை", "jugendlich", "youthful", "juvénile", "juvenil")
def _dig(): return W("digambaram", "திசைகளையே ஆடையாகக் கொண்டவரை (ஆடையற்றவரை)", "nackt (mit den Himmelsrichtungen als Kleid)", "sky-clad (naked)", "vêtu d'espace (nu)", "vestido de cielo (desnudo)")
def _sah(): return W("sahitaṃ", "உடனிருப்பவரை", "begleitet von", "accompanied by", "accompagné de", "acompañado de")
def _cai(): return W("caiva", "மேலும்", "und auch", "and also", "et aussi", "y también")
def _tth(): return W("tathaiva ca", "அவ்வாறே", "ebenso", "likewise", "de même", "asimismo")

_BHT = (" இவர் முக்கண்ணர், வரம் அருள்பவர், அமைதியானவர், இளமை வடிவினர், ஆடையற்றவர் (திகம்பரர்).",
        " Er ist dreiäugig, gewährt Gaben, ist friedvoll, jugendlich und nackt (digambara).",
        " He is three-eyed, grants boons, is peaceful, youthful and sky-clad (digambara).",
        " Il a trois yeux, accorde des faveurs, est paisible, juvénile et nu (digambara).",
        " Tiene tres ojos, concede dones, es sereno, juvenil y desnudo (digambara).")
_BHE = ("அஷ்ட பைரவர்களில் (எட்டு பைரவர்) ஒருவர்; ஒவ்வொருவருக்கும் ஒரு மாத்ருகா சக்தியும் வாகனமும் உண்டு.",
        "Einer der acht Bhairavas (Aṣṭa Bhairava); jedem ist eine der Mütter-Göttinnen (Mātṛkā) als Śakti und ein Reittier zugeordnet.",
        "One of the eight Bhairavas (Aṣṭa Bhairava); each is paired with one of the Mother goddesses (Mātṛkā) as his Śakti and a mount.",
        "L'un des huit Bhairava (Aṣṭa Bhairava) ; à chacun sont associés l'une des déesses Mères (Mātṛkā) comme Śakti et une monture.",
        "Uno de los ocho Bhairavas (Aṣṭa Bhairava); a cada uno se le asocia una de las diosas Madres (Mātṛkā) como Śakti y una montura.")

C = {
 248: {
  "t": L(
   "சூரியனையும் சந்திரனையும், சங்கு சக்கரங்களையும், சங்கம், பத்மம் (தாமரை மலர்) என்னும் நிதிகளையும் ஏந்தியவர்; இரு கைகளால் செல்வத்தால் (அடியார்களை) மகிழ்விப்பவர்; தம் மடியில் லக்ஷ்மியை உடையவர்; கருடனின் தோள்மேல் அமர்ந்தவர் — அவர் தியானிக்கத் தக்கவர்.",
   "Sonne und Mond, auch Muschel und Diskus, und die Schätze (nidhi) namens Śaṅkha und Padma (Lotosblüte) tragend, mit zwei Händen (die Verehrer) mit Reichtum sättigend, Lakṣmī auf seinem Schoss, auf den Schultern Garuḍas sitzend: so ist er zu betrachten.",
   "Bearing sun and moon, also conch and discus, and the treasures (nidhi) called Śaṅkha and Padma (lotus flower), with two hands satisfying (the devotees) with wealth, with Lakṣmī on his lap, seated on Garuḍa's shoulders: thus is he to be contemplated.",
   "Portant le soleil et la lune, ainsi que la conque et le disque, et les trésors (nidhi) nommés Śaṅkha et Padma (fleur de lotus), de deux mains comblant (les fidèles) de richesse, Lakṣmī sur ses genoux, assis sur les épaules de Garuḍa : ainsi doit-il être contemplé.",
   "Portando el sol y la luna, también la caracola y el disco, y los tesoros (nidhi) llamados Śaṅkha y Padma (flor de loto), con dos manos colmando (a los devotos) de riqueza, con Lakṣmī en su regazo, sentado sobre los hombros de Garuḍa: así ha de ser contemplado."),
  "e": L(
   "இது ஸ்ரீகர மூர்த்தி என்னும் விஷ்ணு வடிவின் தியானம்: மடியில் லக்ஷ்மி, கருடன் மேல் அமர்வு, சங்க நிதி, பத்ம நிதி ஆகிய செல்வங்கள், செல்வம் அருளும் கைகள் கூறப்படுகின்றன. முதல் பாதியின் பொருள் உறுதியில்லை: சூரிய சந்திரர்கள் சங்கு சக்கரங்களாகக் கூறப்படுகிறார்களா அல்லது தனியாக ஏந்தப்படுகிறார்களா என்பது தெளிவில்லை. இரண்டாம் பாதத்தில் யாப்புக்கு இரண்டு அசைகள் மிகை; இந்த வசனத்துக்கு இணையத்தில் மூலம் கிடைக்கவில்லை.",
   "Dhyāna des Śrīkara, einer Form Viṣṇus: Lakṣmī auf dem Schoss, Sitz auf Garuḍa, die beiden Schätze Śaṅkha und Padma und Hände, die Reichtum schenken. Unsicher ist die erste Hälfte: ob Sonne und Mond als Muschel und Diskus gemeint sind oder daneben gehalten werden. Das zweite Versviertel hat zwei Silben zu viel für das Versmass; eine Quelle für den Vers wurde im Netz nicht gefunden.",
   "Dhyāna of Śrīkara, a form of Viṣṇu: Lakṣmī on his lap, seated on Garuḍa, the two treasures Śaṅkha and Padma, and hands that bestow wealth. The first half is uncertain: whether sun and moon are meant as the conch and discus or are held beside them. The second quarter has two syllables too many for the metre; no source for the verse was found online.",
   "Dhyāna de Śrīkara, une forme de Viṣṇu : Lakṣmī sur ses genoux, assis sur Garuḍa, les deux trésors Śaṅkha et Padma et des mains qui accordent la richesse. La première moitié est incertaine : on ne sait si le soleil et la lune désignent la conque et le disque ou sont tenus à côté. Le deuxième quart a deux syllabes de trop pour le mètre ; aucune source du vers n'a été trouvée en ligne.",
   "Dhyāna de Śrīkara, una forma de Viṣṇu: Lakṣmī en su regazo, sentado sobre Garuḍa, los dos tesoros Śaṅkha y Padma y manos que otorgan riqueza. La primera mitad es incierta: no se sabe si el sol y la luna designan la caracola y el disco o se sostienen junto a ellos. El segundo cuarto tiene dos sílabas de más para el metro; no se encontró en línea una fuente del verso."),
  "w": [
   W("āditya candrāv", "சூரியனையும் சந்திரனையும்", "Sonne und Mond", "sun and moon", "le soleil et la lune", "el sol y la luna"),
   W("api", "கூட", "auch", "also", "aussi", "también"),
   W("śaṅkha cakre", "சங்கும் சக்கரமும்", "Muschel und Diskus", "conch and discus", "la conque et le disque", "la caracola y el disco"),
   W("śaṅkha padma prasūnākhya nidhī", "சங்கம், பத்மம் (தாமரை மலர்) எனப்படும் இரு நிதிகளை", "die zwei Schätze namens Śaṅkha und Padma (Lotosblüte)", "the two treasures called Śaṅkha and Padma (lotus flower)", "les deux trésors nommés Śaṅkha et Padma (fleur de lotus)", "los dos tesoros llamados Śaṅkha y Padma (flor de loto)"),
   W("dadhānaḥ", "ஏந்தியவர்", "tragend", "bearing", "portant", "portando"),
   W("cintyaḥ", "தியானிக்கத் தக்கவர்", "ist zu betrachten", "is to be contemplated", "doit être contemplé", "ha de ser contemplado"),
   W("karābhyāṃ", "இரு கைகளால்", "mit zwei Händen", "with two hands", "de deux mains", "con dos manos"),
   W("vasu", "செல்வத்தால்", "mit Reichtum", "with wealth", "de richesse", "de riqueza"),
   W("tarpayan", "மகிழ்விப்பவர்", "sättigend, erfreuend", "satisfying", "comblant", "colmando"),
   W("saḥ", "அவர்", "er", "he", "il", "él"),
   W("svāṅkastha lakṣmīr", "தம் மடியில் லக்ஷ்மியை உடையவர்", "mit Lakṣmī auf seinem Schoss", "with Lakṣmī on his lap", "avec Lakṣmī sur ses genoux", "con Lakṣmī en su regazo"),
   W("garuḍāṃsa saṃsthaḥ", "கருடனின் தோள்மேல் அமர்ந்தவர்", "auf Garuḍas Schultern sitzend", "seated on Garuḍa's shoulders", "assis sur les épaules de Garuḍa", "sentado sobre los hombros de Garuḍa"),
  ]},
 249: {
  "t": L(
   "இரு கைகள், இரு கண்கள் உடையவர், கிரீடம் மகுடத்தால் ஒளிர்பவர், எல்லா நல்லிலக்கணங்களும் நிறைந்தவர், எல்லா அணிகலன்களாலும் அழகுபெற்றவர்; வலது கையில் சங்கை ஏந்தி, சங்கு பீடத்தில் அமர்ந்தவர் — செல்வம், வளத்தின் தலைவரான சங்க நிதியையும் குபேரனையும் (தியானிக்கிறேன்).",
   "Zweiarmig und zweiäugig, strahlend mit Krone und Diadem, mit allen guten Merkmalen versehen, mit allem Schmuck geziert, in der rechten Hand die Muschel, auf einem Muschelsitz thronend: (ich betrachte) Śaṅkhanidhi und Kubera, den Herrn über Reichtum und Wohlstand.",
   "Two-armed and two-eyed, shining with crown and diadem, endowed with all auspicious marks, adorned with all ornaments, holding the conch in the right hand, seated on a conch seat: (I contemplate) Śaṅkhanidhi and Kubera, the lord of wealth and prosperity.",
   "À deux bras et deux yeux, resplendissant de couronne et de diadème, doté de tous les signes favorables, orné de toutes les parures, tenant la conque dans la main droite, assis sur un siège de conque : (je contemple) Śaṅkhanidhi et Kubera, le seigneur de la richesse et de la prospérité.",
   "De dos brazos y dos ojos, resplandeciente con corona y diadema, dotado de todas las marcas propicias, adornado con todas las joyas, con la caracola en la mano derecha, sentado sobre un asiento de caracola: (contemplo) a Śaṅkhanidhi y a Kubera, el señor de la riqueza y la prosperidad."),
  "e": L(
   "சங்க நிதி குபேரனின் நிதிகளில் ஒன்றின் உருவம்; அது பத்ம நிதியுடன் சேர்ந்து குறிப்பிடப்படுகிறது. இவருக்கு இரு கைகள், வலது கையில் சங்கு, சங்கு வடிவ பீடம். அச்சில் „makuṭojvalaṃ“, „kubherañca“ என உள்ளவை „makuṭojjvalam“, „kuberañ ca“ எனத் திருத்தப்பட்டன. கடைசி வரியில் சங்க நிதியும் குபேரனும் தனித்தனியா என்பதும் „sampada“ என்ற வடிவமும் உறுதியில்லை.",
   "Śaṅkhanidhi ist die Gestalt eines der Schätze Kuberas, oft zusammen mit Padmanidhi genannt. Er hat zwei Arme, in der rechten Hand die Muschel, und sitzt auf einem Muschelsitz. Der Druck hat „makuṭojvalaṃ“ und „kubherañca“, korrigiert zu „makuṭojjvalam“ und „kuberañ ca“. Ob in der letzten Zeile Śaṅkhanidhi und Kubera getrennt gemeint sind, und die Form „sampada“, sind nicht sicher.",
   "Śaṅkhanidhi is the personification of one of Kubera's treasures, often named together with Padmanidhi. He has two arms, the conch in the right hand, and sits on a conch seat. The print has “makuṭojvalaṃ” and “kubherañca”, corrected to “makuṭojjvalam” and “kuberañ ca”. Whether the last line means Śaṅkhanidhi and Kubera as two figures, and the form “sampada”, are not certain.",
   "Śaṅkhanidhi est la personnification de l'un des trésors de Kubera, souvent nommé avec Padmanidhi. Il a deux bras, la conque dans la main droite, et siège sur un siège de conque. L'imprimé a « makuṭojvalaṃ » et « kubherañca », corrigés en « makuṭojjvalam » et « kuberañ ca ». Il n'est pas certain que la dernière ligne désigne Śaṅkhanidhi et Kubera comme deux figures, ni la forme « sampada ».",
   "Śaṅkhanidhi es la personificación de uno de los tesoros de Kubera, a menudo nombrado junto con Padmanidhi. Tiene dos brazos, la caracola en la mano derecha, y se sienta en un asiento de caracola. La impresión tiene «makuṭojvalaṃ» y «kubherañca», corregidos a «makuṭojjvalam» y «kuberañ ca». No es seguro si la última línea designa a Śaṅkhanidhi y Kubera como dos figuras, ni la forma «sampada»."),
  "w": [
   _db(), _ca(), _dn(), _ca(), _kir(), _sls(), _sab(),
   W("dakṣa haste", "வலது கையில்", "in der rechten Hand", "in the right hand", "dans la main droite", "en la mano derecha"),
   _tu(),
   W("śaṅkhañ", "சங்கை", "die Muschel", "the conch", "la conque", "la caracola"),
   _ca(),
   W("śaṅkha pīṭhe", "சங்கு பீடத்தில்", "auf einem Muschelsitz", "on a conch seat", "sur un siège de conque", "sobre un asiento de caracola"),
   _tu(),
   W("saṃsthitam", "அமர்ந்தவரை", "thronend", "seated", "assis", "sentado"),
   W("śaṅkhanidhiṃ", "சங்க நிதியை", "Śaṅkhanidhi", "Śaṅkhanidhi", "Śaṅkhanidhi", "Śaṅkhanidhi"),
   _kub(), _ca(), _dsn(),
  ]},
 250: {
  "t": L(
   "இரு கைகள், இரு கண்கள் உடையவர், கிரீடம் மகுடத்தால் ஒளிர்பவர், எல்லா நல்லிலக்கணங்களும் நிறைந்தவர், எல்லா அணிகலன்களாலும் அழகுபெற்றவர்; இடது கையில் தாமரையை ஏந்தி, தாமரை பீடத்தில் அமர்ந்தவர் — செல்வம், வளத்தின் தலைவரான பத்ம நிதியையும் குபேரனையும் (தியானிக்கிறேன்).",
   "Zweiarmig und zweiäugig, strahlend mit Krone und Diadem, mit allen guten Merkmalen versehen, mit allem Schmuck geziert, in der linken Hand den Lotos, auf einem Lotossitz thronend: (ich betrachte) Padmanidhi und Kubera, den Herrn über Reichtum und Wohlstand.",
   "Two-armed and two-eyed, shining with crown and diadem, endowed with all auspicious marks, adorned with all ornaments, holding the lotus in the left hand, seated on a lotus seat: (I contemplate) Padmanidhi and Kubera, the lord of wealth and prosperity.",
   "À deux bras et deux yeux, resplendissant de couronne et de diadème, doté de tous les signes favorables, orné de toutes les parures, tenant le lotus dans la main gauche, assis sur un siège de lotus : (je contemple) Padmanidhi et Kubera, le seigneur de la richesse et de la prospérité.",
   "De dos brazos y dos ojos, resplandeciente con corona y diadema, dotado de todas las marcas propicias, adornado con todas las joyas, con el loto en la mano izquierda, sentado sobre un asiento de loto: (contemplo) a Padmanidhi y a Kubera, el señor de la riqueza y la prosperidad."),
  "e": L(
   "பத்ம நிதி குபேரனின் நிதிகளில் ஒன்றின் உருவம், சங்க நிதியின் இணை; வசனம் முந்தையதைப் போலவே, ஆனால் இடது கையில் தாமரை, தாமரை பீடம். அச்சில் „vāmastetu“ என உள்ளது; „vāma haste tu“ (இடது கையில்) எனத் திருத்தப்பட்டது; „makuṭojvalaṃ“, „kubherañca“ ஆகியவையும் திருத்தப்பட்டன. கடைசி வரியின் அமைப்பும் „sampada“ வடிவமும் உறுதியில்லை.",
   "Padmanidhi ist die Gestalt eines der Schätze Kuberas, das Gegenstück zu Śaṅkhanidhi; der Vers gleicht dem vorigen, doch mit dem Lotos in der linken Hand und einem Lotossitz. Der Druck hat „vāmastetu“, korrigiert zu „vāma haste tu“ („in der linken Hand“); auch „makuṭojvalaṃ“ und „kubherañca“ sind korrigiert. Der Bau der letzten Zeile und die Form „sampada“ sind nicht sicher.",
   "Padmanidhi is the personification of one of Kubera's treasures, the counterpart of Śaṅkhanidhi; the verse matches the previous one, but with the lotus in the left hand and a lotus seat. The print has “vāmastetu”, corrected to “vāma haste tu” (“in the left hand”); “makuṭojvalaṃ” and “kubherañca” are corrected too. The construction of the last line and the form “sampada” are not certain.",
   "Padmanidhi est la personnification de l'un des trésors de Kubera, pendant de Śaṅkhanidhi ; le vers reprend le précédent, mais avec le lotus dans la main gauche et un siège de lotus. L'imprimé a « vāmastetu », corrigé en « vāma haste tu » (« dans la main gauche ») ; « makuṭojvalaṃ » et « kubherañca » sont aussi corrigés. La construction de la dernière ligne et la forme « sampada » ne sont pas certaines.",
   "Padmanidhi es la personificación de uno de los tesoros de Kubera, contraparte de Śaṅkhanidhi; el verso repite el anterior, pero con el loto en la mano izquierda y un asiento de loto. La impresión tiene «vāmastetu», corregido a «vāma haste tu» («en la mano izquierda»); también se corrigen «makuṭojvalaṃ» y «kubherañca». La construcción de la última línea y la forma «sampada» no son seguras."),
  "w": [
   _db(), _ca(), _dn(), _ca(), _kir(), _sls(), _sab(),
   W("vāma haste", "இடது கையில்", "in der linken Hand", "in the left hand", "dans la main gauche", "en la mano izquierda"),
   _tu(),
   W("padmañ", "தாமரையை", "den Lotos", "the lotus", "le lotus", "el loto"),
   _ca(),
   W("padma pīṭhe", "தாமரை பீடத்தில்", "auf einem Lotossitz", "on a lotus seat", "sur un siège de lotus", "sobre un asiento de loto"),
   _tu(),
   W("saṃsthitam", "அமர்ந்தவரை", "thronend", "seated", "assis", "sentado"),
   W("padmanidhiṃ", "பத்ம நிதியை", "Padmanidhi", "Padmanidhi", "Padmanidhi", "Padmanidhi"),
   _kub(), _ca(), _dsn(),
  ]},
 251: {
  "t": L(
   "பொன்னிறத்தவர், மகாதேவர், கிரீடம் மகுடத்தால் ஒளிர்பவர்; இடது மேல் கையில் சங்கு, இடது கீழ் கையில் கதை ஏந்தியவர்; வலது கீழ் கையில் சக்கரம், வலது மேல் கையில் தாமரை உடையவர்; எல்லா நல்லிலக்கணங்களும் கொண்ட புருஷோத்தமரை வணங்குகிறேன்.",
   "Den Goldfarbenen, den grossen Gott, strahlend mit Krone und Diadem, oben links mit der Muschel, unten links die Keule tragend, unten rechts mit dem Diskus, oben rechts mit dem Lotos in der Hand, mit allen guten Merkmalen versehen: Puruṣottama verehre ich.",
   "The golden-coloured one, the great god, shining with crown and diadem, with the conch in the upper left hand, holding the mace in the lower left, the discus in the lower right hand, the lotus in the upper right, endowed with all auspicious marks: to Puruṣottama I bow.",
   "Le dieu couleur d'or, le grand dieu, resplendissant de couronne et de diadème, la conque dans la main supérieure gauche, tenant la massue en bas à gauche, le disque dans la main inférieure droite, le lotus en haut à droite, doté de tous les signes favorables : je m'incline devant Puruṣottama.",
   "Al de color dorado, el gran dios, resplandeciente con corona y diadema, con la caracola en la mano superior izquierda, que sostiene la maza abajo a la izquierda, el disco en la mano inferior derecha, el loto arriba a la derecha, dotado de todas las marcas propicias: me inclino ante Puruṣottama."),
  "e": L(
   "புருஷோத்தமர் (உத்தம புருஷர்) விஷ்ணுவின் பெயர். இங்கு அவர் பொன்னிறத்தவர், நான்கு கைகளில் சங்கு, கதை, சக்கரம், தாமரை; ஒவ்வொன்றின் இடமும் கூறப்படுகிறது. அச்சில் „makuṭojvalaṃ“ என உள்ளது „makuṭojjvalam“ எனத் திருத்தப்பட்டது.",
   "Puruṣottama („höchster Mensch“) ist ein Name Viṣṇus. Hier ist er goldfarben und trägt in vier Händen Muschel, Keule, Diskus und Lotos; der Vers nennt für jedes Attribut die Hand. Der Druck hat „makuṭojvalaṃ“, korrigiert zu „makuṭojjvalam“.",
   "Puruṣottama (“supreme person”) is a name of Viṣṇu. Here he is golden and holds conch, mace, discus and lotus in four hands; the verse names the hand for each attribute. The print has “makuṭojvalaṃ”, corrected to “makuṭojjvalam”.",
   "Puruṣottama (« personne suprême ») est un nom de Viṣṇu. Ici il est couleur d'or et tient en quatre mains conque, massue, disque et lotus ; le vers indique la main de chaque attribut. L'imprimé a « makuṭojvalaṃ », corrigé en « makuṭojjvalam ».",
   "Puruṣottama («persona suprema») es un nombre de Viṣṇu. Aquí es de color dorado y sostiene en cuatro manos caracola, maza, disco y loto; el verso indica la mano de cada atributo. La impresión tiene «makuṭojvalaṃ», corregido a «makuṭojjvalam»."),
  "w": [
   W("svarṇa varṇaṃ", "பொன்னிறத்தவரை", "goldfarben", "golden-coloured", "couleur d'or", "de color dorado"),
   W("mahādevaṃ", "மகாதேவரை", "den grossen Gott", "the great god", "le grand dieu", "el gran dios"),
   _kir(),
   W("vāmordhva", "இடது மேல்", "oben links", "upper left", "en haut à gauche", "superior izquierda"),
   W("kare", "கையில்", "in der Hand", "in the hand", "dans la main", "en la mano"),
   W("śaṅkhaṃ", "சங்கை", "die Muschel", "the conch", "la conque", "la caracola"),
   W("vāmādhaḥ", "இடது கீழ்", "unten links", "lower left", "en bas à gauche", "inferior izquierda"),
   W("gadā dhāriṇam", "கதையை ஏந்தியவரை", "die Keule tragend", "holding the mace", "tenant la massue", "que sostiene la maza"),
   W("dakṣādhaḥ", "வலது கீழ்", "unten rechts", "lower right", "en bas à droite", "inferior derecha"),
   W("kare", "கையில்", "in der Hand", "in the hand", "dans la main", "en la mano"),
   W("cakraṃ", "சக்கரத்தை", "den Diskus", "the discus", "le disque", "el disco"),
   W("dakṣordhve", "வலது மேலில்", "oben rechts", "upper right", "en haut à droite", "superior derecha"),
   W("padma hastakam", "கையில் தாமரை உடையவரை", "mit dem Lotos in der Hand", "with the lotus in hand", "le lotus en main", "con el loto en la mano"),
   W("sarva lakṣaṇa saṃyuktaṃ", "எல்லா நல்லிலக்கணங்களும் கொண்டவரை", "mit allen guten Merkmalen versehen", "endowed with all auspicious marks", "doté de tous les signes favorables", "dotado de todas las marcas propicias"),
   W("namāmi", "வணங்குகிறேன்", "ich verehre", "I bow to", "je m'incline devant", "me inclino ante"),
   W("puruṣottamam", "புருஷோத்தமரை", "Puruṣottama", "Puruṣottama", "Puruṣottama", "Puruṣottama"),
  ]},
 252: {
  "t": L(
   "உபேந்திரனின் (விஷ்ணுவின்) முன்னே பறவை (கருடன்), குடாகேசர், கூப்பிய கைகளுடன், வலது முழங்காலைத் தரையில் வைத்தவர், தலையில் நாகங்களால் அணிசெய்யப்பட்டவர்; தடித்த கணைக்கால்கள், மனிதக் கழுத்து, உயர்ந்த மூக்கு, மனித உடல் உடையவர்; இரு கைகளும் சிறகுகளும் உடையவராக வினதையின் மகன் (கருடன்) அமைக்கப்பட வேண்டும்.",
   "Vor Upendra (Viṣṇu) der Vogel, guḍākeśa, mit gefalteten Händen, das rechte Knie auf dem Boden, am Haupt mit Schlangen geschmückt; mit kräftigen Unterschenkeln, menschlichem Hals, hoher Nase und menschlichem Körper, zweiarmig und mit Flügeln versehen: so ist der Sohn der Vinatā darzustellen.",
   "Before Upendra (Viṣṇu) the bird, guḍākeśa, with joined palms, the right knee on the ground, adorned with serpents on the head; with stout shanks, a human neck, a high nose and a human body, two-armed and furnished with wings: thus is the son of Vinatā to be made.",
   "Devant Upendra (Viṣṇu) l'oiseau, guḍākeśa, les mains jointes, le genou droit au sol, la tête ornée de serpents ; aux jambes robustes, au cou humain, au nez haut et au corps humain, à deux bras et pourvu d'ailes : ainsi doit être figuré le fils de Vinatā.",
   "Ante Upendra (Viṣṇu) el ave, guḍākeśa, con las manos juntas, la rodilla derecha en el suelo, adornado con serpientes en la cabeza; de piernas robustas, cuello humano, nariz alta y cuerpo humano, de dos brazos y provisto de alas: así ha de representarse al hijo de Vinatā."),
  "e": L(
   "இது கருடனின் உருவ விதி: விஷ்ணுவின் முன் கூப்பிய கைகளுடன், ஒரு முழங்கால் தரையில், மனித உடல், இரு கைகள், சிறகுகள், தலையில் நாகங்கள். „kartavyaḥ“ (அமைக்கப்பட வேண்டும்) என்பதால் இது சிற்ப நூல் வகையைச் சேர்ந்தது போலத் தெரிகிறது. அச்சில் „gaṇo“, „mūrdhtā“ என உள்ளவை „gato“, „mūrdhnā“ எனத் திருத்தப்பட்டன. „guḍākeśaḥ“ என்பதன் பொருள் இங்கு உறுதியில்லை (சொல்லளவில் சுருண்ட முடி உடையவர்).",
   "Bildvorschrift für Garuḍa: vor Viṣṇu mit gefalteten Händen, ein Knie am Boden, menschlicher Körper, zwei Arme, Flügel, Schlangen am Haupt. Das Wort „kartavyaḥ“ („ist darzustellen“) zeigt eine Anweisung für Bildhauer. Der Druck hat „gaṇo“ und „mūrdhtā“, korrigiert zu „gato“ und „mūrdhnā“. Die Bedeutung von „guḍākeśaḥ“ ist hier nicht sicher (wörtlich etwa „mit gedrehtem Haar“).",
   "Iconographic rule for Garuḍa: before Viṣṇu with joined palms, one knee on the ground, a human body, two arms, wings, serpents on the head. The word “kartavyaḥ” (“is to be made”) marks an instruction for image makers. The print has “gaṇo” and “mūrdhtā”, corrected to “gato” and “mūrdhnā”. The meaning of “guḍākeśaḥ” here is not certain (literally about “with twisted hair”).",
   "Règle iconographique pour Garuḍa : devant Viṣṇu les mains jointes, un genou au sol, un corps humain, deux bras, des ailes, des serpents sur la tête. Le mot « kartavyaḥ » (« doit être figuré ») marque une instruction pour les sculpteurs. L'imprimé a « gaṇo » et « mūrdhtā », corrigés en « gato » et « mūrdhnā ». Le sens de « guḍākeśaḥ » n'est pas certain ici (littéralement environ « aux cheveux tordus »).",
   "Regla iconográfica para Garuḍa: ante Viṣṇu con las manos juntas, una rodilla en el suelo, cuerpo humano, dos brazos, alas, serpientes en la cabeza. La palabra «kartavyaḥ» («ha de representarse») indica una instrucción para escultores. La impresión tiene «gaṇo» y «mūrdhtā», corregidos a «gato» y «mūrdhnā». El sentido de «guḍākeśaḥ» aquí no es seguro (literalmente aproximadamente «de cabello retorcido»)."),
  "w": [
   W("upendrasyāgrataḥ", "உபேந்திரனின் (விஷ்ணுவின்) முன்னே", "vor Upendra (Viṣṇu)", "before Upendra (Viṣṇu)", "devant Upendra (Viṣṇu)", "ante Upendra (Viṣṇu)"),
   W("pakṣī", "பறவை", "der Vogel", "the bird", "l'oiseau", "el ave"),
   W("guḍākeśaḥ", "குடாகேசர் (சுருண்ட முடியுடையவர்? உறுதியில்லை)", "guḍākeśa (mit gedrehtem Haar? unsicher)", "guḍākeśa (with twisted hair? uncertain)", "guḍākeśa (aux cheveux tordus ? incertain)", "guḍākeśa (de cabello retorcido? incierto)"),
   W("kṛtāñjaliḥ", "கூப்பிய கைகளுடன்", "mit gefalteten Händen", "with joined palms", "les mains jointes", "con las manos juntas"),
   W("savya jānu", "வலது முழங்கால்", "das rechte Knie", "the right knee", "le genou droit", "la rodilla derecha"),
   W("gato", "வைத்தவர் (பொருந்தியவர்)", "gesetzt", "placed", "posé", "puesta"),
   W("bhūmau", "தரையில்", "auf dem Boden", "on the ground", "au sol", "en el suelo"),
   W("mūrdhnā", "தலையால் (தலையில்)", "am Haupt", "on the head", "sur la tête", "en la cabeza"),
   _ca(),
   W("phaṇi maṇḍitaḥ", "நாகங்களால் அணிசெய்யப்பட்டவர்", "mit Schlangen geschmückt", "adorned with serpents", "orné de serpents", "adornado con serpientes"),
   W("sthūla jaṅgho", "தடித்த கணைக்கால்கள் உடையவர்", "mit kräftigen Unterschenkeln", "with stout shanks", "aux jambes robustes", "de piernas robustas"),
   W("nara grīvas", "மனிதக் கழுத்து உடையவர்", "mit menschlichem Hals", "with a human neck", "au cou humain", "de cuello humano"),
   W("tuṅga nāso", "உயர்ந்த மூக்கு உடையவர்", "mit hoher Nase", "with a high nose", "au nez haut", "de nariz alta"),
   W("narāṅgakaḥ", "மனித உடல் உடையவர்", "mit menschlichem Körper", "with a human body", "au corps humain", "de cuerpo humano"),
   W("dvibāhuḥ", "இரு கைகள் உடையவர்", "zweiarmig", "two-armed", "à deux bras", "de dos brazos"),
   W("pakṣa yuktaś", "சிறகுகள் உடையவர்", "mit Flügeln versehen", "furnished with wings", "pourvu d'ailes", "provisto de alas"),
   _ca(),
   W("kartavyo", "அமைக்கப்பட வேண்டும்", "ist darzustellen", "is to be made", "doit être figuré", "ha de representarse"),
   W("vinatā sutaḥ", "வினதையின் மகன் (கருடன்)", "der Sohn der Vinatā (Garuḍa)", "the son of Vinatā (Garuḍa)", "le fils de Vinatā (Garuḍa)", "el hijo de Vinatā (Garuḍa)"),
  ]},
 253: {
  "t": L(
   "நான்கு கைகள், இரு கண்கள் உடையவர், சங்கு, சக்கரம், கதை ஏந்தியவர், சுட்டுவிரல் நீட்டிய கை (தர்ஜனி) உடையவர், நிர்மால்யம் முதலியவற்றால் அணிசெய்யப்பட்டவர், வலது காலை நீட்டி, இடது காலை மடக்கியவர், கிரீடம் மகுடம் அணிந்தவர் — விஷ்வக்ஸேனரை நான் வழிபடுகிறேன்.",
   "Vierarmig und zweiäugig, Muschel, Diskus und Keule tragend, mit einer Hand in der Drohgeste (tarjanī, ausgestreckter Zeigefinger), mit Nirmālya und anderem geschmückt, den rechten Fuss ausgestreckt, den linken Fuss angezogen, mit Krone und Diadem: Viṣvaksena verehre ich.",
   "Four-armed and two-eyed, bearing conch, discus and mace, with one hand in the threatening gesture (tarjanī, index finger raised), adorned with nirmālya and the like, the right foot stretched out, the left foot drawn in, wearing crown and diadem: Viṣvaksena I worship.",
   "À quatre bras et deux yeux, portant conque, disque et massue, une main dans le geste de menace (tarjanī, index levé), orné de nirmālya et d'autres choses, le pied droit étendu, le pied gauche replié, portant couronne et diadème : je vénère Viṣvaksena.",
   "De cuatro brazos y dos ojos, portando caracola, disco y maza, con una mano en el gesto de amenaza (tarjanī, índice levantado), adornado con nirmālya y otras cosas, el pie derecho extendido, el pie izquierdo recogido, con corona y diadema: venero a Viṣvaksena."),
  "e": L(
   "விஷ்வக்ஸேனர் விஷ்ணுவின் சேனைத் தலைவர். இங்கு நான்கு கைகள், சங்கு, சக்கரம், கதை, சுட்டுவிரல் முத்திரை, ஒரு கால் நீட்டி ஒரு கால் மடக்கிய அமர்வு கூறப்படுகின்றன. நிர்மால்யம் என்பது இறைவனுக்குச் சாற்றி எடுத்த மலர் முதலியன; திருமலையில் வேங்கடேசருக்குச் சாற்றிய மலர்கள் விஷ்வக்ஸேனருக்கு அளிக்கப்படுவதாகக் கூறப்படுகிறது. அச்சில் „takṣa“, „maghuṭa“ என உள்ளவை „dakṣa“, „makuṭa“ எனத் திருத்தப்பட்டன. தலைப்பு சண்டேஸ்வரரையும் சேர்த்துக் குறிப்பிடுகிறது; வசனம் விஷ்வக்ஸேனரை மட்டுமே கூறுகிறது.",
   "Viṣvaksena ist der Heerführer Viṣṇus. Der Vers nennt vier Arme, Muschel, Diskus und Keule, die Zeigefinger-Geste und eine Haltung mit einem ausgestreckten und einem angezogenen Fuss. Nirmālya sind die vom Gott abgenommenen Blumen und Gaben; in Tirumala werden die Blumen Veṅkaṭeśvaras nach Berichten Viṣvaksena dargebracht. Der Druck hat „takṣa“ und „maghuṭa“, korrigiert zu „dakṣa“ und „makuṭa“. Die Überschrift nennt auch Caṇḍeśvara, der Vers nur Viṣvaksena.",
   "Viṣvaksena is the commander of Viṣṇu's army. The verse names four arms, conch, discus and mace, the index-finger gesture and a posture with one foot stretched out and one drawn in. Nirmālya are the flowers and offerings removed from the deity; at Tirumala the flowers of Veṅkaṭeśvara are reported to be offered to Viṣvaksena. The print has “takṣa” and “maghuṭa”, corrected to “dakṣa” and “makuṭa”. The heading also names Caṇḍeśvara, the verse only Viṣvaksena.",
   "Viṣvaksena est le chef de l'armée de Viṣṇu. Le vers mentionne quatre bras, conque, disque et massue, le geste de l'index et une posture avec un pied étendu et l'autre replié. Le nirmālya, ce sont les fleurs et offrandes retirées de la divinité ; à Tirumala, les fleurs de Veṅkaṭeśvara sont, selon les récits, offertes à Viṣvaksena. L'imprimé a « takṣa » et « maghuṭa », corrigés en « dakṣa » et « makuṭa ». Le titre nomme aussi Caṇḍeśvara, le vers seulement Viṣvaksena.",
   "Viṣvaksena es el jefe del ejército de Viṣṇu. El verso menciona cuatro brazos, caracola, disco y maza, el gesto del índice y una postura con un pie extendido y otro recogido. El nirmālya son las flores y ofrendas retiradas de la deidad; en Tirumala, según se relata, las flores de Veṅkaṭeśvara se ofrecen a Viṣvaksena. La impresión tiene «takṣa» y «maghuṭa», corregidos a «dakṣa» y «makuṭa». El título nombra también a Caṇḍeśvara, el verso solo a Viṣvaksena."),
  "w": [
   W("caturbhujaṃ", "நான்கு கைகள் உடையவரை", "vierarmig", "four-armed", "à quatre bras", "de cuatro brazos"),
   _dn(), _ca(),
   W("śaṅkha cakra gadā dharam", "சங்கு, சக்கரம், கதை ஏந்தியவரை", "Muschel, Diskus und Keule tragend", "bearing conch, discus and mace", "portant conque, disque et massue", "que porta caracola, disco y maza"),
   W("tarjanī hasta saṃyuktaṃ", "சுட்டுவிரல் நீட்டிய கை உடையவரை", "mit der Hand in der Zeigefinger-Geste", "with a hand in the index-finger gesture", "avec une main dans le geste de l'index", "con una mano en el gesto del índice"),
   W("nirmālyādi vibhūṣitam", "நிர்மால்யம் முதலியவற்றால் அணிசெய்யப்பட்டவரை", "mit Nirmālya und anderem geschmückt", "adorned with nirmālya and the like", "orné de nirmālya et d'autres choses", "adornado con nirmālya y otras cosas"),
   W("prasāritaṃ", "நீட்டியதாக", "ausgestreckt", "stretched out", "étendu", "extendido"),
   W("dakṣa pādam", "வலது காலை", "den rechten Fuss", "the right foot", "le pied droit", "el pie derecho"),
   W("ākuñcitaṃ", "மடக்கியதாக", "angezogen", "drawn in", "replié", "recogido"),
   W("vāma pādakam", "இடது காலை", "den linken Fuss", "the left foot", "le pied gauche", "el pie izquierdo"),
   W("kirīṭa makuṭopetaṃ", "கிரீடம் மகுடம் அணிந்தவரை", "mit Krone und Diadem", "wearing crown and diadem", "portant couronne et diadème", "con corona y diadema"),
   W("viṣvaksenam", "விஷ்வக்ஸேனரை", "Viṣvaksena", "Viṣvaksena", "Viṣvaksena", "Viṣvaksena"),
   W("ahaṃ", "நான்", "ich", "I", "je", "yo"),
   W("bhaje", "வழிபடுகிறேன்", "verehre", "worship", "vénère", "venero"),
  ]},
 254: {
  "t": L(
   "மது பாத்திரம், வாள், ஜபமாலை, கமண்டலம் ஏந்தியவர், முக்கண்ணர், வரம் அருள்பவர், அமைதியானவர், இளமை வடிவினர், ஆடையற்றவர், பிராம்மி சக்தியுடன் இருப்பவர், அன்னத்தின் மேல் ஏறியவர், நல்ல அணிகலன்கள் உடையவர், வெண்ணிறத்தவர், கருணையின் வடிவம் — அசிதாங்கரை நான் வழிபடுகிறேன்.",
   "Trinkgefäss, Schwert, Gebetskette und Wassertopf tragend, dreiäugig, Gaben gewährend, friedvoll, jugendlich, nackt, von der Śakti Brāhmī begleitet, auf dem Schwan reitend, schön geschmückt, von weisser Farbe, Verkörperung des Erbarmens: Asitāṅga verehre ich.",
   "Holding drinking vessel, sword, rosary and water pot, three-eyed, granting boons, peaceful, youthful, sky-clad, accompanied by the Śakti Brāhmī, riding the swan, finely adorned, white in colour, the embodiment of compassion: Asitāṅga I worship.",
   "Tenant coupe à boire, épée, chapelet et aiguière, aux trois yeux, accordant des faveurs, paisible, juvénile, nu, accompagné de la Śakti Brāhmī, monté sur le cygne, bien paré, de couleur blanche, incarnation de la compassion : je vénère Asitāṅga.",
   "Sosteniendo copa de beber, espada, rosario y jarra de agua, de tres ojos, que concede dones, sereno, juvenil, desnudo, acompañado de la Śakti Brāhmī, montado en el cisne, bien adornado, de color blanco, encarnación de la compasión: venero a Asitāṅga."),
  "e": L(
   _BHE[0] + " அசிதாங்க பைரவர்: பிராம்மி சக்தி, அன்ன வாகனம், வெண்ணிறம்; கைகளில் பானபாத்திரம், வாள், ஜபமாலை, கமண்டலம் — இவை விக்கிபீடியாவில் கூறப்பட்டவற்றுடன் ஒத்துள்ளன." + _BHT[0] + " அச்சில் „triṇetraṃ“ என உள்ளது „trinetraṃ“ எனத் திருத்தப்பட்டது; மூன்றாம் வரியின் முதல் பாதத்தில் ஒரு அசை குறைவு.",
   _BHE[1] + " Asitāṅga: Śakti Brāhmī, Schwan als Reittier, weisse Farbe; in den Händen Trinkgefäss, Schwert, Gebetskette und Wassertopf, was zur Beschreibung bei Wikipedia passt." + _BHT[1] + " Der Druck hat „triṇetraṃ“, korrigiert zu „trinetraṃ“; dem Anfang der dritten Zeile fehlt eine Silbe.",
   _BHE[2] + " Asitāṅga: Śakti Brāhmī, the swan as mount, white colour; in the hands drinking vessel, sword, rosary and water pot, which matches the description on Wikipedia." + _BHT[2] + " The print has “triṇetraṃ”, corrected to “trinetraṃ”; the start of the third line is one syllable short.",
   _BHE[3] + " Asitāṅga : Śakti Brāhmī, le cygne pour monture, couleur blanche ; dans les mains coupe, épée, chapelet et aiguière, ce qui concorde avec la description de Wikipédia." + _BHT[3] + " L'imprimé a « triṇetraṃ », corrigé en « trinetraṃ » ; au début de la troisième ligne il manque une syllabe.",
   _BHE[4] + " Asitāṅga: Śakti Brāhmī, el cisne como montura, color blanco; en las manos copa, espada, rosario y jarra de agua, lo que concuerda con la descripción de Wikipedia." + _BHT[4] + " La impresión tiene «triṇetraṃ», corregido a «trinetraṃ»; al comienzo de la tercera línea falta una sílaba."),
  "w": [
   W("pāna pātrañ", "மது பாத்திரத்தை", "das Trinkgefäss", "the drinking vessel", "la coupe à boire", "la copa de beber"),
   _ca(),
   W("khaḍgañ", "வாளை", "das Schwert", "the sword", "l'épée", "la espada"),
   _ca(),
   W("akṣa mālāṃ", "ஜபமாலையை", "die Gebetskette", "the rosary", "le chapelet", "el rosario"),
   W("kamaṇḍalum", "கமண்டலத்தை", "den Wassertopf", "the water pot", "l'aiguière", "la jarra de agua"),
   _tn(), _vd(), _sh(), _kum(), _ca(), _dig(),
   W("brāhmī śakti", "பிராம்மி சக்தியுடன்", "die Śakti Brāhmī", "the Śakti Brāhmī", "la Śakti Brāhmī", "la Śakti Brāhmī"),
   _sah(),
   W("haṃsārūḍhaṃ", "அன்னத்தின் மேல் ஏறியவரை", "auf dem Schwan reitend", "riding the swan", "monté sur le cygne", "montado en el cisne"),
   W("subhūṣaṇam", "நல்ல அணிகலன்கள் உடையவரை", "schön geschmückt", "finely adorned", "bien paré", "bien adornado"),
   W("śveta varṇaṃ", "வெண்ணிறத்தவரை", "von weisser Farbe", "white in colour", "de couleur blanche", "de color blanco"),
   W("kṛpā mūrtim", "கருணையின் வடிவத்தை", "Verkörperung des Erbarmens", "embodiment of compassion", "incarnation de la compassion", "encarnación de la compasión"),
   W("asitāṅgaṃ", "அசிதாங்கரை", "Asitāṅga", "Asitāṅga", "Asitāṅga", "Asitāṅga"),
   W("bhajāmy", "வழிபடுகிறேன்", "verehre", "worship", "vénère", "venero"),
   W("aham", "நான்", "ich", "I", "je", "yo"),
  ]},
 255: {
  "t": L(
   "கோடரி, வில், வாள், பாசம் ஏந்தியவர், முக்கண்ணர், வரம் அருள்பவர், அமைதியானவர், இளமை வடிவினர், ஆடையற்றவர், மாகேஸ்வரி சக்தியுடன் கூடியவர், காளையின் மேல் ஏறியவர், புன்னகை முகத்தவர், தூய படிகம் போன்றவர் — ருரு பைரவரை வணங்குகிறேன்.",
   "Axt, Bogen, Schwert und Schlinge ebenso tragend, dreiäugig, Gaben gewährend, friedvoll, jugendlich, nackt, mit der Śakti Māheśvarī vereint, auf dem Stier reitend, mit lächelndem Gesicht, gleich reinem Kristall: Ruru Bhairava verehre ich.",
   "Axe, bow, sword and noose likewise (holding), three-eyed, granting boons, peaceful, youthful, sky-clad, united with the Śakti Māheśvarī, riding the bull, with a smiling face, like pure crystal: to Ruru Bhairava I bow.",
   "Hache, arc, épée et lacet de même (tenant), aux trois yeux, accordant des faveurs, paisible, juvénile, nu, uni à la Śakti Māheśvarī, monté sur le taureau, au visage souriant, semblable au pur cristal : je m'incline devant Ruru Bhairava.",
   "Hacha, arco, espada y lazo asimismo (sosteniendo), de tres ojos, que concede dones, sereno, juvenil, desnudo, unido a la Śakti Māheśvarī, montado en el toro, de rostro sonriente, semejante al cristal puro: me inclino ante Ruru Bhairava."),
  "e": L(
   _BHE[0] + " ருரு பைரவர்: மாகேஸ்வரி சக்தி, காளை வாகனம்; இந்த வசனத்தில் நிறம் தூய படிகம் போன்றது, கைகளில் கோடரி, வில், வாள், பாசம்." + _BHT[0] + " அச்சில் „smitāsanaṃ“ என உள்ளது; „smitānanam“ (புன்னகை முகம்) எனத் திருத்தப்பட்டது, இது உறுதியில்லை. „triṇetraṃ“, „vṛṣabhārūḍaṃ“ ஆகியவையும் திருத்தப்பட்டன.",
   _BHE[1] + " Ruru: Śakti Māheśvarī, Stier als Reittier; in diesem Vers wie reiner Kristall, in den Händen Axt, Bogen, Schwert und Schlinge." + _BHT[1] + " Der Druck hat „smitāsanaṃ“; korrigiert zu „smitānanam“ („mit lächelndem Gesicht“), das ist nicht sicher. Auch „triṇetraṃ“ und „vṛṣabhārūḍaṃ“ sind korrigiert.",
   _BHE[2] + " Ruru: Śakti Māheśvarī, the bull as mount; in this verse like pure crystal, holding axe, bow, sword and noose." + _BHT[2] + " The print has “smitāsanaṃ”; corrected to “smitānanam” (“with a smiling face”), which is not certain. “triṇetraṃ” and “vṛṣabhārūḍaṃ” are corrected too.",
   _BHE[3] + " Ruru : Śakti Māheśvarī, le taureau pour monture ; dans ce vers semblable au pur cristal, tenant hache, arc, épée et lacet." + _BHT[3] + " L'imprimé a « smitāsanaṃ » ; corrigé en « smitānanam » (« au visage souriant »), ce qui n'est pas certain. « triṇetraṃ » et « vṛṣabhārūḍaṃ » sont aussi corrigés.",
   _BHE[4] + " Ruru: Śakti Māheśvarī, el toro como montura; en este verso semejante al cristal puro, con hacha, arco, espada y lazo." + _BHT[4] + " La impresión tiene «smitāsanaṃ»; corregido a «smitānanam» («de rostro sonriente»), lo cual no es seguro. También se corrigen «triṇetraṃ» y «vṛṣabhārūḍaṃ»."),
  "w": [
   W("paraśuñ", "கோடரியை", "die Axt", "the axe", "la hache", "el hacha"),
   _ca(),
   W("dhanuś", "வில்லை", "den Bogen", "the bow", "l'arc", "el arco"),
   _cai(),
   W("khaḍga pāśaṃ", "வாளையும் பாசத்தையும்", "Schwert und Schlinge", "sword and noose", "épée et lacet", "espada y lazo"),
   _tth(),
   _tn(), _vd(), _sh(), _kum(), _ca(), _dig(),
   W("māheśvarī samāyuktaṃ", "மாகேஸ்வரி சக்தியுடன் கூடியவரை", "mit Māheśvarī vereint", "united with Māheśvarī", "uni à Māheśvarī", "unido a Māheśvarī"),
   W("vṛṣabhārūḍhaṃ", "காளையின் மேல் ஏறியவரை", "auf dem Stier reitend", "riding the bull", "monté sur le taureau", "montado en el toro"),
   W("smitānanam", "புன்னகை முகத்தவரை", "mit lächelndem Gesicht", "with a smiling face", "au visage souriant", "de rostro sonriente"),
   W("śuddha sphaṭika saṅkāśaṃ", "தூய படிகம் போன்றவரை", "gleich reinem Kristall", "like pure crystal", "semblable au pur cristal", "semejante al cristal puro"),
   W("namāmi", "வணங்குகிறேன்", "ich verehre", "I bow to", "je m'incline devant", "me inclino ante"),
   W("ruru bhairavam", "ருரு பைரவரை", "Ruru Bhairava", "Ruru Bhairava", "Ruru Bhairava", "Ruru Bhairava"),
  ]},
 256: {
  "t": L(
   "வில், அம்பு ஏந்தியவர், அவ்வாறே வாளும் பாசமும் உடையவர், முக்கண்ணர், வரம் அருள்பவர், அமைதியானவர், இளமை வடிவினர், ஆடையற்றவர், கௌமாரி சக்தியுடன் இருப்பவர், மயில் வாகனம் கொண்டவர், வெண்மை நிறம் தாங்கிய தேவர் — ஸ்ரீ சண்ட பைரவரை வணங்குகிறேன்.",
   "Bogen und Pfeil tragend und ebenso Schwert und Schlinge, dreiäugig, Gaben gewährend, friedvoll, jugendlich, nackt, von der Śakti Kaumārī begleitet, mit dem Pfau als Reittier, von heller Farbe, den Gott: den ehrwürdigen Caṇḍa Bhairava preise ich.",
   "Bearing bow and arrow and likewise sword and noose, three-eyed, granting boons, peaceful, youthful, sky-clad, accompanied by the Śakti Kaumārī, with the peacock as mount, of fair colour, the god: the revered Caṇḍa Bhairava I salute.",
   "Portant arc et flèche et de même épée et lacet, aux trois yeux, accordant des faveurs, paisible, juvénile, nu, accompagné de la Śakti Kaumārī, avec le paon pour monture, de couleur claire, le dieu : je salue le vénérable Caṇḍa Bhairava.",
   "Portando arco y flecha y asimismo espada y lazo, de tres ojos, que concede dones, sereno, juvenil, desnudo, acompañado de la Śakti Kaumārī, con el pavo real como montura, de color claro, el dios: saludo al venerable Caṇḍa Bhairava."),
  "e": L(
   _BHE[0] + " சண்ட பைரவர்: கௌமாரி சக்தி, மயில் வாகனம், வெண்மை (கௌர) நிறம்; கைகளில் வில், அம்பு, வாள், பாசம்." + _BHT[0] + " அச்சில் „triṇetiṃ“, „kaumāri“ என உள்ளவை „trinetraṃ“, „kaumārī“ எனத் திருத்தப்பட்டன.",
   _BHE[1] + " Caṇḍa: Śakti Kaumārī, Pfau als Reittier, helle (gaura) Farbe; in den Händen Bogen, Pfeil, Schwert und Schlinge." + _BHT[1] + " Der Druck hat „triṇetiṃ“ und „kaumāri“, korrigiert zu „trinetraṃ“ und „kaumārī“.",
   _BHE[2] + " Caṇḍa: Śakti Kaumārī, the peacock as mount, fair (gaura) colour; in the hands bow, arrow, sword and noose." + _BHT[2] + " The print has “triṇetiṃ” and “kaumāri”, corrected to “trinetraṃ” and “kaumārī”.",
   _BHE[3] + " Caṇḍa : Śakti Kaumārī, le paon pour monture, couleur claire (gaura) ; dans les mains arc, flèche, épée et lacet." + _BHT[3] + " L'imprimé a « triṇetiṃ » et « kaumāri », corrigés en « trinetraṃ » et « kaumārī ».",
   _BHE[4] + " Caṇḍa: Śakti Kaumārī, el pavo real como montura, color claro (gaura); en las manos arco, flecha, espada y lazo." + _BHT[4] + " La impresión tiene «triṇetiṃ» y «kaumāri», corregidos a «trinetraṃ» y «kaumārī»."),
  "w": [
   W("dhanur bāṇa dharaṃ", "வில், அம்பு ஏந்தியவரை", "Bogen und Pfeil tragend", "bearing bow and arrow", "portant arc et flèche", "que porta arco y flecha"),
   _cai(),
   W("khaḍgaṃ", "வாளை", "das Schwert", "the sword", "l'épée", "la espada"),
   W("pāśaṃ", "பாசத்தை", "die Schlinge", "the noose", "le lacet", "el lazo"),
   _tth(),
   _tn(), _vd(), _sh(), _kum(), _ca(), _dig(),
   W("kaumārī śakti", "கௌமாரி சக்தியுடன்", "die Śakti Kaumārī", "the Śakti Kaumārī", "la Śakti Kaumārī", "la Śakti Kaumārī"),
   _sah(),
   W("śikhi vāhana saṃyutam", "மயில் வாகனம் கொண்டவரை", "mit dem Pfau als Reittier", "with the peacock as mount", "avec le paon pour monture", "con el pavo real como montura"),
   W("gaura varṇa dharaṃ", "வெண்மை நிறம் தாங்கியவரை", "von heller Farbe", "of fair colour", "de couleur claire", "de color claro"),
   W("devaṃ", "தேவரை", "den Gott", "the god", "le dieu", "el dios"),
   W("vande", "வணங்குகிறேன்", "ich preise", "I salute", "je salue", "saludo"),
   W("śrī caṇḍa bhairavam", "ஸ்ரீ சண்ட பைரவரை", "den ehrwürdigen Caṇḍa Bhairava", "the revered Caṇḍa Bhairava", "le vénérable Caṇḍa Bhairava", "al venerable Caṇḍa Bhairava"),
  ]},
 257: {
  "t": L(
   "சங்கு, சக்கரம் ஏந்திய தேவர், மது பாத்திரமும் கதையும் ஏந்தியவர், முக்கண்ணர், வரம் அருள்பவர், அமைதியானவர், இளமை வடிவினர், ஆடையற்றவர், வைஷ்ணவி சக்தியுடன் இருப்பவர், கருடன் மேல் அமர்ந்தவர், நீல நிறத்தவர், நல்ல அணிகலன்கள் நிறைந்தவர் — க்ரோதனன் எனப்படும் நல்ல பைரவரை (வணங்குகிறேன்).",
   "Den Gott, der Muschel und Diskus trägt, Trinkgefäss und Keule tragend, dreiäugig, Gaben gewährend, friedvoll, jugendlich, nackt, von der Śakti Vaiṣṇavī begleitet, auf Garuḍa thronend, von blauer Farbe, reich an schönem Schmuck: den edlen Bhairava namens Krodhana (verehre ich).",
   "The god bearing conch and discus, holding drinking vessel and mace, three-eyed, granting boons, peaceful, youthful, sky-clad, accompanied by the Śakti Vaiṣṇavī, seated on Garuḍa, blue in colour, rich in fine ornaments: the noble Bhairava called Krodhana (I worship).",
   "Le dieu portant conque et disque, tenant coupe à boire et massue, aux trois yeux, accordant des faveurs, paisible, juvénile, nu, accompagné de la Śakti Vaiṣṇavī, assis sur Garuḍa, de couleur bleue, riche de belles parures : le noble Bhairava nommé Krodhana (je vénère).",
   "Al dios que porta caracola y disco, que sostiene copa de beber y maza, de tres ojos, que concede dones, sereno, juvenil, desnudo, acompañado de la Śakti Vaiṣṇavī, sentado sobre Garuḍa, de color azul, rico en bellos adornos: al noble Bhairava llamado Krodhana (venero)."),
  "e": L(
   _BHE[0] + " க்ரோதன பைரவர்: வைஷ்ணவி சக்தி, கருட வாகனம், நீல நிறம்; கைகளில் சங்கு, சக்கரம், பானபாத்திரம், கதை — இவை விக்கிபீடியாவின் விவரத்துடன் ஒத்துள்ளன." + _BHT[0] + " அச்சில் „krotanākhyaṃ“, „subhūṣāḍyaṃ“, „triṇetraṃ“ என உள்ளவை „krodhanākhyaṃ“, „subhūṣāḍhyaṃ“, „trinetraṃ“ எனத் திருத்தப்பட்டன.",
   _BHE[1] + " Krodhana: Śakti Vaiṣṇavī, Garuḍa als Reittier, blaue Farbe; in den Händen Muschel, Diskus, Trinkgefäss und Keule, was zur Beschreibung bei Wikipedia passt." + _BHT[1] + " Der Druck hat „krotanākhyaṃ“, „subhūṣāḍyaṃ“ und „triṇetraṃ“, korrigiert zu „krodhanākhyaṃ“, „subhūṣāḍhyaṃ“ und „trinetraṃ“.",
   _BHE[2] + " Krodhana: Śakti Vaiṣṇavī, Garuḍa as mount, blue colour; in the hands conch, discus, drinking vessel and mace, which matches the description on Wikipedia." + _BHT[2] + " The print has “krotanākhyaṃ”, “subhūṣāḍyaṃ” and “triṇetraṃ”, corrected to “krodhanākhyaṃ”, “subhūṣāḍhyaṃ” and “trinetraṃ”.",
   _BHE[3] + " Krodhana : Śakti Vaiṣṇavī, Garuḍa pour monture, couleur bleue ; dans les mains conque, disque, coupe et massue, ce qui concorde avec la description de Wikipédia." + _BHT[3] + " L'imprimé a « krotanākhyaṃ », « subhūṣāḍyaṃ » et « triṇetraṃ », corrigés en « krodhanākhyaṃ », « subhūṣāḍhyaṃ » et « trinetraṃ ».",
   _BHE[4] + " Krodhana: Śakti Vaiṣṇavī, Garuḍa como montura, color azul; en las manos caracola, disco, copa y maza, lo que concuerda con la descripción de Wikipedia." + _BHT[4] + " La impresión tiene «krotanākhyaṃ», «subhūṣāḍyaṃ» y «triṇetraṃ», corregidos a «krodhanākhyaṃ», «subhūṣāḍhyaṃ» y «trinetraṃ»."),
  "w": [
   W("śaṅkha cakra dharaṃ", "சங்கு, சக்கரம் ஏந்தியவரை", "Muschel und Diskus tragend", "bearing conch and discus", "portant conque et disque", "que porta caracola y disco"),
   W("devaṃ", "தேவரை", "den Gott", "the god", "le dieu", "el dios"),
   W("pāna pātraṃ", "மது பாத்திரத்தை", "das Trinkgefäss", "the drinking vessel", "la coupe à boire", "la copa de beber"),
   W("gadā dharam", "கதை ஏந்தியவரை", "die Keule tragend", "holding the mace", "tenant la massue", "que sostiene la maza"),
   _tn(), _vd(), _sh(), _kum(), _ca(), _dig(),
   W("vaiṣṇavī śakti", "வைஷ்ணவி சக்தியுடன்", "die Śakti Vaiṣṇavī", "the Śakti Vaiṣṇavī", "la Śakti Vaiṣṇavī", "la Śakti Vaiṣṇavī"),
   _sah(),
   W("garuḍāsana saṃsthitam", "கருடன் மேல் அமர்ந்தவரை", "auf Garuḍa thronend", "seated on Garuḍa", "assis sur Garuḍa", "sentado sobre Garuḍa"),
   W("nīla varṇa", "நீல நிறத்தவர்", "von blauer Farbe", "blue in colour", "de couleur bleue", "de color azul"),
   W("subhūṣāḍhyaṃ", "நல்ல அணிகலன்கள் நிறைந்தவரை", "reich an schönem Schmuck", "rich in fine ornaments", "riche de belles parures", "rico en bellos adornos"),
   W("krodhanākhyaṃ", "க்ரோதனன் எனப்படுபவரை", "namens Krodhana", "called Krodhana", "nommé Krodhana", "llamado Krodhana"),
   W("subhairavam", "நல்ல பைரவரை", "den edlen Bhairava", "the noble Bhairava", "le noble Bhairava", "al noble Bhairava"),
  ]},
}
