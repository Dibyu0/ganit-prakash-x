r"""
Full-textbook bilingual builder for Chapter 18: সদৃশতা (Similarity).
Assembles 100% of Kose Dekhi 18.1, 18.2, 18.3, and 18.4 (47 question cards),
preserving official Theorems 43 & 48, keyFormulas, metadata, and verified diagrams.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch18_ex1_2 import build_ex_18_1_and_18_2
from ch18_ex3_4 import build_ex_18_3_and_18_4
from geo_helpers import load_preserved_chapter, write_chapter_atomic


def build_ch18():
    en_old, bn_old = load_preserved_chapter(18)

    ex18_1, ex18_2, bn_12 = build_ex_18_1_and_18_2()
    ex18_3, ex18_4, bn_34 = build_ex_18_3_and_18_4()

    bn_questions = {}
    bn_questions.update(bn_12)
    bn_questions.update(bn_34)

    en_data = {
        "id": en_old["id"],
        "slug": en_old["slug"],
        "title": en_old["title"],
        "bengaliTitle": en_old["bengaliTitle"],
        "branch": en_old["branch"],
        "madhyamikWeightage": en_old["madhyamikWeightage"],
        "overview": en_old["overview"],
        "keyFormulas": en_old["keyFormulas"],
        "theorems": en_old["theorems"],
        "exercises": [
            {
                "id": "18.1",
                "title": "Kose Dekhi 18.1",
                "bengaliTitle": "কষে দেখি ১৮.১",
                "topic": "Concept of Geometric Similarity vs. Congruence (Q1–Q4)",
                "questions": ex18_1,
            },
            {
                "id": "18.2",
                "title": "Kose Dekhi 18.2",
                "bengaliTitle": "কষে দেখি ১৮.২",
                "topic": "Thales Theorem (Theorem 43), Converse, Centroid/Trapezium Riders, MCQ & VSA (Q1–Q12)",
                "questions": ex18_2,
            },
            {
                "id": "18.3",
                "title": "Kose Dekhi 18.3",
                "bengaliTitle": "কষে দেখি ১৮.৩",
                "topic": "AA/SAS/SSS Triangle Similarity, Intersecting Chords & Harmonic Altitude Riders (Q1–Q11)",
                "questions": ex18_3,
            },
            {
                "id": "18.4",
                "title": "Kose Dekhi 18.4",
                "bengaliTitle": "কষে দেখি ১৮.৪",
                "topic": "Right-Triangle Altitude Theorem (Theorem 48), Circle/Area Riders, MCQ & VSA (Q1–Q8)",
                "questions": ex18_4,
            },
        ],
    }

    bn_data = {
        "chapterId": 18,
        "madhyamikWeightage": bn_old["madhyamikWeightage"],
        "overview": bn_old["overview"],
        "keyFormulas": bn_old["keyFormulas"],
        "theorems": bn_old["theorems"],
        "exercises": {
            "18.1": {
                "title": "কষে দেখি ১৮.১",
                "topic": "জ্যামিতিক সদৃশতা ও সর্বসমতার ধারণা (প্রশ্ন ১–৪)",
            },
            "18.2": {
                "title": "কষে দেখি ১৮.২",
                "topic": "থ্যালেসের উপপাদ্য (উপপাদ্য ৪৩), বিপরীত উপপাদ্য, ভরকেন্দ্র ও ট্রাপিজিয়াম প্রয়োগ, MCQ ও VSA (প্রশ্ন ১–১২)",
            },
            "18.3": {
                "title": "কষে দেখি ১৮.৩",
                "topic": "ত্রিভুজের সদৃশতা (A-A, S-A-S, S-S-S), জ্যা-এর ছেদাংশ ও লম্ব-অভেদ প্রয়োগ (প্রশ্ন ১–১১)",
            },
            "18.4": {
                "title": "কষে দেখি ১৮.৪",
                "topic": "সমকোণী ত্রিভুজের অতিভুজের ওপর লম্ব (উপপাদ্য ৪৮), বৃত্ত ও ক্ষেত্রফল প্রয়োগ, MCQ ও VSA (প্রশ্ন ১–৮)",
            },
        },
        "questions": bn_questions,
    }

    write_chapter_atomic(18, en_data, bn_data)


if __name__ == "__main__":
    build_ch18()
