# Radio Loppumaa – prototyyppi 0.1

Paikallinen puhepilotti, sovitettu hyväksytystä Perjantai-kohtauksesta. Ei vielä tehosteita eikä moniraitaista miksausta. Viisi roolia käyttää aluksi samaa Harri-mallia eri puhenopeuksilla. Ei viittä erillistä näyttelijä-ääntä.

## Windows / PowerShell

Asenna Python 3.11 tai 3.12 sekä FFmpeg (esimerkiksi winget install Gyan.FFmpeg). Avaa uusi PowerShell ja siirry tähän hakemistoon.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install piper-tts
$env:PATH = "$PWD\.venv\Scripts;$env:PATH"
New-Item -ItemType Directory -Force models
```

Lataa mallin .onnx ja .onnx.json tiedostot hakemistosta https://huggingface.co/rhasspy/piper-voices/tree/main/fi/fi_FI/harri/medium ja sijoita models-hakemistoon. Tarkista mallikortin lisenssi ennen julkaisua.

```powershell
.\.venv\Scripts\python.exe studio.py pilotti_001
```

Tulokset: valmiit/pilotti_001.wav ja .mp3. Tarkista Piperin komentorivivalitsimet komennolla piper --help, jos asennettu versio poikkeaa oletetusta. Prototyyppiä ei ole ajettu Lenovolla eikä äänenlaatua ole varmennettu. Äänimallit ja tuotetut äänitiedostot jätetään versionhallinnan ulkopuolelle.


## Radioteaterski à Odessa

Radio Loppumaan kansainvälinen kuunnelmaosasto.

*Taiteellisesti riippumaton. Teknisesti toimintakykyinen. Taloudellisesta tilanteesta ei ole varmuutta.*

Lähetyskieli on pääsääntöisesti suomi. Kuuntelijan vastuulle jää arvioida, milloin.

Ivanov vastaa fiktiivisistä kulttuurisuhteista ja HannuDiHannu teknisestä kunnossapidosta. Äänitunnuksen suunnitelma: harmonikka, lasien kilinä ja satamahinaajan sumutorvi. Äänitunnusta ei ole vielä tuotettu.
