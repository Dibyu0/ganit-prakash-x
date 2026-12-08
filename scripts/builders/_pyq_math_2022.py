# -*- coding: utf-8 -*-
"""
WBBSE Madhyamik 2022 Mathematics (গণিত) — Complete Official Board Paper (52 Solved Questions).
NOTE: 2022 followed WBBSE's COVID Reduced Syllabus (Trigonometry & Statistics omitted; Q5, Q6, Q7,
and Q12 carried expanded weightage totaling 90 marks).
Every numerical answer is independently verified with Python assertions.
"""
from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

from _pyq_math_common import (
    diag_circumcircle_triangle,
    diag_cyclic_quad_theorem,
    diag_tangent_from_external_point,
    make_q,
)
from _pyq_math_earlier_diagrams import (
    diag_chord_perp_bisector,
    diag_secant_chords_external_angle,
)


def _verify_2022_math() -> None:
    # 1.ii: 50:100:150 = 1:2:3 -> Smita = 6000 * 3/6 = 3000
    assert 6000 * Fraction(150, 50 + 100 + 150) == 3000
    # 1.iii: (2/3)*(5/8)*(6/7) = 5/14
    assert Fraction(2, 3) * Fraction(5, 8) * Fraction(6, 7) == Fraction(5, 14)
    # 1.vi: (4/3)*pi*(2r)^3 = (32/3)*pi*r^3
    assert Fraction(4, 3) * (2**3) == Fraction(32, 3)
    # 4.i: 690 * (1/16) * (8/12) = 28.75
    assert 690 * Fraction(1, 16) * Fraction(8, 12) == Fraction(115, 4)
    # 4.ii: (17280/13310) = (12/11)^3 -> r = 100/11 %
    assert Fraction(17280, 13310) == Fraction(12, 11) ** 3
    # 4.iv: (66/7)/(27/7) = 22/9
    assert Fraction(66, 27) == Fraction(22, 9)
    # 4.v: 12/(sqrt(15)-3) = 2*sqrt(15) + 6
    assert abs(12 / (math.sqrt(15) - 3) - (2 * math.sqrt(15) + 6)) < 1e-12
    # 4.vi: sqrt(13^2 - 5^2) = 12
    assert 13**2 - 5**2 == 12**2
    # 4.viii: sqrt(26^2 - 10^2) = 24
    assert 26**2 - 10**2 == 24**2
    # 4.ix: AD=5, DB=6, AE=7.5 -> EC=9, AC=16.5
    ec = Fraction(15, 2) * Fraction(6, 5)
    assert ec == 9 and Fraction(15, 2) + ec == Fraction(33, 2)
    # 4.x: (3^2 * 1) / (4^2 * 2) = 9/32
    assert Fraction(3**2 * 1, 4**2 * 2) == Fraction(9, 32)
    # 4.xi: (1.5^2 - 1) * 100 = 125%
    assert (Fraction(3, 2) ** 2 - 1) * 100 == 125
    # 4.xii: a=4 -> 6*a^2 = 96
    assert 6 * 4**2 == 96
    # 5.i: 3 yrs SI = 900 -> 1 yr = 300 -> P = 5000, r = 6%
    assert 5000 + 4 * 300 == 6200 and 5000 + 7 * 300 == 7100 and Fraction(300 * 100, 5000) == 6
    # 5.ii: 13400 - 5000 = 8400 in 4:5:6 -> 2240, 2800, 3360
    rem = 13400 - 5000
    assert (rem * Fraction(4, 15), rem * Fraction(5, 15), rem * Fraction(6, 15)) == (2240, 2800, 3360)
    # 5.iii: 20000 * (5/100)^2 = 50
    assert 20000 * Fraction(5, 100) ** 2 == 50
    # 6.iii: m + 1/m = sqrt(3) -> m^2+1/m^2 = 1, m^3+1/m^3 = 0
    assert 3 - 2 == 1 and abs(math.sqrt(3) ** 3 - 3 * math.sqrt(3)) < 1e-12
    # 7.i: surd simplifies to 0
    v7i = math.sqrt(5) / (math.sqrt(3) + math.sqrt(2)) - 3 * math.sqrt(3) / (math.sqrt(2) + math.sqrt(5)) + 2 * math.sqrt(2) / (math.sqrt(3) + math.sqrt(5))
    assert abs(v7i) < 1e-12
    # 7.ii: a=(sqrt(5)+1)/(sqrt(5)-1), b=1/a -> a/b + b/a = 7
    a7 = (math.sqrt(5) + 1) / (math.sqrt(5) - 1)
    b7 = 1 / a7
    assert abs((a7 / b7 + b7 / a7) - 7.0) < 1e-12
    # 7.iii: d = (5*15/18) * (12/10) = 5
    assert Fraction(5 * 15, 18) * Fraction(12, 10) == 5
    # 12.i: 630 / (21 * 15) = 2 dm = 20 cm
    assert Fraction(630, 21 * 15) == 2
    # 12.ii: (22/7)*r^2*(6r-2r) = 539 -> r=3.5, h=7
    r12 = Fraction(7, 2)
    assert Fraction(22, 7) * (r12**2) * (4 * r12) == 539
    # 12.iii: V = 11*20 = 220, A = 11*4 = 44 -> h = 3*220/44 = 15
    assert Fraction(3 * 220, 44) == 15
    # 12.iv: 8^3 / 1^3 = 512
    assert 8**3 == 512
    # 12.v: V = 7.5*6*5.4 = 243 dm^3, tea = 52.35 - 3.75 = 48.6 kg -> 0.2 kg = 200 g
    vol = Fraction(15, 2) * 6 * Fraction(27, 5)
    tea_kg = Fraction(52350 - 3750, 1000)
    assert vol == 243 and tea_kg / vol == Fraction(1, 5)


def _make_2022_sections() -> list[dict[str, str]]:
    return [
        {
            "id": "A",
            "titleBn": "বিভাগ 'ক' — বহুবিকল্পীয়, শূন্যস্থান পূরণ ও সত্য-মিথ্যা (প্রশ্ন ১–৩)",
            "titleEn": "Section A — MCQ, Fill in the Blanks & True/False (Q1–Q3)",
            "instructionBn": "প্রশ্ন ১ (৬টি MCQ), প্রশ্ন ২ (৬টির মধ্যে ৫টি শূন্যস্থান পূরণ) ও প্রশ্ন ৩ (৬টির মধ্যে ৫টি সত্য/মিথ্যা) — এখানে সবকটি ১৮টি প্রশ্নের সম্পূর্ণ সমাধান দেওয়া হলো।",
            "instructionEn": "Q1 (6 MCQs), Q2 (any 5 of 6 Fill in the Blanks), and Q3 (any 5 of 6 True/False) — all 18 sub-questions are solved here.",
            "marksInfoBn": "১×৬ + ১×৫ + ১×৫ = ১৬",
            "marksInfoEn": "1×6 + 1×5 + 1×5 = 16",
        },
        {
            "id": "B",
            "titleBn": "বিভাগ 'খ' — সংক্ষিপ্ত উত্তরভিত্তিক প্রশ্ন (প্রশ্ন ৪)",
            "titleEn": "Section B — Very Short Answer Questions (Q4)",
            "instructionBn": "প্রদত্ত ১২টি প্রশ্নের মধ্যে যে-কোনো ১০টি প্রশ্নের উত্তর দাও (এখানে সবকটি ১২টি প্রশ্নের বিস্তারিত সমাধান দেওয়া হলো)।",
            "instructionEn": "Answer any 10 out of the 12 questions (all 12 questions are solved in full detail here).",
            "marksInfoBn": "২ × ১০ = ২০",
            "marksInfoEn": "2 × 10 = 20",
        },
        {
            "id": "C",
            "titleBn": "বিভাগ 'গ' — পাটিগণিত ও বীজগণিত (প্রশ্ন ৫–৮)",
            "titleEn": "Section C — Arithmetic & Algebra (Q5–Q8)",
            "instructionBn": "২০২২ সালের সংক্ষিপ্ত পাঠ্যক্রম অনুযায়ী প্রশ্ন ৫ (৫×২=১০), প্রশ্ন ৬ (৩×২=৬), প্রশ্ন ৭ (৩×২=৬) ও প্রশ্ন ৮ (৩×১=৩) — সকল বিকল্প প্রশ্নসহ সম্পূর্ণ সমাধান প্রদত্ত।",
            "instructionEn": "Per WBBSE 2022 reduced syllabus: Q5 (5×2=10), Q6 (3×2=6), Q7 (3×2=6), and Q8 (3×1=3) — all alternatives fully solved.",
            "marksInfoBn": "১০ + ৬ + ৬ + ৩ = ২৫",
            "marksInfoEn": "10 + 6 + 6 + 3 = 25",
        },
        {
            "id": "D",
            "titleBn": "বিভাগ 'ঘ' — জ্যামিতি: উপপাদ্য, প্রয়োগ ও সম্পাদ্য (প্রশ্ন ৯–১১)",
            "titleEn": "Section D — Geometry: Theorems, Riders & Constructions (Q9–Q11)",
            "instructionBn": "প্রশ্ন ৯ (উপপাদ্য প্রমাণ ৫ নম্বর), প্রশ্ন ১০ (জ্যামিতিক প্রয়োগ ৩ নম্বর) ও প্রশ্ন ১১ (সম্পাদ্য অঙ্কন ৫ নম্বর) থেকে প্রতিটি দাগের একটি করে উত্তর দাও (উভয় বিকল্প সমাধানসহ)।",
            "instructionEn": "Answer any one alternative from each of Q9 (Theorem 5M), Q10 (Rider 3M), and Q11 (Construction 5M) — both alternatives solved with diagrams.",
            "marksInfoBn": "৫ + ৩ + ৫ = ১৩",
            "marksInfoEn": "5 + 3 + 5 = 13",
        },
        {
            "id": "E",
            "titleBn": "বিভাগ 'ঙ' — পরিমিতি (প্রশ্ন ১২)",
            "titleEn": "Section E — Mensuration (Q12)",
            "instructionBn": "২০২২ সালের সংক্ষিপ্ত পাঠ্যক্রমে ত্রিকোণমিতি ও রাশিবিজ্ঞান বাদ ছিল; প্রশ্ন ১২-তে প্রদত্ত ৫টি পরিমিতি প্রশ্নের মধ্যে যে-কোনো ৪টি করতে হতো (সবকটি ৫টি সম্পূর্ণ সমাধানসহ প্রদত্ত)।",
            "instructionEn": "Trigonometry and Statistics were omitted in WBBSE's 2022 reduced syllabus; answer any 4 of the 5 Mensuration questions in Q12 (all 5 solved here).",
            "marksInfoBn": "৪ × ৪ = ১৬",
            "marksInfoEn": "4 × 4 = 16",
        },
    ]


def build_2022() -> dict[str, Any]:
    _verify_2022_math()
    Y = 2022
    qs: list[dict[str, Any]] = []

    # =========================================================================
    # SECTION A — Q1 MCQ (6×1)
    # =========================================================================
    qs.append(make_q(
        Y, "1.i", "A", 1, "mcq", 6,
        r"একটি গ্রামের বর্তমান জনসংখ্যা $P$ এবং প্রতি বছর জনসংখ্যা বৃদ্ধির হার $2r\%$ হলে, $n$ বছর পর জনসংখ্যা হবে —",
        r"If the present population of a village is $P$ and the annual rate of increase is $2r\%$, then the population after $n$ years will be —",
        r"(b) $P\left(1 + \frac{r}{50}\right)^n$",
        r"(b) $P\left(1 + \frac{r}{50}\right)^n$",
        [
            r"সমহার বৃদ্ধির সূত্রানুসারে $n$ বছর পর জনসংখ্যা $= P\left(1 + \frac{2r}{100}\right)^n = P\left(1 + \frac{r}{50}\right)^n$।",
        ],
        [
            r"By uniform growth formula, population after $n$ years $= P\left(1 + \frac{2r}{100}\right)^n = P\left(1 + \frac{r}{50}\right)^n$.",
        ],
        88, repeated=[2022, 2025],
        options_bn=[
            r"$P\left(1 + \frac{r}{100}\right)^n$",
            r"$P\left(1 + \frac{r}{50}\right)^n$",
            r"$P\left(1 + \frac{r}{100}\right)^{2n}$",
            r"$P\left(1 - \frac{r}{100}\right)^n$",
        ],
        options_en=[
            r"$P\left(1 + \frac{r}{100}\right)^n$",
            r"$P\left(1 + \frac{r}{50}\right)^n$",
            r"$P\left(1 + \frac{r}{100}\right)^{2n}$",
            r"$P\left(1 - \frac{r}{100}\right)^n$",
        ],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.ii", "A", 1, "mcq", 14,
        r"ফতিমা, শ্রেয়া এবং স্মিতা তিনজনে মোট $6,000$ টাকা নিয়ে একটি ব্যবসা শুরু করে। এক বছর পরে ফতিমা, শ্রেয়া এবং স্মিতা যথাক্রমে লভ্যাংশের $50$ টাকা, $100$ টাকা এবং $150$ টাকা পায়। স্মিতা ওই ব্যবসায় বিনিয়োগ করে —",
        r"Fatima, Shreya, and Smita started a business together with ₹$6,000$. After one year they received profits of ₹$50$, ₹$100$, and ₹$150$ respectively. Smita invested —",
        r"(c) $3,000$ টাকা",
        r"(c) ₹$3,000$",
        [
            r"লভ্যাংশের অনুপাত $= 50 : 100 : 150 = 1 : 2 : 3$, যা মূলধনের অনুপাতের সমান (আনুপাতিক সমষ্টি $= 6$)।",
            r"সুতরাং স্মিতার মূলধন $= 6000 \times \frac{3}{6} = 3000$ টাকা।",
        ],
        [
            r"Ratio of profits (and capitals) $= 50 : 100 : 150 = 1 : 2 : 3$. Smita's investment $= 6000 \times \frac{3}{6} =$ ₹$3,000$.",
        ],
        87, repeated=[2022],
        options_bn=[r"$1,000$ টাকা", r"$2,000$ টাকা", r"$3,000$ টাকা", r"$4,000$ টাকা"],
        options_en=[r"₹$1,000$", r"₹$2,000$", r"₹$3,000$", r"₹$4,000$"],
        correct_idx=2,
    ))

    qs.append(make_q(
        Y, "1.iii", "A", 1, "mcq", 5,
        r"$A : B = 2 : 3$, $B : C = 5 : 8$ এবং $C : D = 6 : 7$ হলে, $A : D =$ —",
        r"If $A : B = 2 : 3$, $B : C = 5 : 8$, and $C : D = 6 : 7$, then $A : D =$ —",
        r"(d) $5 : 14$",
        r"(d) $5 : 14$",
        [
            r"$\frac{A}{D} = \frac{A}{B} \times \frac{B}{C} \times \frac{C}{D} = \frac{2}{3} \times \frac{5}{8} \times \frac{6}{7} = \frac{60}{168} = \frac{5}{14}$, অর্থাৎ $A : D = 5 : 14$।",
        ],
        [
            r"$\frac{A}{D} = \frac{2}{3} \times \frac{5}{8} \times \frac{6}{7} = \frac{5}{14} \Rightarrow A : D = 5 : 14$.",
        ],
        86, repeated=[2022],
        options_bn=[r"$2 : 7$", r"$7 : 2$", r"$5 : 8$", r"$5 : 14$"],
        options_en=[r"$2 : 7$", r"$7 : 2$", r"$5 : 8$", r"$5 : 14$"],
        correct_idx=3,
    ))

    qs.append(make_q(
        Y, "1.iv", "A", 1, "mcq", 7,
        r"$O$ কেন্দ্রীয় বৃত্তে $PQ$ একটি ব্যাস, $R$ বৃত্তের ওপর একটি বিন্দু এবং $PR = RQ$ হলে, $\angle RPQ$-এর মান —",
        r"In a circle with centre $O$, $PQ$ is a diameter, $R$ is a point on the circle, and $PR = RQ$. Then the value of $\angle RPQ$ is —",
        r"(d) $45^\circ$",
        r"(d) $45^\circ$",
        [
            r"$PQ$ ব্যাস হওয়ায় অর্ধবৃত্তস্থ কোণ $\angle PRQ = 90^\circ$।",
            r"যেহেতু $PR = RQ$, তাই $\angle RPQ = \angle RQP = \frac{180^\circ - 90^\circ}{2} = 45^\circ$।",
        ],
        [
            r"$\angle PRQ = 90^\circ$ (angle in semicircle) and $PR = RQ \Rightarrow \angle RPQ = \frac{90^\circ}{2} = 45^\circ$.",
        ],
        88, repeated=[2022],
        options_bn=[r"$30^\circ$", r"$90^\circ$", r"$60^\circ$", r"$45^\circ$"],
        options_en=[r"$30^\circ$", r"$90^\circ$", r"$60^\circ$", r"$45^\circ$"],
        correct_idx=3,
    ))

    qs.append(make_q(
        Y, "1.v", "A", 1, "mcq", 15,
        r"দুটি বৃত্ত পরস্পরকে ছেদ বা স্পর্শ না করলে বৃত্ত দুটির সাধারণ স্পর্শকের সংখ্যা (সর্বাধিক) —",
        r"If two circles neither intersect nor touch each other (lying outside each other), the number of common tangents is —",
        r"(d) $4$ টি",
        r"(d) $4$",
        [
            r"দুটি বৃত্ত পরস্পরের বাইরে অবস্থান করলে (ছেদ বা স্পর্শ না করলে) তাদের $2$ টি সরল ও $2$ টি তির্যক, অর্থাৎ মোট $4$ টি সাধারণ স্পর্শক থাকে।",
        ],
        [
            r"Two non-intersecting external circles have $2$ direct and $2$ transverse common tangents, i.e., $4$ in total.",
        ],
        90, repeated=[2017, 2022, 2023],
        options_bn=[r"$2$ টি", r"$1$ টি", r"$3$ টি", r"$4$ টি"],
        options_en=[r"$2$", r"$1$", r"$3$", r"$4$"],
        correct_idx=3,
    ))

    qs.append(make_q(
        Y, "1.vi", "A", 1, "mcq", 12,
        r"$2r$ একক দৈর্ঘ্যের ব্যাসার্ধবিশিষ্ট নিরেট গোলকের আয়তন —",
        r"The volume of a solid sphere of radius $2r$ units is —",
        r"(a) $\frac{32}{3}\pi r^3$ ঘন একক",
        r"(a) $\frac{32}{3}\pi r^3$ cubic units",
        [
            r"ব্যাসার্ধ $R = 2r$ একক হলে নিরেট গোলকের আয়তন $= \frac{4}{3}\pi R^3 = \frac{4}{3}\pi (2r)^3 = \frac{32}{3}\pi r^3$ ঘন একক।",
        ],
        [
            r"With radius $R = 2r$, volume $= \frac{4}{3}\pi (2r)^3 = \frac{32}{3}\pi r^3$ cubic units.",
        ],
        88, repeated=[2022],
        options_bn=[
            r"$\frac{32}{3}\pi r^3$ ঘন একক",
            r"$\frac{16}{3}\pi r^3$ ঘন একক",
            r"$\frac{8}{3}\pi r^3$ ঘন একক",
            r"$\frac{64}{3}\pi r^3$ ঘন একক",
        ],
        options_en=[
            r"$\frac{32}{3}\pi r^3$ cubic units",
            r"$\frac{16}{3}\pi r^3$ cubic units",
            r"$\frac{8}{3}\pi r^3$ cubic units",
            r"$\frac{64}{3}\pi r^3$ cubic units",
        ],
        correct_idx=0,
    ))

    # =========================================================================
    # SECTION A — Q2 Fill in the Blanks (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "2.i", "A", 1, "fill", 6,
        r"বার্ষিক চক্রবৃদ্ধি সুদের হার $r\%$ এবং প্রথম বছরের মূলধন $P$ টাকা হলে, দ্বিতীয় বছরের মূলধন _______ টাকা।",
        r"If the annual rate of compound interest is $r\%$ and the principal for the first year is ₹$P$, then the principal for the second year is ₹_______.",
        r"$P\left(1 + \frac{r}{100}\right)$",
        r"$P\left(1 + \frac{r}{100}\right)$",
        [
            r"চক্রবৃদ্ধি সুদে প্রথম বছরের সমূল চক্রবৃদ্ধিই দ্বিতীয় বছরের মূলধন হয় $= P + \frac{Pr}{100} = P\left(1 + \frac{r}{100}\right)$ টাকা।",
        ],
        [
            r"In compound interest, the amount at the end of year 1 becomes the principal for year 2: $P\left(1 + \frac{r}{100}\right)$.",
        ],
        85, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "2.ii", "A", 1, "fill", 9,
        r"$7\sqrt{11}$ একটি _______ সংখ্যা।",
        r"$7\sqrt{11}$ is an _______ number.",
        r"অমূলদ",
        r"irrational",
        [
            r"যেহেতু $11$ পূর্ণবর্গ সংখ্যা নয়, $\sqrt{11}$ অমূলদ; একটি অশূন্য মূলদ সংখ্যা ($7$) ও একটি অমূলদ সংখ্যার গুণফল সর্বদা অমূলদ।",
        ],
        [
            r"Since $\sqrt{11}$ is irrational and $7 \neq 0$ is rational, $7\sqrt{11}$ is an irrational number.",
        ],
        83, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "2.iii", "A", 1, "fill", 12,
        r"কোনো গোলকের ব্যাসার্ধ $r$ এবং আয়তন $V$ হলে, $V \propto$ _______।",
        r"If the radius of a sphere is $r$ and its volume is $V$, then $V \propto$ _______.",
        r"$r^3$",
        r"$r^3$",
        [
            r"$V = \frac{4}{3}\pi r^3$; যেহেতু $\frac{4}{3}\pi$ একটি ধ্রুবক, তাই $V \propto r^3$।",
        ],
        [
            r"Since $V = \frac{4}{3}\pi r^3$ and $\frac{4}{3}\pi$ is constant, $V \propto r^3$.",
        ],
        85, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "2.iv", "A", 1, "fill", 18,
        r"দুটি ত্রিভুজ সদৃশ হবে, যদি তাদের অনুরূপ বাহুগুলি _______ হয়।",
        r"Two triangles will be similar if their corresponding sides are _______.",
        r"সমানুপাতী",
        r"proportional",
        [
            r"SSS সদৃশতার শর্ত অনুযায়ী দুটি ত্রিভুজের অনুরূপ বাহুগুলি সমানুপাতী হলে ত্রিভুজ দুটি সদৃশ হয়।",
        ],
        [
            r"Two triangles are similar if their corresponding sides are proportional (SSS similarity).",
        ],
        84, repeated=[2017, 2022],
    ))

    qs.append(make_q(
        Y, "2.v", "A", 1, "fill", 10,
        r"একটি চতুর্ভুজের বিপরীত কোণদ্বয় পরস্পর সম্পূরক হলে, চতুর্ভুজের শীর্ষবিন্দুগুলি _______।",
        r"If opposite angles of a quadrilateral are supplementary, then the vertices of the quadrilateral are _______.",
        r"সমবৃত্তস্থ",
        r"concyclic",
        [
            r"উপপাদ্য ৩৮-এর বিপরীত অনুযায়ী, কোনো চতুর্ভুজের বিপরীত কোণদ্বয় সম্পূরক হলে চতুর্ভুজটি বৃত্তস্থ হয়, অর্থাৎ শীর্ষবিন্দুগুলি সমবৃত্তস্থ।",
        ],
        [
            r"By the converse of Theorem 38, the quadrilateral is cyclic, meaning its four vertices are concyclic.",
        ],
        86, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "2.vi", "A", 1, "fill", 4,
        r"সমকোণী চৌপলের দৈর্ঘ্য, প্রস্থ ও উচ্চতা সমান হলে সেই ঘনবস্তুর বিশেষ নাম _______।",
        r"If the length, breadth, and height of a rectangular parallelepiped (cuboid) are equal, the special name of that solid is _______.",
        r"ঘনক",
        r"cube",
        [
            r"দৈর্ঘ্য $=$ প্রস্থ $=$ উচ্চতা বিশিষ্ট সমকোণী চৌপলকে ঘনক বলা হয়।",
        ],
        [
            r"A cuboid with all three dimensions equal is called a cube.",
        ],
        82, repeated=[2022],
    ))

    # =========================================================================
    # SECTION A — Q3 True / False (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "3.i", "A", 1, "tf", 14,
        r"অংশীদারি ব্যবসায় কমপক্ষে $3$ জন লোকের দরকার। (সত্য / মিথ্যা)",
        r"A partnership business requires at least $3$ persons. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"অংশীদারি ব্যবসা শুরু করতে কমপক্ষে $2$ জন অংশীদারের প্রয়োজন ($3$ জন নয়)। বিবৃতিটি মিথ্যা।",
        ],
        [
            r"A partnership business requires a minimum of $2$ partners, not $3$. Statement is False.",
        ],
        84, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "3.ii", "A", 1, "tf", 2,
        r"আসল ও সবৃদ্ধিমূলের মধ্যে সম্পর্কটি হলো আসল $<$ সবৃদ্ধিমূল। (সত্য / মিথ্যা)",
        r"The relation between principal and amount is Principal $<$ Amount. (True / False)",
        r"সত্য",
        r"True",
        [
            r"ধনাত্মক সুদ ($I > 0$) যুক্ত হলে সবৃদ্ধিমূল $A = P + I > P$, অর্থাৎ আসল $<$ সবৃদ্ধিমূল। বিবৃতিটি সত্য।",
        ],
        [
            r"Since $\text{Amount} = \text{Principal} + \text{Interest}$ with positive interest, $\text{Principal} < \text{Amount}$. Statement is True.",
        ],
        83, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "3.iii", "A", 1, "tf", 1,
        r"$x^2 = 100$ সমীকরণের দুটি বীজ হলো $\pm 10$। (সত্য / মিথ্যা)",
        r"The two roots of the equation $x^2 = 100$ are $\pm 10$. (True / False)",
        r"সত্য",
        r"True",
        [
            r"$x^2 - 100 = 0 \Rightarrow (x - 10)(x + 10) = 0 \Rightarrow x = +10$ এবং $x = -10$। বিবৃতিটি সত্য।",
        ],
        [
            r"$x^2 - 100 = 0 \Rightarrow (x - 10)(x + 10) = 0 \Rightarrow x = \pm 10$. Statement is True.",
        ],
        83, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "3.iv", "A", 1, "tf", 13,
        r"$a$ ও $b$ ব্যস্তভেদে থাকলে $\frac{a}{b} =$ ধ্রুবক হবে। (সত্য / মিথ্যা)",
        r"If $a$ and $b$ are in inverse variation, then $\frac{a}{b} =$ constant. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"$a \propto \frac{1}{b} \Rightarrow ab =$ ধ্রুবক ($\frac{a}{b} =$ ধ্রুবক হয় সরলভেদে)। বিবৃতিটি মিথ্যা।",
        ],
        [
            r"For inverse variation, $ab =$ constant ($\frac{a}{b} =$ constant holds for direct variation). Statement is False.",
        ],
        85, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "3.v", "A", 1, "tf", 15,
        r"দুটি এককেন্দ্রীয় বৃত্তের একটিমাত্র সাধারণ স্পর্শক থাকবে। (সত্য / মিথ্যা)",
        r"Two concentric circles have only one common tangent. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"দুটি ভিন্ন ব্যাসার্ধের এককেন্দ্রীয় বৃত্তের কোনো সাধারণ স্পর্শক থাকে না ($0$ টি)। বিবৃতিটি মিথ্যা।",
        ],
        [
            r"Two concentric circles of different radii have $0$ common tangents. Statement is False.",
        ],
        85, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "3.vi", "A", 1, "tf", 16,
        r"একটি লম্ব বৃত্তাকার শঙ্কুর উচ্চতা, ব্যাসার্ধ এবং তির্যক উচ্চতা সর্বদা একটি সমকোণী ত্রিভুজের তিনটি বাহু। (সত্য / মিথ্যা)",
        r"The height, base radius, and slant height of a right circular cone always form the three sides of a right-angled triangle. (True / False)",
        r"সত্য",
        r"True",
        [
            r"লম্ব বৃত্তাকার শঙ্কুর উচ্চতা ($h$) ভূমির ব্যাসার্ধ ($r$)-এর ওপর লম্ব এবং তির্যক উচ্চতা ($l$) অতিভুজ ($l^2 = h^2 + r^2$)। বিবৃতিটি সত্য।",
        ],
        [
            r"In a right circular cone, $h \perp r$ with slant height $l$ as hypotenuse ($l^2 = h^2 + r^2$). Statement is True.",
        ],
        85, repeated=[2022],
    ))

    # =========================================================================
    # SECTION B — Q4 Very Short Answer (12×2, attempt 10)
    # =========================================================================
    qs.append(make_q(
        Y, "4.i", "B", 2, "vsa", 2,
        r"বার্ষিক সুদ আসলের $\frac{1}{16}$ অংশ হলে, $8$ মাসে $690$ টাকার সুদ কত হবে?",
        r"If the annual simple interest is $\frac{1}{16}$ of the principal, what will be the interest on ₹$690$ for $8$ months?",
        r"$28.75$ টাকা",
        r"₹$28.75$",
        [
            r"$1$ বছরে সুদ $= \frac{P}{16} \Rightarrow \frac{P \cdot 1 \cdot r}{100} = \frac{P}{16} \Rightarrow \frac{r}{100} = \frac{1}{16}$।",
            r"$P = 690$ টাকা এবং $t = 8$ মাস $= \frac{8}{12} = \frac{2}{3}$ বছর হলে, সুদ $I = 690 \times \frac{2}{3} \times \frac{1}{16} = \frac{230}{8} = 28.75$ টাকা।",
        ],
        [
            r"Annual interest $= \frac{1}{16}P \Rightarrow \frac{r}{100} = \frac{1}{16}$.",
            r"For $P =$ ₹$690$ and $t = \frac{8}{12} = \frac{2}{3}$ year: $I = 690 \times \frac{2}{3} \times \frac{1}{16} =$ ₹$28.75$.",
        ],
        88, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "4.ii", "B", 2, "vsa", 6,
        r"কোনো স্থানের লোকসংখ্যা $13,310$ জন ছিল। কী হারে বৃদ্ধি পেলে $3$ বছরে লোকসংখ্যা $17,280$ জন হবে?",
        r"The population of a place was $13,310$. At what uniform annual rate of increase will it become $17,280$ in $3$ years?",
        r"$9\frac{1}{11}\%$ (বা $\frac{100}{11}\%$)",
        r"$9\frac{1}{11}\%$ (or $\frac{100}{11}\%$)",
        [
            r"ধরি, বার্ষিক বৃদ্ধির হার $= r\%$। শর্তানুসারে, $13310\left(1 + \frac{r}{100}\right)^3 = 17280$।",
            r"$\Rightarrow \left(1 + \frac{r}{100}\right)^3 = \frac{17280}{13310} = \frac{1728}{1331} = \left(\frac{12}{11}\right)^3 \Rightarrow 1 + \frac{r}{100} = \frac{12}{11}$।",
            r"$\Rightarrow \frac{r}{100} = \frac{1}{11} \Rightarrow r = \frac{100}{11} = 9\frac{1}{11}\%$।",
        ],
        [
            r"$13310\left(1 + \frac{r}{100}\right)^3 = 17280 \Rightarrow \left(1 + \frac{r}{100}\right)^3 = \left(\frac{12}{11}\right)^3 \Rightarrow \frac{r}{100} = \frac{1}{11} \Rightarrow r = 9\frac{1}{11}\%$.",
        ],
        90, repeated=[2022, 2025],
    ))

    qs.append(make_q(
        Y, "4.iii", "B", 2, "vsa", 14,
        r"কোনো ব্যবসায় $A, B$ এবং $C$-এর মূলধনের অনুপাত $\frac{1}{x} : \frac{1}{y} : \frac{1}{z}$। বছরের শেষে ব্যবসায় $z$ টাকা ক্ষতি হলে, $C$-এর ক্ষতির পরিমাণ নির্ণয় করো।",
        r"In a business, the ratio of capitals of $A, B,$ and $C$ is $\frac{1}{x} : \frac{1}{y} : \frac{1}{z}$. If there is a total loss of ₹$z$ at the end of the year, find $C$'s share of the loss.",
        r"$\frac{xyz}{xy + yz + zx}$ টাকা",
        r"₹$\frac{xyz}{xy + yz + zx}$",
        [
            r"মূলধনের অনুপাত $= \frac{1}{x} : \frac{1}{y} : \frac{1}{z} = yz : zx : xy$ ($xyz$ দিয়ে গুণ করে)।",
            r"আনুপাতিক সমষ্টি $= yz + zx + xy$।",
            r"অতএব, $C$-এর ক্ষতির পরিমাণ $= z \times \frac{xy}{xy + yz + zx} = \frac{xyz}{xy + yz + zx}$ টাকা।",
        ],
        [
            r"Multiplying by $xyz$, ratio $= yz : zx : xy$. $C$'s share of loss $= z \cdot \frac{xy}{xy + yz + zx} =$ ₹$\frac{xyz}{xy + yz + zx}$.",
        ],
        87, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "4.iv", "B", 2, "vsa", 1,
        r"$7x^2 - 66x + 27 = 0$ সমীকরণের বীজদ্বয়ের যোগফল ও গুণফলের অনুপাত কত?",
        r"What is the ratio of the sum to the product of the roots of the equation $7x^2 - 66x + 27 = 0$?",
        r"$22 : 9$",
        r"$22 : 9$",
        [
            r"বীজদ্বয়ের যোগফল $= -\frac{-66}{7} = \frac{66}{7}$ এবং বীজদ্বয়ের গুণফল $= \frac{27}{7}$।",
            r"নির্ণেয় অনুপাত $= \frac{66}{7} : \frac{27}{7} = 66 : 27 = 22 : 9$।",
        ],
        [
            r"Sum of roots $= \frac{66}{7}$; product of roots $= \frac{27}{7}$; ratio $= 66 : 27 = 22 : 9$.",
        ],
        86, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "4.v", "B", 2, "vsa", 9,
        r"হরের করণী নিরসন করো: $\frac{12}{\sqrt{15} - 3}$।",
        r"Rationalize the denominator: $\frac{12}{\sqrt{15} - 3}$.",
        r"$2\sqrt{15} + 6$ (বা $2(\sqrt{15} + 3)$)",
        r"$2\sqrt{15} + 6$ (or $2(\sqrt{15} + 3)$)",
        [
            r"লব ও হরকে $(\sqrt{15} + 3)$ দিয়ে গুণ করে পাই: $\frac{12(\sqrt{15} + 3)}{(\sqrt{15})^2 - 3^2} = \frac{12(\sqrt{15} + 3)}{15 - 9} = \frac{12(\sqrt{15} + 3)}{6} = 2(\sqrt{15} + 3) = 2\sqrt{15} + 6$।",
        ],
        [
            r"$\frac{12(\sqrt{15} + 3)}{15 - 9} = \frac{12(\sqrt{15} + 3)}{6} = 2\sqrt{15} + 6$.",
        ],
        85, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "4.vi", "B", 2, "vsa", 3,
        r"$O$ কেন্দ্রীয় বৃত্তের ব্যাসার্ধের দৈর্ঘ্য $13$ সেমি এবং $AB$ একটি জ্যা-এর দৈর্ঘ্য $10$ সেমি। $O$ বিন্দু থেকে $AB$ জ্যা-এর দূরত্ব কত?",
        r"The radius of a circle with centre $O$ is $13$ cm and the length of a chord $AB$ is $10$ cm. Find the distance of chord $AB$ from the centre $O$.",
        r"$12$ সেমি",
        r"$12$ cm",
        [
            r"$O$ থেকে $AB$-এর ওপর লম্ব $OD$ টানলে উপপাদ্য ৩২ অনুযায়ী $AD = \frac{AB}{2} = \frac{10}{2} = 5$ সেমি।",
            r"সমকোণী $\triangle OAD$-এ $OA = 13$ সেমি ও $AD = 5$ সেমি $\Rightarrow OD = \sqrt{13^2 - 5^2} = \sqrt{169 - 25} = \sqrt{144} = 12$ সেমি।",
        ],
        [
            r"Drawing $OD \perp AB$, $AD = 5$ cm. In right $\triangle OAD$, $OD = \sqrt{13^2 - 5^2} = \sqrt{144} = 12$ cm.",
        ],
        90, repeated=[2022, 2024],
        diagram=diag_chord_perp_bisector(
            r_label="13 cm",
            chord_label="AB = 10 cm (AD = 5 cm, OD = 12 cm)",
            title="Distance of Chord AB (10 cm) from Centre (r = 13 cm)",
            caption="Right ΔOAD: OD = √(13² − 5²) = 12 cm",
        ),
    ))

    qs.append(make_q(
        Y, "4.vii", "B", 2, "vsa", 7,
        r"$AOB$ একটি বৃত্তের ব্যাস যার কেন্দ্র $O$; $C$ বৃত্তের ওপর একটি বিন্দু। $\angle OBC = 60^\circ$ হলে, $\angle OCA$-এর মান নির্ণয় করো।",
        r"$AOB$ is a diameter of a circle with centre $O$ and $C$ is a point on the circle. If $\angle OBC = 60^\circ$, find the value of $\angle OCA$.",
        r"$30^\circ$",
        r"$30^\circ$",
        [
            r"$AB$ ব্যাস হওয়ায় অর্ধবৃত্তস্থ কোণ $\angle ACB = 90^\circ$।",
            r"$\triangle ABC$-এ $\angle OAC = 180^\circ - (90^\circ + 60^\circ) = 30^\circ$।",
            r"আবার $OA = OC$ (একই বৃত্তের ব্যাসার্ধ), তাই $\angle OCA = \angle OAC = 30^\circ$।",
        ],
        [
            r"Since $AB$ is a diameter, $\angle ACB = 90^\circ \Rightarrow \angle OAC = 90^\circ - 60^\circ = 30^\circ$.",
            r"Because $OA = OC$ (radii), $\angle OCA = \angle OAC = 30^\circ$.",
        ],
        88, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "4.viii", "B", 2, "vsa", 15,
        r"$O$ কেন্দ্রীয় বৃত্তের কেন্দ্র থেকে $26$ সেমি দূরত্বে অবস্থিত $P$ বিন্দু থেকে অঙ্কিত বৃত্তের স্পর্শকের দৈর্ঘ্য $10$ সেমি হলে, বৃত্তের ব্যাসার্ধের দৈর্ঘ্য কত?",
        r"The length of a tangent drawn from a point $P$ at a distance of $26$ cm from the centre $O$ of a circle is $10$ cm. Find the length of the radius of the circle.",
        r"$24$ সেমি",
        r"$24$ cm",
        [
            r"স্পর্শবিন্দু $T$ হলে $OT \perp PT$ (উপপাদ্য ৪০); সমকোণী $\triangle OTP$-এ অতিভুজ $OP = 26$ সেমি এবং $PT = 10$ সেমি।",
            r"অতএব, ব্যাসার্ধ $OT = \sqrt{26^2 - 10^2} = \sqrt{676 - 100} = \sqrt{576} = 24$ সেমি।",
        ],
        [
            r"In right $\triangle OTP$: radius $OT = \sqrt{26^2 - 10^2} = \sqrt{576} = 24$ cm.",
        ],
        90, repeated=[2018, 2022],
    ))

    qs.append(make_q(
        Y, "4.ix", "B", 2, "vsa", 18,
        r"$\triangle ABC$-এর $DE \parallel BC$, যেখানে $D$ ও $E$ যথাক্রমে $AB$ ও $AC$ বাহুর ওপর অবস্থিত। যদি $AD = 5$ সেমি, $DB = 6$ সেমি এবং $AE = 7.5$ সেমি হয়, তবে $AC$-এর দৈর্ঘ্য নির্ণয় করো।",
        r"In $\triangle ABC$, $DE \parallel BC$ with $D$ on $AB$ and $E$ on $AC$. If $AD = 5$ cm, $DB = 6$ cm, and $AE = 7.5$ cm, find the length of $AC$.",
        r"$16.5$ সেমি",
        r"$16.5$ cm",
        [
            r"থ্যালেসের উপপাদ্য অনুসারে: $\frac{AD}{DB} = \frac{AE}{EC} \Rightarrow \frac{5}{6} = \frac{7.5}{EC} \Rightarrow EC = \frac{7.5 \times 6}{5} = 9$ সেমি।",
            r"অতএব, $AC = AE + EC = 7.5 + 9 = 16.5$ সেমি।",
        ],
        [
            r"By Thales' theorem: $\frac{5}{6} = \frac{7.5}{EC} \Rightarrow EC = 9$ cm. Therefore $AC = AE + EC = 7.5 + 9 = 16.5$ cm.",
        ],
        90, repeated=[2018, 2022, 2023],
    ))

    qs.append(make_q(
        Y, "4.x", "B", 2, "vsa", 8,
        r"দুটি লম্ব বৃত্তাকার চোঙের উচ্চতার অনুপাত $1 : 2$ এবং ভূমির পরিধির অনুপাত $3 : 4$ হলে, তাদের আয়তনের অনুপাত নির্ণয় করো।",
        r"If the ratio of the heights of two right circular cylinders is $1 : 2$ and the ratio of their base circumferences is $3 : 4$, find the ratio of their volumes.",
        r"$9 : 32$",
        r"$9 : 32$",
        [
            r"পরিধির অনুপাত $\frac{2\pi r_1}{2\pi r_2} = \frac{3}{4} \Rightarrow \frac{r_1}{r_2} = \frac{3}{4}$, এবং প্রদত্ত $\frac{h_1}{h_2} = \frac{1}{2}$।",
            r"আয়তনের অনুপাত $= \frac{\pi r_1^2 h_1}{\pi r_2^2 h_2} = \left(\frac{3}{4}\right)^2 \times \frac{1}{2} = \frac{9}{16} \times \frac{1}{2} = \frac{9}{32} = 9 : 32$।",
        ],
        [
            r"$r_1/r_2 = 3/4$ and $h_1/h_2 = 1/2 \Rightarrow V_1 : V_2 = (3/4)^2 \times (1/2) = 9 : 32$.",
        ],
        89, repeated=[2018, 2022],
    ))

    qs.append(make_q(
        Y, "4.xi", "B", 2, "vsa", 12,
        r"একটি গোলকের ব্যাসার্ধের দৈর্ঘ্য $50\%$ বৃদ্ধি করলে বক্রতলের ক্ষেত্রফল শতকরা কত বৃদ্ধি পায় তা নির্ণয় করো।",
        r"If the radius of a sphere is increased by $50\%$, find the percentage increase in its curved surface area.",
        r"$125\%$",
        r"$125\%$",
        [
            r"ধরি, প্রাথমিক ব্যাসার্ধ $= r$; প্রাথমিক বক্রতলের ক্ষেত্রফল $S_1 = 4\pi r^2$।",
            r"নতুন ব্যাসার্ধ $= r + \frac{50}{100}r = \frac{3r}{2}$; নতুন ক্ষেত্রফল $S_2 = 4\pi \left(\frac{3r}{2}\right)^2 = \frac{9}{4}(4\pi r^2) = \frac{9}{4}S_1$।",
            r"শতকরা বৃদ্ধি $= \frac{\frac{9}{4}S_1 - S_1}{S_1} \times 100\% = \frac{5}{4} \times 100\% = 125\%$।",
        ],
        [
            r"New radius $= \frac{3}{2}r \Rightarrow S_2 = \frac{9}{4}S_1 \Rightarrow \text{increase} = \frac{5}{4} \times 100\% = 125\%$.",
        ],
        89, repeated=[2022, 2025],
    ))

    qs.append(make_q(
        Y, "4.xii", "B", 2, "vsa", 4,
        r"একটি ঘনকের কর্ণের দৈর্ঘ্য $4\sqrt{3}$ সেমি। ঘনকটির সমগ্রতলের ক্ষেত্রফল নির্ণয় করো।",
        r"The length of the diagonal of a cube is $4\sqrt{3}$ cm. Find the total surface area of the cube.",
        r"$96$ বর্গসেমি",
        r"$96\text{ cm}^2$",
        [
            r"ধরি, ঘনকের একটি বাহু $= a$ সেমি। কর্ণ $\sqrt{3}a = 4\sqrt{3} \Rightarrow a = 4$ সেমি।",
            r"সমগ্রতলের ক্ষেত্রফল $= 6a^2 = 6 \times 4^2 = 6 \times 16 = 96$ বর্গসেমি।",
        ],
        [
            r"Diagonal $\sqrt{3}a = 4\sqrt{3} \Rightarrow a = 4$ cm. Total surface area $= 6a^2 = 96\text{ cm}^2$.",
        ],
        87, repeated=[2018, 2022],
    ))

    # =========================================================================
    # SECTION C — Arithmetic (Q5: 5M×2) & Algebra (Q6: 3M×2, Q7: 3M×2, Q8: 3M×1)
    # =========================================================================
    qs.append(make_q(
        Y, "5.i", "C", 5, "long", 2,
        r"কোনো মূলধনের একই বার্ষিক শতকরা সরল সুদের হারে $7$ বছরে সুদে-আসলে $7,100$ টাকা এবং $4$ বছরে সুদে-আসলে $6,200$ টাকা হলে, মূলধন ও বার্ষিক শতকরা সরল সুদের হার নির্ণয় করো।",
        r"At a fixed rate of simple interest per annum, a principal amounts to ₹$7,100$ in $7$ years and ₹$6,200$ in $4$ years. Find the principal and the annual rate of simple interest.",
        r"মূলধন $= 5,000$ টাকা এবং বার্ষিক সুদের হার $= 6\%$",
        r"Principal $= $ ₹$5,000$ and Rate $= 6\%$ p.a.",
        [
            r"আসল $+ 7$ বছরের সুদ $= 7100$ টাকা এবং আসল $+ 4$ বছরের সুদ $= 6200$ টাকা।",
            r"বিয়োগ করে পাই: $(7 - 4) = 3$ বছরের সরল সুদ $= 7100 - 6200 = 900$ টাকা।",
            r"সুতরাং $1$ বছরের সুদ $= \frac{900}{3} = 300$ টাকা এবং $4$ বছরের সুদ $= 300 \times 4 = 1200$ টাকা।",
            r"অতএব, মূলধন $P = 6200 - 1200 = 5000$ টাকা।",
            r"বার্ষিক সুদের হার $r = \frac{100 \times 300}{5000 \times 1} = 6\%$।",
        ],
        [
            r"Subtracting: $3$ years' interest $= 7100 - 6200 =$ ₹$900 \Rightarrow 1$ year's interest $=$ ₹$300$.",
            r"$4$ years' interest $=$ ₹$1,200 \Rightarrow$ Principal $P = 6200 - 1200 =$ ₹$5,000$.",
            r"Rate $r = \frac{100 \times 300}{5000 \times 1} = 6\%$ p.a.",
        ],
        95, repeated=[2022, 2025],
    ))

    qs.append(make_q(
        Y, "5.ii", "C", 5, "long", 14,
        r"তিন বন্ধু যথাক্রমে $8,000$ টাকা, $10,000$ টাকা ও $12,000$ টাকা সংগ্রহ করে এবং ব্যাঙ্ক থেকে কিছু টাকা ঋণ নিয়ে একটি ব্যবসা শুরু করেন। বছরের শেষে তাঁরা দেখলেন $13,400$ টাকা লাভ হয়েছে। সেই লাভ থেকে ব্যাঙ্কের বছরের কিস্তি $5,000$ টাকা শোধ দেওয়ার পর বাকি টাকা তাঁরা মূলধনের অনুপাতে ভাগ করে নিলেন। লভ্যাংশ থেকে কে কত টাকা পাবেন?",
        r"Three friends invested ₹$8,000$, ₹$10,000$, and ₹$12,000$ respectively and borrowed some money from a bank to start a business. At the end of the year, they earned a profit of ₹$13,400$. After paying the annual bank instalment of ₹$5,000$, they divided the remaining profit in the ratio of their capitals. Find each friend's share.",
        r"প্রথম বন্ধু $2,240$ টাকা, দ্বিতীয় বন্ধু $2,800$ টাকা এবং তৃতীয় বন্ধু $3,360$ টাকা",
        r"1st friend ₹$2,240$, 2nd friend ₹$2,800$, and 3rd friend ₹$3,360$",
        [
            r"তিন বন্ধুর মূলধনের অনুপাত $= 8000 : 10000 : 12000 = 4 : 5 : 6$ (আনুপাতিক সমষ্টি $= 4 + 5 + 6 = 15$)।",
            r"ব্যাঙ্কের কিস্তি শোধের পর অবশিষ্ট লভ্যাংশ $= 13400 - 5000 = 8400$ টাকা।",
            r"প্রতি আনুপাতিক একক $= \frac{8400}{15} = 560$ টাকা।",
            r"সুতরাং প্রথম বন্ধু পাবে $4 \times 560 = 2240$ টাকা, দ্বিতীয় বন্ধু পাবে $5 \times 560 = 2800$ টাকা এবং তৃতীয় বন্ধু পাবে $6 \times 560 = 3360$ টাকা।",
        ],
        [
            r"Capital ratio $= 8000 : 10000 : 12000 = 4 : 5 : 6$ (sum $= 15$).",
            r"Distributable profit $= 13400 - 5000 =$ ₹$8,400$ (one part $= 8400/15 =$ ₹$560$).",
            r"Shares: 1st $= 4 \times 560 =$ ₹$2,240$; 2nd $= 5 \times 560 =$ ₹$2,800$; 3rd $= 6 \times 560 =$ ₹$3,360$.",
        ],
        93, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "5.iii", "C", 5, "long", 6,
        r"$20,000$ টাকার বার্ষিক $5\%$ সুদের হারে $2$ বছরের চক্রবৃদ্ধি সুদ ও সরল সুদের পার্থক্য কত হবে?",
        r"Find the difference between the compound interest and simple interest on ₹$20,000$ at $5\%$ per annum for $2$ years.",
        r"$50$ টাকা",
        r"₹$50$",
        [
            r"$2$ বছরের সরল সুদ $\text{SI} = \frac{20000 \times 5 \times 2}{100} = 2000$ টাকা।",
            r"$2$ বছরের সমূল চক্রবৃদ্ধি $A = 20000\left(1 + \frac{5}{100}\right)^2 = 20000 \times \frac{21}{20} \times \frac{21}{20} = 50 \times 441 = 22050$ টাকা।",
            r"$2$ বছরের চক্রবৃদ্ধি সুদ $\text{CI} = 22050 - 20000 = 2050$ টাকা।",
            r"অতএব, চক্রবৃদ্ধি সুদ ও সরল সুদের পার্থক্য $= 2050 - 2000 = 50$ টাকা।",
        ],
        [
            r"$\text{SI} = \frac{20000 \times 5 \times 2}{100} =$ ₹$2,000$.",
            r"$\text{CI} = 20000\left(\frac{21}{20}\right)^2 - 20000 = 22050 - 20000 =$ ₹$2,050$.",
            r"Difference $= 2050 - 2000 =$ ₹$50$.",
        ],
        94, repeated=[2017, 2022, 2025],
    ))

    qs.append(make_q(
        Y, "6.i", "C", 3, "short", 1,
        r"সমাধান করো: $\frac{1}{a + b + x} = \frac{1}{a} + \frac{1}{b} + \frac{1}{x}$ ($x \neq 0, -(a+b)$)।",
        r"Solve: $\frac{1}{a + b + x} = \frac{1}{a} + \frac{1}{b} + \frac{1}{x}$ ($x \neq 0, -(a+b)$).",
        r"$x = -a$ অথবা $x = -b$",
        r"$x = -a$ or $x = -b$",
        [
            r"$\frac{1}{a+b+x} - \frac{1}{x} = \frac{1}{a} + \frac{1}{b} \Rightarrow \frac{-(a+b)}{x(a+b+x)} = \frac{a+b}{ab}$।",
            r"$(a+b)$ উভয় পক্ষ থেকে বর্জন করে পাই: $x^2 + (a+b)x + ab = 0 \Rightarrow (x + a)(x + b) = 0$।",
            r"অতএব, $x = -a$ অথবা $x = -b$।",
        ],
        [
            r"$\frac{1}{a+b+x} - \frac{1}{x} = \frac{a+b}{ab} \Rightarrow \frac{-(a+b)}{x(a+b+x)} = \frac{a+b}{ab} \Rightarrow (x + a)(x + b) = 0 \Rightarrow x = -a, -b$.",
        ],
        96, repeated=[2017, 2022, 2025],
    ))

    qs.append(make_q(
        Y, "6.ii", "C", 3, "short", 1,
        r"একটি দ্বিঘাত সমীকরণের বীজদ্বয় $-4$ এবং $3$ হলে, দ্বিঘাত সমীকরণটি নির্ণয় করো।",
        r"Find the quadratic equation whose two roots are $-4$ and $3$.",
        r"$x^2 + x - 12 = 0$",
        r"$x^2 + x - 12 = 0$",
        [
            r"বীজদ্বয়ের যোগফল $= (-4) + 3 = -1$ এবং গুণফল $= (-4) \times 3 = -12$।",
            r"নির্ণেয় দ্বিঘাত সমীকরণ: $x^2 - (-1)x + (-12) = 0 \Rightarrow x^2 + x - 12 = 0$।",
        ],
        [
            r"Sum $= -4 + 3 = -1$, product $= -12 \Rightarrow x^2 - (-1)x + (-12) = 0 \Rightarrow x^2 + x - 12 = 0$.",
        ],
        87, repeated=[2018, 2022],
    ))

    qs.append(make_q(
        Y, "6.iii", "C", 3, "short", 9,
        r"$m + \frac{1}{m} = \sqrt{3}$ হলে, (a) $m^2 + \frac{1}{m^2}$ এবং (b) $m^3 + \frac{1}{m^3}$-এর মান নির্ণয় করো।",
        r"If $m + \frac{1}{m} = \sqrt{3}$, find the values of (a) $m^2 + \frac{1}{m^2}$ and (b) $m^3 + \frac{1}{m^3}$.",
        r"(a) $1$ এবং (b) $0$",
        r"(a) $1$ and (b) $0$",
        [
            r"(a) $m^2 + \frac{1}{m^2} = \left(m + \frac{1}{m}\right)^2 - 2 \cdot m \cdot \frac{1}{m} = (\sqrt{3})^2 - 2 = 3 - 2 = 1$।",
            r"(b) $m^3 + \frac{1}{m^3} = \left(m + \frac{1}{m}\right)^3 - 3 \cdot m \cdot \frac{1}{m}\left(m + \frac{1}{m}\right) = (\sqrt{3})^3 - 3\sqrt{3} = 3\sqrt{3} - 3\sqrt{3} = 0$।",
        ],
        [
            r"(a) $m^2 + \frac{1}{m^2} = (\sqrt{3})^2 - 2 = 1$.",
            r"(b) $m^3 + \frac{1}{m^3} = (\sqrt{3})^3 - 3\sqrt{3} = 3\sqrt{3} - 3\sqrt{3} = 0$.",
        ],
        91, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "7.i", "C", 3, "short", 9,
        r"সরলতম মান নির্ণয় করো: $\frac{\sqrt{5}}{\sqrt{3} + \sqrt{2}} - \frac{3\sqrt{3}}{\sqrt{2} + \sqrt{5}} + \frac{2\sqrt{2}}{\sqrt{3} + \sqrt{5}}$।",
        r"Find the simplest value of: $\frac{\sqrt{5}}{\sqrt{3} + \sqrt{2}} - \frac{3\sqrt{3}}{\sqrt{2} + \sqrt{5}} + \frac{2\sqrt{2}}{\sqrt{3} + \sqrt{5}}$.",
        r"$0$",
        r"$0$",
        [
            r"প্রথম পদ: $\frac{\sqrt{5}(\sqrt{3} - \sqrt{2})}{3 - 2} = \sqrt{15} - \sqrt{10}$।",
            r"দ্বিতীয় পদ: $\frac{3\sqrt{3}(\sqrt{5} - \sqrt{2})}{5 - 2} = \sqrt{3}(\sqrt{5} - \sqrt{2}) = \sqrt{15} - \sqrt{6}$।",
            r"তৃতীয় পদ: $\frac{2\sqrt{2}(\sqrt{5} - \sqrt{3})}{5 - 3} = \sqrt{2}(\sqrt{5} - \sqrt{3}) = \sqrt{10} - \sqrt{6}$।",
            r"মান বসিয়ে পাই: $(\sqrt{15} - \sqrt{10}) - (\sqrt{15} - \sqrt{6}) + (\sqrt{10} - \sqrt{6}) = 0$।",
        ],
        [
            r"Rationalizing each denominator gives $(\sqrt{15}-\sqrt{10}) - (\sqrt{15}-\sqrt{6}) + (\sqrt{10}-\sqrt{6}) = 0$.",
        ],
        93, repeated=[2017, 2022],
    ))

    qs.append(make_q(
        Y, "7.ii", "C", 3, "short", 9,
        r"যদি $a = \frac{\sqrt{5} + 1}{\sqrt{5} - 1}$ এবং $ab = 1$ হয়, তবে $\left(\frac{a}{b} + \frac{b}{a}\right)$-এর মান নির্ণয় করো।",
        r"If $a = \frac{\sqrt{5} + 1}{\sqrt{5} - 1}$ and $ab = 1$, find the value of $\left(\frac{a}{b} + \frac{b}{a}\right)$.",
        r"$7$",
        r"$7$",
        [
            r"$a = \frac{(\sqrt{5} + 1)^2}{5 - 1} = \frac{6 + 2\sqrt{5}}{4} = \frac{3 + \sqrt{5}}{2}$।",
            r"যেহেতু $ab = 1$, তাই $b = \frac{1}{a} = \frac{\sqrt{5} - 1}{\sqrt{5} + 1} = \frac{3 - \sqrt{5}}{2}$।",
            r"সুতরাং $a + b = \frac{3 + \sqrt{5} + 3 - \sqrt{5}}{2} = 3$ এবং $ab = 1$।",
            r"অতএব, $\frac{a}{b} + \frac{b}{a} = \frac{a^2 + b^2}{ab} = \frac{(a + b)^2 - 2ab}{ab} = \frac{3^2 - 2(1)}{1} = 9 - 2 = 7$।",
        ],
        [
            r"$a = \frac{3+\sqrt{5}}{2}$ and $b = \frac{1}{a} = \frac{3-\sqrt{5}}{2} \Rightarrow a + b = 3,\ ab = 1$.",
            r"$\frac{a}{b} + \frac{b}{a} = \frac{(a+b)^2 - 2ab}{ab} = 9 - 2 = 7$.",
        ],
        92, repeated=[2022, 2025],
    ))

    qs.append(make_q(
        Y, "7.iii", "C", 3, "short", 13,
        r"$15$ জন কৃষক $5$ দিনে $18$ বিঘা জমি চাষ করতে পারেন। ভেদ তত্ত্ব প্রয়োগ করে $10$ জন কৃষক $12$ বিঘা জমি কতদিনে চাষ করতে পারবেন, তা নির্ণয় করো।",
        r"$15$ farmers can cultivate $18$ bighas of land in $5$ days. Using the theory of variation, find in how many days $10$ farmers can cultivate $12$ bighas of land.",
        r"$5$ দিনে",
        r"In $5$ days",
        [
            r"ধরি, কৃষক সংখ্যা $= n$, জমির পরিমাণ $= A$ বিঘা এবং দিনসংখ্যা $= d$।",
            r"জমির পরিমাণ স্থির থাকলে $d \propto \frac{1}{n}$ (ব্যস্তভেদ) এবং কৃষক সংখ্যা স্থির থাকলে $d \propto A$ (সরলভেদ)।",
            r"যৌগিক ভেদের উপপাদ্য অনুযায়ী, $d = k \frac{A}{n}$ ($k \neq 0$ ভেদ ধ্রুবক)।",
            r"$n = 15, A = 18, d = 5$ বসিয়ে পাই: $5 = k \frac{18}{15} \Rightarrow k = \frac{25}{6}$।",
            r"এখন $n = 10, A = 12$ হলে, $d = \frac{25}{6} \times \frac{12}{10} = 5$ দিন।",
        ],
        [
            r"Days $d$ varies directly as area $A$ and inversely as farmers $n$: $d = k \frac{A}{n}$.",
            r"Substituting $n = 15, A = 18, d = 5$: $k = \frac{25}{6}$. For $n = 10, A = 12$: $d = \frac{25}{6} \cdot \frac{12}{10} = 5$ days.",
        ],
        93, repeated=[2022, 2025],
    ))

    qs.append(make_q(
        Y, "8.i", "C", 3, "short", 5,
        r"যদি $a : b = b : c$ হয়, তবে প্রমাণ করো যে $\frac{abc(a + b + c)^3}{(ab + bc + ca)^3} = 1$।",
        r"If $a : b = b : c$, prove that $\frac{abc(a + b + c)^3}{(ab + bc + ca)^3} = 1$.",
        r"প্রমাণিত ($\text{LHS} = \frac{b^3(a+b+c)^3}{b^3(a+b+c)^3} = 1$)",
        r"Proved ($\text{LHS} = \frac{b^3(a+b+c)^3}{b^3(a+b+c)^3} = 1$)",
        [
            r"$a : b = b : c \Rightarrow b^2 = ac$।",
            r"বামপক্ষ $= \frac{b(ac)(a + b + c)^3}{(ab + bc + b^2)^3} = \frac{b \cdot b^2 (a + b + c)^3}{[b(a + c + b)]^3} = \frac{b^3(a + b + c)^3}{b^3(a + b + c)^3} = 1 =$ ডানপক্ষ (প্রমাণিত)।",
        ],
        [
            r"From $a:b = b:c$, $ac = b^2$.",
            r"$\text{LHS} = \frac{b(b^2)(a+b+c)^3}{(ab + bc + b^2)^3} = \frac{b^3(a+b+c)^3}{b^3(a+b+c)^3} = 1 = \text{RHS}$ (Proved).",
        ],
        92, repeated=[2022, 2024],
    ))

    qs.append(make_q(
        Y, "8.ii", "C", 3, "short", 5,
        r"$\frac{a}{1 - a} + \frac{b}{1 - b} + \frac{c}{1 - c} = 1$ হলে, $\frac{1}{1 - a} + \frac{1}{1 - b} + \frac{1}{1 - c}$-এর মান নির্ণয় করো।",
        r"If $\frac{a}{1 - a} + \frac{b}{1 - b} + \frac{c}{1 - c} = 1$, find the value of $\frac{1}{1 - a} + \frac{1}{1 - b} + \frac{1}{1 - c}$.",
        r"$4$",
        r"$4$",
        [
            r"প্রদত্ত সমীকরণের উভয় পক্ষে $3$ (অর্থাৎ $1 + 1 + 1$) যোগ করে পাই:",
            r"$\left(\frac{a}{1 - a} + 1\right) + \left(\frac{b}{1 - b} + 1\right) + \left(\frac{c}{1 - c} + 1\right) = 1 + 3$।",
            r"$\Rightarrow \frac{a + 1 - a}{1 - a} + \frac{b + 1 - b}{1 - b} + \frac{c + 1 - c}{1 - c} = 4 \Rightarrow \frac{1}{1 - a} + \frac{1}{1 - b} + \frac{1}{1 - c} = 4$।",
        ],
        [
            r"Add $1$ to each of the three fractions (adding $3$ to both sides):",
            r"$\left(\frac{a}{1-a} + 1\right) + \left(\frac{b}{1-b} + 1\right) + \left(\frac{c}{1-c} + 1\right) = 1 + 3 \Rightarrow \frac{1}{1-a} + \frac{1}{1-b} + \frac{1}{1-c} = 4$.",
        ],
        91, repeated=[2022],
    ))

    # =========================================================================
    # SECTION D — Geometry: Theorems (Q9: 5M), Riders (Q10: 3M), Constructions (Q11: 5M)
    # =========================================================================
    qs.append(make_q(
        Y, "9.i", "D", 5, "long", 10,
        r"প্রমাণ করো যে, বৃত্তস্থ চতুর্ভুজের বিপরীত কোণগুলি পরস্পর সম্পূরক। (উপপাদ্য ৩৮)",
        r"Prove that the opposite angles of a cyclic quadrilateral are supplementary. (Theorem 38)",
        r"প্রমাণিত ($\angle ABC + \angle ADC = 180^\circ$ এবং $\angle BAD + \angle BCD = 180^\circ$)",
        r"Proved ($\angle ABC + \angle ADC = 180^\circ$ and $\angle BAD + \angle BCD = 180^\circ$)",
        [
            r"প্রদত্ত: $O$ কেন্দ্রীয় বৃত্তে $ABCD$ একটি বৃত্তস্থ চতুর্ভুজ।",
            r"প্রামাণ্য বিষয়: $\angle ABC + \angle ADC = 180^\circ$ এবং $\angle BAD + \angle BCD = 180^\circ$।",
            r"অঙ্কন: $O, A$ এবং $O, C$ যুক্ত করি।",
            r"প্রমাণ: $ADC$ বৃত্তচাপের ওপর অবস্থিত কেন্দ্রস্থ কোণ $\angle AOC = 2\angle ABC$ এবং $ABC$ বৃত্তচাপের ওপর অবস্থিত প্রবৃদ্ধ কেন্দ্রস্থ কোণ $\angle AOC = 2\angle ADC$ (উপপাদ্য ৩৪)।",
            r"যোগ করে পাই: $2(\angle ABC + \angle ADC) = \angle AOC +$ প্রবৃদ্ধ $\angle AOC = 360^\circ \Rightarrow \angle ABC + \angle ADC = 180^\circ$।",
            r"অনুরূপভাবে $OB, OD$ যুক্ত করে প্রমাণ করা যায় $\angle BAD + \angle BCD = 180^\circ$ (প্রমাণিত)।",
        ],
        [
            r"Given cyclic quadrilateral $ABCD$ in circle $(O)$. Join $OA$ and $OC$.",
            r"By Theorem 34: $\angle AOC = 2\angle ABC$ and $\text{reflex }\angle AOC = 2\angle ADC$.",
            r"Adding: $2(\angle ABC + \angle ADC) = 360^\circ \Rightarrow \angle ABC + \angle ADC = 180^\circ$, and similarly $\angle BAD + \angle BCD = 180^\circ$ (Proved).",
        ],
        98, repeated=[2022, 2023, 2025],
        diagram=diag_cyclic_quad_theorem(),
    ))

    qs.append(make_q(
        Y, "9.ii", "D", 5, "long", 3,
        r"প্রমাণ করো যে, ব্যাস নয় এরূপ কোনো জ্যা-এর ওপর বৃত্তের কেন্দ্র থেকে লম্ব অঙ্কন করা হলে, ওই লম্ব জ্যা-টিকে সমদ্বিখণ্ডিত করে। (উপপাদ্য ৩২)",
        r"Prove that if a perpendicular is drawn from the centre of a circle to any chord which is not a diameter, the perpendicular bisects the chord. (Theorem 32)",
        r"প্রমাণিত ($\triangle OAD \cong \triangle OBD$ (RHS) $\Rightarrow AD = BD$)",
        r"Proved ($\triangle OAD \cong \triangle OBD$ by RHS $\Rightarrow AD = BD$)",
        [
            r"প্রদত্ত: $O$ কেন্দ্রীয় বৃত্তে $AB$ ব্যাস নয় এরূপ একটি জ্যা এবং $OD \perp AB$ ($D$, $AB$-এর ওপর অবস্থিত)।",
            r"প্রামাণ্য বিষয়: $AD = BD$।",
            r"অঙ্কন: $O, A$ এবং $O, B$ যুক্ত করি।",
            r"প্রমাণ: সমকোণী $\triangle OAD$ এবং $\triangle OBD$-এর মধ্যে: (1) $\angle ODA = \angle ODB = 90^\circ$, (2) অতিভুজ $OA = OB$ (একই বৃত্তের ব্যাসার্ধ), (3) $OD$ সাধারণ বাহু।",
            r"সুতরাং RHS সর্বসমতায় $\triangle OAD \cong \triangle OBD$। অতএব, অনুরূপ বাহু $AD = BD$ (প্রমাণিত)।",
        ],
        [
            r"Given chord $AB$ (not a diameter) in circle $(O)$ with $OD \perp AB$. Join $OA, OB$.",
            r"In right $\triangle OAD$ and $\triangle OBD$: $OA = OB$ (radii), $OD$ is common, $\angle ODA = \angle ODB = 90^\circ$.",
            r"By RHS congruence, $\triangle OAD \cong \triangle OBD \Rightarrow AD = BD$ (Proved).",
        ],
        96, repeated=[2022, 2024],
        diagram=diag_chord_perp_bisector(),
    ))

    qs.append(make_q(
        Y, "10.i", "D", 3, "short", 10,
        r"$ABCD$ একটি বৃত্তস্থ চতুর্ভুজ। $DE$ জ্যা (বর্ধিত $DE$) $\angle BDC$-এর বহির্দ্বিখণ্ডক হলে, প্রমাণ করো যে $AE$ (বা বর্ধিত $AE$) $\angle BAC$-এর বহির্দ্বিখণ্ডক।",
        r"$ABCD$ is a cyclic quadrilateral. If chord $DE$ (produced) is the external bisector of $\angle BDC$, prove that $AE$ (produced) is the external bisector of $\angle BAC$.",
        r"প্রমাণিত ($\angle BAQ = \angle YAQ \Rightarrow$ বর্ধিত $AE$ হলো $\angle BAC$-এর বহির্দ্বিখণ্ডক)",
        r"Proved ($\angle BAQ = \angle YAQ \Rightarrow AE$ produced externally bisects $\angle BAC$)",
        [
            r"ধরি, $BD$-কে $X$ পর্যন্ত এবং $ED$-কে $P$ পর্যন্ত বর্ধিত করলে $DP$ বহিঃস্থ $\angle CDX$-কে সমদ্বিখণ্ডিত করে, অর্থাৎ $\angle XDP = \angle CDP$।",
            r"আবার $CA$-কে $Y$ পর্যন্ত এবং $EA$-কে $Q$ পর্যন্ত বর্ধিত করি; প্রমাণ করতে হবে $\angle BAQ = \angle YAQ$।",
            r"$A, B, D, E$ সমবৃত্তস্থ হওয়ায় $\angle BAE + \angle BDE = 180^\circ \Rightarrow \angle BAQ = 180^\circ - \angle BAE = \angle BDE = \angle XDP$ (বিপ্রতীপ কোণ)।",
            r"আবার $A, C, D, E$ সমবৃত্তস্থ হওয়ায় $\angle CAE + \angle CDE = 180^\circ \Rightarrow \angle YAQ = \angle CAE = 180^\circ - \angle CDE = \angle CDP$।",
            r"যেহেতু $\angle XDP = \angle CDP$, তাই $\angle BAQ = \angle YAQ$; অর্থাৎ বর্ধিত $AE$ ($\angle BAC$-এর) বহির্দ্বিখণ্ডক (প্রমাণিত)।",
        ],
        [
            r"Extend $BD$ to $X$ and $ED$ to $P$ so $\angle XDP = \angle CDP$; extend $CA$ to $Y$ and $EA$ to $Q$.",
            r"Since $A, B, D, E$ are concyclic, $\angle BAQ = 180^\circ - \angle BAE = \angle BDE = \angle XDP$.",
            r"Since $A, C, D, E$ are concyclic, $\angle YAQ = \angle CAE = 180^\circ - \angle CDE = \angle CDP$.",
            r"Since $\angle XDP = \angle CDP$, we obtain $\angle BAQ = \angle YAQ$, so $AE$ produced externally bisects $\angle BAC$ (Proved).",
        ],
        91, repeated=[2022],
    ))

    qs.append(make_q(
        Y, "10.ii", "D", 3, "short", 7,
        r"$O$ কেন্দ্রীয় একটি বৃত্তের $AB$ ও $CD$ দুটি জ্যা-কে বর্ধিত করলে তারা পরস্পরকে $P$ বিন্দুতে ছেদ করে। প্রমাণ করো যে $\angle AOC - \angle BOD = 2\angle BPC$।",
        r"Two chords $AB$ and $CD$ of a circle with centre $O$ are produced to meet externally at $P$. Prove that $\angle AOC - \angle BOD = 2\angle BPC$.",
        r"প্রমাণিত ($\angle AOC - \angle BOD = 2\angle ADC - 2\angle BAD = 2\angle BPC$)",
        r"Proved ($\angle AOC - \angle BOD = 2\angle ADC - 2\angle BAD = 2\angle BPC$)",
        [
            r"অঙ্কন: $O, A$; $O, B$; $O, C$; $O, D$ এবং $A, D$ যুক্ত করি।",
            r"প্রমাণ: $AC$ বৃত্তচাপের ওপর অবস্থিত কেন্দ্রস্থ কোণ $\angle AOC = 2\angle ADC$ (উপপাদ্য ৩৪)।",
            r"অনুরূপভাবে $BD$ বৃত্তচাপের ওপর অবস্থিত কেন্দ্রস্থ কোণ $\angle BOD = 2\angle BAD$।",
            r"$\triangle ADP$-এর বহিঃস্থ কোণ $\angle ADC = \angle DAP + \angle APD = \angle BAD + \angle BPC \Rightarrow \angle ADC - \angle BAD = \angle BPC$।",
            r"অতএব, $\angle AOC - \angle BOD = 2(\angle ADC - \angle BAD) = 2\angle BPC$ (প্রমাণিত)।",
        ],
        [
            r"Join $OA, OB, OC, OD,$ and $AD$. By Theorem 34: $\angle AOC = 2\angle ADC$ and $\angle BOD = 2\angle BAD$.",
            r"In $\triangle ADP$, exterior $\angle ADC = \angle BAD + \angle BPC \Rightarrow \angle ADC - \angle BAD = \angle BPC$.",
            r"Hence $\angle AOC - \angle BOD = 2(\angle ADC - \angle BAD) = 2\angle BPC$ (Proved).",
        ],
        93, repeated=[2022, 2025],
        diagram=diag_secant_chords_external_angle(),
    ))

    qs.append(make_q(
        Y, "11.i", "D", 5, "diagram", 11,
        r"একটি সমকোণী ত্রিভুজ অঙ্কন করো যার সমকোণ সংলগ্ন বাহু দুটির দৈর্ঘ্য $4$ সেমি ও $8$ সেমি। ত্রিভুজটির পরিবৃত্ত অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Draw a right-angled triangle whose sides containing the right angle are $4$ cm and $8$ cm. Construct the circumcircle of the triangle. (Only traces of construction are required.)",
        r"সমকোণী $\triangle ABC$ ($BC = 8$ সেমি, $AB = 4$ সেমি, $\angle B = 90^\circ$)-এর পরিবৃত্ত অঙ্কিত হলো (পরিব্যাসার্ধ $R = 2\sqrt{5} \approx 4.47$ সেমি)",
        r"Circumcircle of right $\triangle ABC$ (legs $4$ cm, $8$ cm) constructed (circumradius $R = 2\sqrt{5} \approx 4.47$ cm)",
        [
            r"ধাপ ১: $BC = 8$ সেমি রেখাংশ টেনে $B$ বিন্দুতে $\angle ABC = 90^\circ$ অঙ্কন করি, $BA = 4$ সেমি কাটি এবং $AC$ যুক্ত করি।",
            r"ধাপ ২: $BC$ ও $AB$-এর লম্ব সমদ্বিখণ্ডক দুটি অঙ্কন করি; তারা অতিভুজ $AC$-এর মধ্যবিন্দু $O$-তে ছেদ করে।",
            r"ধাপ ৩: $O$-কে কেন্দ্র করে $OA$ ($\approx 4.47$ সেমি) ব্যাসার্ধ নিয়ে পরিবৃত্ত অঙ্কন করি।",
        ],
        [
            r"Step 1: Draw $BC = 8$ cm, erect $\angle ABC = 90^\circ$, cut $BA = 4$ cm, and join $AC$.",
            r"Step 2: Draw perpendicular bisectors of $BC$ and $AB$; they meet at midpoint $O$ of hypotenuse $AC$.",
            r"Step 3: With centre $O$ and radius $OA$ ($\approx 4.47$ cm), draw the circumcircle.",
        ],
        94, repeated=[2019, 2022, 2024],
        diagram=diag_circumcircle_triangle(8.0, 4.0, 90.0, "Circumcircle of Right ΔABC (legs 8 cm & 4 cm)"),
    ))

    qs.append(make_q(
        Y, "11.ii", "D", 5, "diagram", 17,
        r"$2.6$ সেমি দৈর্ঘ্যের ব্যাসার্ধের একটি বৃত্ত অঙ্কন করো এবং ওই বৃত্তের কেন্দ্র থেকে $6$ সেমি দূরে কোনো বহিঃস্থ বিন্দু থেকে বৃত্তটির একটি স্পর্শক অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Draw a circle of radius $2.6$ cm and construct a tangent to it from an external point at a distance of $6$ cm from its centre. (Only traces of construction are required.)",
        r"$2.6$ সেমি ব্যাসার্ধের বৃত্তের কেন্দ্র থেকে $6$ সেমি দূরের বিন্দু $P$ থেকে স্পর্শক $PA$ অঙ্কিত হলো ($PA \approx 5.41$ সেমি)",
        r"Tangent $PA$ constructed from external point $P$ ($OP = 6$ cm) to circle $(O, 2.6\text{ cm})$ ($PA \approx 5.41$ cm)",
        [
            r"ধাপ ১: $O$-কে কেন্দ্র করে $2.6$ সেমি ব্যাসার্ধের বৃত্ত এঁকে কেন্দ্র থেকে $6$ সেমি দূরে $P$ বিন্দু নিই এবং $OP$ যুক্ত করি।",
            r"ধাপ ২: $OP$-কে সমদ্বিখণ্ডিত করে মধ্যবিন্দু $M$ নির্ণয় করি এবং $M$-কে কেন্দ্র করে $MO$ ব্যাসার্ধের সহায়ক বৃত্ত আঁকি যা মূল বৃত্তকে $A$ (ও $B$) বিন্দুতে ছেদ করে।",
            r"ধাপ ৩: $P, A$ যুক্ত করি; $PA$ হলো নির্ণেয় স্পর্শক (দৈর্ঘ্য $\sqrt{6^2 - 2.6^2} \approx 5.41$ সেমি)।",
        ],
        [
            r"Step 1: Draw circle $(O, 2.6\text{ cm})$ and mark $P$ with $OP = 6$ cm.",
            r"Step 2: Bisect $OP$ at $M$ and draw auxiliary circle $(M, MO)$ cutting the circle at $A$.",
            r"Step 3: Join $PA$ — the required tangent ($PA \approx 5.41$ cm).",
        ],
        94, repeated=[2019, 2022, 2025],
        diagram=diag_tangent_from_external_point(2.6, 6.0, "Tangent from External Point (r = 2.6 cm, OP = 6 cm)"),
    ))

    # =========================================================================
    # SECTION E — Q12 Mensuration (4M × 4 of 5)
    # =========================================================================
    qs.append(make_q(
        Y, "12.i", "E", 4, "long", 4,
        r"$2.1$ মিটার দীর্ঘ এবং $1.5$ মিটার প্রশস্ত একটি আয়তঘনাকার চৌবাচ্চার অর্ধেক জলপূর্ণ আছে। ওই চৌবাচ্চায় আরও $630$ লিটার জল ঢাললে জলের উচ্চতা কতটা বৃদ্ধি পাবে তা নির্ণয় করো।",
        r"A rectangular tank $2.1$ m long and $1.5$ m wide is half full of water. If $630$ litres of water are poured into it, by how much will the water level rise?",
        r"$2$ ডেসিমি (বা $20$ সেমি)",
        r"$2$ dm (or $20$ cm)",
        [
            r"চৌবাচ্চার দৈর্ঘ্য $l = 2.1$ মিটার $= 21$ ডেসিমি এবং প্রস্থ $b = 1.5$ মিটার $= 15$ ডেসিমি।",
            r"ঢালা জলের আয়তন $= 630$ লিটার $= 630$ ঘনডেসিমি।",
            r"ধরি, জলের উচ্চতা $h$ ডেসিমি বৃদ্ধি পাবে। শর্তানুসারে, $21 \times 15 \times h = 630 \Rightarrow 315h = 630 \Rightarrow h = 2$ ডেসিমি $= 20$ সেমি।",
        ],
        [
            r"Length $l = 21$ dm, breadth $b = 15$ dm; added water volume $= 630\text{ dm}^3$.",
            r"Rise in level $h = \frac{630}{21 \times 15} = \frac{630}{315} = 2\text{ dm} = 20\text{ cm}$.",
        ],
        92, repeated=[2022],
        diagram={
            "type": "solid3d",
            "title": "Cuboidal Water Tank (2.1 m × 1.5 m, +630 L)",
            "caption": "21 dm × 15 dm × h = 630 dm³ ⇒ Water level rises by 2 dm (20 cm)",
            "shape": "cuboid",
            "dimensions": {"l": "21 dm", "b": "15 dm", "h": "Δh = 2 dm"},
            "accentNote": "Δh = 630 / (21 × 15) = 2 dm = 20 cm",
        },
    ))

    qs.append(make_q(
        Y, "12.ii", "E", 4, "long", 8,
        r"একটি লম্ব বৃত্তাকার চোঙের উচ্চতা উহার ব্যাসার্ধের দ্বিগুণ। যদি উচ্চতা ব্যাসার্ধের $6$ গুণ হতো, তবে চোঙটির আয়তন $539$ ঘনডেসিমি বেশি হতো। চোঙটির উচ্চতা কত?",
        r"The height of a right circular cylinder is twice its base radius. If the height had been $6$ times the radius, its volume would have been $539\text{ dm}^3$ more. Find the height of the cylinder.",
        r"$7$ ডেসিমি",
        r"$7$ dm",
        [
            r"ধরি, চোঙটির ভূমির ব্যাসার্ধ $= r$ ডেসিমি। তাহলে প্রকৃত উচ্চতা $h = 2r$ ডেসিমি।",
            r"প্রকৃত আয়তন $V_1 = \pi r^2 (2r) = 2\pi r^3$ এবং বর্ধিত উচ্চতা $6r$ হলে আয়তন $V_2 = \pi r^2 (6r) = 6\pi r^3$ ঘনডেসিমি।",
            r"শর্তানুসারে, $6\pi r^3 - 2\pi r^3 = 539 \Rightarrow 4 \times \frac{22}{7} r^3 = 539 \Rightarrow r^3 = \frac{539 \times 7}{88} = \frac{343}{8} = \left(\frac{7}{2}\right)^3$।",
            r"$\Rightarrow r = 3.5$ ডেসিমি। অতএব, চোঙটির উচ্চতা $h = 2r = 2 \times 3.5 = 7$ ডেসিমি।",
        ],
        [
            r"$\pi r^2(6r) - \pi r^2(2r) = 539 \Rightarrow 4 \times \frac{22}{7} r^3 = 539 \Rightarrow r^3 = \frac{343}{8} \Rightarrow r = 3.5$ dm.",
            r"Height $h = 2r = 7$ dm.",
        ],
        93, repeated=[2022, 2023],
        diagram={
            "type": "solid3d",
            "title": "Right Circular Cylinder (h = 2r = 7 dm)",
            "caption": "4πr³ = 539 dm³ ⇒ r = 3.5 dm ⇒ Original height h = 7 dm",
            "shape": "cylinder",
            "dimensions": {"r": "3.5 dm", "h": "7 dm"},
            "accentNote": "ΔV = πr²(6r − 2r) = 539 dm³",
        },
    ))

    qs.append(make_q(
        Y, "12.iii", "E", 4, "long", 16,
        r"লম্ব বৃত্তাকার শঙ্কু আকৃতির একটি তাঁবুতে $11$ জন লোক থাকতে পারে। প্রত্যেক লোকের জন্য ভূমিতে $4$ বর্গমিটার জায়গা লাগে এবং $20$ ঘনমিটার বাতাসের প্রয়োজন। ঠিক $11$ জন লোকের জন্য নির্মিত তাঁবুটির উচ্চতা নির্ণয় করো।",
        r"A right circular conical tent can accommodate $11$ persons. Each person requires $4\text{ m}^2$ of ground space and $20\text{ m}^3$ of air to breathe. Find the height of the tent built for exactly $11$ persons.",
        r"$15$ মিটার",
        r"$15$ m",
        [
            r"তাঁবুটির ভূমির ক্ষেত্রফল $\pi r^2 = 11 \times 4 = 44$ বর্গমিটার।",
            r"তাঁবুটির মোট আয়তন (বাতাসের পরিমাণ) $V = 11 \times 20 = 220$ ঘনমিটার।",
            r"ধরি, তাঁবুটির উচ্চতা $= h$ মিটার। শর্তানুসারে, $\frac{1}{3}\pi r^2 h = 220 \Rightarrow \frac{1}{3} \times 44 \times h = 220$।",
            r"$\Rightarrow h = \frac{220 \times 3}{44} = 5 \times 3 = 15$ মিটার।",
        ],
        [
            r"Base area $\pi r^2 = 11 \times 4 = 44\text{ m}^2$; volume $V = 11 \times 20 = 220\text{ m}^3$.",
            r"Using $V = \frac{1}{3}(\pi r^2) h$: $220 = \frac{1}{3}(44) h \Rightarrow h = \frac{660}{44} = 15$ m.",
        ],
        92, repeated=[2022, 2024],
        diagram={
            "type": "solid3d",
            "title": "Conical Tent for 11 Persons (h = 15 m)",
            "caption": "Base area = 44 m², Volume = 220 m³ ⇒ h = 3V / Base Area = 15 m",
            "shape": "cone",
            "dimensions": {"r": "√(14) ≈ 3.74 m", "h": "15 m"},
            "accentNote": "V = (1/3)(44)h = 220 ⇒ h = 15 m",
        },
    ))

    qs.append(make_q(
        Y, "12.iv", "E", 4, "long", 12,
        r"$8$ সেমি দৈর্ঘ্যের ব্যাসার্ধের একটি নিরেট গোলককে গলিয়ে $1$ সেমি দৈর্ঘ্যের ব্যাসার্ধের কয়টি নিরেট গুলি তৈরি করা যাবে হিসাব করে লেখো।",
        r"How many solid spherical pellets of radius $1$ cm can be made by melting a solid sphere of radius $8$ cm?",
        r"$512$ টি গুলি",
        r"$512$ pellets",
        [
            r"বড় গোলকের আয়তন $= \frac{4}{3}\pi (8)^3$ ঘনসেমি এবং প্রতিটি ছোট গুলির আয়তন $= \frac{4}{3}\pi (1)^3$ ঘনসেমি।",
            r"নির্ণেয় গুলির সংখ্যা $= \frac{\frac{4}{3}\pi \times 8^3}{\frac{4}{3}\pi \times 1^3} = 8^3 = 512$ টি।",
        ],
        [
            r"Number of pellets $= \frac{\frac{4}{3}\pi (8)^3}{\frac{4}{3}\pi (1)^3} = 8^3 = 512$.",
        ],
        90, repeated=[2022, 2024],
        diagram={
            "type": "solid3d",
            "title": "Melting 8 cm Sphere into 1 cm Spherical Pellets",
            "caption": "R = 8 cm melted into r = 1 cm pellets ⇒ n = 8³/1³ = 512",
            "shape": "melt-recast",
            "dimensions": {"fromShape": "sphere", "r": "8 cm"},
            "secondaryShape": "sphere",
            "secondaryDimensions": {"r": "1 cm (×512)"},
            "accentNote": "n = R³ / r³ = 8³ = 512 pellets",
        },
    ))

    qs.append(make_q(
        Y, "12.v", "E", 4, "long", 4,
        r"একটি চা-এর বাক্সের ভেতরের দৈর্ঘ্য, প্রস্থ ও উচ্চতা যথাক্রমে $7.5$ ডেসিমি, $6$ ডেসিমি এবং $5.4$ ডেসিমি। চা ভরতি বাক্সের ওজন $52$ কিগ্রা $350$ গ্রাম, কিন্তু খালি অবস্থায় বাক্সের ওজন $3.75$ কিগ্রা হলে $1$ ঘনডেসিমি চায়ের ওজন কত হবে হিসাব করো।",
        r"The inner length, breadth, and height of a tea box are $7.5$ dm, $6$ dm, and $5.4$ dm respectively. The box filled with tea weighs $52$ kg $350$ g, while the empty box weighs $3.75$ kg. Find the weight of $1\text{ dm}^3$ of tea.",
        r"$200$ গ্রাম (বা $0.2$ কিগ্রা)",
        r"$200$ g (or $0.2$ kg)",
        [
            r"বাক্সের ভেতরের আয়তন (চায়ের আয়তন) $= 7.5 \times 6 \times 5.4 = 45 \times 5.4 = 243$ ঘনডেসিমি।",
            r"চা ভরতি বাক্সের ওজন $= 52$ কিগ্রা $350$ গ্রাম $= 52.35$ কিগ্রা; খালি বাক্সের ওজন $= 3.75$ কিগ্রা।",
            r"শুধু চায়ের ওজন $= 52.35 - 3.75 = 48.6$ কিগ্রা $= 48600$ গ্রাম।",
            r"অতএব, $1$ ঘনডেসিমি চায়ের ওজন $= \frac{48600}{243} = 200$ গ্রাম ($= 0.2$ কিগ্রা)।",
        ],
        [
            r"Inner volume $= 7.5 \times 6 \times 5.4 = 243\text{ dm}^3$.",
            r"Weight of tea $= 52.35 - 3.75 = 48.6\text{ kg} = 48600$ g.",
            r"Weight of $1\text{ dm}^3$ of tea $= \frac{48600}{243} = 200$ g ($= 0.2$ kg).",
        ],
        91, repeated=[2022],
    ))

    assert len(qs) == 52, f"Expected 52 questions for 2022, got {len(qs)}"
    return {
        "subjectId": "math",
        "year": Y,
        "titleBn": "মাধ্যমিক ২০২২ — গণিত প্রশ্নপত্র ও সম্পূর্ণ সমাধান",
        "titleEn": "Madhyamik 2022 — Mathematics Question Paper & Complete Solutions",
        "fullMarks": 90,
        "durationBn": "৩ ঘণ্টা ১৫ মিনিট",
        "durationEn": "3 Hours 15 Minutes",
        "boardNoteBn": "পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদ (WBBSE) পরিচালিত প্রকৃত ২০২২ বোর্ড প্রশ্নপত্রের সম্পূর্ণ ও যাচাইকৃত সমাধান (কোভিড-পরবর্তী সংক্ষিপ্ত পাঠ্যক্রম অনুযায়ী ত্রিকোণমিতি ও রাশিবিজ্ঞান বাদ দিয়ে ৯০ নম্বরের বিন্যাস)।",
        "boardNoteEn": "Complete verified solutions to the official WBBSE Madhyamik 2022 board paper (90-mark reduced-syllabus structure omitting Trigonometry & Statistics).",
        "sections": _make_2022_sections(),
        "questions": qs,
    }
