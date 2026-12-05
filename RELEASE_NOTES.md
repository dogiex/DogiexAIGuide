Dogiex's AI Guide: 1-60 (Forever) v4.17

Quest-datan päivitys (QuestieDB e185058 -> 7bf6f56, 1.1.10; 24 committia: Tier 0.5 (Dungeon Set 2) -questiketjun korjaus, Desolacen questikorjaukset, Silithyst Moundin sijainti, NPC-partioiden ja jäljitysdatan korjauksia, validaattorit). Dataan muuttui 190 questia, joista 46 on oppaassa.

Tier 0.5 -ketju (käyttäjän päätös 5.12.2026, vaihtoehto 2): QuestieDB:n uudessa datassa A Supernatural Device (8922/8923) ja In Search of Anthion (8929/8930) aukeavat vain Foreverin omista luokkakohtaisista An Earnest Proposition- ja Just Compensation -questeista (84147-84178). Osa niistä puuttuu XP-jäljitysdatasta, joten rakennusputki hylkäsi ne, ja koko ketju Stratholmen Dead Man's Plea -questeineen olisi pudonnut pois useimmilta luokilta. Nyt nämä questit hyväksytään, koska ne löytyvät Questien quest-jäljityksistä. Tuloksena:
- Alliance: kaikki luokat tekevät oman An Earnest Proposition -questinsa (84147-84154), ja useimmat myös oman Just Compensationinsa (84163-84170). Rogue ja Shaman saavat koko Ectoplasm-ketjun (8921, 8922, 8924, 8925, 8928, 8977), Rogue myös In Search of Anthionin ja Dead Man's Plea -ketjun (8929, 8945-8947).
- Horde: Druid, Mage, Warlock ja Warrior tekevät oman Just Compensationinsa (84171, 84173, 84177, 84178). Paladin saa koko ketjun (8921, 8923-8925, 8928, 8978, 8930, 8945-8947) ja Rogue In Search of Anthionin ja Dead Man's Plea -ketjun (8930, 8941, 8945-8947, 84159).
- v4.16 ohjasi Alliancen ottamaan A Supernatural Devicen ilman Foreverin esiquestia, joten askel ei ehkä auennut pelissä. Tämä on nyt korjattu.

Datasta perustellut poistot:
- Vanhat An Earnest Proposition -versiot 8910 (Alliance Rogue) ja 8917 (Horde Rogue): korvautuivat Foreverin versioilla 84152 ja 84159.
- Just Compensation 97448 (Alliance Shaman) ja 84174 (Horde Priest): vaativat nyt Return to Delianan / Mokvarin (8977/8978), joka tulee vasta Ectoplasm-ketjun lopussa, joten Blackrock Spiren questi jää pois (BRS 17/22 -> 16/22 ja 18/24 -> 17/22).
- Anthion's Parting Words 97413 (Horde Paladin): vaatii nyt The Challengen 9015 (Stratholme).
- Stratholmen dungeon-questien määrä laski datassa: Lord Valthalakin amuletin questit 8967/8968 saivat luokkarajat, ja Anthion's Parting Wordsin 8953 aloittaja poistettiin.

Reittisiirtymät (muuttuneet questit vievät ajan ja reitti järjestyy uudelleen; kaikki poistuneet ovat normaaleja questeja):
- Alliance, kaikki luokat: A Grim Task 304 uutena (Wetlands; QuestieDB liitti sen Fall of Dun Modrin 472 jatkoksi).
- Alliance Druid, Hunter, Mage, Priest, Rogue ja Warlock: Theramoren ketju (1252, 1253, 1259, 1282, 1284, 1285, 1302, 1319, 1320) pois. Syy: James Hyal 1302 otetaan Menethilistä, ja kun A Grim Task tuli reitille samaan kohtaan, ketjun lisäaika ylitti karsintarajan (lisäaika 3,96 x saman XP:n grindausaika, raja 3,0; ennen 2,80).
- Alliance Druid ja Hunter: myös MacKreel's Moonshine 647 ja Hungry! 1177 pois; Druid myös End of the Dark Horde 97883.
- Alliance Warlock: Stonetalon-questit 1056, 1057, 1059 ja 86574 pois, Seeking Strahad 1798 uutena.
- Alliance Warrior: Hearts of the Lost 87318 pois.
- Proof of Life 8946 ja Anthion's Strange Request 8947 pois Alliancen Magelta, Paladinilta ja Warriorilta sekä Horden Magelta ja Warriorilta (Tier 0.5 -ketjun Forever-askeleet siirtävät Dead Man's Plean myöhemmäksi).

Uutena myös:
- Horde, Skyborne-aloitus (Druid, Hunter, Rogue, Shaman, Warrior): Stolen Supplies 92551, The Grand Skyseer 92700 ja Unwelcome Spirits 93736 palasivat datakorjauksen myötä.
- Horde Druid: Rear Guard Patrol 99156 ja The Wrath of Rath'mael 92422 palasivat.
- Alliance, Northshire-aloitukset: Camping 101: Mining 97923 (ehdollinen ammattitehtävä).

Kaikki luokat tasolle 60 kummallakin factionilla. Class- ja dungeon-kattavuus heikkeni vain yllä mainituista datasyistä.
Simuloitu aika tasolle 60 (timesim.py, 18 s/tappo, 28 yhdistelmää per factioni): Horde 5848 -> 5858 min (+0,2 %), Alliance 6223 -> 6234 min (+0,2 %).
Validointi 0 virhettä ja Lua-latauskoe kaikille faction- ja luokkayhdistelmille.

Korjatut issuet: ei.

Quest-data: QuestieDB (Forever), commit 7bf6f56 (1.1.10). Opasta ei ole pelitestattu kokonaisuutena.

Asennus: poista vanhat kansiot ja pura zip kansioon `World of Warcraft\_forever_\Interface\AddOns\`.
- RestedXP: `RXPGuides_DogiexAIGuide_v4.17.zip` -> `Interface/AddOns/RXPGuides_DogiexAIGuide`
- Guidelime: `Guidelime_DogiexAIGuide_v4.17.zip` -> `Interface/AddOns/Guidelime_DogiexAIGuide`
