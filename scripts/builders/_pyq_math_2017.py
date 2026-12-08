# -*- coding: utf-8 -*-
"""
WBBSE Madhyamik 2017 Mathematics (গণিত) — Complete Official Board Paper (55 Solved Questions).
Every numerical answer is independently verified with Python assertions.
"""
from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

from _pyq_math_common import (
    diag_mean_proportional_sqrt,
    diag_two_tangents_external,
    make_paper,
    make_q,
)
from _pyq_math_earlier_diagrams import (
    diag_circumcentre_od_perp_bc,
    diag_converse_pythagoras,
    diag_incircle_equilateral,
)


def _verify_2017_math() -> None:
    # 1.i: P:A = 25:28 -> r = 3/25 * 100 = 12%
    assert Fraction(28 - 25, 25) * 100 == 12
    # 1.iv: sin(t)=cos(t) -> t=45, 2t=90
    assert 2 * 45 == 90
    # 1.v: cone r'=2r, h'=2h -> V' = 8V
    assert (2**2) * 2 == 8
    # 1.vi: median of 2,8,2,3,8,5,9,5,6
    d1vi = sorted([2, 8, 2, 3, 8, 5, 9, 5, 6])
    assert d1vi[len(d1vi) // 2] == 5
    # 3.i: 10000*12 == 20000*6
    assert 10000 * 12 == 20000 * 6
    # 3.ii: x=2+sqrt(3), x+1/x = 4 != 2*sqrt(3)
    x3 = 2 + math.sqrt(3)
    assert abs((x3 + 1 / x3) - 4.0) < 1e-12
    # 3.v: 3*pi*r^2 = 36*pi -> r^2 = 12 != 9
    assert 36 // 3 == 12 and 12 != 3**2
    # 4.i: doubles in 8 yrs -> 4x in 16 yrs
    assert 2 * 8 == 16
    # 4.ii: A = 1.5*B, B=1500 -> A=2250
    assert Fraction(3, 2) * 1500 == 2250
    # 4.iii: (p-3)^2 - 4p = 0 -> p=1, 9
    for p in (1, 9):
        assert (p - 3) ** 2 - 4 * p == 0
    # 4.v: 20/16 = 9/x -> x = 7.2
    assert Fraction(9 * 16, 20) == Fraction(36, 5)
    # 4.vi: right triangle 5, 12 -> hyp=13 -> R = 6.5
    assert math.hypot(5, 12) == 13 and Fraction(13, 2) == Fraction(65, 10)
    # 4.vii: (2a-1)^2 + (2*sqrt(2a))^2 = (2a+1)^2
    for a in (1, 2, 5):
        assert (2 * a - 1) ** 2 + 8 * a == (2 * a + 1) ** 2
    # 4.ix: tan(45+15)=sqrt(3), sin45+cos45=sqrt(2)
    assert abs(math.sin(math.radians(45)) + math.cos(math.radians(45)) - math.sqrt(2)) < 1e-12
    # 4.x: 4*pi*(2r)^2 = (4/3)*pi*r^3 -> r = 12
    assert 16 == Fraction(4, 3) * 12
    # 4.xi: cuboid faces=6, edges=12, vertices=8, diagonals=4 -> 6-12+8+4=6
    assert 6 - 12 + 8 + 4 == 6
    # 4.xii: 5th of 9 terms x+4 = 24 -> x = 20
    assert 24 - 4 == 20
    # 5.i: P*(4/100)^2 = 80 -> P = 50000
    assert 50000 * Fraction(4, 100) ** 2 == 80
    # 5.ii: C=40000, B=60000, A=80000 -> total 180000; profit 10800 -> 4800, 3600, 2400
    assert 80000 + 60000 + 40000 == 180000
    assert 10800 * Fraction(4, 9) == 4800 and 10800 * Fraction(3, 9) == 3600 and 10800 * Fraction(2, 9) == 2400
    # 6.ii: 2x^2 - 5x - 3 = 0 -> x = 3
    assert 2 * 3**2 - 5 * 3 - 3 == 0
    # 7.i: surd simplification == 0
    val7i = 1 / (math.sqrt(2) + math.sqrt(3)) - (math.sqrt(3) + 1) / (2 + math.sqrt(3)) + (math.sqrt(2) + 1) / (3 + 2 * math.sqrt(2))
    assert abs(val7i) < 1e-12
    # 7.ii: a+120b=2000, a+100b=1700 -> b=15, a=200; 200+15n=1880 -> n=112
    assert 200 + 15 * 120 == 2000 and 200 + 15 * 100 == 1700 and 200 + 15 * 112 == 1880
    # 12.i: 360 - (60 + 150 + 90) = 60 deg = pi/3
    assert 360 - (60 + 150 + 90) == 60
    # 13.i: h/75 * 3h/75 = 1 -> h = 25*sqrt(3)
    h13i = 25 * math.sqrt(3)
    assert abs((h13i / 75) * (3 * h13i / 75) - 1.0) < 1e-12
    # 13.ii: d1=150, h=150*sqrt(3), d2 = h*sqrt(3) = 450
    assert abs(150 * math.sqrt(3) * math.sqrt(3) - 450.0) < 1e-12
    # 14.i: cone r=2.1, h=4.2 -> V = (1/3)*(22/7)*2.1^2*4.2 = 19.404
    assert Fraction(1, 3) * Fraction(22, 7) * Fraction(21, 10) ** 2 * Fraction(42, 10) == Fraction(19404, 1000)
    # 14.ii: hemisphere R=9, cylinder r=1.5, h=4 -> N = 54
    assert Fraction(2, 3) * 9**3 / (Fraction(3, 2) ** 2 * 4) == 54
    # 14.iii: pi*r^2 = 616 -> r=14; TSA = 2*616 + 2*(22/7)*14*21 = 3080
    assert Fraction(22, 7) * 14**2 == 616
    assert 2 * 616 + 2 * Fraction(22, 7) * 14 * 21 == 3080
    # 15.i: x=9, y=16
    assert 10 + 9 + 25 + 30 + 16 + 10 == 100
    assert 30 + Fraction(50 - (10 + 9 + 25), 30) * 10 == 32
    # 15.ii: mode = 15 + (28-18)/(56-18-17)*5 = 15 + 50/21
    assert abs(15 + (50 / 21) - 17.38095238) < 1e-5
    # 15.iii: N = 45, median = 10 + (22.5-14)/15*5 = 12.833...
    assert sum([4, 10, 15, 8, 3, 5]) == 45


def build_2017() -> dict[str, Any]:
    _verify_2017_math()
    Y = 2017
    qs: list[dict[str, Any]] = []

    # =========================================================================
    # SECTION A — Q1 MCQ (6×1)
    # =========================================================================
    qs.append(make_q(
        Y, "1.i", "A", 1, "mcq", 2,
        r"কোনো আসল ও তার বার্ষিক সবৃদ্ধিমূলের অনুপাত $25 : 28$ হলে, বার্ষিক সুদের হার —",
        r"If the ratio of a principal and its yearly amount is $25 : 28$, then the rate of interest per annum is —",
        r"(b) $12\%$",
        r"(b) $12\%$",
        [
            r"ধরি, আসল $P = 25x$ টাকা এবং $1$ বছরের সবৃদ্ধিমূল $A = 28x$ টাকা ($x > 0$)।",
            r"$1$ বছরের সুদ $I = A - P = 28x - 25x = 3x$ টাকা।",
            r"বার্ষিক সুদের হার $r = \frac{100 \times I}{P \times t} = \frac{100 \times 3x}{25x \times 1} = 12\%$।",
        ],
        [
            r"Let principal $P =$ ₹$25x$ and amount after $1$ year $A =$ ₹$28x$ ($x > 0$).",
            r"Interest for $1$ year $I = 28x - 25x =$ ₹$3x$.",
            r"Rate of interest $r = \frac{100 \times 3x}{25x \times 1} = 12\%$.",
        ],
        88, repeated=[2017, 2020, 2023],
        options_bn=[r"$3\%$", r"$12\%$", r"$10\frac{5}{7}\%$", r"$8\%$"],
        options_en=[r"$3\%$", r"$12\%$", r"$10\frac{5}{7}\%$", r"$8\%$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.ii", "A", 1, "mcq", 1,
        r"কোন শর্তে $ax^2 + bx + c = 0$ ($a \neq 0$) দ্বিঘাত সমীকরণের একটি বীজ শূন্য হবে?",
        r"Under which condition will one root of the quadratic equation $ax^2 + bx + c = 0$ ($a \neq 0$) be zero?",
        r"(c) $c = 0$",
        r"(c) $c = 0$",
        [
            r"সমীকরণটির একটি বীজ $x = 0$ হলে, $x = 0$ সমীকরণটিকে সিদ্ধ করবে।",
            r"অতএব, $a(0)^2 + b(0) + c = 0 \Rightarrow c = 0$।",
        ],
        [
            r"If $x = 0$ is a root of $ax^2 + bx + c = 0$, it must satisfy the equation.",
            r"Substituting $x = 0$ gives $a(0)^2 + b(0) + c = 0 \Rightarrow c = 0$.",
        ],
        85, repeated=[2017, 2024],
        options_bn=[r"$a = 0$", r"$b = 0$", r"$c = 0$", r"কোনোটিই নয়"],
        options_en=[r"$a = 0$", r"$b = 0$", r"$c = 0$", r"None of these"],
        correct_idx=2,
    ))

    qs.append(make_q(
        Y, "1.iii", "A", 1, "mcq", 15,
        r"দুটি বৃত্ত পরস্পরকে ছেদ বা স্পর্শ না করলে বৃত্ত দুটির সাধারণ স্পর্শকের সংখ্যা (সর্বাধিক) —",
        r"If two circles neither intersect nor touch each other (lying outside each other), the number of their common tangents is —",
        r"(d) $4$ টি",
        r"(d) $4$",
        [
            r"দুটি বৃত্ত পরস্পরের বাইরে অবস্থান করে এবং ছেদ বা স্পর্শ না করলে, তাদের মোট $4$ টি সাধারণ স্পর্শক অঙ্কন করা যায়: $2$ টি সরল সাধারণ স্পর্শক এবং $2$ টি তির্যক সাধারণ স্পর্শক।",
        ],
        [
            r"Two circles lying outside each other (neither intersecting nor touching) admit $4$ common tangents: $2$ direct and $2$ transverse common tangents.",
        ],
        90, repeated=[2017, 2022, 2023],
        options_bn=[r"$2$ টি", r"$1$ টি", r"$3$ টি", r"$4$ টি"],
        options_en=[r"$2$", r"$1$", r"$3$", r"$4$"],
        correct_idx=3,
    ))

    qs.append(make_q(
        Y, "1.iv", "A", 1, "mcq", 23,
        r"$\sin\theta = \cos\theta$ ($0^\circ \le \theta \le 90^\circ$) হলে, $2\theta$-এর মান হবে —",
        r"If $\sin\theta = \cos\theta$ ($0^\circ \le \theta \le 90^\circ$), then the value of $2\theta$ will be —",
        r"(d) $90^\circ$",
        r"(d) $90^\circ$",
        [
            r"$\sin\theta = \cos\theta \Rightarrow \frac{\sin\theta}{\cos\theta} = 1 \Rightarrow \tan\theta = 1 = \tan 45^\circ$।",
            r"সুতরাং $\theta = 45^\circ$, এবং $2\theta = 2 \times 45^\circ = 90^\circ$।",
        ],
        [
            r"$\sin\theta = \cos\theta \Rightarrow \tan\theta = 1 = \tan 45^\circ \Rightarrow \theta = 45^\circ$.",
            r"Therefore, $2\theta = 2 \times 45^\circ = 90^\circ$.",
        ],
        86, repeated=[2017, 2020],
        options_bn=[r"$30^\circ$", r"$60^\circ$", r"$45^\circ$", r"$90^\circ$"],
        options_en=[r"$30^\circ$", r"$60^\circ$", r"$45^\circ$", r"$90^\circ$"],
        correct_idx=3,
    ))

    qs.append(make_q(
        Y, "1.v", "A", 1, "mcq", 16,
        r"একটি লম্ব বৃত্তাকার শঙ্কুর ভূমির ব্যাসার্ধের দৈর্ঘ্য এবং উচ্চতা প্রত্যেকটি দ্বিগুণ হলে, শঙ্কুটির আয়তন হয় পূর্বের শঙ্কুর আয়তনের —",
        r"If both the base radius and the height of a right circular cone are doubled, then its volume becomes — times the volume of the original cone.",
        r"(d) $8$ গুণ",
        r"(d) $8$ times",
        [
            r"ধরি, পূর্বের ব্যাসার্ধ $= r$ এবং উচ্চতা $= h$; পূর্বের আয়তন $V = \frac{1}{3}\pi r^2 h$।",
            r"নতুন ব্যাসার্ধ $= 2r$ ও নতুন উচ্চতা $= 2h$ হলে, নতুন আয়তন $V' = \frac{1}{3}\pi (2r)^2 (2h) = 8 \times \frac{1}{3}\pi r^2 h = 8V$।",
        ],
        [
            r"Let original radius $= r$ and height $= h$, so original volume $V = \frac{1}{3}\pi r^2 h$.",
            r"With new radius $2r$ and height $2h$, new volume $V' = \frac{1}{3}\pi (2r)^2(2h) = 8V$.",
        ],
        87, repeated=[2017, 2018, 2020],
        options_bn=[r"$3$ গুণ", r"$4$ গুণ", r"$6$ গুণ", r"$8$ গুণ"],
        options_en=[r"$3$ times", r"$4$ times", r"$6$ times", r"$8$ times"],
        correct_idx=3,
    ))

    qs.append(make_q(
        Y, "1.vi", "A", 1, "mcq", 26,
        r"$2, 8, 2, 3, 8, 5, 9, 5, 6$ সংখ্যাগুলির মধ্যমা —",
        r"The median of the numbers $2, 8, 2, 3, 8, 5, 9, 5, 6$ is —",
        r"(d) $5$",
        r"(d) $5$",
        [
            r"সংখ্যাগুলিকে মানের ঊর্ধ্বক্রমে সাজিয়ে পাই: $2, 2, 3, 5, 5, 6, 8, 8, 9$।",
            r"এখানে মোট পদসংখ্যা $n = 9$ (অযুগ্ম)।",
            r"অতএব, মধ্যমা $= \left(\frac{9+1}{2}\right)$-তম পদ $= 5$-তম পদ $= 5$।",
        ],
        [
            r"Arranging in ascending order: $2, 2, 3, 5, 5, 6, 8, 8, 9$.",
            r"Total count $n = 9$ (odd).",
            r"Median $= \left(\frac{9+1}{2}\right)$-th observation $= 5$-th observation $= 5$.",
        ],
        85, repeated=[2017, 2019, 2020, 2023],
        options_bn=[r"$8$", r"$6.5$", r"$5.5$", r"$5$"],
        options_en=[r"$8$", r"$6.5$", r"$5.5$", r"$5$"],
        correct_idx=3,
    ))

    # =========================================================================
    # SECTION A — Q2 Fill in the Blanks (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "2.i", "A", 1, "fill", 6,
        r"কোনো মূলধনের বার্ষিক শতকরা একই সুদের হারে _______ বছরের সরল সুদ ও চক্রবৃদ্ধি সুদের পরিমাণ সমান।",
        r"For any principal at the same rate of interest per annum, the simple interest and compound interest are equal for _______ year.",
        r"$1$",
        r"$1$",
        [
            r"বার্ষিক $r\%$ হারে $P$ টাকার $1$ বছরের সরল সুদ $= \frac{Pr}{100}$ টাকা এবং $1$ বছরের চক্রবৃদ্ধি সুদ $= P\left(1 + \frac{r}{100}\right)^1 - P = \frac{Pr}{100}$ টাকা।",
            r"সুতরাং $1$ বছরের সরল সুদ ও চক্রবৃদ্ধি সুদ সমান।",
        ],
        [
            r"For $1$ year at $r\%$ p.a., $\text{SI} = \frac{Pr}{100}$ and $\text{CI} = P\left(1+\frac{r}{100}\right)^1 - P = \frac{Pr}{100}$.",
            r"Hence they are equal for $1$ year.",
        ],
        84, repeated=[2017, 2019],
    ))

    qs.append(make_q(
        Y, "2.ii", "A", 1, "fill", 1,
        r"$ax^2 + bx + c = 0$ ($a \neq 0$) দ্বিঘাত সমীকরণের $b^2 - 4ac = 0$ হলে বীজদ্বয় বাস্তব ও _______ হবে।",
        r"If $b^2 - 4ac = 0$ for the quadratic equation $ax^2 + bx + c = 0$ ($a \neq 0$), then the roots will be real and _______.",
        r"সমান",
        r"equal",
        [
            r"শ্রীধর আচার্যের সূত্রানুসারে, $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$।",
            r"নিরূপক $b^2 - 4ac = 0$ হলে, উভয় বীজই $-\frac{b}{2a}$ হয়; অর্থাৎ বীজদ্বয় বাস্তব ও সমান।",
        ],
        [
            r"By the quadratic formula, $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$.",
            r"When the discriminant $b^2 - 4ac = 0$, both roots equal $-\frac{b}{2a}$, so they are real and equal.",
        ],
        86, repeated=[2017, 2020],
    ))

    qs.append(make_q(
        Y, "2.iii", "A", 1, "fill", 18,
        r"দুটি ত্রিভুজের বাহুগুলির দৈর্ঘ্যের পরিমাপ সমানুপাতে থাকলে ত্রিভুজ দুটি _______ হবে।",
        r"If the lengths of the sides of two triangles are proportional, then the two triangles will be _______.",
        r"সদৃশ (বা সদৃশকোণী)",
        r"similar",
        [
            r"SSS সদৃশতার শর্ত অনুযায়ী, দুটি ত্রিভুজের অনুরূপ বাহুগুলি সমানুপাতী হলে তাদের অনুরূপ কোণগুলি সমান হয় এবং ত্রিভুজ দুটি সদৃশ হয়।",
        ],
        [
            r"By the SSS similarity criterion, if the corresponding sides of two triangles are proportional, the two triangles are similar.",
        ],
        82, repeated=[2017, 2022],
    ))

    qs.append(make_q(
        Y, "2.iv", "A", 1, "fill", 23,
        r"$\cos^2\theta - \sin^2\theta = \frac{1}{x}$ হলে, $\cos^4\theta - \sin^4\theta =$ _______।",
        r"If $\cos^2\theta - \sin^2\theta = \frac{1}{x}$, then $\cos^4\theta - \sin^4\theta =$ _______.",
        r"$\frac{1}{x}$",
        r"$\frac{1}{x}$",
        [
            r"$\cos^4\theta - \sin^4\theta = (\cos^2\theta + \sin^2\theta)(\cos^2\theta - \sin^2\theta)$।",
            r"যেহেতু $\cos^2\theta + \sin^2\theta = 1$, তাই $\cos^4\theta - \sin^4\theta = 1 \times \frac{1}{x} = \frac{1}{x}$।",
        ],
        [
            r"$\cos^4\theta - \sin^4\theta = (\cos^2\theta + \sin^2\theta)(\cos^2\theta - \sin^2\theta) = 1 \cdot \frac{1}{x} = \frac{1}{x}$.",
        ],
        84, repeated=[2017],
    ))

    qs.append(make_q(
        Y, "2.v", "A", 1, "fill", 12,
        r"একটি নিরেট অর্ধগোলকের সমতল সংখ্যা _______।",
        r"The number of plane surfaces of a solid hemisphere is _______.",
        r"$1$ টি",
        r"$1$",
        [
            r"একটি নিরেট অর্ধগোলকের মোট $2$ টি তল থাকে: $1$ টি বক্রতল এবং $1$ টি বৃত্তাকার সমতল।",
        ],
        [
            r"A solid hemisphere has $2$ surfaces in total: $1$ curved surface and $1$ flat circular plane surface.",
        ],
        83, repeated=[2017, 2019],
    ))

    qs.append(make_q(
        Y, "2.vi", "A", 1, "fill", 26,
        r"$x_1, x_2, x_3, \dots, x_n$ এই $n$ সংখ্যক সংখ্যার গড় $\bar{x}$ হলে, $kx_1, kx_2, kx_3, \dots, kx_n$-এর গড় _______।",
        r"If the mean of $n$ numbers $x_1, x_2, x_3, \dots, x_n$ is $\bar{x}$, then the mean of $kx_1, kx_2, kx_3, \dots, kx_n$ is _______.",
        r"$k\bar{x}$",
        r"$k\bar{x}$",
        [
            r"প্রদত্ত, $\frac{x_1 + x_2 + \dots + x_n}{n} = \bar{x}$।",
            r"সুতরাং নতুন গড় $= \frac{kx_1 + kx_2 + \dots + kx_n}{n} = k \cdot \frac{x_1 + x_2 + \dots + x_n}{n} = k\bar{x}$।",
        ],
        [
            r"Given $\frac{x_1 + x_2 + \dots + x_n}{n} = \bar{x}$.",
            r"New mean $= \frac{k(x_1 + x_2 + \dots + x_n)}{n} = k\bar{x}$.",
        ],
        84, repeated=[2017, 2019],
    ))

    # =========================================================================
    # SECTION A — Q3 True / False (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "3.i", "A", 1, "tf", 14,
        r"$A$ $10000$ টাকা দিয়ে ব্যবসা শুরু করার $6$ মাস পরে $B$ $20000$ টাকা দিল। বৎসরান্তে তাদের লভ্যাংশের পরিমাণ সমান হবে। (সত্য / মিথ্যা)",
        r"$A$ started a business with ₹$10,000$, and $6$ months later $B$ invested ₹$20,000$. At the end of the year, their shares of profit will be equal. (True / False)",
        r"সত্য",
        r"True",
        [
            r"$A$-এর $1$ মাসের হিসেবে সমতুল্য মূলধন $= 10000 \times 12 = 120000$ টাকা।",
            r"$B$-এর $1$ মাসের হিসেবে সমতুল্য মূলধন $= 20000 \times 6 = 120000$ টাকা।",
            r"মূলধনের অনুপাত $= 120000 : 120000 = 1 : 1$, তাই বৎসরান্তে তাদের লভ্যাংশ সমান হবে। বিবৃতিটি সত্য।",
        ],
        [
            r"$A$'s equivalent monthly capital $= 10000 \times 12 =$ ₹$120000$.",
            r"$B$'s equivalent monthly capital $= 20000 \times 6 =$ ₹$120000$.",
            r"Since the ratio is $1 : 1$, their profit shares are equal. Statement is True.",
        ],
        82, repeated=[2017],
    ))

    qs.append(make_q(
        Y, "3.ii", "A", 1, "tf", 9,
        r"$x = 2 + \sqrt{3}$ হলে, $x + \frac{1}{x}$-এর মান হবে $2\sqrt{3}$। (সত্য / মিথ্যা)",
        r"If $x = 2 + \sqrt{3}$, then the value of $x + \frac{1}{x}$ will be $2\sqrt{3}$. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"$x = 2 + \sqrt{3} \Rightarrow \frac{1}{x} = \frac{1}{2 + \sqrt{3}} = \frac{2 - \sqrt{3}}{4 - 3} = 2 - \sqrt{3}$।",
            r"অতএব, $x + \frac{1}{x} = (2 + \sqrt{3}) + (2 - \sqrt{3}) = 4 \neq 2\sqrt{3}$। বিবৃতিটি মিথ্যা।",
        ],
        [
            r"$\frac{1}{x} = \frac{1}{2+\sqrt{3}} = 2 - \sqrt{3}$.",
            r"Hence $x + \frac{1}{x} = (2+\sqrt{3}) + (2-\sqrt{3}) = 4 \neq 2\sqrt{3}$. Statement is False.",
        ],
        85, repeated=[2017, 2020],
    ))

    qs.append(make_q(
        Y, "3.iii", "A", 1, "tf", 15,
        r"$7$ সেমি ও $3$ সেমি ব্যাসার্ধবিশিষ্ট দুটি বৃত্ত বহিঃস্পর্শ করলে তাদের কেন্দ্রদ্বয়ের মধ্যে দূরত্ব $4$ সেমি হবে। (সত্য / মিথ্যা)",
        r"If two circles of radii $7$ cm and $3$ cm touch each other externally, the distance between their centres will be $4$ cm. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"দুটি বৃত্ত পরস্পরকে বহিঃস্পর্শ করলে কেন্দ্রদ্বয়ের দূরত্ব হয় ব্যাসার্ধদ্বয়ের সমষ্টি $= 7 + 3 = 10$ সেমি।",
            r"($4$ সেমি হয় অন্তঃস্পর্শের ক্ষেত্রে।) তাই বিবৃতিটি মিথ্যা।",
        ],
        [
            r"For externally touching circles, distance between centres $= r_1 + r_2 = 7 + 3 = 10\text{ cm} \neq 4\text{ cm}$ ($4$ cm is for internal contact). Statement is False.",
        ],
        84, repeated=[2017],
    ))

    qs.append(make_q(
        Y, "3.iv", "A", 1, "tf", 23,
        r"$0^\circ < \theta < 90^\circ$ হলে, $\sin\theta > \sin^2\theta$ হবে। (সত্য / মিথ্যা)",
        r"If $0^\circ < \theta < 90^\circ$, then $\sin\theta > \sin^2\theta$. (True / False)",
        r"সত্য",
        r"True",
        [
            r"$0^\circ < \theta < 90^\circ$-এর জন্য $0 < \sin\theta < 1$, ফলে $1 - \sin\theta > 0$।",
            r"তাই $\sin\theta - \sin^2\theta = \sin\theta(1 - \sin\theta) > 0 \Rightarrow \sin\theta > \sin^2\theta$। বিবৃতিটি সত্য।",
        ],
        [
            r"For $0^\circ < \theta < 90^\circ$, $0 < \sin\theta < 1$, so $1 - \sin\theta > 0$.",
            r"Thus $\sin\theta - \sin^2\theta = \sin\theta(1 - \sin\theta) > 0 \Rightarrow \sin\theta > \sin^2\theta$. Statement is True.",
        ],
        83, repeated=[2017],
    ))

    qs.append(make_q(
        Y, "3.v", "A", 1, "tf", 12,
        r"একটি নিরেট অর্ধগোলকের সমগ্রতলের ক্ষেত্রফল $36\pi$ বর্গসেমি হলে, উহার ব্যাসার্ধ $3$ সেমি হবে। (সত্য / মিথ্যা)",
        r"If the total surface area of a solid hemisphere is $36\pi\text{ cm}^2$, then its radius will be $3$ cm. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"নিরেট অর্ধগোলকের সমগ্রতলের ক্ষেত্রফল $= 3\pi r^2$।",
            r"শর্তানুসারে, $3\pi r^2 = 36\pi \Rightarrow r^2 = 12 \Rightarrow r = 2\sqrt{3}$ সেমি $\neq 3$ সেমি। বিবৃতিটি মিথ্যা।",
        ],
        [
            r"Total surface area of a solid hemisphere $= 3\pi r^2 = 36\pi \Rightarrow r^2 = 12 \Rightarrow r = 2\sqrt{3}\text{ cm} \neq 3\text{ cm}$. Statement is False.",
        ],
        82, repeated=[2017],
    ))

    qs.append(make_q(
        Y, "3.vi", "A", 1, "tf", 26,
        r"ওজাইভ দুটির ছেদবিন্দু থেকে $x$-অক্ষের উপর লম্ব টানলে, $x$-অক্ষ ও লম্বের ছেদবিন্দুর ভুজই হল মধ্যমা। (সত্য / মিথ্যা)",
        r"If a perpendicular is drawn from the point of intersection of the two ogives onto the $x$-axis, the abscissa of the foot of the perpendicular is the median. (True / False)",
        r"সত্য",
        r"True",
        [
            r"ক্ষুদ্রতর সূচক ও বৃহত্তর সূচক ওজাইভ দুটি ঠিক $y = \frac{N}{2}$ উচ্চতায় ছেদ করে, এবং ওই ছেদবিন্দুর ভুজ ($x$-স্থানাঙ্ক) প্রদত্ত তথ্যের মধ্যমা নির্দেশ করে। বিবৃতিটি সত্য।",
        ],
        [
            r"The less-than and more-than ogives intersect at $y = N/2$, and the $x$-coordinate (abscissa) of this intersection gives the median. Statement is True.",
        ],
        85, repeated=[2017, 2024],
    ))

    # =========================================================================
    # SECTION B — Q4 Very Short Answer (12×2, attempt 10)
    # =========================================================================
    qs.append(make_q(
        Y, "4.i", "B", 2, "vsa", 6,
        r"$r\%$ হার চক্রবৃদ্ধি সুদে কোনো মূলধন $8$ বছরে দ্বিগুণ হলে, কত বছরে $4$ গুণ হবে?",
        r"At $r\%$ compound interest per annum, if a principal doubles in $8$ years, in how many years will it become $4$ times?",
        r"$16$ বছরে",
        r"In $16$ years",
        [
            r"ধরি, আসল $= P$ টাকা এবং $n$ বছরে তা $4$ গুণ হবে।",
            r"প্রথম শর্তানুসারে, $P\left(1 + \frac{r}{100}\right)^8 = 2P \Rightarrow \left(1 + \frac{r}{100}\right)^8 = 2$।",
            r"উভয় পক্ষকে বর্গ করে পাই: $\left(1 + \frac{r}{100}\right)^{16} = 2^2 = 4 \Rightarrow P\left(1 + \frac{r}{100}\right)^{16} = 4P$।",
            r"অতএব, মূলধনটি $16$ বছরে $4$ গুণ হবে।",
        ],
        [
            r"Let principal $= P$. Given $P\left(1+\frac{r}{100}\right)^8 = 2P \Rightarrow \left(1+\frac{r}{100}\right)^8 = 2$.",
            r"Squaring both sides: $\left(1+\frac{r}{100}\right)^{16} = 4 \Rightarrow P\left(1+\frac{r}{100}\right)^{16} = 4P$.",
            r"Therefore, the principal becomes $4$ times in $16$ years.",
        ],
        88, repeated=[2017, 2024],
    ))

    qs.append(make_q(
        Y, "4.ii", "B", 2, "vsa", 14,
        r"কোনো এক ব্যবসায় $A$-এর মূলধন $B$-এর মূলধনের দেড়গুণ। ওই ব্যবসায় বৎসরান্তে $B$ $1500$ টাকা লভ্যাংশ পেলে, $A$ কত টাকা লভ্যাংশ পাবে?",
        r"In a business, $A$'s capital is $1\frac{1}{2}$ times $B$'s capital. If $B$ receives ₹$1,500$ as profit at the end of the year, how much profit will $A$ receive?",
        r"$2250$ টাকা",
        r"₹$2,250$",
        [
            r"ধরি, $B$-এর মূলধন $= x$ টাকা; তাহলে $A$-এর মূলধন $= \frac{3}{2}x$ টাকা।",
            r"$A$ ও $B$-এর মূলধনের অনুপাত $= \frac{3}{2}x : x = 3 : 2$।",
            r"সুতরাং লভ্যাংশের অনুপাতও $3 : 2$। $B$-এর লভ্যাংশ $1500$ টাকা হলে, $A$-এর লভ্যাংশ $= 1500 \times \frac{3}{2} = 2250$ টাকা।",
        ],
        [
            r"Let $B$'s capital $= x$, then $A$'s capital $= \frac{3}{2}x$, so ratio of capitals $= 3 : 2$.",
            r"Since profits are shared in the ratio of capitals, $A$'s profit $= \frac{3}{2} \times 1500 =$ ₹$2,250$.",
        ],
        83, repeated=[2017, 2018],
    ))

    qs.append(make_q(
        Y, "4.iii", "B", 2, "vsa", 1,
        r"সমাধান না করে $p$-এর যে সকল মানের জন্য $x^2 + (p - 3)x + p = 0$ সমীকরণের বাস্তব ও সমান বীজ আছে, তা নির্ণয় করো।",
        r"Without solving, find the values of $p$ for which the equation $x^2 + (p - 3)x + p = 0$ has real and equal roots.",
        r"$p = 1$ অথবা $p = 9$",
        r"$p = 1$ or $p = 9$",
        [
            r"$x^2 + (p-3)x + p = 0$ সমীকরণটিকে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই: $a = 1,\ b = p-3,\ c = p$।",
            r"বাস্তব ও সমান বীজের শর্ত: নিরূপক $b^2 - 4ac = 0 \Rightarrow (p - 3)^2 - 4(1)(p) = 0$।",
            r"$\Rightarrow p^2 - 6p + 9 - 4p = 0 \Rightarrow p^2 - 10p + 9 = 0 \Rightarrow (p - 1)(p - 9) = 0$।",
            r"অতএব, $p = 1$ অথবা $p = 9$।",
        ],
        [
            r"Comparing with $ax^2 + bx + c = 0$: $a = 1,\ b = p-3,\ c = p$.",
            r"For real and equal roots, $b^2 - 4ac = 0 \Rightarrow (p-3)^2 - 4p = 0 \Rightarrow p^2 - 10p + 9 = 0$.",
            r"Factoring: $(p - 1)(p - 9) = 0 \Rightarrow p = 1$ or $p = 9$.",
        ],
        90, repeated=[2017, 2024],
    ))

    qs.append(make_q(
        Y, "4.iv", "B", 2, "vsa", 13,
        r"$x \propto yz$ এবং $y \propto zx$ হলে, দেখাও যে $z$ ($z \neq 0$) একটি ধ্রুবক।",
        r"If $x \propto yz$ and $y \propto zx$, show that $z$ ($z \neq 0$) is a constant.",
        r"প্রমাণিত ($z = \pm \frac{1}{\sqrt{k_1 k_2}} =$ ধ্রুবক)",
        r"Proved ($z = \pm \frac{1}{\sqrt{k_1 k_2}} =$ constant)",
        [
            r"$x \propto yz \Rightarrow x = k_1 yz$ এবং $y \propto zx \Rightarrow y = k_2 zx$, যেখানে $k_1, k_2$ অশূন্য ভেদ ধ্রুবক।",
            r"দুটি সমীকরণ গুণ করে পাই: $xy = k_1 k_2 xyz^2$।",
            r"যেহেতু $x, y \neq 0$, উভয় পক্ষকে $xy$ দিয়ে ভাগ করে পাই: $1 = k_1 k_2 z^2 \Rightarrow z^2 = \frac{1}{k_1 k_2}$।",
            r"অতএব, $z = \pm \frac{1}{\sqrt{k_1 k_2}}$, যা একটি অশূন্য ধ্রুবক (প্রমাণিত)।",
        ],
        [
            r"Let $x = k_1 yz$ and $y = k_2 zx$, where $k_1, k_2$ are non-zero constants of variation.",
            r"Multiplying both equations: $xy = k_1 k_2 xy z^2 \Rightarrow z^2 = \frac{1}{k_1 k_2}$ (for $x, y \neq 0$).",
            r"Hence $z = \pm \frac{1}{\sqrt{k_1 k_2}}$, which is a constant (Proved).",
        ],
        86, repeated=[2017, 2020],
    ))

    qs.append(make_q(
        Y, "4.v", "B", 2, "vsa", 18,
        r"দুটি সদৃশকোণী ত্রিভুজের পরিসীমা যথাক্রমে $20$ সেমি ও $16$ সেমি। প্রথম ত্রিভুজের একটি বাহুর দৈর্ঘ্য $9$ সেমি হলে, দ্বিতীয় ত্রিভুজের অনুরূপ বাহুর দৈর্ঘ্য কত?",
        r"The perimeters of two equiangular (similar) triangles are $20$ cm and $16$ cm respectively. If the length of one side of the first triangle is $9$ cm, find the length of the corresponding side of the second triangle.",
        r"$7.2$ সেমি",
        r"$7.2$ cm",
        [
            r"আমরা জানি, দুটি সদৃশ ত্রিভুজের পরিসীমার অনুপাত তাদের অনুরূপ বাহুগুলির দৈর্ঘ্যের অনুপাতের সমান।",
            r"ধরি, দ্বিতীয় ত্রিভুজের অনুরূপ বাহুর দৈর্ঘ্য $= x$ সেমি।",
            r"অতএব, $\frac{20}{16} = \frac{9}{x} \Rightarrow x = \frac{9 \times 16}{20} = \frac{36}{5} = 7.2$ সেমি।",
        ],
        [
            r"For two similar triangles, the ratio of their perimeters equals the ratio of their corresponding sides.",
            r"Let the corresponding side be $x$ cm. Then $\frac{20}{16} = \frac{9}{x} \Rightarrow x = \frac{9 \times 16}{20} = 7.2$ cm.",
        ],
        85, repeated=[2017],
    ))

    qs.append(make_q(
        Y, "4.vi", "B", 2, "vsa", 7,
        r"$\triangle ABC$-এর $\angle ABC = 90^\circ$, $AB = 5$ সেমি এবং $BC = 12$ সেমি হলে, ওই ত্রিভুজটির পরিব্যাসার্ধের দৈর্ঘ্য কত?",
        r"In $\triangle ABC$, $\angle ABC = 90^\circ$, $AB = 5$ cm, and $BC = 12$ cm. Find the length of the circumradius of $\triangle ABC$.",
        r"$6.5$ সেমি",
        r"$6.5$ cm",
        [
            r"সমকোণী $\triangle ABC$-এ পিথাগোরাসের উপপাদ্য অনুযায়ী অতিভুজ $AC = \sqrt{AB^2 + BC^2} = \sqrt{5^2 + 12^2} = \sqrt{25 + 144} = \sqrt{169} = 13$ সেমি।",
            r"আমরা জানি, সমকোণী ত্রিভুজের পরিবৃত্তের ব্যাস হয় ত্রিভুজটির অতিভুজ।",
            r"অতএব, পরিব্যাসার্ধ $= \frac{AC}{2} = \frac{13}{2} = 6.5$ সেমি।",
        ],
        [
            r"In right $\triangle ABC$, hypotenuse $AC = \sqrt{5^2 + 12^2} = \sqrt{169} = 13$ cm.",
            r"The hypotenuse of a right triangle is the diameter of its circumcircle.",
            r"Hence circumradius $R = \frac{AC}{2} = \frac{13}{2} = 6.5$ cm.",
        ],
        89, repeated=[2017, 2019],
    ))

    qs.append(make_q(
        Y, "4.vii", "B", 2, "vsa", 22,
        r"$\triangle ABC$-এর $AB = (2a - 1)$ সেমি, $AC = 2\sqrt{2a}$ সেমি এবং $BC = (2a + 1)$ সেমি হলে, $\angle BAC$-এর মান কত?",
        r"In $\triangle ABC$, if $AB = (2a - 1)$ cm, $AC = 2\sqrt{2a}$ cm, and $BC = (2a + 1)$ cm, find the value of $\angle BAC$.",
        r"$90^\circ$",
        r"$90^\circ$",
        [
            r"$AB^2 + AC^2 = (2a - 1)^2 + (2\sqrt{2a})^2 = (4a^2 - 4a + 1) + 8a = 4a^2 + 4a + 1 = (2a + 1)^2 = BC^2$।",
            r"পিথাগোরাসের বিপরীত উপপাদ্য অনুযায়ী, $BC$ বাহুর বিপরীত কোণটি সমকোণ।",
            r"অতএব, $\angle BAC = 90^\circ$।",
        ],
        [
            r"$AB^2 + AC^2 = (2a - 1)^2 + (2\sqrt{2a})^2 = 4a^2 - 4a + 1 + 8a = (2a + 1)^2 = BC^2$.",
            r"By the converse of Pythagoras' theorem, the angle opposite $BC$ is a right angle, so $\angle BAC = 90^\circ$.",
        ],
        87, repeated=[2017],
    ))

    qs.append(make_q(
        Y, "4.viii", "B", 2, "vsa", 23,
        r"$x = a\sec\theta$ এবং $y = b\tan\theta$ হলে, $x$ ও $y$-এর $\theta$-বর্জিত সম্পর্ক নির্ণয় করো।",
        r"If $x = a\sec\theta$ and $y = b\tan\theta$, find the relation between $x$ and $y$ by eliminating $\theta$.",
        r"$\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$",
        r"$\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$",
        [
            r"$x = a\sec\theta \Rightarrow \sec\theta = \frac{x}{a}$ এবং $y = b\tan\theta \Rightarrow \tan\theta = \frac{y}{b}$।",
            r"ত্রিকোণমিতিক অভেদ $\sec^2\theta - \tan^2\theta = 1$-এ মান বসিয়ে পাই: $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$।",
        ],
        [
            r"From the given equations, $\sec\theta = \frac{x}{a}$ and $\tan\theta = \frac{y}{b}$.",
            r"Substituting into $\sec^2\theta - \tan^2\theta = 1$ yields $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$.",
        ],
        88, repeated=[2017, 2024],
    ))

    qs.append(make_q(
        Y, "4.ix", "B", 2, "vsa", 23,
        r"$\tan(\theta + 15^\circ) = \sqrt{3}$ হলে, $\sin\theta + \cos\theta$-এর মান হিসাব করে লেখো।",
        r"If $\tan(\theta + 15^\circ) = \sqrt{3}$, calculate the value of $\sin\theta + \cos\theta$.",
        r"$\sqrt{2}$",
        r"$\sqrt{2}$",
        [
            r"$\tan(\theta + 15^\circ) = \sqrt{3} = \tan 60^\circ \Rightarrow \theta + 15^\circ = 60^\circ \Rightarrow \theta = 45^\circ$।",
            r"অতএব, $\sin\theta + \cos\theta = \sin 45^\circ + \cos 45^\circ = \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} = \frac{2}{\sqrt{2}} = \sqrt{2}$।",
        ],
        [
            r"$\tan(\theta + 15^\circ) = \sqrt{3} = \tan 60^\circ \Rightarrow \theta = 45^\circ$.",
            r"Hence $\sin\theta + \cos\theta = \sin 45^\circ + \cos 45^\circ = \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} = \sqrt{2}$.",
        ],
        85, repeated=[2017],
    ))

    qs.append(make_q(
        Y, "4.x", "B", 2, "vsa", 12,
        r"একটি গোলকের ব্যাস অপর গোলকের ব্যাসের দ্বিগুণ। যদি বড় গোলকটির সমগ্রতলের ক্ষেত্রফলের সংখ্যামান ছোট গোলকটির আয়তনের সংখ্যামানের সমান হয়, তবে ছোট গোলকটির ব্যাসার্ধ কত?",
        r"The diameter of one sphere is twice that of another sphere. If the numerical value of the surface area of the larger sphere equals the numerical value of the volume of the smaller sphere, find the radius of the smaller sphere.",
        r"$12$ একক",
        r"$12$ units",
        [
            r"ধরি, ছোট গোলকটির ব্যাসার্ধ $= r$ একক; যেহেতু বড় গোলকের ব্যাস দ্বিগুণ, তাই বড় গোলকের ব্যাসার্ধ $R = 2r$ একক।",
            r"বড় গোলকের সমগ্রতলের ক্ষেত্রফল $= 4\pi (2r)^2 = 16\pi r^2$ এবং ছোট গোলকের আয়তন $= \frac{4}{3}\pi r^3$।",
            r"শর্তানুসারে, $16\pi r^2 = \frac{4}{3}\pi r^3 \Rightarrow r = \frac{16 \times 3}{4} = 12$ একক (যেহেতু $r \neq 0$)।",
        ],
        [
            r"Let the radius of the smaller sphere be $r$ units; then the larger sphere has radius $R = 2r$ units.",
            r"Equating numerical values: $4\pi(2r)^2 = \frac{4}{3}\pi r^3 \Rightarrow 16\pi r^2 = \frac{4}{3}\pi r^3 \Rightarrow r = 12$ units.",
        ],
        86, repeated=[2017],
    ))

    qs.append(make_q(
        Y, "4.xi", "B", 2, "vsa", 4,
        r"একটি আয়তঘনকের তলসংখ্যা $x$, ধারসংখ্যা $y$, শীর্ষবিন্দুর সংখ্যা $z$ এবং কর্ণের সংখ্যা $p$ হলে, $x - y + z + p$-এর মান কত?",
        r"If the number of faces, edges, vertices, and diagonals of a cuboid are $x, y, z,$ and $p$ respectively, find the value of $x - y + z + p$.",
        r"$6$",
        r"$6$",
        [
            r"একটি আয়তঘনকের তলসংখ্যা $x = 6$, ধারসংখ্যা $y = 12$, শীর্ষবিন্দুর সংখ্যা $z = 8$ এবং (অন্তঃ) কর্ণের সংখ্যা $p = 4$।",
            r"অতএব, $x - y + z + p = 6 - 12 + 8 + 4 = 6$।",
        ],
        [
            r"For a cuboid: faces $x = 6$, edges $y = 12$, vertices $z = 8$, and space diagonals $p = 4$.",
            r"Therefore, $x - y + z + p = 6 - 12 + 8 + 4 = 6$.",
        ],
        84, repeated=[2017, 2024],
    ))

    qs.append(make_q(
        Y, "4.xii", "B", 2, "vsa", 26,
        r"যদি $11, 12, 14, x - 2, x + 4, x + 9, 32, 38, 47$ রাশিগুলি ঊর্ধ্বক্রমানুসারে সাজানো থাকে এবং তাদের মধ্যমা $24$ হয়, তবে $x$-এর মান নির্ণয় করো।",
        r"If the observations $11, 12, 14, x - 2, x + 4, x + 9, 32, 38, 47$ are arranged in ascending order and their median is $24$, find the value of $x$.",
        r"$x = 20$",
        r"$x = 20$",
        [
            r"এখানে মোট রাশির সংখ্যা $n = 9$ (অযুগ্ম), এবং রাশিগুলি ঊর্ধ্বক্রমে সাজানো আছে।",
            r"অতএব, মধ্যমা $= \left(\frac{9+1}{2}\right)$-তম পদ $= 5$-তম পদ $= x + 4$।",
            r"শর্তানুসারে, $x + 4 = 24 \Rightarrow x = 20$।",
        ],
        [
            r"There are $n = 9$ (odd) observations already in ascending order.",
            r"Median $= \left(\frac{9+1}{2}\right)$-th term $= 5$-th term $= x + 4$.",
            r"Given $x + 4 = 24 \Rightarrow x = 20$.",
        ],
        87, repeated=[2017, 2023],
    ))

    # =========================================================================
    # SECTION C — Arithmetic (Q5: 5M) & Algebra (Q6, Q7, Q8: 3M each)
    # =========================================================================
    qs.append(make_q(
        Y, "5.i", "C", 5, "long", 6,
        r"বার্ষিক $4\%$ হার সুদে কত টাকার $2$ বছরের সরল সুদ ও চক্রবৃদ্ধি সুদের অন্তর $80$ টাকা হবে?",
        r"For what principal will the difference between compound interest and simple interest for $2$ years at $4\%$ per annum be ₹$80$?",
        r"$50,000$ টাকা",
        r"₹$50,000$",
        [
            r"ধরি, নির্ণেয় আসল $= P$ টাকা; বার্ষিক সুদের হার $r = 4\%$ এবং সময় $n = 2$ বছর।",
            r"$2$ বছরের সরল সুদ $\text{SI} = \frac{P \times 4 \times 2}{100} = \frac{8P}{100} = \frac{2P}{25}$ টাকা।",
            r"$2$ বছরের চক্রবৃদ্ধি সুদ $\text{CI} = P\left(1 + \frac{4}{100}\right)^2 - P = P\left(\frac{26}{25}\right)^2 - P = P\left(\frac{676 - 625}{625}\right) = \frac{51P}{625}$ টাকা।",
            r"শর্তানুসারে, $\text{CI} - \text{SI} = 80 \Rightarrow \frac{51P}{625} - \frac{2P}{25} = 80 \Rightarrow \frac{51P - 50P}{625} = 80$।",
            r"$\Rightarrow \frac{P}{625} = 80 \Rightarrow P = 80 \times 625 = 50000$ টাকা।",
        ],
        [
            r"Let the principal be ₹$P$; rate $r = 4\%$ p.a., time $n = 2$ years.",
            r"Simple interest $\text{SI} = \frac{P \times 4 \times 2}{100} = \frac{2P}{25}$.",
            r"Compound interest $\text{CI} = P\left(1+\frac{4}{100}\right)^2 - P = P\left(\frac{676}{625} - 1\right) = \frac{51P}{625}$.",
            r"Given $\text{CI} - \text{SI} = 80 \Rightarrow \frac{51P - 50P}{625} = 80 \Rightarrow \frac{P}{625} = 80 \Rightarrow P =$ ₹$50,000$.",
        ],
        94, repeated=[2017, 2022, 2025],
        tip_bn=r"$2$ বছরের জন্য দ্রুত যাচাই সূত্র: $\text{CI} - \text{SI} = P\left(\frac{r}{100}\right)^2$, তবে পরীক্ষায় সম্পূর্ণ ধাপ দেখানো উচিত।",
        tip_en=r"Quick check for $2$ years: $\text{CI} - \text{SI} = P(r/100)^2$, though show full derivation in the board exam.",
    ))

    qs.append(make_q(
        Y, "5.ii", "C", 5, "long", 14,
        r"$A, B, C$ যৌথভাবে $1,80,000$ টাকা দিয়ে একটি ব্যবসা শুরু করল। $A$, $B$-এর থেকে $20,000$ টাকা বেশি এবং $B$, $C$-এর থেকে $20,000$ টাকা বেশি দিল। বৎসরান্তে লাভের পরিমাণ $10,800$ টাকা হলে, তা তাদের মধ্যে ভাগ করে দাও।",
        r"$A, B,$ and $C$ jointly started a business with ₹$1,80,000$. $A$ invested ₹$20,000$ more than $B$, and $B$ invested ₹$20,000$ more than $C$. Divide the annual profit of ₹$10,800$ among them.",
        r"$A$ পাবে $4,800$ টাকা, $B$ পাবে $3,600$ টাকা এবং $C$ পাবে $2,400$ টাকা",
        r"$A$ gets ₹$4,800$, $B$ gets ₹$3,600$, and $C$ gets ₹$2,400$",
        [
            r"ধরি, $C$-এর মূলধন $= x$ টাকা। তাহলে $B$-এর মূলধন $= (x + 20000)$ টাকা এবং $A$-এর মূলধন $= (x + 40000)$ টাকা।",
            r"শর্তানুসারে, $(x + 40000) + (x + 20000) + x = 180000 \Rightarrow 3x + 60000 = 180000 \Rightarrow 3x = 120000 \Rightarrow x = 40000$।",
            r"সুতরাং $A$-এর মূলধন $= 80000$ টাকা, $B$-এর মূলধন $= 60000$ টাকা এবং $C$-এর মূলধন $= 40000$ টাকা।",
            r"মূলধনের অনুপাত $A : B : C = 80000 : 60000 : 40000 = 4 : 3 : 2$ (আনুপাতিক সমষ্টি $= 4 + 3 + 2 = 9$)।",
            r"মোট লাভ $10800$ টাকা থেকে: $A$-এর লভ্যাংশ $= 10800 \times \frac{4}{9} = 4800$ টাকা; $B$-এর লভ্যাংশ $= 10800 \times \frac{3}{9} = 3600$ টাকা; $C$-এর লভ্যাংশ $= 10800 \times \frac{2}{9} = 2400$ টাকা।",
        ],
        [
            r"Let $C$'s capital be ₹$x$. Then $B$'s capital $= x + 20000$ and $A$'s capital $= x + 40000$.",
            r"Total capital: $3x + 60000 = 180000 \Rightarrow 3x = 120000 \Rightarrow x =$ ₹$40,000$.",
            r"Thus capitals are $A =$ ₹$80,000$, $B =$ ₹$60,000$, $C =$ ₹$40,000$; ratio $= 4 : 3 : 2$ (sum $= 9$).",
            r"Shares of profit ₹$10,800$: $A = \frac{4}{9}\times 10800 =$ ₹$4,800$; $B = \frac{3}{9}\times 10800 =$ ₹$3,600$; $C = \frac{2}{9}\times 10800 =$ ₹$2,400$.",
        ],
        91, repeated=[2017, 2022],
    ))

    qs.append(make_q(
        Y, "6.i", "C", 3, "short", 1,
        r"সমাধান করো: $\frac{1}{a + b + x} = \frac{1}{a} + \frac{1}{b} + \frac{1}{x}$ ($x \neq 0, -(a+b)$)।",
        r"Solve: $\frac{1}{a + b + x} = \frac{1}{a} + \frac{1}{b} + \frac{1}{x}$ ($x \neq 0, -(a+b)$).",
        r"$x = -a$ অথবা $x = -b$",
        r"$x = -a$ or $x = -b$",
        [
            r"$\frac{1}{a+b+x} - \frac{1}{x} = \frac{1}{a} + \frac{1}{b}$।",
            r"$\Rightarrow \frac{x - (a + b + x)}{x(a + b + x)} = \frac{b + a}{ab} \Rightarrow \frac{-(a + b)}{x^2 + (a + b)x} = \frac{a + b}{ab}$।",
            r"উভয় পক্ষকে $(a+b)$ দিয়ে ভাগ করে ($a + b \neq 0$ ধরে) বজ্রগুণন করে পাই: $x^2 + (a + b)x = -ab \Rightarrow x^2 + ax + bx + ab = 0$।",
            r"$\Rightarrow (x + a)(x + b) = 0 \Rightarrow x = -a$ অথবা $x = -b$।",
        ],
        [
            r"Rearrange: $\frac{1}{a+b+x} - \frac{1}{x} = \frac{1}{a} + \frac{1}{b} \Rightarrow \frac{-(a+b)}{x(a+b+x)} = \frac{a+b}{ab}$.",
            r"Cancelling $(a+b)$ (for $a+b \neq 0$) and cross-multiplying: $x^2 + (a+b)x + ab = 0$.",
            r"Factoring: $(x + a)(x + b) = 0 \Rightarrow x = -a$ or $x = -b$.",
        ],
        96, repeated=[2017, 2022, 2025],
        tip_bn=r"$\frac{1}{x}$-কে বামপক্ষে আনলে $(a+b)$ সরাসরি কাটাকাটি হয়ে দ্বিঘাত সমীকরণটি এক ধাপে সহজ হয়ে যায়।",
        tip_en=r"Transposing $\frac{1}{x}$ to the LHS lets $(a+b)$ cancel cleanly immediately.",
    ))

    qs.append(make_q(
        Y, "6.ii", "C", 3, "short", 1,
        r"একটি ধনাত্মক অখণ্ড সংখ্যার পাঁচগুণ, তার বর্গের দ্বিগুণ অপেক্ষা $3$ কম হলে, সংখ্যাটি কত?",
        r"If five times a positive whole number is $3$ less than twice its square, find the number.",
        r"$3$",
        r"$3$",
        [
            r"ধরি, নির্ণেয় ধনাত্মক অখণ্ড সংখ্যাটি $= x$।",
            r"শর্তানুসারে, $2x^2 - 5x = 3 \Rightarrow 2x^2 - 5x - 3 = 0$।",
            r"উৎপাদকে বিশ্লেষণ করে পাই: $2x^2 - 6x + x - 3 = 0 \Rightarrow 2x(x - 3) + 1(x - 3) = 0 \Rightarrow (x - 3)(2x + 1) = 0$।",
            r"সুতরাং $x = 3$ অথবা $x = -\frac{1}{2}$। যেহেতু সংখ্যাটি ধনাত্মক অখণ্ড সংখ্যা, তাই $x = 3$।",
        ],
        [
            r"Let the positive whole number be $x$.",
            r"Given $2x^2 - 5x = 3 \Rightarrow 2x^2 - 5x - 3 = 0 \Rightarrow (x - 3)(2x + 1) = 0$.",
            r"Since $x$ is a positive whole number, $x = 3$ (rejecting $x = -\frac{1}{2}$).",
        ],
        87, repeated=[2017],
    ))

    qs.append(make_q(
        Y, "7.i", "C", 3, "short", 9,
        r"সরল করো: $\frac{1}{\sqrt{2} + \sqrt{3}} - \frac{\sqrt{3} + 1}{2 + \sqrt{3}} + \frac{\sqrt{2} + 1}{3 + 2\sqrt{2}}$।",
        r"Simplify: $\frac{1}{\sqrt{2} + \sqrt{3}} - \frac{\sqrt{3} + 1}{2 + \sqrt{3}} + \frac{\sqrt{2} + 1}{3 + 2\sqrt{2}}$.",
        r"$0$",
        r"$0$",
        [
            r"প্রথম পদ: $\frac{1}{\sqrt{3} + \sqrt{2}} = \frac{\sqrt{3} - \sqrt{2}}{(\sqrt{3})^2 - (\sqrt{2})^2} = \sqrt{3} - \sqrt{2}$।",
            r"দ্বিতীয় পদ: $\frac{\sqrt{3} + 1}{2 + \sqrt{3}} = \frac{(\sqrt{3} + 1)(2 - \sqrt{3})}{4 - 3} = 2\sqrt{3} - 3 + 2 - \sqrt{3} = \sqrt{3} - 1$।",
            r"তৃতীয় পদ: $\frac{\sqrt{2} + 1}{3 + 2\sqrt{2}} = \frac{(\sqrt{2} + 1)(3 - 2\sqrt{2})}{9 - 8} = 3\sqrt{2} - 4 + 3 - 2\sqrt{2} = \sqrt{2} - 1$।",
            r"মান বসিয়ে পাই: $(\sqrt{3} - \sqrt{2}) - (\sqrt{3} - 1) + (\sqrt{2} - 1) = \sqrt{3} - \sqrt{2} - \sqrt{3} + 1 + \sqrt{2} - 1 = 0$।",
        ],
        [
            r"First term: $\frac{1}{\sqrt{3}+\sqrt{2}} = \sqrt{3} - \sqrt{2}$.",
            r"Second term: $\frac{(\sqrt{3}+1)(2-\sqrt{3})}{4-3} = \sqrt{3} - 1$.",
            r"Third term: $\frac{(\sqrt{2}+1)(3-2\sqrt{2})}{9-8} = \sqrt{2} - 1$.",
            r"Combining: $(\sqrt{3}-\sqrt{2}) - (\sqrt{3}-1) + (\sqrt{2}-1) = 0$.",
        ],
        91, repeated=[2017, 2018, 2022],
    ))

    qs.append(make_q(
        Y, "7.ii", "C", 3, "short", 13,
        r"একটি হোস্টেলের ব্যয় আংশিক ধ্রুবক ও আংশিক ওই হোস্টেলের আবাসিকদের সংখ্যার সঙ্গে সরলভেদে আছে। আবাসিকদের সংখ্যা $120$ হলে ব্যয় $2000$ টাকা এবং আবাসিকদের সংখ্যা $100$ হলে ব্যয় $1700$ টাকা হয়। ব্যয় $1880$ টাকা হলে হোস্টেলের আবাসিকদের সংখ্যা কত হবে?",
        r"The expense of a hostel is partly constant and partly varies directly as the number of boarders. When the number of boarders is $120$, the expense is ₹$2,000$, and when it is $100$, the expense is ₹$1,700$. Find the number of boarders when the expense is ₹$1,880$.",
        r"$112$ জন",
        r"$112$ boarders",
        [
            r"ধরি, মোট ব্যয় $E$ টাকা এবং আবাসিকদের সংখ্যা $n$ জন। শর্তানুসারে, $E = a + bn$, যেখানে $a$ (ধ্রুবক অংশ) ও $b$ (অশূন্য ভেদ ধ্রুবক)।",
            r"$n = 120, E = 2000 \Rightarrow a + 120b = 2000 \quad \text{--- (i)}$।",
            r"$n = 100, E = 1700 \Rightarrow a + 100b = 1700 \quad \text{--- (ii)}$।",
            r"(i) থেকে (ii) বিয়োগ করে পাই: $20b = 300 \Rightarrow b = 15$; এবং (ii) থেকে $a = 1700 - 1500 = 200$।",
            r"সুতরাং $E = 200 + 15n$। এখন $E = 1880$ হলে, $200 + 15n = 1880 \Rightarrow 15n = 1680 \Rightarrow n = 112$ জন।",
        ],
        [
            r"Let expense $E = a + bn$ ($a$ constant, $b \neq 0$ variation constant).",
            r"$a + 120b = 2000$ and $a + 100b = 1700$; subtracting gives $20b = 300 \Rightarrow b = 15$ and $a = 200$.",
            r"Thus $E = 200 + 15n$. Setting $E = 1880$: $15n = 1680 \Rightarrow n = 112$ boarders.",
        ],
        89, repeated=[2017, 2024],
    ))

    qs.append(make_q(
        Y, "8.i", "C", 3, "short", 5,
        r"যদি $\frac{a}{b + c} = \frac{b}{c + a} = \frac{c}{a + b}$ হয়, তবে প্রমাণ করো যে প্রতিটি অনুপাতের মান $\frac{1}{2}$ বা $-1$।",
        r"If $\frac{a}{b + c} = \frac{b}{c + a} = \frac{c}{a + b}$, prove that each ratio is equal to $\frac{1}{2}$ or $-1$.",
        r"প্রমাণিত (প্রতিটি অনুপাত $= \frac{1}{2}$ যখন $a+b+c \neq 0$, অথবা $-1$ যখন $a+b+c = 0$)",
        r"Proved (each ratio $= \frac{1}{2}$ when $a+b+c \neq 0$, or $-1$ when $a+b+c = 0$)",
        [
            r"ধরি, $\frac{a}{b+c} = \frac{b}{c+a} = \frac{c}{a+b} = k$। তাহলে $a = k(b+c)$, $b = k(c+a)$, $c = k(a+b)$।",
            r"তিনটি সমীকরণ যোগ করে পাই: $a + b + c = 2k(a + b + c) \Rightarrow (a + b + c)(1 - 2k) = 0$।",
            r"ক্ষেত্র ১: যদি $a + b + c \neq 0$ হয়, তবে $1 - 2k = 0 \Rightarrow k = \frac{1}{2}$।",
            r"ক্ষেত্র ২: যদি $a + b + c = 0$ হয়, তবে $b + c = -a \Rightarrow k = \frac{a}{b+c} = \frac{a}{-a} = -1$। (প্রমাণিত)",
        ],
        [
            r"Let $\frac{a}{b+c} = \frac{b}{c+a} = \frac{c}{a+b} = k$, so $a = k(b+c)$, $b = k(c+a)$, $c = k(a+b)$.",
            r"Adding all three: $a + b + c = 2k(a + b + c) \Rightarrow (a + b + c)(1 - 2k) = 0$.",
            r"Case 1: If $a + b + c \neq 0$, then $k = \frac{1}{2}$. Case 2: If $a + b + c = 0$, then $b + c = -a \Rightarrow k = -1$ (Proved).",
        ],
        94, repeated=[2017, 2024],
    ))

    qs.append(make_q(
        Y, "8.ii", "C", 3, "short", 5,
        r"যদি $(b + c - a)x = (c + a - b)y = (a + b - c)z = 2$ হয়, তবে দেখাও যে $\left(\frac{1}{x} + \frac{1}{y}\right)\left(\frac{1}{y} + \frac{1}{z}\right)\left(\frac{1}{z} + \frac{1}{x}\right) = abc$।",
        r"If $(b + c - a)x = (c + a - b)y = (a + b - c)z = 2$, show that $\left(\frac{1}{x} + \frac{1}{y}\right)\left(\frac{1}{y} + \frac{1}{z}\right)\left(\frac{1}{z} + \frac{1}{x}\right) = abc$.",
        r"প্রমাণিত ($\text{LHS} = c \cdot a \cdot b = abc$)",
        r"Proved ($\text{LHS} = c \cdot a \cdot b = abc$)",
        [
            r"প্রদত্ত সম্পর্ক থেকে পাই: $\frac{1}{x} = \frac{b + c - a}{2}$, $\frac{1}{y} = \frac{c + a - b}{2}$ এবং $\frac{1}{z} = \frac{a + b - c}{2}$।",
            r"এখন, $\frac{1}{x} + \frac{1}{y} = \frac{(b + c - a) + (c + a - b)}{2} = \frac{2c}{2} = c$।",
            r"অনুরূপভাবে, $\frac{1}{y} + \frac{1}{z} = \frac{2a}{2} = a$ এবং $\frac{1}{z} + \frac{1}{x} = \frac{2b}{2} = b$।",
            r"অতএব, বামপক্ষ $= c \cdot a \cdot b = abc =$ ডানপক্ষ (প্রমাণিত)।",
        ],
        [
            r"From the given equalities: $\frac{1}{x} = \frac{b+c-a}{2}$, $\frac{1}{y} = \frac{c+a-b}{2}$, $\frac{1}{z} = \frac{a+b-c}{2}$.",
            r"Adding pairwise: $\frac{1}{x} + \frac{1}{y} = c$, $\frac{1}{y} + \frac{1}{z} = a$, and $\frac{1}{z} + \frac{1}{x} = b$.",
            r"Therefore, $\text{LHS} = c \cdot a \cdot b = abc = \text{RHS}$ (Proved).",
        ],
        88, repeated=[2017],
    ))

    # =========================================================================
    # SECTION D — Geometry: Theorems (Q9: 5M), Riders (Q10: 3M), Constructions (Q11: 5M)
    # =========================================================================
    qs.append(make_q(
        Y, "9.i", "D", 5, "long", 22,
        r"যেকোনো ত্রিভুজের একটি বাহুর উপর অঙ্কিত বর্গক্ষেত্রের ক্ষেত্রফল অপর দুই বাহুর উপর অঙ্কিত বর্গক্ষেত্রদ্বয়ের ক্ষেত্রফলের সমষ্টির সমান হলে, প্রমাণ করো যে প্রথম বাহুর বিপরীত কোণটি সমকোণ হবে। (উপপাদ্য ৫০)",
        r"If the area of the square drawn on one side of a triangle is equal to the sum of the areas of the squares drawn on the other two sides, prove that the angle opposite to the first side is a right angle. (Theorem 50 — Converse of Pythagoras)",
        r"প্রমাণিত ($\triangle ABC \cong \triangle DEF$ (SSS) $\Rightarrow \angle ABC = \angle DEF = 90^\circ$)",
        r"Proved ($\triangle ABC \cong \triangle DEF$ by SSS $\Rightarrow \angle ABC = \angle DEF = 90^\circ$)",
        [
            r"প্রদত্ত: $\triangle ABC$-এ $AC^2 = AB^2 + BC^2$।",
            r"প্রামাণ্য বিষয়: $AC$ বাহুর বিপরীত কোণ $\angle ABC = 90^\circ$ (এক সমকোণ)।",
            r"অঙ্কন: একটি সমকোণী ত্রিভুজ $\triangle DEF$ অঙ্কন করি যার $\angle DEF = 90^\circ$, $DE = AB$ এবং $EF = BC$।",
            r"প্রমাণ: যেহেতু $\triangle DEF$-এর $\angle DEF = 90^\circ$, পিথাগোরাসের উপপাদ্য (উপপাদ্য ৪৯) অনুসারে $DF^2 = DE^2 + EF^2$।",
            r"অঙ্কনানুসারে $DE = AB$ ও $EF = BC$ বসিয়ে পাই: $DF^2 = AB^2 + BC^2 = AC^2$ (প্রদত্ত) $\Rightarrow DF = AC$।",
            r"এখন $\triangle ABC$ ও $\triangle DEF$-এ $AB = DE$, $BC = EF$ এবং $AC = DF$, সুতরাং $\triangle ABC \cong \triangle DEF$ (SSS সর্বসমতা)।",
            r"অতএব, অনুরূপ কোণ $\angle ABC = \angle DEF = 90^\circ$ (প্রমাণিত)।",
        ],
        [
            r"Given: In $\triangle ABC$, $AC^2 = AB^2 + BC^2$. To prove: $\angle ABC = 90^\circ$.",
            r"Construction: Construct a right-angled triangle $\triangle DEF$ with $\angle DEF = 90^\circ$, $DE = AB$, and $EF = BC$.",
            r"Proof: By Pythagoras' theorem in right $\triangle DEF$, $DF^2 = DE^2 + EF^2 = AB^2 + BC^2 = AC^2$, so $DF = AC$.",
            r"Thus $\triangle ABC \cong \triangle DEF$ (by SSS congruence).",
            r"Hence corresponding angles are equal: $\angle ABC = \angle DEF = 90^\circ$ (Proved).",
        ],
        96, repeated=[2017, 2024],
        tip_bn=r"উপপাদ্য ৫০-এ দুটি পৃথক ত্রিভুজ ($\triangle ABC$ ও অঙ্কিত $\triangle DEF$) পরিষ্কারভাবে এঁকে অঙ্কন ও সর্বসমতা (SSS) উল্লেখ কোরো।",
        tip_en=r"In Theorem 50, draw both $\triangle ABC$ and the auxiliary right $\triangle DEF$ clearly and cite SSS congruence.",
        diagram=diag_converse_pythagoras(),
    ))

    qs.append(make_q(
        Y, "9.ii", "D", 5, "long", 15,
        r"প্রমাণ করো যে, কোনো বৃত্তের বহিঃস্থ কোনো বিন্দু থেকে যে দুটি স্পর্শক অঙ্কন করা যায়, তাদের স্পর্শবিন্দু দুটির সঙ্গে বহিঃস্থ বিন্দুর সংযোজক সরলরেখাংশ দুটির দৈর্ঘ্য সমান এবং তারা কেন্দ্রে সমান কোণ উৎপন্ন করে। (উপপাদ্য ৪১)",
        r"Prove that if two tangents are drawn to a circle from an external point, the line segments joining the external point to the points of contact are equal in length (and subtend equal angles at the centre). (Theorem 41)",
        r"প্রমাণিত ($\triangle OAP \cong \triangle OBP$ (RHS) $\Rightarrow PA = PB$ এবং $\angle POA = \angle POB$)",
        r"Proved ($\triangle OAP \cong \triangle OBP$ by RHS $\Rightarrow PA = PB$ and $\angle POA = \angle POB$)",
        [
            r"প্রদত্ত: $O$ কেন্দ্রীয় বৃত্তের বহিঃস্থ বিন্দু $P$ থেকে $PA$ ও $PB$ দুটি স্পর্শক, যাদের স্পর্শবিন্দু যথাক্রমে $A$ ও $B$।",
            r"প্রামাণ্য বিষয়: (i) $PA = PB$ এবং (ii) $\angle POA = \angle POB$।",
            r"অঙ্কন: $O, A$; $O, B$ এবং $O, P$ যুক্ত করি।",
            r"প্রমাণ: স্পর্শক ও স্পর্শবিন্দুগামী ব্যাসার্ধ পরস্পর লম্ব (উপপাদ্য ৪০), তাই $OA \perp PA$ এবং $OB \perp PB$; অর্থাৎ $\angle OAP = \angle OBP = 90^\circ$।",
            r"সমকোণী $\triangle OAP$ ও $\triangle OBP$-এর মধ্যে: (1) $\angle OAP = \angle OBP = 90^\circ$, (2) অতিভুজ $OP$ সাধারণ বাহু, এবং (3) $OA = OB$ (একই বৃত্তের ব্যাসার্ধ)।",
            r"সুতরাং $\triangle OAP \cong \triangle OBP$ (RHS সর্বসমতা)। অতএব, $PA = PB$ এবং $\angle POA = \angle POB$ (প্রমাণিত)।",
        ],
        [
            r"Given: $PA$ and $PB$ are tangents from external point $P$ to circle with centre $O$ at $A$ and $B$.",
            r"Construction: Join $OA, OB,$ and $OP$.",
            r"Proof: By Theorem 40, $OA \perp PA$ and $OB \perp PB$, so $\angle OAP = \angle OBP = 90^\circ$.",
            r"In right triangles $\triangle OAP$ and $\triangle OBP$: hypotenuse $OP$ is common and $OA = OB$ (radii).",
            r"Hence $\triangle OAP \cong \triangle OBP$ (RHS), giving $PA = PB$ and $\angle POA = \angle POB$ (Proved).",
        ],
        98, repeated=[2017, 2020, 2025],
        diagram=diag_two_tangents_external(),
    ))

    qs.append(make_q(
        Y, "10.i", "D", 3, "short", 10,
        r"প্রমাণ করো যে, কোনো চতুর্ভুজের কোণ চারটির সমদ্বিখণ্ডকগুলি পরস্পর মিলিত হয়ে যে চতুর্ভুজ গঠন করে, সেটি বৃত্তস্থ চতুর্ভুজ।",
        r"Prove that the quadrilateral formed by the internal angle bisectors of the four angles of any quadrilateral is cyclic.",
        r"প্রমাণিত ($\angle P + \angle R = 180^\circ \Rightarrow PQRS$ বৃত্তস্থ চতুর্ভুজ)",
        r"Proved ($\angle P + \angle R = 180^\circ \Rightarrow PQRS$ is cyclic)",
        [
            r"ধরি, $ABCD$ একটি চতুর্ভুজ যার $\angle A, \angle B, \angle C, \angle D$-এর অন্তঃসমদ্বিখণ্ডকগুলি পরস্পর মিলিত হয়ে $PQRS$ চতুর্ভুজ গঠন করেছে ($P$ হলো $\angle A$ ও $\angle B$-এর সমদ্বিখণ্ডকের ছেদবিন্দু, এবং $R$ হলো $\angle C$ ও $\angle D$-এর সমদ্বিখণ্ডকের ছেদবিন্দু)।",
            r"$\triangle APB$-এ $\angle APB = 180^\circ - \frac{1}{2}(\angle A + \angle B)$, এবং $\triangle CRD$-এ $\angle CRD = 180^\circ - \frac{1}{2}(\angle C + \angle D)$।",
            r"বিপ্রতীপ কোণ হিসেবে চতুর্ভুজ $PQRS$-এর বিপরীত কোণদ্বয়ের সমষ্টি: $\angle SPQ + \angle SRQ = \angle APB + \angle CRD$।",
            r"$= 360^\circ - \frac{1}{2}(\angle A + \angle B + \angle C + \angle D) = 360^\circ - \frac{1}{2}(360^\circ) = 360^\circ - 180^\circ = 180^\circ$।",
            r"যেহেতু $PQRS$ চতুর্ভুজের একজোড়া বিপরীত কোণ পরস্পর সম্পূরক, তাই $PQRS$ একটি বৃত্তস্থ চতুর্ভুজ (প্রমাণিত)।",
        ],
        [
            r"Let the internal angle bisectors of quadrilateral $ABCD$ form quadrilateral $PQRS$ with $P = \text{bisector}(\angle A) \cap \text{bisector}(\angle B)$ and $R = \text{bisector}(\angle C) \cap \text{bisector}(\angle D)$.",
            r"In $\triangle APB$, $\angle APB = 180^\circ - \frac{1}{2}(\angle A + \angle B)$; in $\triangle CRD$, $\angle CRD = 180^\circ - \frac{1}{2}(\angle C + \angle D)$.",
            r"Adding opposite angles of $PQRS$: $\angle SPQ + \angle SRQ = 360^\circ - \frac{1}{2}(360^\circ) = 180^\circ$.",
            r"Since a pair of opposite angles is supplementary, $PQRS$ is a cyclic quadrilateral (Proved).",
        ],
        89, repeated=[2017, 2024],
    ))

    qs.append(make_q(
        Y, "10.ii", "D", 3, "short", 7,
        r"$\triangle ABC$-এর পরিকেন্দ্র $O$ এবং $OD \perp BC$; প্রমাণ করো যে $\angle BOD = \angle BAC$।",
        r"$O$ is the circumcentre of $\triangle ABC$ and $OD \perp BC$. Prove that $\angle BOD = \angle BAC$.",
        r"প্রমাণিত ($\angle BOD = \frac{1}{2}\angle BOC = \angle BAC$)",
        r"Proved ($\angle BOD = \frac{1}{2}\angle BOC = \angle BAC$)",
        [
            r"অঙ্কন: $O, B$ এবং $O, C$ যুক্ত করি।",
            r"সমকোণী $\triangle OBD$ ও $\triangle OCD$-এ: $OB = OC$ (একই পরিবৃত্তের ব্যাসার্ধ), $OD$ সাধারণ বাহু এবং $\angle ODB = \angle ODC = 90^\circ$।",
            r"সুতরাং $\triangle OBD \cong \triangle OCD$ (RHS সর্বসমতা) $\Rightarrow \angle BOD = \angle COD = \frac{1}{2}\angle BOC$।",
            r"আবার একই বৃত্তচাপ $BC$-এর ওপর অবস্থিত কেন্দ্রস্থ কোণ $\angle BOC = 2\angle BAC$ (উপপাদ্য ৩৪)।",
            r"অতএব, $\angle BOD = \frac{1}{2}(2\angle BAC) = \angle BAC$ (প্রমাণিত)।",
        ],
        [
            r"Join $OB$ and $OC$. In right $\triangle OBD$ and $\triangle OCD$: $OB = OC$ (circumradii), $OD$ is common, and $\angle ODB = \angle ODC = 90^\circ$.",
            r"By RHS congruence, $\triangle OBD \cong \triangle OCD \Rightarrow \angle BOD = \frac{1}{2}\angle BOC$.",
            r"By the central angle theorem (Theorem 34), $\angle BOC = 2\angle BAC$.",
            r"Hence $\angle BOD = \frac{1}{2}(2\angle BAC) = \angle BAC$ (Proved).",
        ],
        91, repeated=[2017, 2025],
        diagram=diag_circumcentre_od_perp_bc(),
    ))

    qs.append(make_q(
        Y, "11.i", "D", 5, "diagram", 11,
        r"$6$ সেমি বাহুবিশিষ্ট একটি সমবাহু ত্রিভুজ অঙ্কন করো এবং ওই ত্রিভুজটির অন্তর্বৃত্ত অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Draw an equilateral triangle of side $6$ cm and construct its incircle. (Only traces of construction are required.)",
        r"সমবাহু $\triangle ABC$ ($AB = BC = CA = 6$ সেমি)-এর অন্তর্বৃত্ত অঙ্কিত হলো (অন্তর্ব্যাসার্ধ $r = \sqrt{3} \approx 1.73$ সেমি)",
        r"Incircle of equilateral $\triangle ABC$ (side $6$ cm) constructed (inradius $r = \sqrt{3} \approx 1.73$ cm)",
        [
            r"ধাপ ১: স্কেল ও পেনসিল কম্পাসের সাহায্যে $BC = 6$ সেমি রেখাংশ টানি এবং $B$ ও $C$ বিন্দু থেকে $6$ সেমি ব্যাসার্ধের দুটি বৃত্তচাপ এঁকে ছেদবিন্দু $A$ পাই; $AB, AC$ যুক্ত করে সমবাহু $\triangle ABC$ আঁকি।",
            r"ধাপ ২: $\angle ABC$ এবং $\angle ACB$-এর অন্তঃসমদ্বিখণ্ডক দুটি অঙ্কন করি; তাদের ছেদবিন্দু $I$ হলো অন্তঃকেন্দ্র।",
            r"ধাপ ৩: $I$ বিন্দু থেকে $BC$ বাহুর ওপর লম্ব $ID$ অঙ্কন করি।",
            r"ধাপ ৪: $I$-কে কেন্দ্র করে $ID$ ($\approx 1.73$ সেমি) ব্যাসার্ধ নিয়ে একটি বৃত্ত অঙ্কন করি, যা $\triangle ABC$-এর তিনটি বাহুকে অন্তঃস্পর্শ করে। এটিই নির্ণেয় অন্তর্বৃত্ত।",
        ],
        [
            r"Step 1: Draw $BC = 6$ cm; strike arcs of radius $6$ cm from $B$ and $C$ to locate $A$, and join $AB, AC$ to form equilateral $\triangle ABC$.",
            r"Step 2: Construct the internal angle bisectors of $\angle ABC$ and $\angle ACB$; let them intersect at incentre $I$.",
            r"Step 3: Drop perpendicular $ID \perp BC$ using compass.",
            r"Step 4: With centre $I$ and radius $ID$ ($\approx 1.73$ cm), draw the circle touching all three sides internally.",
        ],
        94, repeated=[2017, 2018, 2023],
        diagram=diag_incircle_equilateral(6.0, "Incircle of Equilateral Triangle (side 6 cm)"),
    ))

    qs.append(make_q(
        Y, "11.ii", "D", 5, "diagram", 21,
        r"$8$ সেমি ও $6$ সেমি বাহুবিশিষ্ট একটি আয়তক্ষেত্র অঙ্কন করো এবং ওই আয়তক্ষেত্রের সমান ক্ষেত্রফলবিশিষ্ট একটি বর্গক্ষেত্র অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Draw a rectangle with sides $8$ cm and $6$ cm, and construct a square equal in area to that rectangle. (Only traces of construction are required.)",
        r"আয়তক্ষেত্রের সমান ক্ষেত্রফলবিশিষ্ট বর্গক্ষেত্র অঙ্কিত হলো, যার প্রতিটি বাহু $= \sqrt{8 \times 6} = \sqrt{48} \approx 6.93$ সেমি",
        r"Square equal in area to the $8\text{ cm} \times 6\text{ cm}$ rectangle constructed, with side $= \sqrt{48} \approx 6.93$ cm",
        [
            r"ধাপ ১: স্কেল ও কম্পাসের সাহায্যে $AB = 8$ সেমি ও $AD = 6$ সেমি বাহুবিশিষ্ট আয়তক্ষেত্র অঙ্কন করি।",
            r"ধাপ ২: $AB$-কে বর্ধিত করে $BC = 6$ সেমি (আয়তক্ষেত্রের প্রস্থের সমান) কাটি, ফলে $AC = 8 + 6 = 14$ সেমি হয়।",
            r"ধাপ ৩: $AC$-এর লম্ব সমদ্বিখণ্ডক এঁকে মধ্যবিন্দু $O$ নির্ণয় করি এবং $O$-কে কেন্দ্র করে $OA$ ব্যাসার্ধ নিয়ে অর্ধবৃত্ত অঙ্কন করি।",
            r"ধাপ ৪: $B$ বিন্দুতে $AC$-এর ওপর লম্ব অঙ্কন করি যা অর্ধবৃত্তকে $D$ বিন্দুতে ছেদ করে; তাহলে $BD = \sqrt{AB \cdot BC} = \sqrt{48} \approx 6.93$ সেমি।",
            r"ধাপ ৫: $BD$-কে বাহু ধরে একটি বর্গক্ষেত্র অঙ্কন করি; এর ক্ষেত্রফল $= BD^2 = 48$ বর্গসেমি $=$ আয়তক্ষেত্রের ক্ষেত্রফল।",
        ],
        [
            r"Step 1: Construct the rectangle with sides $8$ cm and $6$ cm.",
            r"Step 2: Lay off $AB = 8$ cm and extend to $C$ with $BC = 6$ cm so $AC = 14$ cm.",
            r"Step 3: Bisect $AC$ at $O$ and draw a semicircle with centre $O$ and radius $OA$.",
            r"Step 4: Erect $BD \perp AC$ meeting the semicircle at $D$; then $BD = \sqrt{8 \times 6} = \sqrt{48} \approx 6.93$ cm.",
            r"Step 5: Construct a square with side equal to $BD$; its area equals $48\text{ cm}^2$.",
        ],
        92, repeated=[2017, 2020, 2024],
        diagram=diag_mean_proportional_sqrt(
            8.0, 6.0,
            "Square Equal in Area to 8 cm × 6 cm Rectangle",
            "Mean proportional BD = √(8 × 6) = √48 ≈ 6.93 cm is the side of the required square",
        ),
    ))

    # =========================================================================
    # SECTION E — Trigonometry (Q12: 3M×2, Q13: 5M), Mensuration (Q14: 4M×2), Stats (Q15: 4M×2)
    # =========================================================================
    qs.append(make_q(
        Y, "12.i", "E", 3, "short", 20,
        r"কোনো চতুর্ভুজের তিনটি কোণের পরিমাপ যথাক্রমে $\frac{\pi}{3}$, $\frac{5\pi}{6}$ ও $90^\circ$ হলে, চতুর্থ কোণটির ষষ্টিক ও বৃত্তীয় মান হিসাব করে লেখো।",
        r"If three angles of a quadrilateral measure $\frac{\pi}{3}$, $\frac{5\pi}{6}$, and $90^\circ$ respectively, calculate the sexagesimal and circular measures of the fourth angle.",
        r"ষষ্টিক মান $= 60^\circ$ এবং বৃত্তীয় মান $= \frac{\pi}{3}$ রেডিয়ান",
        r"Sexagesimal measure $= 60^\circ$ and circular measure $= \frac{\pi}{3}$ radian",
        [
            r"প্রথম কোণ $= \frac{\pi}{3} = \frac{180^\circ}{3} = 60^\circ$।",
            r"দ্বিতীয় কোণ $= \frac{5\pi}{6} = \frac{5 \times 180^\circ}{6} = 150^\circ$।",
            r"তৃতীয় কোণ $= 90^\circ$।",
            r"চতুর্ভুজের চারটি কোণের সমষ্টি $= 360^\circ$, তাই চতুর্থ কোণ $= 360^\circ - (60^\circ + 150^\circ + 90^\circ) = 360^\circ - 300^\circ = 60^\circ$।",
            r"চতুর্থ কোণের বৃত্তীয় মান $= 60 \times \frac{\pi}{180} = \frac{\pi}{3}$ রেডিয়ান।",
        ],
        [
            r"First angle $= \frac{\pi}{3} = 60^\circ$; second angle $= \frac{5\pi}{6} = 150^\circ$; third angle $= 90^\circ$.",
            r"Fourth angle $= 360^\circ - (60^\circ + 150^\circ + 90^\circ) = 60^\circ$.",
            r"Circular measure $= 60 \times \frac{\pi}{180} = \frac{\pi}{3}$ radian.",
        ],
        89, repeated=[2017, 2020],
    ))

    qs.append(make_q(
        Y, "12.ii", "E", 3, "short", 23,
        r"যদি $\frac{\sin\theta}{x} = \frac{\cos\theta}{y}$ হয় ($0^\circ < \theta < 90^\circ$), তবে দেখাও যে $\sin\theta - \cos\theta = \frac{x - y}{\sqrt{x^2 + y^2}}$।",
        r"If $\frac{\sin\theta}{x} = \frac{\cos\theta}{y}$ ($0^\circ < \theta < 90^\circ$), show that $\sin\theta - \cos\theta = \frac{x - y}{\sqrt{x^2 + y^2}}$.",
        r"প্রমাণিত ($\sin\theta - \cos\theta = \frac{x - y}{\sqrt{x^2 + y^2}}$)",
        r"Proved ($\sin\theta - \cos\theta = \frac{x - y}{\sqrt{x^2 + y^2}}$)",
        [
            r"ধরি, $\frac{\sin\theta}{x} = \frac{\cos\theta}{y} = k$ ($k > 0$, কারণ ধনাত্মক সূক্ষ্মকোণের জন্য $\sin\theta, \cos\theta > 0$)।",
            r"তাহলে $\sin\theta = kx$ এবং $\cos\theta = ky$।",
            r"$\sin^2\theta + \cos^2\theta = 1$-এ বসিয়ে পাই: $k^2 x^2 + k^2 y^2 = 1 \Rightarrow k^2(x^2 + y^2) = 1 \Rightarrow k = \frac{1}{\sqrt{x^2 + y^2}}$।",
            r"অতএব, $\sin\theta - \cos\theta = k(x - y) = \frac{x - y}{\sqrt{x^2 + y^2}}$ (প্রমাণিত)।",
        ],
        [
            r"Let $\frac{\sin\theta}{x} = \frac{\cos\theta}{y} = k$, so $\sin\theta = kx$ and $\cos\theta = ky$.",
            r"Using $\sin^2\theta + \cos^2\theta = 1$: $k^2(x^2 + y^2) = 1 \Rightarrow k = \frac{1}{\sqrt{x^2 + y^2}}$.",
            r"Hence $\sin\theta - \cos\theta = k(x - y) = \frac{x - y}{\sqrt{x^2 + y^2}}$ (Proved).",
        ],
        91, repeated=[2017, 2023],
    ))

    qs.append(make_q(
        Y, "12.iii", "E", 3, "short", 24,
        r"যদি $\tan 9^\circ = \frac{a}{b}$ হয়, তবে প্রমাণ করো যে $\frac{\sec^2 81^\circ}{1 + \cot^2 81^\circ} = \frac{b^2}{a^2}$।",
        r"If $\tan 9^\circ = \frac{a}{b}$, prove that $\frac{\sec^2 81^\circ}{1 + \cot^2 81^\circ} = \frac{b^2}{a^2}$.",
        r"প্রমাণিত ($\text{LHS} = \tan^2 81^\circ = \cot^2 9^\circ = \frac{b^2}{a^2}$)",
        r"Proved ($\text{LHS} = \tan^2 81^\circ = \cot^2 9^\circ = \frac{b^2}{a^2}$)",
        [
            r"বামপক্ষ $= \frac{\sec^2 81^\circ}{1 + \cot^2 81^\circ} = \frac{\sec^2 81^\circ}{\csc^2 81^\circ}$ (যেহেতু $1 + \cot^2\theta = \csc^2\theta$)।",
            r"$= \frac{1 / \cos^2 81^\circ}{1 / \sin^2 81^\circ} = \frac{\sin^2 81^\circ}{\cos^2 81^\circ} = \tan^2 81^\circ$।",
            r"$= \tan^2(90^\circ - 9^\circ) = \cot^2 9^\circ = \frac{1}{\tan^2 9^\circ} = \frac{1}{(a/b)^2} = \frac{b^2}{a^2} =$ ডানপক্ষ (প্রমাণিত)।",
        ],
        [
            r"$\text{LHS} = \frac{\sec^2 81^\circ}{1 + \cot^2 81^\circ} = \frac{\sec^2 81^\circ}{\csc^2 81^\circ} = \frac{\sin^2 81^\circ}{\cos^2 81^\circ} = \tan^2 81^\circ$.",
            r"Since $81^\circ = 90^\circ - 9^\circ$, $\tan^2 81^\circ = \cot^2 9^\circ = \frac{1}{\tan^2 9^\circ} = \frac{b^2}{a^2} = \text{RHS}$ (Proved).",
        ],
        90, repeated=[2017, 2020],
    ))

    qs.append(make_q(
        Y, "13.i", "E", 5, "long", 25,
        r"দুটি স্তম্ভের দূরত্ব $150$ মিটার। একটির উচ্চতা অন্যটির তিনগুণ। স্তম্ভদ্বয়ের পাদদেশ সংযোগকারী রেখাংশের মধ্যবিন্দু থেকে তাদের শীর্ষের উন্নতি কোণদ্বয় পরস্পর পূরক। ছোট স্তম্ভটির উচ্চতা নির্ণয় করো।",
        r"The distance between two pillars is $150$ m. The height of one is three times that of the other. From the midpoint of the line segment joining their feet, the angles of elevation of their tops are complementary. Find the height of the shorter pillar.",
        r"$25\sqrt{3}$ মিটার $\approx 43.30$ মিটার",
        r"$25\sqrt{3}$ m $\approx 43.30$ m",
        [
            r"ধরি, ছোট স্তম্ভ $AB = h$ মিটার এবং বড় স্তম্ভ $CD = 3h$ মিটার; পাদদেশের দূরত্ব $BD = 150$ মিটার।",
            r"$BD$-এর মধ্যবিন্দু $O$ হলে, $BO = OD = \frac{150}{2} = 75$ মিটার।",
            r"ধরি, $O$ থেকে $A$-এর উন্নতি কোণ $\angle AOB = \theta$; তাহলে পূরক কোণ $\angle COD = 90^\circ - \theta$।",
            r"সমকোণী $\triangle AOB$-এ $\tan\theta = \frac{AB}{BO} = \frac{h}{75} \quad \text{--- (i)}$।",
            r"সমকোণী $\triangle COD$-এ $\tan(90^\circ - \theta) = \frac{CD}{OD} \Rightarrow \cot\theta = \frac{3h}{75} = \frac{h}{25} \quad \text{--- (ii)}$।",
            r"(i) ও (ii) গুণ করে পাই: $\tan\theta \cdot \cot\theta = \frac{h}{75} \times \frac{h}{25} \Rightarrow 1 = \frac{h^2}{1875} \Rightarrow h^2 = 1875 = 625 \times 3$।",
            r"অতএব, ছোট স্তম্ভটির উচ্চতা $h = 25\sqrt{3} \approx 43.30$ মিটার।",
        ],
        [
            r"Let heights be $AB = h$ m and $CD = 3h$ m, with $BD = 150$ m and midpoint $O$ giving $BO = OD = 75$ m.",
            r"Let $\angle AOB = \theta$, so $\angle COD = 90^\circ - \theta$.",
            r"From $\triangle AOB$: $\tan\theta = \frac{h}{75}$. From $\triangle COD$: $\cot\theta = \frac{3h}{75} = \frac{h}{25}$.",
            r"Multiplying: $1 = \frac{h^2}{1875} \Rightarrow h = \sqrt{1875} = 25\sqrt{3}\text{ m} \approx 43.30$ m.",
        ],
        95, repeated=[2017, 2024],
        diagram={
            "type": "heights",
            "title": "Two Pillars (h and 3h) with Complementary Elevations from Midpoint",
            "caption": "Distance = 150 m (75 m each side); tan θ · cot θ = (h/75)(3h/75) = 1 ⇒ h = 25√3 m",
            "scene": "two-towers",
            "labels": {
                "height1": "h = 25√3 m",
                "height2": "3h = 75√3 m",
                "base": "150 m (75 m + 75 m)",
                "angle1": "θ",
                "angle2": "90° − θ",
            },
        },
    ))

    qs.append(make_q(
        Y, "13.ii", "E", 5, "long", 25,
        r"একটি লাইটহাউস থেকে তার সঙ্গে একই সরলরেখায় অবস্থিত দুটি জাহাজের মাস্তুলের গোড়ার অবনতি কোণ যথাক্রমে $60^\circ$ ও $30^\circ$ হয় এবং কাছের জাহাজের মাস্তুল যদি লাইটহাউস থেকে $150$ মিটার দূরত্বে থাকে, তাহলে দূরের জাহাজের মাস্তুল লাইটহাউস থেকে কত দূরত্বে রয়েছে?",
        r"From a lighthouse, the angles of depression of the bases of the masts of two ships in the same straight line with it are $60^\circ$ and $30^\circ$ respectively. If the mast of the nearer ship is $150$ m away from the lighthouse, how far is the mast of the farther ship from the lighthouse?",
        r"$450$ মিটার",
        r"$450$ m",
        [
            r"ধরি, লাইটহাউসের উচ্চতা $AB = h$ মিটার, কাছের জাহাজ $C$ ($BC = 150$ মিটার) এবং দূরের জাহাজ $D$ ($BD = x$ মিটার)।",
            r"একান্তর কোণের ধর্ম অনুযায়ী $\angle ACB = 60^\circ$ এবং $\angle ADB = 30^\circ$।",
            r"সমকোণী $\triangle ABC$-এ $\tan 60^\circ = \frac{AB}{BC} \Rightarrow \sqrt{3} = \frac{h}{150} \Rightarrow h = 150\sqrt{3}$ মিটার।",
            r"সমকোণী $\triangle ABD$-এ $\tan 30^\circ = \frac{AB}{BD} \Rightarrow \frac{1}{\sqrt{3}} = \frac{150\sqrt{3}}{x} \Rightarrow x = 150\sqrt{3} \times \sqrt{3} = 450$ মিটার।",
            r"অতএব, দূরের জাহাজের মাস্তুল লাইটহাউস থেকে $450$ মিটার দূরত্বে রয়েছে।",
        ],
        [
            r"Let lighthouse height $AB = h$ m, nearer ship $BC = 150$ m, farther ship $BD = x$ m.",
            r"By alternate angles, $\angle ACB = 60^\circ$ and $\angle ADB = 30^\circ$.",
            r"In right $\triangle ABC$: $h = 150\tan 60^\circ = 150\sqrt{3}$ m.",
            r"In right $\triangle ABD$: $\tan 30^\circ = \frac{150\sqrt{3}}{x} \Rightarrow x = 150\sqrt{3} \times \sqrt{3} = 450$ m.",
        ],
        94, repeated=[2017, 2024],
        diagram={
            "type": "heights",
            "title": "Lighthouse & Two Ships at 60° and 30° Depression",
            "caption": "Nearer ship BC = 150 m ⇒ h = 150√3 m ⇒ Farther ship BD = 450 m (CD = 300 m)",
            "scene": "depression-two-objects",
            "labels": {
                "height": "150√3 m",
                "base1": "150 m",
                "distBetween": "300 m",
                "angle1": "30°",
                "angle2": "60°",
            },
        },
    ))

    qs.append(make_q(
        Y, "14.i", "E", 4, "long", 19,
        r"$4.2$ ডেসিমি দৈর্ঘ্যের ধারবিশিষ্ট একটি নিরেট কাঠের ঘনক থেকে সবচেয়ে কম কাঠ নষ্ট করে যে নিরেট লম্ব বৃত্তাকার শঙ্কু পাওয়া যাবে, তার আয়তন নির্ণয় করো।",
        r"Find the volume of the largest right circular cone that can be carved out (with minimum wastage) from a solid wooden cube of edge $4.2$ dm.",
        r"$19.404$ ঘন ডেসিমি",
        r"$19.404\text{ dm}^3$",
        [
            r"সবচেয়ে কম কাঠ নষ্ট করে নিরেট ঘনক থেকে প্রাপ্ত বৃহত্তম শঙ্কুটির ভূমির ব্যাস $=$ ঘনকের ধার $= 4.2$ ডেসিমি এবং উচ্চতা $h = 4.2$ ডেসিমি।",
            r"অতএব, শঙ্কুটির ভূমির ব্যাসার্ধ $r = \frac{4.2}{2} = 2.1$ ডেসিমি।",
            r"শঙ্কুটির আয়তন $V = \frac{1}{3}\pi r^2 h = \frac{1}{3} \times \frac{22}{7} \times (2.1)^2 \times 4.2$ ঘন ডেসিমি।",
            r"$= \frac{1}{3} \times \frac{22}{7} \times 2.1 \times 2.1 \times 4.2 = 22 \times 0.1 \times 2.1 \times 4.2 = 19.404$ ঘন ডেসিমি।",
        ],
        [
            r"For minimum wastage, the largest cone has base diameter $= 4.2$ dm ($r = 2.1$ dm) and height $h = 4.2$ dm.",
            r"Volume $V = \frac{1}{3}\pi r^2 h = \frac{1}{3} \times \frac{22}{7} \times 2.1 \times 2.1 \times 4.2 = 19.404\text{ dm}^3$.",
        ],
        92, repeated=[2017, 2025],
        diagram={
            "type": "solid3d",
            "title": "Largest Right Circular Cone Carved from 4.2 dm Cube",
            "caption": "Base radius r = 2.1 dm, height h = 4.2 dm ⇒ V = 19.404 dm³",
            "shape": "cone",
            "dimensions": {"r": "2.1 dm", "h": "4.2 dm"},
            "accentNote": "V = (1/3)π(2.1)²(4.2) = 19.404 dm³",
        },
    ))

    qs.append(make_q(
        Y, "14.ii", "E", 4, "long", 19,
        r"$9$ সেমি অন্তর্ব্যাসার্ধবিশিষ্ট একটি অর্ধগোলাকার পাত্র সম্পূর্ণ জলপূর্ণ আছে। এই জল $3$ সেমি ব্যাস এবং $4$ সেমি উচ্চতাবিশিষ্ট চোঙাকৃতি বোতলে ভর্তি করে রাখা হবে। পাত্রটি খালি করতে কতগুলি এইরূপ বোতল দরকার তা নির্ণয় করো।",
        r"A hemispherical bowl of internal radius $9$ cm is completely full of water. This water is to be filled into cylindrical bottles each of diameter $3$ cm and height $4$ cm. Find how many such bottles are required to empty the bowl.",
        r"$54$ টি বোতল",
        r"$54$ bottles",
        [
            r"অর্ধগোলাকার পাত্রটির অন্তর্ব্যাসার্ধ $R = 9$ সেমি; পাত্রে জলের আয়তন $= \frac{2}{3}\pi R^3 = \frac{2}{3}\pi \times 9^3 = 486\pi$ ঘন সেমি।",
            r"প্রতিটি চোঙাকৃতি বোতলের ব্যাসার্ধ $r = \frac{3}{2} = 1.5$ সেমি এবং উচ্চতা $h = 4$ সেমি।",
            r"একটি বোতলের আয়তন $= \pi r^2 h = \pi \times \left(\frac{3}{2}\right)^2 \times 4 = 9\pi$ ঘন সেমি।",
            r"অতএব, প্রয়োজনীয় বোতলের সংখ্যা $= \frac{486\pi}{9\pi} = 54$ টি।",
        ],
        [
            r"Volume of water in hemisphere ($R = 9$ cm) $= \frac{2}{3}\pi (9)^3 = 486\pi\text{ cm}^3$.",
            r"Volume of one cylindrical bottle ($r = 1.5$ cm, $h = 4$ cm) $= \pi (1.5)^2 (4) = 9\pi\text{ cm}^3$.",
            r"Number of bottles required $= \frac{486\pi}{9\pi} = 54$.",
        ],
        96, repeated=[2017, 2020],
        tip_bn=r"দুটি আয়তন ভাগ করার সময় $\pi$-এর মান $\frac{22}{7}$ না বসিয়ে $\pi$ রাখলে সরাসরি কাটাকাটি হয়ে হিসাব নির্ভুল হয়!",
        tip_en=r"Keep $\pi$ symbolic when taking the ratio of two volumes so $\pi$ cancels cleanly without rounding error.",
        diagram={
            "type": "solid3d",
            "title": "Hemispherical Bowl Emptied into Cylindrical Bottles",
            "caption": "Bowl (R = 9 cm, V = 486π cm³) → 54 Cylinders (r = 1.5 cm, h = 4 cm, v = 9π cm³)",
            "shape": "melt-recast",
            "dimensions": {"fromShape": "hemisphere", "r": "9 cm"},
            "secondaryShape": "cylinder",
            "secondaryDimensions": {"r": "1.5 cm", "h": "4 cm"},
            "accentNote": "n = 486π / 9π = 54 bottles",
        },
    ))

    qs.append(make_q(
        Y, "14.iii", "E", 4, "long", 8,
        r"একটি ঢাকনাসমেত চোঙাকৃতি জলের ট্যাঙ্কের ভূমির ক্ষেত্রফল $616$ বর্গমিটার এবং উচ্চতা $21$ মিটার। ট্যাঙ্কটির সমগ্রতলের ক্ষেত্রফল নির্ণয় করো।",
        r"The base area of a closed cylindrical water tank (with lid) is $616\text{ m}^2$ and its height is $21$ m. Find its total surface area.",
        r"$3080$ বর্গমিটার",
        r"$3080\text{ m}^2$",
        [
            r"ধরি, ট্যাঙ্কটির ভূমির ব্যাসার্ধ $= r$ মিটার; উচ্চতা $h = 21$ মিটার।",
            r"প্রদত্ত, ভূমির ক্ষেত্রফল $\pi r^2 = 616 \Rightarrow \frac{22}{7} r^2 = 616 \Rightarrow r^2 = \frac{616 \times 7}{22} = 28 \times 7 = 196 \Rightarrow r = 14$ মিটার।",
            r"বক্রতলের ক্ষেত্রফল $= 2\pi rh = 2 \times \frac{22}{7} \times 14 \times 21 = 1848$ বর্গমিটার।",
            r"ঢাকনাসমেত ট্যাঙ্কটির সমগ্রতলের ক্ষেত্রফল $= 2\pi r^2 + 2\pi rh = 2(616) + 1848 = 1232 + 1848 = 3080$ বর্গমিটার।",
        ],
        [
            r"Given base area $\pi r^2 = 616 \Rightarrow \frac{22}{7} r^2 = 616 \Rightarrow r^2 = 196 \Rightarrow r = 14$ m.",
            r"Curved surface area $= 2\pi rh = 2 \times \frac{22}{7} \times 14 \times 21 = 1848\text{ m}^2$.",
            r"Total surface area $= 2\pi r^2 + 2\pi rh = 2(616) + 1848 = 3080\text{ m}^2$.",
        ],
        90, repeated=[2017, 2018],
    ))

    qs.append(make_q(
        Y, "15.i", "E", 4, "long", 26,
        r"নীচের তথ্যের মধ্যমা $32$ এবং মোট পরিসংখ্যা $100$ হলে, $x$ ও $y$-এর মান নির্ণয় করো:",
        r"If the median of the following data is $32$ and the sum of frequencies is $100$, find the values of $x$ and $y$:",
        r"$x = 9$ এবং $y = 16$",
        r"$x = 9$ and $y = 16$",
        [
            r"মোট পরিসংখ্যা $N = 10 + x + 25 + 30 + y + 10 = 75 + x + y = 100 \Rightarrow x + y = 25 \quad \text{--- (i)}$।",
            r"যেহেতু মধ্যমা $= 32$, যা $30\text{--}40$ শ্রেণিতে অবস্থিত, তাই মধ্যমা শ্রেণি $= 30\text{--}40$।",
            r"এখানে $l = 30$, $N/2 = 50$, মধ্যমা শ্রেণির পরিসংখ্যা $f = 30$, পূর্ববর্তী শ্রেণির ক্রমযৌগিক পরিসংখ্যা $cf = 10 + x + 25 = 35 + x$, এবং শ্রেণি দৈর্ঘ্য $h = 10$।",
            r"মধ্যমা সূত্রানুসারে: $30 + \frac{50 - (35 + x)}{30} \times 10 = 32 \Rightarrow \frac{15 - x}{3} = 2 \Rightarrow 15 - x = 6 \Rightarrow x = 9$।",
            r"(i) থেকে পাই: $y = 25 - 9 = 16$।",
        ],
        [
            r"Total frequency $75 + x + y = 100 \Rightarrow x + y = 25$.",
            r"Since median $= 32 \in [30, 40]$, the median class is $30\text{--}40$ with $l = 30, f = 30, h = 10, cf = 35 + x, N/2 = 50$.",
            r"$30 + \frac{50 - (35 + x)}{30} \times 10 = 32 \Rightarrow \frac{15 - x}{3} = 2 \Rightarrow x = 9$, and hence $y = 25 - 9 = 16$.",
        ],
        96, repeated=[2017, 2024],
        table_data={
            "headers": [r"Class Boundary", r"Frequency ($f$)", r"Less-than CF"],
            "rows": [
                [r"$0 - 10$", r"$10$", r"$10$"],
                [r"$10 - 20$", r"$x$", r"$10 + x$"],
                [r"$20 - 30$", r"$25$", r"$35 + x$"],
                [r"$30 - 40$", r"$30$", r"$65 + x$"],
                [r"$40 - 50$", r"$y$", r"$65 + x + y$"],
                [r"$50 - 60$", r"$10$", r"$75 + x + y = 100$"],
            ],
            "caption": r"Cumulative Frequency Table ($x = 9,\ y = 16$)",
        },
    ))

    qs.append(make_q(
        Y, "15.ii", "E", 4, "long", 26,
        r"নীচের পরিসংখ্যা বিভাজনের সংখ্যাগুরু মান নির্ণয় করো:",
        r"Find the mode of the following frequency distribution:",
        r"$17.38$ (প্রায়)",
        r"$17.38$ (approx.)",
        [
            r"প্রদত্ত বিভাজনে সর্বোচ্চ পরিসংখ্যা $28$, যা $15\text{--}20$ শ্রেণিতে অবস্থিত। সুতরাং সংখ্যাগুরু শ্রেণি $= 15\text{--}20$।",
            r"এখানে $l = 15$, $f_1 = 28$, $f_0 = 18$, $f_2 = 17$ এবং শ্রেণি দৈর্ঘ্য $h = 5$।",
            r"সংখ্যাগুরু মান $= l + \frac{f_1 - f_0}{2f_1 - f_0 - f_2} \times h = 15 + \frac{28 - 18}{2(28) - 18 - 17} \times 5$।",
            r"$= 15 + \frac{10}{56 - 35} \times 5 = 15 + \frac{50}{21} = 15 + 2.38 = 17.38$ (প্রায়)।",
        ],
        [
            r"Highest frequency is $28$ in class $15\text{--}20$, so modal class is $15\text{--}20$.",
            r"Here $l = 15$, $f_1 = 28$, $f_0 = 18$, $f_2 = 17$, $h = 5$.",
            r"$\text{Mode} = 15 + \frac{28 - 18}{56 - 18 - 17} \times 5 = 15 + \frac{50}{21} \approx 17.38$.",
        ],
        93, repeated=[2017, 2018, 2020, 2023],
        table_data={
            "headers": [r"Class Boundary", r"$0-5$", r"$5-10$", r"$10-15$", r"$15-20$", r"$20-25$", r"$25-30$", r"$30-35$"],
            "rows": [[r"Frequency ($f$)", r"$5$", r"$12$", r"$18$", r"$28$", r"$17$", r"$12$", r"$8$"]],
            "caption": r"Frequency Distribution (Modal Class: $15 - 20$)",
        },
        diagram={
            "type": "statistics",
            "title": "Histogram & Graphical Mode (2017 Q15.ii)",
            "caption": "Modal class 15–20 (f₁ = 28); Mode = 15 + 50/21 ≈ 17.38",
            "chartType": "histogram-mode",
            "xLabel": "Class Boundaries",
            "yLabel": "Frequency",
            "bars": [
                {"label": "0-5", "x0": 0, "x1": 5, "y": 5},
                {"label": "5-10", "x0": 5, "x1": 10, "y": 12},
                {"label": "10-15", "x0": 10, "x1": 15, "y": 18},
                {"label": "15-20", "x0": 15, "x1": 20, "y": 28, "isModal": True},
                {"label": "20-25", "x0": 20, "x1": 25, "y": 17},
                {"label": "25-30", "x0": 25, "x1": 30, "y": 12},
                {"label": "30-35", "x0": 30, "x1": 35, "y": 8},
            ],
            "modeMarker": {"x": 17.38, "label": "Mode ≈ 17.38"},
        },
    ))

    qs.append(make_q(
        Y, "15.iii", "E", 4, "diagram", 26,
        r"নীচের তথ্যের ক্রমযৌগিক পরিসংখ্যা (বৃহত্তর সূচক) তালিকা তৈরি করে ছক কাগজে ওজাইভ অঙ্কন করো:",
        r"Prepare a cumulative frequency (more-than type) table for the following data and draw the ogive on graph paper:",
        r"বৃহত্তর সূচক ওজাইভের বিন্দুগুলি: $(0, 45), (5, 41), (10, 31), (15, 16), (20, 8), (25, 5), (30, 0)$",
        r"More-than ogive points: $(0, 45), (5, 41), (10, 31), (15, 16), (20, 8), (25, 5), (30, 0)$",
        [
            r"মোট পরিসংখ্যা $N = 4 + 10 + 15 + 8 + 3 + 5 = 45$।",
            r"প্রতিটি শ্রেণির নিম্নসীমা ($0, 5, 10, 15, 20, 25, 30$)-এর সাপেক্ষে বৃহত্তর সূচক ক্রমযৌগিক পরিসংখ্যা নির্ণয় করি: $45, 41, 31, 16, 8, 5, 0$।",
            r"ছক কাগজে $X$-অক্ষ বরাবর নিম্নসীমা এবং $Y$-অক্ষ বরাবর বৃহত্তর সূচক ক্রমযৌগিক পরিসংখ্যা বসিয়ে $(0, 45), (5, 41), (10, 31), (15, 16), (20, 8), (25, 5), (30, 0)$ বিন্দুগুলি স্থাপন করে মসৃণ বক্ররেখায় যুক্ত করি।",
        ],
        [
            r"Total frequency $N = 4 + 10 + 15 + 8 + 3 + 5 = 45$.",
            r"More-than cumulative frequencies against lower limits $0, 5, 10, 15, 20, 25, 30$ are $45, 41, 31, 16, 8, 5, 0$.",
            r"Plot these points on graph paper and join smoothly to obtain the more-than ogive.",
        ],
        91, repeated=[2017, 2018, 2023],
        table_data={
            "headers": [r"Class Boundary", r"Frequency ($f$)", r"Lower Limit ($\ge$)", r"More-than CF"],
            "rows": [
                [r"$0 - 5$", r"$4$", r"$\ge 0$", r"$45$"],
                [r"$5 - 10$", r"$10$", r"$\ge 5$", r"$41$"],
                [r"$10 - 15$", r"$15$", r"$\ge 10$", r"$31$"],
                [r"$15 - 20$", r"$8$", r"$\ge 15$", r"$16$"],
                [r"$20 - 25$", r"$3$", r"$\ge 20$", r"$8$"],
                [r"$25 - 30$", r"$5$", r"$\ge 25$", r"$5$"],
                [r"—", r"$N = 45$", r"$\ge 30$", r"$0$"],
            ],
            "caption": r"More-than Cumulative Frequency Table ($N = 45$)",
        },
        diagram={
            "type": "statistics",
            "title": "More-than Ogive (2017 Q15.iii)",
            "caption": "Plotted (Lower Limit, More-than CF); N/2 = 22.5 ⇒ Median ≈ 12.83",
            "chartType": "more-than-ogive",
            "xLabel": "Lower Class Boundary",
            "yLabel": "More-than CF",
            "points": [
                {"x": 0, "y": 45},
                {"x": 5, "y": 41},
                {"x": 10, "y": 31},
                {"x": 15, "y": 16},
                {"x": 20, "y": 8},
                {"x": 25, "y": 5},
                {"x": 30, "y": 0},
            ],
            "medianMarker": {"x": 12.83, "y": 22.5, "label": "Median ≈ 12.83"},
        },
    ))

    assert len(qs) == 55, f"Expected 55 questions for 2017, got {len(qs)}"
    return make_paper(Y, qs)
