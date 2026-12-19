# AGORA II — palautuspiste 2026-12-19

## Alkuperäinen kysymys (säilytettävä)
Kun Suomeen on aikojen saatossa kertynyt väestöä, hallintoa ja tukipalveluja, samaan aikaan ne on kustannettu jollain. Nyt on havaittu että tuo jokin ei ole kustantanut pitkään aikaan kaikkea. Mitä jollekin on oikein tapahtunut?

## Tutkimuslogiikka
Rekonstruoi 1975–2025 ansaintaperusta, yhteiskunnan kertymä ja rahoitusvaje. Neljä tiliä: A tuotanto, B omaisuus ja omistus, C rakenteet ja vastuut, D rahoitus. Älä oleta palveluja rasitteeksi tai vuotta 2007 normaaliksi. Erota brutto/netto, nimellinen/reaalinen, kotimainen tuotanto/kansantulo, varanto/virta ja kirjanpito/kausaliteetti. Kilpailevat mekanismit: tulolähteiden menetys, korvautumattomuus, jakautuminen, kertymä, väestörakenne. Nämä eivät korvaa aiempaa hypoteesirekisteriä.

## Aineistokartta ja palautusjärjestys
Kaikki polut suhteessa repoon AetherContinuity/ACI-Agora, haara research/historical-income-flows.
1. data/derived/nkt-anchor.json — aiempi reaalinen pääomakanta ja nettotuotanto. 2008–25 kanta +21.85%, NDP +0.59%, GDP +4.23%, CFC +20.78%. Tarkista lähdevuosikerta, ketjutettujen volyymien epäadditiivisuus.
2. research-archive/historical-income-flows/15a9-{metadata,query,raw}.json ja 15ac-{metadata,query,raw}.json — alkuperäiset sektoritilit; retrieval.json. 15ac blob 49c2baa7feb0b4dc75ab1976c16f97d81c3cab29.
3. research-archive/historical-income-flows/net-saving-by-sector.json — commit 3352df1b54204924d58e7fd4fb2485524965d395. Sektorien summa täsmää 51 vuotta. 2007–25 S1 B8N 23549→7625; S11 13364→5282; S13 10339→-9235; S14 -310→8587; S12 500→2496; S15 -344→495 (milj. euroa).
4. research-archive/historical-income-flows/corporate-income-bridge.json — e26a0b9b3e017b3b7c8f1d9ebbe9e4e89be14dc8. S11 B13N 31483→28466; net D4 -11820→-17858; redistribution -6299→-5326. Muutos B8N -8082 = -3017-6038+973.
5. research-archive/historical-income-flows/property-income/15ac-raw.json ja net-property-income.json — 97d8917a031e10d49cda29e3742f66d2cf97d553. Raw blob 8494941b81f2ee6392817bde2a07cb90e263e533. 7 sektoria, 18 erää, 51 vuotta, ei puuttuvia, pääluokkien täsmäytysero max 1 milj. S11 net D421 -5919→-12069; D41 -3028→-5935; D43 -708→1888. Vastaanottajasektorit eivät osoita kahdenvälisiä maksuja.
6. research-archive/historical-income-flows/government-income-bridge.json — e8c4f78b00fa1132bf604bbc79b608df47c7a5d3. S13 B5N 26808→42862; B6N 49182→63686; P3K 38843→72921. B8N muutos -19574 = +16054 -1550 -34078. Julkisyhteisöt sisältävät työeläkelaitokset.
7. research-archive/historical-income-flows/industry-income/15ad-raw.json ja industry-surplus-shares.json — 606433d9681fbb66945c5fd1652a497e914600ee. Raw blob 2bc7935ab53a145ffa0a564cb82c2c83ab1f2a92. 1×7×26×51×1, 111 null-arvoa. B13N osuudet 1975/2007/2015: A 31/8.1/8.5%; C 21.8/31.7/15.2%; L 17.3/14.4/23.8%; C26 0.7/12/-2.3%. C26 sisältyy C:hen. 2025 B13N osuudet puuttuvat. Aiempi täsmäytystesti käytti JS:n null-koersiota: uusittava vain täydellisille vuosille, eikä puuttuvia saa tulkita nolliksi. B13N sisältää sekatulon, L laskennallista omistusasumista. Osuudet eivät osoita reaalista kasvua.

## Seuraavat työt (järjestyksessä)
- Tarkista lähdeaineistojen olemassaolo ja blob-tunnisteet, vuosikerrat ja puuttuvat arvot; korjaa industry-surplus-shares null-käsittely.
- Ulkoinen ansaintakyky: tavara- ja palveluvienti, tuonti, ulkomaiset ensitulot, reaalinen ostovoima. Varmista lähdetaulukon metatiedot ennen hakua.
- Toimialojen reaalinen arvonlisäys ja työtunnit; väestö ja NNI/asukas. Historialliset poikkileikkaukset 1975,1985,1995,2005,2015,2025 (puuttuvat näkyviin).
- Julkisyhteisöjen alasektorit, palvelutyöpanos, pääomakanta ja vastuut; velka ja nettoluotonotto.
- Lähtövuosiherkkyys, vastahypoteesit, riippumaton varmennus ja synteesi. Älä väitä syy-yhteyttä kirjanpidollisesta erittelystä.

## Jatkamissääntö
Pysy tutkimushaarassa; älä muuta mainia. Lue tämä tiedosto ja lähdeaineistot, älä aloita tutkimusta uudelleen. Päivitä palautuspiste jokaisen merkittävän työvaiheen jälkeen. Viimeisin hakutyönkulku .github/workflows/historical-income-flows.yml; se on muutettu vaiheittain ja vanhat versiot löytyvät Git-historiasta. Tarkista ajot ennen tulosväitteitä. Älä käynnistä tarpeettomia CI-ajoja. Tämä on keskustelun rekonstruoitu handoff, ei riippumaton auditointi.

## Session päätelmät
Lue myös SESSION_SYNTHESIS_2026-12-19.md: havaintojen yhteys alkuperäiseen kysymykseen, alustava vastaus ja avoimet kysymykset.

## Jatkohypoteesit: omistus ja kotimainen kysyntä
Lue OWNERSHIP_AND_DOMESTIC_DEMAND.md ennen ulkoisen ansaintakyvyn tutkimusta. Sisältää myös olemassa olevan vastanäytön.

## Ulkoinen ansaintakyky — ensimmäinen laskenta
external-income-bridge.json, commit 1a2f151760cde724e0c0b11ee6760c2d8fa9cce7, source blob c608513c85ed6ca099eb615683d94121d00adab8. Nettovienti/BKT 1975 -6.10%, 1985 0.67%, 1995 7.46%, 2000 9.17%, 2007 4.79%, 2015 -0.40%, 2019 0.67%, 2025 1.51%. Tavarakaupan saldo 2000 16015, 2025 8665 milj. euroa; palvelusaldo -3507 ja -4425. Nettoensitulot ulkomailta -850 ja +495. Ei kausaalista näyttöä omistusvuodosta. FATS lähteet https://stat.fi/fi/tilasto/ulkoy ja https://stat.fi/fi/tilasto/stu sekä https://stat.fi/fi/dokumentaatio/tilastojen-dokumentaatio/stu ; outward FATS arvonlisäys ja konsernin sisäinen kauppa kerätty kertaluonteisesti 2007, aikasarjakatkoja. 2024 inward liikevaihto 127608 milj., henkilöstö 334332, yhtiöt 5685; outward noin 241000 milj., 599820, 5963. Ei vertailua BKT:hen liikevaihdolla. Seuraavaksi maksutaseen suorien sijoitusten tulot ja panos-tuotos. Uusi laskenta ei vielä täsmäytetty kaikkien vuosien osalta; 15a9 ja 15ac säästölukujen eroja varhaisvuosina tutkittava.

## Rajatut tytäryhtiötalouden tapaukset
TUIKE_IRELAND_CASES.md: Tuike Finland ja Irlannin GNI*, lähteet, tunnusluvut ja rajoitteet. Ei edustava otos.

## Työjärjestyksen muutos
HISTORICAL_EVENTS.md on ensisijainen jatkopolku: konkreettinen taloushistoriallinen rekonstruktio, ei yleisten tunnuslukujen laajentaminen. Nokia, metsäteollisuus ja avoin metalliteollisuuden vertailutapaus. Lue myös vastanäyttö.

## Tulonlähteiden korvautuminen
INCOME_REPLACEMENT.md yhdistää tapahtumahistorian aiempaan reaaliseen toimialalaskentaan. Seuraavaksi omaisuuslajit ja tulon kohdistuminen; ei uusia yleismittareita.

## Ruotsi vastatapauksena
SWEDEN_COUNTERCASE.md: riippumaton Sitra/ETLA-vertailu tukee investointirakenteen ja markkinatuotannon eriytymistä; ei kausaalista todistetta. Rajattu vertailu, ei uutta tutkimuslinjaa.

## Vaiheen päätössynteesi
AGORA_II_SYNTHESIS_v0.1.md on ensisijainen yhteenveto. Ei uusia tutkimushaaroja ennen katselmointia. Avoimet virheet ja kausaaliset rajat säilytetty.


## 19.12.2026 – koordinoitu investointimalli
[COORDINATED_INVESTMENT_MAP.md](COORDINATED_INVESTMENT_MAP.md) kokoaa aiemman vaihtoehdon ja myöhemmän tutkimusnäytön. Commit aa97d30b69f6419bf730a553bca4e6ac29da740f. Ei uutta tutkimushaaraa eikä laskentaa; vanhat oletukset ja alkuperäinen helmikuun muistio tarkistamatta. Agora II:n laadunvarmistus edelleen kesken.


## MESA-tarkastukset 19.12.2026
[MESA_MODEL_AUDIT.md](MESA_MODEL_AUDIT.md) ja [MESA_ENERGY_BALANCE_CHECK.md](MESA_ENERGY_BALANCE_CHECK.md): vanhan T-001-laskurin kassavirta ja polttoainetase eivät riitä kannattavuusnäytöksi. Ehdollinen 150 MWe / 45 % sähköhyötysuhde: oma metanoli mahdollistaa 249–498 h/v, ei 3942 h/v. Seuraavaksi tarkista TN-022 ja brownfield-vertailu; ei uutta tutkimushaaraa.


TN-022 katselmus: [TN022_AUDIT.md](TN022_AUDIT.md). 20 MW PEM:n ideaalinen synteettisen metaanin enimmäistuotanto noin 88.6 GWh/v; 70 €/MWh vertailuhinnalla 6.2 M€/v bruttosäästö ennen kustannuksia. 15–35 M€/v vaatii lisäperustelut. CAPEX-erittely säilytetään lähtöaineistona.


WP-019: [WP019_AUDIT.md](WP019_AUDIT.md). Retrofit CAPEX keskipiste -25 %, ei yhdenmukaista suorituskykyä; 20–50 MW PEM metaanin bruttokorvausarvo TTF 30 €/MWh 2.66–6.64 M€/v ennen kustannuksia. IRR ei jäljitettävissä. §07 suojausesimerkin 50 % korjaus 7.5 M€/v. Julkaisut ennallaan.


[TN025_EXISTING_WORK_BRIDGE.md](TN025_EXISTING_WORK_BRIDGE.md): Kuopion A–G vertailu on jo Genossa. Ei rinnakkaista mallia; hyödynnä olemassa olevia tuloksia, elinkaaritalous edelleen avoin.

- 19.12.2026: [THERMAL_PLATFORM_FIRST.md](THERMAL_PLATFORM_FIRST.md): TN-018/TN-025 yhteinen lämpöpuskuri ensin, nykykaluston parivertailu ennen uusia tuotantoinvestointeja. Ei ajoja eikä Geno-muutoksia.


## 19.12.2026 – ulkopuolinen energiatutkimus ja ansaintakyky
[ENERGY_RESEARCH_AND_NATIONAL_INCOME.md](ENERGY_RESEARCH_AND_NATIONAL_INCOME.md), commit c3702f17aeaf22444ffbebba307e2fc97588694a. LKAB/Vattenfall/Fortum, STACKIT, yliopistot, SYKE ja VM–SM-023 vertailu. VM 46.27 vs SM-023 26.6 €/MWh, rajaukset täsmäyttämättä. Lähteet uudelleen varmennettava, SYKE kokoraportti puuttuu. Ei mallimuutoksia.


## J/M alatoimialat 19.12.2026
[jm-industry-detail/derived-series.json](jm-industry-detail/derived-series.json), commit fd152a18f83409cc651ac595d0ff0561348c29f4, raw blob 9f30314aa90d661a8449b16fb7f00c163c7eb851. 15ad, 2008–2024, 15 toimialariviä, 3 taloustointa, 2 hintasarjaa, 0 null. Reaalinen NVA muutos M€: J +6281, J62_J63 +3215, J61 +1600, J58 +1187; M +2066, M70 +1293, M69 +506, M71 +366, M72 +14. Aiempi J +6296 ja M +2082 poikkeavat hieman; vuosikerta täsmäytettävä. Ketjutetut volyymit epäadditiivisia, päällekkäiset aggregaatit. M72 ei koko T&K; J62_J63 ei erottele DC:tä. Ei näyttöä ulkoistamisen osuudesta. Työtunnit ja vienti avoinna.


## J/M ostajarakenne 19.12.2026
Ajo 50432720854 onnistui. jm-buyers/buyer-summary.json, commit 687d66e56763df627955e9620366ab208e8edde1. 14yn 2021/2024 ja 11h9 2015/2021, käypähintainen kotimaisen tuotoksen käyttö. J62_J63 suora vientiosuus 26.2% (2015), 48.0% (2024); M69_M70 17.4% -> 28.0%; M71 12.0% -> 12.1%. Vastanäyttö pelkälle kotimaiselle uudelleenjärjestelylle. 2021 aineistoversiot eroavat (J62_J63 vienti 8025.794 vs 7587.497 M€). Ei NVA-, GNI- eikä välillisen viennin mittari. 2008 puuttuu. M69 ja M70 eivät erotu. Ei päätelmää ulkoistamisen osuudesta.


## Digitaalinen omistus
DIGITAL_OWNERSHIP_CASES.md: e48933827829a4bd7175cdfe6d33d7f0c4205649. AMD, DoorDash ja Sega alkuperäislähteet tarkistettu; Supercell avoin. Lisäksi jm-buyers/value-added-bridge.json (0734b31): alustava 15ad/14yn/11h9 yhdistely, ei mitattu vientiarvonlisä eikä kansantulo. Ei uutta aineistoajoa.

Supercell alkuperäislähteet varmennettu ja Remedy alustavana itsenäisen listayhtiön verrokkina (ei varmennettu kotimainen määräysvalta). DIGITAL_OWNERSHIP_CASES.md commit ea5fbc2acf2dc166664c1a92968a851559a9b694. Vuoden 2016 ilmoitettu ja toteutunut omistus erotettu. Tulovirrat ja myyjien residenssi avoimia.

Fortum Uniper/Venäjä täydennetty olemassa olevaan AGORA_II_SYNTHESIS_v0.1.md, commit a44e95908bddbe59f4b1ecf7f9be2b1a88054f49. Fortumin rahavirtaluvut varmennettu; TrVM 10/2026 koko teksti ei palautunut, omistajaohjauksen tiedonkulku avoin. Ei uutta tutkimushaaraa.

TrVM 10/2026 vp PDF varmennettu s. 4–14, 18–20; synteesi täydennetty commit bcb7a6b1c104407635fdff1dd2b74ae8d715bc3d. Seuraava aineistotyö 2011–2025 omaisuusmyynnit, erilliset omistajatasot, ei vielä koottu. Puskurihypoteesi ei kausaalinen tulos.

SOLIDIUM_TRANSACTION_BASELINE.md: 2011–25 alustava transaktiopoiminta bed950b; 2025 tuloutus 585 = 363 osinko + 222 pääomanpalautus, SVOP täsmää, lähteet kirjattu commit 85690b936a6e6799e128cca9ddfb35e405c72a3a. Koko aikasarja ja budjettikäyttö avoinna.

STATE_ASSET_FLOWS.md: momentin 13.03.01 toteutumat 2023–25 ja Valtiokonttorin LKP-erottelu, commit 775b226326213cd5dac60383ea1e2ee88a0ebd71. Seuraavaksi 2011–25 tiliparit ja vuosittainen täsmäytys; käyttökohteet avoinna.

- 2026-12-19: More is more -hypoteesi ja kuuden lähtövuoden nettovastetesti kirjattu synteesiin (commit 6091ef09ecd13a3ba3286901134895e43f75bfae). Seuraava rajattu koe: CFC vs toteutunut kunnossapito vs korjausvelka ja palvelutaso, ilman kaksoislaskentaa; ei uutta tutkimushaaraa.
