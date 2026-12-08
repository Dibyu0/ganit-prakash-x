#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Master rewriter for WBBSE Madhyamik History PYQ papers (2024, 2025, 2026).
Expands and upgrades ONLY Group C (2M), Group D (4M), and Group E (8M) answers
(answerBn, stepsBn, answerEn, stepsEn, and optional examinerTipBn/examinerTipEn)
while keeping Group A, Group B (VSA, T/F, Match tableData, Map diagram, Statement-Explanation),
and all question metadata 100% untouched.

Usage:
  python scripts/rewriters/rewrite_history_h3.py
"""
import copy
import json
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))
PYQ_HIST_DIR = os.path.join(ROOT, "src", "data", "pyq", "history")

sys.path.insert(0, SCRIPT_DIR)
from _hist_expand_2024 import UPDATES_2024
from _hist_expand_2025 import UPDATES_2025
from _hist_expand_2026 import UPDATES_2026

YEAR_UPDATES = {
    2024: UPDATES_2024,
    2025: UPDATES_2025,
    2026: UPDATES_2026,
}

ALLOWED_FIELDS = {"answerBn", "stepsBn", "answerEn", "stepsEn", "examinerTipBn", "examinerTipEn"}
PROTECTED_META = (
    "id", "qNo", "group", "groupTitleBn", "groupTitleEn", "marks", "type",
    "topicBn", "topicEn", "questionBn", "questionEn", "importanceScore",
    "importanceTier", "repeatedYears",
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


def rewrite_year(year, updates):
    path = os.path.join(PYQ_HIST_DIR, f"{year}.json")
    with open(path, "r", encoding="utf-8") as f:
        paper = json.load(f)

    original = copy.deepcopy(paper)
    target_ids = {
        q["id"]
        for q in paper["questions"]
        if (q["marks"] == 2 and q["type"] == "short")
        or (q["marks"] in (4, 8) and q["type"] == "long")
    }

    missing = target_ids - set(updates.keys())
    extra = set(updates.keys()) - target_ids
    if missing:
        raise ValueError(f"history/{year}: missing updates for {sorted(missing)}")
    if extra:
        raise ValueError(f"history/{year}: unexpected extra update keys {sorted(extra)}")

    stats = {2: [], 4: [], 8: []}
    stats_en = {2: [], 4: [], 8: []}

    for idx, q in enumerate(paper["questions"]):
        qid = q["id"]
        if qid not in updates:
            # Verify non-target questions (Group A & Group B) remain untouched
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
            assert isinstance(steps, list) and len(steps) >= 2, f"{qid}.{field}: must be list >= 2"
            for si, s in enumerate(steps):
                assert isinstance(s, str) and s.strip(), f"{qid}.{field}[{si}]: must be non-empty str"
                check_hygiene(s, f"{qid}.{field}[{si}]")
            q[field] = steps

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
        stats[m].append(bn_w)
        stats_en[m].append(en_w)

    # Ensure Group A & Group B counts & map diagram intact
    assert len(paper["questions"]) == len(original["questions"])
    assert any((q.get("diagram") or {}).get("type") == "map-india" for q in paper["questions"])

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(paper, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Updated {path} ({len(updates)} questions):")
    for m in (2, 4, 8):
        bn_list = stats[m]
        en_list = stats_en[m]
        print(
            f"  {m}M ({len(bn_list):2d}q): "
            f"Bn avg={sum(bn_list)/len(bn_list):.1f}w (min={min(bn_list)}w, max={max(bn_list)}w) | "
            f"En avg={sum(en_list)/len(en_list):.1f}w (min={min(en_list)}w, max={max(en_list)}w)"
        )
    return stats, stats_en


def main():
    agg_bn = {2: [], 4: [], 8: []}
    agg_en = {2: [], 4: [], 8: []}
    total_updated = 0
    for yr, upd in YEAR_UPDATES.items():
        s_bn, s_en = rewrite_year(yr, upd)
        total_updated += len(upd)
        for m in (2, 4, 8):
            agg_bn[m].extend(s_bn[m])
            agg_en[m].extend(s_en[m])

    print(f"\n=== OVERALL SUMMARY ({total_updated} expanded questions across 2024-2026) ===")
    for m in (2, 4, 8):
        b = agg_bn[m]
        e = agg_en[m]
        print(
            f"  {m}M ({len(b):2d}q): "
            f"Bn avg={sum(b)/len(b):.1f}w (min={min(b)}w, max={max(b)}w) | "
            f"En avg={sum(e)/len(e):.1f}w (min={min(e)}w, max={max(e)}w)"
        )


if __name__ == "__main__":
    main()
