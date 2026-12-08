# -*- coding: utf-8 -*-
"""Shared schema helpers and assertions for WBBSE Madhyamik Bengali (First Language) PYQ papers."""

from __future__ import annotations

import re

BN_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")


def to_bn_num(n: int) -> str:
    return str(n).translate(BN_DIGITS)


SECTIONS = [
    {
        "id": "1",
        "titleBn": "বিভাগ ১ — বহুবিকল্পীয় প্রশ্ন (MCQ)",
        "titleEn": "Section 1 — Multiple Choice Questions (MCQ)",
        "instructionBn": "সঠিক উত্তরটি নির্বাচন করে লেখো (১৭টি প্রশ্নই আবশ্যিক)।",
        "instructionEn": "Choose the correct alternative (All 17 questions are compulsory).",
        "marksInfoBn": "১ × ১৭ = ১৭",
        "marksInfoEn": "1 × 17 = 17",
    },
    {
        "id": "2",
        "titleBn": "বিভাগ ২ — অতিসংক্ষিপ্ত প্রশ্ন ও বাংলা ব্যাকরণ (SAQ ও ব্যাকরণ)",
        "titleEn": "Section 2 — Very Short Answer & Bengali Grammar (SAQ)",
        "instructionBn": "কম-বেশি ২০টি শব্দে উত্তর দাও — ২.১ গল্প (যেকোনো ৪টি), ২.২ কবিতা (যেকোনো ৪টি), ২.৩ প্রবন্ধ (যেকোনো ৩টি), ২.৪ ব্যাকরণ (যেকোনো ৮টি)। এখানে সব ২৪টি প্রশ্নেরই সম্পূর্ণ সমাধান দেওয়া হল।",
        "instructionEn": "Answer in about 20 words — 2.1 Prose (any 4 of 5), 2.2 Poetry (any 4 of 5), 2.3 Essay (any 3 of 4), 2.4 Grammar (any 8 of 10). All 24 board questions are solved below.",
        "marksInfoBn": "১ × ১৯ = ১৯",
        "marksInfoEn": "1 × 19 = 19",
    },
    {
        "id": "3",
        "titleBn": "বিভাগ ৩ — প্রসঙ্গ নির্দেশসহ সংক্ষিপ্ত উত্তর (গল্প ও কবিতা)",
        "titleEn": "Section 3 — Short Contextual Answers (Prose & Poetry)",
        "instructionBn": "প্রসঙ্গ নির্দেশসহ কম-বেশি ৬০টি শব্দে উত্তর দাও — ৩.১ গল্প (যেকোনো ১টি) এবং ৩.২ কবিতা (যেকোনো ১টি)।",
        "instructionEn": "Answer with textual context in about 60 words — 3.1 Prose (any 1 of 2) and 3.2 Poetry (any 1 of 2).",
        "marksInfoBn": "৩ + ৩ = ৬",
        "marksInfoEn": "3 + 3 = 6",
    },
    {
        "id": "4",
        "titleBn": "বিভাগ ৪ — রচনাধর্মী প্রশ্ন (গল্প ও কবিতা)",
        "titleEn": "Section 4 — Descriptive Questions (Prose & Poetry)",
        "instructionBn": "কম-বেশি ১৫০ শব্দে উত্তর দাও — প্রশ্ন ৪ (গল্প: যেকোনো ১টি) এবং প্রশ্ন ৫ (কবিতা: যেকোনো ১টি)।",
        "instructionEn": "Answer in about 150 words — Q4 (Prose: any 1 of 2) and Q5 (Poetry: any 1 of 2).",
        "marksInfoBn": "৫ + ৫ = ১০",
        "marksInfoEn": "5 + 5 = 10",
    },
    {
        "id": "5",
        "titleBn": "বিভাগ ৫ — প্রবন্ধ, নাট্যাংশ (সিরাজদ্দৌলা) ও সহায়ক পাঠ (কোনি)",
        "titleEn": "Section 5 — Essay, Drama (Siraj-ud-Daulah) & Rapid Reader (Koni)",
        "instructionBn": "প্রশ্ন ৬ (প্রবন্ধ, ১৫০ শব্দ: ১×৫ = ৫), প্রশ্ন ৭ (সিরাজদ্দৌলা, ১২৫ শব্দ: ১×৪ = ৪), প্রশ্ন ৮ (কোনি, ১৫০ শব্দ: ২×৫ = ১০)।",
        "instructionEn": "Q6 (Essay, ~150 words: 1×5 = 5), Q7 (Siraj-ud-Daulah, ~125 words: 1×4 = 4), Q8 (Koni, ~150 words: 2×5 = 10).",
        "marksInfoBn": "৫ + ৪ + ১০ = ১৯",
        "marksInfoEn": "5 + 4 + 10 = 19",
    },
    {
        "id": "6",
        "titleBn": "বিভাগ ৬ — বঙ্গানুবাদ, সংলাপ/প্রতিবেদন ও প্রবন্ধ রচনা",
        "titleEn": "Section 6 — Translation, Dialogue/Report & Composition",
        "instructionBn": "প্রশ্ন ৯ (চলিত গদ্যে বঙ্গানুবাদ: ৪), প্রশ্ন ১০ (কাল্পনিক সংলাপ বা প্রতিবেদন রচনা, ১৫০ শব্দ: ৫), প্রশ্ন ১১ (প্রবন্ধ রচনা, ৪০০ শব্দ: ১০)।",
        "instructionEn": "Q9 (English-to-Bengali translation: 4), Q10 (Imaginary Dialogue or Newspaper Report, ~150 words: 5), Q11 (Essay Composition, ~400 words: 10).",
        "marksInfoBn": "৪ + ৫ + ১০ = ১৯",
        "marksInfoEn": "4 + 5 + 10 = 19",
    },
]

SECTION_MAP = {s["id"]: s for s in SECTIONS}


def tier_for(score: int) -> str:
    if score >= 92:
        return "Must-Do Board Classic"
    if score >= 82:
        return "High Priority"
    if score >= 72:
        return "Important"
    return "Standard Practice"


def make_q(
    *,
    year: int,
    qNo: str,
    group: str,
    marks: int,
    qtype: str,
    topicBn: str,
    topicEn: str,
    questionBn: str,
    questionEn: str,
    answerBn: str,
    answerEn: str,
    importanceScore: int,
    importanceTier: str | None = None,
    repeatedYears: list[int] | None = None,
    optionsBn: list[str] | None = None,
    optionsEn: list[str] | None = None,
    correctOptionIndex: int | None = None,
    passage: str | None = None,
    stepsBn: list[str] | None = None,
    stepsEn: list[str] | None = None,
    examinerTipBn: str | None = None,
    examinerTipEn: str | None = None,
    tableData: dict | None = None,
) -> dict:
    sec = SECTION_MAP[group]
    slug = re.sub(r"[^a-z0-9.]+", "-", qNo.lower()).strip("-")
    q: dict = {
        "id": f"pyq-ben-{year}-{slug}",
        "qNo": qNo,
        "group": group,
        "groupTitleBn": sec["titleBn"],
        "groupTitleEn": sec["titleEn"],
        "marks": marks,
        "type": qtype,
        "topicBn": topicBn,
        "topicEn": topicEn,
        "questionBn": questionBn,
        "questionEn": questionEn,
        "answerBn": answerBn,
        "answerEn": answerEn,
        "importanceScore": importanceScore,
        "importanceTier": importanceTier or tier_for(importanceScore),
    }
    if passage is not None:
        q["passage"] = passage
    if qtype == "mcq":
        assert optionsBn and len(optionsBn) == 4, f"MCQ {qNo} needs 4 optionsBn"
        assert optionsEn and len(optionsEn) == 4, f"MCQ {qNo} needs 4 optionsEn"
        assert correctOptionIndex is not None and 0 <= correctOptionIndex <= 3, (
            f"MCQ {qNo} bad index {correctOptionIndex}"
        )
        q["optionsBn"] = optionsBn
        q["optionsEn"] = optionsEn
        q["correctOptionIndex"] = correctOptionIndex
    if stepsBn:
        q["stepsBn"] = stepsBn
    if stepsEn:
        q["stepsEn"] = stepsEn
    if examinerTipBn:
        q["examinerTipBn"] = examinerTipBn
    if examinerTipEn:
        q["examinerTipEn"] = examinerTipEn
    if repeatedYears is not None:
        q["repeatedYears"] = sorted(set(repeatedYears))
    if tableData is not None:
        q["tableData"] = tableData
    return q


def make_paper(year: int, questions: list[dict], boardNoteExtraBn: str = "", boardNoteExtraEn: str = "") -> dict:
    bn_yr = to_bn_num(year)
    base_bn = "পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদ (WBBSE) পরিচালিত প্রকৃত বোর্ড প্রশ্নপত্রের সম্পূর্ণ ও যাচাইকৃত সমাধান।"
    base_en = "Complete verified solutions to the official WBBSE Madhyamik board question paper."
    if boardNoteExtraBn:
        base_bn = f"{base_bn} {boardNoteExtraBn}"
    if boardNoteExtraEn:
        base_en = f"{base_en} {boardNoteExtraEn}"
    return {
        "subjectId": "bengali",
        "year": year,
        "titleBn": f"মাধ্যমিক {bn_yr} — বাংলা (প্রথম ভাষা) প্রশ্নপত্র ও সমাধান",
        "titleEn": f"Madhyamik {year} — Bengali (First Language) Question Paper & Solutions",
        "fullMarks": 90,
        "durationBn": "৩ ঘণ্টা ১৫ মিনিট",
        "durationEn": "3 Hours 15 Minutes",
        "boardNoteBn": base_bn,
        "boardNoteEn": base_en,
        "sections": SECTIONS,
        "questions": questions,
    }


def assert_paper_integrity(paper: dict) -> None:
    qs = paper["questions"]
    yr = paper["year"]
    assert len(qs) == 63, f"{yr}: expected 63 questions (full paper with all alternatives), got {len(qs)}"
    mcqs = [q for q in qs if q["type"] == "mcq"]
    assert len(mcqs) == 17, f"{yr}: expected 17 MCQs, got {len(mcqs)}"
    ids = [q["id"] for q in qs]
    assert len(ids) == len(set(ids)), f"{yr}: duplicate ids found"
    q9s = [q for q in qs if q["qNo"] == "9"]
    assert len(q9s) == 1 and q9s[0].get("passage"), f"{yr}: Q9 translation must include 'passage'"
    # Ensure no bare $ or control characters anywhere
    def walk(obj, loc):
        if isinstance(obj, str):
            assert "\t" not in obj, f"TAB in {loc}"
            assert "$" not in obj, f"Unexpected $ in Bengali text at {loc}: {obj[:60]}"
            assert not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", obj), f"Control char in {loc}"
        elif isinstance(obj, list):
            for i, x in enumerate(obj):
                walk(x, f"{loc}[{i}]")
        elif isinstance(obj, dict):
            for k, v in obj.items():
                walk(v, f"{loc}.{k}")
    walk(paper, f"bengali/{yr}")
