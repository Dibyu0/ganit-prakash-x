#!/usr/bin/env python3
"""
Validates WBBSE Madhyamik PYQ JSON papers under src/data/pyq/<subjectId>/<year>.json
and optionally regenerates src/data/pyq/manifest.json.

Usage:
  python scripts/validate_pyq.py                        # validate all subjects & build manifest
  python scripts/validate_pyq.py --subject history      # validate one subject only (no manifest write)
  python scripts/validate_pyq.py --build-manifest       # force rebuild manifest from existing papers
"""
import argparse
import datetime
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PYQ_DIR = os.path.join(ROOT, "src", "data", "pyq")

SUBJECTS = [
    "math",
    "physical-science",
    "life-science",
    "history",
    "geography",
    "bengali",
    "english",
]
YEARS = [2017, 2018, 2019, 2020, 2022, 2023, 2024, 2025, 2026]
VALID_TYPES = {
    "mcq", "vsa", "tf", "fill", "match", "short", "long",
    "numerical", "diagram", "map", "grammar", "writing", "comprehension",
}
VALID_TIERS = {
    "Must-Do Board Classic", "High Priority", "Important", "Standard Practice",
}
VALID_DIAGRAM_TYPES = {
    "geometry", "solid3d", "heights", "statistics", "parabola", "chart", "map-india", "science",
}
VALID_SCIENCE_SCENES = {
    "human-eye", "reflex-arc", "neuron", "mitosis-metaphase", "mitosis-anaphase",
    "chromosome", "fern-lifecycle", "flower-fertilization", "concave-mirror-ray",
    "convex-lens-ray", "prism-dispersion", "ohm-circuit", "gas-law-graph",
    "electrolysis", "lewis-dot",
}

CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
BN_RANGE_RE = re.compile(r"[\u0980-\u09FF]")
INLINE_MATH_RE = re.compile(r"(?<!\\)\$(?!\$)(.+?)(?<!\\)\$", re.S)
BLOCK_MATH_RE = re.compile(r"\$\$(.+?)\$\$", re.S)


def check_text_hygiene(text, loc, errors):
    if not isinstance(text, str):
        return
    if CTRL_RE.search(text):
        errors.append(f"{loc}: control character (likely unescaped \\t/\\f/\\b/\\r LaTeX bug)")
    if "\t" in text:
        errors.append(f"{loc}: raw TAB character found (likely \\times or \\theta escape bug)")
    # Check balanced unescaped $
    stripped = text.replace(r"\$", "")
    blocks = BLOCK_MATH_RE.findall(stripped)
    for b in blocks:
        if BN_RANGE_RE.search(b):
            errors.append(f"{loc}: Bengali character inside $$...$$ math: {b[:60]}")
    no_blocks = BLOCK_MATH_RE.sub("", stripped)
    if no_blocks.count("$") % 2 != 0:
        errors.append(f"{loc}: unbalanced $ delimiter in: {text[:90]}")
    for m in INLINE_MATH_RE.findall(no_blocks):
        if BN_RANGE_RE.search(m):
            errors.append(f"{loc}: Bengali character inside $...$ math: {m[:60]}")


def walk_strings(obj, loc, errors):
    if isinstance(obj, str):
        check_text_hygiene(obj, loc, errors)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            walk_strings(v, f"{loc}[{i}]", errors)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            walk_strings(v, f"{loc}.{k}", errors)


def validate_diagram(diag, loc, errors):
    if not isinstance(diag, dict):
        errors.append(f"{loc}: diagram must be dict")
        return
    dt = diag.get("type")
    if dt not in VALID_DIAGRAM_TYPES:
        errors.append(f"{loc}: invalid diagram.type={dt!r}")
        return
    if not diag.get("title"):
        errors.append(f"{loc}: diagram missing title")
    if dt == "science":
        if diag.get("scene") not in VALID_SCIENCE_SCENES:
            errors.append(f"{loc}: invalid science scene={diag.get('scene')!r}")
    elif dt == "map-india":
        pts = diag.get("points") or []
        paths = diag.get("paths") or []
        regs = diag.get("regions") or []
        if not (pts or paths or regs):
            errors.append(f"{loc}: map-india diagram has no points, paths, or regions")
        for p in pts:
            lon, lat = p.get("lon"), p.get("lat")
            if not (isinstance(lon, (int, float)) and isinstance(lat, (int, float))):
                errors.append(f"{loc}: map point {p.get('id')} missing numeric lon/lat")
            elif not (66 <= lon <= 99 and 5 <= lat <= 38):
                errors.append(f"{loc}: map point {p.get('id')} out of India bounds ({lon}, {lat})")
    elif dt == "geometry":
        if not diag.get("points"):
            errors.append(f"{loc}: geometry diagram missing points")


def validate_paper(path, expected_subj, expected_year, seen_ids, errors):
    loc = f"{expected_subj}/{expected_year}"
    try:
        with open(path, "r", encoding="utf-8") as f:
            paper = json.load(f)
    except Exception as e:
        errors.append(f"{loc}: JSON parse error: {e}")
        return None

    if paper.get("subjectId") != expected_subj:
        errors.append(f"{loc}: subjectId mismatch ({paper.get('subjectId')!r})")
    if paper.get("year") != expected_year:
        errors.append(f"{loc}: year mismatch ({paper.get('year')!r})")
    for req in ("titleBn", "titleEn", "fullMarks", "durationBn", "durationEn", "sections", "questions"):
        if req not in paper or not paper[req]:
            errors.append(f"{loc}: missing required top-level field {req!r}")

    qs = paper.get("questions") or []
    if len(qs) < 20:
        errors.append(f"{loc}: too few questions ({len(qs)} < 20 — WBBSE 90-mark paper must be comprehensive)")

    walk_strings(paper, loc, errors)

    sec_ids = {s.get("id") for s in (paper.get("sections") or []) if isinstance(s, dict)}
    for idx, q in enumerate(qs):
        qloc = f"{loc}#q{idx}({q.get('id', '?')})"
        qid = q.get("id")
        if not qid or not isinstance(qid, str):
            errors.append(f"{qloc}: missing string id")
        elif qid in seen_ids:
            errors.append(f"{qloc}: duplicate question id {qid!r}")
        else:
            seen_ids.add(qid)

        for req in ("qNo", "group", "groupTitleBn", "groupTitleEn", "marks", "type", "topicBn", "topicEn", "questionBn", "questionEn", "answerBn", "answerEn", "importanceScore", "importanceTier"):
            if req not in q or q[req] in (None, ""):
                errors.append(f"{qloc}: missing required field {req!r}")

        if q.get("group") and sec_ids and q.get("group") not in sec_ids:
            errors.append(f"{qloc}: group {q.get('group')!r} not in paper.sections ({sorted(sec_ids)})")
        if q.get("type") not in VALID_TYPES:
            errors.append(f"{qloc}: invalid type {q.get('type')!r}")
        if q.get("importanceTier") not in VALID_TIERS:
            errors.append(f"{qloc}: invalid importanceTier {q.get('importanceTier')!r}")
        sc = q.get("importanceScore")
        if not isinstance(sc, (int, float)) or not (0 <= sc <= 100):
            errors.append(f"{qloc}: importanceScore out of 0..100 ({sc!r})")
        if q.get("type") == "mcq":
            opts_bn = q.get("optionsBn")
            opts_en = q.get("optionsEn")
            ci = q.get("correctOptionIndex")
            if not (isinstance(opts_bn, list) and len(opts_bn) == 4):
                errors.append(f"{qloc}: MCQ must have 4 optionsBn")
            if not (isinstance(opts_en, list) and len(opts_en) == 4):
                errors.append(f"{qloc}: MCQ must have 4 optionsEn")
            if not (isinstance(ci, int) and 0 <= ci <= 3):
                errors.append(f"{qloc}: MCQ must have integer correctOptionIndex in 0..3 (got {ci!r})")
        if "diagram" in q and q["diagram"] is not None:
            validate_diagram(q["diagram"], qloc, errors)

    return paper


def snippet(s, limit=115):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    if len(s) <= limit:
        return s
    # Never slice inside a $...$ or $$...$$ KaTeX span!
    cut = limit - 1
    spans = [(m.start(), m.end()) for m in re.finditer(r"\$\$[\s\S]*?\$\$|\$(?!\$)(?:\\.|[^$\\])+\$", s)]
    for a, b in spans:
        if a < cut < b:
            cut = a
            break
    # Trim cleanly to word boundary if possible, then guarantee balanced $ delimiters
    trimmed = s[:cut].rstrip()
    if " " in trimmed and len(trimmed) > 35:
        candidate = trimmed.rsplit(" ", 1)[0].rstrip(",;:-—")
        if candidate.count("$") % 2 == 0:
            trimmed = candidate
    if trimmed.count("$") % 2 != 0:
        trimmed = trimmed[: trimmed.rfind("$")].rstrip(",;:-— ")
    return (trimmed or s[: limit - 1]) + "…"


def extract_tags(q):
    parts = []
    diag = q.get("diagram") or {}
    if diag.get("type") == "map-india":
        for arr_key in ("points", "paths", "regions"):
            for item in diag.get(arr_key) or []:
                if item.get("labelBn"):
                    parts.append(str(item["labelBn"]))
                if item.get("labelEn"):
                    parts.append(str(item["labelEn"]))
    elif diag.get("type") == "science":
        for lbl in diag.get("labels") or []:
            if lbl.get("bn"):
                parts.append(str(lbl["bn"]))
            if lbl.get("en"):
                parts.append(str(lbl["en"]))
    if q.get("type") == "map":
        parts.append(str(q.get("questionBn", ""))[:260])
        parts.append(str(q.get("questionEn", ""))[:260])
    return " ".join(parts).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--subject", choices=SUBJECTS, help="Validate a single subject only")
    ap.add_argument("--years", help="Comma-separated years subset to validate, e.g. 2017,2018,2019,2020,2022")
    ap.add_argument("--build-manifest", action="store_true", help="Write src/data/pyq/manifest.json")
    args = ap.parse_args()

    target_subjects = [args.subject] if args.subject else SUBJECTS
    target_years = [int(y.strip()) for y in args.years.split(",")] if args.years else YEARS
    errors = []
    seen_ids = set()
    papers_meta = []
    index_entries = []
    total_q = 0
    total_diag = 0
    found_papers = 0

    for subj in target_subjects:
        s_q = 0
        s_d = 0
        s_p = 0
        for yr in target_years:
            p = os.path.join(PYQ_DIR, subj, f"{yr}.json")
            if not os.path.exists(p):
                errors.append(f"{subj}/{yr}: missing file {p}")
                continue
            paper = validate_paper(p, subj, yr, seen_ids, errors)
            if not paper:
                continue
            found_papers += 1
            s_p += 1
            qs = paper["questions"]
            s_q += len(qs)
            total_q += len(qs)
            d_cnt = sum(1 for q in qs if q.get("diagram"))
            s_d += d_cnt
            total_diag += d_cnt
            mcq_cnt = sum(1 for q in qs if q.get("type") == "mcq")
            marks_sum = sum(q.get("marks", 0) for q in qs)
            sec_counts = []
            for sec in paper["sections"]:
                c = sum(1 for q in qs if q.get("group") == sec["id"])
                sec_counts.append({
                    "id": sec["id"],
                    "titleBn": sec["titleBn"],
                    "titleEn": sec["titleEn"],
                    "count": c,
                })
            papers_meta.append({
                "subjectId": subj,
                "year": yr,
                "questionCount": len(qs),
                "totalMarksCovered": marks_sum,
                "diagramCount": d_cnt,
                "mcqCount": mcq_cnt,
                "sections": sec_counts,
            })
            for q in qs:
                entry = {
                    "id": q["id"],
                    "subjectId": subj,
                    "year": yr,
                    "qNo": q["qNo"],
                    "group": q["group"],
                    "marks": q["marks"],
                    "type": q["type"],
                    "topicBn": q["topicBn"],
                    "topicEn": q["topicEn"],
                    "qSnippetBn": snippet(q["questionBn"]),
                    "qSnippetEn": snippet(q["questionEn"]),
                    "importanceScore": q["importanceScore"],
                    "importanceTier": q["importanceTier"],
                    "repeatedYears": q.get("repeatedYears") or [],
                }
                t = extract_tags(q)
                if t:
                    entry["tags"] = t
                index_entries.append(entry)
        print(f"  {subj:18s}: {s_p}/{len(target_years)} papers | {s_q:4d} questions | {s_d:3d} diagrams")

    print(f"\nTOTAL: {found_papers}/{len(target_subjects)*len(target_years)} papers | {total_q} questions | {total_diag} diagrams | {len(errors)} errors")
    if errors:
        print("\nERRORS (first 40):")
        for e in errors[:40]:
            print("  -", e)
        sys.exit(1)

    if (not args.subject) or args.build_manifest:
        manifest_path = os.path.join(PYQ_DIR, "manifest.json")
        index_path = os.path.join(PYQ_DIR, "search-index.json")
        os.makedirs(PYQ_DIR, exist_ok=True)
        manifest = {
            "generatedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "totalPapers": found_papers,
            "totalQuestions": total_q,
            "papers": papers_meta,
        }
        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump(manifest, f, ensure_ascii=False, separators=(",", ":"))
        with open(index_path, "w", encoding="utf-8") as f:
            json.dump(index_entries, f, ensure_ascii=False, separators=(",", ":"))
        print(f"Wrote manifest: {manifest_path} ({os.path.getsize(manifest_path)//1024} KB)")
        print(f"Wrote lazy search index: {index_path} ({os.path.getsize(index_path)//1024} KB)")


if __name__ == "__main__":
    main()
