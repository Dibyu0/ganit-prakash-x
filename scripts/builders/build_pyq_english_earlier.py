#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Master builder for WBBSE Madhyamik English (Second Language) PYQ JSON papers (2017–2022).

Generates:
  src/data/pyq/english/2017.json
  src/data/pyq/english/2018.json
  src/data/pyq/english/2019.json
  src/data/pyq/english/2020.json
  src/data/pyq/english/2022.json
"""

import json
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from _pyq_en_2017 import build_2017
from _pyq_en_2018 import build_2018
from _pyq_en_2019 import build_2019
from _pyq_en_2020 import build_2020
from _pyq_en_2022 import build_2022

ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))
OUT_DIR = os.path.join(ROOT, "src", "data", "pyq", "english")

CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\t\r]")


def assert_clean_strings(obj, path="root"):
    if isinstance(obj, str):
        assert not CTRL_RE.search(obj), f"Control/TAB char in {path}: {obj[:80]!r}"
        assert "$" not in obj, f"Unexpected bare $ in English paper {path}: {obj[:80]!r}"
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            assert_clean_strings(item, f"{path}[{i}]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            assert_clean_strings(v, f"{path}.{k}")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    builders = [
        (2017, build_2017),
        (2018, build_2018),
        (2019, build_2019),
        (2020, build_2020),
        (2022, build_2022),
    ]

    all_ids = set()
    total_q = 0

    for year, fn in builders:
        paper = fn()
        assert paper["subjectId"] == "english"
        assert paper["year"] == year
        qs = paper["questions"]

        # Verify total marks = 90 and exact section mark breakdown: 20 + 20 + 20 + 30 = 90
        marks_by_group = {}
        for q in qs:
            qid = q["id"]
            assert qid not in all_ids, f"Duplicate question ID: {qid}"
            assert re.fullmatch(r"[a-z0-9.\-]+", qid), f"Invalid ID format: {qid}"
            all_ids.add(qid)
            marks_by_group[q["group"]] = marks_by_group.get(q["group"], 0) + q["marks"]

        assert marks_by_group == {"A-Seen": 20, "A-Unseen": 20, "B": 20, "C": 30}, (
            f"Year {year}: unexpected section marks {marks_by_group}"
        )

        # Verify seen prose, seen poem, and unseen passages are embedded
        passages = [q for q in qs if q.get("passage")]
        assert len(passages) == 3, f"Year {year}: expected 3 embedded passages (Q1, Q2, Q3), got {len(passages)}"

        # Verify string hygiene
        assert_clean_strings(paper, f"english/{year}")

        out_path = os.path.join(OUT_DIR, f"{year}.json")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(paper, f, ensure_ascii=False, indent=2)
            f.write("\n")

        total_q += len(qs)
        print(
            f"  [OK] {out_path} -> {len(qs)} questions | 90 marks "
            f"(Seen={marks_by_group['A-Seen']}, Unseen={marks_by_group['A-Unseen']}, "
            f"Grammar={marks_by_group['B']}, Writing={marks_by_group['C']}) | "
            f"{os.path.getsize(out_path):,} bytes"
        )

    print(f"\nGenerated {len(builders)} WBBSE English PYQ papers | {total_q} total questions.")


if __name__ == "__main__":
    main()
