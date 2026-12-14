# Ohjeet: *Beyond Investment* -teoksen uudelleenkirjoitus

14.12.2026. Koskee tiedostoa `research/beyond-investment-v2.md`.

## Periaate

Repo on arkisto, teos on ovi. Lukijan pitää ymmärtää jokaisen luvun väite avaamatta repoa. Nykyinen käsikirjoitus (`research/beyond-investment.md`, katselmoitu versio `cb58e97`) säilyy Git-historiassa. Uusi teksti kirjoitetaan yhtenäisenä kertomuksena tiedostoon `research/beyond-investment-v2.md`, ei muokkaamalla vanhaa.

## Kysymykset

- **Kehys:** onko yhteiskunnan kyky havaita muutos ja kohdentaa voimavaroja uudelleen heikentynyt?
- **Empiirinen ankkuri:** reaalinen nettopääomakanta kasvoi 21,8 %, BKT 4,2 % ja NKT 0,6 % vuosina 2008–2025. Mitä tapahtui?

Teoksen on annettava ankkurikysymykseen ainakin osittainen vastaus. Avaus ei saa luvata enempää kuin teos lunastaa. Jos aihe paisuu, rajaus kirjataan tiedostoon [`research/open-questions.md`](open-questions.md), ei tekstiin. (`maintenance-backlog.md` on korjausvelka-aineisto, ei tehtävälista.)

## Lukujen rakenne

1. Yksi havainto Suomesta, joka voisi osoittautua vääräksi. Muotoilu ei saa olla "voi eriytyä" vaan sen pitää kertoa, mitä tapahtui tai mitä on tapahtumassa.
2. Näyttö.
3. Vahvin vastanäyttö tai vaihtoehtoinen selitys.
4. Yksi lause siitä, mikä jää auki.

Kaikki muut varaukset kirjataan `research/claim-audit-v0.4.md`-tiedostoon, ei leipätekstiin.

## Kiellettyä leipätekstissä

- Prosessimerkinnät: "varmennettu", "tarkistettava", "käyttäjän mainitsemat".
- Sisäiset tunnukset: WEM, Satama, OGAS3, SM-015 §, ajonumerot, "Neljän markan maan kuva VII".
- Toistuvat varausfraasit, kuten "ei yksin osoita" ja "ei oleteta".
- Uudet aiheet.

## Luvut ja lähteet

- Jokaisen luvun on löydyttävä claim-auditista, `data/runs/`- tai `research-archive/`-kansiosta tai nimetystä alkuperäislähteestä. Uusi luku kirjataan ensin claim-auditiin.
- Lähteet merkitään loppuviitteinä.
- BKT:n kasvu 2008–2025 on 4,2 % kaikkialla (claim-audit: 222 016 → 231 397 M€).
- Irlannin luvuille (BKT +26 %, kotitalouksien käytettävissä oleva tulo asukasta kohden +2,7 %, 2015) tarvitaan sivuviite Beyond GDP:hen.

## Sisällölliset vaatimukset

- **Luku 1 (Agora):** pohjana on luonnosavaus. Säilytä lause "Olimme rakentaneet varsin perusteellisen järjestelmän, jonka avulla kykenimme dokumentoimaan, miksi emme vielä ymmärtäneet asiaa." Kerro, että Irlannissa BKT:n ja kotitalouksien tulojen ero johtui ulkomaisesta omistuksesta, Suomessa BKT:n ja NKT:n ero siitä, että pääomaa kertyi tuotantoa nopeammin ja sen kuluminen kasvoi kannan mukana. Ilmiöt ovat samankaltaisia, syyt eivät.
- **Luku 06:** vastaa ankkurikysymykseen [`research/nkt-anchor.md`](nkt-anchor.md)-muistion perusteella. Ydinhavainto: **kolme neljäsosaa vuosien 2008–2024 pääomakannan kasvusta meni rakennuksiin**, eli asuntoihin (57 %), muihin kiinteistöihin (18 %) ja julkisiin palvelurakennuksiin. Kuluminen kasvoi kannan mukana ja vei 84 % BKT:n kasvusta. Vertailuvuosi 2008 on huippu. Elektroniikan romahdus selittää tuotannon pudotusta, ei pääoman tuottavuuden laskua. Kerro, että olettamukset lyhytikäisistä eristä ja Nokiasta eivät pitäneet.
- **Asuntorakentaminen (luku 06 tai oma alaluku):** asuntopääoma kasvoi pienten kerrostaloasuntojen määrällä, ei koolla eikä laadulla (kerrosala 132 → 82 m² per valmistunut asunto). Aloitukset seurasivat korkoja: huippu negatiivisen Euriborin vuosina, romahdus vuosina 2022–2023. Esitä kaksi selitystä rinnakkain: luotto ja korot (ajoitus) sekä kotitalouksien pieneneminen (suunta). Älä ratkaise niiden välistä suhdetta, koska aineisto ei siihen riitä.
- **Kuntien rakentaminen:** paikallishallinnon reaaliset investoinnit nousivat 3,7 mrd. eurosta (2008) 6,4 mrd. euroon (2020) ennen sote-uudistusta. Tämä on konkreettinen perintötapaus: rakennukset jäivät ylläpidettäviksi, ja vastuu siirtyi osin hyvinvointialueille. Sopii lukuihin 06 ja 11.
- **Datakeskukset ja siirtoverkko (luvut 04 ja 09):** ne eivät näy vuoteen 2024 ulottuvassa pääomakannassa (energia 11 %, tietojenkäsittely 2 %). Esitä ne seuraavana investointiaaltona ja kysy, toistaako se rakennusaallon kaavan: suuri pääoma, pitkä ylläpitovastuu ja epävarma tuotos.
- **Beyond GDP:** lisää taulukko, jossa viisi perintöä on rinnastettu Beyond GDP:n käsitteisiin. Sarakkeet ovat "mitä Beyond GDP sanoo", "mitä otimme" ja "mitä lisäämme tai mistä olemme eri mieltä". Kerro, että kehikko on sukua pääomalähestymistavalle, jota käytetään esimerkiksi OECD:n How's Life -raportissa, Stiglitz–Sen–Fitoussin raportissa (2009) ja Maailmanpankin Changing Wealth of Nations -sarjassa. Oma lisä on T₀–T₃-aikataso ja aiheuttamisperiaate. Lue Beyond GDP:n kestävyyttä, taloudellista epävarmuutta ja luottamusta käsittelevät luvut, ei vain tiivistelmää.
- **Ihmisten perintö:** käsittele väestörakenne, huoltosuhde, eläkevastuut (työeläkelaitosten 283 mrd. euron rahoitusvarojen vastapuoli) ja osaamistaso. Viittaa sukupolvitilinpitoon ja valtiovarainministeriön kestävyysvajelaskelmiin. Lisää kotitalouksien pieneneminen: asuntokuntia +15 %, asuntoväestöä +6 % (2008–2025).
- **Maan perintö:** noin 394 000 asuntoa (12 %) ei ollut vakinaisesti asuttuja vuonna 2025, suurin osa rakennettu vuosina 1940–1989. Uutta rakennetaan kasvukeskuksiin ja vanhaa jää tyhjilleen muualle, ja molemmat kuuluvat perintöön. Luokka sisältää myös satunnaisesti käytetyt asunnot, joten älä kutsu kaikkia tyhjiksi.
- **Ihmisten perintö (luku 12), lisäys 14.12.2026:** eläkkeiden lisävuodet toteutuivat pääosin hoivassa, opetuksessa ja terveydenhuollossa; pisimpään jatkavat ne, jotka voivat muokata työtään (johtajat, yrittäjät); eläkkeellä työ on osa-aikaista. Osaamisputki: jos tekoäly sulkee sisääntulon altistuneisiin ammatteihin (Brynjolfsson, Chandar & Chen 2025/2026, kuvailevia, Yhdysvallat), kokeneilla ei ole 10–15 vuoden päästä seuraajia. Aineisto: research-archive/2026-12-14/older-workers/.
- **Luvun 12 runko, ehdotus:** siirto korista toiseen. Luku 02 (yhtiö rakentaa, velka on julkista), 06 (kunnat rakensivat, ylläpito hyvinvointialueille), 08 (veropohja sulaa, kuluminen jää), 10 (päästövaje jousto-ostoiksi), 11 (eläkemeno työttömyysturvaksi). Jokainen kori on tasapainossa erikseen; kokonaisuutta ei katso kukaan.
- **Luku 11:** käsittele Suomen olemassa olevat palautemekanismit, eli Valtiontalouden tarkastusvirasto, Talouspolitiikan arviointineuvosto, Väyläviraston jälkiarvioinnit ja VATT, sekä vastanäyttönä että aineistona.
- **Tapausten valinta:** perustele, miksi juuri nämä tapaukset on valittu. Ota mukaan ainakin yksi tapaus, jossa palautesilmukka toimi.
- **Perintötesti:** vie se yhden tapauksen läpi loppuun asti, mieluiten F-35, koska siitä on Norjan, Kanadan ja Yhdysvaltain vertailuaineistoa.

## Kirjallinen taso

Säilytä nämä lauseet:

- "Hallinnollista määritelmää voidaan muuttaa seuraavassa kokouksessa. Metsän ekologista historiaa ei."
- "Korjaantumista odottava yhteiskunta ei ole muuttumattomassa tilassa."
- Luvun 12 avaus suvereniteetista.

Luvun 12 avaus on teoksen teesi, joten kehitä sitä luvusta 04 alkaen. Teoksen empiirinen keskushavainto on rakennuksiin kertynyt pääoma, ja sen pitää näkyä jo luvussa 1. Avauksen kysymykseen "Mitä oli tapahtunut?" vastataan: pääomaa kertyi rakennuksiin, jotka tuottavat vähän mutta vaativat ylläpitoa pitkään. Luvut 07–10 kirjoitetaan tarkistuslistoista kertomukseksi.

## Kirjallinen linja (luvut 1 ja 06 mallina)

- Rauhallinen, tutkiva ja hieman itseironinen kertoja. Itseironiaa ei lisätä erikseen; se syntyy tutkimuksen ja todellisuuden kitkasta.
- Konkreettinen suomalainen tapaus ennen käsitteellistä tarkastelua.
- Numerot kertomuksen palveluksessa, eivät sen korvikkeena.
- Vastanäyttö osana päättelyä, ei kirjoittajan suojavarusteena.
- Luvun lopussa ajatus, joka jää mieleen. Malli: "Kansantalouden tilinpidossa molemmat ovat pääomaa. Perintönä ne ovat eri asioita."
- Teos ei ole syytekirjelmä talouspolitiikkaa vastaan, vaan tutkimusmatka siihen, miksi järkeviltä vaikuttavat yksittäiset päätökset eivät välttämättä muodosta järkevää kokonaisuutta.
- Teksti ei väitä enempää kuin aineisto kertoo: ajallinen yhteys ei ole syy-yhteys, koko ei ole laatu.

## Työjärjestys

1. Kirjoita koko teksti ensin.
2. Tarkista luvut claim-auditia vasten.
3. Tee yksi katselmointikierros, johon osallistuu vähintään yksi ihmisasiantuntija (kansantaloustieteilijä tai julkisen talouden asiantuntija).

Kevyitä toimituskierroksia ei tehdä lisää.
