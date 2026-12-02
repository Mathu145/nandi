# Prokṣaṇa-Mantra (Āpo hi ṣṭhā): Übersetzung (t), Erklärung (e), Wörter (w) in ta, de, en, fr, es. Entwurf.
def X(ta, de, en, fr, es): return dict(ta=ta, de=de, en=en, fr=fr, es=es)
def W(*rows): return [(r[0], X(*r[1:])) for r in rows]
C = {}
C["v1"] = dict(
t=X("ஓ நீர்களே, நீங்கள் மகிழ்ச்சி தருபவர்கள். எங்களுக்கு வலிமையையும் உணவையும் தாருங்கள், பெரும் மகிழ்ச்சியையும் தெளிந்த பார்வையையும் (ஞானத்தையும்) அடைய.",
    "Ihr Wasser, ihr seid Quelle der Freude. Gebt uns Kraft und Nahrung, damit wir große Freude und klares Schauen erlangen.",
    "O waters, you are the source of joy. Give us strength and nourishment, that we may attain great delight and clear vision.",
    "Ô eaux, vous êtes source de joie. Donnez-nous force et nourriture, afin que nous atteignions une grande joie et une vision claire.",
    "Oh aguas, sois fuente de alegría. Dadnos fuerza y alimento, para que alcancemos gran gozo y visión clara."),
e=X("பூஜையில் பொருட்களையும் இடத்தையும் தன்னையும் நீர் தெளித்துத் தூய்மைப்படுத்தும்போது (ப்ரோக்ஷணம்) இந்த மூன்று மந்திரங்கள் ஓதப்படுகின்றன. இவை சந்தியாவந்தனத்திலும் வருகின்றன. நீர் உயிரையும் தூய்மையையும் தருவதாகப் போற்றப்படுகிறது.",
    "Diese drei Verse werden in der Pūjā gesprochen, wenn man Gegenstände, Ort und sich selbst mit Wasser besprengt und so reinigt (Prokṣaṇa). Sie gehören auch zum Sandhyāvandana. Das Wasser wird als Spender von Leben und Reinheit gepriesen.",
    "These three verses are recited in pūjā when sprinkling water on the items, the place and oneself to purify them (prokṣaṇa). They also belong to the Sandhyāvandana. Water is praised as giver of life and purity.",
    "Ces trois versets sont récités dans la pūjā lorsqu'on asperge d'eau les objets, le lieu et soi-même pour les purifier (prokṣaṇa). Ils font aussi partie du Sandhyāvandana. L'eau est louée comme source de vie et de pureté.",
    "Estos tres versos se recitan en la pūjā al rociar con agua los objetos, el lugar y a uno mismo para purificarlos (prokṣaṇa). También forman parte del Sandhyāvandana. El agua se alaba como dadora de vida y pureza."),
w=W(("आपः","நீர்களே","ihr Wasser","O waters","ô eaux","oh aguas"),
    ("मयोभुवः","மகிழ்ச்சி தருபவர்கள்","Freude spendend","givers of joy","sources de joie","fuentes de alegría"),
    ("ऊर्जे","வலிமைக்கு, உணவுக்கு","zu Kraft und Nahrung","for strength and food","pour force et nourriture","para fuerza y alimento"),
    ("दधातन","தாருங்கள்","gebt","give","donnez","dad"),
    ("महे रणाय","பெரும் மகிழ்ச்சிக்கு","zu großer Freude","for great delight","pour une grande joie","para gran gozo"),
    ("चक्षसे","பார்வைக்கு","zum Schauen","for vision","pour la vision","para la visión")))
C["v2"] = dict(
t=X("உங்களிடமுள்ள மிக மங்களமான சாரத்தை, அன்பான தாய்மார்கள் தம் குழந்தைகளுக்குப் பகிர்வது போல, இங்கே எங்களுக்குப் பகிருங்கள்.",
    "Euren segensreichsten Saft lasst uns hier teilhaben, wie liebende Mütter ihren Kindern geben.",
    "Let us share here in your most auspicious essence, as loving mothers give to their children.",
    "Faites-nous partager ici votre essence la plus propice, comme des mères aimantes donnent à leurs enfants.",
    "Hacednos partícipes aquí de vuestra esencia más auspiciosa, como madres amorosas dan a sus hijos."),
e=X("நீர் தாயுடன் ஒப்பிடப்படுகிறது: அன்புடன் பகிர்ந்து, வளர்த்து, காப்பவள். ‘சிவதமோ ரஸः’ – ‘மிக மங்களமான சாரம்’ – சிவன் என்ற சொல்லின் அடிப்படைப் பொருளான ‘மங்களம்’ இங்கே வருகிறது.",
    "Das Wasser wird mit einer Mutter verglichen, die liebevoll teilt, nährt und schützt. In »śivatamo rasaḥ« – »der segensreichste Saft« – steckt »śiva« in seiner Grundbedeutung »segensreich, heilvoll«.",
    "Water is compared to a mother who lovingly shares, nourishes and protects. 'Śivatamo rasaḥ' – 'the most auspicious essence' – contains 'śiva' in its basic sense of 'auspicious, benign'.",
    "L'eau est comparée à une mère qui partage, nourrit et protège avec amour. « Śivatamo rasaḥ » – « l'essence la plus propice » – contient « śiva » dans son sens premier de « propice, bienfaisant ».",
    "El agua se compara con una madre que comparte, nutre y protege con amor. «Śivatamo rasaḥ» – «la esencia más auspiciosa» – contiene «śiva» en su sentido básico de «auspicioso, benigno»."),
w=W(("शिवतमः","மிக மங்களமான","segensreichster","most auspicious","le plus propice","el más auspicioso"),
    ("रसः","சாரம்","Saft, Essenz","essence","essence","esencia"),
    ("भाजयत","பகிருங்கள்","lasst teilhaben","let share","faites partager","haced partícipes"),
    ("इह नः","இங்கே எங்களுக்கு","hier uns","here to us","ici à nous","aquí a nosotros"),
    ("उशतीः","அன்பான","liebende","loving","aimantes","amorosas"),
    ("मातरः इव","தாய்மார்களைப் போல","wie Mütter","like mothers","comme des mères","como madres")))
C["v3"] = dict(
t=X("எந்த வசிப்பிடத்தை (உலகை) வளர்க்கிறீர்களோ, அதை அடைய உங்களிடம் முழுமையாக வருவோமாக. நீர்களே, எங்களைப் பிறக்கச் செய்யுங்கள், புதுப்பியுங்கள்.",
    "Zu euch wollen wir ganz kommen, für den Wohnort, den ihr belebt. Ihr Wasser, lasst uns geboren werden und erneuert uns.",
    "May we come fully to you, for the dwelling you quicken. O waters, cause us to be born, renew us.",
    "Puissions-nous venir pleinement à vous, pour la demeure que vous vivifiez. Ô eaux, faites-nous naître, renouvelez-nous.",
    "Que vengamos plenamente a vosotras, por la morada que vivificáis. Oh aguas, hacednos nacer, renovadnos."),
e=X("‘ஜனயத’ – ‘பிறக்கச் செய்யுங்கள்’: நீரால் தூய்மையடைவது ஒரு புதிய தொடக்கம் போல. பூஜைக்கு முன் மனமும் உடலும் புதுப்பிக்கப்படுகின்றன.",
    "»Janayathā« – »lasst uns geboren werden«: Die Reinigung durch Wasser ist wie ein Neubeginn. Vor der Pūjā werden Körper und Geist erneuert.",
    "'Janayathā' – 'cause us to be born': purification by water is like a new beginning. Before pūjā, body and mind are renewed.",
    "« Janayathā » – « faites-nous naître » : la purification par l'eau est comme un nouveau départ. Avant la pūjā, le corps et l'esprit sont renouvelés.",
    "«Janayathā» – «hacednos nacer»: la purificación con agua es como un nuevo comienzo. Antes de la pūjā se renuevan cuerpo y mente."),
w=W(("अरं गमाम","முழுமையாக வருவோமாக","mögen wir ganz kommen","may we come fully","puissions-nous venir pleinement","que vengamos plenamente"),
    ("क्षयाय","வசிப்பிடத்திற்கு","für den Wohnort","for the dwelling","pour la demeure","por la morada"),
    ("जिन्वथ","வளர்க்கிறீர்கள்","ihr belebt","you quicken","vous vivifiez","vivificáis"),
    ("जनयथ","பிறக்கச் செய்யுங்கள்","lasst geboren werden","cause to be born","faites naître","haced nacer"),
    ("नः","எங்களை","uns","us","nous","nos")))
