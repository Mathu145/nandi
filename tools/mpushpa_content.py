# Mantrapuṣpam: Übersetzung (t), Erklärung (e), Wörter (w) in ta, de, en, fr, es. Entwurf.
def X(ta, de, en, fr, es): return dict(ta=ta, de=de, en=en, fr=fr, es=es)
def W(*rows): return [(r[0], X(*r[1:])) for r in rows]
C = {}

C["shanti"] = dict(
t=X("தேவர்களே, காதுகளால் நல்லதைக் கேட்போமாக; வணக்கத்துக்குரியவர்களே, கண்களால் நல்லதைக் காண்போமாக. உறுதியான உறுப்புகளுடனும் உடலுடனும் உங்களைப் போற்றி, தேவர்கள் அளித்த ஆயுளை அனுபவிப்போமாக. புகழ்மிக்க இந்திரன், எல்லாம் அறிந்த பூஷா, தடையற்ற சக்கரமுடைய தார்க்ஷ்யன், பிருகஸ்பதி எங்களுக்கு நலம் அருளட்டும். ஓம் சாந்தி, சாந்தி, சாந்தி.",
    "Ihr Götter, mit den Ohren wollen wir Gutes hören; ihr Verehrungswürdigen, mit den Augen Gutes sehen. Mit festen Gliedern und Leibern euch preisend, wollen wir die von den Göttern bestimmte Lebenszeit genießen. Heil gebe uns Indra von großem Ruhm, Heil Pūṣan, der Allwissende, Heil Tārkṣya mit unversehrtem Rad, Heil Bṛhaspati. Oṃ Frieden, Frieden, Frieden.",
    "O gods, may we hear good things with our ears; O worshipful ones, may we see good things with our eyes. Praising you with steady limbs and bodies, may we enjoy the life-span set by the gods. May Indra of great fame grant us well-being, Pūṣan the all-knowing, Tārkṣya of unbroken wheel, Bṛhaspati. Oṃ peace, peace, peace.",
    "Ô dieux, puissions-nous entendre le bien de nos oreilles ; ô vénérables, voir le bien de nos yeux. Vous louant de membres et de corps fermes, puissions-nous jouir de la vie fixée par les dieux. Que nous donnent le bien Indra au grand renom, Pūṣan l'omniscient, Tārkṣya à la roue intacte, Bṛhaspati. Oṃ paix, paix, paix.",
    "Oh dioses, que oigamos lo bueno con los oídos; oh venerables, que veamos lo bueno con los ojos. Alabándoos con miembros y cuerpos firmes, gocemos la vida fijada por los dioses. Dennos bienestar Indra de gran fama, Pūṣan el omnisciente, Tārkṣya de rueda intacta, Bṛhaspati. Oṃ paz, paz, paz."),
e=X("ருக் வேதம் 1.89.8–6 இலிருந்து வரும் இந்த சாந்தி மந்திரம், மந்திரபுஷ்பத்திற்கு முன் ஓதப்படுகிறது. புலன்கள் நல்லதில் ஈடுபடவும், முழு ஆயுளும் இறைவழிபாட்டில் கழியவும் வேண்டப்படுகிறது.",
    "Dieses Śānti-Mantra aus dem Ṛgveda (1.89.8 und 1.89.6) wird vor dem Mantrapuṣpam gesprochen. Erbeten wird, dass die Sinne sich dem Guten zuwenden und das ganze Leben im Lob Gottes vergeht.",
    "This peace mantra from the Ṛgveda (1.89.8 and 1.89.6) is recited before the Mantrapuṣpam. It asks that the senses turn to the good and that the whole of life be spent in praise of God.",
    "Ce mantra de paix du Ṛgveda (1.89.8 et 1.89.6) est récité avant le Mantrapuṣpam. Il demande que les sens se tournent vers le bien et que toute la vie se passe dans la louange de Dieu.",
    "Este mantra de paz del Ṛgveda (1.89.8 y 1.89.6) se recita antes del Mantrapuṣpam. Pide que los sentidos se vuelvan hacia el bien y que toda la vida transcurra en la alabanza de Dios."),
w=W(("भद्रम्","நல்லதை","Gutes","good","le bien","lo bueno"),("कर्णेभिः शृणुयाम","காதுகளால் கேட்போமாக","mit den Ohren hören","may we hear with ears","entendre des oreilles","oigamos con los oídos"),
    ("अक्षभिः पश्येम","கண்களால் காண்போமாக","mit den Augen sehen","may we see with eyes","voir des yeux","veamos con los ojos"),("यजत्राः","வணக்கத்துக்குரியவர்களே","Verehrungswürdige","worshipful ones","vénérables","venerables"),
    ("स्थिरैः अङ्गैः","உறுதியான உறுப்புகளுடன்","mit festen Gliedern","with steady limbs","de membres fermes","con miembros firmes"),("देवहितम् आयुः","தேவர்கள் அளித்த ஆயுள்","von Göttern bestimmte Lebenszeit","life-span set by the gods","vie fixée par les dieux","vida fijada por los dioses"),
    ("स्वस्ति","நலம்","Heil","well-being","bien-être","bienestar"),("अरिष्टनेमिः","தடையற்ற சக்கரமுடையவன்","mit unversehrtem Rad","of unbroken wheel","à la roue intacte","de rueda intacta")))

AYE = X("தைத்திரீய ஆரண்யகம் 1.22 இலிருந்து வரும் ‘ஆயதன’ பகுதி. ‘எவன் இதை அறிகிறானோ’ (ய ஏவம் வேத) என்ற மீண்டும் வரும் வரி இதன் சாரம்: நீர், அக்னி, வாயு, சூரியன், சந்திரன், நட்சத்திரங்கள், மேகம், ஆண்டு – இவை ஒன்றுக்கொன்று இருப்பிடம் (ஆயதனம்). அனைத்தும் ஒன்றோடொன்று இணைந்திருப்பதை அறிபவன் தானும் நிலைத்த இருப்பிடத்தைப் பெறுகிறான். பூஜையின் நிறைவில் மலர்களை அர்ப்பணிக்கும்போது இது ஓதப்படுகிறது.",
          "Der Āyatana-Abschnitt aus dem Taittirīya Āraṇyaka 1.22. Der wiederkehrende Satz »wer dies so weiß« (ya evaṃ veda) ist sein Kern: Wasser, Feuer, Wind, Sonne, Mond, Sterne, Regenwolke und Jahr sind einander gegenseitig Stätte (āyatana). Wer dieses Ineinander erkennt, gewinnt selbst eine feste Stätte. Gesprochen wird es am Ende der Pūjā, wenn Blumen dargebracht werden.",
          "The āyatana section of the Taittirīya Āraṇyaka 1.22. The recurring line 'whoever knows this' (ya evaṃ veda) is its core: water, fire, wind, sun, moon, stars, rain cloud and year are each other's abode (āyatana). Whoever understands this interdependence gains a firm abode himself. It is recited at the end of the pūjā when flowers are offered.",
          "La section āyatana du Taittirīya Āraṇyaka 1.22. La phrase récurrente « qui sait cela » (ya evaṃ veda) en est le cœur : eau, feu, vent, soleil, lune, étoiles, nuage de pluie et année sont mutuellement demeure (āyatana). Qui comprend cette interdépendance obtient lui-même une demeure ferme. On le récite à la fin de la pūjā lors de l'offrande des fleurs.",
          "La sección āyatana del Taittirīya Āraṇyaka 1.22. La frase recurrente «quien sabe esto» (ya evaṃ veda) es su núcleo: agua, fuego, viento, sol, luna, estrellas, nube de lluvia y año son morada (āyatana) unos de otros. Quien comprende esta interdependencia obtiene él mismo una morada firme. Se recita al final de la pūjā cuando se ofrecen flores.")
WAY = [("यः वेद","எவன் அறிகிறானோ","wer weiß","whoever knows","qui sait","quien sabe"),("अपाम् आयतनम्","நீரின் இருப்பிடம்","die Stätte der Wasser","the abode of the waters","la demeure des eaux","la morada de las aguas"),
       ("आयतनवान् भवति","இருப்பிடம் உடையவன் ஆகிறான்","wird reich an Stätte","comes to have an abode","obtient une demeure","obtiene una morada"),("य एवं वेद","எவன் இதை அறிகிறானோ","wer dies so weiß","whoever knows thus","qui sait ainsi","quien sabe así")]

C["v1"] = dict(
t=X("நீரின் மலரை அறிபவன் மலர்களும், மக்களும், கால்நடைகளும் உடையவன் ஆகிறான். சந்திரனே நீரின் மலர். … நீரின் இருப்பிடத்தை அறிபவன் இருப்பிடம் உடையவன் ஆகிறான். அக்னியே நீரின் இருப்பிடம். … அக்னியின் இருப்பிடத்தை அறிபவன் …",
    "Wer die Blume der Wasser kennt, wird reich an Blumen, Nachkommen und Vieh. Der Mond ist die Blume der Wasser. … Wer die Stätte der Wasser kennt, gewinnt eine Stätte. Das Feuer ist die Stätte der Wasser. … Wer die Stätte des Feuers kennt …",
    "Whoever knows the flower of the waters becomes rich in flowers, offspring and cattle. The moon is the flower of the waters. … Whoever knows the abode of the waters gains an abode. Fire is the abode of the waters. … Whoever knows the abode of fire …",
    "Qui connaît la fleur des eaux devient riche en fleurs, en descendance et en bétail. La lune est la fleur des eaux. … Qui connaît la demeure des eaux obtient une demeure. Le feu est la demeure des eaux. … Qui connaît la demeure du feu …",
    "Quien conoce la flor de las aguas se vuelve rico en flores, descendencia y ganado. La luna es la flor de las aguas. … Quien conoce la morada de las aguas obtiene una morada. El fuego es la morada de las aguas. … Quien conoce la morada del fuego…"),
e=X("‘யோ(அ)பாம் புஷ்பம் வேத’ – ‘நீரின் மலரை அறிபவன்’ என்ற இந்தத் தொடக்கத்திலிருந்தே ‘மந்திரபுஷ்பம்’ (மந்திர மலர்) என்ற பெயர் வருகிறது. ", "Mit diesem Anfang – »yo 'pāṃ puṣpaṃ veda«, »wer die Blume der Wasser kennt« – erhält das Mantrapuṣpam (»Mantra-Blume«) seinen Namen. ", "From this opening – 'yo 'pāṃ puṣpaṃ veda', 'whoever knows the flower of the waters' – the Mantrapuṣpam ('mantra flower') takes its name. ", "De cette ouverture – « yo 'pāṃ puṣpaṃ veda », « qui connaît la fleur des eaux » – le Mantrapuṣpam (« fleur de mantra ») tire son nom. ", "De este comienzo – «yo 'pāṃ puṣpaṃ veda», «quien conoce la flor de las aguas» – toma su nombre el Mantrapuṣpam («flor de mantra»). "),
w=W(("अपाम् पुष्पम्","நீரின் மலர்","Blume der Wasser","flower of the waters","fleur des eaux","flor de las aguas"),("पुष्पवान् प्रजावान् पशुमान्","மலர், மக்கள், கால்நடை உடையவன்","reich an Blumen, Nachkommen, Vieh","rich in flowers, offspring, cattle","riche en fleurs, descendance, bétail","rico en flores, descendencia, ganado"),
    ("चन्द्रमाः","சந்திரன்","der Mond","the moon","la lune","la luna"),("अग्निः","அக்னி","Feuer","fire","feu","fuego"),*WAY))
for k in ("ta", "de", "en", "fr", "es"):
    C["v1"]["e"][k] += AYE[k]

STEPS = [
 ("v2", ("அக்னி","Feuer","fire","feu","fuego"), ("வாயு","Wind","wind","vent","viento")),
 ("v3", ("வாயு","Wind","wind","vent","viento"), ("எரியும் சூரியன்","die brennende Sonne","the burning sun","le soleil brûlant","el sol ardiente")),
 ("v4", ("சூரியன்","Sonne","sun","soleil","sol"), ("சந்திரன்","Mond","moon","lune","luna")),
 ("v5", ("சந்திரன்","Mond","moon","lune","luna"), ("நட்சத்திரங்கள்","Sterne","stars","étoiles","estrellas")),
 ("v6", ("நட்சத்திரங்கள்","Sterne","stars","étoiles","estrellas"), ("மழை மேகம் (பர்ஜன்யன்)","Regenwolke (Parjanya)","rain cloud (Parjanya)","nuage de pluie (Parjanya)","nube de lluvia (Parjanya)")),
 ("v7", ("மழை மேகம்","Regenwolke","rain cloud","nuage de pluie","nube de lluvia"), ("ஆண்டு (சம்வத்ஸரம்)","Jahr (saṃvatsara)","year (saṃvatsara)","année (saṃvatsara)","año (saṃvatsara)")),
]
for uid, a, b in STEPS:
    C[uid] = dict(
      t=X(f"… {a[0]} நீரின் இருப்பிடம்; நீர், {a[0]} என்பதன் இருப்பிடம். இதை அறிபவன் இருப்பிடம் உடையவன் ஆகிறான். நீரின் இருப்பிடத்தை அறிபவன் இருப்பிடம் உடையவன் ஆகிறான். {b[0]} நீரின் இருப்பிடம்; {b[0]} என்பதன் இருப்பிடத்தை அறிபவன் இருப்பிடம் உடையவன் ஆகிறான் …",
          f"… {a[1]} ist die Stätte der Wasser, und die Wasser sind die Stätte von {a[1]}. Wer dies so weiß, gewinnt eine Stätte. Wer die Stätte der Wasser kennt, gewinnt eine Stätte. {b[1]} ist die Stätte der Wasser; wer die Stätte von {b[1]} kennt, gewinnt eine Stätte …",
          f"… {a[2].capitalize()} is the abode of the waters, and the waters are the abode of {a[2]}. Whoever knows this gains an abode. Whoever knows the abode of the waters gains an abode. {b[2].capitalize()} is the abode of the waters; whoever knows the abode of {b[2]} gains an abode …",
          f"… {a[3].capitalize()} est la demeure des eaux, et les eaux sont la demeure de {a[3]}. Qui sait cela obtient une demeure. Qui connaît la demeure des eaux obtient une demeure. {b[3].capitalize()} est la demeure des eaux ; qui connaît la demeure de {b[3]} obtient une demeure …",
          f"… {a[4].capitalize()} es la morada de las aguas, y las aguas son la morada de {a[4]}. Quien sabe esto obtiene una morada. Quien conoce la morada de las aguas obtiene una morada. {b[4].capitalize()} es la morada de las aguas; quien conoce la morada de {b[4]} obtiene una morada…"),
      e=AYE,
      w=W(*WAY))
C["v7"]["t"] = X("… மழை மேகம் நீரின் இருப்பிடம்; நீர் மழை மேகத்தின் இருப்பிடம். … ஆண்டே நீரின் இருப்பிடம்; நீர் ஆண்டின் இருப்பிடம். இதை அறிபவன் இருப்பிடம் உடையவன் ஆகிறான். நீரில் நிலைநிற்கும் படகை அறிபவன் உறுதியாக நிலைபெறுகிறான்.",
    "… Die Regenwolke ist die Stätte der Wasser, die Wasser sind die Stätte der Regenwolke. … Das Jahr ist die Stätte der Wasser, die Wasser sind die Stätte des Jahres. Wer dies so weiß, gewinnt eine Stätte. Wer das Boot kennt, das in den Wassern fest steht, der steht selbst fest.",
    "… The rain cloud is the abode of the waters, the waters are the abode of the rain cloud. … The year is the abode of the waters, the waters are the abode of the year. Whoever knows this gains an abode. Whoever knows the boat that stands firm in the waters stands firm himself.",
    "… Le nuage de pluie est la demeure des eaux, les eaux sont la demeure du nuage. … L'année est la demeure des eaux, les eaux sont la demeure de l'année. Qui sait cela obtient une demeure. Qui connaît la barque qui se tient ferme dans les eaux se tient ferme lui-même.",
    "… La nube de lluvia es la morada de las aguas, las aguas son la morada de la nube. … El año es la morada de las aguas, las aguas son la morada del año. Quien sabe esto obtiene una morada. Quien conoce la barca que se mantiene firme en las aguas se mantiene firme él mismo.")
C["v7"]["w"] = W(*WAY, ("संवत्सरः","ஆண்டு","das Jahr","the year","l'année","el año"), ("अप्सु नावम्","நீரில் படகை","das Boot in den Wassern","the boat in the waters","la barque dans les eaux","la barca en las aguas"),
                 ("प्रतिष्ठिताम्","நிலைநிற்கும்","fest stehend","standing firm","se tenant ferme","firme"),("प्रत्येव तिष्ठति","உறுதியாக நிலைபெறுகிறான்","steht selbst fest","stands firm himself","se tient ferme","se mantiene firme"))

C["v8"] = dict(
t=X("அரசர்க்கரசனும், வலிமையால் வெல்பவனுமான வைச்ரவணனுக்கு நாங்கள் வணக்கம் செய்கிறோம். விருப்பங்களின் தலைவனான வைச்ரவணன், விருப்பம் கொண்ட எனக்கு என் விருப்பங்களை அருளட்டும். வைச்ரவணனான குபேரனுக்கு, மகாராஜனுக்கு வணக்கம்.",
    "Dem König der Könige, der mit Macht siegt, Vaiśravaṇa, bringen wir Verehrung dar. Er, der Herr der Wünsche, Vaiśravaṇa, gebe mir, der ich Wünsche hege, meine Wünsche. Kubera Vaiśravaṇa, dem großen König, Verehrung.",
    "To the king of kings, who conquers by might, to Vaiśravaṇa, we offer homage. May he, the lord of desires, Vaiśravaṇa, grant me, who desire, my wishes. To Kubera Vaiśravaṇa, the great king, homage.",
    "Au roi des rois, qui vainc par sa puissance, à Vaiśravaṇa, nous rendons hommage. Que lui, le seigneur des désirs, Vaiśravaṇa, m'accorde, à moi qui désire, mes souhaits. À Kubera Vaiśravaṇa, le grand roi, hommage.",
    "Al rey de reyes, que vence con poder, a Vaiśravaṇa, rendimos homenaje. Que él, señor de los deseos, Vaiśravaṇa, me conceda a mí, que deseo, mis deseos. A Kubera Vaiśravaṇa, el gran rey, homenaje."),
e=X("தைத்திரீய ஆரண்யகம் 1.31.6. செல்வத்தின் அதிபதியான குபேரனுக்கான இந்த மந்திரம் மந்திரபுஷ்பத்தின் நிறைவுப் பகுதி. சிவபூஜை வேதமந்திரம் 63 உம் இதுவே.",
    "Taittirīya Āraṇyaka 1.31.6. Dieser Vers an Kubera, den Herrn des Reichtums, schließt das Mantrapuṣpam ab. Er ist auch Śivapūjā-Mantra 63.",
    "Taittirīya Āraṇyaka 1.31.6. This verse to Kubera, lord of wealth, closes the Mantrapuṣpam. It is also Śivapūjā mantra 63.",
    "Taittirīya Āraṇyaka 1.31.6. Ce verset à Kubera, seigneur de la richesse, clôt le Mantrapuṣpam. C'est aussi le mantra 63 de la Śivapūjā.",
    "Taittirīya Āraṇyaka 1.31.6. Este verso a Kubera, señor de la riqueza, cierra el Mantrapuṣpam. Es también el mantra 63 de la Śivapūjā."),
w=W(("राजाधिराजाय","அரசர்க்கரசனுக்கு","dem König der Könige","to the king of kings","au roi des rois","al rey de reyes"),("प्रसह्यसाहिने","வலிமையால் வெல்பவனுக்கு","der mit Macht siegt","who conquers by might","qui vainc par la puissance","que vence con poder"),
    ("वैश्रवणाय","வைச்ரவணனுக்கு","Vaiśravaṇa","to Vaiśravaṇa","à Vaiśravaṇa","a Vaiśravaṇa"),("कामान् कामकामाय","விருப்பம் கொண்டவனுக்கு விருப்பங்களை","Wünsche dem Wünschenden","wishes to the one who desires","les souhaits à qui désire","deseos al que desea"),
    ("कामेश्वरः","விருப்பங்களின் தலைவன்","Herr der Wünsche","lord of desires","seigneur des désirs","señor de los deseos"),("ददातु","அருளட்டும்","gebe","may he grant","qu'il accorde","conceda"),
    ("कुबेराय महाराजाय नमः","குபேரனுக்கு, மகாராஜனுக்கு வணக்கம்","Kubera, dem großen König, Verehrung","homage to Kubera, the great king","hommage à Kubera, le grand roi","homenaje a Kubera, el gran rey")))
