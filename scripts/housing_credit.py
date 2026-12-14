"""Housing construction, dwelling size, vacancy and credit, 1995-2025.

Tests whether the growth of the dwelling stock came from more, larger or better
dwellings, and whether construction followed credit and interest rates.
Reads research-archive/2026-12-14/housing-credit/ (StatFin 156f, 15fd, 15f6,
11qp; ECB 12-month Euribor) and writes data/derived/housing-credit.json.
Standard library only.
"""
import collections
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "research-archive/2026-12-14/housing-credit"
OUT = ROOT / "data/derived/housing-credit.json"
sys.path.insert(0, str(ROOT))
from agora.jsonstat import rows  # noqa: E402


def cube(name):
    return [(r["coordinates"], r["value"]) for r in rows(json.loads((SRC / f"{name}-data.json").read_text()))]


def main():
    comp = collections.defaultdict(float)
    for c, v in cube("156f"):
        if v is not None:
            comp[(c["rakennusvaihe_1_20250101"], c["rakennus_6_20180101"], c["contentscode"], int(c["timeperiod_m"][:4]))] += v
    construction = {}
    for y in range(1995, 2026):
        n = comp[("3", "01", "raku-uusiAsuntoLkm", y)]
        construction[str(y)] = {
            "completed_dwellings": int(n),
            "started_dwellings": int(comp[("2", "01", "raku-uusiAsuntoLkm", y)]),
            "floor_area_per_completed_dwelling_m2": round(comp[("3", "01", "raku-kerrosalaToimenpide", y)] / n, 1) if n else None,
            "blocks_of_flats_share_pct": round(comp[("3", "012", "raku-uusiAsuntoLkm", y)] / n * 100, 1) if n else None,
        }

    households = collections.defaultdict(dict)
    for c, v in cube("15fd"):
        households[c["timeperiod_y"]][c["contentscode"]] = v

    vacancy = {}
    for c, v in cube("15f6"):
        if c["talotyyppi_4_20210101"] == "SSS":
            vacancy.setdefault(c["rak_valm_v_10_20210101"], {})[c["asunnon_kaytolo_3_20190101"]] = v

    loans = collections.defaultdict(dict)
    for c, v in cube("11qp"):
        if c["contentscode"] == "rtp-K":
            loans[c["timeperiod_y"]][c["sektoriluokitus_7_20230101-vastinsektori"]] = v

    euribor = collections.defaultdict(list)
    for o in json.loads((SRC / "euribor12m.json").read_text())["series"][0]["data"]:
        euribor[o["date"][:4]].append(o["value"])

    out = {
        "note": "156f counts by month summed to years; 15f6 vacancy is 2025 only; 'not permanently inhabited' includes vacant and occasionally used dwellings; S112 is the national-accounts housing-corporation sector, whose coverage differs from Bank of Finland housing-company loan statistics",
        "construction": construction,
        "households": {y: households[y] for y in sorted(households)},
        "dwellings_2025_by_construction_period": {k: {"all": v.get("SSS"), "permanently_inhabited": v.get("1"),
                                                      "not_permanently_inhabited": v.get("0")} for k, v in vacancy.items()},
        "loan_stock_meur": {y: {"S14_households": loans[y].get("S14"), "S112_housing_corporations": loans[y].get("S112"),
                                "S111_other_corporations": loans[y].get("S111")} for y in sorted(loans)},
        "euribor_12m_annual_avg_pct": {y: round(sum(v) / len(v), 2) for y, v in sorted(euribor.items())},
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
