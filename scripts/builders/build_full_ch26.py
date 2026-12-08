"""
Full-Textbook Builder for WBBSE Class 10 Ganit Prakash — Chapter 26
Statistics: Mean, Median, Ogive & Mode (রাশিবিজ্ঞান: গড়, মধ্যমা, ওজাইভ, সংখ্যাগুরুমান)
Covers 100% of ALL FOUR exercises:
  - Kose Dekhi 26.1: Q1–Q14 (17 cards including 7(i)(ii), 8(i)(ii), 9(i)(ii))
  - Kose Dekhi 26.2: Q1–Q15 (15 cards)
  - Kose Dekhi 26.3: Q1–Q4 (4 cards, ALL with interactive ogive plots)
  - Kose Dekhi 26.4: Q1–Q10 (17 cards including Q1–Q8 with histogram-mode plots, Q9(A)(B)(C), Q10(i)–(v))
Total: 53 question cards verified verbatim against official মিলিয়ে দেখি (p. 377) + Python Exact Checks.
"""

import json
import os
import sys
from pathlib import Path

THIS_DIR = Path(__file__).resolve().parent
if str(THIS_DIR) not in sys.path:
    sys.path.insert(0, str(THIS_DIR))

from ch26_part1 import build_ex_26_1, build_ex_26_2
from ch26_part2 import build_ex_26_3, build_ex_26_4

ROOT = THIS_DIR.parents[1]
EN_OUT = ROOT / "src" / "data" / "chapters" / "ch26.json"
BN_OUT = ROOT / "src" / "data" / "bn" / "ch26.bn.json"


def atomic_write_json(path: Path, data: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def main():
    ex1 = build_ex_26_1()
    ex2 = build_ex_26_2()
    ex3 = build_ex_26_3()
    ex4 = build_ex_26_4()

    all_pairs = ex1 + ex2 + ex3 + ex4
    bn_qs = {en_q["id"]: bn_q for en_q, bn_q in all_pairs}

    en_data = {
        "id": 26,
        "slug": "statistics",
        "title": "Statistics: Mean, Median, Ogive & Mode",
        "bengaliTitle": "রাশিবিজ্ঞান: গড়, মধ্যমা, ওজাইভ, সংখ্যাগুরুমান",
        "branch": "Statistics",
        "madhyamikWeightage": "8–10 Marks (Q15 Guaranteed 2×4M)",
        "overview": "Chapter 26 (**Statistics / রাশিবিজ্ঞান**) is the highest-return scoring unit in WBBSE Madhyamik Mathematics. Question 15 guarantees **two 4-mark problems (8 marks)** out of three choices spanning **Arithmetic Mean** (Direct, Assumed Mean, Step-Deviation, or Missing Frequency), **Median** (Discrete, Continuous, Inclusive Boundaries, Less-than Cumulative, or Double Missing Frequencies $x, y$), **Ogive** (Less-than, More-than, or Dual Ogive Intersection), and **Mode**, alongside 1–2 marks in Objective/VSA questions. This edition solves **100% of Kose Dekhi 26.1, 26.2, 26.3, and 26.4** verified verbatim against *মিলিয়ে দেখি*.",
        "keyFormulas": [
            {
                "label": "Arithmetic Mean — Direct Method (প্রত্যক্ষ পদ্ধতি)",
                "latex": r"\bar{x} = \frac{\sum f_i x_i}{\sum f_i}",
                "note": r"Where $x_i = \frac{\text{Lower limit} + \text{Upper limit}}{2}$ is the class mark; works for both equal and unequal class widths."
            },
            {
                "label": "Arithmetic Mean — Assumed Mean Method (কল্পিত গড় পদ্ধতি)",
                "latex": r"\bar{x} = a + \frac{\sum f_i d_i}{\sum f_i}, \qquad d_i = x_i - a",
                "note": r"Choose a central class mark $a$ to keep signed deviations $d_i$ small and balanced."
            },
            {
                "label": "Arithmetic Mean — Step-Deviation Method (ক্রম-বিচ্যুতি পদ্ধতি)",
                "latex": r"\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h, \qquad u_i = \frac{x_i - a}{h}",
                "note": r"Valid ONLY when all classes have uniform width $h$ (after converting inclusive limits to continuous boundaries)."
            },
            {
                "label": "Median — Grouped Frequency Distribution (বিন্যস্ত তথ্যের মধ্যমা)",
                "latex": r"\text{Median} = l + \left(\frac{\frac{N}{2} - cf}{f}\right) \times h",
                "note": r"$l$: lower boundary of median class, $N = \sum f_i$, $cf$: cumulative frequency of the **preceding** class, $f$: frequency of median class, $h$: class width."
            },
            {
                "label": "Median — Ungrouped Data (অবিন্যস্ত তথ্যের মধ্যমা)",
                "latex": r"\text{Odd } n: \left(\frac{n+1}{2}\right)^{\text{th}}\text{ term}; \qquad \text{Even } n: \frac{1}{2}\left[\left(\frac{n}{2}\right)^{\text{th}} + \left(\frac{n}{2}+1\right)^{\text{th}}\right]",
                "note": "Always sort observations in **ascending (or descending) order** first."
            },
            {
                "label": "Mode — Grouped Frequency Distribution (সংখ্যাগুরুমান)",
                "latex": r"\text{Mode} = l + \left(\frac{f_1 - f_0}{2f_1 - f_0 - f_2}\right) \times h",
                "note": r"$f_1$: modal class frequency (maximum), $f_0$: preceding class frequency, $f_2$: succeeding class frequency, $l$: lower continuous boundary."
            },
            {
                "label": "Karl Pearson's Empirical Relation (অভিজ্ঞতালব্ধ সম্পর্ক)",
                "latex": r"\text{Mode} = 3\,\text{Median} - 2\,\text{Mean}",
                "note": "Relates all three measures of central tendency for moderately skewed distributions."
            },
            {
                "label": "Dual Ogive Intersection Property (ওজাইভ ছেদবিন্দু)",
                "latex": r"\text{Less-than Ogive } (U_i, cf_{\le}) \cap \text{More-than Ogive } (L_i, cf_{\ge}) = \left(\text{Median},\ \frac{N}{2}\right)",
                "note": r"Drop a perpendicular from the intersection point onto the $X$-axis to read the exact Median."
            }
        ],
        "exercises": [
            {
                "id": "26.1",
                "title": "Kose Dekhi 26.1",
                "bengaliTitle": "কষে দেখি ২৬.১ — যৌগিক গড় (Arithmetic Mean)",
                "topic": "Complete Q1–Q14: Direct, Assumed Mean, Step-Deviation, Inclusive Boundaries, Less-Than CF, Missing Frequency & Unequal Widths",
                "questions": [p[0] for p in ex1],
            },
            {
                "id": "26.2",
                "title": "Kose Dekhi 26.2",
                "bengaliTitle": "কষে দেখি ২৬.২ — মধ্যমা (Median)",
                "topic": "Complete Q1–Q15: Ungrouped, Discrete, Continuous, Inclusive Boundaries, Less-Than CF & Double Missing Frequencies (x, y)",
                "questions": [p[0] for p in ex2],
            },
            {
                "id": "26.3",
                "title": "Kose Dekhi 26.3",
                "bengaliTitle": "কষে দেখি ২৬.৩ — ওজাইভ (Ogive)",
                "topic": "Complete Q1–Q4: Less-Than Ogive, Graphical Median Verification, More-Than Ogive & Dual Ogive Intersection",
                "questions": [p[0] for p in ex3],
            },
            {
                "id": "26.4",
                "title": "Kose Dekhi 26.4",
                "bengaliTitle": "কষে দেখি ২৬.৪ — সংখ্যাগুরুমান ও অতিসংক্ষিপ্ত (Mode & VSA)",
                "topic": "Complete Q1–Q10: Ungrouped/Bimodal Mode, Grouped/Inclusive Mode Histograms, MCQ, True/False, Fill in Blanks & SA",
                "questions": [p[0] for p in ex4],
            },
        ],
    }

    bn_data = {
        "chapterId": 26,
        "madhyamikWeightage": "৮–১০ নম্বর (প্রশ্ন ১৫: আবশ্যিক ২×৪ নম্বর)",
        "overview": "অধ্যায় ২৬ (**রাশিবিজ্ঞান**) পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদের মাধ্যমিক গণিত পরীক্ষায় সর্বাধিক নম্বর তোলার অধ্যায়। প্রশ্ন ১৫-এ তিনটি প্রশ্নের মধ্যে **যেকোনো দুটি ৪ নম্বরের প্রশ্ন (মোট ৮ নম্বর)** আবশ্যিকভাবে আসে—যার আওতায় থাকে **যৌগিক গড়**, **মধ্যমা**, **ওজাইভ** ও **সংখ্যাগুরুমান**, পাশাপাশি অতিসংক্ষিপ্ত ও নৈর্ব্যক্তিক বিভাগে ১–২ নম্বর থাকে। এখানে **কষে দেখি ২৬.১, ২৬.২, ২৬.৩ ও ২৬.৪-এর ১০০% প্রতিটি প্রশ্ন ও উপপ্রশ্ন** পর্ষদের মূল *মিলিয়ে দেখি* উত্তরমালার সাথে যাচাই করে সম্পূর্ণ সমাধান করা হয়েছে।",
        "keyFormulas": [
            {
                "label": "যৌগিক গড় — প্রত্যক্ষ পদ্ধতি",
                "note": r"যেখানে শ্রেণি-মধ্যক $x_i = \frac{L + U}{2}$; সমান ও অসমান উভয় শ্রেণি-দৈর্ঘ্যের ক্ষেত্রেই এই পদ্ধতি প্রযোজ্য।"
            },
            {
                "label": "যৌগিক গড় — কল্পিত গড় পদ্ধতি",
                "note": r"গণনা সহজ করার জন্য মাঝামাঝি কোনো শ্রেণি-মধ্যক $a$ নির্বাচন করে বিচ্যুতি $d_i = x_i - a$ নির্ণয় করা হয়।"
            },
            {
                "label": "যৌগিক গড় — ক্রমবিচ্যুতি পদ্ধতি",
                "note": r"কেবলমাত্র তখনই প্রযোজ্য যখন প্রতিটি শ্রেণির শ্রেণি-দৈর্ঘ্য $h$ সমান হয় (অন্তর্ভুক্ত শ্রেণিকে অবিচ্ছিন্ন শ্রেণি-সীমানায় রূপান্তর করার পর)।"
            },
            {
                "label": "মধ্যমা — বিন্যস্ত তথ্যের মধ্যমা",
                "note": r"$l$: মধ্যমা শ্রেণির নিম্ন শ্রেণি-সীমানা, $N = \sum f_i$, $cf$: মধ্যমা শ্রেণির **ঠিক পূর্ববর্তী** শ্রেণির ক্রমযৌগিক পরিসংখ্যা, $f$: মধ্যমা শ্রেণির পরিসংখ্যা, $h$: শ্রেণি-দৈর্ঘ্য।"
            },
            {
                "label": "মধ্যমা — অবিন্যস্ত তথ্যের মধ্যমা",
                "note": "সর্বদা প্রথমে প্রদত্ত তথ্যগুলিকে **মানের ঊর্ধ্বক্রমে (অথবা অধঃক্রমে)** সাজিয়ে নিতে হবে।"
            },
            {
                "label": "সংখ্যাগুরুমান — বিন্যস্ত তথ্যের সংখ্যাগুরুমান",
                "note": r"$f_1$: সংখ্যাগুরুমান সংবলিত শ্রেণির পরিসংখ্যা (সর্বাধিক), $f_0$: ঠিক পূর্ববর্তী শ্রেণির পরিসংখ্যা, $f_2$: ঠিক পরবর্তী শ্রেণির পরিসংখ্যা, $l$: নিম্ন শ্রেণি-সীমানা।"
            },
            {
                "label": "কার্ল পিয়ারসনের অভিজ্ঞতালব্ধ সম্পর্ক",
                "note": "মাঝারিভাবে অপ্রতিসম পরিসংখ্যা বিভাজনের ক্ষেত্রে যৌগিক গড়, মধ্যমা ও সংখ্যাগুরুমানের সম্পর্ক নির্দেশ করে।"
            },
            {
                "label": "উভয় ওজাইভের ছেদবিন্দুর ধর্ম",
                "note": r"ক্ষুদ্রতর সূচক ও বৃহত্তর সূচক ওজাইভের ছেদবিন্দু থেকে $X$-অক্ষের উপর লম্ব টানলে তার পাদবিন্দু থেকে সঠিক মধ্যমা পাওয়া যায়।"
            }
        ],
        "theorems": {},
        "exercises": {
            "26.1": {
                "title": "কষে দেখি ২৬.১",
                "topic": "সম্পূর্ণ প্রশ্ন ১–১৪: প্রত্যক্ষ, কল্পিত গড় ও ক্রমবিচ্যুতি পদ্ধতি, অবিচ্ছিন্ন শ্রেণি-সীমানা, ক্রমযৌগিক তালিকা, অজ্ঞাত পরিসংখ্যা ও অসমান শ্রেণি-দৈর্ঘ্য"
            },
            "26.2": {
                "title": "কষে দেখি ২৬.২",
                "topic": "সম্পূর্ণ প্রশ্ন ১–১৫: অবিন্যস্ত, বিচ্ছিন্ন, অবিচ্ছিন্ন, অন্তর্ভুক্ত শ্রেণি-সীমানা, ক্ষুদ্রতর সূচক ক্রমযৌগিক তালিকা ও দুটি অজ্ঞাত পরিসংখ্যা (x, y)"
            },
            "26.3": {
                "title": "কষে দেখি ২৬.৩",
                "topic": "সম্পূর্ণ প্রশ্ন ১–৪: ক্ষুদ্রতর সূচক ওজাইভ, লেখচিত্র থেকে মধ্যমা ও সূত্র যাচাই, বৃহত্তর সূচক ওজাইভ এবং উভয় ওজাইভের ছেদবিন্দু"
            },
            "26.4": {
                "title": "কষে দেখি ২৬.৪",
                "topic": "সম্পূর্ণ প্রশ্ন ১–১০: অবিন্যস্ত ও দ্বি-সংখ্যাগুরুমান, বিন্যস্ত ও অবিচ্ছিন্ন আয়তলেখ-সংখ্যাগুরুমান, MCQ, সত্য/মিথ্যা, শূন্যস্থান পূরণ ও সংক্ষিপ্ত প্রশ্ন"
            }
        },
        "questions": bn_qs,
    }

    atomic_write_json(EN_OUT, en_data)
    atomic_write_json(BN_OUT, bn_data)
    print(f"Wrote {EN_OUT.name} ({len(all_pairs)} questions) and {BN_OUT.name} ({len(bn_qs)} translations).")


if __name__ == "__main__":
    main()
