Dogiex's AI Guide: 1-60 (Forever) v4.18

Quest-datan päivitys (QuestieDB 7bf6f56 -> be58060, 1.1.10; 8 committia: rotuvaatimukset jäljitysdatasta, Zephras Islen Call of Earth -ketju kaikille Horden Shamaneille ja Call of Fire 98517 vain Horden Skybornelle, The Curse of the Tidesin alttarin sijainti, The Lost Magic of the Runemasters Scarlet Monasteryyn, outojen NPC- ja objektihavaintojen poisto, lentomestareiden npcFlags, käännös). Dataan muuttui 89 questia, joista 63 on oppaassa (lähinnä rotuvaatimuksia).

Uutena (datakorjausten myötä, ei poistoja):
- Horde, Skyborne-aloitus Zephras Islella (Druid, Hunter, Rogue, Shaman, Warrior): 14 questia palasi: Disrupting Logistics 92642, The Turncoat 92643, Unfortunate News 92644, Breaking the Breaker 92645, In Service of Zephras 92871, Return to Valanaar 92880, The High Elder's Request 92881, Tower Defense 93320, The Broken Construct 93735, 93737 ja 93738, Blood for Blood 93740, A Firm Response 93746 ja The Cult's True Plans 94568. v4.16:ssa pudonneet 17 Zephras-questia ovat nyt kaikki taas oppaassa.
- Alliance Hunter, Northshire-aloitus: Training the Beast 94793 ja Taming the Beast 94864 (class-questit, rotuvaatimus korjattiin datassa).
- Alliance Priest: Divine Grace 94776 (Coldridge-aloitus), Divine Grace 94775 ja Confounding Flash 94823 (Shadowglen-aloitus).

Muut muutokset: The Lost Magic of the Runemasters -keräysaskeleeseen lisättiin datan objektilähde (tekstimuutos, useimmat Alliancen luokat).

Pääreittien (tasot 22-60) questit ennallaan. Kaikki luokat tasolle 60 kummallakin factionilla. Class- ja dungeon-kattavuus ei heikentynyt.
Simuloitu aika tasolle 60 (timesim.py, 18 s/tappo, 28 yhdistelmää per factioni): Horde 5858 -> 5860 min (+0,0 %; Skyborne-aloitusten lisäquestit), Alliance 6234 -> 6237 min (+0,0 %).
Validointi 0 virhettä ja Lua-latauskoe kaikille faction- ja luokkayhdistelmille.

Korjatut issuet: ei.

Quest-data: QuestieDB (Forever), commit be58060 (1.1.10). Opasta ei ole pelitestattu kokonaisuutena.

Asennus: poista vanhat kansiot ja pura zip kansioon `World of Warcraft\_forever_\Interface\AddOns\`.
- RestedXP: `RXPGuides_DogiexAIGuide_v4.18.zip` -> `Interface/AddOns/RXPGuides_DogiexAIGuide`
- Guidelime: `Guidelime_DogiexAIGuide_v4.18.zip` -> `Interface/AddOns/Guidelime_DogiexAIGuide`
