# Vahdinvaihto 11.12.2026 – välikatselmus

Agora on avoimen alueellisen talouden oppimisalusta. A3 arvon kohdentuminen, A5 julkinen rahoituspohja, A6 uudistumisen aikajänne. Varannot, virrat, omistus, päätösvalta ja aika. Ei yhdistelmäindeksejä eikä oletettua vaikutussuuntaa. Sataman fyysinen ja omistajatalouden mallinnus jää Satamaan.

## Toteutettu laskenta
- P1 kuusi kuntaa: historiallinen vertailu 48617998964, alueellinen rakenne 48601418088 (96 kuntavuotta), kotitaloustulot 48641146833, tulohajotelma 48643807378, konteksti 48647181081, vertailu 48648932375. Aiemmin raportoidut onnistuneet ajot; ei tässä katselmuksessa uudelleen tarkastettu. 2021–24 reaalinen kotitalouksien yhteenlaskettu käytettävissä oleva tulo laski kaikissa kuudessa kunnassa; ei yksilö- tai kausaalipäätelmä. Tulohajotelman 10 yli 3 euron residuaalia avoinna. Aluejaot ja 2023 sote-katkos huomioitava.
- A5 kuntatalous: 90 raporttia, 5110 taksonomiakytkentää; fiscal structure 48722109595 success tarkistettu tässä katselmuksessa. Tulokset katselmoitu RESEARCH_LOG.md:ssa; DATA_REGISTER.md:ssa osittainen ulkoinen varmennus. Vuosittaisten taksonomioiden semanttinen vastaavuus avoin. Ei dynaamista M04/M05-kytkentää.
- Kansantalous: national-data 48737999094, kolme onnistunutta taulua 15a9,15ae,15af; 71808 solua, 54392 ei-puuttuvaa. 15ac ja 15aj puuttuvat, completion 48738390716 HTTP403. Ei estä nykyistä laskentaa.
- National income replay 48740285468 success, 51 vuotta 1975–2025. SHA-tarkastus ja taseidentiteetit läpäisty. Käypähintainen nettoinvestointi 2022 13,507 mrd €, 2024 4,050, 2025 4,413. Ulkomaiset nettoensitulot 2025 +0,495 mrd €. Ei reaalinen trendi eikä omistuksen kausaalivaikutus. 2024–25 ennakollisia.
- National capital structure 48742040083 success tarkistettu tässä katselmuksessa; omaisuuslajit ja hintaperusteet eroteltu. Tulokset katselmoitu RESEARCH_LOG.md:ssa. Ketjutettuja volyymeja ei vähennetä eikä päällekkäisiä omaisuusluokkia summata. 15ae per capita vielä analysoimatta.

## Avoimet tutkimushaarat
- Pääomakannan reaalinen kehitys: asunnot, muut rakennukset, infrastruktuuri, koneet, T&K; erottele suhdanne ja pidempi kehitys.
- Omistus ja rahoitus: kuvitteelliset Mutikainen ja Rami; Juankoski historiallinen vertailu, Yara/Mondi ja Ponsse/Olvi mahdollisia tapauksia. Kotimaisen pääoman organisointi, eläkevarat, ulkomaiset tulovirrat. Ei oletusta kotimaisen omistuksen paremmuudesta.
- Kuopion Energia: omistajan varannot, virrat, päätösvalta ja myyntitulojen käyttö; Sataman I-kerros, Agora hyödyntää tuloksia.
- Investointien elinkaari: Myllykosken atNorth-rakentaminen, käyttäjän toimittama Ylen artikkeli 5.12.2026; tilapäinen kysyntä vs pysyvä tuotanto ja paikallisten yritysten kapasiteettiriski. Ei vielä seurantasarjaa. Datakeskusten IT-uusiminen ja poistot, PtX, asuntorakentaminen. Ei oletettua verovaikutusta.
- Panos-tuotos: kotimainen ja välillinen tuonti; tauluehdokkaat 14yn/14yp/14yg/14yq/14yr varmennettava alkuperäisestä metadatasta. Hakukoe erillisessä haarassa; ei numeerista aineistoa.
- Henkilöstövuokraus: research/staffing-sector.md, TOL 78200, palkkasumma, HTV, jalostusarvo, verot, omistus, ulkomaiset palvelut. Ei vielä aineistopoimintaa. Yritysyksikkö vs oikeushenkilö, historiallinen toimialajäsenyys, työntekijän verotus ja sosiaaliturva erotettava. Ulkomaiset tytäryhtiöt (ulkoy) tarkkuus avoin.

## Lähdevarmennus ja seuraava työ
Aiemmissa keskusteluissa ja tutkimuspäiväkirjassa on lähdevarmennetuiksi kuvattuja lukuja, joiden alkuperäislähteiden tarkastusta ei pystytä tässä katselmuksessa osoittamaan. Juankoski, omistajanvaihdosbarometri, Finnvera, SKAL, eläkevarat, yritysverot (Barona/StaffPoint ja toimiala), kuntatalouden yksiköt ja Y-tunnukset sekä staffing-sector.md:n lähde- ja luokitusväitteet pidetään varmennusjonossa; ei käytetä empiirisinä tuloksina ennen alkuperäislähdetarkastusta. Ei väitteitä veronkierrosta. Arkistoi vanhenevat Actions-artefaktit.

Järjestys: 1) pääomarakenne- ja A5-katselmukset tehty, 2) viimeistele pysyvä arkistointi ja lähdevarmennus, 3) jatka panos-tuotos- ja henkilöstövuokrausaineistoja metadatasta lähtien, 4) täydennä sektoritulovirrat ja tapaustutkimukset. Ei uusia laskentamoduuleja ennen tarvetta. Etsi vastanäyttöä.

Aiempi vahdinvaihto säilyy Git-historiassa. Lue myös MANUAL.md, DATA_REGISTER.md, EXPERIMENTS.md ja RESEARCH_LOG.md.

## Tutkimuksellinen jatkuvuus – 11.12.2026

Lähtökohta on ACI:n essee *Toistaako historia itseään?* (9.12.2026): kuinka nopeasti instituutiot tunnistavat muutoksen ja kuinka paljon aikaa niillä on? Historiallinen vertailu ei ole ennuste. BKT, nettokansantuote, kansantulo ja kotitalouksien käytettävissä oleva tulo mittaavat eri asioita. Agora tutkii alueellista uusiutumista eikä todista ennalta valittua poliittista selitystä.

Ajatusketju: essee → kuusi kuntaa (Kuopio, Siilinjärvi, Iisalmi, Vieremä, Kiuruvesi, Lapinlahti) → Mutikainen ja Rami → omistajanvaihdokset ja Juankoski → Kuopion Energia → pääomien kohdentuminen → mittarit ja institutionaalinen havaintokyky. Mutikainen on kuvitteellinen tapaus: kannattavan yrityksen myynti ulkomaiselle omistajalle, myyjän sijoitus viinitilaan ja tuotantoketjun mahdollinen uudelleenjärjestely. Rami havainnollistaa osaamisen ja rahoituksen mahdollista eriytymistä. Erota omistajanvaihdos, rahoitusvarallisuuden kauppa, uusi kiinteä pääoma ja myyjän varojen myöhempi käyttö. Ei oletusta omistajan kansallisuuden vaikutussuunnasta.

H6: rahoituksen, vakuuskäytäntöjen, osaamisen ja hankekehityksen järjestäytyminen voi hidastaa pääoman uudelleenkohdentumista. Vastanäyttöä olisi nopea uudelleenkohdentuminen tai korjausinvestointien toteutuminen ilman rahoitusrakenteen muutosta. Korjausvelka ei ole sama kuin poistot. Pääomakannan kasvu ei yksin osoita tarkoituksenmukaista kohdentumista.

Käyttäjän tutkimushalliesimerkissä viisi henkilöä mittasi käyttöastetta kannattavuuden selvittämiseksi; laskutus ja rahamäärä olisivat olleet lähempänä tavoitetta, käyttöaste taas relevantti kapasiteettipulassa. Esimerkki on havainnollistus, ei näyttö julkishallinnon toiminnasta. Kysy, mitä mittari mittaa, mitä tavoitellaan ja mikä on rajoittava tekijä. Osatoimijat voivat toimia rationaalisesti omien tavoitteidensa mukaan ilman että kokonaisuus uusiutuu. Tarkastele ministeriöitä, virastoja, keskuspankkia, kuntia ja työmarkkinajärjestöjä tiedon, päätösvallan, resurssien ja aikajänteen kautta.

A6 sisältää myös median, sosiaalisen median ja LLM:t. Erota alkuperäinen havainto, valikointi, tulkinta, kansalaisen tilannekuva, äänestys, päätös ja toteutus. Tiedonkäsittely voi tehostua samalla kun alkuperäinen tiedontuotanto heikkenee; vaihtoehtoisesti uudet välineet voivat parantaa havaintokykyä. Havaintovelka on alustava käsite, ei mitattu suure. Taloudellisen ja tiedollisen päätösvallan maantieteellinen eriytyminen on tutkimuskysymys. Älä päättele altistumisesta toteutunutta äänestysvaikutusta. Reuters- ja LLM-tutkimusluvut varmennettava alkuperäislähteistä. Myös Agoran omat LLM-tulkinnat kuuluvat kritiikin piiriin. Ei uutta moduulia tai indeksiä.

## Konkreettinen jatkopiste

Actions-artefaktit (ajo / artefakti): 48588932659 / 16426137978 municipal-accounts-complete; 48591237846 / 16425133195 municipal-mapped; 48591395872 / 16427061353 municipal-indicators; 48722109595 / 16489924078 a5-fiscal-structure; 48742040083 / 16499323126 national-capital-structure. Kaikki olivat saatavilla 11.12.2026, vanheneminen 10.–11.3.2027. Keskustelussa muodostettu Agora-aineistoarkisto-2026-12-11.zip; pysyvää repoarkistointia ei vahvistettu. Tarkista arkiston todellinen sisältö, tiivisteet ja julkaisuehdot ennen tallennusta.

Panos-tuotos: branch experiment/pt-metadata-20261211, commit 421c7d0e650e9b884177f15d353daba775ee9a91, .github/workflows/pt-metadata.yml. GET suoraan StatFin API:sta, alkuperäinen metadata, hakuajat, SHA-256, muuttujakoodit, artifact pt-metadata. Tarkistuksessa ajot: 48820289618 completed success; 48820289885 completed success; 48820289456 completed success; 48820289665 completed success. Tarkista ajo ennen uuden työn luomista. Varmista taulujen sisältö metadatasta, älä luota keskustelussa esitettyihin taulunimikkeisiin. Sen jälkeen rajattu POST, taseet ja yksiköt; suora ja välillinen tuonti, arvonlisä ja työpanos erillään. Valtakunnalliset kertoimet eivät sellaisenaan ole kuntakohtaisia havaintoja.

Infrastruktuuri: aci-pxweb-proxy/worker.js tukee GET/POST StatFin ja Vero, JSON-stat2/CSV. aci-haka-proxy/wrangler.toml sitoo PXWEB-palvelun. Lähdekoodi tarkastettu, toimivaa verkkopäätepistettä ei varmennettu tässä istunnossa. Haka autentikoitu; älä pyydä salaisuuksia keskusteluun. Geno/Satama ja Tikka eivät ole automaattisesti Agoraan kytkettyjä. Ei uutta proxya ilman osoitettua tarvetta.

Työtapa: jatka toteutuksesta, älä aloita inventaariota uudelleen. Tarkista RESEARCH_LOG.md ja DATA_REGISTER.md sekä ajot. Erota tehty, raportoitu, varmennettu ja avoin. Älä ilmoita laskentaa, arkistointia tai testejä onnistuneiksi ilman näyttöä. Päivitä vahdinvaihto ennen keskustelun täyttymistä.

## Uusin jatkopiste – 11.12.2026, iltasessio

Lue RESEARCH_LOG.md:n viimeinen osio ”Kansallisvarallisuuden käyttöhistoria ja yritystapaukset”. Se säilyttää Yaran, Tuiken, Meyer Turun, Fortumin ja Soneran tutkimuspolut, tutkimusten tilaajat ja rajaukset sekä lähdevarmennuksen rajat. Meyer on tärkeä mahdollinen vastatapaus. Kansallinen nettotulo ja kertyneen pääoman uudelleenkohdentaminen ovat yhdistävä kysymys.

Jatka olemassa olevasta international-income-metadata.yml-ajosta (kokeiluhaara experiment/pt-metadata-20261211, commit 04c577afe0fd112fd118d8f616d6a1b84e23f62b), ei uutta inventaariota. Tarkista ajon tila ja metadata ennen poimintaa. Yritystapausten luvut eivät ole tässä varmennettuja. Reaalisen pääomakannan ja toimialojen aineistot on arkistoitu kokeiluhaaraan ajossa 48862583556; hajotelmien arkistointi vielä avoin. Tämä jatkopiste täydentää aiempaa vahdinvaihtoa.

## Uusin jatkopiste – 12.12.2026
Lue RESEARCH_LOG.md:n osio ”Energiantuonti ja systeemin kumuloituva muutos”. Energia-ajo 48883580750 onnistui, korjaus 67b8395db11c13fb1eb616ee89f80184737da65c. Varmennetut 2021/2022/2025 luvut ja tulkintarajat kirjattu. FDI 2013–2025 nettotulo +53,827 mrd. euroa, tarkat luvut edellisessä tutkimuslokin osiossa. Pysyvä energia- ja FDI-raakadata-arkistointi vielä avoin. Käyttäjän nimenomainen metodologinen linja: systeemin ymmärtäminen, ei syyllisten etsiminen. Tytäryhtiötalous ja arviointivirheiden kumuloituminen ovat tutkittavia mekanismeja, eivät valmiita johtopäätöksiä. Jatka arkistoinnista ja olemassa olevan aineiston analyysistä, älä aloita alusta. Tuontilasku ei ole energian loppukäyttäjähinta.

## Jatkopiste – maksutase 12.12.2026
Energia ja FDI arkistoitu ajossa 48887277935, branch commit b6bf1e7. FDI-kannan jäännöslaskenta kirjattu RESEARCH_LOG.md commit 674a96e. Maksutaseen 12gg ULK 2006–2025 bruttovirrat: ajo 48888049278 success, 200 vuosiriviä tallennettu tutkimuslokiin commit b896683. Suurin credit-debit-net poikkeama 4 M€, syy tarkistettava. Vuonna 2025 sijoitustulot 28670/28596/75 M€, FDI-suuntaperiaatteen nettotulo 5058 M€ eri rajauksella; erotusta ei nimetä suoraan portfolio- tai korkotuloksi ilman täsmäytystä. Seuraava: arkistoi 12gg raakadata, tarkastele 12gl konsernivelkoja ja etsi sijoitustulojen tarkempi erittely. Ei uutta inventaariota.

### 12.12.2026 jatko
Konsernivelka 48888324561, sektorivelka 48889887297, ulkomainen varallisuusasema 48890676186 onnistuneet; havainnot ja rinnakkaistarkastelu RESEARCH_LOG.md. Seuraavaksi 12gj:n transaktiot, arvonmuutokset ja muut muutokset, vuositaseen täsmäytys. Arkistoi myös gross-primary-income, group-debt, sector-debt, external-balance aiemmalla arkistotyönkululla. Älä tulkitse varallisuuskannan kasvua sijoitusvirraksi tai syy-yhteydeksi.


## Vahdinvaihto — 12.12.2026, uusin ensisijainen jatkopiste
Tämä osio ohittaa aiempien jatkopisteiden vanhentuneet työjonot, ei poista tutkimushistoriaa. Käyttäjä pyysi vähentämään keskeneräistä työtä ja varmistamaan vahdinvaihdon sovelluksen toistuvien virheilmoitusten vuoksi. Virheen syytä ei tunneta.

### Lue ensin
- main: RESEARCH_SYNTHESIS_2026-12-12.md (§11–19), RESEARCH_LOG.md tarvittaessa, DATA_REGISTER.md.
- tutkimushaara experiment/pt-metadata-20261211: research-archive/2026-12-12/source-runs.json ja municipal/building-inventory.json.
- Älä aloita uutta inventaariota tai moduulia. Tarkista lähteet ja toteuta seuraava rajattu työ.

### Varmennettu tila
- Reaalinen pääomakanta 2008–2025 +21,8 %, reaalinen NDP +0,6 %. Koe 1, 2a ja 2b laskettu; syyt avoimia. C ei ole tilastollinen jäännös eikä automaattinen luokitus.
- Rahoitusarkisto: ajo 48951645928 success, push be187a8, 11 aineistoa, 61 alkuperäistä tiedostoa + 11 tarkistelistaa + lähderekisteri = 73 tiedostoa. Lähderekisteri luettu reposta. Alkuperäisten manifestien vastaavuus vielä tarkastamatta. Konsernirahoitusajo 48945200781 success, tuloslokia ei vielä analysoitu; aineisto ei yksin tunnista konsernin sisäisiä lainoja.
- Kuntatalous: ajo 48951775433 success. Arkisto tutkimushaarassa research-archive/2026-12-12/municipal. Lähdeajot 48588932659 (municipal-accounts-complete, 90 raporttia) ja 48591237846 (municipal-mapped). building-inventory.json luettu: 94 tiedostoa, 7 hakusanaosumia sisältävää tiedostoa. Seulonta ei osoita kattavuutta. Raakaraportit sisältävät koodeja, joten sanahaku yksin ei riitä.
- municipal-mapped/accounts.csv: 32 hakusanaosumaa, mm. Rakennukset / Buildings. Koko CSV:n hakuyritys ei palauttanut näkyvää tulosta ennen käyttäjän virheilmoitusta. Älä väitä tarkastaneesi sitä.
- Lapinlahti 402-2025-KKTR.json: kommentti "Arvo OK. Lapinlahden kunta on myynyt tytäryhtiölleen sotekiinteistöt lainarahalla." Kommentti ei vielä osoita kauppahintaa, rahoittajaa tai konsernin nettovaikutusta. 402-2021-KKOTR.json: kommentti tytäryhteisön kiinteistön alaskirjauksesta. Ei oletusta samasta kiinteistöstä.
- Kiuruvesi §18: alustava kouluverkkotapaus, ei toteutuneen investoinnin jälkiarviointi. §19 ennakkokirjaus, commit 3f12128: tekninen vs toteutunut käyttöikä, viisi kustannuserää erikseen, ei kaksoislaskentaa, kysynnän ja teknisen vaurion erottelu. Alkuperäiset kuntotutkimukset tarkastamatta.

### Seuraava tehtävä (P1)
1. Lue accounts.csv rajatuissa osissa tai käytä olemassa olevaa Actions-työnkulkua tuottamaan pieni yhteenveto CSV:n sarakkeista, rakennuskäsitteiden koodeista, yksiköistä, raportointikokonaisuuksista ja kunta-vuosi-kattavuudesta. Älä nouda koko suurta tiedostoa keskusteluun. Selvitä myös koodien avulla alkuperäisten 90 raportin sisältö. Erota tasearvo, investoinnit, pinta-ala, ylläpito, käyttöaste ja kunta/konserni.
2. Selvitä mitä voidaan laskea kuudelle kunnalle (Kuopio, Siilinjärvi, Iisalmi, Vieremä, Kiuruvesi, Lapinlahti). Alkuperäinen 2009–2024 paneeli säilyy; lyhyempi aineistokattavuus ilmoitetaan. Sote 2023 ja TE 2025 katkokset.
3. Lapinlahden kiinteistökaupan alkuperäiset päätökset ja tilinpäätökset; Kiuruveden kuntotutkimukset ja investointipäätökset. Vasta sitten laskenta ja tulosten kirjaus synteesiin. Ei C-luokitusta ilman realistista vaihtoehtoa ja näyttöä vältettävissä olleesta menetyksestä.

### Muu työjono
P2 Koe 3 Länsirata (§17): alkuperäisten lähteiden varmennus, Veikkolan rajaus, H/K vs BKT vs fiskaalinen nettovaikutus, takausvaltuus vs myönnetty takaus, EDP vs budjetti. OGAS3 traces/lansirata-trace-2026-09-07.json luettu, sen lähteitä ei vielä uudelleen varmennettu.
P3 Yara/GrowHow ja tytäryhtiötalous: OGAS3 traces/kronikka-paattyneet-2026-09-16.json vielä lukematta; yritysten tilinpäätösluvut varmennettava alkuperäisistä PDF:istä. Myös aiemmin raportoidut Pyhäjoen ja puolustusmenojen luvut vaativat alkuperäislähteiden tarkistuksen. Älä toista niitä varmennettuina.
P4 Agora v0.2: kokoa tulokset ja vastanäyttö, ei ennen aineistotarkastusta. Arkistojen yhdistäminen mainiin erillisen katselmoinnin jälkeen.
Muut ACI-linjat (Satama S2, WEM, HEM, SM-024, AMOC, SEFI-R, Tikka/CORVUS) eivät ole tämän vahdinvaihdon aktiivinen työjono; niiden live-tilaa ei tarkastettu.

### Protokolla
Repo on pysyvä muisti. Pienet työvaiheet, tarkista tulos ennen onnistumisväitettä, kirjaa lähde, ajotunniste, commit, rajaukset ja seuraava konkreettinen tehtävä. Erottele havainto, tulkinta, hypoteesi ja varmennus. Päivitä HANDOVER.md työvaiheen päättyessä. Ei uusia tutkimuslinjoja ilman käyttäjän päätöstä. Emme etsi syyllisiä vaan ymmärrämme systeemin toimintaa.


## Ensisijainen jatkopiste — tutkimuksellinen välikatselmus 12.12.2026
Lue DECISIONS.md:n 12.12.2026 merkintä (commit edcc5f29249dd9e453a186e0d1cb8de765eb4bc6). Käyttäjä hyväksyi paluun alkuperäiseen tutkimuskysymykseen. Aiemmat työjonot säilyvät historiassa, mutta Kiuruveden yksityiskohtainen menohaku ja muut uudet aineistohaut ovat tauolla. Seuraava työ: olemassa olevien kokeiden näyttö- ja vastanäyttökatselmus, tutkimuskysymysten priorisointi ja vasta sitten v0.2. Ei uusia moduuleja tai mittareita. Nivan viimeisin tallennettu tarkastelu synteesin §20, commit d3e8ce7. A/B/C määritelmät synteesin §10, ei uudelleennimeämistä. Reagointiajan ja sopeutumisajan suhdetta ei vielä osoitettu.


### Jatkopisteen tarkennus — H6
DECISIONS.md:n H6-priorisointi, commit 096b0a87a4232192f486acfac9bd45cb48eac15d. Tarkista olemassa olevista tapauksista muutos, tunnistaminen, uudelleenkohdentamisen alku ja valmistuminen sekä vastanäyttö. Puuttuva ajankohta jää avoimeksi. Ei uusia hakuja tai moduuleja ennen katselmuksen valmistumista. H6 ei ole validoitu.

## 12.12.2026 — v0.2 katselmusluonnos
[RESEARCH_SYNTHESIS_v0.2.md](https://github.com/AetherContinuity/ACI-Agora/blob/ac7dd6008854e8e0af70e1fa5b4af47e49761c11/RESEARCH_SYNTHESIS_v0.2.md) luotu commit ac7dd6008854e8e0af70e1fa5b4af47e49761c11, takaisinluettu. V0.1 säilytetty. Seuraava: katselmoi v0.2, tarkista 2008–15 ajoitus ja OGAS3:n olemassa oleva näyttö ennen uuden kokeen valintaa. Työtuntien alkuperäisarkiston pysyvä kopio ja riippumaton tarkistus avoimia. Ei uutta aineistohakua tai laskentaa.

## 12.12.2026 — viimeisin käyttäjän rajaus
Nykytilanne ensisijainen, historia vertailuaineisto. DECISIONS.md commit 3f01c9c92afe9b841d7813223ae59a50fd0ab568. V0.2 §6:n historiallinen jatkopolku väistyy tämän rajauksen tieltä. Seuraava: nykyisten voimavarojen, velvoitteiden, uudistumistarpeiden ja reagoinnin näyttökatselmus olemassa olevista aineistoista. Ei uutta historiallista lähdehakua. Tikka-katselmuksen tiivistelmä tallennettu päätöslokiin, ei sanatarkkaa kopiota.

## 12.12.2026 — nykytilanteen lähtökuva ja tallennus
[research/current-baseline-2026.md](research/current-baseline-2026.md) luotu ja täydennetty, viimeisin tutkimuscommit 2465482fc45f91f56581b09c3c43e62584f932a3. Käyttäjä edellyttää tutkimuksen tallennuksen ylläpitoa työn rinnalla. Seuraava: olemassa olevien aineistojen sidotut velvoitteet ja uudistumistarpeet; nimellinen NDP/NNI/B6N ja täsmäytysjäännökset edelleen avoimia. Päivitä tutkimustulos, lähdeviite, rajat ja handover työvaiheittain; varmista takaisinluvulla. Ei rinnakkaista mallia.

## 12.12.2026 — velvoitteiden katselmus
Puolustuksen aiempi näyttö koottu research/current-baseline-2026.md:hen. Seuraava: velanhoito, erääntymiset ja velkakäsitteiden rajaus olemassa olevista repoista. Ei tulkita sektorivelka-arkistoa EDP-velaksi ilman metatietoja. F35-ristiriita avoin.

## 12.12.2026 — velanhoito
Nykytilanteen lähtökuva täydennetty WP-017/SM-016-aineistolla. Erääntymisprofiili ja 2026 korkototeuma avoimia. Seuraava: infrastruktuurin uudistamistarpeet olemassa olevasta ACI-korpuksesta; ei summata ehdollisia vastuita velkaan.

## 12.12.2026 — infrastruktuuri
Nykytilanteen lähtökuva täydennetty v0.1 §20 ja CN-028:n perusteella. Fyysiset kunto- ja uusimistarpeet avoimia; seuraavaksi etsi olemassa olevista repoista niiden alkuperäisaineistot. Ei uutta korjausvelka-arviota.

## 12.12.2026 — infrastruktuurin lähdetäydennys
Nykytilanne, aineistorekisteri ja tutkimusloki päivitetty. Väylävirasto 35/2026, VVY 2020 ja HE40/2025. Seuraava: rakentamisen kapasiteetin siirrettävyys olemassa olevista työpanos- ja toimialatiedoista; PDF-arkistointi avoin.

## 12.12.2026 — kapasiteetin liikkuvuus
RT/VM lähdetäydennys tallennettu nykytilanteen lähtökuvaan, rekisteriin ja lokiin. Seuraava: rakentamisen alatoimialojen työpanos ja yrityskanta, siirtymät vs poistuma. Ei oleteta ulkomaalaisten poistuneen Suomesta kansalaisuuden perusteella.

## 12.12.2026 — seuraava kapasiteettikoe
Tutki olemassa olevista repoista toteutuneen datakeskusrakentamisen ja muun rakentamisen kysyntä sekä alihankintaketjujen siirtymä. Käyttäjän havainto painopisteen muutoksesta tallennettu. Ei oleteta vapautunutta kapasiteettia eikä syrjäytymistä.

## 12.12.2026 — datakeskusrakentamisen vastakoe
SM-023 §08 poimittu nykytilanteen lähtökuvaan. Googlen 2027–28 arvio ei toteuma. Seuraava: toteutuneet hankkeet ja urakoitsijasiirtymät, olemassa oleva aineisto ensin. Ei uusia mittareita.

## 12.12.2026 — Q3-vastakoe
Nykytilanne täydennetty VM/SRV/YIT alkuperäislähdeotteilla. Kysyntärakenteen muutos tuettu, H6:n resurssisiirtymä avoin. Seuraava: yhteenveto nykytilanteen näytöstä, ei laajaa yritysinventaariota.

## 12.12.2026 — nykytilanteen välikatselmus valmis
research/current-baseline-2026.md sisältää synteesin. Seuraava: miten tunnistettu uudistamistarve muuttuu rahoitetuksi päätökseksi ja toteutukseksi; olemassa olevat tapaukset ensin. Väestö ja energia vielä katselmoimatta. Ei laajaa yritysinventaariota eikä uutta mallia.

## 12.12.2026 — institutionaalinen mekanismi
Kuopio rajattuna Geno-viitetapauksena tallennettu nykytilanteen lähtökuvaan. Seuraava: vertaa tunnistetun tarpeen rahoitus- ja päätösketjua olemassa olevaan Agora/OGAS3-tapaukseen. Ei uutta Kuopio-mallia. Päätösstatus ja alkuperäislähteet avoimia.

## 12.12.2026 — institutionaalinen vertailu
Kuopio ja Kiuruvesi rinnastettu nykytilanteen lähtökuvassa. Seuraava: tunnistamisen, rahoituksen ja toimeenpanon erottelu olemassa olevissa tapauksissa. Ei uutta Niva-selvitystä. Alkuperäiset päätösasiakirjat ja toteuma avoimia.

## 12.12.2026 — työttömyys ja väestö
Nykytilanteen lähtökuva täydennetty lokakuun 2026 työttömyystiedoilla. Seuraava: aluepaneeli, työttömyyden kesto, kuntien etuusvastuut ja väestörakenne. Ei uutta moduulia eikä työttömyyden kokonaiskustannusarviota ilman vastaoletusta.

## 12.12.2026 — vältä työmarkkinatutkimuksen toistoa
DA-006 ja WP-TBD päärepossa, WP-008 viite. Hyödynnä olemassa oleva teoria ja Agora-ajo 48722109595. Täydennä vain nykytilanteen puuttuvat kuntakohtaiset etuusvastuut ja nettomenot; alkuperäislähteiden varmennus. Ei uutta indikaattoria tai moduulia.

## 12.12.2026 — etuusvastuu
Valtakunnallinen 2025 781,133 M€, 2026 tammi–elokuu 593,871 M€ (+23 %). Seuraava THL Sotkanet 6419 kuusi kuntaa, kompensaatio ja nettomenot. Ei tulkita bruttomaksua uudistuksen nettokustannukseksi.
