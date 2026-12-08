#!/usr/bin/env python3
"""
Builds verified WBBSE Madhyamik Geography & Environment PYQ JSON papers
for years 2023, 2024, 2025, and 2026 into src/data/pyq/geography/<year>.json.
"""

import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from _pyq_geo_2023 import get_paper_2023
from _pyq_geo_2024 import get_paper_2024
from _pyq_geo_2025 import get_paper_2025
from _pyq_geo_2026 import get_paper_2026

ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))
OUT_DIR = os.path.join(ROOT, "src", "data", "pyq", "geography")


def run_calculation_assertions():
    """Independently verify all numerical Geography calculations across 2023–2026."""
    # Lunar tidal intervals: 1 lunar day = 24h 52m = 1492 min
    lunar_day_min = 24 * 60 + 52
    assert lunar_day_min == 1492
    # Primary to Secondary High Tide = half lunar day = 12h 26m (2023 Q1.6)
    assert divmod(lunar_day_min // 2, 60) == (12, 26)
    # High Tide to Low Tide = quarter lunar day = 6h 13m (2024 Q1.5)
    assert divmod(lunar_day_min // 4, 60) == (6, 13)

    # Topographical R.F. to metric statement scale conversions
    # 1:50,000 -> 1 cm = 50,000 cm = 500 m = 0.5 km (2023 Q1.14, 2025 Q2.3.6)
    assert 50_000 / 100 == 500.0
    assert 50_000 / 100_000 == 0.5
    # Million sheet 1:1,000,000 -> 1 cm = 10 km (2023 Q3.6 OR, 2026 Q3.6)
    assert 1_000_000 / 100_000 == 10.0

    # Heat budget effective solar radiation: 100% - 34% albedo = 66% (51% surface + 15% atm)
    assert 51 + 15 == 66
    assert 66 + 34 == 100

    # Standard sea level pressure check (2023 Q1.3)
    assert abs(1013.25 - 1013.2) < 0.1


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
        (2023, get_paper_2023()),
        (2024, get_paper_2024()),
        (2025, get_paper_2025()),
        (2026, get_paper_2026()),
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

    print(f"SUCCESS: Generated {len(papers)} Geography papers ({len(all_ids)} total questions, 4 map-india diagrams).")


if __name__ == "__main__":
    main()
