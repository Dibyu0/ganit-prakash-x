"""
Ganit Prakash X — Master Book Validator & Computational Math Verification Engine.
Checks:
1. All 26 chapters (ch01.json .. ch26.json) exist and parse as valid UTF-8 JSON.
2. All 47 official WBBSE Kose Dekhi exercises (1.1 through 26.4) are present.
3. Strict schema compliance for every chapter, theorem, exercise, question, diagram, importance rating, and verification record.
4. Geometry diagram referential integrity (every segment/polygon/rightAngle/angleMarker references existing point IDs).
5. LaTeX dollar-sign balance check on all text fields.
6. Computational execution of every `pythonCheck` assertion using exact math/fractions/statistics!
"""

import json
import math
import fractions
import statistics
import sys
from pathlib import Path

BOOK_DIR = Path(__file__).resolve().parent.parent / "src" / "data" / "chapters"

EXPECTED_EXERCISES = {
    1: ["1.1", "1.2", "1.3", "1.4", "1.5"],
    2: ["2"],
    3: ["3.1", "3.2"],
    4: ["4"],
    5: ["5.1", "5.2", "5.3"],
    6: ["6.1", "6.2"],
    7: ["7.1", "7.2", "7.3"],
    8: ["8"],
    9: ["9.1", "9.2", "9.3"],
    10: ["10"],
    11: ["11.1", "11.2"],
    12: ["12"],
    13: ["13"],
    14: ["14"],
    15: ["15.1", "15.2"],
    16: ["16"],
    17: ["17"],
    18: ["18.1", "18.2", "18.3", "18.4"],
    19: ["19"],
    20: ["20"],
    21: ["21"],
    22: ["22"],
    23: ["23.1", "23.2", "23.3"],
    24: ["24"],
    25: ["25"],
    26: ["26.1", "26.2", "26.3", "26.4"],
}

VALID_BRANCHES = {
    "Arithmetic", "Algebra", "Geometry", "Construction",
    "Mensuration", "Trigonometry", "Statistics",
}
VALID_TIERS = {
    "Must-Do Board Classic", "High Priority", "Important", "Standard Practice",
}
VALID_CATEGORIES = {
    "Standard", "Word Problem", "Proof", "Construction",
    "Theorem Application", "MCQ", "True/False", "Fill in Blanks", "Short Answer (VSA)",
}


def check_dollar_balance(text: str, ctx: str, errors: list[str]):
    if not isinstance(text, str):
        return
    # Detect accidental control characters caused by unescaped LaTeX (\frac -> \f, \theta -> \t, \beta -> \b, \right -> \r)
    for ch, name in [("\t", "\\t (e.g. \\theta/\\tan/\\times)"), ("\f", "\\f (e.g. \\frac)"), ("\b", "\\b (e.g. \\beta)"), ("\r", "\\r (e.g. \\right/\\rho)")]:
        if ch in text:
            errors.append(f"[LaTeX Escape Bug] Control char {name} found in {ctx}: {text[:80]!r}")
    # Remove escaped \$
    cleaned = text.replace("\\$", "")
    # Remove $$ display pairs first
    without_display = cleaned.replace("$$", "")
    if without_display.count("$") % 2 != 0:
        errors.append(f"[LaTeX] Unbalanced '$' in {ctx}: {text[:90]!r}")


def validate_diagram(diag: dict, ctx: str, errors: list[str]):
    dtype = diag.get("type")
    if dtype not in {"geometry", "solid3d", "heights", "statistics", "parabola", "chart"}:
        errors.append(f"[Diagram] Invalid type {dtype!r} in {ctx}")
        return
    if not diag.get("title"):
        errors.append(f"[Diagram] Missing title in {ctx}")
    if dtype == "geometry":
        pts = diag.get("points", [])
        if not pts:
            errors.append(f"[Diagram] Geometry diagram has no points in {ctx}")
        pt_ids = {p["id"] for p in pts if isinstance(p, dict) and "id" in p}
        for s in diag.get("segments", []):
            if s.get("from") not in pt_ids or s.get("to") not in pt_ids:
                errors.append(f"[Diagram] Segment {s} references unknown point in {ctx}")
        for poly in diag.get("polygons", []):
            for pid in poly.get("points", []):
                if pid not in pt_ids:
                    errors.append(f"[Diagram] Polygon point {pid!r} unknown in {ctx}")
        for ra in diag.get("rightAngles", []):
            for k in ("vertex", "p1", "p2"):
                if ra.get(k) not in pt_ids:
                    errors.append(f"[Diagram] rightAngle {k}={ra.get(k)!r} unknown in {ctx}")
        for am in diag.get("angleMarkers", []):
            for k in ("vertex", "p1", "p2"):
                if am.get(k) not in pt_ids:
                    errors.append(f"[Diagram] angleMarker {k}={am.get(k)!r} unknown in {ctx}")
    elif dtype == "statistics":
        if diag.get("chartType") in {"less-than-ogive", "more-than-ogive", "dual-ogive"}:
            if not diag.get("points"):
                errors.append(f"[Diagram] Ogive missing points in {ctx}")
        else:
            if not diag.get("bars"):
                errors.append(f"[Diagram] Bar/Histogram missing bars in {ctx}")


def validate_chapter_file(path: Path, expected_id: int | None = None):
    errors: list[str] = []
    stats = {"questions": 0, "exercises": 0, "diagrams": 0, "theorems": 0, "py_checks_passed": 0, "py_checks_failed": 0}

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"[JSON] Failed to parse {path.name}: {exc}"], stats

    cid = data.get("id")
    if expected_id is not None and cid != expected_id:
        errors.append(f"[Schema] {path.name}: expected id={expected_id}, got {cid}")
    if data.get("branch") not in VALID_BRANCHES:
        errors.append(f"[Schema] {path.name}: invalid branch {data.get('branch')!r}")

    for field in ("slug", "title", "bengaliTitle", "madhyamikWeightage", "overview"):
        if not data.get(field):
            errors.append(f"[Schema] {path.name}: missing {field}")

    # Theorems
    for th in data.get("theorems", []):
        stats["theorems"] += 1
        ctx = f"{path.name}#Theorem-{th.get('number')}"
        if th.get("diagram"):
            stats["diagrams"] += 1
            validate_diagram(th["diagram"], ctx, errors)
        for txt in [th.get("statement", ""), th.get("given", ""), th.get("toProve", "")] + th.get("proofSteps", []):
            check_dollar_balance(txt, ctx, errors)

    # Exercises
    ex_ids = []
    seen_qids = set()
    safe_env = {
        "__builtins__": {"abs": abs, "round": round, "min": min, "max": max, "sum": sum, "len": len, "pow": pow, "int": int, "float": float, "all": all, "any": any, "range": range, "sorted": sorted, "list": list, "tuple": tuple, "set": set},
        "math": math,
        "Fraction": fractions.Fraction,
        "gcd": math.gcd,
        "sqrt": math.sqrt,
        "pi": math.pi,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "radians": math.radians,
        "degrees": math.degrees,
        "isclose": math.isclose,
        "statistics": statistics,
    }

    for ex in data.get("exercises", []):
        stats["exercises"] += 1
        ex_id = str(ex.get("id", ""))
        ex_ids.append(ex_id)
        questions = ex.get("questions", [])
        if not questions:
            errors.append(f"[Content] {path.name} Exercise {ex_id} has 0 questions!")
        for q in questions:
            stats["questions"] += 1
            qid = q.get("id", "")
            ctx = f"{path.name}#{qid}"
            if not qid or qid in seen_qids:
                errors.append(f"[ID] Duplicate or empty question id {qid!r} in {path.name}")
            seen_qids.add(qid)

            if q.get("category") not in VALID_CATEGORIES:
                errors.append(f"[Schema] Invalid category {q.get('category')!r} in {ctx}")
            if not q.get("steps") or not isinstance(q.get("steps"), list):
                errors.append(f"[Schema] Missing steps in {ctx}")
            if not q.get("finalAnswer"):
                errors.append(f"[Schema] Missing finalAnswer in {ctx}")

            check_dollar_balance(q.get("question", ""), ctx, errors)
            check_dollar_balance(q.get("finalAnswer", ""), ctx, errors)
            for s in q.get("steps", []):
                check_dollar_balance(s, ctx, errors)

            imp = q.get("importance", {})
            score = imp.get("score")
            if not isinstance(score, (int, float)) or not (0 <= score <= 100):
                errors.append(f"[Rating] Invalid score {score!r} in {ctx}")
            if imp.get("tier") not in VALID_TIERS:
                errors.append(f"[Rating] Invalid tier {imp.get('tier')!r} in {ctx}")
            if imp.get("predictedMarks") not in {1, 2, 3, 4, 5}:
                errors.append(f"[Rating] Invalid predictedMarks {imp.get('predictedMarks')!r} in {ctx}")
            if not imp.get("agentConsensus"):
                errors.append(f"[Rating] Missing agentConsensus in {ctx}")

            ver = q.get("verification", {})
            if ver.get("verified") is not True or not ver.get("auditNote"):
                errors.append(f"[Verify] Missing verified=true or auditNote in {ctx}")

            if q.get("diagram"):
                stats["diagrams"] += 1
                validate_diagram(q["diagram"], ctx, errors)

            py_check = q.get("pythonCheck")
            if py_check:
                try:
                    exec(py_check, safe_env, {})
                    stats["py_checks_passed"] += 1
                except Exception as exc:
                    stats["py_checks_failed"] += 1
                    errors.append(f"[MathCheck FAILED] {ctx}: {py_check!r} -> {exc}")

    if expected_id in EXPECTED_EXERCISES:
        missing = [e for e in EXPECTED_EXERCISES[expected_id] if e not in ex_ids]
        if missing:
            errors.append(f"[Coverage] {path.name} missing required Kose Dekhi exercises: {missing}")

    return errors, stats


def main():
    targets = sys.argv[1:]
    all_errors = []
    totals = {"chapters": 0, "exercises": 0, "questions": 0, "diagrams": 0, "theorems": 0, "py_checks_passed": 0, "py_checks_failed": 0}

    if targets:
        files = [(Path(t), None) for t in targets]
    else:
        files = [(BOOK_DIR / f"ch{i:02d}.json", i) for i in range(1, 27)]

    for fpath, expected_id in files:
        if not fpath.exists():
            all_errors.append(f"[Missing] Chapter file not found: {fpath.name}")
            continue
        errs, st = validate_chapter_file(fpath, expected_id)
        totals["chapters"] += 1
        for k in ("exercises", "questions", "diagrams", "theorems", "py_checks_passed", "py_checks_failed"):
            totals[k] += st[k]
        all_errors.extend(errs)

    print(json.dumps({"totals": totals, "errorCount": len(all_errors), "errors": all_errors[:80]}, indent=2))
    sys.exit(1 if all_errors else 0)


if __name__ == "__main__":
    main()
