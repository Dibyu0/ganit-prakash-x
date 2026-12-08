#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Master builder for WBBSE Madhyamik Mathematics (গণিত) PYQ JSON papers (2023, 2024, 2025, 2026).
Runs embedded Python mathematical verification assertions for every year and writes formatted JSON
files to src/data/pyq/math/<year>.json.
"""
from __future__ import annotations

import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from _pyq_math_2023 import build_2023
from _pyq_math_2024 import build_2024
from _pyq_math_2025 import build_2025
from _pyq_math_2026 import build_2026

ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))
OUT_DIR = os.path.join(ROOT, "src", "data", "pyq", "math")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    builders = [
        (2023, build_2023),
        (2024, build_2024),
        (2025, build_2025),
        (2026, build_2026),
    ]
    total_q = 0
    total_diag = 0
    for year, fn in builders:
        paper = fn()
        out_path = os.path.join(OUT_DIR, f"{year}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(paper, f, ensure_ascii=False, indent=2)
        q_cnt = len(paper["questions"])
        d_cnt = sum(1 for q in paper["questions"] if q.get("diagram"))
        t_cnt = sum(1 for q in paper["questions"] if q.get("tableData"))
        total_q += q_cnt
        total_diag += d_cnt
        print(f"Wrote {out_path}: {q_cnt} questions | {d_cnt} diagrams | {t_cnt} tables")
    print(f"DONE: {len(builders)} math papers | {total_q} total questions | {total_diag} total diagrams")


if __name__ == "__main__":
    main()
