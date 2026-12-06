"""Startseite: Block „Hindu-Dharma – oft gefragt“ in 5 Sprachen.

Regel: nur geprüfte Aussagen; jede Kernaussage hat eine Quelle in SRC.
Antworten sind Listen von Absätzen. <b>…</b> ist als einziges HTML erlaubt (wird im Template sicher umgesetzt).
"""

SRC = [
    ["https://indiankanoon.org/doc/145565/", "Supreme Court of India, Sastri Yagnapurushadji v. Muldas Bhudardas Vaishya (1966)"],
    ["https://www.britannica.com/topic/Shruti", "Britannica: Shruti"],
    ["https://www.britannica.com/topic/Smriti", "Britannica: Smriti"],
    ["https://www.wisdomlib.org/hinduism/book/manu-smriti-sanskrit/d/doc1224191.html", "Manusmṛti 2.12 (Sanskrit)"],
    ["https://de.wisdomlib.org/hinduism/book/manu-smriti-sanskrit/d/doc1226287.html", "Manusmṛti 10.63 (Sanskrit)"],
    ["https://www.wisdomlib.org/hinduism/book/yoga-sutras-with-commentaries/d/doc1216681.html", "Yoga-Sūtra 2.30"],
    ["https://en.wikipedia.org/wiki/Puru%E1%B9%A3%C4%81rtha", "Wikipedia: Puruṣārtha"],
    ["https://en.wikipedia.org/wiki/Sandhyavandanam", "Wikipedia: Sandhyāvandanam"],
    ["https://www.holy-bhagavad-gita.org/chapter/9/verse/26/", "Bhagavad-Gītā 9.26"],
    ["https://www.britannica.com/topic/Shaiva-siddhanta", "Britannica: Shaiva Siddhanta"],
    ["https://en.wikipedia.org/wiki/Om_Namah_Shivaya", "Wikipedia: Om Namah Shivaya (TS 4.5.8.1)"],
]

K = {
"de": {
 "h": "Hindu-Dharma – oft gefragt",
 "lede": "Kein einzelnes heiliges Buch, keine Pflichtgebete – heisst das, alles ist erlaubt? Kurze Antworten mit Quellen, zum Weiterdenken.",
 "src": "Quellen",
 "q": [
  ["Warum haben Hindus kein einzelnes Buch wie die Bibel oder den Koran?", [
   "Der Hindu-Dharma hat keinen Stifter, keine einmalige Offenbarung an einen Propheten und keine zentrale Lehrinstanz. Er ist über Jahrtausende aus vielen Überlieferungen gewachsen. Statt eines Buches gibt es eine ganze Bibliothek.",
   "<b>Śruti</b> („das Gehörte“), die Veden mit den Upaniṣaden, gilt als höchste Autorität. <b>Smṛti</b> („das Erinnerte“) legt sie für das Leben aus: die Epen Mahābhārata (mit der Bhagavad-Gītā) und Rāmāyaṇa, die Purāṇas und die Dharmaśāstras. Dazu kommen die Schriften der einzelnen Traditionen – für Śaivas die Śaiva-Āgamas und, im tamilischen Śaiva Siddhānta, die zwölf Tirumurai mit den Liedern der Nāyaṉmār.",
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
 ]},
"en": {
 "h": "Hindu Dharma – frequently asked",
 "lede": "No single holy book, no compulsory prayers – does that mean anything goes? Short answers with sources, to think further.",
 "src": "Sources",
 "q": [
  ["Why do Hindus not have one book like the Bible or the Quran?", [
   "Hindu Dharma has no founder, no single revelation to one prophet and no central teaching authority. It grew over millennia out of many traditions. Instead of one book there is a whole library.",
   "<b>Śruti</b> (“what is heard”), the Vedas with the Upaniṣads, is held to be the highest authority. <b>Smṛti</b> (“what is remembered”) applies it to life: the epics Mahābhārata (with the Bhagavad Gītā) and Rāmāyaṇa, the Purāṇas and the Dharmaśāstras. On top of these come the scriptures of each tradition – for Śaivas the Śaiva Āgamas and, in Tamil Śaiva Siddhānta, the twelve Tirumurai with the hymns of the Nāyaṉmār.",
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
 ]},
"fr": {
 "h": "Hindu Dharma – questions fréquentes",
 "lede": "Pas de livre saint unique, pas de prières obligatoires – tout est-il donc permis ? Des réponses courtes avec leurs sources, pour aller plus loin.",
 "src": "Sources",
 "q": [
  ["Pourquoi les hindous n’ont-ils pas un seul livre comme la Bible ou le Coran ?", [
   "Le Hindu Dharma n’a pas de fondateur, pas de révélation unique à un prophète et pas d’autorité doctrinale centrale. Il s’est formé au fil des millénaires à partir de nombreuses traditions. Au lieu d’un livre, il y a toute une bibliothèque.",
   "La <b>Śruti</b> (« ce qui est entendu »), les Veda avec les Upaniṣad, est tenue pour l’autorité suprême. La <b>Smṛti</b> (« ce dont on se souvient ») l’applique à la vie : les épopées Mahābhārata (avec la Bhagavad-Gītā) et Rāmāyaṇa, les Purāṇa et les Dharmaśāstra. S’y ajoutent les écritures de chaque tradition – pour les śivaïtes les Śaiva-Āgama et, dans le Śaiva Siddhānta tamoul, les douze Tirumurai avec les hymnes des Nāyaṉmār.",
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
 ]},
"es": {
 "h": "Hindu Dharma – preguntas frecuentes",
 "lede": "Ningún libro sagrado único, ninguna oración obligatoria: ¿significa eso que todo está permitido? Respuestas breves con fuentes, para seguir pensando.",
 "src": "Fuentes",
 "q": [
  ["¿Por qué los hindúes no tienen un solo libro como la Biblia o el Corán?", [
   "El Hindu Dharma no tiene fundador, ni una revelación única a un profeta, ni una autoridad doctrinal central. Creció durante milenios a partir de muchas tradiciones. En lugar de un libro hay toda una biblioteca.",
   "La <b>Śruti</b> («lo oído»), los Vedas con las Upaniṣads, se considera la autoridad suprema. La <b>Smṛti</b> («lo recordado») la aplica a la vida: las epopeyas Mahābhārata (con la Bhagavad-Gītā) y Rāmāyaṇa, los Purāṇas y los Dharmaśāstras. A ello se suman las escrituras de cada tradición: para los śaivas, los Śaiva-Āgamas y, en el Śaiva Siddhānta tamil, los doce Tirumurai con los himnos de los Nāyaṉmār.",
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
 ]},
"ta": {
 "h": "இந்து தர்மம் – அடிக்கடி கேட்கப்படுபவை",
 "lede": "ஒரே புனித நூல் இல்லை, கட்டாயத் தொழுகை இல்லை – அப்படியென்றால் எதுவும் செய்யலாமா? சான்றுகளுடன் சுருக்கமான பதில்கள்.",
 "src": "சான்றுகள்",
 "q": [
  ["பைபிள், குர்ஆன் போல இந்துக்களுக்கு ஒரே நூல் ஏன் இல்லை?", [
   "இந்து தர்மத்துக்கு ஒரு நிறுவனர் இல்லை; ஒரு இறைத்தூதருக்கு வந்த ஒரே வெளிப்பாடு இல்லை; மையக் கோட்பாட்டு அதிகார அமைப்பும் இல்லை. பல மரபுகளிலிருந்து ஆயிரக்கணக்கான ஆண்டுகளாக வளர்ந்தது. அதனால் ஒரே நூல் அல்ல, ஒரு முழு நூலகமே உள்ளது.",
   "<b>ஶ்ருதி</b> („கேட்கப்பட்டது“) – உபநிடதங்களுடன் கூடிய வேதங்கள் – மிக உயர்ந்த அதிகாரமாகக் கருதப்படுகிறது. <b>ஸ்ம்ருதி</b> („நினைவில் கொள்ளப்பட்டது“) அதை வாழ்க்கைக்குப் பொருத்துகிறது: மகாபாரதம் (பகவத்கீதையுடன்), இராமாயணம் ஆகிய இதிகாசங்கள், புராணங்கள், தர்மசாஸ்திரங்கள். இவற்றுடன் ஒவ்வொரு மரபின் நூல்களும் உண்டு – சைவர்களுக்குச் சைவ ஆகமங்கள், தமிழ்ச் சைவ சித்தாந்தத்தில் நாயன்மார் பாடல்கள் அடங்கிய பன்னிரு திருமுறைகள்.",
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
 ]},
}
