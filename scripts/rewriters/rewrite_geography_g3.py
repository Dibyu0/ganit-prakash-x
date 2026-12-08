#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Master rewriter for WBBSE Madhyamik Geography PYQ papers (2024, 2025, 2026).
Expands and upgrades ONLY Group C (2M), Group D (3M), and Group E (5M) answers
(answerBn, stepsBn, answerEn, stepsEn, optional tableData, and examinerTipBn/En)
while keeping Group A (14 MCQs), Group B (T/F, Fill, VSA, Match tableData),
Group F (10M map-india diagram with all 10 [lon, lat] features), and all question
metadata 100% untouched.

Usage:
  python scripts/rewriters/rewrite_geography_g3.py
"""
import copy
import json
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))
PYQ_GEO_DIR = os.path.join(ROOT, "src", "data", "pyq", "geography")

sys.path.insert(0, SCRIPT_DIR)
from _geo_expand_2024 import UPDATES_2024
from _geo_expand_2025 import UPDATES_2025
from _geo_expand_2026 import UPDATES_2026

YEAR_UPDATES = {
    2024: UPDATES_2024,
    2025: UPDATES_2025,
    2026: UPDATES_2026,
}

ALLOWED_FIELDS = {
    "answerBn",
    "stepsBn",
    "answerEn",
    "stepsEn",
    "tableData",
    "examinerTipBn",
    "examinerTipEn",
}
PROTECTED_META = (
    "id",
    "qNo",
    "group",
    "groupTitleBn",
    "groupTitleEn",
    "marks",
    "type",
    "topicBn",
    "topicEn",
    "questionBn",
    "questionEn",
    "importanceScore",
    "importanceTier",
    "repeatedYears",
    "diagram",
)
CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\t]")
# Exclude U+0964 (।) and U+0965 (॥) which are standard shared Bengali danda punctuation
DEVANAGARI_RE = re.compile(r"[\u0900-\u0963\u0966-\u097F]")


def wc(s):
    return len(str(s or "").split())


def check_hygiene(text, loc):
    assert not CTRL_RE.search(text), f"{loc}: control char or tab found!"
    assert "$" not in text, f"{loc}: bare $ found! Use ₹ / টাকা / Rs."
    assert not DEVANAGARI_RE.search(text), f"{loc}: stray Devanagari character found!"
    assert text.count("**") % 2 == 0, f"{loc}: unpaired ** bold markers!"


def validate_table_data(td, loc):
    assert isinstance(td, dict), f"{loc}.tableData: must be dict"
    headers = td.get("headers")
    rows = td.get("rows")
    assert isinstance(headers, list) and len(headers) == 3, f"{loc}.tableData.headers: must be 3-column list"
    assert isinstance(rows, list) and len(rows) >= 4, f"{loc}.tableData.rows: must have >= 4 rows"
    for hi, h in enumerate(headers):
        assert isinstance(h, str) and h.strip(), f"{loc}.tableData.headers[{hi}]: non-empty str required"
        check_hygiene(h, f"{loc}.tableData.headers[{hi}]")
    for ri, row in enumerate(rows):
        assert isinstance(row, list) and len(row) == len(headers), f"{loc}.tableData.rows[{ri}]: column count mismatch"
        for ci, cell in enumerate(row):
            assert isinstance(cell, str) and cell.strip(), f"{loc}.tableData.rows[{ri}][{ci}]: non-empty str required"
            check_hygiene(cell, f"{loc}.tableData.rows[{ri}][{ci}]")


def count_map_features(paper):
    feats = 0
    for q in paper["questions"]:
        d = q.get("diagram") or {}
        if d.get("type") == "map-india":
            feats += len(d.get("points") or []) + len(d.get("paths") or []) + len(d.get("regions") or [])
    return feats


def rewrite_year(year, updates):
    path = os.path.join(PYQ_GEO_DIR, f"{year}.json")
    with open(path, "r", encoding="utf-8") as f:
        paper = json.load(f)

    original = copy.deepcopy(paper)
    orig_map_feats = count_map_features(original)

    target_ids = {
        q["id"]
        for q in paper["questions"]
        if (q["marks"] == 2 and q["type"] == "short")
        or (q["marks"] == 3 and q["type"] in ("short", "long"))
        or (q["marks"] == 5 and q["type"] == "long")
    }

    missing = target_ids - set(updates.keys())
    extra = set(updates.keys()) - target_ids
    if missing:
        raise ValueError(f"geography/{year}: missing updates for {sorted(missing)}")
    if extra:
        raise ValueError(f"geography/{year}: unexpected extra update keys {sorted(extra)}")

    stats_bn = {2: [], 3: [], 5: []}
    stats_en = {2: [], 3: [], 5: []}
    tables_updated = 0

    for idx, q in enumerate(paper["questions"]):
        qid = q["id"]
        if qid not in updates:
            # Verify non-target questions (Group A, Group B, Group F Map) remain 100% untouched
            assert q == original["questions"][idx], f"{qid}: non-target question unexpectedly modified!"
            continue

        upd = updates[qid]
        bad_keys = set(upd.keys()) - ALLOWED_FIELDS
        assert not bad_keys, f"{qid}: disallowed update keys {bad_keys}"

        for field in ("answerBn", "answerEn"):
            val = upd[field]
            assert isinstance(val, str) and val.strip(), f"{qid}.{field}: must be non-empty str"
            check_hygiene(val, f"{qid}.{field}")
            q[field] = val

        for field in ("stepsBn", "stepsEn"):
            steps = upd[field]
            min_steps = {2: 2, 3: 4, 5: 5}[q["marks"]]
            assert isinstance(steps, list) and len(steps) >= min_steps, (
                f"{qid}.{field}: expected >= {min_steps} steps, got {len(steps) if isinstance(steps, list) else type(steps)}"
            )
            for si, s in enumerate(steps):
                assert isinstance(s, str) and s.strip(), f"{qid}.{field}[{si}]: must be non-empty str"
                check_hygiene(s, f"{qid}.{field}[{si}]")
            q[field] = steps

        if "tableData" in upd:
            validate_table_data(upd["tableData"], qid)
            q["tableData"] = upd["tableData"]
            tables_updated += 1

        for tip_field in ("examinerTipBn", "examinerTipEn"):
            if tip_field in upd:
                check_hygiene(upd[tip_field], f"{qid}.{tip_field}")
                q[tip_field] = upd[tip_field]

        # Ensure all protected metadata fields remained 100% identical
        for pf in PROTECTED_META:
            assert q.get(pf) == original["questions"][idx].get(pf), f"{qid}: protected field {pf} changed!"

        bn_w = wc(q["answerBn"]) + wc(" ".join(q["stepsBn"]))
        en_w = wc(q["answerEn"]) + wc(" ".join(q["stepsEn"]))
        m = q["marks"]
        stats_bn[m].append(bn_w)
        stats_en[m].append(en_w)

    # Verify total question count & Group F map-india diagram remained 100% intact
    assert len(paper["questions"]) == len(original["questions"])
    assert count_map_features(paper) == orig_map_feats >= 10, (
        f"geography/{year}: Group F map-india features altered ({count_map_features(paper)} vs {orig_map_feats})"
    )

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(paper, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Updated {path} ({len(updates)} questions, {tables_updated} comparison tables, {orig_map_feats} map features intact):")
    for m in (2, 3, 5):
        bn_list = stats_bn[m]
        en_list = stats_en[m]
        print(
            f"  {m}M ({len(bn_list):2d}q): "
            f"Bn avg={sum(bn_list)/len(bn_list):.1f}w (min={min(bn_list)}w, max={max(bn_list)}w) | "
            f"En avg={sum(en_list)/len(en_list):.1f}w (min={min(en_list)}w, max={max(en_list)}w)"
        )
    return stats_bn, stats_en


def main():
    agg_bn = {2: [], 3: [], 5: []}
    agg_en = {2: [], 3: [], 5: []}
    total_updated = 0
    for yr, upd in YEAR_UPDATES.items():
        s_bn, s_en = rewrite_year(yr, upd)
        total_updated += len(upd)
        for m in (2, 3, 5):
            agg_bn[m].extend(s_bn[m])
            agg_en[m].extend(s_en[m])

    print(f"\n=== OVERALL SUMMARY ({total_updated} expanded questions across 2024-2026) ===")
    for m in (2, 3, 5):
        b = agg_bn[m]
        e = agg_en[m]
        print(
            f"  {m}M ({len(b):2d}q): "
            f"Bn avg={sum(b)/len(b):.1f}w (min={min(b)}w, max={max(b)}w) | "
            f"En avg={sum(e)/len(e):.1f}w (min={min(e)}w, max={max(e)}w)"
        )


if __name__ == "__main__":
    main()
