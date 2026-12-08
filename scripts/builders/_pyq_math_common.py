# -*- coding: utf-8 -*-
"""
Shared WBBSE Madhyamik Mathematics (গণিত) PYQ schema helpers and exact diagram builders.
Used by scripts/builders/build_pyq_math_recent.py and per-year modules (2023-2026).
"""
from __future__ import annotations

import math
import re
from typing import Any

# Official WBBSE Class X Ganit Prakash Chapter Topics (Ch 1 to Ch 26)
TOPICS: dict[int, tuple[str, str]] = {
    1: ("একচলবিশিষ্ট দ্বিঘাত সমীকরণ", "Quadratic Equations with One Variable"),
    2: ("সরল সুদকষা", "Simple Interest"),
    3: ("বৃত্ত সম্পর্কিত উপপাদ্য", "Theorems Related to Circle"),
    4: ("আয়তঘন", "Rectangular Parallelepiped or Cuboid"),
    5: ("অনুপাত ও সমানুপাত", "Ratio and Proportion"),
    6: ("চক্রবৃদ্ধি সুদ ও সমহার বৃদ্ধি বা হ্রাস", "Compound Interest & Uniform Rate of Increase/Decrease"),
    7: ("বৃত্তস্থ কোণ সম্পর্কিত উপপাদ্য", "Theorems Related to Angles in a Circle"),
    8: ("লম্ব বৃত্তাকার চোঙ", "Right Circular Cylinder"),
    9: ("দ্বিঘাত করণী", "Quadratic Surds"),
    10: ("বৃত্তস্থ চতুর্ভুজ সংক্রান্ত উপপাদ্য", "Theorems Related to Cyclic Quadrilateral"),
    11: ("সম্পাদ্য: ত্রিভুজের পরিবৃত্ত ও অন্তর্বৃত্ত অঙ্কন", "Construction: Circumcircle and Incircle of a Triangle"),
    12: ("গোলক", "Sphere"),
    13: ("ভেদ", "Variation"),
    14: ("অংশীদারি কারবার", "Partnership Business"),
    15: ("বৃত্তের স্পর্শক সংক্রান্ত উপপাদ্য", "Theorems Related to Tangent to a Circle"),
    16: ("লম্ব বৃত্তাকার শঙ্কু", "Right Circular Cone"),
    17: ("সম্পাদ্য: বৃত্তের স্পর্শক অঙ্কন", "Construction: Tangent to a Circle"),
    18: ("সদৃশতা", "Similarity"),
    19: ("বিভিন্ন ঘনবস্তু সংক্রান্ত বাস্তব সমস্যা", "Problems Related to Different Solid Objects"),
    20: ("ত্রিকোণমিতি: কোণ পরিমাপের ধারণা", "Trigonometry: Concept of Measurement of Angle"),
    21: ("সম্পাদ্য: মধ্যসমানুপাতী নির্ণয়", "Construction: Determination of Mean Proportional"),
    22: ("পিথাগোরাসের উপপাদ্য", "Pythagoras Theorem"),
    23: ("ত্রিকোণমিতিক অনুপাত এবং ত্রিকোণমিতিক অভেদাবলি", "Trigonometric Ratios and Identities"),
    24: ("পূরক কোণের ত্রিকোণমিতিক অনুপাত", "Trigonometric Ratios of Complementary Angles"),
    25: ("ত্রিকোণমিতিক অনুপাতের প্রয়োগ: উচ্চতা ও দূরত্ব", "Application of Trigonometric Ratios: Heights & Distances"),
    26: ("রাশিবিজ্ঞান: গড়, মধ্যমা, ওজাইভ, সংখ্যাগুরু মান", "Statistics: Mean, Median, Ogive, Mode"),
}

GROUP_TITLES: dict[str, tuple[str, str]] = {
    "A": (
        "বিভাগ 'ক' — বহুবিকল্পীয়, শূন্যস্থান পূরণ ও সত্য-মিথ্যা (প্রশ্ন ১–৩)",
        "Section A — MCQ, Fill in the Blanks & True/False (Q1–Q3)",
    ),
    "B": (
        "বিভাগ 'খ' — সংক্ষিপ্ত উত্তরভিত্তিক প্রশ্ন (প্রশ্ন ৪)",
        "Section B — Very Short Answer Questions (Q4)",
    ),
    "C": (
        "বিভাগ 'গ' — পাটিগণিত ও বীজগণিত (প্রশ্ন ৫–৮)",
        "Section C — Arithmetic & Algebra (Q5–Q8)",
    ),
    "D": (
        "বিভাগ 'ঘ' — জ্যামিতি: উপপাদ্য, প্রয়োগ ও সম্পাদ্য (প্রশ্ন ৯–১১)",
        "Section D — Geometry: Theorems, Riders & Constructions (Q9–Q11)",
    ),
    "E": (
        "বিভাগ 'ঙ' — ত্রিকোণমিতি, পরিমিতি ও রাশিবিজ্ঞান (প্রশ্ন ১২–১৫)",
        "Section E — Trigonometry, Mensuration & Statistics (Q12–Q15)",
    ),
}

BN_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")


def to_bn(val: int | str) -> str:
    return str(val).translate(BN_DIGITS)


def make_math_sections() -> list[dict[str, str]]:
    return [
        {
            "id": "A",
            "titleBn": GROUP_TITLES["A"][0],
            "titleEn": GROUP_TITLES["A"][1],
            "instructionBn": "প্রশ্ন ১ (৬টি MCQ), প্রশ্ন ২ (৬টির মধ্যে ৫টি শূন্যস্থান পূরণ) ও প্রশ্ন ৩ (৬টির মধ্যে ৫টি সত্য/মিথ্যা) — এখানে সবকটি ১৮টি প্রশ্নের সম্পূর্ণ সমাধান দেওয়া হলো।",
            "instructionEn": "Q1 (6 MCQs), Q2 (any 5 of 6 Fill in the Blanks), and Q3 (any 5 of 6 True/False) — all 18 sub-questions are completely solved here.",
            "marksInfoBn": "১×৬ + ১×৫ + ১×৫ = ১৬",
            "marksInfoEn": "1×6 + 1×5 + 1×5 = 16",
        },
        {
            "id": "B",
            "titleBn": GROUP_TITLES["B"][0],
            "titleEn": GROUP_TITLES["B"][1],
            "instructionBn": "প্রদত্ত ১২টি প্রশ্নের মধ্যে যে-কোনো ১০টি প্রশ্নের উত্তর দাও (এখানে সবকটি ১২টি প্রশ্নের বিস্তারিত সমাধান দেওয়া হলো)।",
            "instructionEn": "Answer any 10 out of the 12 questions (all 12 questions are solved in full detail here).",
            "marksInfoBn": "২ × ১০ = ২০",
            "marksInfoEn": "2 × 10 = 20",
        },
        {
            "id": "C",
            "titleBn": GROUP_TITLES["C"][0],
            "titleEn": GROUP_TITLES["C"][1],
            "instructionBn": "প্রশ্ন ৫ (পাটিগণিত ৫ নম্বর), প্রশ্ন ৬ (দ্বিঘাত সমীকরণ ৩ নম্বর), প্রশ্ন ৭ (করণী/ভেদ ৩ নম্বর) ও প্রশ্ন ৮ (অনুপাত ও সমানুপাত ৩ নম্বর) থেকে প্রতিটি দাগের একটি করে উত্তর দাও (উভয় বিকল্প সমাধানসহ প্রদত্ত)।",
            "instructionEn": "Answer any one alternative from each of Q5 (Arithmetic 5M), Q6 (Quadratic 3M), Q7 (Surds/Variation 3M), and Q8 (Ratio & Proportion 3M) — both alternatives are fully solved here.",
            "marksInfoBn": "৫ + ৩ + ৩ + ৩ = ১৪",
            "marksInfoEn": "5 + 3 + 3 + 3 = 14",
        },
        {
            "id": "D",
            "titleBn": GROUP_TITLES["D"][0],
            "titleEn": GROUP_TITLES["D"][1],
            "instructionBn": "প্রশ্ন ৯ (উপপাদ্য প্রমাণ ৫ নম্বর), প্রশ্ন ১০ (জ্যামিতিক প্রয়োগ ৩ নম্বর) ও প্রশ্ন ১১ (সম্পাদ্য অঙ্কন ৫ নম্বর) থেকে প্রতিটি দাগের একটি করে উত্তর দাও (উভয় বিকল্প চিত্রসহ সমাধান প্রদত্ত)।",
            "instructionEn": "Answer any one alternative from each of Q9 (Theorem Proof 5M), Q10 (Rider/Application 3M), and Q11 (Geometric Construction 5M) — both alternatives are solved with diagrams here.",
            "marksInfoBn": "৫ + ৩ + ৫ = ১৩",
            "marksInfoEn": "5 + 3 + 5 = 13",
        },
        {
            "id": "E",
            "titleBn": GROUP_TITLES["E"][0],
            "titleEn": GROUP_TITLES["E"][1],
            "instructionBn": "প্রশ্ন ১২ (ত্রিকোণমিতি ৩×২=৬), প্রশ্ন ১৩ (উচ্চতা ও দূরত্ব ৫×১=৫), প্রশ্ন ১৪ (পরিমিতি ৪×২=৮) ও প্রশ্ন ১৫ (রাশিবিজ্ঞান ৪×২=৮) — সকল বিকল্প প্রশ্নসহ সম্পূর্ণ সমাধান প্রদত্ত।",
            "instructionEn": "Q12 (Trigonometry 3×2=6), Q13 (Heights & Distances 5×1=5), Q14 (Mensuration 4×2=8), and Q15 (Statistics 4×2=8) — all alternatives are completely solved here.",
            "marksInfoBn": "৬ + ৫ + ৮ + ৮ = ২৭",
            "marksInfoEn": "6 + 5 + 8 + 8 = 27",
        },
    ]


def tier_for(score: int) -> str:
    if score >= 90:
        return "Must-Do Board Classic"
    if score >= 82:
        return "High Priority"
    if score >= 74:
        return "Important"
    return "Standard Practice"


def make_id(year: int, qno: str) -> str:
    slug = re.sub(r"[^a-z0-9.]+", "-", qno.lower()).strip("-")
    return f"pyq-math-{year}-q{slug}"


def make_q(
    year: int,
    qno: str,
    group: str,
    marks: int,
    qtype: str,
    ch: int,
    q_bn: str,
    q_en: str,
    ans_bn: str,
    ans_en: str,
    steps_bn: list[str],
    steps_en: list[str],
    score: int,
    *,
    repeated: list[int] | None = None,
    tip_bn: str | None = None,
    tip_en: str | None = None,
    options_bn: list[str] | None = None,
    options_en: list[str] | None = None,
    correct_idx: int | None = None,
    table_data: dict[str, Any] | None = None,
    diagram: dict[str, Any] | None = None,
) -> dict[str, Any]:
    topic_bn, topic_en = TOPICS[ch]
    g_bn, g_en = GROUP_TITLES[group]
    q: dict[str, Any] = {
        "id": make_id(year, qno),
        "qNo": qno,
        "group": group,
        "groupTitleBn": g_bn,
        "groupTitleEn": g_en,
        "marks": marks,
        "type": qtype,
        "topicBn": topic_bn,
        "topicEn": topic_en,
        "questionBn": q_bn,
        "questionEn": q_en,
        "answerBn": ans_bn,
        "answerEn": ans_en,
        "stepsBn": steps_bn,
        "stepsEn": steps_en,
        "importanceScore": score,
        "importanceTier": tier_for(score),
    }
    if repeated:
        q["repeatedYears"] = repeated
    if tip_bn:
        q["examinerTipBn"] = tip_bn
    if tip_en:
        q["examinerTipEn"] = tip_en
    if qtype == "mcq":
        assert options_bn is not None and len(options_bn) == 4, f"Need 4 optionsBn for {qno}"
        assert options_en is not None and len(options_en) == 4, f"Need 4 optionsEn for {qno}"
        assert correct_idx is not None and 0 <= correct_idx <= 3, f"Bad correct_idx for {qno}"
        q["optionsBn"] = options_bn
        q["optionsEn"] = options_en
        q["correctOptionIndex"] = correct_idx
    if table_data is not None:
        q["tableData"] = table_data
    if diagram is not None:
        q["diagram"] = diagram
    return q


def make_paper(year: int, questions: list[dict[str, Any]]) -> dict[str, Any]:
    yr_bn = to_bn(year)
    return {
        "subjectId": "math",
        "year": year,
        "titleBn": f"মাধ্যমিক {yr_bn} — গণিত প্রশ্নপত্র ও সম্পূর্ণ সমাধান",
        "titleEn": f"Madhyamik {year} — Mathematics Question Paper & Complete Solutions",
        "fullMarks": 90,
        "durationBn": "৩ ঘণ্টা ১৫ মিনিট",
        "durationEn": "3 Hours 15 Minutes",
        "boardNoteBn": "পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদ (WBBSE) পরিচালিত প্রকৃত বোর্ড প্রশ্নপত্রের সম্পূর্ণ, ধাপ-ভিত্তিক ও যাচাইকৃত সমাধান (সকল বিকল্প প্রশ্নসহ)।",
        "boardNoteEn": "Complete, step-by-step verified solutions to the official WBBSE Madhyamik board question paper (including all alternative questions).",
        "sections": make_math_sections(),
        "questions": questions,
    }


# =============================================================================
# EXACT GEOMETRY & TECHNICAL DIAGRAM BUILDERS (NO BENGALI / NO $ IN SVG LABELS)
# =============================================================================

def _circle_pt(cx: float, cy: float, r: float, deg: float) -> tuple[float, float]:
    """Standard mathematical angle (0=+x, 90=up=-y in SVG)."""
    rad = math.radians(deg)
    return round(cx + r * math.cos(rad), 1), round(cy - r * math.sin(rad), 1)


def diag_cyclic_quad_theorem() -> dict[str, Any]:
    """Theorem 38: Opposite angles of a cyclic quadrilateral are supplementary."""
    cx, cy, r = 220, 150, 105
    ax, ay = _circle_pt(cx, cy, r, 118)
    bx, by = _circle_pt(cx, cy, r, 212)
    cxp, cyp = _circle_pt(cx, cy, r, 326)
    dx, dy = _circle_pt(cx, cy, r, 38)
    return {
        "type": "geometry",
        "title": "Theorem 38: Opposite Angles of a Cyclic Quadrilateral",
        "caption": "∠ABC + ∠ADC = 180° and ∠BAD + ∠BCD = 180° (Centre O, radii OA & OC joined)",
        "viewBox": [0, 0, 440, 300],
        "circles": [{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        "polygons": [{"points": ["A", "B", "C", "D"], "fill": "rgba(15,92,110,0.08)", "stroke": "primary"}],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": -12, "dy": -8, "style": "center"},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": -10, "dy": -12},
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": -14, "dy": 8},
            {"id": "C", "x": cxp, "y": cyp, "label": "C", "dx": 14, "dy": 10},
            {"id": "D", "x": dx, "y": dy, "label": "D", "dx": 14, "dy": -10},
        ],
        "segments": [
            {"from": "A", "to": "B", "thick": True},
            {"from": "B", "to": "C", "thick": True},
            {"from": "C", "to": "D", "thick": True},
            {"from": "D", "to": "A", "thick": True},
            {"from": "O", "to": "A", "color": "vermilion", "dashed": True},
            {"from": "O", "to": "C", "color": "vermilion", "dashed": True},
        ],
        "angleMarkers": [
            {"vertex": "B", "p1": "A", "p2": "C", "radius": 22, "label": "∠B", "color": "teal"},
            {"vertex": "D", "p1": "C", "p2": "A", "radius": 22, "label": "∠D", "color": "vermilion"},
            {"vertex": "O", "p1": "A", "p2": "C", "radius": 24, "color": "gold"},
        ],
        "annotations": [
            {"x": 360, "y": 265, "text": "∠B + ∠D = 180°", "color": "vermilion"},
        ],
    }


def diag_tangent_perp_radius() -> dict[str, Any]:
    """Theorem 40: Tangent at any point of a circle is perpendicular to the radius through the point of contact."""
    cx, cy, r = 220, 128, 92
    px, py = cx, cy + r
    return {
        "type": "geometry",
        "title": "Theorem 40: Tangent Perpendicular to Radius at Point of Contact",
        "caption": "OP ⊥ AB at P; for any Q ≠ P on AB, OQ > OR = OP",
        "viewBox": [0, 0, 440, 285],
        "circles": [{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": -14, "dy": -6, "style": "center"},
            {"id": "P", "x": px, "y": py, "label": "P", "dx": 0, "dy": 18},
            {"id": "A", "x": 62, "y": py, "label": "A", "dx": -12, "dy": 4},
            {"id": "B", "x": 388, "y": py, "label": "B", "dx": 12, "dy": 4},
            {"id": "Q", "x": 330, "y": py, "label": "Q", "dx": 4, "dy": 18},
            {"id": "R", "x": round(cx + r * 110 / math.hypot(110, r), 1), "y": round(cy + r * r / math.hypot(110, r), 1), "label": "R", "dx": 14, "dy": -4},
        ],
        "segments": [
            {"from": "A", "to": "B", "color": "vermilion", "thick": True, "label": "Tangent AB", "labelOffset": [-80, 18]},
            {"from": "O", "to": "P", "color": "teal", "thick": True, "label": "r", "labelOffset": [-14, 0]},
            {"from": "O", "to": "Q", "color": "gold", "dashed": True},
        ],
        "rightAngles": [{"vertex": "P", "p1": "O", "p2": "B", "size": 14}],
        "annotations": [
            {"x": 345, "y": 80, "text": "OQ > OR = OP", "color": "gold"},
            {"x": 345, "y": 100, "text": "⇒ OP ⊥ AB", "color": "vermilion"},
        ],
    }


def diag_same_segment_angles() -> dict[str, Any]:
    """Theorem 35: Angles in the same segment of a circle are equal."""
    cx, cy, r = 220, 152, 104
    ax, ay = _circle_pt(cx, cy, r, 225)
    bx, by = _circle_pt(cx, cy, r, 315)
    cxp, cyp = _circle_pt(cx, cy, r, 118)
    dx, dy = _circle_pt(cx, cy, r, 55)
    return {
        "type": "geometry",
        "title": "Theorem 35: Angles in the Same Segment Are Equal",
        "caption": "∠ACB = ∠ADB = (1/2) ∠AOB on the same arc APB",
        "viewBox": [0, 0, 440, 300],
        "circles": [{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": 0, "dy": -14, "style": "center"},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": -14, "dy": 10},
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": 14, "dy": 10},
            {"id": "C", "x": cxp, "y": cyp, "label": "C", "dx": -10, "dy": -13},
            {"id": "D", "x": dx, "y": dy, "label": "D", "dx": 12, "dy": -11},
        ],
        "segments": [
            {"from": "A", "to": "C", "color": "teal", "thick": True},
            {"from": "B", "to": "C", "color": "teal", "thick": True},
            {"from": "A", "to": "D", "color": "gold", "thick": True},
            {"from": "B", "to": "D", "color": "gold", "thick": True},
            {"from": "O", "to": "A", "color": "vermilion", "dashed": True},
            {"from": "O", "to": "B", "color": "vermilion", "dashed": True},
        ],
        "angleMarkers": [
            {"vertex": "C", "p1": "A", "p2": "B", "radius": 24, "label": "θ", "color": "teal"},
            {"vertex": "D", "p1": "A", "p2": "B", "radius": 24, "label": "θ", "color": "gold"},
            {"vertex": "O", "p1": "A", "p2": "B", "radius": 24, "label": "2θ", "color": "vermilion"},
        ],
        "annotations": [
            {"x": 220, "y": 274, "text": "Arc APB: ∠ACB = ∠ADB = (1/2)∠AOB", "color": "primary"},
        ],
    }


def diag_two_tangents_external() -> dict[str, Any]:
    """Theorem 41: Two tangents drawn from an external point are equal and subtend equal angles at the centre."""
    cx, cy, r = 150, 150, 82
    px, py = 375, 150
    d = px - cx  # 225
    ang = math.degrees(math.acos(r / d))  # ~68.6 deg
    ax, ay = _circle_pt(cx, cy, r, ang)
    bx, by = _circle_pt(cx, cy, r, -ang)
    return {
        "type": "geometry",
        "title": "Theorem 41: Two Tangents from an External Point",
        "caption": "ΔOAP ≅ ΔOBP (RHS) ⇒ PA = PB and ∠POA = ∠POB",
        "viewBox": [0, 0, 440, 300],
        "circles": [{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": -14, "dy": 0, "style": "center"},
            {"id": "P", "x": px, "y": py, "label": "P", "dx": 14, "dy": 0},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": 4, "dy": -14},
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": 4, "dy": 16},
        ],
        "segments": [
            {"from": "P", "to": "A", "color": "vermilion", "thick": True, "ticks": 2},
            {"from": "P", "to": "B", "color": "vermilion", "thick": True, "ticks": 2},
            {"from": "O", "to": "A", "color": "teal", "ticks": 1},
            {"from": "O", "to": "B", "color": "teal", "ticks": 1},
            {"from": "O", "to": "P", "color": "gold", "dashed": True},
        ],
        "rightAngles": [
            {"vertex": "A", "p1": "O", "p2": "P", "size": 12},
            {"vertex": "B", "p1": "O", "p2": "P", "size": 12},
        ],
        "angleMarkers": [
            {"vertex": "O", "p1": "P", "p2": "A", "radius": 24, "color": "gold"},
            {"vertex": "O", "p1": "B", "p2": "P", "radius": 24, "color": "gold"},
        ],
        "annotations": [
            {"x": 310, "y": 266, "text": "PA = PB & ∠POA = ∠POB", "color": "vermilion"},
        ],
    }


def diag_pythagoras_theorem() -> dict[str, Any]:
    """Theorem 49: Pythagoras Theorem with altitude AD on hypotenuse BC."""
    # Right angle at A: B=(70, 235), C=(370, 235), BC=300; let BD=108, DC=192, AD=144
    bx, by = 70, 235
    cx, cy = 370, 235
    dx, dy = 178, 235
    ax, ay = 178, 91
    return {
        "type": "geometry",
        "title": "Theorem 49: Pythagoras Theorem (AB² + AC² = BC²)",
        "caption": "AD ⊥ BC splits right ΔABC into similar triangles ΔABD ~ ΔCBA and ΔCAD ~ ΔCBA",
        "viewBox": [0, 0, 440, 290],
        "polygons": [{"points": ["A", "B", "C"], "fill": "rgba(15,92,110,0.08)", "stroke": "primary"}],
        "points": [
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": 0, "dy": -14},
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": -14, "dy": 8},
            {"id": "C", "x": cx, "y": cy, "label": "C", "dx": 14, "dy": 8},
            {"id": "D", "x": dx, "y": dy, "label": "D", "dx": 0, "dy": 18},
        ],
        "segments": [
            {"from": "A", "to": "B", "thick": True, "color": "teal"},
            {"from": "A", "to": "C", "thick": True, "color": "teal"},
            {"from": "B", "to": "C", "thick": True, "color": "primary"},
            {"from": "A", "to": "D", "color": "vermilion", "dashed": True, "label": "AD ⊥ BC", "labelOffset": [32, 0]},
        ],
        "rightAngles": [
            {"vertex": "A", "p1": "B", "p2": "C", "size": 14},
            {"vertex": "D", "p1": "A", "p2": "C", "size": 12},
        ],
        "annotations": [
            {"x": 220, "y": 272, "text": "AB² + AC² = BC·BD + BC·DC = BC²", "color": "vermilion"},
        ],
    }


def diag_central_angle_theorem() -> dict[str, Any]:
    """Theorem 34: Angle subtended by an arc at the centre is double the angle at the circumference."""
    cx, cy, r = 220, 152, 102
    ax, ay = _circle_pt(cx, cy, r, 218)
    bx, by = _circle_pt(cx, cy, r, 322)
    cxp, cyp = _circle_pt(cx, cy, r, 108)
    # Extend CO past O to D on circle (angle 288)
    dx, dy = _circle_pt(cx, cy, r, 288)
    return {
        "type": "geometry",
        "title": "Theorem 34: Central Angle = 2 × Inscribed Angle",
        "caption": "Join CO and extend to D: ∠AOB = ∠AOD + ∠BOD = 2(∠ACO + ∠BCO) = 2∠ACB",
        "viewBox": [0, 0, 440, 300],
        "circles": [{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": 14, "dy": -4, "style": "center"},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": -14, "dy": 8},
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": 14, "dy": 8},
            {"id": "C", "x": cxp, "y": cyp, "label": "C", "dx": -8, "dy": -14},
            {"id": "D", "x": dx, "y": dy, "label": "D", "dx": 10, "dy": 14},
        ],
        "segments": [
            {"from": "A", "to": "C", "thick": True, "color": "teal"},
            {"from": "B", "to": "C", "thick": True, "color": "teal"},
            {"from": "O", "to": "A", "thick": True, "color": "vermilion", "ticks": 1},
            {"from": "O", "to": "B", "thick": True, "color": "vermilion", "ticks": 1},
            {"from": "C", "to": "O", "color": "gold", "ticks": 1},
            {"from": "O", "to": "D", "color": "gold", "dashed": True},
        ],
        "angleMarkers": [
            {"vertex": "C", "p1": "A", "p2": "B", "radius": 24, "label": "θ", "color": "teal"},
            {"vertex": "O", "p1": "A", "p2": "B", "radius": 22, "label": "2θ", "color": "vermilion"},
        ],
        "annotations": [
            {"x": 220, "y": 278, "text": "∠AOB = 2∠ACB", "color": "vermilion"},
        ],
    }


def diag_touching_circles_theorem() -> dict[str, Any]:
    """Theorem 42: Point of contact of two touching circles lies on the line joining their centres."""
    o1x, o1y, r1 = 155, 150, 82
    o2x, o2y, r2 = 297, 150, 60
    px, py = o1x + r1, 150
    return {
        "type": "geometry",
        "title": "Theorem 42: Centres and Point of Contact Are Collinear",
        "caption": "Common tangent XY at P gives ∠O₁PX = 90° and ∠O₂PX = 90° ⇒ ∠O₁PO₂ = 180°",
        "viewBox": [0, 0, 440, 300],
        "circles": [
            {"cx": o1x, "cy": o1y, "r": r1, "color": "teal"},
            {"cx": o2x, "cy": o2y, "r": r2, "color": "gold"},
        ],
        "points": [
            {"id": "A", "x": o1x, "y": o1y, "label": "A", "dx": -14, "dy": 0, "style": "center"},
            {"id": "B", "x": o2x, "y": o2y, "label": "B", "dx": 14, "dy": 0, "style": "center"},
            {"id": "P", "x": px, "y": py, "label": "P", "dx": 12, "dy": -12},
            {"id": "X", "x": px, "y": 36, "label": "X", "dx": 12, "dy": 0},
            {"id": "Y", "x": px, "y": 264, "label": "Y", "dx": 12, "dy": 0},
        ],
        "segments": [
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "X", "to": "Y", "color": "vermilion", "dashed": True, "label": "Common Tangent", "labelOffset": [62, -78]},
        ],
        "rightAngles": [
            {"vertex": "P", "p1": "A", "p2": "X", "size": 12},
            {"vertex": "P", "p1": "B", "p2": "X", "size": 12},
        ],
        "annotations": [
            {"x": 220, "y": 284, "text": "∠APX + ∠BPX = 90° + 90° = 180° ⇒ A, P, B collinear", "color": "vermilion"},
        ],
    }


def diag_incircle_right_triangle(a: float, b: float, title: str) -> dict[str, Any]:
    """Animated 5-step compass construction of the incircle of a right triangle with legs a (vertical) and b (base)."""
    c = math.hypot(a, b)
    r_val = (a + b - c) / 2.0
    # Scale to fit viewBox [0, 0, 440, 300]
    scale = min(240.0 / b, 180.0 / a)
    bx, by = 85.0, 240.0
    cx, cy = round(bx + b * scale, 1), by
    ax, ay = bx, round(by - a * scale, 1)
    r_px = round(r_val * scale, 1)
    ix, iy = round(bx + r_px, 1), round(by - r_px, 1)
    # Foot of perpendicular from I to BC
    dx, dy = ix, by
    # Bisector points extended slightly past I
    b_ext_x = round(bx + (ix - bx) * 1.45, 1)
    b_ext_y = round(by + (iy - by) * 1.45, 1)
    c_ext_x = round(cx + (ix - cx) * 1.35, 1)
    c_ext_y = round(cy + (iy - cy) * 1.35, 1)
    return {
        "type": "geometry",
        "title": title,
        "caption": f"Right ΔABC with AB = {a:g} cm, BC = {b:g} cm, hypotenuse AC = {c:.2f} cm, inradius r = {r_val:.2f} cm",
        "viewBox": [0, 0, 440, 300],
        "polygons": [{"points": ["A", "B", "C"], "fill": "rgba(15,92,110,0.06)", "step": 1}],
        "points": [
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": -14, "dy": 10, "step": 1},
            {"id": "C", "x": cx, "y": cy, "label": "C", "dx": 14, "dy": 10, "step": 1},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": -12, "dy": -12, "step": 1},
            {"id": "I", "x": ix, "y": iy, "label": "I", "dx": 12, "dy": -10, "style": "center", "step": 3},
            {"id": "D", "x": dx, "y": dy, "label": "D", "dx": 0, "dy": 16, "step": 4},
            {"id": "Bext", "x": b_ext_x, "y": b_ext_y, "style": "none", "step": 2},
            {"id": "Cext", "x": c_ext_x, "y": c_ext_y, "style": "none", "step": 3},
        ],
        "segments": [
            {"from": "B", "to": "C", "thick": True, "label": f"{b:g} cm", "labelOffset": [0, 18], "step": 1},
            {"from": "B", "to": "A", "thick": True, "label": f"{a:g} cm", "labelOffset": [-26, 0], "step": 1},
            {"from": "A", "to": "C", "thick": True, "step": 1},
            {"from": "B", "to": "Bext", "color": "gold", "dashed": True, "step": 2},
            {"from": "C", "to": "Cext", "color": "gold", "dashed": True, "step": 3},
            {"from": "I", "to": "D", "color": "vermilion", "thick": True, "label": "r", "labelOffset": [12, 0], "step": 4},
        ],
        "circles": [
            {"cx": ix, "cy": iy, "r": r_px, "color": "vermilion", "step": 5},
        ],
        "rightAngles": [
            {"vertex": "B", "p1": "A", "p2": "C", "size": 12, "step": 1},
            {"vertex": "D", "p1": "I", "p2": "C", "size": 10, "step": 4},
        ],
        "constructionSteps": [
            {"step": 1, "title": "Construct Right ΔABC", "description": rf"Draw base $BC = {b:g}$ cm, erect $\angle ABC = 90^\circ$, cut $BA = {a:g}$ cm, and join $AC$."},
            {"step": 2, "title": "Bisect ∠ABC", "description": r"With compass, draw the internal angle bisector of $\angle ABC$ (making $45^\circ$ with $BC$)."},
            {"step": 3, "title": "Bisect ∠ACB to Locate Incentre I", "description": r"Draw the internal angle bisector of $\angle ACB$; the intersection of the two bisectors gives incentre $I$."},
            {"step": 4, "title": "Drop Perpendicular ID ⊥ BC", "description": rf"From $I$, drop perpendicular $ID \perp BC$. The length $ID = r \approx {r_val:.2f}$ cm is the inradius."},
            {"step": 5, "title": "Draw the Incircle", "description": r"With centre $I$ and radius $ID$, draw the circle touching all three sides $AB$, $BC$, and $CA$ internally."},
        ],
    }


def diag_circumcircle_triangle(bc: float, ab: float, angle_b: float, title: str) -> dict[str, Any]:
    """Animated 5-step compass construction of circumcircle given BC, AB, and ∠ABC."""
    rad = math.radians(angle_b)
    A0 = (ab * math.cos(rad), ab * math.sin(rad))
    B0 = (0.0, 0.0)
    C0 = (bc, 0.0)
    # Circumcenter in Cartesian (y up)
    ax0, ay0 = A0
    bx0, by0 = B0
    cx0, cy0 = C0
    d = 2.0 * (ax0 * (by0 - cy0) + bx0 * (cy0 - ay0) + cx0 * (ay0 - by0))
    ux = ((ax0**2 + ay0**2) * (by0 - cy0) + (bx0**2 + by0**2) * (cy0 - ay0) + (cx0**2 + cy0**2) * (ay0 - by0)) / d
    uy = ((ax0**2 + ay0**2) * (cx0 - bx0) + (bx0**2 + by0**2) * (ax0 - cx0) + (cx0**2 + cy0**2) * (bx0 - ax0)) / d
    R_val = math.hypot(ux - bx0, uy - by0)
    # Map circumcircle center to (220, 152) with radius 105 px
    scale = 102.0 / R_val
    ocx, ocy = 220.0, 152.0
    def to_svg(pt: tuple[float, float]) -> tuple[float, float]:
        return round(ocx + (pt[0] - ux) * scale, 1), round(ocy - (pt[1] - uy) * scale, 1)

    A = to_svg(A0)
    B = to_svg(B0)
    C = to_svg(C0)
    O = (ocx, ocy)
    Mbc = (round((B[0] + C[0]) / 2, 1), round((B[1] + C[1]) / 2, 1))
    Mab = (round((A[0] + B[0]) / 2, 1), round((A[1] + B[1]) / 2, 1))
    # Perpendicular bisector endpoints extending through O
    def extend_line(p: tuple[float, float], q: tuple[float, float], factor: float = 1.45) -> tuple[float, float]:
        dx, dy = q[0] - p[0], q[1] - p[1]
        if math.hypot(dx, dy) < 1e-3:
            # p and q coincide (right triangle midpoint of hypotenuse)
            return (p[0], p[1] - 45)
        return (round(p[0] + dx * factor, 1), round(p[1] + dy * factor, 1))

    Pbc_top = (Mbc[0], round(Mbc[1] - 110, 1))
    Pbc_bot = (Mbc[0], round(Mbc[1] + 28, 1))
    # Normal to AB
    abx, aby = A[0] - B[0], A[1] - B[1]
    ab_len = math.hypot(abx, aby)
    nx, ny = -aby / ab_len, abx / ab_len
    Pab1 = (round(Mab[0] + nx * 80, 1), round(Mab[1] + ny * 80, 1))
    Pab2 = (round(Mab[0] - nx * 45, 1), round(Mab[1] - ny * 45, 1))

    pts = [
        {"id": "B", "x": B[0], "y": B[1], "label": "B", "dx": -14, "dy": 10, "step": 1},
        {"id": "C", "x": C[0], "y": C[1], "label": "C", "dx": 14, "dy": 10, "step": 1},
        {"id": "A", "x": A[0], "y": A[1], "label": "A", "dx": -4, "dy": -14, "step": 1},
        {"id": "O", "x": O[0], "y": O[1], "label": "O", "dx": 13, "dy": -8, "style": "center", "step": 3},
        {"id": "M1", "x": Mbc[0], "y": Mbc[1], "style": "dot", "step": 2},
        {"id": "M2", "x": Mab[0], "y": Mab[1], "style": "dot", "step": 3},
        {"id": "P1a", "x": Pbc_top[0], "y": Pbc_top[1], "style": "none", "step": 2},
        {"id": "P1b", "x": Pbc_bot[0], "y": Pbc_bot[1], "style": "none", "step": 2},
        {"id": "P2a", "x": Pab1[0], "y": Pab1[1], "style": "none", "step": 3},
        {"id": "P2b", "x": Pab2[0], "y": Pab2[1], "style": "none", "step": 3},
    ]
    segs = [
        {"from": "B", "to": "C", "thick": True, "label": f"{bc:g} cm", "labelOffset": [0, 16], "step": 1},
        {"from": "B", "to": "A", "thick": True, "label": f"{ab:g} cm", "labelOffset": [-24, -6], "step": 1},
        {"from": "A", "to": "C", "thick": True, "step": 1},
        {"from": "P1a", "to": "P1b", "color": "gold", "dashed": True, "step": 2},
        {"from": "P2a", "to": "P2b", "color": "gold", "dashed": True, "step": 3},
        {"from": "O", "to": "A", "color": "vermilion", "dashed": True, "label": "R", "labelOffset": [12, 0], "step": 4},
    ]
    return {
        "type": "geometry",
        "title": title,
        "caption": f"ΔABC with BC = {bc:g} cm, AB = {ab:g} cm, ∠B = {angle_b:g}°, circumradius R ≈ {R_val:.2f} cm",
        "viewBox": [0, 0, 440, 300],
        "polygons": [{"points": ["A", "B", "C"], "fill": "rgba(15,92,110,0.06)", "step": 1}],
        "points": pts,
        "segments": segs,
        "circles": [{"cx": ocx, "cy": ocy, "r": 102.0, "color": "vermilion", "step": 5}],
        "constructionSteps": [
            {"step": 1, "title": "Construct ΔABC", "description": rf"Draw $BC = {bc:g}$ cm, construct $\angle ABC = {angle_b:g}^\circ$, cut $BA = {ab:g}$ cm, and join $AC$."},
            {"step": 2, "title": "Perpendicular Bisector of BC", "description": r"With radius $> \frac{1}{2}BC$, draw intersecting arcs from $B$ and $C$ to construct the perpendicular bisector of $BC$."},
            {"step": 3, "title": "Perpendicular Bisector of AB", "description": r"Similarly draw the perpendicular bisector of $AB$. Both bisectors intersect at the circumcentre $O$."},
            {"step": 4, "title": "Measure Circumradius OA", "description": rf"Join $OA$; then $OA = OB = OC = R \approx {R_val:.2f}$ cm."},
            {"step": 5, "title": "Draw the Circumcircle", "description": r"With centre $O$ and radius $OA$, draw the required circumcircle passing through $A$, $B$, and $C$."},
        ],
    }


def diag_tangent_from_external_point(r_cm: float, d_cm: float, title: str) -> dict[str, Any]:
    """Animated 5-step construction of tangent(s) from point P at distance d from centre O of circle of radius r."""
    scale = 280.0 / (d_cm + r_cm)
    ox, oy = round(65.0 + r_cm * scale, 1), 150.0
    px, py = round(ox + d_cm * scale, 1), 150.0
    r_px = round(r_cm * scale, 1)
    mx, my = round((ox + px) / 2.0, 1), 150.0
    mr = round((px - ox) / 2.0, 1)
    ang = math.degrees(math.acos(r_cm / d_cm))
    t1x, t1y = _circle_pt(ox, oy, r_px, ang)
    t2x, t2y = _circle_pt(ox, oy, r_px, -ang)
    t_len = math.sqrt(d_cm**2 - r_cm**2)
    return {
        "type": "geometry",
        "title": title,
        "caption": f"Circle (O, r = {r_cm:g} cm), OP = {d_cm:g} cm, tangent PT = √({d_cm:g}² − {r_cm:g}²) ≈ {t_len:.2f} cm",
        "viewBox": [0, 0, 440, 300],
        "circles": [
            {"cx": ox, "cy": oy, "r": r_px, "color": "teal", "step": 1},
            {"cx": mx, "cy": my, "r": mr, "color": "gold", "dashed": True, "step": 4},
        ],
        "points": [
            {"id": "O", "x": ox, "y": oy, "label": "O", "dx": -14, "dy": -6, "style": "center", "step": 1},
            {"id": "P", "x": px, "y": py, "label": "P", "dx": 14, "dy": 0, "step": 2},
            {"id": "M", "x": mx, "y": my, "label": "M", "dx": 0, "dy": 16, "style": "dot", "step": 3},
            {"id": "A", "x": t1x, "y": t1y, "label": "A", "dx": 4, "dy": -14, "step": 4},
            {"id": "B", "x": t2x, "y": t2y, "label": "B", "dx": 4, "dy": 16, "step": 4},
            {"id": "Mb1", "x": mx, "y": round(my - 95, 1), "style": "none", "step": 3},
            {"id": "Mb2", "x": mx, "y": round(my + 95, 1), "style": "none", "step": 3},
        ],
        "segments": [
            {"from": "O", "to": "P", "thick": True, "label": f"{d_cm:g} cm", "labelOffset": [0, -12], "step": 2},
            {"from": "Mb1", "to": "Mb2", "color": "gold", "dashed": True, "step": 3},
            {"from": "O", "to": "A", "color": "teal", "dashed": True, "label": f"{r_cm:g} cm", "labelOffset": [-18, -8], "step": 5},
            {"from": "P", "to": "A", "color": "vermilion", "thick": True, "step": 5},
            {"from": "P", "to": "B", "color": "vermilion", "thick": True, "step": 5},
        ],
        "rightAngles": [{"vertex": "A", "p1": "O", "p2": "P", "size": 11, "step": 5}],
        "constructionSteps": [
            {"step": 1, "title": "Draw Circle (O, r)", "description": rf"Draw a circle of radius $r = {r_cm:g}$ cm with centre $O$."},
            {"step": 2, "title": "Mark External Point P", "description": rf"Mark external point $P$ at distance $OP = {d_cm:g}$ cm from $O$ and join $OP$."},
            {"step": 3, "title": "Bisect Segment OP", "description": r"Construct the perpendicular bisector of $OP$ to locate its midpoint $M$."},
            {"step": 4, "title": "Draw Auxiliary Circle on Diameter OP", "description": r"With centre $M$ and radius $MO$, draw a circle intersecting the given circle at $A$ and $B$."},
            {"step": 5, "title": "Draw Tangents PA and PB", "description": rf"Join $PA$ (and $PB$). Since $\angle OAP = 90^\circ$, $PA$ is the required tangent ($PA \approx {t_len:.2f}$ cm)."},
        ],
    }


def diag_mean_proportional_sqrt(a: float, b: float, title: str, caption: str) -> dict[str, Any]:
    """Animated 5-step geometric mean proportional √(a*b) via semicircle construction."""
    total = a + b
    scale = 310.0 / total
    x0, y0 = 65.0, 235.0
    ax, ay = x0, y0
    bx, by = round(x0 + a * scale, 1), y0
    cx, cy = round(x0 + total * scale, 1), y0
    ox, oy = round((ax + cx) / 2.0, 1), y0
    r_px = round((cx - ax) / 2.0, 1)
    h_val = math.sqrt(a * b)
    h_px = round(h_val * scale, 1)
    dx, dy = bx, round(y0 - h_px, 1)
    return {
        "type": "geometry",
        "title": title,
        "caption": caption,
        "viewBox": [0, 0, 440, 290],
        "arcs": [
            {"cx": ox, "cy": oy, "r": r_px, "startAngle": 0, "endAngle": 180, "color": "teal", "step": 3},
        ],
        "points": [
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": -12, "dy": 10, "step": 1},
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": 0, "dy": 18, "step": 1},
            {"id": "C", "x": cx, "y": cy, "label": "C", "dx": 12, "dy": 10, "step": 1},
            {"id": "O", "x": ox, "y": oy, "label": "O", "dx": 0, "dy": 18, "style": "center", "step": 2},
            {"id": "D", "x": dx, "y": dy, "label": "D", "dx": 0, "dy": -14, "step": 4},
        ],
        "segments": [
            {"from": "A", "to": "B", "thick": True, "label": f"{a:g} cm", "labelOffset": [0, 18], "step": 1},
            {"from": "B", "to": "C", "thick": True, "color": "gold", "label": f"{b:g} cm", "labelOffset": [0, 18], "step": 1},
            {"from": "B", "to": "D", "thick": True, "color": "vermilion", "label": f"√({a:g}×{b:g}) ≈ {h_val:.2f}", "labelOffset": [58, 0], "step": 4},
            {"from": "A", "to": "D", "color": "muted", "dashed": True, "step": 5},
            {"from": "C", "to": "D", "color": "muted", "dashed": True, "step": 5},
        ],
        "rightAngles": [
            {"vertex": "B", "p1": "D", "p2": "C", "size": 12, "step": 4},
        ],
        "constructionSteps": [
            {"step": 1, "title": "Mark Collinear Segments AB & BC", "description": rf"On a straight line, cut $AB = {a:g}$ cm and extend to $C$ so that $BC = {b:g}$ cm (total $AC = {total:g}$ cm)."},
            {"step": 2, "title": "Find Midpoint O of AC", "description": r"Bisect $AC$ perpendicularly to obtain its midpoint $O$."},
            {"step": 3, "title": "Draw Semicircle on Diameter AC", "description": r"With centre $O$ and radius $OA$, draw a semicircle on $AC$."},
            {"step": 4, "title": "Erect Perpendicular BD ⊥ AC", "description": rf"At $B$, erect $BD \perp AC$ meeting the semicircle at $D$. Then $BD^2 = AB \cdot BC = {a*b:g}$."},
            {"step": 5, "title": "Read Geometric Mean BD", "description": rf"Hence $BD = \sqrt{{{a*b:g}}} \approx {h_val:.2f}$ cm is the required mean proportional."},
        ],
    }
