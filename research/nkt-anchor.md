# Ankkurikysymys: miksi NKT ei kasvanut, vaikka pääomakanta kasvoi?

14.12.2026. Laskenta: `scripts/nkt_anchor.py` → `data/derived/nkt-anchor.json`. Lähteet: StatFin 15a9/15af, S1, vuoden 2015 viitehintaiset volyymit (`research-archive/2026-12-11/real-capital/`, `data/runs/48742040083/`). Ei uutta aineistohakua.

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

## Vastaus ankkurikysymykseen

NKT ei kasvanut, koska tuotanto suhteessa pääomaan palasi vuosien 1995–2008 huipusta pitkän aikavälin tasolleen samaan aikaan, kun pääomaa kertyi edelleen. Suurin osa pudotuksesta tapahtui vuosina 2008–2015 toimialojen sisällä. Kulumisvauhti ei muuttunut, eikä pääoma siirtynyt lyhytikäisiin eriin. Vuosien 2019–2025 jakso on erillinen havainto: pääomakanta kasvoi 6,1 %, NKT pieneni.

## Mikä jää selittämättä

- Miksi tuotanto toimialojen sisällä heikkeni pääomaan nähden 2008–2015. Elektroniikkateollisuuden romahdus on ilmeinen ehdokas, mutta sitä ei tässä ole erotettu.
- Oliko vuosien 1995–2008 korkea taso kestävä vai poikkeama.
- Miksi t&k-pääoma pieneni.
- Vuosien 2019–2025 pysähtyminen.

## Rajaukset

Viitehintaiset volyymit eivät ole additiivisia muina vuosina kuin 2015. Asuntojen poisto kannasta ja omaisuuslajien painot ovat siksi likimääräisiä. NKT:n ketjutusero on 405 M€: BKT:n kasvu miinus kulumisen kasvu on 1 485 M€, kun NKT:n kasvu on 1 080 M€. Vuodet 2024–2025 ovat ennakollisia. Kulumisaste lasketaan saman vuoden kannasta, joten se on likiarvo.
