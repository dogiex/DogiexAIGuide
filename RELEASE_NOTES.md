Dogiex's AI Guide: 1-60 (Forever) v4.19

Quest-datan päivitys (QuestieDB be58060 -> 3544060, 1.1.11; 20 committia: Forever-questikorjaukset, quest-jäljitysten uudelleengenerointi koko arkistosta, tarpeettomien rotukorjausten poisto, NPC-korjaukset). Dataan muuttui 222 questia, joista 96 on oppaassa (lähinnä vaihtoehtoiset versiot `exclusiveTo` ja esiquestit).

Poistuneet (peruste datassa):
- An Earnest Proposition, vanhat versiot 8905-8920 (kaikki luokat paitsi Horde Paladin): data merkitsi ne uusien versioiden (84147-84162, 97411, 97447) vaihtoehdoiksi, joten jokainen luokka tekee nyt vain yhden version. Blackrock Spire tai Stratholme -1 questi; Tier 0.5 -ketju itse ennallaan.
- Toil and Trouble 86925 ja Felfire Burn, Cauldron Bubble 86926 (kaikki luokat): ketju vaatii nyt An Unlikely Source 86804:n, joka ei ole reitillä.
- Microcrystal Contamination 87494 (kaikki luokat): alkaa nyt Un'Goron raptorien pudottamasta esineestä NPC:n sijaan.
- Horde: Notarized Claim 97006 ja Wood Remains 97007 (vaatii nyt Sawyer's Legacy 97001:n, joka alkaa objektista eikä ole reitillä).
- Alliance: Old Habits 98223 (vaatii nyt From the Ashes 98221:n, ei reitillä) ja End of the Dark Horde 97883 (vaatii questin 84377, jolla ei ole antajaa).
- Alliance Paladin: Some Good News -ketju 81762, 81764, 81765 ja In Search of Aeonas 96476 (vaativat nyt Aeonas the Vindicated 79970:n ja By The Light's Grace 79963:n tai questin 81766, joita ei voi reitittää).
- Rogue (molemmat factionit): Best Laid Plans -ketju 80453, 80454, 80455 (vaatii nyt The Talisman of Kazdor 80411:n, Season of Discovery -quest, ei reitillä).
- Alliance Druid: Assisting Arch Druid Staghelm 3763 ja A Call to Arms: The Plaguelands! 5091 korvautuivat vaihtoehtoisilla versioillaan 3789 ja 5066.

Reittisiirtymät (normaaleja questeja, data muutti reittiä):
- Horde, kaikki luokat: uutena A Pain in the Neck 96873. Paladin: uutena Ott of Tarren Mill 97178. Warlock ja Warrior: uutena Timbermaw Ally 8460 ja Speak to Nafien 8462. Warrior: pois Frosty Favors -ketju (84135, 84137, 84138, 84146, 84211, 84212, 84213). Rogue: pois Swift as the Wind 99204.
- Alliance Druid: uutena Krazek-ketju (1056, 1057, 1059), 1097, 2969, 2970, 2972, 3789, 3841, Better Late Than Never -ketju (5021, 5022, 5048, 5050) ja 5066. Hunter: pois 97883 (yllä), uutena Hungry! 1177. Paladin: pois Better Late Than Never -ketju (5021, 5022, 5048, 5050), uutena 2992, 2993, 2994. Shaman: uutena Material Assistance 97168. Warlock: uutena 1389 ja Kum'ishan ketju (93429, 93430, 93464, 93465, 93678, 93679, 93684, 93685).

Huomio: Priestin Cenarion Aid 8254 on datassa merkitty oman itsensä ohjausquestiksi, joten Of Coursers We Know 8255 tehdään nyt ennen Cenarion Aidia. Jos Cenarion Aid ei enää ole otettavissa, ohita sen askeleet (ks. Tunnetut ongelmat).

Kaikki luokat tasolle 60 kummallakin factionilla. Class- ja dungeon-kattavuuden muutokset johtuvat yllä luetelluista datamuutoksista.
Simuloitu aika tasolle 60 (timesim.py, 18 s/tappo, 28 yhdistelmää per factioni): Horde 5859 -> 5866 min (+0,1 %), Alliance 6237 -> 6241 min (+0,1 %).
Validointi 0 virhettä ja Lua-latauskoe kaikille faction- ja luokkayhdistelmille.

Korjatut issuet: ei.

Quest-data: QuestieDB (Forever), commit 3544060 (1.1.11). Opasta ei ole pelitestattu kokonaisuutena.

Asennus: poista vanhat kansiot ja pura zip kansioon `World of Warcraft\_forever_\Interface\AddOns\`.
- RestedXP: `RXPGuides_DogiexAIGuide_v4.19.zip` -> `Interface/AddOns/RXPGuides_DogiexAIGuide`
- Guidelime: `Guidelime_DogiexAIGuide_v4.19.zip` -> `Interface/AddOns/Guidelime_DogiexAIGuide`
