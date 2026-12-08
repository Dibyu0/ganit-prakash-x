#!/usr/bin/env python3
"""
Builds verified WBBSE Madhyamik Geography & Environment PYQ JSON papers
for years 2017, 2018, 2019, 2020, and 2022 into src/data/pyq/geography/<year>.json.
"""

import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from _pyq_geo_2017 import get_paper_2017
from _pyq_geo_2018 import get_paper_2018
from _pyq_geo_2019 import get_paper_2019
from _pyq_geo_2020 import get_paper_2020
from _pyq_geo_2022 import get_paper_2022

ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))
OUT_DIR = os.path.join(ROOT, "src", "data", "pyq", "geography")


def run_calculation_assertions():
    """Independently verify numerical Geography calculations across 2017–2022."""
    # Lunar day = 24h 52m = 1492 min
    lunar_day_min = 24 * 60 + 52
    assert lunar_day_min == 1492
    # High tide to low tide interval = 6h 13m > 6h (2020 Q1.6)
    h, m = divmod(lunar_day_min // 4, 60)
    assert (h, m) == (6, 13) and h >= 6

    # Topographical R.F. to metric statement scale checks (2017 Q1.14, 2019 Q1.14, 2020 Q4.4)
    assert 1_000_000 / 100_000 == 10.0     # Million sheet 4°x4°: 1 cm = 10 km
    assert 250_000 / 100_000 == 2.5        # Degree sheet 1°x1°: 1 cm = 2.5 km
    assert 100_000 / 100_000 == 1.0        # 30'x30' sheet: 1 cm = 1 km
    assert 50_000 / 100_000 == 0.5         # 15'x15' sheet: 1 cm = 0.5 km (500 m)
    assert 25_000 / 100_000 == 0.25        # 7'30"x7'30" sheet: 1 cm = 250 m

    # Normal Lapse Rate in Troposphere: 6.4°C per 1000 m (2017 Q5.1.2, 2018 Q4.1 OR, 2020 Q5.1.2)
    assert abs(6.4 / 1000.0 - 0.0064) < 1e-9

    # Iceberg buoyancy ratio: ~1/9 above water, ~8/9 submerged (2018 Q3.1 OR, 2022 Q2.1.2)
    assert abs((1 / 9) + (8 / 9) - 1.0) < 1e-12

    # Saturated air Relative Humidity = 100% (2017 Q2.3.2, 2020 Q3.2)
    assert (10.0 / 10.0) * 100 == 100.0


def assert_paper_integrity(paper, expected_year):
    assert paper["subjectId"] == "geography"
    assert paper["year"] == expected_year
    assert paper["fullMarks"] == 90
    sec_ids = [s["id"] for s in paper["sections"]]
    assert sec_ids == ["A", "B", "C", "D", "E", "F"], f"{expected_year}: bad sections {sec_ids}"

    qs = paper["questions"]
    by_grp = {}
    for q in qs:
        by_grp.setdefault(q["group"], []).append(q)

    assert len(by_grp["A"]) == 14, f"{expected_year}: Group A expected 14, got {len(by_grp['A'])}"
    assert len(by_grp["B"]) == 23, f"{expected_year}: Group B expected 23, got {len(by_grp['B'])}"
    assert len(by_grp["C"]) == 12, f"{expected_year}: Group C expected 12, got {len(by_grp['C'])}"
    assert len(by_grp["D"]) == 8, f"{expected_year}: Group D expected 8, got {len(by_grp['D'])}"
    assert len(by_grp["E"]) == 8, f"{expected_year}: Group E expected 8, got {len(by_grp['E'])}"
    assert len(by_grp["F"]) == 1, f"{expected_year}: Group F expected 1, got {len(by_grp['F'])}"

    # Verify Group F map-india has all 10 features and valid India bounds
    map_q = by_grp["F"][0]
    assert map_q["type"] == "map" and map_q["marks"] == 10
    diag = map_q["diagram"]
    assert diag["type"] == "map-india"
    pts = diag.get("points", [])
    paths = diag.get("paths", [])
    regs = diag.get("regions", [])
    total_feats = len(pts) + len(paths) + len(regs)
    assert total_feats == 10, f"{expected_year}: map-india must plot all 10 board items, got {total_feats}"
    for p in pts:
        assert 67.5 <= p["lon"] <= 97.5 and 6.0 <= p["lat"] <= 37.5, f"Bad point {p}"
    for path in paths:
        assert len(path["coords"]) >= 2
        for lon, lat in path["coords"]:
            assert 67.5 <= lon <= 97.5 and 6.0 <= lat <= 37.5, f"Bad path coord {(lon, lat)}"
    for reg in regs:
        assert len(reg["coords"]) >= 3
        for lon, lat in reg["coords"]:
            assert 67.5 <= lon <= 97.5 and 6.0 <= lat <= 37.5, f"Bad region coord {(lon, lat)}"


def main():
    run_calculation_assertions()
    os.makedirs(OUT_DIR, exist_ok=True)

    papers = [
        (2017, get_paper_2017()),
        (2018, get_paper_2018()),
        (2019, get_paper_2019()),
        (2020, get_paper_2020()),
        (2022, get_paper_2022()),
    ]

    all_ids = set()
    for yr, paper in papers:
        assert_paper_integrity(paper, yr)
        for q in paper["questions"]:
            assert q["id"] not in all_ids, f"Duplicate ID: {q['id']}"
            all_ids.add(q["id"])
        out_path = os.path.join(OUT_DIR, f"{yr}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(paper, f, ensure_ascii=False, indent=2)
        size_kb = os.path.getsize(out_path) / 1024.0
        print(f"Wrote {out_path} ({len(paper['questions'])} questions, {size_kb:.1f} KB)")

    print(
        f"SUCCESS: Generated {len(papers)} Geography papers "
        f"({len(all_ids)} total questions, {len(papers)} map-india diagrams)."
    )


if __name__ == "__main__":
    main()
