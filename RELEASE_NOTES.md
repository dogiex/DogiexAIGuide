Dogiex's AI Guide: 1-60 (Forever) v4.21

Quest-datan päivitys (QuestieDB 83878a6 -> 34d557b, 1.1.11; 19 committia: Forever-questikorjaukset, tavoitesijainnit (From Seed to Sprout, Rescue Roundup, Abominable Magics, Helping Hands, In Memoriam), Lost Horsen spawn, quest-, NPC-, objekti- ja esinedata, quest-XP, käännökset, TBC-tapahtumaquestit toistettaviksi, CI-muutokset). Dataan muuttui 31 questia, joista 5 on oppaassa.

Muutokset (molemmat factionit):
- Shroud of the Winter Wilds 98462 pois kaikilta luokilta: QuestieDB merkitsi sen toistettavaksi (`specialFlags` 1) ja 92859:n jatkoksi. Shroud of the Winter Wilds 92859 tehdään edelleen.
- Cenarion Aid 8254 (Priest): QuestieDB korjasi v4.19:n datavirheen, ja Cenarion Aid on nyt Of Coursers We Know 8255:n ohjausquest. Horden Priest tekee taas ketjun järjestyksessä 8254 -> 8255 -> 8256 -> 8257. Alliancen Priest jättää ohjausquestin pois ja ottaa Of Coursers We Know -questin suoraan (8255 ei vaadi 8254:ää; sama sääntö kuin v4.16:ssa).
- Muut oppaan questien datamuutokset: The Hunt Begins 747 (ketjulinkki 750:een), Grim Message 2932 (lähde-esine), ei vaikutusta reittiin.

Reittisiirtymät (normaaleja questeja, kattavuus ei heikentynyt):
- Horde Warlock: Mor'zul Bloodbringer -ketjun alku (Mor'zul Bloodbringer 7562, Rage of Blood 7563, Wildeyes 7564, Doomsday Candle 7628) jäi pois. Questit vaativat tason 60, ja ne tulivat reitille v4.7:ssä normaaleina questeina (putki ei laske tason 60 questeja class-ketjuiksi). Data ei muuttunut; todennäköinen syy on XP:n ajoituksen muutos 98462:n poistuttua. Voit tehdä ketjun itse tason 60 jälkeen (alkaa Orgrimmarin warlock-trainerilta).
- Horde Rogue: uutena Swift as the Wind 99204.
- Alliance Rogue: uutena Elmore's Task 1097, Feralasin questit (2969, 2970, 2972, 3841) ja Better Late Than Never -ketju (5021, 5022, 5048, 5050); Assisting Arch Druid Staghelm ja A Call to Arms: The Plaguelands! vaihtuivat vaihtoehtoisiin versioihin (3763 -> 3789, 5091 -> 5066). Questeja 904 -> 912.

Kaikki luokat tasolle 60. Simuloitu aika tasolle 60 (timesim.py, 18 s/tappo): Horde 5867 -> 5864 min (-0,0 %), Alliance 6241 -> 6246 min (+0,1 %).
Validointi 0 virhettä ja Lua-latauskoe kaikille faction- ja luokkayhdistelmille.

Korjatut issuet: ei.

Quest-data: QuestieDB (Forever), commit 34d557b (1.1.11). Opasta ei ole pelitestattu kokonaisuutena.

Asennus: poista vanhat kansiot ja pura zip kansioon `World of Warcraft\_forever_\Interface\AddOns\`.
- RestedXP: `RXPGuides_DogiexAIGuide_v4.21.zip` -> `Interface/AddOns/RXPGuides_DogiexAIGuide`
- Guidelime: `Guidelime_DogiexAIGuide_v4.21.zip` -> `Interface/AddOns/Guidelime_DogiexAIGuide`
