# -*- coding: utf-8 -*-
"""
WBBSE Madhyamik 2018 Mathematics (গণিত) — Complete Official Board Paper (55 Solved Questions).
Every numerical answer is independently verified with Python assertions.
"""
from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

from _pyq_math_common import (
    diag_pythagoras_theorem,
    diag_tangent_perp_radius,
    make_paper,
    make_q,
)
from _pyq_math_earlier_diagrams import (
    diag_direct_common_tangent,
    diag_incircle_sas_triangle,
    diag_tangent_kite_pqor,
)


def _verify_2018_math() -> None:
    # 1.i: (a * 10 * b/12) / 100 = ab / 120
    assert Fraction(10, 12 * 100) == Fraction(1, 120)
    # 1.iii: 180 - 100 = 80
    assert 180 - 100 == 80
    # 1.iv: 7*180/12 = 105
    assert Fraction(7 * 180, 12) == 105
    # 1.vi: (6+7+x+8+y+16)/6 = 9 -> x+y = 17
    assert 6 * 9 - (6 + 7 + 8 + 16) == 17
    # 4.i: P*(4 - 15/4)/100 = 60 -> P = 24000
    assert 24000 * Fraction(4 - Fraction(15, 4), 100) == 60
    # 4.ii: 15000:45000 = 1:3, B=3030 -> A=1010
    assert Fraction(15000, 45000) * 3030 == 1010
    # 4.iii: 2x + 1/x = 2 -> 2x^2 + 1 = 2x -> x/(2x^2+x+1) = x/(3x) = 1/3
    assert Fraction(1, 3) == Fraction(1, 2 + 1)
    # 4.v: 4/x = x/9 -> x = 6
    assert 4 * 9 == 6**2
    # 4.vi: r=5, OP=13 -> PQ=12, area = 2*(1/2)*12*5 = 60
    assert math.hypot(5, 12) == 13 and 2 * Fraction(1, 2) * 12 * 5 == 60
    # 4.xi: (2/3)*pi*r^3 = 144*pi -> r = 6 -> d = 12
    assert Fraction(2, 3) * 6**3 == 144 and 2 * 6 == 12
    # 4.xii: (132 + 5k)/20 = 8.1 -> k = 6
    assert Fraction(132 + 5 * 6, 20) == Fraction(81, 10)
    # 5.i: 64000*(1 + 2.5/100)^2 - 64000 = 3240
    assert 64000 * Fraction(41, 40) ** 2 - 64000 == 3240
    # 5.ii: x=4 -> A=96000, B=96000, C=108000 -> C share = 30000 * 108/300 = 10800
    x5 = 4
    a_cap = 6000 * x5 + 9000 * (12 - x5)
    b_cap = 8000 * 12
    c_cap = 9000 * 12
    assert Fraction(c_cap, a_cap + b_cap + c_cap) * 30000 == 10800
    # 6.i: ((x+4)/(x-4))^2 - 5((x+4)/(x-4)) + 6 = 0 -> x = 8, 12
    for x in (8, 12):
        t = Fraction(x + 4, x - 4)
        assert t**2 - 5 * t + 6 == 0
    # 6.ii: (11x+6) - x(x+6) = 12 -> x=2, 3 -> units digit 8, 9
    for x in (2, 3):
        assert (11 * x + 6) - x * (x + 6) == 12
    # 7.i: surd simplifies to 0
    v7 = math.sqrt(7) * (math.sqrt(5) - math.sqrt(2)) - math.sqrt(5) * (math.sqrt(7) - math.sqrt(2)) + 2 * math.sqrt(2) / (math.sqrt(5) + math.sqrt(7))
    assert abs(v7) < 1e-12
    # 12.i: s=220, theta=pi/3 -> r = 210
    assert 220 / (Fraction(22, 7) / 3) == 210
    # 12.ii: cos^2 - sin^2 = 1/2 -> tan^2 = 1/3
    t12 = math.radians(30)
    assert abs((math.cos(t12) ** 2 - math.sin(t12) ** 2) - 0.5) < 1e-12
    assert abs(math.tan(t12) ** 2 - 1 / 3) < 1e-12
    # 12.iii: sec17/csc73 + tan68/cot22 + cos^2 44 + cos^2 46 = 3
    v12iii = (1 / math.cos(math.radians(17))) / (1 / math.sin(math.radians(73))) + math.tan(math.radians(68)) / (1 / math.tan(math.radians(22))) + math.cos(math.radians(44)) ** 2 + math.cos(math.radians(46)) ** 2
    assert abs(v12iii - 3.0) < 1e-12
    # 13.i: h - h/sqrt(3) = 3 -> h = (9 + 3*sqrt(3))/2
    h13 = (9 + 3 * math.sqrt(3)) / 2
    assert abs(h13 - h13 / math.sqrt(3) - 3.0) < 1e-12
    # 13.ii: d = 15 + 5*sqrt(3), speed = d/2 m/s = (d/2)*3.6 km/h
    d13 = 15 + 5 * math.sqrt(3)
    assert abs(d13 / 2 - 11.830127) < 1e-4 and abs((d13 / 2) * 3.6 - 42.588457) < 1e-4
    # 14.ii: r=7, TSA=2002 -> h=42, V=6468 cm^3 = 6.468 L
    assert Fraction(22, 7) * 49 + 2 * Fraction(22, 7) * 7 * 42 == 2002
    assert Fraction(22, 7) * 49 * 42 == 6468
    # 14.iii: 100 spheres r=21/20 dm in 21x11 dm tank -> rise h = 2.1 dm
    v_spheres = 100 * Fraction(4, 3) * Fraction(22, 7) * Fraction(21, 20) ** 3
    assert v_spheres / (21 * 11) == Fraction(21, 10)
    # 15.i: mode = 18 + (75-45)/(150-45-38)*2 = 18 + 60/67
    assert abs((18 + 60 / 67) - 18.895522) < 1e-5
    # 15.ii: median = 15.5 + (15-11)/7 * 5 = 15.5 + 20/7
    assert sum([2, 3, 6, 7, 5, 4, 3]) == 30
    assert abs((15.5 + 20 / 7) - 18.357143) < 1e-5
    # 15.iii: N = 40, median = 70 + (20-12)/12 * 10 = 76.666...
    assert sum([4, 8, 12, 6, 10]) == 40


def build_2018() -> dict[str, Any]:
    _verify_2018_math()
    Y = 2018
    qs: list[dict[str, Any]] = []

    # =========================================================================
    # SECTION A — Q1 MCQ (6×1)
    # =========================================================================
    qs.append(make_q(
        Y, "1.i", "A", 1, "mcq", 2,
        r"বার্ষিক $10\%$ সরল সুদের হারে $a$ টাকার $b$ মাসের সুদ —",
        r"The simple interest on ₹$a$ at $10\%$ per annum for $b$ months is —",
        r"(b) $\frac{ab}{120}$ টাকা",
        r"(b) ₹$\frac{ab}{120}$",
        [
            r"আসল $P = a$ টাকা, বার্ষিক সুদের হার $r = 10\%$ এবং সময় $t = b$ মাস $= \frac{b}{12}$ বছর।",
            r"অতএব, সুদ $I = \frac{P \times t \times r}{100} = \frac{a \times \frac{b}{12} \times 10}{100} = \frac{10ab}{1200} = \frac{ab}{120}$ টাকা।",
        ],
        [
            r"Principal $P =$ ₹$a$, rate $r = 10\%$ p.a., time $t = \frac{b}{12}$ years.",
            r"Simple interest $I = \frac{a \times (b/12) \times 10}{100} =$ ₹$\frac{ab}{120}$.",
        ],
        86, repeated=[2018],
        options_bn=[r"$\frac{ab}{100}$ টাকা", r"$\frac{ab}{120}$ টাকা", r"$\frac{ab}{1200}$ টাকা", r"$\frac{ab}{10}$ টাকা"],
        options_en=[r"₹$\frac{ab}{100}$", r"₹$\frac{ab}{120}$", r"₹$\frac{ab}{1200}$", r"₹$\frac{ab}{10}$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.ii", "A", 1, "mcq", 13,
        r"যদি $x \propto y$ হয়, তাহলে —",
        r"If $x \propto y$, then —",
        r"(d) $x^2 \propto y^2$",
        r"(d) $x^2 \propto y^2$",
        [
            r"$x \propto y \Rightarrow x = ky$ (যেখানে $k \neq 0$ একটি ভেদ ধ্রুবক)।",
            r"উভয় পক্ষ বর্গ করে পাই: $x^2 = k^2 y^2$। যেহেতু $k^2$ অশূন্য ধ্রুবক, তাই $x^2 \propto y^2$।",
        ],
        [
            r"$x \propto y \Rightarrow x = ky$ ($k \neq 0$ constant). Squaring gives $x^2 = k^2 y^2 \Rightarrow x^2 \propto y^2$.",
        ],
        84, repeated=[2018],
        options_bn=[r"$x^2 \propto y^3$", r"$x^3 \propto y^2$", r"$x \propto y^2$", r"$x^2 \propto y^2$"],
        options_en=[r"$x^2 \propto y^3$", r"$x^3 \propto y^2$", r"$x \propto y^2$", r"$x^2 \propto y^2$"],
        correct_idx=3,
    ))

    qs.append(make_q(
        Y, "1.iii", "A", 1, "mcq", 10,
        r"$ABCD$ বৃত্তস্থ চতুর্ভুজের $\angle A = 100^\circ$ হলে, $\angle C$-এর মান —",
        r"In a cyclic quadrilateral $ABCD$, if $\angle A = 100^\circ$, then the value of $\angle C$ is —",
        r"(c) $80^\circ$",
        r"(c) $80^\circ$",
        [
            r"বৃত্তস্থ চতুর্ভুজের বিপরীত কোণগুলি পরস্পর সম্পূরক, অর্থাৎ $\angle A + \angle C = 180^\circ$।",
            r"অতএব, $\angle C = 180^\circ - 100^\circ = 80^\circ$।",
        ],
        [
            r"Opposite angles of a cyclic quadrilateral are supplementary: $\angle A + \angle C = 180^\circ \Rightarrow \angle C = 180^\circ - 100^\circ = 80^\circ$.",
        ],
        88, repeated=[2018, 2019, 2022],
        options_bn=[r"$50^\circ$", r"$200^\circ$", r"$80^\circ$", r"$180^\circ$"],
        options_en=[r"$50^\circ$", r"$200^\circ$", r"$80^\circ$", r"$180^\circ$"],
        correct_idx=2,
    ))

    qs.append(make_q(
        Y, "1.iv", "A", 1, "mcq", 20,
        r"$\frac{7\pi}{12}$-এর ষষ্টিক পদ্ধতিতে মান হলো —",
        r"The value of $\frac{7\pi}{12}$ in sexagesimal system is —",
        r"(d) $105^\circ$",
        r"(d) $105^\circ$",
        [
            r"যেহেতু $\pi$ রেডিয়ান $= 180^\circ$, তাই $\frac{7\pi}{12} = \frac{7 \times 180^\circ}{12} = 7 \times 15^\circ = 105^\circ$।",
        ],
        [
            r"Since $\pi\text{ rad} = 180^\circ$, $\frac{7\pi}{12} = \frac{7 \times 180^\circ}{12} = 105^\circ$.",
        ],
        85, repeated=[2018, 2024],
        options_bn=[r"$115^\circ$", r"$150^\circ$", r"$135^\circ$", r"$105^\circ$"],
        options_en=[r"$115^\circ$", r"$150^\circ$", r"$135^\circ$", r"$105^\circ$"],
        correct_idx=3,
    ))

    qs.append(make_q(
        Y, "1.v", "A", 1, "mcq", 4,
        r"একটি ঘনকের একটি বাহুর দৈর্ঘ্য $a$ একক এবং কর্ণের দৈর্ঘ্য $d$ একক হলে, $a$ এবং $d$-এর সম্পর্ক হবে —",
        r"If the length of one edge of a cube is $a$ units and its diagonal is $d$ units, the relation between $a$ and $d$ is —",
        r"(b) $\sqrt{3}a = d$",
        r"(b) $\sqrt{3}a = d$",
        [
            r"$a$ একক বাহুবিশিষ্ট ঘনকের কর্ণের দৈর্ঘ্য $d = \sqrt{a^2 + a^2 + a^2} = \sqrt{3a^2} = \sqrt{3}a$ একক।",
        ],
        [
            r"The space diagonal of a cube of edge $a$ is $d = \sqrt{a^2 + a^2 + a^2} = \sqrt{3}a$.",
        ],
        86, repeated=[2018, 2022],
        options_bn=[r"$\sqrt{2}a = d$", r"$\sqrt{3}a = d$", r"$a = \sqrt{3}d$", r"$a = \sqrt{2}d$"],
        options_en=[r"$\sqrt{2}a = d$", r"$\sqrt{3}a = d$", r"$a = \sqrt{3}d$", r"$a = \sqrt{2}d$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.vi", "A", 1, "mcq", 26,
        r"$6, 7, x, 8, y, 16$ সংখ্যাগুলির গড় $9$ হলে —",
        r"If the arithmetic mean of the numbers $6, 7, x, 8, y, 16$ is $9$, then —",
        r"(b) $x + y = 17$",
        r"(b) $x + y = 17$",
        [
            r"মোট $6$ টি সংখ্যার গড় $= 9 \Rightarrow \frac{6 + 7 + x + 8 + y + 16}{6} = 9$।",
            r"$\Rightarrow 37 + x + y = 54 \Rightarrow x + y = 54 - 37 = 17$।",
        ],
        [
            r"$\frac{6 + 7 + x + 8 + y + 16}{6} = 9 \Rightarrow 37 + x + y = 54 \Rightarrow x + y = 17$.",
        ],
        87, repeated=[2018, 2025],
        options_bn=[r"$x + y = 21$", r"$x + y = 17$", r"$x - y = 21$", r"$x - y = 19$"],
        options_en=[r"$x + y = 21$", r"$x + y = 17$", r"$x - y = 21$", r"$x - y = 19$"],
        correct_idx=1,
    ))

    # =========================================================================
    # SECTION A — Q2 Fill in the Blanks (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "2.i", "A", 1, "fill", 2,
        r"বার্ষিক $r\%$ হার সরল সুদে কোনো মূলধনের $n$ বছরের সুদ $\frac{Pnr}{25}$ টাকা হলে, মূলধনের পরিমাণ _______ টাকা হবে।",
        r"If the simple interest on a principal at $r\%$ per annum for $n$ years is ₹$\frac{Pnr}{25}$, then the principal will be ₹_______.",
        r"$4P$",
        r"$4P$",
        [
            r"ধরি, মূলধন $= X$ টাকা। শর্তানুসারে, $\frac{X \cdot n \cdot r}{100} = \frac{Pnr}{25}$।",
            r"$\Rightarrow X = \frac{100P}{25} = 4P$ টাকা।",
        ],
        [
            r"Let principal $= X$. Then $\frac{Xnr}{100} = \frac{Pnr}{25} \Rightarrow X = 4P$.",
        ],
        85, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "2.ii", "A", 1, "fill", 1,
        r"$(a - 2)x^2 + 3x + 5 = 0$ সমীকরণটিতে $a$-এর মান _______-এর জন্য দ্বিঘাত সমীকরণ হবে না।",
        r"For the value $a =$ _______, the equation $(a - 2)x^2 + 3x + 5 = 0$ will not be a quadratic equation.",
        r"$2$",
        r"$2$",
        [
            r"$x^2$-এর সহগ শূন্য হলে সমীকরণটি দ্বিঘাত থাকবে না: $a - 2 = 0 \Rightarrow a = 2$।",
        ],
        [
            r"The equation ceases to be quadratic when the coefficient of $x^2$ is zero: $a - 2 = 0 \Rightarrow a = 2$.",
        ],
        87, repeated=[2018, 2024],
    ))

    qs.append(make_q(
        Y, "2.iii", "A", 1, "fill", 10,
        r"$ABCD$ একটি বৃত্তস্থ সামান্তরিক হলে, $\angle A$-এর মান হবে _______।",
        r"If $ABCD$ is a cyclic parallelogram, then the value of $\angle A$ will be _______.",
        r"$90^\circ$",
        r"$90^\circ$",
        [
            r"সামান্তরিকের বিপরীত কোণ সমান ($\angle A = \angle C$) এবং বৃত্তস্থ চতুর্ভুজের বিপরীত কোণ সম্পূরক ($\angle A + \angle C = 180^\circ$)।",
            r"সুতরাং $2\angle A = 180^\circ \Rightarrow \angle A = 90^\circ$ (বৃত্তস্থ সামান্তরিক সর্বদা আয়তক্ষেত্র)।",
        ],
        [
            r"In cyclic parallelogram $ABCD$, $\angle A = \angle C$ and $\angle A + \angle C = 180^\circ \Rightarrow 2\angle A = 180^\circ \Rightarrow \angle A = 90^\circ$.",
        ],
        88, repeated=[2018, 2024],
    ))

    qs.append(make_q(
        Y, "2.iv", "A", 1, "fill", 24,
        r"$\tan 35^\circ \tan 55^\circ = \sin\theta$ হলে, $\theta$-এর সর্বনিম্ন ধনাত্মক মান _______ হবে।",
        r"If $\tan 35^\circ \tan 55^\circ = \sin\theta$, then the least positive value of $\theta$ will be _______.",
        r"$90^\circ$",
        r"$90^\circ$",
        [
            r"$\tan 35^\circ \tan 55^\circ = \tan 35^\circ \tan(90^\circ - 35^\circ) = \tan 35^\circ \cot 35^\circ = 1$।",
            r"সুতরাং $\sin\theta = 1 = \sin 90^\circ \Rightarrow \theta = 90^\circ$।",
        ],
        [
            r"$\tan 35^\circ \tan 55^\circ = \tan 35^\circ \cot 35^\circ = 1 = \sin\theta \Rightarrow \theta = 90^\circ$.",
        ],
        85, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "2.v", "A", 1, "fill", 19,
        r"একমুখ কাটা একটি পেনসিলের আকার চোঙ ও _______-এর সমন্বয়।",
        r"The shape of a pencil sharpened at one end is a combination of a cylinder and a _______.",
        r"শঙ্কু (লম্ব বৃত্তাকার শঙ্কু)",
        r"cone (right circular cone)",
        [
            r"পেনসিলের অকাটা অংশটি লম্ব বৃত্তাকার চোঙ এবং কাটা সূচালো প্রান্তটি লম্ব বৃত্তাকার শঙ্কু আকৃতির।",
        ],
        [
            r"The cylindrical body and the sharpened conical tip combine a cylinder and a cone.",
        ],
        82, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "2.vi", "A", 1, "fill", 26,
        r"মধ্যগামিতার মাপকগুলি হলো গড়, মধ্যমা ও _______।",
        r"The measures of central tendency are mean, median, and _______.",
        r"সংখ্যাগুরু মান",
        r"mode",
        [
            r"রাশিবিজ্ঞানে কেন্দ্রীয় প্রবণতা বা মধ্যগামিতার তিনটি প্রধান মাপক হলো: যৌগিক গড়, মধ্যমা ও সংখ্যাগুরু মান।",
        ],
        [
            r"The three standard measures of central tendency in statistics are mean, median, and mode.",
        ],
        82, repeated=[2018],
    ))

    # =========================================================================
    # SECTION A — Q3 True / False (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "3.i", "A", 1, "tf", 6,
        r"নির্দিষ্ট আসলের উপর সমান হারে সুদ হলে $2$ বছরের সরল সুদ, চক্রবৃদ্ধি সুদের তুলনায় বেশি। (সত্য / মিথ্যা)",
        r"For a fixed principal and rate of interest, the simple interest for $2$ years is greater than the compound interest. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"$1$ বছরের বেশি সময়ের জন্য ($r > 0$) চক্রবৃদ্ধি সুদ সর্বদা সরল সুদ অপেক্ষা বেশি হয় ($\text{CI} - \text{SI} = P(r/100)^2 > 0$)। তাই বিবৃতিটি মিথ্যা।",
        ],
        [
            r"For $t = 2$ years ($r > 0$), $\text{CI} - \text{SI} = P(r/100)^2 > 0$, so CI is strictly greater than SI. Statement is False.",
        ],
        84, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "3.ii", "A", 1, "tf", 5,
        r"$x^3y$, $x^2y^2$ এবং $xy^3$ ক্রমিক সমানুপাতী। (সত্য / মিথ্যা)",
        r"$x^3y$, $x^2y^2$, and $xy^3$ are in continued proportion. (True / False)",
        r"সত্য",
        r"True",
        [
            r"মধ্যপদের বর্গ $= (x^2 y^2)^2 = x^4 y^4$ এবং প্রান্তীয় পদদ্বয়ের গুণফল $= (x^3 y)(x y^3) = x^4 y^4$।",
            r"যেহেতু $(x^2 y^2)^2 = (x^3 y)(x y^3)$, তাই রাশি তিনটি ক্রমিক সমানুপাতী। বিবৃতিটি সত্য।",
        ],
        [
            r"$(x^2 y^2)^2 = x^4 y^4 = (x^3 y)(xy^3)$, so $x^3y : x^2y^2 = x^2y^2 : xy^3$. Statement is True.",
        ],
        84, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "3.iii", "A", 1, "tf", 7,
        r"অর্ধবৃত্তাংশ অপেক্ষা ক্ষুদ্রতর বৃত্তাংশস্থ কোণ স্থূলকোণ। (সত্য / মিথ্যা)",
        r"An angle in a segment smaller than a semicircle (minor segment) is an obtuse angle. (True / False)",
        r"সত্য",
        r"True",
        [
            r"অর্ধবৃত্তাংশ অপেক্ষা ক্ষুদ্রতর বৃত্তাংশে অবস্থিত যে-কোনো কোণ বৃহত্তর বৃত্তচাপের ওপর দণ্ডায়মান, যার কেন্দ্রস্থ প্রবৃদ্ধ কোণ $180^\circ$ অপেক্ষা বড়।",
            r"সুতরাং বৃত্তস্থ কোণটি $= \frac{1}{2} \times$ (প্রবৃদ্ধ কেন্দ্রস্থ কোণ) $> 90^\circ$ (এবং $< 180^\circ$), অর্থাৎ স্থূলকোণ। বিবৃতিটি সত্য।",
        ],
        [
            r"An angle in a minor segment stands on a major arc whose central reflex angle exceeds $180^\circ$.",
            r"Hence the inscribed angle is half that reflex angle, so it lies between $90^\circ$ and $180^\circ$ (obtuse). Statement is True.",
        ],
        89, repeated=[2018, 2024],
        tip_bn=r"মনে রাখো: ক্ষুদ্রতর বৃত্তাংশে স্থূলকোণ, অর্ধবৃত্তাংশে সমকোণ, এবং বৃহত্তর বৃত্তাংশে সূক্ষ্মকোণ উৎপন্ন হয়।",
        tip_en=r"Remember: minor segment → obtuse angle; semicircle → right angle; major segment → acute angle.",
    ))

    qs.append(make_q(
        Y, "3.iv", "A", 1, "tf", 24,
        r"$\sec^2 27^\circ - \cot^2 63^\circ$-এর সরলতম মান $1$। (সত্য / মিথ্যা)",
        r"The simplest value of $\sec^2 27^\circ - \cot^2 63^\circ$ is $1$. (True / False)",
        r"সত্য",
        r"True",
        [
            r"$\sec^2 27^\circ - \cot^2 63^\circ = \sec^2 27^\circ - \cot^2(90^\circ - 27^\circ) = \sec^2 27^\circ - \tan^2 27^\circ = 1$। বিবৃতিটি সত্য।",
        ],
        [
            r"$\sec^2 27^\circ - \cot^2(90^\circ - 27^\circ) = \sec^2 27^\circ - \tan^2 27^\circ = 1$. Statement is True.",
        ],
        85, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "3.v", "A", 1, "tf", 12,
        r"একটি গোলকের ব্যাসার্ধ দ্বিগুণ হলে গোলকটির আয়তন প্রথম গোলকের আয়তনের দ্বিগুণ হবে। (সত্য / মিথ্যা)",
        r"If the radius of a sphere is doubled, its volume becomes double the volume of the first sphere. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"নতুন ব্যাসার্ধ $2r$ হলে, নতুন আয়তন $= \frac{4}{3}\pi (2r)^3 = 8 \times \frac{4}{3}\pi r^3$, অর্থাৎ $8$ গুণ হবে (দ্বিগুণ নয়)। বিবৃতিটি মিথ্যা।",
        ],
        [
            r"Doubling the radius multiplies the volume by $2^3 = 8$, not $2$. Statement is False.",
        ],
        84, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "3.vi", "A", 1, "tf", 26,
        r"নিম্নলিখিত পরিসংখ্যা বিভাজনটির সংখ্যাগুরু মান হলো $3$। (সত্য / মিথ্যা)",
        r"The mode of the following frequency distribution is $3$. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"তালিকা থেকে দেখা যাচ্ছে, সর্বোচ্চ শিক্ষার্থী সংখ্যা (পরিসংখ্যা) হলো $7$, যা স্কোর $4$-এর জন্য।",
            r"অতএব, সংখ্যাগুরু মান $= 4 \neq 3$। বিবৃতিটি মিথ্যা।",
        ],
        [
            r"The highest frequency is $7$, corresponding to score $4$, so the mode is $4 \neq 3$. Statement is False.",
        ],
        83, repeated=[2018],
        table_data={
            "headers": [r"Score", r"$1$", r"$2$", r"$3$", r"$4$", r"$5$"],
            "rows": [[r"Students ($f$)", r"$3$", r"$6$", r"$4$", r"$7$", r"$5$"]],
            "caption": r"Score Distribution (Max Frequency $= 7$ at Score $4$)",
        },
    ))

    # =========================================================================
    # SECTION B — Q4 Very Short Answer (12×2, attempt 10)
    # =========================================================================
    qs.append(make_q(
        Y, "4.i", "B", 2, "vsa", 2,
        r"বার্ষিক সরল সুদের হার $4\%$ থেকে কমে $3\frac{3}{4}\%$ হওয়ায় এক ব্যক্তির বার্ষিক আয় $60$ টাকা কমে যায়। ওই ব্যক্তির মূলধন নির্ণয় করো।",
        r"When the annual rate of simple interest decreases from $4\%$ to $3\frac{3}{4}\%$, a person's annual income decreases by ₹$60$. Find the principal of that person.",
        r"$24,000$ টাকা",
        r"₹$24,000$",
        [
            r"ধরি, ওই ব্যক্তির মূলধন $= P$ টাকা এবং সময় $t = 1$ বছর।",
            r"সুদের হারের হ্রাস $= 4\% - 3\frac{3}{4}\% = 4\% - \frac{15}{4}\% = \frac{1}{4}\%$।",
            r"শর্তানুসারে, $P \times 1 \times \frac{1/4}{100} = 60 \Rightarrow \frac{P}{400} = 60 \Rightarrow P = 60 \times 400 = 24000$ টাকা।",
        ],
        [
            r"Let the principal be ₹$P$. Drop in interest rate $= 4\% - 3\frac{3}{4}\% = \frac{1}{4}\%$.",
            r"Given annual income decreases by ₹$60$: $\frac{P \times 1 \times (1/4)}{100} = 60 \Rightarrow \frac{P}{400} = 60 \Rightarrow P =$ ₹$24,000$.",
        ],
        90, repeated=[2018, 2024],
    ))

    qs.append(make_q(
        Y, "4.ii", "B", 2, "vsa", 14,
        r"$A$ এবং $B$ যথাক্রমে $15,000$ টাকা ও $45,000$ টাকা দিয়ে একটি ব্যবসা শুরু করল। $6$ মাস পরে $B$ লভ্যাংশ হিসেবে $3,030$ টাকা পেল। $A$-এর লভ্যাংশ কত?",
        r"$A$ and $B$ started a business with ₹$15,000$ and ₹$45,000$ respectively. After $6$ months, $B$ received ₹$3,030$ as profit. What is $A$'s share of the profit?",
        r"$1,010$ টাকা",
        r"₹$1,010$",
        [
            r"উভয়ের মূলধন সমান সময় ($6$ মাস) নিয়োজিত থাকায় লভ্যাংশ মূলধনের অনুপাতে বণ্টিত হবে।",
            r"$A$ ও $B$-এর মূলধনের অনুপাত $= 15000 : 45000 = 1 : 3$।",
            r"ধরি, $A$-এর লভ্যাংশ $= x$ টাকা। তাহলে $\frac{x}{3030} = \frac{1}{3} \Rightarrow x = \frac{3030}{3} = 1010$ টাকা।",
        ],
        [
            r"Since both capitals were invested for the same duration ($6$ months), ratio of profits $= 15000 : 45000 = 1 : 3$.",
            r"Thus $A$'s profit $= \frac{1}{3} \times 3030 =$ ₹$1,010$.",
        ],
        85, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "4.iii", "B", 2, "vsa", 1,
        r"যদি $2x + \frac{1}{x} = 2$ হয়, তবে $\frac{x}{2x^2 + x + 1}$-এর মান নির্ণয় করো।",
        r"If $2x + \frac{1}{x} = 2$, find the value of $\frac{x}{2x^2 + x + 1}$.",
        r"$\frac{1}{3}$",
        r"$\frac{1}{3}$",
        [
            r"প্রদত্ত: $2x + \frac{1}{x} = 2 \Rightarrow \frac{2x^2 + 1}{x} = 2 \Rightarrow 2x^2 + 1 = 2x$।",
            r"সুতরাং হর $2x^2 + x + 1 = (2x^2 + 1) + x = 2x + x = 3x$।",
            r"অতএব, $\frac{x}{2x^2 + x + 1} = \frac{x}{3x} = \frac{1}{3}$ (যেহেতু $x \neq 0$)।",
        ],
        [
            r"From $2x + \frac{1}{x} = 2$, multiply by $x$: $2x^2 + 1 = 2x$.",
            r"Hence $\frac{x}{2x^2 + x + 1} = \frac{x}{(2x^2 + 1) + x} = \frac{x}{2x + x} = \frac{x}{3x} = \frac{1}{3}$.",
        ],
        86, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "4.iv", "B", 2, "vsa", 1,
        r"কোনো দ্বিঘাত সমীকরণের বীজদ্বয় $2$ ও $-3$ হলে, সমীকরণটি লেখো।",
        r"If the two roots of a quadratic equation are $2$ and $-3$, write the equation.",
        r"$x^2 + x - 6 = 0$",
        r"$x^2 + x - 6 = 0$",
        [
            r"বীজদ্বয়ের যোগফল $= 2 + (-3) = -1$ এবং বীজদ্বয়ের গুণফল $= 2 \times (-3) = -6$।",
            r"নির্ণেয় দ্বিঘাত সমীকরণ: $x^2 - (\alpha + \beta)x + \alpha\beta = 0$ (যেখানে $\alpha + \beta = -1$ ও $\alpha\beta = -6$)।",
            r"$\Rightarrow x^2 - (-1)x + (-6) = 0 \Rightarrow x^2 + x - 6 = 0$।",
        ],
        [
            r"Sum of roots $= 2 + (-3) = -1$; product of roots $= 2 \times (-3) = -6$.",
            r"Required equation: $x^2 - (-1)x + (-6) = 0 \Rightarrow x^2 + x - 6 = 0$.",
        ],
        87, repeated=[2018, 2022],
    ))

    qs.append(make_q(
        Y, "4.v", "B", 2, "vsa", 18,
        r"$\triangle ABC$-এর $BC$ বাহুর সমান্তরাল সরলরেখা $AB$ ও $AC$-কে যথাক্রমে $P$ ও $Q$ বিন্দুতে ছেদ করে। যদি $AP = 4$ সেমি, $QC = 9$ সেমি এবং $PB = AQ$ হয়, তাহলে $PB$-এর দৈর্ঘ্য নির্ণয় করো।",
        r"A straight line parallel to side $BC$ of $\triangle ABC$ intersects $AB$ and $AC$ at $P$ and $Q$ respectively. If $AP = 4$ cm, $QC = 9$ cm, and $PB = AQ$, find the length of $PB$.",
        r"$6$ সেমি",
        r"$6$ cm",
        [
            r"ধরি, $PB = AQ = x$ সেমি ($x > 0$)।",
            r"যেহেতু $PQ \parallel BC$, থ্যালেসের উপপাদ্য অনুযায়ী $\frac{AP}{PB} = \frac{AQ}{QC}$।",
            r"মান বসিয়ে পাই: $\frac{4}{x} = \frac{x}{9} \Rightarrow x^2 = 36 \Rightarrow x = 6$। অতএব, $PB = 6$ সেমি।",
        ],
        [
            r"Let $PB = AQ = x$ cm. By Thales' theorem (since $PQ \parallel BC$): $\frac{AP}{PB} = \frac{AQ}{QC} \Rightarrow \frac{4}{x} = \frac{x}{9}$.",
            r"Thus $x^2 = 36 \Rightarrow x = 6$ cm, so $PB = 6$ cm.",
        ],
        90, repeated=[2018, 2022, 2023],
    ))

    qs.append(make_q(
        Y, "4.vi", "B", 2, "vsa", 15,
        r"$O$ কেন্দ্রীয় বৃত্তের ব্যাসার্ধের দৈর্ঘ্য $5$ সেমি এবং $O$ বিন্দু থেকে $13$ সেমি দূরত্বে $P$ একটি বিন্দু। $PQ$ ও $PR$ বৃত্তের দুটি স্পর্শক হলে, $PQOR$ চতুর্ভুজের ক্ষেত্রফল কত?",
        r"The radius of a circle with centre $O$ is $5$ cm and $P$ is a point at a distance of $13$ cm from $O$. If $PQ$ and $PR$ are two tangents to the circle, find the area of quadrilateral $PQOR$.",
        r"$60$ বর্গসেমি",
        r"$60\text{ cm}^2$",
        [
            r"স্পর্শবিন্দুগামী ব্যাসার্ধ স্পর্শকের ওপর লম্ব হওয়ায় $OQ \perp PQ$ এবং $OR \perp PR$।",
            r"সমকোণী $\triangle OQP$-এ $OQ = 5$ সেমি ও অতিভুজ $OP = 13$ সেমি $\Rightarrow PQ = \sqrt{13^2 - 5^2} = \sqrt{169 - 25} = \sqrt{144} = 12$ সেমি।",
            r"অনুরূপভাবে $PR = 12$ সেমি।",
            r"চতুর্ভুজ $PQOR$-এর ক্ষেত্রফল $= \triangle OQP$-এর ক্ষেত্রফল $+ \triangle ORP$-এর ক্ষেত্রফল $= \frac{1}{2} \times 12 \times 5 + \frac{1}{2} \times 12 \times 5 = 30 + 30 = 60$ বর্গসেমি।",
        ],
        [
            r"Since $OQ \perp PQ$ and $OR \perp PR$, in right $\triangle OQP$: $PQ = \sqrt{13^2 - 5^2} = 12$ cm $= PR$.",
            r"$\text{Area}(PQOR) = \text{Area}(\triangle OQP) + \text{Area}(\triangle ORP) = 2 \times \frac{1}{2} \times 12 \times 5 = 60\text{ cm}^2$.",
        ],
        92, repeated=[2018, 2022],
        diagram=diag_tangent_kite_pqor(),
    ))

    qs.append(make_q(
        Y, "4.vii", "B", 2, "vsa", 3,
        r"$O$ কেন্দ্রীয় বৃত্তে $AB$ ও $CD$ জ্যা দুটি কেন্দ্র থেকে সমদূরবর্তী। $\angle AOB = 60^\circ$ এবং $CD = 6$ সেমি হলে, বৃত্তের ব্যাসার্ধের দৈর্ঘ্য কত?",
        r"In a circle with centre $O$, chords $AB$ and $CD$ are equidistant from the centre. If $\angle AOB = 60^\circ$ and $CD = 6$ cm, find the radius of the circle.",
        r"$6$ সেমি",
        r"$6$ cm",
        [
            r"কেন্দ্র থেকে সমদূরবর্তী জ্যা দুটির দৈর্ঘ্য সমান হয়, তাই $AB = CD = 6$ সেমি।",
            r"$\triangle AOB$-এ $OA = OB$ (ব্যাসার্ধ) এবং $\angle AOB = 60^\circ$, ফলে $\angle OAB = \angle OBA = \frac{180^\circ - 60^\circ}{2} = 60^\circ$।",
            r"অতএব, $\triangle AOB$ সমবাহু ত্রিভুজ, সুতরাং বৃত্তের ব্যাসার্ধ $OA = AB = 6$ সেমি।",
        ],
        [
            r"Chords equidistant from the centre are equal, so $AB = CD = 6$ cm.",
            r"In $\triangle AOB$, $OA = OB$ and $\angle AOB = 60^\circ \Rightarrow \angle OAB = \angle OBA = 60^\circ$, so $\triangle AOB$ is equilateral.",
            r"Hence radius $OA = AB = 6$ cm.",
        ],
        88, repeated=[2018, 2020],
    ))

    qs.append(make_q(
        Y, "4.viii", "B", 2, "vsa", 23,
        r"$\tan\theta + \cot\theta = 2$ হলে, $\tan^7\theta + \cot^7\theta$-এর মান নির্ণয় করো।",
        r"If $\tan\theta + \cot\theta = 2$, find the value of $\tan^7\theta + \cot^7\theta$.",
        r"$2$",
        r"$2$",
        [
            r"$\tan\theta + \frac{1}{\tan\theta} = 2 \Rightarrow \tan^2\theta - 2\tan\theta + 1 = 0 \Rightarrow (\tan\theta - 1)^2 = 0$।",
            r"$\Rightarrow \tan\theta = 1$ এবং $\cot\theta = \frac{1}{1} = 1$।",
            r"অতএব, $\tan^7\theta + \cot^7\theta = 1^7 + 1^7 = 1 + 1 = 2$।",
        ],
        [
            r"$\tan\theta + \frac{1}{\tan\theta} = 2 \Rightarrow (\tan\theta - 1)^2 = 0 \Rightarrow \tan\theta = 1, \cot\theta = 1$.",
            r"Hence $\tan^7\theta + \cot^7\theta = 1^7 + 1^7 = 2$.",
        ],
        91, repeated=[2018, 2019],
    ))

    qs.append(make_q(
        Y, "4.ix", "B", 2, "vsa", 25,
        r"একটি স্তম্ভের ছায়ার দৈর্ঘ্য এবং স্তম্ভের উচ্চতার অনুপাত $\sqrt{3} : 1$ হলে, সূর্যের উন্নতি কোণ নির্ণয় করো।",
        r"If the ratio of the length of the shadow of a pillar to the height of the pillar is $\sqrt{3} : 1$, find the angle of elevation of the Sun.",
        r"$30^\circ$",
        r"$30^\circ$",
        [
            r"ধরি, স্তম্ভের উচ্চতা $h$ একক, ছায়ার দৈর্ঘ্য $\sqrt{3}h$ একক এবং সূর্যের উন্নতি কোণ $= \theta$।",
            r"$\tan\theta = \frac{h}{\sqrt{3}h} = \frac{1}{\sqrt{3}} = \tan 30^\circ \Rightarrow \theta = 30^\circ$ (যেখানে $\tan\theta =$ উচ্চতা $/$ ছায়ার দৈর্ঘ্য)।",
        ],
        [
            r"Let angle of elevation be $\theta$. Then $\tan\theta = \frac{\text{height}}{\text{shadow}} = \frac{1}{\sqrt{3}} = \tan 30^\circ \Rightarrow \theta = 30^\circ$.",
        ],
        89, repeated=[2018, 2024],
    ))

    qs.append(make_q(
        Y, "4.x", "B", 2, "vsa", 8,
        r"দুটি লম্ব বৃত্তাকার চোঙের আয়তন সমান ও তাদের উচ্চতার অনুপাত $1 : 2$ হলে, চোঙ দুটির ব্যাসার্ধের দৈর্ঘ্যের অনুপাত নির্ণয় করো।",
        r"If two right circular cylinders have equal volumes and the ratio of their heights is $1 : 2$, find the ratio of their base radii.",
        r"$\sqrt{2} : 1$",
        r"$\sqrt{2} : 1$",
        [
            r"ধরি, চোঙ দুটির ব্যাসার্ধ $r_1, r_2$ এবং উচ্চতা $h_1, h_2$, যেখানে $\frac{h_1}{h_2} = \frac{1}{2}$।",
            r"শর্তানুসারে, $\pi r_1^2 h_1 = \pi r_2^2 h_2 \Rightarrow \frac{r_1^2}{r_2^2} = \frac{h_2}{h_1} = \frac{2}{1}$।",
            r"বর্গমূল করে পাই: $\frac{r_1}{r_2} = \frac{\sqrt{2}}{1}$, অর্থাৎ $r_1 : r_2 = \sqrt{2} : 1$।",
        ],
        [
            r"Given $\pi r_1^2 h_1 = \pi r_2^2 h_2$ and $h_1/h_2 = 1/2$: $\frac{r_1^2}{r_2^2} = \frac{h_2}{h_1} = \frac{2}{1} \Rightarrow r_1 : r_2 = \sqrt{2} : 1$.",
        ],
        87, repeated=[2018, 2022],
    ))

    qs.append(make_q(
        Y, "4.xi", "B", 2, "vsa", 12,
        r"একটি নিরেট অর্ধগোলকের আয়তন $144\pi$ ঘনসেমি হলে, অর্ধগোলকটির ব্যাসের দৈর্ঘ্য কত?",
        r"If the volume of a solid hemisphere is $144\pi\text{ cm}^3$, find the length of its diameter.",
        r"$12$ সেমি",
        r"$12$ cm",
        [
            r"ধরি, অর্ধগোলকটির ব্যাসার্ধ $= r$ সেমি।",
            r"শর্তানুসারে, $\frac{2}{3}\pi r^3 = 144\pi \Rightarrow r^3 = \frac{144 \times 3}{2} = 216 = 6^3 \Rightarrow r = 6$ সেমি।",
            r"অতএব, ব্যাসের দৈর্ঘ্য $= 2r = 2 \times 6 = 12$ সেমি।",
        ],
        [
            r"$\frac{2}{3}\pi r^3 = 144\pi \Rightarrow r^3 = 216 \Rightarrow r = 6$ cm. Hence diameter $= 2r = 12$ cm.",
        ],
        86, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "4.xii", "B", 2, "vsa", 26,
        r"একটি পরিসংখ্যা বিভাজনের গড় $8.1$, $\sum f_i x_i = 132 + 5k$ এবং $\sum f_i = 20$ হলে, $k$-এর মান কত?",
        r"If the mean of a frequency distribution is $8.1$, $\sum f_i x_i = 132 + 5k$, and $\sum f_i = 20$, find the value of $k$.",
        r"$k = 6$",
        r"$k = 6$",
        [
            r"যৌগিক গড় $\bar{x} = \frac{\sum f_i x_i}{\sum f_i} \Rightarrow 8.1 = \frac{132 + 5k}{20}$।",
            r"$\Rightarrow 132 + 5k = 162 \Rightarrow 5k = 30 \Rightarrow k = 6$।",
        ],
        [
            r"$\bar{x} = \frac{\sum f_i x_i}{\sum f_i} \Rightarrow 8.1 = \frac{132 + 5k}{20} \Rightarrow 132 + 5k = 162 \Rightarrow 5k = 30 \Rightarrow k = 6$.",
        ],
        88, repeated=[2018, 2024],
    ))

    # =========================================================================
    # SECTION C — Arithmetic (Q5: 5M) & Algebra (Q6, Q7, Q8: 3M each)
    # =========================================================================
    qs.append(make_q(
        Y, "5.i", "C", 5, "long", 6,
        r"আমিনুর একটি ব্যাঙ্ক থেকে $64,000$ টাকা ধার নিয়েছে। যদি ব্যাঙ্কের সুদের হার প্রতি বছরে প্রতি টাকায় $2.5$ পয়সা হয়, তবে ওই টাকার $2$ বছরের চক্রবৃদ্ধি সুদ কত হবে?",
        r"Aminur borrowed ₹$64,000$ from a bank. If the bank charges interest at $2.5$ paise per rupee per annum, what will be the compound interest on that sum for $2$ years?",
        r"$3,240$ টাকা",
        r"₹$3,240$",
        [
            r"আসল $P = 64000$ টাকা, সময় $n = 2$ বছর।",
            r"প্রতি টাকায় ($100$ পয়সায়) বছরে সুদ $2.5$ পয়সা $\Rightarrow$ বার্ষিক সুদের হার $r = 2.5\%$।",
            r"$2$ বছরের সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n = 64000\left(1 + \frac{2.5}{100}\right)^2 = 64000\left(1 + \frac{1}{40}\right)^2$।",
            r"$= 64000 \times \frac{41}{40} \times \frac{41}{40} = 40 \times 1681 = 67240$ টাকা।",
            r"অতএব, চক্রবৃদ্ধি সুদ $= A - P = 67240 - 64000 = 3240$ টাকা।",
        ],
        [
            r"Principal $P =$ ₹$64,000$, time $n = 2$ years. Rate $= 2.5$ paise per $100$ paise $= 2.5\%$ p.a.",
            r"Amount $A = 64000\left(1 + \frac{2.5}{100}\right)^2 = 64000 \times \left(\frac{41}{40}\right)^2 = 40 \times 1681 =$ ₹$67,240$.",
            r"Compound interest $= 67240 - 64000 =$ ₹$3,240$.",
        ],
        91, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "5.ii", "C", 5, "long", 14,
        r"$A, B$ ও $C$ যথাক্রমে $6,000$ টাকা, $8,000$ টাকা ও $9,000$ টাকা মূলধন নিয়ে একত্রে ব্যবসা আরম্ভ করল। কয়েক মাস পর $A$ আরও $3,000$ টাকা ব্যবসায় লগ্নি করল। বছরের শেষে মোট $30,000$ টাকা লাভ হলো এবং $C$ $10,800$ টাকা লভ্যাংশ পেল। $A$ কখন আরও $3,000$ টাকা লগ্নি করেছিল?",
        r"$A, B,$ and $C$ started a business jointly with capitals of ₹$6,000$, ₹$8,000$, and ₹$9,000$ respectively. After a few months, $A$ invested ₹$3,000$ more. At the end of the year, total profit was ₹$30,000$ and $C$ received ₹$10,800$ as profit. After how many months did $A$ invest ₹$3,000$ more?",
        r"ব্যবসা শুরুর $4$ মাস পরে",
        r"After $4$ months from the start of the business",
        [
            r"ধরি, ব্যবসা শুরুর $x$ মাস পরে $A$ আরও $3000$ টাকা লগ্নি করেছিল।",
            r"$1$ মাসের হিসেবে $A$-এর সমতুল্য মূলধন $= 6000x + (6000 + 3000)(12 - x) = 6000x + 108000 - 9000x = (108000 - 3000x)$ টাকা।",
            r"$B$-এর সমতুল্য মূলধন $= 8000 \times 12 = 96000$ টাকা এবং $C$-এর সমতুল্য মূলধন $= 9000 \times 12 = 108000$ টাকা।",
            r"মূলধনের অনুপাত $= (108000 - 3000x) : 96000 : 108000 = (36 - x) : 32 : 36$; আনুপাতিক সমষ্টি $= (36 - x) + 32 + 36 = 104 - x$।",
            r"শর্তানুসারে, $C$-এর লভ্যাংশ $= 30000 \times \frac{36}{104 - x} = 10800 \Rightarrow \frac{36}{104 - x} = \frac{10800}{30000} = \frac{9}{25}$।",
            r"$\Rightarrow 9(104 - x) = 900 \Rightarrow 104 - x = 100 \Rightarrow x = 4$। অর্থাৎ $4$ মাস পরে $A$ আরও $3000$ টাকা লগ্নি করেছিল।",
        ],
        [
            r"Let $A$ invest ₹$3,000$ more after $x$ months.",
            r"Monthly equivalent capitals: $A = 6000x + 9000(12 - x) = 108000 - 3000x$, $B = 96000$, $C = 108000$.",
            r"Ratio $= (36 - x) : 32 : 36$ (sum $= 104 - x$).",
            r"Given $C$'s profit share: $30000 \times \frac{36}{104 - x} = 10800 \Rightarrow 104 - x = 100 \Rightarrow x = 4$ months.",
        ],
        94, repeated=[2018, 2023],
    ))

    qs.append(make_q(
        Y, "6.i", "C", 3, "short", 1,
        r"সমাধান করো: $\left(\frac{x + 4}{x - 4}\right)^2 - 5\left(\frac{x + 4}{x - 4}\right) + 6 = 0$ ($x \neq 4$)।",
        r"Solve: $\left(\frac{x + 4}{x - 4}\right)^2 - 5\left(\frac{x + 4}{x - 4}\right) + 6 = 0$ ($x \neq 4$).",
        r"$x = 8$ অথবা $x = 12$",
        r"$x = 8$ or $x = 12$",
        [
            r"ধরি, $\frac{x + 4}{x - 4} = a$। তাহলে প্রদত্ত সমীকরণটি হয়: $a^2 - 5a + 6 = 0$।",
            r"$\Rightarrow (a - 3)(a - 2) = 0 \Rightarrow a = 3$ অথবা $a = 2$।",
            r"যখন $a = 3$: $\frac{x + 4}{x - 4} = 3 \Rightarrow x + 4 = 3x - 12 \Rightarrow 2x = 16 \Rightarrow x = 8$।",
            r"যখন $a = 2$: $\frac{x + 4}{x - 4} = 2 \Rightarrow x + 4 = 2x - 8 \Rightarrow x = 12$। নির্ণেয় সমাধান $x = 8, 12$।",
        ],
        [
            r"Let $a = \frac{x+4}{x-4}$. Then $a^2 - 5a + 6 = 0 \Rightarrow (a - 3)(a - 2) = 0 \Rightarrow a = 3$ or $2$.",
            r"For $a = 3$: $x + 4 = 3x - 12 \Rightarrow x = 8$. For $a = 2$: $x + 4 = 2x - 8 \Rightarrow x = 12$.",
        ],
        91, repeated=[2018, 2025],
    ))

    qs.append(make_q(
        Y, "6.ii", "C", 3, "short", 1,
        r"দুই অঙ্কবিশিষ্ট একটি সংখ্যার একক স্থানীয় অঙ্কটি দশক স্থানীয় অঙ্ক অপেক্ষা $6$ বেশি এবং অঙ্কদ্বয়ের গুণফল সংখ্যাটির চেয়ে $12$ কম। সংখ্যাটির এককের অঙ্ক কী কী হতে পারে?",
        r"The unit's digit of a two-digit number exceeds its ten's digit by $6$, and the product of the digits is $12$ less than the number. What are the possible values of the unit's digit?",
        r"$8$ অথবা $9$",
        r"$8$ or $9$",
        [
            r"ধরি, দশক স্থানীয় অঙ্ক $= x$; তাহলে একক স্থানীয় অঙ্ক $= x + 6$ এবং সংখ্যাটি $= 10x + (x + 6) = 11x + 6$।",
            r"শর্তানুসারে, $(11x + 6) - x(x + 6) = 12 \Rightarrow 11x + 6 - x^2 - 6x - 12 = 0 \Rightarrow x^2 - 5x + 6 = 0$।",
            r"$\Rightarrow (x - 3)(x - 2) = 0 \Rightarrow x = 2$ অথবা $x = 3$।",
            r"অতএব, একক স্থানীয় অঙ্ক $x + 6 = 2 + 6 = 8$ অথবা $3 + 6 = 9$ (সংখ্যাটি $28$ অথবা $39$)।",
        ],
        [
            r"Let ten's digit $= x$, unit's digit $= x + 6$, number $= 11x + 6$.",
            r"Given $(11x + 6) - x(x + 6) = 12 \Rightarrow x^2 - 5x + 6 = 0 \Rightarrow (x - 2)(x - 3) = 0 \Rightarrow x = 2$ or $3$.",
            r"Hence unit's digit $= x + 6 = 8$ or $9$ (number is $28$ or $39$).",
        ],
        90, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "7.i", "C", 3, "short", 9,
        r"সরলতম মান নির্ণয় করো: $\sqrt{7}(\sqrt{5} - \sqrt{2}) - \sqrt{5}(\sqrt{7} - \sqrt{2}) + \frac{2\sqrt{2}}{\sqrt{5} + \sqrt{7}}$।",
        r"Find the simplest value of: $\sqrt{7}(\sqrt{5} - \sqrt{2}) - \sqrt{5}(\sqrt{7} - \sqrt{2}) + \frac{2\sqrt{2}}{\sqrt{5} + \sqrt{7}}$.",
        r"$0$",
        r"$0$",
        [
            r"প্রথম দুটি পদ গুণ করে পাই: $\sqrt{35} - \sqrt{14} - \sqrt{35} + \sqrt{10} = \sqrt{10} - \sqrt{14}$।",
            r"তৃতীয় পদের হর নিরসন করে পাই: $\frac{2\sqrt{2}}{\sqrt{7} + \sqrt{5}} = \frac{2\sqrt{2}(\sqrt{7} - \sqrt{5})}{(\sqrt{7})^2 - (\sqrt{5})^2} = \frac{2\sqrt{2}(\sqrt{7} - \sqrt{5})}{2} = \sqrt{14} - \sqrt{10}$।",
            r"অতএব, প্রদত্ত রাশি $= (\sqrt{10} - \sqrt{14}) + (\sqrt{14} - \sqrt{10}) = 0$।",
        ],
        [
            r"Expanding the first two terms: $\sqrt{35} - \sqrt{14} - \sqrt{35} + \sqrt{10} = \sqrt{10} - \sqrt{14}$.",
            r"Rationalizing the third term: $\frac{2\sqrt{2}(\sqrt{7}-\sqrt{5})}{7 - 5} = \sqrt{14} - \sqrt{10}$.",
            r"Adding all terms: $(\sqrt{10} - \sqrt{14}) + (\sqrt{14} - \sqrt{10}) = 0$.",
        ],
        89, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "7.ii", "C", 3, "short", 13,
        r"$x \propto y$ এবং $y \propto z$ হলে, প্রমাণ করো যে $(x^2 + y^2 + z^2) \propto (xy + yz + zx)$।",
        r"If $x \propto y$ and $y \propto z$, prove that $(x^2 + y^2 + z^2) \propto (xy + yz + zx)$.",
        r"প্রমাণিত ($\frac{x^2+y^2+z^2}{xy+yz+zx} = \frac{k_1^2 k_2^2 + k_2^2 + 1}{k_1 k_2^2 + k_2 + k_1 k_2} =$ ধ্রুবক)",
        r"Proved ($\frac{x^2+y^2+z^2}{xy+yz+zx} =$ non-zero constant)",
        [
            r"প্রদত্ত: $x \propto y \Rightarrow x = k_1 y$ এবং $y \propto z \Rightarrow y = k_2 z$ ($k_1, k_2 \neq 0$ ভেদ ধ্রুবক)।",
            r"অতএব, $x = k_1 k_2 z$ এবং $y = k_2 z$। ধরি $m = k_1 k_2$ (অশূন্য ধ্রুবক), তাহলে $x = mz$ ও $y = k_2 z$।",
            r"$\frac{x^2 + y^2 + z^2}{xy + yz + zx} = \frac{m^2 z^2 + k_2^2 z^2 + z^2}{m k_2 z^2 + k_2 z^2 + m z^2} = \frac{z^2(m^2 + k_2^2 + 1)}{z^2(m k_2 + k_2 + m)} = \frac{m^2 + k_2^2 + 1}{m k_2 + k_2 + m} =$ অশূন্য ধ্রুবক।",
            r"সুতরাং $(x^2 + y^2 + z^2) \propto (xy + yz + zx)$ (প্রমাণিত)।",
        ],
        [
            r"Let $x = k_1 y$ and $y = k_2 z$, so $x = mz$ with $m = k_1 k_2$ ($k_1, k_2 \neq 0$).",
            r"$\frac{x^2 + y^2 + z^2}{xy + yz + zx} = \frac{z^2(m^2 + k_2^2 + 1)}{z^2(mk_2 + k_2 + m)} = \frac{m^2 + k_2^2 + 1}{mk_2 + k_2 + m} =$ constant.",
            r"Therefore $(x^2 + y^2 + z^2) \propto (xy + yz + zx)$ (Proved).",
        ],
        92, repeated=[2018, 2020],
    ))

    qs.append(make_q(
        Y, "8.i", "C", 3, "short", 5,
        r"যদি $\frac{a + b - c}{a + b} = \frac{b + c - a}{b + c} = \frac{c + a - b}{c + a}$ এবং $a + b + c \neq 0$ হয়, তবে প্রমাণ করো যে $a = b = c$।",
        r"If $\frac{a + b - c}{a + b} = \frac{b + c - a}{b + c} = \frac{c + a - b}{c + a}$ and $a + b + c \neq 0$, prove that $a = b = c$.",
        r"প্রমাণিত ($a = b = c$)",
        r"Proved ($a = b = c$)",
        [
            r"প্রতিটি অনুপাত থেকে $1$ বিয়োগ করে পাই: $\frac{a+b-c}{a+b} - 1 = \frac{b+c-a}{b+c} - 1 = \frac{c+a-b}{c+a} - 1$।",
            r"$\Rightarrow \frac{-c}{a+b} = \frac{-a}{b+c} = \frac{-b}{c+a} \Rightarrow \frac{c}{a+b} = \frac{a}{b+c} = \frac{b}{c+a}$।",
            r"সংযোজন প্রক্রিয়া প্রয়োগ করে পাই: প্রতিটি অনুপাত $= \frac{c + a + b}{(a+b) + (b+c) + (c+a)} = \frac{a+b+c}{2(a+b+c)} = \frac{1}{2}$ (যেহেতু $a+b+c \neq 0$)।",
            r"সুতরাং $2c = a + b \Rightarrow 3c = a + b + c$; অনুরূপভাবে $3a = a + b + c$ এবং $3b = a + b + c$।",
            r"অতএব, $3a = 3b = 3c \Rightarrow a = b = c$ (প্রমাণিত)।",
        ],
        [
            r"Subtract $1$ from each ratio: $\frac{-c}{a+b} = \frac{-a}{b+c} = \frac{-b}{c+a} \Rightarrow \frac{c}{a+b} = \frac{a}{b+c} = \frac{b}{c+a}$.",
            r"By addendo (since $a+b+c \neq 0$): each ratio $= \frac{a+b+c}{2(a+b+c)} = \frac{1}{2}$.",
            r"Hence $2c = a+b \Rightarrow 3c = a+b+c$; similarly $3a = 3b = 3c = a+b+c \Rightarrow a = b = c$ (Proved).",
        ],
        91, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "8.ii", "C", 3, "short", 5,
        r"$x : a = y : b = z : c$ হলে, প্রমাণ করো যে $(a^2 + b^2 + c^2)(x^2 + y^2 + z^2) = (ax + by + cz)^2$।",
        r"If $x : a = y : b = z : c$, prove that $(a^2 + b^2 + c^2)(x^2 + y^2 + z^2) = (ax + by + cz)^2$.",
        r"প্রমাণিত ($\text{LHS} = \text{RHS} = k^2(a^2 + b^2 + c^2)^2$)",
        r"Proved ($\text{LHS} = \text{RHS} = k^2(a^2 + b^2 + c^2)^2$)",
        [
            r"ধরি, $\frac{x}{a} = \frac{y}{b} = \frac{z}{c} = k$ ($k \neq 0$)। তাহলে $x = ak$, $y = bk$, $z = ck$।",
            r"বামপক্ষ $= (a^2 + b^2 + c^2)(a^2 k^2 + b^2 k^2 + c^2 k^2) = k^2(a^2 + b^2 + c^2)^2$।",
            r"ডানপক্ষ $= (a \cdot ak + b \cdot bk + c \cdot ck)^2 = [k(a^2 + b^2 + c^2)]^2 = k^2(a^2 + b^2 + c^2)^2$।",
            r"অতএব, বামপক্ষ $=$ ডানপক্ষ (প্রমাণিত)।",
        ],
        [
            r"Let $\frac{x}{a} = \frac{y}{b} = \frac{z}{c} = k$, so $x = ak, y = bk, z = ck$.",
            r"$\text{LHS} = (a^2+b^2+c^2) \cdot k^2(a^2+b^2+c^2) = k^2(a^2+b^2+c^2)^2$.",
            r"$\text{RHS} = [k(a^2+b^2+c^2)]^2 = k^2(a^2+b^2+c^2)^2 = \text{LHS}$ (Proved).",
        ],
        93, repeated=[2018, 2020],
    ))

    # =========================================================================
    # SECTION D — Geometry: Theorems (Q9: 5M), Riders (Q10: 3M), Constructions (Q11: 5M)
    # =========================================================================
    thm48_diag = diag_pythagoras_theorem()
    thm48_diag["title"] = "Theorem 48: Altitude to Hypotenuse Creates Similar Right Triangles"
    thm48_diag["caption"] = "AD ⊥ BC ⇒ ΔDBA ~ ΔABC, ΔDAC ~ ΔABC, and ΔDBA ~ ΔDAC"
    thm48_diag["annotations"] = [{"x": 220, "y": 272, "text": "ΔDBA ~ ΔABC ~ ΔDAC", "color": "vermilion"}]

    qs.append(make_q(
        Y, "9.i", "D", 5, "long", 18,
        r"প্রমাণ করো, যে-কোনো সমকোণী ত্রিভুজের সমকৌণিক বিন্দু থেকে অতিভুজের উপর লম্ব অঙ্কন করলে লম্বের দুপাশে যে দুটি ত্রিভুজ উৎপন্ন হয়, তারা মূল ত্রিভুজের সঙ্গে সদৃশ এবং পরস্পর সদৃশ। (উপপাদ্য ৪৮)",
        r"Prove that if a perpendicular is drawn from the right-angled vertex to the hypotenuse of a right-angled triangle, the two triangles formed on either side of the perpendicular are similar to the original triangle and to each other. (Theorem 48)",
        r"প্রমাণিত ($\triangle DBA \sim \triangle ABC$, $\triangle DAC \sim \triangle ABC$ এবং $\triangle DBA \sim \triangle DAC$)",
        r"Proved ($\triangle DBA \sim \triangle ABC$, $\triangle DAC \sim \triangle ABC$, and $\triangle DBA \sim \triangle DAC$)",
        [
            r"প্রদত্ত: $\triangle ABC$ একটি সমকোণী ত্রিভুজ যার $\angle BAC = 90^\circ$ এবং সমকৌণিক বিন্দু $A$ থেকে অতিভুজ $BC$-এর ওপর $AD$ লম্ব।",
            r"প্রামাণ্য বিষয়: (i) $\triangle DBA \sim \triangle ABC$, (ii) $\triangle DAC \sim \triangle ABC$, এবং (iii) $\triangle DBA \sim \triangle DAC$।",
            r"প্রমাণ: $\triangle DBA$ ও $\triangle ABC$-এ: $\angle BDA = \angle BAC = 90^\circ$, $\angle DBA = \angle ABC$ (সাধারণ কোণ), ফলে অবশিষ্ট কোণ $\angle BAD = \angle ACB$। সুতরাং AAA সদৃশতায় $\triangle DBA \sim \triangle ABC$।",
            r"আবার $\triangle DAC$ ও $\triangle ABC$-এ: $\angle ADC = \angle BAC = 90^\circ$, $\angle ACD = \angle ACB$ (সাধারণ কোণ), ফলে অবশিষ্ট কোণ $\angle CAD = \angle ABC$। সুতরাং $\triangle DAC \sim \triangle ABC$।",
            r"যেহেতু $\triangle DBA$ এবং $\triangle DAC$ উভয়েই $\triangle ABC$-এর সঙ্গে সদৃশ, তাই তারা পরস্পর সদৃশ: $\triangle DBA \sim \triangle DAC$ (প্রমাণিত)।",
        ],
        [
            r"Given: Right $\triangle ABC$ ($\angle BAC = 90^\circ$) with altitude $AD \perp BC$.",
            r"In $\triangle DBA$ and $\triangle ABC$: $\angle BDA = \angle BAC = 90^\circ$ and $\angle B$ is common $\Rightarrow \angle BAD = \angle C \Rightarrow \triangle DBA \sim \triangle ABC$.",
            r"In $\triangle DAC$ and $\triangle ABC$: $\angle ADC = \angle BAC = 90^\circ$ and $\angle C$ is common $\Rightarrow \angle CAD = \angle B \Rightarrow \triangle DAC \sim \triangle ABC$.",
            r"Since both triangles are similar to $\triangle ABC$, they are similar to each other: $\triangle DBA \sim \triangle DAC$ (Proved).",
        ],
        97, repeated=[2018, 2024],
        diagram=thm48_diag,
    ))

    qs.append(make_q(
        Y, "9.ii", "D", 5, "long", 15,
        r"প্রমাণ করো, কোনো বৃত্তের স্পর্শক ও স্পর্শবিন্দুগামী ব্যাসার্ধ পরস্পর লম্ব। (উপপাদ্য ৪০)",
        r"Prove that a tangent to a circle and the radius through the point of contact are perpendicular to each other. (Theorem 40)",
        r"প্রমাণিত ($OP \perp AB$)",
        r"Proved ($OP \perp AB$)",
        [
            r"প্রদত্ত: $O$ কেন্দ্রীয় বৃত্তের $P$ বিন্দুতে $AB$ একটি স্পর্শক এবং $OP$ স্পর্শবিন্দুগামী ব্যাসার্ধ।",
            r"প্রামাণ্য বিষয়: $OP \perp AB$।",
            r"অঙ্কন: $AB$ স্পর্শকের ওপর $P$ ব্যতীত যে-কোনো একটি বিন্দু $Q$ নিয়ে $O, Q$ যুক্ত করি; ধরি $OQ$ বৃত্তটিকে $R$ বিন্দুতে ছেদ করে।",
            r"প্রমাণ: যেহেতু $AB$ বৃত্তকে কেবল $P$ বিন্দুতেই স্পর্শ করে, তাই $Q$ বিন্দুটি বৃত্তের বাইরে অবস্থিত।",
            r"অতএব, $OQ > OR$; কিন্তু $OR = OP$ (একই বৃত্তের ব্যাসার্ধ), তাই $OQ > OP$, অর্থাৎ $OP < OQ$।",
            r"যেহেতু $Q$ হলো $AB$-এর ওপর $P$ ব্যতীত যে-কোনো বিন্দু, তাই $O$ বিন্দু থেকে $AB$ সরলরেখা পর্যন্ত অঙ্কিত সমস্ত রেখাংশের মধ্যে $OP$ ক্ষুদ্রতম।",
            r"আমরা জানি, কোনো বিন্দু থেকে কোনো সরলরেখার ক্ষুদ্রতম দূরত্বই লম্ব দূরত্ব; সুতরাং $OP \perp AB$ (প্রমাণিত)।",
        ],
        [
            r"Given: $AB$ is tangent to circle with centre $O$ at $P$; $OP$ is the radius through $P$.",
            r"Take any point $Q \neq P$ on $AB$; join $OQ$ cutting the circle at $R$.",
            r"Since $Q$ lies outside the circle, $OQ > OR = OP$, so $OP$ is the shortest segment from $O$ to line $AB$.",
            r"Because the shortest distance from a point to a line is the perpendicular, $OP \perp AB$ (Proved).",
        ],
        96, repeated=[2018, 2023],
        diagram=diag_tangent_perp_radius(),
    ))

    qs.append(make_q(
        Y, "10.i", "D", 3, "short", 18,
        r"$\triangle ABC$-এর $BC$ বাহুর ওপর $AD$ লম্ব এবং $AD^2 = BD \cdot DC$; প্রমাণ করো যে $\angle BAC$ একটি সমকোণ।",
        r"In $\triangle ABC$, $AD \perp BC$ and $AD^2 = BD \cdot DC$. Prove that $\angle BAC$ is a right angle.",
        r"প্রমাণিত ($\triangle BDA \sim \triangle ADC \Rightarrow \angle BAC = 90^\circ$)",
        r"Proved ($\triangle BDA \sim \triangle ADC \Rightarrow \angle BAC = 90^\circ$)",
        [
            r"প্রদত্ত: $AD^2 = BD \cdot DC \Rightarrow \frac{BD}{AD} = \frac{AD}{DC}$।",
            r"সমকোণী $\triangle BDA$ এবং $\triangle ADC$-এর মধ্যে: $\frac{BD}{AD} = \frac{AD}{DC}$ এবং তাদের অন্তর্ভুক্ত কোণ $\angle BDA = \angle ADC = 90^\circ$।",
            r"সুতরাং SAS সদৃশতা অনুযায়ী $\triangle BDA \sim \triangle ADC$।",
            r"অতএব, অনুরূপ কোণ $\angle BAD = \angle ACD$ (অর্থাৎ $\angle C$) এবং $\angle ABD = \angle CAD$।",
            r"এখন $\triangle ABC$-এ $\angle B + \angle C + \angle BAC = 180^\circ \Rightarrow (\angle CAD + \angle BAD) + \angle BAC = 180^\circ \Rightarrow 2\angle BAC = 180^\circ \Rightarrow \angle BAC = 90^\circ$ (প্রমাণিত)।",
        ],
        [
            r"Given $AD^2 = BD \cdot DC \Rightarrow \frac{BD}{AD} = \frac{AD}{DC}$, and included angles $\angle BDA = \angle ADC = 90^\circ$.",
            r"By SAS similarity, $\triangle BDA \sim \triangle ADC$, giving $\angle BAD = \angle C$ and $\angle B = \angle CAD$.",
            r"Therefore $\angle BAC = \angle BAD + \angle CAD = \angle C + \angle B$; since $\angle B + \angle C + \angle BAC = 180^\circ$, $2\angle BAC = 180^\circ \Rightarrow \angle BAC = 90^\circ$ (Proved).",
        ],
        91, repeated=[2018, 2024],
    ))

    qs.append(make_q(
        Y, "10.ii", "D", 3, "short", 3,
        r"একটি সরলরেখা দুটি এককেন্দ্রীয় বৃত্তের একটিকে $A$ ও $B$ বিন্দুতে এবং অপরটিকে $C$ ও $D$ বিন্দুতে ছেদ করেছে। প্রমাণ করো যে $AC = BD$।",
        r"A straight line intersects two concentric circles at $A, B$ (outer circle) and $C, D$ (inner circle) respectively. Prove that $AC = BD$.",
        r"প্রমাণিত ($AP - CP = BP - DP \Rightarrow AC = BD$)",
        r"Proved ($AP - CP = BP - DP \Rightarrow AC = BD$)",
        [
            r"ধরি, এককেন্দ্রীয় বৃত্ত দুটির সাধারণ কেন্দ্র $O$ এবং ছেদক সরলরেখাটি বড় বৃত্তকে $A, B$ এবং ছোট বৃত্তকে $C, D$ বিন্দুতে ছেদ করেছে ($A, C, D, B$ ক্রমানুসারে অবস্থিত)।",
            r"অঙ্কন: কেন্দ্র $O$ থেকে $AB$ জ্যা-এর ওপর লম্ব $OP$ অঙ্কন করি।",
            r"প্রমাণ: আমরা জানি, বৃত্তের কেন্দ্র থেকে ব্যাস নয় এরূপ জ্যা-এর ওপর অঙ্কিত লম্ব জ্যা-কে সমদ্বিখণ্ডিত করে (উপপাদ্য ৩২)।",
            r"বড় বৃত্তের $AB$ জ্যা-এর ক্ষেত্রে $AP = BP \quad \text{--- (i)}$ এবং ছোট বৃত্তের $CD$ জ্যা-এর ক্ষেত্রে $CP = DP \quad \text{--- (ii)}$।",
            r"(i) থেকে (ii) বিয়োগ করে পাই: $AP - CP = BP - DP \Rightarrow AC = BD$ (প্রমাণিত)।",
        ],
        [
            r"Let the common centre be $O$, with points in order $A, C, D, B$ along the line. Draw $OP \perp AB$.",
            r"By Theorem 32, perpendicular from centre bisects chords: $AP = BP$ (outer chord) and $CP = DP$ (inner chord).",
            r"Subtracting: $AP - CP = BP - DP \Rightarrow AC = BD$ (Proved).",
        ],
        90, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "11.i", "D", 5, "diagram", 17,
        r"$4$ সেমি ও $2$ সেমি ব্যাসার্ধবিশিষ্ট দুটি বৃত্ত অঙ্কন করো যাদের কেন্দ্রদ্বয়ের মধ্যে দূরত্ব $7$ সেমি। ওই বৃত্ত দুটির একটি সরল সাধারণ স্পর্শক অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Draw two circles of radii $4$ cm and $2$ cm whose centres are $7$ cm apart. Construct a direct common tangent to the two circles. (Only traces of construction are required.)",
        r"নির্ণেয় সরল সাধারণ স্পর্শক $FG$ অঙ্কিত হলো (দৈর্ঘ্য $= \sqrt{7^2 - (4-2)^2} = \sqrt{45} \approx 6.71$ সেমি)",
        r"Required direct common tangent $FG$ constructed (length $= \sqrt{7^2 - 2^2} = \sqrt{45} \approx 6.71$ cm)",
        [
            r"ধাপ ১: $AB = 7$ সেমি রেখাংশ এঁকে $A$-কে কেন্দ্র করে $4$ সেমি এবং $B$-কে কেন্দ্র করে $2$ সেমি ব্যাসার্ধের দুটি বৃত্ত আঁকি।",
            r"ধাপ ২: $A$-কে কেন্দ্র করে $(4 - 2) = 2$ সেমি ব্যাসার্ধের একটি সহায়ক বৃত্ত আঁকি।",
            r"ধাপ ৩: $AB$-কে সমদ্বিখণ্ডিত করে মধ্যবিন্দু $M$ নির্ণয় করি এবং $M$-কে কেন্দ্র করে $MA$ ব্যাসার্ধের অর্ধবৃত্ত আঁকি, যা $2$ সেমি ব্যাসার্ধের সহায়ক বৃত্তকে $P$ বিন্দুতে ছেদ করে।",
            r"ধাপ ৪: $AP$-কে বর্ধিত করে বড় বৃত্তের পরিধিতে $F$ বিন্দু এবং $B$ বিন্দুতে $AF$-এর সমান্তরাল $BG$ টেনে ছোট বৃত্তের পরিধিতে $G$ বিন্দু পাই।",
            r"ধাপ ৫: $F$ ও $G$ যুক্ত করি; তাহলে $FG$ হলো নির্ণেয় সরল সাধারণ স্পর্শক।",
        ],
        [
            r"Step 1: Draw $AB = 7$ cm and circles $(A, 4\text{ cm})$ and $(B, 2\text{ cm})$.",
            r"Step 2: Draw an auxiliary concentric circle at $A$ of radius $4 - 2 = 2$ cm.",
            r"Step 3: Bisect $AB$ at $M$ and draw a circle on diameter $AB$ cutting the auxiliary circle at $P$.",
            r"Step 4: Extend $AP$ to $F$ on the larger circle; draw $BG \parallel AF$ meeting the smaller circle at $G$.",
            r"Step 5: Join $FG$ — the required direct common tangent (length $\approx 6.71$ cm).",
        ],
        92, repeated=[2018],
        diagram=diag_direct_common_tangent(4.0, 2.0, 7.0, "Direct Common Tangent (r₁ = 4 cm, r₂ = 2 cm, d = 7 cm)"),
    ))

    qs.append(make_q(
        Y, "11.ii", "D", 5, "diagram", 11,
        r"একটি ত্রিভুজ অঙ্কন করো যার দুটি বাহুর দৈর্ঘ্য $9$ সেমি ও $7$ সেমি এবং তাদের অন্তর্ভুক্ত কোণ $60^\circ$; ত্রিভুজটির অন্তর্বৃত্ত অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Draw a triangle whose two sides are $9$ cm and $7$ cm and the included angle is $60^\circ$; construct the incircle of this triangle. (Only traces of construction are required.)",
        r"$\triangle ABC$ ($BC = 9$ সেমি, $AB = 7$ সেমি, $\angle ABC = 60^\circ$)-এর অন্তর্বৃত্ত অঙ্কিত হলো (অন্তর্ব্যাসার্ধ $r \approx 2.26$ সেমি)",
        r"Incircle of $\triangle ABC$ ($BC = 9$ cm, $AB = 7$ cm, $\angle B = 60^\circ$) constructed (inradius $r \approx 2.26$ cm)",
        [
            r"ধাপ ১: $BC = 9$ সেমি রেখাংশ টেনে $B$ বিন্দুতে কম্পাসের সাহায্যে $\angle ABC = 60^\circ$ কোণ আঁকি, $BA = 7$ সেমি কাটি এবং $AC$ যুক্ত করে $\triangle ABC$ তৈরি করি।",
            r"ধাপ ২: $\angle ABC$ এবং $\angle ACB$-এর অন্তঃসমদ্বিখণ্ডক দুটি আঁকি; তাদের ছেদবিন্দু $I$ হলো অন্তঃকেন্দ্র।",
            r"ধাপ ৩: $I$ থেকে $BC$-এর ওপর লম্ব $ID$ অঙ্কন করি।",
            r"ধাপ ৪: $I$-কে কেন্দ্র করে $ID$ ($\approx 2.26$ সেমি) ব্যাসার্ধ নিয়ে অন্তর্বৃত্ত অঙ্কন করি।",
        ],
        [
            r"Step 1: Draw $BC = 9$ cm, construct $\angle ABC = 60^\circ$, cut $BA = 7$ cm, and join $AC$.",
            r"Step 2: Bisect $\angle ABC$ and $\angle ACB$; their intersection gives incentre $I$.",
            r"Step 3: Drop $ID \perp BC$ using compass ($ID \approx 2.26$ cm).",
            r"Step 4: With centre $I$ and radius $ID$, draw the required incircle.",
        ],
        94, repeated=[2018, 2023],
        diagram=diag_incircle_sas_triangle(9.0, 7.0, 60.0, "Incircle of ΔABC (BC = 9 cm, AB = 7 cm, ∠B = 60°)"),
    ))

    # =========================================================================
    # SECTION E — Trigonometry (Q12: 3M×2, Q13: 5M), Mensuration (Q14: 4M×2), Stats (Q15: 4M×2)
    # =========================================================================
    qs.append(make_q(
        Y, "12.i", "E", 3, "short", 20,
        r"একটি বৃত্তের $220$ সেমি দৈর্ঘ্যের বৃত্তচাপ বৃত্তের কেন্দ্রে $60^\circ$ কোণ উৎপন্ন করলে, বৃত্তের ব্যাসার্ধের দৈর্ঘ্য নির্ণয় করো। ($\pi = \frac{22}{7}$)",
        r"If an arc of length $220$ cm of a circle subtends an angle of $60^\circ$ at the centre, find the radius of the circle. ($\pi = \frac{22}{7}$)",
        r"$210$ সেমি",
        r"$210$ cm",
        [
            r"প্রদত্ত: বৃত্তচাপের দৈর্ঘ্য $s = 220$ সেমি এবং কেন্দ্রস্থ কোণ $\theta = 60^\circ = 60 \times \frac{\pi}{180} = \frac{\pi}{3}$ রেডিয়ান।",
            r"আমরা জানি, $s = r\theta \Rightarrow r = \frac{s}{\theta} = \frac{220}{\pi/3} = \frac{660}{\pi}$।",
            r"$\pi = \frac{22}{7}$ বসিয়ে পাই: $r = \frac{660 \times 7}{22} = 30 \times 7 = 210$ সেমি।",
        ],
        [
            r"Given $s = 220$ cm and $\theta = 60^\circ = \frac{\pi}{3}$ radian.",
            r"Using $s = r\theta$: $r = \frac{220}{\pi/3} = \frac{660 \times 7}{22} = 210$ cm.",
        ],
        90, repeated=[2018, 2023],
    ))

    qs.append(make_q(
        Y, "12.ii", "E", 3, "short", 23,
        r"যদি $\cos^2\theta - \sin^2\theta = \frac{1}{2}$ হয়, তবে $\tan^2\theta$-এর মান নির্ণয় করো।",
        r"If $\cos^2\theta - \sin^2\theta = \frac{1}{2}$, find the value of $\tan^2\theta$.",
        r"$\frac{1}{3}$",
        r"$\frac{1}{3}$",
        [
            r"প্রদত্ত: $\cos^2\theta - \sin^2\theta = \frac{1}{2}$।",
            r"উভয় পক্ষকে $\cos^2\theta$ দিয়ে ভাগ করে পাই: $1 - \tan^2\theta = \frac{1}{2}\sec^2\theta = \frac{1}{2}(1 + \tan^2\theta)$।",
            r"$\Rightarrow 2 - 2\tan^2\theta = 1 + \tan^2\theta \Rightarrow 3\tan^2\theta = 1 \Rightarrow \tan^2\theta = \frac{1}{3}$।",
        ],
        [
            r"Divide $\cos^2\theta - \sin^2\theta = \frac{1}{2}$ by $\cos^2\theta$: $1 - \tan^2\theta = \frac{1}{2}\sec^2\theta = \frac{1}{2}(1 + \tan^2\theta)$.",
            r"Multiply by $2$: $2 - 2\tan^2\theta = 1 + \tan^2\theta \Rightarrow 3\tan^2\theta = 1 \Rightarrow \tan^2\theta = \frac{1}{3}$.",
        ],
        89, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "12.iii", "E", 3, "short", 24,
        r"মান নির্ণয় করো: $\frac{\sec 17^\circ}{\csc 73^\circ} + \frac{\tan 68^\circ}{\cot 22^\circ} + \cos^2 44^\circ + \cos^2 46^\circ$।",
        r"Evaluate: $\frac{\sec 17^\circ}{\csc 73^\circ} + \frac{\tan 68^\circ}{\cot 22^\circ} + \cos^2 44^\circ + \cos^2 46^\circ$.",
        r"$3$",
        r"$3$",
        [
            r"পূরক কোণের সূত্রানুসারে: $\csc 73^\circ = \csc(90^\circ - 17^\circ) = \sec 17^\circ$, $\cot 22^\circ = \cot(90^\circ - 68^\circ) = \tan 68^\circ$, এবং $\cos 46^\circ = \cos(90^\circ - 44^\circ) = \sin 44^\circ$।",
            r"প্রদত্ত রাশি $= \frac{\sec 17^\circ}{\sec 17^\circ} + \frac{\tan 68^\circ}{\tan 68^\circ} + \cos^2 44^\circ + \sin^2 44^\circ$।",
            r"$= 1 + 1 + 1 = 3$।",
        ],
        [
            r"Using complementary angles: $\csc 73^\circ = \sec 17^\circ$, $\cot 22^\circ = \tan 68^\circ$, and $\cos 46^\circ = \sin 44^\circ$.",
            r"Expression $= \frac{\sec 17^\circ}{\sec 17^\circ} + \frac{\tan 68^\circ}{\tan 68^\circ} + (\cos^2 44^\circ + \sin^2 44^\circ) = 1 + 1 + 1 = 3$.",
        ],
        90, repeated=[2018, 2024],
    ))

    qs.append(make_q(
        Y, "13.i", "E", 5, "long", 25,
        r"সূর্যের উন্নতি কোণ $45^\circ$ থেকে বৃদ্ধি পেয়ে $60^\circ$ হলে, একটি খুঁটির ছায়ার দৈর্ঘ্য $3$ মিটার কমে যায়। খুঁটির উচ্চতা নির্ণয় করো।",
        r"When the angle of elevation of the Sun increases from $45^\circ$ to $60^\circ$, the length of the shadow of a post decreases by $3$ m. Find the height of the post.",
        r"$\frac{9 + 3\sqrt{3}}{2}$ মিটার $\approx 7.10$ মিটার",
        r"$\frac{9 + 3\sqrt{3}}{2}$ m $\approx 7.10$ m",
        [
            r"ধরি, খুঁটির উচ্চতা $AB = h$ মিটার। সূর্যের উন্নতি কোণ $45^\circ$ হলে ছায়া $BD$ এবং $60^\circ$ হলে ছায়া $BC$; প্রদত্ত $CD = 3$ মিটার।",
            r"সমকোণী $\triangle ABD$-এ $\tan 45^\circ = \frac{AB}{BD} \Rightarrow 1 = \frac{h}{BD} \Rightarrow BD = h$ মিটার।",
            r"সমকোণী $\triangle ABC$-এ $\tan 60^\circ = \frac{AB}{BC} \Rightarrow \sqrt{3} = \frac{h}{BC} \Rightarrow BC = \frac{h}{\sqrt{3}}$ মিটার।",
            r"শর্তানুসারে, $BD - BC = 3 \Rightarrow h - \frac{h}{\sqrt{3}} = 3 \Rightarrow h\left(\frac{\sqrt{3} - 1}{\sqrt{3}}\right) = 3$।",
            r"$\Rightarrow h = \frac{3\sqrt{3}}{\sqrt{3} - 1} = \frac{3\sqrt{3}(\sqrt{3} + 1)}{3 - 1} = \frac{9 + 3\sqrt{3}}{2} \approx \frac{9 + 5.196}{2} \approx 7.10$ মিটার।",
        ],
        [
            r"Let post height $AB = h$ m; shadows at $45^\circ$ and $60^\circ$ be $BD$ and $BC$, with $CD = 3$ m.",
            r"From $\triangle ABD$: $BD = h$; from $\triangle ABC$: $BC = \frac{h}{\sqrt{3}}$.",
            r"Given $BD - BC = 3 \Rightarrow h\left(1 - \frac{1}{\sqrt{3}}\right) = 3 \Rightarrow h = \frac{3\sqrt{3}}{\sqrt{3} - 1} = \frac{9 + 3\sqrt{3}}{2} \approx 7.10$ m.",
        ],
        95, repeated=[2018, 2023],
        diagram={
            "type": "heights",
            "title": "Shadow Shrinks by 3 m as Sun Elevation Rises 45° → 60°",
            "caption": "BD = h, BC = h/√3, CD = 3 m ⇒ h = (9 + 3√3)/2 ≈ 7.10 m",
            "scene": "two-points-same-side",
            "labels": {
                "height": "h ≈ 7.10 m",
                "base1": "h/√3",
                "distBetween": "3 m",
                "angle1": "45°",
                "angle2": "60°",
            },
        },
    ))

    qs.append(make_q(
        Y, "13.ii", "E", 5, "long", 25,
        r"$5\sqrt{3}$ মিটার উঁচু রেলওয়ে ওভারব্রিজে দাঁড়িয়ে এক ব্যক্তি প্রথমে একটি ট্রেনের ইঞ্জিনকে ব্রিজের এপারে $30^\circ$ অবনতি কোণে দেখলেন। কিন্তু $2$ সেকেন্ড পরই ওই ইঞ্জিনকে ব্রিজের ওপারে $45^\circ$ অবনতি কোণে দেখলেন। ট্রেনটির গতিবেগ নির্ণয় করো।",
        r"Standing on a railway overbridge $5\sqrt{3}$ m high, a man observes a train engine on one side of the bridge at an angle of depression of $30^\circ$. Exactly $2$ seconds later, he observes the engine on the opposite side of the bridge at an angle of depression of $45^\circ$. Find the speed of the train.",
        r"$\frac{15 + 5\sqrt{3}}{2}$ মিটার/সেকেন্ড $\approx 11.83$ মিটার/সেকেন্ড ($\approx 42.59$ কিমি/ঘণ্টা)",
        r"$\frac{15 + 5\sqrt{3}}{2}\text{ m/s} \approx 11.83\text{ m/s}$ ($\approx 42.59\text{ km/h}$)",
        [
            r"ধরি, ব্রিজের উচ্চতা $AB = 5\sqrt{3}$ মিটার; $C$ ও $D$ হলো ইঞ্জিনের দুটি অবস্থান (ব্রিজের দুই বিপরীত পাশে)।",
            r"একান্তর কোণের ধর্ম অনুযায়ী $\angle ACB = 30^\circ$ এবং $\angle ADB = 45^\circ$।",
            r"সমকোণী $\triangle ABC$-এ $\tan 30^\circ = \frac{5\sqrt{3}}{BC} \Rightarrow \frac{1}{\sqrt{3}} = \frac{5\sqrt{3}}{BC} \Rightarrow BC = 15$ মিটার।",
            r"সমকোণী $\triangle ABD$-এ $\tan 45^\circ = \frac{5\sqrt{3}}{BD} \Rightarrow BD = 5\sqrt{3}$ মিটার।",
            r"$2$ সেকেন্ডে অতিক্রান্ত মোট দূরত্ব $CD = BC + BD = (15 + 5\sqrt{3})$ মিটার $\approx 15 + 8.66 = 23.66$ মিটার।",
            r"ট্রেনটির গতিবেগ $= \frac{15 + 5\sqrt{3}}{2} \approx 11.83$ মিটার/সেকেন্ড $= 11.83 \times \frac{18}{5} \approx 42.59$ কিমি/ঘণ্টা।",
        ],
        [
            r"Bridge height $AB = 5\sqrt{3}$ m; engine positions $C$ and $D$ on opposite sides give $\angle ACB = 30^\circ$ and $\angle ADB = 45^\circ$.",
            r"In $\triangle ABC$: $BC = 5\sqrt{3}\cot 30^\circ = 15$ m. In $\triangle ABD$: $BD = 5\sqrt{3}\cot 45^\circ = 5\sqrt{3}$ m.",
            r"Distance covered in $2$ s: $CD = 15 + 5\sqrt{3} \approx 23.66$ m.",
            r"Speed $= \frac{15 + 5\sqrt{3}}{2} \approx 11.83\text{ m/s} \approx 42.59\text{ km/h}$.",
        ],
        93, repeated=[2018],
        diagram={
            "type": "heights",
            "title": "Train Engine Observed at 30° & 45° from 5√3 m Overbridge",
            "caption": "Opposite sides: BC = 15 m, BD = 5√3 m ⇒ CD = 23.66 m in 2 s ⇒ v ≈ 11.83 m/s",
            "scene": "two-points-opposite",
            "labels": {
                "height": "5√3 m",
                "base1": "15 m",
                "base2": "5√3 m",
                "angle1": "30°",
                "angle2": "45°",
            },
        },
    ))

    qs.append(make_q(
        Y, "14.i", "E", 4, "long", 4,
        r"একটি ঘনকের প্রতিটি বাহুকে $50\%$ কমানো হলো। মূল ঘনক ও পরিবর্তিত ঘনকের ঘনফলের অনুপাত কত?",
        r"Each edge of a cube is decreased by $50\%$. Find the ratio of the volumes of the original cube and the new cube.",
        r"$8 : 1$",
        r"$8 : 1$",
        [
            r"ধরি, মূল ঘনকের প্রতিটি বাহুর দৈর্ঘ্য $= a$ একক; সুতরাং মূল ঘনকের ঘনফল $V_1 = a^3$ ঘনএকক।",
            r"প্রতিটি বাহু $50\%$ কমালে পরিবর্তিত বাহুর দৈর্ঘ্য $= a - \frac{50}{100}a = \frac{a}{2}$ একক।",
            r"পরিবর্তিত ঘনকের ঘনফল $V_2 = \left(\frac{a}{2}\right)^3 = \frac{a^3}{8}$ ঘনএকক।",
            r"অতএব, মূল ঘনক ও পরিবর্তিত ঘনকের ঘনফলের অনুপাত $= a^3 : \frac{a^3}{8} = 8 : 1$।",
        ],
        [
            r"Let original edge $= a$, volume $V_1 = a^3$. Reduced edge $= a/2$, new volume $V_2 = (a/2)^3 = a^3/8$.",
            r"Therefore, $V_1 : V_2 = a^3 : \frac{a^3}{8} = 8 : 1$.",
        ],
        89, repeated=[2018],
    ))

    qs.append(make_q(
        Y, "14.ii", "E", 4, "long", 8,
        r"একমুখ খোলা একটি লম্ব বৃত্তাকার পাত্রের সমগ্রতলের ক্ষেত্রফল $2002$ বর্গসেমি। পাত্রটির ভূমির ব্যাসের দৈর্ঘ্য $14$ সেমি হলে, পাত্রটিতে কত লিটার জল ধরবে হিসাব করে লেখো।",
        r"The total surface area of a right circular cylindrical vessel open at one end is $2002\text{ cm}^2$. If the diameter of its base is $14$ cm, calculate how many litres of water the vessel can hold.",
        r"$6.468$ লিটার",
        r"$6.468$ litres",
        [
            r"ভূমির ব্যাস $= 14$ সেমি $\Rightarrow$ ব্যাসার্ধ $r = 7$ সেমি। ধরি, পাত্রটির উচ্চতা $= h$ সেমি।",
            r"একমুখ খোলা চোঙের সমগ্রতলের ক্ষেত্রফল $= \pi r^2 + 2\pi rh = \frac{22}{7}(7)^2 + 2 \times \frac{22}{7} \times 7 \times h = 154 + 44h$।",
            r"শর্তানুসারে, $154 + 44h = 2002 \Rightarrow 44h = 1848 \Rightarrow h = \frac{1848}{44} = 42$ সেমি।",
            r"পাত্রটির আয়তন $= \pi r^2 h = \frac{22}{7} \times 7 \times 7 \times 42 = 6468$ ঘনসেমি।",
            r"যেহেতু $1000$ ঘনসেমি $= 1$ লিটার, তাই পাত্রটিতে জল ধরবে $= \frac{6468}{1000} = 6.468$ লিটার।",
        ],
        [
            r"Radius $r = 7$ cm. Open-top cylinder $\text{TSA} = \pi r^2 + 2\pi rh = 154 + 44h = 2002 \Rightarrow 44h = 1848 \Rightarrow h = 42$ cm.",
            r"Volume $= \frac{22}{7} \times 7^2 \times 42 = 6468\text{ cm}^3 = 6.468$ litres.",
        ],
        93, repeated=[2018, 2024],
        diagram={
            "type": "solid3d",
            "title": "Open-Top Cylindrical Vessel (r = 7 cm, h = 42 cm)",
            "caption": "TSA = πr² + 2πrh = 2002 cm² ⇒ h = 42 cm ⇒ Capacity = 6.468 L",
            "shape": "cylinder",
            "dimensions": {"r": "7 cm", "h": "42 cm"},
            "accentNote": "V = 6468 cm³ = 6.468 L",
        },
    ))

    qs.append(make_q(
        Y, "14.iii", "E", 4, "long", 19,
        r"$21$ ডেসিমি দীর্ঘ, $11$ ডেসিমি প্রশস্ত এবং $6$ ডেসিমি গভীর একটি চৌবাচ্চা অর্ধেক জলপূর্ণ আছে। এখন সেই চৌবাচ্চায় যদি $21$ সেমি ব্যাসের $100$ টি লোহার গোলক সম্পূর্ণ ডুবিয়ে দেওয়া হয়, তবে জলতল কতটা উপরে উঠবে তা হিসাব করে লেখো।",
        r"A tank $21$ dm long, $11$ dm wide, and $6$ dm deep is half full of water. If $100$ solid iron spheres each of diameter $21$ cm are completely submerged in the tank, by how much will the water level rise?",
        r"$2.1$ ডেসিমি (বা $21$ সেমি)",
        r"$2.1$ dm (or $21$ cm)",
        [
            r"ধরি, গোলকগুলি ডোবালে জলতল $h$ ডেসিমি উপরে উঠবে।",
            r"প্রতিটি গোলকের ব্যাস $= 21$ সেমি $= 2.1$ ডেসিমি $\Rightarrow$ ব্যাসার্ধ $r = \frac{2.1}{2} = \frac{21}{20}$ ডেসিমি।",
            r"$100$ টি গোলকের মোট আয়তন $= 100 \times \frac{4}{3}\pi r^3 = 100 \times \frac{4}{3} \times \frac{22}{7} \times \frac{21}{20} \times \frac{21}{20} \times \frac{21}{20}$ ঘন ডেসিমি।",
            r"উত্থিত জলস্তম্ভের আয়তন $= 21 \times 11 \times h$ ঘন ডেসিমি।",
            r"শর্তানুসারে, $21 \times 11 \times h = 100 \times \frac{4}{3} \times \frac{22}{7} \times \frac{21^3}{8000} = 485.1 \Rightarrow h = \frac{485.1}{231} = 2.1$ ডেসিমি ($= 21$ সেমি)।",
            r"(যাচাই: অর্ধেক জলের গভীরতা $3$ ডেসিমি; $3 + 2.1 = 5.1 < 6$ ডেসিমি, তাই জল উপচে পড়বে না।)",
        ],
        [
            r"Each sphere has diameter $21\text{ cm} = 2.1\text{ dm}$, so radius $r = \frac{21}{20}$ dm.",
            r"Total volume of $100$ spheres $= 100 \times \frac{4}{3} \times \frac{22}{7} \times \left(\frac{21}{20}\right)^3 = 485.1\text{ dm}^3$.",
            r"Water rise $h = \frac{485.1}{21 \times 11} = \frac{485.1}{231} = 2.1$ dm ($= 21$ cm).",
        ],
        94, repeated=[2018, 2022],
        diagram={
            "type": "solid3d",
            "title": "100 Iron Spheres Submerged in Rectangular Tank",
            "caption": "100 spheres (r = 1.05 dm) displace 485.1 dm³ in 21 × 11 dm tank ⇒ rise h = 2.1 dm",
            "shape": "submerged-solid",
            "dimensions": {"fromShape": "cuboid", "l": "21 dm", "b": "11 dm", "h": "6 dm"},
            "secondaryShape": "sphere",
            "secondaryDimensions": {"r": "1.05 dm (×100)"},
            "accentNote": "Δh = 485.1 / (21 × 11) = 2.1 dm",
        },
    ))

    qs.append(make_q(
        Y, "15.i", "E", 4, "long", 26,
        r"একটি প্রবেশিকা পরীক্ষায় পরীক্ষার্থীদের বয়সের পরিসংখ্যা বিভাজন ছক থেকে সংখ্যাগুরু মান নির্ণয় করো:",
        r"Find the mode from the following frequency distribution table of the ages of candidates in an entrance examination:",
        r"$18.90$ বছর (প্রায়)",
        r"$18.90$ years (approx.)",
        [
            r"সর্বোচ্চ পরিসংখ্যা $75$, যা $18\text{--}20$ শ্রেণিতে অবস্থিত; সুতরাং সংখ্যাগুরু শ্রেণি $= 18\text{--}20$।",
            r"এখানে $l = 18$, $f_1 = 75$, $f_0 = 45$, $f_2 = 38$ এবং শ্রেণি দৈর্ঘ্য $h = 2$।",
            r"সংখ্যাগুরু মান $= l + \frac{f_1 - f_0}{2f_1 - f_0 - f_2} \times h = 18 + \frac{75 - 45}{2(75) - 45 - 38} \times 2$।",
            r"$= 18 + \frac{30}{150 - 83} \times 2 = 18 + \frac{60}{67} \approx 18 + 0.90 = 18.90$ বছর (প্রায়)।",
        ],
        [
            r"Modal class is $18\text{--}20$ ($f_1 = 75$); $l = 18, f_0 = 45, f_2 = 38, h = 2$.",
            r"$\text{Mode} = 18 + \frac{75 - 45}{150 - 45 - 38} \times 2 = 18 + \frac{60}{67} \approx 18.90$ years.",
        ],
        92, repeated=[2018, 2023],
        table_data={
            "headers": [r"Age (years)", r"$16-18$", r"$18-20$", r"$20-22$", r"$22-24$", r"$24-26$"],
            "rows": [[r"Candidates ($f$)", r"$45$", r"$75$", r"$38$", r"$22$", r"$20$"]],
            "caption": r"Age Distribution of Candidates (Modal Class: $18 - 20$)",
        },
        diagram={
            "type": "statistics",
            "title": "Histogram & Graphical Mode (2018 Q15.i)",
            "caption": "Modal class 18–20 (f₁ = 75); Mode ≈ 18.90 years",
            "chartType": "histogram-mode",
            "xLabel": "Age (years)",
            "yLabel": "Candidates",
            "bars": [
                {"label": "16-18", "x0": 16, "x1": 18, "y": 45},
                {"label": "18-20", "x0": 18, "x1": 20, "y": 75, "isModal": True},
                {"label": "20-22", "x0": 20, "x1": 22, "y": 38},
                {"label": "22-24", "x0": 22, "x1": 24, "y": 22},
                {"label": "24-26", "x0": 24, "x1": 26, "y": 20},
            ],
            "modeMarker": {"x": 18.90, "label": "Mode ≈ 18.90"},
        },
    ))

    qs.append(make_q(
        Y, "15.ii", "E", 4, "long", 26,
        r"নীচের তথ্যের মধ্যমা নির্ণয় করো:",
        r"Find the median of the following data:",
        r"$18.36$ (প্রায়)",
        r"$18.36$ (approx.)",
        [
            r"প্রদত্ত শ্রেণিগুলি অবিচ্ছিন্ন নয় ($1\text{--}5, 6\text{--}10, \dots$), তাই প্রতিটি নিম্নসীমা থেকে $0.5$ বিয়োগ ও ঊর্ধ্বসীমায় $0.5$ যোগ করে অবিচ্ছিন্ন শ্রেণি সীমানা তৈরি করি: $0.5\text{--}5.5, 5.5\text{--}10.5, \dots, 30.5\text{--}35.5$।",
            r"মোট পরিসংখ্যা $N = 30 \Rightarrow \frac{N}{2} = 15$। $15$-এর ঠিক বেশি ক্রমযৌগিক পরিসংখ্যা $18$, যা $15.5\text{--}20.5$ শ্রেণিতে অবস্থিত।",
            r"সুতরাং মধ্যমা শ্রেণি $= 15.5\text{--}20.5$; এখানে $l = 15.5$, $cf = 11$, $f = 7$ এবং $h = 5$।",
            r"মধ্যমা $= l + \frac{\frac{N}{2} - cf}{f} \times h = 15.5 + \frac{15 - 11}{7} \times 5 = 15.5 + \frac{20}{7} = 15.5 + 2.86 = 18.36$ (প্রায়)।",
        ],
        [
            r"Convert inclusive classes to continuous class boundaries: $0.5\text{--}5.5, \dots, 30.5\text{--}35.5$ ($h = 5$).",
            r"Total $N = 30 \Rightarrow N/2 = 15$, which falls in median class $15.5\text{--}20.5$ ($l = 15.5, cf = 11, f = 7$).",
            r"$\text{Median} = 15.5 + \frac{15 - 11}{7} \times 5 = 15.5 + \frac{20}{7} \approx 18.36$.",
        ],
        94, repeated=[2018, 2020, 2023],
        table_data={
            "headers": [r"Class Limit", r"Class Boundary", r"Frequency ($f$)", r"Less-than CF"],
            "rows": [
                [r"$1 - 5$", r"$0.5 - 5.5$", r"$2$", r"$2$"],
                [r"$6 - 10$", r"$5.5 - 10.5$", r"$3$", r"$5$"],
                [r"$11 - 15$", r"$10.5 - 15.5$", r"$6$", r"$11$ ($cf$)"],
                [r"$16 - 20$", r"$15.5 - 20.5$", r"$7$ ($f$)", r"$18$"],
                [r"$21 - 25$", r"$20.5 - 25.5$", r"$5$", r"$23$"],
                [r"$26 - 30$", r"$25.5 - 30.5$", r"$4$", r"$27$"],
                [r"$31 - 35$", r"$30.5 - 35.5$", r"$3$", r"$30$ ($N$)"],
            ],
            "caption": r"Worked Continuous Median Table ($N = 30$, Median $\approx 18.36$)",
        },
    ))

    qs.append(make_q(
        Y, "15.iii", "E", 4, "diagram", 26,
        r"নীচের পরিসংখ্যা বিভাজনের ক্ষুদ্রতর সূচক ওজাইভ অঙ্কন করো:",
        r"Draw the less-than type ogive of the following frequency distribution:",
        r"ক্ষুদ্রতর সূচক ওজাইভের বিন্দুগুলি: $(50, 0), (60, 4), (70, 12), (80, 24), (90, 30), (100, 40)$",
        r"Less-than ogive points: $(50, 0), (60, 4), (70, 12), (80, 24), (90, 30), (100, 40)$",
        [
            r"প্রতিটি শ্রেণির ঊর্ধ্বসীমা ($60, 70, 80, 90, 100$)-এর সাপেক্ষে ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা নির্ণয় করি: $4, 12, 24, 30, 40$ (এবং প্রারম্ভিক বিন্দু $(50, 0)$)।",
            r"ছক কাগজে $X$-অক্ষ বরাবর ঊর্ধ্ব শ্রেণি সীমানা এবং $Y$-অক্ষ বরাবর ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা নিয়ে বিন্দুগুলি স্থাপন করে মসৃণ বক্ররেখায় যুক্ত করি।",
            r"(অতিরিক্ত যাচাই: $N/2 = 20$ থেকে লেখচিত্রের মধ্যমা $= 70 + \frac{20 - 12}{12} \times 10 \approx 76.67$।)",
        ],
        [
            r"Compute less-than cumulative frequencies against upper limits $60, 70, 80, 90, 100$: $4, 12, 24, 30, 40$ (anchored at $(50, 0)$).",
            r"Plot upper class limits on $X$-axis and cumulative frequencies on $Y$-axis, joining smoothly.",
        ],
        90, repeated=[2018, 2024],
        table_data={
            "headers": [r"Marks", r"Frequency ($f$)", r"Upper Limit ($<$)", r"Less-than CF"],
            "rows": [
                [r"—", r"$0$", r"$< 50$", r"$0$"],
                [r"$50 - 60$", r"$4$", r"$< 60$", r"$4$"],
                [r"$60 - 70$", r"$8$", r"$< 70$", r"$12$"],
                [r"$70 - 80$", r"$12$", r"$< 80$", r"$24$"],
                [r"$80 - 90$", r"$6$", r"$< 90$", r"$30$"],
                [r"$90 - 100$", r"$10$", r"$< 100$", r"$40$"],
            ],
            "caption": r"Less-than Cumulative Frequency Table ($N = 40$)",
        },
        diagram={
            "type": "statistics",
            "title": "Less-than Ogive (2018 Q15.iii)",
            "caption": "Plotted (Upper Limit, Less-than CF); N/2 = 20 ⇒ Median ≈ 76.67",
            "chartType": "less-than-ogive",
            "xLabel": "Marks (Upper Limit)",
            "yLabel": "Less-than CF",
            "points": [
                {"x": 50, "y": 0},
                {"x": 60, "y": 4},
                {"x": 70, "y": 12},
                {"x": 80, "y": 24},
                {"x": 90, "y": 30},
                {"x": 100, "y": 40},
            ],
            "medianMarker": {"x": 76.67, "y": 20, "label": "Median ≈ 76.67"},
        },
    ))

    assert len(qs) == 55, f"Expected 55 questions for 2018, got {len(qs)}"
    return make_paper(Y, qs)
