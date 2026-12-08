#!/usr/bin/env python3
"""
Builds verified WBBSE Madhyamik History & Environment PYQ JSON papers
for exam years 2017, 2018, 2019, 2020, and 2022 under src/data/pyq/history/.
"""
from __future__ import annotations

import json
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))
OUT_DIR = os.path.join(ROOT, "src", "data", "pyq", "history")

from _pyq_history_2017 import build_2017
from _pyq_history_2018 import build_2018
from _pyq_history_2019 import build_2019
from _pyq_history_2020 import build_2020
from _pyq_history_2022 import build_2022

CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\t]")


def check_no_bad_chars(obj: object, loc: str) -> None:
    if isinstance(obj, str):
        assert not CTRL_RE.search(obj), f"{loc}: control/tab char found"
        assert "$" not in obj, f"{loc}: unexpected $ in history text: {obj[:80]}"
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            check_no_bad_chars(v, f"{loc}[{i}]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            check_no_bad_chars(v, f"{loc}.{k}")


def verify_paper_internal(paper: dict) -> None:
    yr = paper["year"]
    qs = paper["questions"]
    check_no_bad_chars(paper, f"history/{yr}")

    ids: set[str] = set()
    map_count = 0
    match_count = 0
    for q in qs:
        qid = q["id"]
        assert qid not in ids, f"{yr}: duplicate id {qid}"
        ids.add(qid)
        if q["type"] == "mcq":
            idx = q["correctOptionIndex"]
            assert 0 <= idx <= 3
            assert q["optionsBn"][idx] in q["answerBn"], f"{yr} {q['qNo']}: answerBn mismatch"
            assert q["optionsEn"][idx] in q["answerEn"], f"{yr} {q['qNo']}: answerEn mismatch"
        if q["type"] == "match":
            match_count += 1
            td = q.get("tableData")
            assert td and len(td.get("rows") or []) == 4, f"{yr}: match question missing 4-row tableData"
        if q.get("type") == "map":
            map_count += 1
            diag = q.get("diagram")
            assert diag and diag.get("type") == "map-india", f"{yr}: map question missing map-india diagram"
            total_features = len(diag.get("points") or []) + len(diag.get("regions") or [])
            assert total_features == 4, f"{yr}: expected 4 map features, got {total_features}"
            for p in diag.get("points") or []:
                assert 68 <= p["lon"] <= 97 and 7 <= p["lat"] <= 37, f"{yr}: point out of bounds {p}"
            for r in diag.get("regions") or []:
                for lon, lat in r["coords"]:
                    assert 68 <= lon <= 97 and 7 <= lat <= 37, f"{yr}: region vertex out of bounds {r['id']}"
    assert map_count == 1, f"{yr}: expected exactly 1 map question"
    assert match_count == 1, f"{yr}: expected exactly 1 match question"


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    builders = [
        (2017, build_2017),
        (2018, build_2018),
        (2019, build_2019),
        (2020, build_2020),
        (2022, build_2022),
    ]
    total_q = 0
    total_diag = 0
    for year, fn in builders:
        paper = fn()
        verify_paper_internal(paper)
        out_path = os.path.join(OUT_DIR, f"{year}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(paper, f, ensure_ascii=False, indent=2)
        q_cnt = len(paper["questions"])
        d_cnt = sum(1 for q in paper["questions"] if q.get("diagram"))
        total_q += q_cnt
        total_diag += d_cnt
        print(f"Wrote {out_path} ({q_cnt} questions, {d_cnt} map diagram, {os.path.getsize(out_path)//1024} KB)")

    print(f"Done: {len(builders)} papers | {total_q} total questions | {total_diag} map diagrams")


if __name__ == "__main__":
    main()
