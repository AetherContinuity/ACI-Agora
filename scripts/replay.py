import sys, pathlib, json, zipfile, io, csv
root=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from agora.jsonstat import rows
from agora.population import Population
areas=["KU297","KU749","KU140","KU925","KU263","KU402"]
A="alue_23_20260101"; Y="timeperiod_y"; I="ikaryhma_10_20180101"; S="sukupuoli_9_20180101"; T="toimiala_108_20230101"
with zipfile.ZipFile(root/"ACI-Agora-research-archive.zip") as outer:
    with zipfile.ZipFile(io.BytesIO(outer.read("archive/github-actions-artifact-16377456538.zip"))) as z:
        def load(name,filters):
            d=json.loads(z.read(name+".json"))
            return {(c[A],int(c[Y])):r["value"] for r in rows(d) if (c:=r["coordinates"])[A] in areas and all(c[k]==v for k,v in filters.items())}
        pop=load("population",{I:"SSS",S:"SSS"})
        mig=load("migration",{I:"SSS",S:"SSS","contentscode":"muutl-vm43_netto"})
        jobs=load("jobs",{T:"SSS",S:"SSS"})
        emp=load("employed",{T:"SSS",S:"SSS"})
        inbound=load("commuting",{"pendel_3_20130101":"3","koulutusaste_17_20180101":"SSS",I:"SSS"})
        local=load("commuting",{"pendel_3_20130101":"2","koulutusaste_17_20180101":"SSS",I:"SSS"})
        age=json.loads(z.read("population.json"))
        working={}
        for row in rows(age):
            c=row["coordinates"]
            if c[A] in areas and c[S]=="SSS" and c[I].isdigit() and 15<=int(c[I])<=64:
                key=c[A],int(c[Y])
                if row["value"] is None: raise ValueError("Missing age observation")
                working[key]=working.get(key,0)+row["value"]
out=[]
for a in areas:
    for y in range(2009,2025):
        k=a,y
        p=Population(pop[k],working[k])
        j,e,b,l=jobs[k],emp[k],inbound[k],local[k]
        outbound=e-l
        residual=j-l-b
        prev=pop.get((a,y-1))
        out.append(dict(area=a,year=y,residents=p.residents,working_age_15_64=p.working_age,employed_residents=e,jobs=j,inbound=b,outbound_derived=outbound,job_balance_residual=residual,domestic_net_migration=mig[k],other_population_change=None if prev is None else p.residents-prev-mig[k]))
        if outbound<0 or residual!=0: raise ValueError(f"Labour balance mismatch {k}: {residual}")
assert len(out)==96
with (root/"municipal-replay.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
print("96 municipality-years replayed; population residual is not attributed to a specific cause.")
