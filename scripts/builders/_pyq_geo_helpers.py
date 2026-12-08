#!/usr/bin/env python3
"""Shared schema-safe builder helpers for WBBSE Madhyamik Geography PYQ JSON papers."""

from typing import Any, Dict, List, Optional

BN_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")


def bn_num(n: int) -> str:
    return str(n).translate(BN_DIGITS)


GROUP_META: Dict[str, Dict[str, str]] = {
    "A": {
        "titleBn": "বিভাগ 'ক' — বহুবিকল্পীয় প্রশ্ন (MCQ)",
        "titleEn": "Group A — Multiple Choice Questions (MCQ)",
        "instructionBn": "বিকল্পগুলি থেকে সঠিক উত্তরটি নির্বাচন করে লেখো।",
        "instructionEn": "Choose the correct alternative from the given options.",
        "marksInfoBn": "১ × ১৪ = ১৪",
        "marksInfoEn": "1 × 14 = 14",
    },
    "B": {
        "titleBn": "বিভাগ 'খ' — অতিসংক্ষিপ্ত প্রশ্ন (শুদ্ধ/অশুদ্ধ, শূন্যস্থান, এককথায় ও স্তম্ভ মেলানো)",
        "titleEn": "Group B — Very Short Answer Questions (T/F, Fill in Blanks, VSA & Matching)",
        "instructionBn": "নির্দেশানুযায়ী ২.১ থেকে ২.৪ পর্যন্ত প্রশ্নের উত্তর দাও (২.১, ২.২ ও ২.৩ থেকে যে-কোনো ৬টি করে এবং ২.৪ আবশ্যিক)।",
        "instructionEn": "Answer Q2.1 to Q2.4 as directed (any 6 each from 2.1, 2.2, 2.3 and all 4 matches in 2.4).",
        "marksInfoBn": "১ × ২২ = ২২",
        "marksInfoEn": "1 × 22 = 22",
    },
    "C": {
        "titleBn": "বিভাগ 'গ' — সংক্ষিপ্ত উত্তরভিত্তিক প্রশ্ন (২ নম্বর)",
        "titleEn": "Group C — Short Answer Questions (2 Marks)",
        "instructionBn": "নীচের প্রশ্নগুলির সংক্ষিপ্ত উত্তর দাও (বিকল্প প্রশ্নগুলি লক্ষণীয় — এখানে মূল ও 'অথবা' উভয় প্রশ্নেরই পূর্ণ সমাধান দেওয়া হয়েছে)।",
        "instructionEn": "Answer the following questions briefly (note the internal OR alternatives — both main and OR questions are fully solved here).",
        "marksInfoBn": "২ × ৬ = ১২",
        "marksInfoEn": "2 × 6 = 12",
    },
    "D": {
        "titleBn": "বিভাগ 'ঘ' — সংক্ষিপ্ত ব্যাখ্যামূলক প্রশ্ন (৩ নম্বর)",
        "titleEn": "Group D — Short Explanatory Questions (3 Marks)",
        "instructionBn": "সংক্ষিপ্ত ব্যাখ্যামূলক উত্তর দাও (বিকল্প প্রশ্নগুলি লক্ষণীয় — এখানে মূল ও 'অথবা' উভয় প্রশ্নেরই পূর্ণ সমাধান দেওয়া হয়েছে)।",
        "instructionEn": "Give brief explanatory answers (both main and OR alternatives are fully solved with comparison tables where applicable).",
        "marksInfoBn": "৩ × ৪ = ১২",
        "marksInfoEn": "3 × 4 = 12",
    },
    "E": {
        "titleBn": "বিভাগ 'ঙ' — দীর্ঘ উত্তরভিত্তিক প্রশ্ন (৫ নম্বর)",
        "titleEn": "Group E — Long Answer / Essay Questions (5 Marks)",
        "instructionBn": "৫.১ (প্রাকৃতিক ভূগোল) থেকে যে-কোনো দুটি এবং ৫.২ (ভারতের আঞ্চলিক ভূগোল) থেকে যে-কোনো দুটি প্রশ্নের উত্তর দাও (এখানে সব ৮টি প্রশ্নের সম্পূর্ণ সমাধান দেওয়া হয়েছে)।",
        "instructionEn": "Answer any two from 5.1 (Physical Geography) and any two from 5.2 (Regional Geography of India). All 8 questions are completely solved below.",
        "marksInfoBn": "৫ × ৪ = ২০",
        "marksInfoEn": "5 × 4 = 20",
    },
    "F": {
        "titleBn": "বিভাগ 'চ' — ভারতের রেখা-মানচিত্রে চিহ্নিতকরণ",
        "titleEn": "Group F — India Outline Map Pointing",
        "instructionBn": "প্রশ্নপত্রের সাথে প্রদত্ত ভারতের রেখা-মানচিত্রে নিম্নলিখিতগুলি উপযুক্ত প্রতীক ও নামসহ চিহ্নিত করে মানচিত্রটি উত্তরপত্রের সঙ্গে জুড়ে দাও।",
        "instructionEn": "Locate and label the following ten places/features with appropriate symbols and names on the supplied outline map of India.",
        "marksInfoBn": "১ × ১০ = ১০",
        "marksInfoEn": "1 × 10 = 10",
    },
}


def make_sections() -> List[Dict[str, str]]:
    return [
        {
            "id": gid,
            "titleBn": meta["titleBn"],
            "titleEn": meta["titleEn"],
            "instructionBn": meta["instructionBn"],
            "instructionEn": meta["instructionEn"],
            "marksInfoBn": meta["marksInfoBn"],
            "marksInfoEn": meta["marksInfoEn"],
        }
        for gid, meta in GROUP_META.items()
    ]


def _base_q(
    year: int,
    slug: str,
    q_no: str,
    group: str,
    marks: int,
    qtype: str,
    topic_bn: str,
    topic_en: str,
    q_bn: str,
    q_en: str,
    ans_bn: str,
    ans_en: str,
    score: int,
    tier: str,
    repeated: Optional[List[int]] = None,
    steps_bn: Optional[List[str]] = None,
    steps_en: Optional[List[str]] = None,
    tip_bn: Optional[str] = None,
    tip_en: Optional[str] = None,
    table_data: Optional[Dict[str, Any]] = None,
    diagram: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    meta = GROUP_META[group]
    obj: Dict[str, Any] = {
        "id": f"pyq-geo-{year}-{slug}",
        "qNo": q_no,
        "group": group,
        "groupTitleBn": meta["titleBn"],
        "groupTitleEn": meta["titleEn"],
        "marks": marks,
        "type": qtype,
        "topicBn": topic_bn,
        "topicEn": topic_en,
        "questionBn": q_bn,
        "questionEn": q_en,
        "answerBn": ans_bn,
        "answerEn": ans_en,
        "importanceScore": score,
        "importanceTier": tier,
    }
    if repeated:
        obj["repeatedYears"] = repeated
    if steps_bn:
        obj["stepsBn"] = steps_bn
    if steps_en:
        obj["stepsEn"] = steps_en
    if tip_bn:
        obj["examinerTipBn"] = tip_bn
    if tip_en:
        obj["examinerTipEn"] = tip_en
    if table_data:
        obj["tableData"] = table_data
    if diagram:
        obj["diagram"] = diagram
    return obj


def q_mcq(
    year: int,
    num: int,
    topic_bn: str,
    topic_en: str,
    q_bn: str,
    q_en: str,
    opts_bn: List[str],
    opts_en: List[str],
    correct_idx: int,
    ans_bn: str,
    ans_en: str,
    score: int = 82,
    tier: str = "High Priority",
    repeated: Optional[List[int]] = None,
    tip_bn: Optional[str] = None,
    tip_en: Optional[str] = None,
) -> Dict[str, Any]:
    assert len(opts_bn) == 4 and len(opts_en) == 4, f"MCQ 1.{num} must have 4 options"
    assert 0 <= correct_idx <= 3, f"MCQ 1.{num} invalid correct_idx"
    q = _base_q(
        year=year,
        slug=f"1-{num}",
        q_no=f"1.{num}",
        group="A",
        marks=1,
        qtype="mcq",
        topic_bn=topic_bn,
        topic_en=topic_en,
        q_bn=q_bn,
        q_en=q_en,
        ans_bn=ans_bn,
        ans_en=ans_en,
        score=score,
        tier=tier,
        repeated=repeated,
        tip_bn=tip_bn,
        tip_en=tip_en,
    )
    q["optionsBn"] = opts_bn
    q["optionsEn"] = opts_en
    q["correctOptionIndex"] = correct_idx
    return q


def q_tf(
    year: int,
    num: int,
    topic_bn: str,
    topic_en: str,
    q_bn: str,
    q_en: str,
    is_true: bool,
    reason_bn: str,
    reason_en: str,
    score: int = 76,
    tier: str = "Important",
    repeated: Optional[List[int]] = None,
) -> Dict[str, Any]:
    ans_bn = f"{'শুদ্ধ (শু)' if is_true else 'অশুদ্ধ (অ)'}। {reason_bn}"
    ans_en = f"{'True (T)' if is_true else 'False (F)'}. {reason_en}"
    return _base_q(
        year=year,
        slug=f"2-1-{num}",
        q_no=f"2.1.{num}",
        group="B",
        marks=1,
        qtype="tf",
        topic_bn=topic_bn,
        topic_en=topic_en,
        q_bn=f"শুদ্ধ না অশুদ্ধ লেখো: {q_bn}",
        q_en=f"State whether True or False: {q_en}",
        ans_bn=ans_bn,
        ans_en=ans_en,
        score=score,
        tier=tier,
        repeated=repeated,
    )


def q_fill(
    year: int,
    num: int,
    topic_bn: str,
    topic_en: str,
    q_bn: str,
    q_en: str,
    ans_bn: str,
    ans_en: str,
    score: int = 78,
    tier: str = "Important",
    repeated: Optional[List[int]] = None,
) -> Dict[str, Any]:
    return _base_q(
        year=year,
        slug=f"2-2-{num}",
        q_no=f"2.2.{num}",
        group="B",
        marks=1,
        qtype="fill",
        topic_bn=topic_bn,
        topic_en=topic_en,
        q_bn=f"শূন্যস্থান পূরণ করো: {q_bn}",
        q_en=f"Fill in the blank: {q_en}",
        ans_bn=ans_bn,
        ans_en=ans_en,
        score=score,
        tier=tier,
        repeated=repeated,
    )


def q_vsa(
    year: int,
    num: int,
    topic_bn: str,
    topic_en: str,
    q_bn: str,
    q_en: str,
    ans_bn: str,
    ans_en: str,
    score: int = 78,
    tier: str = "Important",
    repeated: Optional[List[int]] = None,
) -> Dict[str, Any]:
    return _base_q(
        year=year,
        slug=f"2-3-{num}",
        q_no=f"2.3.{num}",
        group="B",
        marks=1,
        qtype="vsa",
        topic_bn=topic_bn,
        topic_en=topic_en,
        q_bn=q_bn,
        q_en=q_en,
        ans_bn=ans_bn,
        ans_en=ans_en,
        score=score,
        tier=tier,
        repeated=repeated,
    )


def q_match(
    year: int,
    topic_bn: str,
    topic_en: str,
    left_bn: List[str],
    right_bn: List[str],
    left_en: List[str],
    right_en: List[str],
    mapping: List[int],  # 0-based index in right for each left item
    score: int = 86,
    tier: str = "High Priority",
    repeated: Optional[List[int]] = None,
) -> Dict[str, Any]:
    assert len(left_bn) == 4 and len(right_bn) == 4 and len(mapping) == 4
    q_bn_lines = ["বামদিকের সঙ্গে ডানদিকেরগুলি মিলিয়ে লেখো:"]
    q_en_lines = ["Match the Left Column with the Right Column:"]
    for i in range(4):
        q_bn_lines.append(f"২.৪.{bn_num(i+1)} {left_bn[i]} — ({bn_num(i+1)}) {right_bn[i]}")
        q_en_lines.append(f"2.4.{i+1} {left_en[i]} — ({i+1}) {right_en[i]}")
    ans_bn_parts = [f"২.৪.{bn_num(i+1)} {left_bn[i]} → ({bn_num(mapping[i]+1)}) {right_bn[mapping[i]]}" for i in range(4)]
    ans_en_parts = [f"2.4.{i+1} {left_en[i]} → ({mapping[i]+1}) {right_en[mapping[i]]}" for i in range(4)]
    rows = [
        [f"2.4.{i+1} {left_bn[i]} ({left_en[i]})", f"({mapping[i]+1}) {right_bn[mapping[i]]} ({right_en[mapping[i]]})"]
        for i in range(4)
    ]
    return _base_q(
        year=year,
        slug="2-4",
        q_no="2.4",
        group="B",
        marks=4,
        qtype="match",
        topic_bn=topic_bn,
        topic_en=topic_en,
        q_bn="\n".join(q_bn_lines),
        q_en="\n".join(q_en_lines),
        ans_bn="; ".join(ans_bn_parts) + "।",
        ans_en="; ".join(ans_en_parts) + ".",
        score=score,
        tier=tier,
        repeated=repeated,
        steps_bn=ans_bn_parts,
        steps_en=ans_en_parts,
        table_data={
            "headers": ["বামস্তম্ভ (Left Column)", "সঠিক মিলিত ডানস্তম্ভ (Matched Right Column)"],
            "rows": rows,
            "caption": f"মাধ্যমিক {bn_num(year)} — স্তম্ভ মেলানো সমাধান (Madhyamik {year} Matching Table)",
        },
        tip_bn="পরীক্ষার খাতায় বামস্তম্ভের প্রতিটি পদের পাশে সরাসরি সঠিক ডানস্তম্ভের নম্বর ও উত্তর ছক আকারে লিখলে পূর্ণ ৪ নম্বর নিশ্চিত হয়।",
        tip_en="Present matched pairs in a neat two-column table writing both the option number and the matched term to secure full 4 marks.",
    )


def q_short(
    year: int,
    slug: str,
    q_no: str,
    group: str,
    marks: int,
    topic_bn: str,
    topic_en: str,
    q_bn: str,
    q_en: str,
    ans_bn: str,
    ans_en: str,
    steps_bn: List[str],
    steps_en: List[str],
    tip_bn: str,
    tip_en: str,
    score: int,
    tier: str,
    repeated: Optional[List[int]] = None,
    table_data: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return _base_q(
        year=year,
        slug=slug,
        q_no=q_no,
        group=group,
        marks=marks,
        qtype="short",
        topic_bn=topic_bn,
        topic_en=topic_en,
        q_bn=q_bn,
        q_en=q_en,
        ans_bn=ans_bn,
        ans_en=ans_en,
        score=score,
        tier=tier,
        repeated=repeated,
        steps_bn=steps_bn,
        steps_en=steps_en,
        tip_bn=tip_bn,
        tip_en=tip_en,
        table_data=table_data,
    )


def q_long(
    year: int,
    slug: str,
    q_no: str,
    topic_bn: str,
    topic_en: str,
    q_bn: str,
    q_en: str,
    ans_bn: str,
    ans_en: str,
    steps_bn: List[str],
    steps_en: List[str],
    tip_bn: str,
    tip_en: str,
    score: int,
    tier: str,
    repeated: Optional[List[int]] = None,
    table_data: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return _base_q(
        year=year,
        slug=slug,
        q_no=q_no,
        group="E",
        marks=5,
        qtype="long",
        topic_bn=topic_bn,
        topic_en=topic_en,
        q_bn=q_bn,
        q_en=q_en,
        ans_bn=ans_bn,
        ans_en=ans_en,
        score=score,
        tier=tier,
        repeated=repeated,
        steps_bn=steps_bn,
        steps_en=steps_en,
        tip_bn=tip_bn,
        tip_en=tip_en,
        table_data=table_data,
    )


def q_map(
    year: int,
    items_bn: List[str],
    items_en: List[str],
    steps_bn: List[str],
    steps_en: List[str],
    diagram: Dict[str, Any],
    repeated: Optional[List[int]] = None,
) -> Dict[str, Any]:
    assert len(items_bn) == 10 and len(items_en) == 10
    q_bn = "প্রশ্নপত্রের সাথে প্রদত্ত ভারতের রেখা-মানচিত্রে নিম্নলিখিতগুলি উপযুক্ত প্রতীক ও নামসহ চিহ্নিত করো:\n" + "\n".join(
        f"৬.{bn_num(i+1)} {items_bn[i]}" for i in range(10)
    )
    q_en = "Locate and label the following ten items with appropriate symbols and names on the outline map of India:\n" + "\n".join(
        f"6.{i+1} {items_en[i]}" for i in range(10)
    )
    ans_bn = (
        f"মাধ্যমিক {bn_num(year)} ভূগোল পরীক্ষার ভারতের মানচিত্র চিহ্নিতকরণের (৬.১–৬.১০) ১০টি স্থানের সঠিক ভৌগোলিক অবস্থান ও প্রতীক "
        "সংযুক্ত ইন্টারেক্টিভ মানচিত্রে দেখানো হয়েছে এবং নীচে ধাপে ধাপে অবস্থান-নির্দেশিকা দেওয়া হল।"
    )
    ans_en = (
        f"All 10 official Madhyamik {year} India map-pointing items (6.1–6.10) are accurately plotted on the interactive map above "
        "with true geographic coordinates and explained step-by-step below."
    )
    return _base_q(
        year=year,
        slug="6-map",
        q_no="6.1–6.10",
        group="F",
        marks=10,
        qtype="map",
        topic_bn="ভারতের মানচিত্র চিহ্নিতকরণ (বিভাগ 'চ')",
        topic_en="India Map Pointing (Group F)",
        q_bn=q_bn,
        q_en=q_en,
        ans_bn=ans_bn,
        ans_en=ans_en,
        score=99,
        tier="Must-Do Board Classic",
        repeated=repeated or [2017, 2018, 2019, 2020, 2022, 2023, 2024, 2025, 2026],
        steps_bn=steps_bn,
        steps_en=steps_en,
        tip_bn="বোর্ড পরীক্ষায় প্রতিটি চিহ্নিতকরণের পাশে প্রশ্নের দাগ নম্বর (৬.১–৬.১০), সঠিক নাম ও একটি স্পষ্ট ইনডেক্স (Index/সূচী) বক্স আঁকলে এবং নদী, পর্বত, অঞ্চল ও শহরের জন্য ভিন্ন প্রতীক ব্যবহার করলে ১০-এ ১০ নম্বর পাওয়া যায়।",
        tip_en="In the WBBSE exam, label every feature with its question number (6.1–6.10), exact name, distinct symbols (triangles for peaks, wavy blue lines for rivers, shaded polygons for regions, dots for cities/ports), and include a neat Index box for a guaranteed 10/10.",
        diagram=diagram,
    )


def build_paper(year: int, questions: List[Dict[str, Any]]) -> Dict[str, Any]:
    y_bn = bn_num(year)
    return {
        "subjectId": "geography",
        "year": year,
        "titleBn": f"মাধ্যমিক {y_bn} — ভূগোল ও পরিবেশ প্রশ্নপত্র ও সমাধান",
        "titleEn": f"Madhyamik {year} — Geography & Environment Question Paper & Solutions",
        "fullMarks": 90,
        "durationBn": "৩ ঘণ্টা ১৫ মিনিট",
        "durationEn": "3 Hours 15 Minutes",
        "boardNoteBn": "পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদ (WBBSE) পরিচালিত প্রকৃত বোর্ড প্রশ্নপত্রের সম্পূর্ণ, পরীক্ষক-যাচাইকৃত ও মানচিত্রসহ সমাধান।",
        "boardNoteEn": "Complete examiner-verified solutions to the official WBBSE Madhyamik Geography & Environment board question paper, including all OR alternatives and interactive India map pointing.",
        "sections": make_sections(),
        "questions": questions,
    }
