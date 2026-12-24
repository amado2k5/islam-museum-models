# 24 example questions, all of them

The models return passages; they do not reason across several of them. Passages are shortened. The questions were written before any result was seen, and none was dropped or replaced.

| Level (6 questions each) | This model | Keyword search (BM25) |
|---|---|---|
| simple | first result: 4 yes, 1 partly, 1 no; a 'yes' somewhere in the top 3: 5 | first result: 2 yes, 0 partly, 4 no; a 'yes' somewhere in the top 3: 3 |
| medium | first result: 3 yes, 3 partly, 0 no; a 'yes' somewhere in the top 3: 6 | first result: 0 yes, 3 partly, 3 no; a 'yes' somewhere in the top 3: 2 |
| complex | first result: 1 yes, 3 partly, 2 no; a 'yes' somewhere in the top 3: 3 | first result: 3 yes, 0 partly, 3 no; a 'yes' somewhere in the top 3: 5 |
| very complicated | first result: 1 yes, 5 partly, 0 no; a 'yes' somewhere in the top 3: 4 | first result: 0 yes, 4 partly, 2 no; a 'yes' somewhere in the top 3: 0 |
| all | first result: 9 yes, 12 partly, 3 no; a 'yes' somewhere in the top 3: 18 | first result: 5 yes, 7 partly, 12 no; a 'yes' somewhere in the top 3: 10 |

The marking (yes / partly / no) was done by an AI (Claude) reading each passage, not by a person or a scholar. Wrong answers are left in.

### 1. (simple) In what year was the city of Baghdad founded?

*This model*

1. **yes** - [Baghdad](https://islam.museum/en/place/baghdad/): Baghdad is a city on the Tigris, founded by the Abbasid caliph al-Mansur in 762 CE and named by him Madinat al-Salam. The Turkish encyclopaedia of Islam calls it one of the important centres of history, learning and culture of the Islamic world and the seat of the caliphate from its foundation to the fall of the Abbasid state ...
2. **yes** - [A city after a change](https://school.islam.museum/en/grades/7/islamic-history/a-capital-on-the-tigris/): Al-Mansur founded Baghdad on the river Tigris. Work began in 762, which is 145 in the Hijri calendar. The palace, mosque and offices were finished by 763, and the Round City by 766. It was called Madinat al-Salam. It was built on the west bank, where a village called Baghdad had been. So the place already had a name and some ...
3. **yes** - [Who founded Baghdad?](https://school.islam.museum/en/grades/5/islamic-history/who-founded-baghdad/): The founder of Baghdad was Caliph al-Mansur. He had a new city built there. Work began in 145 AH, or 762 CE. He moved in by 146 AH, or 763. The Round City was finished in 149 AH, or 766.

*Keyword search (BM25)*

1. **no** - [Who founded Baghdad?](https://school.islam.museum/en/grades/5/islamic-history/who-founded-baghdad/): A village called Baghdad was there before. The new city's official name was Madinat al-Salam, which means City of Peace. Today we still call the city Baghdad.
2. **no** - [Ahmad in Baghdad: reports before opinion](https://university.islam.museum/en/courses/FIQ202/06-01/): The city. Baghdad had been founded by the caliph al-Mansur only about eighteen years before. It was the Abbasid capital, the largest city of its world, and the place where the jurists of Kufa now served as judges: Abu Yusuf, the chief judge of lesson 3.2, was at the height of his career when Ahmad was a boy. Ahmad was a ...
3. **no** - [One date, two cities](https://school.islam.museum/en/grades/7/islamic-history/one-date-two-cities/): The museum's record of Baghdad gives the founding by al-Mansur, the Round City, al-Rusafa and the later rebuilding of the mosque.

### 2. (simple) Who wrote the book al-Muqaddimah?

*This model*

1. **no** - [Two short books on principles and their authors](https://university.islam.museum/en/courses/QUR202/01-02/): • Ibn Taymiyya (661/1263 to 728/1328): born in Harran, a Hanbali jurist and theologian of Mamluk Damascus; contested and imprisoned; his student Ibn Kathir copied part of the Muqaddima into his own introduction. • The Muqaddima is short, in Arabic, written at a brother's request for general rules; its key pair is the ...
2. **partly** - [The man and the book](https://university.islam.museum/en/courses/SOC301/02-01/): The Arabic word muqaddima means introduction. Conventionally, the printed Muqaddima is the author's introductory essay together with Book One of the much larger Kitab al-'Ibar, a universal history of the Arabs, the Persians, the Berbers and others. Its full title begins Kitab al-'Ibar wa-diwan al-mubtada' wa-l-khabar; 'ibar ...
3. **no** - [The books: from al-Ramahurmuzi to Ibn al-Salah and after](https://university.islam.museum/en/courses/HAD201/01-02/): • The early critics practised the discipline before anyone wrote a book about it. • Al-Ramahurmuzi (d. 360/971) wrote what is usually counted as the first book on it; al-Hakim (d. 405/1014) divided it into numbered kinds; al-Khatib (d. 463/1071) wrote on almost every branch, including al-Kifaya. • Ibn al-Salah (d. 643/1245) ...

*Keyword search (BM25)*

1. **no** - [The books: from al-Ramahurmuzi to Ibn al-Salah and after](https://university.islam.museum/en/courses/HAD201/01-02/): He also wrote his own commentary on the poem and a set of notes defending and correcting the Muqaddima. • Al-Sakhawi (d. 902/1497) wrote Fath al-mughith, a full commentary on al-'Iraqi's Alfiyya. • Ibn Hajar (d. 852/1449) wrote al-Nukat, critical notes on the Muqaddima, and then something new: a short work of his own, the ...
2. **yes** - [Readers of Ibn Khaldun: Ottoman, colonial, modern](https://university.islam.museum/en/courses/CSP410/06-03/): A book does not have one life. Ibn Khaldun wrote the Muqaddima in 779/1377, and the book that readers meet today is not only what he wrote. It is also what an Ottoman statesman made of it in the seventeenth century, what a French orientalist made of its sections on the Berbers in the nineteenth, and what sociologists, ...
3. **no** - [Ibn Taymiyya's Muqaddima and Ibn Kathir: a programme applied](https://university.islam.museum/en/courses/QSP410/04-04/): Ibn Taymiyya of Damascus (d. 728/1328) wrote the Muqaddima in answer to a request, he says, for a statement of general principles that would help in understanding the Qur'an and in distinguishing true from false in what is reported about it. It is short, a few dozen pages in most editions, and it is not a commentary but a ...

### 3. (simple) When did Salah al-Din die?

*This model*

1. **partly** - [Deathbed, burial and estate of Salah al-Din](https://islam.museum/en/event/deathbed-and-estate-of-salah-al-din/): His state grew grave on the night of Wednesday, 27 Safar, and he sent for Shaykh Abu Ja'far, imam of the Kallasa, to spend the night with him reading the Qur'an and prompting him with the declaration of faith. The shaykh related that he was reciting to him while he was in the throes and read a verse that God knows the unseen ...
2. **yes** - [Ayyubid dynasty](https://islam.museum/en/polity/ayyubid-dynasty/): With almost his entire force of some 12,000 horsemen he won the victory of Hattin in 583/1187, and in the following months most of the Christian territories fell. He also built up a Mediterranean fleet on Fatimid lines and ran offensives against the nearest Frankish ports. Finance was his weak point: he and al-Aziz lived on ...
3. **no** - [Jalal al-Din Rumi](https://islam.museum/en/person/jalal-al-din-rumi/): In 647/1249 Rumi announced that Shams had appeared again in one of his disciples, the Konya goldsmith Salah al-Din Zarkub, unlettered but handsome and pleasant. He made him his deputy and the superior of the other disciples, wishing to withdraw from the offices of shaykh and preacher. The disciples, who had known him since ...

*Keyword search (BM25)*

1. **no** - [al-Malik al-Zahir Ghiyath al-Din Ghazi ibn Salah al-Din](https://islam.museum/en/person/al-malik-al-zahir-ghazi/): Salah al-Din's son; Aleppo settled for him in 589.
2. **no** - [al-Malik al-Afdal Nur al-Din Ali ibn Salah al-Din](https://islam.museum/en/person/al-malik-al-afdal-ali/): Salah al-Din's son; Damascus settled for him in 589.
3. **no** - [Salah al-Din Mosque, Sanaa](https://islam.museum/en/building/salah-al-din-mosque-sanaa/): The Salah al-Din Mosque, Sanaa, the historic monument.

### 4. (simple) What is the name of the first wife of the Prophet Muhammad?

*This model*

1. **yes** - [Khadija bint Khuwaylid](https://islam.museum/en/person/khadija/): Khadija bint Khuwaylid ibn Asad ibn Abd al-Uzza ibn Qusayy, of Asad, of Quraysh, was the Prophet's wife and the first woman he married. In Mecca she was a merchant of standing and wealth who hired men to trade with her goods. When she heard of the truthfulness, trustworthiness and noble character of Muhammad, she offered him a ...
2. **yes** - [Mothers of the Believers](https://islam.museum/en/group/mothers-of-the-believers/): The Prophet married Khadija bint Khuwaylid when he was twenty-five and she forty — the first woman he married; he took no other wife while she lived, and had sons and daughters by her. The Prophet was distinguished from his umma by the licence to marry more than four wives for many purposes; the women he contracted numbered ...
3. **partly** - [The Women Around the Prophet: Twelve Lives](https://islam.museum/en/exhibits/path-women-around-the-prophet/): • Khadija: Khadija bint Khuwaylid: the beginning. In the account, the first to believe. • Umm Ayman: Umm Ayman Baraka bint Tha'laba: she who cared for the Prophet when he was young. • Sumayya bint Khayyat: Sumayya bint Khayyat: she who held firm under torture in Mecca. • Asma bint Umays: Asma bint Umays: she emigrated to ...

*Keyword search (BM25)*

1. **yes** - [Khadija bint Khuwaylid](https://islam.museum/en/person/khadija/): A wealthy Meccan merchant who was the Prophet Muhammad's first wife and, in tradition, the first person to believe in his message. Usd al-Ghaba's entry on her (no. 6877) identifies her as the Prophet's wife and the first woman he married, and reports a group counting her the first of God's creation to embrace Islam by consensus ...
2. **yes** - [The wives of the Prophet](https://islam.museum/en/figure/prophet-wives/): The books count eleven wives whom the Prophet married and consummated; nine survived him and were named the Mothers of the Believers — Khadija was the first of them and his only wife in the first years of his marriage.
3. **partly** - [Words that steady](https://school.islam.museum/en/grades/6/islamic-studies/words-that-steady/): A report in Sahih al-Bukhari (number 3), narrated by Aishah, tells how revelation first came to Prophet Muhammad. It says he told his wife Khadijah what had happened, and that he feared for himself. She answered, with an oath by Allah, that Allah would never disgrace him. Then she named things he did for other people.

### 5. (simple) In which city did the historian Ibn Khaldun die?

*This model*

1. **yes** - [The opening of the Muqaddima: the errors of historians](https://university.islam.museum/en/courses/CSP410/06-01/): Ibn Khaldun (d. 808/1406) was born in Tunis and died in Cairo, and he wrote the Muqaddima in 779/1377 in a castle retreat in the western Maghrib, as the introduction to a history that he called the Kitab al-'Ibar (lesson 6.2 reads that history). Earlier courses met him as a thinker about society. This module meets him as a ...
2. **yes** - [Ibn Khaldun](https://islam.museum/en/person/ibn-khaldun/): Yeomans writes that Ibn Khaldun, born in Tunis, served the courts of Fez, Granada, Tlemcen and Tunis before settling in Cairo, and met the great figures of his day, among them Tamerlane, for whom he wrote a brief history of North Africa. He counts him the first historian to develop a sociological explanation of history, ...
3. **no** - [The man and the book](https://university.islam.museum/en/courses/SOC301/02-01/): 'Abd al-Rahman ibn Muhammad ibn Khaldun was born in Tunis on 1 Ramadan 732, 27 May 1332. His family traced its origin to southern Arabia and had lived for centuries in Seville, in al-Andalus, holding high office, before moving to North Africa in the seventh/thirteenth century as the Christian kingdoms advanced. He received the ...

*Keyword search (BM25)*

1. **no** - [Ibn Khaldun on the kinds of science](https://university.islam.museum/en/courses/HIS301/04-03/): What makes chapter 6 unusual among classifications is that it is also a history. For each science Ibn Khaldun tells how it began, who its founders were, what its main books are, and how it stood in his own day. He says, for example, that the sciences flourished in the East, in Iraq, Khurasan and Transoxania, and in Egypt in his ...
2. **no** - [Ibn Khaldun on the earlier and later method](https://university.islam.museum/en/courses/TSP510/01-02/): Ibn Khaldun was a Maliki judge and historian of North African origin, writing in the late eighth/fourteenth century. His Muqaddima surveys the sciences of his time as a historian of civilisation, and his account of kalam should be read in that light: as a historian's survey, not as a theologian's handbook.
3. **no** - [al-Sadid b. Makki al-Dimashqi](https://islam.museum/en/person/al-sadid-ibn-makki/): The last companion of hafiz Ibn Asakir to die (Safar 652, aged 89) — sole transmitter also from Ibn al-Khaldun the elder.

### 6. (simple) Who built the Alhambra palace?

*This model*

1. **yes** - [The Maghrib and al-Andalus](https://university.islam.museum/en/courses/ART301/08-03/): The Alhambra, "the red one", is a fortified palace city on a hill above Granada, the seat of the Nasrid dynasty, the last Muslim dynasty of al-Andalus, until 1492. Its best-known palaces date from the fourteenth century, in outline: • the Comares palace, associated with Yusuf I and Muhammad V, with the long Court of the ...
2. **yes** - [The Alhambra](https://islam.museum/en/building/alhambra/): The present palaces form two groups round two courts whose main axes are perpendicular. The Cuarto de Comares, with its vestibule, the Mechouar and a small patio, was built by Yusuf I. The Cuarto de los Leones was built by Muhammad V, whose two reigns the article dates 755-9/1354-8 and 769-94/1368-92. Older baths and a mosque ...
3. **no** - [al-Andalus](https://islam.museum/en/place/al-andalus/): The Almohads, with their austerity, reduced ornament to simple lines on plain grounds; the Great Mosque of Seville, completed under Ya'qub al-Mansur (572-594/1176-1198), suggests richer decoration in Spain, and the Torre del Oro in Seville (617/1220-21) is the first known glazed ceramic exterior decoration in Spain. The last ...

*Keyword search (BM25)*

1. **yes** - [The Alhambra](https://islam.museum/en/building/alhambra/): The Alhambra became the palace and first capital of the Banu Nasr. Yusuf I, al-Ghani bi-llah, built its fine palaces, which al-Maqqari describes as the centre of their rule and the crowning of their buildings.
2. **yes** - [Nasrid Palaces, Alhambra](https://islam.museum/en/building/nasrid-palaces-alhambra/): Its walls enclosed a fortress, baths, mosques, industries, and a number of palaces and gardens. The extant palaces are the Partal Palace built under Muhammad III, the Palace of the Myrtles built under Isma'il I, Yusuf I and Muhammad V, and the Palace of the Lions built under Muhammad V.
3. **no** - [Partal Palace, Alhambra](https://islam.museum/en/building/partal-palace/): The Partal Palace of the Alhambra, the oldest Nasrid palace with its pool and portico.

### 7. (medium) Why do Muslims fast during Ramadan?

*This model*

1. **partly** - [Why do Muslims fast in Ramadan?](https://islam.museum/en/questions/why-fast-in-ramadan/): Fasting is abstaining from food, drink and all other things that break the fast, from dawn until sunset. This act of worship has social and spiritual dimensions, such as charity and night prayer, which the entry Fasting in Ramadan explains.
2. **yes** - [The month that moves](https://school.islam.museum/en/grades/6/islamic-studies/the-month-that-moves/): In Ramadan, Muslims who fast go without food and drink from dawn until sunset. Hunger is not the purpose. Verse 183 gives the purpose. Its English says "ward off (evil)": to guard yourself against wrong. Many teachers explain this as becoming mindful of Allah: a person who can say no to food and drink for a time, for Allah's ...
3. **partly** - [Fasting in Ramadan](https://islam.museum/en/practice/sawm-ramadan/): Fasting through the month of Ramadan, one of the five pillars of Islam. The Qur'an prescribes it and says that whoever witnesses the month should fast it, with a number of other days for the sick and the traveller. The fast means abstaining from food, drink and marital relations from dawn to sunset, and reading the Qur'an and ...

*Keyword search (BM25)*

1. **partly** - [Fasting in Ramadan](https://islam.museum/en/practice/sawm-ramadan/): Fasting in Ramadan is a duty. Muslims abstain from food and drink from dawn to sunset.
2. **no** - [The prescription of the Ramadan fast](https://islam.museum/en/event/fasting-of-ramadan-prescribed/): The fast of the month of Ramadan was prescribed for the Muslims of Medina in the second year after the Hijra.
3. **partly** - [What is the month of Ramadan?](https://islam.museum/en/questions/what-is-ramadan/): Ramadan is the ninth month of the Hijri year, in which fasting is obligatory. Its details are in the entry on fasting Ramadan. Al-Baqara 185 mentions that this is the month in which the Quran was revealed. From here the month is linked to both reading and fasting. Fasting itself is one of the five pillars of Islam. We have ...

### 8. (medium) How did paper making reach the Muslim world?

*This model*

1. **yes** - [The coming of paper](https://university.islam.museum/en/courses/MSP510/03-01/): • A tradition reported by al-Tha'alibi links paper-making in Samarkand to prisoners taken at Talas in 133/751. • Bloom notes the source is late and paper was known earlier in Central Asia. • Makers in the Islamic lands relied heavily on rags, a different emphasis from China's. • Paper spread from Baghdad to Syria, Egypt, the ...
2. **partly** - [Establishing papermaking in Baghdad](https://islam.museum/en/invention/baghdad-papermaking/): Writing materials included stone, wood, metal and bone tablets, papyrus and prepared skins, with methods of preparation unlike forming paper from fibers suspended in water. Paper's arrival did not mean every older material disappeared overnight: Bloom describes Iranian Muslims initially adopting it for records and only ...
3. **no** - [Paper](https://university.islam.museum/en/courses/HIS301/02-03/): Arabic sources and surviving sheets show the method in outline. Paper in the Islamic lands was made mostly from rags of linen and hemp, beaten to a pulp, rather than from the bark fibres used in China. The pulp was formed into sheets on a mould, dried, and then sized with starch and burnished with a smooth stone to give a hard ...

*Keyword search (BM25)*

1. **partly** - [Paper at Samarkand](https://school.islam.museum/en/grades/5/islamic-history/paper-at-samarkand/): A historian of today, Jonathan Bloom, doubts this story. He says paper was already known in Central Asia before. So we are not sure how paper-making reached Samarkand.
2. **yes** - [The frontier: Talas, the Turks and the roads east](https://university.islam.museum/en/courses/HIS201/08-04/): The story and its source. The story that paper reached the Muslim world through prisoners taken in this campaign goes back, in Arabic, to al-Tha'alibi, who died in 429/1038. In a book on the specialities of lands and cities he praises the paper of Samarqand and quotes an earlier book of routes and kingdoms for the report that ...
3. **no** - [Three kinds of reading: skimming, studying, looking up](https://university.islam.museum/en/courses/BRG002/01-01/): You are given a chapter of thirty pages on the history of paper in the Islamic world. Your assignment asks one question: when did paper-making reach Baghdad, and why did it matter for books? Choose how to read. • Ask what the task needs. Reason: the assignment asks one specific question, not for the whole chapter. • Skim the ...

### 9. (medium) What is the difference between a hadith and a verse of the Quran?

*This model*

1. **yes** - [A report or a verse?](https://school.islam.museum/en/grades/5/hadith/a-report-or-a-verse/): Muslims believe the Qur'an is the word of Allah. It is divided into surahs, and each surah has numbered verses. A hadith is different. It is a report about something Prophet Muhammad said, did or accepted. People passed reports on, and scholars gathered them into written collections.
2. **no** - [Names, dates and Arabic terms on the page](https://university.islam.museum/en/courses/BRG005/05-03/): The programme uses the verse numbering of most modern printed copies, which the museum's pages also follow. Older and some regional copies divide a few verses differently, so the same verse can carry a slightly different number there; if you use such a copy, say so. The hadith. Refer to a hadith by its collection and, where ...
3. **yes** - [What is Islam?](https://islam.museum/en/questions/what-is-islam/): Muslims believe that the Quran is God’s speech revealed to Muhammad. A hadith is a report. A report about the Prophet might record something he said, something he did or something he approved. Prayer offers a way to see the difference. Quran 2:43 directs believers to pray and give zakat. In a report preserved by al-Bukhari, ...

*Keyword search (BM25)*

1. **no** - [Names, dates and Arabic terms on the page](https://university.islam.museum/en/courses/BRG005/05-03/): The programme uses the verse numbering of most modern printed copies, which the museum's pages also follow. Older and some regional copies divide a few verses differently, so the same verse can carry a slightly different number there; if you use such a copy, say so. The hadith. Refer to a hadith by its collection and, where ...
2. **no** - [Ibn Kathir on al-Fatiha](https://university.islam.museum/en/courses/QUR301/05-01/): You have read al-Tabari on quran:1:5 to quran:1:7 in lesson 3.2. Now you read Ibn Kathir on the same verses. Because you already know what al-Tabari reports and prefers, the differences become visible: what Ibn Kathir selects from al-Tabari, what he adds (above all verses and hadith with their collections), where he criticises ...
3. **no** - [What comparative commentary is](https://university.islam.museum/en/courses/QSP512/01-01/): al-Farmawi defines comparative commentary, in substance, as setting side by side what has been said about a verse or passage. He then lists the things that may be compared. Check his wording in your edition; in substance, the comparison may be: • between verses of the Qur'an that resemble each other in wording or subject but ...

### 10. (medium) How did scholars check whether a report about the Prophet was reliable?

*This model*

1. **yes** - [Why the chain was demanded: the early statements](https://university.islam.museum/en/courses/HAD101/03-03/): A chain turns a report into something that can be examined. A later scholar can check: • Who each transmitter was, by finding him in the biographical dictionaries (lesson 3.2). • Whether each was reliable, by the judgments recorded of him: his uprightness and the accuracy of his memory or his writing. • Whether the chain is ...
2. **yes** - [How a report is accepted](https://theory.islam.museum/steps/h15/): News about what the Prophet said or did is a claim like any other, so it is checked before it is acted on: who carried it, whether they were honest and accurate, whether the line of carriers is unbroken, and whether the content can stand. A report carried by very many independent people gives knowledge; most reports are carried ...
3. **partly** - [Ibn al-Jawzi on preachers and storytellers](https://university.islam.museum/en/courses/EDU401/11-01/): The report belongs to the long concern, in the early community, about what is attributed to the Prophet. You are not asked here to grade any report. You are asked to see that carefulness over what is passed on is an old and widely held value. In SKL101 you learned the practical side: to find a quotation in a named work, to name ...

*Keyword search (BM25)*

1. **no** - [The grammarians' evidence](https://university.islam.museum/en/courses/ASP410/01-02/): No scholar's position here is a judgment on the saying itself. Hadith scholars grade a report for its reliability as a report, and the grammarians' question is a different one, about whether the words have been preserved as spoken. The lesson does not grade any saying.
2. **yes** - [Why the chain was demanded: the early statements](https://university.islam.museum/en/courses/HAD101/03-03/): A chain turns a report into something that can be examined. A later scholar can check: • Who each transmitter was, by finding him in the biographical dictionaries (lesson 3.2). • Whether each was reliable, by the judgments recorded of him: his uprightness and the accuracy of his memory or his writing. • Whether the chain is ...
3. **no** - [Hadith, khabar, athar: the words](https://university.islam.museum/en/courses/HAD101/01-01/): check which of these words the scholar uses, and whether he means the Prophet's reports alone. A sentence that says "the hadith scholars classify athar as..." without naming the scholar is too vague to be checked.

### 11. (medium) Why did the Abbasids overthrow the Umayyads?

*This model*

1. **partly** - [Periods: from the Prophetic era to the Abbasids](https://university.islam.museum/en/courses/ISL101/09-02/): The Abbasids descended from al-'Abbas, an uncle of the Prophet. A revolution that began in Khurasan, in the north-east of Iran, overthrew the Umayyads in 132/750. The second Abbasid caliph, al-Mansur, founded Baghdad in 145/762, and the centre of the Muslim world moved from Syria to Iraq. The label "Abbasid" covers five ...
2. **no** - [One change, not every change](https://school.islam.museum/en/grades/7/islamic-history/the-change-of-750/): The Umayyad caliphate ruled from 661 to 750. It was centred in Syria, and its capital was Damascus. The Abbasid movement was directed from the town of Kufa and aimed at Khurasan. In 750, which is 132 in the Hijri calendar, the Abbasids replaced the Umayyads as caliphs. This lesson does not tell the story of how that happened. ...
3. **yes** - [Abbasid Caliphate](https://islam.museum/en/polity/abbasid-caliphate/): His appeal was chiefly to the Persian mawali, though he also won Yemeni Arabs, and the article reads the black flags he raised as a messianic signal. By Ramadan 129/May-June 747 Abu Muslim was ready to act. The article describes Khurasan as a well-chosen ground: its Persian population resented Umayyad inequalities, and the Arab ...

*Keyword search (BM25)*

1. **partly** - [Juday al-Kirmani](https://islam.museum/en/person/juday-al-kirmani/): Abu Muslim cooperated with Judai', then with his son Ali, and with Shayban al-Harurî, to overthrow the Umayyads. Then he sowed discord between the Umayyad governor and the tribal chiefs, and got rid of Shayban and the two sons of Judai', Ali and Uthman.
2. **no** - [Amir (commander, governor, prince in Islamic history)](https://islam.museum/en/concept/amir/): The Abbasids made the amirs members of the bureaucracy, and the Caliph was still considered the source of political authority. Later, when the Buwayhids held the caliph and made him their pensioner, appointed wazirs and interfered with the succession, only the people's belief that the caliph was the source of authority kept ...
3. **no** - [Umayyads of Córdoba](https://islam.museum/en/group/umayyads-of-cordoba/): The Umayyads of Cordoba are the branch of the Umayyad house that established its rule in Cordoba after the Abbasids overcame the family in the East; Ibn Khaldun devotes to them in the Ibar a chapter headed "the account of the state of the Umayyads in al-Andalus among this class who contested the Abbasid call, the beginning of ...

### 12. (medium) What is the difference between the Hanafi and the Maliki schools of law?

*This model*

1. **partly** - [Four schools, four primers](https://university.islam.museum/en/courses/FIQ101/01-01/): Each school takes its name from a founding jurist, and each was built up by generations of students after him: • the Hanafi school, from Abu Hanifa (d. 150/767) of Kufa, with his students Abu Yusuf and Muhammad al-Shaybani; • the Maliki school, from Malik ibn Anas (d. 179/795) of Medina; • the Shafi'i school, from Muhammad ibn ...
2. **yes** - [Synthesis and review](https://university.islam.museum/en/courses/FSP510/12-04/): The objective asks you to recall the works and characteristic positions of each school without notes. Write from memory, then check against your notes. • Hanafi: works of al-Dabusi, al-Bazdawi, al-Sarakhsi; positions: the general expression is definitive; addition to the text is abrogation; fard and wajib distinguished; the ...
3. **no** - [Four schools on one map and one timeline](https://university.islam.museum/en/courses/FIQ202/06-04/): Entry: all four schools, the Shafi'is the largest, with a chief judge for each. Reason: Cairo is the one place where the eighth-century map holds all four. • Fourteenth century. The Ottomans, who ruled Egypt from 923/1517, made the Hanafi school the school of their courts; modern accounts describe Egyptian family law as resting ...

*Keyword search (BM25)*

1. **no** - [Four schools on one map and one timeline](https://university.islam.museum/en/courses/FIQ202/06-04/): Entry: all four schools, the Shafi'is the largest, with a chief judge for each. Reason: Cairo is the one place where the eighth-century map holds all four. • Fourteenth century. The Ottomans, who ruled Egypt from 923/1517, made the Hanafi school the school of their courts; modern accounts describe Egyptian family law as resting ...
2. **partly** - [Ta'ati (exchange by deed without offer and acceptance)](https://islam.museum/en/concept/tacatti-exchange-by-deed/): The jurists differ on whether a sale by exchange is valid: the Hanafis, Malikis and Hanbalis allow it, and so does one Shafii view; the Shafii school requires the spoken formula. A third Shafii view allows exchange in trifling things. Two forms: the first without any speech or gesture, lawful for the Hanafis, Malikis and ...
3. **no** - [Sharia, fiqh and the schools of law](https://university.islam.museum/en/courses/BRG004/04-01/): Hanafi, Maliki, Shafi'i and Hanbali.

### 13. (complex) the man who travelled for almost thirty years from Morocco to China and dictated his journey afterwards

*This model*

1. **partly** - [Reading a travel account with care](https://university.islam.museum/en/courses/HIS202/01-03/): He left in Rajab 725, June 1325, and reached Fez in 750/1349.
2. **partly** - [One scholar's journeys charted](https://university.islam.museum/en/courses/HIS202/10-04/): They agree on most dates, places and posts; they differ on when he went to Fez and on his conduct as judge.
3. **partly** - [A guided narrative](https://university.islam.museum/en/courses/HIS202/12-02/): Received at court in 734/1334 and later given gold and three ships by the sultan, he sailed to Hormuz and built a great house, but about 748/1347 Ibn Battuta found him ruined in Shiraz.

*Keyword search (BM25)*

1. **yes** - [Ibn Battuta, Muhammad ibn Abd Allah](https://islam.museum/en/person/ibn-battuta-muhammad/): Muhammad ibn Battuta was a Moroccan traveler who began his journey from Tangier to perform the Hajj, traveling across the Islamic world and beyond for nearly thirty years. He visited Mecca, Egypt, Africa, Persia, India, the Maldives, and China, dictating his famous travelogue describing peoples, cultures, and traditions.
2. **yes** - [What a rihla is and how it was made](https://university.islam.museum/en/courses/CSP510/03-01/): Open a translation of Ibn Battuta and the first word you meet in the story is "I". I set out from Tangier, I entered Damascus, I met the sultan. It feels like a diary. But the man who is "I" did not write the book. He dictated it, years after the last journey, to a court secretary, at the order of a king, in Fez, some thirty ...
3. **partly** - [Born, travelled, reached, dictated](https://school.islam.museum/en/grades/8/arabic/he-was-born-and-he-travelled/): His account also says b-china That is what the account says; historians dispute whether he made that journey, so a label should not state it as fact.

### 14. (complex) a building in India that a grieving emperor raised over the grave of his wife

*This model*

1. **no** - [A widow's tomb for an emperor](https://school.islam.museum/en/grades/10/islamic-history/humayun-tomb-patron-and-design/): a garden divided into four parts
2. **partly** - [Bibi Ka Maqbara](https://islam.museum/en/building/bibi-ka-maqbara/): The tomb stands at Aurangabad, Aurangzeb's southern capital in the Deccan. Brookes describes it as "a rather weak copy based on the design of the Taj Mahal," constructed largely in plaster, creating an unrestful effect at odds with the point of a tomb building, in a reign when the exchequer had been depleted by Shah Jahan's ...
3. **yes** - [Agra](https://islam.museum/en/place/agra/): The tomb of Akbar at Sikandara was built in Jahangir's reign on a site Akbar chose himself, in five diminishing terraces. The tomb of I'timad al-Dawla, built by his daughter Nur Jahan and completed in 1628, is the first large building in India built wholly of marble. The Taj Mahal was built by Shah Jahan for Mumtaz Mahal ...

*Keyword search (BM25)*

1. **no** - [Nawadir Juha al-Kubra, p. 74 — 'He Grieved for His Donkey but Not for His Wife'](https://islam.museum/en/passage/nawadir-juha-161/): After his wife dies Juha grieves little, but grieves hard when his donkey dies; asked why, he says the neighbours promised him a better wife, but nobody came to console him about the donkey.
2. **yes** - [Safavid Isfahan and Mughal India](https://university.islam.museum/en/courses/ART301/09-03/): The Taj Mahal in Agra was begun in 1041/1632 by the emperor Shah Jahan as the tomb of his wife Mumtaz Mahal, who died in Building went on in stages: the start of work, the completion of the mausoleum and the completion of the whole complex fall in different years, which Koch sets out from the court chronicles; give each with ...
3. **no** - [Mughal women and the rulers of Bhopal](https://university.islam.museum/en/courses/CSP511/08-04/): A gold coin of the early seventeenth century carries two names. One is the emperor's. The other, on a coin struck by his order, is the name of his wife. Elsewhere, in the nineteenth century, a small princely state in central India is governed by one woman after another, one of whom writes an account of her pilgrimage that is ...

### 15. (complex) giving a fixed share of your savings to people in need every year

*This model*

1. **partly** - [Five actions](https://school.islam.museum/en/grades/6/hadith/five-actions/): a share of certain kinds of wealth that must be given when set conditions are met, to people in need and others the Qur'an names
2. **no** - [Giving for others](https://school.islam.museum/en/grades/1/islamic-studies/giving-for-others/): a kind gift or help to others
3. **no** - [Food for someone in need](https://school.islam.museum/en/grades/3/quran/why-feed-the-needy/): to ask others warmly to do something good

*Keyword search (BM25)*

1. **no** - [Fixed charge or share of the crop](https://university.islam.museum/en/courses/ESP511/02-03/): • Compute the harvests. 50 times 12, 8 and 2 gives 600, 400 and 100 measures. Reason: every later figure rests on the total harvest. • Compute the fixed charge. 50 jaribs at 2 measures gives 100 measures in every year. Reason: a fixed charge does not depend on the harvest, though the village may not be able to pay it. • Compute ...
2. **no** - [Saving and interest](https://islam.museum/en/course/ca-on-g6-math-f-2/): On saving wealth beyond one's needs once its zakat is paid, the encyclopaedia records a difference in its entry on saving. The majority permit it, citing the saying of Sa'd ibn Abi Waqqas that leaving one's heirs wealthy is better than leaving them dependent on people. Abu Dharr al-Ghifari held that saving surplus beyond one's ...
3. **no** - [Idkhar (saving and storing wealth: the state's reserves, individuals' savings, zakat and hoarding)](https://islam.museum/en/concept/idkhar-fiqh/): The ruling depends on the motive. Saving that withholds what harms people for profit falls under stockpiling; saving to secure one's own needs and those of one's household is lawful saving. The jurists agree that saving is permitted in general, without a time limit for the majority, and that is the preferred view of the ...

### 16. (complex) the night when revelation is said to have first come down, searched for near the end of the fasting month

*This model*

1. **partly** - [The first revelation](https://islam.museum/en/event/first-revelation/): The descent of Jibril upon the Prophet in the cave of Hira with the opening verses of surat al-Alaq, on the night of Monday 21 Ramadan in the book's preferred reckoning, corresponding to 10 August 610 CE, when the Prophet was forty lunar years, six months and twelve days old. The Encyclopaedia of Islam summarises the Muslim ...
2. **no** - [Qur'an 2:187](https://islam.museum/en/passage/quran-2-187/): He relates from 'Umar, from the Prophet: "when the night comes on and the day goes and the sun has set, the fasting person has broken the fast". From 'Abd Allah ibn Abi Awfa: we were with the Prophet on a journey while he was fasting, and when the sun set he told a man "get down and mix a drink for me"; they said "if only you ...
3. **yes** - [The descent: all at once and in portions](https://university.islam.museum/en/courses/QUR201/02-03/): Set the three verses side by side: Most commentators take the "blessed night" of 44:3 to be the same as the Night of Decree of 97:1, and that night to fall in Ramadan, which joins the three verses into one statement: the Qur'an was revealed on a night in Ramadan. Now set beside them two other facts. The reports, as you saw in ...

*Keyword search (BM25)*

1. **no** - [Why people fast](https://islam.museum/en/course/ca-on-g12-hfa4u-c-4/): The Encyclopaedia of Islam gives two accounts of where the Ramadan fast comes from. The first is the Muslim tradition as the article reports it: according to reliable Muslim tradition, the article says, a revelation in the year 2/623-4 ended the obligation of the fast of Ashura by instituting the fast of Ramadan. The article ...
2. **yes** - [Ramadan (the ninth month: the month of the Qur'an, the fast and the Night of Power)](https://islam.museum/en/concept/ramadan-month/): Ramadan is the ninth and noblest month; its fast was imposed in Sha'ban of the second year of the hijra. In it the Qur'an was sent down and in it is the Night of Power, better than a thousand months. It is the month of patience and the Qur'an.
3. **no** - [The year: Ramadan, the pilgrimage and the two festivals](https://university.islam.museum/en/courses/BRG004/02-03/): Ramadan is the ninth month, the month of fasting (lesson 2.1). Muslims who observe the fast abstain from dawn to sunset each day of the month; who is excused is studied in FIQ101. It is also remembered as the month in which, in Muslim belief, the revelation of the Qur'an began; the night associated with that beginning is called ...

### 17. (complex) a woman in Fez who used her inheritance to build a mosque that became a place of learning

*This model*

1. **yes** - [A founding story and its source: the Qarawiyyin](https://university.islam.museum/en/courses/CSP511/04-04/): That Fatima al-Fihriyya, of a family from Qayrawan, built the mosque in Fez in 245/859, and that her sister Maryam built the mosque of the Andalusians.
2. **yes** - [Heroes of Generosity](https://islam.museum/en/exhibits/hero-generosity/): Fatima al-Fihri gave her entire inheritance and built in Fez the mosque of al-Qarawiyyin around 859 CE — a mosque and school that became, over the centuries, among the oldest continuously working institutions of learning in the Islamic world.
3. **yes** - [Fatima al-Fihri](https://islam.museum/en/person/fatima-al-fihri/): Fatima al-Fihri inherited a wide fortune and spent none of it on house or jewels; she set the whole of it aside for a mosque and a school where people would still be learning centuries later. So one woman's inheritance in Fez became al-Qarawiyyin, remembered as among the oldest continuously working institutions of learning in ...

*Keyword search (BM25)*

1. **yes** - [Heroes of Generosity](https://islam.museum/en/exhibits/hero-generosity/): Fatima al-Fihri gave her entire inheritance and built in Fez the mosque of al-Qarawiyyin around 859 CE — a mosque and school that became, over the centuries, among the oldest continuously working institutions of learning in the Islamic world.
2. **yes** - [Fatima al-Fihri](https://islam.museum/en/person/fatima-al-fihri/): Fatima al-Fihri inherited a wide fortune and spent none of it on house or jewels; she set the whole of it aside for a mosque and a school where people would still be learning centuries later. So one woman's inheritance in Fez became al-Qarawiyyin, remembered as among the oldest continuously working institutions of learning in ...
3. **yes** - [A founding story and its source: the Qarawiyyin](https://university.islam.museum/en/courses/CSP511/04-04/): The account of the foundation, in the form that the later Arabic sources and the modern retellings give it, runs in outline as follows. A man named Muhammad al-Fihri, whose family had come to Fez from Qayrawan in Tunisia, left property to his two daughters, Fatima and Maryam. Fatima, the tradition says, used her inheritance to ...

### 18. (complex) the scholar from central Asia whose name gave us the word for a step by step method of calculation

*This model*

1. **no** - [After al-Khwarizmi](https://university.islam.museum/en/courses/SCI301/04-01/): Al-Karaji's.
2. **no** - [Into Latin: translators and Fibonacci](https://university.islam.museum/en/courses/SSP410/12-02/): In substance, that he was taught at Bugia in North Africa, where his father worked for the Pisan merchants, and then studied methods elsewhere.
3. **no** - [The Key to Arithmetic: plan and decimal fractions](https://university.islam.museum/en/courses/SSP410/10-01/): In 830/1427; the sources place his working life at the court and observatory of Ulugh Beg in Samarqand.

*Keyword search (BM25)*

1. **yes** - [Whole numbers, and a calm start](https://university.islam.museum/en/courses/BRG006/01-01/): That the place-value numerals and the written methods of calculation you use today have a long history, passing from India through Arabic writers such as al-Khwarizmi to Europe. The word has changed its meaning on the way: medieval algorism meant calculating with the Indian numerals, while a modern algorithm is any fixed set of ...
2. **no** - [Calculations on a fictional shop](https://university.islam.museum/en/courses/FIQ201/06-04/): Then, for a second school, go back to step 3 only, and mark every line whose decision changes. The steps after it follow mechanically.
3. **no** - [A guided comparison on one question](https://university.islam.museum/en/courses/THE201/12-02/): Lesson 12.1 gave you a method in four steps. This workshop runs it once, completely, on one of the four questions of the assignment, so that you can see what each step produces and how long it takes. The question is the one module 10 studied: what is faith, and are works part of it? It was chosen for practice because the texts ...

### 19. (very complicated) How did knowledge of medicine move from Greek texts to scholars in Baghdad and later to universities in Europe through Spain?

*This model*

1. **partly** - [Into Latin: Toledo and other routes](https://university.islam.museum/en/courses/HIS301/10-01/): The translations changed teaching in the new universities, but differently in each place and field. At Paris, the reading of Aristotle's works on nature was forbidden in 1210 and again in the statutes of 1215, before the arts faculty prescribed them in 1255; other universities, such as Oxford, had no such ban. Aristotle was ...
2. **partly** - [al-Ruhawi's conduct of the physician](https://university.islam.museum/en/courses/ETH401/04-01/): Where did al-Ruhawi's ideas come from? The honest answer is that many came from outside Islam's own scriptural sources, and that this was normal. From the second/eighth century onward, and especially in the third/ninth, a great movement of translation brought Greek writing on medicine, philosophy and science into Syriac and ...
3. **partly** - [The Canon of Medicine](https://islam.museum/en/work/al-qanun-fi-al-tibb/): In the West, the article says, some physicians learned Arabic in order to read him. Its first known traces are in the Danish royal physician Henrik Harpestraeng, who died in 1244, and Arnold of Villeneuve translated the treatise on diseases of the heart.

*Keyword search (BM25)*

1. **partly** - [Gerard of Cremona](https://islam.museum/en/person/gerard-of-cremona/): The article on Orientalists describes a group of scholars who devoted themselves to translating from Arabic into Latin for over two centuries. Some came from outside Spain, and Jewish scholars played a role the article compares with that of the Nestorian scholars in the earlier Baghdad translation movement. The texts sought ...
2. **partly** - [Three communities under the caliphs](https://university.islam.museum/en/courses/CMP401/05-02/): Christians of the three communities took a leading part in the movement that translated Greek, Syriac and Persian books into Arabic. HIS301, the course on how knowledge moved, studies the movement in detail, and a paragraph is enough here. Syriac-speaking Christians had long studied Greek philosophy and medicine in their own ...
3. **partly** - [The translation movement of Baghdad](https://university.islam.museum/en/courses/ASP512/02-01/): Between the middle of the second Islamic century (the eighth century CE) and the end of the fourth (the tenth), scholars working in and around Baghdad translated into Arabic a very large body of Greek texts: medicine, mathematics, astronomy, astrology, logic, natural philosophy, ethics, metaphysics, geometry, mechanics and ...

### 20. (very complicated) Which scholars from Bukhara, Nishapur and Baghdad in the ninth century collected hadith, and who taught them?

*This model*

1. **partly** - [Makka, Yemen and Nishapur: three local traditions](https://university.islam.museum/en/courses/CSP410/03-02/): Nishapur, a great city of Khurasan, was in the third/ninth and fourth/tenth centuries one of the main centres of hadith learning in the east, and it produced a history of its own. Al-Hakim al-Naysaburi (d. 405/1014), who is also known for a large collection of hadith, wrote the Tarikh Naysabur, a history of the scholars of the ...
2. **no** - [Periods: from the Prophetic era to the Abbasids](https://university.islam.museum/en/courses/ISL101/09-02/): Developments in learning. Most of what you have studied in modules 2 to 8 took its lasting form in these centuries. • Paper. Paper-making came from Central Asia in the second/eighth century and was established in Baghdad by about the end of that century. Books became far cheaper than they had been on parchment or papyrus. • ...
3. **partly** - [Who is speaking?](https://school.islam.museum/en/grades/5/hadith/who-is-speaking/): Al-Bukhari was a scholar. He was born in the city of Bukhara, about the year 810. That was long after Prophet Muhammad lived. He travelled far to hear reports from many teachers. Then he gathered reports into Sahih al-Bukhari. Gathering them took him about sixteen years.

*Keyword search (BM25)*

1. **partly** - [Families, clients and cities](https://university.islam.museum/en/courses/HSP512/10-02/): The objective asks you to explain how the centres of transmission shifted between the third and ninth centuries. The list shows chosen examples; it is not a measured share of transmitters by city, and the regional claims rest on the works you cite for them: • Third century: Baghdad became a major centre, alongside Basra and ...
2. **partly** - [Khorasan](https://islam.museum/en/exhibits/path-khorasan-scholars/): A path through the region that produced the hadith: Bukhara for al-Bukhari, Nishapur for Muslim, and Tirmidh. The generation of the sound collections.
3. **no** - [Makka, Yemen and Nishapur: three local traditions](https://university.islam.museum/en/courses/CSP410/03-02/): Nishapur, a great city of Khurasan, was in the third/ninth and fourth/tenth centuries one of the main centres of hadith learning in the east, and it produced a history of its own. Al-Hakim al-Naysaburi (d. 405/1014), who is also known for a large collection of hadith, wrote the Tarikh Naysabur, a history of the scholars of the ...

### 21. (very complicated) Compare how the Ottomans, the Safavids and the Mughals each used architecture to show their power

*This model*

1. **partly** - [Safavid Isfahan and Mughal India](https://university.islam.museum/en/courses/ART301/09-03/): Around 1600 two great empires east of the Ottomans built on a royal scale. In Iran, the Safavid shah 'Abbas I made Isfahan his capital and laid out a vast square, with a congregational mosque, a private royal mosque, a palace gate and the entrance to the bazaar on its four sides. The Safavids were Twelver Shi'i, a view outside ...
2. **yes** - [Legitimacy and religious difference](https://university.islam.museum/en/courses/CSP512/07-03/): Mughal: Timur and Genghis Khan. Reason: descent is a claim, and the course reports it as a claim. • Fill in function and display. Ottoman: protector and lawgiver, the mosque of Suleyman. Safavid: restorer of the faith of the twelve imams, the royal square of Isfahan. Mughal: giver of justice above the creeds under Akbar, ...
3. **partly** - [Empires, colonial rule and the global present](https://university.islam.museum/en/courses/LIF501/07-03/): Take a blank sheet and write, for the Ottoman, the Safavid and the Mughal states, a region, a capital, a founding landmark and one feature that only that state had. Then compare with the table. Hold three comparisons in mind. The Ottoman state grew from a Turkmen beylik on the Byzantine frontier and was long the largest of the ...

*Keyword search (BM25)*

1. **no** - [The Gunpowder Empires](https://islam.museum/en/period/gunpowder-empires/): The age of the Ottoman, Safavid and Mughal empires, three large and long-lived states with powerful courts, armies and arts.
2. **no** - [Frameworks and their critics](https://university.islam.museum/en/courses/HIS501/01-02/): The Ottoman, Safavid and Mughal states.
3. **partly** - [Safavid Isfahan and Mughal India](https://university.islam.museum/en/courses/ART301/09-03/): The square was used for markets, polo, parades and festivals; it joined the shah, the faith and commerce in one space. Sussan Babaie reads it as an architecture of display and conviviality for a new state; present her reading attributed.

### 22. (very complicated) After the Mongols took Baghdad, where did the Abbasid caliphate continue and which rulers in Egypt protected it?

*This model*

1. **partly** - [A title and a throne](https://school.islam.museum/en/grades/9/islamic-history/a-title-in-cairo/): The Abbasid caliphs had ruled from Baghdad. That line in Baghdad ended in 656 AH, 1258 CE, when the Mongol commander Hulegu (also spelled Hulagu) took the city. The museum's record reports that the caliph was killed.
2. **yes** - [Periods: regional powers to the modern world](https://university.islam.museum/en/courses/ISL101/09-03/): In 1961 a law added faculties such as medicine and engineering to it. Count the political changes: Fatimid, Ayyubid, Mamluk, Ottoman, and the modern Egyptian state. Through all of them one institution, on one site, survived. It even changed its allegiance, from Isma'ili to Sunni, and continued. Other examples are easy to find ...
3. **no** - [Periods: from the Prophetic era to the Abbasids](https://university.islam.museum/en/courses/ISL101/09-02/): And from early on, the Abbasids did not rule everywhere. A surviving Umayyad prince founded an independent state in al-Andalus in 138/756, with its capital at Cordoba. The Fatimids, an Isma'ili Shi'i dynasty, founded a rival caliphate in North Africa in 297/909, took Egypt, founded Cairo, and ruled until 567/1171. The end came ...

*Keyword search (BM25)*

1. **partly** - [Periods: from the Prophetic era to the Abbasids](https://university.islam.museum/en/courses/ISL101/09-02/): The Buyids entered Baghdad and the caliphs lost most of their real power; the Mongols took Baghdad and ended the caliphate there. An Abbasid line continued in Cairo from 659/1261.
2. **no** - [What was the Abbasid caliphate?](https://islam.museum/en/questions/what-was-the-abbasid-caliphate/): The Abbasid Caliphate (750–1258) was the caliphate of the Banu al-Abbas from Baghdad. Its golden age was in learning, translation and trade, followed by successive kingdoms until the Mongols took Baghdad.
3. **no** - [Three caliphates and the Buyids](https://university.islam.museum/en/courses/HIS201/07-04/): protect no one. The Abbasids. The Abbasid caliph in Baghdad remained the caliph acknowledged in most of the east: in Iraq, in western Iran, by the Samanids in Bukhara, and in most of Syria and Egypt.

### 23. (very complicated) What links the travels of pilgrims to Mecca with trade routes across the Sahara and the wealth of the kings of Mali?

*This model*

1. **partly** - [Mansa Uli](https://islam.museum/en/person/mansa-uli/): The article observes that there was a long tradition of royal pilgrims in West Africa, especially among the more powerful rulers. It notes the later pilgrimage of Sakura in 698-708/1299-1309 and says that the most famous royal pilgrim was Mansa Musa, who visited Cairo in 1324. Visits of Mali's kings to North Africa, Egypt and ...
2. **no** - [Mecca](https://islam.museum/en/place/mecca/): The article judges that Mecca's trade grew enormously in the second half of the sixth century, and it conjectures that wars between the Byzantines and Persians made the western Arabian route more attractive. Leading merchants controlled a large share of the traffic between Syria and the Mediterranean on one side and South ...
3. **yes** - [The baseline: the Muslim world about 850/1450](https://university.islam.museum/en/courses/HIS501/01-04/): Once the points are marked, draw the routes. Draw each route as a line with a label, and note what it carried. Five are enough for this baseline. • The pilgrimage routes to Mecca. Caravans from Egypt and Syria crossed to the Hijaz overland, and pilgrims from West Africa travelled to Cairo and on, as Mansa Musa did in 724/1324; ...

*Keyword search (BM25)*

1. **partly** - [The city near the river](https://school.islam.museum/en/grades/8/islamic-history/the-city-near-the-river/): Timbuktu is a city in present-day Mali, on the southern edge of the Sahara desert, near the Niger River. The Islam Museum's record says it was thriving from the 11th century CE and became a great crossroads for trade and learning, linked to caravan routes across the desert.
2. **partly** - [Across the strait and across the desert](https://university.islam.museum/en/courses/HIS202/04-04/): • The gold that the party kings paid as parias, and that the Christian kings later sought in Maghrib ports, had in large part come across the desert. Sijilmasa remained a station of the gold route for centuries. Ibn Battuta, whom you met in lesson 1.3, bought camels there and set out with a caravan for Mali in 753/1352. The ...
3. **partly** - [Mansa Uli](https://islam.museum/en/person/mansa-uli/): Mansa Uli, also given as Wali, was a son of the founder of the kingdom of Mali. He extended his father's conquests and secured Mali's northern frontiers in the Sahara, which allowed him to make the pilgrimage to Mecca, passing through Cairo in the reign of Baybars, between 658/1260 and 676/1277. The Encyclopaedia of Islam notes ...

### 24. (very complicated) Which women across different centuries taught hadith to men who later became famous scholars?

*This model*

1. **yes** - [The licence, the teacher and women who taught](https://university.islam.museum/en/courses/EDU401/04-02/): Check the periods in her book, for this summary compresses an argument that rests on much detail. Some examples she and others discuss show the range. 'A'isha bint Abi Bakr is among the most frequently cited transmitters of reports among the Companions, and the sources describe men of later generations coming to her with ...
2. **partly** - [Women, craftsmen and everyone else who carried knowledge](https://university.islam.museum/en/courses/ISL101/10-04/): • Women transmitted hadith from the first generation: 'A'isha (d. 58/678) is among the most prolific narrators and corrected reports transmitted by others; 'Amra carried her reports. • Counting women recorded as hadith transmitters, Sayeed finds four phases (a measure of recorded transmission, not of all women's learning): many ...
3. **partly** - [Was learning institutional? Two views](https://university.islam.museum/en/courses/HIS301/06-04/): • in the first generations, women Companions, above all 'A'isha, were major transmitters; • in the following centuries, the number of women transmitters recorded declined, which Sayeed links to the professionalisation of hadith study and its long journeys; • from the fourth/tenth century onward, women's participation revived, ...

*Keyword search (BM25)*

1. **no** - [Women transmitters across the centuries](https://university.islam.museum/en/courses/HSP512/10-01/): Transmission became more specialised and travelling.
2. **partly** - [The licence, the teacher and women who taught](https://university.islam.museum/en/courses/EDU401/04-02/): A large biographical work of the later fifteenth century, al-Sakhawi's al-Daw' al-lami', gives its twelfth and final volume to women, which is a measure of how they were thought worth recording. Ibn 'Asakir (d. 571/1176) is reported to have had many women among his teachers. "Women taught" is a claim about hadith and related ...
3. **partly** - [Was learning institutional? Two views](https://university.islam.museum/en/courses/HIS301/06-04/): • in the first generations, women Companions, above all 'A'isha, were major transmitters; • in the following centuries, the number of women transmitters recorded declined, which Sayeed links to the professionalisation of hadith study and its long journeys; • from the fourth/tenth century onward, women's participation revived, ...

