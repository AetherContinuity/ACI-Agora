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

## Täydennys 10.12.2026
90/90 raporttia: [48588932659](https://github.com/AetherContinuity/ACI-Agora/actions/runs/48588932659). Taksonomiakytkentä 5110/5110: [48591237846](https://github.com/AetherContinuity/ACI-Agora/actions/runs/48591237846). Rahavirtavertailu 30 kuntavuotta: [48596388818](https://github.com/AetherContinuity/ACI-Agora/actions/runs/48596388818); asukaskohtainen 24 kuntavuotta: [48597018328](https://github.com/AetherContinuity/ACI-Agora/actions/runs/48597018328). Tulorakenne: [48599377095](https://github.com/AetherContinuity/ACI-Agora/actions/runs/48599377095), 194 puuttuvaa solua 14ww:ssä. Yhdistelmä 96 riviä, 129 saraketta: [48601418088](https://github.com/AetherContinuity/ACI-Agora/actions/runs/48601418088). Y-tunnusten riippumaton varmennus, rahayksikkö, hintavuosi, aluejaot ja pysyvä arkistointi avoinna.

## 11.12.2026 – ulkoinen lähdevarmennus A5
Y-tunnukset 6/6 täsmäävät vuoden 2023 Pohjois-Savon yhdyspintasopimukseen: 297 Kuopio 0171450-7; 749 Siilinjärvi 0172718-0; 140 Iisalmi 9086071-6; 925 Vieremä 0173835-7; 263 Kiuruvesi 0170843-0; 402 Lapinlahti 0172127-2. Lähde https://vesanto.fi/wp-content/uploads/2023/11/Liite-11-Yhdyspintasopimus-2023.pdf s. 1. Valtiokonttorin raportointiohje: rahamäärät euroina, https://www.valtiokonttori.fi/maaraykset-ja-ohjeet/ohje-taloustietojen-toimittamisesta-kuntatalouden-tietopalveluun-ja-tietojen-kasittely-hyvaksyntapalvelussa/ . Kuopion 2024 toiminnan ja investointien rahavirta -20 868 tuhatta euroa, https://www.kuopio.fi/uploads/2025/03/tilinpaatos-2024_kuopion-kaupunki.pdf s. 228, vastaa aiemmin raportoitua Agora-ajon 48596388818 tulosta miljoonan euron kolmen desimaalin tarkkuudella. Muiden raporttien yksikkö- ja etumerkkiristiintarkastus sekä aluejakojen varmennus avoinna. Ei uutta laskenta-ajoa tässä varmennuksessa.

## 11.12.2026 – taksonomian vuosiversiot
Valtiokonttorin raportointiohje tarkistettu: https://www.valtiokonttori.fi/maaraykset-ja-ohjeet/ohje-taloustietojen-toimittamisesta-kuntatalouden-tietopalveluun-ja-tietojen-kasittely-hyvaksyntapalvelussa/ . Euroyksikkö vahvistettu; 2023 SBR-2022-06-17, 2024 SBR-2023-06-21, 2025 SBR-2024-06-13, 2026 SBR-2025-06-16. A5 workflow a5-fiscal-structure.yml tarkistettu: edellyttää kaikilta vuosilta API-tunnistetta jhs-2019-01/2020-01-07. API-käsitteistön ja vuosittaisen SBR-raportointitaksonomian vastaavuus avoin, ei osoitettu virhe. 9 käsitteen vuosittainen semanttinen vertailu tarpeen. Viralliset taksonomiapaketit ja muutosluettelot: https://www.valtiokonttori.fi/palvelut/kuntien-ja-hyvinvointialueiden-talouden-palvelut/talousraportoinnin-koodistot-ja-taksonomiat/ . Aiemmat Y-tunnus- ja tilinpäätösristiintarkastukset eivät tässä ajossa uudelleen varmennettuja. Ei laskentamuutosta; arkistointi edelleen avoin.

## 12.12.2026 — infrastruktuurin lähdetäydennys
Väylävirasto 35/2026 taulukko 23 ja VVY 2020 investointitarveselvitys sekä HE40/2025; URL:t ja rajat research/current-baseline-2026.md. PDF-otteet tarkastettu, pysyvä arkistointi ja hintatasot avoimia.

## 12.12.2026 — rakentamisen työvoima
RT työvoimakysely 2023, VM 2024:12 s.36 ja RT 29.10.2025; lähdeosoitteet ja perusjoukot research/current-baseline-2026.md. Pysyvä arkistointi avoin.

## 12.12.2026 — rakennusyritysten Q3-vastakoe
VM 9.9.2026, SRV Q3 2026, YIT Q3 2026 ja 21.7.2026 sopimustiedote; URL:t ja rajaukset research/current-baseline-2026.md. Alkuperäislähteiden otteet, pysyvä arkistointi avoin.

## 12.12.2026 — työttömyys
KEHA lokakuu 2026, Itä-Suomen elinvoimakeskus Pohjois-Savo s.11, Tilastokeskus työvoimatutkimus lokakuu 2026. URL:t ja rajaukset research/current-baseline-2026.md; pysyvä arkistointi avoin.

## 12.12.2026 — kuntien etuusvastuu
Kela työttömyysturvatilasto 2025 taulukot 14–15 ja KEHA tammi–elokuu 2026 s42 tarkistettu verkkolähteistä; URL:t current-baseline-2026.md. Sotkanet 6419 tunnistettu, kuntaluvut ja pysyvä arkistointi avoimia.
