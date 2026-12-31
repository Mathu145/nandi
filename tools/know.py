"""Seite «Über Nandi» (#ueber): Block „Hindu-Dharma – oft gefragt“ in 5 Sprachen.

Regel: nur geprüfte Aussagen; jede Kernaussage hat eine Quelle in SRC.
Antworten sind Listen von Absätzen. <b>…</b> ist als einziges HTML erlaubt (wird im Template sicher umgesetzt).
"""

SRC = [
    ["https://indiankanoon.org/doc/145565/", "Supreme Court of India, Sastri Yagnapurushadji v. Muldas Bhudardas Vaishya (1966)"],
    ["https://www.britannica.com/topic/Shruti", "Britannica: Shruti"],
    ["https://www.britannica.com/topic/Smriti", "Britannica: Smriti"],
    ["https://ich.unesco.org/en/RL/tradition-of-vedic-chanting-00062", "UNESCO: Tradition of Vedic chanting"],
    ["https://en.wikipedia.org/wiki/Smṛti", "Wikipedia: Smṛti"],
    ["https://himalayanacademy.com/media/books/path-to-siva/web/ch20.html", "Himalayan Academy, Path to Śiva Kap. 20: Veden und Āgamas"],
    ["https://shaivam.org/to-practise/why-is-veda-called-podhu-and-agamam-sirappu", "shaivam.org: Tirumantiram – Veda und Āgama"],
    ["https://en.wikipedia.org/wiki/Shri_Rudram", "Wikipedia: Shri Rudram (TS 4.5, 4.7)"],
    ["https://en.wikipedia.org/wiki/Sri_Sukta", "Wikipedia: Śrī Sūkta (Khila des Ṛgveda)"],
    ["https://en.wikipedia.org/wiki/Ganapati_Atharvaśīrṣa", "Wikipedia: Gaṇapati Atharvaśīrṣa (Datierung)"],
    ["https://www.wisdomlib.org/hinduism/book/manu-smriti-sanskrit/d/doc1224191.html", "Manusmṛti 2.12 (Sanskrit)"],
    ["https://de.wisdomlib.org/hinduism/book/manu-smriti-sanskrit/d/doc1226287.html", "Manusmṛti 10.63 (Sanskrit)"],
    ["https://www.wisdomlib.org/hinduism/book/yoga-sutras-with-commentaries/d/doc1216681.html", "Yoga-Sūtra 2.30"],
    ["https://en.wikipedia.org/wiki/Puru%E1%B9%A3%C4%81rtha", "Wikipedia: Puruṣārtha"],
    ["https://en.wikipedia.org/wiki/Sandhyavandanam", "Wikipedia: Sandhyāvandanam"],
    ["https://www.holy-bhagavad-gita.org/chapter/9/verse/26/", "Bhagavad-Gītā 9.26"],
    ["https://www.britannica.com/topic/Shaiva-siddhanta", "Britannica: Shaiva Siddhanta"],
    ["https://en.wikipedia.org/wiki/Om_Namah_Shivaya", "Wikipedia: Om Namah Shivaya (TS 4.5.8.1)"],
    ["https://www.kamakotimandali.com/?p=2713", "Kāmakoṭi Maṇḍalī: Ādiśaivas nach dem Candrajñāna-Āgama (Vater als Dīkṣā-Guru)"],
    ["https://www.livelaw.in/the-constitutional-legitimacy-must-supersede-all-religious-beliefs-or-practices-supreme-court/", "Supreme Court of India, Adi Saiva Sivachariyargal Nala Sangam v. Tamil Nadu (2015)"],
    ["https://www.hinduismtoday.com/hpi/?p=14628", "Hinduism Today (2015): Āgama-Regeln und Tempelpriester in Tamil Nadu"],
    ["https://www.tribuneindia.com/news/nation/dmk-government-appoints-trained-aspirants-of-all-castes-as-priests-in-temples-297579", "The Tribune (2021): ausgebildete Priester aller Kasten in Tamil Nadu"],
    ["https://thirukkural.net/en/kural/adhigaram-098.html", "Tirukkuṟaḷ 972"],
    ["https://indiankanoon.org/doc/1421679/", "Supreme Court of India, Perumal Nadar v. Ponnuswami (1970): Übertritt ohne Zeremonie"],
    ["https://en.wikipedia.org/wiki/Shuddhi_(Hinduism)", "Wikipedia: Shuddhi (Hinduism)"],
    ["https://himalayanacademy.com/view/how-to-become-a-hindu", "Himalayan Academy: How to Become a Hindu (sechs Schritte)"],
    ["https://himalayanacademy.com/media/books/saiva-dharma-shastras/web/ch11.html", "Śaiva Dharma Śāstras, Kap. 11: Samaya-Dīkṣā"],
]

K = {
"de": {
 "h": "Hindu-Dharma – oft gefragt",
 "lede": "Kein einzelnes heiliges Buch, keine Pflichtgebete – heisst das, alles ist erlaubt? Kurze Antworten mit Quellen, zum Weiterdenken.",
 "src": "Quellen",
 "q": [
  ["Warum haben Hindus kein einzelnes Buch wie die Bibel oder den Koran?", [
   "Der Hindu-Dharma hat keinen Stifter, keine einmalige Offenbarung an einen Propheten und keine zentrale Lehrinstanz. Er ist über Jahrtausende aus vielen Überlieferungen gewachsen. Statt eines Buches gibt es eine ganze Bibliothek.",
   "<b>Śruti</b> („das Gehörte“) sind die vier Veden: Ṛgveda, Yajurveda, Sāmaveda und Atharvaveda. Jeder Veda hat mehrere Schichten: die Saṃhitā (Hymnen und Mantras), die Brāhmaṇas (Erklärungen zum Ritual), die Āraṇyakas und die Upaniṣaden (Philosophie). Nach traditioneller Auffassung ist die Śruti nicht von Menschen verfasst (apauruṣeya), sondern von den Ṛṣis „gehört“ worden. Sie gilt als höchste Autorität und wurde über Jahrtausende mündlich weitergegeben, mit Rezitationstechniken, die jede Silbe und jeden Ton sichern. Die UNESCO hat diese Tradition 2003 als immaterielles Kulturerbe der Menschheit anerkannt.",
   "<b>Smṛti</b> („das Erinnerte“) sind Werke, die einem Verfasser zugeschrieben und meist schriftlich überliefert werden. Dazu gehören die sechs Vedāṅgas (Hilfswissenschaften wie Lautlehre, Grammatik und Metrik), die Epen Mahābhārata (mit der Bhagavad-Gītā) und Rāmāyaṇa, die Purāṇas – für Śaivas etwa das Śiva-Purāṇa – und die Dharmaśāstras wie die Manusmṛti. Die Smṛti erklärt die Śruti und wendet sie aufs Leben an. Sie gilt, soweit sie der Śruti nicht widerspricht; im Konfliktfall geht die Śruti vor.",
   "Dazu kommen die Schriften der einzelnen Traditionen. Für Śaivas sind das vor allem die 28 Śaiva-Āgamas: Sie regeln Tempelbau, Gottesdienst und Feste und lehren Meditation und Philosophie. Der Śaiva Siddhānta stellt sie neben die Veden – nach Tirumūlars Tirumantiram sind Veda und Āgama beide Worte Śivas. Im tamilischen Śaiva Siddhānta kommen die zwölf Tirumurai mit den Liedern der Nāyaṉmār hinzu.",
   "Und die Texte auf Nandi? Die meisten der Veda-Gruppe stammen aus der Śruti, etwa das Śrī Rudram aus der Taittirīya-Saṃhitā des Kṛṣṇa-Yajurveda (4.5 und 4.7). Manche sind jüngere Zusätze, die heute fest zur Veda-Rezitation gehören: Das Śrī Sūktam steht in den Khilas, den Anhängen zum Ṛgveda, und die Gaṇapati-Upaniṣad datieren Fachleute ins 16. oder 17. Jahrhundert. Die Tiruppugazh von Aruṇagirinātar (14./15. Jahrhundert) sind tamilische Andachtslieder an Murugan.",
   "Das Oberste Gericht Indiens hielt 1966 fest: Die Hindu-Religion beansprucht keinen einzelnen Propheten, verehrt nicht nur einen einzigen Gott, hat kein einzelnes Dogma und keine einheitlichen Riten."]],
  ["Heisst das, es gibt keine Gesetze?", [
   "Doch. Sie heissen nur nicht „Gesetz Gottes in einem Buch“, sondern <b>Dharma</b> – das, was trägt und ordnet: Pflicht, Recht, Moral und rechte Lebensweise.",
   "Die klassischen Rechtstexte nennen vier Quellen, an denen man Dharma erkennt (Manusmṛti 2.12): den Veda, die Smṛti, das Vorbild guter Menschen (sadācāra) und das, was dem eigenen, geläuterten Gewissen recht ist. Der Veda hat dabei Vorrang.",
   "Als Dharma für alle nennt dieselbe Schrift (10.63): Gewaltlosigkeit (ahiṃsā), Wahrhaftigkeit (satya), nicht stehlen (asteya), Reinheit (śauca) und Beherrschung der Sinne. Ganz ähnlich lauten die fünf Yamas des Yoga-Sūtra (2.30).",
   "Ehrlich gesagt: Manche Regeln der alten Rechtsbücher, etwa zu Kaste oder zur Stellung der Frau, gelten heute vielen Hindus als zeitgebunden. Und selbstverständlich gelten für Hindus auch die Gesetze ihres Landes."]],
  ["Kann ich also leben, wie ich will?", [
   "Beim <b>Weg</b> lässt der Hindu-Dharma viel Freiheit: welche Form des Göttlichen man verehrt, welche Praxis, welcher Lehrer. Bei den <b>Folgen</b> nicht: Nach der Lehre vom Karma hat jede Handlung Folgen – in diesem oder einem späteren Leben.",
   "Das Leben soll vier Ziele (puruṣārtha) im Gleichgewicht halten: <b>Dharma</b> (rechtes Handeln), <b>Artha</b> (Wohlstand), <b>Kāma</b> (Freude, Liebe) und <b>Mokṣa</b> (Befreiung). Wohlstand und Genuss sind also nicht verboten – aber im Rahmen des Dharma. Geraten sie in Konflikt, geht der Dharma vor. Mokṣa gilt als höchstes Ziel."]],
  ["Darf ich dann alles?", [
   "Nein. Freiheit heisst hier Verantwortung. Massstab sind die Tugenden von oben – allen voran <b>Ahiṃsā</b>: keinem Wesen schaden, in Gedanken, Worten und Taten.",
   "Dazu kommt der eigene Dharma (<b>svadharma</b>): die Pflichten, die aus der eigenen Lebenslage folgen – als Kind, als Mutter oder Vater, als Schülerin, im Beruf. Die Bhagavad-Gītā lehrt, seine Pflicht zu tun, ohne an der Frucht der Handlung zu hängen.",
   "Für tamilische Hindus ist der <b>Tirukkuṟaḷ</b> des Tiruvaḷḷuvar bis heute ein vielzitierter Leitfaden für ein rechtes Leben."]],
  ["Muss ein Hindu beten?", [
   "Ein für alle Hindus gleiches Pflichtgebet – etwa zu festen Zeiten oder als Pflichtgottesdienst – gibt es nicht. Die Tradition kennt aber tägliche Pflichten: Wer die heilige Schnur empfangen hat (Upanayana), soll täglich dreimal das <b>Sandhyāvandana</b> mit der Gāyatrī verrichten – am Morgen, am Mittag und am Abend. Viele Familien pflegen eine tägliche Pūjā am Hausaltar.",
   "Entscheidend ist die Haltung. In der Bhagavad-Gītā (9.26) sagt der Herr: Wer ihm mit Hingabe ein Blatt, eine Blume, eine Frucht oder Wasser darbringt, dessen Gabe nimmt er an.",
   "Gebet ist dabei ein Weg unter mehreren: Die Tradition kennt auch den Weg des selbstlosen Handelns (Karma), der Hingabe (Bhakti), der Meditation (Yoga) und der Erkenntnis (Jñāna)."]],
  ["Woran kann sich ein Śaiva halten?", [
   "Der Śaiva Siddhānta beschreibt vier Stufen (pāda): <b>Caryā</b> – gutes Handeln und Dienst, etwa im Tempel; <b>Kriyā</b> – geordnete Verehrung (Pūjā); <b>Yoga</b> – innere Übung und Meditation; <b>Jñāna</b> – Erkenntnis, die zur Befreiung führt.",
   "Grundlage sind die Veden, die Śaiva-Āgamas und die Tirumurai. Meykaṇṭār (13. Jh.) hat die Lehre als Erster systematisch dargelegt.",
   "Ein einfacher Anfang, den viele Śaivas täglich üben: das fünfsilbige Mantra <b>namaḥ śivāya</b> (Pañcākṣara). Es stammt aus dem Śrī Rudram, 8. Anuvāka (Taittirīya-Saṃhitā 4.5.8.1) – du findest ihn hier in Nandi."]],
  ["Warum gibt es Brahmanen-Priester – und warum bleibt das Amt in der Familie?", [
   "Für vedische Riten, etwa die Lebenssakramente (saṃskāra), sind traditionell Brahmanen zuständig. In den Śiva-Tempeln nach den Āgamas, wie in Tamil Nadu und Sri Lanka, sind die Priester traditionell <b>Ādiśaivas</b> (Śivācāriyār, auch Kurukkaḷ genannt). Nach den Āgamas dürfen nur sie die öffentliche Tempelverehrung für andere vollziehen (parārtha-pūjā). Jeder eingeweihte Śaiva darf Śiva für sich selbst verehren (ātmārtha-pūjā).",
   "<b>Warum in der Familie?</b> Die Ādiśaivas führen ihre Familien auf fünf Weise zurück, die von den fünf Gesichtern Śivas eingeweiht wurden. Nach einem Āgama ist in diesen Familien der Vater selbst der einweihende Guru (dīkṣā-guru). Dazu kommt die Praxis: Sanskrit, Mantras, Rituale und Tempelregeln lernt man über viele Jahre von Kindheit an. Für die Tradition sichert das die genaue Weitergabe.",
   "<b>Ist das richtig?</b> Darüber wird bis heute gestritten. Das Oberste Gericht Indiens hielt 2002 fest, es gebe keine Rechtfertigung dafür, dass nur Angehörige einer bestimmten Kaste Tempelriten vollziehen dürfen. 2015 entschied es, Priester seien nach den Āgamas zu ernennen – aber nur, soweit dies mit der Verfassung vereinbar ist. Tamil Nadu ernennt seit 2021 auch staatlich ausgebildete Priester aus allen Kasten, was weiterhin vor Gericht umstritten ist. Viele Dorf- und Ammaṉ-Tempel hatten schon immer Priester aus anderen Gemeinschaften.",
   "Auch im Śaivismus selbst gibt es beide Stimmen: die Treue zur Ordnung der Āgamas – und die Bhakti, für die Hingabe zählt. Der Tirukkuṟaḷ (972) sagt: Von Geburt sind alle gleich; ihren Wert unterscheiden ihre Taten. Und unter den 63 Nāyaṉmār sind Heilige aus vielen Gemeinschaften, etwa der Jäger Kaṇṇappar oder Nandaṉār. Wie man das gewichtet, entscheiden Gemeinschaft, Lehrer und eigenes Gewissen – Nandi gibt hier kein Urteil ab."]],
  ["Kann man zum Hindu-Dharma oder zum Śaivismus übertreten?", [
   "Lange galt: Hindu ist man durch Geburt. Einen einzigen, von allen anerkannten Übertrittsritus gibt es bis heute nicht, und die meisten Traditionen werben nicht aktiv um neue Mitglieder.",
   "Trotzdem: <b>Ja, man kann.</b> Das Oberste Gericht Indiens hielt 1970 fest: Hindu ist man durch Geburt oder durch Übertritt. Eine blosse Erklärung genügt nicht, eine förmliche Reinigungszeremonie ist aber auch nicht nötig – entscheidend ist die ernsthafte Absicht, die sich im Leben eindeutig zeigt.",
   "Viele Gemeinschaften kennen dennoch einen Eintrittsritus: der Arya Samaj seit dem 19. Jahrhundert die Śuddhi („Reinigung“), vaiṣṇavitische Gemeinschaften wie ISKCON die Einweihung. Im Śaivismus beschreibt die Himalayan Academy (Śaiva Siddhānta Church, in der Linie von Yogaswami aus Jaffna) sechs Schritte eines „ethischen Übertritts“: sich einer Hindu-Gemeinde anschliessen, den alten und den neuen Glauben ehrlich vergleichen, sich von früheren religiösen Bindungen lösen, einen Hindu-Namen auch rechtlich annehmen, die Namensgebung (nāmakaraṇa-saṃskāra) im Tempel empfangen und dies öffentlich bekanntgeben. Nach ihrer Darstellung nehmen nur bestimmte Smārta-Linien keine Übertretenden auf.",
   "Der eigentliche Eintritt in den Śaiva-Weg ist die <b>Dīkṣā</b>, die Einweihung durch einen Guru: Die Samaya-Dīkṣā verbindet mit einer Lehrlinie und gibt das Mantra für die tägliche Übung, etwa das Pañcākṣara. Wer übertreten möchte, findet am besten eine Tempelgemeinde und einen Lehrer, lernt dort die Praxis und fragt nach Namensgebung und Einweihung – die Anforderungen sind je nach Tempel und Lehrer verschieden."]],
 ]},
"en": {
 "h": "Hindu Dharma – frequently asked",
 "lede": "No single holy book, no compulsory prayers – does that mean anything goes? Short answers with sources, to think further.",
 "src": "Sources",
 "q": [
  ["Why do Hindus not have one book like the Bible or the Quran?", [
   "Hindu Dharma has no founder, no single revelation to one prophet and no central teaching authority. It grew over millennia out of many traditions. Instead of one book there is a whole library.",
   "<b>Śruti</b> (“what is heard”) is the four Vedas: Ṛgveda, Yajurveda, Sāmaveda and Atharvaveda. Each Veda has several layers: the Saṃhitā (hymns and mantras), the Brāhmaṇas (explanations of ritual), the Āraṇyakas and the Upaniṣads (philosophy). In the traditional view Śruti was not composed by humans (apauruṣeya) but “heard” by the Ṛṣis. It is held to be the highest authority and was passed on orally for millennia, with recitation techniques that secure every syllable and every tone. In 2003 UNESCO recognised this tradition as intangible cultural heritage of humanity.",
   "<b>Smṛti</b> (“what is remembered”) is works attributed to an author and mostly handed down in writing. It includes the six Vedāṅgas (auxiliary sciences such as phonetics, grammar and metre), the epics Mahābhārata (with the Bhagavad Gītā) and Rāmāyaṇa, the Purāṇas – for Śaivas, for example, the Śiva Purāṇa – and the Dharmaśāstras such as the Manusmṛti. Smṛti explains Śruti and applies it to life. It is valid insofar as it does not contradict Śruti; in a conflict, Śruti prevails.",
   "On top of these come the scriptures of each tradition. For Śaivas these are above all the 28 Śaiva Āgamas: they govern temple building, worship and festivals and teach meditation and philosophy. Śaiva Siddhānta places them beside the Vedas – according to Tirumūlar’s Tirumantiram, Veda and Āgama are both the words of Śiva. Tamil Śaiva Siddhānta adds the twelve Tirumurai with the hymns of the Nāyaṉmār.",
   "And the texts on Nandi? Most of the Veda group come from Śruti, such as the Śrī Rudram from the Taittirīya Saṃhitā of the Kṛṣṇa Yajurveda (4.5 and 4.7). Some are later additions that are now a fixed part of Vedic recitation: the Śrī Sūktam stands in the Khilas, the appendices to the Ṛgveda, and scholars date the Gaṇapati Upaniṣad to the 16th or 17th century. The Tiruppugazh of Aruṇagirinātar (14th/15th century) are Tamil devotional songs to Murugan.",
   "In 1966 the Supreme Court of India noted that the Hindu religion does not claim any one prophet, does not worship any one God, and does not follow any one dogma or any one set of rites."]],
  ["Does that mean there are no laws?", [
   "There are – they are just not called “God’s law in one book” but <b>Dharma</b>: what upholds and orders life – duty, law, morality and right living.",
   "The classical law texts name four sources by which dharma is known (Manusmṛti 2.12): the Veda, Smṛti, the example of good people (sadācāra) and what is right to one’s own purified conscience. The Veda takes precedence.",
   "As dharma for everyone the same text names (10.63): non-violence (ahiṃsā), truthfulness (satya), not stealing (asteya), purity (śauca) and control of the senses. The five Yamas of the Yoga Sūtra (2.30) are very similar.",
   "To be honest: some rules of the old law books, for example on caste or on the position of women, are seen by many Hindus today as bound to their time. And of course Hindus are bound by the laws of their country."]],
  ["So can I live as I like?", [
   "On the <b>path</b>, Hindu Dharma leaves much freedom: which form of the Divine one worships, which practice, which teacher. Not on the <b>consequences</b>: according to the teaching of karma every action has consequences – in this life or a later one.",
   "Life should keep four aims (puruṣārtha) in balance: <b>Dharma</b> (right action), <b>Artha</b> (prosperity), <b>Kāma</b> (joy, love) and <b>Mokṣa</b> (liberation). Wealth and enjoyment are not forbidden – but within dharma. If they conflict, dharma comes first. Mokṣa is considered the highest aim."]],
  ["Then may I do anything?", [
   "No. Here freedom means responsibility. The measure is the virtues above – first of all <b>Ahiṃsā</b>: harming no being, in thought, word or deed.",
   "Then there is one’s own dharma (<b>svadharma</b>): the duties that follow from one’s situation in life – as a child, a mother or father, a student, at work. The Bhagavad Gītā teaches to do one’s duty without clinging to the fruit of the action.",
   "For Tamil Hindus the <b>Tirukkuṟaḷ</b> of Tiruvaḷḷuvar is still a widely quoted guide to right living."]],
  ["Does a Hindu have to pray?", [
   "There is no compulsory prayer that is the same for all Hindus – such as prayers at fixed times or a mandatory weekly service. But the tradition knows daily duties: whoever has received the sacred thread (upanayana) is to perform the <b>Sandhyāvandana</b> with the Gāyatrī three times a day – in the morning, at noon and in the evening. Many families keep a daily pūjā at the home shrine.",
   "What matters is the attitude. In the Bhagavad Gītā (9.26) the Lord says: whoever offers him with devotion a leaf, a flower, a fruit or water – that gift he accepts.",
   "Prayer is one path among several: the tradition also knows the path of selfless action (karma), of devotion (bhakti), of meditation (yoga) and of knowledge (jñāna)."]],
  ["What can a Śaiva hold on to?", [
   "Śaiva Siddhānta describes four stages (pāda): <b>Caryā</b> – good conduct and service, for example in the temple; <b>Kriyā</b> – structured worship (pūjā); <b>Yoga</b> – inner practice and meditation; <b>Jñāna</b> – knowledge that leads to liberation.",
   "Its foundation is the Vedas, the Śaiva Āgamas and the Tirumurai. Meykaṇṭār (13th century) was the first to set out the teaching systematically.",
   "A simple start that many Śaivas practise daily: the five-syllable mantra <b>namaḥ śivāya</b> (Pañcākṣara). It comes from the Śrī Rudram, 8th anuvāka (Taittirīya Saṃhitā 4.5.8.1) – you can find it here in Nandi."]],
  ["Why are there Brahmin priests – and why does the office stay in the family?", [
   "Vedic rites, such as the life-cycle sacraments (saṃskāra), are traditionally performed by Brahmins. In the Śiva temples that follow the Āgamas, as in Tamil Nadu and Sri Lanka, the priests are traditionally <b>Ādiśaivas</b> (Śivācāriyār, also called Kurukkaḷ). According to the Āgamas only they may perform public temple worship on behalf of others (parārtha-pūjā). Every initiated Śaiva may worship Śiva for himself (ātmārtha-pūjā).",
   "<b>Why in the family?</b> The Ādiśaivas trace their families to five sages who were initiated by the five faces of Śiva. According to one Āgama, in these families the father himself is the initiating guru (dīkṣā-guru). Then there is practice: Sanskrit, mantras, rituals and temple rules are learned over many years from childhood. For the tradition, this secures exact transmission.",
   "<b>Is that right?</b> This is still debated. In 2002 the Supreme Court of India held that there is no justification for insisting that only persons of a particular caste may conduct temple rituals. In 2015 it ruled that priests are to be appointed according to the Āgamas – but only insofar as this conforms to the Constitution. Since 2021 Tamil Nadu has also appointed state-trained priests from all castes, which is still contested in court. Many village and Ammaṉ temples have always had priests from other communities.",
   "Within Śaivism itself both voices exist: faithfulness to the order of the Āgamas – and bhakti, for which devotion counts. The Tirukkuṟaḷ (972) says: by birth all are equal; their deeds make their worth differ. And among the 63 Nāyaṉmār are saints from many communities, such as the hunter Kaṇṇappar or Nandaṉār. How to weigh this is for the community, the teacher and one’s own conscience to decide – Nandi passes no judgement here."]],
  ["Can one convert to Hindu Dharma or to Śaivism?", [
   "For a long time the view was: one is Hindu by birth. To this day there is no single conversion rite recognised by all, and most traditions do not actively seek new members.",
   "Still: <b>yes, one can.</b> In 1970 the Supreme Court of India held that a person may be Hindu by birth or by conversion. A bare declaration is not enough, but no formal ceremony of purification is needed either – what counts is a sincere intention, clearly expressed in one’s conduct.",
   "Many communities nevertheless have an entry rite: the Arya Samaj has used śuddhi (“purification”) since the 19th century, and Vaiṣṇava communities such as ISKCON give initiation. In Śaivism, the Himalayan Academy (Śaiva Siddhānta Church, in the line of Yogaswami of Jaffna) describes six steps of “ethical conversion”: joining a Hindu community, honestly comparing one’s former and new beliefs, severing former religious ties, legally adopting a Hindu name, receiving the name-giving sacrament (nāmakaraṇa-saṃskāra) in a temple, and announcing it publicly. By its account, only certain Smārta lineages do not accept converts.",
   "The real entry into the Śaiva path is <b>dīkṣā</b>, initiation by a guru: samaya-dīkṣā connects one to a lineage and gives the mantra for daily practice, such as the Pañcākṣara. Anyone who wishes to convert is best advised to find a temple community and a teacher, learn the practice there and ask about name-giving and initiation – requirements differ from temple to temple and teacher to teacher."]],
 ]},
"fr": {
 "h": "Hindu Dharma – questions fréquentes",
 "lede": "Pas de livre saint unique, pas de prières obligatoires – tout est-il donc permis ? Des réponses courtes avec leurs sources, pour aller plus loin.",
 "src": "Sources",
 "q": [
  ["Pourquoi les hindous n’ont-ils pas un seul livre comme la Bible ou le Coran ?", [
   "Le Hindu Dharma n’a pas de fondateur, pas de révélation unique à un prophète et pas d’autorité doctrinale centrale. Il s’est formé au fil des millénaires à partir de nombreuses traditions. Au lieu d’un livre, il y a toute une bibliothèque.",
   "La <b>Śruti</b> (« ce qui est entendu ») désigne les quatre Veda : Ṛgveda, Yajurveda, Sāmaveda et Atharvaveda. Chaque Veda comporte plusieurs couches : la Saṃhitā (hymnes et mantras), les Brāhmaṇa (explications du rituel), les Āraṇyaka et les Upaniṣad (philosophie). Selon la conception traditionnelle, la Śruti n’a pas été composée par des humains (apauruṣeya) mais « entendue » par les Ṛṣi. Elle est tenue pour l’autorité suprême et a été transmise oralement pendant des millénaires, avec des techniques de récitation qui préservent chaque syllabe et chaque ton. En 2003, l’UNESCO a reconnu cette tradition comme patrimoine culturel immatériel de l’humanité.",
   "La <b>Smṛti</b> (« ce dont on se souvient ») regroupe des œuvres attribuées à un auteur et le plus souvent transmises par écrit : les six Vedāṅga (sciences auxiliaires comme la phonétique, la grammaire et la métrique), les épopées Mahābhārata (avec la Bhagavad-Gītā) et Rāmāyaṇa, les Purāṇa – pour les śivaïtes par exemple le Śiva-Purāṇa – et les Dharmaśāstra comme la Manusmṛti. La Smṛti explique la Śruti et l’applique à la vie. Elle vaut dans la mesure où elle ne contredit pas la Śruti ; en cas de conflit, la Śruti l’emporte.",
   "S’y ajoutent les écritures de chaque tradition. Pour les śivaïtes, ce sont avant tout les 28 Śaiva-Āgama : ils règlent la construction des temples, le culte et les fêtes, et enseignent la méditation et la philosophie. Le Śaiva Siddhānta les place à côté des Veda – selon le Tirumantiram de Tirumūlar, Veda et Āgama sont tous deux paroles de Śiva. Le Śaiva Siddhānta tamoul y ajoute les douze Tirumurai avec les hymnes des Nāyaṉmār.",
   "Et les textes de Nandi ? La plupart du groupe Veda proviennent de la Śruti, comme le Śrī Rudram, tiré de la Taittirīya-Saṃhitā du Kṛṣṇa-Yajurveda (4.5 et 4.7). Certains sont des ajouts plus tardifs qui font aujourd’hui partie intégrante de la récitation védique : le Śrī Sūktam figure dans les Khila, les appendices du Ṛgveda, et les spécialistes datent la Gaṇapati-Upaniṣad du XVIe ou XVIIe siècle. La Tiruppugazh d’Aruṇagirinātar (XIVe/XVe siècle) est un recueil de chants de dévotion tamouls à Murugan.",
   "En 1966, la Cour suprême de l’Inde a constaté que la religion hindoue ne se réclame d’aucun prophète unique, ne vénère pas un seul Dieu et ne suit ni un dogme unique ni un ensemble unique de rites."]],
  ["Cela veut-il dire qu’il n’y a pas de lois ?", [
   "Si – mais elles ne s’appellent pas « loi de Dieu dans un livre » : c’est le <b>Dharma</b>, ce qui soutient et ordonne la vie – devoir, droit, morale et juste manière de vivre.",
   "Les textes juridiques classiques nomment quatre sources qui permettent de connaître le dharma (Manusmṛti 2.12) : le Veda, la Smṛti, l’exemple des gens de bien (sadācāra) et ce qui est juste pour sa propre conscience purifiée. Le Veda a la priorité.",
   "Comme dharma valable pour tous, le même texte nomme (10.63) : la non-violence (ahiṃsā), la véracité (satya), ne pas voler (asteya), la pureté (śauca) et la maîtrise des sens. Les cinq Yama du Yoga-Sūtra (2.30) sont très proches.",
   "Pour être honnête : certaines règles des anciens codes, par exemple sur les castes ou la place des femmes, sont aujourd’hui considérées par beaucoup d’hindous comme liées à leur époque. Et bien sûr, les hindous sont tenus par les lois de leur pays."]],
  ["Puis-je donc vivre comme je veux ?", [
   "Sur le <b>chemin</b>, le Hindu Dharma laisse une grande liberté : quelle forme du Divin vénérer, quelle pratique, quel maître. Pas sur les <b>conséquences</b> : selon la doctrine du karma, chaque acte a des conséquences – dans cette vie ou une vie ultérieure.",
   "La vie doit tenir en équilibre quatre buts (puruṣārtha) : le <b>Dharma</b> (l’action juste), l’<b>Artha</b> (la prospérité), le <b>Kāma</b> (la joie, l’amour) et le <b>Mokṣa</b> (la libération). Richesse et plaisir ne sont pas interdits – mais dans le cadre du dharma. En cas de conflit, le dharma l’emporte. Le mokṣa est considéré comme le but suprême."]],
  ["Alors, ai-je le droit de tout faire ?", [
   "Non. Ici, liberté signifie responsabilité. La mesure, ce sont les vertus citées plus haut – avant tout l’<b>Ahiṃsā</b> : ne nuire à aucun être, en pensée, en parole ni en acte.",
   "S’y ajoute son propre dharma (<b>svadharma</b>) : les devoirs qui découlent de sa situation – comme enfant, mère ou père, élève, dans son métier. La Bhagavad-Gītā enseigne à accomplir son devoir sans s’attacher au fruit de l’action.",
   "Pour les hindous tamouls, le <b>Tirukkuṟaḷ</b> de Tiruvaḷḷuvar reste un guide très cité pour une vie juste."]],
  ["Un hindou doit-il prier ?", [
   "Il n’existe pas de prière obligatoire identique pour tous les hindous – par exemple à heures fixes ou sous forme de culte hebdomadaire obligatoire. Mais la tradition connaît des devoirs quotidiens : celui qui a reçu le cordon sacré (upanayana) doit accomplir trois fois par jour le <b>Sandhyāvandana</b> avec la Gāyatrī – le matin, à midi et le soir. Beaucoup de familles font une pūjā quotidienne devant l’autel domestique.",
   "L’essentiel, c’est l’attitude. Dans la Bhagavad-Gītā (9.26), le Seigneur dit : celui qui lui offre avec dévotion une feuille, une fleur, un fruit ou de l’eau – ce don, il l’accepte.",
   "La prière est un chemin parmi d’autres : la tradition connaît aussi le chemin de l’action désintéressée (karma), de la dévotion (bhakti), de la méditation (yoga) et de la connaissance (jñāna)."]],
  ["À quoi un śivaïte peut-il se tenir ?", [
   "Le Śaiva Siddhānta décrit quatre étapes (pāda) : <b>Caryā</b> – bonne conduite et service, par exemple au temple ; <b>Kriyā</b> – culte ordonné (pūjā) ; <b>Yoga</b> – pratique intérieure et méditation ; <b>Jñāna</b> – la connaissance qui mène à la libération.",
   "Ses fondements sont les Veda, les Śaiva-Āgama et les Tirumurai. Meykaṇṭār (XIIIe siècle) fut le premier à exposer la doctrine de façon systématique.",
   "Un début simple que beaucoup de śivaïtes pratiquent chaque jour : le mantra de cinq syllabes <b>namaḥ śivāya</b> (Pañcākṣara). Il vient du Śrī Rudram, 8e anuvāka (Taittirīya-Saṃhitā 4.5.8.1) – vous le trouvez ici, dans Nandi."]],
  ["Pourquoi y a-t-il des prêtres brahmanes – et pourquoi la fonction reste-t-elle dans la famille ?", [
   "Les rites védiques, comme les sacrements de la vie (saṃskāra), sont traditionnellement accomplis par des brahmanes. Dans les temples de Śiva qui suivent les Āgama, comme au Tamil Nadu et au Sri Lanka, les prêtres sont traditionnellement des <b>Ādiśaiva</b> (Śivācāriyār, appelés aussi Kurukkaḷ). Selon les Āgama, eux seuls peuvent célébrer le culte public du temple pour les autres (parārtha-pūjā). Tout śivaïte initié peut vénérer Śiva pour lui-même (ātmārtha-pūjā).",
   "<b>Pourquoi dans la famille ?</b> Les Ādiśaiva font remonter leurs familles à cinq sages initiés par les cinq visages de Śiva. Selon un Āgama, dans ces familles le père lui-même est le guru initiateur (dīkṣā-guru). S’y ajoute la pratique : le sanskrit, les mantras, les rituels et les règles du temple s’apprennent pendant de longues années dès l’enfance. Pour la tradition, cela garantit une transmission exacte.",
   "<b>Est-ce juste ?</b> La question reste débattue. En 2002, la Cour suprême de l’Inde a jugé que rien ne justifie d’exiger que seules des personnes d’une caste donnée accomplissent les rites du temple. En 2015, elle a décidé que les prêtres doivent être nommés selon les Āgama – mais seulement dans la mesure où cela est conforme à la Constitution. Depuis 2021, le Tamil Nadu nomme aussi des prêtres formés par l’État issus de toutes les castes, ce qui reste contesté en justice. Beaucoup de temples de village et de temples d’Ammaṉ ont toujours eu des prêtres d’autres communautés.",
   "Au sein même du śivaïsme, les deux voix existent : la fidélité à l’ordre des Āgama – et la bhakti, pour laquelle compte la dévotion. Le Tirukkuṟaḷ (972) dit : par la naissance, tous sont égaux ; ce sont leurs actes qui distinguent leur valeur. Et parmi les 63 Nāyaṉmār, il y a des saints de nombreuses communautés, comme le chasseur Kaṇṇappar ou Nandaṉār. Comment peser tout cela, c’est à la communauté, au maître et à la conscience de chacun d’en décider – Nandi ne porte pas de jugement ici."]],
  ["Peut-on se convertir au Hindu Dharma ou au śivaïsme ?", [
   "Longtemps, on a considéré qu’on est hindou par la naissance. Aujourd’hui encore, il n’existe pas un rite de conversion unique reconnu par tous, et la plupart des traditions ne cherchent pas activement de nouveaux membres.",
   "Pourtant : <b>oui, c’est possible.</b> En 1970, la Cour suprême de l’Inde a jugé qu’on peut être hindou par la naissance ou par conversion. Une simple déclaration ne suffit pas, mais aucune cérémonie formelle de purification n’est nécessaire non plus – ce qui compte, c’est une intention sincère, clairement exprimée dans la conduite.",
   "Beaucoup de communautés ont malgré tout un rite d’entrée : l’Arya Samaj pratique la śuddhi (« purification ») depuis le XIXe siècle, et des communautés vishnouites comme ISKCON donnent l’initiation. Dans le śivaïsme, la Himalayan Academy (Śaiva Siddhānta Church, dans la lignée de Yogaswami de Jaffna) décrit six étapes d’une « conversion éthique » : rejoindre une communauté hindoue, comparer honnêtement l’ancienne et la nouvelle foi, rompre les anciens liens religieux, adopter légalement un nom hindou, recevoir le sacrement du nom (nāmakaraṇa-saṃskāra) au temple et l’annoncer publiquement. Selon elle, seules certaines lignées smārta n’acceptent pas de convertis.",
   "La véritable entrée sur la voie śivaïte est la <b>dīkṣā</b>, l’initiation par un guru : la samaya-dīkṣā relie à une lignée et donne le mantra de la pratique quotidienne, comme le Pañcākṣara. Qui souhaite se convertir trouvera de préférence une communauté de temple et un maître, y apprendra la pratique et s’informera sur l’attribution du nom et l’initiation – les exigences varient selon le temple et le maître."]],
 ]},
"es": {
 "h": "Hindu Dharma – preguntas frecuentes",
 "lede": "Ningún libro sagrado único, ninguna oración obligatoria: ¿significa eso que todo está permitido? Respuestas breves con fuentes, para seguir pensando.",
 "src": "Fuentes",
 "q": [
  ["¿Por qué los hindúes no tienen un solo libro como la Biblia o el Corán?", [
   "El Hindu Dharma no tiene fundador, ni una revelación única a un profeta, ni una autoridad doctrinal central. Creció durante milenios a partir de muchas tradiciones. En lugar de un libro hay toda una biblioteca.",
   "La <b>Śruti</b> («lo oído») son los cuatro Vedas: Ṛgveda, Yajurveda, Sāmaveda y Atharvaveda. Cada Veda tiene varias capas: la Saṃhitā (himnos y mantras), los Brāhmaṇas (explicaciones del ritual), los Āraṇyakas y las Upaniṣads (filosofía). Según la visión tradicional, la Śruti no fue compuesta por seres humanos (apauruṣeya), sino «oída» por los Ṛṣis. Se considera la autoridad suprema y se transmitió oralmente durante milenios, con técnicas de recitación que aseguran cada sílaba y cada tono. En 2003 la UNESCO reconoció esta tradición como patrimonio cultural inmaterial de la humanidad.",
   "La <b>Smṛti</b> («lo recordado») son obras atribuidas a un autor y transmitidas sobre todo por escrito: los seis Vedāṅgas (ciencias auxiliares como la fonética, la gramática y la métrica), las epopeyas Mahābhārata (con la Bhagavad-Gītā) y Rāmāyaṇa, los Purāṇas –para los śaivas, por ejemplo, el Śiva-Purāṇa– y los Dharmaśāstras como la Manusmṛti. La Smṛti explica la Śruti y la aplica a la vida. Vale en la medida en que no contradiga la Śruti; en caso de conflicto, prevalece la Śruti.",
   "A ello se suman las escrituras de cada tradición. Para los śaivas son sobre todo los 28 Śaiva-Āgamas: regulan la construcción de templos, el culto y las fiestas, y enseñan meditación y filosofía. El Śaiva Siddhānta los sitúa junto a los Vedas: según el Tirumantiram de Tirumūlar, Veda y Āgama son ambos palabra de Śiva. El Śaiva Siddhānta tamil añade los doce Tirumurai con los himnos de los Nāyaṉmār.",
   "¿Y los textos de Nandi? La mayoría del grupo Veda procede de la Śruti, como el Śrī Rudram, de la Taittirīya-Saṃhitā del Kṛṣṇa-Yajurveda (4.5 y 4.7). Algunos son añadidos posteriores que hoy forman parte fija de la recitación védica: el Śrī Sūktam está en los Khilas, los apéndices del Ṛgveda, y los especialistas datan la Gaṇapati-Upaniṣad en el siglo XVI o XVII. La Tiruppugazh de Aruṇagirinātar (siglos XIV/XV) es una colección de cantos devocionales tamiles a Murugan.",
   "En 1966 el Tribunal Supremo de la India constató que la religión hindú no reivindica un único profeta, no adora a un solo Dios y no sigue un único dogma ni un único conjunto de ritos."]],
  ["¿Significa eso que no hay leyes?", [
   "Sí las hay, pero no se llaman «ley de Dios en un libro», sino <b>Dharma</b>: lo que sostiene y ordena la vida – deber, derecho, moral y recta manera de vivir.",
   "Los textos jurídicos clásicos nombran cuatro fuentes por las que se conoce el dharma (Manusmṛti 2.12): el Veda, la Smṛti, el ejemplo de las personas buenas (sadācāra) y lo que es correcto para la propia conciencia purificada. El Veda tiene prioridad.",
   "Como dharma para todos, el mismo texto nombra (10.63): la no violencia (ahiṃsā), la veracidad (satya), no robar (asteya), la pureza (śauca) y el dominio de los sentidos. Los cinco Yamas del Yoga-Sūtra (2.30) son muy parecidos.",
   "Con sinceridad: algunas reglas de los antiguos códigos, por ejemplo sobre las castas o la posición de la mujer, hoy muchos hindúes las ven como propias de su época. Y, por supuesto, los hindúes están sujetos a las leyes de su país."]],
  ["Entonces, ¿puedo vivir como quiera?", [
   "En el <b>camino</b>, el Hindu Dharma deja mucha libertad: qué forma de lo Divino venerar, qué práctica, qué maestro. No en las <b>consecuencias</b>: según la doctrina del karma, toda acción tiene consecuencias, en esta vida o en una posterior.",
   "La vida debe mantener en equilibrio cuatro metas (puruṣārtha): <b>Dharma</b> (la acción recta), <b>Artha</b> (la prosperidad), <b>Kāma</b> (la alegría, el amor) y <b>Mokṣa</b> (la liberación). La riqueza y el placer no están prohibidos, pero dentro del dharma. Si entran en conflicto, el dharma va primero. El mokṣa se considera la meta suprema."]],
  ["Entonces, ¿puedo hacer cualquier cosa?", [
   "No. Aquí libertad significa responsabilidad. La medida son las virtudes citadas, sobre todo la <b>Ahiṃsā</b>: no dañar a ningún ser, ni de pensamiento, ni de palabra, ni de obra.",
   "A ello se suma el propio dharma (<b>svadharma</b>): los deberes que se derivan de la propia situación – como hijo o hija, madre o padre, estudiante, en el trabajo. La Bhagavad-Gītā enseña a cumplir el deber sin apegarse al fruto de la acción.",
   "Para los hindúes tamiles, el <b>Tirukkuṟaḷ</b> de Tiruvaḷḷuvar sigue siendo una guía muy citada para vivir rectamente."]],
  ["¿Tiene que rezar un hindú?", [
   "No existe una oración obligatoria igual para todos los hindúes, por ejemplo a horas fijas o como culto semanal obligatorio. Pero la tradición conoce deberes diarios: quien ha recibido el cordón sagrado (upanayana) debe realizar tres veces al día el <b>Sandhyāvandana</b> con la Gāyatrī: por la mañana, al mediodía y por la tarde. Muchas familias hacen una pūjā diaria ante el altar de casa.",
   "Lo decisivo es la actitud. En la Bhagavad-Gītā (9.26) el Señor dice: quien le ofrece con devoción una hoja, una flor, una fruta o agua, ese don lo acepta.",
   "La oración es un camino entre varios: la tradición conoce también el camino de la acción desinteresada (karma), de la devoción (bhakti), de la meditación (yoga) y del conocimiento (jñāna)."]],
  ["¿A qué puede atenerse un śaiva?", [
   "El Śaiva Siddhānta describe cuatro etapas (pāda): <b>Caryā</b> – buena conducta y servicio, por ejemplo en el templo; <b>Kriyā</b> – culto ordenado (pūjā); <b>Yoga</b> – práctica interior y meditación; <b>Jñāna</b> – el conocimiento que conduce a la liberación.",
   "Su base son los Vedas, los Śaiva-Āgamas y los Tirumurai. Meykaṇṭār (siglo XIII) fue el primero en exponer la doctrina de forma sistemática.",
   "Un comienzo sencillo que muchos śaivas practican a diario: el mantra de cinco sílabas <b>namaḥ śivāya</b> (Pañcākṣara). Procede del Śrī Rudram, 8.º anuvāka (Taittirīya-Saṃhitā 4.5.8.1); lo encuentras aquí, en Nandi."]],
  ["¿Por qué hay sacerdotes brahmanes y por qué el cargo se queda en la familia?", [
   "Los ritos védicos, como los sacramentos de la vida (saṃskāra), los realizan tradicionalmente brahmanes. En los templos de Śiva que siguen los Āgamas, como en Tamil Nadu y Sri Lanka, los sacerdotes son tradicionalmente <b>Ādiśaivas</b> (Śivācāriyār, también llamados Kurukkaḷ). Según los Āgamas, solo ellos pueden celebrar el culto público del templo en nombre de otros (parārtha-pūjā). Todo śaiva iniciado puede adorar a Śiva para sí mismo (ātmārtha-pūjā).",
   "<b>¿Por qué en la familia?</b> Los Ādiśaivas remontan sus familias a cinco sabios iniciados por los cinco rostros de Śiva. Según un Āgama, en estas familias el propio padre es el guru iniciador (dīkṣā-guru). A ello se suma la práctica: el sánscrito, los mantras, los rituales y las normas del templo se aprenden durante muchos años desde la infancia. Para la tradición, esto asegura una transmisión exacta.",
   "<b>¿Es correcto?</b> Se sigue debatiendo. En 2002 el Tribunal Supremo de la India sostuvo que no hay justificación para exigir que solo personas de una casta determinada realicen los ritos del templo. En 2015 decidió que los sacerdotes deben nombrarse según los Āgamas, pero solo en la medida en que esto sea conforme a la Constitución. Desde 2021 Tamil Nadu nombra también a sacerdotes formados por el Estado de todas las castas, algo que sigue en disputa ante los tribunales. Muchos templos de aldea y de Ammaṉ siempre han tenido sacerdotes de otras comunidades.",
   "Dentro del propio śivaísmo existen ambas voces: la fidelidad al orden de los Āgamas y la bhakti, para la que cuenta la devoción. El Tirukkuṟaḷ (972) dice: por nacimiento todos son iguales; son sus actos los que distinguen su valor. Y entre los 63 Nāyaṉmār hay santos de muchas comunidades, como el cazador Kaṇṇappar o Nandaṉār. Cómo sopesarlo lo deciden la comunidad, el maestro y la propia conciencia; Nandi no emite aquí ningún juicio."]],
  ["¿Se puede uno convertir al Hindu Dharma o al śivaísmo?", [
   "Durante mucho tiempo se pensó que se es hindú por nacimiento. Aún hoy no existe un único rito de conversión reconocido por todos, y la mayoría de las tradiciones no buscan activamente nuevos miembros.",
   "Aun así: <b>sí, se puede.</b> En 1970 el Tribunal Supremo de la India sostuvo que se puede ser hindú por nacimiento o por conversión. Una mera declaración no basta, pero tampoco hace falta una ceremonia formal de purificación: lo decisivo es una intención sincera, expresada claramente en la conducta.",
   "Muchas comunidades tienen, sin embargo, un rito de entrada: el Arya Samaj practica la śuddhi («purificación») desde el siglo XIX, y comunidades vaiṣṇavas como ISKCON dan la iniciación. En el śivaísmo, la Himalayan Academy (Śaiva Siddhānta Church, en el linaje de Yogaswami de Jaffna) describe seis pasos de una «conversión ética»: unirse a una comunidad hindú, comparar con honestidad la fe anterior y la nueva, desligarse de los vínculos religiosos anteriores, adoptar legalmente un nombre hindú, recibir el sacramento del nombre (nāmakaraṇa-saṃskāra) en un templo y anunciarlo públicamente. Según su exposición, solo ciertos linajes smārta no aceptan conversos.",
   "La verdadera entrada en el camino śaiva es la <b>dīkṣā</b>, la iniciación por un guru: la samaya-dīkṣā une a un linaje y da el mantra para la práctica diaria, como el Pañcākṣara. Quien quiera convertirse hará bien en buscar una comunidad de templo y un maestro, aprender allí la práctica y preguntar por la imposición del nombre y la iniciación; los requisitos varían según el templo y el maestro."]],
 ]},
"ta": {
 "h": "இந்து தர்மம் – அடிக்கடி கேட்கப்படுபவை",
 "lede": "ஒரே புனித நூல் இல்லை, கட்டாயத் தொழுகை இல்லை – அப்படியென்றால் எதுவும் செய்யலாமா? சான்றுகளுடன் சுருக்கமான பதில்கள்.",
 "src": "சான்றுகள்",
 "q": [
  ["பைபிள், குர்ஆன் போல இந்துக்களுக்கு ஒரே நூல் ஏன் இல்லை?", [
   "இந்து தர்மத்துக்கு ஒரு நிறுவனர் இல்லை; ஒரு இறைத்தூதருக்கு வந்த ஒரே வெளிப்பாடு இல்லை; மையக் கோட்பாட்டு அதிகார அமைப்பும் இல்லை. பல மரபுகளிலிருந்து ஆயிரக்கணக்கான ஆண்டுகளாக வளர்ந்தது. அதனால் ஒரே நூல் அல்ல, ஒரு முழு நூலகமே உள்ளது.",
   "<b>ஶ்ருதி</b> („கேட்கப்பட்டது“) என்பது நான்கு வேதங்கள்: ரிக், யஜுர், சாம, அதர்வண வேதங்கள். ஒவ்வொரு வேதத்திலும் பல அடுக்குகள் உள்ளன: சம்ஹிதை (துதிகளும் மந்திரங்களும்), பிராமணங்கள் (வேள்வி விளக்கங்கள்), ஆரண்யகங்கள், உபநிடதங்கள் (தத்துவம்). மரபுக் கருத்தின்படி ஶ்ருதி மனிதரால் இயற்றப்பட்டதல்ல (அபௌருஷேயம்); ரிஷிகள் அதைக் „கேட்டனர்“. அது மிக உயர்ந்த அதிகாரமாகக் கருதப்படுகிறது; ஒவ்வொரு அசையையும் ஒவ்வொரு ஸ்வரத்தையும் காக்கும் ஓதல் முறைகளுடன் ஆயிரக்கணக்கான ஆண்டுகள் வாய்மொழியாகக் கடத்தப்பட்டது. யுனெஸ்கோ 2003-இல் இந்த மரபை மனிதகுலத்தின் அருவப் பண்பாட்டு மரபாக ஏற்றது.",
   "<b>ஸ்ம்ருதி</b> („நினைவில் கொள்ளப்பட்டது“) என்பது ஒரு ஆசிரியருக்கு உரியதாகக் கருதப்பட்டு, பெரும்பாலும் எழுத்தில் கடத்தப்பட்ட நூல்கள்: ஆறு வேதாங்கங்கள் (ஒலியியல், இலக்கணம், யாப்பு போன்ற துணை அறிவியல்கள்), மகாபாரதம் (பகவத்கீதையுடன்), இராமாயணம் ஆகிய இதிகாசங்கள், புராணங்கள் – சைவர்களுக்கு உதாரணமாகச் சிவபுராணம் – மனுஸ்ம்ருதி போன்ற தர்மசாஸ்திரங்கள். ஸ்ம்ருதி ஶ்ருதியை விளக்கி வாழ்க்கைக்குப் பொருத்துகிறது. ஶ்ருதிக்கு முரண்படாத அளவில் அது செல்லும்; முரண்பட்டால் ஶ்ருதியே முதன்மை.",
   "இவற்றுடன் ஒவ்வொரு மரபின் நூல்களும் உண்டு. சைவர்களுக்கு முதன்மையானவை 28 சைவ ஆகமங்கள்: கோயில் அமைப்பு, வழிபாடு, திருவிழாக்களை வரையறுத்து, தியானமும் தத்துவமும் கற்பிக்கின்றன. சைவ சித்தாந்தம் அவற்றை வேதங்களுக்கு இணையாக வைக்கிறது – திருமூலரின் திருமந்திரத்தின்படி வேதமும் ஆகமமும் இரண்டும் சிவன் அருளிய சொற்கள். தமிழ்ச் சைவ சித்தாந்தத்தில் நாயன்மார் பாடல்கள் அடங்கிய பன்னிரு திருமுறைகளும் சேரும்.",
   "நந்தியில் உள்ள நூல்கள்? வேதப் பிரிவில் உள்ளவற்றில் பெரும்பாலானவை ஶ்ருதியிலிருந்து வந்தவை; உதாரணமாக ஸ்ரீ ருத்ரம் கிருஷ்ண யஜுர் வேதத்தின் தைத்திரீய சம்ஹிதையிலிருந்து (4.5, 4.7). சில பிற்காலச் சேர்க்கைகள், இன்று வேத பாராயணத்தின் நிலையான பகுதியாக உள்ளன: ஸ்ரீ ஸூக்தம் ரிக்வேதத்தின் பின்னிணைப்புகளான கிலங்களில் உள்ளது; கணபதி உபநிடதத்தை அறிஞர்கள் 16 அல்லது 17-ஆம் நூற்றாண்டைச் சேர்ந்ததாகக் கணிக்கின்றனர். அருணகிரிநாதரின் திருப்புகழ் (14/15-ஆம் நூற்றாண்டு) முருகன் மீதான தமிழ்ப் பக்திப் பாடல்கள்.",
   "1966-இல் இந்திய உச்ச நீதிமன்றம் குறிப்பிட்டது: இந்து மதம் ஒரே இறைத்தூதரை உரிமை கோருவதில்லை, ஒரே கடவுளை மட்டும் வழிபடுவதில்லை, ஒரே கோட்பாட்டையோ ஒரே வகைச் சடங்குகளையோ பின்பற்றுவதில்லை."]],
  ["அப்படியென்றால் சட்டங்களே இல்லையா?", [
   "உண்டு. ஆனால் அவை „ஒரு நூலில் உள்ள கடவுளின் சட்டம்“ என்று அழைக்கப்படுவதில்லை; <b>தர்மம்</b> என்று அழைக்கப்படுகின்றன – வாழ்க்கையைத் தாங்கி ஒழுங்குபடுத்துவது: கடமை, நீதி, அறம், நேர்மையான வாழ்வு.",
   "பழைய சட்ட நூல்கள் தர்மத்தை அறியும் நான்கு மூலங்களைக் கூறுகின்றன (மனுஸ்ம்ருதி 2.12): வேதம், ஸ்ம்ருதி, நல்லோரின் ஒழுக்கம் (ஸதாசாரம்), தூய்மையான தன் மனசாட்சிக்கு ஏற்றது. இவற்றில் வேதமே முதன்மை.",
   "எல்லோருக்கும் பொதுவான தர்மமாக அதே நூல் கூறுகிறது (10.63): அஹிம்ஸை (கொல்லாமை, தீங்கு செய்யாமை), ஸத்யம் (வாய்மை), அஸ்தேயம் (திருடாமை), சௌசம் (தூய்மை), புலனடக்கம். யோக சூத்திரத்தின் ஐந்து யமங்களும் (2.30) இதைப் போன்றவையே.",
   "நேர்மையாகச் சொன்னால்: பழைய சட்ட நூல்களின் சில விதிகள், எடுத்துக்காட்டாக சாதி அல்லது பெண்களின் நிலை பற்றியவை, அவை தோன்றிய காலத்துக்கு உரியவை என்று இன்று பல இந்துக்கள் கருதுகின்றனர். இந்துக்கள் தங்கள் நாட்டின் சட்டங்களுக்கும் கட்டுப்பட்டவர்கள் என்பது சொல்லாமலே விளங்கும்."]],
  ["அப்படியென்றால் விரும்பியபடி வாழலாமா?", [
   "<b>வழியைப்</b> பொறுத்தவரை இந்து தர்மம் பெரும் சுதந்திரம் தருகிறது: இறைவனின் எந்த வடிவத்தை வழிபடுவது, எந்தப் பயிற்சி, எந்த குரு. <b>விளைவுகளைப்</b> பொறுத்தவரை அல்ல: கர்மக் கோட்பாட்டின்படி ஒவ்வொரு செயலுக்கும் விளைவு உண்டு – இந்தப் பிறவியிலோ பின்வரும் பிறவியிலோ.",
   "வாழ்க்கை நான்கு உறுதிப்பொருள்களைச் (புருஷார்த்தம்) சமநிலையில் கொள்ள வேண்டும்: <b>அறம்</b> (தர்மம்), <b>பொருள்</b> (அர்த்தம்), <b>இன்பம்</b> (காமம்), <b>வீடு</b> (மோக்ஷம்). செல்வமும் இன்பமும் தடை செய்யப்படவில்லை – ஆனால் அறத்தின் வரம்புக்குள். முரண்பட்டால் அறமே முதன்மை. வீடுபேறே மிக உயர்ந்த இலக்காகக் கருதப்படுகிறது."]],
  ["அப்படியென்றால் எதையும் செய்யலாமா?", [
   "இல்லை. இங்கே சுதந்திரம் என்றால் பொறுப்பு. அளவுகோல் மேலே சொன்ன நற்பண்புகள் – முதன்மையாக <b>அஹிம்ஸை</b>: எண்ணத்தாலும் சொல்லாலும் செயலாலும் எந்த உயிருக்கும் தீங்கு செய்யாமை.",
   "இதனுடன் தன் கடமையும் (<b>ஸ்வதர்மம்</b>) உண்டு: தன் வாழ்க்கை நிலையிலிருந்து வரும் கடமைகள் – பிள்ளையாக, தாயாக அல்லது தந்தையாக, மாணவராக, தொழிலில். பயனில் பற்று வைக்காமல் கடமையைச் செய்ய வேண்டும் என்று பகவத்கீதை கற்பிக்கிறது.",
   "தமிழ் இந்துக்களுக்குத் திருவள்ளுவரின் <b>திருக்குறள்</b> இன்றும் நல்வாழ்வுக்கான வழிகாட்டியாக அடிக்கடி மேற்கோள் காட்டப்படுகிறது."]],
  ["இந்து கட்டாயம் தொழ வேண்டுமா?", [
   "எல்லா இந்துக்களுக்கும் ஒரே மாதிரியான கட்டாயத் தொழுகை – குறிப்பிட்ட நேரங்களில் அல்லது வாரந்தோறும் கட்டாய வழிபாடாக – இல்லை. ஆனால் மரபில் தினசரிக் கடமைகள் உண்டு: பூணூல் (உபநயனம்) பெற்றவர் நாள்தோறும் மூன்று முறை – காலை, நண்பகல், மாலை – காயத்ரியுடன் <b>ஸந்த்யாவந்தனம்</b> செய்ய வேண்டும். பல குடும்பங்கள் வீட்டுப் பூஜையறையில் நாள்தோறும் பூஜை செய்கின்றன.",
   "முக்கியமானது மனப்பான்மை. பகவத்கீதையில் (9.26) இறைவன் கூறுகிறார்: பக்தியுடன் ஓர் இலை, ஒரு மலர், ஒரு கனி அல்லது நீர் படைப்பவரின் காணிக்கையை நான் ஏற்கிறேன்.",
   "தொழுகை பல வழிகளில் ஒன்று மட்டுமே: பற்றற்ற செயல் (கர்மம்), பக்தி, தியானம் (யோகம்), ஞானம் ஆகிய வழிகளையும் மரபு அறிந்துள்ளது."]],
  ["ஒரு சைவர் எதைப் பற்றிக்கொள்ளலாம்?", [
   "சைவ சித்தாந்தம் நான்கு படிகளை (பாதம்) கூறுகிறது: <b>சரியை</b> – நல்லொழுக்கமும் தொண்டும், எடுத்துக்காட்டாகக் கோயிலில்; <b>கிரியை</b> – முறையான வழிபாடு (பூஜை); <b>யோகம்</b> – அகப் பயிற்சியும் தியானமும்; <b>ஞானம்</b> – வீடுபேற்றுக்கு இட்டுச் செல்லும் அறிவு.",
   "இதன் அடிப்படை வேதங்கள், சைவ ஆகமங்கள், திருமுறைகள். மெய்கண்டார் (13-ஆம் நூற்றாண்டு) இந்தக் கோட்பாட்டை முதன்முதலில் முறைப்படுத்தி விளக்கினார்.",
   "பல சைவர்கள் நாள்தோறும் செய்யும் எளிய தொடக்கம்: ஐந்தெழுத்து மந்திரம் <b>நமச்சிவாய</b> (பஞ்சாக்ஷரம்). இது ஸ்ரீ ருத்ரத்தின் 8-ஆம் அனுவாகத்திலிருந்து வருகிறது (தைத்திரீய ஸம்ஹிதை 4.5.8.1) – நந்தியில் இங்கேயே காணலாம்."]],
  ["பிராமண அர்ச்சகர்கள் ஏன்? அந்தப் பணி ஏன் குடும்பத்திலேயே தொடர்கிறது?", [
   "வைதிகச் சடங்குகள், எடுத்துக்காட்டாக வாழ்க்கைச் சம்ஸ்காரங்கள், மரபுப்படி பிராமணர்களால் நடத்தப்படுகின்றன. ஆகமப்படி அமைந்த சிவாலயங்களில் – தமிழ்நாட்டிலும் இலங்கையிலும் போல – அர்ச்சகர்கள் மரபுப்படி <b>ஆதிசைவர்கள்</b> (சிவாசாரியார், குருக்கள் என்றும் அழைக்கப்படுவர்). ஆகமங்களின்படி பிறருக்காகச் செய்யும் பொது ஆலய வழிபாட்டை (பரார்த்த பூஜை) அவர்களே செய்யலாம். தீட்சை பெற்ற ஒவ்வொரு சைவரும் தனக்காகச் சிவனை வழிபடலாம் (ஆத்மார்த்த பூஜை).",
   "<b>ஏன் குடும்பத்தில்?</b> சிவனின் ஐந்து முகங்களால் தீட்சை பெற்ற ஐந்து முனிவர்களிடமிருந்து தங்கள் குடும்பங்கள் வந்தவை என்று ஆதிசைவர்கள் கருதுகின்றனர். ஓர் ஆகமத்தின்படி இந்தக் குடும்பங்களில் தந்தையே தீட்சை தரும் குரு. அதோடு பயிற்சியும் உண்டு: சம்ஸ்கிருதம், மந்திரங்கள், சடங்குகள், ஆலய விதிகள் ஆகியவற்றைச் சிறுவயது முதல் பல ஆண்டுகள் கற்கின்றனர். மரபின் பார்வையில் இது துல்லியமான கையளிப்பை உறுதி செய்கிறது.",
   "<b>இது சரியா?</b> இன்றும் இது விவாதத்துக்குரியது. ஒரு குறிப்பிட்ட சாதியினர் மட்டுமே ஆலயச் சடங்குகளைச் செய்ய வேண்டும் என்று வலியுறுத்துவதற்கு நியாயம் இல்லை என்று இந்திய உச்ச நீதிமன்றம் 2002-இல் கூறியது. 2015-இல், அர்ச்சகர்கள் ஆகமப்படி நியமிக்கப்பட வேண்டும் – ஆனால் அது அரசியலமைப்புக்கு இணங்கும் அளவில் மட்டுமே – என்று தீர்ப்பளித்தது. 2021 முதல் தமிழ்நாடு அரசு பயிற்சி பெற்ற அனைத்துச் சாதியினரையும் அர்ச்சகர்களாக நியமிக்கிறது; இது இன்னும் நீதிமன்றத்தில் சர்ச்சையில் உள்ளது. பல கிராம மற்றும் அம்மன் கோயில்களில் எப்போதும் பிற சமூகத்தினர் பூசாரிகளாக இருந்துள்ளனர்.",
   "சைவத்துக்குள்ளேயே இரு குரல்களும் உண்டு: ஆகம நெறிக்கு உண்மையாக இருத்தல் – பக்தியே முக்கியம் என்னும் பக்தி நெறி. திருக்குறள் (972) கூறுகிறது: பிறப்பொக்கும் எல்லா உயிர்க்கும் – சிறப்பை வேறுபடுத்துவது செய்தொழில். அறுபத்து மூன்று நாயன்மாரிலும் பல சமூகத்தைச் சேர்ந்த அடியார்கள் உள்ளனர், எடுத்துக்காட்டாக வேடரான கண்ணப்பர், நந்தனார். இதை எப்படி எடைபோடுவது என்பதைச் சமூகமும் குருவும் தன் மனசாட்சியும் தீர்மானிக்கட்டும் – நந்தி இங்கே தீர்ப்பு வழங்குவதில்லை."]],
  ["இந்து தர்மத்துக்கோ சைவத்துக்கோ மாறலாமா?", [
   "பிறப்பால் மட்டுமே இந்து என்ற கருத்து நீண்ட காலம் நிலவியது. இன்றுவரை எல்லோராலும் ஏற்கப்பட்ட ஒரே மதமாற்றச் சடங்கு இல்லை; பெரும்பாலான மரபுகள் புதியவர்களைத் தேடிச் சேர்ப்பதில்லை.",
   "இருந்தாலும்: <b>ஆம், மாறலாம்.</b> ஒருவர் பிறப்பாலோ மதமாற்றத்தாலோ இந்துவாகலாம் என்று இந்திய உச்ச நீதிமன்றம் 1970-இல் கூறியது. வெறும் அறிவிப்பு போதாது; ஆனால் முறையான தூய்மைச் சடங்கும் தேவையில்லை – வாழ்க்கையில் தெளிவாக வெளிப்படும் உண்மையான எண்ணமே முக்கியம்.",
   "இருந்தாலும் பல சமூகங்களில் சேர்க்கைச் சடங்கு உண்டு: ஆரிய சமாஜம் 19-ஆம் நூற்றாண்டு முதல் „சுத்தி“ (தூய்மைப்படுத்தல்) செய்கிறது; இஸ்கான் போன்ற வைணவ சமூகங்கள் தீட்சை தருகின்றன. சைவத்தில், யாழ்ப்பாணத்து யோகசுவாமிகளின் மரபில் வந்த ஹிமாலயன் அகாடமி (சைவ சித்தாந்த சபை) „நெறியான மதமாற்றத்துக்கு“ ஆறு படிகளைக் கூறுகிறது: ஓர் இந்து சமூகத்தில் சேர்தல், பழைய நம்பிக்கையையும் புதியதையும் நேர்மையாக ஒப்பிடுதல், முந்தைய மதத் தொடர்புகளிலிருந்து விலகுதல், இந்துப் பெயரைச் சட்டப்படி ஏற்றல், கோயிலில் நாமகரண சம்ஸ்காரம் (பெயர் சூட்டல்) பெறுதல், அதைப் பொதுவில் அறிவித்தல். அவர்கள் கூற்றுப்படி சில ஸ்மார்த்த மரபுகள் மட்டுமே மதம் மாறியவர்களை ஏற்பதில்லை.",
   "சைவ நெறியில் உண்மையான நுழைவு குருவிடமிருந்து பெறும் <b>தீட்சை</b>: சமய தீட்சை ஒரு குரு மரபுடன் இணைத்து, பஞ்சாக்ஷரம் போன்ற நாள்தோறும் ஜபிக்கும் மந்திரத்தைத் தருகிறது. மாற விரும்புபவர் ஒரு கோயில் சமூகத்தையும் குருவையும் நாடி, அங்கே வழிபாட்டு முறையைக் கற்று, பெயர் சூட்டல், தீட்சை பற்றிக் கேட்பது சிறந்தது – கோயிலுக்குக் கோயில், குருவுக்குக் குரு நிபந்தனைகள் மாறுபடும்."]],
 ]},
}

# Übersicht Śruti/Smṛti als Baum in der ersten Frage (nach dem Absatz über die Traditionen)
TREE = {
 "de": {
  "tree": [
   [
    "Śruti",
    "śruti",
    "„das Gehörte“: von den Ṛṣis empfangen, höchste Autorität",
    0
   ],
   [
    "Veden",
    "veda",
    "vier Sammlungen",
    1
   ],
   [
    "Ṛgveda",
    "ṛgveda",
    "Hymnen",
    2
   ],
   [
    "Yajurveda",
    "yajurveda",
    "Opferformeln",
    2
   ],
   [
    "Sāmaveda",
    "sāmaveda",
    "Gesänge",
    2
   ],
   [
    "Atharvaveda",
    "atharvaveda",
    "Sprüche, Rituale des Alltags",
    2
   ],
   [
    "Schichten jedes Veda",
    "",
    "jeder Veda hat vier Teile",
    1
   ],
   [
    "Saṃhitā",
    "saṃhitā",
    "Hymnen und Mantras",
    2
   ],
   [
    "Brāhmaṇas",
    "brāhmaṇa",
    "Erklärungen zum Ritual",
    2
   ],
   [
    "Āraṇyakas",
    "āraṇyaka",
    "Deutung des Rituals",
    2
   ],
   [
    "Upaniṣaden",
    "upaniṣad",
    "Ātman und Brahman",
    2
   ],
   [
    "Smṛti",
    "smṛti",
    "„das Erinnerte“: einem Verfasser zugeschrieben, gilt im Einklang mit der Śruti",
    0
   ],
   [
    "Vedāṅgas",
    "vedāṅga",
    "sechs Hilfswissenschaften",
    1
   ],
   [
    "Mahābhārata",
    "mahābhārata",
    "das grosse Epos",
    1
   ],
   [
    "Bhagavad Gītā",
    "bhagavad gītā",
    "Kṛṣṇa und Arjuna, Teil des Mahābhārata",
    2
   ],
   [
    "Rāmāyaṇa",
    "rāmāyaṇa",
    "die Geschichte Rāmas",
    1
   ],
   [
    "Purāṇas",
    "purāṇa",
    "Erzählungen der Gottheiten, z. B. Śiva-Purāṇa",
    1
   ],
   [
    "Dharmaśāstras",
    "dharmaśāstra",
    "Pflichten und Lebensordnung, z. B. Manusmṛti",
    1
   ],
   [
    "Śaiva-Schriften",
    "śaiva",
    "eigene Schriften der Tradition",
    0
   ],
   [
    "Śaiva-Āgamas",
    "āgama",
    "28 Āgamas: Tempel, Gottesdienst, Lehre; im Śaiva Siddhānta neben den Veden",
    1
   ],
   [
    "Tirumurai",
    "tirumuṟai",
    "zwölf Bücher tamilischer Śaiva-Lieder",
    1
   ]
  ]
 },
 "en": {
  "tree": [
   [
    "Śruti",
    "śruti",
    "“what is heard”: received by the Ṛṣis, highest authority",
    0
   ],
   [
    "Vedas",
    "veda",
    "four collections",
    1
   ],
   [
    "Ṛgveda",
    "ṛgveda",
    "hymns",
    2
   ],
   [
    "Yajurveda",
    "yajurveda",
    "sacrificial formulas",
    2
   ],
   [
    "Sāmaveda",
    "sāmaveda",
    "chants",
    2
   ],
   [
    "Atharvaveda",
    "atharvaveda",
    "charms, everyday rituals",
    2
   ],
   [
    "Layers of each Veda",
    "",
    "each Veda has four parts",
    1
   ],
   [
    "Saṃhitā",
    "saṃhitā",
    "hymns and mantras",
    2
   ],
   [
    "Brāhmaṇas",
    "brāhmaṇa",
    "explanations of ritual",
    2
   ],
   [
    "Āraṇyakas",
    "āraṇyaka",
    "interpretation of ritual",
    2
   ],
   [
    "Upaniṣads",
    "upaniṣad",
    "Ātman and Brahman",
    2
   ],
   [
    "Smṛti",
    "smṛti",
    "“what is remembered”: attributed to an author, valid in harmony with Śruti",
    0
   ],
   [
    "Vedāṅgas",
    "vedāṅga",
    "six auxiliary sciences",
    1
   ],
   [
    "Mahābhārata",
    "mahābhārata",
    "the great epic",
    1
   ],
   [
    "Bhagavad Gītā",
    "bhagavad gītā",
    "Kṛṣṇa and Arjuna, part of the Mahābhārata",
    2
   ],
   [
    "Rāmāyaṇa",
    "rāmāyaṇa",
    "the story of Rāma",
    1
   ],
   [
    "Purāṇas",
    "purāṇa",
    "stories of the deities, e.g. Śiva Purāṇa",
    1
   ],
   [
    "Dharmaśāstras",
    "dharmaśāstra",
    "duties and order of life, e.g. Manusmṛti",
    1
   ],
   [
    "Śaiva scriptures",
    "śaiva",
    "the tradition’s own scriptures",
    0
   ],
   [
    "Śaiva Āgamas",
    "āgama",
    "28 Āgamas: temple, worship, doctrine; beside the Vedas in Śaiva Siddhānta",
    1
   ],
   [
    "Tirumurai",
    "tirumuṟai",
    "twelve books of Tamil Śaiva hymns",
    1
   ]
  ]
 },
 "fr": {
  "tree": [
   [
    "Śruti",
    "śruti",
    "« ce qui est entendu » : reçue par les Ṛṣi, autorité suprême",
    0
   ],
   [
    "Veda",
    "veda",
    "quatre recueils",
    1
   ],
   [
    "Ṛgveda",
    "ṛgveda",
    "hymnes",
    2
   ],
   [
    "Yajurveda",
    "yajurveda",
    "formules sacrificielles",
    2
   ],
   [
    "Sāmaveda",
    "sāmaveda",
    "chants",
    2
   ],
   [
    "Atharvaveda",
    "atharvaveda",
    "formules, rites du quotidien",
    2
   ],
   [
    "Couches de chaque Veda",
    "",
    "chaque Veda a quatre parties",
    1
   ],
   [
    "Saṃhitā",
    "saṃhitā",
    "hymnes et mantras",
    2
   ],
   [
    "Brāhmaṇa",
    "brāhmaṇa",
    "explications du rituel",
    2
   ],
   [
    "Āraṇyaka",
    "āraṇyaka",
    "interprétation du rituel",
    2
   ],
   [
    "Upaniṣad",
    "upaniṣad",
    "Ātman et Brahman",
    2
   ],
   [
    "Smṛti",
    "smṛti",
    "« ce dont on se souvient » : attribuée à un auteur, valable en accord avec la Śruti",
    0
   ],
   [
    "Vedāṅga",
    "vedāṅga",
    "six sciences auxiliaires",
    1
   ],
   [
    "Mahābhārata",
    "mahābhārata",
    "la grande épopée",
    1
   ],
   [
    "Bhagavad-Gītā",
    "bhagavad gītā",
    "Kṛṣṇa et Arjuna, partie du Mahābhārata",
    2
   ],
   [
    "Rāmāyaṇa",
    "rāmāyaṇa",
    "l’histoire de Rāma",
    1
   ],
   [
    "Purāṇa",
    "purāṇa",
    "récits des divinités, p. ex. Śiva-Purāṇa",
    1
   ],
   [
    "Dharmaśāstra",
    "dharmaśāstra",
    "devoirs et ordre de vie, p. ex. Manusmṛti",
    1
   ],
   [
    "Écritures śivaïtes",
    "śaiva",
    "écritures propres à la tradition",
    0
   ],
   [
    "Śaiva-Āgama",
    "āgama",
    "28 Āgama : temple, culte, doctrine ; à côté des Veda dans le Śaiva Siddhānta",
    1
   ],
   [
    "Tirumurai",
    "tirumuṟai",
    "douze livres d’hymnes śivaïtes tamouls",
    1
   ]
  ]
 },
 "es": {
  "tree": [
   [
    "Śruti",
    "śruti",
    "«lo oído»: recibida por los Ṛṣis, autoridad suprema",
    0
   ],
   [
    "Vedas",
    "veda",
    "cuatro colecciones",
    1
   ],
   [
    "Ṛgveda",
    "ṛgveda",
    "himnos",
    2
   ],
   [
    "Yajurveda",
    "yajurveda",
    "fórmulas del sacrificio",
    2
   ],
   [
    "Sāmaveda",
    "sāmaveda",
    "cantos",
    2
   ],
   [
    "Atharvaveda",
    "atharvaveda",
    "conjuros, ritos cotidianos",
    2
   ],
   [
    "Capas de cada Veda",
    "",
    "cada Veda tiene cuatro partes",
    1
   ],
   [
    "Saṃhitā",
    "saṃhitā",
    "himnos y mantras",
    2
   ],
   [
    "Brāhmaṇas",
    "brāhmaṇa",
    "explicaciones del ritual",
    2
   ],
   [
    "Āraṇyakas",
    "āraṇyaka",
    "interpretación del ritual",
    2
   ],
   [
    "Upaniṣads",
    "upaniṣad",
    "Ātman y Brahman",
    2
   ],
   [
    "Smṛti",
    "smṛti",
    "«lo recordado»: atribuida a un autor, válida en armonía con la Śruti",
    0
   ],
   [
    "Vedāṅgas",
    "vedāṅga",
    "seis ciencias auxiliares",
    1
   ],
   [
    "Mahābhārata",
    "mahābhārata",
    "la gran epopeya",
    1
   ],
   [
    "Bhagavad-Gītā",
    "bhagavad gītā",
    "Kṛṣṇa y Arjuna, parte del Mahābhārata",
    2
   ],
   [
    "Rāmāyaṇa",
    "rāmāyaṇa",
    "la historia de Rāma",
    1
   ],
   [
    "Purāṇas",
    "purāṇa",
    "relatos de las deidades, p. ej. Śiva-Purāṇa",
    1
   ],
   [
    "Dharmaśāstras",
    "dharmaśāstra",
    "deberes y orden de vida, p. ej. Manusmṛti",
    1
   ],
   [
    "Escrituras śaivas",
    "śaiva",
    "escrituras propias de la tradición",
    0
   ],
   [
    "Śaiva-Āgamas",
    "āgama",
    "28 Āgamas: templo, culto, doctrina; junto a los Vedas en el Śaiva Siddhānta",
    1
   ],
   [
    "Tirumurai",
    "tirumuṟai",
    "doce libros de himnos śaivas tamiles",
    1
   ]
  ]
 },
 "ta": {
  "tree": [
   [
    "ஶ்ருதி",
    "śruti",
    "„கேட்கப்பட்டது“: ரிஷிகள் பெற்றது, மிக உயர்ந்த அதிகாரம்",
    0
   ],
   [
    "வேதங்கள்",
    "veda",
    "நான்கு தொகுப்புகள்",
    1
   ],
   [
    "ரிக் வேதம்",
    "ṛgveda",
    "துதிகள்",
    2
   ],
   [
    "யஜுர் வேதம்",
    "yajurveda",
    "வேள்வி மந்திரங்கள்",
    2
   ],
   [
    "சாம வேதம்",
    "sāmaveda",
    "இசைப் பாடல்கள்",
    2
   ],
   [
    "அதர்வண வேதம்",
    "atharvaveda",
    "மந்திரங்கள், அன்றாடச் சடங்குகள்",
    2
   ],
   [
    "ஒவ்வொரு வேதத்தின் அடுக்குகள்",
    "",
    "ஒவ்வொரு வேதத்துக்கும் நான்கு பகுதிகள்",
    1
   ],
   [
    "சம்ஹிதை",
    "saṃhitā",
    "துதிகளும் மந்திரங்களும்",
    2
   ],
   [
    "பிராமணங்கள்",
    "brāhmaṇa",
    "வேள்வி விளக்கங்கள்",
    2
   ],
   [
    "ஆரண்யகங்கள்",
    "āraṇyaka",
    "வேள்வியின் உட்பொருள்",
    2
   ],
   [
    "உபநிடதங்கள்",
    "upaniṣad",
    "ஆத்மனும் பிரம்மமும்",
    2
   ],
   [
    "ஸ்ம்ருதி",
    "smṛti",
    "„நினைவில் கொள்ளப்பட்டது“: ஆசிரியருக்கு உரியது, ஶ்ருதியுடன் இசைந்தே செல்லும்",
    0
   ],
   [
    "வேதாங்கங்கள்",
    "vedāṅga",
    "ஆறு துணை அறிவியல்கள்",
    1
   ],
   [
    "மகாபாரதம்",
    "mahābhārata",
    "பெரும் இதிகாசம்",
    1
   ],
   [
    "பகவத்கீதை",
    "bhagavad gītā",
    "கிருஷ்ணனும் அர்ஜுனனும், மகாபாரதத்தின் பகுதி",
    2
   ],
   [
    "இராமாயணம்",
    "rāmāyaṇa",
    "இராமனின் வரலாறு",
    1
   ],
   [
    "புராணங்கள்",
    "purāṇa",
    "தெய்வங்களின் கதைகள், எ.கா. சிவபுராணம்",
    1
   ],
   [
    "தர்மசாஸ்திரங்கள்",
    "dharmaśāstra",
    "கடமைகளும் வாழ்க்கை நெறியும், எ.கா. மனுஸ்ம்ருதி",
    1
   ],
   [
    "சைவ நூல்கள்",
    "śaiva",
    "மரபின் சொந்த நூல்கள்",
    0
   ],
   [
    "சைவ ஆகமங்கள்",
    "āgama",
    "28 ஆகமங்கள்: கோயில், வழிபாடு, கொள்கை; சைவ சித்தாந்தத்தில் வேதங்களுக்கு இணை",
    1
   ],
   [
    "திருமுறைகள்",
    "tirumuṟai",
    "பன்னிரு சைவத் தமிழ்ப் பாடல் நூல்கள்",
    1
   ]
  ]
 }
}
for _L, _t in TREE.items():
    K[_L]["q"][0][1].insert(4, _t)
