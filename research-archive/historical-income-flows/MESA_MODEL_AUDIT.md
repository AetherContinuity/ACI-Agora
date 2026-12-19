# MESA – vanhan talousmallin tarkastus
19.12.2026 · v0.1 · koodikatselmus, ei korvaava laskentamalli.

Lähde: https://github.com/AetherContinuity/aethercontinuity.github.io/blob/main/tools/sgfa_skenaariot_2025_2040-3.html (T-001 v1.0, maaliskuu 2026), calcNode.

2030 perusskenaario: chp=150 MW, cf=.45, hy=8760, fossil=120 €/MWh, dh=60 €/MWh, co2=110 €/t. fuelE=591300 MWh; fossilSave=70.956 M€; heatRev=31.22064 M€; co2Rev=18.21204 M€; vppRev=1.32 M€; opex=13.2 M€; EBITDA=108.50868 M€; capex=207 M€; ncf=88.9771176 M€/v. Nämä ovat koodin laskennallisia arvoja, eivät toteutuneita kassavirtoja. IRR noin 42.96 % tasaisella 20 vuoden kassavirralla, ei sama kuin SP-002:n 15–19 %.

## Löydökset
- PtX-sähkön hankintakustannusta ei eritellä; opex on kiinteä 0.088 M€/MW/v. Ei näyttöä että se kattaisi korvaavan polttoaineen tuotannon.
- fuelE=chp*cf*hy ja heatMW=chp*.88 eivät määritä polttoaine-, sähkö- ja lämpötehojen tasetta. Ei voida osoittaa energiataseen sulkeutumista.
- Vältetty polttoainekulu ja lämmön bruttomyynti yhdistetään ilman eksplisiittistä vertailulaitosta; kaksoislaskennan riski, ei vielä osoitettu kaksoislaskenta.
- Fossil-hinnan skenaariokuvaus viittaa CO2-kustannuksen vaikutukseen; erillinen co2Rev voi olla päällekkäinen. Tarkistettava hinnan määritelmä.
- IRR käyttää EBITDA*.82 tasaista kassavirtaa 20 vuotta; ei eriteltyjä veroja, uusintainvestointeja, käyttöpääomaa, rakentamisjaksoa tai jäännösarvoa. Haku rajattu 0–100 prosenttiin.
- PtX-upside on methP*8/1000 M€/v ilman erillistä tuotantokustannusta; 35 €/MWh aktivointikynnys ei vaikuta calcNode-funktion kassavirtaan.

## Päätelmä
T-001:n kannattavuuslukuja ei tule käyttää investointipäätöksen tai kansantaloudellisen paremmuuden näyttönä. Tämä ei osoita MESA-arkkitehtuuria kannattamattomaksi. SP-002:n erillisen laskennan alkuperä ja muut laskurit vielä tarkastamatta. Seuraava rajattu tehtävä: fysikaalinen energiatase ja vertailulaitoksen inkrementaalinen kassavirta. Ei muutoksia alkuperäiseen laskuriin tai julkaisuihin.
