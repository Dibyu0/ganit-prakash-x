#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Applies expanded WBBSE Board-Topper Bengali & English answers for Geography
2020, 2022, and 2023 (Group C 2M, Group D 3M, Group E 5M).

Strictly preserves Group A (14 MCQs), Group B (T/F, Fill, VSA, Match tableData),
Group F (10-feature map-india diagram), and all immutable question metadata.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
GEO_DIR = os.path.join(ROOT, "src", "data", "pyq", "geography")

sys.path.insert(0, HERE)
from _geo_expand_2020 import DATA_2020
from _geo_expand_2022 import DATA_2022
from _geo_expand_2023 import DATA_2023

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
    "tableData",
    "examinerTipBn",
    "examinerTipEn",
)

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
    "diagram",
)

CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
BN_RANGE_RE = re.compile(r"[\u0980-\u09FF]")
INLINE_MATH_RE = re.compile(r"(?<!\\)\$(?!\$)(.+?)(?<!\\)\$", re.S)
BLOCK_MATH_RE = re.compile(r"\$\$(.+?)\$\$", re.S)


def wc(s):
    return len(str(s or "").split())


def check_clean(val, loc):
    if isinstance(val, str):
        if CTRL_RE.search(val):
            raise ValueError(f"{loc}: control character detected")
        if "\t" in val:
            raise ValueError(f"{loc}: raw TAB character detected")
        stripped = val.replace(r"\$", "")
        for b in BLOCK_MATH_RE.findall(stripped):
            if BN_RANGE_RE.search(b):
                raise ValueError(f"{loc}: Bengali inside $$...$$ math: {b[:60]}")
        no_blocks = BLOCK_MATH_RE.sub("", stripped)
        if no_blocks.count("$") % 2 != 0:
            raise ValueError(f"{loc}: unbalanced $ delimiter in: {val[:90]}")
        for m in INLINE_MATH_RE.findall(no_blocks):
            if BN_RANGE_RE.search(m):
                raise ValueError(f"{loc}: Bengali inside $...$ math: {m[:60]}")
    elif isinstance(val, list):
        for i, item in enumerate(val):
            check_clean(item, f"{loc}[{i}]")
    elif isinstance(val, dict):
        for k, v in val.items():
            check_clean(v, f"{loc}.{k}")


def process_year(yr, updates):
    path = os.path.join(GEO_DIR, f"{yr}.json")
    with open(path, "r", encoding="utf-8") as f:
        paper = json.load(f)

    qs = paper["questions"]
    target_ids = {
        q["id"]
        for q in qs
        if q.get("group") in ("C", "D", "E")
        and q.get("marks") in (2, 3, 5)
        and q.get("type") in ("short", "long")
    }
    update_ids = set(updates.keys())

    if target_ids != update_ids:
        missing = sorted(target_ids - update_ids)
        extra = sorted(update_ids - target_ids)
        raise RuntimeError(f"geography/{yr}: ID mismatch! missing={missing}, extra={extra}")

    # Snapshot Group A, B, and F (incl. 10-feature map-india diagram) before updating
    protected_before = [
        json.dumps(q, ensure_ascii=False, sort_keys=True)
        for q in qs
        if q.get("group") not in ("C", "D", "E")
    ]
    meta_before = {
        q["id"]: json.dumps({k: q.get(k) for k in IMMUTABLE_KEYS}, ensure_ascii=False, sort_keys=True)
        for q in qs
        if q["id"] in target_ids
    }

    stats = {2: [], 3: [], 5: []}
    updated_count = 0

    for q in qs:
        qid = q["id"]
        if qid not in updates:
            continue
        patch = updates[qid]
        for k in patch:
            if k not in ALLOWED_UPDATE_KEYS:
                raise ValueError(f"{qid}: disallowed update key {k!r}")
        for k in ALLOWED_UPDATE_KEYS:
            if k in patch:
                check_clean(patch[k], f"{qid}.{k}")
                q[k] = patch[k]
        updated_count += 1
        bn_w = wc(q["answerBn"]) + wc(" ".join(q.get("stepsBn") or []))
        en_w = wc(q["answerEn"]) + wc(" ".join(q.get("stepsEn") or []))
        stats[q["marks"]].append((bn_w, en_w))

    # Verify Group A, B, F untouched & C/D/E metadata immutable
    protected_after = [
        json.dumps(q, ensure_ascii=False, sort_keys=True)
        for q in qs
        if q.get("group") not in ("C", "D", "E")
    ]
    assert protected_before == protected_after, f"geography/{yr}: Group A/B/F mutated unexpectedly!"

    meta_after = {
        q["id"]: json.dumps({k: q.get(k) for k in IMMUTABLE_KEYS}, ensure_ascii=False, sort_keys=True)
        for q in qs
        if q["id"] in target_ids
    }
    assert meta_before == meta_after, f"geography/{yr}: Immutable metadata on C/D/E mutated!"

    # Verify Group F map-india still has >= 10 features
    map_feats = 0
    for q in qs:
        d = q.get("diagram") or {}
        if d.get("type") == "map-india":
            map_feats += len(d.get("points") or []) + len(d.get("paths") or []) + len(d.get("regions") or [])
    assert map_feats >= 10, f"geography/{yr}: Group F map-india features dropped ({map_feats})"

    with open(path, "w", encoding="utf-8") as f:
        json.dump(paper, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(
        f"Updated geography/{yr}.json: {updated_count} questions "
        f"(Group A/B/F untouched: {len(protected_after)} items, map-india features: {map_feats})"
    )
    for m in (2, 3, 5):
        bns = [x[0] for x in stats[m]]
        ens = [x[1] for x in stats[m]]
        print(
            f"  {m}M ({len(bns):2d}q): "
            f"Bn avg={sum(bns)/len(bns):.1f}w (min={min(bns)}w, max={max(bns)}w) | "
            f"En avg={sum(ens)/len(ens):.1f}w (min={min(ens)}w, max={max(ens)}w)"
        )
    return stats


def main():
    agg = {2: [], 3: [], 5: []}
    total = 0
    for yr in (2020, 2022, 2023):
        st = process_year(yr, DATASETS[yr])
        for m in (2, 3, 5):
            agg[m].extend(st[m])
            total += len(st[m])

    print(f"\n=== AGGREGATE ACROSS 2020, 2022, 2023 ({total} questions expanded) ===")
    for m in (2, 3, 5):
        bns = [x[0] for x in agg[m]]
        ens = [x[1] for x in agg[m]]
        print(
            f"  {m}M ({len(bns):2d}q): "
            f"Bn avg={sum(bns)/len(bns):.1f}w (min={min(bns)}w, max={max(bns)}w) | "
            f"En avg={sum(ens)/len(ens):.1f}w (min={min(ens)}w, max={max(ens)}w)"
        )


if __name__ == "__main__":
    main()
