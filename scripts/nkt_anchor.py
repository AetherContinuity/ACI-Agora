"""Anchor question: why did real NDP grow 0.6 % while the net capital stock grew 21.8 % (2008-2025)?

Reads only archived files and writes data/derived/nkt-anchor.json.
Inputs:
  research-archive/2026-12-11/real-capital/results.json  (StatFin 15a9/15af, S1, 2015 reference prices)
  data/runs/48742040083/national-capital-structure/capital-structure.csv  (15af by asset type)
Standard library only.
"""
import csv
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOTALS = ROOT / "research-archive/2026-12-11/real-capital/results.json"
ASSETS = ROOT / "data/runs/48742040083/national-capital-structure/capital-structure.csv"
OUT = ROOT / "data/derived/nkt-anchor.json"
REAL = "ntp-vv_hinta_2015"
# Non-overlapping asset types covering N0 (N116 has no data in 15af).
LEAVES = ["N111", "N1121", "N1122", "N1131", "N1132_N1139", "N114", "N115", "N117"]
BASES = [2000, 2007, 2008, 2010, 2015, 2019]


def pct(a, b):
    return round((b / a - 1) * 100, 2)


def main():
    tot = {int(r["year"]): r for r in json.loads(TOTALS.read_text())}
    assets = {}
    with ASSETS.open() as f:
        for r in csv.DictReader(f):
            if r["basis"] == REAL and r["NKANTA"]:
                assets[(r["asset"], int(r["year"]))] = {k: float(r[k]) for k in ("NKANTA", "P51CK", "P51K")}

    def a(asset, year, key):
        return assets[(asset, year)][key]

    y0, y1 = 2008, 2025
    t0, t1 = tot[y0], tot[y1]
    d_gdp = t1["B1GMH"] - t0["B1GMH"]
    d_cfc = t1["P51CK"] - t0["P51CK"]

    out = {
        "source": {"totals": str(TOTALS.relative_to(ROOT)), "assets": str(ASSETS.relative_to(ROOT)),
                   "prices": "2015 reference-year volumes, million EUR; not additive across items except in 2015; 2024-2025 preliminary"},
        "growth_2008_2025_pct": {k: pct(t0[k], t1[k]) for k in ("NKANTA", "B1GMH", "B1NMH", "P51CK", "P51K")},
        "gdp_increment_absorbed_by_cfc_pct": round(d_cfc / d_gdp * 100, 1),
        "chain_discrepancy_ndp": round(d_gdp - d_cfc - (t1["B1NMH"] - t0["B1NMH"]), 0),
        "ratios_by_year": {
            str(y): {"gdp_per_stock": round(tot[y]["B1GMH"] / tot[y]["NKANTA"], 4),
                     "cfc_per_stock_pct": round(tot[y]["P51CK"] / tot[y]["NKANTA"] * 100, 2),
                     "cfc_per_gdp_pct": round(tot[y]["P51CK"] / tot[y]["B1GMH"] * 100, 2)}
            for y in sorted(tot)
        },
        "base_year_sensitivity_growth_to_2025_pct": {
            str(b): {k: pct(tot[b][k], t1[k]) for k in ("NKANTA", "B1GMH", "B1NMH", "P51CK")} for b in BASES
        },
    }

    def rate_decomposition(p, q):
        s_p = sum(a(x, p, "NKANTA") for x in LEAVES)
        s_q = sum(a(x, q, "NKANTA") for x in LEAVES)
        comp = within = inter = 0.0
        for x in LEAVES:
            w_p, w_q = a(x, p, "NKANTA") / s_p, a(x, q, "NKANTA") / s_q
            r_p, r_q = a(x, p, "P51CK") / a(x, p, "NKANTA"), a(x, q, "P51CK") / a(x, q, "NKANTA")
            comp += (w_q - w_p) * r_p
            within += w_p * (r_q - r_p)
            inter += (w_q - w_p) * (r_q - r_p)
        return {"composition_pp": round(comp * 100, 3), "within_asset_pp": round(within * 100, 3),
                "interaction_pp": round(inter * 100, 3), "total_pp": round((comp + within + inter) * 100, 3)}

    out["depreciation_rate_decomposition"] = {"2008-2025": rate_decomposition(2008, 2025),
                                              "1995-2008": rate_decomposition(1995, 2008)}
    out["by_asset_2008_2025"] = {
        x: {"stock_share_2008_pct": round(a(x, y0, "NKANTA") / a("N0", y0, "NKANTA") * 100, 1),
            "stock_share_2025_pct": round(a(x, y1, "NKANTA") / a("N0", y1, "NKANTA") * 100, 1),
            "stock_change": a(x, y1, "NKANTA") - a(x, y0, "NKANTA"),
            "cfc_change": a(x, y1, "P51CK") - a(x, y0, "P51CK"),
            "cfc_rate_2008_pct": round(a(x, y0, "P51CK") / a(x, y0, "NKANTA") * 100, 2),
            "cfc_rate_2025_pct": round(a(x, y1, "P51CK") / a(x, y1, "NKANTA") * 100, 2)}
        for x in LEAVES + ["N1171"]
    }
    ex0 = a("N0", y0, "NKANTA") - a("N111", y0, "NKANTA")
    ex1 = a("N0", y1, "NKANTA") - a("N111", y1, "NKANTA")
    out["stock_excluding_dwellings"] = {"2008": ex0, "2025": ex1, "growth_pct": pct(ex0, ex1),
                                        "dwellings_share_of_stock_increase_pct": round(
                                            (a("N111", y1, "NKANTA") - a("N111", y0, "NKANTA"))
                                            / (a("N0", y1, "NKANTA") - a("N0", y0, "NKANTA")) * 100, 1),
                                        "note": "difference of non-additive volumes; approximate"}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({k: out[k] for k in ("growth_2008_2025_pct", "gdp_increment_absorbed_by_cfc_pct",
                                          "depreciation_rate_decomposition", "stock_excluding_dwellings")},
                     indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
