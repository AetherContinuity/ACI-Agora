import json
import pathlib
import subprocess
import urllib.request

BASE = "https://huggingface.co/rhasspy/piper-voices/resolve/main/"
OUT = pathlib.Path("koeaanet")
OUT.mkdir(exist_ok=True)
MODELS = pathlib.Path("models")
MODELS.mkdir(exist_ok=True)
catalog = json.load(urllib.request.urlopen(BASE + "voices.json", timeout=60))
sample = "Hyvää iltaa. Olen saapunut Loppumaahan kansainvälisen tarkastuskomission edustajana. Minulle on kerrottu, että täällä kaikki toimii. Haluaisin nähdä jotakin, mikä toimii. Olutta, kiitos."
languages = ["fi_FI", "en_GB", "en_US", "de_DE", "fr_FR", "sv_SE", "et_EE", "ru_RU", "tr_TR"]
report = []
for lang in languages:
    candidates = sorted((v for v in catalog.values() if v["language"]["code"] == lang), key=lambda v: (v["quality"] != "medium", v["key"]))
    seen = set()
    for v in candidates:
        if v["name"] in seen:
            continue
        if len(seen) >= 3:
            break
        seen.add(v["name"])
        key = v["key"]
        try:
            for path in v["files"]:
                if path.endswith((".onnx", ".onnx.json")):
                    urllib.request.urlretrieve(BASE + path, MODELS / pathlib.Path(path).name)
                elif path.endswith("MODEL_CARD"):
                    urllib.request.urlretrieve(BASE + path, OUT / (key + ".license.txt"))
            for speaker in range(min(v.get("num_speakers", 1), 4)):
                name = f"{key}-{speaker}"
                wav = MODELS / (name + ".wav")
                cmd = ["piper", "--model", str(MODELS / (key + ".onnx")), "--output_file", str(wav)]
                if v.get("num_speakers", 1) > 1:
                    cmd += ["--speaker", str(speaker)]
                subprocess.run(cmd, input=sample.encode("utf-8"), check=True, timeout=120)
                subprocess.run(["ffmpeg", "-y", "-i", str(wav), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "44100", str(OUT / (name + ".mp3"))], check=True, timeout=60)
                report.append({"voice": name, "status": "ok"})
        except Exception as exc:
            report.append({"voice": key, "status": str(exc)})
        finally:
            for p in MODELS.glob(key + "*"):
                p.unlink()
        (OUT / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
if not any(x["status"] == "ok" for x in report):
    raise SystemExit("No successful samples")
