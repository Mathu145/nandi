# Mṛttikā Sūktam: Übersetzung (t), Erklärung (e), Wörter (w) in ta, de, en, fr, es. Entwurf.
def X(ta, de, en, fr, es): return dict(ta=ta, de=de, en=en, fr=fr, es=es)
def W(*rows): return [(r[0], X(*r[1:])) for r in rows]
C = {}

C["v1"] = dict(
t=X("குதிரைகள் நடந்த, தேர்கள் சென்ற, விஷ்ணு அடியெடுத்து வைத்த வசுந்தரையே (பூமியே), உன்னைத் தலையால் தாங்குவேன்; ஒவ்வொரு அடியிலும் என்னைக் காப்பாய்.",
    "Du Erde (Vasundharā), über die Rosse geschritten, Wagen gefahren und Viṣṇu gegangen ist – dich will ich auf dem Haupt tragen; beschütze mich auf Schritt und Tritt.",
    "O Earth (Vasundharā), trodden by horses, crossed by chariots, stepped on by Viṣṇu – I shall bear you on my head; protect me at every step.",
    "Ô Terre (Vasundharā), foulée par les chevaux, parcourue par les chars, arpentée par Viṣṇu – je te porterai sur la tête ; protège-moi à chaque pas.",
    "Oh Tierra (Vasundharā), pisada por caballos, recorrida por carros, hollada por Viṣṇu: te llevaré sobre la cabeza; protégeme a cada paso."),
e=X("ம்ருத்திகா (புனித மண்) ஸ்நானத்தில், நீராடுமுன் மண்ணைத் தலையிலும் உடலிலும் இடும்போது இந்த மந்திரங்கள் சொல்லப்படுகின்றன. இந்த முதல் ஸ்லோகம் மகாநாராயண உபநிஷத்தில் தூர்வா சூக்தத்தின் இறுதியில் உள்ளது; வழக்கமாக ம்ருத்திகா சூக்தத்துடன் சேர்த்துச் சொல்லப்படுகிறது.",
    "Diese Verse werden beim Mṛttikā-Snāna gesprochen: Vor dem Bad wird heilige Erde auf Kopf und Körper gestrichen. Dieser erste Vers steht in der Mahānārāyaṇa Upaniṣad am Ende des Dūrvā-Sūktam und wird gewöhnlich mit dem Mṛttikā Sūktam gesprochen.",
    "These verses are spoken at the mṛttikā snāna: before bathing, sacred earth is applied to head and body. This first verse stands in the Mahānārāyaṇa Upaniṣad at the end of the Dūrvā Sūktam and is usually recited with the Mṛttikā Sūktam.",
    "Ces versets sont dits lors du mṛttikā snāna : avant le bain, on applique de la terre sacrée sur la tête et le corps. Ce premier verset se trouve dans la Mahānārāyaṇa Upaniṣad à la fin du Dūrvā Sūktam et se récite d'ordinaire avec le Mṛttikā Sūktam.",
    "Estos versos se recitan en el mṛttikā snāna: antes del baño se aplica tierra sagrada en la cabeza y el cuerpo. Este primer verso está en el Mahānārāyaṇa Upaniṣad al final del Dūrvā Sūktam y suele recitarse con el Mṛttikā Sūktam."),
w=W(("अश्वक्रान्ते","குதிரைகள் நடந்தவளே","von Rossen beschritten","trodden by horses","foulée par les chevaux","pisada por caballos"),("रथक्रान्ते","தேர்கள் சென்றவளே","von Wagen befahren","crossed by chariots","parcourue par les chars","recorrida por carros"),
    ("विष्णुक्रान्ते","விஷ்ணு அடியெடுத்தவளே","von Viṣṇu beschritten","stepped on by Viṣṇu","arpentée par Viṣṇu","hollada por Viṣṇu"),("वसुन्धरा","வசுந்தரை (பூமி)","Erde, Schatzträgerin","Earth, bearer of treasures","Terre, porteuse de trésors","Tierra, portadora de tesoros"),
    ("शिरसा धारयिष्यामि","தலையால் தாங்குவேன்","auf dem Haupt will ich tragen","I shall bear on my head","je porterai sur la tête","llevaré sobre la cabeza"),("रक्षस्व","காப்பாய்","beschütze","protect","protège","protege"),
    ("पदे पदे","ஒவ்வொரு அடியிலும்","auf Schritt und Tritt","at every step","à chaque pas","a cada paso")))

C["v2"] = dict(
t=X("பூமி பசு, தாங்குபவள், உலகைத் தாங்குபவள். நூறு கைகள் கொண்ட கரிய வராகனால் நீ மேலே உயர்த்தப்பட்டாய். மண்ணே, நான் செய்த தீய செயல்களால் வந்த பாவத்தை அழி.",
    "Die Erde ist Kuh, Trägerin, Halterin der Welt. Du wurdest emporgehoben vom dunklen, hundertarmigen Eber (Varāha). Erde (mṛttikā), vernichte meine Sünde, die schlechte Tat, die ich getan habe.",
    "The earth is cow, bearer, upholder of the world. You were lifted up by the dark, hundred-armed boar (Varāha). O earth (mṛttikā), destroy my sin, the evil deed I have done.",
    "La terre est vache, porteuse, soutien du monde. Tu fus soulevée par le sanglier (Varāha) sombre aux cent bras. Ô terre (mṛttikā), détruis mon péché, la mauvaise action que j'ai commise.",
    "La tierra es vaca, portadora, sostén del mundo. Fuiste alzada por el jabalí (Varāha) oscuro de cien brazos. Oh tierra (mṛttikā), destruye mi pecado, la mala acción que he cometido."),
e=X("விஷ்ணுவின் வராக அவதாரம் கடலில் மூழ்கிய பூமியை மேலே உயர்த்தியது. அந்தப் புனித பூமியின் மண் பாவத்தைப் போக்குவதாக வேண்டப்படுகிறது. சிவபூஜை வேதமந்திரம் 84 உம் இந்த ஸ்லோகங்களே.",
    "In seiner Eber-Gestalt (Varāha) hob Viṣṇu die im Ozean versunkene Erde empor. Die Erde dieses heiligen Bodens soll die Sünde tilgen. Auch Śivapūjā-Mantra 84 besteht aus diesen Versen.",
    "In his boar form (Varāha) Viṣṇu lifted up the earth sunk in the ocean. The soil of this sacred earth is asked to remove sin. Śivapūjā mantra 84 consists of these verses as well.",
    "Sous sa forme de sanglier (Varāha), Viṣṇu souleva la terre engloutie dans l'océan. La terre de ce sol sacré doit ôter le péché. Le mantra 84 de la Śivapūjā est formé de ces mêmes versets.",
    "En su forma de jabalí (Varāha), Viṣṇu alzó la tierra hundida en el océano. Se pide que la tierra de este suelo sagrado quite el pecado. El mantra 84 de la Śivapūjā consta de estos mismos versos."),
w=W(("भूमिः धेनुः","பூமி பசு","die Erde, die Kuh","the earth, the cow","la terre, la vache","la tierra, la vaca"),("लोकधारिणी","உலகைத் தாங்குபவள்","Halterin der Welt","upholder of the world","soutien du monde","sostén del mundo"),
    ("उद्धृता असि","உயர்த்தப்பட்டாய்","du wurdest emporgehoben","you were lifted up","tu fus soulevée","fuiste alzada"),("वराहेण","வராகனால்","vom Eber","by the boar","par le sanglier","por el jabalí"),
    ("शतबाहुना","நூறு கைகள் கொண்டவனால்","hundertarmig","hundred-armed","aux cent bras","de cien brazos"),("मृत्तिके","மண்ணே","o Erde","O earth","ô terre","oh tierra"),
    ("हन मे पापम्","என் பாவத்தை அழி","vernichte meine Sünde","destroy my sin","détruis mon péché","destruye mi pecado"),("दुष्कृतं कृतम्","செய்த தீய செயல்","die getane schlechte Tat","the evil deed done","la mauvaise action commise","la mala acción cometida")))

C["v3"] = dict(
t=X("மண்ணே, நீ பிரம்மாவால் கொடுக்கப்பட்டவள், காச்யபரால் மந்திரித்துப் புனிதப்படுத்தப்பட்டவள். மண்ணே, எனக்குப் போஷணை தா; உன்னில் எல்லாம் நிலைபெற்றுள்ளது.",
    "Erde, du bist von Brahmā gegeben, von Kāśyapa mit Mantras geweiht. Erde, gib mir Gedeihen; in dir ist alles gegründet.",
    "O earth, you are given by Brahmā, consecrated with mantras by Kāśyapa. O earth, give me nourishment; in you everything is established.",
    "Ô terre, tu es donnée par Brahmā, consacrée par les mantras de Kāśyapa. Ô terre, donne-moi la prospérité ; en toi tout est établi.",
    "Oh tierra, eres dada por Brahmā, consagrada con mantras por Kāśyapa. Oh tierra, dame prosperidad; en ti todo está establecido."),
e=X("பூமி படைப்பாளனின் கொடை, முனிவரின் மந்திரத்தால் புனிதமானது, எல்லா உயிர்களுக்கும் அடித்தளம் என்று போற்றப்படுகிறது.",
    "Die Erde wird als Gabe des Schöpfers gepriesen, durch das Mantra eines Weisen geheiligt und Grundlage aller Wesen.",
    "The earth is praised as the creator's gift, sanctified by a sage's mantra and the foundation of all beings.",
    "La terre est louée comme don du créateur, sanctifiée par le mantra d'un sage et fondement de tous les êtres.",
    "La tierra se alaba como don del creador, santificada por el mantra de un sabio y fundamento de todos los seres."),
w=W(("ब्रह्मदत्ता","பிரம்மாவால் கொடுக்கப்பட்டவள்","von Brahmā gegeben","given by Brahmā","donnée par Brahmā","dada por Brahmā"),("काश्यपेन","காச்யபரால்","von Kāśyapa","by Kāśyapa","par Kāśyapa","por Kāśyapa"),
    ("अभिमन्त्रिता","மந்திரித்துப் புனிதமானவள்","mit Mantras geweiht","consecrated with mantras","consacrée par les mantras","consagrada con mantras"),("देहि मे पुष्टिम्","எனக்குப் போஷணை தா","gib mir Gedeihen","give me nourishment","donne-moi la prospérité","dame prosperidad"),
    ("त्वयि सर्वं प्रतिष्ठितम्","உன்னில் எல்லாம் நிலைபெற்றுள்ளது","in dir ist alles gegründet","in you all is established","en toi tout est établi","en ti todo está establecido")))

C["v4"] = dict(
t=X("எல்லாம் நிலைபெற்றுள்ள மண்ணே, என் அந்தப் பாவத்தை அகற்று, மண்ணே. அவ்வாறு அழிக்கப்பட்ட பாவத்துடன் (அதிலிருந்து விடுபட்டு) நான் உயர்ந்த கதியை அடைகிறேன்.",
    "Erde, in der alles gegründet ist, treibe das (Böse) von mir fort, o Erde. Wenn die Sünde so vernichtet ist, gehe ich zum höchsten Ziel.",
    "O earth, in whom all is established, drive that (evil) away from me, O earth. With the sin thus destroyed, I go to the highest goal.",
    "Ô terre, en qui tout est établi, chasse ce (mal) loin de moi, ô terre. Le péché ainsi détruit, je vais vers le but suprême.",
    "Oh tierra, en quien todo está establecido, aleja de mí ese (mal), oh tierra. Destruido así el pecado, voy hacia la meta suprema."),
e=X("நிறைவு ஸ்லோகம்: பாவம் நீங்கியவுடன் வாழ்வின் உயர்ந்த இலக்கை நோக்கிச் செல்லும் நம்பிக்கை. அதன் பின் நீராடல் (ஸ்நானம்) தொடர்கிறது.",
    "Schlussvers: die Zuversicht, nach getilgter Sünde dem höchsten Ziel des Lebens entgegenzugehen. Danach folgt das Bad (snāna).",
    "Closing verse: the confidence of going towards life's highest goal once sin is removed. Then the bath (snāna) follows.",
    "Verset final : la confiance d'aller vers le but suprême de la vie une fois le péché ôté. Suit alors le bain (snāna).",
    "Verso final: la confianza de ir hacia la meta suprema de la vida una vez quitado el pecado. Luego sigue el baño (snāna)."),
w=W(("प्रतिष्ठिते","நிலைபெற்றவளே","du Gegründete","O established one","ô établie","oh establecida"),("सर्वम्","எல்லாம்","alles","all","tout","todo"),
    ("निर्णुद","அகற்று","treibe fort","drive away","chasse","aleja"),("हतेन पापेन","அழிக்கப்பட்ட பாவத்துடன்","mit vernichteter Sünde","with sin destroyed","le péché détruit","destruido el pecado"),
    ("गच्छामि परमां गतिम्","உயர்ந்த கதியை அடைகிறேன்","ich gehe zum höchsten Ziel","I go to the highest goal","je vais au but suprême","voy a la meta suprema")))
