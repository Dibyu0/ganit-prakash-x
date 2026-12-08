#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rewriter orchestrator for WBBSE Madhyamik History PYQ papers (2017, 2018, 2019).
Loads each existing JSON, updates ONLY answerBn, stepsBn, answerEn, stepsEn
(and optional enriched examinerTipBn / examinerTipEn) of Group C (2M), Group D (4M),
and Group E (8M) questions, verifies integrity of all other fields and Group A/B
questions (including Match tables and Group B map-india diagrams), and writes back.
"""
import copy
import json
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(os.path.dirname(SCRIPT_DIR))
HIST_DIR = os.path.join(ROOT_DIR, "src", "data", "pyq", "history")

if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from _hist_expand_2017 import DATA_2017
from _hist_expand_2018 import DATA_2018
from _hist_expand_2019 import DATA_2019

YEAR_MODULES = {
    2017: DATA_2017,
    2018: DATA_2018,
    2019: DATA_2019,
}

IMMUTABLE_KEYS = (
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
    "tableData",
    "diagram",
    "optionsBn",
    "optionsEn",
    "correctOptionIndex",
)

CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\t]")


def wc(text):
    return len(str(text or "").split())


def check_hygiene(val, label, issues):
    if isinstance(val, list):
        for idx, item in enumerate(val):
            check_hygiene(item, f"{label}[{idx}]", issues)
        return
    if not isinstance(val, str):
        return
    if CTRL_RE.search(val):
        issues.append(f"{label}: contains control char or raw TAB")
    if "$" in val:
        issues.append(f"{label}: contains bare '$' sign (use ₹/Rs. instead)")
    if val.count("**") % 2 != 0:
        issues.append(f"{label}: unbalanced '**' bold marker")


def process_year(year, updates):
    path = os.path.join(HIST_DIR, f"{year}.json")
    with open(path, "r", encoding="utf-8") as f:
        paper = json.load(f)

    original_snapshot = copy.deepcopy(paper)
    target_ids = {q["id"] for q in paper["questions"] if q["group"] in ("C", "D", "E")}
    update_ids = set(updates.keys())

    missing = sorted(target_ids - update_ids)
    extra = sorted(update_ids - target_ids)
    if missing or extra:
        raise RuntimeError(f"history/{year}: ID mismatch! missing={missing}, extra={extra}")

    issues = []
    stats = {2: {"bn": [], "en": []}, 4: {"bn": [], "en": []}, 8: {"bn": [], "en": []}}
    updated_count = 0

    for idx, q in enumerate(paper["questions"]):
        qid = q["id"]
        orig_q = original_snapshot["questions"][idx]

        if q["group"] not in ("C", "D", "E"):
            # Group A and Group B must remain byte-for-byte structurally identical
            assert q == orig_q, f"Non-C/D/E question mutated: {qid}"
            continue

        payload = updates[qid]
        for field in ("answerBn", "stepsBn", "answerEn", "stepsEn"):
            if field not in payload:
                raise RuntimeError(f"{qid}: missing required field {field}")
            check_hygiene(payload[field], f"{qid}.{field}", issues)
            q[field] = payload[field]

        for tip_field in ("examinerTipBn", "examinerTipEn"):
            if tip_field in payload:
                check_hygiene(payload[tip_field], f"{qid}.{tip_field}", issues)
                q[tip_field] = payload[tip_field]

        # Ensure all immutable fields remain 100% untouched
        for k in IMMUTABLE_KEYS:
            if q.get(k) != orig_q.get(k):
                raise RuntimeError(f"{qid}: immutable field '{k}' was unexpectedly altered!")

        m = q["marks"]
        bn_w = wc(q["answerBn"]) + wc(" ".join(q["stepsBn"]))
        en_w = wc(q["answerEn"]) + wc(" ".join(q["stepsEn"]))
        stats[m]["bn"].append((qid, bn_w, len(q["stepsBn"])))
        stats[m]["en"].append((qid, en_w, len(q["stepsEn"])))
        updated_count += 1

        # Strict minimum checks matching audit_bhg_quality.py + target warnings
        if m == 2:
            if bn_w < 85 or en_w < 75:
                issues.append(f"{qid} (2M): below strict min (bn={bn_w}w, en={en_w}w)")
        elif m == 4:
            if bn_w < 245 or en_w < 220 or len(q["stepsBn"]) < 5 or len(q["stepsEn"]) < 5:
                issues.append(f"{qid} (4M): below strict min (bn={bn_w}w/{len(q['stepsBn'])}s, en={en_w}w/{len(q['stepsEn'])}s)")
        elif m == 8:
            if bn_w < 480 or en_w < 430 or len(q["stepsBn"]) < 7 or len(q["stepsEn"]) < 7:
                issues.append(f"{qid} (8M): below strict min (bn={bn_w}w/{len(q['stepsBn'])}s, en={en_w}w/{len(q['stepsEn'])}s)")

    if issues:
        print(f"ISSUES in {year}:")
        for item in issues:
            print("  -", item)
        return False, stats, updated_count

    with open(path, "w", encoding="utf-8") as f:
        json.dump(paper, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"[OK] history/{year}.json updated ({updated_count} questions expanded):")
    for m in (2, 4, 8):
        bn_vals = [x[1] for x in stats[m]["bn"]]
        en_vals = [x[1] for x in stats[m]["en"]]
        print(
            f"     {m}M ({len(bn_vals):2d}q): "
            f"Bn avg={sum(bn_vals)/len(bn_vals):.1f}w (min={min(bn_vals)}w, max={max(bn_vals)}w) | "
            f"En avg={sum(en_vals)/len(en_vals):.1f}w (min={min(en_vals)}w, max={max(en_vals)}w)"
        )
    return True, stats, updated_count


def main():
    all_ok = True
    grand = {2: {"bn": [], "en": []}, 4: {"bn": [], "en": []}, 8: {"bn": [], "en": []}}
    total_updated = 0

    for yr, data in YEAR_MODULES.items():
        ok, stats, cnt = process_year(yr, data)
        if not ok:
            all_ok = False
        total_updated += cnt
        for m in (2, 4, 8):
            grand[m]["bn"].extend(stats[m]["bn"])
            grand[m]["en"].extend(stats[m]["en"])

    print("\n=== AGGREGATE SUMMARY (2017–2019) ===")
    print(f"Total expanded questions: {total_updated}")
    for m in (2, 4, 8):
        bn_vals = [x[1] for x in grand[m]["bn"]]
        en_vals = [x[1] for x in grand[m]["en"]]
        print(
            f"  {m}M ({len(bn_vals):2d}q): "
            f"Bn avg={sum(bn_vals)/len(bn_vals):.1f}w (min={min(bn_vals)}w, max={max(bn_vals)}w) | "
            f"En avg={sum(en_vals)/len(en_vals):.1f}w (min={min(en_vals)}w, max={max(en_vals)}w)"
        )
        # Print any outliers below target ranges (even if above strict min)
        bn_lo = {2: 105, 4: 280, 8: 550}[m]
        en_lo = {2: 95, 4: 250, 8: 500}[m]
        low_bn = [f"{qid}:{w}w" for qid, w, _ in grand[m]["bn"] if w < bn_lo]
        low_en = [f"{qid}:{w}w" for qid, w, _ in grand[m]["en"] if w < en_lo]
        if low_bn:
            print(f"    [Note] Bn below target {bn_lo}w: {', '.join(low_bn)}")
        if low_en:
            print(f"    [Note] En below target {en_lo}w: {', '.join(low_en)}")

    if not all_ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
