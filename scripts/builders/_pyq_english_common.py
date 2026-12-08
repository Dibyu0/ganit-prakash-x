# -*- coding: utf-8 -*-
"""Shared builders and schema helpers for WBBSE Madhyamik English (Second Language) PYQ JSON papers."""

BN_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")


def to_bn_num(n):
    return str(n).translate(BN_DIGITS)


SECTIONS_META = [
    {
        "id": "A-Seen",
        "titleBn": "Section A — পঠিত অনুচ্ছেদ ও কবিতা (Reading Comprehension: Seen)",
        "titleEn": "Section A — Reading Comprehension (Seen)",
        "instructionBn": "প্রদত্ত পাঠ্যবইয়ের (Bliss) গদ্যাংশ ও কবিতাটি মনোযোগ সহকারে পড়ে নিচের প্রশ্নগুলির উত্তর দাও।",
        "instructionEn": "Read the seen prose passage and poem carefully and answer the questions that follow.",
        "marksInfoBn": "১২ + ৮ = ২০",
        "marksInfoEn": "12 + 8 = 20",
    },
    {
        "id": "A-Unseen",
        "titleBn": "Section A — অপঠিত অনুচ্ছেদ (Reading Comprehension: Unseen)",
        "titleEn": "Section A — Reading Comprehension (Unseen)",
        "instructionBn": "প্রদত্ত অপঠিত অনুচ্ছেদটি মনোযোগ দিয়ে পড়ে MCQ, সত্য/মিথ্যা (সহায়ক বাক্যসহ) এবং সংক্ষিপ্ত প্রশ্নগুলির উত্তর দাও।",
        "instructionEn": "Read the unseen passage carefully and answer the MCQs, True/False with supporting statements, and short questions.",
        "marksInfoBn": "৬ + ৬ + ৮ = ২০",
        "marksInfoEn": "6 + 6 + 8 = 20",
    },
    {
        "id": "B",
        "titleBn": "Section B — ব্যাকরণ ও শব্দভাণ্ডার (Grammar & Vocabulary)",
        "titleEn": "Section B — Grammar & Vocabulary",
        "instructionBn": "ক্রিয়ার সঠিক রূপ, Article ও Preposition, নির্দেশানুযায়ী পরিবর্তন (Do as directed), Phrasal Verb এবং অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ খুঁজে লেখো।",
        "instructionEn": "Fill in proper forms of verbs, articles & prepositions, transform sentences as directed, replace with phrasal verbs, and find words from the unseen passage (Q3).",
        "marksInfoBn": "৩ + ৯ + ৮ = ২০",
        "marksInfoEn": "3 + 9 + 8 = 20",
    },
    {
        "id": "C",
        "titleBn": "Section C — লিখন দক্ষতা (Writing Skills)",
        "titleEn": "Section C — Writing Skills",
        "instructionBn": "প্রদত্ত সংকেত ও পর্ষদ-স্বীকৃত নিয়ম মেনে প্রতিটি লিখন প্রায় ১০০ শব্দের মধ্যে লেখো।",
        "instructionEn": "Write each composition in about 100 words following the given hints and official WBBSE format.",
        "marksInfoBn": "১০ × ৩ = ৩০",
        "marksInfoEn": "10 × 3 = 30",
    },
]

SECTION_BY_ID = {s["id"]: s for s in SECTIONS_META}


def make_paper(year: int, questions: list) -> dict:
    yr_bn = to_bn_num(year)
    total_marks = sum(q["marks"] for q in questions)
    assert total_marks == 90, f"English {year}: expected 90 marks, got {total_marks}"
    return {
        "subjectId": "english",
        "year": year,
        "titleBn": f"মাধ্যমিক {yr_bn} — ইংরেজি (দ্বিতীয় ভাষা) প্রশ্নপত্র ও সমাধান",
        "titleEn": f"Madhyamik {year} — English (Second Language) Question Paper & Solutions",
        "fullMarks": 90,
        "durationBn": "৩ ঘণ্টা ১৫ মিনিট",
        "durationEn": "3 Hours 15 Minutes",
        "boardNoteBn": "পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদ (WBBSE) পরিচালিত প্রকৃত বোর্ড প্রশ্নপত্রের সম্পূর্ণ ও যাচাইকৃত সমাধান।",
        "boardNoteEn": "Complete verified solutions to the official WBBSE Madhyamik board question paper.",
        "sections": [dict(s) for s in SECTIONS_META],
        "questions": questions,
    }


def make_q(
    year: int,
    slug: str,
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
    importanceTier: str,
    *,
    passage: str | None = None,
    optionsBn: list[str] | None = None,
    optionsEn: list[str] | None = None,
    correctOptionIndex: int | None = None,
    stepsBn: list[str] | None = None,
    stepsEn: list[str] | None = None,
    examinerTipBn: str | None = None,
    examinerTipEn: str | None = None,
    repeatedYears: list[int] | None = None,
    tableData: dict | None = None,
) -> dict:
    sec = SECTION_BY_ID[group]
    q = {
        "id": f"pyq-en-{year}-{slug}",
        "qNo": qNo,
        "group": group,
        "groupTitleBn": sec["titleBn"],
        "groupTitleEn": sec["titleEn"],
        "marks": marks,
        "type": qtype,
        "topicBn": topicBn,
        "topicEn": topicEn,
    }
    if passage is not None:
        q["passage"] = passage
    q["questionBn"] = questionBn
    q["questionEn"] = questionEn
    if qtype == "mcq":
        assert optionsBn and len(optionsBn) == 4, f"{q['id']}: need 4 optionsBn"
        assert optionsEn and len(optionsEn) == 4, f"{q['id']}: need 4 optionsEn"
        assert isinstance(correctOptionIndex, int) and 0 <= correctOptionIndex <= 3
        q["optionsBn"] = optionsBn
        q["optionsEn"] = optionsEn
        q["correctOptionIndex"] = correctOptionIndex
    q["answerBn"] = answerBn
    q["answerEn"] = answerEn
    if stepsBn:
        q["stepsBn"] = stepsBn
    if stepsEn:
        q["stepsEn"] = stepsEn
    if examinerTipBn:
        q["examinerTipBn"] = examinerTipBn
    if examinerTipEn:
        q["examinerTipEn"] = examinerTipEn
    q["importanceScore"] = importanceScore
    q["importanceTier"] = importanceTier
    if repeatedYears:
        q["repeatedYears"] = repeatedYears
    if tableData:
        q["tableData"] = tableData
    return q
