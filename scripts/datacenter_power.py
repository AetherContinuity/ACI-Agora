"""Winter power adequacy with added flat data-centre load.

For the post-OL3 winter windows of the WEM backtest (8 x 168 h, Fingrid
consumption DS 124 and production DS 192, hourly means) adds a flat load
of 1-3 GW and counts the hours in which consumption + load - domestic
production exceeds an import ceiling. Production is held as observed.
Writes data/derived/datacenter-power.json. Standard library only.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "research-archive/2026-12-14/wem-backtest/wem-backtest-windows.json"
OUT = ROOT / "data/derived/datacenter-power.json"
LOADS = [0, 1000, 2000, 3000]
# 3423 MW = highest observed net import in ACI SM-020 (17.1.-17.2.2026); 4000/5000 MW = sensitivity.
CEILINGS = [3423, 4000, 5000]


def main():
    windows = json.loads(SRC.read_text())["windows"]
    winter = sorted(k for k in windows if k[5:7] in ("12", "01", "02") and k >= "2023-12")
    rows = [r for k in winter for r in windows[k]["rows"] if r.get("c") is not None and r.get("p") is not None]
    n = len(rows)
    gap = [r["c"] - r["p"] for r in rows]
    out = {
        "windows": winter,
        "hours": n,
        "note": "selected (not random) winter weeks incl. known cold spells; production held as observed; result is a share of sampled hours, not an annual count",
        "observed": {"max_net_import_mw": round(max(gap)), "mean_net_import_mw": round(sum(gap) / n),
                     "max_consumption_mw": round(max(r["c"] for r in rows)),
                     "min_wind_mw": round(min(r["wnd"] for r in rows))},
        "deficit": {},
    }
    for cap in CEILINGS:
        for load in LOADS:
            h = sum(g + load > cap for g in gap)
            out["deficit"][f"ceiling_{cap}_load_{load}"] = {
                "hours": h, "share_pct": round(h / n * 100, 1), "worst_mw": round(max(gap) + load - cap)}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    main()
