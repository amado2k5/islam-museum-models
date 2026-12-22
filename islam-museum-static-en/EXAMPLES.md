# 24 example questions, all of them (version 1.1.0, 2026-12-22)

The models return passages; they do not reason across several of them, so the hardest level is expected to be the weakest. Passages are shortened.

| Level (6 questions each) | Word-table model | Keyword search (BM25) |
|---|---|---|
| simple | first result: 2 yes, 0 partly; some result in top 3 answers: 4 yes | first result: 2 yes, 0 partly; some result in top 3 answers: 3 yes |
| medium | first result: 0 yes, 2 partly; some result in top 3 answers: 3 yes | first result: 0 yes, 3 partly; some result in top 3 answers: 2 yes |
| complex | first result: 2 yes, 0 partly; some result in top 3 answers: 4 yes | first result: 3 yes, 0 partly; some result in top 3 answers: 5 yes |
| very complicated | first result: 0 yes, 4 partly; some result in top 3 answers: 0 yes | first result: 0 yes, 4 partly; some result in top 3 answers: 0 yes |
| all | first result: 4 yes, 6 partly; some result in top 3 answers: 11 yes | first result: 5 yes, 7 partly; some result in top 3 answers: 10 yes |

The marking was done by an AI (Claude) reading each passage, not by a person or a scholar.

### 1. (simple) In what year was the city of Baghdad founded?

*Word-table model*

1. **no** - [Al-Tabari on the founding of Baghdad](https://university.islam.museum/en/courses/ARB302/04-02/): Madinat al-Salam, the City of Peace.
2. **no** - [Who founded Baghdad?](https://school.islam.museum/en/grades/5/islamic-history/who-founded-baghdad/): A village called Baghdad was there before. The new city's official name was Madinat al-Salam, which means City of Peace. Today we still call the city Baghdad.
3. **yes** - [The Founding of Madinat al-Salam (Baghdad)](https://islam.museum/en/event/founding-of-baghdad/): Al-Baladhuri reports that Baghdad was an old place, and that al-Mansur made it a garrison city and built in it a city he began in 145 AH, and named it the City of Peace.

*Keyword search (BM25)*

1. **no** - [Who founded Baghdad?](https://school.islam.museum/en/grades/5/islamic-history/who-founded-baghdad/): A village called Baghdad was there before. The new city's official name was Madinat al-Salam, which means City of Peace. Today we still call the city Baghdad.
2. **no** - [Ahmad in Baghdad: reports before opinion](https://university.islam.museum/en/courses/FIQ202/06-01/): The city. Baghdad had been founded by the caliph al-Mansur only about eighteen years before. It was the Abbasid capital, the largest city of its world, and the place where the jurists of Kufa now served as judges: Abu Yusuf, the chief judge of lesson 3.2, was at the height of his career when Ahmad was a boy. Ahmad was a ...
3. **no** - [One date, two cities](https://school.islam.museum/en/grades/7/islamic-history/one-date-two-cities/): The museum's record of Baghdad gives the founding by al-Mansur, the Round City, al-Rusafa and the later rebuilding of the mosque.

### 2. (simple) Who wrote the book al-Muqaddimah?

*Word-table model*

1. **yes** - [Readers of Ibn Khaldun: Ottoman, colonial, modern](https://university.islam.museum/en/courses/CSP410/06-03/): A book does not have one life. Ibn Khaldun wrote the Muqaddima in 779/1377, and the book that readers meet today is not only what he wrote. It is also what an Ottoman statesman made of it in the seventeenth century, what a French orientalist made of its sections on the Berbers in the nineteenth, and what sociologists, ...
2. **yes** - [The opening of the Muqaddima: the errors of historians](https://university.islam.museum/en/courses/CSP410/06-01/): Ibn Khaldun (d. 808/1406) was born in Tunis and died in Cairo, and he wrote the Muqaddima in 779/1377 in a castle retreat in the western Maghrib, as the introduction to a history that he called the Kitab al-'Ibar (lesson 6.2 reads that history). Earlier courses met him as a thinker about society. This module meets him as a ...
3. **no** - [Ibn Khaldun on the earlier and later method](https://university.islam.museum/en/courses/TSP510/01-02/): In the Muqaddima's chapter on the sciences.

*Keyword search (BM25)*

1. **no** - [The books: from al-Ramahurmuzi to Ibn al-Salah and after](https://university.islam.museum/en/courses/HAD201/01-02/): He also wrote his own commentary on the poem and a set of notes defending and correcting the Muqaddima. • Al-Sakhawi (d. 902/1497) wrote Fath al-mughith, a full commentary on al-'Iraqi's Alfiyya. • Ibn Hajar (d. 852/1449) wrote al-Nukat, critical notes on the Muqaddima, and then something new: a short work of his own, the ...
2. **yes** - [Readers of Ibn Khaldun: Ottoman, colonial, modern](https://university.islam.museum/en/courses/CSP410/06-03/): A book does not have one life. Ibn Khaldun wrote the Muqaddima in 779/1377, and the book that readers meet today is not only what he wrote. It is also what an Ottoman statesman made of it in the seventeenth century, what a French orientalist made of its sections on the Berbers in the nineteenth, and what sociologists, ...
3. **no** - [Ibn Taymiyya's Muqaddima and Ibn Kathir: a programme applied](https://university.islam.museum/en/courses/QSP410/04-04/): Ibn Taymiyya of Damascus (d. 728/1328) wrote the Muqaddima in answer to a request, he says, for a statement of general principles that would help in understanding the Qur'an and in distinguishing true from false in what is reported about it. It is short, a few dozen pages in most editions, and it is not a commentary but a ...

### 3. (simple) When did Salah al-Din die?

*Word-table model*

1. **no** - [The last words](https://school.islam.museum/en/grades/10/quran/what-the-last-verse-of-al-kahf-asks/): a human being, who will die
2. **no** - [Three ways](https://school.islam.museum/en/grades/8/islamic-studies/three-ways/): a human being, who will one day die
3. **no** - [A question about protection](https://school.islam.museum/en/grades/7/quran/who-will-protect/): to die or be destroyed

*Keyword search (BM25)*

1. **no** - [al-Malik al-Zahir Ghiyath al-Din Ghazi ibn Salah al-Din](https://islam.museum/en/person/al-malik-al-zahir-ghazi/): Salah al-Din's son; Aleppo settled for him in 589.
2. **no** - [al-Malik al-Afdal Nur al-Din Ali ibn Salah al-Din](https://islam.museum/en/person/al-malik-al-afdal-ali/): Salah al-Din's son; Damascus settled for him in 589.
3. **no** - [Salah al-Din Mosque, Sanaa](https://islam.museum/en/building/salah-al-din-mosque-sanaa/): The Salah al-Din Mosque, Sanaa, the historic monument.

### 4. (simple) What is the name of the first wife of the Prophet Muhammad?

*Word-table model*

1. **yes** - [Khadija bint Khuwaylid](https://islam.museum/en/person/khadija/): A wealthy Meccan merchant who was the Prophet Muhammad's first wife and, in tradition, the first person to believe in his message. Usd al-Ghaba's entry on her (no. 6877) identifies her as the Prophet's wife and the first woman he married, and reports a group counting her the first of God's creation to embrace Islam by consensus ...
2. **no** - [Said and did](https://school.islam.museum/en/grades/4/hadith/said-and-did/): words passed on to tell what Prophet Muhammad said or did
3. **no** - [A narrator who was asked questions](https://school.islam.museum/en/grades/5/hadith/aishah/): Aishah was the daughter of Abu Bakr. She was a wife of Prophet Muhammad. Later she lived in Madinah. She is known for a strong memory. Other Companions asked her questions about the faith. She passed on many reports, so she is often a narrator.

*Keyword search (BM25)*

1. **yes** - [Khadija bint Khuwaylid](https://islam.museum/en/person/khadija/): A wealthy Meccan merchant who was the Prophet Muhammad's first wife and, in tradition, the first person to believe in his message. Usd al-Ghaba's entry on her (no. 6877) identifies her as the Prophet's wife and the first woman he married, and reports a group counting her the first of God's creation to embrace Islam by consensus ...
2. **yes** - [The wives of the Prophet](https://islam.museum/en/figure/prophet-wives/): The books count eleven wives whom the Prophet married and consummated; nine survived him and were named the Mothers of the Believers — Khadija was the first of them and his only wife in the first years of his marriage.
3. **partly** - [Words that steady](https://school.islam.museum/en/grades/6/islamic-studies/words-that-steady/): A report in Sahih al-Bukhari (number 3), narrated by Aishah, tells how revelation first came to Prophet Muhammad. It says he told his wife Khadijah what had happened, and that he feared for himself. She answered, with an oath by Allah, that Allah would never disgrace him. Then she named things he did for other people.

### 5. (simple) In which city did the historian Ibn Khaldun die?

*Word-table model*

1. **no** - [The opening of the Muqaddima: the errors of historians](https://university.islam.museum/en/courses/CSP410/06-01/): What knowledge is the seventh cause about? Ibn Khaldun's answer is the knowledge of how human society works: how many people a land can feed, how armies are raised and paid, how cities rise and decay, how rulers behave in power. A historian who has this knowledge can set a report beside it and ask whether it fits. The course ...
2. **partly** - [Periods: regional powers to the modern world](https://university.islam.museum/en/courses/ISL101/09-03/): "Ibn Khaldun (d. 808/1406), a Maliki jurist and historian from Tunis, served several rulers in the Maghrib and al-Andalus and spent his last years as a teacher and judge in Mamluk Cairo." The sentence uses one of the six labels, and it shows at once that the label covers only part of the life.
3. **no** - [The history of a city as a dictionary of its people](https://university.islam.museum/en/courses/CSP410/03-01/): So a dictionary of the persons of a city served the discipline directly. It let a student say that a certain man lived in Baghdad in the third century, studied under such teachers, and died on such a date. It let a reader detect, for instance, a claim that one man heard from another who had died before he was born. The ...

*Keyword search (BM25)*

1. **no** - [Ibn Khaldun on the kinds of science](https://university.islam.museum/en/courses/HIS301/04-03/): What makes chapter 6 unusual among classifications is that it is also a history. For each science Ibn Khaldun tells how it began, who its founders were, what its main books are, and how it stood in his own day. He says, for example, that the sciences flourished in the East, in Iraq, Khurasan and Transoxania, and in Egypt in his ...
2. **no** - [Ibn Khaldun on the earlier and later method](https://university.islam.museum/en/courses/TSP510/01-02/): Ibn Khaldun was a Maliki judge and historian of North African origin, writing in the late eighth/fourteenth century. His Muqaddima surveys the sciences of his time as a historian of civilisation, and his account of kalam should be read in that light: as a historian's survey, not as a theologian's handbook.
3. **no** - [al-Sadid b. Makki al-Dimashqi](https://islam.museum/en/person/al-sadid-ibn-makki/): The last companion of hafiz Ibn Asakir to die (Safar 652, aged 89) — sole transmitter also from Ibn al-Khaldun the elder.

### 6. (simple) Who built the Alhambra palace?

*Word-table model*

1. **no** - [Nasrid Palaces, Alhambra](https://islam.museum/en/building/nasrid-palaces-alhambra/): The Nasrid Palaces, Alhambra, the historic monument.
2. **yes** - [The Alhambra](https://islam.museum/en/building/alhambra/): The Alhambra became the palace and first capital of the Banu Nasr. Yusuf I, al-Ghani bi-llah, built its fine palaces, which al-Maqqari describes as the centre of their rule and the crowning of their buildings.
3. **yes** - [The Maghrib and al-Andalus](https://university.islam.museum/en/courses/ART301/08-03/): The Alhambra, "the red one", is a fortified palace city on a hill above Granada, the seat of the Nasrid dynasty, the last Muslim dynasty of al-Andalus, until 1492. Its best-known palaces date from the fourteenth century, in outline: • the Comares palace, associated with Yusuf I and Muhammad V, with the long Court of the ...

*Keyword search (BM25)*

1. **yes** - [The Alhambra](https://islam.museum/en/building/alhambra/): The Alhambra became the palace and first capital of the Banu Nasr. Yusuf I, al-Ghani bi-llah, built its fine palaces, which al-Maqqari describes as the centre of their rule and the crowning of their buildings.
2. **yes** - [Nasrid Palaces, Alhambra](https://islam.museum/en/building/nasrid-palaces-alhambra/): Its walls enclosed a fortress, baths, mosques, industries, and a number of palaces and gardens. The extant palaces are the Partal Palace built under Muhammad III, the Palace of the Myrtles built under Isma'il I, Yusuf I and Muhammad V, and the Palace of the Lions built under Muhammad V.
3. **no** - [Partal Palace, Alhambra](https://islam.museum/en/building/partal-palace/): The Partal Palace of the Alhambra, the oldest Nasrid palace with its pool and portico.

### 7. (medium) Why do Muslims fast during Ramadan?

*Word-table model*

1. **partly** - [What is the month of Ramadan?](https://islam.museum/en/questions/what-is-ramadan/): Ramadan is the ninth month of the Hijri year, in which fasting is obligatory. Its details are in the entry on fasting Ramadan. Al-Baqara 185 mentions that this is the month in which the Quran was revealed. From here the month is linked to both reading and fasting. Fasting itself is one of the five pillars of Islam. We have ...
2. **yes** - [Why do Muslims fast in Ramadan?](https://islam.museum/en/questions/why-fast-in-ramadan/): Fasting in the month of Ramadan is an obligation and one of the pillars of Islam, and the Qur'an links it to taqwa (God-consciousness). This is a brief answer to why fasting is kept in this particular month.
3. **no** - [After the last fast](https://school.islam.museum/en/grades/4/islamic-studies/eid-after-ramadan/): the month that comes after Ramadan

*Keyword search (BM25)*

1. **partly** - [Fasting in Ramadan](https://islam.museum/en/practice/sawm-ramadan/): Fasting in Ramadan is a duty. Muslims abstain from food and drink from dawn to sunset.
2. **no** - [The prescription of the Ramadan fast](https://islam.museum/en/event/fasting-of-ramadan-prescribed/): The fast of the month of Ramadan was prescribed for the Muslims of Medina in the second year after the Hijra.
3. **partly** - [What is the month of Ramadan?](https://islam.museum/en/questions/what-is-ramadan/): Ramadan is the ninth month of the Hijri year, in which fasting is obligatory. Its details are in the entry on fasting Ramadan. Al-Baqara 185 mentions that this is the month in which the Quran was revealed. From here the month is linked to both reading and fasting. Fasting itself is one of the five pillars of Islam. We have ...

### 8. (medium) How did paper making reach the Muslim world?

*Word-table model*

1. **partly** - [Samarkand paper and the transmission of papermaking to the Islamic world](https://islam.museum/en/invention/paper-mill-samarkand/): Before paper, Islamic administration wrote on Egyptian papyrus (kirtas) and on parchment. China had known paper for centuries before Islam, so the story here is the reception of a mature craft, not the creation of a new material.
2. **partly** - [The coming of paper](https://university.islam.museum/en/courses/MSP510/03-01/): Paper changed the Islamic world of learning. Cheaper than parchment and easier to produce in quantity than papyrus outside Egypt, it made books more plentiful, supported a growing administration, and helped create the great libraries, booksellers' markets and copying trades of the Abbasid age and after. Jonathan Bloom's Paper ...
3. **yes** - [Papyrus, parchment, paper](https://university.islam.museum/en/courses/HER401/02-01/): Jonathan Bloom's Paper before Print is the account you should know, and you should know it as an argument and not only as a story. In substance it runs as follows. Paper was invented in China, and the process of making it travelled west across Central Asia. The tradition, repeated in later Arabic sources, ties the arrival of ...

*Keyword search (BM25)*

1. **partly** - [Paper at Samarkand](https://school.islam.museum/en/grades/5/islamic-history/paper-at-samarkand/): A historian of today, Jonathan Bloom, doubts this story. He says paper was already known in Central Asia before. So we are not sure how paper-making reached Samarkand.
2. **yes** - [The frontier: Talas, the Turks and the roads east](https://university.islam.museum/en/courses/HIS201/08-04/): The story and its source. The story that paper reached the Muslim world through prisoners taken in this campaign goes back, in Arabic, to al-Tha'alibi, who died in 429/1038. In a book on the specialities of lands and cities he praises the paper of Samarqand and quotes an earlier book of routes and kingdoms for the report that ...
3. **no** - [Three kinds of reading: skimming, studying, looking up](https://university.islam.museum/en/courses/BRG002/01-01/): You are given a chapter of thirty pages on the history of paper in the Islamic world. Your assignment asks one question: when did paper-making reach Baghdad, and why did it matter for books? Choose how to read. • Ask what the task needs. Reason: the assignment asks one specific question, not for the whole chapter. • Skim the ...

### 9. (medium) What is the difference between a hadith and a verse of the Quran?

*Word-table model*

1. **no** - [What comparative commentary is](https://university.islam.museum/en/courses/QSP512/01-01/): Verse with verse, verse with hadith, commentator with commentator.
2. **no** - [The first hadith in Fath al-bari](https://university.islam.museum/en/courses/HAD401/03-02/): A question about how the revelation began to the Messenger of God, which also quotes a verse of the Qur'an.
3. **yes** - [A report or a verse?](https://school.islam.museum/en/grades/5/hadith/a-report-or-a-verse/): Muslims believe the Qur'an is the word of Allah. It is divided into surahs, and each surah has numbered verses. A hadith is different. It is a report about something Prophet Muhammad said, did or accepted. People passed reports on, and scholars gathered them into written collections.

*Keyword search (BM25)*

1. **no** - [Names, dates and Arabic terms on the page](https://university.islam.museum/en/courses/BRG005/05-03/): The programme uses the verse numbering of most modern printed copies, which the museum's pages also follow. Older and some regional copies divide a few verses differently, so the same verse can carry a slightly different number there; if you use such a copy, say so. The hadith. Refer to a hadith by its collection and, where ...
2. **no** - [Ibn Kathir on al-Fatiha](https://university.islam.museum/en/courses/QUR301/05-01/): You have read al-Tabari on quran:1:5 to quran:1:7 in lesson 3.2. Now you read Ibn Kathir on the same verses. Because you already know what al-Tabari reports and prefers, the differences become visible: what Ibn Kathir selects from al-Tabari, what he adds (above all verses and hadith with their collections), where he criticises ...
3. **no** - [What comparative commentary is](https://university.islam.museum/en/courses/QSP512/01-01/): al-Farmawi defines comparative commentary, in substance, as setting side by side what has been said about a verse or passage. He then lists the things that may be compared. Check his wording in your edition; in substance, the comparison may be: • between verses of the Qur'an that resemble each other in wording or subject but ...

### 10. (medium) How did scholars check whether a report about the Prophet was reliable?

*Word-table model*

1. **no** - [The three in the report](https://school.islam.museum/en/grades/7/islamic-studies/the-three-in-the-report/): judged by scholars for how reliably a report was passed on
2. **no** - [Who said it is sound?](https://school.islam.museum/en/grades/9/hadith/who-graded-it/): a scholar's judgement of how reliable a report is
3. **no** - [Standing alone and contradicting others](https://university.islam.museum/en/courses/HAD201/05-01/): What has only one chain, whether its narrator is reliable or not.

*Keyword search (BM25)*

1. **no** - [The grammarians' evidence](https://university.islam.museum/en/courses/ASP410/01-02/): No scholar's position here is a judgment on the saying itself. Hadith scholars grade a report for its reliability as a report, and the grammarians' question is a different one, about whether the words have been preserved as spoken. The lesson does not grade any saying.
2. **yes** - [Why the chain was demanded: the early statements](https://university.islam.museum/en/courses/HAD101/03-03/): A chain turns a report into something that can be examined. A later scholar can check: • Who each transmitter was, by finding him in the biographical dictionaries (lesson 3.2). • Whether each was reliable, by the judgments recorded of him: his uprightness and the accuracy of his memory or his writing. • Whether the chain is ...
3. **no** - [Hadith, khabar, athar: the words](https://university.islam.museum/en/courses/HAD101/01-01/): check which of these words the scholar uses, and whether he means the Prophet's reports alone. A sentence that says "the hadith scholars classify athar as..." without naming the scholar is too vague to be checked.

### 11. (medium) Why did the Abbasids overthrow the Umayyads?

*Word-table model*

1. **no** - [The Umayyad Period](https://islam.museum/en/period/umayyad/): The caliphate ruled from Damascus by the Umayyad dynasty, from the end of the first civil war to the Abbasid revolution.
2. **partly** - [Periods: from the Prophetic era to the Abbasids](https://university.islam.museum/en/courses/ISL101/09-02/): The Abbasids descended from al-'Abbas, an uncle of the Prophet. A revolution that began in Khurasan, in the north-east of Iran, overthrew the Umayyads in 132/750. The second Abbasid caliph, al-Mansur, founded Baghdad in 145/762, and the centre of the Muslim world moved from Syria to Iraq. The label "Abbasid" covers five ...
3. **partly** - [Umayyad Caliphate](https://islam.museum/en/polity/umayyad-caliphate/): The expansion, it notes, was chiefly military and political rather than religious: conversion was discouraged for a while because it cut the treasury's tax take; armies began Arab and Muslim, then admitted mostly Iranian and Berber clients; later Muslim historians charged the Umayyads with turning the state of Islam into an ...

*Keyword search (BM25)*

1. **partly** - [Juday al-Kirmani](https://islam.museum/en/person/juday-al-kirmani/): Abu Muslim cooperated with Judai', then with his son Ali, and with Shayban al-Harurî, to overthrow the Umayyads. Then he sowed discord between the Umayyad governor and the tribal chiefs, and got rid of Shayban and the two sons of Judai', Ali and Uthman.
2. **no** - [Amir (commander, governor, prince in Islamic history)](https://islam.museum/en/concept/amir/): The Abbasids made the amirs members of the bureaucracy, and the Caliph was still considered the source of political authority. Later, when the Buwayhids held the caliph and made him their pensioner, appointed wazirs and interfered with the succession, only the people's belief that the caliph was the source of authority kept ...
3. **no** - [Umayyads of Córdoba](https://islam.museum/en/group/umayyads-of-cordoba/): The Umayyads of Cordoba are the branch of the Umayyad house that established its rule in Cordoba after the Abbasids overcame the family in the East; Ibn Khaldun devotes to them in the Ibar a chapter headed "the account of the state of the Umayyads in al-Andalus among this class who contested the Abbasid call, the beginning of ...

### 12. (medium) What is the difference between the Hanafi and the Maliki schools of law?

*Word-table model*

1. **no** - [Where the schools differ, and why](https://university.islam.museum/en/courses/FIQ101/03-02/): The Hanafis.
2. **no** - [Sharia, fiqh and the schools of law](https://university.islam.museum/en/courses/BRG004/04-01/): Hanafi, Maliki, Shafi'i and Hanbali.
3. **no** - [Recitation](https://university.islam.museum/en/courses/FIQ101/08-01/): The Maliki school.

*Keyword search (BM25)*

1. **no** - [Four schools on one map and one timeline](https://university.islam.museum/en/courses/FIQ202/06-04/): Entry: all four schools, the Shafi'is the largest, with a chief judge for each. Reason: Cairo is the one place where the eighth-century map holds all four. • Fourteenth century. The Ottomans, who ruled Egypt from 923/1517, made the Hanafi school the school of their courts; modern accounts describe Egyptian family law as resting ...
2. **partly** - [Ta'ati (exchange by deed without offer and acceptance)](https://islam.museum/en/concept/tacatti-exchange-by-deed/): The jurists differ on whether a sale by exchange is valid: the Hanafis, Malikis and Hanbalis allow it, and so does one Shafii view; the Shafii school requires the spoken formula. A third Shafii view allows exchange in trifling things. Two forms: the first without any speech or gesture, lawful for the Hanafis, Malikis and ...
3. **no** - [Sharia, fiqh and the schools of law](https://university.islam.museum/en/courses/BRG004/04-01/): Hanafi, Maliki, Shafi'i and Hanbali.

### 13. (complex) the man who travelled for almost thirty years from Morocco to China and dictated his journey afterwards

*Word-table model*

1. **yes** - [Ibn Battuta, Muhammad ibn Abd Allah](https://islam.museum/en/person/ibn-battuta-muhammad/): Muhammad ibn Battuta was a Moroccan traveler who began his journey from Tangier to perform the Hajj, traveling across the Islamic world and beyond for nearly thirty years. He visited Mecca, Egypt, Africa, Persia, India, the Maldives, and China, dictating his famous travelogue describing peoples, cultures, and traditions.
2. **partly** - [Born, travelled, reached, dictated](https://school.islam.museum/en/grades/8/arabic/he-was-born-and-he-travelled/): His account also says b-china That is what the account says; historians dispute whether he made that journey, so a label should not state it as fact.
3. **yes** - [What a rihla is and how it was made](https://university.islam.museum/en/courses/CSP510/03-01/): Open a translation of Ibn Battuta and the first word you meet in the story is "I". I set out from Tangier, I entered Damascus, I met the sultan. It feels like a diary. But the man who is "I" did not write the book. He dictated it, years after the last journey, to a court secretary, at the order of a king, in Fez, some thirty ...

*Keyword search (BM25)*

1. **yes** - [Ibn Battuta, Muhammad ibn Abd Allah](https://islam.museum/en/person/ibn-battuta-muhammad/): Muhammad ibn Battuta was a Moroccan traveler who began his journey from Tangier to perform the Hajj, traveling across the Islamic world and beyond for nearly thirty years. He visited Mecca, Egypt, Africa, Persia, India, the Maldives, and China, dictating his famous travelogue describing peoples, cultures, and traditions.
2. **yes** - [What a rihla is and how it was made](https://university.islam.museum/en/courses/CSP510/03-01/): Open a translation of Ibn Battuta and the first word you meet in the story is "I". I set out from Tangier, I entered Damascus, I met the sultan. It feels like a diary. But the man who is "I" did not write the book. He dictated it, years after the last journey, to a court secretary, at the order of a king, in Fez, some thirty ...
3. **partly** - [Born, travelled, reached, dictated](https://school.islam.museum/en/grades/8/arabic/he-was-born-and-he-travelled/): His account also says b-china That is what the account says; historians dispute whether he made that journey, so a label should not state it as fact.

### 14. (complex) a building in India that a grieving emperor raised over the grave of his wife

*Word-table model*

1. **no** - [Nawadir Juha al-Kubra, p. 74 — 'He Grieved for His Donkey but Not for His Wife'](https://islam.museum/en/passage/nawadir-juha-161/): After his wife dies Juha grieves little, but grieves hard when his donkey dies; asked why, he says the neighbours promised him a better wife, but nobody came to console him about the donkey.
2. **no** - [Humayun's Tomb](https://islam.museum/en/building/humayun-tomb/): R. Nath writes that all authorities agree the tomb was built by Haji Begum (Bega Begum), Humayun's chief queen, who had been captured at Chausa and sent back with honour by Sher Shah, came to India again in AH 964/1557 with Hamida Banu Begum and Gulbadan Begum, began the work about 1558, went on pilgrimage in AH 972 — hence her ...
3. **no** - [Asaf Khan IV](https://islam.museum/en/person/asaf-khan-iv/): When Jahangir died in 1627, Asaf Khan orchestrated the enthronement of the puppet emperor Dawar Bakhsh in order to secure Shah Jahan's eventual accession. Shah Jahan rewarded him with appointment as grand vizier, and he remained in office until his death. He was known for his interest in architecture and built himself a garden ...

*Keyword search (BM25)*

1. **no** - [Nawadir Juha al-Kubra, p. 74 — 'He Grieved for His Donkey but Not for His Wife'](https://islam.museum/en/passage/nawadir-juha-161/): After his wife dies Juha grieves little, but grieves hard when his donkey dies; asked why, he says the neighbours promised him a better wife, but nobody came to console him about the donkey.
2. **yes** - [Safavid Isfahan and Mughal India](https://university.islam.museum/en/courses/ART301/09-03/): The Taj Mahal in Agra was begun in 1041/1632 by the emperor Shah Jahan as the tomb of his wife Mumtaz Mahal, who died in Building went on in stages: the start of work, the completion of the mausoleum and the completion of the whole complex fall in different years, which Koch sets out from the court chronicles; give each with ...
3. **no** - [Mughal women and the rulers of Bhopal](https://university.islam.museum/en/courses/CSP511/08-04/): A gold coin of the early seventeenth century carries two names. One is the emperor's. The other, on a coin struck by his order, is the name of his wife. Elsewhere, in the nineteenth century, a small princely state in central India is governed by one woman after another, one of whom writes an account of her pilgrimage that is ...

### 15. (complex) giving a fixed share of your savings to people in need every year

*Word-table model*

1. **no** - [Idkhar (saving and storing wealth: the state's reserves, individuals' savings, zakat and hoarding)](https://islam.museum/en/concept/idkhar-fiqh/): Where revenue exceeds the public treasury's expenses, the Shafi'is and one Hanbali view hold that the state may not save it, but must distribute it on the interests of Muslims, citing the practice of Umar and Ali with the treasury. The Hanafis and one Hanbali view hold that the state should keep the surplus against calamities, ...
2. **no** - [A shared start](https://school.islam.museum/en/grades/4/islamic-history/why-a-start-matters/): With one start and one way of counting, year numbers match. Then we can tell which year came first. That is a reason and its result. Two events in one year also need months or days.
3. **yes** - [Zakat (alms tax)](https://islam.museum/en/concept/zakat/): On money a young man saves for his marriage or a home, he says zakat is due on it as long as it exceeds his basic needs, and that one should not save for a future need while leaving a poor man who needs food today. He says zakat has a minimum threshold, that on cash it is two and a half per cent every Hijri year, that crops and ...

*Keyword search (BM25)*

1. **no** - [Fixed charge or share of the crop](https://university.islam.museum/en/courses/ESP511/02-03/): • Compute the harvests. 50 times 12, 8 and 2 gives 600, 400 and 100 measures. Reason: every later figure rests on the total harvest. • Compute the fixed charge. 50 jaribs at 2 measures gives 100 measures in every year. Reason: a fixed charge does not depend on the harvest, though the village may not be able to pay it. • Compute ...
2. **no** - [Saving and interest](https://islam.museum/en/course/ca-on-g6-math-f-2/): On saving wealth beyond one's needs once its zakat is paid, the encyclopaedia records a difference in its entry on saving. The majority permit it, citing the saying of Sa'd ibn Abi Waqqas that leaving one's heirs wealthy is better than leaving them dependent on people. Abu Dharr al-Ghifari held that saving surplus beyond one's ...
3. **no** - [Idkhar (saving and storing wealth: the state's reserves, individuals' savings, zakat and hoarding)](https://islam.museum/en/concept/idkhar-fiqh/): The ruling depends on the motive. Saving that withholds what harms people for profit falls under stockpiling; saving to secure one's own needs and those of one's household is lawful saving. The jurists agree that saving is permitted in general, without a time limit for the majority, and that is the preferred view of the ...

### 16. (complex) the night when revelation is said to have first come down, searched for near the end of the fasting month

*Word-table model*

1. **no** - [After the last fast](https://school.islam.museum/en/grades/4/islamic-studies/eid-after-ramadan/): the month that comes after Ramadan
2. **yes** - [Consolation and promise: suras 93, 94, 97 and 110](https://university.islam.museum/en/courses/QUR101/11-03/): Commentators identify "it" as the Qur'an and connect the night with Ramadan, through 2:185, which speaks of "the month of Ramadan in which was revealed the Qur'an", in Pickthall's English, and with reports on seeking it in the last ten nights of the month. What the sending down on that night means is a separate question, with ...
3. **yes** - [Ramadan (the ninth month: the month of the Qur'an, the fast and the Night of Power)](https://islam.museum/en/concept/ramadan-month/): Ramadan is the ninth and noblest month; its fast was imposed in Sha'ban of the second year of the hijra. In it the Qur'an was sent down and in it is the Night of Power, better than a thousand months. It is the month of patience and the Qur'an.

*Keyword search (BM25)*

1. **no** - [Why people fast](https://islam.museum/en/course/ca-on-g12-hfa4u-c-4/): The Encyclopaedia of Islam gives two accounts of where the Ramadan fast comes from. The first is the Muslim tradition as the article reports it: according to reliable Muslim tradition, the article says, a revelation in the year 2/623-4 ended the obligation of the fast of Ashura by instituting the fast of Ramadan. The article ...
2. **yes** - [Ramadan (the ninth month: the month of the Qur'an, the fast and the Night of Power)](https://islam.museum/en/concept/ramadan-month/): Ramadan is the ninth and noblest month; its fast was imposed in Sha'ban of the second year of the hijra. In it the Qur'an was sent down and in it is the Night of Power, better than a thousand months. It is the month of patience and the Qur'an.
3. **no** - [The year: Ramadan, the pilgrimage and the two festivals](https://university.islam.museum/en/courses/BRG004/02-03/): Ramadan is the ninth month, the month of fasting (lesson 2.1). Muslims who observe the fast abstain from dawn to sunset each day of the month; who is excused is studied in FIQ101. It is also remembered as the month in which, in Muslim belief, the revelation of the Qur'an began; the night associated with that beginning is called ...

### 17. (complex) a woman in Fez who used her inheritance to build a mosque that became a place of learning

*Word-table model*

1. **yes** - [Heroes of Generosity](https://islam.museum/en/exhibits/hero-generosity/): Fatima al-Fihri gave her entire inheritance and built in Fez the mosque of al-Qarawiyyin around 859 CE — a mosque and school that became, over the centuries, among the oldest continuously working institutions of learning in the Islamic world.
2. **yes** - [A founding story and its source: the Qarawiyyin](https://university.islam.museum/en/courses/CSP511/04-04/): The account of the foundation, in the form that the later Arabic sources and the modern retellings give it, runs in outline as follows. A man named Muhammad al-Fihri, whose family had come to Fez from Qayrawan in Tunisia, left property to his two daughters, Fatima and Maryam. Fatima, the tradition says, used her inheritance to ...
3. **yes** - [Fatima al-Fihri](https://islam.museum/en/person/fatima-al-fihri/): Fatima al-Fihri inherited a wide fortune and spent none of it on house or jewels; she set the whole of it aside for a mosque and a school where people would still be learning centuries later. So one woman's inheritance in Fez became al-Qarawiyyin, remembered as among the oldest continuously working institutions of learning in ...

*Keyword search (BM25)*

1. **yes** - [Heroes of Generosity](https://islam.museum/en/exhibits/hero-generosity/): Fatima al-Fihri gave her entire inheritance and built in Fez the mosque of al-Qarawiyyin around 859 CE — a mosque and school that became, over the centuries, among the oldest continuously working institutions of learning in the Islamic world.
2. **yes** - [Fatima al-Fihri](https://islam.museum/en/person/fatima-al-fihri/): Fatima al-Fihri inherited a wide fortune and spent none of it on house or jewels; she set the whole of it aside for a mosque and a school where people would still be learning centuries later. So one woman's inheritance in Fez became al-Qarawiyyin, remembered as among the oldest continuously working institutions of learning in ...
3. **yes** - [A founding story and its source: the Qarawiyyin](https://university.islam.museum/en/courses/CSP511/04-04/): The account of the foundation, in the form that the later Arabic sources and the modern retellings give it, runs in outline as follows. A man named Muhammad al-Fihri, whose family had come to Fez from Qayrawan in Tunisia, left property to his two daughters, Fatima and Maryam. Fatima, the tradition says, used her inheritance to ...

### 18. (complex) the scholar from central Asia whose name gave us the word for a step by step method of calculation

*Word-table model*

1. **no** - [How a classical name is built](https://university.islam.museum/en/courses/BRG004/01-03/): That he was from Bukhara, in Central Asia.
2. **no** - [A method in six steps](https://university.islam.museum/en/courses/ETH101/11-02/): required reporting, the question would become one for the rules and, as a religious question, for a scholar."
3. **no** - [Mark the teaching](https://school.islam.museum/en/grades/3/hadith/mark-the-message/): The picture shows three steps. The last step uses your own words.

*Keyword search (BM25)*

1. **yes** - [Whole numbers, and a calm start](https://university.islam.museum/en/courses/BRG006/01-01/): That the place-value numerals and the written methods of calculation you use today have a long history, passing from India through Arabic writers such as al-Khwarizmi to Europe. The word has changed its meaning on the way: medieval algorism meant calculating with the Indian numerals, while a modern algorithm is any fixed set of ...
2. **no** - [Calculations on a fictional shop](https://university.islam.museum/en/courses/FIQ201/06-04/): Then, for a second school, go back to step 3 only, and mark every line whose decision changes. The steps after it follow mechanically.
3. **no** - [A guided comparison on one question](https://university.islam.museum/en/courses/THE201/12-02/): Lesson 12.1 gave you a method in four steps. This workshop runs it once, completely, on one of the four questions of the assignment, so that you can see what each step produces and how long it takes. The question is the one module 10 studied: what is faith, and are works part of it? It was chosen for practice because the texts ...

### 19. (very complicated) How did knowledge of medicine move from Greek texts to scholars in Baghdad and later to universities in Europe through Spain?

*Word-table model*

1. **partly** - [Gerard of Cremona](https://islam.museum/en/person/gerard-of-cremona/): The article on Orientalists describes a group of scholars who devoted themselves to translating from Arabic into Latin for over two centuries. Some came from outside Spain, and Jewish scholars played a role the article compares with that of the Nestorian scholars in the earlier Baghdad translation movement. The texts sought ...
2. **partly** - [Into Latin: Toledo and other routes](https://university.islam.museum/en/courses/HIS301/10-01/): In the twelfth and thirteenth centuries, a large body of Arabic scientific and philosophical writing was translated into Latin, and it changed the learning of Europe's new universities. Much of it was done in Toledo, after the city passed to Castile in 1085, and the most productive translator there was Gerard of Cremona (d. ...
3. **partly** - [The Abbasid translation movement and how Arabic became the language of science](https://islam.museum/en/concept/harakat-al-tarjama-al-abbasiyya/): The summary traces it to caliphal patronage, to wealthy administrative families such as the Banu Musa, and to rationalist theological debates, such as those of kalam under al-Ma'mun, which created sustained demand for Greek, Syriac and Sanskrit learning. Translators and philosophers, among them al-Kindi, then forged a precise ...

*Keyword search (BM25)*

1. **partly** - [Gerard of Cremona](https://islam.museum/en/person/gerard-of-cremona/): The article on Orientalists describes a group of scholars who devoted themselves to translating from Arabic into Latin for over two centuries. Some came from outside Spain, and Jewish scholars played a role the article compares with that of the Nestorian scholars in the earlier Baghdad translation movement. The texts sought ...
2. **partly** - [Three communities under the caliphs](https://university.islam.museum/en/courses/CMP401/05-02/): Christians of the three communities took a leading part in the movement that translated Greek, Syriac and Persian books into Arabic. HIS301, the course on how knowledge moved, studies the movement in detail, and a paragraph is enough here. Syriac-speaking Christians had long studied Greek philosophy and medicine in their own ...
3. **partly** - [The translation movement of Baghdad](https://university.islam.museum/en/courses/ASP512/02-01/): Between the middle of the second Islamic century (the eighth century CE) and the end of the fourth (the tenth), scholars working in and around Baghdad translated into Arabic a very large body of Greek texts: medicine, mathematics, astronomy, astrology, logic, natural philosophy, ethics, metaphysics, geometry, mechanics and ...

### 20. (very complicated) Which scholars from Bukhara, Nishapur and Baghdad in the ninth century collected hadith, and who taught them?

*Word-table model*

1. **partly** - [The collections and their compilers](https://university.islam.museum/en/courses/ISL101/03-03/): The six were contemporaries. Their deaths fall within about fifty years. They travelled to the same centres of learning, heard from many of the same teachers, and knew each other's work. Al-Tirmidhi studied with al-Bukhari, and Muslim learned from him. Abu Dawud was a student of Ahmad ibn Hanbal. They came from the east. ...
2. **partly** - [The Samanids, Bukhara and New Persian](https://university.islam.museum/en/courses/HIS201/08-03/): The same lands produced, in the third/ninth and fourth/tenth centuries, many of the scholars on whom Sunni learning rests. Five of the six books of hadith that Sunni scholarship holds in highest esteem were compiled by men from these regions, and one of the traditions of Sunni theology takes its name from a scholar of Samarqand ...
3. **no** - [Makka, Yemen and Nishapur: three local traditions](https://university.islam.museum/en/courses/CSP410/03-02/): Nishapur, a great city of Khurasan, was in the third/ninth and fourth/tenth centuries one of the main centres of hadith learning in the east, and it produced a history of its own. Al-Hakim al-Naysaburi (d. 405/1014), who is also known for a large collection of hadith, wrote the Tarikh Naysabur, a history of the scholars of the ...

*Keyword search (BM25)*

1. **partly** - [Families, clients and cities](https://university.islam.museum/en/courses/HSP512/10-02/): The objective asks you to explain how the centres of transmission shifted between the third and ninth centuries. The list shows chosen examples; it is not a measured share of transmitters by city, and the regional claims rest on the works you cite for them: • Third century: Baghdad became a major centre, alongside Basra and ...
2. **partly** - [Khorasan](https://islam.museum/en/exhibits/path-khorasan-scholars/): A path through the region that produced the hadith: Bukhara for al-Bukhari, Nishapur for Muslim, and Tirmidh. The generation of the sound collections.
3. **no** - [Makka, Yemen and Nishapur: three local traditions](https://university.islam.museum/en/courses/CSP410/03-02/): Nishapur, a great city of Khurasan, was in the third/ninth and fourth/tenth centuries one of the main centres of hadith learning in the east, and it produced a history of its own. Al-Hakim al-Naysaburi (d. 405/1014), who is also known for a large collection of hadith, wrote the Tarikh Naysabur, a history of the scholars of the ...

### 21. (very complicated) Compare how the Ottomans, the Safavids and the Mughals each used architecture to show their power

*Word-table model*

1. **no** - [The Gunpowder Empires](https://islam.museum/en/period/gunpowder-empires/): The age of the Ottoman, Safavid and Mughal empires, three large and long-lived states with powerful courts, armies and arts.
2. **partly** - [Empires, colonial rule and the global present](https://university.islam.museum/en/courses/LIF501/07-03/): Take a blank sheet and write, for the Ottoman, the Safavid and the Mughal states, a region, a capital, a founding landmark and one feature that only that state had. Then compare with the table. Hold three comparisons in mind. The Ottoman state grew from a Turkmen beylik on the Byzantine frontier and was long the largest of the ...
3. **no** - [Frameworks and their critics](https://university.islam.museum/en/courses/HIS501/01-02/): The Ottoman, Safavid and Mughal states.

*Keyword search (BM25)*

1. **no** - [The Gunpowder Empires](https://islam.museum/en/period/gunpowder-empires/): The age of the Ottoman, Safavid and Mughal empires, three large and long-lived states with powerful courts, armies and arts.
2. **no** - [Frameworks and their critics](https://university.islam.museum/en/courses/HIS501/01-02/): The Ottoman, Safavid and Mughal states.
3. **partly** - [Safavid Isfahan and Mughal India](https://university.islam.museum/en/courses/ART301/09-03/): The square was used for markets, polo, parades and festivals; it joined the shah, the faith and commerce in one space. Sussan Babaie reads it as an architecture of display and conviviality for a new state; present her reading attributed.

### 22. (very complicated) After the Mongols took Baghdad, where did the Abbasid caliphate continue and which rulers in Egypt protected it?

*Word-table model*

1. **partly** - [Periods: from the Prophetic era to the Abbasids](https://university.islam.museum/en/courses/ISL101/09-02/): The Buyids entered Baghdad and the caliphs lost most of their real power; the Mongols took Baghdad and ended the caliphate there. An Abbasid line continued in Cairo from 659/1261.
2. **partly** - [A title and a throne](https://school.islam.museum/en/grades/9/islamic-history/a-title-in-cairo/): The Abbasid caliphs had ruled from Baghdad. That line in Baghdad ended in 656 AH, 1258 CE, when the Mongol commander Hulegu (also spelled Hulagu) took the city. The museum's record reports that the caliph was killed.
3. **partly** - [What was the Abbasid caliphate?](https://islam.museum/en/questions/what-was-the-abbasid-caliphate/): The Abbasid Caliphate (750–1258) was the caliphate of the Banu al-Abbas from Baghdad. Its golden age was in learning, translation and trade, followed by successive kingdoms until the Mongols took Baghdad.

*Keyword search (BM25)*

1. **partly** - [Periods: from the Prophetic era to the Abbasids](https://university.islam.museum/en/courses/ISL101/09-02/): The Buyids entered Baghdad and the caliphs lost most of their real power; the Mongols took Baghdad and ended the caliphate there. An Abbasid line continued in Cairo from 659/1261.
2. **no** - [What was the Abbasid caliphate?](https://islam.museum/en/questions/what-was-the-abbasid-caliphate/): The Abbasid Caliphate (750–1258) was the caliphate of the Banu al-Abbas from Baghdad. Its golden age was in learning, translation and trade, followed by successive kingdoms until the Mongols took Baghdad.
3. **no** - [Three caliphates and the Buyids](https://university.islam.museum/en/courses/HIS201/07-04/): protect no one. The Abbasids. The Abbasid caliph in Baghdad remained the caliph acknowledged in most of the east: in Iraq, in western Iran, by the Samanids in Bukhara, and in most of Syria and Egypt.

### 23. (very complicated) What links the travels of pilgrims to Mecca with trade routes across the Sahara and the wealth of the kings of Mali?

*Word-table model*

1. **partly** - [The baseline: the Muslim world about 850/1450](https://university.islam.museum/en/courses/HIS501/01-04/): Once the points are marked, draw the routes. Draw each route as a line with a label, and note what it carried. Five are enough for this baseline. • The pilgrimage routes to Mecca. Caravans from Egypt and Syria crossed to the Hijaz overland, and pilgrims from West Africa travelled to Cairo and on, as Mansa Musa did in 724/1324; ...
2. **partly** - [Routes, goods and seasons of the desert](https://university.islam.museum/en/courses/CSP510/08-01/): It shows, in the report of a well-read geographer, that the kingdom lived partly on a levy on the trade across its boundary; that salt and copper were among the goods that crossed on the way in; that gold left the country; and that the king claimed the nuggets, which would keep the supply of gold in his hands and the value ...
3. **partly** - [Songhay and the scholars of Timbuktu](https://university.islam.museum/en/courses/HIS501/06-01/): West Africa south of the Sahara is a belt of grassland known in Arabic as the Sudan, from bilad al-sudan, the land of the black peoples. In the sources of this lesson the word does not mean the modern country of that name. The Niger river bends through this belt, and along its banks stood towns such as Gao, Timbuktu and Jenne. ...

*Keyword search (BM25)*

1. **partly** - [The city near the river](https://school.islam.museum/en/grades/8/islamic-history/the-city-near-the-river/): Timbuktu is a city in present-day Mali, on the southern edge of the Sahara desert, near the Niger River. The Islam Museum's record says it was thriving from the 11th century CE and became a great crossroads for trade and learning, linked to caravan routes across the desert.
2. **partly** - [Across the strait and across the desert](https://university.islam.museum/en/courses/HIS202/04-04/): • The gold that the party kings paid as parias, and that the Christian kings later sought in Maghrib ports, had in large part come across the desert. Sijilmasa remained a station of the gold route for centuries. Ibn Battuta, whom you met in lesson 1.3, bought camels there and set out with a caravan for Mali in 753/1352. The ...
3. **partly** - [Mansa Uli](https://islam.museum/en/person/mansa-uli/): Mansa Uli, also given as Wali, was a son of the founder of the kingdom of Mali. He extended his father's conquests and secured Mali's northern frontiers in the Sahara, which allowed him to make the pilgrimage to Mecca, passing through Cairo in the reign of Baybars, between 658/1260 and 676/1277. The Encyclopaedia of Islam notes ...

### 24. (very complicated) Which women across different centuries taught hadith to men who later became famous scholars?

*Word-table model*

1. **no** - [Women transmitters across the centuries](https://university.islam.museum/en/courses/HSP512/10-01/): Damascus.
2. **partly** - [Was learning institutional? Two views](https://university.islam.museum/en/courses/HIS301/06-04/): • in the first generations, women Companions, above all 'A'isha, were major transmitters; • in the following centuries, the number of women transmitters recorded declined, which Sayeed links to the professionalisation of hadith study and its long journeys; • from the fourth/tenth century onward, women's participation revived, ...
3. **partly** - [Biographical dictionaries and what they leave out](https://university.islam.museum/en/courses/HIS301/01-02/): The dictionaries record those their authors judged notable, by the standards of learned men of their time. Three kinds of people and activity are under-recorded: • Women. Women taught and transmitted, especially hadith, and some dictionaries include many of them; al-Sakhawi's volume on women and Asma Sayeed's study show this. ...

*Keyword search (BM25)*

1. **no** - [Women transmitters across the centuries](https://university.islam.museum/en/courses/HSP512/10-01/): Transmission became more specialised and travelling.
2. **partly** - [The licence, the teacher and women who taught](https://university.islam.museum/en/courses/EDU401/04-02/): A large biographical work of the later fifteenth century, al-Sakhawi's al-Daw' al-lami', gives its twelfth and final volume to women, which is a measure of how they were thought worth recording. Ibn 'Asakir (d. 571/1176) is reported to have had many women among his teachers. "Women taught" is a claim about hadith and related ...
3. **partly** - [Was learning institutional? Two views](https://university.islam.museum/en/courses/HIS301/06-04/): • in the first generations, women Companions, above all 'A'isha, were major transmitters; • in the following centuries, the number of women transmitters recorded declined, which Sayeed links to the professionalisation of hadith study and its long journeys; • from the fourth/tenth century onward, women's participation revived, ...

