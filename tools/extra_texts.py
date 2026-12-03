# Weitere Veda-Texte (nach Nārāyaṇa Sūktam, vor Śivapūjā Vedamantrāḥ), in Bibliotheksreihenfolge.
# Jeder Eintrag: id, Titel, Einheit, lede/note in 5 Sprachen, Quellen. Text: tools/<id>_text.py (U),
# Inhalt: tools/<id>_content.py (C). Svaras: sanskritdocuments.org (mit Erlaubnis verwendet),
# abgeglichen mit dem StotraSamhita-Satz (github.com/stotrasamhita/vedamantra-book).
def X(ta, de, en, fr, es): return dict(ta=ta, de=de, en=en, fr=fr, es=es)
SD = "sanskritdocuments.org · sasvara"
SS = ["https://github.com/stotrasamhita/vedamantra-book", "StotraSamhita · vedamantra-book (Abgleich)"]
META = []

META.append({"id": "durga", "title": "Durgā Sūktam", "unit": "man",
 "lede": X("துன்பங்களைக் கடக்கச் செய்யும் அக்னியையும் துர்கா தேவியையும் போற்றும் சூக்தம், மகாநாராயண உபநிஷத்திலிருந்து (தைத்திரீய ஆரண்யகம் 10.2).",
           "Der Hymnus an Agni und die Göttin Durgā, die über alle Schwierigkeiten hinübertragen – aus der Mahānārāyaṇa Upaniṣad (Taittirīya Āraṇyaka 10.2).",
           "The hymn to Agni and the goddess Durgā, who carry us across all difficulties – from the Mahānārāyaṇa Upaniṣad (Taittirīya Āraṇyaka 10.2).",
           "L'hymne à Agni et à la déesse Durgā, qui nous font traverser toutes les difficultés – tiré de la Mahānārāyaṇa Upaniṣad (Taittirīya Āraṇyaka 10.2).",
           "El himno a Agni y a la diosa Durgā, que nos llevan a través de todas las dificultades, del Mahānārāyaṇa Upaniṣad (Taittirīya Āraṇyaka 10.2)."),
 "note": X("குறியாக்கம்: பி. பி. நாராயணஸ்வாமி; ஸ்வரங்கள்: கணேசன் ஐயர் (sanskritdocuments.org). அனுமதியுடன் பயன்படுத்தப்பட்டது. StotraSamhita பதிப்புடன் ஒப்பிடப்பட்டது.",
           "Kodiert von P. P. Narayanaswami, Svaras von Ganesan Iyer (sanskritdocuments.org). Mit Erlaubnis verwendet. Abgeglichen mit der Ausgabe von StotraSamhita.",
           "Encoded by P. P. Narayanaswami, accents by Ganesan Iyer (sanskritdocuments.org). Used with permission. Checked against the StotraSamhita edition.",
           "Encodé par P. P. Narayanaswami, accents par Ganesan Iyer (sanskritdocuments.org). Utilisé avec autorisation. Vérifié avec l'édition StotraSamhita.",
           "Codificado por P. P. Narayanaswami, acentos de Ganesan Iyer (sanskritdocuments.org). Usado con permiso. Cotejado con la edición de StotraSamhita."),
 "src": [["https://sanskritdocuments.org/doc_veda/durgAsUkta.html", SD], SS]})

META.append({"id": "sri", "title": "Śrī Sūktam", "unit": "man",
 "lede": X("செல்வத்தின் தேவியான லக்ஷ்மியைப் போற்றும் ஸ்ரீ சூக்தம், தைத்திரீய முறையில் ஸ்வரங்களுடன், சேஷ ஸ்லோகங்களுடன்.",
           "Das Śrī Sūktam an Lakṣmī, die Göttin des Glücks, mit Svaras in Taittirīya-Weise und mit dem Śeṣam.",
           "The Śrī Sūktam to Lakṣmī, goddess of fortune, with svaras in the Taittirīya manner and with the Śeṣam.",
           "Le Śrī Sūktam à Lakṣmī, déesse de la fortune, avec svaras à la manière Taittirīya et avec le Śeṣam.",
           "El Śrī Sūktam a Lakṣmī, diosa de la fortuna, con svaras al modo Taittirīya y con el Śeṣam."),
 "note": X("மந்திரங்கள் 1–16: StotraSamhita (vedamantra-book) பதிப்பின்படி ஸ்வரங்களுடன். சேஷம்: தென்னிந்தியாவில் வழக்கமான ஸ்லோகங்கள், ஸ்வரமின்றி; வரிசை மரபுக்கு மரபு மாறுபடும். வரைவு.",
           "Mantras 1–16 mit Svaras nach der Ausgabe von StotraSamhita (vedamantra-book). Śeṣam: die in Südindien übliche Fassung, ohne Svaras; Reihenfolge je nach Tradition verschieden. Entwurf.",
           "Mantras 1–16 with svaras after the StotraSamhita edition (vedamantra-book). Śeṣam: the version usual in South India, without svaras; the order varies by tradition. Draft.",
           "Mantras 1–16 avec svaras d'après l'édition StotraSamhita (vedamantra-book). Śeṣam : version habituelle en Inde du Sud, sans svaras ; l'ordre varie selon la tradition. Brouillon.",
           "Mantras 1–16 con svaras según la edición de StotraSamhita (vedamantra-book). Śeṣam: la versión habitual en el sur de la India, sin svaras; el orden varía según la tradición. Borrador."),
 "src": [["https://sanskritdocuments.org/doc_veda/s-sukta-accent.html", SD], SS]})

NS = X("ஸ்வரங்களுடன் உரை: StotraSamhita (vedamantra-book) பதிப்பின்படி; sanskritdocuments.org இல் உள்ள அதே தைத்திரீய பாடம். மொழிபெயர்ப்பும் விளக்கமும் வரைவு.",
       "Text mit Svaras nach der Ausgabe von StotraSamhita (vedamantra-book); derselbe Taittirīya-Text wie auf sanskritdocuments.org. Übersetzung und Erklärung sind ein Entwurf.",
       "Text with svaras after the StotraSamhita edition (vedamantra-book); the same Taittirīya text as on sanskritdocuments.org. Translation and explanation are a draft.",
       "Texte avec svaras d'après l'édition StotraSamhita (vedamantra-book) ; même texte Taittirīya que sur sanskritdocuments.org. Traduction et explication sont un brouillon.",
       "Texto con svaras según la edición de StotraSamhita (vedamantra-book); el mismo texto Taittirīya que en sanskritdocuments.org. Traducción y explicación son un borrador.")
def add(id, title, unit, lede, src, note=None, ss=True):
    META.append({"id": id, "title": title, "unit": unit, "lede": lede, "note": note or NS, "src": src + ([SS] if ss else [])})

add("brahma", "Brahma Sūktam", "man",
    X("எல்லாவற்றின் மூலமான பிரம்மத்தைப் போற்றும் சூக்தம், தைத்திரீய பிராமணம் 2.8.8 இலிருந்து.",
      "Der Hymnus an das Brahman als Ursprung von allem, aus dem Taittirīya Brāhmaṇa 2.8.8.",
      "The hymn to Brahman as the origin of all, from the Taittirīya Brāhmaṇa 2.8.8.",
      "L'hymne au Brahman, origine de tout, tiré du Taittirīya Brāhmaṇa 2.8.8.",
      "El himno al Brahman como origen de todo, del Taittirīya Brāhmaṇa 2.8.8."), [])

add("shanti", "Pañca Śānti", "man",
    X("ஐந்து சாந்தி மந்திரங்கள்: தைத்திரீய உபநிஷத்திலிருந்தும் ஆரண்யகத்திலிருந்தும், வேதம் கற்பதற்கு முன்னும் பின்னும் ஓதப்படுபவை.",
      "Die fünf Friedensmantras aus der Taittirīya Upaniṣad und dem Āraṇyaka, gesprochen vor und nach dem Vedastudium.",
      "The five peace mantras from the Taittirīya Upaniṣad and Āraṇyaka, recited before and after Vedic study.",
      "Les cinq mantras de paix de la Taittirīya Upaniṣad et de l'Āraṇyaka, récités avant et après l'étude du Veda.",
      "Los cinco mantras de paz del Taittirīya Upaniṣad y del Āraṇyaka, recitados antes y después del estudio védico."),
    [["https://sanskritdocuments.org/doc_veda/shaantipaatha.html", SD]])

add("ayushya", "Āyuṣya Sūktam", "man",
    X("நீண்ட ஆயுளுக்கான சூக்தம்: சிவன், சூரியன், தேவி, எல்லாத் தேவர்களுக்கும் நெய் அர்ப்பணத்துடன்; பிறந்த நாளிலும் ஆயுஷ்ய ஹோமத்திலும் ஓதப்படுவது.",
      "Der Hymnus um langes Leben, mit Ghee-Gaben an Śiva, die Sonne, die Göttin und alle Götter – gesprochen an Geburtstagen und beim Āyuṣya-Homa.",
      "The hymn for long life, with ghee offerings to Śiva, the sun, the goddess and all gods – recited on birthdays and at the Āyuṣya homa.",
      "L'hymne pour une longue vie, avec des offrandes de ghee à Śiva, au soleil, à la déesse et à tous les dieux – récité aux anniversaires et lors de l'Āyuṣya homa.",
      "El himno por la larga vida, con ofrendas de ghee a Śiva, al sol, a la diosa y a todos los dioses, recitado en cumpleaños y en el Āyuṣya homa."), [])

add("proksha", "Prokṣaṇa Mantrāḥ", "man",
    X("நீர் தெளித்துத் தூய்மைப்படுத்தும் மந்திரங்கள்: ‘ஆபோ ஹி ஷ்டா’, ஐந்து ‘தேவஸ்ய த்வா … அபிஷிஞ்சாமி’, ‘த்ருபதாதிவ’, ‘ஆபோ வா இதம் ஸர்வம்’.",
      "Die Mantras zum Besprengen und Reinigen mit Wasser: »Āpo hi ṣṭhā«, fünfmal »Devasya tvā … abhiṣiñcāmi«, »Drupadād iva« und »Āpo vā idaṃ sarvam«.",
      "The mantras for sprinkling and purifying with water: 'Āpo hi ṣṭhā', five times 'Devasya tvā … abhiṣiñcāmi', 'Drupadād iva' and 'Āpo vā idaṃ sarvam'.",
      "Les mantras pour asperger et purifier avec de l'eau : « Āpo hi ṣṭhā », cinq fois « Devasya tvā … abhiṣiñcāmi », « Drupadād iva » et « Āpo vā idaṃ sarvam ».",
      "Los mantras para rociar y purificar con agua: «Āpo hi ṣṭhā», cinco veces «Devasya tvā … abhiṣiñcāmi», «Drupadād iva» y «Āpo vā idaṃ sarvam»."), [])

add("vishnu", "Viṣṇu Sūktam", "man",
    X("விஷ்ணுவின் மூன்று அடிகளைப் போற்றும் சூக்தம், தைத்திரீய சம்ஹிதையிலிருந்து (ரிக் வேதம் 1.154 உடன் தொடர்புடையது).",
      "Der Hymnus an Viṣṇus drei Schritte, aus der Taittirīya Saṃhitā (verwandt mit Ṛgveda 1.154).",
      "The hymn to Viṣṇu's three strides, from the Taittirīya Saṃhitā (related to Ṛgveda 1.154).",
      "L'hymne aux trois pas de Viṣṇu, tiré de la Taittirīya Saṃhitā (apparenté au Ṛgveda 1.154).",
      "El himno a los tres pasos de Viṣṇu, de la Taittirīya Saṃhitā (relacionado con el Ṛgveda 1.154)."),
    [["https://sanskritdocuments.org/doc_veda/vishnusukta.html", SD]])

add("rudras", "Rudra Sūktam", "man",
    X("ருத்ரனின் கடுமையையும் கருணையையும் போற்றும் சூக்தம், தைத்திரீய சம்ஹிதை மற்றும் ஆரண்யகத்திலிருந்து.",
      "Der Hymnus an Rudra in seiner Strenge und Gnade, aus Taittirīya Saṃhitā und Āraṇyaka.",
      "The hymn to Rudra in his fierceness and grace, from the Taittirīya Saṃhitā and Āraṇyaka.",
      "L'hymne à Rudra dans sa rigueur et sa grâce, tiré de la Taittirīya Saṃhitā et de l'Āraṇyaka.",
      "El himno a Rudra en su fiereza y su gracia, de la Taittirīya Saṃhitā y el Āraṇyaka."),
    [["https://sanskritdocuments.org/doc_veda/rudrasUktam.html", SD]])


add("bhu", "Bhū Sūktam", "man",
    X("பூமித் தாயையும் அக்னியையும் போற்றும் பூ சூக்தம், தைத்திரீய சம்ஹிதை 1.5.3 இலிருந்து.",
      "Das Bhū Sūktam an die Mutter Erde und an Agni, aus der Taittirīya Saṃhitā 1.5.3.",
      "The Bhū Sūktam to Mother Earth and to Agni, from the Taittirīya Saṃhitā 1.5.3.",
      "Le Bhū Sūktam à la Terre mère et à Agni, tiré de la Taittirīya Saṃhitā 1.5.3.",
      "El Bhū Sūktam a la Madre Tierra y a Agni, de la Taittirīya Saṃhitā 1.5.3."),
    [["https://sanskritdocuments.org/doc_veda/bhuusuukta.html", SD]])

add("bhagya", "Bhāgya Sūktam", "man",
    X("காலையில் தேவர்களையும் பகனையும் அழைத்து நல்வாழ்வையும் பாக்கியத்தையும் வேண்டும் பாக்ய சூக்தம் (ருக் வேதம் 7.41, தைத்திரீய பிராமணம் 2.8.9).",
      "Das Bhāgya Sūktam: Am Morgen werden die Götter und Bhaga angerufen, um Glück und Wohlergehen zu erbitten (Ṛgveda 7.41, Taittirīya Brāhmaṇa 2.8.9).",
      "The Bhāgya Sūktam: in the morning the gods and Bhaga are invoked for fortune and well-being (Ṛgveda 7.41, Taittirīya Brāhmaṇa 2.8.9).",
      "Le Bhāgya Sūktam : le matin, on invoque les dieux et Bhaga pour la fortune et le bien-être (Ṛgveda 7.41, Taittirīya Brāhmaṇa 2.8.9).",
      "El Bhāgya Sūktam: por la mañana se invoca a los dioses y a Bhaga para pedir fortuna y bienestar (Ṛgveda 7.41, Taittirīya Brāhmaṇa 2.8.9)."),
    [["https://sanskritdocuments.org/doc_veda/bhaagyasuukta.html", SD]])

AU = ["https://github.com/aupasana/prayoga", "aupasana · prayoga (Āpastamba)"]
add("punyaha", "Puṇyāhavācanam", "man",
    X("புனித நீரைத் தயாரித்துத் தூய்மைப்படுத்தும் சடங்கு: வருண ஆவாஹனம், புண்யாஹ உரையாடல், ஹிரண்யவர்ணீய, பவமான மந்திரங்கள், ப்ரோக்ஷணம்.",
      "Das Ritual der Reinigung mit geweihtem Wasser: Einladung Varuṇas, das Puṇyāha-Wechselgespräch, die Hiraṇyavarṇīya- und Pavamāna-Verse, Besprengung.",
      "The rite of purification with consecrated water: inviting Varuṇa, the puṇyāha dialogue, the Hiraṇyavarṇīya and Pavamāna verses, sprinkling.",
      "Le rite de purification par l'eau consacrée : invitation de Varuṇa, dialogue du puṇyāha, versets Hiraṇyavarṇīya et Pavamāna, aspersion.",
      "El rito de purificación con agua consagrada: invitación a Varuṇa, diálogo del puṇyāha, versos Hiraṇyavarṇīya y Pavamāna, aspersión."),
    [AU],
    X("உரை: ஆபஸ்தம்ப ச்ராத்த ப்ரயோகம் (முத்து ச்ரௌதிகள், ராஜ வேத காவ்ய பாடசாலை, கும்பகோணம்), aupasana.com வழியாக, ஸ்வரங்களுடன். உரையாடல் பகுதிகள் (3, 4) மூலத்திலும் ஸ்வரமின்றி உள்ளன. மரபுக்கு மரபு வரிசை மாறுபடும். மொழிபெயர்ப்பும் விளக்கமும் வரைவு.",
      "Text nach dem Āpastamba-Śrāddha-Prayoga (Muddu Śroutigal, Rāja Veda Kāvya Pāṭhaśālā, Kumbakonam), über aupasana.com, mit Svaras. Die Dialogteile (3, 4) sind auch in der Vorlage ohne Svaras. Die Abfolge unterscheidet sich je nach Tradition. Übersetzung und Erklärung sind ein Entwurf.",
      "Text after the Āpastamba Śrāddha Prayoga (Muddu Śroutigal, Rāja Veda Kāvya Pāṭhaśālā, Kumbakonam), via aupasana.com, with svaras. The dialogue parts (3, 4) are without svaras in the source too. The sequence varies by tradition. Translation and explanation are a draft.",
      "Texte d'après l'Āpastamba Śrāddha Prayoga (Muddu Śroutigal, Rāja Veda Kāvya Pāṭhaśālā, Kumbakonam), via aupasana.com, avec svaras. Les parties dialoguées (3, 4) sont aussi sans svaras dans la source. L'ordre varie selon la tradition. Traduction et explication sont un brouillon.",
      "Texto según el Āpastamba Śrāddha Prayoga (Muddu Śroutigal, Rāja Veda Kāvya Pāṭhaśālā, Kumbakonam), vía aupasana.com, con svaras. Las partes de diálogo (3, 4) tampoco llevan svaras en la fuente. La secuencia varía según la tradición. Traducción y explicación son un borrador."), ss=False)

add("mpushpa", "Mantrapuṣpam", "man",
    X("‘நீரின் மலர்’ பற்றிய தைத்திரீய ஆரண்யக மந்திரங்கள் (1.22), சாந்தி மந்திரத்துடனும் குபேர மந்திரத்துடனும் – பூஜையின் நிறைவில் மலர் அர்ப்பணிக்கும்போது ஓதப்படுவது.",
      "Die Verse des Taittirīya Āraṇyaka (1.22) über »die Blume der Wasser«, mit Śānti-Mantra und Kubera-Vers – gesprochen am Ende der Pūjā beim Darbringen der Blumen.",
      "The Taittirīya Āraṇyaka verses (1.22) on 'the flower of the waters', with peace mantra and Kubera verse – recited at the end of the pūjā when flowers are offered.",
      "Les versets du Taittirīya Āraṇyaka (1.22) sur « la fleur des eaux », avec mantra de paix et verset à Kubera – récités à la fin de la pūjā lors de l'offrande des fleurs.",
      "Los versos del Taittirīya Āraṇyaka (1.22) sobre «la flor de las aguas», con mantra de paz y verso a Kubera, recitados al final de la pūjā al ofrecer flores."),
    [["https://sanskritdocuments.org/doc_veda/mantrapushpa.html", SD]])

add("ghosha", "Ghoṣa Śānti", "man",
    X("பெரிய சடங்குகளின் தொடக்கத்திலும் நிறைவிலும் ஓதப்படும் சாந்தி மந்திரங்கள்: காற்று, நீர், மூன்று உலகங்கள், எல்லா உயிர்களுக்கும் அமைதி வேண்டுதல்.",
      "Friedensmantras, gesprochen zu Beginn und am Ende großer Rituale: Bitte um Frieden für Wind, Wasser, die drei Welten und alle Wesen.",
      "Peace mantras recited at the beginning and end of major rites: a prayer for peace for wind, waters, the three worlds and all beings.",
      "Mantras de paix récités au début et à la fin des grands rites : prière pour la paix du vent, des eaux, des trois mondes et de tous les êtres.",
      "Mantras de paz recitados al comienzo y al final de grandes ritos: petición de paz para el viento, las aguas, los tres mundos y todos los seres."),
    [])

add("navagraha", "Navagraha Sūktam", "man",
    X("ஒன்பது கிரகங்களுக்கான வேத மந்திரங்கள் – ஒவ்வொன்றுக்கும் கிரகம், அதிதேவதை, ப்ரத்யதிதேவதை மந்திரங்களுடன்.",
      "Die Vedaverse an die neun Grahas – für jeden ein Vers an den Planeten, an die Adhidevatā und an die Pratyadhidevatā.",
      "The Vedic verses to the nine grahas – for each one a verse to the planet, to the adhidevatā and to the pratyadhidevatā.",
      "Les versets védiques aux neuf graha – pour chacun un verset à la planète, à l'adhidevatā et à la pratyadhidevatā.",
      "Los versos védicos a los nueve graha: para cada uno un verso al planeta, a la adhidevatā y a la pratyadhidevatā."),
    [["https://sanskritdocuments.org/doc_veda/navagraha.html", SD]])

add("mrittika", "Mṛttikā Sūktam", "man",
    X("புனித மண்ணைப் போற்றும் மந்திரங்கள் (மகாநாராயண உபநிஷத், தைத்திரீய ஆரண்யகம் 10.1) – ம்ருத்திகா ஸ்நானத்தில் ஓதப்படுவது.",
      "Die Verse an die heilige Erde (Mahānārāyaṇa Upaniṣad, Taittirīya Āraṇyaka 10.1) – gesprochen beim Mṛttikā-Snāna, dem Bad mit heiliger Erde.",
      "The verses to the sacred earth (Mahānārāyaṇa Upaniṣad, Taittirīya Āraṇyaka 10.1) – recited at the mṛttikā snāna, the bath with sacred earth.",
      "Les versets à la terre sacrée (Mahānārāyaṇa Upaniṣad, Taittirīya Āraṇyaka 10.1) – récités lors du mṛttikā snāna, le bain à la terre sacrée.",
      "Los versos a la tierra sagrada (Mahānārāyaṇa Upaniṣad, Taittirīya Āraṇyaka 10.1), recitados en el mṛttikā snāna, el baño con tierra sagrada."),
    [["https://sanskritdocuments.org/doc_upanishhat/mahanarayana.html", "sanskritdocuments.org · Mahānārāyaṇa"]])

add("medha", "Medhā Sūktam", "man",
    X("அறிவு, நினைவாற்றல், ஞானத்திற்கான சூக்தம் (தைத்திரீய ஆரண்யகம் 10.41–44) – மேதா தேவியைப் போற்றுவது.",
      "Das Sūktam für Einsicht, Gedächtnis und Weisheit (Taittirīya Āraṇyaka 10.41–44) – an die Göttin Medhā.",
      "The sūktam for insight, memory and wisdom (Taittirīya Āraṇyaka 10.41–44) – to the goddess Medhā.",
      "Le sūktam de l'intelligence, de la mémoire et de la sagesse (Taittirīya Āraṇyaka 10.41–44) – à la déesse Medhā.",
      "El sūktam de la inteligencia, la memoria y la sabiduría (Taittirīya Āraṇyaka 10.41–44), a la diosa Medhā."),
    [["https://sanskritdocuments.org/doc_veda/medhasukta.html", SD]])

# Reihenfolge: siehe CLAUDE.md (thematisch). Neue Texte hier passend einordnen.
add("pavamana", "Pavamāna Sūktam", "man",
    X("தூய்மைப்படுத்தும் மந்திரங்கள் (தைத்திரீய பிராமணம் 1.4.8): ஆபோ ஹி ஷ்டா, ஹிரண்யவர்ணீய, ‘பவமான: ஸுவர்ஜன:’ – சாந்தி மந்திரத்துடன் தொடங்கி முடிவது; புண்யாஹவாசனம், அபிஷேகத்தில் ஓதப்படுவது.",
      "Die Läuterungsverse (Taittirīya Brāhmaṇa 1.4.8): Āpo hi ṣṭhā, die Hiraṇyavarṇīya-Verse und »Pavamānaḥ suvarjanaḥ« – gerahmt vom Friedensmantra; gesprochen beim Puṇyāhavācanam und Abhiṣekam.",
      "The purifying verses (Taittirīya Brāhmaṇa 1.4.8): Āpo hi ṣṭhā, the Hiraṇyavarṇīya verses and 'Pavamānaḥ suvarjanaḥ' – framed by the peace mantra; recited at the Puṇyāhavācanam and abhiṣekam.",
      "Les versets de purification (Taittirīya Brāhmaṇa 1.4.8) : Āpo hi ṣṭhā, les versets Hiraṇyavarṇīya et « Pavamānaḥ suvarjanaḥ » – encadrés par le mantra de paix ; récités au Puṇyāhavācanam et à l'abhiṣekam.",
      "Los versos de purificación (Taittirīya Brāhmaṇa 1.4.8): Āpo hi ṣṭhā, los versos Hiraṇyavarṇīya y «Pavamānaḥ suvarjanaḥ», enmarcados por el mantra de paz; recitados en el Puṇyāhavācanam y el abhiṣekam."),
    [], X("ஸ்வரங்களுடன் உரை: StotraSamhita (vedamantra-book) பதிப்பின்படி. மொழிபெயர்ப்பும் விளக்கமும் வரைவு.",
      "Text mit Svaras nach der Ausgabe von StotraSamhita (vedamantra-book). Übersetzung und Erklärung sind ein Entwurf.",
      "Text with svaras after the StotraSamhita edition (vedamantra-book). Translation and explanation are a draft.",
      "Texte avec svaras d'après l'édition StotraSamhita (vedamantra-book). Traduction et explication sont un brouillon.",
      "Texto con svaras según la edición de StotraSamhita (vedamantra-book). Traducción y explicación son un borrador."))

add("varuna", "Varuṇa Sūktam", "man",
    X("நீரின் அதிபதியும் பிரபஞ்ச ஒழுங்கின் காவலனுமான வருணனுக்கு ஐந்து மந்திரங்கள் (தைத்திரீய சம்ஹிதை): பாவக் கயிறுகளை அவிழ்க்கவும் நீண்ட ஆயுளுக்கும் வேண்டுதல்.",
      "Fünf Mantras an Varuṇa, den Herrn der Wasser und Hüter der Weltordnung (Taittirīya Saṃhitā): Bitte, die Fesseln der Schuld zu lösen, und um langes Leben.",
      "Five mantras to Varuṇa, lord of the waters and guardian of cosmic order (Taittirīya Saṃhitā): asking him to loosen the fetters of guilt, and for long life.",
      "Cinq mantras à Varuṇa, seigneur des eaux et gardien de l'ordre cosmique (Taittirīya Saṃhitā) : prière pour défaire les liens de la faute et pour une longue vie.",
      "Cinco mantras a Varuṇa, señor de las aguas y guardián del orden cósmico (Taittirīya Saṃhitā): ruego para desatar las ataduras de la culpa y por una larga vida."),
    [], X("ஸ்வரங்களுடன் உரை: StotraSamhita (vedamantra-book) பதிப்பின்படி. மொழிபெயர்ப்பும் விளக்கமும் வரைவு.",
      "Text mit Svaras nach der Ausgabe von StotraSamhita (vedamantra-book). Übersetzung und Erklärung sind ein Entwurf.",
      "Text with svaras after the StotraSamhita edition (vedamantra-book). Translation and explanation are a draft.",
      "Texte avec svaras d'après l'édition StotraSamhita (vedamantra-book). Traduction et explication sont un brouillon.",
      "Texto con svaras según la edición de StotraSamhita (vedamantra-book). Traducción y explicación son un borrador."))

ORDER = ["vishnu", "brahma",                                  # weitere Gottheiten nach Puruṣa/Nārāyaṇa
         "rudras", "srirudram",                             # Śiva (Śrī Rudram = Namakam + Camakam)
         "durga", "sri", "bhu", "medha", "bhagya",          # Devī
         "navagraha", "ayushya",                            # Grahas, langes Leben
         "shanti", "ghosha", "proksha", "pavamana", "varuna", "punyaha", "mrittika",  # Śānti und Reinigung
         "mpushpa"]                                         # Mantrapuṣpam zum Abschluss
def ordered(): return sorted(META, key=lambda m: ORDER.index(m["id"]))


add("srirudram", "Śrī Rudram", "anu",
    X("முழு ஸ்ரீ ருத்ரம்: நமகம் (11 அனுவாகங்கள்) மற்றும் சமகம் (11 அனுவாகங்கள்), கிருஷ்ண யஜுர் வேதத்தின் தைத்திரீய சம்ஹிதையிலிருந்து.",
      "Das vollständige Śrī Rudram: Namakam (11 Anuvākas) und Camakam (11 Anuvākas) aus der Taittirīya Saṃhitā des Krishna Yajur Veda.",
      "The complete Śrī Rudram: Namakam (11 anuvākas) and Camakam (11 anuvākas) from the Taittirīya Saṃhitā of the Krishna Yajur Veda.",
      "Le Śrī Rudram complet : Namakam (11 anuvāka) et Camakam (11 anuvāka) de la Taittirīya Saṃhitā du Krishna Yajur Veda.",
      "El Śrī Rudram completo: Namakam (11 anuvākas) y Camakam (11 anuvākas) de la Taittirīya Saṃhitā del Krishna Yajur Veda."),
    [["https://sanskritdocuments.org/doc_veda/rudra.html", SD], ["https://sanskritdocuments.org/doc_veda/chamaka.html", SD]])
