# Riittääkö teho? Datakeskuskuorma talviviikoilla

14.12.2026. Laskenta `scripts/datacenter_power.py` → `data/derived/datacenter-power.json`. Aineisto: WEM-takautuvan testin 168 tunnin ikkunat (Fingrid DS 124 kulutus, DS 192 tuotanto, tuntikeskiarvot), arkistoitu `research-archive/2026-12-14/wem-backtest/`.

## Asetelma

Otos on kahdeksan talviviikkoa Olkiluoto 3:n kaupallisen käytön alun jälkeen (joulukuu 2023 – helmikuu 2026), yhteensä 1 344 tuntia. Kulutukseen lisätään tasainen 1, 2 tai 3 GW:n kuorma. Kotimainen tuotanto pidetään havaitun suuruisena. Vaje on tunti, jolloin kulutus + lisäkuorma − kotimainen tuotanto ylittää tuontikaton.

Tuontikatto: 3 423 MW on suurin havaittu nettotuonti SM-020:n jaksolla 17.1.–17.2.2026. 4 000 ja 5 000 MW ovat herkkyystarkasteluja, jotka kuvaavat suurempaa siirtokapasiteettia ja naapurimaiden riittävää ylijäämää.

## Tulos

Havaittu: kulutuksen huippu 14 996 MW (tammikuu 2024), tuulivoiman minimi 6 MW, nettotuonnin huippu 3 172 MW, keskiarvo 1 052 MW.

| Lisäkuorma | Katto 3 423 MW | Katto 4 000 MW | Katto 5 000 MW |
|---|---:|---:|---:|
| 0 GW | 0 h | 0 h | 0 h |
| 1 GW | 103 h (7,7 %) | 13 h (1,0 %) | 0 h |
| 2 GW | 589 h (43,8 %) | 251 h (18,7 %) | 13 h (1,0 %) |
| 3 GW | 999 h (74,3 %) | 784 h (58,3 %) | 251 h (18,7 %) |

Pahin tunti: 2 GW:n lisäkuormalla vaje on 1 749 MW havaitulla tuontikatolla ja 172 MW 5 GW:n katolla.

## Tulkinta

Nykyinen järjestelmä selvisi otosviikoista ilman vajetta. Jo yhden gigawatin tasainen lisäkuorma ylittää havaitun tuontihuipun kymmenesosalla kylmien viikkojen tunneista. Kahden gigawatin lisäkuorma edellyttää joko pysyvästi suurempaa tuontia, uutta säädettävää kapasiteettia, varastoja tai kysyntäjoustoa. Tämä pätee, vaikka vuositason energiatase riittäisi.

## Rajaukset

- Otos on valikoitu, ei satunnainen; tulokset ovat osuuksia otostunneista, eivät vuosittaisia tuntimääriä.
- Tuotanto pidetään havaittuna. Uusi tuuli- ja aurinkovoima, akut ja sähkökattiloiden jousto pienentävät vajetta; säädettävän lauhde- ja CHP-kapasiteetin poistuminen kasvattaa sitä.
- Tuontikatto ei ole siirtoyhteyksien tekninen kapasiteetti, vaan havaittu tai oletettu toteuma, joka riippuu myös naapurimaiden tilanteesta samoina tunteina.
- Datakeskusten nykyinen kulutus sisältyy havaittuun kulutukseen.
