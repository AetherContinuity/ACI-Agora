# Beyond Investment – Kansakunnan perintö: sisäinen tarkistuslista

> Teos julkaistiin 14.12.2026 avoimena keskustelupuheenvuorona osoitteessa https://aethercontinuity.org/papers/beyond-investment.html. Palaute ACI-Agoran issueina. Alla oleva saate ja lista säilytetään sisäisenä tarkistuslistana; julkaistulla sivulla on lyhennetty versio kohdasta "Missä päättely on ohuinta".

Käsikirjoitus: [`research/beyond-investment-v2.md`](beyond-investment-v2.md), noin 10 000 sanaa, 12 lukua lähdeviitteineen.
Aineistot ja varmennukset: [`claim-audit-v0.4.md`](claim-audit-v0.4.md), `data/derived/`, `research-archive/`.

## Saate

Hyvä katselmoija,

pyydämme arviotasi käsikirjoituksesta, joka tarkastelee suomalaisia investointipäätöksiä sen kautta, mitä niistä jää seuraavalle sukupolvelle. Lähtökohta oli kansantalouden tilinpidon havainto: vuosina 2008–2025 reaalinen nettopääomakanta kasvoi noin 22 prosenttia, bruttokansantuote noin neljä ja nettokansantuote alle prosentin. Pääoma kertyi pääosin rakennuksiin, ja sen kuluminen vei suurimman osan tuotannon kasvusta.

Teos ehdottaa arviointikehikon, jossa päätöstä tarkastellaan neljällä aikatasolla (päätös, toteutus, käyttö, perintö) ja viiden perinnön kautta (raha, omaisuus, ihmiset, maa, ymmärrys). Kehikko on sukua Beyond GDP -keskustelun pääomalähestymistavalle. Oma lisämme on aikataso ja aiheuttamisperiaate. Kirjoittamisen aikana nousi toinen keskushavainto: velvoitteet siirtyvät toimijalta toiselle niin, että jokainen kori on erikseen tasapainossa, mutta kokonaisuutta ei laske kukaan.

Teos ei väitä, että Suomen kokonaisperintö olisi heikentynyt tai että yksittäiset hankkeet olisivat epäonnistuneet. Pyydämme arvioimaan erityisesti, kestääkö päättely, onko vastanäyttö reilusti esitetty ja onko kehikosta hyötyä.

Käsikirjoitus on kirjoitettu tekoälyavusteisesti. Luvut ja lähteet on tarkistettu, mutta tulkinnat tarvitsevat ihmisen arvion. Kaikki laskelmat ovat toistettavissa repon skripteillä.

Kiitos ajastasi.

Marko Ruotsalainen, Aether Continuity Institute

## Mihin toivomme erityistä huomiota

Kohdat, joissa päättely on ohuinta tai riippuu eniten valinnoistamme.

### Kansantalouden tilinpito (luvut 1 ja 06)
1. **Vertailuvuosi 2008 on suhdannehuippu.** BKT/nettopääomakanta oli sarjan huipussa 2007–2008. Onko perusteltua kuvata ajanjaksoa tästä vuodesta alkaen, ja muuttuuko päätelmä toisella vertailuvuodella? Vuosien 2024–2025 luvut ovat ennakkotietoja (StatFin 15a9, päivitetty 27.11.2026, kesäkuun 2026 korjaus mukana): BKT 222 016 → 231 397 M€ (+4,2 %), NKT +0,6 %, kuluminen +7 909 M€ eli 84 % BKT:n kasvusta. Jos vuoden 2025 kasvu tarkentuu kymmenyksellä, kulumisen osuus siirtyy noin kaksi prosenttiyksikköä.
2. **Ketjutetut volyymit eivät ole additiivisia.** Kulumisasteen hajotelma (rakenne −0,37, sisäinen +0,37 prosenttiyksikköä) ja omaisuuslajien osuudet kannan kasvusta on laskettu viitevuoden hinnoin. Onko menettely hyväksyttävä?
3. **T&K-pääoman supistuminen (−11,5 %)** on mainittu, mutta syytä ei ole selvitetty.

### Julkinen talous ja verotus (luvut 02, 07, 11, 12)
4. **Länsirata Oy:n luokitus S.1311** on Tilastokeskuksen listauksessa alustava.
5. **Yhteisöveron pysyvä menetys 450–550 M€/v** on johdettu hallituksen esityksen itserahoitusasteesta. Onko johto oikein?
6. **Rahoitustilinpidon sektorit (luku 12)** esitetään vain havainnollistuksena, ei yhteenlaskettuna taseena. Onko esitys harhaanjohtava?

### Työmarkkinat ja eläkkeet (luvut 11 ja 12)
7. **Eläkejärjestelmän yksipuolinen silmukka.** Väite, että eläkeiän nosto siirtää osan menoista työttömyysturvaan ja työkyvyttömyyseläkkeisiin, nojaa ikäryhmittäisiin tilastoihin ja Eläketurvakeskuksen tuloksiin. Siirron euromäärää ei ole arvioitu. Osa 60–64-vuotiaiden työttömyyden noususta on luokittelua (työttömyyseläke ja lisäpäivät poistuivat).
8. **Työvoimatutkimus ja työssäkäyntitilasto eivät ole yhteismitallisia** (esim. 65–74-vuotiaita työllisiä 96 000 vs. 49 000).
9. **Osaamisputki ja tekoäly** nojaavat yhdysvaltalaiseen kuvailevaan aineistoon ja suomalaiseen rekrytointikyselyyn.

### Energia ja datakeskukset (luvut 03, 04, 09)
10. **Tehon riittävyyslaskelma** on tehty valikoiduilla talviviikoilla (1 344 h), tuotanto pidettiin havaitulla tasolla, ja tuontikattona käytetään havaittua enimmäistä. Herkkyys 4 ja 5 GW:n katolla on esitetty. Onko esitys reilu?
11. **LVV:n aikajana (luku 04)** on tarkistettu alkuperäisestä selvityksestä (LVV-U/148370/2026, tallennettu arkistoon). Oikeusasiamiehen ratkaisu on kesken.
12. **Fortum (luku 03):** vastafaktuaali siitä, mitä verkon pitäminen olisi tuottanut, on laadullinen.

### Puolustus (luku 05)
13. **Elinkaarikustannuksen vertailu** Norjaan ja Kanadaan (3,7–3,9-kertainen hankintakehykseen nähden) on suuntaa antava, koska rajaukset eroavat. 19 miljardin euron laskelma on havainnollistus, ei alaraja.

### Luonto (luku 10)
14. **Maankäyttösektorin nieluarviot** ovat muuttuneet merkittävästi menetelmien mukana. Yhteisvaikutuksia koskeva havainto nojaa Syken tutkijoiden julkaisuun, ei Syken viralliseen kantaan.

### Kehikko (luku 12)
15. **Beyond GDP -taulukko** perustuu teoksen tiivistelmään, johdantoon ja päätelmiin. Onko rinnastus reilu?
16. **Tapausten valinta on vinoutunut:** tapaukset valittiin, koska epäilimme niissä jäävän jotain näkemättä. Vastapainona ovat Norjan tarkastus ja eläkejärjestelmä. Riittääkö tämä?
17. **Onko "siirto korista toiseen" analyyttinen havainto vai tulkinta?** Voiko sen muotoilla testattavaksi?

## Mitä emme pyydä
Kielentarkistusta tai lähdeviitteiden muotoilua. Ne tehdään erikseen.
