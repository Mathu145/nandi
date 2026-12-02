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
