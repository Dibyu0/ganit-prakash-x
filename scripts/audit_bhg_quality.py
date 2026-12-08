#!/usr/bin/env python3
"""
Strict quality auditor for rewritten Bengali (raw continuous prose, zero pointings),
History (expanded 2M/4M/8M board-topper depth), and Geography (expanded 2M/3M/5M board-topper depth).

Usage:
  python scripts/audit_bhg_quality.py --subject bengali --years 2017,2018,2019
  python scripts/audit_bhg_quality.py --subject history --years 2024,2025,2026
  python scripts/audit_bhg_quality.py --subject geography
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PYQ_DIR = os.path.join(ROOT, "src", "data", "pyq")
ALL_YEARS = [2017, 2018, 2019, 2020, 2022, 2023, 2024, 2025, 2026]

# Patterns forbidden at the start of any line in Bengali >=3M raw prose answers
BN_POINTING_LINE_RE = re.compile(
    r"^\s*(?:"
    r"[০-৯0-9]+[\.\)\-–—]\s*"
    r"|\([০-৯0-9কখগঘঙa-zA-Z]+\)\s*"
    r"|[•▪●◆▶►\-\*]\s+"
    r"|【[^】]+】"
    r"|(?:ভূমিকা|উপসংহার|উৎস ও প্রসঙ্গ|উৎস ও পরিচয়|উৎস|প্রসঙ্গ|বক্তা|মূল আলোচনা|মূল বক্তব্য|নামকরণের সার্থকতা|চরিত্র বিশ্লেষণ|পটভূমি|সারাংশ|পয়েন্ট\s*[০-৯0-9]*)\s*(?:\([^)]*\))?\s*[:：\-–—]"
    r")"
)
BN_INLINE_MARK_TAG_RE = re.compile(r"\(\s*[০-৯0-9]+\s*(?:\+\s*[০-৯0-9]+\s*)?নম্বর\s*\)\s*[:：]")


def wc(s):
    return len(str(s or "").split())


def audit_bengali(paper, yr, errors):
    for q in paper["questions"]:
        qid = q["id"]
        m = q["marks"]
        if q.get("stepsBn"):
            errors.append(f"{qid}: Bengali MUST have empty stepsBn (found {len(q['stepsBn'])} steps)")
        if q.get("stepsEn"):
            errors.append(f"{qid}: Bengali MUST have empty stepsEn (found {len(q['stepsEn'])} steps)")

        ans_bn = str(q.get("answerBn", ""))
        if m >= 3:
            # Skip dialogue speaker turns ("রাহুল: ...") and newspaper report dateline ("নিজস্ব সংবাদদাতা, ...")
            is_dialogue = q.get("type") == "writing" and ("সংলাপ" in q.get("questionBn", "") or "সংলাপ" in q.get("topicBn", ""))
            for line in ans_bn.splitlines():
                stripped = line.strip()
                if not stripped:
                    continue
                if BN_POINTING_LINE_RE.match(stripped):
                    errors.append(f"{qid}: Bengali raw prose must NOT have pointing/heading line: {stripped[:70]!r}")
                    break
            if BN_INLINE_MARK_TAG_RE.search(ans_bn):
                errors.append(f"{qid}: Bengali answer contains marks-tag pointing like '(১ নম্বর):'")
            if not is_dialogue and "**" in ans_bn and ":\n" in ans_bn:
                errors.append(f"{qid}: Bengali answer contains bold sub-heading syntax")

            words = wc(ans_bn)
            min_map = {3: 90, 4: 115, 5: 185, 10: 330}
            # Translation (4M বঙ্গানুবাদ) depends on English passage length (~55+ Bengali words)
            if m == 4 and ("বঙ্গানুবাদ" in q.get("topicBn", "") or "অনুবাদ" in q.get("questionBn", "")):
                min_w = 45
            else:
                min_w = min_map.get(m, 80)
            if words < min_w:
                errors.append(f"{qid} ({m}M): Bengali prose too short ({words}w < {min_w}w)")


def audit_history(paper, yr, errors):
    has_map = False
    for q in paper["questions"]:
        qid = q["id"]
        m = q["marks"]
        if (q.get("diagram") or {}).get("type") == "map-india":
            has_map = True
        ans_bn = str(q.get("answerBn", ""))
        steps_bn = q.get("stepsBn") or []
        ans_en = str(q.get("answerEn", ""))
        steps_en = q.get("stepsEn") or []
        total_bn = wc(ans_bn) + wc(" ".join(steps_bn))
        total_en = wc(ans_en) + wc(" ".join(steps_en))

        if m == 2 and q.get("type") == "short":
            if total_bn < 85:
                errors.append(f"{qid} (2M): History Bengali answer too short ({total_bn}w < 85w)")
            if total_en < 75:
                errors.append(f"{qid} (2M): History English answer too short ({total_en}w < 75w)")
        elif m == 4 and q.get("type") == "long":
            if total_bn < 245:
                errors.append(f"{qid} (4M): History Bengali answer too short ({total_bn}w < 245w)")
            if total_en < 220:
                errors.append(f"{qid} (4M): History English answer too short ({total_en}w < 220w)")
            if len(steps_bn) < 5:
                errors.append(f"{qid} (4M): History needs >=5 structured stepsBn (found {len(steps_bn)})")
        elif m == 8 and q.get("type") == "long":
            if total_bn < 480:
                errors.append(f"{qid} (8M): History Bengali essay too short ({total_bn}w < 480w)")
            if total_en < 430:
                errors.append(f"{qid} (8M): History English essay too short ({total_en}w < 430w)")
            if len(steps_bn) < 7:
                errors.append(f"{qid} (8M): History 8M essay needs >=7 structured stepsBn (found {len(steps_bn)})")
    if not has_map:
        errors.append(f"history/{yr}: missing Group B map-india diagram!")


def audit_geography(paper, yr, errors):
    map_feats = 0
    for q in paper["questions"]:
        qid = q["id"]
        m = q["marks"]
        d = q.get("diagram") or {}
        if d.get("type") == "map-india":
            map_feats += len(d.get("points") or []) + len(d.get("paths") or []) + len(d.get("regions") or [])
        ans_bn = str(q.get("answerBn", ""))
        steps_bn = q.get("stepsBn") or []
        ans_en = str(q.get("answerEn", ""))
        steps_en = q.get("stepsEn") or []
        total_bn = wc(ans_bn) + wc(" ".join(steps_bn))
        total_en = wc(ans_en) + wc(" ".join(steps_en))

        if m == 2 and q.get("type") == "short":
            if total_bn < 80:
                errors.append(f"{qid} (2M): Geography Bengali answer too short ({total_bn}w < 80w)")
            if total_en < 70:
                errors.append(f"{qid} (2M): Geography English answer too short ({total_en}w < 70w)")
        elif m == 3 and q.get("type") in ("short", "long"):
            if total_bn < 165:
                errors.append(f"{qid} (3M): Geography Bengali answer too short ({total_bn}w < 165w)")
            if total_en < 150:
                errors.append(f"{qid} (3M): Geography English answer too short ({total_en}w < 150w)")
            if len(steps_bn) < 3:
                errors.append(f"{qid} (3M): Geography 3M needs >=3 detailed stepsBn (found {len(steps_bn)})")
        elif m == 5 and q.get("type") == "long":
            if total_bn < 360:
                errors.append(f"{qid} (5M): Geography Bengali 5M answer too short ({total_bn}w < 360w)")
            if total_en < 330:
                errors.append(f"{qid} (5M): Geography English 5M answer too short ({total_en}w < 330w)")
            if len(steps_bn) < 5:
                errors.append(f"{qid} (5M): Geography 5M needs >=5 detailed stepsBn (found {len(steps_bn)})")
    if map_feats < 10:
        errors.append(f"geography/{yr}: Group F map-india has only {map_feats} features (<10)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--subject", choices=["bengali", "history", "geography"], help="Single subject")
    ap.add_argument("--years", help="Comma-separated years subset")
    args = ap.parse_args()

    subjects = [args.subject] if args.subject else ["bengali", "history", "geography"]
    years = [int(y.strip()) for y in args.years.split(",")] if args.years else ALL_YEARS

    errors = []
    for subj in subjects:
        for yr in years:
            p = os.path.join(PYQ_DIR, subj, f"{yr}.json")
            paper = json.load(open(p, encoding="utf-8"))
            if subj == "bengali":
                audit_bengali(paper, yr, errors)
            elif subj == "history":
                audit_history(paper, yr, errors)
            elif subj == "geography":
                audit_geography(paper, yr, errors)
        # Print summary stats
        by_m = {}
        for yr in years:
            paper = json.load(open(os.path.join(PYQ_DIR, subj, f"{yr}.json"), encoding="utf-8"))
            for q in paper["questions"]:
                if q["marks"] >= 2:
                    t = wc(q["answerBn"]) + wc(" ".join(q.get("stepsBn") or []))
                    by_m.setdefault(q["marks"], []).append(t)
        summary = " | ".join(f"{m}M:avg={sum(v)/len(v):.0f}w(min={min(v)}w)" for m, v in sorted(by_m.items()))
        print(f"  {subj:10s} ({len(years)} yrs): {summary}")

    print(f"\nAUDIT RESULT: {len(errors)} error(s)")
    if errors:
        for e in errors[:40]:
            print("  -", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
