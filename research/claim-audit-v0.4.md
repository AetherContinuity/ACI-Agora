# Väitekohtainen arkistotarkastus — 12.12.2026
Arkisto [research-archive/](../research-archive/) (siirretty mainiin 14.12.2026 haarasta experiment/pt-metadata-20261211, commit c7dc579). Ei uutta ulkoista hakua.
| Väite | Arkistopolku (research-archive/) | Tarkastus |
|---|---|---|
| 2008/2025 kanta 633651/772089, BKT 222016/231397, NKT 184273/185353 M€ | 2026-12-11/real-capital/results.json; 15a9-query.json; 15af-query.json | V2: tulosrivit ja molempien kyselyiden ntp-vv_hinta_2015 tarkastettu; raakadataa ei tässä laskettu uudelleen |
| 2025 nettosäästö S1 8095, S13 -9027, S14 8621, S11 5496, S12 2499 M€ | 2026-12-12/domestic-saving/annual.json | V2: B8N-rivit tarkastettu; sektorit eivät kata kaikkia S1-eriä |
| FDI 2013–25 | 2026-12-11/national-fdi/data.json, query.json, manifest.json | V2: JSON-stat luokkien NII (sijoitus Suomeen) ja NIO (sijoitus ulkomaille) summat laskettu uudelleen: 85056, 138883 M€; Suomen nettotulo NIO−NII=53827 M€. Ei kassavirta. |
| Toimialahajotelma ja rakentamisen kanta/NVA | 2026-12-11/industry-capital/results.json ja raakadata | tiedostot löytyvät, tämän kierroksen sisältötarkastus kesken |
| Nettoinvestointi omaisuuslajeittain | [data/runs/48742040083/national-capital-structure/capital-structure.csv](../data/runs/48742040083/national-capital-structure/capital-structure.csv) (ajo 48742040083) | pysyvä kopio mainissa 14.12.2026; ZIP SHA256 täsmää alla kirjattuun |
| Rakentamisen työtunnit | [data/runs/48489461670/nkt-income-source/](../data/runs/48489461670/nkt-income-source/) regional_hours.SSS.json, regional_hours.MK11.json (ACI-päärepon ajo 48489461670) | pysyvä kopio mainissa 14.12.2026; ZIP SHA256 täsmää alla kirjattuun; E2-luvut 2018/2024 (F, J, M; SSS ja MK11) luettu arkistoidusta tiedostosta ja täsmäävät |
| Kuntatalous | 2026-12-12/municipal | semanttinen vertailu avoin |
Ajonumerolla viitattujen ajojen pysyvät kopiot: [data/runs/](../data/runs/README.md); tila ajoittain [index.json](../data/runs/index.json).
V2 ei tarkoita tuoretta alkuperäislähdehakua tai riippumatonta replikaatiota. SHA256-manifestien sisältöä ei tässä kierroksessa verrattu tiedostotavuihin. v0.4 ei vielä valmis.

## Ankkurikysymys: pääomakanta, BKT ja NKT
Lähde [research/nkt-anchor.md](nkt-anchor.md), laskenta `scripts/nkt_anchor.py` → [data/derived/nkt-anchor.json](../data/derived/nkt-anchor.json) arkistoiduista tiedostoista (research-archive/2026-12-11/real-capital, data/runs/48742040083). V2: uusintalaskenta arkistoiduista riveistä 14.12.2026.
| Väite | Arvo |
|---|---|
| Kuluminen 2008–2025 | +20,8 % (37 991 → 45 887 M€); 84,2 % BKT:n kasvusta |
| Kulumisaste (kuluminen/nettokanta) | 6,00 % → 5,94 % |
| Kulumisasteen muutos 2008–2025 | rakenne −0,368, sisäinen +0,370, yhteis −0,042 pp |
| Kulumisasteen muutos 1995–2008 | rakenne +0,342, sisäinen +0,451, yhteis +0,037 pp |
| BKT/nettokanta | 2008 0,350 (sarjan huippu 2007: 0,355), 2025 0,300, 1975 0,303 |
| Asuntojen osuus kannan kasvusta | 52,3 %; kanta ilman asuntoja +18,1 % (likimääräinen) |
| T&k-pääoma N1171 | 35 025 → 31 002 M€ (−11,5 %) |
| Ketjutusero NKT | 405 M€ |
| C26 nettoarvonlisäys 2008–2015 | −5 304 M€, 32,7 % koko talouden pudotuksesta; C yhteensä 59,6 % |
| NVA/nettokanta 2008→2015 | kaikki −4,17 pp, ilman C26:ta −3,61 pp |
| NVA/nettokanta 2008→2024 | −4,67 pp: NVA-osa −0,30, kantaosa −4,38 |
| Kiinteistöala L | 75,4 % kannan kasvusta 2008–2024; osuus kannasta 51,9 % → 56,1 % |
| NVA/nettokanta ilman L:ää | 2000 40,12 %, 2008 47,55 %, 2024 41,82 % |
| Kannan kasvu 2008–2024 toimialoittain | 135 054 M€: asunnot L68201–02 +76 977 (57,0 %), muu L +24 886 (18,4 %), D35 +14 372 (10,6 %), Q +6 998, O +6 136, P +5 671, J62–63 +2 719, G47 +853 |
| Kannan kasvu 2008–2025 sektoreittain | 138 438 M€: S14 +70 725 (51,1 %), S11 +40 768 (29,4 %), S1313 +26 889 (19,4 %), S1311 +3 560 |
| Valmistuneen asunnon kerrosala | 2008 132,2 m², 2019 82,0 m²; kerrostaloasuntojen osuus 38,3 % → 74,6 % (156f, research-archive/2026-12-14/housing-credit) |
| Aloitetut asunnot | 2021 47 601, 2023 18 726; Euribor 12 kk 2021 −0,49 %, 2023 3,86 % |
| Lainakanta (rtp 11qp, tase) | S14 97 008 → 173 899 M€, S112 12 459 → 28 293 M€ (2008 → 2025) |
| Asuntokunnat ja väljyys (15fd) | 2 499 332 → 2 869 879; 38,6 → 41,6 m²/hlö (2008 → 2025) |
| Ei vakinaisesti asutut asunnot 2025 (15f6) | 393 781 / 3 258 449 |
| Paikallishallinnon reaaliset investoinnit | 2008 3 679, 2020 6 392, 2025 5 560 M€ (research-archive/2026-12-14/capital-composition, haettu 14.12.2026) |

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

## A5 rajattu arkistotarkastus
Arkistohaaran municipal/municipal-accounts-complete/manifest.json: 90 yksilöllistä raporttia, 6 kuntaa × 5 vuotta 2021–25 × 3 raporttia. KKTR 30/820 riviä, KKOTR 30/4290, KKTPA 30/49156. Yhteensä 54266 riviä manifestin mukaan. 87 Lopullinen, 3 Jälkikorjattu (402-2024-KKTR, 402-2024-KKOTR, 402-2025-KKOTR); jälkikorjattu ei tarkoita keskeneräistä. municipal-mapped/summary.json: 5110 matched, unresolved tyhjä, vain KKTR ja KKOTR. accounts.csv rivit 1–12 avattu: area,year,report,section,code,taxonomy,language,value,mapping_status,dimension_json,comment,warnings,source_file; KKTR k-t02 967 kunnan/kuntayhtymän tilinpäätöksen rahoituslaskelma. Ei koko CSV:n sisällöllistä tarkastusta eikä KKTPA:n semanttista kartoitusta. building-concepts.json: KKOTR kk-t03 1625 Rakennukset, päättyneen tilikauden lopussa, sama ilmoitettu taksonomia jhs-2019-01/2020-01-07, 30/30 riviä. Uusintasummat EUR 2021 1412534170.17, 2022 1309526417.88, 2023 1086713809.74, 2024 1113412680.06, 2025 1082991127.34; muutos -23.33 %. V2 rajattu johdetun aineiston tarkastus, ei fyysisen rakennuskannan tai korjausvelan mittari. Konsernirajaus ja sote/TE-katkokset huomioitava; yhdeksän käsitteen vuosiversioiden semanttinen vertailu edelleen avoin. v0.4:ssä A5 esitetään rajattuna kuvailevana havaintona tai jätetään ydintuloksista pois; ei väitetä koko A5:n validointia. Ei uusia aineistohakuja.
