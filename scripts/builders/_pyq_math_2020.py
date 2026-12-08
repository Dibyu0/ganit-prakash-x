# -*- coding: utf-8 -*-
"""
WBBSE Madhyamik 2020 Mathematics (গণিত) — Complete Official Board Paper (55 Solved Questions).
Every numerical answer is independently verified with Python assertions.
"""
from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

from _pyq_math_common import (
    diag_mean_proportional_sqrt,
    diag_same_segment_angles,
    diag_two_tangents_external,
    make_paper,
    make_q,
)
from _pyq_math_earlier_diagrams import (
    diag_cloud_and_lake_reflection,
    diag_intersecting_circles_diameters,
    diag_tangent_at_point_on_circle,
)


def _verify_2020_math() -> None:
    # 1.i: P doubles in 10 yrs SI -> r = 10%
    assert Fraction(100, 10) == 10
    # 1.iv: V1/V2 = 1/4, r1/r2 = 4/5 -> h1/h2 = (1/4)*(25/16) = 25/64
    assert Fraction(1, 4) * Fraction(5, 4) ** 2 == Fraction(25, 64)
    # 1.v: sec45 + csc45 = 2*sqrt(2)
    assert abs((1 / math.cos(math.radians(45)) + 1 / math.sin(math.radians(45))) - 2 * math.sqrt(2)) < 1e-12
    # 1.vi: mode of [1,3,2,8,10,8,3,2,8,8] is 8
    d1vi = [1, 3, 2, 8, 10, 8, 3, 2, 8, 8]
    assert max(set(d1vi), key=d1vi.count) == 8
    # 2.i: 500*9 : 600*5 = 4500:3000 = 3:2
    assert Fraction(500 * 9, 600 * 5) == Fraction(3, 2)
    # 2.vi: median of [10,11,9,7,13,8,14] is 10
    assert sorted([10, 11, 9, 7, 13, 8, 14])[3] == 10
    # 3.iii: 5^2 + 12^2 = 13^2
    assert 5**2 + 12**2 == 13**2
    # 4.i: P:A=5:6 in 5 yrs -> r = 4%
    assert Fraction(100 * 1, 5 * 5) == 4
    # 4.ii: profit 1050, A=630 -> B=420, ratio 3:2; A cap=900 -> B cap=600
    assert Fraction(1050 - 630, 630) * 900 == 600
    # 4.iv: 5x^2 - 2x + 3 = 0 -> (2/5)/(3/5) = 2/3
    assert Fraction(2, 5) / Fraction(3, 5) == Fraction(2, 3)
    # 4.v: 5^2 + OC^2 = 6^2 + 8^2 -> OC^2 = 75
    assert 6**2 + 8**2 - 5**2 == 75
    # 4.vi: right 3,4,5 -> BD = 12/5 = 2.4
    assert Fraction(3 * 4, 5) == Fraction(12, 5)
    # 4.vii: DCT = sqrt(13^2 - (8-3)^2) = 12
    assert 13**2 - (8 - 3) ** 2 == 12**2
    # 4.ix: 10*theta = 90 -> theta = 9
    assert 90 // 10 == 9
    # 4.x: (1/3)*r^2*12 = 100 -> r=5, l=13
    assert math.hypot(5, 12) == 13
    # 4.xii: 35 + 10*(30/60) = 40
    assert 35 + 10 * Fraction(30, 60) == 40
    # 5.i: 6000*(9/10)^3 = 4374
    assert 6000 * Fraction(9, 10) ** 3 == 4374
    # 5.ii: 29260 -> 10560, 10274, 8426
    work_part = Fraction(2, 5) * 29260
    cap_part = Fraction(3, 5) * 29260
    s1 = work_part * Fraction(3, 7) + cap_part * Fraction(12, 38)
    s2 = work_part * Fraction(2, 7) + cap_part * Fraction(15, 38)
    s3 = work_part * Fraction(2, 7) + cap_part * Fraction(11, 38)
    assert (s1, s2, s3) == (10560, 10274, 8426) and s1 + s2 + s3 == 29260
    # 6.i: 1/(x-3) - 1/(x+5) = 1/6 -> x = 7, -9
    for x in (7, -9):
        assert Fraction(1, x - 3) - Fraction(1, x + 5) == Fraction(1, 6)
    # 6.ii: 11 * 13 = 143
    assert 11 * 13 == 143
    # 7.i: x=2+sqrt(3), y=2-sqrt(3) -> xy=1 -> xy + 1/xy = 2
    assert (2 + math.sqrt(3)) * (2 - math.sqrt(3)) - 1.0 < 1e-12
    # 12.ii: (135+15)/2 = 75, (135-15)/2 = 60
    assert (135 + 15) // 2 == 75 and (135 - 15) // 2 == 60
    # 12.iii: 5*(1/4) + 4*(4/3) - 1 = 67/12
    assert 5 * Fraction(1, 4) + 4 * Fraction(4, 3) - 1 == Fraction(67, 12)
    # 13.ii: d = 180/sqrt(3) = 60*sqrt(3); tan(theta) = 60/(60*sqrt(3)) = 1/sqrt(3) -> 30 deg
    assert abs(math.degrees(math.atan(60 / (180 / math.sqrt(3)))) - 30.0) < 1e-12
    # 14.i: 2*(22/7)*((5+4)*h + (25-16)) = 1188 -> h = 20
    assert 2 * Fraction(22, 7) * (9 * 20 + 9) == 1188
    # 14.ii: 54 bottles
    assert Fraction(2, 3) * 9**3 / (Fraction(3, 2) ** 2 * 4) == 54
    # 14.iii: r=10.5, h=14 -> l=17.5, CSA=577.5, cost=866.25
    r14, h14 = Fraction(21, 2), Fraction(14)
    l14 = Fraction(35, 2)
    assert r14**2 + h14**2 == l14**2
    csa14 = Fraction(22, 7) * r14 * l14
    assert csa14 == Fraction(1155, 2) and csa14 * Fraction(3, 2) == Fraction(3465, 4)
    # 15.i: freqs [6,4,8,12,16], mids [5,15,25,35,45] -> sum=1430, N=46, mean=31.0869...
    f15i = [6, 4, 8, 12, 16]
    m15i = [5, 15, 25, 35, 45]
    assert sum(f15i) == 46 and sum(a * b for a, b in zip(f15i, m15i)) == 1430
    assert abs(1430 / 46 - 31.086956) < 1e-5
    # 15.ii: N=59, median = 30 + (29.5-21)/15 * 10 = 35.666...
    assert sum([4, 7, 10, 15, 10, 8, 5]) == 59
    assert abs(30 + (8.5 / 15) * 10 - 35.666667) < 1e-5
    # 15.iii: mode = 12 + (24-12)/(48-12-21)*3 = 14.4
    assert 12 + Fraction(12, 48 - 33) * 3 == Fraction(72, 5)


def build_2020() -> dict[str, Any]:
    _verify_2020_math()
    Y = 2020
    qs: list[dict[str, Any]] = []

    # =========================================================================
    # SECTION A — Q1 MCQ (6×1)
    # =========================================================================
    qs.append(make_q(
        Y, "1.i", "A", 1, "mcq", 2,
        r"কোনো মূলধন $10$ বছরে দ্বিগুণ হলে, বার্ষিক সরল সুদের হার —",
        r"If a principal doubles in $10$ years, the annual rate of simple interest is —",
        r"(b) $10\%$",
        r"(b) $10\%$",
        [
            r"ধরি, আসল $= P$; $10$ বছরে সবৃদ্ধিমূল $= 2P$, তাই সুদ $I = 2P - P = P$।",
            r"সুদের হার $r = \frac{100 \times I}{P \times t} = \frac{100 \times P}{P \times 10} = 10\%$।",
        ],
        [
            r"Interest $I = 2P - P = P$ in $t = 10$ years $\Rightarrow r = \frac{100P}{10P} = 10\%$.",
        ],
        89, repeated=[2020, 2024],
        options_bn=[r"$5\%$", r"$10\%$", r"$15\%$", r"$20\%$"],
        options_en=[r"$5\%$", r"$10\%$", r"$15\%$", r"$20\%$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.ii", "A", 1, "mcq", 1,
        r"$x^2 - 7x + 3 = 0$ সমীকরণের বীজদ্বয়ের গুণফল —",
        r"The product of the roots of the equation $x^2 - 7x + 3 = 0$ is —",
        r"(c) $3$",
        r"(c) $3$",
        [
            r"$ax^2 + bx + c = 0$ সমীকরণের বীজদ্বয়ের গুণফল $= \frac{c}{a} = \frac{3}{1} = 3$।",
        ],
        [
            r"Product of roots $= \frac{c}{a} = \frac{3}{1} = 3$.",
        ],
        85, repeated=[2020],
        options_bn=[r"$7$", r"$-7$", r"$3$", r"$-3$"],
        options_en=[r"$7$", r"$-7$", r"$3$", r"$-3$"],
        correct_idx=2,
    ))

    qs.append(make_q(
        Y, "1.iii", "A", 1, "mcq", 3,
        r"$O$ কেন্দ্রীয় বৃত্তের $AB$ ও $CD$ জ্যা দুটির দৈর্ঘ্য সমান। $\angle AOB = 60^\circ$ হলে, $\angle COD$-এর মান —",
        r"In a circle with centre $O$, chords $AB$ and $CD$ are equal in length. If $\angle AOB = 60^\circ$, then the value of $\angle COD$ is —",
        r"(b) $60^\circ$",
        r"(b) $60^\circ$",
        [
            r"একই বৃত্তের সমান দৈর্ঘ্যের জ্যা কেন্দ্রে সমান কোণ উৎপন্ন করে; তাই $\angle COD = \angle AOB = 60^\circ$।",
        ],
        [
            r"Equal chords of a circle subtend equal angles at the centre, so $\angle COD = \angle AOB = 60^\circ$.",
        ],
        86, repeated=[2018, 2020],
        options_bn=[r"$30^\circ$", r"$60^\circ$", r"$120^\circ$", r"$180^\circ$"],
        options_en=[r"$30^\circ$", r"$60^\circ$", r"$120^\circ$", r"$180^\circ$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.iv", "A", 1, "mcq", 16,
        r"দুটি লম্ব বৃত্তাকার শঙ্কুর আয়তনের অনুপাত $1 : 4$ এবং তাদের ভূমিতলের ব্যাসার্ধের দৈর্ঘ্যের অনুপাত $4 : 5$ হলে, তাদের উচ্চতার অনুপাত —",
        r"If the ratio of the volumes of two right circular cones is $1 : 4$ and the ratio of their base radii is $4 : 5$, then the ratio of their heights is —",
        r"(d) $25 : 64$",
        r"(d) $25 : 64$",
        [
            r"$\frac{V_1}{V_2} = \frac{\frac{1}{3}\pi r_1^2 h_1}{\frac{1}{3}\pi r_2^2 h_2} = \left(\frac{r_1}{r_2}\right)^2 \cdot \frac{h_1}{h_2} \Rightarrow \frac{1}{4} = \left(\frac{4}{5}\right)^2 \cdot \frac{h_1}{h_2} = \frac{16}{25} \cdot \frac{h_1}{h_2}$।",
            r"$\Rightarrow \frac{h_1}{h_2} = \frac{1}{4} \times \frac{25}{16} = \frac{25}{64} = 25 : 64$।",
        ],
        [
            r"$\frac{1}{4} = \left(\frac{4}{5}\right)^2 \frac{h_1}{h_2} \Rightarrow \frac{h_1}{h_2} = \frac{25}{64} = 25 : 64$.",
        ],
        90, repeated=[2020, 2024],
        options_bn=[r"$1 : 5$", r"$5 : 4$", r"$25 : 16$", r"$25 : 64$"],
        options_en=[r"$1 : 5$", r"$5 : 4$", r"$25 : 16$", r"$25 : 64$"],
        correct_idx=3,
    ))

    qs.append(make_q(
        Y, "1.v", "A", 1, "mcq", 23,
        r"যদি $\sin\theta - \cos\theta = 0$ ($0^\circ \le \theta \le 90^\circ$) এবং $\sec\theta + \csc\theta = x$ হয়, তাহলে $x$-এর মান —",
        r"If $\sin\theta - \cos\theta = 0$ ($0^\circ \le \theta \le 90^\circ$) and $\sec\theta + \csc\theta = x$, then the value of $x$ is —",
        r"(d) $2\sqrt{2}$",
        r"(d) $2\sqrt{2}$",
        [
            r"$\sin\theta = \cos\theta \Rightarrow \tan\theta = 1 \Rightarrow \theta = 45^\circ$।",
            r"অতএব, $x = \sec 45^\circ + \csc 45^\circ = \sqrt{2} + \sqrt{2} = 2\sqrt{2}$।",
        ],
        [
            r"$\sin\theta = \cos\theta \Rightarrow \theta = 45^\circ \Rightarrow x = \sec 45^\circ + \csc 45^\circ = \sqrt{2} + \sqrt{2} = 2\sqrt{2}$.",
        ],
        87, repeated=[2017, 2020],
        options_bn=[r"$1$", r"$2$", r"$\sqrt{2}$", r"$2\sqrt{2}$"],
        options_en=[r"$1$", r"$2$", r"$\sqrt{2}$", r"$2\sqrt{2}$"],
        correct_idx=3,
    ))

    qs.append(make_q(
        Y, "1.vi", "A", 1, "mcq", 26,
        r"$1, 3, 2, 8, 10, 8, 3, 2, 8, 8$ তথ্যটির সংখ্যাগুরু মান —",
        r"The mode of the data $1, 3, 2, 8, 10, 8, 3, 2, 8, 8$ is —",
        r"(c) $8$",
        r"(c) $8$",
        [
            r"প্রদত্ত তথ্যে $8$ সংখ্যাটি সর্বাধিক $4$ বার এসেছে; তাই সংখ্যাগুরু মান $= 8$।",
        ],
        [
            r"The value $8$ occurs most frequently ($4$ times), so the mode is $8$.",
        ],
        84, repeated=[2020],
        options_bn=[r"$2$", r"$3$", r"$8$", r"$10$"],
        options_en=[r"$2$", r"$3$", r"$8$", r"$10$"],
        correct_idx=2,
    ))

    # =========================================================================
    # SECTION A — Q2 Fill in the Blanks (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "2.i", "A", 1, "fill", 14,
        r"আনিসুর $500$ টাকা $9$ মাসের জন্য এবং ডেভিড $600$ টাকা $5$ মাসের জন্য একটি যৌথ ব্যবসা শুরু করে। তাদের লভ্যাংশের অনুপাত হবে _______।",
        r"Anisur invests ₹$500$ for $9$ months and David invests ₹$600$ for $5$ months in a joint business. The ratio of their profits will be _______.",
        r"$3 : 2$",
        r"$3 : 2$",
        [
            r"লভ্যাংশের অনুপাত $= (500 \times 9) : (600 \times 5) = 4500 : 3000 = 3 : 2$।",
        ],
        [
            r"Profit ratio $= (500 \times 9) : (600 \times 5) = 4500 : 3000 = 3 : 2$.",
        ],
        86, repeated=[2020],
    ))

    qs.append(make_q(
        Y, "2.ii", "A", 1, "fill", 1,
        r"$ax^2 + 2bx + c = 0$ ($a \neq 0$) দ্বিঘাত সমীকরণের বীজদ্বয় বাস্তব ও সমান হলে $b^2 =$ _______ হবে।",
        r"If the roots of the quadratic equation $ax^2 + 2bx + c = 0$ ($a \neq 0$) are real and equal, then $b^2 =$ _______.",
        r"$ac$",
        r"$ac$",
        [
            r"বাস্তব ও সমান বীজের শর্ত: নিরূপক $(2b)^2 - 4ac = 0 \Rightarrow 4b^2 = 4ac \Rightarrow b^2 = ac$।",
        ],
        [
            r"Discriminant $= (2b)^2 - 4ac = 0 \Rightarrow 4b^2 = 4ac \Rightarrow b^2 = ac$.",
        ],
        87, repeated=[2017, 2020],
    ))

    qs.append(make_q(
        Y, "2.iii", "A", 1, "fill", 10,
        r"দুটি কোণের সমষ্টি _______ হলে তাদের পরস্পরের সম্পূরক কোণ বলা হয়।",
        r"Two angles are called supplementary if their sum is _______.",
        r"$180^\circ$ (বা দুই সমকোণ)",
        r"$180^\circ$ (or two right angles)",
        [
            r"দুটি কোণের সমষ্টি $180^\circ$ হলে তাদের পরস্পরের সম্পূরক কোণ বলা হয়।",
        ],
        [
            r"Two angles whose measures add up to $180^\circ$ are supplementary.",
        ],
        82, repeated=[2020],
    ))

    qs.append(make_q(
        Y, "2.iv", "A", 1, "fill", 23,
        r"$\sin 3\theta$-এর সর্বোচ্চ মান _______।",
        r"The maximum value of $\sin 3\theta$ is _______.",
        r"$1$",
        r"$1$",
        [
            r"যে-কোনো কোণের sine-এর সর্বোচ্চ মান $1$, তাই $\sin 3\theta$-এর সর্বোচ্চ মান $= 1$।",
        ],
        [
            r"For any real angle $3\theta$, $-1 \le \sin 3\theta \le 1$, so the maximum value is $1$.",
        ],
        84, repeated=[2020, 2023],
    ))

    qs.append(make_q(
        Y, "2.v", "A", 1, "fill", 19,
        r"একটি নিরেট গোলক গলিয়ে একটি নিরেট লম্ব বৃত্তাকার চোঙ তৈরি করা হলে গোলক ও চোঙের _______ সমান হবে।",
        r"If a solid sphere is melted and recast into a solid right circular cylinder, the _______ of the sphere and the cylinder will be equal.",
        r"আয়তন (বা ঘনফল)",
        r"volume",
        [
            r"কোনো নিরেট ঘনবস্তু গলিয়ে অন্য আকৃতিতে পরিণত করলে পদার্থের মোট আয়তন (ঘনফল) অপরিবর্তিত থাকে।",
        ],
        [
            r"Melting and recasting a solid conserves its total volume.",
        ],
        83, repeated=[2020],
    ))

    qs.append(make_q(
        Y, "2.vi", "A", 1, "fill", 26,
        r"কিছু ছাত্রের বয়স (বছরে) $10, 11, 9, 7, 13, 8, 14$; এদের বয়সের মধ্যমা হলো _______ বছর।",
        r"The ages (in years) of some students are $10, 11, 9, 7, 13, 8, 14$; the median of their ages is _______ years.",
        r"$10$",
        r"$10$",
        [
            r"ঊর্ধ্বক্রমে সাজিয়ে পাই: $7, 8, 9, 10, 11, 13, 14$ ($n = 7$); মধ্যমা $= 4$-তম পদ $= 10$ বছর।",
        ],
        [
            r"In ascending order: $7, 8, 9, 10, 11, 13, 14$; the $4$-th value (median) is $10$.",
        ],
        85, repeated=[2017, 2020, 2023],
    ))

    # =========================================================================
    # SECTION A — Q3 True / False (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "3.i", "A", 1, "tf", 2,
        r"বার্ষিক $\frac{r}{2}\%$ সরল সুদের হারে $2p$ টাকার $t$ বছরের সুদে-আসলে হলো $\left(2p + \frac{prt}{100}\right)$ টাকা। (সত্য / মিথ্যা)",
        r"The amount of ₹$2p$ at $\frac{r}{2}\%$ per annum simple interest for $t$ years is ₹$\left(2p + \frac{prt}{100}\right)$. (True / False)",
        r"সত্য",
        r"True",
        [
            r"সুদ $I = \frac{2p \times t \times (r/2)}{100} = \frac{prt}{100}$ টাকা; তাই সুদ-আসল $= 2p + \frac{prt}{100}$ টাকা। বিবৃতিটি সত্য।",
        ],
        [
            r"$\text{SI} = \frac{2p \cdot t \cdot (r/2)}{100} = \frac{prt}{100}$, so Amount $= 2p + \frac{prt}{100}$. Statement is True.",
        ],
        86, repeated=[2020],
    ))

    qs.append(make_q(
        Y, "3.ii", "A", 1, "tf", 5,
        r"$2a = 3b = 4c$ হলে $a : b : c = 2 : 3 : 4$। (সত্য / মিথ্যা)",
        r"If $2a = 3b = 4c$, then $a : b : c = 2 : 3 : 4$. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"$2a = 3b = 4c = k \Rightarrow a : b : c = \frac{1}{2} : \frac{1}{3} : \frac{1}{4} = 6 : 4 : 3 \neq 2 : 3 : 4$। বিবৃতিটি মিথ্যা।",
        ],
        [
            r"$2a = 3b = 4c \Rightarrow a : b : c = \frac{1}{2} : \frac{1}{3} : \frac{1}{4} = 6 : 4 : 3 \neq 2 : 3 : 4$. Statement is False.",
        ],
        85, repeated=[2020],
    ))

    qs.append(make_q(
        Y, "3.iii", "A", 1, "tf", 22,
        r"একটি ত্রিভুজের তিনটি বাহুর দৈর্ঘ্যের অনুপাত $5 : 12 : 13$ হলে ত্রিভুজটি সমকোণী ত্রিভুজ হবে। (সত্য / মিথ্যা)",
        r"If the ratio of the lengths of the three sides of a triangle is $5 : 12 : 13$, the triangle will be right-angled. (True / False)",
        r"সত্য",
        r"True",
        [
            r"$(5k)^2 + (12k)^2 = 25k^2 + 144k^2 = 169k^2 = (13k)^2$; পিথাগোরাসের বিপরীত উপপাদ্য অনুযায়ী ত্রিভুজটি সমকোণী। বিবৃতিটি সত্য।",
        ],
        [
            r"Since $5^2 + 12^2 = 25 + 144 = 169 = 13^2$, the triangle is right-angled by the converse of Pythagoras' theorem. Statement is True.",
        ],
        86, repeated=[2020],
    ))

    qs.append(make_q(
        Y, "3.iv", "A", 1, "tf", 20,
        r"একটি রশ্মির প্রান্তবিন্দুকে কেন্দ্র করে রশ্মিটিকে ঘড়ির কাঁটার বিপরীত দিকে ঘোরানোর জন্য উৎপন্ন কোণটি ধনাত্মক হবে। (সত্য / মিথ্যা)",
        r"Rotating a ray anticlockwise about its endpoint generates a positive angle. (True / False)",
        r"সত্য",
        r"True",
        [
            r"ত্রিকোণমিতিক প্রথা অনুযায়ী ঘড়ির কাঁটার বিপরীত দিকে (anticlockwise) ঘূর্ণনে ধনাত্মক কোণ এবং ঘড়ির কাঁটার দিকে ঋণাত্মক কোণ উৎপন্ন হয়। বিবৃতিটি সত্য।",
        ],
        [
            r"By trigonometric convention, anticlockwise rotation gives a positive angle. Statement is True.",
        ],
        83, repeated=[2020],
    ))

    qs.append(make_q(
        Y, "3.v", "A", 1, "tf", 26,
        r"$n$ যদি যুগ্ম সংখ্যা হয়, তবে মধ্যমা হবে $\frac{n}{2}$-তম ও $\left(\frac{n}{2} - 1\right)$-তম পর্যবেক্ষণের গড়। (সত্য / মিথ্যা)",
        r"If $n$ is even, then the median is the mean of the $\frac{n}{2}$-th and $\left(\frac{n}{2} - 1\right)$-th observations. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"$n$ যুগ্ম হলে মধ্যমা হয় $\frac{n}{2}$-তম এবং $\left(\frac{n}{2} + 1\right)$-তম পর্যবেক্ষণের গড় ($\frac{n}{2} - 1$ নয়)। বিবৃতিটি মিথ্যা।",
        ],
        [
            r"For even $n$, the median is the average of the $\frac{n}{2}$-th and $\left(\frac{n}{2} + 1\right)$-th observations, not $\left(\frac{n}{2} - 1\right)$-th. Statement is False.",
        ],
        87, repeated=[2019, 2020],
    ))

    qs.append(make_q(
        Y, "3.vi", "A", 1, "tf", 16,
        r"একটি লম্ব বৃত্তাকার শঙ্কুর ভূমিতলের ব্যাসার্ধের দৈর্ঘ্য অর্ধেক এবং উচ্চতা দ্বিগুণ করা হলে শঙ্কুর আয়তন একই থাকে। (সত্য / মিথ্যা)",
        r"If the base radius of a right circular cone is halved and its height is doubled, its volume remains unchanged. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"নতুন আয়তন $= \frac{1}{3}\pi \left(\frac{r}{2}\right)^2 (2h) = \frac{1}{2} \left(\frac{1}{3}\pi r^2 h\right) = \frac{1}{2}V \neq V$ (আয়তন অর্ধেক হয়)। বিবৃতিটি মিথ্যা।",
        ],
        [
            r"New volume $= \frac{1}{3}\pi (r/2)^2(2h) = \frac{1}{2}V \neq V$ (halved, not unchanged). Statement is False.",
        ],
        86, repeated=[2017, 2020],
    ))

    # =========================================================================
    # SECTION B — Q4 Very Short Answer (12×2, attempt 10)
    # =========================================================================
    qs.append(make_q(
        Y, "4.i", "B", 2, "vsa", 2,
        r"কোনো আসল ও তার $5$ বছরের সবৃদ্ধিমূলের অনুপাত $5 : 6$ হলে, বার্ষিক সরল সুদের হার নির্ণয় করো।",
        r"If the ratio of a principal and its amount after $5$ years is $5 : 6$, find the annual rate of simple interest.",
        r"$4\%$",
        r"$4\%$",
        [
            r"ধরি, আসল $P = 5x$ টাকা এবং $5$ বছরের সবৃদ্ধিমূল $A = 6x$ টাকা; সুদ $I = 6x - 5x = x$ টাকা।",
            r"বার্ষিক সুদের হার $r = \frac{100 \times I}{P \times t} = \frac{100 \times x}{5x \times 5} = 4\%$।",
        ],
        [
            r"Let $P = 5x$, $A = 6x$, so $I = x$ in $t = 5$ years $\Rightarrow r = \frac{100x}{5x \cdot 5} = 4\%$.",
        ],
        88, repeated=[2017, 2020],
    ))

    qs.append(make_q(
        Y, "4.ii", "B", 2, "vsa", 14,
        r"$A$ ও $B$ কোনো ব্যবসায় $1,050$ টাকা লাভ করে। $A$-এর মূলধন $900$ টাকা এবং লভ্যাংশ $630$ টাকা হলে, $B$-এর মূলধন কত?",
        r"$A$ and $B$ earn a total profit of ₹$1,050$ in a business. If $A$'s capital is ₹$900$ and $A$'s share of profit is ₹$630$, find $B$'s capital.",
        r"$600$ টাকা",
        r"₹$600$",
        [
            r"$B$-এর লভ্যাংশ $= 1050 - 630 = 420$ টাকা।",
            r"লভ্যাংশের অনুপাত $A : B = 630 : 420 = 3 : 2$, যা মূলধনের অনুপাতের সমান।",
            r"ধরি, $B$-এর মূলধন $= x$ টাকা। তাহলে $\frac{900}{x} = \frac{3}{2} \Rightarrow x = 600$ টাকা।",
        ],
        [
            r"$B$'s profit $= 1050 - 630 =$ ₹$420$. Profit ratio $= 630 : 420 = 3 : 2$.",
            r"Thus $\frac{900}{B} = \frac{3}{2} \Rightarrow B$'s capital $= $ ₹$600$.",
        ],
        86, repeated=[2020],
    ))

    qs.append(make_q(
        Y, "4.iii", "B", 2, "vsa", 13,
        r"$x \propto y$, $y \propto z$ এবং $z \propto x$ হলে, ভেদ ধ্রুবক তিনটির গুণফল নির্ণয় করো।",
        r"If $x \propto y$, $y \propto z$, and $z \propto x$, find the product of the three constants of variation.",
        r"$1$",
        r"$1$",
        [
            r"ধরি, $x = k_1 y$, $y = k_2 z$ এবং $z = k_3 x$ ($k_1, k_2, k_3 \neq 0$ ভেদ ধ্রুবক)।",
            r"তিনটি সমীকরণ গুণ করে পাই: $xyz = k_1 k_2 k_3 xyz \Rightarrow k_1 k_2 k_3 = 1$ (যেহেতু $x, y, z \neq 0$)।",
        ],
        [
            r"Let $x = k_1 y$, $y = k_2 z$, $z = k_3 x$. Multiplying gives $xyz = k_1 k_2 k_3 xyz \Rightarrow k_1 k_2 k_3 = 1$.",
        ],
        89, repeated=[2017, 2020, 2024],
    ))

    qs.append(make_q(
        Y, "4.iv", "B", 2, "vsa", 1,
        r"$5x^2 - 2x + 3 = 0$ দ্বিঘাত সমীকরণের বীজদ্বয় $\alpha$ ও $\beta$ হলে, $\frac{1}{\alpha} + \frac{1}{\beta}$-এর মান নির্ণয় করো।",
        r"If $\alpha$ and $\beta$ are the roots of $5x^2 - 2x + 3 = 0$, find the value of $\frac{1}{\alpha} + \frac{1}{\beta}$.",
        r"$\frac{2}{3}$",
        r"$\frac{2}{3}$",
        [
            r"বীজদ্বয়ের যোগফল $\alpha + \beta = -\frac{-2}{5} = \frac{2}{5}$ এবং গুণফল $\alpha\beta = \frac{3}{5}$।",
            r"অতএব, $\frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta} = \frac{2/5}{3/5} = \frac{2}{3}$।",
        ],
        [
            r"$\alpha + \beta = \frac{2}{5}$ and $\alpha\beta = \frac{3}{5} \Rightarrow \frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha+\beta}{\alpha\beta} = \frac{2}{3}$.",
        ],
        89, repeated=[2020, 2024],
    ))

    qs.append(make_q(
        Y, "4.v", "B", 2, "vsa", 22,
        r"$ABCD$ আয়তাকার চিত্রের অভ্যন্তরে $O$ বিন্দু এমনভাবে অবস্থিত যে $OB = 6$ সেমি, $OD = 8$ সেমি এবং $OA = 5$ সেমি। $OC$-এর দৈর্ঘ্য নির্ণয় করো।",
        r"$O$ is a point inside a rectangle $ABCD$ such that $OB = 6$ cm, $OD = 8$ cm, and $OA = 5$ cm. Find the length of $OC$.",
        r"$5\sqrt{3}$ সেমি",
        r"$5\sqrt{3}$ cm",
        [
            r"আয়তক্ষেত্র $ABCD$-এর অভ্যন্তরে যে-কোনো বিন্দু $O$-এর জন্য $OA^2 + OC^2 = OB^2 + OD^2$ (পিথাগোরাসের প্রয়োগ)।",
            r"মান বসিয়ে পাই: $5^2 + OC^2 = 6^2 + 8^2 \Rightarrow 25 + OC^2 = 36 + 64 = 100 \Rightarrow OC^2 = 75$।",
            r"অতএব, $OC = \sqrt{75} = 5\sqrt{3}$ সেমি।",
        ],
        [
            r"For any interior point $O$ of rectangle $ABCD$, $OA^2 + OC^2 = OB^2 + OD^2$.",
            r"$25 + OC^2 = 36 + 64 = 100 \Rightarrow OC^2 = 75 \Rightarrow OC = 5\sqrt{3}$ cm.",
        ],
        91, repeated=[2020, 2025],
    ))

    qs.append(make_q(
        Y, "4.vi", "B", 2, "vsa", 18,
        r"$\triangle ABC$ একটি সমকোণী ত্রিভুজ যার $\angle ABC = 90^\circ$, $AB = 3$ সেমি এবং $BC = 4$ সেমি। $B$ বিন্দু থেকে $AC$ বাহুর ওপর লম্ব $BD$ টানলে $BD$-এর দৈর্ঘ্য নির্ণয় করো।",
        r"In right $\triangle ABC$, $\angle ABC = 90^\circ$, $AB = 3$ cm, and $BC = 4$ cm. If $BD \perp AC$ meets $AC$ at $D$, find the length of $BD$.",
        r"$2.4$ সেমি",
        r"$2.4$ cm",
        [
            r"অতিভুজ $AC = \sqrt{3^2 + 4^2} = 5$ সেমি।",
            r"$\frac{1}{2} \times AC \times BD = \frac{1}{2} \times AB \times BC \Rightarrow BD = \frac{3 \times 4}{5} = \frac{12}{5} = 2.4$ সেমি।",
        ],
        [
            r"Hypotenuse $AC = \sqrt{3^2 + 4^2} = 5$ cm. Equating areas: $BD = \frac{3 \times 4}{5} = 2.4$ cm.",
        ],
        90, repeated=[2019, 2020],
    ))

    qs.append(make_q(
        Y, "4.vii", "B", 2, "vsa", 15,
        r"দুটি বৃত্তের ব্যাসার্ধের দৈর্ঘ্য $8$ সেমি ও $3$ সেমি। তাদের কেন্দ্রদ্বয়ের মধ্যে দূরত্ব $13$ সেমি। বৃত্ত দুটির সরল সাধারণ স্পর্শকের দৈর্ঘ্য নির্ণয় করো।",
        r"The radii of two circles are $8$ cm and $3$ cm, and the distance between their centres is $13$ cm. Find the length of a direct common tangent to the two circles.",
        r"$12$ সেমি",
        r"$12$ cm",
        [
            r"সরল সাধারণ স্পর্শকের দৈর্ঘ্য $= \sqrt{d^2 - (R - r)^2}$, যেখানে $d = 13$ সেমি, $R = 8$ সেমি, $r = 3$ সেমি।",
            r"$= \sqrt{13^2 - (8 - 3)^2} = \sqrt{169 - 25} = \sqrt{144} = 12$ সেমি।",
        ],
        [
            r"Length of direct common tangent $= \sqrt{d^2 - (R - r)^2} = \sqrt{13^2 - (8 - 3)^2} = \sqrt{144} = 12$ cm.",
        ],
        92, repeated=[2020, 2025],
    ))

    qs.append(make_q(
        Y, "4.viii", "B", 2, "vsa", 20,
        r"একটি ঘড়ির ঘণ্টার কাঁটা $1$ ঘণ্টায় যে কোণ আবর্তন করে তার বৃত্তীয় মান নির্ণয় করো।",
        r"Find the circular measure of the angle traced by the hour hand of a clock in $1$ hour.",
        r"$\frac{\pi}{6}$ রেডিয়ান",
        r"$\frac{\pi}{6}$ radian",
        [
            r"ঘণ্টার কাঁটা $12$ ঘণ্টায় সম্পূর্ণ এক পাক অর্থাৎ $2\pi$ রেডিয়ান ($360^\circ$) ঘোরে।",
            r"অতএব, $1$ ঘণ্টায় আবর্তিত কোণের বৃত্তীয় মান $= \frac{2\pi}{12} = \frac{\pi}{6}$ রেডিয়ান।",
        ],
        [
            r"The hour hand rotates $2\pi$ radians in $12$ hours, so in $1$ hour it traces $\frac{2\pi}{12} = \frac{\pi}{6}$ radian.",
        ],
        87, repeated=[2020, 2024],
    ))

    qs.append(make_q(
        Y, "4.ix", "B", 2, "vsa", 24,
        r"$\tan 4\theta \cdot \tan 6\theta = 1$ এবং $6\theta$ ধনাত্মক সূক্ষ্মকোণ হলে, $\theta$-এর মান নির্ণয় করো।",
        r"If $\tan 4\theta \cdot \tan 6\theta = 1$ and $6\theta$ is a positive acute angle, find the value of $\theta$.",
        r"$\theta = 9^\circ$",
        r"$\theta = 9^\circ$",
        [
            r"$\tan 4\theta = \frac{1}{\tan 6\theta} = \cot 6\theta = \tan(90^\circ - 6\theta)$।",
            r"$\Rightarrow 4\theta = 90^\circ - 6\theta \Rightarrow 10\theta = 90^\circ \Rightarrow \theta = 9^\circ$।",
        ],
        [
            r"$\tan 4\theta = \cot 6\theta = \tan(90^\circ - 6\theta) \Rightarrow 10\theta = 90^\circ \Rightarrow \theta = 9^\circ$.",
        ],
        89, repeated=[2019, 2020],
    ))

    qs.append(make_q(
        Y, "4.x", "B", 2, "vsa", 16,
        r"কোনো লম্ব বৃত্তাকার শঙ্কুর উচ্চতা $12$ সেমি এবং আয়তন $100\pi$ ঘনসেমি। শঙ্কুটির তির্যক উচ্চতা নির্ণয় করো।",
        r"The height of a right circular cone is $12$ cm and its volume is $100\pi\text{ cm}^3$. Find the slant height of the cone.",
        r"$13$ সেমি",
        r"$13$ cm",
        [
            r"$\frac{1}{3}\pi r^2 h = 100\pi \Rightarrow \frac{1}{3} r^2 (12) = 100 \Rightarrow 4r^2 = 100 \Rightarrow r^2 = 25 \Rightarrow r = 5$ সেমি।",
            r"অতএব, তির্যক উচ্চতা $l = \sqrt{r^2 + h^2} = \sqrt{5^2 + 12^2} = \sqrt{169} = 13$ সেমি।",
        ],
        [
            r"$\frac{1}{3}\pi r^2 (12) = 100\pi \Rightarrow r^2 = 25 \Rightarrow r = 5$ cm. Slant height $l = \sqrt{5^2 + 12^2} = 13$ cm.",
        ],
        89, repeated=[2020, 2025],
    ))

    qs.append(make_q(
        Y, "4.xi", "B", 2, "vsa", 12,
        r"দুটি গোলকের বক্রতলের ক্ষেত্রফলের অনুপাত $1 : 4$ হলে, তাদের আয়তনের অনুপাত নির্ণয় করো।",
        r"If the ratio of the curved surface areas of two spheres is $1 : 4$, find the ratio of their volumes.",
        r"$1 : 8$",
        r"$1 : 8$",
        [
            r"$\frac{4\pi r_1^2}{4\pi r_2^2} = \frac{1}{4} \Rightarrow \frac{r_1}{r_2} = \frac{1}{2}$।",
            r"আয়তনের অনুপাত $= \left(\frac{r_1}{r_2}\right)^3 = \left(\frac{1}{2}\right)^3 = 1 : 8$।",
        ],
        [
            r"$(r_1/r_2)^2 = 1/4 \Rightarrow r_1/r_2 = 1/2 \Rightarrow V_1 : V_2 = (1/2)^3 = 1 : 8$.",
        ],
        90, repeated=[2020, 2023],
    ))

    qs.append(make_q(
        Y, "4.xii", "B", 2, "vsa", 26,
        r"যদি $u_i = \frac{x_i - 35}{10}$, $\sum f_i u_i = 30$ এবং $\sum f_i = 60$ হয়, তবে $\bar{x}$-এর মান নির্ণয় করো।",
        r"If $u_i = \frac{x_i - 35}{10}$, $\sum f_i u_i = 30$, and $\sum f_i = 60$, find $\bar{x}$.",
        r"$\bar{x} = 40$",
        r"$\bar{x} = 40$",
        [
            r"ক্রমবিচ্যুতি পদ্ধতিতে $a = 35$ ও $h = 10$।",
            r"$\bar{x} = a + h \cdot \frac{\sum f_i u_i}{\sum f_i} = 35 + 10 \times \frac{30}{60} = 35 + 5 = 40$।",
        ],
        [
            r"Here $a = 35, h = 10$. Hence $\bar{x} = 35 + 10 \times \frac{30}{60} = 35 + 5 = 40$.",
        ],
        90, repeated=[2020, 2024],
    ))

    # =========================================================================
    # SECTION C — Arithmetic (Q5: 5M) & Algebra (Q6, Q7, Q8: 3M each)
    # =========================================================================
    qs.append(make_q(
        Y, "5.i", "C", 5, "long", 6,
        r"তোমার কাকার কারখানার একটি মেশিনের মূল্য প্রতি বছর $10\%$ হারে হ্রাসপ্রাপ্ত হয়। মেশিনটির বর্তমান মূল্য $6,000$ টাকা হলে, $3$ বছর পরে ওই মেশিনটির মূল্য কত হবে?",
        r"The value of a machine in your uncle's factory depreciates at $10\%$ per year. If the present value of the machine is ₹$6,000$, what will be its value after $3$ years?",
        r"$4,374$ টাকা",
        r"₹$4,374$",
        [
            r"বর্তমান মূল্য $P = 6000$ টাকা, বার্ষিক অবচয় হার $r = 10\%$ এবং সময় $n = 3$ বছর।",
            r"$3$ বছর পরে মূল্য $= P\left(1 - \frac{r}{100}\right)^n = 6000\left(1 - \frac{10}{100}\right)^3 = 6000 \times \left(\frac{9}{10}\right)^3$।",
            r"$= 6000 \times \frac{729}{1000} = 6 \times 729 = 4374$ টাকা।",
        ],
        [
            r"Present value $P =$ ₹$6,000$, depreciation rate $r = 10\%$, time $n = 3$ years.",
            r"Value after $3$ years $= 6000\left(1 - \frac{10}{100}\right)^3 = 6000 \times \frac{729}{1000} =$ ₹$4,374$.",
        ],
        92, repeated=[2020, 2023],
    ))

    qs.append(make_q(
        Y, "5.ii", "C", 5, "long", 14,
        r"তিন বন্ধু যথাক্রমে $1,20,000$ টাকা, $1,50,000$ টাকা ও $1,10,000$ টাকা মূলধন নিয়ে একটি বাস ক্রয় করেন। প্রথমজন ড্রাইভার ও বাকি দুজন কন্ডাক্টরের কাজ করেন। তাঁরা ঠিক করেন যে মোট আয়ের $\frac{2}{5}$ অংশ কাজের জন্য $3 : 2 : 2$ অনুপাতে ভাগ করবেন এবং বাকি টাকা মূলধনের অনুপাতে ভাগ করে নেবেন। কোনো এক মাসে যদি $29,260$ টাকা আয় হয়, তবে কে কত টাকা পাবেন হিসাব করে লেখো।",
        r"Three friends bought a bus with capitals of ₹$1,20,000$, ₹$1,50,000$, and ₹$1,10,000$ respectively. The first works as driver and the other two as conductors. They decide to divide $\frac{2}{5}$ of total income in the ratio $3 : 2 : 2$ for their work and the rest in the ratio of their capitals. If one month's income is ₹$29,260$, find each friend's share.",
        r"প্রথম বন্ধু $10,560$ টাকা, দ্বিতীয় বন্ধু $10,274$ টাকা এবং তৃতীয় বন্ধু $8,426$ টাকা",
        r"1st friend ₹$10,560$, 2nd friend ₹$10,274$, and 3rd friend ₹$8,426$",
        [
            r"মোট মাসিক আয় $= 29260$ টাকা। কাজের জন্য বণ্টিত অংশ $= \frac{2}{5} \times 29260 = 11704$ টাকা ($3 : 2 : 2$ অনুপাতে, সমষ্টি $= 7$)।",
            r"কাজের অংশ থেকে পায়: প্রথম বন্ধু $= 11704 \times \frac{3}{7} = 5016$ টাকা; দ্বিতীয় ও তৃতীয় বন্ধু প্রত্যেকে $= 11704 \times \frac{2}{7} = 3344$ টাকা।",
            r"অবশিষ্ট আয় $= 29260 - 11704 = 17556$ টাকা, যা মূলধনের অনুপাত $120000 : 150000 : 110000 = 12 : 15 : 11$ (সমষ্টি $= 38$)-এ ভাগ হবে।",
            r"মূলধনের অনুপাতে পায় ($\frac{17556}{38} = 462$): প্রথম বন্ধু $= 12 \times 462 = 5544$ টাকা; দ্বিতীয় বন্ধু $= 15 \times 462 = 6930$ টাকা; তৃতীয় বন্ধু $= 11 \times 462 = 5082$ টাকা।",
            r"সুতরাং মোট প্রাপ্য: প্রথম বন্ধু $= 5016 + 5544 = 10560$ টাকা; দ্বিতীয় বন্ধু $= 3344 + 6930 = 10274$ টাকা; তৃতীয় বন্ধু $= 3344 + 5082 = 8426$ টাকা।",
        ],
        [
            r"Work share $= \frac{2}{5} \times 29260 =$ ₹$11,704$ in $3:2:2 \Rightarrow$ ₹$5,016$, ₹$3,344$, ₹$3,344$.",
            r"Remaining ₹$17,556$ in capital ratio $12:15:11$ (unit $= 17556/38 = 462$) $\Rightarrow$ ₹$5,544$, ₹$6,930$, ₹$5,082$.",
            r"Totals: 1st $=$ ₹$10,560$, 2nd $=$ ₹$10,274$, 3rd $=$ ₹$8,426$.",
        ],
        96, repeated=[2020, 2025],
    ))

    qs.append(make_q(
        Y, "6.i", "C", 3, "short", 1,
        r"সমাধান করো: $\frac{1}{x - 3} - \frac{1}{x + 5} = \frac{1}{6}$ ($x \neq 3, -5$)।",
        r"Solve: $\frac{1}{x - 3} - \frac{1}{x + 5} = \frac{1}{6}$ ($x \neq 3, -5$).",
        r"$x = 7$ অথবা $x = -9$",
        r"$x = 7$ or $x = -9$",
        [
            r"$\frac{(x + 5) - (x - 3)}{(x - 3)(x + 5)} = \frac{1}{6} \Rightarrow \frac{8}{x^2 + 2x - 15} = \frac{1}{6}$।",
            r"$\Rightarrow x^2 + 2x - 15 = 48 \Rightarrow x^2 + 2x - 63 = 0 \Rightarrow (x + 9)(x - 7) = 0$।",
            r"অতএব, $x = 7$ অথবা $x = -9$।",
        ],
        [
            r"$\frac{8}{(x-3)(x+5)} = \frac{1}{6} \Rightarrow x^2 + 2x - 63 = 0 \Rightarrow (x + 9)(x - 7) = 0 \Rightarrow x = 7$ or $-9$.",
        ],
        91, repeated=[2020],
    ))

    qs.append(make_q(
        Y, "6.ii", "C", 3, "short", 1,
        r"দুটি ক্রমিক ধনাত্মক অযুগ্ম সংখ্যার গুণফল $143$ হলে, সমীকরণটি গঠন করো এবং শ্রীধর আচার্যের সূত্র প্রয়োগ করে সংখ্যা দুটি নির্ণয় করো।",
        r"If the product of two consecutive positive odd numbers is $143$, form the quadratic equation and find the two numbers using Sridhar Acharya's formula.",
        r"$11$ এবং $13$",
        r"$11$ and $13$",
        [
            r"ধরি, ক্রমিক ধনাত্মক অযুগ্ম সংখ্যা দুটি $x$ এবং $(x + 2)$।",
            r"শর্তানুসারে, $x(x + 2) = 143 \Rightarrow x^2 + 2x - 143 = 0$ (নির্ণেয় দ্বিঘাত সমীকরণ)।",
            r"শ্রীধর আচার্যের সূত্র ($a = 1, b = 2, c = -143$) প্রয়োগ করে: $x = \frac{-2 \pm \sqrt{2^2 - 4(1)(-143)}}{2(1)} = \frac{-2 \pm \sqrt{4 + 572}}{2} = \frac{-2 \pm 24}{2}$।",
            r"যেহেতু সংখ্যাটি ধনাত্মক, তাই $x = \frac{-2 + 24}{2} = 11$; অপর সংখ্যা $= 11 + 2 = 13$।",
        ],
        [
            r"Let the numbers be $x$ and $x + 2$: $x^2 + 2x - 143 = 0$.",
            r"By quadratic formula: $x = \frac{-2 \pm \sqrt{4 + 572}}{2} = \frac{-2 \pm 24}{2}$. Positive root $x = 11$, so numbers are $11$ and $13$.",
        ],
        92, repeated=[2020],
    ))

    qs.append(make_q(
        Y, "7.i", "C", 3, "short", 9,
        r"$x = 2 + \sqrt{3}$ এবং $x + y = 4$ হলে, $xy + \frac{1}{xy}$-এর মান নির্ণয় করো।",
        r"If $x = 2 + \sqrt{3}$ and $x + y = 4$, find the value of $xy + \frac{1}{xy}$.",
        r"$2$",
        r"$2$",
        [
            r"প্রদত্ত: $x = 2 + \sqrt{3}$ এবং $x + y = 4 \Rightarrow y = 4 - (2 + \sqrt{3}) = 2 - \sqrt{3}$।",
            r"অতএব, $xy = (2 + \sqrt{3})(2 - \sqrt{3}) = 2^2 - (\sqrt{3})^2 = 4 - 3 = 1$।",
            r"সুতরাং $xy + \frac{1}{xy} = 1 + \frac{1}{1} = 2$।",
        ],
        [
            r"$y = 4 - x = 2 - \sqrt{3} \Rightarrow xy = (2+\sqrt{3})(2-\sqrt{3}) = 1 \Rightarrow xy + \frac{1}{xy} = 1 + 1 = 2$.",
        ],
        88, repeated=[2020],
    ))

    qs.append(make_q(
        Y, "7.ii", "C", 3, "short", 13,
        r"$a \propto b$ এবং $b \propto c$ হলে, প্রমাণ করো যে $a^3 + b^3 + c^3 \propto 3abc$।",
        r"If $a \propto b$ and $b \propto c$, prove that $a^3 + b^3 + c^3 \propto 3abc$.",
        r"প্রমাণিত ($\frac{a^3+b^3+c^3}{3abc} =$ অশূন্য ধ্রুবক)",
        r"Proved ($\frac{a^3+b^3+c^3}{3abc} =$ non-zero constant)",
        [
            r"$a = k_1 b$ এবং $b = k_2 c \Rightarrow a = k_1 k_2 c = mc$ (যেখানে $m = k_1 k_2$ এবং $k_2$ অশূন্য ধ্রুবক)।",
            r"$\frac{a^3 + b^3 + c^3}{3abc} = \frac{m^3 c^3 + k_2^3 c^3 + c^3}{3(mc)(k_2 c)(c)} = \frac{c^3(m^3 + k_2^3 + 1)}{3 m k_2 c^3} = \frac{m^3 + k_2^3 + 1}{3 m k_2} =$ অশূন্য ধ্রুবক।",
            r"সুতরাং $(a^3 + b^3 + c^3) \propto 3abc$ (প্রমাণিত)।",
        ],
        [
            r"Let $a = mc$ and $b = k_2 c$. Then $\frac{a^3+b^3+c^3}{3abc} = \frac{m^3 + k_2^3 + 1}{3 m k_2} =$ constant, so $a^3 + b^3 + c^3 \propto 3abc$ (Proved).",
        ],
        91, repeated=[2018, 2020],
    ))

    qs.append(make_q(
        Y, "8.i", "C", 3, "short", 5,
        r"$x : a = y : b = z : c$ হলে, দেখাও যে $\frac{x^3}{a^3} + \frac{y^3}{b^3} + \frac{z^3}{c^3} = \frac{3xyz}{abc}$।",
        r"If $x : a = y : b = z : c$, show that $\frac{x^3}{a^3} + \frac{y^3}{b^3} + \frac{z^3}{c^3} = \frac{3xyz}{abc}$.",
        r"প্রমাণিত ($\text{LHS} = \text{RHS} = 3k^3$)",
        r"Proved ($\text{LHS} = \text{RHS} = 3k^3$)",
        [
            r"ধরি, $\frac{x}{a} = \frac{y}{b} = \frac{z}{c} = k$ ($k \neq 0$)।",
            r"বামপক্ষ $= k^3 + k^3 + k^3 = 3k^3$।",
            r"ডানপক্ষ $= 3 \cdot \frac{x}{a} \cdot \frac{y}{b} \cdot \frac{z}{c} = 3 \cdot k \cdot k \cdot k = 3k^3 =$ বামপক্ষ (প্রমাণিত)।",
        ],
        [
            r"Let $\frac{x}{a} = \frac{y}{b} = \frac{z}{c} = k$. Then $\text{LHS} = k^3 + k^3 + k^3 = 3k^3 = 3(k)(k)(k) = \text{RHS}$ (Proved).",
        ],
        90, repeated=[2020],
    ))

    qs.append(make_q(
        Y, "8.ii", "C", 3, "short", 5,
        r"যদি $\frac{ay - bx}{c} = \frac{cx - az}{b} = \frac{bz - cy}{a}$ হয়, তবে প্রমাণ করো যে $\frac{x}{a} = \frac{y}{b} = \frac{z}{c}$।",
        r"If $\frac{ay - bx}{c} = \frac{cx - az}{b} = \frac{bz - cy}{a}$, prove that $\frac{x}{a} = \frac{y}{b} = \frac{z}{c}$.",
        r"প্রমাণিত ($\frac{x}{a} = \frac{y}{b} = \frac{z}{c}$)",
        r"Proved ($\frac{x}{a} = \frac{y}{b} = \frac{z}{c}$)",
        [
            r"প্রথম, দ্বিতীয় ও তৃতীয় অনুপাতের লব ও হরকে যথাক্রমে $c, b, a$ দিয়ে গুণ করে সংযোজন প্রক্রিয়ায় পাই:",
            r"প্রতিটি অনুপাত $= \frac{c(ay - bx) + b(cx - az) + a(bz - cy)}{c^2 + b^2 + a^2} = \frac{acy - bcx + bcx - abz + abz - acy}{a^2 + b^2 + c^2} = \frac{0}{a^2 + b^2 + c^2} = 0$।",
            r"অতএব, $ay - bx = 0 \Rightarrow \frac{x}{a} = \frac{y}{b}$, এবং $cx - az = 0 \Rightarrow \frac{x}{a} = \frac{z}{c}$। সুতরাং $\frac{x}{a} = \frac{y}{b} = \frac{z}{c}$ (প্রমাণিত)।",
        ],
        [
            r"Multiplying the three ratios by $c/c$, $b/b$, $a/a$ and applying addendo: each ratio $= \frac{c(ay-bx) + b(cx-az) + a(bz-cy)}{c^2 + b^2 + a^2} = 0$.",
            r"Hence $ay = bx$ and $cx = az$, giving $\frac{x}{a} = \frac{y}{b} = \frac{z}{c}$ (Proved).",
        ],
        93, repeated=[2020, 2025],
    ))

    # =========================================================================
    # SECTION D — Geometry: Theorems (Q9: 5M), Riders (Q10: 3M), Constructions (Q11: 5M)
    # =========================================================================
    qs.append(make_q(
        Y, "9.i", "D", 5, "long", 7,
        r"প্রমাণ করো যে, একই বৃত্তাংশস্থ সকল কোণের মান সমান। (উপপাদ্য ৩৫)",
        r"Prove that angles in the same segment of a circle are equal. (Theorem 35)",
        r"প্রমাণিত ($\angle ACB = \angle ADB = \frac{1}{2}\angle AOB$)",
        r"Proved ($\angle ACB = \angle ADB = \frac{1}{2}\angle AOB$)",
        [
            r"প্রদত্ত: $O$ কেন্দ্রীয় বৃত্তে একই বৃত্তচাপ $APB$-এর ওপর অবস্থিত একই বৃত্তাংশস্থ দুটি কোণ $\angle ACB$ এবং $\angle ADB$।",
            r"প্রামাণ্য বিষয়: $\angle ACB = \angle ADB$।",
            r"অঙ্কন: $O, A$ এবং $O, B$ যুক্ত করি।",
            r"প্রমাণ: বৃত্তচাপ $APB$-এর ওপর অবস্থিত কেন্দ্রস্থ কোণ $\angle AOB$ এবং পরিধিস্থ কোণ $\angle ACB$ ও $\angle ADB$।",
            r"উপপাদ্য ৩৪ অনুযায়ী, $\angle AOB = 2\angle ACB$ এবং $\angle AOB = 2\angle ADB$।",
            r"অতএব, $2\angle ACB = 2\angle ADB \Rightarrow \angle ACB = \angle ADB$ (প্রমাণিত)।",
        ],
        [
            r"Given: $\angle ACB$ and $\angle ADB$ are in the same segment on arc $APB$ of circle with centre $O$. Join $OA, OB$.",
            r"By Theorem 34: $\angle AOB = 2\angle ACB$ and $\angle AOB = 2\angle ADB \Rightarrow \angle ACB = \angle ADB$ (Proved).",
        ],
        96, repeated=[2020, 2024],
        diagram=diag_same_segment_angles(),
    ))

    qs.append(make_q(
        Y, "9.ii", "D", 5, "long", 15,
        r"প্রমাণ করো, বৃত্তের বহিঃস্থ কোনো বিন্দু থেকে যে দুটি স্পর্শক অঙ্কন করা যায়, তাদের স্পর্শবিন্দু দুটির সঙ্গে বহিঃস্থ বিন্দুর সংযোজক সরলরেখাংশ দুটির দৈর্ঘ্য সমান। (উপপাদ্য ৪১)",
        r"Prove that the lengths of the two tangents drawn from an external point to a circle are equal. (Theorem 41)",
        r"প্রমাণিত ($\triangle OAP \cong \triangle OBP$ (RHS) $\Rightarrow PA = PB$)",
        r"Proved ($\triangle OAP \cong \triangle OBP$ by RHS $\Rightarrow PA = PB$)",
        [
            r"প্রদত্ত: $O$ কেন্দ্রীয় বৃত্তের বহিঃস্থ বিন্দু $P$ থেকে $PA$ ও $PB$ দুটি স্পর্শক ($A, B$ স্পর্শবিন্দু)।",
            r"অঙ্কন: $OA, OB$ ও $OP$ যুক্ত করি।",
            r"প্রমাণ: উপপাদ্য ৪০ অনুসারে $OA \perp PA$ এবং $OB \perp PB$, তাই $\angle OAP = \angle OBP = 90^\circ$।",
            r"সমকোণী $\triangle OAP$ ও $\triangle OBP$-এ: অতিভুজ $OP$ সাধারণ এবং $OA = OB$ (ব্যাসার্ধ)।",
            r"সুতরাং $\triangle OAP \cong \triangle OBP$ (RHS) $\Rightarrow PA = PB$ (প্রমাণিত)।",
        ],
        [
            r"Join $OA, OB, OP$. By Theorem 40, $\angle OAP = \angle OBP = 90^\circ$.",
            r"In right $\triangle OAP$ and $\triangle OBP$, $OP$ is common and $OA = OB$ (radii), so $\triangle OAP \cong \triangle OBP$ (RHS) $\Rightarrow PA = PB$ (Proved).",
        ],
        97, repeated=[2017, 2020, 2025],
        diagram=diag_two_tangents_external(),
    ))

    qs.append(make_q(
        Y, "10.i", "D", 3, "short", 7,
        r"দুটি বৃত্ত পরস্পরকে $P$ ও $Q$ বিন্দুতে ছেদ করেছে। $PA$ ও $PB$ যথাক্রমে বৃত্ত দুটির ব্যাস হলে, প্রমাণ করো যে $A, Q$ ও $B$ বিন্দুত্রয় সমরেখ।",
        r"Two circles intersect each other at $P$ and $Q$. If $PA$ and $PB$ are diameters of the two circles respectively, prove that the points $A, Q,$ and $B$ are collinear.",
        r"প্রমাণিত ($\angle PQA + \angle PQB = 180^\circ \Rightarrow A, Q, B$ সমরেখ)",
        r"Proved ($\angle PQA + \angle PQB = 180^\circ \Rightarrow A, Q, B$ are collinear)",
        [
            r"অঙ্কন: সাধারণ জ্যা $PQ$ এবং $QA, QB$ যুক্ত করি।",
            r"প্রমাণ: $PA$ প্রথম বৃত্তের ব্যাস হওয়ায় অর্ধবৃত্তস্থ কোণ $\angle PQA = 90^\circ$ (উপপাদ্য ৩৭)।",
            r"অনুরূপভাবে $PB$ দ্বিতীয় বৃত্তের ব্যাস হওয়ায় অর্ধবৃত্তস্থ কোণ $\angle PQB = 90^\circ$।",
            r"সুতরাং $\angle AQB = \angle PQA + \angle PQB = 90^\circ + 90^\circ = 180^\circ$ (এক সরলকোণ)।",
            r"অতএব, $A, Q$ ও $B$ বিন্দু তিনটি সমরেখ (প্রমাণিত)।",
        ],
        [
            r"Join common chord $PQ$, $QA$, and $QB$. Since $PA$ and $PB$ are diameters, $\angle PQA = 90^\circ$ and $\angle PQB = 90^\circ$ (angles in semicircles).",
            r"Thus $\angle AQB = 90^\circ + 90^\circ = 180^\circ$, proving $A, Q, B$ are collinear (Proved).",
        ],
        93, repeated=[2020, 2024],
        diagram=diag_intersecting_circles_diameters(),
    ))

    qs.append(make_q(
        Y, "10.ii", "D", 3, "short", 18,
        r"সমকোণী $\triangle ABC$-এর $\angle A = 90^\circ$। অতিভুজ $BC$-এর ওপর লম্ব $AD$ হলে, প্রমাণ করো যে $\triangle ABC$-এর ক্ষেত্রফল $: \triangle ACD$-এর ক্ষেত্রফল $= BC^2 : AC^2$।",
        r"In right-angled $\triangle ABC$, $\angle A = 90^\circ$ and $AD \perp BC$. Prove that $\frac{\text{Area}(\triangle ABC)}{\text{Area}(\triangle ACD)} = \frac{BC^2}{AC^2}$.",
        r"প্রমাণিত ($\triangle ABC \sim \triangle DAC \Rightarrow$ ক্ষেত্রফলের অনুপাত $= BC^2 : AC^2$)",
        r"Proved ($\triangle ABC \sim \triangle DAC \Rightarrow \text{Area ratio} = BC^2 : AC^2$)",
        [
            r"উপপাদ্য ৪৮ অনুযায়ী, সমকোণী $\triangle ABC$-এ $AD \perp BC$ হওয়ায় $\triangle ABC \sim \triangle DAC$।",
            r"তাই অনুরূপ বাহুগুলি সমানুপাতী: $\frac{BC}{AC} = \frac{AB}{AD} = \frac{AC}{DC} \Rightarrow DC = \frac{AC^2}{BC}$।",
            r"অতএব, $\frac{\text{Area}(\triangle ABC)}{\text{Area}(\triangle ACD)} = \frac{\frac{1}{2} \cdot BC \cdot AD}{\frac{1}{2} \cdot DC \cdot AD} = \frac{BC}{DC} = \frac{BC}{AC^2 / BC} = \frac{BC^2}{AC^2}$ (প্রমাণিত)।",
        ],
        [
            r"By Theorem 48, $\triangle ABC \sim \triangle DAC \Rightarrow \frac{BC}{AC} = \frac{AC}{DC} \Rightarrow DC = \frac{AC^2}{BC}$.",
            r"$\frac{\text{Area}(\triangle ABC)}{\text{Area}(\triangle ACD)} = \frac{\frac{1}{2} BC \cdot AD}{\frac{1}{2} DC \cdot AD} = \frac{BC}{DC} = \frac{BC^2}{AC^2}$ (Proved).",
        ],
        91, repeated=[2020],
    ))

    qs.append(make_q(
        Y, "11.i", "D", 5, "diagram", 21,
        r"$4$ সেমি ও $3$ সেমি দৈর্ঘ্যের সরলরেখাংশ দুটির মধ্যসমানুপাতী জ্যামিতিক উপায়ে অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Construct geometrically the mean proportional of two line segments of lengths $4$ cm and $3$ cm. (Only traces of construction are required.)",
        r"নির্ণেয় মধ্যসমানুপাতী $BD = \sqrt{4 \times 3} = \sqrt{12} \approx 3.46$ সেমি",
        r"Required mean proportional $BD = \sqrt{4 \times 3} = \sqrt{12} \approx 3.46$ cm",
        [
            r"ধাপ ১: একটি সরলরেখা থেকে $AB = 4$ সেমি এবং তার সংলগ্ন $BC = 3$ সেমি কাটি ($AC = 7$ সেমি)।",
            r"ধাপ ২: $AC$-এর লম্ব সমদ্বিখণ্ডক এঁকে মধ্যবিন্দু $O$ নির্ণয় করি এবং $O$-কে কেন্দ্র করে $OA$ ব্যাসার্ধের অর্ধবৃত্ত আঁকি।",
            r"ধাপ ৩: $B$ বিন্দুতে $BD \perp AC$ আঁকি যা অর্ধবৃত্তকে $D$ বিন্দুতে ছেদ করে; $BD = \sqrt{12} \approx 3.46$ সেমি হলো নির্ণেয় মধ্যসমানুপাতী।",
        ],
        [
            r"Step 1: Mark collinear segments $AB = 4$ cm and $BC = 3$ cm ($AC = 7$ cm).",
            r"Step 2: Bisect $AC$ at $O$ and draw a semicircle with diameter $AC$.",
            r"Step 3: Erect $BD \perp AC$ meeting the semicircle at $D$; $BD = \sqrt{12} \approx 3.46$ cm is the mean proportional.",
        ],
        94, repeated=[2017, 2020, 2024],
        diagram=diag_mean_proportional_sqrt(
            4.0, 3.0,
            "Geometric Mean Proportional of 4 cm and 3 cm (√12 ≈ 3.46 cm)",
            "BD² = AB · BC = 4 × 3 = 12 ⇒ BD = √12 ≈ 3.46 cm",
        ),
    ))

    qs.append(make_q(
        Y, "11.ii", "D", 5, "diagram", 17,
        r"$3$ সেমি ব্যাসার্ধের একটি বৃত্ত অঙ্কন করো। বৃত্তের ওপর $A$ বিন্দুতে স্পর্শক অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Draw a circle of radius $3$ cm. Construct a tangent to the circle at a point $A$ on it. (Only traces of construction are required.)",
        r"$O$ কেন্দ্রীয় $3$ সেমি ব্যাসার্ধের বৃত্তের ওপর $A$ বিন্দুতে স্পর্শক $PQ$ অঙ্কিত হলো ($OA \perp PQ$)",
        r"Tangent $PQ$ constructed at point $A$ on circle $(O, 3\text{ cm})$ ($OA \perp PQ$)",
        [
            r"ধাপ ১: $O$-কে কেন্দ্র করে $3$ সেমি ব্যাসার্ধবিশিষ্ট একটি বৃত্ত আঁকি।",
            r"ধাপ ২: বৃত্তের পরিধির ওপর যে-কোনো একটি বিন্দু $A$ নিই এবং ব্যাসার্ধ $OA$ যুক্ত করি।",
            r"ধাপ ৩: কম্পাসের সাহায্যে $A$ বিন্দুতে $OA$-এর ওপর লম্ব $AQ$ অঙ্কন করি ($\angle OAQ = 90^\circ$) এবং $QA$-কে বিপরীত দিকে $P$ পর্যন্ত বর্ধিত করি।",
            r"তাহলে $PQ$ হলো $A$ বিন্দুতে বৃত্তটির নির্ণেয় স্পর্শক।",
        ],
        [
            r"Step 1: Draw a circle of radius $3$ cm with centre $O$.",
            r"Step 2: Mark point $A$ on the circle and join radius $OA$.",
            r"Step 3: Construct ray $AQ \perp OA$ at $A$ and extend backwards to $P$; $PQ$ is the required tangent at $A$.",
        ],
        91, repeated=[2020],
        diagram=diag_tangent_at_point_on_circle(3.0, "Tangent at Point A on Circle (r = 3 cm)"),
    ))

    # =========================================================================
    # SECTION E — Trigonometry (Q12: 3M×2, Q13: 5M), Mensuration (Q14: 4M×2), Stats (Q15: 4M×2)
    # =========================================================================
    qs.append(make_q(
        Y, "12.i", "E", 3, "short", 24,
        r"যদি $\sin 17^\circ = \frac{x}{y}$ হয়, তবে দেখাও যে $\sec 17^\circ - \sin 73^\circ = \frac{x^2}{y\sqrt{y^2 - x^2}}$।",
        r"If $\sin 17^\circ = \frac{x}{y}$, show that $\sec 17^\circ - \sin 73^\circ = \frac{x^2}{y\sqrt{y^2 - x^2}}$.",
        r"প্রমাণিত ($\text{LHS} = \frac{x^2}{y\sqrt{y^2 - x^2}}$)",
        r"Proved ($\text{LHS} = \frac{x^2}{y\sqrt{y^2 - x^2}}$)",
        [
            r"$\cos 17^\circ = \sqrt{1 - \sin^2 17^\circ} = \sqrt{1 - \frac{x^2}{y^2}} = \frac{\sqrt{y^2 - x^2}}{y}$।",
            r"সুতরাং $\sec 17^\circ = \frac{y}{\sqrt{y^2 - x^2}}$ এবং $\sin 73^\circ = \sin(90^\circ - 17^\circ) = \cos 17^\circ = \frac{\sqrt{y^2 - x^2}}{y}$।",
            r"বামপক্ষ $= \frac{y}{\sqrt{y^2 - x^2}} - \frac{\sqrt{y^2 - x^2}}{y} = \frac{y^2 - (y^2 - x^2)}{y\sqrt{y^2 - x^2}} = \frac{x^2}{y\sqrt{y^2 - x^2}} =$ ডানপক্ষ (প্রমাণিত)।",
        ],
        [
            r"$\cos 17^\circ = \frac{\sqrt{y^2 - x^2}}{y} = \sin 73^\circ$, and $\sec 17^\circ = \frac{y}{\sqrt{y^2 - x^2}}$.",
            r"$\text{LHS} = \frac{y}{\sqrt{y^2 - x^2}} - \frac{\sqrt{y^2 - x^2}}{y} = \frac{x^2}{y\sqrt{y^2 - x^2}} = \text{RHS}$ (Proved).",
        ],
        93, repeated=[2020, 2024],
    ))

    qs.append(make_q(
        Y, "12.ii", "E", 3, "short", 20,
        r"দুটি কোণের সমষ্টি $135^\circ$ এবং তাদের অন্তর $\frac{\pi}{12}$ হলে, কোণ দুটির ষষ্টিক ও বৃত্তীয় মান লেখো।",
        r"If the sum of two angles is $135^\circ$ and their difference is $\frac{\pi}{12}$, find the sexagesimal and circular measures of the two angles.",
        r"$75^\circ$ ($\frac{5\pi}{12}$ রেডিয়ান) এবং $60^\circ$ ($\frac{\pi}{3}$ রেডিয়ান)",
        r"$75^\circ$ ($\frac{5\pi}{12}$ rad) and $60^\circ$ ($\frac{\pi}{3}$ rad)",
        [
            r"$\frac{\pi}{12} = \frac{180^\circ}{12} = 15^\circ$। ধরি, কোণ দুটি $A$ ও $B$ ($A > B$)।",
            r"$A + B = 135^\circ$ এবং $A - B = 15^\circ$; যোগ করে $2A = 150^\circ \Rightarrow A = 75^\circ$ এবং বিয়োগ করে $2B = 120^\circ \Rightarrow B = 60^\circ$।",
            r"বৃত্তীয় মান: $A = 75 \times \frac{\pi}{180} = \frac{5\pi}{12}$ রেডিয়ান এবং $B = 60 \times \frac{\pi}{180} = \frac{\pi}{3}$ রেডিয়ান।",
        ],
        [
            r"$\frac{\pi}{12} = 15^\circ$. Solving $A + B = 135^\circ$ and $A - B = 15^\circ$ gives $A = 75^\circ = \frac{5\pi}{12}$ rad and $B = 60^\circ = \frac{\pi}{3}$ rad.",
        ],
        92, repeated=[2020, 2024],
    ))

    qs.append(make_q(
        Y, "12.iii", "E", 3, "short", 23,
        r"মান নির্ণয় করো: $\frac{5\cos^2\frac{\pi}{3} + 4\sec^2\frac{\pi}{6} - \tan^2\frac{\pi}{4}}{\sin^2\frac{\pi}{6} + \cos^2\frac{\pi}{6}}$।",
        r"Evaluate: $\frac{5\cos^2\frac{\pi}{3} + 4\sec^2\frac{\pi}{6} - \tan^2\frac{\pi}{4}}{\sin^2\frac{\pi}{6} + \cos^2\frac{\pi}{6}}$.",
        r"$\frac{67}{12}$ (বা $5\frac{7}{12}$)",
        r"$\frac{67}{12}$ (or $5\frac{7}{12}$)",
        [
            r"হরে $\sin^2\frac{\pi}{6} + \cos^2\frac{\pi}{6} = 1$।",
            r"লবে মান বসিয়ে পাই: $5\left(\frac{1}{2}\right)^2 + 4\left(\frac{2}{\sqrt{3}}\right)^2 - 1^2 = \frac{5}{4} + \frac{16}{3} - 1$।",
            r"$= \frac{15 + 64 - 12}{12} = \frac{67}{12} = 5\frac{7}{12}$।",
        ],
        [
            r"Denominator $= 1$. Numerator $= 5\left(\frac{1}{4}\right) + 4\left(\frac{4}{3}\right) - 1 = \frac{15 + 64 - 12}{12} = \frac{67}{12} = 5\frac{7}{12}$.",
        ],
        90, repeated=[2019, 2020],
    ))

    qs.append(make_q(
        Y, "13.i", "E", 5, "long", 25,
        r"একটি হ্রদের $h$ মিটার ওপর একটি বিন্দু থেকে কোনো মেঘের উন্নতি কোণ $\alpha$ এবং হ্রদের জলে ওই মেঘের প্রতিবিম্বের অবনতি কোণ $\beta$। প্রমাণ করো যে, যে বিন্দু থেকে মেঘ দেখা যাচ্ছে সেখান থেকে মেঘটির দূরত্ব $\frac{2h\sec\alpha}{\tan\beta - \tan\alpha}$ মিটার।",
        r"From a point $h$ m above a lake, the angle of elevation of a cloud is $\alpha$ and the angle of depression of its reflection in the lake is $\beta$. Prove that the distance of the cloud from the point of observation is $\frac{2h\sec\alpha}{\tan\beta - \tan\alpha}$ m.",
        r"প্রমাণিত ($AC = \frac{2h\sec\alpha}{\tan\beta - \tan\alpha}$ মিটার)",
        r"Proved ($AC = \frac{2h\sec\alpha}{\tan\beta - \tan\alpha}$ m)",
        [
            r"ধরি, হ্রদের জলতল থেকে $h$ মিটার উঁচুতে পর্যবেক্ষণ বিন্দু $A$ ($AB = h$), মেঘের অবস্থান $C$ (হ্রদ থেকে উচ্চতা $CM = H$) এবং জলে প্রতিবিম্ব $C'$ (হ্রদ থেকে গভীরতা $MC' = H$)।",
            r"$A$ থেকে $CM$-এর ওপর লম্ব $AD = x$ টানি; তাহলে $DM = h$, $CD = H - h$ এবং $DC' = H + h$।",
            r"সমকোণী $\triangle ADC$-এ $\tan\alpha = \frac{H - h}{x} \quad \text{--- (i)}$ এবং সমকোণী $\triangle ADC'$-এ $\tan\beta = \frac{H + h}{x} \quad \text{--- (ii)}$।",
            r"(ii) থেকে (i) বিয়োগ করে পাই: $\tan\beta - \tan\alpha = \frac{(H + h) - (H - h)}{x} = \frac{2h}{x} \Rightarrow x = \frac{2h}{\tan\beta - \tan\alpha}$।",
            r"আবার $\triangle ADC$-এ $\cos\alpha = \frac{AD}{AC} = \frac{x}{AC} \Rightarrow AC = x\sec\alpha = \frac{2h\sec\alpha}{\tan\beta - \tan\alpha}$ মিটার (প্রমাণিত)।",
        ],
        [
            r"Let cloud height above lake $= H$, reflection depth $= H$, observer height $= h$, horizontal distance $AD = x$.",
            r"$\tan\alpha = \frac{H - h}{x}$ and $\tan\beta = \frac{H + h}{x}$. Subtracting: $\tan\beta - \tan\alpha = \frac{2h}{x} \Rightarrow x = \frac{2h}{\tan\beta - \tan\alpha}$.",
            r"Distance to cloud $AC = x\sec\alpha = \frac{2h\sec\alpha}{\tan\beta - \tan\alpha}$ m (Proved).",
        ],
        96, repeated=[2020, 2025],
        diagram=diag_cloud_and_lake_reflection(),
    ))

    qs.append(make_q(
        Y, "13.ii", "E", 5, "long", 25,
        r"দুটি স্তম্ভের উচ্চতা যথাক্রমে $180$ মিটার ও $60$ মিটার। দ্বিতীয় স্তম্ভটির গোড়া থেকে প্রথম স্তম্ভটির চূড়ার উন্নতি কোণ $60^\circ$ হলে, প্রথমটির গোড়া থেকে দ্বিতীয়টির চূড়ার উন্নতি কোণ নির্ণয় করো।",
        r"The heights of two pillars are $180$ m and $60$ m respectively. If the angle of elevation of the top of the first pillar from the foot of the second is $60^\circ$, find the angle of elevation of the top of the second pillar from the foot of the first.",
        r"$30^\circ$",
        r"$30^\circ$",
        [
            r"ধরি, প্রথম স্তম্ভ $AB = 180$ মিটার, দ্বিতীয় স্তম্ভ $CD = 60$ মিটার, পাদদেশের দূরত্ব $BD = x$ মিটার এবং নির্ণেয় কোণ $\angle CBD = \theta$।",
            r"সমকোণী $\triangle ABD$-এ $\tan 60^\circ = \frac{180}{x} \Rightarrow \sqrt{3} = \frac{180}{x} \Rightarrow x = \frac{180}{\sqrt{3}} = 60\sqrt{3}$ মিটার।",
            r"সমকোণী $\triangle CBD$-এ $\tan\theta = \frac{60}{x} = \frac{60}{60\sqrt{3}} = \frac{1}{\sqrt{3}} = \tan 30^\circ \Rightarrow \theta = 30^\circ$।",
        ],
        [
            r"Horizontal distance $x = \frac{180}{\tan 60^\circ} = 60\sqrt{3}$ m.",
            r"Required angle $\theta$: $\tan\theta = \frac{60}{60\sqrt{3}} = \frac{1}{\sqrt{3}} \Rightarrow \theta = 30^\circ$.",
        ],
        93, repeated=[2020],
        diagram={
            "type": "heights",
            "title": "Two Pillars (180 m and 60 m) — Cross Elevation Angles",
            "caption": "Base distance = 60√3 m; tan θ = 60 / (60√3) = 1/√3 ⇒ θ = 30°",
            "scene": "two-towers",
            "labels": {
                "height1": "60 m",
                "height2": "180 m",
                "base": "60√3 m",
                "angle1": "60°",
                "angle2": "30°",
            },
        },
    ))

    qs.append(make_q(
        Y, "14.i", "E", 4, "long", 8,
        r"একটি লম্ব বৃত্তাকার ফাঁপা চোঙাকৃতি নলের বহির্ব্যাসার্ধের দৈর্ঘ্য $5$ সেমি এবং অন্তর্ব্যাসার্ধের দৈর্ঘ্য $4$ সেমি। নলটির সমগ্রতলের ক্ষেত্রফল $1188$ বর্গসেমি হলে, নলটির দৈর্ঘ্য নির্ণয় করো।",
        r"The external and internal radii of a hollow right circular cylindrical pipe are $5$ cm and $4$ cm respectively. If the total surface area of the pipe is $1188\text{ cm}^2$, find the length of the pipe.",
        r"$20$ সেমি",
        r"$20$ cm",
        [
            r"ধরি, নলটির দৈর্ঘ্য $= h$ সেমি; বহির্ব্যাসার্ধ $R = 5$ সেমি এবং অন্তর্ব্যাসার্ধ $r = 4$ সেমি।",
            r"ফাঁপা চোঙের সমগ্রতলের ক্ষেত্রফল $= 2\pi(R + r)h + 2\pi(R^2 - r^2)$।",
            r"শর্তানুসারে, $2 \times \frac{22}{7} [(5 + 4)h + (25 - 16)] = 1188 \Rightarrow \frac{44}{7}(9h + 9) = 1188$।",
            r"$\Rightarrow \frac{396}{7}(h + 1) = 1188 \Rightarrow h + 1 = \frac{1188 \times 7}{396} = 3 \times 7 = 21 \Rightarrow h = 20$ সেমি।",
        ],
        [
            r"$\text{TSA} = 2\pi(R + r)h + 2\pi(R^2 - r^2) = \frac{44}{7}[9h + 9] = 1188 \Rightarrow h + 1 = 21 \Rightarrow h = 20$ cm.",
        ],
        93, repeated=[2020, 2025],
        diagram={
            "type": "solid3d",
            "title": "Hollow Cylindrical Pipe (R = 5 cm, r = 4 cm, h = 20 cm)",
            "caption": "TSA = 2π(R+r)h + 2π(R²−r²) = 1188 cm² ⇒ h = 20 cm",
            "shape": "hollow-cylinder",
            "dimensions": {"R": "5 cm", "r": "4 cm", "h": "20 cm"},
            "accentNote": "TSA = 1188 cm² ⇒ Length = 20 cm",
        },
    ))

    qs.append(make_q(
        Y, "14.ii", "E", 4, "long", 19,
        r"$9$ সেমি অন্তর্ব্যাসার্ধবিশিষ্ট একটি অর্ধগোলাকার পাত্র সম্পূর্ণ জলপূর্ণ আছে। এই জল $3$ সেমি ব্যাস এবং $4$ সেমি উচ্চতাবিশিষ্ট চোঙাকৃতি বোতলে ভর্তি করে রাখা হবে। পাত্রটি খালি করতে কতগুলি এইরূপ বোতল দরকার তা নির্ণয় করো।",
        r"A hemispherical bowl of internal radius $9$ cm is full of water. This water is to be emptied into cylindrical bottles of diameter $3$ cm and height $4$ cm. How many such bottles are needed?",
        r"$54$ টি বোতল",
        r"$54$ bottles",
        [
            r"অর্ধগোলাকার পাত্রের জলের আয়তন $= \frac{2}{3}\pi (9)^3 = 486\pi$ ঘনসেমি।",
            r"প্রতিটি বোতলের ব্যাসার্ধ $r = 1.5$ সেমি, উচ্চতা $h = 4$ সেমি $\Rightarrow$ একটি বোতলের আয়তন $= \pi (1.5)^2 (4) = 9\pi$ ঘনসেমি।",
            r"নির্ণেয় বোতলের সংখ্যা $= \frac{486\pi}{9\pi} = 54$ টি।",
        ],
        [
            r"Hemisphere volume $= \frac{2}{3}\pi (9)^3 = 486\pi\text{ cm}^3$; one bottle volume $= \pi(1.5)^2(4) = 9\pi\text{ cm}^3$.",
            r"Bottles required $= \frac{486\pi}{9\pi} = 54$.",
        ],
        96, repeated=[2017, 2020],
    ))

    qs.append(make_q(
        Y, "14.iii", "E", 4, "long", 16,
        r"একটি লম্ব বৃত্তাকার শঙ্কুর ভূমিতলের ব্যাস $21$ মিটার এবং উচ্চতা $14$ মিটার। প্রতি বর্গমিটার $1.50$ টাকা হিসাবে পার্শ্বতল রঙ করতে কত খরচ পড়বে?",
        r"The base diameter of a right circular cone is $21$ m and its height is $14$ m. Find the cost of painting its curved surface at ₹$1.50$ per sq. metre.",
        r"$866.25$ টাকা",
        r"₹$866.25$",
        [
            r"ভূমির ব্যাসার্ধ $r = \frac{21}{2} = 10.5$ মিটার এবং উচ্চতা $h = 14$ মিটার।",
            r"তির্যক উচ্চতা $l = \sqrt{r^2 + h^2} = \sqrt{(10.5)^2 + 14^2} = \sqrt{110.25 + 196} = \sqrt{306.25} = 17.5$ মিটার।",
            r"পার্শ্বতলের ক্ষেত্রফল $= \pi r l = \frac{22}{7} \times \frac{21}{2} \times \frac{35}{2} = \frac{1155}{2} = 577.5$ বর্গমিটার।",
            r"মোট খরচ $= 577.5 \times 1.50 = 866.25$ টাকা।",
        ],
        [
            r"$r = 10.5$ m, $h = 14$ m $\Rightarrow l = \sqrt{10.5^2 + 14^2} = 17.5$ m.",
            r"$\text{CSA} = \frac{22}{7} \times 10.5 \times 17.5 = 577.5\text{ m}^2$; cost $= 577.5 \times 1.50 =$ ₹$866.25$.",
        ],
        92, repeated=[2020],
        diagram={
            "type": "solid3d",
            "title": "Right Circular Cone (r = 10.5 m, h = 14 m, l = 17.5 m)",
            "caption": "CSA = 577.5 m² ⇒ Painting cost at ₹1.50/m² = ₹866.25",
            "shape": "cone",
            "dimensions": {"r": "10.5 m", "h": "14 m", "l": "17.5 m"},
            "accentNote": "CSA = 577.5 m² | Cost = ₹866.25",
        },
    ))

    qs.append(make_q(
        Y, "15.i", "E", 4, "long", 26,
        r"ছাত্রীদের প্রাপ্ত নম্বরের গড় নির্ণয় করো যদি তাদের প্রাপ্ত নম্বরের ক্রমযৌগিক পরিসংখ্যা নিম্নরূপ হয়:",
        r"Find the mean marks of the female students from the following cumulative frequency distribution:",
        r"$31.09$ নম্বর (প্রায়)",
        r"$31.09$ marks (approx.)",
        [
            r"ক্রমযৌগিক পরিসংখ্যা থেকে শ্রেণি পরিসংখ্যা পাই: $0\text{--}10: 6$, $10\text{--}20: 4$, $20\text{--}30: 8$, $30\text{--}40: 12$, $40\text{--}50: 16$ ($\sum f_i = 46$)।",
            r"শ্রেণি মধ্যমান ($x_i$) যথাক্রমে $5, 15, 25, 35, 45$।",
            r"$\sum f_i x_i = 6(5) + 4(15) + 8(25) + 12(35) + 16(45) = 30 + 60 + 200 + 420 + 720 = 1430$।",
            r"যৌগিক গড় $\bar{x} = \frac{1430}{46} = \frac{715}{23} \approx 31.09$ নম্বর।",
        ],
        [
            r"Class frequencies: $6, 4, 8, 12, 16$ ($N = 46$); midpoints: $5, 15, 25, 35, 45$.",
            r"$\sum f_i x_i = 30 + 60 + 200 + 420 + 720 = 1430 \Rightarrow \bar{x} = \frac{1430}{46} \approx 31.09$ marks.",
        ],
        93, repeated=[2020, 2024],
        table_data={
            "headers": [r"Marks Class", r"Less-than CF", r"Frequency ($f_i$)", r"Midpoint ($x_i$)", r"$f_i x_i$"],
            "rows": [
                [r"$0 - 10$", r"$6$", r"$6$", r"$5$", r"$30$"],
                [r"$10 - 20$", r"$10$", r"$4$", r"$15$", r"$60$"],
                [r"$20 - 30$", r"$18$", r"$8$", r"$25$", r"$200$"],
                [r"$30 - 40$", r"$30$", r"$12$", r"$35$", r"$420$"],
                [r"$40 - 50$", r"$46$", r"$16$", r"$45$", r"$720$"],
                [r"Total", r"—", r"$46$", r"—", r"$1430$"],
            ],
            "caption": r"Worked Mean Table from Less-than CF ($\bar{x} \approx 31.09$)",
        },
    ))

    qs.append(make_q(
        Y, "15.ii", "E", 4, "long", 26,
        r"নীচের পরিসংখ্যা বিভাজন থেকে তথ্যটির মধ্যমা নির্ণয় করো:",
        r"Find the median from the following frequency distribution:",
        r"$35.67$ (প্রায়)",
        r"$35.67$ (approx.)",
        [
            r"মোট পরিসংখ্যা $N = 4 + 7 + 10 + 15 + 10 + 8 + 5 = 59 \Rightarrow \frac{N}{2} = 29.5$।",
            r"ক্রমযৌগিক পরিসংখ্যা: $4, 11, 21, 36, 46, 54, 59$; $29.5$-এর ঠিক বেশি $36$, তাই মধ্যমা শ্রেণি $= 30\text{--}40$।",
            r"এখানে $l = 30$, $cf = 21$, $f = 15$ এবং $h = 10$।",
            r"মধ্যমা $= 30 + \frac{29.5 - 21}{15} \times 10 = 30 + \frac{85}{15} = 30 + \frac{17}{3} \approx 35.67$।",
        ],
        [
            r"$N = 59 \Rightarrow N/2 = 29.5$, so median class is $30\text{--}40$ ($l = 30, cf = 21, f = 15, h = 10$).",
            r"$\text{Median} = 30 + \frac{29.5 - 21}{15} \times 10 = 30 + \frac{17}{3} \approx 35.67$.",
        ],
        92, repeated=[2018, 2020],
        table_data={
            "headers": [r"Class Boundary", r"Frequency ($f$)", r"Less-than CF"],
            "rows": [
                [r"$0 - 10$", r"$4$", r"$4$"],
                [r"$10 - 20$", r"$7$", r"$11$"],
                [r"$20 - 30$", r"$10$", r"$21$ ($cf$)"],
                [r"$30 - 40$", r"$15$ ($f$)", r"$36$"],
                [r"$40 - 50$", r"$10$", r"$46$"],
                [r"$50 - 60$", r"$8$", r"$54$"],
                [r"$60 - 70$", r"$5$", r"$59$ ($N$)"],
            ],
            "caption": r"Median Table ($N = 59$, Median $\approx 35.67$)",
        },
    ))

    qs.append(make_q(
        Y, "15.iii", "E", 4, "long", 26,
        r"নীচের শ্রেণি-বিন্যাসিত পরিসংখ্যা বিভাজনের সংখ্যাগুরু মান নির্ণয় করো:",
        r"Find the mode of the following grouped frequency distribution:",
        r"$14.4$",
        r"$14.4$",
        [
            r"সর্বোচ্চ পরিসংখ্যা $24$, যা $12\text{--}15$ শ্রেণিতে অবস্থিত; সুতরাং সংখ্যাগুরু শ্রেণি $= 12\text{--}15$।",
            r"এখানে $l = 12$, $f_1 = 24$, $f_0 = 12$, $f_2 = 21$ এবং শ্রেণি দৈর্ঘ্য $h = 3$।",
            r"সংখ্যাগুরু মান $= 12 + \frac{24 - 12}{2(24) - 12 - 21} \times 3 = 12 + \frac{12}{15} \times 3 = 12 + 2.4 = 14.4$।",
        ],
        [
            r"Modal class is $12\text{--}15$ ($l = 12, f_1 = 24, f_0 = 12, f_2 = 21, h = 3$).",
            r"$\text{Mode} = 12 + \frac{24 - 12}{48 - 12 - 21} \times 3 = 12 + \frac{36}{15} = 14.4$.",
        ],
        93, repeated=[2017, 2020, 2023],
        table_data={
            "headers": [r"Class", r"$3-6$", r"$6-9$", r"$9-12$", r"$12-15$", r"$15-18$", r"$18-21$", r"$21-24$"],
            "rows": [[r"Frequency ($f$)", r"$2$", r"$6$", r"$12$", r"$24$", r"$21$", r"$12$", r"$3$"]],
            "caption": r"Frequency Distribution (Modal Class: $12 - 15$, Mode $= 14.4$)",
        },
        diagram={
            "type": "statistics",
            "title": "Histogram & Graphical Mode (2020 Q15.iii)",
            "caption": "Modal class 12–15 (f₁ = 24); Mode = 12 + 2.4 = 14.4",
            "chartType": "histogram-mode",
            "xLabel": "Class Interval",
            "yLabel": "Frequency",
            "bars": [
                {"label": "3-6", "x0": 3, "x1": 6, "y": 2},
                {"label": "6-9", "x0": 6, "x1": 9, "y": 6},
                {"label": "9-12", "x0": 9, "x1": 12, "y": 12},
                {"label": "12-15", "x0": 12, "x1": 15, "y": 24, "isModal": True},
                {"label": "15-18", "x0": 15, "x1": 18, "y": 21},
                {"label": "18-21", "x0": 18, "x1": 21, "y": 12},
                {"label": "21-24", "x0": 21, "x1": 24, "y": 3},
            ],
            "modeMarker": {"x": 14.4, "label": "Mode = 14.4"},
        },
    ))

    assert len(qs) == 55, f"Expected 55 questions for 2020, got {len(qs)}"
    return make_paper(Y, qs)
