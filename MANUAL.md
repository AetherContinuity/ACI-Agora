# Agora – tutkimus- ja käyttömanuaali v0.1
10.12.2026

Agora tutkii alueellista elinvoimaa, jatkuvuutta ja uudistumista. Lähtökohtana WP-021; yhteys TN-025 Satamaan ja SM-023:een. Tutkimus on eksploratiivista: free flowing, mutta toistettavaa.

## Käyttö
Python 3, repositorion juuresta: `python -m unittest discover -s tests`, `python scripts/validate_archive.py`, `python scripts/replay.py`. Tarkista skriptien syötteet ennen ajoa. GitHub Actions tarjoaa vastaavat ajot.

## Laskenta
Vuosittainen tilamalli. Väestö, työpaikat ja asuinpaikan mukainen työllisyys erotetaan. Työpaikat = työlliset asukkaat + sisäänpendelöinti − ulospendelöinti. Tuotanto, kotitalouksien tulot ja kuntatalous eivät ole sama tilastokokonaisuus. Havaittu data ja skenaario-oletukset pidetään erillään. Ei kalibroitua ennustetta.

## Dokumentaatio
[Inventaario](INVENTORY.md) · [Aineistorekisteri](DATA_REGISTER.md) · [Kokeet](EXPERIMENTS.md) · [Tutkimuspäiväkirja](RESEARCH_LOG.md) · [Päätökset](DECISIONS.md) · [Vahdinvaihto](HANDOVER.md).

Päivitä aineistorekisteri uuden aineiston yhteydessä, kokeet ajon jälkeen ja vahdinvaihto työn päättyessä. Varmennettu = lähde tai toistettava laskenta; alustava = tarkistamatta; hypoteesi = mahdollinen mekanismi; avoin = ratkaisematta; hylätty = näyttö ei tue.
