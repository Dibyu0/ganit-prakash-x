"""
Master Builder for WBBSE Ganit Prakash Class 10 — Chapters 3 & 7 (100% Complete Textbook Coverage).
Preserves ALL existing official Theorems (32, 33, 34, 35, 37), keyFormulas, diagrams, and chapter metadata,
and replaces exercises/questions with 100% verbatim Kose Dekhi 3.1, 3.2, 7.1, 7.2, 7.3 coverage in lockstep
EN (`src/data/chapters/ch03.json`, `ch07.json`) + BN (`src/data/bn/ch03.bn.json`, `ch07.bn.json`).
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from geo_helpers_3_7 import assert_no_bn_in_math
from data_ch03_full import build_ch03_exercises
from data_ch07_ex71 import build_ex71
from data_ch07_ex72 import build_ex72
from data_ch07_ex73 import build_ex73

ROOT = HERE.parent.parent
EN_DIR = ROOT / "src" / "data" / "chapters"
BN_DIR = ROOT / "src" / "data" / "bn"


def walk_check_bn_math(obj, ctx: str):
    if isinstance(obj, str):
        assert_no_bn_in_math(obj, ctx)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            walk_check_bn_math(v, f"{ctx}[{i}]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            walk_check_bn_math(v, f"{ctx}.{k}")


def check_viewbox_bounds(ch_data: dict):
    for ex in ch_data["exercises"]:
        for q in ex["questions"]:
            diag = q.get("diagram")
            if not diag or diag.get("type") != "geometry":
                continue
            vx, vy, vw, vh = diag.get("viewBox", [0, 0, 440, 300])
            for p in diag.get("points", []):
                if not (vx - 4 <= p["x"] <= vx + vw + 4 and vy - 4 <= p["y"] <= vy + vh + 4):
                    raise ValueError(f"[Bounds] {q['id']} point {p['id']} ({p['x']},{p['y']}) outside viewBox")
            for c in diag.get("circles", []):
                if (c["cx"] - c["r"] < vx - 10 or c["cx"] + c["r"] > vx + vw + 10 or
                        c["cy"] - c["r"] < vy - 10 or c["cy"] + c["r"] > vy + vh + 10):
                    raise ValueError(f"[Bounds] {q['id']} circle ({c['cx']},{c['cy']},r={c['r']}) clipped by viewBox")


def build_chapter_03():
    en_path = EN_DIR / "ch03.json"
    bn_path = BN_DIR / "ch03.bn.json"

    en_existing = json.loads(en_path.read_text(encoding="utf-8"))
    bn_existing = json.loads(bn_path.read_text(encoding="utf-8"))

    en_exercises, bn_exercises, bn_questions = build_ch03_exercises()

    en_out = {
        "id": en_existing["id"],
        "slug": en_existing["slug"],
        "title": en_existing["title"],
        "bengaliTitle": en_existing["bengaliTitle"],
        "branch": en_existing["branch"],
        "madhyamikWeightage": en_existing["madhyamikWeightage"],
        "overview": en_existing["overview"],
        "keyFormulas": en_existing["keyFormulas"],
        "theorems": en_existing["theorems"],
        "exercises": en_exercises,
    }
    bn_out = {
        "chapterId": bn_existing["chapterId"],
        "overview": bn_existing["overview"],
        "madhyamikWeightage": bn_existing.get("madhyamikWeightage", "৫–৭ নম্বর"),
        "keyFormulas": bn_existing["keyFormulas"],
        "theorems": bn_existing["theorems"],
        "exercises": bn_exercises,
        "questions": bn_questions,
    }

    check_viewbox_bounds(en_out)
    walk_check_bn_math(bn_out, "ch03.bn.json")

    en_path.write_text(json.dumps(en_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    bn_path.write_text(json.dumps(bn_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    qs = [q for ex in en_exercises for q in ex["questions"]]
    must_do = sum(1 for q in qs if q["importance"]["tier"] == "Must-Do Board Classic")
    print(f"[ch03] Built {len(qs)} question cards ({must_do} Must-Do = {100*must_do/len(qs):.1f}%), preserved {len(en_out['theorems'])} theorems.")


def build_chapter_07():
    en_path = EN_DIR / "ch07.json"
    bn_path = BN_DIR / "ch07.bn.json"

    en_existing = json.loads(en_path.read_text(encoding="utf-8"))
    bn_existing = json.loads(bn_path.read_text(encoding="utf-8"))

    en71, bn71 = build_ex71()
    en72, bn72 = build_ex72()
    en73, bn73 = build_ex73()

    en_exercises = [
        {
            "id": "7.1",
            "title": "Kose Dekhi 7.1",
            "bengaliTitle": "কষে দেখি ৭.১",
            "topic": "Central Angle & Inscribed Angle Relations (Theorem 34)",
            "questions": en71,
        },
        {
            "id": "7.2",
            "title": "Kose Dekhi 7.2",
            "bengaliTitle": "কষে দেখি ৭.২",
            "topic": "Angles in the Same Segment & Concyclicity (Theorems 35 & 36)",
            "questions": en72,
        },
        {
            "id": "7.3",
            "title": "Kose Dekhi 7.3",
            "bengaliTitle": "কষে দেখি ৭.৩",
            "topic": "Angle in a Semicircle, Riders & Madhyamik Objectives (Theorem 37)",
            "questions": en73,
        },
    ]
    bn_exercises = {
        "7.1": {
            "title": "কষে দেখি ৭.১",
            "topic": "কেন্দ্রস্থ কোণ ও বৃত্তস্থ কোণের সম্পর্ক (উপপাদ্য ৩৪)",
        },
        "7.2": {
            "title": "কষে দেখি ৭.২",
            "topic": "একই বৃত্তাংশস্থ কোণ ও সমবৃত্তস্থতার প্রয়োগ (উপপাদ্য ৩৫ ও ৩৬)",
        },
        "7.3": {
            "title": "কষে দেখি ৭.৩",
            "topic": "অর্ধবৃত্তস্থ কোণ, প্রয়োগমূলক প্রমাণ ও মাধ্যমিক বস্তুনিষ্ঠ প্রশ্ন (উপপাদ্য ৩৭)",
        },
    }
    bn_questions = {}
    bn_questions.update(bn71)
    bn_questions.update(bn72)
    bn_questions.update(bn73)

    en_out = {
        "id": en_existing["id"],
        "slug": en_existing["slug"],
        "title": en_existing["title"],
        "bengaliTitle": en_existing["bengaliTitle"],
        "branch": en_existing["branch"],
        "madhyamikWeightage": en_existing["madhyamikWeightage"],
        "overview": en_existing["overview"],
        "keyFormulas": en_existing["keyFormulas"],
        "theorems": en_existing["theorems"],
        "exercises": en_exercises,
    }
    bn_out = {
        "chapterId": bn_existing["chapterId"],
        "overview": bn_existing["overview"],
        "madhyamikWeightage": bn_existing.get("madhyamikWeightage", "৬–৮ নম্বর"),
        "keyFormulas": bn_existing["keyFormulas"],
        "theorems": bn_existing["theorems"],
        "exercises": bn_exercises,
        "questions": bn_questions,
    }

    check_viewbox_bounds(en_out)
    walk_check_bn_math(bn_out, "ch07.bn.json")

    en_path.write_text(json.dumps(en_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    bn_path.write_text(json.dumps(bn_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    qs = [q for ex in en_exercises for q in ex["questions"]]
    must_do = sum(1 for q in qs if q["importance"]["tier"] == "Must-Do Board Classic")
    print(f"[ch07] Built {len(qs)} question cards ({must_do} Must-Do = {100*must_do/len(qs):.1f}%), preserved {len(en_out['theorems'])} theorems.")


if __name__ == "__main__":
    build_chapter_03()
    build_chapter_07()
    print("SUCCESS: ch03.json, ch03.bn.json, ch07.json, ch07.bn.json generated cleanly!")
