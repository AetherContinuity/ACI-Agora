"""Anchor question: why did real NDP grow 0.6 % while the net capital stock grew 21.8 % (2008-2025)?

Reads only archived files and writes data/derived/nkt-anchor.json.
Inputs:
  research-archive/2026-12-11/real-capital/results.json  (StatFin 15a9/15af, S1, 2015 reference prices)
  data/runs/48742040083/national-capital-structure/capital-structure.csv  (15af by asset type)
  research-archive/2026-12-11/industry-capital/results.json  (15ad/15af by industry, 1975-2024)
Standard library only.
"""
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOTALS = ROOT / "research-archive/2026-12-11/real-capital/results.json"
ASSETS = ROOT / "data/runs/48742040083/national-capital-structure/capital-structure.csv"
INDUSTRY = ROOT / "research-archive/2026-12-11/industry-capital/results.json"
COMPOSITION = ROOT / "research-archive/2026-12-14/capital-composition"
OUT = ROOT / "data/derived/nkt-anchor.json"
SECTIONS = list("ABCDEFGHIJKLMNOPQRS")
REAL = "ntp-vv_hinta_2015"
# Non-overlapping asset types covering N0 (N116 has no data in 15af).
LEAVES = ["N111", "N1121", "N1122", "N1131", "N1132_N1139", "N114", "N115", "N117"]
BASES = [2000, 2007, 2008, 2010, 2015, 2019]


def pct(a, b):
    return round((b / a - 1) * 100, 2)


def industry_analysis():
    """Net value added per net stock (15ad B1NPH / 15af NKANTA), 2015 prices, 2024 latest."""
    rows = json.loads(INDUSTRY.read_text())
    r = {(x["industry"], int(x["year"])): x for x in rows if x["price"] == REAL}

    def nva(i, y):
        return r[(i, y)]["15ad_B1NPH"]

    def stock(i, y):
        return r[(i, y)]["15af_NKANTA"]

    def ratio(y, excl=()):
        n = nva("SSS", y) - sum(nva(i, y) for i in excl)
        k = stock("SSS", y) - sum(stock(i, y) for i in excl)
        return round(n / k * 100, 2)

    periods = {}
    for p, q in ((2008, 2015), (2015, 2024), (2008, 2024)):
        d_n = nva("SSS", q) - nva("SSS", p)
        d_k = stock("SSS", q) - stock("SSS", p)
        periods[f"{p}-{q}"] = {
            "ratio_change_pp": round(ratio(q) - ratio(p), 2),
            "nva_part_pp": round(d_n / stock("SSS", q) * 100, 2),
            "stock_part_pp": round(nva("SSS", p) * (1 / stock("SSS", q) - 1 / stock("SSS", p)) * 100, 2),
            "d_nva": d_n, "d_stock": d_k,
            "by_industry": {i: {"d_nva": nva(i, q) - nva(i, p), "d_stock": stock(i, q) - stock(i, p),
                                "share_of_d_nva_pct": round((nva(i, q) - nva(i, p)) / d_n * 100, 1),
                                "share_of_d_stock_pct": round((stock(i, q) - stock(i, p)) / d_k * 100, 1)}
                            for i in SECTIONS + ["C26"]},
        }
    years = (2000, 2008, 2015, 2019, 2024)
    variants = {"all": (), "excl_C26": ("C26",), "excl_L": ("L",), "excl_L_C26": ("L", "C26"), "excl_L_C": ("L", "C")}
    return {
        "note": "nva/net stock in percent; exclusions subtract non-additive volumes and are approximate",
        "periods": periods,
        "ratio_pct_by_variant": {k: {str(y): ratio(y, v) for y in years} for k, v in variants.items()},
        "L_share_of_stock_pct": {str(y): round(stock("L", y) / stock("SSS", y) * 100, 1) for y in years},
    }


def _cube(name):
    sys.path.insert(0, str(ROOT))
    from agora.jsonstat import rows
    cube = {}
    for r in rows(json.loads((COMPOSITION / f"{name}-data.json").read_text())):
        c = r["coordinates"]
        cube[(c["sektoriluokitus_7_20230101"], c["toimiala_79_20180101"], c["varojenluokitus_5_20180101"],
              c["taloustoimi_1_20180101"], int(c["timeperiod_y"]), c["contentscode"])] = r["value"]
    return cube


def composition_analysis():
    """Where the net stock grew 2008-2024 (industries) and 2008-2025 (sectors); 15af fetched 2026-12-14."""
    ind, sec = _cube("industry"), _cube("sector")

    def growth(cube, s, i, a, p, q):
        v0, v1 = cube.get((s, i, a, "NKANTA", p, REAL)), cube.get((s, i, a, "NKANTA", q, REAL))
        return None if v0 is None or v1 is None else v1 - v0

    d_ind = growth(ind, "S1", "SSS", "N0", 2008, 2024)
    d_sec = growth(sec, "S1", "SSS", "N0", 2008, 2025)
    industries = {
        "L68201_L68202 dwellings (rental and owner-occupied)": ("L68201_L68202", "N0"),
        "L681_L68209_L683 other real estate": ("L681_L68209_L683", "N0"),
        "D35 energy": ("D35", "N0"), "J62_J63 IT services incl. data centres": ("J62_J63", "N0"),
        "G47 retail": ("G47", "N0"), "O public administration": ("O", "N0"), "P education": ("P", "N0"),
        "Q health and social": ("Q", "N0"),
    }
    sectors = {"S11 non-financial corporations": "S11", "S13 general government": "S13",
               "S1311 central government": "S1311", "S1313 local government": "S1313", "S14 households": "S14"}
    return {
        "note": "industry and sector views are different cuts of the same stock; do not add them together",
        "industry_2008_2024": {"total_change": d_ind, **{k: {"change": growth(ind, "S1", i, a, 2008, 2024),
                                                             "share_pct": round(growth(ind, "S1", i, a, 2008, 2024) / d_ind * 100, 1)}
                                                         for k, (i, a) in industries.items()}},
        "sector_2008_2025": {"total_change": d_sec, **{k: {"change": growth(sec, s, "SSS", "N0", 2008, 2025),
                                                           "share_pct": round(growth(sec, s, "SSS", "N0", 2008, 2025) / d_sec * 100, 1)}
                                                       for k, s in sectors.items()}},
        "local_government_real_investment": {str(y): sec[("S1313", "SSS", "N0", "P51K", y, REAL)] for y in range(2005, 2026)},
    }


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
    out["industry"] = industry_analysis()
    out["composition"] = composition_analysis()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({k: out[k] for k in ("growth_2008_2025_pct", "gdp_increment_absorbed_by_cfc_pct",
                                          "depreciation_rate_decomposition", "stock_excluding_dwellings")},
                     indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
