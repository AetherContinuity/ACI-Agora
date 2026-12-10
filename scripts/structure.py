import csv, io, json, pathlib, sys, zipfile
root=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from agora.jsonstat import rows
with zipfile.ZipFile(root/"ACI-Agora-research-archive.zip") as outer:
    name=next(n for n in outer.namelist() if pathlib.PurePosixPath(n).name=="github-actions-artifact-16377456538.zip")
    with zipfile.ZipFile(io.BytesIO(outer.read(name))) as inner:
        for table,dim,total,codes in [
            ("jobs","toimiala_108_20230101","SSS",list("ABCDEFGHIJKLMNOPQRSTUX")),
            ("employer","tyonantajasekt_1_20160317","S",list("123789"))]:
            d=json.loads(inner.read(table+".json"))
            labels=d["dimension"][dim]["category"]["label"]
            groups={}
            for r in rows(d):
                c=r["coordinates"]
                a=c["alue_23_20260101"]
                if a=="SSS" or c["sukupuoli_9_20180101"]!="SSS" or c[dim] not in codes+[total]: continue
                groups.setdefault((a,c["timeperiod_y"]),{})[c[dim]]=r["value"]
            with (root/(table+"-structure.csv")).open("w",newline="") as f:
                w=csv.writer(f)
                w.writerow(["area","year","code","label","jobs","total_jobs","balance_residual"])
                for (a,y),g in sorted(groups.items()):
                    residual=None if any(g.get(k) is None for k in codes+[total]) else g[total]-sum(g[k] for k in codes)
                    for k in codes:
                        w.writerow([a,y,k,labels[k],g.get(k),g[total],residual])
