"""Shared schema builders and verification helpers for WBBSE Madhyamik History PYQ papers."""
from __future__ import annotations

import re
from typing import Any

# Official WBBSE Class X History & Environment chapters (Chapters 1 to 8)
CHAPTERS: dict[int, tuple[str, str]] = {
    1: ("অধ্যায় ১: ইতিহাসের ধারণা", "Ch 1: Ideas of History"),
    2: ("অধ্যায় ২: সংস্কার: বৈশিষ্ট্য ও পর্যালোচনা", "Ch 2: Reform: Characteristics and Observations"),
    3: ("অধ্যায় ৩: প্রতিরোধ ও বিদ্রোহ: বৈশিষ্ট্য ও বিশ্লেষণ", "Ch 3: Resistance and Rebellion: Characteristics and Analyses"),
    4: ("অধ্যায় ৪: সংঘবদ্ধতার গোড়ার কথা: বৈশিষ্ট্য ও বিশ্লেষণ", "Ch 4: Early Stages of Collective Action: Characteristics and Analyses"),
    5: ("অধ্যায় ৫: বিকল্প চিন্তা ও উদ্যোগ", "Ch 5: Alternative Ideas and Initiatives"),
    6: ("অধ্যায় ৬: বিশ শতকের ভারতে কৃষক, শ্রমিক ও বামপন্থী আন্দোলন", "Ch 6: Peasant, Working Class and Left Movements in 20th Century India"),
    7: ("অধ্যায় ৭: বিশ শতকের ভারতে নারী, ছাত্র ও প্রান্তিক জনগোষ্ঠীর আন্দোলন", "Ch 7: Women, Student and Marginal People's Movements in 20th Century India"),
    8: ("অধ্যায় ৮: উত্তর-ঔপনিবেশিক ভারত (১৯৪৭–১৯৬৪)", "Ch 8: Post-Colonial India (1947–1964)"),
}

GROUP_TITLES: dict[str, tuple[str, str]] = {
    "A": ("বিভাগ 'ক' — বহুবিকল্পীয় প্রশ্ন (MCQ)", "Group A — Multiple Choice Questions (MCQ)"),
    "B": (
        "বিভাগ 'খ' — অতিসংক্ষিপ্ত প্রশ্ন, স্তম্ভ মেলানো, মানচিত্র ও বিবৃতি-ব্যাখ্যা",
        "Group B — VSA, True/False, Matching, Map Pointing & Statement-Explanation",
    ),
    "C": ("বিভাগ 'গ' — সংক্ষিপ্ত উত্তরধর্মী প্রশ্ন (২ নম্বর)", "Group C — Short Answer Questions (2 Marks)"),
    "D": ("বিভাগ 'ঘ' — বিশ্লেষণধর্মী প্রশ্ন (৪ নম্বর)", "Group D — Analytical Questions (4 Marks)"),
    "E": ("বিভাগ 'ঙ' — রচনাধর্মী প্রশ্ন (৮ নম্বর)", "Group E — Essay Questions (8 Marks)"),
}

BN_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")


def to_bn_num(n: int | str) -> str:
    return str(n).translate(BN_DIGITS)


def make_sections() -> list[dict[str, str]]:
    return [
        {
            "id": "A",
            "titleBn": GROUP_TITLES["A"][0],
            "titleEn": GROUP_TITLES["A"][1],
            "instructionBn": "সঠিক উত্তরটি নির্বাচন করে লেখো।",
            "instructionEn": "Choose the correct alternative.",
            "marksInfoBn": "১ × ২০ = ২০",
            "marksInfoEn": "1 × 20 = 20",
        },
        {
            "id": "B",
            "titleBn": GROUP_TITLES["B"][0],
            "titleEn": GROUP_TITLES["B"][1],
            "instructionBn": "প্রতিটি উপবিভাগ থেকে অন্তত ১টি করে মোট ১৬টি প্রশ্নের উত্তর দাও (এখানে ৫টি উপবিভাগের সবকটি প্রশ্নের সম্পূর্ণ সমাধান দেওয়া হলো)।",
            "instructionEn": "Answer 16 questions taking at least 1 from each sub-group (all questions across all 5 sub-groups are completely solved here).",
            "marksInfoBn": "১ × ১৬ = ১৬",
            "marksInfoEn": "1 × 16 = 16",
        },
        {
            "id": "C",
            "titleBn": GROUP_TITLES["C"][0],
            "titleEn": GROUP_TITLES["C"][1],
            "instructionBn": "দুটি অথবা তিনটি বাক্যে যে-কোনো ১১টি প্রশ্নের উত্তর দাও (এখানে সবকটি ১৬টি বোর্ড প্রশ্নের সমাধান দেওয়া হলো)।",
            "instructionEn": "Answer any 11 questions in two or three sentences (all 16 official board questions are solved here).",
            "marksInfoBn": "২ × ১১ = ২২",
            "marksInfoEn": "2 × 11 = 22",
        },
        {
            "id": "D",
            "titleBn": GROUP_TITLES["D"][0],
            "titleEn": GROUP_TITLES["D"][1],
            "instructionBn": "সাত বা আটটি বাক্যে প্রতিটি উপবিভাগ থেকে অন্তত ১টি করে মোট ৬টি প্রশ্নের উত্তর দাও (এখানে সবকটি ৮টি বোর্ড প্রশ্নের সমাধান দেওয়া হলো)।",
            "instructionEn": "Answer 6 questions in seven or eight sentences taking at least 1 from each sub-group (all 8 official board questions are solved here).",
            "marksInfoBn": "৪ × ৬ = ২৪",
            "marksInfoEn": "4 × 6 = 24",
        },
        {
            "id": "E",
            "titleBn": GROUP_TITLES["E"][0],
            "titleEn": GROUP_TITLES["E"][1],
            "instructionBn": "পনেরো বা ষোলোটি বাক্যে যে-কোনো ১টি প্রশ্নের উত্তর দাও (এখানে সবকটি ৩টি রচনাধর্মী প্রশ্নের সম্পূর্ণ সমাধান দেওয়া হলো)।",
            "instructionEn": "Answer any 1 question in fifteen or sixteen sentences (all 3 official essay questions are completely solved here).",
            "marksInfoBn": "৮ × ১ = ৮",
            "marksInfoEn": "8 × 1 = 8",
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
    return f"pyq-hist-{year}-q{slug}"


def base_q(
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
    score: int,
    *,
    repeated: list[int] | None = None,
    steps_bn: list[str] | None = None,
    steps_en: list[str] | None = None,
    tip_bn: str | None = None,
    tip_en: str | None = None,
    options_bn: list[str] | None = None,
    options_en: list[str] | None = None,
    correct_idx: int | None = None,
    table_data: dict[str, Any] | None = None,
    diagram: dict[str, Any] | None = None,
) -> dict[str, Any]:
    topic_bn, topic_en = CHAPTERS[ch]
    g_bn, g_en = GROUP_TITLES[group]
    obj: dict[str, Any] = {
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
    }
    if qtype == "mcq":
        assert options_bn and len(options_bn) == 4, f"{year} {qno}: need 4 optionsBn"
        assert options_en and len(options_en) == 4, f"{year} {qno}: need 4 optionsEn"
        assert correct_idx is not None and 0 <= correct_idx <= 3, f"{year} {qno}: bad idx"
        obj["optionsBn"] = options_bn
        obj["optionsEn"] = options_en
        obj["correctOptionIndex"] = correct_idx
    obj["answerBn"] = ans_bn
    obj["answerEn"] = ans_en
    if steps_bn:
        obj["stepsBn"] = steps_bn
    if steps_en:
        obj["stepsEn"] = steps_en
    if tip_bn:
        obj["examinerTipBn"] = tip_bn
    if tip_en:
        obj["examinerTipEn"] = tip_en
    obj["importanceScore"] = score
    obj["importanceTier"] = tier_for(score)
    if repeated:
        obj["repeatedYears"] = sorted(set(repeated))
    if table_data:
        obj["tableData"] = table_data
    if diagram:
        obj["diagram"] = diagram
    return obj


def mcq(
    year: int,
    qno: str,
    ch: int,
    q_bn: str,
    q_en: str,
    opts_bn: list[str],
    opts_en: list[str],
    idx: int,
    exp_bn: str,
    exp_en: str,
    score: int = 80,
    repeated: list[int] | None = None,
    tip_bn: str | None = None,
    tip_en: str | None = None,
) -> dict[str, Any]:
    bn_letters = ["(ক)", "(খ)", "(গ)", "(ঘ)"]
    en_letters = ["(A)", "(B)", "(C)", "(D)"]
    return base_q(
        year,
        qno,
        "A",
        1,
        "mcq",
        ch,
        q_bn,
        q_en,
        f"{bn_letters[idx]} {opts_bn[idx]}",
        f"{en_letters[idx]} {opts_en[idx]}",
        score,
        repeated=repeated,
        steps_bn=[exp_bn],
        steps_en=[exp_en],
        tip_bn=tip_bn,
        tip_en=tip_en,
        options_bn=opts_bn,
        options_en=opts_en,
        correct_idx=idx,
    )


def vsa(
    year: int,
    qno: str,
    ch: int,
    q_bn: str,
    q_en: str,
    ans_bn: str,
    ans_en: str,
    exp_bn: str,
    exp_en: str,
    score: int = 78,
    repeated: list[int] | None = None,
) -> dict[str, Any]:
    return base_q(
        year,
        qno,
        "B",
        1,
        "vsa",
        ch,
        q_bn,
        q_en,
        ans_bn,
        ans_en,
        score,
        repeated=repeated,
        steps_bn=[exp_bn],
        steps_en=[exp_en],
    )


def tf_q(
    year: int,
    qno: str,
    ch: int,
    q_bn: str,
    q_en: str,
    is_true: bool,
    reason_bn: str,
    reason_en: str,
    score: int = 78,
    repeated: list[int] | None = None,
) -> dict[str, Any]:
    ans_bn = "ঠিক।" if is_true else "ভুল।"
    ans_en = "True." if is_true else "False."
    return base_q(
        year,
        qno,
        "B",
        1,
        "tf",
        ch,
        f"ঠিক বা ভুল নির্ণয় করো: {q_bn}",
        f"Determine True or False: {q_en}",
        ans_bn,
        ans_en,
        score,
        repeated=repeated,
        steps_bn=[reason_bn],
        steps_en=[reason_en],
    )


def stmt_q(
    year: int,
    qno: str,
    ch: int,
    stmt_bn: str,
    expls_bn: list[str],
    stmt_en: str,
    expls_en: list[str],
    correct_1based: int,
    note_bn: str,
    note_en: str,
    score: int = 82,
    repeated: list[int] | None = None,
) -> dict[str, Any]:
    assert len(expls_bn) == 3 and len(expls_en) == 3 and correct_1based in (1, 2, 3)
    q_bn = (
        f"সঠিক ব্যাখ্যাটি নির্বাচন করো:\nবিবৃতি: {stmt_bn}\n"
        f"ব্যাখ্যা ১: {expls_bn[0]}\n"
        f"ব্যাখ্যা ২: {expls_bn[1]}\n"
        f"ব্যাখ্যা ৩: {expls_bn[2]}"
    )
    q_en = (
        f"Select the correct interpretation:\nStatement: {stmt_en}\n"
        f"Interpretation 1: {expls_en[0]}\n"
        f"Interpretation 2: {expls_en[1]}\n"
        f"Interpretation 3: {expls_en[2]}"
    )
    bn_num = to_bn_num(correct_1based)
    ans_bn = f"ব্যাখ্যা {bn_num}: {expls_bn[correct_1based - 1]}"
    ans_en = f"Interpretation {correct_1based}: {expls_en[correct_1based - 1]}"
    return base_q(
        year,
        qno,
        "B",
        1,
        "vsa",
        ch,
        q_bn,
        q_en,
        ans_bn,
        ans_en,
        score,
        repeated=repeated,
        steps_bn=[note_bn],
        steps_en=[note_en],
    )


def make_paper(year: int, questions: list[dict[str, Any]]) -> dict[str, Any]:
    # Assert counts & unique IDs
    ids = [q["id"] for q in questions]
    assert len(ids) == len(set(ids)), f"{year}: duplicate question IDs!"
    grp_counts = {g: sum(1 for q in questions if q["group"] == g) for g in ("A", "B", "C", "D", "E")}
    assert grp_counts["A"] == 20, f"{year}: expected 20 Group A MCQs, got {grp_counts['A']}"
    assert grp_counts["B"] == 14, f"{year}: expected 14 Group B entries (4 VSA + 4 TF + 1 Match + 1 Map + 4 Stmt), got {grp_counts['B']}"
    assert grp_counts["C"] == 16, f"{year}: expected 16 Group C questions, got {grp_counts['C']}"
    assert grp_counts["D"] == 8, f"{year}: expected 8 Group D questions, got {grp_counts['D']}"
    assert grp_counts["E"] == 3, f"{year}: expected 3 Group E questions, got {grp_counts['E']}"
    assert sum(1 for q in questions if q.get("type") == "map" and q.get("diagram")) == 1, f"{year}: missing map-india diagram"

    yr_bn = to_bn_num(year)
    return {
        "subjectId": "history",
        "year": year,
        "titleBn": f"মাধ্যমিক {yr_bn} — ইতিহাস ও পরিবেশ প্রশ্নপত্র ও সমাধান",
        "titleEn": f"Madhyamik {year} — History & Environment Question Paper & Solutions",
        "fullMarks": 90,
        "durationBn": "৩ ঘণ্টা ১৫ মিনিট",
        "durationEn": "3 Hours 15 Minutes",
        "boardNoteBn": f"পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদ (WBBSE) পরিচালিত মাধ্যমিক {yr_bn} ইতিহাস ও পরিবেশ প্রকৃত বোর্ড প্রশ্নপত্রের সম্পূর্ণ ও যাচাইকৃত সমাধান (মানচিত্র চিহ্নিতকরণসহ)।",
        "boardNoteEn": f"Complete verified solutions to the official WBBSE Madhyamik {year} History & Environment board question paper (including interactive India map pointing).",
        "sections": make_sections(),
        "questions": questions,
    }
