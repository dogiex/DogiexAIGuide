Dogiex's AI Guide: 1-60 (Forever) v4.20

Quest-datan päivitys (QuestieDB 3544060 -> 83878a6, 1.1.11; 8 committia: Forever-questikorjaukset, mm. Blood and Thunder ja Warlord's Command, The Battle of/for Alterac, The Platinum Discs -ketju, Forever-NPC- ja objektikorjaukset, CI- ja validointityökalut). Dataan muuttui 13 questia, joista 2 on oppaassa.

Muutokset (Horde, kaikki luokat, Kargath / Badlands):
- Blood and Thunder 98325: questille tuli tavoite "puhu Warlord Goretoothille", joten oton ja palautuksen väliin tuli tavoiteaskel (samalla NPC:llä).
- Warlord's Command 4903: on datan mukaan saatavilla vasta, kun Blood and Thunder on otettu, joten se otetaan nyt sen jälkeen samalla askeleella.
- Askelmäärän muutoksen takia muutama myynti-, korjaus- ja Hearthstone-askel siirtyi hieman (Hunter, Shaman, Druid, Paladin ja Priest eniten).

Alliance-oppaat ennallaan. Questien määrä ja class- ja dungeon-kattavuus ennallaan kaikilla luokilla; kaikki luokat tasolle 60.
Simuloitu aika tasolle 60 (timesim.py, 18 s/tappo, Horden 28 yhdistelmää): 5866 -> 5867 min (+0,0 %).
Validointi 0 virhettä ja Lua-latauskoe kaikille faction- ja luokkayhdistelmille.

Korjatut issuet: ei.

Quest-data: QuestieDB (Forever), commit 83878a6 (1.1.11). Opasta ei ole pelitestattu kokonaisuutena.

Asennus: poista vanhat kansiot ja pura zip kansioon `World of Warcraft\_forever_\Interface\AddOns\`.
- RestedXP: `RXPGuides_DogiexAIGuide_v4.20.zip` -> `Interface/AddOns/RXPGuides_DogiexAIGuide`
- Guidelime: `Guidelime_DogiexAIGuide_v4.20.zip` -> `Interface/AddOns/Guidelime_DogiexAIGuide`
