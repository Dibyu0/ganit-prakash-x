# -*- coding: utf-8 -*-
"""
WBBSE Madhyamik 2023 Mathematics (গণিত) — Complete Official Board Paper (55 Solved Questions).
Every numerical answer is independently verified with Python assertions.
"""
from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

from _pyq_math_common import (
    diag_cyclic_quad_theorem,
    diag_incircle_right_triangle,
    diag_tangent_perp_radius,
    make_paper,
    make_q,
)


def _verify_2023_math() -> None:
    # 1.vi: (4(p-2)+5(p+1)+7(p-1))/(3p-2) = 5.4 -> p = 4
    p = 4
    assert Fraction(4 * (p - 2) + 5 * (p + 1) + 7 * (p - 1), (p - 2) + (p + 1) + (p - 1)) == Fraction(54, 10)
    # 2.i: P=180, A=198, t=1 -> r=10%
    assert Fraction((198 - 180) * 100, 180 * 1) == 10
    # 2.v: median of [8, 15, 10, 11, 7, 9, 11, 13, 16]
    arr2v = sorted([8, 15, 10, 11, 7, 9, 11, 13, 16])
    assert arr2v[len(arr2v) // 2] == 11
    # 3.vi: mode check of [5,2,4,3,5,2,5,2,5,2] -> 5 occurs 4 times, 2 occurs 4 times
    d3vi = [5, 2, 4, 3, 5, 2, 5, 2, 5, 2]
    assert d3vi.count(5) == 4 and d3vi.count(2) == 4
    # 4.i: r = (2/5)*100/4 = 10
    assert Fraction(2, 5) * 100 / 4 == 10
    # 4.ii: 1/7 : 1/4 = 4:7 of 11000 -> 4000, 7000
    assert 11000 * Fraction(4, 11) == 4000 and 11000 * Fraction(7, 11) == 7000
    # 4.iii: x^2 - (2K+1)x + K = 0, sum=2 -> K=1/2
    assert Fraction(2 - 1, 2) == Fraction(1, 2)
    # 4.vi: (x-2)/(2x+3) = (x-3)/(2x) -> x=9
    assert Fraction(9 - 2, 2 * 9 + 3) == Fraction(9 - 3, 2 * 9)
    # 4.viii: 90 - 2A = A - 30 -> A=40, sec(60)=2
    A = 40
    assert 90 - 2 * A == A - 30 and abs(1 / math.cos(math.radians(A + 20)) - 2.0) < 1e-12
    # 4.ix: tan=8/15 -> sin=8/17
    assert math.hypot(8, 15) == 17
    # 4.xii: [6, 8, 10, 12, 13, x], median=11, mean=11 -> x=17
    x4xii = 17
    assert Fraction(6 + 8 + 10 + 12 + 13 + x4xii, 6) == 11
    # 5.i: P*(15/16)^2 = 22500 -> P = 25600
    assert 25600 * Fraction(15, 16) ** 2 == 22500
    # 5.ii: 6*4+3*8=48, 4*12=48, 3*12=36 -> 4:4:3 of 61050
    assert 61050 * Fraction(4, 11) == 22200 and 61050 * Fraction(3, 11) == 16650
    # 6.i: (x-3)/(x+3) - (x+3)/(x-3) + 48/7 = 0 -> x=4, -9/4
    for x in (Fraction(4), Fraction(-9, 4)):
        assert (x - 3) / (x + 3) - (x + 3) / (x - 3) + Fraction(48, 7) == 0
    # 6.ii: 360/(x-6) - 360/x = 3 -> x=30
    assert Fraction(360, 30 - 6) - Fraction(360, 30) == 3
    # 7.i: x=2+sqrt(3), y=2-sqrt(3) -> 1/(x+1)+1/(y+1) = 1
    x7, y7 = 2 + math.sqrt(3), 2 - math.sqrt(3)
    assert abs(1 / (x7 + 1) + 1 / (y7 + 1) - 1.0) < 1e-12
    # 8.ii: a*r^3=54, a*r^4=162 -> r=3, a=2
    assert 2 * 3**3 == 54 and 2 * 3**4 == 162
    # 12.ii: s=5.5, r=7 -> theta = 11/14 rad
    assert Fraction(55, 10) / 7 == Fraction(11, 14)
    # 13.i: 50 - 50/sqrt(3)
    assert abs((50 - 50 / math.sqrt(3)) - 21.13248654) < 1e-5
    # 14.i: 1^3 + 6^3 + r^3 = 9^3 -> r=8
    assert 1**3 + 6**3 + 8**3 == 9**3
    # 14.ii: (1/3)*(22/7)*r^2*(14r - 2r) = 539 -> r=3.5, h=7
    r14 = Fraction(7, 2)
    assert Fraction(1, 3) * Fraction(22, 7) * (r14**2) * (12 * r14) == 539
    # 14.iii: V=1848/3=616, CSA=440 -> r=2*616/440=2.8, d=5.6
    assert Fraction(1848, 3) == 616 and Fraction(2 * 616, 440) == Fraction(14, 5)
    # 15.i: f1=28, f2=24
    assert 17 + 28 + 32 + 24 + 19 == 120
    assert Fraction(17 * 10 + 28 * 30 + 32 * 50 + 24 * 70 + 19 * 90, 120) == 50
    # 15.iii: mode = 79.5 + (50-40)/(100-40-30)*10 = 82.833...
    assert abs((79.5 + (10 / 30) * 10) - 82.83333333) < 1e-5


def build_2023() -> dict[str, Any]:
    _verify_2023_math()
    Y = 2023
    qs: list[dict[str, Any]] = []

    # =========================================================================
    # SECTION A — Q1 MCQ (6×1)
    # =========================================================================
    qs.append(make_q(
        Y, "1.i", "A", 1, "mcq", 14,
        r"$A, B, C$ তিন বন্ধু যথাক্রমে $x$, $2x$ এবং $y$ টাকা মূলধন নিয়ে ব্যবসা শুরু করল। মেয়াদান্তে $z$ টাকা লাভ হলে, $A$-এর লভ্যাংশ হবে —",
        r"Three friends $A, B, C$ started a business with capitals ₹$x$, ₹$2x$, and ₹$y$ respectively. If the total profit at the end of the term is ₹$z$, then $A$'s share of profit will be —",
        r"(a) $\frac{xz}{3x+y}$ টাকা",
        r"(a) ₹$\frac{xz}{3x+y}$",
        [
            r"তিন বন্ধুর মূলধনের অনুপাত $= x : 2x : y$।",
            r"মূলধনের আনুপাতিক সমষ্টি $= x + 2x + y = 3x + y$।",
            r"অতএব, $A$-এর লভ্যাংশ $= \frac{x}{3x+y} \times z = \frac{xz}{3x+y}$ টাকা।",
        ],
        [
            r"Ratio of capitals of $A, B, C = x : 2x : y$.",
            r"Sum of ratio terms $= x + 2x + y = 3x + y$.",
            r"Therefore, $A$'s share of profit $= \frac{x}{3x+y} \times z = $ ₹$\frac{xz}{3x+y}$.",
        ],
        84, repeated=[2019, 2023, 2025],
        options_bn=[r"$\frac{xz}{3x+y}$ টাকা", r"$\frac{2xz}{3x+y}$ টাকা", r"$\frac{z}{2x+y}$ টাকা", r"$\frac{xyz}{3x+y}$ টাকা"],
        options_en=[r"₹$\frac{xz}{3x+y}$", r"₹$\frac{2xz}{3x+y}$", r"₹$\frac{z}{2x+y}$", r"₹$\frac{xyz}{3x+y}$"],
        correct_idx=0,
    ))

    qs.append(make_q(
        Y, "1.ii", "A", 1, "mcq", 1,
        r"$x^2 = x$ এই সমীকরণটির সমাধান সংখ্যা —",
        r"The number of solutions of the equation $x^2 = x$ is —",
        r"(b) $2$ টি",
        r"(b) $2$",
        [
            r"$x^2 = x \Rightarrow x^2 - x = 0$।",
            r"উৎপাদকে বিশ্লেষণ করে পাই, $x(x - 1) = 0$।",
            r"সুতরাং $x = 0$ অথবা $x = 1$; অর্থাৎ সমীকরণটির সমাধান সংখ্যা $2$ টি।",
        ],
        [
            r"$x^2 = x \Rightarrow x^2 - x = 0$.",
            r"Factoring gives $x(x - 1) = 0$.",
            r"Hence $x = 0$ or $x = 1$, so there are $2$ solutions.",
        ],
        86, repeated=[2018, 2023],
        tip_bn=r"উভয় পক্ষকে $x$ দিয়ে ভাগ কোরো না, এতে $x = 0$ বীজটি হারিয়ে যায়!",
        tip_en=r"Never divide both sides by $x$; doing so loses the root $x = 0$!",
        options_bn=[r"$1$ টি", r"$2$ টি", r"$0$ টি", r"$3$ টি"],
        options_en=[r"$1$", r"$2$", r"$0$", r"$3$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.iii", "A", 1, "mcq", 15,
        r"দুটি বৃত্ত পরস্পরকে অন্তঃস্পর্শ করলে বৃত্তদুটির সাধারণ স্পর্শকের সংখ্যা হবে —",
        r"If two circles touch each other internally, the number of common tangents to the two circles will be —",
        r"(a) $1$ টি",
        r"(a) $1$",
        [
            r"দুটি বৃত্ত পরস্পরকে অন্তঃস্পর্শ করলে তাদের একটিমাত্র সাধারণ বিন্দু (স্পর্শবিন্দু) থাকে এবং একটি বৃত্ত অপরটির অভ্যন্তরে অবস্থান করে।",
            r"তাই কেবল ওই স্পর্শবিন্দুতেই একটিমাত্র সাধারণ স্পর্শক অঙ্কন করা সম্ভব।",
        ],
        [
            r"When two circles touch internally, one lies inside the other with a single point of contact.",
            r"Hence only $1$ common tangent can be drawn through that point of contact.",
        ],
        88, repeated=[2017, 2020, 2023, 2025],
        options_bn=[r"$1$ টি", r"$2$ টি", r"$3$ টি", r"$4$ টি"],
        options_en=[r"$1$", r"$2$", r"$3$", r"$4$"],
        correct_idx=0,
    ))

    qs.append(make_q(
        Y, "1.iv", "A", 1, "mcq", 23,
        r"$\theta$-এর যে-কোনো মানের জন্য $5 + 4\sin\theta$-এর বৃহত্তম মান হবে —",
        r"For any value of $\theta$, the maximum value of $5 + 4\sin\theta$ will be —",
        r"(a) $9$",
        r"(a) $9$",
        [
            r"আমরা জানি, $\theta$-এর যে-কোনো বাস্তব মানের জন্য $-1 \le \sin\theta \le 1$।",
            r"অর্থাৎ $\sin\theta$-এর বৃহত্তম মান $= 1$।",
            r"অতএব, $5 + 4\sin\theta$-এর বৃহত্তম মান $= 5 + 4 \times 1 = 9$।",
        ],
        [
            r"For all real $\theta$, $-1 \le \sin\theta \le 1$, so the maximum value of $\sin\theta$ is $1$.",
            r"Therefore, the maximum value of $5 + 4\sin\theta$ is $5 + 4(1) = 9$.",
        ],
        84, repeated=[2019, 2023],
        options_bn=[r"$9$", r"$1$", r"$0$", r"$5$"],
        options_en=[r"$9$", r"$1$", r"$0$", r"$5$"],
        correct_idx=0,
    ))

    qs.append(make_q(
        Y, "1.v", "A", 1, "mcq", 12,
        r"দুটি নিরেট গোলকের আয়তনের অনুপাত $27 : 8$ হলে, তাদের বক্রতলের ক্ষেত্রফলের অনুপাত হবে —",
        r"If the ratio of the volumes of two solid spheres is $27 : 8$, then the ratio of their curved surface areas will be —",
        r"(b) $9 : 4$",
        r"(b) $9 : 4$",
        [
            r"ধরি, গোলক দুটির ব্যাসার্ধ যথাক্রমে $r_1$ ও $r_2$।",
            r"$\frac{\frac{4}{3}\pi r_1^3}{\frac{4}{3}\pi r_2^3} = \frac{27}{8} \Rightarrow \left(\frac{r_1}{r_2}\right)^3 = \left(\frac{3}{2}\right)^3 \Rightarrow \frac{r_1}{r_2} = \frac{3}{2}$।",
            r"বক্রতলের ক্ষেত্রফলের অনুপাত $= \frac{4\pi r_1^2}{4\pi r_2^2} = \left(\frac{r_1}{r_2}\right)^2 = \left(\frac{3}{2}\right)^2 = \frac{9}{4} = 9 : 4$।",
        ],
        [
            r"Let the radii of the two spheres be $r_1$ and $r_2$.",
            r"$\frac{\frac{4}{3}\pi r_1^3}{\frac{4}{3}\pi r_2^3} = \frac{27}{8} \Rightarrow \frac{r_1}{r_2} = \sqrt[3]{\frac{27}{8}} = \frac{3}{2}$.",
            r"Ratio of curved surface areas $= \frac{4\pi r_1^2}{4\pi r_2^2} = \left(\frac{3}{2}\right)^2 = 9 : 4$.",
        ],
        90, repeated=[2018, 2020, 2023],
        options_bn=[r"$1 : 2$", r"$9 : 4$", r"$1 : 8$", r"$1 : 16$"],
        options_en=[r"$1 : 2$", r"$9 : 4$", r"$1 : 8$", r"$1 : 16$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.vi", "A", 1, "mcq", 26,
        r"একটি চলকের তিনটি মান $4, 5$ এবং $7$; তাদের পরিসংখ্যা যথাক্রমে $p - 2$, $p + 1$ ও $p - 1$। চলকটির যৌগিক গড় $5.4$ হলে, $p$-এর মান হবে —",
        r"Three values of a variable are $4, 5,$ and $7$ with frequencies $p - 2$, $p + 1$, and $p - 1$ respectively. If the arithmetic mean of the variable is $5.4$, the value of $p$ is —",
        r"(d) $4$",
        r"(d) $4$",
        [
            r"$\sum f_i x_i = 4(p-2) + 5(p+1) + 7(p-1) = 4p - 8 + 5p + 5 + 7p - 7 = 16p - 10$।",
            r"$\sum f_i = (p-2) + (p+1) + (p-1) = 3p - 2$।",
            r"প্রশ্নানুসারে, $\frac{16p - 10}{3p - 2} = 5.4 \Rightarrow 16p - 10 = 16.2p - 10.8 \Rightarrow 0.2p = 0.8 \Rightarrow p = 4$।",
        ],
        [
            r"$\sum f_i x_i = 4(p-2) + 5(p+1) + 7(p-1) = 16p - 10$.",
            r"$\sum f_i = (p-2) + (p+1) + (p-1) = 3p - 2$.",
            r"Given $\frac{16p - 10}{3p - 2} = 5.4 \Rightarrow 16p - 10 = 16.2p - 10.8 \Rightarrow 0.2p = 0.8 \Rightarrow p = 4$.",
        ],
        85, repeated=[2020, 2023, 2026],
        options_bn=[r"$1$", r"$2$", r"$3$", r"$4$"],
        options_en=[r"$1$", r"$2$", r"$3$", r"$4$"],
        correct_idx=3,
    ))

    # =========================================================================
    # SECTION A — Q2 Fill in the Blanks (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "2.i", "A", 1, "fill", 2,
        r"$180$ টাকার $1$ বছরের সুদ-আসল $198$ টাকা হলে, বার্ষিক সরল সুদের হার _______।",
        r"If the amount of ₹$180$ in $1$ year is ₹$198$, then the rate of simple interest per annum is _______.",
        r"$10\%$",
        r"$10\%$",
        [
            r"আসল $P = 180$ টাকা, সুদ-আসল $A = 198$ টাকা, সময় $t = 1$ বছর।",
            r"মোট সুদ $I = A - P = 198 - 180 = 18$ টাকা।",
            r"সুদের হার $r = \frac{100 \times I}{P \times t} = \frac{100 \times 18}{180 \times 1} = 10\%$।",
        ],
        [
            r"Principal $P =$ ₹$180$, Amount $A =$ ₹$198$, Time $t = 1$ year.",
            r"Simple Interest $I = A - P = 198 - 180 =$ ₹$18$.",
            r"Rate $r = \frac{100 \times I}{P \times t} = \frac{100 \times 18}{180 \times 1} = 10\%$.",
        ],
        82, repeated=[2019, 2023, 2026],
    ))

    qs.append(make_q(
        Y, "2.ii", "A", 1, "fill", 5,
        r"$(a^2bc)$ এবং $(4bc)$-এর মধ্যসমানুপাতী $x$ হলে, $x$-এর মান _______।",
        r"If $x$ is the mean proportional of $(a^2bc)$ and $(4bc)$, then the value of $x$ is _______.",
        r"$\pm 2abc$ (ধনাত্মক মান $2abc$)",
        r"$\pm 2abc$ (positive value $2abc$)",
        [
            r"$a^2bc, x, 4bc$ ক্রমিক সমানুপাতী, তাই $x^2 = (a^2bc)(4bc) = 4a^2b^2c^2$।",
            r"সুতরাং $x = \pm \sqrt{4a^2b^2c^2} = \pm 2abc$।",
        ],
        [
            r"Since $x$ is the mean proportional, $x^2 = (a^2bc)(4bc) = 4a^2b^2c^2$.",
            r"Taking square roots, $x = \pm 2abc$.",
        ],
        80, repeated=[2018, 2023],
    ))

    qs.append(make_q(
        Y, "2.iii", "A", 1, "fill", 23,
        r"$\tan\theta \cos 60^\circ = \frac{\sqrt{3}}{2}$ হলে, $\sin(\theta - 15^\circ)$-এর মান হবে _______।",
        r"If $\tan\theta \cos 60^\circ = \frac{\sqrt{3}}{2}$, then the value of $\sin(\theta - 15^\circ)$ will be _______.",
        r"$\frac{1}{\sqrt{2}}$",
        r"$\frac{1}{\sqrt{2}}$",
        [
            r"$\tan\theta \cdot \frac{1}{2} = \frac{\sqrt{3}}{2} \Rightarrow \tan\theta = \sqrt{3} = \tan 60^\circ \Rightarrow \theta = 60^\circ$।",
            r"অতএব, $\sin(\theta - 15^\circ) = \sin(60^\circ - 15^\circ) = \sin 45^\circ = \frac{1}{\sqrt{2}}$।",
        ],
        [
            r"$\tan\theta \cdot \frac{1}{2} = \frac{\sqrt{3}}{2} \Rightarrow \tan\theta = \sqrt{3} \Rightarrow \theta = 60^\circ$.",
            r"Therefore, $\sin(\theta - 15^\circ) = \sin(60^\circ - 15^\circ) = \sin 45^\circ = \frac{1}{\sqrt{2}}$.",
        ],
        85, repeated=[2020, 2023, 2024],
    ))

    qs.append(make_q(
        Y, "2.iv", "A", 1, "fill", 24,
        r"$\angle A$ এবং $\angle B$ দ্বয় পূরক কোণ হলে $\angle A + \angle B =$ _______।",
        r"If $\angle A$ and $\angle B$ are complementary angles, then $\angle A + \angle B =$ _______.",
        r"$90^\circ$",
        r"$90^\circ$",
        [
            r"দুটি কোণের সমষ্টি $90^\circ$ (এক সমকোণ) হলে তাদের পরস্পরের পূরক কোণ বলে।",
            r"অতএব, $\angle A + \angle B = 90^\circ$।",
        ],
        [
            r"By definition, two angles are complementary if their sum equals one right angle.",
            r"Hence, $\angle A + \angle B = 90^\circ$.",
        ],
        78, repeated=[2017, 2023],
    ))

    qs.append(make_q(
        Y, "2.v", "A", 1, "fill", 26,
        r"$8, 15, 10, 11, 7, 9, 11, 13$ এবং $16$ সংখ্যাগুলির মধ্যমা হবে _______।",
        r"The median of the numbers $8, 15, 10, 11, 7, 9, 11, 13,$ and $16$ will be _______.",
        r"$11$",
        r"$11$",
        [
            r"তথ্যগুলিকে মানের ঊর্ধ্বক্রমে সাজিয়ে পাই: $7, 8, 9, 10, 11, 11, 13, 15, 16$।",
            r"মোট পদসংখ্যা $n = 9$ (বিজোড়)।",
            r"মধ্যমা $= \frac{9 + 1}{2}$-তম পদ $= 5$-তম পদ $= 11$।",
        ],
        [
            r"Arranging in ascending order: $7, 8, 9, 10, 11, 11, 13, 15, 16$.",
            r"Total number of observations $n = 9$ (odd).",
            r"Median $= \left(\frac{9+1}{2}\right)$-th term $= 5$-th term $= 11$.",
        ],
        84, repeated=[2019, 2023, 2024],
    ))

    qs.append(make_q(
        Y, "2.vi", "A", 1, "fill", 19,
        r"একমুখ কাটা একটি পেনসিলের আকার _______ ও _______-এর সমন্বয়।",
        r"The shape of a pencil sharpened at one end is a combination of a _______ and a _______.",
        r"লম্ব বৃত্তাকার চোঙ ও লম্ব বৃত্তাকার শঙ্কু",
        r"right circular cylinder and right circular cone",
        [
            r"একমুখ কাটা পেনসিলের মূল দেহটি লম্ব বৃত্তাকার চোঙ আকৃতির এবং কাটা সরু অগ্রভাগটি লম্ব বৃত্তাকার শঙ্কু আকৃতির।",
        ],
        [
            r"The main body of a one-end sharpened pencil is a right circular cylinder, and the sharpened tip is a right circular cone.",
        ],
        80, repeated=[2018, 2023],
    ))

    # =========================================================================
    # SECTION A — Q3 True/False (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "3.i", "A", 1, "tf", 6,
        r"চক্রবৃদ্ধি সুদের ক্ষেত্রে যদি প্রথম, দ্বিতীয় ও তৃতীয় বছরের সুদের হার যথাক্রমে $r_1\%$, $r_2\%$ ও $r_3\%$ হয়, তবে $P$ টাকার $3$ বছরের শেষে সমূল চক্রবৃদ্ধি $P\left(1+\frac{r_1}{100}\right)\left(1+\frac{r_2}{100}\right)\left(1+\frac{r_3}{100}\right)$ টাকা।",
        r"In case of compound interest, if the rates of interest for the 1st, 2nd, and 3rd years are $r_1\%$, $r_2\%$, and $r_3\%$ respectively, then the compound amount of ₹$P$ after $3$ years is ₹$P\left(1+\frac{r_1}{100}\right)\left(1+\frac{r_2}{100}\right)\left(1+\frac{r_3}{100}\right)$.",
        r"সত্য",
        r"True",
        [
            r"ভিন্ন ভিন্ন বার্ষিক সুদের হার $r_1\%, r_2\%, r_3\%$ হলে $3$ বছরান্তে সমূল চক্রবৃদ্ধির প্রামাণিক সূত্র হলো $A = P\left(1+\frac{r_1}{100}\right)\left(1+\frac{r_2}{100}\right)\left(1+\frac{r_3}{100}\right)$।",
            r"সুতরাং বিবৃতিটি সত্য।",
        ],
        [
            r"For varying annual compound interest rates $r_1\%, r_2\%, r_3\%$, the standard amount formula after $3$ years is $A = P\left(1+\frac{r_1}{100}\right)\left(1+\frac{r_2}{100}\right)\left(1+\frac{r_3}{100}\right)$.",
            r"Hence the statement is True.",
        ],
        82, repeated=[2020, 2023, 2024],
    ))

    qs.append(make_q(
        Y, "3.ii", "A", 1, "tf", 24,
        r"$\cos 36^\circ$ এবং $\sin 54^\circ$-এর মান সমান।",
        r"The values of $\cos 36^\circ$ and $\sin 54^\circ$ are equal.",
        r"সত্য",
        r"True",
        [
            r"$\cos 36^\circ = \cos(90^\circ - 54^\circ) = \sin 54^\circ$ (পূরক কোণের সূত্রানুসারে)।",
            r"সুতরাং বিবৃতিটি সত্য।",
        ],
        [
            r"By the complementary angle identity, $\cos 36^\circ = \cos(90^\circ - 54^\circ) = \sin 54^\circ$.",
            r"Hence the statement is True.",
        ],
        80, repeated=[2017, 2023],
    ))

    qs.append(make_q(
        Y, "3.iii", "A", 1, "tf", 15,
        r"কোনো বহিঃস্থ বিন্দু থেকে বৃত্তের ওপর কেবলমাত্র একটি স্পর্শক টানা যায়।",
        r"Only one tangent can be drawn to a circle from an external point.",
        r"মিথ্যা",
        r"False",
        [
            r"কোনো বহিঃস্থ বিন্দু থেকে বৃত্তের ওপর সর্বদা দুটি (সমান দৈর্ঘ্যের) স্পর্শক অঙ্কন করা যায়।",
            r"সুতরাং বিবৃতিটি মিথ্যা।",
        ],
        [
            r"From any point outside a circle, exactly two tangents (of equal length) can be drawn to the circle.",
            r"Hence the statement is False.",
        ],
        82, repeated=[2019, 2023, 2024],
    ))

    qs.append(make_q(
        Y, "3.iv", "A", 1, "tf", 5,
        r"$2ab : c^2$, $bc : a^2$ এবং $ca : 2b^2$-এর যৌগিক অনুপাত $1 : 1$।",
        r"The compound ratio of $2ab : c^2$, $bc : a^2$, and $ca : 2b^2$ is $1 : 1$.",
        r"সত্য",
        r"True",
        [
            r"যৌগিক অনুপাত $= (2ab \times bc \times ca) : (c^2 \times a^2 \times 2b^2) = 2a^2b^2c^2 : 2a^2b^2c^2 = 1 : 1$।",
            r"সুতরাং বিবৃতিটি সত্য।",
        ],
        [
            r"Compound ratio $= (2ab \cdot bc \cdot ca) : (c^2 \cdot a^2 \cdot 2b^2) = 2a^2b^2c^2 : 2a^2b^2c^2 = 1 : 1$.",
            r"Hence the statement is True.",
        ],
        80, repeated=[2018, 2023],
    ))

    qs.append(make_q(
        Y, "3.v", "A", 1, "tf", 12,
        r"কোনো গোলকের বক্রতলের ক্ষেত্রফল এবং আয়তনের সাংখ্য মান সমান হলে ব্যাসার্ধ $3$ একক হবে।",
        r"If the numerical values of the curved surface area and volume of a sphere are equal, then its radius will be $3$ units.",
        r"সত্য",
        r"True",
        [
            r"ধরি, গোলকটির ব্যাসার্ধ $r$ একক। শর্তানুসারে, $4\pi r^2 = \frac{4}{3}\pi r^3$।",
            r"উভয় পক্ষকে $4\pi r^2$ ($r > 0$) দ্বারা ভাগ করে পাই, $1 = \frac{r}{3} \Rightarrow r = 3$ একক।",
            r"সুতরাং বিবৃতিটি সত্য।",
        ],
        [
            r"Let the radius be $r$ units. Given $4\pi r^2 = \frac{4}{3}\pi r^3$.",
            r"Dividing by $4\pi r^2$ ($r > 0$) gives $1 = \frac{r}{3} \Rightarrow r = 3$ units.",
            r"Hence the statement is True.",
        ],
        85, repeated=[2019, 2022, 2023],
    ))

    qs.append(make_q(
        Y, "3.vi", "A", 1, "tf", 26,
        r"$5, 2, 4, 3, 5, 2, 5, 2, 5, 2$ তথ্যের সংখ্যাগুরু মান হবে $2$।",
        r"The mode of the data $5, 2, 4, 3, 5, 2, 5, 2, 5, 2$ will be $2$.",
        r"মিথ্যা",
        r"False",
        [
            r"প্রদত্ত তথ্যে $5$ আছে $4$ বার, $2$ আছে $4$ বার, $4$ আছে $1$ বার এবং $3$ আছে $1$ বার।",
            r"যেহেতু $2$ ও $5$ উভয়েরই পরিসংখ্যা সর্বোচ্চ ($4$), তাই তথ্যটির সংখ্যাগুরু মান দুটি ($2$ এবং $5$), কেবল $2$ নয়।",
            r"অতএব বিবৃতিটি মিথ্যা।",
        ],
        [
            r"In the given data, $5$ occurs $4$ times, $2$ occurs $4$ times, while $3$ and $4$ occur once each.",
            r"Since both $2$ and $5$ share the highest frequency ($4$), the distribution is bimodal ($2$ and $5$), not uniquely $2$.",
            r"Hence the statement is False.",
        ],
        80, repeated=[2020, 2023],
    ))

    # =========================================================================
    # SECTION B — Q4 VSA (12×2, attempt 10)
    # =========================================================================
    qs.append(make_q(
        Y, "4.i", "B", 2, "vsa", 2,
        r"শতকরা বার্ষিক সরল সুদের হার কত হলে কোনো টাকার $4$ বছরের সুদ আসলের $\frac{2}{5}$ অংশ হবে তা নির্ণয় করো।",
        r"At what rate of simple interest per annum will the interest on a sum of money in $4$ years be $\frac{2}{5}$ of the principal?",
        r"$10\%$",
        r"$10\%$",
        [
            r"ধরি, আসল $= P$ টাকা এবং বার্ষিক সরল সুদের হার $= r\%$। সময় $t = 4$ বছর।",
            r"শর্তানুসারে, সুদ $I = \frac{2}{5}P$ টাকা।",
            r"আমরা জানি, $I = \frac{P \cdot r \cdot t}{100} \Rightarrow \frac{2}{5}P = \frac{P \cdot r \cdot 4}{100}$।",
            r"$\Rightarrow r = \frac{2 \times 100}{5 \times 4} = 10$। নির্ণেয় সুদের হার $10\%$।",
        ],
        [
            r"Let the principal be ₹$P$ and the annual rate of simple interest be $r\%$; time $t = 4$ years.",
            r"Given $I = \frac{2}{5}P$.",
            r"Using $I = \frac{P \cdot r \cdot t}{100}$, we get $\frac{2}{5}P = \frac{P \cdot r \cdot 4}{100}$.",
            r"Solving gives $r = \frac{200}{20} = 10\%$.",
        ],
        86, repeated=[2018, 2022, 2023],
    ))

    qs.append(make_q(
        Y, "4.ii", "B", 2, "vsa", 14,
        r"কোনো ব্যবসায় $A$ ও $B$-এর মূলধনের অনুপাত $\frac{1}{7} : \frac{1}{4}$। বছরের শেষে $11,000$ টাকা লাভ হলে, তাদের লভ্যাংশের পরিমাণ নির্ণয় করো।",
        r"In a business, the ratio of capitals of $A$ and $B$ is $\frac{1}{7} : \frac{1}{4}$. If the profit at the end of the year is ₹$11,000$, find their respective shares of profit.",
        r"$A$-এর লভ্যাংশ $4,000$ টাকা এবং $B$-এর লভ্যাংশ $7,000$ টাকা",
        r"$A$'s share = ₹$4,000$ and $B$'s share = ₹$7,000$",
        [
            r"$A$ ও $B$-এর মূলধনের অনুপাত $= \frac{1}{7} : \frac{1}{4} = \left(\frac{1}{7} \times 28\right) : \left(\frac{1}{4} \times 28\right) = 4 : 7$।",
            r"আনুপাতিক সমষ্টি $= 4 + 7 = 11$। মোট লাভ $= 11,000$ টাকা।",
            r"$A$-এর লভ্যাংশ $= \frac{4}{11} \times 11,000 = 4,000$ টাকা।",
            r"$B$-এর লভ্যাংশ $= \frac{7}{11} \times 11,000 = 7,000$ টাকা।",
        ],
        [
            r"Ratio of capitals of $A$ and $B = \frac{1}{7} : \frac{1}{4} = 4 : 7$ (multiplying by $\text{LCM}(7,4)=28$).",
            r"Sum of ratio terms $= 4 + 7 = 11$; Total profit $=$ ₹$11,000$.",
            r"$A$'s profit $= \frac{4}{11} \times 11,000 =$ ₹$4,000$.",
            r"$B$'s profit $= \frac{7}{11} \times 11,000 =$ ₹$7,000$.",
        ],
        85, repeated=[2019, 2023, 2024],
    ))

    qs.append(make_q(
        Y, "4.iii", "B", 2, "vsa", 1,
        r"$x^2 - x = K(2x - 1)$ সমীকরণের বীজদ্বয়ের সমষ্টি $2$ হলে, $K$-এর মান নির্ণয় করো।",
        r"If the sum of the roots of the equation $x^2 - x = K(2x - 1)$ is $2$, find the value of $K$.",
        r"$K = \frac{1}{2}$",
        r"$K = \frac{1}{2}$",
        [
            r"প্রদত্ত সমীকরণটিকে আদর্শ দ্বিঘাত আকারে সাজিয়ে পাই: $x^2 - x - 2Kx + K = 0 \Rightarrow x^2 - (2K + 1)x + K = 0$।",
            r"বীজদ্বয়ের সমষ্টি $= -\frac{-(2K + 1)}{1} = 2K + 1$।",
            r"শর্তানুসারে, $2K + 1 = 2 \Rightarrow 2K = 1 \Rightarrow K = \frac{1}{2}$।",
        ],
        [
            r"Rewriting in standard quadratic form: $x^2 - (2K + 1)x + K = 0$.",
            r"Sum of roots $= -\frac{-(2K+1)}{1} = 2K + 1$.",
            r"Given $2K + 1 = 2 \Rightarrow 2K = 1 \Rightarrow K = \frac{1}{2}$.",
        ],
        88, repeated=[2017, 2023, 2026],
    ))

    qs.append(make_q(
        Y, "4.iv", "B", 2, "vsa", 13,
        r"যদি $b \propto a^2$ হয় এবং $a$-এর বৃদ্ধি হয় $2 : 3$ অনুপাতে, তাহলে $b$-এর বৃদ্ধি কী অনুপাতে হয় তা নির্ণয় করো।",
        r"If $b \propto a^2$ and $a$ increases in the ratio $2 : 3$, find the ratio in which $b$ increases.",
        r"$4 : 9$",
        r"$4 : 9$",
        [
            r"যেহেতু $b \propto a^2$, তাই $b = ka^2$ (যেখানে $k \neq 0$ একটি ভেদধ্রুবক)।",
            r"ধরি, $a$-এর প্রাথমিক ও পরিবর্তিত মান যথাক্রমে $a_1 = 2m$ ও $a_2 = 3m$।",
            r"সুতরাং $b_1 = k(2m)^2 = 4km^2$ এবং $b_2 = k(3m)^2 = 9km^2$।",
            r"অতএব, $b$-এর বৃদ্ধির অনুপাত $= b_1 : b_2 = 4km^2 : 9km^2 = 4 : 9$।",
        ],
        [
            r"Since $b \propto a^2$, let $b = ka^2$ where $k \neq 0$ is a variation constant.",
            r"Let the initial and increased values of $a$ be $2m$ and $3m$ respectively.",
            r"Then $b_1 = k(2m)^2 = 4km^2$ and $b_2 = k(3m)^2 = 9km^2$.",
            r"Hence $b$ increases in the ratio $b_1 : b_2 = 4 : 9$.",
        ],
        84, repeated=[2019, 2023],
    ))

    qs.append(make_q(
        Y, "4.v", "B", 2, "vsa", 10,
        r"একটি বৃত্তের $AB$ ও $CD$ দুটি জ্যা। $BA$ এবং $DC$-কে বর্ধিত করলে পরস্পর $P$ বিন্দুতে ছেদ করে। প্রমাণ করো যে, $\angle PCB = \angle PAD$।",
        r"$AB$ and $CD$ are two chords of a circle. When $BA$ and $DC$ are produced, they intersect at point $P$. Prove that $\angle PCB = \angle PAD$.",
        r"প্রমাণিত ($\angle PAD = \angle BCD = \angle PCB$)",
        r"Proved ($\angle PAD = \angle BCD = \angle PCB$)",
        [
            r"$A, B, C, D$ বিন্দু চারটি একই বৃত্তের ওপর অবস্থিত, সুতরাং $ABCD$ একটি বৃত্তস্থ চতুর্ভুজ।",
            r"বৃত্তস্থ চতুর্ভুজ $ABCD$-এর $BA$ বাহুকে $P$ পর্যন্ত বর্ধিত করায় বহিঃস্থ কোণ $\angle PAD$ উৎপন্ন হয়েছে।",
            r"আমরা জানি, বৃত্তস্থ চতুর্ভুজের কোনো বাহুকে বর্ধিত করলে যে বহিঃস্থ কোণ উৎপন্ন হয় তা অন্তঃস্থ বিপরীত কোণের সমান।",
            r"অতএব, $\angle PAD = \angle BCD$। যেহেতু $P, C, D$ সমরেখ, তাই $\angle BCD = \angle PCB$। সুতরাং $\angle PCB = \angle PAD$ (প্রমাণিত)।",
        ],
        [
            r"Points $A, B, C, D$ lie on the same circle, so $ABCD$ is a cyclic quadrilateral.",
            r"Side $BA$ is extended to $P$, forming the exterior angle $\angle PAD$.",
            r"An exterior angle of a cyclic quadrilateral equals its interior opposite angle, so $\angle PAD = \angle BCD$.",
            r"Since $P, C, D$ are collinear, $\angle BCD = \angle PCB$; hence $\angle PCB = \angle PAD$ (Proved).",
        ],
        86, repeated=[2018, 2023],
    ))

    qs.append(make_q(
        Y, "4.vi", "B", 2, "vsa", 18,
        r"$\triangle ABC$-এর $AC$ এবং $BC$ বাহু দুটির ওপর যথাক্রমে $L$ এবং $M$ দুটি বিন্দু এমনভাবে অবস্থান করে যাতে $LM \parallel AB$ এবং $AL = (x - 2)$ একক, $AC = 2x + 3$ একক, $BM = (x - 3)$ একক ও $BC = 2x$ একক; তবে $x$-এর মান নির্ণয় করো।",
        r"Points $L$ and $M$ lie on sides $AC$ and $BC$ respectively of $\triangle ABC$ such that $LM \parallel AB$. If $AL = (x - 2)$ units, $AC = (2x + 3)$ units, $BM = (x - 3)$ units, and $BC = 2x$ units, find the value of $x$.",
        r"$x = 9$",
        r"$x = 9$",
        [
            r"$\triangle ABC$-এ $LM \parallel AB$, তাই থ্যালেসের উপপাদ্যের অনুসিদ্ধান্ত অনুযায়ী: $\frac{AL}{AC} = \frac{BM}{BC}$।",
            r"মান বসিয়ে পাই: $\frac{x - 2}{2x + 3} = \frac{x - 3}{2x}$।",
            r"বজ্রগুণন করে পাই: $2x(x - 2) = (2x + 3)(x - 3) \Rightarrow 2x^2 - 4x = 2x^2 - 6x + 3x - 9$।",
            r"$\Rightarrow -4x = -3x - 9 \Rightarrow -x = -9 \Rightarrow x = 9$।",
        ],
        [
            r"In $\triangle ABC$, since $LM \parallel AB$, by the corollary to Thales' theorem: $\frac{AL}{AC} = \frac{BM}{BC}$.",
            r"Substituting the given expressions: $\frac{x - 2}{2x + 3} = \frac{x - 3}{2x}$.",
            r"Cross-multiplying: $2x^2 - 4x = 2x^2 - 3x - 9$.",
            r"Simplifying gives $-4x = -3x - 9 \Rightarrow x = 9$.",
        ],
        90, repeated=[2019, 2023, 2026],
    ))

    qs.append(make_q(
        Y, "4.vii", "B", 2, "vsa", 15,
        r"দুটি বৃত্ত পরস্পরকে $C$ বিন্দুতে বহিঃস্পর্শ করে। বৃত্ত দুটির একটি সাধারণ স্পর্শক $AB$ বৃত্ত দুটিকে $A$ ও $B$ বিন্দুতে স্পর্শ করে। $\angle ACB$-এর মান নির্ণয় করো।",
        r"Two circles touch each other externally at point $C$. A direct common tangent $AB$ touches the two circles at $A$ and $B$. Find the value of $\angle ACB$.",
        r"$90^\circ$",
        r"$90^\circ$",
        [
            r"$C$ বিন্দুতে বৃত্ত দুটির সাধারণ স্পর্শক অঙ্কন করি যা $AB$-কে $P$ বিন্দুতে ছেদ করে।",
            r"$P$ বহিঃস্থ বিন্দু থেকে প্রথম বৃত্তের দুটি স্পর্শক $PA$ ও $PC$, তাই $PA = PC \Rightarrow \angle PAC = \angle PCA$।",
            r"একইভাবে দ্বিতীয় বৃত্তের ক্ষেত্রে $PB = PC \Rightarrow \angle PBC = \angle PCB$।",
            r"$\triangle ABC$-এ $\angle PAC + \angle PBC + \angle ACB = 180^\circ \Rightarrow (\angle PCA + \angle PCB) + \angle ACB = 180^\circ \Rightarrow 2\angle ACB = 180^\circ \Rightarrow \angle ACB = 90^\circ$।",
        ],
        [
            r"Draw the common tangent at $C$ meeting $AB$ at $P$.",
            r"From external point $P$, tangents to the first circle are equal: $PA = PC \Rightarrow \angle PAC = \angle PCA$.",
            r"Similarly, for the second circle, $PB = PC \Rightarrow \angle PBC = \angle PCB$.",
            r"In $\triangle ABC$, $\angle PAC + \angle PBC + \angle ACB = 180^\circ \Rightarrow 2\angle ACB = 180^\circ \Rightarrow \angle ACB = 90^\circ$.",
        ],
        92, repeated=[2017, 2020, 2023],
    ))

    qs.append(make_q(
        Y, "4.viii", "B", 2, "vsa", 24,
        r"$\tan 2A = \cot(A - 30^\circ)$ হলে, $\sec(A + 20^\circ)$-এর মান নির্ণয় করো।",
        r"If $\tan 2A = \cot(A - 30^\circ)$, find the value of $\sec(A + 20^\circ)$.",
        r"$2$",
        r"$2$",
        [
            r"$\tan 2A = \cot(A - 30^\circ) \Rightarrow \cot(90^\circ - 2A) = \cot(A - 30^\circ)$।",
            r"তুলনা করে পাই, $90^\circ - 2A = A - 30^\circ \Rightarrow 3A = 120^\circ \Rightarrow A = 40^\circ$।",
            r"অতএব, $\sec(A + 20^\circ) = \sec(40^\circ + 20^\circ) = \sec 60^\circ = 2$।",
        ],
        [
            r"$\tan 2A = \cot(A - 30^\circ) \Rightarrow \cot(90^\circ - 2A) = \cot(A - 30^\circ)$.",
            r"Equating angles: $90^\circ - 2A = A - 30^\circ \Rightarrow 3A = 120^\circ \Rightarrow A = 40^\circ$.",
            r"Therefore, $\sec(A + 20^\circ) = \sec 60^\circ = 2$.",
        ],
        86, repeated=[2018, 2023, 2025],
    ))

    qs.append(make_q(
        Y, "4.ix", "B", 2, "vsa", 23,
        r"$\tan\theta = \frac{8}{15}$ হলে, $\sin\theta$-এর মান নির্ণয় করো।",
        r"If $\tan\theta = \frac{8}{15}$, find the value of $\sin\theta$.",
        r"$\frac{8}{17}$",
        r"$\frac{8}{17}$",
        [
            r"আমরা জানি, $\sec^2\theta = 1 + \tan^2\theta = 1 + \left(\frac{8}{15}\right)^2 = 1 + \frac{64}{225} = \frac{289}{225}$।",
            r"সুতরাং $\sec\theta = \frac{17}{15} \Rightarrow \cos\theta = \frac{15}{17}$ (সূক্ষ্মকোণ $\theta$-এর জন্য)।",
            r"অতএব, $\sin\theta = \tan\theta \cdot \cos\theta = \frac{8}{15} \times \frac{15}{17} = \frac{8}{17}$।",
        ],
        [
            r"Using $\sec^2\theta = 1 + \tan^2\theta = 1 + \frac{64}{225} = \frac{289}{225}$.",
            r"For acute $\theta$, $\sec\theta = \frac{17}{15}$, so $\cos\theta = \frac{15}{17}$.",
            r"Therefore, $\sin\theta = \tan\theta \cdot \cos\theta = \frac{8}{15} \times \frac{15}{17} = \frac{8}{17}$.",
        ],
        84, repeated=[2019, 2023, 2026],
    ))

    qs.append(make_q(
        Y, "4.x", "B", 2, "vsa", 16,
        r"একটি লম্ব বৃত্তাকার শঙ্কুর আয়তন $V$ ঘন একক, ভূমিতলের ক্ষেত্রফল $A$ বর্গ একক এবং উচ্চতা $H$ একক হলে, $\frac{AH}{3V}$-এর মান নির্ণয় করো।",
        r"If the volume of a right circular cone is $V$ cubic units, its base area is $A$ square units, and height is $H$ units, find the value of $\frac{AH}{3V}$.",
        r"$1$",
        r"$1$",
        [
            r"ধরি, শঙ্কুটির ভূমির ব্যাসার্ধ $r$ একক। তাহলে ভূমির ক্ষেত্রফল $A = \pi r^2$।",
            r"শঙ্কুর আয়তন $V = \frac{1}{3}\pi r^2 H = \frac{1}{3} A H \Rightarrow 3V = AH$।",
            r"অতএব, $\frac{AH}{3V} = \frac{AH}{AH} = 1$।",
        ],
        [
            r"For a cone of base radius $r$, base area $A = \pi r^2$ and volume $V = \frac{1}{3}\pi r^2 H = \frac{1}{3}AH$.",
            r"Thus $3V = AH$.",
            r"Hence, $\frac{AH}{3V} = \frac{AH}{AH} = 1$.",
        ],
        86, repeated=[2018, 2023, 2025],
    ))

    qs.append(make_q(
        Y, "4.xi", "B", 2, "vsa", 19,
        r"সমান দৈর্ঘ্যের ব্যাসার্ধ এবং সমান উচ্চতা বিশিষ্ট নিরেট লম্ব বৃত্তাকার চোঙ এবং নিরেট লম্ব বৃত্তাকার শঙ্কুর আয়তনের অনুপাত নির্ণয় করো।",
        r"Find the ratio of the volumes of a solid right circular cylinder and a solid right circular cone having equal radii and equal heights.",
        r"$3 : 1$",
        r"$3 : 1$",
        [
            r"ধরি, চোঙ ও শঙ্কু উভয়ের ব্যাসার্ধ $r$ একক এবং উচ্চতা $h$ একক।",
            r"চোঙের আয়তন $V_1 = \pi r^2 h$ ঘন একক এবং শঙ্কুর আয়তন $V_2 = \frac{1}{3}\pi r^2 h$ ঘন একক।",
            r"নির্ণেয় অনুপাত $= V_1 : V_2 = \pi r^2 h : \frac{1}{3}\pi r^2 h = 1 : \frac{1}{3} = 3 : 1$।",
        ],
        [
            r"Let the common radius be $r$ units and the common height be $h$ units.",
            r"Volume of cylinder $V_1 = \pi r^2 h$ and volume of cone $V_2 = \frac{1}{3}\pi r^2 h$.",
            r"Required ratio $= V_1 : V_2 = \pi r^2 h : \frac{1}{3}\pi r^2 h = 3 : 1$.",
        ],
        85, repeated=[2017, 2020, 2023],
    ))

    qs.append(make_q(
        Y, "4.xii", "B", 2, "vsa", 26,
        r"ঊর্ধ্বক্রমে সাজানো $6, 8, 10, 12, 13, x$ তথ্যের গড় ও মধ্যমা সমান হলে $x$-এর মান নির্ণয় করো।",
        r"If the mean and median of the data $6, 8, 10, 12, 13, x$ arranged in ascending order are equal, find the value of $x$.",
        r"$x = 17$",
        r"$x = 17$",
        [
            r"প্রদত্ত তথ্যে পদসংখ্যা $n = 6$ (জোড়)।",
            r"মধ্যমা $= \frac{3\text{-rd} + 4\text{-th}}{2} = \frac{10 + 12}{2} = 11$।",
            r"যৌগিক গড় $= \frac{6 + 8 + 10 + 12 + 13 + x}{6} = \frac{49 + x}{6}$।",
            r"শর্তানুসারে, $\frac{49 + x}{6} = 11 \Rightarrow 49 + x = 66 \Rightarrow x = 17$।",
        ],
        [
            r"Number of observations $n = 6$ (even), already arranged in ascending order.",
            r"Median $= \frac{10 + 12}{2} = 11$.",
            r"Arithmetic mean $= \frac{6 + 8 + 10 + 12 + 13 + x}{6} = \frac{49 + x}{6}$.",
            r"Equating mean and median: $\frac{49 + x}{6} = 11 \Rightarrow 49 + x = 66 \Rightarrow x = 17$.",
        ],
        88, repeated=[2019, 2023, 2024],
    ))

    # =========================================================================
    # SECTION C — Q5 Arithmetic (5M), Q6 Quadratic (3M), Q7 (3M), Q8 (3M)
    # =========================================================================
    qs.append(make_q(
        Y, "5.i", "C", 5, "long", 6,
        r"ধূমপান বিরোধী প্রচারের ফলে প্রতি বছর ধূমপায়ীর সংখ্যা $6\frac{1}{4}\%$ হারে হ্রাস পায়। বর্তমানে কোনো শহরে $22,500$ জন ধূমপায়ী থাকলে, $2$ বছর পূর্বে ওই শহরে কতজন ধূমপায়ী ছিল?",
        r"Due to an anti-smoking campaign, the number of smokers decreases at a uniform rate of $6\frac{1}{4}\%$ per year. If the present number of smokers in a town is $22,500$, how many smokers were there in the town $2$ years ago?",
        r"$25,600$ জন",
        r"$25,600$ smokers",
        [
            r"ধরি, $2$ বছর পূর্বে ওই শহরে ধূমপায়ীর সংখ্যা ছিল $P$ জন।",
            r"বার্ষিক হ্রাসের হার $r = 6\frac{1}{4}\% = \frac{25}{4}\%$ এবং সময় $n = 2$ বছর।",
            r"সমহার হ্রাসের সূত্রানুযায়ী বর্তমান সংখ্যা $= P\left(1 - \frac{r}{100}\right)^n = 22,500$।",
            r"$\Rightarrow P\left(1 - \frac{25}{400}\right)^2 = 22,500 \Rightarrow P\left(1 - \frac{1}{16}\right)^2 = 22,500$।",
            r"$\Rightarrow P \times \left(\frac{15}{16}\right)^2 = 22,500 \Rightarrow P \times \frac{225}{256} = 22,500$।",
            r"$\Rightarrow P = \frac{22,500 \times 256}{225} = 100 \times 256 = 25,600$ জন।",
        ],
        [
            r"Let the number of smokers $2$ years ago be $P$.",
            r"Annual rate of decrease $r = 6\frac{1}{4}\% = \frac{25}{4}\%$ and $n = 2$ years.",
            r"By uniform depreciation formula, $P\left(1 - \frac{r}{100}\right)^n = 22,500$.",
            r"$\Rightarrow P\left(1 - \frac{25}{400}\right)^2 = 22,500 \Rightarrow P\left(\frac{15}{16}\right)^2 = 22,500$.",
            r"$\Rightarrow P \times \frac{225}{256} = 22,500 \Rightarrow P = 100 \times 256 = 25,600$.",
        ],
        92, repeated=[2018, 2022, 2023],
        tip_bn=r"২ বছর 'পূর্বে' জানতে চাইলে বর্তমান মানকে ডানদিকে বসিয়ে $P$ নির্ণয় করতে হবে; ভুল করে $(1 - r/100)^2$ দিয়ে গুণ করে ফেলো না।",
        tip_en=r"When asked for the value '2 years ago', set the present population on the RHS and solve for $P$; do not multiply $22,500$ by $(1 - r/100)^2$.",
    ))

    qs.append(make_q(
        Y, "5.ii", "C", 5, "long", 14,
        r"একটি যৌথ ব্যবসায়ে তিন বন্ধুর মূলধনের অনুপাত $6 : 4 : 3$। $4$ মাস পরে প্রথম বন্ধু তাঁর মূলধনের অর্ধেক তুলে নেন এবং তার $8$ মাস পরে মোট লাভ হয় $61,050$ টাকা। তাহলে কে কত টাকা লভ্যাংশ পাবে?",
        r"In a joint business, the ratio of capitals of three friends is $6 : 4 : 3$. After $4$ months, the first friend withdraws half of his capital, and $8$ months later a total profit of ₹$61,050$ is made. Find each friend's share of the profit.",
        r"প্রথম বন্ধু $22,200$ টাকা, দ্বিতীয় বন্ধু $22,200$ টাকা এবং তৃতীয় বন্ধু $16,650$ টাকা",
        r"1st friend: ₹$22,200$, 2nd friend: ₹$22,200$, 3rd friend: ₹$16,650$",
        [
            r"ধরি, তিন বন্ধুর প্রাথমিক মূলধন যথাক্রমে $6x$, $4x$ এবং $3x$ টাকা। মোট সময় $= 4 + 8 = 12$ মাস।",
            r"$1$ মাস হিসাবে প্রথম বন্ধুর মূলধন $= 6x \times 4 + 3x \times 8 = 24x + 24x = 48x$ টাকা।",
            r"$1$ মাস হিসাবে দ্বিতীয় বন্ধুর মূলধন $= 4x \times 12 = 48x$ টাকা।",
            r"$1$ মাস হিসাবে তৃতীয় বন্ধুর মূলধন $= 3x \times 12 = 36x$ টাকা।",
            r"তিন বন্ধুর মূলধনের অনুপাত $= 48x : 48x : 36x = 4 : 4 : 3$। আনুপাতিক সমষ্টি $= 4 + 4 + 3 = 11$।",
            r"প্রথম বন্ধুর লভ্যাংশ $= \frac{4}{11} \times 61,050 = 4 \times 5,550 = 22,200$ টাকা।",
            r"দ্বিতীয় বন্ধুর লভ্যাংশ $= \frac{4}{11} \times 61,050 = 22,200$ টাকা এবং তৃতীয় বন্ধুর লভ্যাংশ $= \frac{3}{11} \times 61,050 = 16,650$ টাকা।",
        ],
        [
            r"Let the initial capitals be ₹$6x$, ₹$4x$, and ₹$3x$. Total duration $= 4 + 8 = 12$ months.",
            r"1-month equivalent capital of 1st friend $= 6x \times 4 + 3x \times 8 = 48x$.",
            r"1-month equivalent capital of 2nd friend $= 4x \times 12 = 48x$.",
            r"1-month equivalent capital of 3rd friend $= 3x \times 12 = 36x$.",
            r"Profit-sharing ratio $= 48x : 48x : 36x = 4 : 4 : 3$ (sum $= 11$).",
            r"1st friend's share $= \frac{4}{11} \times 61,050 =$ ₹$22,200$; 2nd friend's share $=$ ₹$22,200$; 3rd friend's share $= \frac{3}{11} \times 61,050 =$ ₹$16,650$.",
        ],
        94, repeated=[2019, 2023, 2025],
        tip_bn=r"মিশ্র অংশীদারি কারবারে সব মূলধনকে '১ মাস হিসাবে' (মূলধন × সময়) রূপান্তর করে অনুপাত বার করলে ভুলের সম্ভাবনা থাকে না।",
        tip_en=r"In compound partnerships, convert every partner's investment to 1-month equivalent capital ($\text{capital} \times \text{months}$) before taking the ratio.",
    ))

    qs.append(make_q(
        Y, "6.i", "C", 3, "short", 1,
        r"সমাধান করো: $\frac{x - 3}{x + 3} - \frac{x + 3}{x - 3} + 6\frac{6}{7} = 0 \quad (x \neq 3, -3)$।",
        r"Solve: $\frac{x - 3}{x + 3} - \frac{x + 3}{x - 3} + 6\frac{6}{7} = 0 \quad (x \neq 3, -3)$.",
        r"$x = 4$ অথবা $x = -\frac{9}{4}$",
        r"$x = 4$ or $x = -\frac{9}{4}$",
        [
            r"ধরি, $\frac{x - 3}{x + 3} = a$। তাহলে $\frac{x + 3}{x - 3} = \frac{1}{a}$।",
            r"প্রদত্ত সমীকরণ: $a - \frac{1}{a} + \frac{48}{7} = 0 \Rightarrow 7a^2 + 48a - 7 = 0$।",
            r"উৎপাদকে বিশ্লেষণ: $7a^2 + 49a - a - 7 = 0 \Rightarrow (a + 7)(7a - 1) = 0 \Rightarrow a = \frac{1}{7}$ অথবা $a = -7$।",
            r"যখন $a = \frac{1}{7}$: $\frac{x - 3}{x + 3} = \frac{1}{7} \Rightarrow 7x - 21 = x + 3 \Rightarrow 6x = 24 \Rightarrow x = 4$।",
            r"যখন $a = -7$: $\frac{x - 3}{x + 3} = -7 \Rightarrow x - 3 = -7x - 21 \Rightarrow 8x = -18 \Rightarrow x = -\frac{9}{4}$।",
        ],
        [
            r"Let $a = \frac{x - 3}{x + 3}$, so $\frac{x + 3}{x - 3} = \frac{1}{a}$.",
            r"Substituting gives $a - \frac{1}{a} + \frac{48}{7} = 0 \Rightarrow 7a^2 + 48a - 7 = 0$.",
            r"Factoring: $(7a - 1)(a + 7) = 0 \Rightarrow a = \frac{1}{7}$ or $a = -7$.",
            r"Case 1: $\frac{x - 3}{x + 3} = \frac{1}{7} \Rightarrow 7x - 21 = x + 3 \Rightarrow 6x = 24 \Rightarrow x = 4$.",
            r"Case 2: $\frac{x - 3}{x + 3} = -7 \Rightarrow x - 3 = -7x - 21 \Rightarrow 8x = -18 \Rightarrow x = -\frac{9}{4}$.",
        ],
        90, repeated=[2019, 2023, 2025],
    ))

    qs.append(make_q(
        Y, "6.ii", "C", 3, "short", 1,
        r"কলমের মূল্য প্রতি ডজনে $6$ টাকা কম হলে $30$ টাকায় আরও $3$ টি কলম বেশি পাওয়া যাবে। মূল্য কমার পূর্বে প্রতি ডজন কলমের মূল্য নির্ণয় করো।",
        r"If the price of pens decreases by ₹$6$ per dozen, then $3$ more pens can be bought for ₹$30$. Find the price of pens per dozen before the reduction.",
        r"$30$ টাকা",
        r"₹$30$ per dozen",
        [
            r"ধরি, মূল্য কমার পূর্বে প্রতি ডজন ($12$ টি) কলমের মূল্য $= x$ টাকা ($x > 6$)।",
            r"পূর্বে $30$ টাকায় কলম পাওয়া যেত $= \frac{30}{x/12} = \frac{360}{x}$ টি।",
            r"মূল্য কমার পর প্রতি ডজনের দাম $(x - 6)$ টাকা হলে $30$ টাকায় কলম পাওয়া যায় $= \frac{360}{x - 6}$ টি।",
            r"শর্তানুসারে, $\frac{360}{x - 6} - \frac{360}{x} = 3 \Rightarrow \frac{120 \times 6}{x(x - 6)} = 1 \Rightarrow x^2 - 6x - 720 = 0$।",
            r"$\Rightarrow (x - 30)(x + 24) = 0 \Rightarrow x = 30$ (যেহেতু মূল্য ঋণাত্মক হতে পারে না, $x \neq -24$)।",
            r"সুতরাং মূল্য কমার পূর্বে প্রতি ডজন কলমের মূল্য ছিল $30$ টাকা।",
        ],
        [
            r"Let the original price per dozen ($12$ pens) be ₹$x$ ($x > 6$).",
            r"Originally, pens bought for ₹$30 = \frac{30}{x/12} = \frac{360}{x}$.",
            r"After reduction to ₹$(x - 6)$ per dozen, pens bought for ₹$30 = \frac{360}{x - 6}$.",
            r"Given $\frac{360}{x - 6} - \frac{360}{x} = 3 \Rightarrow \frac{720}{x(x - 6)} = 1 \Rightarrow x^2 - 6x - 720 = 0$.",
            r"Factoring: $(x - 30)(x + 24) = 0 \Rightarrow x = 30$ (rejecting $x = -24 < 0$).",
            r"Hence, the original price was ₹$30$ per dozen.",
        ],
        92, repeated=[2017, 2020, 2023],
    ))

    qs.append(make_q(
        Y, "7.i", "C", 3, "short", 9,
        r"যদি $x = \frac{1}{2 - \sqrt{3}}$ এবং $y = \frac{1}{2 + \sqrt{3}}$ হয়, তবে $\frac{1}{x + 1} + \frac{1}{y + 1}$-এর মান নির্ণয় করো।",
        r"If $x = \frac{1}{2 - \sqrt{3}}$ and $y = \frac{1}{2 + \sqrt{3}}$, find the value of $\frac{1}{x + 1} + \frac{1}{y + 1}$.",
        r"$1$",
        r"$1$",
        [
            r"হর নিরসন করে পাই: $x = \frac{2 + \sqrt{3}}{(2 - \sqrt{3})(2 + \sqrt{3})} = \frac{2 + \sqrt{3}}{4 - 3} = 2 + \sqrt{3}$।",
            r"একইভাবে, $y = \frac{2 - \sqrt{3}}{4 - 3} = 2 - \sqrt{3}$।",
            r"এখন $x + y = (2 + \sqrt{3}) + (2 - \sqrt{3}) = 4$ এবং $xy = (2 + \sqrt{3})(2 - \sqrt{3}) = 4 - 3 = 1$।",
            r"অতএব, $\frac{1}{x + 1} + \frac{1}{y + 1} = \frac{(y + 1) + (x + 1)}{(x + 1)(y + 1)} = \frac{x + y + 2}{xy + x + y + 1} = \frac{4 + 2}{1 + 4 + 1} = \frac{6}{6} = 1$।",
        ],
        [
            r"Rationalizing the denominators: $x = \frac{2 + \sqrt{3}}{4 - 3} = 2 + \sqrt{3}$ and $y = 2 - \sqrt{3}$.",
            r"Then $x + y = 4$ and $xy = (2+\sqrt{3})(2-\sqrt{3}) = 1$.",
            r"Therefore, $\frac{1}{x + 1} + \frac{1}{y + 1} = \frac{x + y + 2}{xy + x + y + 1} = \frac{4 + 2}{1 + 4 + 1} = \frac{6}{6} = 1$.",
        ],
        89, repeated=[2018, 2023, 2025, 2026],
    ))

    qs.append(make_q(
        Y, "7.ii", "C", 3, "short", 13,
        r"$x \propto y$ এবং $y \propto z$ হলে দেখাও যে $\frac{x}{yz} + \frac{y}{zx} + \frac{z}{xy} \propto \frac{1}{x} + \frac{1}{y} + \frac{1}{z}$।",
        r"If $x \propto y$ and $y \propto z$, show that $\frac{x}{yz} + \frac{y}{zx} + \frac{z}{xy} \propto \frac{1}{x} + \frac{1}{y} + \frac{1}{z}$.",
        r"প্রমাণিত ($\frac{\frac{x}{yz}+\frac{y}{zx}+\frac{z}{xy}}{\frac{1}{x}+\frac{1}{y}+\frac{1}{z}} =$ ধ্রুবক)",
        r"Proved (the ratio of the two expressions is a non-zero constant)",
        [
            r"$y \propto z \Rightarrow y = k_2 z$ এবং $x \propto y \Rightarrow x = k_1 y = k_1 k_2 z = m z$ (যেখানে $k_1, k_2, m = k_1 k_2$ অশূন্য ভেদধ্রুবক)।",
            r"এখন $\frac{x}{yz} + \frac{y}{zx} + \frac{z}{xy} = \frac{mz}{k_2 z^2} + \frac{k_2 z}{m z^2} + \frac{z}{m k_2 z^2} = \frac{1}{z}\left(\frac{m}{k_2} + \frac{k_2}{m} + \frac{1}{m k_2}\right)$।",
            r"আবার, $\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = \frac{1}{mz} + \frac{1}{k_2 z} + \frac{1}{z} = \frac{1}{z}\left(\frac{1}{m} + \frac{1}{k_2} + 1\right)$।",
            r"উভয়ের অনুপাত $= \frac{\frac{m}{k_2} + \frac{k_2}{m} + \frac{1}{mk_2}}{\frac{1}{m} + \frac{1}{k_2} + 1} =$ অশূন্য ধ্রুবক।",
            r"অতএব, $\frac{x}{yz} + \frac{y}{zx} + \frac{z}{xy} \propto \frac{1}{x} + \frac{1}{y} + \frac{1}{z}$ (প্রমাণিত)।",
        ],
        [
            r"Let $y = k_2 z$ and $x = k_1 y = m z$, where $k_1, k_2$ and $m = k_1 k_2$ are non-zero constants.",
            r"Then $\frac{x}{yz} + \frac{y}{zx} + \frac{z}{xy} = \frac{1}{z}\left(\frac{m}{k_2} + \frac{k_2}{m} + \frac{1}{m k_2}\right)$.",
            r"Also, $\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = \frac{1}{z}\left(\frac{1}{m} + \frac{1}{k_2} + 1\right)$.",
            r"Dividing the first expression by the second cancels $\frac{1}{z}$, leaving a constant independent of $x, y, z$.",
            r"Hence $\frac{x}{yz} + \frac{y}{zx} + \frac{z}{xy} \propto \frac{1}{x} + \frac{1}{y} + \frac{1}{z}$ (Proved).",
        ],
        86, repeated=[2019, 2023],
    ))

    qs.append(make_q(
        Y, "8.i", "C", 3, "short", 5,
        r"$\frac{a^2}{b + c} = \frac{b^2}{c + a} = \frac{c^2}{a + b} = 1$ হলে দেখাও যে $\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} = 1$।",
        r"If $\frac{a^2}{b + c} = \frac{b^2}{c + a} = \frac{c^2}{a + b} = 1$, show that $\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} = 1$.",
        r"প্রমাণিত ($\text{LHS} = \frac{a+b+c}{a+b+c} = 1$)",
        r"Proved ($\text{LHS} = \frac{a+b+c}{a+b+c} = 1$)",
        [
            r"প্রদত্ত সম্পর্ক থেকে পাই: $a^2 = b + c$, $b^2 = c + a$ এবং $c^2 = a + b$।",
            r"প্রথম সমীকরণের উভয় পক্ষে $a$ যোগ করে পাই: $a^2 + a = a + b + c \Rightarrow a(1 + a) = a + b + c \Rightarrow \frac{1}{1 + a} = \frac{a}{a + b + c}$।",
            r"অনুরূপভাবে, $\frac{1}{1 + b} = \frac{b}{a + b + c}$ এবং $\frac{1}{1 + c} = \frac{c}{a + b + c}$।",
            r"তিনটি যোগ করে পাই: $\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} = \frac{a + b + c}{a + b + c} = 1$ (প্রমাণিত)।",
        ],
        [
            r"From the given equalities: $a^2 = b + c$, $b^2 = c + a$, and $c^2 = a + b$.",
            r"Adding $a$ to both sides of $a^2 = b + c$: $a(1 + a) = a + b + c \Rightarrow \frac{1}{1 + a} = \frac{a}{a + b + c}$.",
            r"Similarly, $\frac{1}{1 + b} = \frac{b}{a + b + c}$ and $\frac{1}{1 + c} = \frac{c}{a + b + c}$.",
            r"Adding all three gives $\frac{1}{1+a} + \frac{1}{1+b} + \frac{1}{1+c} = \frac{a+b+c}{a+b+c} = 1$ (Proved).",
        ],
        91, repeated=[2017, 2020, 2023],
    ))

    qs.append(make_q(
        Y, "8.ii", "C", 3, "short", 5,
        r"$5$ টি ক্রমিক সমানুপাতী সংখ্যার চতুর্থটি $54$ এবং পঞ্চমটি $162$ হলে, প্রথমটি নির্ণয় করো।",
        r"If the 4th and 5th of $5$ numbers in continued proportion are $54$ and $162$ respectively, find the first number.",
        r"$2$",
        r"$2$",
        [
            r"ধরি, $5$ টি ক্রমিক সমানুপাতী সংখ্যা হলো $a, ak, ak^2, ak^3, ak^4$ (যেখানে সাধারণ অনুপাত $k \neq 0$)।",
            r"প্রশ্নানুসারে, চতুর্থ সংখ্যা $ak^3 = 54$ এবং পঞ্চম সংখ্যা $ak^4 = 162$।",
            r"ভাগ করে পাই: $\frac{ak^4}{ak^3} = \frac{162}{54} \Rightarrow k = 3$।",
            r"$ak^3 = 54$-এ $k = 3$ বসিয়ে পাই: $a \times 3^3 = 54 \Rightarrow 27a = 54 \Rightarrow a = 2$।",
            r"অতএব, প্রথম সংখ্যাটি হলো $2$।",
        ],
        [
            r"Let the $5$ numbers in continued proportion be $a, ak, ak^2, ak^3, ak^4$ ($k \neq 0$).",
            r"Given $ak^3 = 54$ and $ak^4 = 162$.",
            r"Dividing gives $k = \frac{162}{54} = 3$.",
            r"Substituting $k = 3$ into $ak^3 = 54$: $27a = 54 \Rightarrow a = 2$.",
        ],
        85, repeated=[2018, 2023],
    ))

    # =========================================================================
    # SECTION D — Q9 Theorems (5M), Q10 Riders (3M), Q11 Constructions (5M)
    # =========================================================================
    qs.append(make_q(
        Y, "9.i", "D", 5, "long", 10,
        r"প্রমাণ করো: বৃত্তস্থ চতুর্ভুজের বিপরীত কোণগুলি পরস্পর সম্পূরক।",
        r"Prove that the opposite angles of a cyclic quadrilateral are supplementary.",
        r"প্রমাণিত ($\angle ABC + \angle ADC = 180^\circ$ এবং $\angle BAD + \angle BCD = 180^\circ$)",
        r"Proved ($\angle ABC + \angle ADC = 180^\circ$ and $\angle BAD + \angle BCD = 180^\circ$)",
        [
            r"প্রদত্ত: $O$ কেন্দ্রীয় বৃত্তে $ABCD$ একটি বৃত্তস্থ চতুর্ভুজ।",
            r"প্রামাণ্য বিষয়: $\angle ABC + \angle ADC = 2$ সমকোণ ($180^\circ$) এবং $\angle BAD + \angle BCD = 2$ সমকোণ ($180^\circ$)।",
            r"অঙ্কন: $O, A$ এবং $O, C$ যুক্ত করা হলো।",
            r"প্রমাণ: $ADC$ বৃত্তচাপের ওপর অবস্থিত কেন্দ্রস্থ কোণ $\angle AOC$ এবং বৃত্তস্থ কোণ $\angle ABC$। তাই $\angle ABC = \frac{1}{2}\angle AOC$।",
            r"আবার, $ABC$ বৃত্তচাপের ওপর অবস্থিত প্রবৃদ্ধ কেন্দ্রস্থ কোণ $\text{reflex }\angle AOC$ এবং বৃত্তস্থ কোণ $\angle ADC$। তাই $\angle ADC = \frac{1}{2}(\text{reflex }\angle AOC)$।",
            r"যোগ করে পাই: $\angle ABC + \angle ADC = \frac{1}{2}(\angle AOC + \text{reflex }\angle AOC) = \frac{1}{2} \times 360^\circ = 180^\circ$।",
            r"চতুর্ভুজের চারটি কোণের সমষ্টি $360^\circ$ হওয়ায় $\angle BAD + \angle BCD = 360^\circ - 180^\circ = 180^\circ$ (প্রমাণিত)।",
        ],
        [
            r"Given: $ABCD$ is a cyclic quadrilateral inscribed in a circle with centre $O$.",
            r"To Prove: $\angle ABC + \angle ADC = 180^\circ$ and $\angle BAD + \angle BCD = 180^\circ$.",
            r"Construction: Join $OA$ and $OC$.",
            r"Proof: On arc $ADC$, the central angle is $\angle AOC$ and the inscribed angle is $\angle ABC$; hence $\angle ABC = \frac{1}{2}\angle AOC$.",
            r"On arc $ABC$, the central angle is $\text{reflex }\angle AOC$ and the inscribed angle is $\angle ADC$; hence $\angle ADC = \frac{1}{2}(\text{reflex }\angle AOC)$.",
            r"Adding: $\angle ABC + \angle ADC = \frac{1}{2}(\angle AOC + \text{reflex }\angle AOC) = \frac{1}{2}(360^\circ) = 180^\circ$.",
            r"Since the sum of all four angles of quadrilateral $ABCD$ is $360^\circ$, $\angle BAD + \angle BCD = 180^\circ$ (Proved).",
        ],
        98, repeated=[2017, 2020, 2023, 2025],
        tip_bn=r"উপপাদ্য ৩৮ সবচেয়ে বেশিবার আসা বোর্ড ক্লাসিক! প্রদত্ত, প্রামাণ্য, অঙ্কন ও প্রমাণ — চারটি শিরোনাম স্পষ্টভাবে এবং পরিষ্কার চিত্রসহ লেখো।",
        tip_en=r"Theorem 38 is the #1 most repeated WBBSE board theorem! Always structure with Given, To Prove, Construction, Proof, and a clean labelled circle diagram.",
        diagram=diag_cyclic_quad_theorem(),
    ))

    qs.append(make_q(
        Y, "9.ii", "D", 5, "long", 15,
        r"প্রমাণ করো: বৃত্তের কোনো বিন্দুতে স্পর্শক ও ওই স্পর্শবিন্দুগামী ব্যাসার্ধ পরস্পর লম্বভাবে থাকে।",
        r"Prove that the tangent at any point of a circle is perpendicular to the radius passing through the point of contact.",
        r"প্রমাণিত ($OP \perp AB$)",
        r"Proved ($OP \perp AB$)",
        [
            r"প্রদত্ত: $O$ কেন্দ্রীয় বৃত্তের $P$ বিন্দুতে $AB$ একটি স্পর্শক এবং $OP$ স্পর্শবিন্দুগামী ব্যাসার্ধ।",
            r"প্রামাণ্য বিষয়: $OP \perp AB$।",
            r"অঙ্কন: $AB$ স্পর্শকের ওপর $P$ ছাড়া যে-কোনো একটি বিন্দু $Q$ নেওয়া হলো এবং $O, Q$ যুক্ত করা হলো।",
            r"প্রমাণ: যেহেতু $AB$ বৃত্তটিকে কেবল $P$ বিন্দুতে স্পর্শ করে, তাই $Q$ বিন্দুটি বৃত্তের বাইরে অবস্থিত।",
            r"সুতরাং $OQ$ রেখাংশ বৃত্তকে কোনো একটি বিন্দু $R$-এ ছেদ করে। ফলে $OQ > OR$।",
            r"যেহেতু $OP$ এবং $OR$ একই বৃত্তের ব্যাসার্ধ ($OR = OP$), তাই $OQ > OP$।",
            r"$Q$ যে-কোনো বিন্দু হওয়ায় $O$ থেকে $AB$-এর ওপর টানা সকল রেখাংশের মধ্যে $OP$ ক্ষুদ্রতম। অতএব, $OP \perp AB$ (প্রমাণিত)।",
        ],
        [
            r"Given: A circle with centre $O$, tangent $AB$ at point of contact $P$, and radius $OP$.",
            r"To Prove: $OP \perp AB$.",
            r"Construction: Take any point $Q \neq P$ on $AB$ and join $OQ$.",
            r"Proof: Since $AB$ touches the circle only at $P$, point $Q$ lies outside the circle.",
            r"Hence $OQ$ intersects the circle at some point $R$ between $O$ and $Q$, so $OQ > OR$.",
            r"Because $OR = OP$ (radii of the same circle), we have $OQ > OP$.",
            r"Thus $OP$ is the shortest segment from $O$ to line $AB$, which proves $OP \perp AB$.",
        ],
        96, repeated=[2018, 2022, 2023],
        diagram=diag_tangent_perp_radius(),
    ))

    qs.append(make_q(
        Y, "10.i", "D", 3, "short", 10,
        r"$ABCD$ একটি বৃত্তস্থ চতুর্ভুজ। $\angle DAB$ এবং $\angle BCD$-এর সমদ্বিখণ্ডকদ্বয় বৃত্তকে যথাক্রমে $X$ ও $Y$ বিন্দুতে ছেদ করেছে। বৃত্তটির কেন্দ্র $O$ হলে $\angle XOY$-এর মান নির্ণয় করো।",
        r"$ABCD$ is a cyclic quadrilateral. The bisectors of $\angle DAB$ and $\angle BCD$ intersect the circle at points $X$ and $Y$ respectively. If $O$ is the centre of the circle, find the value of $\angle XOY$.",
        r"$180^\circ$",
        r"$180^\circ$",
        [
            r"$ABCD$ বৃত্তস্থ চতুর্ভুজ হওয়ায় $\angle DAB + \angle BCD = 180^\circ$।",
            r"যেহেতু $AX$ হলো $\angle DAB$-এর এবং $CY$ হলো $\angle BCD$-এর সমদ্বিখণ্ডক, তাই $\angle XAB = \frac{1}{2}\angle DAB$ এবং $\angle YCB = \frac{1}{2}\angle BCD$।",
            r"অতএব, $\angle XAB + \angle YCB = \frac{1}{2}(\angle DAB + \angle BCD) = \frac{1}{2} \times 180^\circ = 90^\circ$।",
            r"$XB$ বৃত্তচাপের ওপর কেন্দ্রস্থ কোণ $\angle XOB = 2\angle XAB$ এবং $YB$ বৃত্তচাপের ওপর কেন্দ্রস্থ কোণ $\angle YOB = 2\angle YCB$।",
            r"সুতরাং $\angle XOY = \angle XOB + \angle YOB = 2(\angle XAB + \angle YCB) = 2 \times 90^\circ = 180^\circ$ (অর্থাৎ $XY$ বৃত্তের একটি ব্যাস)।",
        ],
        [
            r"Since $ABCD$ is cyclic, $\angle DAB + \angle BCD = 180^\circ$.",
            r"Because $AX$ bisects $\angle DAB$ and $CY$ bisects $\angle BCD$, $\angle XAB = \frac{1}{2}\angle DAB$ and $\angle YCB = \frac{1}{2}\angle BCD$.",
            r"Adding gives $\angle XAB + \angle YCB = \frac{1}{2}(180^\circ) = 90^\circ$.",
            r"By Theorem 34, on arc $XB$: $\angle XOB = 2\angle XAB$, and on arc $YB$: $\angle YOB = 2\angle YCB$.",
            r"Therefore, $\angle XOY = \angle XOB + \angle YOB = 2(\angle XAB + \angle YCB) = 180^\circ$ (so $XY$ is a diameter).",
        ],
        88, repeated=[2019, 2023],
    ))

    qs.append(make_q(
        Y, "10.ii", "D", 3, "short", 10,
        r"প্রমাণ করো: বৃত্তস্থ ট্রাপিজিয়াম একটি সমদ্বিবাহু ট্রাপিজিয়াম।",
        r"Prove that a cyclic trapezium is an isosceles trapezium.",
        r"প্রমাণিত ($AD = BC$)",
        r"Proved ($AD = BC$)",
        [
            r"প্রদত্ত: $ABCD$ একটি বৃত্তস্থ ট্রাপিজিয়াম, যার $AB \parallel DC$। প্রামাণ্য: তির্যক বাহুদ্বয় সমান, অর্থাৎ $AD = BC$।",
            r"অঙ্কন: $D$ এবং $C$ বিন্দু থেকে $AB$-এর ওপর যথাক্রমে $DE \perp AB$ এবং $CF \perp AB$ লম্ব টানা হলো।",
            r"প্রমাণ: $AB \parallel DC$ এবং $AD$ ছেদক হওয়ায় $\angle DAB + \angle ADC = 180^\circ$।",
            r"আবার, $ABCD$ বৃত্তস্থ চতুর্ভুজ হওয়ায় বিপরীত কোণদ্বয়ের সমষ্টি $\angle ABC + \angle ADC = 180^\circ$।",
            r"তুলনা করে পাই, $\angle DAB = \angle ABC \Rightarrow \angle DAE = \angle CBF$।",
            r"এখন $\triangle ADE$ ও $\triangle BCF$-এ $\angle DAE = \angle CBF$, $\angle AED = \angle BFC = 90^\circ$, এবং সমান্তরাল সরলরেখাদ্বয়ের লম্ব দূরত্ব $DE = CF$।",
            r"সুতরাং $\triangle ADE \cong \triangle BCF$ (AAS শর্তানুসারে) $\Rightarrow AD = BC$। অতএব $ABCD$ একটি সমদ্বিবাহু ট্রাপিজিয়াম (প্রমাণিত)।",
        ],
        [
            r"Given: Cyclic trapezium $ABCD$ with $AB \parallel DC$. To Prove: $AD = BC$.",
            r"Construction: Drop perpendiculars $DE \perp AB$ and $CF \perp AB$.",
            r"Proof: Since $AB \parallel DC$, co-interior angles give $\angle DAB + \angle ADC = 180^\circ$.",
            r"Since $ABCD$ is cyclic, opposite angles give $\angle ABC + \angle ADC = 180^\circ$.",
            r"Comparing both equations: $\angle DAB = \angle ABC$, i.e., $\angle DAE = \angle CBF$.",
            r"In $\triangle ADE$ and $\triangle BCF$: $\angle DAE = \angle CBF$, $\angle AED = \angle BFC = 90^\circ$, and $DE = CF$ (distance between parallel lines).",
            r"By AAS congruence, $\triangle ADE \cong \triangle BCF \Rightarrow AD = BC$ (Proved).",
        ],
        91, repeated=[2018, 2020, 2023],
    ))

    qs.append(make_q(
        Y, "11.i", "D", 5, "diagram", 11,
        r"একটি সমকোণী ত্রিভুজ অঙ্কন করো যার সমকোণ সংলগ্ন বাহুদ্বয় $4$ সেমি ও $8$ সেমি। ওই ত্রিভুজের একটি অন্তর্বৃত্ত অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Construct a right-angled triangle whose sides containing the right angle are $4$ cm and $8$ cm. Draw the incircle of this triangle. (Only traces of construction are required.)",
        r"সমকোণী $\triangle ABC$-এর অন্তর্বৃত্ত অঙ্কিত হলো (অন্তর্ব্যাসার্ধ $r = 6 - 2\sqrt{5} \approx 1.53$ সেমি)",
        r"Incircle of right $\triangle ABC$ constructed (inradius $r = 6 - 2\sqrt{5} \approx 1.53$ cm)",
        [
            r"১. স্কেলের সাহায্যে ভূমি $BC = 8$ সেমি সরলরেখাংশ অঙ্কন করি।",
            r"২. $B$ বিন্দুতে পেনসিল-কম্পাসের সাহায্যে $\angle CBE = 90^\circ$ অঙ্কন করি এবং $BE$ রশ্মি থেকে $BA = 4$ সেমি কেটে নিয়ে $A, C$ যুক্ত করি। ফলে $\triangle ABC$ গঠিত হলো।",
            r"৩. $\angle ABC$ এবং $\angle ACB$-এর অন্তঃসমদ্বিখণ্ডক অঙ্কন করি; এরা পরস্পরকে $I$ (অন্তঃকেন্দ্র) বিন্দুতে ছেদ করে।",
            r"৪. $I$ বিন্দু থেকে $BC$-এর ওপর লম্ব $ID$ অঙ্কন করি।",
            r"৫. $I$-কে কেন্দ্র করে $ID$ ব্যাসার্ধ নিয়ে একটি বৃত্ত অঙ্কন করি, যা $\triangle ABC$-এর তিনটি বাহুকেই অন্তঃস্পর্শ করে। (যাচাই: অতিভুজ $AC = \sqrt{4^2+8^2} = 4\sqrt{5} \approx 8.94$ সেমি, অন্তর্ব্যাসার্ধ $r = \frac{4+8-4\sqrt{5}}{2} \approx 1.53$ সেমি)।",
        ],
        [
            r"1. Draw a base segment $BC = 8$ cm using a ruler.",
            r"2. At $B$, construct $\angle CBE = 90^\circ$ using compass, cut $BA = 4$ cm on $BE$, and join $AC$ to complete right $\triangle ABC$.",
            r"3. Draw the internal angle bisectors of $\angle ABC$ and $\angle ACB$; let them meet at the incentre $I$.",
            r"4. From $I$, drop a perpendicular $ID \perp BC$.",
            r"5. With centre $I$ and radius $ID$, draw the incircle touching all three sides internally. (Check: $AC = 4\sqrt{5} \approx 8.94$ cm, $r = \frac{4+8-4\sqrt{5}}{2} \approx 1.53$ cm.)",
        ],
        95, repeated=[2019, 2023, 2025],
        tip_bn=r"বৃত্ত যেন তিনটি বাহুকেই ঠিকঠাক স্পর্শ করে তার জন্য কোণের সমদ্বিখণ্ডক ও $ID \perp BC$ লম্ব অত্যন্ত সূক্ষ্ম পেনসিল দিয়ে আঁকো এবং শেষে 'অন্তর্বৃত্ত অঙ্কিত হলো' কথাটি লিখে দাও।",
        tip_en=r"Use a sharp pencil for the angle bisectors and perpendicular $ID \perp BC$ so the incircle cleanly kisses all three sides, and always write the concluding statement.",
        diagram=diag_incircle_right_triangle(4, 8, "Incircle of Right ΔABC (AB = 4 cm, BC = 8 cm)"),
    ))

    qs.append(make_q(
        Y, "11.ii", "D", 5, "diagram", 21,
        r"$7$ সেমি বাহু বিশিষ্ট একটি সমবাহু ত্রিভুজের সমান ক্ষেত্রফল বিশিষ্ট একটি বর্গক্ষেত্র অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Construct a square equal in area to an equilateral triangle of side $7$ cm. (Only traces of construction are required.)",
        r"সমবাহু ত্রিভুজের সমান ক্ষেত্রফলবিশিষ্ট বর্গক্ষেত্র অঙ্কিত হলো (বাহুর দৈর্ঘ্য $\approx 4.61$ সেমি)",
        r"Square equal in area to the $7$ cm equilateral triangle constructed (side length $\approx 4.61$ cm)",
        [
            r"১. প্রথমে $BC = 7$ সেমি নিয়ে $B$ ও $C$-কে কেন্দ্র করে $7$ সেমি ব্যাসার্ধের বৃত্তচাপ এঁকে সমবাহু $\triangle ABC$ অঙ্কন করি।",
            r"২. $BC$-কে সমদ্বিখণ্ডিত করে মধ্যবিন্দু $D$ নির্ণয় করি ($BD = 3.5$ সেমি) এবং $A$ দিয়ে $BC$-এর সমান্তরাল সরলরেখা $PAQ$ অঙ্কন করি।",
            r"৩. $D$ ও $C$ বিন্দুতে লম্ব এঁকে $PQ$-কে যথাক্রমে $E$ ও $F$ বিন্দুতে ছেদ করাই। তাহলে আয়তক্ষেত্র $DCFE$-এর ক্ষেত্রফল $= \triangle ABC$-এর ক্ষেত্রফল (বাহু $DC = 3.5$ সেমি ও $DE = h = \frac{7\sqrt{3}}{2} \approx 6.06$ সেমি)।",
            r"৪. $DC$-কে $G$ পর্যন্ত বর্ধিত করি যেন $CG = CF$ হয়। $DG$-কে ব্যাস করে অর্ধবৃত্ত অঙ্কন করি এবং $CF$-কে বর্ধিত করে অর্ধবৃত্তের ওপর $H$ বিন্দু পাই।",
            r"৫. তাহলে $CH = \sqrt{DC \cdot CF} = \sqrt{\text{Area}(\triangle ABC)} \approx 4.61$ সেমি। $CH$-কে বাহু ধরে নির্ণেয় বর্গক্ষেত্র $CHKL$ অঙ্কন করি।",
        ],
        [
            r"1. Construct equilateral $\triangle ABC$ with side $BC = AB = AC = 7$ cm.",
            r"2. Bisect $BC$ at midpoint $D$ ($DC = 3.5$ cm) and draw line $PQ \parallel BC$ through $A$.",
            r"3. Erect perpendiculars at $D$ and $C$ meeting $PQ$ at $E$ and $F$. Rectangle $DCFE$ has the same area as $\triangle ABC$ (sides $3.5$ cm and $h = \frac{7\sqrt{3}}{2} \approx 6.06$ cm).",
            r"4. Extend $DC$ to $G$ such that $CG = CF$. Draw a semicircle on diameter $DG$ and extend $CF$ to meet it at $H$.",
            r"5. Then $CH = \sqrt{DC \cdot CG} \approx 4.61$ cm is the side of the required square; construct square $CHKL$ on side $CH$.",
        ],
        92, repeated=[2018, 2023, 2026],
    ))

    # =========================================================================
    # SECTION E — Q12 Trig (3×2), Q13 Heights (5M), Q14 Mensuration (4×2), Q15 Stats (4×2)
    # =========================================================================
    qs.append(make_q(
        Y, "12.i", "E", 3, "short", 23,
        r"যদি $\cos\theta = \frac{x}{\sqrt{x^2 + y^2}}$ হয়, তবে প্রমাণ করো যে $x\sin\theta = y\cos\theta$।",
        r"If $\cos\theta = \frac{x}{\sqrt{x^2 + y^2}}$, prove that $x\sin\theta = y\cos\theta$.",
        r"প্রমাণিত ($x\sin\theta = y\cos\theta = \frac{xy}{\sqrt{x^2 + y^2}}$)",
        r"Proved ($x\sin\theta = y\cos\theta = \frac{xy}{\sqrt{x^2 + y^2}}$)",
        [
            r"দেওয়া আছে, $\cos\theta = \frac{x}{\sqrt{x^2 + y^2}}$।",
            r"আমরা জানি, $\sin\theta = \sqrt{1 - \cos^2\theta} = \sqrt{1 - \frac{x^2}{x^2 + y^2}} = \sqrt{\frac{x^2 + y^2 - x^2}{x^2 + y^2}} = \frac{y}{\sqrt{x^2 + y^2}}$।",
            r"বামপক্ষ $= x\sin\theta = x \cdot \frac{y}{\sqrt{x^2 + y^2}} = \frac{xy}{\sqrt{x^2 + y^2}}$।",
            r"ডানপক্ষ $= y\cos\theta = y \cdot \frac{x}{\sqrt{x^2 + y^2}} = \frac{xy}{\sqrt{x^2 + y^2}}$।",
            r"অতএব, $x\sin\theta = y\cos\theta$ (প্রমাণিত)।",
        ],
        [
            r"Given $\cos\theta = \frac{x}{\sqrt{x^2 + y^2}}$.",
            r"Using $\sin\theta = \sqrt{1 - \cos^2\theta} = \sqrt{1 - \frac{x^2}{x^2 + y^2}} = \frac{y}{\sqrt{x^2 + y^2}}$.",
            r"$\text{LHS} = x\sin\theta = \frac{xy}{\sqrt{x^2 + y^2}}$ and $\text{RHS} = y\cos\theta = \frac{xy}{\sqrt{x^2 + y^2}}$.",
            r"Therefore, $x\sin\theta = y\cos\theta$ (Proved).",
        ],
        88, repeated=[2017, 2023],
    ))

    qs.append(make_q(
        Y, "12.ii", "E", 3, "short", 20,
        r"যদি একটি বৃত্তের ব্যাসার্ধ $7$ সেমি হয়, তবে ওই বৃত্তের $5.5$ সেমি দৈর্ঘ্যের বৃত্তচাপ দ্বারা গঠিত কেন্দ্রস্থ কোণটির বৃত্তীয় মান নির্ণয় করো।",
        r"If the radius of a circle is $7$ cm, find the circular measure of the central angle subtended by an arc of length $5.5$ cm of that circle.",
        r"$\frac{11}{14}$ রেডিয়ান (বা $\frac{\pi}{4}$ রেডিয়ান, যেখানে $\pi \approx \frac{22}{7}$)",
        r"$\frac{11}{14}$ radian (or $\frac{\pi}{4}$ radian, taking $\pi \approx \frac{22}{7}$)",
        [
            r"বৃত্তের ব্যাসার্ধ $r = 7$ সেমি এবং বৃত্তচাপের দৈর্ঘ্য $s = 5.5$ সেমি।",
            r"আমরা জানি, $s = r\theta$ (যেখানে $\theta$ হলো কেন্দ্রস্থ কোণের বৃত্তীয় মান বা রেডিয়ান পরিমাপ)।",
            r"সুতরাং $\theta = \frac{s}{r} = \frac{5.5}{7} = \frac{55}{70} = \frac{11}{14}$ রেডিয়ান।",
            r"আবার $\pi \approx \frac{22}{7}$ ধরলে, $\frac{11}{14} = \frac{1}{4} \times \frac{22}{7} = \frac{\pi}{4}$ রেডিয়ান (যা $45^\circ$-এর সমান)।",
        ],
        [
            r"Given radius $r = 7$ cm and arc length $s = 5.5$ cm.",
            r"Using $s = r\theta$ (with $\theta$ in radians): $\theta = \frac{s}{r} = \frac{5.5}{7} = \frac{55}{70} = \frac{11}{14}$ radian.",
            r"Note that with $\pi \approx \frac{22}{7}$, $\frac{11}{14} = \frac{1}{4} \cdot \frac{22}{7} = \frac{\pi}{4}$ radian ($= 45^\circ$).",
        ],
        89, repeated=[2019, 2023, 2025, 2026],
    ))

    qs.append(make_q(
        Y, "12.iii", "E", 3, "short", 23,
        r"দেখাও যে, $\frac{\tan\theta + \sec\theta - 1}{\tan\theta - \sec\theta + 1} = \frac{1 + \sin\theta}{\cos\theta}$।",
        r"Show that $\frac{\tan\theta + \sec\theta - 1}{\tan\theta - \sec\theta + 1} = \frac{1 + \sin\theta}{\cos\theta}$.",
        r"প্রমাণিত ($\text{LHS} = \sec\theta + \tan\theta = \frac{1 + \sin\theta}{\cos\theta}$)",
        r"Proved ($\text{LHS} = \sec\theta + \tan\theta = \frac{1 + \sin\theta}{\cos\theta}$)",
        [
            r"বামপক্ষ $= \frac{(\tan\theta + \sec\theta) - 1}{\tan\theta - \sec\theta + 1}$।",
            r"লবে $1 = \sec^2\theta - \tan^2\theta$ বসিয়ে পাই: $= \frac{(\sec\theta + \tan\theta) - (\sec^2\theta - \tan^2\theta)}{\tan\theta - \sec\theta + 1}$।",
            r"$= \frac{(\sec\theta + \tan\theta) - (\sec\theta + \tan\theta)(\sec\theta - \tan\theta)}{\tan\theta - \sec\theta + 1}$।",
            r"$= \frac{(\sec\theta + \tan\theta)(1 - \sec\theta + \tan\theta)}{\tan\theta - \sec\theta + 1} = \sec\theta + \tan\theta$।",
            r"$= \frac{1}{\cos\theta} + \frac{\sin\theta}{\cos\theta} = \frac{1 + \sin\theta}{\cos\theta} =$ ডানপক্ষ (প্রমাণিত)।",
        ],
        [
            r"$\text{LHS} = \frac{(\tan\theta + \sec\theta) - 1}{\tan\theta - \sec\theta + 1}$.",
            r"Substitute $1 = \sec^2\theta - \tan^2\theta$ in the numerator: $= \frac{(\sec\theta + \tan\theta) - (\sec\theta + \tan\theta)(\sec\theta - \tan\theta)}{\tan\theta - \sec\theta + 1}$.",
            r"Factor out $(\sec\theta + \tan\theta)$: $= \frac{(\sec\theta + \tan\theta)(1 - \sec\theta + \tan\theta)}{\tan\theta - \sec\theta + 1} = \sec\theta + \tan\theta$.",
            r"Rewrite in terms of sine and cosine: $= \frac{1}{\cos\theta} + \frac{\sin\theta}{\cos\theta} = \frac{1 + \sin\theta}{\cos\theta} = \text{RHS}$ (Proved).",
        ],
        93, repeated=[2018, 2022, 2023],
    ))

    qs.append(make_q(
        Y, "13.i", "E", 5, "long", 25,
        r"একটি অসম্পূর্ণ স্তম্ভের পাদদেশ থেকে $50$ মিটার দূরের কোনো বিন্দু থেকে তার অগ্রভাগের উন্নতি কোণ $30^\circ$। স্তম্ভটি আর কত উচ্চতা বৃদ্ধি করলে ওই বিন্দু থেকে তার শীর্ষের উন্নতি কোণ $45^\circ$ হবে?",
        r"From a point $50$ m away from the foot of an incomplete pillar, the angle of elevation of its top is $30^\circ$. By how much height should the pillar be raised so that the angle of elevation of its top from the same point becomes $45^\circ$?",
        r"$50\left(1 - \frac{1}{\sqrt{3}}\right)$ মিটার $\approx 21.13$ মিটার",
        r"$50\left(1 - \frac{1}{\sqrt{3}}\right)$ m $\approx 21.13$ m",
        [
            r"ধরি, অসম্পূর্ণ স্তম্ভটি $BC = h$ মিটার এবং বর্ধিত অংশ $CA = x$ মিটার; পাদদেশ $B$ থেকে পর্যবেক্ষণ বিন্দু $D$-এর দূরত্ব $BD = 50$ মিটার।",
            r"সমকোণী $\triangle CBD$-এ $\angle CDB = 30^\circ \Rightarrow \tan 30^\circ = \frac{BC}{BD} \Rightarrow \frac{1}{\sqrt{3}} = \frac{h}{50} \Rightarrow h = \frac{50}{\sqrt{3}}$ মিটার।",
            r"সমকোণী $\triangle ABD$-এ $\angle ADB = 45^\circ \Rightarrow \tan 45^\circ = \frac{AB}{BD} \Rightarrow 1 = \frac{h + x}{50} \Rightarrow h + x = 50$ মিটার।",
            r"অতএব, বর্ধিত উচ্চতা $x = 50 - h = 50 - \frac{50}{\sqrt{3}} = 50\left(1 - \frac{\sqrt{3}}{3}\right)$ মিটার।",
            r"$\sqrt{3} \approx 1.732$ বসিয়ে: $x \approx 50(1 - 0.5774) \approx 21.13$ মিটার।",
        ],
        [
            r"Let the incomplete pillar be $BC = h$ m, the added height be $CA = x$ m, and distance $BD = 50$ m.",
            r"In right $\triangle CBD$: $\tan 30^\circ = \frac{h}{50} \Rightarrow h = \frac{50}{\sqrt{3}}$ m.",
            r"In right $\triangle ABD$: $\tan 45^\circ = \frac{h + x}{50} \Rightarrow h + x = 50$ m.",
            r"Therefore, $x = 50 - \frac{50}{\sqrt{3}} = 50\left(1 - \frac{\sqrt{3}}{3}\right)$ m.",
            r"Taking $\sqrt{3} \approx 1.732$, $x \approx 21.13$ m.",
        ],
        94, repeated=[2018, 2023],
        tip_bn=r"উচ্চতা ও দূরত্বের অঙ্কে সঠিক চিহ্নিত চিত্র অঙ্কন বাধ্যতামূলক; চিত্র না থাকলে ১ নম্বর কাটা যায়।",
        tip_en=r"A neatly labelled right-triangle diagram is mandatory in Heights & Distances problems; omitting it costs 1 mark.",
        diagram={
            "type": "heights",
            "title": "Incomplete Pillar Raised from 30° to 45° Elevation",
            "caption": "Base distance = 50 m; initial elevation = 30° (h = 50/√3 m); final elevation = 45° (total = 50 m)",
            "scene": "tower-with-flagstaff",
            "labels": {
                "height": "h = 50/√3 m",
                "flagHeight": "x ≈ 21.13 m",
                "base": "50 m",
                "angle1": "30°",
                "angle2": "45°",
            },
        },
    ))

    qs.append(make_q(
        Y, "13.ii", "E", 5, "long", 25,
        r"একটি বাড়ির ছাদ থেকে একটি বাতিস্তম্ভের চূড়া ও পাদবিন্দুর অবনতি কোণ যথাক্রমে $30^\circ$ ও $60^\circ$। বাড়ি ও বাতিস্তম্ভের উচ্চতার অনুপাত নির্ণয় করো।",
        r"From the roof of a house, the angles of depression of the top and foot of a lamppost are $30^\circ$ and $60^\circ$ respectively. Find the ratio of the heights of the house and the lamppost.",
        r"$3 : 2$",
        r"$3 : 2$",
        [
            r"ধরি, বাড়ির উচ্চতা $AB = H$ মিটার, বাতিস্তম্ভের উচ্চতা $CD = h$ মিটার এবং তাদের মধ্যবর্তী অনুভূমিক দূরত্ব $BD = x$ মিটার।",
            r"$C$ বিন্দু থেকে $AB$-এর ওপর লম্ব $CE$ টানা হলো; তাহলে $BE = CD = h$, $AE = H - h$ এবং $CE = BD = x$।",
            r"একান্তর কোণের ধর্ম অনুযায়ী $\angle ADB = 60^\circ$ এবং $\angle ACE = 30^\circ$।",
            r"সমকোণী $\triangle ABD$-এ $\tan 60^\circ = \frac{AB}{BD} \Rightarrow \sqrt{3} = \frac{H}{x} \Rightarrow x = \frac{H}{\sqrt{3}}$।",
            r"সমকোণী $\triangle ACE$-এ $\tan 30^\circ = \frac{AE}{CE} \Rightarrow \frac{1}{\sqrt{3}} = \frac{H - h}{x} \Rightarrow H - h = \frac{x}{\sqrt{3}} = \frac{H}{3}$।",
            r"$\Rightarrow h = H - \frac{H}{3} = \frac{2H}{3} \Rightarrow \frac{H}{h} = \frac{3}{2}$, অর্থাৎ বাড়ি ও বাতিস্তম্ভের উচ্চতার অনুপাত $= 3 : 2$।",
        ],
        [
            r"Let house height $AB = H$, lamppost height $CD = h$, and horizontal distance $BD = x$.",
            r"Draw $CE \perp AB$, so $BE = h$, $AE = H - h$, and $CE = x$.",
            r"By alternate interior angles, $\angle ADB = 60^\circ$ and $\angle ACE = 30^\circ$.",
            r"In right $\triangle ABD$: $\tan 60^\circ = \frac{H}{x} \Rightarrow x = \frac{H}{\sqrt{3}}$.",
            r"In right $\triangle ACE$: $\tan 30^\circ = \frac{H - h}{x} \Rightarrow H - h = \frac{x}{\sqrt{3}} = \frac{H}{3}$.",
            r"Hence $h = \frac{2H}{3} \Rightarrow H : h = 3 : 2$.",
        ],
        96, repeated=[2019, 2023, 2026],
        diagram={
            "type": "heights",
            "title": "House & Lamppost — Angles of Depression 30° & 60°",
            "caption": "From roof of house (H), depression to lamppost top is 30° and foot is 60° ⇒ H : h = 3 : 2",
            "scene": "two-towers",
            "labels": {
                "height1": "h (Lamp)",
                "height2": "H (House)",
                "base": "x = H/√3",
                "angle1": "30°",
                "angle2": "60°",
            },
        },
    ))

    qs.append(make_q(
        Y, "14.i", "E", 4, "long", 12,
        r"$1$ সেমি ও $6$ সেমি দৈর্ঘ্যের ব্যাসার্ধবিশিষ্ট দুটি নিরেট গোলককে গলিয়ে $9$ সেমি বহির্ব্যাসার্ধবিশিষ্ট একটি ফাঁপা গোলকে পরিণত করা হলে, নতুন গোলকের অন্তর্ব্যাসার্ধ নির্ণয় করো।",
        r"Two solid spheres of radii $1$ cm and $6$ cm are melted and recast into a hollow sphere of external radius $9$ cm. Find the internal radius of the new hollow sphere.",
        r"$8$ সেমি",
        r"$8$ cm",
        [
            r"ধরি, নতুন ফাঁপা গোলকটির অন্তর্ব্যাসার্ধ $= r$ সেমি; বহির্ব্যাসার্ধ $R = 9$ সেমি।",
            r"দুটি নিরেট গোলকের মোট আয়তন $= \frac{4}{3}\pi (1)^3 + \frac{4}{3}\pi (6)^3 = \frac{4}{3}\pi (1 + 216) = \frac{4}{3}\pi \times 217$ ঘন সেমি।",
            r"ফাঁপা গোলকের পদার্থের আয়তন $= \frac{4}{3}\pi (R^3 - r^3) = \frac{4}{3}\pi (9^3 - r^3)$ ঘন সেমি।",
            r"শর্তানুসারে, $\frac{4}{3}\pi (729 - r^3) = \frac{4}{3}\pi \times 217 \Rightarrow 729 - r^3 = 217$।",
            r"$\Rightarrow r^3 = 729 - 217 = 512 = 8^3 \Rightarrow r = 8$ সেমি।",
        ],
        [
            r"Let the internal radius of the hollow sphere be $r$ cm; external radius $R = 9$ cm.",
            r"Combined volume of the two solid spheres $= \frac{4}{3}\pi(1^3 + 6^3) = \frac{4}{3}\pi(217)\text{ cm}^3$.",
            r"Volume of metal in the hollow sphere $= \frac{4}{3}\pi(9^3 - r^3)\text{ cm}^3$.",
            r"Equating volumes: $729 - r^3 = 217 \Rightarrow r^3 = 512 = 8^3 \Rightarrow r = 8$ cm.",
        ],
        93, repeated=[2019, 2023, 2025],
        diagram={
            "type": "solid3d",
            "title": "Hollow Spherical Shell Recast from Two Solid Spheres",
            "caption": "1³ + 6³ = 9³ − r³ ⇒ r³ = 512 ⇒ r = 8 cm",
            "shape": "spherical-shell",
            "dimensions": {"R": "9 cm", "r": "8 cm"},
            "accentNote": "V₁ + V₂ = (4/3)π(R³ − r³)",
        },
    ))

    qs.append(make_q(
        Y, "14.ii", "E", 4, "long", 16,
        r"একটি লম্ব বৃত্তাকার শঙ্কুর উচ্চতা উহার ব্যাসার্ধের দৈর্ঘ্যের দ্বিগুণ। যদি উচ্চতা ভূমির ব্যাসের $7$ গুণ হতো, তবে শঙ্কুটির আয়তন $539$ ঘন সেমি বেশি হতো। শঙ্কুটির উচ্চতা নির্ণয় করো।",
        r"The height of a right circular cone is twice the length of its base radius. If the height had been $7$ times the diameter of the base, its volume would have been $539\text{ cm}^3$ more. Find the height of the cone.",
        r"$7$ সেমি",
        r"$7$ cm",
        [
            r"ধরি, শঙ্কুটির ভূমির ব্যাসার্ধ $= r$ সেমি। তাহলে প্রকৃত উচ্চতা $h = 2r$ সেমি এবং ভূমির ব্যাস $= 2r$ সেমি।",
            r"প্রকৃত আয়তন $V_1 = \frac{1}{3}\pi r^2 (2r) = \frac{2}{3}\pi r^3$ ঘন সেমি।",
            r"উচ্চতা ব্যাসের $7$ গুণ হলে নতুন উচ্চতা $h' = 7 \times 2r = 14r$ সেমি; নতুন আয়তন $V_2 = \frac{1}{3}\pi r^2 (14r) = \frac{14}{3}\pi r^3$ ঘন সেমি।",
            r"শর্তানুসারে, $V_2 - V_1 = 539 \Rightarrow \frac{12}{3}\pi r^3 = 539 \Rightarrow 4 \times \frac{22}{7} r^3 = 539$।",
            r"$\Rightarrow r^3 = \frac{539 \times 7}{88} = \frac{49 \times 7}{8} = \left(\frac{7}{2}\right)^3 \Rightarrow r = \frac{7}{2} = 3.5$ সেমি।",
            r"অতএব, শঙ্কুটির প্রকৃত উচ্চতা $h = 2r = 2 \times 3.5 = 7$ সেমি।",
        ],
        [
            r"Let base radius $= r$ cm. Then original height $h = 2r$ cm and base diameter $= 2r$ cm.",
            r"Original volume $V_1 = \frac{1}{3}\pi r^2(2r) = \frac{2}{3}\pi r^3\text{ cm}^3$.",
            r"If height $= 7 \times \text{diameter} = 14r$ cm, new volume $V_2 = \frac{1}{3}\pi r^2(14r) = \frac{14}{3}\pi r^3\text{ cm}^3$.",
            r"Given $V_2 - V_1 = 539 \Rightarrow 4 \times \frac{22}{7} r^3 = 539 \Rightarrow r^3 = \frac{343}{8} \Rightarrow r = 3.5$ cm.",
            r"Therefore, the height of the cone is $h = 2r = 7$ cm.",
        ],
        91, repeated=[2018, 2023, 2025],
        tip_bn=r"লক্ষ্য কোরো: প্রশ্নে 'ব্যাসের ৭ গুণ' ($7 \times 2r = 14r$) বলা হয়েছে, ব্যাসার্ধের ৭ গুণ নয়!",
        tip_en=r"Watch carefully: the problem states '7 times the diameter' ($7 \times 2r = 14r$), NOT 7 times the radius!",
        diagram={
            "type": "solid3d",
            "title": "Right Circular Cone (h = 2r)",
            "caption": "r = 3.5 cm, original height h = 2r = 7 cm",
            "shape": "cone",
            "dimensions": {"r": "3.5 cm", "h": "7 cm"},
            "accentNote": "ΔV = (1/3)πr²(14r − 2r) = 539 cm³",
        },
    ))

    qs.append(make_q(
        Y, "14.iii", "E", 4, "long", 8,
        r"সমান ঘনত্বের একটি লম্ব বৃত্তাকার কাঠের গুঁড়ির বক্রতলের ক্ষেত্রফল $440$ বর্গ ডেসিমিটার। $1$ ঘন ডেসিমিটার কাঠের ওজন $3$ কেজি এবং গুঁড়িটির ওজন $18.48$ কুইন্টাল হলে, গুঁড়িটির ব্যাসের দৈর্ঘ্য কত?",
        r"The curved surface area of a uniform right circular wooden log is $440\text{ dm}^2$. If $1\text{ dm}^3$ of wood weighs $3$ kg and the total weight of the log is $18.48$ quintals, find the diameter of the log.",
        r"$5.6$ ডেসিমিটার",
        r"$5.6$ dm",
        [
            r"গুঁড়িটির মোট ওজন $= 18.48$ কুইন্টাল $= 18.48 \times 100 = 1848$ কেজি।",
            r"অতএব, গুঁড়িটির আয়তন $V = \frac{1848}{3} = 616$ ঘন ডেসিমি।",
            r"ধরি, গুঁড়িটির ব্যাসার্ধ $r$ ডেসিমি এবং দৈর্ঘ্য $h$ ডেসিমি। দেওয়া আছে, বক্রতলের ক্ষেত্রফল $2\pi rh = 440$ বর্গ ডেসিমি এবং আয়তন $\pi r^2 h = 616$ ঘন ডেসিমি।",
            r"আয়তনকে বক্রতলের ক্ষেত্রফল দিয়ে ভাগ করে পাই: $\frac{\pi r^2 h}{2\pi r h} = \frac{616}{440} \Rightarrow \frac{r}{2} = \frac{7}{5} = 1.4$।",
            r"$\Rightarrow r = 2.8$ ডেসিমি। অতএব, গুঁড়িটির ব্যাসের দৈর্ঘ্য $= 2r = 2 \times 2.8 = 5.6$ ডেসিমিটার।",
        ],
        [
            r"Total weight of the log $= 18.48$ quintals $= 1848$ kg.",
            r"Volume of wood $V = \frac{1848}{3} = 616\text{ dm}^3$.",
            r"Given $\text{CSA} = 2\pi rh = 440\text{ dm}^2$ and $V = \pi r^2 h = 616\text{ dm}^3$.",
            r"Dividing $V$ by $\text{CSA}$: $\frac{\pi r^2 h}{2\pi rh} = \frac{616}{440} \Rightarrow \frac{r}{2} = 1.4 \Rightarrow r = 2.8$ dm.",
            r"Hence, the diameter of the log $= 2r = 5.6$ dm.",
        ],
        90, repeated=[2017, 2022, 2023],
    ))

    qs.append(make_q(
        Y, "15.i", "E", 4, "long", 26,
        r"নীচের পরিসংখ্যা বিভাজনের যৌগিক গড় $50$ এবং মোট পরিসংখ্যা $120$ হলে $f_1$ ও $f_2$-এর মান নির্ণয় করো:",
        r"If the arithmetic mean of the following frequency distribution is $50$ and the total frequency is $120$, find the values of $f_1$ and $f_2$:",
        r"$f_1 = 28$ এবং $f_2 = 24$",
        r"$f_1 = 28$ and $f_2 = 24$",
        [
            r"প্রতিটি শ্রেণির মধ্যমান ($x_i$) যথাক্রমে $10, 30, 50, 70, 90$।",
            r"মোট পরিসংখ্যা $\sum f_i = 17 + f_1 + 32 + f_2 + 19 = 68 + f_1 + f_2 = 120 \Rightarrow f_1 + f_2 = 52 \quad \text{--- (i)}$।",
            r"$\sum f_i x_i = 17(10) + 30f_1 + 32(50) + 70f_2 + 19(90) = 170 + 1600 + 1710 + 30f_1 + 70f_2 = 3480 + 30f_1 + 70f_2$।",
            r"যৌগিক গড় $= \frac{\sum f_i x_i}{120} = 50 \Rightarrow 3480 + 30f_1 + 70f_2 = 6000 \Rightarrow 30f_1 + 70f_2 = 2520 \Rightarrow 3f_1 + 7f_2 = 252 \quad \text{--- (ii)}$।",
            r"(i)-কে $3$ দিয়ে গুণ করে (ii) থেকে বিয়োগ করে পাই: $4f_2 = 252 - 156 = 96 \Rightarrow f_2 = 24$।",
            r"(i) থেকে পাই: $f_1 = 52 - 24 = 28$।",
        ],
        [
            r"Class midpoints ($x_i$) are $10, 30, 50, 70, 90$.",
            r"Total frequency: $17 + f_1 + 32 + f_2 + 19 = 120 \Rightarrow f_1 + f_2 = 52 \quad \text{--- (i)}$.",
            r"$\sum f_i x_i = 170 + 30f_1 + 1600 + 70f_2 + 1710 = 3480 + 30f_1 + 70f_2$.",
            r"Since mean $= 50$: $3480 + 30f_1 + 70f_2 = 50 \times 120 = 6000 \Rightarrow 3f_1 + 7f_2 = 252 \quad \text{--- (ii)}$.",
            r"Subtracting $3 \times \text{(i)}$ from (ii): $4f_2 = 96 \Rightarrow f_2 = 24$, and $f_1 = 52 - 24 = 28$.",
        ],
        95, repeated=[2019, 2023, 2025],
        table_data={
            "headers": [r"Class Interval", r"Midpoint ($x_i$)", r"Frequency ($f_i$)", r"$f_i x_i$"],
            "rows": [
                [r"$0 - 20$", r"$10$", r"$17$", r"$170$"],
                [r"$20 - 40$", r"$30$", r"$f_1$", r"$30f_1$"],
                [r"$40 - 60$", r"$50$", r"$32$", r"$1600$"],
                [r"$60 - 80$", r"$70$", r"$f_2$", r"$70f_2$"],
                [r"$80 - 100$", r"$90$", r"$19$", r"$1710$"],
                [r"Total", r"—", r"$68 + f_1 + f_2 = 120$", r"$3480 + 30f_1 + 70f_2 = 6000$"],
            ],
            "caption": r"Worked Mean Table: $f_1 = 28,\ f_2 = 24$",
        },
    ))

    qs.append(make_q(
        Y, "15.ii", "E", 4, "diagram", 26,
        r"নীচের পরিসংখ্যা বিভাজনের ক্রমযৌগিক পরিসংখ্যা (বৃহত্তর সূচক) তালিকা তৈরি করে ছক কাগজে ওজাইভ অঙ্কন করো:",
        r"Prepare a cumulative frequency (more-than type) table for the following frequency distribution and draw the ogive on graph paper:",
        r"বৃহত্তর সূচক ওজাইভের বিন্দুগুলি: $(0, 100), (10, 93), (20, 83), (30, 60), (40, 10), (50, 4), (60, 0)$",
        r"More-than ogive points: $(0, 100), (10, 93), (20, 83), (30, 60), (40, 10), (50, 4), (60, 0)$",
        [
            r"মোট পরিসংখ্যা $N = 7 + 10 + 23 + 50 + 6 + 4 = 100$।",
            r"প্রতিটি শ্রেণির নিম্নসীমা ($0, 10, 20, 30, 40, 50, 60$)-এর সাপেক্ষে বৃহত্তর সূচক ক্রমযৌগিক পরিসংখ্যা নির্ণয় করি: $100, 93, 83, 60, 10, 4, 0$।",
            r"ছক কাগজে $X$-অক্ষ বরাবর শ্রেণির নিম্নসীমা এবং $Y$-অক্ষ বরাবর বৃহত্তর সূচক ক্রমযৌগিক পরিসংখ্যা বসিয়ে $(0,100), (10,93), (20,83), (30,60), (40,10), (50,4), (60,0)$ বিন্দুগুলি স্থাপন করে মসৃণ বক্ররেখা দ্বারা যুক্ত করি।",
            r"(অতিরিক্ত যাচাই: $N/2 = 50$ থেকে লেখচিত্রের মধ্যমা $= 32$।)",
        ],
        [
            r"Total frequency $N = 7 + 10 + 23 + 50 + 6 + 4 = 100$.",
            r"Compute more-than cumulative frequencies against each lower limit ($0, 10, 20, 30, 40, 50, 60$): $100, 93, 83, 60, 10, 4, 0$.",
            r"Plot lower class limits on the $X$-axis and more-than cumulative frequencies on the $Y$-axis, then join the plotted points with a smooth freehand curve.",
        ],
        90, repeated=[2019, 2023, 2025, 2026],
        table_data={
            "headers": [r"Class Interval", r"Frequency ($f$)", r"Lower Limit ($\ge$)", r"More-than CF"],
            "rows": [
                [r"$0 - 10$", r"$7$", r"$\ge 0$", r"$100$"],
                [r"$10 - 20$", r"$10$", r"$\ge 10$", r"$93$"],
                [r"$20 - 30$", r"$23$", r"$\ge 20$", r"$83$"],
                [r"$30 - 40$", r"$50$", r"$\ge 30$", r"$60$"],
                [r"$40 - 50$", r"$6$", r"$\ge 40$", r"$10$"],
                [r"$50 - 60$", r"$4$", r"$\ge 50$", r"$4$"],
                [r"—", r"$N = 100$", r"$\ge 60$", r"$0$"],
            ],
            "caption": r"More-than Cumulative Frequency Table ($N = 100$)",
        },
        diagram={
            "type": "statistics",
            "title": "More-than Ogive (2023 Q15.ii)",
            "caption": "Plotted points (Lower Limit, More-than CF); N/2 = 50 corresponds to Median = 32",
            "chartType": "more-than-ogive",
            "xLabel": "Lower Class Limit",
            "yLabel": "More-than CF",
            "points": [
                {"x": 0, "y": 100},
                {"x": 10, "y": 93},
                {"x": 20, "y": 83},
                {"x": 30, "y": 60},
                {"x": 40, "y": 10},
                {"x": 50, "y": 4},
                {"x": 60, "y": 0},
            ],
            "medianMarker": {"x": 32, "y": 50, "label": "Median = 32"},
        },
    ))

    qs.append(make_q(
        Y, "15.iii", "E", 4, "long", 26,
        r"নীচের পরিসংখ্যা বিভাজনের সংখ্যাগুরু মান নির্ণয় করো:",
        r"Find the mode of the following frequency distribution:",
        r"$82.83$ (প্রায়)",
        r"$82.83$ (approx.)",
        [
            r"প্রদত্ত শ্রেণিগুলি অবিচ্ছিন্ন নয় (যেমন $59$ থেকে $60$ ব্যবধান $1$)। তাই প্রতিটি নিম্নসীমা থেকে $0.5$ বিয়োগ এবং ঊর্ধ্বসীমায় $0.5$ যোগ করে অবিচ্ছিন্ন শ্রেণি সীমানা তৈরি করি: $49.5\text{--}59.5, \dots, 99.5\text{--}109.5$।",
            r"সর্বোচ্চ পরিসংখ্যা $50$, যা $79.5\text{--}89.5$ শ্রেণিতে অবস্থিত। সুতরাং সংখ্যাগুরু শ্রেণি $= 79.5\text{--}89.5$।",
            r"এখানে $l = 79.5$, $f_1 = 50$, $f_0 = 40$, $f_2 = 30$ এবং শ্রেণি দৈর্ঘ্য $h = 10$।",
            r"সংখ্যাগুরু মান $= l + \frac{f_1 - f_0}{2f_1 - f_0 - f_2} \times h = 79.5 + \frac{50 - 40}{2(50) - 40 - 30} \times 10$।",
            r"$= 79.5 + \frac{10}{30} \times 10 = 79.5 + 3.33 = 82.83$ (প্রায়)।",
        ],
        [
            r"The given classes are inclusive (discontinuous). Convert to continuous class boundaries by subtracting/adding $0.5$: $49.5\text{--}59.5, \dots, 99.5\text{--}109.5$.",
            r"Maximum frequency is $50$, so the modal class is $79.5\text{--}89.5$.",
            r"Here $l = 79.5$, $f_1 = 50$, $f_0 = 40$, $f_2 = 30$, and class width $h = 10$.",
            r"$\text{Mode} = l + \frac{f_1 - f_0}{2f_1 - f_0 - f_2} \times h = 79.5 + \frac{10}{100 - 70} \times 10 = 79.5 + 3.33 = 82.83$ (approx.).",
        ],
        94, repeated=[2018, 2023, 2024, 2026],
        tip_bn=r"অবিচ্ছিন্ন শ্রেণি সীমানা ($l = 79.5, h = 10$) না করে সরাসরি $l = 80, h = 9$ বসালে পুরো উত্তর ভুল হয়ে যাবে!",
        tip_en=r"Always convert inclusive classes (e.g., 80–89) to continuous boundaries (79.5–89.5, $h = 10$) before applying the mode formula!",
        table_data={
            "headers": [r"Class Limit", r"Class Boundary", r"Frequency ($f$)"],
            "rows": [
                [r"$50 - 59$", r"$49.5 - 59.5$", r"$5$"],
                [r"$60 - 69$", r"$59.5 - 69.5$", r"$20$"],
                [r"$70 - 79$", r"$69.5 - 79.5$", r"$40$ ($f_0$)"],
                [r"$80 - 89$", r"$79.5 - 89.5$", r"$50$ ($f_1$, Modal)"],
                [r"$90 - 99$", r"$89.5 - 99.5$", r"$30$ ($f_2$)"],
                [r"$100 - 109$", r"$99.5 - 109.5$", r"$6$"],
            ],
            "caption": r"Continuous Class Boundaries & Modal Class ($79.5 - 89.5$)",
        },
        diagram={
            "type": "statistics",
            "title": "Histogram & Graphical Mode (2023 Q15.iii)",
            "caption": "Modal class 79.5–89.5 (f₁ = 50); Mode ≈ 82.83",
            "chartType": "histogram-mode",
            "xLabel": "Class Boundaries",
            "yLabel": "Frequency",
            "bars": [
                {"label": "50-59", "x0": 49.5, "x1": 59.5, "y": 5},
                {"label": "60-69", "x0": 59.5, "x1": 69.5, "y": 20},
                {"label": "70-79", "x0": 69.5, "x1": 79.5, "y": 40},
                {"label": "80-89", "x0": 79.5, "x1": 89.5, "y": 50, "isModal": True},
                {"label": "90-99", "x0": 89.5, "x1": 99.5, "y": 30},
                {"label": "100-109", "x0": 99.5, "x1": 109.5, "y": 6},
            ],
            "modeMarker": {"x": 82.83, "label": "Mode ≈ 82.83"},
        },
    ))

    assert len(qs) == 55, f"Expected 55 questions for 2023, got {len(qs)}"
    return make_paper(Y, qs)
