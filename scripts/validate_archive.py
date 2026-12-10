import hashlib, io, json, pathlib, zipfile
root=pathlib.Path(__file__).resolve().parents[1]
registry=json.loads((root/"data/manifest.json").read_text())
archive=root/"ACI-Agora-research-archive.zip"
report=[]
with zipfile.ZipFile(archive) as outer:
    bad=outer.testzip()
    if bad: raise ValueError(bad)
    for entry in registry["artifacts"]:
        name="github-actions-artifact-"+str(entry["id"])+".zip"
        matches=[n for n in outer.namelist() if pathlib.PurePosixPath(n).name==name]
        if len(matches)!=1: raise ValueError(f"{name}: {len(matches)} matches")
        raw=outer.read(matches[0])
        digest="sha256:"+hashlib.sha256(raw).hexdigest()
        if digest!=entry["digest"]: raise ValueError(f"Digest mismatch: {name}")
        with zipfile.ZipFile(io.BytesIO(raw)) as inner:
            if inner.testzip(): raise ValueError(name)
            report.append({"artifact":entry["id"],"sha256":digest,"members":inner.namelist()})
out=root/"archive-validation.json"
out.write_text(json.dumps(report,indent=2))
print(f"Verified {len(report)} registered archives")
