"""Experimental foreign-language Piper voices speaking Finnish."""
import json
import pathlib
import subprocess
import urllib.request
import shutil

BASE = "https://huggingface.co/rhasspy/piper-voices/resolve/main/"
catalog = json.load(urllib.request.urlopen(BASE + "voices.json", timeout=60))
p = pathlib.Path("aanet.json")
original = p.read_text()
voices = json.loads(original)
models = pathlib.Path("models")
models.mkdir(exist_ok=True)
pathlib.Path("valmiit").mkdir(exist_ok=True)
report = {}
for role, lang in {"markovic":"ru_RU", "jboy":"de_DE", "antivix":"fr_FR"}.items():
    candidates = sorted((v for v in catalog.values() if v["language"]["code"] == lang), key=lambda v: (v["quality"] != "medium", v["key"]))
    for v in candidates[:3]:
        try:
            for file in v["files"]:
                if file.endswith((".onnx", ".onnx.json")):
                    urllib.request.urlretrieve(BASE + file, models / pathlib.Path(file).name)
                elif file.endswith("MODEL_CARD"):
                    urllib.request.urlretrieve(BASE + file, pathlib.Path("valmiit") / (v["key"] + ".license.txt"))
            voices[role]["model"] = "models/" + v["key"] + ".onnx"
            report[role] = v["key"]
            break
        except Exception as exc:
            report[role] = str(exc)
    if not candidates or voices[role]["model"] == json.loads(original)[role]["model"]:
        report[role] = "Finnish fallback"
try:
    p.write_text(json.dumps(voices), encoding="utf-8")
    subprocess.run(["python", "studio.py", "kontula_001"], check=True)
    for ext in ("wav", "mp3"):
        shutil.move("valmiit/kontula_001."+ext, "valmiit/kontula_casting."+ext)
finally:
    p.write_text(original, encoding="utf-8")
    pathlib.Path("valmiit/casting_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
