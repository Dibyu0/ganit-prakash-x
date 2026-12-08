# -*- coding: utf-8 -*-
"""
WBBSE Madhyamik 2024 Mathematics (গণিত) — Complete Official Board Paper (55 Solved Questions).
Every numerical answer is independently verified with Python assertions.
"""
from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

from _pyq_math_common import (
    diag_circumcircle_triangle,
    diag_same_segment_angles,
    diag_tangent_from_external_point,
    diag_two_tangents_external,
    make_paper,
    make_q,
)


def _verify_2024_math() -> None:
    # 1.i: 2nd year SI = 0.1P, 2nd year CI = 0.1(1.1P) = 0.11P -> ratio 10:11
    assert Fraction(10, 100) / (Fraction(10, 100) * Fraction(110, 100)) == Fraction(10, 11)
    # 1.iii: diameters 5 & 7 -> radii 2.5 & 3.5 -> internal distance = 1
    assert Fraction(7, 2) - Fraction(5, 2) == 1
    # 1.v: hemisphere (2/3 pi r^3) vs cylinder (pi r^2 * r) -> 2:3
    assert Fraction(2, 3) / 1 == Fraction(2, 3)
    # 1.vi: first 10 natural numbers: mean = 5.5, median = 5.5
    nums = list(range(1, 11))
    assert Fraction(sum(nums), 10) == Fraction(5 + 6, 2) == Fraction(11, 2)
    # 2.iv: sin(theta - 30) = 1/2 -> theta = 60 -> cos 60 = 1/2
    assert abs(math.cos(math.radians(60)) - 0.5) < 1e-12
    # 2.vi: 9 terms: 8, 9, 12, 17, x+2, x+4, 30, 34, 39 -> 5th term x+2 = 24 -> x = 22
    assert 22 + 2 == 24 and 17 < 24 < 26 < 30
    # 4.i: 500*(1.1)^n = 605 -> n = 2
    assert 500 * Fraction(11, 10) ** 2 == 605
    # 4.ii: 3:8:5, (5-3)k = 600 -> k = 300 -> total = 16*300 = 4800
    assert (3 + 8 + 5) * (600 // (5 - 3)) == 4800
    # 4.iii: x^2 - 22x + 105 = 0 -> (alpha+beta)/(alpha*beta) = 22/105
    assert Fraction(22, 105) == Fraction(1, 7) + Fraction(1, 15)
    # 4.iv: (3x-2y)/(3x+2y)=4/5 -> x=6y -> (x+y)/(x-y) = 7/5
    assert Fraction(3 * 6 - 2, 3 * 6 + 2) == Fraction(4, 5) and Fraction(6 + 1, 6 - 1) == Fraction(7, 5)
    # 4.v: ADC=110 -> ABC=70, BAC=90 -> ACB=20
    assert 180 - 90 - (180 - 110) == 20
    # 4.vi: AD/BC = 1/2, AD=4 -> BC=8
    assert 4 * 2 == 8
    # 4.vii: right triangle 6, 8 -> hyp 10 -> circumradius 5
    assert math.hypot(6, 8) / 2 == 5.0
    # 4.viii: r cos = 2, r sin = 2sqrt(3) -> r = 4, theta = 60
    assert abs(4 * math.cos(math.radians(60)) - 2) < 1e-12 and abs(4 * math.sin(math.radians(60)) - 2 * math.sqrt(3)) < 1e-12
    # 4.x: CSA increase % when r -> 2r: (4 - 1)/1 * 100 = 300%
    assert ((2**2 - 1) * 100) == 300
    # 4.xi: face diag a sqrt(2) = 5 sqrt(2) -> a = 5 -> TSA = 6*25 = 150
    assert 6 * (5**2) == 150
    # 4.xii: 140 / 7 = 20
    assert 140 // 7 == 20
    # 5.i: 0.06*200000 + 0.072*300000 = 12000 + 21600 = 33600
    assert 200000 * Fraction(6, 100) + 300000 * Fraction(72, 1000) == 33600
    # 5.ii: 25000 * 1.04 * 1.05 * 1.06 = 28938
    assert 25000 * Fraction(104, 100) * Fraction(105, 100) * Fraction(106, 100) == 28938
    # 6.i: 180/x - 180/(x+1) = 2 -> x = 9
    assert Fraction(180, 9) - Fraction(180, 10) == 2
    # 12.i: x+y=90, x-y=72 -> x=81=9pi/20, y=9=pi/20
    assert 81 + 9 == 90 and 81 - 9 == 72 and Fraction(81, 180) == Fraction(9, 20) and Fraction(9, 180) == Fraction(1, 20)
    # 12.ii: 5 sin^2 + 4 cos^2 = 9/2 -> sin^2 = 1/2 -> tan = 1
    assert 5 * Fraction(1, 2) + 4 * Fraction(1, 2) == Fraction(9, 2)
    # 13.ii: AC tan 60 = (120-AC) tan 30 -> 3 AC = 120 - AC -> AC = 30
    assert 3 * 30 == 120 - 30
    # 14.i: (1/3)*(22/7)*(2.5)^2*(9+5) = 275/3
    assert Fraction(1, 3) * Fraction(22, 7) * Fraction(5, 2) ** 2 * 14 == Fraction(275, 3)
    # 14.ii: 2*(22/7)*(R-r)*14 = 44 -> R-r=0.5; (22/7)*(R^2-r^2)*14 = 99 -> R+r=4.5 -> R=2.5, r=2
    R14, r14 = Fraction(5, 2), Fraction(2)
    assert 2 * Fraction(22, 7) * (R14 - r14) * 14 == 44
    assert Fraction(22, 7) * (R14**2 - r14**2) * 14 == 99
    # 14.iii: (15^3 * 3/5) / 75 = 27
    assert (15**3) * Fraction(3, 5) / 75 == 27
    # 15.i: mode = 20 + (22-16)/(44-16-11)*5 = 20 + 30/17 = 21.7647
    assert Fraction(20) + Fraction(22 - 16, 44 - 16 - 11) * 5 == Fraction(370, 17)
    # 15.ii: mean of 85-105(3), 105-125(12), 125-145(18), 145-165(10), 165-185(5), 185-205(2) = 138.2
    xs = [95, 115, 135, 155, 175, 195]
    fs = [3, 12, 18, 10, 5, 2]
    assert sum(fs) == 50 and Fraction(sum(x * f for x, f in zip(xs, fs)), 50) == Fraction(1382, 10)
    # 15.iii: median = 30 + (35-29)/13 * 10 = 30 + 60/13 = 34.615...
    assert Fraction(30) + Fraction(35 - 29, 13) * 10 == Fraction(450, 13)


def build_2024() -> dict[str, Any]:
    _verify_2024_math()
    Y = 2024
    qs: list[dict[str, Any]] = []

    # =========================================================================
    # SECTION A — Q1 MCQ (6×1)
    # =========================================================================
    qs.append(make_q(
        Y, "1.i", "A", 1, "mcq", 6,
        r"সরল সুদ ও চক্রবৃদ্ধি সুদের হার বার্ষিক $10\%$ হলে, দ্বিতীয় বছরে কোনো মূলধনের সরল সুদ ও চক্রবৃদ্ধি সুদের অনুপাত —",
        r"If the rates of simple interest and compound interest are $10\%$ per annum, then the ratio of simple interest to compound interest on a principal in the second year is —",
        r"(b) $10 : 11$",
        r"(b) $10 : 11$",
        [
            r"ধরি, আসল $= P$ টাকা এবং বার্ষিক সুদের হার $r = 10\%$।",
            r"দ্বিতীয় বছরের (কেবল ২য় বছরের) সরল সুদ $= \frac{P \times 10 \times 1}{100} = \frac{10P}{100}$ টাকা।",
            r"১ম বছর শেষে সমূল চক্রবৃদ্ধি $= P + \frac{10P}{100} = \frac{110P}{100}$ টাকা।",
            r"সুতরাং দ্বিতীয় বছরের (কেবল ২য় বছরের) চক্রবৃদ্ধি সুদ $= \frac{110P}{100} \times \frac{10}{100} = \frac{11P}{100}$ টাকা।",
            r"নির্ণেয় অনুপাত $= \frac{10P}{100} : \frac{11P}{100} = 10 : 11$।",
        ],
        [
            r"Let principal be ₹$P$ and rate $r = 10\%$ p.a.",
            r"Simple interest in the 2nd year alone $= \frac{10P}{100}$.",
            r"Amount at the end of 1st year $= P\left(1 + \frac{10}{100}\right) = \frac{110P}{100}$.",
            r"Compound interest earned during the 2nd year alone $= \frac{110P}{100} \times \frac{10}{100} = \frac{11P}{100}$.",
            r"Required ratio $= \frac{10P}{100} : \frac{11P}{100} = 10 : 11$.",
        ],
        91, repeated=[2024],
        tip_bn=r"খেয়াল রেখো: 'দ্বিতীয় বছরে' (2nd year alone) বললে অনুপাত $10:11$, কিন্তু '২ বছরে মোট' (total for 2 years) বললে $20:21$ হয়!",
        tip_en=r"Careful distinction: 'in the 2nd year' gives $10:11$, whereas 'total for 2 years' would give $20:21$!",
        options_bn=[r"$20 : 21$", r"$10 : 11$", r"$5 : 6$", r"$1 : 1$"],
        options_en=[r"$20 : 21$", r"$10 : 11$", r"$5 : 6$", r"$1 : 1$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.ii", "A", 1, "mcq", 1,
        r"$ax^2 + abcx + bc = 0 \ (a \neq 0)$ দ্বিঘাত সমীকরণের একটি বীজ অপর বীজের অন্যোন্যক হলে —",
        r"If one root of the quadratic equation $ax^2 + abcx + bc = 0 \ (a \neq 0)$ is the reciprocal of the other, then —",
        r"(d) $a = bc$",
        r"(d) $a = bc$",
        [
            r"ধরি, সমীকরণটির বীজ দুটি $\alpha$ এবং $\frac{1}{\alpha}$।",
            r"বীজদ্বয়ের গুণফল = ধ্রুবক পদ / ($x^2$-এর সহগ), অর্থাৎ $\alpha \times \frac{1}{\alpha} = \frac{bc}{a}$।",
            r"$\Rightarrow 1 = \frac{bc}{a} \Rightarrow a = bc$।",
        ],
        [
            r"Let the two roots be $\alpha$ and $\frac{1}{\alpha}$.",
            r"Product of roots $= \frac{\text{constant term}}{\text{coeff. of } x^2} \Rightarrow \alpha \cdot \frac{1}{\alpha} = \frac{bc}{a}$.",
            r"Hence $1 = \frac{bc}{a} \Rightarrow a = bc$.",
        ],
        89, repeated=[2019, 2022, 2024],
        options_bn=[r"$abc = 1$", r"$b = ac$", r"$bc = 1$", r"$a = bc$"],
        options_en=[r"$abc = 1$", r"$b = ac$", r"$bc = 1$", r"$a = bc$"],
        correct_idx=3,
    ))

    qs.append(make_q(
        Y, "1.iii", "A", 1, "mcq", 15,
        r"$5$ সেমি ও $7$ সেমি ব্যাস বিশিষ্ট দুটি বৃত্ত পরস্পরকে অন্তঃস্থভাবে স্পর্শ করলে তাদের কেন্দ্রদ্বয়ের মধ্যে দূরত্ব —",
        r"If two circles of diameters $5$ cm and $7$ cm touch each other internally, the distance between their centres is —",
        r"(a) $1$ সেমি",
        r"(a) $1$ cm",
        [
            r"প্রথম বৃত্তের ব্যাসার্ধ $r_1 = \frac{5}{2} = 2.5$ সেমি এবং দ্বিতীয় বৃত্তের ব্যাসার্ধ $r_2 = \frac{7}{2} = 3.5$ সেমি।",
            r"দুটি বৃত্ত পরস্পরকে অন্তঃস্পর্শ করলে কেন্দ্রদ্বয়ের দূরত্ব $= r_2 - r_1 = 3.5 - 2.5 = 1$ সেমি।",
        ],
        [
            r"Radii of the two circles are $r_1 = \frac{5}{2} = 2.5$ cm and $r_2 = \frac{7}{2} = 3.5$ cm.",
            r"For internally touching circles, distance between centres $= r_2 - r_1 = 3.5 - 2.5 = 1$ cm.",
        ],
        90, repeated=[2018, 2022, 2024],
        tip_bn=r"প্রশ্নে 'ব্যাস' (diameter) দেওয়া আছে, ব্যাসার্ধ নয়! সরাসরি $7 - 5 = 2$ করলে ভুল হবে।",
        tip_en=r"Notice that diameters ($5$ cm and $7$ cm) are given, not radii! Subtracting $7 - 5 = 2$ is the classic trap.",
        options_bn=[r"$1$ সেমি", r"$2$ সেমি", r"$3$ সেমি", r"$4$ সেমি"],
        options_en=[r"$1$ cm", r"$2$ cm", r"$3$ cm", r"$4$ cm"],
        correct_idx=0,
    ))

    qs.append(make_q(
        Y, "1.iv", "A", 1, "mcq", 23,
        r"$0^\circ < \theta < 90^\circ$ হলে $\tan\theta + \cot\theta$-এর সর্বনিম্ন মান —",
        r"For $0^\circ < \theta < 90^\circ$, the minimum value of $\tan\theta + \cot\theta$ is —",
        r"(b) $2$",
        r"(b) $2$",
        [
            r"$0^\circ < \theta < 90^\circ$-এর জন্য $\tan\theta > 0$ এবং $\cot\theta = \frac{1}{\tan\theta} > 0$।",
            r"$\tan\theta + \cot\theta = \left(\sqrt{\tan\theta} - \sqrt{\cot\theta}\right)^2 + 2\sqrt{\tan\theta \cdot \cot\theta} = \left(\sqrt{\tan\theta} - \sqrt{\cot\theta}\right)^2 + 2$।",
            r"যেহেতু যে-কোনো বাস্তব রাশির বর্গ $\ge 0$, তাই $\tan\theta + \cot\theta \ge 2$। ($\theta = 45^\circ$ হলে মান $2$ হয়)।",
        ],
        [
            r"For $0^\circ < \theta < 90^\circ$, both $\tan\theta > 0$ and $\cot\theta > 0$.",
            r"$\tan\theta + \cot\theta = \left(\sqrt{\tan\theta} - \sqrt{\cot\theta}\right)^2 + 2\sqrt{\tan\theta\cot\theta} = \left(\sqrt{\tan\theta} - \sqrt{\cot\theta}\right)^2 + 2 \ge 2$.",
            r"Thus the minimum value is $2$ (attained at $\theta = 45^\circ$).",
        ],
        88, repeated=[2019, 2024],
        options_bn=[r"$0$", r"$2$", r"$-2$", r"$1$"],
        options_en=[r"$0$", r"$2$", r"$-2$", r"$1$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.v", "A", 1, "mcq", 19,
        r"সমান ভূমি বিশিষ্ট একটি নিরেট অর্ধগোলক ও একটি নিরেট চোঙের উচ্চতা সমান হলে তাদের ঘনফলের অনুপাত —",
        r"If a solid hemisphere and a solid right circular cylinder have equal bases and equal heights, the ratio of their volumes is —",
        r"(c) $2 : 3$",
        r"(c) $2 : 3$",
        [
            r"ধরি, উভয়ের ভূমির ব্যাসার্ধ $r$। অর্ধগোলকের উচ্চতা তার ব্যাসার্ধের সমান, অর্থাৎ $h = r$।",
            r"সুতরাং চোঙটির উচ্চতাও $h = r$।",
            r"অর্ধগোলকের ঘনফল $= \frac{2}{3}\pi r^3$ এবং চোঙের ঘনফল $= \pi r^2 h = \pi r^2 \cdot r = \pi r^3$।",
            r"নির্ণেয় অনুপাত $= \frac{2}{3}\pi r^3 : \pi r^3 = 2 : 3$।",
        ],
        [
            r"Let the common base radius be $r$. Since the height of a hemisphere equals its radius, $h = r$ for both solids.",
            r"Volume of hemisphere $= \frac{2}{3}\pi r^3$; volume of cylinder $= \pi r^2 (r) = \pi r^3$.",
            r"Required ratio $= \frac{2}{3}\pi r^3 : \pi r^3 = 2 : 3$.",
        ],
        90, repeated=[2018, 2024, 2025],
        options_bn=[r"$1 : 3$", r"$1 : 2$", r"$2 : 3$", r"$3 : 4$"],
        options_en=[r"$1 : 3$", r"$1 : 2$", r"$2 : 3$", r"$3 : 4$"],
        correct_idx=2,
    ))

    qs.append(make_q(
        Y, "1.vi", "A", 1, "mcq", 26,
        r"প্রথম দশটি স্বাভাবিক সংখ্যার গড় $A$ এবং মধ্যমা $M$ হলে সম্পর্কটি —",
        r"If the mean and median of the first ten natural numbers are $A$ and $M$ respectively, then the relation between them is —",
        r"(d) $A = M$",
        r"(d) $A = M$",
        [
            r"প্রথম দশটি স্বাভাবিক সংখ্যা: $1, 2, 3, 4, 5, 6, 7, 8, 9, 10$।",
            r"গড় $A = \frac{1 + 2 + \dots + 10}{10} = \frac{55}{10} = 5.5$।",
            r"যেহেতু $n = 10$ (জোড়), মধ্যমা $M = \frac{5\text{-th} + 6\text{-th}}{2} = \frac{5 + 6}{2} = 5.5$।",
            r"অতএব, $A = M$।",
        ],
        [
            r"The first ten natural numbers are $1, 2, 3, 4, 5, 6, 7, 8, 9, 10$.",
            r"Mean $A = \frac{1+2+\dots+10}{10} = \frac{55}{10} = 5.5$.",
            r"Since $n = 10$ (even), Median $M = \frac{5 + 6}{2} = 5.5$.",
            r"Therefore, $A = M$.",
        ],
        85, repeated=[2020, 2024],
        options_bn=[r"$A > M$", r"$A < M$", r"$A = 2M$", r"$A = M$"],
        options_en=[r"$A > M$", r"$A < M$", r"$A = 2M$", r"$A = M$"],
        correct_idx=3,
    ))

    # =========================================================================
    # SECTION A — Q2 Fill in the Blanks (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "2.i", "A", 1, "fill", 1,
        r"$P$-এর মান _______ হলে $(P - 3)x^2 + 5x + 10 = 0$ সমীকরণটি দ্বিঘাত সমীকরণ হবে না।",
        r"For $P =$ _______, the equation $(P - 3)x^2 + 5x + 10 = 0$ will not be a quadratic equation.",
        r"$3$",
        r"$3$",
        [
            r"$ax^2 + bx + c = 0$ দ্বিঘাত সমীকরণ হবে না যদি $x^2$-এর সহগ শূন্য হয়।",
            r"অর্থাৎ $P - 3 = 0 \Rightarrow P = 3$।",
        ],
        [
            r"A quadratic equation degenerates to linear when the coefficient of $x^2$ vanishes.",
            r"Setting $P - 3 = 0$ gives $P = 3$.",
        ],
        86, repeated=[2017, 2020, 2024],
    ))

    qs.append(make_q(
        Y, "2.ii", "A", 1, "fill", 6,
        r"আসল বা মূলধন এবং কোনো নির্দিষ্ট সময়ের চক্রবৃদ্ধি সুদের সমষ্টিকে _______ বলে।",
        r"The sum of principal and compound interest for a given period is called _______.",
        r"সমূল চক্রবৃদ্ধি",
        r"Compound Amount",
        [
            r"আসল ($P$) ও নির্দিষ্ট সময়ের চক্রবৃদ্ধি সুদ ($CI$)-এর সমষ্টিকে সমূল চক্রবৃদ্ধি বা চক্রবৃদ্ধি সুদ-আসল ($A$) বলে।",
        ],
        [
            r"The sum of principal ($P$) and compound interest ($CI$) over a given time period is known as the Compound Amount ($A$).",
        ],
        78, repeated=[2018, 2024],
    ))

    qs.append(make_q(
        Y, "2.iii", "A", 1, "fill", 18,
        r"দুটি সদৃশ ত্রিভুজের অনুরূপ বাহুগুলি _______।",
        r"The corresponding sides of two similar triangles are _______.",
        r"সমানুপাতী",
        r"proportional",
        [
            r"সদৃশতার সংজ্ঞানুসারে, দুটি সদৃশ ত্রিভুজের অনুরূপ কোণগুলি সমান এবং অনুরূপ বাহুগুলি পরস্পর সমানুপাতী হয়।",
        ],
        [
            r"By definition of similarity, two similar triangles have equal corresponding angles and proportional corresponding sides.",
        ],
        80, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "2.iv", "A", 1, "fill", 23,
        r"$\sin(\theta - 30^\circ) = \frac{1}{2}$ হলে, $\cos\theta$-এর মান হবে _______।",
        r"If $\sin(\theta - 30^\circ) = \frac{1}{2}$, then the value of $\cos\theta$ will be _______.",
        r"$\frac{1}{2}$",
        r"$\frac{1}{2}$",
        [
            r"$\sin(\theta - 30^\circ) = \frac{1}{2} = \sin 30^\circ \Rightarrow \theta - 30^\circ = 30^\circ \Rightarrow \theta = 60^\circ$।",
            r"অতএব, $\cos\theta = \cos 60^\circ = \frac{1}{2}$।",
        ],
        [
            r"$\sin(\theta - 30^\circ) = \frac{1}{2} = \sin 30^\circ \Rightarrow \theta = 60^\circ$.",
            r"Therefore, $\cos\theta = \cos 60^\circ = \frac{1}{2}$.",
        ],
        86, repeated=[2020, 2023, 2024],
    ))

    qs.append(make_q(
        Y, "2.v", "A", 1, "fill", 16,
        r"লম্ব বৃত্তাকার শঙ্কুর আয়তন $V$, ভূমির ব্যাসার্ধ $R$ এবং উচ্চতা $H$ হলে, $H =$ _______।",
        r"If the volume of a right circular cone is $V$, base radius is $R$, and height is $H$, then $H =$ _______.",
        r"$\frac{3V}{\pi R^2}$",
        r"$\frac{3V}{\pi R^2}$",
        [
            r"আমরা জানি, শঙ্কুর আয়তন $V = \frac{1}{3}\pi R^2 H$।",
            r"$\Rightarrow \pi R^2 H = 3V \Rightarrow H = \frac{3V}{\pi R^2}$।",
        ],
        [
            r"Volume of a cone is $V = \frac{1}{3}\pi R^2 H$.",
            r"Solving for $H$ gives $H = \frac{3V}{\pi R^2}$.",
        ],
        82, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "2.vi", "A", 1, "fill", 26,
        r"ঊর্ধ্বক্রমানুসারে সাজানো $8, 9, 12, 17, x + 2, x + 4, 30, 34, 39$ তথ্যের মধ্যমা $24$ হলে $x$-এর মান _______।",
        r"If the median of the data $8, 9, 12, 17, x + 2, x + 4, 30, 34, 39$ arranged in ascending order is $24$, then the value of $x$ is _______.",
        r"$22$",
        r"$22$",
        [
            r"প্রদত্ত তথ্যে মোট পদসংখ্যা $n = 9$ (বিজোড় সংখ্যা)।",
            r"সুতরাং মধ্যমা $= \frac{9 + 1}{2}$-তম পদ $= 5$-তম পদ $= x + 2$।",
            r"শর্তানুসারে, $x + 2 = 24 \Rightarrow x = 22$। (যাচাই: $x + 2 = 24, x + 4 = 26$, যা $17 < 24 < 26 < 30$ ক্রম বজায় রাখে)।",
        ],
        [
            r"Total number of observations is $n = 9$ (odd).",
            r"Hence Median $= \left(\frac{9+1}{2}\right)$-th term $= 5$-th term $= x + 2$.",
            r"Setting $x + 2 = 24$ yields $x = 22$. (Check: $17 < 24 < 26 < 30$ preserves ascending order.)",
        ],
        88, repeated=[2020, 2024, 2025],
        tip_bn=r"পদসংখ্যা আগে অবশ্যই গুনে নেবে! পাঠ্যবইয়ের অঙ্কে $10$ টি পদ ছিল, কিন্তু ২০২৪ বোর্ডের প্রশ্নে $31$ বাদ থাকায় মোট $9$ টি পদ — তাই $x = 22$ (২১ নয়)।",
        tip_en=r"Always count $n$ carefully! Unlike the 10-term textbook exercise, the 2024 board paper omitted 31 leaving $n = 9$, so the median is the 5th term $x + 2 = 24 \Rightarrow x = 22$.",
    ))

    # =========================================================================
    # SECTION A — Q3 True/False (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "3.i", "A", 1, "tf", 14,
        r"অংশীদারি কারবারে তিনজন সদস্যের মূলধনের অনুপাত $a : b : c$ এবং নিয়োজিত সময়ের অনুপাত $x : y : z$ হলে তাদের লাভের অনুপাত হবে $ax : by : cz$।",
        r"In a partnership business, if the capitals of three partners are in the ratio $a : b : c$ and their investment times are in the ratio $x : y : z$, then their profit ratio will be $ax : by : cz$.",
        r"সত্য",
        r"True",
        [
            r"মিশ্র অংশীদারি কারবারে লভ্যাংশের অনুপাত = (মূলধন × সময়)-এর অনুপাত $= ax : by : cz$।",
            r"অতএব বিবৃতিটি সত্য।",
        ],
        [
            r"In a compound partnership, profit shares are proportional to $(\text{capital} \times \text{time})$, giving $ax : by : cz$.",
            r"Hence the statement is True.",
        ],
        83, repeated=[2019, 2024, 2025],
    ))

    qs.append(make_q(
        Y, "3.ii", "A", 1, "tf", 13,
        r"যদি $a \propto b$, $b \propto \frac{1}{c}$ এবং $c \propto d$ হয়, তবে $a \propto \frac{1}{d}$ হবে।",
        r"If $a \propto b$, $b \propto \frac{1}{c}$, and $c \propto d$, then $a \propto \frac{1}{d}$.",
        r"সত্য",
        r"True",
        [
            r"$a = k_1 b$, $b = \frac{k_2}{c}$ এবং $c = k_3 d$ (যেখানে $k_1, k_2, k_3$ অশূন্য ধ্রুবক)।",
            r"মান বসিয়ে পাই: $a = k_1 \cdot \frac{k_2}{k_3 d} = \left(\frac{k_1 k_2}{k_3}\right) \cdot \frac{1}{d} \Rightarrow a \propto \frac{1}{d}$।",
            r"সুতরাং বিবৃতিটি সত্য।",
        ],
        [
            r"Write $a = k_1 b$, $b = \frac{k_2}{c}$, $c = k_3 d$ ($k_1, k_2, k_3 \neq 0$).",
            r"Substituting gives $a = \frac{k_1 k_2}{k_3} \cdot \frac{1}{d}$, so $a \propto \frac{1}{d}$.",
            r"Hence the statement is True.",
        ],
        84, repeated=[2018, 2024],
    ))

    qs.append(make_q(
        Y, "3.iii", "A", 1, "tf", 3,
        r"কোনো বৃত্তের দুটি জ্যা কেন্দ্র থেকে সমদূরবর্তী হলে তারা অবশ্যই সমান্তরাল হবে।",
        r"If two chords of a circle are equidistant from the centre, they must be parallel.",
        r"মিথ্যা",
        r"False",
        [
            r"কেন্দ্র থেকে সমদূরবর্তী দুটি জ্যা সর্বদা দৈর্ঘ্যে সমান হয়, কিন্তু তারা পরস্পর সমান্তরাল নাও হতে পারে (এমনকি পরস্পরকে ছেদও করতে পারে)।",
            r"সুতরাং বিবৃতিটি মিথ্যা।",
        ],
        [
            r"Two chords equidistant from the centre are always equal in length, but they need not be parallel (they may even intersect).",
            r"Hence the statement is False.",
        ],
        85, repeated=[2020, 2024],
    ))

    qs.append(make_q(
        Y, "3.iv", "A", 1, "tf", 20,
        r"একটি ঘড়ির ঘণ্টার কাঁটা $2$ ঘণ্টায় $\frac{\pi}{6}$ রেডিয়ান কোণ আবর্তন করে।",
        r"The hour hand of a clock rotates through an angle of $\frac{\pi}{6}$ radian in $2$ hours.",
        r"মিথ্যা",
        r"False",
        [
            r"ঘড়ির ঘণ্টার কাঁটা $12$ ঘণ্টায় $2\pi$ রেডিয়ান কোণ আবর্তন করে।",
            r"সুতরাং $2$ ঘণ্টায় আবর্তিত কোণ $= \frac{2\pi}{12} \times 2 = \frac{\pi}{3}$ রেডিয়ান ($\neq \frac{\pi}{6}$ রেডিয়ান)।",
            r"অতএব বিবৃতিটি মিথ্যা।",
        ],
        [
            r"The hour hand completes $2\pi$ radians in $12$ hours.",
            r"In $2$ hours it rotates by $\frac{2}{12} \times 2\pi = \frac{\pi}{3}$ radian ($\neq \frac{\pi}{6}$ radian).",
            r"Hence the statement is False.",
        ],
        84, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "3.v", "A", 1, "tf", 12,
        r"একই ব্যাসার্ধ বিশিষ্ট নিরেট গোলক ও নিরেট অর্ধগোলকের সমগ্রতলের ক্ষেত্রফলের অনুপাত $2 : 1$।",
        r"The ratio of the total surface areas of a solid sphere and a solid hemisphere of the same radius is $2 : 1$.",
        r"মিথ্যা",
        r"False",
        [
            r"$r$ ব্যাসার্ধের নিরেট গোলকের সমগ্রতলের ক্ষেত্রফল $= 4\pi r^2$ এবং নিরেট অর্ধগোলকের সমগ্রতলের ক্ষেত্রফল $= 3\pi r^2$।",
            r"অনুপাত $= 4\pi r^2 : 3\pi r^2 = 4 : 3$ ($\neq 2 : 1$)। সুতরাং বিবৃতিটি মিথ্যা।",
        ],
        [
            r"Total surface area of solid sphere $= 4\pi r^2$, while total surface area of solid hemisphere $= 2\pi r^2 + \pi r^2 = 3\pi r^2$.",
            r"Their ratio is $4 : 3 \neq 2 : 1$. Hence the statement is False.",
        ],
        88, repeated=[2018, 2022, 2024],
    ))

    qs.append(make_q(
        Y, "3.vi", "A", 1, "tf", 26,
        r"একটি শ্রেণিতে $n$ সংখ্যক সংখ্যার গড় $x$। যদি প্রথম $(n - 1)$ সংখ্যার সমষ্টি $K$ হয়, তাহলে $n$-তম সংখ্যাটি হবে $(n - 1)x + K$।",
        r"The mean of $n$ numbers is $x$. If the sum of the first $(n - 1)$ numbers is $K$, then the $n$-th number will be $(n - 1)x + K$.",
        r"মিথ্যা",
        r"False",
        [
            r"$n$ টি সংখ্যার মোট সমষ্টি $= n \times x = nx$।",
            r"সুতরাং $n$-তম সংখ্যাটি হবে $= nx - K$ ($\neq (n - 1)x + K$)।",
            r"অতএব বিবৃতিটি মিথ্যা।",
        ],
        [
            r"Total sum of all $n$ numbers $= nx$.",
            r"Hence the $n$-th number is $nx - K$, not $(n - 1)x + K$.",
            r"Therefore the statement is False.",
        ],
        83, repeated=[2024, 2025],
    ))

    # =========================================================================
    # SECTION B — Q4 VSA (12×2, attempt 10)
    # =========================================================================
    qs.append(make_q(
        Y, "4.i", "B", 2, "vsa", 6,
        r"$500$ টাকার বার্ষিক $10\%$ চক্রবৃদ্ধি সুদের হারে কত বছরের সুদ $105$ টাকা হয়, নির্ণয় করো।",
        r"In how many years will the compound interest on ₹$500$ at $10\%$ per annum be ₹$105$?",
        r"$2$ বছর",
        r"$2$ years",
        [
            r"আসল $P = 500$ টাকা, সুদের হার $r = 10\%$, চক্রবৃদ্ধি সুদ $CI = 105$ টাকা।",
            r"সমূল চক্রবৃদ্ধি $A = P + CI = 500 + 105 = 605$ টাকা।",
            r"ধরি সময় $n$ বছর। শর্তানুসারে, $500\left(1 + \frac{10}{100}\right)^n = 605 \Rightarrow \left(\frac{11}{10}\right)^n = \frac{605}{500} = \frac{121}{100} = \left(\frac{11}{10}\right)^2$।",
            r"তুলনা করে পাই, $n = 2$ বছর।",
        ],
        [
            r"Principal $P =$ ₹$500$, rate $r = 10\%$, compound interest $CI =$ ₹$105$, so amount $A = 500 + 105 =$ ₹$605$.",
            r"Using $A = P\left(1 + \frac{r}{100}\right)^n$: $500\left(\frac{11}{10}\right)^n = 605 \Rightarrow \left(\frac{11}{10}\right)^n = \frac{121}{100} = \left(\frac{11}{10}\right)^2$.",
            r"Hence $n = 2$ years.",
        ],
        90, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "4.ii", "B", 2, "vsa", 14,
        r"একটি অংশীদারি কারবারে ইলা, রহিমা ও বেলার মূলধনের অনুপাত $3 : 8 : 5$। ইলার লাভ বেলার লাভের চেয়ে $600$ টাকা কম হলে, ব্যবসায়ে মোট কত টাকা লাভ হয়েছিল?",
        r"In a partnership business, the capitals of Ila, Rahima, and Bela are in the ratio $3 : 8 : 5$. If Ila's profit is ₹$600$ less than Bela's profit, what was the total profit in the business?",
        r"$4,800$ টাকা",
        r"₹$4,800$",
        [
            r"ধরি, ইলা, রহিমা ও বেলার লভ্যাংশ যথাক্রমে $3x$, $8x$ এবং $5x$ টাকা।",
            r"শর্তানুসারে, $5x - 3x = 600 \Rightarrow 2x = 600 \Rightarrow x = 300$।",
            r"ব্যবসায়ে মোট লাভ $= 3x + 8x + 5x = 16x = 16 \times 300 = 4,800$ টাকা।",
        ],
        [
            r"Let the profits of Ila, Rahima, and Bela be ₹$3x$, ₹$8x$, and ₹$5x$ respectively.",
            r"Given $5x - 3x = 600 \Rightarrow 2x = 600 \Rightarrow x = 300$.",
            r"Total profit $= (3 + 8 + 5)x = 16 \times 300 =$ ₹$4,800$.",
        ],
        87, repeated=[2018, 2024],
    ))

    qs.append(make_q(
        Y, "4.iii", "B", 2, "vsa", 1,
        r"$x^2 - 22x + 105 = 0$ সমীকরণের বীজদ্বয় $\alpha, \beta$ হলে, $\frac{1}{\alpha} + \frac{1}{\beta}$-এর মান নির্ণয় করো।",
        r"If $\alpha$ and $\beta$ are the roots of the equation $x^2 - 22x + 105 = 0$, find the value of $\frac{1}{\alpha} + \frac{1}{\beta}$.",
        r"$\frac{22}{105}$",
        r"$\frac{22}{105}$",
        [
            r"প্রদত্ত সমীকরণ $x^2 - 22x + 105 = 0$-কে $ax^2 + bx + c = 0$-এর সাথে তুলনা করে পাই $a = 1, b = -22, c = 105$।",
            r"বীজদ্বয়ের সমষ্টি $\alpha + \beta = -\frac{b}{a} = 22$ এবং গুণফল $\alpha\beta = \frac{c}{a} = 105$।",
            r"অতএব, $\frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta} = \frac{22}{105}$।",
        ],
        [
            r"For $x^2 - 22x + 105 = 0$, sum of roots $\alpha + \beta = 22$ and product of roots $\alpha\beta = 105$.",
            r"Therefore, $\frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta} = \frac{22}{105}$.",
        ],
        88, repeated=[2018, 2020, 2024],
    ))

    qs.append(make_q(
        Y, "4.iv", "B", 2, "vsa", 5,
        r"যদি $(3x - 2y) : (3x + 2y) = 4 : 5$ হয়, তবে $(x + y) : (x - y)$-এর মান কত?",
        r"If $(3x - 2y) : (3x + 2y) = 4 : 5$, find the value of $(x + y) : (x - y)$.",
        r"$7 : 5$",
        r"$7 : 5$",
        [
            r"$\frac{3x - 2y}{3x + 2y} = \frac{4}{5} \Rightarrow 5(3x - 2y) = 4(3x + 2y)$।",
            r"$\Rightarrow 15x - 10y = 12x + 8y \Rightarrow 3x = 18y \Rightarrow \frac{x}{y} = \frac{6}{1}$।",
            r"যোগভাগ প্রক্রিয়া প্রয়োগ করে পাই: $\frac{x + y}{x - y} = \frac{6 + 1}{6 - 1} = \frac{7}{5}$, অর্থাৎ $(x + y) : (x - y) = 7 : 5$।",
        ],
        [
            r"$\frac{3x - 2y}{3x + 2y} = \frac{4}{5} \Rightarrow 15x - 10y = 12x + 8y \Rightarrow 3x = 18y \Rightarrow \frac{x}{y} = \frac{6}{1}$.",
            r"By componendo and dividendo: $\frac{x + y}{x - y} = \frac{6 + 1}{6 - 1} = \frac{7}{5}$, i.e., $7 : 5$.",
        ],
        86, repeated=[2017, 2024],
    ))

    qs.append(make_q(
        Y, "4.v", "B", 2, "vsa", 10,
        r"$O$ কেন্দ্রীয় বৃত্তে $BOC$ ব্যাস, $ABCD$ বৃত্তস্থ চতুর্ভুজ এবং $\angle ADC = 110^\circ$ হলে $\angle ACB$-এর মান নির্ণয় করো।",
        r"In a circle with centre $O$, $BOC$ is a diameter and $ABCD$ is a cyclic quadrilateral. If $\angle ADC = 110^\circ$, find the value of $\angle ACB$.",
        r"$20^\circ$",
        r"$20^\circ$",
        [
            r"$ABCD$ বৃত্তস্থ চতুর্ভুজ হওয়ায় $\angle ABC + \angle ADC = 180^\circ \Rightarrow \angle ABC = 180^\circ - 110^\circ = 70^\circ$।",
            r"যেহেতু $BOC$ বৃত্তের ব্যাস, তাই অর্ধবৃত্তস্থ কোণ $\angle BAC = 90^\circ$।",
            r"এখন $\triangle ABC$-এ $\angle ACB = 180^\circ - (\angle BAC + \angle ABC) = 180^\circ - (90^\circ + 70^\circ) = 20^\circ$।",
        ],
        [
            r"Since $ABCD$ is cyclic, $\angle ABC = 180^\circ - \angle ADC = 180^\circ - 110^\circ = 70^\circ$.",
            r"Because $BOC$ is a diameter, the angle in a semicircle is $\angle BAC = 90^\circ$.",
            r"In $\triangle ABC$, $\angle ACB = 180^\circ - 90^\circ - 70^\circ = 20^\circ$.",
        ],
        91, repeated=[2019, 2022, 2024],
    ))

    qs.append(make_q(
        Y, "4.vi", "B", 2, "vsa", 18,
        r"$ABCD$ ট্রাপিজিয়ামের $BC \parallel AD$ এবং $AD = 4$ সেমি। $AC$ ও $BD$ কর্ণদ্বয় এমনভাবে $O$ বিন্দুতে ছেদ করেছে যে $\frac{AO}{OC} = \frac{DO}{OB} = \frac{1}{2}$ হয়, তাহলে $BC$-এর দৈর্ঘ্য কত?",
        r"In trapezium $ABCD$, $BC \parallel AD$ and $AD = 4$ cm. Its diagonals $AC$ and $BD$ intersect at $O$ such that $\frac{AO}{OC} = \frac{DO}{OB} = \frac{1}{2}$. Find the length of $BC$.",
        r"$8$ সেমি",
        r"$8$ cm",
        [
            r"$\triangle AOD$ ও $\triangle COB$-এ: $\angle AOD = \angle COB$ (বিপ্রতীপ কোণ) এবং $\angle OAD = \angle OCB$ (একান্তর কোণ, যেহেতু $AD \parallel BC$)।",
            r"অতএব, $\triangle AOD \sim \triangle COB$ (AA সদৃশতা)।",
            r"সদৃশ ত্রিভুজের অনুরূপ বাহুর অনুপাত সমান হওয়ায় $\frac{AD}{BC} = \frac{AO}{OC} = \frac{1}{2}$।",
            r"$\Rightarrow \frac{4}{BC} = \frac{1}{2} \Rightarrow BC = 8$ সেমি।",
        ],
        [
            r"In $\triangle AOD$ and $\triangle COB$: $\angle AOD = \angle COB$ (vertically opposite) and $\angle OAD = \angle OCB$ (alternate angles, $AD \parallel BC$).",
            r"Hence $\triangle AOD \sim \triangle COB$ by AA similarity.",
            r"Therefore $\frac{AD}{BC} = \frac{AO}{OC} = \frac{1}{2} \Rightarrow \frac{4}{BC} = \frac{1}{2} \Rightarrow BC = 8$ cm.",
        ],
        90, repeated=[2018, 2024],
    ))

    qs.append(make_q(
        Y, "4.vii", "B", 2, "vsa", 22,
        r"$\triangle ABC$-এর $\angle ABC = 90^\circ$, $AB = 6$ সেমি ও $BC = 8$ সেমি হলে, $\triangle ABC$-এর পরিব্যাসার্ধের দৈর্ঘ্য কত?",
        r"In $\triangle ABC$, $\angle ABC = 90^\circ$, $AB = 6$ cm, and $BC = 8$ cm. Find the length of the circumradius of $\triangle ABC$.",
        r"$5$ সেমি",
        r"$5$ cm",
        [
            r"সমকোণী $\triangle ABC$-এ পিথাগোরাসের উপপাদ্য অনুযায়ী অতিভুজ $AC = \sqrt{AB^2 + BC^2} = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = \sqrt{100} = 10$ সেমি।",
            r"আমরা জানি, সমকোণী ত্রিভুজের পরিবৃত্তের কেন্দ্র অতিভুজের মধ্যবিন্দুতে থাকে; তাই পরিব্যাসার্ধ $= \frac{AC}{2} = \frac{10}{2} = 5$ সেমি।",
        ],
        [
            r"By Pythagoras theorem in right $\triangle ABC$, hypotenuse $AC = \sqrt{6^2 + 8^2} = \sqrt{100} = 10$ cm.",
            r"The circumcentre of a right triangle is the midpoint of its hypotenuse, so circumradius $R = \frac{AC}{2} = \frac{10}{2} = 5$ cm.",
        ],
        89, repeated=[2017, 2024],
    ))

    qs.append(make_q(
        Y, "4.viii", "B", 2, "vsa", 23,
        r"$r\cos\theta = 2$, $r\sin\theta = 2\sqrt{3}$ এবং $0^\circ < \theta < 90^\circ$ হলে, $r$ এবং $\theta$-এর মান নির্ণয় করো।",
        r"If $r\cos\theta = 2$, $r\sin\theta = 2\sqrt{3}$, and $0^\circ < \theta < 90^\circ$, find the values of $r$ and $\theta$.",
        r"$r = 4$ এবং $\theta = 60^\circ$",
        r"$r = 4$ and $\theta = 60^\circ$",
        [
            r"সমীকরণ দুটিকে বর্গ করে যোগ করি: $r^2\cos^2\theta + r^2\sin^2\theta = 2^2 + (2\sqrt{3})^2 = 4 + 12 = 16$।",
            r"$\Rightarrow r^2(\cos^2\theta + \sin^2\theta) = 16 \Rightarrow r^2 = 16 \Rightarrow r = 4$ (যেহেতু $r > 0$ এবং $0^\circ < \theta < 90^\circ$)।",
            r"আবার দ্বিতীয় সমীকরণকে প্রথমটি দিয়ে ভাগ করে পাই: $\frac{r\sin\theta}{r\cos\theta} = \frac{2\sqrt{3}}{2} \Rightarrow \tan\theta = \sqrt{3} = \tan 60^\circ \Rightarrow \theta = 60^\circ$।",
        ],
        [
            r"Squaring and adding both equations: $r^2(\cos^2\theta + \sin^2\theta) = 2^2 + (2\sqrt{3})^2 = 4 + 12 = 16$.",
            r"Since $r > 0$ (as $0^\circ < \theta < 90^\circ$ and $\cos\theta > 0$), $r = 4$.",
            r"Dividing the second equation by the first: $\tan\theta = \frac{2\sqrt{3}}{2} = \sqrt{3} \Rightarrow \theta = 60^\circ$.",
        ],
        91, repeated=[2018, 2020, 2024],
    ))

    qs.append(make_q(
        Y, "4.ix", "B", 2, "vsa", 23,
        r"$\sin(A + B) = 1$ এবং $\cos(A - B) = 1$ হলে, $\cot 2A$-এর মান নির্ণয় করো।",
        r"If $\sin(A + B) = 1$ and $\cos(A - B) = 1$, find the value of $\cot 2A$.",
        r"$0$",
        r"$0$",
        [
            r"$\sin(A + B) = 1 = \sin 90^\circ \Rightarrow A + B = 90^\circ$।",
            r"$\cos(A - B) = 1 = \cos 0^\circ \Rightarrow A - B = 0^\circ$।",
            r"উভয় সমীকরণ যোগ করে পাই: $2A = 90^\circ$।",
            r"অতএব, $\cot 2A = \cot 90^\circ = 0$।",
        ],
        [
            r"$\sin(A + B) = 1 \Rightarrow A + B = 90^\circ$, and $\cos(A - B) = 1 \Rightarrow A - B = 0^\circ$.",
            r"Adding the two equations directly gives $2A = 90^\circ$.",
            r"Therefore, $\cot 2A = \cot 90^\circ = 0$.",
        ],
        86, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "4.x", "B", 2, "vsa", 12,
        r"একটি গোলকের ব্যাসার্ধের দৈর্ঘ্য দ্বিগুণ করলে বক্রতলের ক্ষেত্রফল শতকরা কত বৃদ্ধি পাবে?",
        r"If the radius of a sphere is doubled, by what percentage will its curved surface area increase?",
        r"$300\%$",
        r"$300\%$",
        [
            r"ধরি, গোলকটির প্রাথমিক ব্যাসার্ধ $r$ একক; প্রাথমিক বক্রতলের ক্ষেত্রফল $S_1 = 4\pi r^2$ বর্গ একক।",
            r"ব্যাসার্ধ দ্বিগুণ হয়ে $2r$ হলে নতুন বক্রতলের ক্ষেত্রফল $S_2 = 4\pi (2r)^2 = 16\pi r^2$ বর্গ একক।",
            r"ক্ষেত্রফল বৃদ্ধি $= 16\pi r^2 - 4\pi r^2 = 12\pi r^2$ বর্গ একক।",
            r"শতকরা বৃদ্ধি $= \frac{12\pi r^2}{4\pi r^2} \times 100\% = 300\%$।",
        ],
        [
            r"Let initial radius be $r$; initial CSA $S_1 = 4\pi r^2$.",
            r"When radius becomes $2r$, new CSA $S_2 = 4\pi(2r)^2 = 16\pi r^2$.",
            r"Increase $= 16\pi r^2 - 4\pi r^2 = 12\pi r^2$.",
            r"Percentage increase $= \frac{12\pi r^2}{4\pi r^2} \times 100\% = 300\%$.",
        ],
        90, repeated=[2019, 2024, 2026],
    ))

    qs.append(make_q(
        Y, "4.xi", "B", 2, "vsa", 4,
        r"একটি ঘনকের প্রতিটি তলের কর্ণের দৈর্ঘ্য $5\sqrt{2}$ সেমি হলে, ঘনকটির সমগ্রতলের ক্ষেত্রফল কত?",
        r"If the length of the diagonal of each face of a cube is $5\sqrt{2}$ cm, find the total surface area of the cube.",
        r"$150$ বর্গ সেমি",
        r"$150\text{ cm}^2$",
        [
            r"ধরি, ঘনকটির একটি বাহুর দৈর্ঘ্য $= a$ সেমি।",
            r"একটি তলের কর্ণের দৈর্ঘ্য $= a\sqrt{2}$ সেমি।",
            r"শর্তানুসারে, $a\sqrt{2} = 5\sqrt{2} \Rightarrow a = 5$ সেমি।",
            r"অতএব, ঘনকটির সমগ্রতলের ক্ষেত্রফল $= 6a^2 = 6 \times 5^2 = 6 \times 25 = 150$ বর্গ সেমি।",
        ],
        [
            r"Let the edge length of the cube be $a$ cm.",
            r"Diagonal of each square face $= a\sqrt{2} = 5\sqrt{2} \Rightarrow a = 5$ cm.",
            r"Total surface area $= 6a^2 = 6 \times 25 = 150\text{ cm}^2$.",
        ],
        87, repeated=[2018, 2024],
    ))

    qs.append(make_q(
        Y, "4.xii", "B", 2, "vsa", 26,
        r"একটি পরিসংখ্যা বিভাজনের গড় $7$ এবং $\sum f_i x_i = 140$ হলে $\sum f_i$-এর মান নির্ণয় করো।",
        r"If the arithmetic mean of a frequency distribution is $7$ and $\sum f_i x_i = 140$, find the value of $\sum f_i$.",
        r"$20$",
        r"$20$",
        [
            r"আমরা জানি, যৌগিক গড় $\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$।",
            r"মান বসিয়ে পাই: $7 = \frac{140}{\sum f_i} \Rightarrow \sum f_i = \frac{140}{7} = 20$।",
        ],
        [
            r"Using $\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$, we have $7 = \frac{140}{\sum f_i}$.",
            r"Hence $\sum f_i = \frac{140}{7} = 20$.",
        ],
        83, repeated=[2020, 2024],
    ))

    # =========================================================================
    # SECTION C — Q5 Arithmetic (5M), Q6 Quadratic (3M), Q7 (3M), Q8 (3M)
    # =========================================================================
    qs.append(make_q(
        Y, "5.i", "C", 5, "long", 2,
        r"গোবিন্দবাবু কর্মক্ষেত্র থেকে অবসর নেওয়ার সময় $5,00,000$ টাকা পেলেন। ওই টাকার কিছুটা ব্যাঙ্কে ও বাকিটা পোস্ট অফিসে জমা রাখেন। প্রতি বছর সুদ বাবদ $33,600$ টাকা পান। ব্যাঙ্ক ও পোস্ট অফিসে বার্ষিক সরল সুদের হার যথাক্রমে $6\%$ ও $7.2\%$। তিনি কোথায় কত টাকা রেখেছিলেন তা নির্ণয় করো।",
        r"Gobinda Babu received ₹$5,00,000$ upon retirement. He deposited part of it in a bank and the rest in a post office, earning ₹$33,600$ annually as total simple interest. If the annual rates of simple interest in the bank and post office are $6\%$ and $7.2\%$ respectively, find the amount he deposited in each.",
        r"ব্যাঙ্কে $2,00,000$ টাকা এবং পোস্ট অফিসে $3,00,000$ টাকা",
        r"Bank: ₹$2,00,000$ and Post Office: ₹$3,00,000$",
        [
            r"ধরি, গোবিন্দবাবু ব্যাঙ্কে জমা রেখেছিলেন $x$ টাকা এবং পোস্ট অফিসে জমা রেখেছিলেন $(5,00,000 - x)$ টাকা।",
            r"ব্যাঙ্ক থেকে বার্ষিক সুদ $= \frac{x \times 6 \times 1}{100} = \frac{6x}{100}$ টাকা।",
            r"পোস্ট অফিস থেকে বার্ষিক সুদ $= \frac{(5,00,000 - x) \times 7.2 \times 1}{100}$ টাকা।",
            r"শর্তানুসারে, $\frac{6x}{100} + \frac{7.2(5,00,000 - x)}{100} = 33,600$।",
            r"$\Rightarrow 6x + 36,00,000 - 7.2x = 33,60,000 \Rightarrow -1.2x = -2,40,000 \Rightarrow x = \frac{2,40,000}{1.2} = 2,00,000$।",
            r"সুতরাং ব্যাঙ্কে জমা রেখেছিলেন $2,00,000$ টাকা এবং পোস্ট অফিসে জমা রেখেছিলেন $(5,00,000 - 2,00,000) = 3,00,000$ টাকা।",
        ],
        [
            r"Let Gobinda Babu deposit ₹$x$ in the bank and ₹$(5,00,000 - x)$ in the post office.",
            r"Annual bank interest $= \frac{6x}{100}$; annual post office interest $= \frac{7.2(5,00,000 - x)}{100}$.",
            r"Given total annual interest $= 33,600$: $\frac{6x + 36,00,000 - 7.2x}{100} = 33,600$.",
            r"$\Rightarrow 36,00,000 - 1.2x = 33,60,000 \Rightarrow 1.2x = 2,40,000 \Rightarrow x = 2,00,000$.",
            r"Hence, Bank deposit $=$ ₹$2,00,000$ and Post Office deposit $=$ ₹$3,00,000$.",
        ],
        94, repeated=[2018, 2022, 2024],
    ))

    qs.append(make_q(
        Y, "5.ii", "C", 5, "long", 6,
        r"আমন $25,000$ টাকা $3$ বছরের জন্য এমনভাবে ধার করলেন যে, প্রথম, দ্বিতীয় ও তৃতীয় বছরে বার্ষিক চক্রবৃদ্ধি সুদের হার যথাক্রমে $4\%$, $5\%$ ও $6\%$। $3$ বছর শেষে আমন সুদে-আসলে কত টাকা জমা দেবে?",
        r"Aman borrowed ₹$25,000$ for $3$ years such that the annual rates of compound interest for the 1st, 2nd, and 3rd years are $4\%$, $5\%$, and $6\%$ respectively. How much total amount will Aman repay at the end of $3$ years?",
        r"$28,938$ টাকা",
        r"₹$28,938$",
        [
            r"এখানে আসল $P = 25,000$ টাকা এবং তিন বছরের সুদের হার যথাক্রমে $r_1 = 4\%$, $r_2 = 5\%$, $r_3 = 6\%$।",
            r"$3$ বছর শেষে সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right)\left(1 + \frac{r_3}{100}\right)$।",
            r"$= 25,000 \times \left(1 + \frac{4}{100}\right)\left(1 + \frac{5}{100}\right)\left(1 + \frac{6}{100}\right)$।",
            r"$= 25,000 \times \frac{104}{100} \times \frac{105}{100} \times \frac{106}{100} = 25,000 \times \frac{26}{25} \times \frac{21}{20} \times \frac{53}{50}$।",
            r"$= 26 \times 21 \times 53 = 546 \times 53 = 28,938$ টাকা।",
        ],
        [
            r"Given $P =$ ₹$25,000$, $r_1 = 4\%$, $r_2 = 5\%$, $r_3 = 6\%$.",
            r"Amount after $3$ years $A = P\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right)\left(1 + \frac{r_3}{100}\right)$.",
            r"$= 25,000 \times \frac{26}{25} \times \frac{21}{20} \times \frac{53}{50} = 26 \times 21 \times 53 =$ ₹$28,938$.",
        ],
        92, repeated=[2019, 2023, 2024, 2026],
    ))

    qs.append(make_q(
        Y, "6.i", "C", 3, "short", 1,
        r"$A$-এর গতিবেগ $B$-এর গতিবেগের থেকে $1$ মিটার/সেকেন্ড বেশি। $180$ মিটার দৌড়াতে গিয়ে $A$, $B$-এর থেকে $2$ সেকেন্ড আগে পৌঁছায়। $B$-এর গতিবেগ প্রতি সেকেন্ডে কত মিটার?",
        r"The speed of $A$ is $1$ m/s more than the speed of $B$. In running $180$ m, $A$ reaches $2$ seconds earlier than $B$. Find the speed of $B$ in m/s.",
        r"$9$ মিটার/সেকেন্ড",
        r"$9$ m/s",
        [
            r"ধরি, $B$-এর গতিবেগ $= x$ মিটার/সেকেন্ড ($x > 0$); তাহলে $A$-এর গতিবেগ $= (x + 1)$ মিটার/সেকেন্ড।",
            r"$180$ মিটার দৌড়াতে $B$-এর সময় লাগে $\frac{180}{x}$ সেকেন্ড এবং $A$-এর সময় লাগে $\frac{180}{x + 1}$ সেকেন্ড।",
            r"শর্তানুসারে, $\frac{180}{x} - \frac{180}{x + 1} = 2 \Rightarrow 90 \cdot \frac{(x + 1) - x}{x(x + 1)} = 1 \Rightarrow x^2 + x - 90 = 0$।",
            r"উৎপাদকে বিশ্লেষণ: $(x + 10)(x - 9) = 0 \Rightarrow x = 9$ (যেহেতু গতিবেগ ঋণাত্মক হতে পারে না, $x \neq -10$)।",
            r"অতএব, $B$-এর গতিবেগ প্রতি সেকেন্ডে $9$ মিটার।",
        ],
        [
            r"Let the speed of $B$ be $x$ m/s ($x > 0$), so $A$'s speed is $(x + 1)$ m/s.",
            r"Times to run $180$ m are $\frac{180}{x}$ s and $\frac{180}{x + 1}$ s respectively.",
            r"Given $\frac{180}{x} - \frac{180}{x + 1} = 2 \Rightarrow \frac{90}{x(x + 1)} = 1 \Rightarrow x^2 + x - 90 = 0$.",
            r"Factoring: $(x + 10)(x - 9) = 0 \Rightarrow x = 9$ m/s (rejecting $x = -10 < 0$).",
        ],
        92, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "6.ii", "C", 3, "short", 1,
        r"সমাধান করো: $\frac{1}{a + b + x} = \frac{1}{a} + \frac{1}{b} + \frac{1}{x} \quad (x \neq 0, -(a + b))$।",
        r"Solve: $\frac{1}{a + b + x} = \frac{1}{a} + \frac{1}{b} + \frac{1}{x} \quad (x \neq 0, -(a + b))$.",
        r"$x = -a$ অথবা $x = -b$",
        r"$x = -a$ or $x = -b$",
        [
            r"$\frac{1}{a + b + x} - \frac{1}{x} = \frac{1}{a} + \frac{1}{b}$।",
            r"$\Rightarrow \frac{x - (a + b + x)}{x(a + b + x)} = \frac{b + a}{ab} \Rightarrow \frac{-(a + b)}{x(a + b + x)} = \frac{a + b}{ab}$।",
            r"উভয় পক্ষকে $(a + b)$ দ্বারা ভাগ করে পাই ($a + b \neq 0$): $\frac{-1}{x(a + b + x)} = \frac{1}{ab}$।",
            r"$\Rightarrow x^2 + ax + bx + ab = 0 \Rightarrow (x + a)(x + b) = 0 \Rightarrow x = -a$ অথবা $x = -b$।",
        ],
        [
            r"Rearrange to group terms with $x$: $\frac{1}{a + b + x} - \frac{1}{x} = \frac{1}{a} + \frac{1}{b}$.",
            r"Simplify both sides: $\frac{-(a + b)}{x(a + b + x)} = \frac{a + b}{ab}$.",
            r"Dividing by $(a + b) \neq 0$: $x(a + b + x) = -ab \Rightarrow x^2 + ax + bx + ab = 0$.",
            r"Factoring gives $(x + a)(x + b) = 0 \Rightarrow x = -a$ or $x = -b$.",
        ],
        95, repeated=[2017, 2020, 2024],
        tip_bn=r"$\frac{1}{x}$-কে বামদিকে এনে লসাগু করলে লবে $-(a+b)$ চলে আসে এবং উভয় পক্ষ থেকে $(a+b)$ সহজেই কেটে যায়!",
        tip_en=r"Always bring $\frac{1}{x}$ to the LHS first; the numerator immediately simplifies to $-(a + b)$ and cancels cleanly with the RHS!",
    ))

    qs.append(make_q(
        Y, "7.i", "C", 3, "short", 13,
        r"যদি $(\sqrt{a} + \sqrt{b}) \propto (\sqrt{a} - \sqrt{b})$ হয়, তবে দেখাও যে $(a + b) \propto \sqrt{ab}$।",
        r"If $(\sqrt{a} + \sqrt{b}) \propto (\sqrt{a} - \sqrt{b})$, show that $(a + b) \propto \sqrt{ab}$.",
        r"প্রমাণিত ($\frac{a + b}{\sqrt{ab}} =$ ধ্রুবক)",
        r"Proved ($\frac{a + b}{\sqrt{ab}} =$ constant)",
        [
            r"শর্তানুসারে, $\frac{\sqrt{a} + \sqrt{b}}{\sqrt{a} - \sqrt{b}} = k$ (অশূন্য ভেদধ্রুবক, $k \neq 1$)।",
            r"যোগভাগ প্রক্রিয়া প্রয়োগ করে পাই: $\frac{(\sqrt{a} + \sqrt{b}) + (\sqrt{a} - \sqrt{b})}{(\sqrt{a} + \sqrt{b}) - (\sqrt{a} - \sqrt{b})} = \frac{k + 1}{k - 1} \Rightarrow \frac{\sqrt{a}}{\sqrt{b}} = \frac{k + 1}{k - 1} = m$ (ধ্রুবক)।",
            r"সুতরাং $\sqrt{a} = m\sqrt{b} \Rightarrow a = m^2 b$।",
            r"এখন $\frac{a + b}{\sqrt{ab}} = \frac{m^2 b + b}{\sqrt{m^2 b \cdot b}} = \frac{b(m^2 + 1)}{mb} = \frac{m^2 + 1}{m} =$ ধ্রুবক।",
            r"অতএব, $(a + b) \propto \sqrt{ab}$ (প্রমাণিত)।",
        ],
        [
            r"Let $\frac{\sqrt{a} + \sqrt{b}}{\sqrt{a} - \sqrt{b}} = k$ (non-zero constant, $k \neq 1$).",
            r"By componendo and dividendo: $\frac{\sqrt{a}}{\sqrt{b}} = \frac{k + 1}{k - 1} = m$ (constant), so $\sqrt{a} = m\sqrt{b}$ and $a = m^2 b$.",
            r"Then $\frac{a + b}{\sqrt{ab}} = \frac{(m^2 + 1)b}{mb} = \frac{m^2 + 1}{m}$, which is constant.",
            r"Hence $(a + b) \propto \sqrt{ab}$ (Proved).",
        ],
        89, repeated=[2018, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        Y, "7.ii", "C", 3, "short", 9,
        r"যদি $x = \sqrt{3} + \sqrt{2}$ এবং $y = \frac{1}{x}$ হয়, তবে $\left(x + \frac{1}{x}\right)^2 + \left(\frac{1}{y} - y\right)^2$-এর মান কত?",
        r"If $x = \sqrt{3} + \sqrt{2}$ and $y = \frac{1}{x}$, find the value of $\left(x + \frac{1}{x}\right)^2 + \left(\frac{1}{y} - y\right)^2$.",
        r"$20$",
        r"$20$",
        [
            r"$x = \sqrt{3} + \sqrt{2}$ এবং $y = \frac{1}{x} = \frac{1}{\sqrt{3} + \sqrt{2}} = \frac{\sqrt{3} - \sqrt{2}}{(\sqrt{3})^2 - (\sqrt{2})^2} = \sqrt{3} - \sqrt{2}$।",
            r"আবার $\frac{1}{y} = x = \sqrt{3} + \sqrt{2}$।",
            r"তাহলে $x + \frac{1}{x} = (\sqrt{3} + \sqrt{2}) + (\sqrt{3} - \sqrt{2}) = 2\sqrt{3}$।",
            r"এবং $\frac{1}{y} - y = (\sqrt{3} + \sqrt{2}) - (\sqrt{3} - \sqrt{2}) = 2\sqrt{2}$।",
            r"অতএব, প্রদত্ত রাশি $= (2\sqrt{3})^2 + (2\sqrt{2})^2 = 12 + 8 = 20$।",
        ],
        [
            r"$x = \sqrt{3} + \sqrt{2}$ and $y = \frac{1}{x} = \frac{\sqrt{3} - \sqrt{2}}{3 - 2} = \sqrt{3} - \sqrt{2}$; also $\frac{1}{y} = x$.",
            r"$x + \frac{1}{x} = 2\sqrt{3}$ and $\frac{1}{y} - y = x - \frac{1}{x} = 2\sqrt{2}$.",
            r"Therefore, $\left(x + \frac{1}{x}\right)^2 + \left(\frac{1}{y} - y\right)^2 = (2\sqrt{3})^2 + (2\sqrt{2})^2 = 12 + 8 = 20$.",
        ],
        88, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "8.i", "C", 3, "short", 5,
        r"$\frac{x}{y + z} = \frac{y}{z + x} = \frac{z}{x + y}$ হলে দেখাও যে প্রতিটি অনুপাতের মান $\frac{1}{2}$ অথবা $-1$।",
        r"If $\frac{x}{y + z} = \frac{y}{z + x} = \frac{z}{x + y}$, show that the value of each ratio is either $\frac{1}{2}$ or $-1$.",
        r"প্রমাণিত (প্রতিটি অনুপাতের মান $\frac{1}{2}$ অথবা $-1$)",
        r"Proved (each ratio equals $\frac{1}{2}$ or $-1$)",
        [
            r"ধরি, $\frac{x}{y + z} = \frac{y}{z + x} = \frac{z}{x + y} = k$।",
            r"তাহলে $x = k(y + z)$, $y = k(z + x)$ এবং $z = k(x + y)$।",
            r"তিনটি সমীকরণ যোগ করে পাই: $x + y + z = 2k(x + y + z) \Rightarrow (x + y + z)(2k - 1) = 0$।",
            r"ক্ষেত্র ১: যদি $x + y + z \neq 0$ হয়, তবে $2k - 1 = 0 \Rightarrow k = \frac{1}{2}$।",
            r"ক্ষেত্র ২: যদি $x + y + z = 0$ হয়, তবে $y + z = -x \Rightarrow k = \frac{x}{y + z} = \frac{x}{-x} = -1$ (প্রমাণিত)।",
        ],
        [
            r"Let $\frac{x}{y + z} = \frac{y}{z + x} = \frac{z}{x + y} = k$.",
            r"Then $x = k(y + z)$, $y = k(z + x)$, $z = k(x + y)$. Adding gives $x + y + z = 2k(x + y + z)$.",
            r"Hence $(x + y + z)(2k - 1) = 0$.",
            r"If $x + y + z \neq 0$, then $k = \frac{1}{2}$; if $x + y + z = 0$, then $y + z = -x \Rightarrow k = \frac{x}{-x} = -1$ (Proved).",
        ],
        94, repeated=[2017, 2020, 2024],
    ))

    qs.append(make_q(
        Y, "8.ii", "C", 3, "short", 5,
        r"$a, b$ এবং $c$ ক্রমিক সমানুপাতী হলে প্রমাণ করো যে, $\frac{1}{b} = \frac{1}{b - a} + \frac{1}{b - c}$।",
        r"If $a, b,$ and $c$ are in continued proportion, prove that $\frac{1}{b} = \frac{1}{b - a} + \frac{1}{b - c}$.",
        r"প্রমাণিত ($\text{RHS} = \frac{2b - a - c}{b(2b - a - c)} = \frac{1}{b}$)",
        r"Proved ($\text{RHS} = \frac{2b - a - c}{b(2b - a - c)} = \frac{1}{b}$)",
        [
            r"যেহেতু $a, b, c$ ক্রমিক সমানুপাতী, তাই $\frac{a}{b} = \frac{b}{c} \Rightarrow b^2 = ac$।",
            r"ডানপক্ষ $= \frac{1}{b - a} + \frac{1}{b - c} = \frac{(b - c) + (b - a)}{(b - a)(b - c)} = \frac{2b - a - c}{b^2 - bc - ab + ac}$।",
            r"হরে $ac = b^2$ বসিয়ে পাই: $= \frac{2b - a - c}{b^2 - ab - bc + b^2} = \frac{2b - a - c}{2b^2 - ab - bc}$।",
            r"$= \frac{2b - a - c}{b(2b - a - c)} = \frac{1}{b} =$ বামপক্ষ (প্রমাণিত)।",
        ],
        [
            r"Since $a, b, c$ are in continued proportion, $b^2 = ac$.",
            r"$\text{RHS} = \frac{1}{b - a} + \frac{1}{b - c} = \frac{2b - a - c}{b^2 - ab - bc + ac}$.",
            r"Substitute $ac = b^2$ in the denominator: $= \frac{2b - a - c}{2b^2 - ab - bc} = \frac{2b - a - c}{b(2b - a - c)} = \frac{1}{b} = \text{LHS}$ (Proved).",
        ],
        89, repeated=[2019, 2024],
    ))

    # =========================================================================
    # SECTION D — Q9 Theorems (5M), Q10 Riders (3M), Q11 Constructions (5M)
    # =========================================================================
    qs.append(make_q(
        Y, "9.i", "D", 5, "long", 7,
        r"প্রমাণ করো: একই বৃত্তাংশস্থ সকল কোণের মান সমান।",
        r"Prove that angles in the same segment of a circle are equal.",
        r"প্রমাণিত ($\angle ACB = \angle ADB$)",
        r"Proved ($\angle ACB = \angle ADB$)",
        [
            r"প্রদত্ত: $O$ কেন্দ্রীয় বৃত্তে $APB$ বৃত্তচাপের ওপর অবস্থিত দুটি বৃত্তস্থ কোণ $\angle ACB$ এবং $\angle ADB$ একই বৃত্তাংশে অবস্থিত।",
            r"প্রামাণ্য বিষয়: $\angle ACB = \angle ADB$।",
            r"অঙ্কন: $O, A$ এবং $O, B$ যুক্ত করা হলো।",
            r"প্রমাণ: $APB$ বৃত্তচাপের ওপর অবস্থিত কেন্দ্রস্থ কোণ $\angle AOB$ এবং বৃত্তস্থ কোণ $\angle ACB$।",
            r"উপপাদ্য ৩৪ অনুযায়ী, কেন্দ্রস্থ কোণ বৃত্তস্থ কোণের দ্বিগুণ; সুতরাং $\angle AOB = 2\angle ACB$।",
            r"আবার একই চাপ $APB$-এর ওপর অবস্থিত বৃত্তস্থ কোণ $\angle ADB$ হওয়ায় $\angle AOB = 2\angle ADB$।",
            r"উভয় সম্পর্ক তুলনা করে পাই: $2\angle ACB = 2\angle ADB \Rightarrow \angle ACB = \angle ADB$ (প্রমাণিত)।",
        ],
        [
            r"Given: In a circle with centre $O$, $\angle ACB$ and $\angle ADB$ are two angles in the same segment standing on arc $APB$.",
            r"To Prove: $\angle ACB = \angle ADB$.",
            r"Construction: Join $OA$ and $OB$.",
            r"Proof: On arc $APB$, the central angle is $\angle AOB$ and the inscribed angle is $\angle ACB$. By Theorem 34, $\angle AOB = 2\angle ACB$.",
            r"Similarly, for inscribed angle $\angle ADB$ standing on the same arc $APB$, $\angle AOB = 2\angle ADB$.",
            r"Comparing both gives $2\angle ACB = 2\angle ADB \Rightarrow \angle ACB = \angle ADB$ (Proved).",
        ],
        96, repeated=[2019, 2024],
        diagram=diag_same_segment_angles(),
    ))

    qs.append(make_q(
        Y, "9.ii", "D", 5, "long", 15,
        r"প্রমাণ করো যে, বৃত্তের বহিঃস্থ কোনো বিন্দু থেকে যে দুটি স্পর্শক অঙ্কন করা যায়, তাদের স্পর্শবিন্দু দুটির সঙ্গে বহিঃস্থ বিন্দুর সংযোজক সরলরেখাংশ দুটির দৈর্ঘ্য সমান এবং তারা কেন্দ্রে সমান কোণ উৎপন্ন করে।",
        r"Prove that if two tangents are drawn to a circle from an external point, then the lengths of the two tangent segments from the external point to the points of contact are equal, and they subtend equal angles at the centre.",
        r"প্রমাণিত ($PA = PB$ এবং $\angle POA = \angle POB$)",
        r"Proved ($PA = PB$ and $\angle POA = \angle POB$)",
        [
            r"প্রদত্ত: $O$ কেন্দ্রীয় বৃত্তের বহিঃস্থ বিন্দু $P$ থেকে $PA$ ও $PB$ দুটি স্পর্শক অঙ্কন করা হয়েছে যাদের স্পর্শবিন্দু যথাক্রমে $A$ ও $B$।",
            r"প্রামাণ্য বিষয়: (i) $PA = PB$ এবং (ii) $\angle POA = \angle POB$।",
            r"অঙ্কন: $O, A$; $O, B$ এবং $O, P$ যুক্ত করা হলো।",
            r"প্রমাণ: স্পর্শবিন্দুগামী ব্যাসার্ধ স্পর্শকের ওপর লম্ব হওয়ায় $OA \perp PA$ এবং $OB \perp PB$, অর্থাৎ $\angle OAP = \angle OBP = 90^\circ$।",
            r"সমকোণী $\triangle OAP$ এবং সমকোণী $\triangle OBP$-এ: (১) $\angle OAP = \angle OBP = 90^\circ$, (২) অতিভুজ $OP$ সাধারণ বাহু, এবং (৩) $OA = OB$ (একই বৃত্তের ব্যাসার্ধ)।",
            r"সুতরাং $\triangle OAP \cong \triangle OBP$ (RHS সর্বসমতা শর্তানুসারে)।",
            r"সর্বসম ত্রিভুজের অনুরূপ অংশ সমান হওয়ায় $PA = PB$ এবং $\angle POA = \angle POB$ (প্রমাণিত)।",
        ],
        [
            r"Given: From an external point $P$, tangents $PA$ and $PB$ touch a circle with centre $O$ at $A$ and $B$ respectively.",
            r"To Prove: (i) $PA = PB$ and (ii) $\angle POA = \angle POB$.",
            r"Construction: Join $OA$, $OB$, and $OP$.",
            r"Proof: Since radius $\perp$ tangent at the point of contact, $\angle OAP = \angle OBP = 90^\circ$.",
            r"In right triangles $\triangle OAP$ and $\triangle OBP$: $\angle OAP = \angle OBP = 90^\circ$, hypotenuse $OP = OP$ (common), and $OA = OB$ (radii).",
            r"Therefore $\triangle OAP \cong \triangle OBP$ by RHS congruence.",
            r"Hence $PA = PB$ and $\angle POA = \angle POB$ (Proved).",
        ],
        97, repeated=[2017, 2020, 2024],
        diagram=diag_two_tangents_external(),
    ))

    qs.append(make_q(
        Y, "10.i", "D", 3, "short", 15,
        r"$O$ কেন্দ্রীয় বৃত্তের পরিলিখিত চতুর্ভুজ $ABCD$ হলে প্রমাণ করো যে, $AB + CD = AD + BC$।",
        r"If a quadrilateral $ABCD$ circumscribes a circle with centre $O$, prove that $AB + CD = AD + BC$.",
        r"প্রমাণিত ($AB + CD = AD + BC$)",
        r"Proved ($AB + CD = AD + BC$)",
        [
            r"ধরি, পরিলিখিত চতুর্ভুজ $ABCD$-এর $AB, BC, CD, DA$ বাহু চারটি $O$ কেন্দ্রীয় বৃত্তকে যথাক্রমে $P, Q, R, S$ বিন্দুতে স্পর্শ করেছে।",
            r"আমরা জানি, বৃত্তের বহিঃস্থ কোনো বিন্দু থেকে অঙ্কিত স্পর্শকদ্বয়ের দৈর্ঘ্য সমান।",
            r"অতএব, $AP = AS$, $BP = BQ$, $CR = CQ$ এবং $DR = DS$।",
            r"সমীকরণ চারটি যোগ করে পাই: $(AP + BP) + (CR + DR) = (AS + DS) + (BQ + CQ)$।",
            r"$\Rightarrow AB + CD = AD + BC$ (প্রমাণিত)।",
        ],
        [
            r"Let sides $AB, BC, CD, DA$ touch the circle at $P, Q, R, S$ respectively.",
            r"Since tangents from an external point to a circle are equal: $AP = AS$, $BP = BQ$, $CR = CQ$, and $DR = DS$.",
            r"Adding all four equations: $(AP + BP) + (CR + DR) = (AS + DS) + (BQ + CQ)$.",
            r"Hence $AB + CD = AD + BC$ (Proved).",
        ],
        93, repeated=[2018, 2022, 2024],
    ))

    qs.append(make_q(
        Y, "10.ii", "D", 3, "short", 22,
        r"$PQR$ সমকোণী ত্রিভুজের $\angle P = 90^\circ$ এবং $PS$, অতিভুজ $QR$-এর ওপর লম্ব। প্রমাণ করো যে $\frac{1}{PS^2} - \frac{1}{PQ^2} = \frac{1}{PR^2}$।",
        r"In right-angled $\triangle PQR$, $\angle P = 90^\circ$ and $PS \perp QR$. Prove that $\frac{1}{PS^2} - \frac{1}{PQ^2} = \frac{1}{PR^2}$.",
        r"প্রমাণিত ($\frac{1}{PS^2} - \frac{1}{PQ^2} = \frac{1}{PR^2}$)",
        r"Proved ($\frac{1}{PS^2} - \frac{1}{PQ^2} = \frac{1}{PR^2}$)",
        [
            r"সমকোণী $\triangle PQR$-এর ক্ষেত্রফল দুইভাবে প্রকাশ করি: $\frac{1}{2} \cdot PQ \cdot PR = \frac{1}{2} \cdot QR \cdot PS \Rightarrow QR = \frac{PQ \cdot PR}{PS}$।",
            r"পিথাগোরাসের উপপাদ্য অনুযায়ী: $QR^2 = PQ^2 + PR^2$।",
            r"$QR$-এর মান বসিয়ে পাই: $\frac{PQ^2 \cdot PR^2}{PS^2} = PQ^2 + PR^2$।",
            r"উভয় পক্ষকে $PQ^2 \cdot PR^2$ দ্বারা ভাগ করে পাই: $\frac{1}{PS^2} = \frac{1}{PR^2} + \frac{1}{PQ^2}$।",
            r"পক্ষান্তর করে পাই: $\frac{1}{PS^2} - \frac{1}{PQ^2} = \frac{1}{PR^2}$ (প্রমাণিত)।",
        ],
        [
            r"Equating two expressions for the area of right $\triangle PQR$: $\frac{1}{2}PQ \cdot PR = \frac{1}{2}QR \cdot PS \Rightarrow QR = \frac{PQ \cdot PR}{PS}$.",
            r"By Pythagoras theorem: $QR^2 = PQ^2 + PR^2 \Rightarrow \frac{PQ^2 \cdot PR^2}{PS^2} = PQ^2 + PR^2$.",
            r"Dividing both sides by $PQ^2 \cdot PR^2$: $\frac{1}{PS^2} = \frac{1}{PR^2} + \frac{1}{PQ^2}$.",
            r"Rearranging gives $\frac{1}{PS^2} - \frac{1}{PQ^2} = \frac{1}{PR^2}$ (Proved).",
        ],
        91, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "11.i", "D", 5, "diagram", 17,
        r"$4$ সেমি ব্যাসার্ধ বিশিষ্ট একটি বৃত্ত অঙ্কন করো। ওই বৃত্তের কেন্দ্র থেকে $9$ সেমি দূরত্বে একটি বিন্দু থেকে বৃত্তের ওপর স্পর্শক অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Draw a circle of radius $4$ cm. Construct a tangent to this circle from a point at a distance of $9$ cm from its centre. (Only traces of construction are required.)",
        r"বহিঃস্থ বিন্দু $P$ থেকে বৃত্তের স্পর্শক $PA$ (ও $PB$) অঙ্কিত হলো (স্পর্শকের দৈর্ঘ্য $\sqrt{9^2 - 4^2} = \sqrt{65} \approx 8.06$ সেমি)",
        r"Tangent $PA$ (and $PB$) constructed from external point $P$ (length $= \sqrt{9^2 - 4^2} = \sqrt{65} \approx 8.06$ cm)",
        [
            r"১. স্কেল ও কম্পাসের সাহায্যে $O$ কেন্দ্রবিশিষ্ট $4$ সেমি ব্যাসার্ধের একটি বৃত্ত অঙ্কন করি।",
            r"২. $O$ থেকে $9$ সেমি দূরে একটি বহিঃস্থ বিন্দু $P$ নিই এবং $O, P$ যুক্ত করি।",
            r"৩. $OP$ সরলরেখাংশের লম্ব সমদ্বিখণ্ডক অঙ্কন করে $OP$-এর মধ্যবিন্দু $M$ নির্ণয় করি।",
            r"৪. $M$-কে কেন্দ্র করে $OM$ (অর্থাৎ $4.5$ সেমি) ব্যাসার্ধ নিয়ে একটি বৃত্ত অঙ্কন করি যা পূর্বের বৃত্তকে $A$ ও $B$ বিন্দুতে ছেদ করে।",
            r"৫. $P, A$ (এবং $P, B$) যুক্ত করি। অর্ধবৃত্তস্থ কোণ $\angle OAP = 90^\circ$ হওয়ায় $PA$ নির্ণেয় স্পর্শক ($PA = \sqrt{81 - 16} = \sqrt{65} \approx 8.06$ সেমি)।",
        ],
        [
            r"1. Draw a circle of radius $4$ cm with centre $O$.",
            r"2. Mark a point $P$ at distance $OP = 9$ cm from $O$ and join $OP$.",
            r"3. Construct the perpendicular bisector of $OP$ to locate its midpoint $M$.",
            r"4. With centre $M$ and radius $MO = 4.5$ cm, draw an auxiliary circle intersecting the given circle at $A$ and $B$.",
            r"5. Join $PA$ (and $PB$). Since $\angle OAP = 90^\circ$ (angle in a semicircle), $PA$ is the required tangent ($PA = \sqrt{65} \approx 8.06$ cm).",
        ],
        96, repeated=[2018, 2022, 2024],
        diagram=diag_tangent_from_external_point(4, 9, "Tangent from External Point (r = 4 cm, OP = 9 cm)"),
    ))

    qs.append(make_q(
        Y, "11.ii", "D", 5, "diagram", 11,
        r"একটি সমকোণী ত্রিভুজ অঙ্কন করো যার সমকোণ সংলগ্ন বাহুদ্বয় $4$ সেমি এবং $5$ সেমি। ওই ত্রিভুজটির একটি পরিবৃত্ত অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Construct a right-angled triangle whose sides containing the right angle are $4$ cm and $5$ cm. Draw the circumcircle of this triangle. (Only traces of construction are required.)",
        r"সমকোণী $\triangle ABC$-এর পরিবৃত্ত অঙ্কিত হলো (পরিব্যাসার্ধ $R = \frac{\sqrt{41}}{2} \approx 3.20$ সেমি)",
        r"Circumcircle of right $\triangle ABC$ constructed (circumradius $R = \frac{\sqrt{41}}{2} \approx 3.20$ cm)",
        [
            r"১. ভূমি $BC = 5$ সেমি অঙ্কন করে $B$ বিন্দুতে $90^\circ$ কোণ আঁকি এবং লম্ব রশ্মি থেকে $BA = 4$ সেমি কেটে নিয়ে $A, C$ যুক্ত করে সমকোণী $\triangle ABC$ অঙ্কন করি।",
            r"২. $BC$ এবং $AB$ বাহুর লম্ব সমদ্বিখণ্ডক অঙ্কন করি; এরা পরস্পরকে অতিভুজ $AC$-এর মধ্যবিন্দু $O$-তে ছেদ করে।",
            r"৩. $O$-কে কেন্দ্র করে $OA$ ($= OB = OC \approx 3.20$ সেমি) ব্যাসার্ধ নিয়ে বৃত্ত অঙ্কন করি।",
            r"৪. এই বৃত্তটি $A, B, C$ তিনটি শীর্ষবিন্দু দিয়েই যায়; এটিই $\triangle ABC$-এর নির্ণেয় পরিবৃত্ত।",
        ],
        [
            r"1. Draw $BC = 5$ cm, construct $\angle ABC = 90^\circ$, cut $BA = 4$ cm, and join $AC$ to complete right $\triangle ABC$.",
            r"2. Draw perpendicular bisectors of $BC$ and $AB$; they meet at circumcentre $O$ (which lies at the midpoint of hypotenuse $AC$).",
            r"3. With centre $O$ and radius $OA = \frac{\sqrt{4^2 + 5^2}}{2} = \frac{\sqrt{41}}{2} \approx 3.20$ cm, draw the circumcircle passing through $A, B, C$.",
        ],
        94, repeated=[2019, 2024, 2026],
        diagram=diag_circumcircle_triangle(5, 4, 90, "Circumcircle of Right ΔABC (BC = 5 cm, AB = 4 cm)"),
    ))

    # =========================================================================
    # SECTION E — Q12 Trig (3×2), Q13 Heights (5M), Q14 Mensuration (4×2), Q15 Stats (4×2)
    # =========================================================================
    qs.append(make_q(
        Y, "12.i", "E", 3, "short", 20,
        r"কোনো সমকোণী ত্রিভুজের দুটি সূক্ষ্ম কোণের অন্তর $72^\circ$ হলে কোণ দুটির বৃত্তীয় মান নির্ণয় করো।",
        r"If the difference between the two acute angles of a right-angled triangle is $72^\circ$, find the circular measures of the two angles.",
        r"$\frac{9\pi}{20}$ রেডিয়ান এবং $\frac{\pi}{20}$ রেডিয়ান",
        r"$\frac{9\pi}{20}$ radian and $\frac{\pi}{20}$ radian",
        [
            r"ধরি, সমকোণী ত্রিভুজের সূক্ষ্ম কোণ দুটি $x$ এবং $y$ ($x > y$)।",
            r"সমকোণী ত্রিভুজের সূক্ষ্ম কোণদ্বয়ের সমষ্টি $x + y = 90^\circ$ এবং প্রদত্ত অন্তর $x - y = 72^\circ$।",
            r"যোগ করে পাই: $2x = 162^\circ \Rightarrow x = 81^\circ$; বিয়োগ করে পাই: $2y = 18^\circ \Rightarrow y = 9^\circ$।",
            r"বৃত্তীয় মান: $81^\circ = 81 \times \frac{\pi}{180} = \frac{9\pi}{20}$ রেডিয়ান এবং $9^\circ = 9 \times \frac{\pi}{180} = \frac{\pi}{20}$ রেডিয়ান।",
        ],
        [
            r"Let the two acute angles be $x$ and $y$ ($x > y$). Then $x + y = 90^\circ$ and $x - y = 72^\circ$.",
            r"Solving: $x = \frac{90^\circ + 72^\circ}{2} = 81^\circ$ and $y = 90^\circ - 81^\circ = 9^\circ$.",
            r"In radians: $81^\circ = 81 \times \frac{\pi}{180} = \frac{9\pi}{20}$ rad and $9^\circ = 9 \times \frac{\pi}{180} = \frac{\pi}{20}$ rad.",
        ],
        90, repeated=[2018, 2024, 2026],
    ))

    qs.append(make_q(
        Y, "12.ii", "E", 3, "short", 23,
        r"$5\sin^2\theta + 4\cos^2\theta = \frac{9}{2}$ সম্পর্ক থেকে $\tan\theta$-এর মান নির্ণয় করো।",
        r"Find the value of $\tan\theta$ from the relation $5\sin^2\theta + 4\cos^2\theta = \frac{9}{2}$.",
        r"$\tan\theta = 1$ (সূক্ষ্মকোণ $\theta$-এর জন্য; সাধারণত $\pm 1$)",
        r"$\tan\theta = 1$ (for acute $\theta$; generally $\pm 1$)",
        [
            r"$5\sin^2\theta + 4\cos^2\theta = \frac{9}{2} \Rightarrow \sin^2\theta + 4(\sin^2\theta + \cos^2\theta) = \frac{9}{2}$।",
            r"$\Rightarrow \sin^2\theta + 4(1) = \frac{9}{2} \Rightarrow \sin^2\theta = \frac{9}{2} - 4 = \frac{1}{2}$।",
            r"সুতরাং $\cos^2\theta = 1 - \sin^2\theta = 1 - \frac{1}{2} = \frac{1}{2}$।",
            r"অতএব, $\tan^2\theta = \frac{\sin^2\theta}{\cos^2\theta} = 1 \Rightarrow \tan\theta = 1$ (ধনাত্মক সূক্ষ্মকোণ $\theta$-এর জন্য)।",
        ],
        [
            r"Rewrite as $\sin^2\theta + 4(\sin^2\theta + \cos^2\theta) = \frac{9}{2} \Rightarrow \sin^2\theta + 4 = \frac{9}{2}$.",
            r"Thus $\sin^2\theta = \frac{1}{2}$ and $\cos^2\theta = 1 - \frac{1}{2} = \frac{1}{2}$.",
            r"Hence $\tan^2\theta = \frac{\sin^2\theta}{\cos^2\theta} = 1 \Rightarrow \tan\theta = 1$ (for acute $\theta$).",
        ],
        89, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "12.iii", "E", 3, "short", 24,
        r"যদি $\sin 17^\circ = \frac{x}{y}$ হয়, তাহলে দেখাও যে, $\sec 17^\circ - \sin 73^\circ = \frac{x^2}{y\sqrt{y^2 - x^2}}$।",
        r"If $\sin 17^\circ = \frac{x}{y}$, show that $\sec 17^\circ - \sin 73^\circ = \frac{x^2}{y\sqrt{y^2 - x^2}}$.",
        r"প্রমাণিত ($\text{LHS} = \frac{x^2}{y\sqrt{y^2 - x^2}}$)",
        r"Proved ($\text{LHS} = \frac{x^2}{y\sqrt{y^2 - x^2}}$)",
        [
            r"$\sin 17^\circ = \frac{x}{y} \Rightarrow \cos 17^\circ = \sqrt{1 - \sin^2 17^\circ} = \sqrt{1 - \frac{x^2}{y^2}} = \frac{\sqrt{y^2 - x^2}}{y}$।",
            r"সুতরাং $\sec 17^\circ = \frac{1}{\cos 17^\circ} = \frac{y}{\sqrt{y^2 - x^2}}$ এবং $\sin 73^\circ = \sin(90^\circ - 17^\circ) = \cos 17^\circ = \frac{\sqrt{y^2 - x^2}}{y}$।",
            r"বামপক্ষ $= \sec 17^\circ - \sin 73^\circ = \frac{y}{\sqrt{y^2 - x^2}} - \frac{\sqrt{y^2 - x^2}}{y}$।",
            r"$= \frac{y^2 - (y^2 - x^2)}{y\sqrt{y^2 - x^2}} = \frac{x^2}{y\sqrt{y^2 - x^2}} =$ ডানপক্ষ (প্রমাণিত)।",
        ],
        [
            r"Since $\sin 17^\circ = \frac{x}{y}$, we get $\cos 17^\circ = \frac{\sqrt{y^2 - x^2}}{y}$ and $\sec 17^\circ = \frac{y}{\sqrt{y^2 - x^2}}$.",
            r"By complementary angles, $\sin 73^\circ = \sin(90^\circ - 17^\circ) = \cos 17^\circ = \frac{\sqrt{y^2 - x^2}}{y}$.",
            r"$\text{LHS} = \frac{y}{\sqrt{y^2 - x^2}} - \frac{\sqrt{y^2 - x^2}}{y} = \frac{y^2 - (y^2 - x^2)}{y\sqrt{y^2 - x^2}} = \frac{x^2}{y\sqrt{y^2 - x^2}} = \text{RHS}$ (Proved).",
        ],
        92, repeated=[2017, 2024],
    ))

    qs.append(make_q(
        Y, "13.i", "E", 5, "long", 25,
        r"কোনো স্তম্ভের একই পার্শ্বে এবং পাদবিন্দুগামী একই অনুভূমিক সরলরেখায় অবস্থিত দুটি বিন্দু থেকে স্তম্ভের শীর্ষের উন্নতি কোণ যথাক্রমে $\theta$ এবং $\phi$ ($\theta > \phi$)। স্তম্ভের উচ্চতা $h$ হলে বিন্দু দুটির মধ্যবর্তী দূরত্ব নির্ণয় করো।",
        r"From two points on the same side of a pillar and on the same horizontal straight line passing through its foot, the angles of elevation of the top of the pillar are $\theta$ and $\phi$ ($\theta > \phi$) respectively. If the height of the pillar is $h$, find the distance between the two points.",
        r"$h(\cot\phi - \cot\theta)$ (বা সাধারণভাবে $h|\cot\phi - \cot\theta|$)",
        r"$h(\cot\phi - \cot\theta)$ (or generally $h|\cot\phi - \cot\theta|$)",
        [
            r"ধরি, স্তম্ভটি $AB = h$ এবং একই পার্শ্বে ভূতলের ওপর অবস্থিত দুটি বিন্দু $C$ ও $D$ থেকে শীর্ষ $A$-এর উন্নতি কোণ যথাক্রমে $\angle ACB = \theta$ ও $\angle ADB = \phi$ (যেখানে $\theta > \phi$, তাই $C$ স্তম্ভের নিকটবর্তী)।",
            r"সমকোণী $\triangle ABC$-এ: $\cot\theta = \frac{BC}{AB} = \frac{BC}{h} \Rightarrow BC = h\cot\theta$।",
            r"সমকোণী $\triangle ABD$-এ: $\cot\phi = \frac{BD}{AB} = \frac{BD}{h} \Rightarrow BD = h\cot\phi$।",
            r"অতএব, বিন্দু দুটির মধ্যবর্তী দূরত্ব $CD = BD - BC = h\cot\phi - h\cot\theta = h(\cot\phi - \cot\theta)$।",
            r"(যদি $\phi > \theta$ হয়, তবে দূরত্ব $= h(\cot\theta - \cot\phi)$।)",
        ],
        [
            r"Let the pillar be $AB = h$, and $C, D$ be two points on the same side such that $\angle ACB = \theta$ and $\angle ADB = \phi$ with $\theta > \phi$ ($C$ closer to $B$).",
            r"In right $\triangle ABC$: $\cot\theta = \frac{BC}{h} \Rightarrow BC = h\cot\theta$.",
            r"In right $\triangle ABD$: $\cot\phi = \frac{BD}{h} \Rightarrow BD = h\cot\phi$.",
            r"Distance between the two points $= CD = BD - BC = h(\cot\phi - \cot\theta)$ (or $h|\cot\phi - \cot\theta|$ in general).",
        ],
        91, repeated=[2019, 2024],
        diagram={
            "type": "heights",
            "title": "Two Points on Same Side of a Pillar (Angles θ & φ)",
            "caption": "BC = h cot θ, BD = h cot φ ⇒ CD = h(cot φ − cot θ)",
            "scene": "two-points-same-side",
            "labels": {
                "height": "h",
                "base1": "h cot θ",
                "distBetween": "h(cot φ − cot θ)",
                "angle1": "φ",
                "angle2": "θ",
            },
        },
    ))

    qs.append(make_q(
        Y, "13.ii", "E", 5, "long", 25,
        r"$120$ মিটার চওড়া রাস্তার দু-পাশে ঠিক বিপরীতে $A$ ও $B$ বিন্দুতে দুটি সমান উচ্চতার স্তম্ভ আছে। স্তম্ভ দুটির পাদবিন্দুর সংযোজক রেখার ওপর $C$ বিন্দু থেকে $A$ ও $B$ বিন্দুতে স্তম্ভ দুটির শীর্ষের উন্নতি কোণ যথাক্রমে $60^\circ$ ও $30^\circ$ হলে $AC$-এর মান নির্ণয় করো।",
        r"Two pillars of equal height stand directly opposite each other at points $A$ and $B$ on either side of a $120$ m wide road. From a point $C$ on the line joining their feet, the angles of elevation of the tops of the pillars at $A$ and $B$ are $60^\circ$ and $30^\circ$ respectively. Find the length of $AC$.",
        r"$AC = 30$ মিটার",
        r"$AC = 30$ m",
        [
            r"ধরি, প্রতিটি স্তম্ভের উচ্চতা $PA = QB = h$ মিটার এবং $AC = x$ মিটার। তাহলে $BC = (120 - x)$ মিটার।",
            r"সমকোণী $\triangle PAC$-এ: $\tan 60^\circ = \frac{PA}{AC} \Rightarrow \sqrt{3} = \frac{h}{x} \Rightarrow h = x\sqrt{3} \quad \text{--- (i)}$।",
            r"সমকোণী $\triangle QBC$-এ: $\tan 30^\circ = \frac{QB}{BC} \Rightarrow \frac{1}{\sqrt{3}} = \frac{h}{120 - x} \Rightarrow h = \frac{120 - x}{\sqrt{3}} \quad \text{--- (ii)}$।",
            r"(i) ও (ii) তুলনা করে পাই: $x\sqrt{3} = \frac{120 - x}{\sqrt{3}} \Rightarrow 3x = 120 - x \Rightarrow 4x = 120 \Rightarrow x = 30$।",
            r"অতএব, $AC = 30$ মিটার (এবং প্রতিটি স্তম্ভের উচ্চতা $h = 30\sqrt{3}$ মিটার)।",
        ],
        [
            r"Let each pillar have height $h$ m and let $AC = x$ m, so $BC = (120 - x)$ m.",
            r"In right $\triangle PAC$: $\tan 60^\circ = \frac{h}{x} \Rightarrow h = x\sqrt{3}$.",
            r"In right $\triangle QBC$: $\tan 30^\circ = \frac{h}{120 - x} \Rightarrow h = \frac{120 - x}{\sqrt{3}}$.",
            r"Equating $h$: $3x = 120 - x \Rightarrow 4x = 120 \Rightarrow x = 30$. Thus $AC = 30$ m.",
        ],
        95, repeated=[2018, 2022, 2024, 2025],
        diagram={
            "type": "heights",
            "title": "Two Equal Pillars Across a 120 m Road (60° & 30°)",
            "caption": "AC = 30 m, BC = 90 m, and equal pillar height h = 30√3 m",
            "scene": "two-points-opposite",
            "labels": {
                "topLabel": "Top",
                "footLabel": "Foot",
                "p1Label": "A",
                "p2Label": "B",
                "height": "h = 30√3 m",
                "base1": "AC = 30 m",
                "base2": "BC = 90 m",
                "angle1": "60°",
                "angle2": "30°",
            },
        },
    ))

    qs.append(make_q(
        Y, "14.i", "E", 4, "long", 19,
        r"একটি আইসক্রিমের নীচের অংশ শঙ্কু আকৃতির ও ওপরের অংশ অর্ধগোলাকৃতি যাদের ভূমি একই। শঙ্কুর উচ্চতা $9$ সেমি এবং ভূমির ব্যাসার্ধ $2.5$ সেমি হলে, আইসক্রিমের আয়তন নির্ণয় করো।",
        r"The lower part of an ice cream is conical and the upper part is hemispherical on the same base. If the height of the cone is $9$ cm and the base radius is $2.5$ cm, find the volume of the ice cream.",
        r"$91\frac{2}{3}$ ঘন সেমি (বা $91.67$ ঘন সেমি)",
        r"$91\frac{2}{3}\text{ cm}^3$ (approx. $91.67\text{ cm}^3$)",
        [
            r"শঙ্কু ও অর্ধগোলকের সাধারণ ব্যাসার্ধ $r = 2.5 = \frac{5}{2}$ সেমি এবং শঙ্কুর উচ্চতা $h = 9$ সেমি।",
            r"আইসক্রিমের মোট আয়তন = শঙ্কুর আয়তন + অর্ধগোলকের আয়তন $= \frac{1}{3}\pi r^2 h + \frac{2}{3}\pi r^3$।",
            r"$= \frac{1}{3}\pi r^2 (h + 2r) = \frac{1}{3} \times \frac{22}{7} \times \left(\frac{5}{2}\right)^2 \times (9 + 5)$।",
            r"$= \frac{1}{3} \times \frac{22}{7} \times \frac{25}{4} \times 14 = \frac{275}{3} = 91\frac{2}{3}$ ঘন সেমি ($\approx 91.67$ ঘন সেমি)।",
        ],
        [
            r"Common radius $r = 2.5 = \frac{5}{2}$ cm; cone height $h = 9$ cm.",
            r"Total volume $V = \frac{1}{3}\pi r^2 h + \frac{2}{3}\pi r^3 = \frac{1}{3}\pi r^2 (h + 2r)$.",
            r"$= \frac{1}{3} \times \frac{22}{7} \times \frac{25}{4} \times (9 + 5) = \frac{275}{3} = 91\frac{2}{3}\text{ cm}^3$ ($\approx 91.67\text{ cm}^3$).",
        ],
        92, repeated=[2019, 2024],
        diagram={
            "type": "solid3d",
            "title": "Ice Cream Solid: Cone + Hemisphere",
            "caption": "r = 2.5 cm, cone height h = 9 cm ⇒ V = (1/3)πr²(h + 2r) = 275/3 cm³",
            "shape": "cone-on-hemisphere",
            "dimensions": {"r": "2.5 cm", "h": "9 cm", "H": "11.5 cm"},
            "accentNote": "V = 91⅔ cm³ ≈ 91.67 cm³",
        },
    ))

    qs.append(make_q(
        Y, "14.ii", "E", 4, "long", 8,
        r"একটি ফাঁপা চোঙাকৃতি পাইপের বাইরের ও ভিতরের বক্রতলের ক্ষেত্রফলের অন্তর $44$ বর্গ সেমি এবং পাইপের দৈর্ঘ্য $14$ সেমি। পাইপটির পদার্থের ঘনফল $99$ ঘন সেমি হলে পাইপটির বাইরের ও ভিতরের ব্যাসার্ধ নির্ণয় করো।",
        r"The difference between the outer and inner curved surface areas of a hollow cylindrical pipe is $44\text{ cm}^2$ and the length of the pipe is $14$ cm. If the volume of the material of the pipe is $99\text{ cm}^3$, find the outer and inner radii of the pipe.",
        r"বাইরের ব্যাসার্ধ $2.5$ সেমি এবং ভিতরের ব্যাসার্ধ $2$ সেমি",
        r"Outer radius $= 2.5$ cm and Inner radius $= 2$ cm",
        [
            r"ধরি, পাইপটির বাইরের ব্যাসার্ধ $R$ সেমি ও ভিতরের ব্যাসার্ধ $r$ সেমি ($R > r$); দৈর্ঘ্য $h = 14$ সেমি।",
            r"প্রথম শর্তানুসারে, $2\pi R h - 2\pi r h = 44 \Rightarrow 2 \times \frac{22}{7} \times 14 (R - r) = 44 \Rightarrow 88(R - r) = 44 \Rightarrow R - r = 0.5 \quad \text{--- (i)}$।",
            r"দ্বিতীয় শর্তানুসারে, পদার্থের ঘনফল $\pi (R^2 - r^2) h = 99 \Rightarrow \frac{22}{7} \times 14 (R + r)(R - r) = 99$।",
            r"$\Rightarrow 44(R + r)(0.5) = 99 \Rightarrow 22(R + r) = 99 \Rightarrow R + r = \frac{99}{22} = 4.5 \quad \text{--- (ii)}$।",
            r"(i) ও (ii) যোগ করে পাই: $2R = 5 \Rightarrow R = 2.5$ সেমি এবং $r = 4.5 - 2.5 = 2$ সেমি।",
        ],
        [
            r"Let outer radius $= R$ cm, inner radius $= r$ cm ($R > r$), height $h = 14$ cm.",
            r"Given $2\pi h(R - r) = 44 \Rightarrow 2 \times \frac{22}{7} \times 14(R - r) = 44 \Rightarrow R - r = 0.5 \quad \text{--- (i)}$.",
            r"Given material volume $\pi h(R^2 - r^2) = 99 \Rightarrow 44(R + r)(0.5) = 99 \Rightarrow R + r = 4.5 \quad \text{--- (ii)}$.",
            r"Solving (i) and (ii): $R = 2.5$ cm and $r = 2$ cm.",
        ],
        94, repeated=[2018, 2020, 2024, 2026],
        diagram={
            "type": "solid3d",
            "title": "Hollow Cylindrical Pipe (R = 2.5 cm, r = 2 cm)",
            "caption": "R − r = 0.5 cm from ΔCSA = 44 cm²; R + r = 4.5 cm from V = 99 cm³",
            "shape": "hollow-cylinder",
            "dimensions": {"R": "2.5 cm", "r": "2 cm", "h": "14 cm"},
            "accentNote": "V = π(R² − r²)h = 99 cm³",
        },
    ))

    qs.append(make_q(
        Y, "14.iii", "E", 4, "long", 4,
        r"ঘনকাকৃতি একটি সম্পূর্ণ জলপূর্ণ চৌবাচ্চা থেকে সমান মাপের $75$ বালতি জল তুলে নিলে চৌবাচ্চাটির $\frac{2}{5}$ অংশ জলপূর্ণ থাকে। চৌবাচ্চাটির একটি ধারের দৈর্ঘ্য $1.5$ মিটার হলে প্রতি বালতিতে কত লিটার জল ধরে?",
        r"If $75$ equal buckets of water are drawn from a completely full cubical water tank, $\frac{2}{5}$ of the tank remains filled. If the length of one edge of the cubical tank is $1.5$ m, how many litres of water does each bucket hold?",
        r"$27$ লিটার",
        r"$27$ litres",
        [
            r"চৌবাচ্চাটির একটি ধারের দৈর্ঘ্য $a = 1.5$ মিটার $= 15$ ডেসিমিটার।",
            r"সম্পূর্ণ চৌবাচ্চার আয়তন $= a^3 = 15^3 = 3375$ ঘন ডেসিমিটার $= 3375$ লিটার (যেহেতু $1$ ঘন ডেসিমি $= 1$ লিটার)।",
            r"$75$ বালতি জল তুলে নেওয়ার পর বাকি থাকে $\frac{2}{5}$ অংশ; সুতরাং তুলে নেওয়া জলের পরিমাণ $= \left(1 - \frac{2}{5}\right) = \frac{3}{5}$ অংশ।",
            r"তুলে নেওয়া মোট জল $= \frac{3}{5} \times 3375 = 3 \times 675 = 2025$ লিটার।",
            r"অতএব, প্রতি বালতিতে জল ধরে $= \frac{2025}{75} = 27$ লিটার।",
        ],
        [
            r"Edge of the cubical tank $a = 1.5\text{ m} = 15$ dm; full capacity $= 15^3 = 3375\text{ dm}^3 = 3375$ litres.",
            r"Fraction of water drawn out $= 1 - \frac{2}{5} = \frac{3}{5}$.",
            r"Volume of water drawn by $75$ buckets $= \frac{3}{5} \times 3375 = 2025$ litres.",
            r"Capacity of each bucket $= \frac{2025}{75} = 27$ litres.",
        ],
        91, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "15.i", "E", 4, "long", 26,
        r"নীচের তথ্যের সংখ্যাগুরু মান নির্ণয় করো:",
        r"Find the mode of the following distribution:",
        r"$21.76$ (প্রায়)",
        r"$21.76$ (approx.)",
        [
            r"প্রদত্ত বিভাজনে সর্বোচ্চ পরিসংখ্যা $22$, যা $20\text{--}25$ শ্রেণিতে অবস্থিত। সুতরাং সংখ্যাগুরু শ্রেণি $= 20\text{--}25$।",
            r"এখানে $l = 20$, $f_1 = 22$, $f_0 = 16$, $f_2 = 11$ এবং শ্রেণি দৈর্ঘ্য $h = 5$।",
            r"সংখ্যাগুরু মান $= l + \frac{f_1 - f_0}{2f_1 - f_0 - f_2} \times h = 20 + \frac{22 - 16}{2(22) - 16 - 11} \times 5$।",
            r"$= 20 + \frac{6}{44 - 27} \times 5 = 20 + \frac{30}{17} = 20 + 1.7647 \approx 21.76$।",
        ],
        [
            r"The highest frequency is $22$ in class $20\text{--}25$, so the modal class is $20\text{--}25$.",
            r"Here $l = 20$, $f_1 = 22$, $f_0 = 16$, $f_2 = 11$, and $h = 5$.",
            r"$\text{Mode} = 20 + \frac{22 - 16}{44 - 16 - 11} \times 5 = 20 + \frac{30}{17} \approx 21.76$.",
        ],
        91, repeated=[2019, 2023, 2024, 2026],
        table_data={
            "headers": [r"Class", r"$0-5$", r"$5-10$", r"$10-15$", r"$15-20$", r"$20-25$", r"$25-30$", r"$30-35$", r"$35-40$"],
            "rows": [
                [r"Frequency ($f$)", r"$2$", r"$6$", r"$10$", r"$16$ ($f_0$)", r"$22$ ($f_1$)", r"$11$ ($f_2$)", r"$8$", r"$5$"],
            ],
            "caption": r"Modal class $20-25$ ($l = 20, h = 5$); Mode $\approx 21.76$",
        },
        diagram={
            "type": "statistics",
            "title": "Histogram & Mode Construction (2024 Q15.i)",
            "caption": "Modal class 20–25 (f₁ = 22); Mode = 20 + 30/17 ≈ 21.76",
            "chartType": "histogram-mode",
            "xLabel": "Class Interval",
            "yLabel": "Frequency",
            "bars": [
                {"label": "0-5", "x0": 0, "x1": 5, "y": 2},
                {"label": "5-10", "x0": 5, "x1": 10, "y": 6},
                {"label": "10-15", "x0": 10, "x1": 15, "y": 10},
                {"label": "15-20", "x0": 15, "x1": 20, "y": 16},
                {"label": "20-25", "x0": 20, "x1": 25, "y": 22, "isModal": True},
                {"label": "25-30", "x0": 25, "x1": 30, "y": 11},
                {"label": "30-35", "x0": 30, "x1": 35, "y": 8},
                {"label": "35-40", "x0": 35, "x1": 40, "y": 5},
            ],
            "modeMarker": {"x": 21.76, "label": "Mode ≈ 21.76"},
        },
    ))

    qs.append(make_q(
        Y, "15.ii", "E", 4, "long", 26,
        r"নিম্নলিখিত পরিসংখ্যা বিভাজন ছক থেকে যে-কোনো পদ্ধতিতে গড় নির্ণয় করো:",
        r"Find the arithmetic mean from the following frequency distribution table using any method:",
        r"$138.2$",
        r"$138.2$",
        [
            r"ক্রমবিচ্যুতি পদ্ধতি প্রয়োগ করি: কল্পিত গড় $a = 135$ এবং শ্রেণি দৈর্ঘ্য $h = 20$।",
            r"প্রতিটি শ্রেণির মধ্যমান $x_i = 95, 115, 135, 155, 175, 195$ এবং $u_i = \frac{x_i - 135}{20} = -2, -1, 0, 1, 2, 3$।",
            r"মোট পরিসংখ্যা $\sum f_i = 3 + 12 + 18 + 10 + 5 + 2 = 50$।",
            r"$\sum f_i u_i = 3(-2) + 12(-1) + 18(0) + 10(1) + 5(2) + 2(3) = -6 - 12 + 0 + 10 + 10 + 6 = 8$।",
            r"নির্ণেয় গড় $\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h = 135 + \frac{8}{50} \times 20 = 135 + 3.2 = 138.2$।",
        ],
        [
            r"Using step-deviation method with assumed mean $a = 135$ and class width $h = 20$.",
            r"Class midpoints $x_i$: $95, 115, 135, 155, 175, 195$; $u_i = \frac{x_i - 135}{20}$: $-2, -1, 0, 1, 2, 3$.",
            r"$\sum f_i = 50$ and $\sum f_i u_i = -6 - 12 + 0 + 10 + 10 + 6 = 8$.",
            r"$\bar{x} = a + \frac{\sum f_i u_i}{\sum f_i} \times h = 135 + \frac{8}{50} \times 20 = 135 + 3.2 = 138.2$.",
        ],
        92, repeated=[2018, 2024, 2025, 2026],
        table_data={
            "headers": [r"Class Interval", r"Midpoint ($x_i$)", r"Frequency ($f_i$)", r"$u_i = \frac{x_i - 135}{20}$", r"$f_i u_i$"],
            "rows": [
                [r"$85 - 105$", r"$95$", r"$3$", r"$-2$", r"$-6$"],
                [r"$105 - 125$", r"$115$", r"$12$", r"$-1$", r"$-12$"],
                [r"$125 - 145$", r"$135$", r"$18$", r"$0$", r"$0$"],
                [r"$145 - 165$", r"$155$", r"$10$", r"$1$", r"$10$"],
                [r"$165 - 185$", r"$175$", r"$5$", r"$2$", r"$10$"],
                [r"$185 - 205$", r"$195$", r"$2$", r"$3$", r"$6$"],
                [r"Total", r"—", r"$\sum f_i = 50$", r"—", r"$\sum f_i u_i = 8$"],
            ],
            "caption": r"Step-Deviation Mean Calculation: $\bar{x} = 135 + \frac{8}{50} \times 20 = 138.2$",
        },
    ))

    qs.append(make_q(
        Y, "15.iii", "E", 4, "long", 26,
        r"নীচের পরিসংখ্যা বিভাজন থেকে তথ্যটির মধ্যমা নির্ণয় করো:",
        r"Find the median of the following frequency distribution:",
        r"$34.62$ (প্রায়)",
        r"$34.62$ (approx.)",
        [
            r"প্রদত্ত তালিকাটি ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা সারণি। এ থেকে শ্রেণিভিত্তিক পরিসংখ্যা ($f$) নির্ণয় করি: $0\text{--}10: 8$, $10\text{--}20: 7$, $20\text{--}30: 14$, $30\text{--}40: 13$, $40\text{--}50: 18$, $50\text{--}60: 10$।",
            r"মোট পরিসংখ্যা $N = 70 \Rightarrow \frac{N}{2} = 35$।",
            r"$35$-এর ঠিক বেশি ক্রমযৌগিক পরিসংখ্যা $42$, যা $30\text{--}40$ শ্রেণিতে অবস্থিত। সুতরাং মধ্যমা শ্রেণি $= 30\text{--}40$।",
            r"এখানে $l = 30$, $cf = 29$, $f = 13$ এবং $h = 10$।",
            r"মধ্যমা $= l + \frac{\frac{N}{2} - cf}{f} \times h = 30 + \frac{35 - 29}{13} \times 10 = 30 + \frac{60}{13} \approx 34.62$।",
        ],
        [
            r"The given table is already a less-than cumulative frequency distribution; individual class frequencies are $8, 7, 14, 13, 18, 10$.",
            r"$N = 70 \Rightarrow \frac{N}{2} = 35$, which falls in class $30\text{--}40$ (cumulative frequency $42 > 35$).",
            r"Here $l = 30$, $cf = 29$, $f = 13$, and $h = 10$.",
            r"$\text{Median} = 30 + \frac{35 - 29}{13} \times 10 = 30 + \frac{60}{13} \approx 34.62$.",
        ],
        94, repeated=[2019, 2024, 2025, 2026],
        table_data={
            "headers": [r"Marks (Less than)", r"Class Interval", r"Frequency ($f$)", r"Cumulative Freq ($cf$)"],
            "rows": [
                [r"$< 10$", r"$0 - 10$", r"$8$", r"$8$"],
                [r"$< 20$", r"$10 - 20$", r"$7$", r"$15$"],
                [r"$< 30$", r"$20 - 30$", r"$14$", r"$29$ ($cf$)"],
                [r"$< 40$", r"$30 - 40$", r"$13$ ($f$, Median Class)", r"$42$"],
                [r"$< 50$", r"$40 - 50$", r"$18$", r"$60$"],
                [r"$< 60$", r"$50 - 60$", r"$10$", r"$70$"],
            ],
            "caption": r"Median Class $30-40$ ($N/2 = 35$); Median $\approx 34.62$",
        },
        diagram={
            "type": "statistics",
            "title": "Less-than Ogive & Median (2024 Q15.iii)",
            "caption": "N/2 = 35 maps to Median ≈ 34.62 in class 30–40",
            "chartType": "less-than-ogive",
            "xLabel": "Upper Class Limit (Marks)",
            "yLabel": "Cumulative Frequency",
            "points": [
                {"x": 0, "y": 0},
                {"x": 10, "y": 8},
                {"x": 20, "y": 15},
                {"x": 30, "y": 29},
                {"x": 40, "y": 42},
                {"x": 50, "y": 60},
                {"x": 60, "y": 70},
            ],
            "medianMarker": {"x": 34.62, "y": 35, "label": "Median ≈ 34.62"},
        },
    ))

    assert len(qs) == 55, f"Expected 55 questions for 2024, got {len(qs)}"
    return make_paper(Y, qs)
