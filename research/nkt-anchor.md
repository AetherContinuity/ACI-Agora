# Ankkurikysymys: miksi NKT ei kasvanut, vaikka pääomakanta kasvoi?

14.12.2026. Laskenta: `scripts/nkt_anchor.py` → `data/derived/nkt-anchor.json`. Lähteet: StatFin 15a9/15ad/15af, S1, vuoden 2015 viitehintaiset volyymit (`research-archive/2026-12-11/real-capital/`, `research-archive/2026-12-11/industry-capital/`, `research-archive/2026-12-14/capital-composition/`, `data/runs/48742040083/`). Sektori- ja omaisuuslajiaineisto haettu 14.12.2026 PxWeb-proxyn kautta. Ei uutta aineistohakua.

## Lähtöluvut 2008–2025

Nettopääomakanta +21,8 %, BKT +4,2 %, NKT +0,6 %, kiinteän pääoman kuluminen +20,8 %, bruttoinvestoinnit −5,0 %.

## Havainnot

**1. NKT jäi BKT:stä jälkeen, koska kuluminen kasvoi pääomakannan mukana, ei siksi, että pääoma olisi kulunut aiempaa nopeammin.** Kulumisen suhde pääomakantaan pysyi ennallaan (6,00 % → 5,94 %). Kuluminen kasvoi 7 896 M€, mikä vastaa 84 % BKT:n 9 381 M€:n kasvusta. Kulumisen osuus BKT:stä nousi 17,1 %:sta 19,8 %:iin. Ydin on siis pääoman ja tuotannon suhteessa: pääomaa on kertynyt tuotantoa nopeammin, ja suurempi pääomakanta kuluu vastaavasti enemmän.

**2. Olettamus pääoman siirtymisestä lyhytikäisiin eriin ei pidä vuosille 2008–2025.** Rakennemuutos vei pääomaa pitkäikäisiin eriin: kulumisastetta alentava vaikutus oli −0,37 prosenttiyksikköä. Omaisuuslajien sisäinen kulumisasteen nousu kumosi tämän lähes täsmälleen (+0,37 prosenttiyksikköä). Lyhytikäisten erien osuuden kasvu selitti kulumisastetta vuosina 1995–2008 (+0,34 prosenttiyksikköä), ei sen jälkeen. Aineettomien oikeuksien pääomakanta pysyi ennallaan, ja t&k-pääoma pieneni 11,5 % (35,0 → 31,0 mrd. €).

**3. Vertailuvuosi 2008 on historiallinen huippu.** BKT:n ja pääomakannan suhde oli 0,35 vuosina 2007–2008, mikä on sarjan korkein arvo vuodesta 1975. Vuoden 2025 arvo 0,30 on samaa tasoa kuin vuosina 1975–1990. Suhteen nousu vuosina 1995–2008 ja paluu sen jälkeen ovat poikkeama pitkän aikavälin tasosta. Vertailuvuoden valinta muuttaa kuvaa:

| Lähtövuosi → 2025 | Pääomakanta | BKT | NKT |
|---|---:|---:|---:|
| 2000 | +41,6 % | +31,0 % | +26,9 % |
| 2007 | +24,5 % | +5,0 % | +1,0 % |
| 2008 | +21,8 % | +4,2 % | +0,6 % |
| 2010 | +19,2 % | +9,9 % | +7,9 % |
| 2015 | +13,1 % | +10,1 % | +8,8 % |
| 2019 | +6,1 % | +1,3 % | −0,7 % |

**4. Asunnot selittävät noin puolet pääomakannan kasvusta, mutta eivät koko eroa.** Asuntopääoman osuus kannan kasvusta oli 52 %. Ilman asuntoja pääomakanta kasvoi noin 18 %, mikä on edelleen moninkertainen BKT:n kasvuun nähden.

**5. Pääoman tuottavuuden lasku ajoittui pääosin vuosille 2008–2015 ja tapahtui toimialojen sisällä.** Claim-auditin toimialahajotelman mukaan nettoarvonlisän ja pääomakannan suhde heikkeni reaalisesti 4,1 prosenttiyksikköä vuosina 2008–2015, josta toimialojen sisäinen muutos oli 2,4. Vuosina 2015–2024 suhde heikkeni 0,5 prosenttiyksikköä.

**6. Elektroniikka selittää tuotannon pudotusta, ei pääoman tuottavuuden laskua.** Toimialan C26 nettoarvonlisäys pieneni vuosina 2008–2015 noin 5,3 mrd. euroa, mikä on 33 % koko talouden nettoarvonlisäyksen pudotuksesta. Koko teollisuuden (C) osuus oli 60 %. Elektroniikan pääomakanta kuitenkin pieneni samaan aikaan (−5,0 mrd. €). Ilman C26:ta nettoarvonlisäyksen ja pääomakannan suhde laskee vuosina 2008–2015 3,61 prosenttiyksikköä, kaikkien toimialojen kanssa 4,17. Elektroniikka selittää siis noin 0,6 prosenttiyksikköä. Koko jaksolla 2008–2024 osuus on vain 0,2 prosenttiyksikköä.

**7. Pitkällä aikavälillä kyse on pääoman kertymisestä kiinteistöihin.** Vuosina 2008–2024 koko talouden reaalinen nettoarvonlisäys oli lähes ennallaan (−2,3 mrd. €), mutta pääomakanta kasvoi 135 mrd. euroa. Suhteen 4,67 prosenttiyksikön laskusta 4,38 tulee kannan kasvusta. Kiinteistöalan (L, sisältää asunnot) osuus kannan kasvusta oli 75 %, ja sen osuus koko pääomakannasta nousi 52 %:sta 56 %:iin. Ilman kiinteistöalaa suhde oli 40,1 % vuonna 2000, 47,6 % vuonna 2008 ja 41,8 % vuonna 2024. Kiinteistöalan ulkopuolellakin vuosi 2008 on huippu, ja vuoden 2024 taso on vuoden 2000 yläpuolella.

| Nettoarvonlisäys / nettokanta, % | 2000 | 2008 | 2015 | 2019 | 2024 |
|---|---:|---:|---:|---:|---:|
| Kaikki toimialat | 23,2 | 24,9 | 20,7 | 21,4 | 20,2 |
| Ilman elektroniikkaa (C26) | 23,2 | 24,6 | 21,0 | 21,4 | 20,1 |
| Ilman kiinteistöalaa (L) | 40,1 | 47,6 | 42,7 | 44,9 | 41,8 |
| Ilman L:ää ja C26:ta | 40,8 | 48,2 | 44,1 | 45,7 | 42,2 |

**8. Mihin pääoma kertyi.** Reaalinen nettopääomakanta kasvoi vuosina 2008–2024 noin 135 mrd. euroa. Toimialoittain kasvu jakautui näin (osuudet kasvusta):

| Kohde | Muutos, mrd. € | Osuus |
|---|---:|---:|
| Asunnot (vuokra- ja omistusasunnot) | +77,0 | 57 % |
| Muu kiinteistöala (toimitilat, kauppakeskukset, muut liikerakennukset) | +24,9 | 18 % |
| Energia (D35) | +14,4 | 11 % |
| Terveys- ja sosiaalipalvelut (Q) | +7,0 | 5 % |
| Julkinen hallinto (O) | +6,1 | 5 % |
| Koulutus (P) | +5,7 | 4 % |
| Tietojenkäsittelypalvelut, mukaan lukien datakeskukset (J62–63) | +2,7 | 2 % |
| Vähittäiskauppa (G47) | +0,9 | 1 % |

Sektoreittain kotitalouksien osuus oli 51 %, yritysten 29 % ja paikallishallinnon 19 % (2008–2025). Paikallishallinnon reaaliset investoinnit nousivat 3,7 mrd. eurosta (2008) 6,4 mrd. euroon (2020) ennen kuin sote-uudistus siirsi sosiaali- ja terveyspalvelut hyvinvointialueille vuonna 2023. Kauppakeskukset näkyvät muun kiinteistöalan kannassa, koska ne ovat yleensä kiinteistöyhtiöiden omistamia. Vähittäiskaupan oma kanta ei juuri kasvanut. Datakeskusten ja siirtoverkon suurin kasvu osuu vuoden 2024 jälkeen, eikä se vielä näy tässä aineistossa.

Asuntojen hintojen nousu ei sellaisenaan kasvata reaalista pääomakantaa. Volyymisarjat on deflatoitu, ja maan arvo ei kuulu kiinteään pääomaan. Hintojen vaikutus kulkee rakentamisen määrän kautta: asuntopääoma kasvoi noin 28 %, kun väestö kasvoi samana aikana selvästi vähemmän. Asuntojen nettoinvestoinnit kääntyivät negatiivisiksi vuoteen 2025 mennessä.

**9. Asuntopääoma kasvoi pienten kerrostaloasuntojen määrällä, ja rakentaminen seurasi korkoja.** Laskenta: `scripts/housing_credit.py` → `data/derived/housing-credit.json`; aineisto `research-archive/2026-12-14/housing-credit/`.

| | 2008 | 2015 | 2018–2019 | 2021 | 2023 | 2025 |
|---|---:|---:|---:|---:|---:|---:|
| Aloitetut asunnot | 23 801 | 33 303 | 44 652 / 37 111 | 47 601 | 18 726 | 17 724 |
| Valmistuneet asunnot | 31 079 | 27 624 | 44 253 / 43 860 | 38 075 | 41 552 | 19 629 |
| Kerrosala / valmistunut asunto, m² | 132 | 103 | 82 / 82 | 87 | 85 | 93 |
| Kerrostaloasuntojen osuus, % | 38 | 62 | 74 / 75 | 72 | 77 | 72 |
| 12 kk Euribor, vuoden keskiarvo, % | 4,81 | 0,17 | −0,17 / −0,22 | −0,49 | 3,86 | 2,22 |

- Valmistuneen asunnon keskikoko pieneni 132 neliöstä 82 neliöön, ja kerrostaloasuntojen osuus kaksinkertaistui. Kasvu ei tullut suuremmista asunnoista.
- Aloitukset olivat korkeimmillaan negatiivisen Euriborin vuosina 2016–2021 ja puolittuivat, kun korot nousivat 2022–2023.
- Asuntoyhteisöjen (S112) lainakanta kasvoi 12,5 mrd. eurosta (2008) 28,3 mrd. euroon (2025), eli 127 %. Kotitalouksien lainakanta kasvoi 97,0 mrd. eurosta 173,9 mrd. euroon (79 %), ja se on pysynyt ennallaan vuodesta 2022. S112:n rajaus poikkeaa Suomen Pankin taloyhtiölainatilastosta.
- Kilpaileva selitys on kotitalouksien pieneneminen. Asuntokuntien määrä kasvoi vuosina 2008–2025 noin 15 % (2,50 → 2,87 milj.), asuntoväestö 6 %. Pinta-ala asukasta kohden kasvoi 38,6 neliöstä 41,6 neliöön.
- Vuonna 2025 noin 394 000 asuntoa (12 %) ei ollut vakinaisesti asuttuja. Niistä 242 000 on rakennettu vuosina 1940–1989. Luokka sisältää sekä tyhjät että satunnaisesti käytetyt asunnot.

Ajallinen yhteys tukee luottohypoteesia rakentamisen *ajoituksen* selittäjänä. Pienten asuntojen *suunta* sopii myös kotitalouksien pienenemiseen, eikä tämä aineisto erota näitä toisistaan. Matalat korot nostivat samaan aikaan hintoja ja sijoittajakysyntää, joten ajallinen yhteys ei yksin osoita syy-yhteyttä.

## Vastaus ankkurikysymykseen

NKT ei kasvanut, koska pääomaa kertyi tuotantoa nopeammin ja kuluminen kasvoi kannan mukana. Kolme neljäsosaa kannan kasvusta vuosina 2008–2024 meni kiinteistöalalle, jonka tuotos kasvaa hitaasti suhteessa pääomaan. Kiinteistöalan ulkopuolella tuotannon ja pääoman suhde palasi vuoden 2008 huipusta lähelle vuoden 2000 tasoa. Elektroniikkateollisuuden romahdus pienensi tuotantoa vuosina 2008–2015, mutta koska sen pääomakin supistui, se selittää vain pienen osan pääoman tuottavuuden laskusta. Kulumisvauhti ei muuttunut, eikä pääoma siirtynyt lyhytikäisiin eriin. Vuosien 2019–2025 jakso on erillinen havainto: pääomakanta kasvoi 6,1 %, NKT pieneni.

## Mikä jää selittämättä

- Kuinka suuri osa vuosien 2016–2023 rakentamisesta oli sijoittajavetoista. Sijoittaja- ja omistusasuntojen erottelu vaatii Suomen Pankin tai ARA:n aineistoa.
- Mikä selittää kiinteistöalan ulkopuolisen laskun vuoden 2008 huipusta, kun elektroniikka ei sitä selitä.
- Oliko vuosien 1995–2008 korkea taso kestävä vai poikkeama.
- Miksi t&k-pääoma pieneni.
- Vuosien 2019–2025 pysähtyminen.

## Rajaukset

Viitehintaiset volyymit eivät ole additiivisia muina vuosina kuin 2015. Asuntojen poisto kannasta ja omaisuuslajien painot ovat siksi likimääräisiä. NKT:n ketjutusero on 405 M€: BKT:n kasvu miinus kulumisen kasvu on 1 485 M€, kun NKT:n kasvu on 1 080 M€. Vuodet 2024–2025 ovat ennakollisia. Toimiala-aineisto päättyy vuoteen 2024. Toimialojen nettoarvonlisäys ei sisällä tuoteveroja, joten sen summa poikkeaa NKT:sta. Kulumisaste lasketaan saman vuoden kannasta, joten se on likiarvo.
