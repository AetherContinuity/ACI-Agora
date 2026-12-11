# Vahdinvaihto 11.12.2026 – välikatselmus

Agora on avoimen alueellisen talouden oppimisalusta. A3 arvon kohdentuminen, A5 julkinen rahoituspohja, A6 uudistumisen aikajänne. Varannot, virrat, omistus, päätösvalta ja aika. Ei yhdistelmäindeksejä eikä oletettua vaikutussuuntaa. Sataman fyysinen ja omistajatalouden mallinnus jää Satamaan.

## Toteutettu laskenta
- P1 kuusi kuntaa: historiallinen vertailu 48617998964, alueellinen rakenne 48601418088 (96 kuntavuotta), kotitaloustulot 48641146833, tulohajotelma 48643807378, konteksti 48647181081, vertailu 48648932375. Aiemmin raportoidut onnistuneet ajot; ei tässä katselmuksessa uudelleen tarkastettu. 2021–24 reaalinen kotitalouksien yhteenlaskettu käytettävissä oleva tulo laski kaikissa kuudessa kunnassa; ei yksilö- tai kausaalipäätelmä. Tulohajotelman 10 yli 3 euron residuaalia avoinna. Aluejaot ja 2023 sote-katkos huomioitava.
- A5 kuntatalous: 90 raporttia, 5110 taksonomiakytkentää; fiscal structure 48722109595 success tarkistettu tässä katselmuksessa. Tuloksia ei vielä katselmoitu; rahayksiköt ja tunnisteet varmennettava alkuperäislähteistä. Ei dynaamista M04/M05-kytkentää.
- Kansantalous: national-data 48737999094, kolme onnistunutta taulua 15a9,15ae,15af; 71808 solua, 54392 ei-puuttuvaa. 15ac ja 15aj puuttuvat, completion 48738390716 HTTP403. Ei estä nykyistä laskentaa.
- National income replay 48740285468 success, 51 vuotta 1975–2025. SHA-tarkastus ja taseidentiteetit läpäisty. Käypähintainen nettoinvestointi 2022 13,507 mrd €, 2024 4,050, 2025 4,413. Ulkomaiset nettoensitulot 2025 +0,495 mrd €. Ei reaalinen trendi eikä omistuksen kausaalivaikutus. 2024–25 ennakollisia.
- National capital structure 48742040083 success tarkistettu tässä katselmuksessa; omaisuuslajit ja hintaperusteet eroteltu. Tulokset vielä katselmoimatta. Ketjutettuja volyymeja ei vähennetä eikä päällekkäisiä omaisuusluokkia summata. 15ae per capita vielä analysoimatta.

## Avoimet tutkimushaarat
- Pääomakannan reaalinen kehitys: asunnot, muut rakennukset, infrastruktuuri, koneet, T&K; erottele suhdanne ja pidempi kehitys.
- Omistus ja rahoitus: kuvitteelliset Mutikainen ja Rami; Juankoski historiallinen vertailu, Yara/Mondi ja Ponsse/Olvi mahdollisia tapauksia. Kotimaisen pääoman organisointi, eläkevarat, ulkomaiset tulovirrat. Ei oletusta kotimaisen omistuksen paremmuudesta.
- Kuopion Energia: omistajan varannot, virrat, päätösvalta ja myyntitulojen käyttö; Sataman I-kerros, Agora hyödyntää tuloksia.
- Investointien elinkaari: Myllykosken atNorth-rakentaminen, käyttäjän toimittama Ylen artikkeli 5.12.2026; tilapäinen kysyntä vs pysyvä tuotanto ja paikallisten yritysten kapasiteettiriski. Ei vielä seurantasarjaa. Datakeskusten IT-uusiminen ja poistot, PtX, asuntorakentaminen. Ei oletettua verovaikutusta.
- Panos-tuotos: kotimainen ja välillinen tuonti; tauluehdokkaat 14yp/14yg varmennettava metadatasta. Ei vielä noutoa.
- Henkilöstövuokraus: research/staffing-sector.md, TOL 78200, palkkasumma, HTV, jalostusarvo, verot, omistus, ulkomaiset palvelut. Ei vielä aineistopoimintaa. Yritysyksikkö vs oikeushenkilö, historiallinen toimialajäsenyys, työntekijän verotus ja sosiaaliturva erotettava. Ulkomaiset tytäryhtiöt (ulkoy) tarkkuus avoin.

## Lähdevarmennus ja seuraava työ
Aiemmissa keskusteluissa ja tutkimuspäiväkirjassa on lähdevarmennetuiksi kuvattuja lukuja, joiden alkuperäislähteiden tarkastusta ei pystytä tässä katselmuksessa osoittamaan. Juankoski, omistajanvaihdosbarometri, Finnvera, SKAL, eläkevarat, yritysverot (Barona/StaffPoint ja toimiala), kuntatalouden yksiköt ja Y-tunnukset sekä staffing-sector.md:n lähde- ja luokitusväitteet pidetään varmennusjonossa; ei käytetä empiirisinä tuloksina ennen alkuperäislähdetarkastusta. Ei väitteitä veronkierrosta. Arkistoi vanhenevat Actions-artefaktit.

Ehdotettu järjestys: 1) katselmoi jo onnistuneet pääomarakenne- ja A5-ajot, 2) arkistoi aineistot ja varmista yksiköt/lähteet, 3) nouda panos-tuotos ja henkilöstövuokrauksen aineistot metadatasta lähtien, 4) täydennä sektoritulovirrat ja tapaustutkimukset. Ei uusia laskentamoduuleja ennen tarvetta. Etsi vastanäyttöä.

Aiempi vahdinvaihto säilyy Git-historiassa. Lue myös MANUAL.md, DATA_REGISTER.md, EXPERIMENTS.md ja RESEARCH_LOG.md.
