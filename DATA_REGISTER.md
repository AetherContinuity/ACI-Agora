# Aineistorekisteri v0.1
10.12.2026

Kuopio 297, Siilinjärvi 749, Iisalmi 140, Vieremä 925, Kiuruvesi 263, Lapinlahti 402; vertailut MK11 ja SSS.

| Aineisto | Lähde | Tila |
|---|---|---|
| Väestö, muutto, työpaikat, työlliset, työnantajat, pendelöinti | StatFin 11re, 11a2, 115h/i/j/p | arkisto, replay 2009–24 |
| Tulorakenne ja tulonjako | StatFin 118w, 14ww | [haku](https://github.com/AetherContinuity/ACI-Agora/actions/runs/48557270198), 8320 solua, ei sama kuin ei-puuttuvien havaintojen määrä |
| Taksonomia | api.tutkihallintoa.fi/kuntatalous/v1/taksonomia | [36 linkkiä](https://github.com/AetherContinuity/ACI-Agora/actions/runs/48581381721) |
| KKTR, KKOTR | taksonomian blob-linkit | [38 ja 153 dimensiotietuetta](https://github.com/AetherContinuity/ACI-Agora/actions/runs/48581548236) |
| Kuntatalouden katalogi | prodkuntarest.westeurope.cloudapp.azure.com/rest/v1/json/aineistot | [haku onnistui](https://github.com/AetherContinuity/ACI-Agora/actions/runs/48582030181), sisältö tarkastamatta |

Säilytä raakadata, kysely, metatiedot, hakuaika ja SHA-256. Actions-artefaktit vanhenevat: arkistoi pysyvästi ennen vanhenemista. Älä yhdistä henkilö- ja asuntokuntapainotettuja mediaaneja. Tarkista hintavuosi, yksikkö, puuttuvat arvot, kuntarajat ja 2023/2025 tehtävämuutokset. Katalogi ja taksonomia eivät ole tilinpäätöslukuja.

## 10.12.2026 – kuntatalouden aineistotarkastus
[Haku](https://github.com/AetherContinuity/ACI-Agora/actions/runs/48584274966): 87/90 raporttia. [Auditointi](https://github.com/AetherContinuity/ACI-Agora/actions/runs/48585262074): 87/87 eheys ja sisäiset tunnisteet läpäisty. Lapinlahden KKTR 2024 ja KKOTR 2024/2025 löytyvät katalogista Jälkikorjattu-tilassa. Jatkossa huomioi Lopullinen ja Jälkikorjattu, valitse uusin julkaisu. Kuntien identiteettien riippumaton varmennus ja taksonomiakytkentä avoinna. KKTPA pidetään erillään toteumista, kunnes määritelmä varmennettu.
