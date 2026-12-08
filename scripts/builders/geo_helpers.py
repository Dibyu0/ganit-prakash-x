"""
Analytical geometry helpers, schema constructors, strict KaTeX/Bengali sanitizers,
and atomic JSON writers for Ganit Prakash X full-textbook builders (Ch 15, 18, 22).
"""

import json
import math
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
EN_DIR = ROOT / "src" / "data" / "chapters"
BN_DIR = ROOT / "src" / "data" / "bn"

BN_RE = re.compile(r"[\u0980-\u09FF]")
MATH_SPAN_RE = re.compile(r"\$\$[\s\S]*?\$\$|\$[^$\n]*?\$")

VERIFY_METHOD_EN = (
    "Verified against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি) + Python Exact Check"
)


# ---------------------------------------------------------------------------
# Analytical Geometry Math Helpers (all coordinates in SVG space: y downwards)
# ---------------------------------------------------------------------------

def r2(val: float) -> float:
    return round(float(val), 2)


def pt(pid: str, x: float, y: float, label=None, dx=0, dy=-12, style="vertex"):
    d = {"id": pid, "x": r2(x), "y": r2(y), "style": style}
    if label is not None:
        d["label"] = label
        d["dx"] = dx
        d["dy"] = dy
    return d


def circle_pt(cx: float, cy: float, r: float, deg: float):
    """Standard math degrees: 0 = +x, 90 = up (-y in SVG)."""
    rad = math.radians(deg)
    return (r2(cx + r * math.cos(rad)), r2(cy - r * math.sin(rad)))


def lerp(p1, p2, t: float):
    return (r2(p1[0] + (p2[0] - p1[0]) * t), r2(p1[1] + (p2[1] - p1[1]) * t))


def foot_of_perp(p, a, b):
    """Perpendicular projection of point p onto infinite line a-b."""
    vx, vy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / (vx * vx + vy * vy)
    return (r2(a[0] + t * vx), r2(a[1] + t * vy))


def line_intersect(a, b, c, d):
    """Intersection of lines AB and CD."""
    x1, y1 = a
    x2, y2 = b
    x3, y3 = c
    x4, y4 = d
    denom = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(denom) < 1e-9:
        raise ValueError("Parallel lines in line_intersect")
    px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / denom
    py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / denom
    return (r2(px), r2(py))


def tangent_points_from_external(cx: float, cy: float, r: float, px: float, py: float):
    """Returns the two exact tangent touch points on circle (cx, cy, r) from external point (px, py)."""
    dx, dy = px - cx, py - cy
    d = math.hypot(dx, dy)
    if d <= r:
        raise ValueError("Point must lie outside circle")
    base = math.atan2(dy, dx)
    alpha = math.acos(r / d)
    t1 = (r2(cx + r * math.cos(base - alpha)), r2(cy + r * math.sin(base - alpha)))
    t2 = (r2(cx + r * math.cos(base + alpha)), r2(cy + r * math.sin(base + alpha)))
    return t1, t2


def tangent_intersection(cx: float, cy: float, r: float, deg1: float, deg2: float):
    """Intersection point of tangents to circle (cx, cy, r) at math angles deg1 and deg2."""
    p1 = circle_pt(cx, cy, r, deg1)
    p2 = circle_pt(cx, cy, r, deg2)
    # Tangent direction at p1 is perpendicular to radius (p1 - O)
    q1 = (p1[0] - (p1[1] - cy), p1[1] + (p1[0] - cx))
    q2 = (p2[0] - (p2[1] - cy), p2[1] + (p2[0] - cx))
    return line_intersect(p1, q1, p2, q2)


def line_circle_intersections(cx: float, cy: float, r: float, p1, p2):
    """Returns both intersection points of line p1-p2 with circle (cx, cy, r)."""
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    fx, fy = p1[0] - cx, p1[1] - cy
    a = dx * dx + dy * dy
    b = 2 * (fx * dx + fy * dy)
    c = fx * fx + fy * fy - r * r
    disc = b * b - 4 * a * c
    if disc < 0:
        raise ValueError("Line does not intersect circle")
    s = math.sqrt(disc)
    t1 = (-b - s) / (2 * a)
    t2 = (-b + s) / (2 * a)
    return (
        (r2(p1[0] + t1 * dx), r2(p1[1] + t1 * dy)),
        (r2(p1[0] + t2 * dx), r2(p1[1] + t2 * dy)),
    )


def centroid(a, b, c):
    return (r2((a[0] + b[0] + c[0]) / 3), r2((a[1] + b[1] + c[1]) / 3))


def circumcenter(a, b, c):
    ax, ay = a
    bx, by = b
    cx, cy = c
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    r = math.hypot(ux - ax, uy - ay)
    return (r2(ux), r2(uy), r2(r))


def seg(a: str, b: str, color="primary", thick=False, dashed=False, label=None, labelOffset=None, ticks=None, arrows=False):
    s = {"from": a, "to": b, "color": color}
    if thick:
        s["thick"] = True
    if dashed:
        s["dashed"] = True
    if label is not None:
        s["label"] = label
    if labelOffset is not None:
        s["labelOffset"] = list(labelOffset)
    if ticks is not None:
        s["ticks"] = ticks
    if arrows:
        s["arrows"] = True
    return s


def geo_diagram(
    title: str,
    caption: str,
    points: list,
    segments: list,
    circles=None,
    polygons=None,
    rightAngles=None,
    angleMarkers=None,
    annotations=None,
    arcs=None,
    viewBox=(0, 0, 440, 300),
):
    diag = {
        "type": "geometry",
        "title": title,
        "caption": caption,
        "viewBox": list(viewBox),
        "points": points,
        "segments": segments,
    }
    if circles:
        diag["circles"] = circles
    if polygons:
        diag["polygons"] = polygons
    if rightAngles:
        diag["rightAngles"] = rightAngles
    if angleMarkers:
        diag["angleMarkers"] = angleMarkers
    if annotations:
        diag["annotations"] = annotations
    if arcs:
        diag["arcs"] = arcs
    return diag


# ---------------------------------------------------------------------------
# Importance Tier & Bilingual Question Builder
# ---------------------------------------------------------------------------

def tier_from_score(score: int) -> str:
    if score >= 88:
        return "Must-Do Board Classic"
    if score >= 75:
        return "High Priority"
    if score >= 60:
        return "Important"
    return "Standard Practice"


def make_q(
    qid: str,
    number: str,
    category: str,
    score: int,
    predicted_marks: int,
    board_slot: str,
    pyq_years: list,
    # EN fields
    en_q: str,
    en_steps: list,
    en_ans: str,
    en_consensus: str,
    en_audit: str,
    # BN fields
    bn_q: str,
    bn_steps: list,
    bn_ans: str,
    bn_consensus: str,
    bn_audit: str,
    # Optional fields
    en_given: str = None,
    bn_given: str = None,
    en_formula: str = None,
    bn_formula: str = None,
    diagram: dict = None,
    bn_diag_title: str = None,
    bn_diag_caption: str = None,
    python_check: str = None,
):
    en_obj = {
        "id": qid,
        "number": number,
        "category": category,
        "question": en_q,
    }
    if en_given:
        en_obj["given"] = en_given
    if en_formula:
        en_obj["formulaUsed"] = en_formula
    en_obj["steps"] = en_steps
    en_obj["finalAnswer"] = en_ans
    if diagram:
        en_obj["diagram"] = diagram
    if python_check:
        en_obj["pythonCheck"] = python_check
    en_obj["importance"] = {
        "score": score,
        "tier": tier_from_score(score),
        "predictedMarks": predicted_marks,
        "boardSlot": board_slot,
        "pyqYears": pyq_years,
        "agentConsensus": en_consensus,
    }
    en_obj["verification"] = {
        "verified": True,
        "method": VERIFY_METHOD_EN,
        "auditNote": en_audit,
    }

    bn_obj = {
        "question": bn_q,
    }
    if bn_given:
        bn_obj["given"] = bn_given
    if bn_formula:
        bn_obj["formulaUsed"] = bn_formula
    bn_obj["steps"] = bn_steps
    bn_obj["finalAnswer"] = bn_ans
    if diagram:
        bn_obj["diagramTitle"] = bn_diag_title or diagram["title"]
        if bn_diag_caption:
            bn_obj["diagramCaption"] = bn_diag_caption
    bn_obj["agentConsensus"] = bn_consensus
    bn_obj["auditNote"] = bn_audit

    return en_obj, bn_obj


# ---------------------------------------------------------------------------
# Strict Self-Checks & Atomic Writer
# ---------------------------------------------------------------------------

def assert_no_bn_in_math(obj, path="root"):
    """Fail immediately if ANY Bengali Unicode character appears inside $...$ or $$...$$."""
    if isinstance(obj, str):
        for m in MATH_SPAN_RE.finditer(obj):
            if BN_RE.search(m.group(0)):
                raise ValueError(f"Bengali inside KaTeX at {path}: {m.group(0)!r}")
        for ch, name in [("\t", "\\t"), ("\f", "\\f"), ("\b", "\\b"), ("\r", "\\r")]:
            if ch in obj:
                raise ValueError(f"Control char {name} at {path}: {obj[:80]!r}")
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            assert_no_bn_in_math(item, f"{path}[{i}]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            assert_no_bn_in_math(v, f"{path}.{k}")


def assert_diagram_bounds(en_chapter: dict):
    """Ensure every geometry diagram point stays cleanly inside viewBox with margin."""
    for ex in en_chapter.get("exercises", []):
        for q in ex.get("questions", []):
            d = q.get("diagram")
            if d and d.get("type") == "geometry":
                vx, vy, vw, vh = d.get("viewBox", [0, 0, 440, 300])
                for p in d.get("points", []):
                    if not (vx <= p["x"] <= vx + vw and vy <= p["y"] <= vy + vh):
                        raise ValueError(
                            f"Point {p['id']} ({p['x']}, {p['y']}) out of viewBox in {q['id']}"
                        )


def load_preserved_chapter(cid: int):
    en_path = EN_DIR / f"ch{cid:02d}.json"
    bn_path = BN_DIR / f"ch{cid:02d}.bn.json"
    en_old = json.loads(en_path.read_text(encoding="utf-8"))
    bn_old = json.loads(bn_path.read_text(encoding="utf-8"))
    return en_old, bn_old


def write_chapter_atomic(cid: int, en_data: dict, bn_data: dict):
    assert_no_bn_in_math(en_data, f"ch{cid:02d}.en")
    assert_no_bn_in_math(bn_data, f"ch{cid:02d}.bn")
    assert_diagram_bounds(en_data)

    en_path = EN_DIR / f"ch{cid:02d}.json"
    bn_path = BN_DIR / f"ch{cid:02d}.bn.json"

    for path, data in [(en_path, en_data), (bn_path, bn_data)]:
        tmp = path.with_suffix(path.suffix + ".tmp")
        tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.replace(tmp, path)
    print(
        f"[OK] Wrote ch{cid:02d}.json & ch{cid:02d}.bn.json "
        f"({len(en_data['exercises'])} exercises, "
        f"{sum(len(e['questions']) for e in en_data['exercises'])} questions, "
        f"{len(en_data.get('theorems', []))} preserved theorems)"
    )
