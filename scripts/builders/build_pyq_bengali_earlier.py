#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Master builder for WBBSE Madhyamik Bengali (First Language) PYQ JSON papers:
  Years: 2017, 2018, 2019, 2020, 2022

Outputs:
  src/data/pyq/bengali/2017.json
  src/data/pyq/bengali/2018.json
  src/data/pyq/bengali/2019.json
  src/data/pyq/bengali/2020.json
  src/data/pyq/bengali/2022.json
"""

from __future__ import annotations

import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from _pyq_bengali_common import assert_paper_integrity
from _pyq_bengali_2017 import build_2017
from _pyq_bengali_2018 import build_2018
from _pyq_bengali_2019 import build_2019
from _pyq_bengali_2020 import build_2020
from _pyq_bengali_2022 import build_2022

ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))
OUT_DIR = os.path.join(ROOT, "src", "data", "pyq", "bengali")

BN_OPT_PREFIX = ["(ক)", "(খ)", "(গ)", "(ঘ)"]
EN_OPT_PREFIX = ["(A)", "(B)", "(C)", "(D)"]


def verify_mcq_alignment(paper: dict) -> None:
    yr = paper["year"]
    for q in paper["questions"]:
        if q["type"] != "mcq":
            continue
        idx = q["correctOptionIndex"]
        bn_pref = BN_OPT_PREFIX[idx]
        en_pref = EN_OPT_PREFIX[idx]
        assert q["answerBn"].startswith(bn_pref), (
            f"{yr} Q{q['qNo']}: answerBn {q['answerBn']!r} does not match index {idx} ({bn_pref})"
        )
        assert q["answerEn"].startswith(en_pref), (
            f"{yr} Q{q['qNo']}: answerEn {q['answerEn']!r} does not match index {idx} ({en_pref})"
        )
        opt_bn = q["optionsBn"][idx]
        assert opt_bn in q["answerBn"], (
            f"{yr} Q{q['qNo']}: selected option {opt_bn!r} not found in answerBn {q['answerBn']!r}"
        )


def verify_deep_quality(paper: dict) -> list[int]:
    yr = paper["year"]
    raw = json.dumps(paper, ensure_ascii=False)
    for ch, name in [("\u09f0", "Assamese ra"), ("\u09f1", "Assamese wa"), ("\ufffd", "replacement char"), ("\u00a0", "NBSP")]:
        assert ch not in raw, f"{yr}: forbidden unicode {name} found"
    counts: dict[str, int] = {}
    essay_wcs: list[int] = []
    for q in paper["questions"]:
        qno = q["qNo"]
        counts[q["group"]] = counts.get(q["group"], 0) + 1
        if q["marks"] >= 3:
            assert q.get("stepsBn") and q.get("stepsEn"), f"{yr} Q{qno}: missing steps"
            assert q.get("examinerTipBn") and q.get("examinerTipEn"), f"{yr} Q{qno}: missing examinerTip"
        if qno == "9":
            assert q.get("passage") and len(q["passage"]) > 80, f"{yr} Q9: passage missing or too short"
        if qno.startswith("11."):
            wc = len(q["answerBn"].split())
            assert wc >= 280, f"{yr} Q{qno}: essay too short ({wc} words)"
            essay_wcs.append(wc)
    expected = {"1": 17, "2": 24, "3": 4, "4": 4, "5": 7, "6": 7}
    assert counts == expected, f"{yr}: unexpected section counts {counts} != {expected}"
    return essay_wcs


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    builders = [
        (2017, build_2017),
        (2018, build_2018),
        (2019, build_2019),
        (2020, build_2020),
        (2022, build_2022),
    ]
    global_ids: set[str] = set()
    total_q = 0

    for yr, fn in builders:
        paper = fn()
        assert paper["year"] == yr
        assert paper["subjectId"] == "bengali"
        assert_paper_integrity(paper)
        verify_mcq_alignment(paper)
        essay_wcs = verify_deep_quality(paper)
        for q in paper["questions"]:
            assert q["id"] not in global_ids, f"Global duplicate id: {q['id']}"
            global_ids.add(q["id"])
        out_path = os.path.join(OUT_DIR, f"{yr}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(paper, f, ensure_ascii=False, indent=2)
        total_q += len(paper["questions"])
        size_kb = os.path.getsize(out_path) / 1024.0
        print(f"Wrote {out_path} ({len(paper['questions'])} Qs, {size_kb:.1f} KB, essays={essay_wcs} words)")

    print(f"\nDONE: Generated {len(builders)} Bengali PYQ papers | {total_q} total verified questions.")


if __name__ == "__main__":
    main()
