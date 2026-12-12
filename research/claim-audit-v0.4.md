# Väitekohtainen arkistotarkastus — 12.12.2026
Arkistohaara experiment/pt-metadata-20261211. Ei uutta ulkoista hakua.
| Väite | Arkistopolku (research-archive/) | Tarkastus |
|---|---|---|
| 2008/2025 kanta 633651/772089, BKT 222016/231397, NKT 184273/185353 M€ | 2026-12-11/real-capital/results.json; 15a9-query.json; 15af-query.json | V2: tulosrivit ja molempien kyselyiden ntp-vv_hinta_2015 tarkastettu; raakadataa ei tässä laskettu uudelleen |
| 2025 nettosäästö S1 8095, S13 -9027, S14 8621, S11 5496, S12 2499 M€ | 2026-12-12/domestic-saving/annual.json | V2: B8N-rivit tarkastettu; sektorit eivät kata kaikkia S1-eriä |
| FDI 2013–25 | 2026-12-11/national-fdi/data.json, query.json, manifest.json | V2: JSON-stat luokkien NII (sijoitus Suomeen) ja NIO (sijoitus ulkomaille) summat laskettu uudelleen: 85056, 138883 M€; Suomen nettotulo NIO−NII=53827 M€. Ei kassavirta. |
| Toimialahajotelma ja rakentamisen kanta/NVA | 2026-12-11/industry-capital/results.json ja raakadata | tiedostot löytyvät, tämän kierroksen sisältötarkastus kesken |
| Nettoinvestointi omaisuuslajeittain | ajo 48742040083 | pysyvä arkistokattavuus vielä osoittamatta |
| Rakentamisen työtunnit | NKT ajo 48489461670 | pysyvä arkistokattavuus vielä osoittamatta |
| Kuntatalous | 2026-12-12/municipal | semanttinen vertailu avoin |
V2 ei tarkoita tuoretta alkuperäislähdehakua tai riippumatonta replikaatiota. SHA256-manifestien sisältöä ei tässä kierroksessa verrattu tiedostotavuihin. v0.4 ei vielä valmis.

## Toimialahajotelman uusintalaskenta
Arkiston industry-capital/results.json 14076 riviä; A–S 19 toimialaa, pääomakantapainot, r=NVA/kanta. Rakenne=sum((w1-w0)*r0), sisäinen=sum(w0*(r1-r0)), yhteisvaikutus=sum((w1-w0)*(r1-r0)). Prosenttiyksikköä:
| Hintaperusta | Jakso | Rakenne | Sisäinen | Yhteisvaikutus | Yhteensä |
|---|---|---:|---:|---:|---:|
| Reaalinen 2015 | 2008–15 | -1.842 | -2.385 | +0.081 | -4.147 |
| Reaalinen 2015 | 2015–24 | +0.505 | -0.763 | -0.232 | -0.491 |
| Reaalinen 2015 | 2008–24 | -1.237 | -3.131 | -0.270 | -4.638 |
| Nimellinen | 2008–15 | -1.689 | -0.645 | +0.170 | -2.165 |
| Nimellinen | 2015–24 | -0.290 | -1.698 | -0.238 | -2.226 |
| Nimellinen | 2008–24 | -2.042 | -2.283 | -0.066 | -4.391 |
Nimellisen osajaksojen pienet erot katselmoinnin lukuihin kirjataan, ei peitetä. Katselmoijan väite sisäisen komponentin hallinnasta molemmissa nimellisissä osajaksoissa ei toteudu: 2008–15 rakenne suurempi. Reaalinen hajotelma synteettinen, ei virallinen additiivinen ketjuvolyymi. V2 uusintalaskenta arkistoiduista johdetuista riveistä, ei riippumaton raakadatareplikaatio.
C 2008/2015/2018/2024 NVA 32549/22872/26039/23645; F 2018/2024 kanta 5861/7461, NVA 11669/8739; J 2008/2024 kanta 11157/13868, NVA 5976/12272. Reaaliset M€, 2024 ennakollinen. Työtunnit ja omaisuuslajikohtaiset nettoinvestoinnit edelleen avoimia tässä tarkastuksessa.

## Nettoinvestointi ja työtunnit
Ajo 48742040083, artefakti 16499323126, capital-structure.csv (164386 tavua), ZIP SHA256 357e6b709541dbf3dae89f2412cf5aeff675a9b8da4979194fccd85bc7342218. Käyvät hinnat, N0 2022/25 P51K 65640/61739, P51CK 52133/57326, netto 13507/4413 M€; N111 netto 6394/-1208; jäännös 7113/5621. Asuntojen osuus laskusta 7602/9094=83,59 %. V2 johdetun CSV:n tarkastus ja laskenta.
NKT ajo 48489461670 artefakti 16374349995, ZIP SHA256 8af321a995921a136ae23eed88f825d098ee5c6260a25a73cbdc252ae8c53342, CRC tarkastus onnistui. StatFin 12bg, E2 tehdyt työtunnit miljoonaa tuntia, S1, 2018/2024: SSS F 410.3/346.3 (-15.60%), J 174.7/200 (+14.48%), M 254.2/265.9 (+4.60%); MK11 F 19.27/16.15 (-16.19%), J 3.024/3.463 (+14.52%), M 7.669/7.693 (+0.31%). V2 JSON-stat indeksien mukainen poiminta. Ei näyttöä työvoiman siirtymisestä. Molemmat ZIPit paikallisesti luettu, pysyvä repoarkistointi vielä kesken; ei uutta ulkoista hakua.
