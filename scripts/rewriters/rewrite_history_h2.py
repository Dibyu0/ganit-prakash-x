#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Applies expanded WBBSE Board-Topper Bengali & English answers for History
2020, 2022, and 2023 (Group C 2M, Group D 4M, Group E 8M).

Strictly preserves Group A (MCQs), Group B (VSA, T/F, Match tableData,
Map-India diagram, Statement-Explanation), and all metadata fields.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HIST_DIR = os.path.join(ROOT, "src", "data", "pyq", "history")

sys.path.insert(0, HERE)
from _hist_expand_2020 import DATA_2020
from _hist_expand_2022 import DATA_2022
from _hist_expand_2023 import DATA_2023

DATASETS = {
    2020: DATA_2020,
    2022: DATA_2022,
    2023: DATA_2023,
}

ALLOWED_UPDATE_KEYS = (
    "answerBn",
    "stepsBn",
    "answerEn",
    "stepsEn",
    "examinerTipBn",
    "examinerTipEn",
)

CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def wc(s):
    return len(str(s or "").split())


def check_clean(val, loc):
    if isinstance(val, str):
        if CTRL_RE.search(val):
            raise ValueError(f"{loc}: control character detected")
        if "\t" in val:
            raise ValueError(f"{loc}: raw TAB character detected")
        if "$" in val:
            raise ValueError(f"{loc}: unexpected '$' character detected (use ₹/টাকা instead)")
    elif isinstance(val, list):
        for i, item in enumerate(val):
            check_clean(item, f"{loc}[{i}]")


def process_year(yr, updates):
    path = os.path.join(HIST_DIR, f"{yr}.json")
    with open(path, "r", encoding="utf-8") as f:
        paper = json.load(f)

    qs = paper["questions"]
    target_ids = {
        q["id"]
        for q in qs
        if q.get("group") in ("C", "D", "E")
        and q.get("marks") in (2, 4, 8)
        and q.get("type") in ("short", "long")
    }
    update_ids = set(updates.keys())

    if target_ids != update_ids:
        missing = sorted(target_ids - update_ids)
        extra = sorted(update_ids - target_ids)
        raise RuntimeError(f"history/{yr}: ID mismatch! missing={missing}, extra={extra}")

    # Snapshot Group A & B before updating
    ab_before = [
        json.dumps(q, ensure_ascii=False, sort_keys=True)
        for q in qs
        if q.get("group") not in ("C", "D", "E")
    ]

    stats = {2: [], 4: [], 8: []}
    updated_count = 0

    for q in qs:
        qid = q["id"]
        if qid not in updates:
            continue
        patch = updates[qid]
        for k in ALLOWED_UPDATE_KEYS:
            if k in patch:
                check_clean(patch[k], f"{qid}.{k}")
                q[k] = patch[k]
        updated_count += 1
        bn_w = wc(q["answerBn"]) + wc(" ".join(q.get("stepsBn") or []))
        en_w = wc(q["answerEn"]) + wc(" ".join(q.get("stepsEn") or []))
        stats[q["marks"]].append((bn_w, en_w))

    # Verify Group A & B untouched
    ab_after = [
        json.dumps(q, ensure_ascii=False, sort_keys=True)
        for q in qs
        if q.get("group") not in ("C", "D", "E")
    ]
    assert ab_before == ab_after, f"history/{yr}: Group A/B mutated unexpectedly!"

    with open(path, "w", encoding="utf-8") as f:
        json.dump(paper, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Updated history/{yr}.json: {updated_count} questions (Group A/B untouched: {len(ab_after)} items)")
    for m in (2, 4, 8):
        bns = [x[0] for x in stats[m]]
        ens = [x[1] for x in stats[m]]
        print(
            f"  {m}M ({len(bns):2d}q): "
            f"Bn avg={sum(bns)/len(bns):.1f}w (min={min(bns)}w, max={max(bns)}w) | "
            f"En avg={sum(ens)/len(ens):.1f}w (min={min(ens)}w, max={max(ens)}w)"
        )
    return stats


def main():
    agg = {2: [], 4: [], 8: []}
    total = 0
    for yr in (2020, 2022, 2023):
        st = process_year(yr, DATASETS[yr])
        for m in (2, 4, 8):
            agg[m].extend(st[m])
            total += len(st[m])

    print(f"\n=== AGGREGATE ACROSS 2020, 2022, 2023 ({total} questions expanded) ===")
    for m in (2, 4, 8):
        bns = [x[0] for x in agg[m]]
        ens = [x[1] for x in agg[m]]
        print(
            f"  {m}M ({len(bns):2d}q): "
            f"Bn avg={sum(bns)/len(bns):.1f}w (min={min(bns)}w, max={max(bns)}w) | "
            f"En avg={sum(ens)/len(ens):.1f}w (min={min(ens)}w, max={max(ens)}w)"
        )


if __name__ == "__main__":
    main()
