Dogiex's AI Guide: 1-60 (Forever) v4.22

Quest-datan päivitys (QuestieDB 34d557b -> cfa65cc, 1.1.12; 36 committia: Warlockin questien tasot ja vaihtoehtoisuudet, Blackrock Mountainin questit Burning Steppesiin, Craftsman's Writ -questit eivät ole enää päivittäisiä, uudet ammattien tilausquestit (You're Hired!, Special Deliveries), ammattifraktioiden maineet pois, Crimson Crate Delivery ohjausquestiksi, QuestieDB:n rajapintamuutokset). Dataan muuttui 186 questia ja 4 lisättiin; oppaan questeista 17 (Warlockin Succubus-ketjun `exclusiveTo` ja tasot sekä tavoitetekstit).

Muutokset:
- Koodimuutos (pipeline/r3.py `elig_d`): Craftsman's Writ -questit jätetään pois myös dungeon-questeista. QuestieDB poisti niiden päivittäisyyden, ja Craftsman's Writ: Truesilver Transformer 94340 olisi tullut kaikille luokille Blackrock Depthsin dungeon-questiksi askeleella "looti writ dungeonissa", vaikka writ-esineellä ei ole lähdettä (se tulee ammattien tilausjärjestelmästä). Normaaleista questeista nämä oli jo suljettu pois. Ennen muutosta ne jäivät pois vain daily-lipun takia.
- Horde Warlock: Succubus-ketjun kattavuusluku 16/16 -> 12/16, mutta oppaan questit eivät muuttuneet (samat 11 Orgrimmarin haaran questia). QuestieDB poisti Undercityn haaran questeilta (1474, 1476, 65593, 65597) vaihtoehtoisuuslinkin, jonka kautta ne laskettiin ennen tehdyiksi.
- Pieniä askeljärjestyksen muutoksia (myynti, trainer, palautukset) ja Horden Warriorin Seeking Refuge 99144 -saattotavoite.

Reittisiirtymät (normaaleja questeja, class- ja dungeon-kattavuus ei heikentynyt):
- Alliance Warlock: Draenethyst Crystals -ketju jäi pois (1389, 93429, 93430, 93464, 93465, 93678, 93679, 93684, 93685; questeja 918 -> 909). Ketjun data ei muuttunut; todennäköinen syy on Warlockin questien tasojen muutos (Devourer of Souls 1716: taso -1 -> 20), joka siirsi XP:n ajoitusta. Simuloitu aika lyheni 13 min.
- Alliance Paladin: uutena Therylune's Escape 945, Elmore's Task 1097, Feralasin questit (2969, 2970, 2972, 3841) ja Better Late Than Never -ketju (5021, 5022, 5048, 5050); Assisting Arch Druid Staghelm ja A Call to Arms: The Plaguelands! vaihtuivat vaihtoehtoisiin versioihin (3763 -> 3789, 5091 -> 5066). Questeja 941 -> 951.
- Alliance Druid: uutena Hungry! 1177.

Kaikki luokat tasolle 60. Simuloitu aika tasolle 60 (timesim.py, 18 s/tappo): Horde 5863 -> 5860 min (-0,1 %), Alliance 6246 -> 6249 min (+0,1 %).
Validointi 0 virhettä ja Lua-latauskoe kaikille faction- ja luokkayhdistelmille.

Korjatut issuet: ei.

Quest-data: QuestieDB (Forever), commit cfa65cc (1.1.12). Opasta ei ole pelitestattu kokonaisuutena.

Asennus: poista vanhat kansiot ja pura zip kansioon `World of Warcraft\_forever_\Interface\AddOns\`.
- RestedXP: `RXPGuides_DogiexAIGuide_v4.22.zip` -> `Interface/AddOns/RXPGuides_DogiexAIGuide`
- Guidelime: `Guidelime_DogiexAIGuide_v4.22.zip` -> `Interface/AddOns/Guidelime_DogiexAIGuide`
