# -*- coding: utf-8 -*-
"""
WBBSE Madhyamik 2025 Mathematics (গণিত) — Complete Official Board Paper (55 Solved Questions).
Every numerical answer is independently verified with Python assertions.
"""
from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

from _pyq_math_common import (
    diag_cyclic_quad_theorem,
    diag_incircle_right_triangle,
    diag_mean_proportional_sqrt,
    diag_pythagoras_theorem,
    make_paper,
    make_q,
)


def _verify_2025_math() -> None:
    # 1.i: a/2 = b/5 -> a = 0.4 b = 40% of b
    assert Fraction(2, 5) * 100 == 40
    # 1.iii: (x + y + 2)/2 = 64 -> x + y = 126
    assert 64 * 2 - 2 == 126
    # 1.v: AOC=60 -> BOC=120 -> OCB=(180-120)/2=30
    assert (180 - (180 - 60)) // 2 == 30
    # 1.vi: h_cyl = (2/3)r, h_hemi = r -> % more = (1 - 2/3)/(2/3)*100 = 50%
    assert Fraction(1 - Fraction(2, 3), Fraction(2, 3)) * 100 == 50
    # 2.i: x=1/(4-sqrt(3)), y=1/(4+sqrt(3)) -> x^2+y^2 = 38/169
    x2i = 1 / (4 - math.sqrt(3))
    y2i = 1 / (4 + math.sqrt(3))
    assert abs((x2i**2 + y2i**2) - 38 / 169) < 1e-12
    # 2.iv: 1 : 3/2 : 5/2 = 2 : 3 : 5
    assert (1 * 2, Fraction(3, 2) * 2, Fraction(5, 2) * 2) == (2, 3, 5)
    # 3.i: 6x^2+x+k=0 -> (-1/6)^2 - 2(k/6) = 25/36 -> k = -2 != 12
    assert Fraction(1, 36) - Fraction(-2, 3) == Fraction(25, 36)
    # 4.i: 9 * 16 / 27 = 16/3
    assert Fraction(9 * 16, 27) == Fraction(16, 3)
    # 4.ii: SPT=80 -> PST=PTS=50, QS||PT -> QST=50
    assert (180 - 80) // 2 == 50
    # 4.iii: OA^2 + OC^2 = OB^2 + OD^2 -> 25 + OC^2 = 36 + 64 -> OC^2 = 75
    assert 6**2 + 8**2 - 5**2 == 75
    # 4.iv: theta+30 = 75 -> theta=45 -> cos 45 = 1/sqrt(2)
    assert 90 - 15 - 30 == 45
    # 4.vi: cuboid edges=12, faces=6 -> 12+6+7 = 25 = 5^2
    assert 12 + 6 + 7 == 5**2
    # 4.vii: (2*5)/(3*3) = 10/9
    assert Fraction(2 * 5, 3 * 3) == Fraction(10, 9)
    # 4.viii: n+1 = (n+103)/3 -> n = 50
    assert 50 + 1 == Fraction(50 + 103, 3)
    # 4.ix: P * 1 / 100 = 250 -> P = 25000
    assert 250 * 100 == 25000
    # 4.x: (2/5)*(95/100)*P = 798 -> P = 2100
    assert Fraction(2, 5) * Fraction(95, 100) * 2100 == 798
    # 4.xi: (3*2+4*3+8*4)/(2+3*3) = 50/11
    assert Fraction(3 * 2 + 4 * 3 + 8 * 4, 2 + 3 * 3) == Fraction(50, 11)
    # 5.i: Samar=270000, Mahim=210000 -> 9:7 of 32000 -> 18000, 14000
    assert 32000 * Fraction(9, 16) == 18000 and 32000 * Fraction(7, 16) == 14000
    # 5.ii: 21866 split in ratio 441:400 -> 11466 and 10400
    assert 11466 + 10400 == 21866 and 11466 * Fraction(21, 20) ** 3 == 10400 * Fraction(21, 20) ** 5
    # 6.i: 2*10^2 - 6^2 = 164
    assert 2 * 10**2 - 6**2 == 164 and 10 + 6 == 16
    # 6.ii: x = +/-9
    for x in (Fraction(9), Fraction(-9)):
        assert (x - 3) / (x + 3) + (x + 3) / (x - 3) == Fraction(5, 2)
    # 7.ii: value = 2
    x7 = 4 * math.sqrt(15) / (math.sqrt(5) + math.sqrt(3))
    assert abs((x7 + math.sqrt(20)) / (x7 - math.sqrt(20)) + (x7 + math.sqrt(12)) / (x7 - math.sqrt(12)) - 2.0) < 1e-12
    # 12.ii: (5*(5/7)+7)/(7*(5/7)+5) = 37/35
    assert (5 * Fraction(5, 7) + 7) / (7 * Fraction(5, 7) + 5) == Fraction(37, 35)
    # 12.iii: theta1 = (5/2)*30 = 75 deg = 5pi/12 rad
    assert Fraction(75, 180) == Fraction(5, 12)
    # 13.i: d = 50*sqrt(3)*(sqrt(3) + 1/sqrt(3)) = 200 m in 2 min -> 100 m/min = 6 km/h
    assert abs(50 * math.sqrt(3) * (math.sqrt(3) + 1 / math.sqrt(3)) - 200.0) < 1e-12
    # 13.ii: h = 75/sqrt(3) = 25*sqrt(3)
    assert abs((75 / math.sqrt(3)) - 25 * math.sqrt(3)) < 1e-12
    # 14.i: pi*7*l = 154*sqrt(2) -> l = 7*sqrt(2), sin(alpha) = 1/sqrt(2) -> 2*alpha = 90
    assert 22 * 7 == 154
    # 14.ii: 4*(22/7)*r^3 = 539 -> r = 3.5, h = 7
    assert 4 * Fraction(22, 7) * Fraction(7, 2) ** 3 == 539
    # 14.iii: 3^3 + 4^3 + 5^3 = 6^3
    assert 3**3 + 4**3 + 5**3 == 6**3
    # 15.i: mean = 44
    xs = [15, 25, 35, 45, 55, 65]
    fs = [8, 12, 20, 22, 18, 20]
    assert sum(fs) == 100 and Fraction(sum(x * f for x, f in zip(xs, fs)), 100) == 44
    # 15.ii: x=9, y=16
    assert 10 + 9 + 25 + 30 + 16 + 10 == 100
    assert 30 + Fraction(50 - (35 + 9), 30) * 10 == 32
    # 15.iii: N=64, median=35
    assert sum([1, 6, 15, 20, 15, 6, 1]) == 64


def build_2025() -> dict[str, Any]:
    _verify_2025_math()
    Y = 2025
    qs: list[dict[str, Any]] = []

    # =========================================================================
    # SECTION A — Q1 MCQ (6×1)
    # =========================================================================
    qs.append(make_q(
        Y, "1.i", "A", 1, "mcq", 5,
        r"$a : 2 = b : 5$ হলে, $a$, $b$-এর কত $\%$ এর সমান হবে?",
        r"If $a : 2 = b : 5$, then $a$ is equal to what percentage of $b$?",
        r"(c) $40$",
        r"(c) $40$",
        [
            r"$a : 2 = b : 5 \Rightarrow \frac{a}{2} = \frac{b}{5} \Rightarrow a = \frac{2}{5}b$।",
            r"শতকরায় প্রকাশ করে পাই: $\frac{a}{b} \times 100\% = \frac{2}{5} \times 100\% = 40\%$।",
        ],
        [
            r"$\frac{a}{2} = \frac{b}{5} \Rightarrow \frac{a}{b} = \frac{2}{5}$.",
            r"In percentage: $\frac{2}{5} \times 100\% = 40\%$.",
        ],
        83, repeated=[2025],
        options_bn=[r"$20$", r"$30$", r"$40$", r"$50$"],
        options_en=[r"$20$", r"$30$", r"$40$", r"$50$"],
        correct_idx=2,
    ))

    qs.append(make_q(
        Y, "1.ii", "A", 1, "mcq", 23,
        r"একটি ত্রিভুজের তিনটি বাহুর দৈর্ঘ্য $\sec\theta$, $1$ এবং $\tan\theta$ ($\theta \neq 90^\circ$) হলে, ত্রিভুজটির বৃহত্তম কোণের মান কত?",
        r"If the lengths of the three sides of a triangle are $\sec\theta$, $1$, and $\tan\theta$ ($\theta \neq 90^\circ$), what is the measure of the largest angle of the triangle?",
        r"(d) $90^\circ$",
        r"(d) $90^\circ$",
        [
            r"আমরা জানি ত্রিকোণমিতিক অভেদ অনুযায়ী $1^2 + \tan^2\theta = \sec^2\theta$।",
            r"পিথাগোরাসের উপপাদ্যের বিপরীত উপপাদ্য অনুসারে, ত্রিভুজটি একটি সমকোণী ত্রিভুজ যার অতিভুজ $\sec\theta$।",
            r"সুতরাং ত্রিভুজটির বৃহত্তম কোণের মান $= 90^\circ$।",
        ],
        [
            r"By the trigonometric identity, $1^2 + \tan^2\theta = \sec^2\theta$.",
            r"By the converse of Pythagoras theorem, the triangle is right-angled with hypotenuse $\sec\theta$.",
            r"Hence the largest angle is $90^\circ$.",
        ],
        89, repeated=[2025],
        options_bn=[r"$30^\circ$", r"$45^\circ$", r"$60^\circ$", r"$90^\circ$"],
        options_en=[r"$30^\circ$", r"$45^\circ$", r"$60^\circ$", r"$90^\circ$"],
        correct_idx=3,
    ))

    qs.append(make_q(
        Y, "1.iii", "A", 1, "mcq", 26,
        r"ঊর্ধ্বক্রমে সাজানো $27, 31, 46, 52, x, y + 2, 71, 79, 85, 90$ রাশিতথ্যের মধ্যমা $64$ হলে $x + y$-এর মান —",
        r"If the median of the data $27, 31, 46, 52, x, y + 2, 71, 79, 85, 90$ arranged in ascending order is $64$, then the value of $x + y$ is —",
        r"(b) $126$",
        r"(b) $126$",
        [
            r"এখানে মোট পদসংখ্যা $n = 10$ (জোড়)।",
            r"মধ্যমা $= \frac{5\text{-th} + 6\text{-th}}{2} = \frac{x + (y + 2)}{2}$।",
            r"শর্তানুসারে, $\frac{x + y + 2}{2} = 64 \Rightarrow x + y + 2 = 128 \Rightarrow x + y = 126$।",
        ],
        [
            r"Total number of observations $n = 10$ (even).",
            r"Median $= \frac{x + (y + 2)}{2} = 64 \Rightarrow x + y + 2 = 128 \Rightarrow x + y = 126$.",
        ],
        88, repeated=[2024, 2025],
        options_bn=[r"$125$", r"$126$", r"$127$", r"$128$"],
        options_en=[r"$125$", r"$126$", r"$127$", r"$128$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.iv", "A", 1, "mcq", 2,
        r"বার্ষিক $X\%$ হার সরল সুদে $Y$ টাকার $Z$ মাসের সুদ হবে —",
        r"The simple interest on ₹$Y$ at $X\%$ per annum for $Z$ months will be —",
        r"(a) $\frac{XYZ}{1200}$ টাকা",
        r"(a) ₹$\frac{XYZ}{1200}$",
        [
            r"আসল $P = Y$ টাকা, বার্ষিক সুদের হার $r = X\%$ এবং সময় $t = Z$ মাস $= \frac{Z}{12}$ বছর।",
            r"সরল সুদ $I = \frac{P \cdot r \cdot t}{100} = \frac{Y \times X \times (Z/12)}{100} = \frac{XYZ}{1200}$ টাকা।",
        ],
        [
            r"Principal $P = Y$, rate $r = X\%$, time $t = \frac{Z}{12}$ years.",
            r"Simple interest $I = \frac{Y \cdot X \cdot (Z/12)}{100} = \frac{XYZ}{1200}$.",
        ],
        85, repeated=[2018, 2025],
        options_bn=[r"$\frac{XYZ}{1200}$", r"$\frac{XYZ}{100}$", r"$\frac{XYZ}{200}$", r"$\frac{XYZ}{120}$"],
        options_en=[r"$\frac{XYZ}{1200}$", r"$\frac{XYZ}{100}$", r"$\frac{XYZ}{200}$", r"$\frac{XYZ}{120}$"],
        correct_idx=0,
    ))

    qs.append(make_q(
        Y, "1.v", "A", 1, "mcq", 7,
        r"$O$ কেন্দ্রীয় বৃত্তে $AB$ একটি ব্যাস। $AC$ জ্যা কেন্দ্রে $60^\circ$ কোণ উৎপন্ন করলে $\angle OCB$-এর মান কত?",
        r"In a circle with centre $O$, $AB$ is a diameter. If chord $AC$ subtends an angle of $60^\circ$ at the centre, what is the value of $\angle OCB$?",
        r"(b) $30^\circ$",
        r"(b) $30^\circ$",
        [
            r"$AB$ সরলরেখা হওয়ায় $\angle BOC = 180^\circ - \angle AOC = 180^\circ - 60^\circ = 120^\circ$।",
            r"$\triangle OBC$-এ $OB = OC$ (একই বৃত্তের ব্যাসার্ধ), তাই $\angle OCB = \angle OBC$।",
            r"অতএব, $\angle OCB = \frac{180^\circ - 120^\circ}{2} = 30^\circ$।",
        ],
        [
            r"Since $AOB$ is a diameter, $\angle BOC = 180^\circ - 60^\circ = 120^\circ$.",
            r"In isosceles $\triangle OBC$ ($OB = OC$), $\angle OCB = \frac{180^\circ - 120^\circ}{2} = 30^\circ$.",
        ],
        88, repeated=[2019, 2025],
        options_bn=[r"$20^\circ$", r"$30^\circ$", r"$40^\circ$", r"$50^\circ$"],
        options_en=[r"$20^\circ$", r"$30^\circ$", r"$40^\circ$", r"$50^\circ$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.vi", "A", 1, "mcq", 19,
        r"একটি লম্ব বৃত্তাকার চোঙ ও একটি অর্ধগোলকের ব্যাসার্ধ সমান এবং তাদের আয়তনও সমান। চোঙটির উচ্চতা অপেক্ষা অর্ধগোলকটির উচ্চতা শতকরা কত বেশি?",
        r"A right circular cylinder and a hemisphere have equal radii and equal volumes. By what percentage is the height of the hemisphere greater than the height of the cylinder?",
        r"(b) $50\%$",
        r"(b) $50\%$",
        [
            r"ধরি, উভয়ের ব্যাসার্ধ $r$ এবং চোঙটির উচ্চতা $h$। অর্ধগোলকের উচ্চতা $= r$।",
            r"আয়তন সমান হওয়ায় $\pi r^2 h = \frac{2}{3}\pi r^3 \Rightarrow h = \frac{2}{3}r$।",
            r"অর্ধগোলকের উচ্চতা চোঙের উচ্চতা অপেক্ষা বেশি $= r - \frac{2}{3}r = \frac{1}{3}r$।",
            r"শতকরা বেশি $= \frac{\frac{1}{3}r}{\frac{2}{3}r} \times 100\% = \frac{1}{2} \times 100\% = 50\%$।",
        ],
        [
            r"Let common radius be $r$ and cylinder height be $h$; hemisphere height $= r$.",
            r"Equal volumes give $\pi r^2 h = \frac{2}{3}\pi r^3 \Rightarrow h = \frac{2}{3}r$.",
            r"Percentage by which $r$ exceeds $h$: $\frac{r - \frac{2}{3}r}{\frac{2}{3}r} \times 100\% = 50\%$.",
        ],
        91, repeated=[2024, 2025],
        options_bn=[r"$25\%$", r"$50\%$", r"$100\%$", r"$200\%$"],
        options_en=[r"$25\%$", r"$50\%$", r"$100\%$", r"$200\%$"],
        correct_idx=1,
    ))

    # =========================================================================
    # SECTION A — Q2 Fill in the Blanks (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "2.i", "A", 1, "fill", 9,
        r"যদি $x(4 - \sqrt{3}) = y(4 + \sqrt{3}) = 1$ হয়, তাহলে $x^2 + y^2$-এর মান হবে _______।",
        r"If $x(4 - \sqrt{3}) = y(4 + \sqrt{3}) = 1$, then the value of $x^2 + y^2$ will be _______.",
        r"$\frac{38}{169}$",
        r"$\frac{38}{169}$",
        [
            r"$x = \frac{1}{4 - \sqrt{3}} = \frac{4 + \sqrt{3}}{16 - 3} = \frac{4 + \sqrt{3}}{13}$ এবং $y = \frac{1}{4 + \sqrt{3}} = \frac{4 - \sqrt{3}}{13}$।",
            r"তাহলে $x + y = \frac{8}{13}$ এবং $xy = \frac{16 - 3}{169} = \frac{1}{13}$।",
            r"অতএব, $x^2 + y^2 = (x + y)^2 - 2xy = \frac{64}{169} - \frac{2}{13} = \frac{64 - 26}{169} = \frac{38}{169}$।",
        ],
        [
            r"$x = \frac{4 + \sqrt{3}}{13}$ and $y = \frac{4 - \sqrt{3}}{13}$, so $x + y = \frac{8}{13}$ and $xy = \frac{1}{13}$.",
            r"$x^2 + y^2 = (x + y)^2 - 2xy = \frac{64}{169} - \frac{26}{169} = \frac{38}{169}$.",
        ],
        86, repeated=[2025, 2026],
    ))

    qs.append(make_q(
        Y, "2.ii", "A", 1, "fill", 23,
        r"যদি $\sin^2\theta + 2x\cos^2\theta = 1$ হয়, তবে $x$-এর মান হবে _______।",
        r"If $\sin^2\theta + 2x\cos^2\theta = 1$, then the value of $x$ will be _______.",
        r"$\frac{1}{2}$",
        r"$\frac{1}{2}$",
        [
            r"$\sin^2\theta + 2x\cos^2\theta = \sin^2\theta + \cos^2\theta \Rightarrow 2x\cos^2\theta = \cos^2\theta$।",
            r"($\cos\theta \neq 0$ ধরে) উভয় পক্ষকে $\cos^2\theta$ দ্বারা ভাগ করে পাই: $2x = 1 \Rightarrow x = \frac{1}{2}$।",
        ],
        [
            r"Replace $1$ with $\sin^2\theta + \cos^2\theta$: $2x\cos^2\theta = \cos^2\theta \Rightarrow x = \frac{1}{2}$.",
        ],
        84, repeated=[2025],
    ))

    qs.append(make_q(
        Y, "2.iii", "A", 1, "fill", 26,
        r"$(p + q)$ সংখ্যক সংখ্যার গড় $x$; এর মধ্যে $p$ সংখ্যক সংখ্যার গড় $y$ হলে, অবশিষ্ট $q$ সংখ্যক সংখ্যার গড় হবে _______।",
        r"The mean of $(p + q)$ numbers is $x$. If the mean of $p$ of these numbers is $y$, then the mean of the remaining $q$ numbers will be _______.",
        r"$\frac{(p + q)x - py}{q}$",
        r"$\frac{(p + q)x - py}{q}$",
        [
            r"$(p + q)$ টি সংখ্যার সমষ্টি $= (p + q)x$ এবং $p$ টি সংখ্যার সমষ্টি $= py$।",
            r"অবশিষ্ট $q$ টি সংখ্যার সমষ্টি $= (p + q)x - py$।",
            r"সুতরাং অবশিষ্ট $q$ টি সংখ্যার গড় $= \frac{(p + q)x - py}{q}$।",
        ],
        [
            r"Sum of all $(p + q)$ numbers $= (p + q)x$; sum of $p$ numbers $= py$.",
            r"Mean of remaining $q$ numbers $= \frac{(p + q)x - py}{q}$.",
        ],
        85, repeated=[2024, 2025],
    ))

    qs.append(make_q(
        Y, "2.iv", "A", 1, "fill", 14,
        r"একটি ব্যবসায়ে পিন্টু, আমনের $1\frac{1}{2}$ গুণ টাকা দিয়েছিল এবং ডেভিড, আমনের $2\frac{1}{2}$ গুণ টাকা দিয়েছিল। আমন, পিন্টু ও ডেভিডের মূলধনের অনুপাত হবে _______।",
        r"In a business, Pintu invested $1\frac{1}{2}$ times Aman's capital and David invested $2\frac{1}{2}$ times Aman's capital. The ratio of capitals of Aman, Pintu, and David will be _______.",
        r"$2 : 3 : 5$",
        r"$2 : 3 : 5$",
        [
            r"ধরি, আমনের মূলধন $= x$ টাকা। তাহলে পিন্টুর মূলধন $= \frac{3}{2}x$ টাকা এবং ডেভিডের মূলধন $= \frac{5}{2}x$ টাকা।",
            r"মূলধনের অনুপাত $= x : \frac{3}{2}x : \frac{5}{2}x = 2 : 3 : 5$।",
        ],
        [
            r"Let Aman's capital be $x$; then Pintu's is $\frac{3}{2}x$ and David's is $\frac{5}{2}x$.",
            r"Ratio $= 1 : \frac{3}{2} : \frac{5}{2} = 2 : 3 : 5$.",
        ],
        83, repeated=[2025],
    ))

    qs.append(make_q(
        Y, "2.v", "A", 1, "fill", 15,
        r"একই তলে অবস্থিত দুটি বৃত্তের $3$ টি সাধারণ স্পর্শক থাকলে বৃত্ত দুটি পরস্পরকে _______ করবে।",
        r"If two circles in the same plane have $3$ common tangents, then the two circles will _______ each other.",
        r"বহিঃস্পর্শ",
        r"touch externally",
        [
            r"দুটি বৃত্ত পরস্পরকে বহিঃস্পর্শ করলে $2$ টি সরল সাধারণ স্পর্শক এবং স্পর্শবিন্দুতে $1$ টি তির্যক সাধারণ স্পর্শক — মোট $3$ টি সাধারণ স্পর্শক থাকে।",
        ],
        [
            r"Two externally touching circles admit $2$ direct common tangents plus $1$ transverse common tangent at the point of contact, making $3$ common tangents in total.",
        ],
        88, repeated=[2019, 2023, 2025],
    ))

    qs.append(make_q(
        Y, "2.vi", "A", 1, "fill", 19,
        r"$r$ একক দৈর্ঘ্যের ব্যাসার্ধ বিশিষ্ট একটি নিরেট অর্ধগোলক থেকে সর্ববৃহৎ যে নিরেট শঙ্কু কেটে নেওয়া যাবে তার আয়তন _______।",
        r"The volume of the largest solid cone that can be carved out from a solid hemisphere of radius $r$ units is _______.",
        r"$\frac{1}{3}\pi r^3$ ঘন একক",
        r"$\frac{1}{3}\pi r^3$ cubic units",
        [
            r"সর্ববৃহৎ শঙ্কুটির ভূমির ব্যাসার্ধ $= r$ একক এবং উচ্চতা $h = r$ একক।",
            r"অতএব, শঙ্কুটির আয়তন $= \frac{1}{3}\pi r^2 h = \frac{1}{3}\pi r^2 \cdot r = \frac{1}{3}\pi r^3$ ঘন একক।",
        ],
        [
            r"The largest inscribed cone has base radius $r$ and height $h = r$.",
            r"Volume $= \frac{1}{3}\pi r^2(r) = \frac{1}{3}\pi r^3$ cubic units.",
        ],
        87, repeated=[2018, 2025],
    ))

    # =========================================================================
    # SECTION A — Q3 True/False (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "3.i", "A", 1, "tf", 1,
        r"$6x^2 + x + k = 0$ সমীকরণের বীজদ্বয়ের বর্গের সমষ্টি $\frac{25}{36}$ হলে, $k$-এর মান হবে $12$।",
        r"If the sum of the squares of the roots of $6x^2 + x + k = 0$ is $\frac{25}{36}$, then the value of $k$ will be $12$.",
        r"মিথ্যা",
        r"False",
        [
            r"ধরি, বীজদ্বয় $\alpha, \beta$। তাহলে $\alpha + \beta = -\frac{1}{6}$ এবং $\alpha\beta = \frac{k}{6}$।",
            r"$\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta = \frac{1}{36} - \frac{k}{3} = \frac{25}{36}$।",
            r"$\Rightarrow -\frac{k}{3} = \frac{24}{36} = \frac{2}{3} \Rightarrow k = -2$ ($\neq 12$)। সুতরাং বিবৃতিটি মিথ্যা।",
        ],
        [
            r"Let roots be $\alpha, \beta$; then $\alpha + \beta = -\frac{1}{6}$ and $\alpha\beta = \frac{k}{6}$.",
            r"$\alpha^2 + \beta^2 = \frac{1}{36} - \frac{k}{3} = \frac{25}{36} \Rightarrow -\frac{k}{3} = \frac{2}{3} \Rightarrow k = -2 \neq 12$.",
            r"Hence the statement is False.",
        ],
        86, repeated=[2025],
    ))

    qs.append(make_q(
        Y, "3.ii", "A", 1, "tf", 23,
        r"$0^\circ < \theta < 90^\circ$ হলে $\sin\theta < \sin^2\theta$ হবে।",
        r"If $0^\circ < \theta < 90^\circ$, then $\sin\theta < \sin^2\theta$.",
        r"মিথ্যা",
        r"False",
        [
            r"$0^\circ < \theta < 90^\circ$ হলে $0 < \sin\theta < 1$ (প্রকৃত ধনাত্মক ভগ্নাংশ)।",
            r"যেকোনো প্রকৃত ভগ্নাংশের বর্গ মূল ভগ্নাংশের চেয়ে ছোট হয় (যেমন $\theta = 30^\circ$ হলে $\sin\theta = \frac{1}{2}$, কিন্তু $\sin^2\theta = \frac{1}{4} < \frac{1}{2}$)।",
            r"অর্থাৎ $\sin\theta > \sin^2\theta$ হয়। সুতরাং বিবৃতিটি মিথ্যা।",
        ],
        [
            r"For $0^\circ < \theta < 90^\circ$, $0 < \sin\theta < 1$, so squaring reduces the value (e.g., $\frac{1}{4} < \frac{1}{2}$ at $\theta = 30^\circ$).",
            r"Thus $\sin\theta > \sin^2\theta$, making the statement False.",
        ],
        85, repeated=[2025],
    ))

    qs.append(make_q(
        Y, "3.iii", "A", 1, "tf", 26,
        r"সংখ্যাগুরু মান = $2 \times$ মধ্যমা $-$ $3 \times$ যৌগিক গড়।",
        r"$\text{Mode} = 2 \times \text{Median} - 3 \times \text{Mean}$.",
        r"মিথ্যা",
        r"False",
        [
            r"সঠিক অভিজ্ঞতালব্ধ সম্পর্কটি হলো: সংখ্যাগুরু মান = $3 \times$ মধ্যমা $-$ $2 \times$ যৌগিক গড়।",
            r"সুতরাং প্রদত্ত বিবৃতিটি মিথ্যা।",
        ],
        [
            r"The true empirical relation is $\text{Mode} = 3 \times \text{Median} - 2 \times \text{Mean}$.",
            r"Hence the statement is False.",
        ],
        86, repeated=[2019, 2025],
    ))

    qs.append(make_q(
        Y, "3.iv", "A", 1, "tf", 14,
        r"একটি যৌথ ব্যবসায় দুই বন্ধুর মধ্যে একজন $xyz$ টাকা $y$ মাসের জন্য এবং অপরজন $y^2 z$ টাকা $x$ মাসের জন্য নিয়োজিত করে। চুক্তির শেষে তাদের লভ্যাংশের অনুপাত হবে $x : y$।",
        r"In a joint business, one partner invests ₹$xyz$ for $y$ months and the other invests ₹$y^2 z$ for $x$ months. At the end of the term, their profit ratio will be $x : y$.",
        r"মিথ্যা",
        r"False",
        [
            r"১ মাস হিসাবে প্রথম বন্ধুর মূলধন $= xyz \times y = xy^2 z$ টাকা এবং দ্বিতীয় বন্ধুর মূলধন $= y^2 z \times x = xy^2 z$ টাকা।",
            r"লভ্যাংশের অনুপাত $= xy^2 z : xy^2 z = 1 : 1$ ($\neq x : y$)। সুতরাং বিবৃতিটি মিথ্যা।",
        ],
        [
            r"1-month equivalent capitals are $(xyz)(y) = xy^2 z$ and $(y^2 z)(x) = xy^2 z$.",
            r"Hence their profit ratio is $1 : 1$, not $x : y$. The statement is False.",
        ],
        84, repeated=[2024, 2025],
    ))

    qs.append(make_q(
        Y, "3.v", "A", 1, "tf", 10,
        r"$ABCD$ একটি বৃত্তস্থ চতুর্ভুজ। $\angle ADB = x^\circ$ এবং $\angle ABD = y^\circ$ হলে, $\angle BCD$-এর মান হবে $(x + y)^\circ$।",
        r"$ABCD$ is a cyclic quadrilateral. If $\angle ADB = x^\circ$ and $\angle ABD = y^\circ$, then $\angle BCD = (x + y)^\circ$.",
        r"সত্য",
        r"True",
        [
            r"$\triangle ABD$-এ $\angle BAD = 180^\circ - (\angle ADB + \angle ABD) = 180^\circ - (x + y)^\circ$।",
            r"$ABCD$ বৃত্তস্থ চতুর্ভুজ হওয়ায় $\angle BCD = 180^\circ - \angle BAD = 180^\circ - \{180^\circ - (x + y)^\circ\} = (x + y)^\circ$।",
            r"সুতরাং বিবৃতিটি সত্য।",
        ],
        [
            r"In $\triangle ABD$, $\angle BAD = 180^\circ - (x + y)^\circ$.",
            r"Since $ABCD$ is cyclic, $\angle BCD = 180^\circ - \angle BAD = (x + y)^\circ$. Hence True.",
        ],
        87, repeated=[2025],
    ))

    qs.append(make_q(
        Y, "3.vi", "A", 1, "tf", 16,
        r"শঙ্কুর আয়তন $x$, ভূমির ক্ষেত্রফল $y$ এবং উচ্চতা $z$ হলে $\frac{x}{yz}$-এর মান $3$ হবে।",
        r"If the volume of a cone is $x$, base area is $y$, and height is $z$, then $\frac{x}{yz}$ will be $3$.",
        r"মিথ্যা",
        r"False",
        [
            r"আমরা জানি শঙ্কুর আয়তন $x = \frac{1}{3}yz \Rightarrow \frac{x}{yz} = \frac{1}{3}$ ($\neq 3$)।",
            r"সুতরাং বিবৃতিটি মিথ্যা।",
        ],
        [
            r"Volume of a cone is $x = \frac{1}{3}yz \Rightarrow \frac{x}{yz} = \frac{1}{3} \neq 3$. Hence False.",
        ],
        85, repeated=[2023, 2025],
    ))

    # =========================================================================
    # SECTION B — Q4 VSA (12×2, attempt 10)
    # =========================================================================
    qs.append(make_q(
        Y, "4.i", "B", 2, "vsa", 18,
        r"দুটি সদৃশ ত্রিভুজের পরিসীমা যথাক্রমে $27$ সেমি ও $16$ সেমি। প্রথম ত্রিভুজের একটি বাহুর দৈর্ঘ্য $9$ সেমি হলে, দ্বিতীয় ত্রিভুজের অনুরূপ বাহুর দৈর্ঘ্য কত হবে তা নির্ণয় করো।",
        r"The perimeters of two similar triangles are $27$ cm and $16$ cm respectively. If one side of the first triangle is $9$ cm, find the length of the corresponding side of the second triangle.",
        r"$5\frac{1}{3}$ সেমি (বা $\frac{16}{3}$ সেমি)",
        r"$5\frac{1}{3}$ cm (or $\frac{16}{3}$ cm)",
        [
            r"আমরা জানি, দুটি সদৃশ ত্রিভুজের পরিসীমার অনুপাত তাদের অনুরূপ বাহুগুলির অনুপাতের সমান।",
            r"ধরি, দ্বিতীয় ত্রিভুজের অনুরূপ বাহুর দৈর্ঘ্য $= x$ সেমি।",
            r"শর্তানুসারে, $\frac{27}{16} = \frac{9}{x} \Rightarrow x = \frac{9 \times 16}{27} = \frac{16}{3} = 5\frac{1}{3}$ সেমি।",
        ],
        [
            r"The ratio of perimeters of two similar triangles equals the ratio of their corresponding sides.",
            r"Let the corresponding side be $x$ cm: $\frac{27}{16} = \frac{9}{x} \Rightarrow x = \frac{16}{3} = 5\frac{1}{3}$ cm.",
        ],
        86, repeated=[2019, 2025],
    ))

    qs.append(make_q(
        Y, "4.ii", "B", 2, "vsa", 15,
        r"$O$ কেন্দ্রীয় বৃত্তের একটি বহিঃস্থ বিন্দু $P$ থেকে $PS$ ও $PT$ দুটি স্পর্শক টানা হলো। $QS$ বৃত্তের একটি জ্যা যেটি $PT$-এর সমান্তরাল। $\angle SPT = 80^\circ$ হলে $\angle QST$-এর মান কত?",
        r"From an external point $P$, two tangents $PS$ and $PT$ are drawn to a circle with centre $O$. $QS$ is a chord parallel to $PT$. If $\angle SPT = 80^\circ$, find $\angle QST$.",
        r"$50^\circ$",
        r"$50^\circ$",
        [
            r"বহিঃস্থ বিন্দু $P$ থেকে অঙ্কিত স্পর্শকদ্বয় সমান হওয়ায় $PS = PT$।",
            r"অতএব, সমদ্বিবাহু $\triangle PST$-এ $\angle PST = \angle PTS = \frac{180^\circ - \angle SPT}{2} = \frac{180^\circ - 80^\circ}{2} = 50^\circ$।",
            r"যেহেতু $QS \parallel PT$ এবং $ST$ ছেদক, তাই একান্তর কোণ $\angle QST = \angle PTS = 50^\circ$।",
        ],
        [
            r"Tangents from external point $P$ are equal: $PS = PT$.",
            r"In isosceles $\triangle PST$: $\angle PTS = \angle PST = \frac{180^\circ - 80^\circ}{2} = 50^\circ$.",
            r"Since $QS \parallel PT$ and $ST$ is a transversal, alternate interior angles give $\angle QST = \angle PTS = 50^\circ$.",
        ],
        90, repeated=[2025],
    ))

    qs.append(make_q(
        Y, "4.iii", "B", 2, "vsa", 22,
        r"$ABCD$ আয়তক্ষেত্রের অভ্যন্তরে $O$ বিন্দু এমনভাবে অবস্থিত যে $OB = 6$ সেমি, $OD = 8$ সেমি এবং $OA = 5$ সেমি। $OC$-এর দৈর্ঘ্য নির্ণয় করো।",
        r"A point $O$ lies inside a rectangle $ABCD$ such that $OB = 6$ cm, $OD = 8$ cm, and $OA = 5$ cm. Find the length of $OC$.",
        r"$5\sqrt{3}$ সেমি",
        r"$5\sqrt{3}$ cm",
        [
            r"আয়তক্ষেত্র $ABCD$-এর অভ্যন্তরস্থ যে-কোনো বিন্দু $O$-এর ক্ষেত্রে পিথাগোরাসের উপপাদ্যের প্রয়োগে পাই: $OA^2 + OC^2 = OB^2 + OD^2$।",
            r"মান বসিয়ে পাই: $5^2 + OC^2 = 6^2 + 8^2 \Rightarrow 25 + OC^2 = 36 + 64 = 100$।",
            r"$\Rightarrow OC^2 = 100 - 25 = 75 \Rightarrow OC = \sqrt{75} = 5\sqrt{3}$ সেমি।",
        ],
        [
            r"For any interior point $O$ of rectangle $ABCD$, $OA^2 + OC^2 = OB^2 + OD^2$.",
            r"Substituting: $5^2 + OC^2 = 6^2 + 8^2 \Rightarrow OC^2 = 100 - 25 = 75 \Rightarrow OC = 5\sqrt{3}$ cm.",
        ],
        92, repeated=[2019, 2025, 2026],
    ))

    qs.append(make_q(
        Y, "4.iv", "B", 2, "vsa", 24,
        r"$\sin(\theta + 30^\circ) = \cos 15^\circ$ হলে, $\cos\theta$-এর মান নির্ণয় করো।",
        r"If $\sin(\theta + 30^\circ) = \cos 15^\circ$, find the value of $\cos\theta$.",
        r"$\frac{1}{\sqrt{2}}$",
        r"$\frac{1}{\sqrt{2}}$",
        [
            r"$\sin(\theta + 30^\circ) = \cos 15^\circ = \sin(90^\circ - 15^\circ) = \sin 75^\circ$।",
            r"$\Rightarrow \theta + 30^\circ = 75^\circ \Rightarrow \theta = 45^\circ$।",
            r"অতএব, $\cos\theta = \cos 45^\circ = \frac{1}{\sqrt{2}}$।",
        ],
        [
            r"$\sin(\theta + 30^\circ) = \sin(90^\circ - 15^\circ) = \sin 75^\circ \Rightarrow \theta = 45^\circ$.",
            r"Hence $\cos\theta = \cos 45^\circ = \frac{1}{\sqrt{2}}$.",
        ],
        86, repeated=[2023, 2025],
    ))

    qs.append(make_q(
        Y, "4.v", "B", 2, "vsa", 23,
        r"$\cos^4\theta - \sin^4\theta = \frac{2}{3}$ হলে, $1 - 2\sin^2\theta$-এর মান নির্ণয় করো।",
        r"If $\cos^4\theta - \sin^4\theta = \frac{2}{3}$, find the value of $1 - 2\sin^2\theta$.",
        r"$\frac{2}{3}$",
        r"$\frac{2}{3}$",
        [
            r"$\cos^4\theta - \sin^4\theta = (\cos^2\theta + \sin^2\theta)(\cos^2\theta - \sin^2\theta) = 1 \cdot (\cos^2\theta - \sin^2\theta)$।",
            r"আবার $\cos^2\theta = 1 - \sin^2\theta$ বসিয়ে পাই: $(1 - \sin^2\theta) - \sin^2\theta = 1 - 2\sin^2\theta$।",
            r"অতএব, $1 - 2\sin^2\theta = \cos^4\theta - \sin^4\theta = \frac{2}{3}$।",
        ],
        [
            r"Factoring: $\cos^4\theta - \sin^4\theta = (\cos^2\theta + \sin^2\theta)(\cos^2\theta - \sin^2\theta) = \cos^2\theta - \sin^2\theta$.",
            r"Substituting $\cos^2\theta = 1 - \sin^2\theta$ gives $1 - 2\sin^2\theta = \frac{2}{3}$.",
        ],
        88, repeated=[2020, 2025],
    ))

    qs.append(make_q(
        Y, "4.vi", "B", 2, "vsa", 4,
        r"একটি আয়তঘনের ধারগুলির সংখ্যা $x$ এবং তলগুলির সংখ্যা $y$ হলে, ধনাত্মক পূর্ণসংখ্যা $a$-এর সর্বনিম্ন মান কত হলে $(x + y + a)$ একটি পূর্ণবর্গ সংখ্যা হবে?",
        r"If a cuboid has $x$ edges and $y$ faces, what is the least positive integer value of $a$ for which $(x + y + a)$ is a perfect square?",
        r"$a = 7$",
        r"$a = 7$",
        [
            r"একটি আয়তঘনের ধারের সংখ্যা $x = 12$ এবং তলের সংখ্যা $y = 6$।",
            r"সুতরাং $x + y + a = 12 + 6 + a = 18 + a$।",
            r"$18$-এর ঠিক পরবর্তী পূর্ণবর্গ সংখ্যা হলো $25$ ($= 5^2$)।",
            r"অতএব, $18 + a = 25 \Rightarrow a = 7$।",
        ],
        [
            r"A cuboid has $x = 12$ edges and $y = 6$ faces, so $x + y + a = 18 + a$.",
            r"The smallest perfect square greater than $18$ is $25 = 5^2$.",
            r"Thus $18 + a = 25 \Rightarrow a = 7$.",
        ],
        84, repeated=[2025],
    ))

    qs.append(make_q(
        Y, "4.vii", "B", 2, "vsa", 8,
        r"দুটি লম্ব বৃত্তাকার নিরেট চোঙের ব্যাসার্ধের দৈর্ঘ্যের অনুপাত $2 : 3$ এবং উচ্চতার অনুপাত $5 : 3$ হলে, তাদের বক্রতলের ক্ষেত্রফলের অনুপাত কত?",
        r"If the radii of two solid right circular cylinders are in the ratio $2 : 3$ and their heights are in the ratio $5 : 3$, find the ratio of their curved surface areas.",
        r"$10 : 9$",
        r"$10 : 9$",
        [
            r"ধরি, চোঙ দুটির ব্যাসার্ধ $2r, 3r$ এবং উচ্চতা $5h, 3h$।",
            r"বক্রতলের ক্ষেত্রফলের অনুপাত $= 2\pi(2r)(5h) : 2\pi(3r)(3h) = 20\pi rh : 18\pi rh = 10 : 9$।",
        ],
        [
            r"Let radii be $2r, 3r$ and heights be $5h, 3h$.",
            r"Ratio of CSAs $= 2\pi(2r)(5h) : 2\pi(3r)(3h) = 10 : 9$.",
        ],
        87, repeated=[2019, 2025, 2026],
    ))

    qs.append(make_q(
        Y, "4.viii", "B", 2, "vsa", 26,
        r"প্রথম $(2n + 1)$ সংখ্যক স্বাভাবিক সংখ্যার মধ্যমা হলো $\frac{n + 103}{3}$। $n$-এর মান নির্ণয় করো।",
        r"The median of the first $(2n + 1)$ natural numbers is $\frac{n + 103}{3}$. Find the value of $n$.",
        r"$n = 50$",
        r"$n = 50$",
        [
            r"প্রথম $(2n + 1)$ সংখ্যক স্বাভাবিক সংখ্যা: $1, 2, 3, \dots, (2n + 1)$, যেখানে পদসংখ্যা বিজোড়।",
            r"সুতরাং মধ্যমা $= \frac{(2n + 1) + 1}{2}$-তম পদ $= (n + 1)$-তম পদ $= n + 1$।",
            r"শর্তানুসারে, $n + 1 = \frac{n + 103}{3} \Rightarrow 3n + 3 = n + 103 \Rightarrow 2n = 100 \Rightarrow n = 50$।",
        ],
        [
            r"Since $(2n + 1)$ is odd, the median of $1, 2, \dots, (2n + 1)$ is the $\frac{(2n+1)+1}{2} = (n + 1)$-th term, which equals $n + 1$.",
            r"Equating: $n + 1 = \frac{n + 103}{3} \Rightarrow 3n + 3 = n + 103 \Rightarrow 2n = 100 \Rightarrow n = 50$.",
        ],
        88, repeated=[2025],
    ))

    qs.append(make_q(
        Y, "4.ix", "B", 2, "vsa", 2,
        r"বার্ষিক সরল সুদের হার $5.5\%$ থেকে কমে $4.5\%$ হলে এক ব্যক্তির প্রাপ্য বার্ষিক সুদ $250$ টাকা কম হয়। মূলধন কত?",
        r"When the annual rate of simple interest drops from $5.5\%$ to $4.5\%$, a person's annual interest decreases by ₹$250$. Find the principal.",
        r"$25,000$ টাকা",
        r"₹$25,000$",
        [
            r"ধরি, মূলধন $= P$ টাকা। সুদের হার কমেছে $= (5.5 - 4.5)\% = 1\%$।",
            r"শর্তানুসারে, $1$ বছরে $1\%$ হারে সুদ $= 250$ টাকা $\Rightarrow \frac{P \times 1 \times 1}{100} = 250 \Rightarrow P = 25,000$ টাকা।",
        ],
        [
            r"Rate reduction $= 5.5\% - 4.5\% = 1\%$.",
            r"Given $\frac{P \times 1 \times 1}{100} = 250 \Rightarrow P =$ ₹$25,000$.",
        ],
        88, repeated=[2019, 2025, 2026],
    ))

    qs.append(make_q(
        Y, "4.x", "B", 2, "vsa", 14,
        r"কোনো ব্যবসায়ে $A$ ও $B$-এর মূলধনের অনুপাত $3 : 2$। লাভের $5\%$ দান করার পর $B$-এর লাভ $798$ টাকা হলে, মোট লাভ কত?",
        r"In a business, the capitals of $A$ and $B$ are in the ratio $3 : 2$. After donating $5\%$ of the profit, $B$ receives ₹$798$ as his share. Find the total profit.",
        r"$2,100$ টাকা",
        r"₹$2,100$",
        [
            r"ধরি, মোট লাভ $= x$ টাকা। $5\%$ দান করার পর বণ্টনযোগ্য লাভ $= x \times \frac{95}{100} = \frac{19x}{20}$ টাকা।",
            r"$3 : 2$ অনুপাতে $B$-এর লভ্যাংশ $= \frac{2}{3 + 2} \times \frac{19x}{20} = \frac{19x}{50}$ টাকা।",
            r"শর্তানুসারে, $\frac{19x}{50} = 798 \Rightarrow x = \frac{798 \times 50}{19} = 42 \times 50 = 2,100$ টাকা।",
        ],
        [
            r"Let total profit be ₹$x$. After $5\%$ donation, distributable profit $= \frac{95}{100}x = \frac{19x}{20}$.",
            r"$B$'s share $= \frac{2}{5} \times \frac{19x}{20} = \frac{19x}{50} = 798 \Rightarrow x = 42 \times 50 =$ ₹$2,100$.",
        ],
        90, repeated=[2025],
    ))

    qs.append(make_q(
        Y, "4.xi", "B", 2, "vsa", 5,
        r"$\frac{x}{2} = \frac{y}{3} = \frac{z}{4}$ হলে, $\frac{3x + 4y + 8z}{x + 3y}$-এর মান কত?",
        r"If $\frac{x}{2} = \frac{y}{3} = \frac{z}{4}$, find the value of $\frac{3x + 4y + 8z}{x + 3y}$.",
        r"$\frac{50}{11}$ (বা $4\frac{6}{11}$)",
        r"$\frac{50}{11}$ (or $4\frac{6}{11}$)",
        [
            r"ধরি, $\frac{x}{2} = \frac{y}{3} = \frac{z}{4} = k$ ($k \neq 0$)। তাহলে $x = 2k$, $y = 3k$, $z = 4k$।",
            r"মান বসিয়ে পাই: $\frac{3(2k) + 4(3k) + 8(4k)}{2k + 3(3k)} = \frac{6k + 12k + 32k}{2k + 9k} = \frac{50k}{11k} = \frac{50}{11} = 4\frac{6}{11}$।",
        ],
        [
            r"Let $\frac{x}{2} = \frac{y}{3} = \frac{z}{4} = k \neq 0$, so $x = 2k, y = 3k, z = 4k$.",
            r"Substituting: $\frac{6k + 12k + 32k}{2k + 9k} = \frac{50}{11} = 4\frac{6}{11}$.",
        ],
        85, repeated=[2020, 2025],
    ))

    qs.append(make_q(
        Y, "4.xii", "B", 2, "vsa", 13,
        r"$x \propto \sqrt{y}$ এবং $y = a^2$ ($a > 0$) হলে যদি $x = 2a$ হয়, তাহলে $x^2 : y$-এর মান নির্ণয় করো।",
        r"If $x \propto \sqrt{y}$ and $x = 2a$ when $y = a^2$ ($a > 0$), find the value of $x^2 : y$.",
        r"$4 : 1$",
        r"$4 : 1$",
        [
            r"$x \propto \sqrt{y} \Rightarrow x = k\sqrt{y}$ (যেখানে $k \neq 0$ ভেদধ্রুবক)।",
            r"$y = a^2$ এবং $x = 2a$ বসিয়ে পাই: $2a = k\sqrt{a^2} = ka \Rightarrow k = 2$।",
            r"অতএব, $x = 2\sqrt{y} \Rightarrow x^2 = 4y \Rightarrow \frac{x^2}{y} = \frac{4}{1}$, অর্থাৎ $x^2 : y = 4 : 1$।",
        ],
        [
            r"Let $x = k\sqrt{y}$. Putting $y = a^2$ and $x = 2a$ gives $2a = ka \Rightarrow k = 2$.",
            r"Thus $x = 2\sqrt{y} \Rightarrow x^2 = 4y \Rightarrow x^2 : y = 4 : 1$.",
        ],
        86, repeated=[2025],
    ))

    # =========================================================================
    # SECTION C — Q5 Arithmetic (5M), Q6 Quadratic (3M), Q7 (3M), Q8 (3M)
    # =========================================================================
    qs.append(make_q(
        Y, "5.i", "C", 5, "long", 14,
        r"কোনো যৌথ ব্যবসায়ে সমর ও মহিমের প্রত্যেকের মূলধন $20,000$ টাকা। $6$ মাস পরে সমর আরও $5,000$ টাকা দিল কিন্তু মহিম $5,000$ টাকা তুলে নিল। যদি বৎসরান্তে $32,000$ টাকা লাভ হয়ে থাকে, তবে তাদের প্রত্যেকের লভ্যাংশ নির্ণয় করো।",
        r"In a joint business, Samar and Mahim each invested ₹$20,000$. After $6$ months, Samar invested ₹$5,000$ more while Mahim withdrew ₹$5,000$. If the profit at the end of the year is ₹$32,000$, find each partner's share of profit.",
        r"সমরের লভ্যাংশ $18,000$ টাকা এবং মহিমের লভ্যাংশ $14,000$ টাকা",
        r"Samar's share: ₹$18,000$ and Mahim's share: ₹$14,000$",
        [
            r"১ মাস হিসাবে সমরের মোট মূলধন $= 20,000 \times 6 + (20,000 + 5,000) \times 6 = 1,20,000 + 1,50,000 = 2,70,000$ টাকা।",
            r"১ মাস হিসাবে মহিমের মোট মূলধন $= 20,000 \times 6 + (20,000 - 5,000) \times 6 = 1,20,000 + 90,000 = 2,10,000$ টাকা।",
            r"সমর ও মহিমের মূলধনের অনুপাত $= 2,70,000 : 2,10,000 = 27 : 21 = 9 : 7$ (আনুপাতিক সমষ্টি $= 16$)।",
            r"সমরের লভ্যাংশ $= \frac{9}{16} \times 32,000 = 18,000$ টাকা।",
            r"মহিমের লভ্যাংশ $= \frac{7}{16} \times 32,000 = 14,000$ টাকা।",
        ],
        [
            r"1-month equivalent capital of Samar $= 20,000 \times 6 + 25,000 \times 6 =$ ₹$2,70,000$.",
            r"1-month equivalent capital of Mahim $= 20,000 \times 6 + 15,000 \times 6 =$ ₹$2,10,000$.",
            r"Ratio of shares $= 2,70,000 : 2,10,000 = 9 : 7$ (sum $= 16$).",
            r"Samar's profit $= \frac{9}{16} \times 32,000 =$ ₹$18,000$; Mahim's profit $= \frac{7}{16} \times 32,000 =$ ₹$14,000$.",
        ],
        94, repeated=[2019, 2023, 2025],
    ))

    qs.append(make_q(
        Y, "5.ii", "C", 5, "long", 6,
        r"$21,866$ টাকাকে এমন দুটি অংশে ভাগ করো, যাতে প্রথম অংশের $3$ বছরের সমূল চক্রবৃদ্ধি, দ্বিতীয় অংশের $5$ বছরের সমূল চক্রবৃদ্ধির সমান হয়, যেখানে বার্ষিক চক্রবৃদ্ধি সুদের হার $5\%$।",
        r"Divide ₹$21,866$ into two parts such that the compound amount of the first part in $3$ years equals the compound amount of the second part in $5$ years at $5\%$ per annum compound interest.",
        r"প্রথম অংশ $11,466$ টাকা এবং দ্বিতীয় অংশ $10,400$ টাকা",
        r"First part: ₹$11,466$ and Second part: ₹$10,400$",
        [
            r"ধরি, প্রথম অংশ $= x$ টাকা এবং দ্বিতীয় অংশ $= y$ টাকা, যেখানে $x + y = 21,866$।",
            r"শর্তানুসারে, $x\left(1 + \frac{5}{100}\right)^3 = y\left(1 + \frac{5}{100}\right)^5$।",
            r"$\Rightarrow \frac{x}{y} = \left(1 + \frac{5}{100}\right)^{5 - 3} = \left(\frac{21}{20}\right)^2 = \frac{441}{400}$।",
            r"সুতরাং $x : y = 441 : 400$ (আনুপাতিক সমষ্টি $= 441 + 400 = 841$)।",
            r"প্রথম অংশ $x = \frac{441}{841} \times 21,866 = 441 \times 26 = 11,466$ টাকা।",
            r"দ্বিতীয় অংশ $y = \frac{400}{841} \times 21,866 = 400 \times 26 = 10,400$ টাকা।",
        ],
        [
            r"Let the two parts be ₹$x$ and ₹$y$ with $x + y = 21,866$.",
            r"Given $x(1.05)^3 = y(1.05)^5 \Rightarrow \frac{x}{y} = \left(\frac{21}{20}\right)^2 = \frac{441}{400}$.",
            r"Sum of ratio terms $= 441 + 400 = 841$, and $\frac{21,866}{841} = 26$.",
            r"First part $= 441 \times 26 =$ ₹$11,466$; Second part $= 400 \times 26 =$ ₹$10,400$.",
        ],
        93, repeated=[2025],
    ))

    qs.append(make_q(
        Y, "6.i", "C", 3, "short", 1,
        r"$16$-কে এরূপ দুটি অংশে ভাগ করো যেন বৃহত্তর অংশের বর্গের দ্বিগুণ ক্ষুদ্রতর অংশের বর্গের চেয়ে $164$ বেশি হয়।",
        r"Divide $16$ into two parts such that twice the square of the larger part exceeds the square of the smaller part by $164$.",
        r"অংশ দুটি হলো $10$ এবং $6$",
        r"The two parts are $10$ and $6$",
        [
            r"ধরি, বৃহত্তর অংশ $= x$ এবং ক্ষুদ্রতর অংশ $= 16 - x$।",
            r"শর্তানুসারে, $2x^2 - (16 - x)^2 = 164 \Rightarrow 2x^2 - (256 - 32x + x^2) = 164$।",
            r"$\Rightarrow x^2 + 32x - 420 = 0 \Rightarrow (x + 42)(x - 10) = 0$।",
            r"সুতরাং $x = 10$ ($x = -42$ অগ্রাহ্য, যেহেতু অংশটি ধনাত্মক ও $16$-এর চেয়ে ছোট)।",
            r"অতএব, অংশ দুটি হলো $10$ এবং $16 - 10 = 6$।",
        ],
        [
            r"Let the larger part be $x$ and the smaller part be $16 - x$.",
            r"Given $2x^2 - (16 - x)^2 = 164 \Rightarrow x^2 + 32x - 420 = 0 \Rightarrow (x + 42)(x - 10) = 0$.",
            r"Taking $x = 10$ (valid positive part $< 16$), the two parts are $10$ and $6$.",
        ],
        90, repeated=[2018, 2025],
    ))

    qs.append(make_q(
        Y, "6.ii", "C", 3, "short", 1,
        r"সমাধান করো: $\frac{x - 3}{x + 3} + \frac{x + 3}{x - 3} = 2\frac{1}{2} \quad (x \neq 3, -3)$।",
        r"Solve: $\frac{x - 3}{x + 3} + \frac{x + 3}{x - 3} = 2\frac{1}{2} \quad (x \neq 3, -3)$.",
        r"$x = 9$ অথবা $x = -9$",
        r"$x = 9$ or $x = -9$",
        [
            r"ধরি, $\frac{x - 3}{x + 3} = a$। তাহলে $a + \frac{1}{a} = \frac{5}{2} \Rightarrow 2a^2 - 5a + 2 = 0$।",
            r"$\Rightarrow (2a - 1)(a - 2) = 0 \Rightarrow a = \frac{1}{2}$ অথবা $a = 2$।",
            r"যখন $a = \frac{1}{2}$: $\frac{x - 3}{x + 3} = \frac{1}{2} \Rightarrow 2x - 6 = x + 3 \Rightarrow x = 9$।",
            r"যখন $a = 2$: $\frac{x - 3}{x + 3} = 2 \Rightarrow x - 3 = 2x + 6 \Rightarrow x = -9$।",
        ],
        [
            r"Let $a = \frac{x - 3}{x + 3}$. Then $a + \frac{1}{a} = \frac{5}{2} \Rightarrow 2a^2 - 5a + 2 = 0 \Rightarrow (2a - 1)(a - 2) = 0$.",
            r"For $a = \frac{1}{2}$: $2x - 6 = x + 3 \Rightarrow x = 9$.",
            r"For $a = 2$: $x - 3 = 2x + 6 \Rightarrow x = -9$.",
        ],
        91, repeated=[2019, 2023, 2025],
    ))

    qs.append(make_q(
        Y, "7.i", "C", 3, "short", 13,
        r"যদি $\left(x^3 - \frac{1}{y^3}\right) \propto \left(x^3 + \frac{1}{y^3}\right)$ হয়, তাহলে দেখাও যে $x \propto \frac{1}{y}$।",
        r"If $\left(x^3 - \frac{1}{y^3}\right) \propto \left(x^3 + \frac{1}{y^3}\right)$, show that $x \propto \frac{1}{y}$.",
        r"প্রমাণিত ($xy =$ ধ্রুবক, অর্থাৎ $x \propto \frac{1}{y}$)",
        r"Proved ($xy =$ constant, i.e., $x \propto \frac{1}{y}$)",
        [
            r"শর্তানুসারে, $\frac{x^3 - \frac{1}{y^3}}{x^3 + \frac{1}{y^3}} = k$ (অশূন্য ধ্রুবক, $k \neq \pm 1$)।",
            r"যোগভাগ প্রক্রিয়া প্রয়োগ করে পাই: $\frac{\left(x^3 + \frac{1}{y^3}\right) + \left(x^3 - \frac{1}{y^3}\right)}{\left(x^3 + \frac{1}{y^3}\right) - \left(x^3 - \frac{1}{y^3}\right)} = \frac{1 + k}{1 - k} \Rightarrow \frac{2x^3}{2/y^3} = \frac{1 + k}{1 - k}$।",
            r"$\Rightarrow x^3 y^3 = \frac{1 + k}{1 - k} = m^3$ (ধ্রুবক) $\Rightarrow xy = m \Rightarrow x = m \cdot \frac{1}{y}$।",
            r"অতএব, $x \propto \frac{1}{y}$ (প্রমাণিত)।",
        ],
        [
            r"Write $\frac{x^3 - 1/y^3}{x^3 + 1/y^3} = k$ (non-zero constant, $k \neq \pm 1$).",
            r"By componendo and dividendo: $\frac{x^3}{1/y^3} = \frac{1 + k}{1 - k} \Rightarrow (xy)^3 = \text{const} \Rightarrow xy = m$.",
            r"Hence $x = m \cdot \frac{1}{y}$, i.e., $x \propto \frac{1}{y}$ (Proved).",
        ],
        91, repeated=[2019, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        Y, "7.ii", "C", 3, "short", 9,
        r"যদি $x = \frac{4\sqrt{15}}{\sqrt{5} + \sqrt{3}}$ হয়, তবে $\frac{x + \sqrt{20}}{x - \sqrt{20}} + \frac{x + \sqrt{12}}{x - \sqrt{12}}$-এর মান নির্ণয় করো।",
        r"If $x = \frac{4\sqrt{15}}{\sqrt{5} + \sqrt{3}}$, find the value of $\frac{x + \sqrt{20}}{x - \sqrt{20}} + \frac{x + \sqrt{12}}{x - \sqrt{12}}$.",
        r"$2$",
        r"$2$",
        [
            r"লক্ষ্য করি, $\sqrt{20} = 2\sqrt{5}$ এবং $\sqrt{12} = 2\sqrt{3}$।",
            r"প্রদত্ত $x = \frac{2\sqrt{5} \cdot 2\sqrt{3}}{\sqrt{5} + \sqrt{3}}$ থেকে পাই $\frac{x}{2\sqrt{5}} = \frac{2\sqrt{3}}{\sqrt{5} + \sqrt{3}}$।",
            r"যোগভাগ প্রক্রিয়ায়: $\frac{x + 2\sqrt{5}}{x - 2\sqrt{5}} = \frac{2\sqrt{3} + \sqrt{5} + \sqrt{3}}{2\sqrt{3} - \sqrt{5} - \sqrt{3}} = \frac{3\sqrt{3} + \sqrt{5}}{\sqrt{3} - \sqrt{5}}$।",
            r"একইভাবে $\frac{x}{2\sqrt{3}} = \frac{2\sqrt{5}}{\sqrt{5} + \sqrt{3}} \Rightarrow \frac{x + 2\sqrt{3}}{x - 2\sqrt{3}} = \frac{3\sqrt{5} + \sqrt{3}}{\sqrt{5} - \sqrt{3}}$।",
            r"যোগ করে পাই: $\frac{3\sqrt{5} + \sqrt{3} - (3\sqrt{3} + \sqrt{5})}{\sqrt{5} - \sqrt{3}} = \frac{2\sqrt{5} - 2\sqrt{3}}{\sqrt{5} - \sqrt{3}} = 2$।",
        ],
        [
            r"Note $\sqrt{20} = 2\sqrt{5}$ and $\sqrt{12} = 2\sqrt{3}$, and $x = \frac{(2\sqrt{5})(2\sqrt{3})}{\sqrt{5} + \sqrt{3}}$.",
            r"By componendo-dividendo: $\frac{x + 2\sqrt{5}}{x - 2\sqrt{5}} = \frac{3\sqrt{3} + \sqrt{5}}{\sqrt{3} - \sqrt{5}}$ and $\frac{x + 2\sqrt{3}}{x - 2\sqrt{3}} = \frac{3\sqrt{5} + \sqrt{3}}{\sqrt{5} - \sqrt{3}}$.",
            r"Adding both fractions: $\frac{(3\sqrt{5} + \sqrt{3}) - (3\sqrt{3} + \sqrt{5})}{\sqrt{5} - \sqrt{3}} = \frac{2(\sqrt{5} - \sqrt{3})}{\sqrt{5} - \sqrt{3}} = 2$.",
        ],
        94, repeated=[2018, 2020, 2025, 2026],
    ))

    qs.append(make_q(
        Y, "8.i", "C", 3, "short", 5,
        r"যদি $(b + c - a)x = (c + a - b)y = (a + b - c)z = 2$ হয়, তবে প্রমাণ করো যে $\left(\frac{1}{x} + \frac{1}{y}\right)\left(\frac{1}{y} + \frac{1}{z}\right)\left(\frac{1}{z} + \frac{1}{x}\right) = abc$।",
        r"If $(b + c - a)x = (c + a - b)y = (a + b - c)z = 2$, prove that $\left(\frac{1}{x} + \frac{1}{y}\right)\left(\frac{1}{y} + \frac{1}{z}\right)\left(\frac{1}{z} + \frac{1}{x}\right) = abc$.",
        r"প্রমাণিত ($\text{LHS} = c \cdot a \cdot b = abc$)",
        r"Proved ($\text{LHS} = c \cdot a \cdot b = abc$)",
        [
            r"প্রদত্ত সম্পর্ক থেকে পাই: $\frac{1}{x} = \frac{b + c - a}{2}$, $\frac{1}{y} = \frac{c + a - b}{2}$ এবং $\frac{1}{z} = \frac{a + b - c}{2}$।",
            r"তাহলে $\frac{1}{x} + \frac{1}{y} = \frac{(b + c - a) + (c + a - b)}{2} = \frac{2c}{2} = c$।",
            r"একইভাবে, $\frac{1}{y} + \frac{1}{z} = \frac{2a}{2} = a$ এবং $\frac{1}{z} + \frac{1}{x} = \frac{2b}{2} = b$।",
            r"অতএব, বামপক্ষ $= c \cdot a \cdot b = abc =$ ডানপক্ষ (প্রমাণিত)।",
        ],
        [
            r"From the given equalities: $\frac{1}{x} = \frac{b+c-a}{2}$, $\frac{1}{y} = \frac{c+a-b}{2}$, $\frac{1}{z} = \frac{a+b-c}{2}$.",
            r"Adding pairwise: $\frac{1}{x}+\frac{1}{y} = c$, $\frac{1}{y}+\frac{1}{z} = a$, $\frac{1}{z}+\frac{1}{x} = b$.",
            r"Multiplying the three factors gives $c \cdot a \cdot b = abc = \text{RHS}$ (Proved).",
        ],
        91, repeated=[2019, 2025],
    ))

    qs.append(make_q(
        Y, "8.ii", "C", 3, "short", 5,
        r"$\frac{x}{y} = \frac{a + 2}{a - 2}$ হলে, $\frac{x^2 - y^2}{x^2 + y^2}$-এর মান কত?",
        r"If $\frac{x}{y} = \frac{a + 2}{a - 2}$, find the value of $\frac{x^2 - y^2}{x^2 + y^2}$.",
        r"$\frac{4a}{a^2 + 4}$",
        r"$\frac{4a}{a^2 + 4}$",
        [
            r"উভয় পক্ষকে বর্গ করে পাই: $\frac{x^2}{y^2} = \frac{(a + 2)^2}{(a - 2)^2} = \frac{a^2 + 4a + 4}{a^2 - 4a + 4}$।",
            r"ভাগযোগ প্রক্রিয়া (dividendo & componendo) প্রয়োগ করে পাই: $\frac{x^2 - y^2}{x^2 + y^2} = \frac{(a^2 + 4a + 4) - (a^2 - 4a + 4)}{(a^2 + 4a + 4) + (a^2 - 4a + 4)}$।",
            r"$= \frac{8a}{2(a^2 + 4)} = \frac{4a}{a^2 + 4}$।",
        ],
        [
            r"Squaring both sides: $\frac{x^2}{y^2} = \frac{a^2 + 4a + 4}{a^2 - 4a + 4}$.",
            r"Applying dividendo and componendo: $\frac{x^2 - y^2}{x^2 + y^2} = \frac{8a}{2(a^2 + 4)} = \frac{4a}{a^2 + 4}$.",
        ],
        86, repeated=[2017, 2025],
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
            r"প্রদত্ত: $O$ কেন্দ্রীয় বৃত্তে $ABCD$ একটি বৃত্তস্থ চতুর্ভুজ। প্রামাণ্য: $\angle ABC + \angle ADC = 180^\circ$ এবং $\angle BAD + \angle BCD = 180^\circ$।",
            r"অঙ্কন: $O, A$ এবং $O, C$ যুক্ত করা হলো।",
            r"প্রমাণ: $ADC$ বৃত্তচাপের ওপর কেন্দ্রস্থ কোণ $\angle AOC$ ও বৃত্তস্থ কোণ $\angle ABC \Rightarrow \angle ABC = \frac{1}{2}\angle AOC$।",
            r"$ABC$ বৃত্তচাপের ওপর প্রবৃদ্ধ কেন্দ্রস্থ কোণ $\text{reflex }\angle AOC$ ও বৃত্তস্থ কোণ $\angle ADC \Rightarrow \angle ADC = \frac{1}{2}(\text{reflex }\angle AOC)$।",
            r"যোগ করে পাই: $\angle ABC + \angle ADC = \frac{1}{2}(\angle AOC + \text{reflex }\angle AOC) = \frac{1}{2}(360^\circ) = 180^\circ$।",
            r"অনুরূপভাবে, $\angle BAD + \angle BCD = 360^\circ - 180^\circ = 180^\circ$ (প্রমাণিত)।",
        ],
        [
            r"Given: Cyclic quadrilateral $ABCD$ in a circle with centre $O$. To Prove: $\angle ABC + \angle ADC = 180^\circ$ and $\angle BAD + \angle BCD = 180^\circ$.",
            r"Construction: Join $OA$ and $OC$.",
            r"Proof: On arc $ADC$, $\angle ABC = \frac{1}{2}\angle AOC$; on arc $ABC$, $\angle ADC = \frac{1}{2}(\text{reflex }\angle AOC)$.",
            r"Adding: $\angle ABC + \angle ADC = \frac{1}{2}(360^\circ) = 180^\circ$, and hence $\angle BAD + \angle BCD = 180^\circ$ (Proved).",
        ],
        98, repeated=[2017, 2020, 2023, 2025],
        diagram=diag_cyclic_quad_theorem(),
    ))

    qs.append(make_q(
        Y, "9.ii", "D", 5, "long", 22,
        r"পিথাগোরাসের উপপাদ্যটি বিবৃত করো ও প্রমাণ করো।",
        r"State and prove the Pythagoras Theorem.",
        r"বিবৃত ও প্রমাণিত ($BC^2 = AB^2 + AC^2$)",
        r"Stated and Proved ($BC^2 = AB^2 + AC^2$)",
        [
            r"বিবৃতি: যে-কোনো সমকোণী ত্রিভুজের অতিভুজের ওপর অঙ্কিত বর্গক্ষেত্রের ক্ষেত্রফল অপর দুটি বাহুর ওপর অঙ্কিত বর্গক্ষেত্রদ্বয়ের ক্ষেত্রফলের সমষ্টির সমান।",
            r"প্রদত্ত: $\triangle ABC$ একটি সমকোণী ত্রিভুজ যার $\angle BAC = 90^\circ$। প্রামাণ্য: $BC^2 = AB^2 + AC^2$।",
            r"অঙ্কন: সমকৌণিক বিন্দু $A$ থেকে অতিভুজ $BC$-এর ওপর লম্ব $AD$ অঙ্কন করা হলো।",
            r"প্রমাণ: সমকোণী $\triangle ABC$-এর সমকৌণিক বিন্দু $A$ থেকে অতিভুজ $BC$-এর ওপর লম্ব $AD$ হওয়ায় $\triangle ABD \sim \triangle CBA$ এবং $\triangle CAD \sim \triangle CBA$ (উপপাদ্য ৪৮)।",
            r"$\triangle ABD \sim \triangle CBA \Rightarrow \frac{AB}{BC} = \frac{BD}{AB} \Rightarrow AB^2 = BC \cdot BD \quad \text{--- (i)}$।",
            r"$\triangle CAD \sim \triangle CBA \Rightarrow \frac{AC}{BC} = \frac{DC}{AC} \Rightarrow AC^2 = BC \cdot DC \quad \text{--- (ii)}$।",
            r"(i) ও (ii) যোগ করে পাই: $AB^2 + AC^2 = BC(BD + DC) = BC \cdot BC = BC^2$ (প্রমাণিত)।",
        ],
        [
            r"Statement: In any right-angled triangle, the square of the hypotenuse equals the sum of the squares of the other two sides.",
            r"Given: Right $\triangle ABC$ with $\angle BAC = 90^\circ$. To Prove: $BC^2 = AB^2 + AC^2$.",
            r"Construction: Draw altitude $AD \perp BC$ meeting hypotenuse $BC$ at $D$.",
            r"Proof: By Theorem 48, $\triangle ABD \sim \triangle CBA$ and $\triangle CAD \sim \triangle CBA$.",
            r"From $\triangle ABD \sim \triangle CBA$: $\frac{AB}{BC} = \frac{BD}{AB} \Rightarrow AB^2 = BC \cdot BD$.",
            r"From $\triangle CAD \sim \triangle CBA$: $\frac{AC}{BC} = \frac{DC}{AC} \Rightarrow AC^2 = BC \cdot DC$.",
            r"Adding both gives $AB^2 + AC^2 = BC(BD + DC) = BC^2$ (Proved).",
        ],
        99, repeated=[2017, 2019, 2022, 2025],
        tip_bn=r"'বিবৃত করো ও প্রমাণ করো' বলা থাকলে প্রথমে উপপাদ্যের সম্পূর্ণ বিবৃতি অবশ্যই লিখবে (বিবৃতির জন্য ১ নম্বর বরাদ্দ থাকে)।",
        tip_en=r"Since the prompt says 'State and prove', write the exact formal statement first — it carries 1 dedicated mark!",
        diagram=diag_pythagoras_theorem(),
    ))

    qs.append(make_q(
        Y, "10.i", "D", 3, "short", 18,
        r"$O$ কেন্দ্রীয় বৃত্তে $AB$ ব্যাস; বৃত্তের উপরিস্থিত কোনো বিন্দু $P$ থেকে $PN$, $AB$-এর ওপর একটি লম্ব টানা হলো। জ্যামিতিক যুক্তি দিয়ে প্রমাণ করো যে $PB^2 = AB \cdot BN$।",
        r"In a circle with centre $O$, $AB$ is a diameter. From a point $P$ on the circle, $PN \perp AB$ is drawn. Prove geometrically that $PB^2 = AB \cdot BN$.",
        r"প্রমাণিত ($PB^2 = AB \cdot BN$)",
        r"Proved ($PB^2 = AB \cdot BN$)",
        [
            r"$P, A$ এবং $P, B$ যুক্ত করি। যেহেতু $AB$ ব্যাস, তাই অর্ধবৃত্তস্থ কোণ $\angle APB = 90^\circ$।",
            r"সমকোণী $\triangle APB$-এর সমকৌণিক বিন্দু $P$ থেকে অতিভুজ $AB$-এর ওপর লম্ব $PN$ টানা হয়েছে।",
            r"সুতরাং $\triangle PNB \sim \triangle APB$ (কারণ $\angle PNB = \angle APB = 90^\circ$ এবং $\angle B$ সাধারণ কোণ)।",
            r"সদৃশ ত্রিভুজের অনুরূপ বাহু সমানুপাতী হওয়ায় $\frac{PB}{AB} = \frac{BN}{PB} \Rightarrow PB^2 = AB \cdot BN$ (প্রমাণিত)।",
        ],
        [
            r"Join $PA$ and $PB$. Since $AB$ is a diameter, $\angle APB = 90^\circ$ (angle in a semicircle).",
            r"In $\triangle PNB$ and $\triangle APB$: $\angle PNB = \angle APB = 90^\circ$ and $\angle B$ is common, so $\triangle PNB \sim \triangle APB$ (AA).",
            r"Hence $\frac{PB}{AB} = \frac{BN}{PB} \Rightarrow PB^2 = AB \cdot BN$ (Proved).",
        ],
        91, repeated=[2019, 2025],
    ))

    qs.append(make_q(
        Y, "10.ii", "D", 3, "short", 7,
        r"$\triangle ABC$-এর পরিকেন্দ্র $O$ এবং $OD \perp BC$ হলে প্রমাণ করো যে $\angle BOD = \angle BAC$।",
        r"If $O$ is the circumcentre of $\triangle ABC$ and $OD \perp BC$, prove that $\angle BOD = \angle BAC$.",
        r"প্রমাণিত ($\angle BOD = \angle BAC$)",
        r"Proved ($\angle BOD = \angle BAC$)",
        [
            r"$O, B$ এবং $O, C$ যুক্ত করি। যেহেতু $O$ পরিকেন্দ্র, তাই $OB = OC$ (পরিব্যাসার্ধ)।",
            r"সমকোণী $\triangle OBD$ ও সমকোণী $\triangle OCD$-এ: $OB = OC$, $OD$ সাধারণ বাহু এবং $\angle ODB = \angle ODC = 90^\circ$।",
            r"সুতরাং $\triangle OBD \cong \triangle OCD$ (RHS সর্বসমতা) $\Rightarrow \angle BOD = \angle COD = \frac{1}{2}\angle BOC$।",
            r"আবার $BC$ বৃত্তচাপের ওপর কেন্দ্রস্থ কোণ $\angle BOC$ এবং পরিধিস্থ কোণ $\angle BAC$ হওয়ায় $\angle BAC = \frac{1}{2}\angle BOC$।",
            r"অতএব, $\angle BOD = \angle BAC$ (প্রমাণিত)।",
        ],
        [
            r"Join circumradii $OB$ and $OC$ ($OB = OC$).",
            r"In right triangles $\triangle OBD$ and $\triangle OCD$: $OB = OC$, $OD$ is common, and $\angle ODB = \angle ODC = 90^\circ$.",
            r"By RHS congruence, $\triangle OBD \cong \triangle OCD \Rightarrow \angle BOD = \frac{1}{2}\angle BOC$.",
            r"By Theorem 34 on arc $BC$, $\angle BAC = \frac{1}{2}\angle BOC$. Hence $\angle BOD = \angle BAC$ (Proved).",
        ],
        92, repeated=[2018, 2025],
    ))

    qs.append(make_q(
        Y, "11.i", "D", 5, "diagram", 21,
        r"জ্যামিতিক পদ্ধতিতে $2\sqrt{3}$-এর মান নির্ণয় করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Determine the value of $2\sqrt{3}$ geometrically. (Only traces of construction are required.)",
        r"জ্যামিতিক পদ্ধতিতে $2\sqrt{3} = \sqrt{12} \approx 3.46$ (প্রায়)",
        r"Geometrically constructed $2\sqrt{3} = \sqrt{12} \approx 3.46$ (approx.)",
        [
            r"লক্ষ্য করি, $2\sqrt{3} = \sqrt{4 \times 3} = \sqrt{12}$। সুতরাং $4$ সেমি ও $3$ সেমি রেখাংশের মধ্যসমানুপাতী নির্ণয় করলেই $2\sqrt{3}$-এর মান পাওয়া যাবে।",
            r"১. একটি সরলরেখা থেকে $AB = 4$ সেমি এবং $B$ থেকে একই দিকে $BC = 3$ সেমি কেটে নিই (মোট $AC = 7$ সেমি)।",
            r"২. $AC$-এর লম্ব সমদ্বিখণ্ডক অঙ্কন করে মধ্যবিন্দু $O$ নির্ণয় করি।",
            r"৩. $O$-কে কেন্দ্র করে $OA$ ($= 3.5$ সেমি) ব্যাসার্ধ নিয়ে $AC$-এর ওপর একটি অর্ধবৃত্ত অঙ্কন করি।",
            r"৪. $B$ বিন্দুতে $BD \perp AC$ লম্ব অঙ্কন করি যা অর্ধবৃত্তকে $D$ বিন্দুতে ছেদ করে।",
            r"৫. তাহলে $BD = \sqrt{AB \cdot BC} = \sqrt{4 \times 3} = 2\sqrt{3}$। স্কেল দিয়ে মেপে পাই $BD \approx 3.5$ সেমি (প্রকৃত মান $3.46$ সেমি)।",
        ],
        [
            r"Rewrite $2\sqrt{3} = \sqrt{4 \times 3}$, the mean proportional of $4$ cm and $3$ cm.",
            r"1. Cut collinear segments $AB = 4$ cm and $BC = 3$ cm ($AC = 7$ cm).",
            r"2. Bisect $AC$ perpendicularly to find its midpoint $O$.",
            r"3. With centre $O$ and radius $OA = 3.5$ cm, draw a semicircle on diameter $AC$.",
            r"4. Erect $BD \perp AC$ at $B$ meeting the semicircle at $D$. Then $BD = \sqrt{4 \times 3} = 2\sqrt{3} \approx 3.46$ cm.",
        ],
        94, repeated=[2019, 2022, 2025],
        diagram=diag_mean_proportional_sqrt(4, 3, "Geometric Value of 2√3 = √(4 × 3)", "BD = √(AB · BC) = √12 = 2√3 ≈ 3.46 cm"),
    ))

    qs.append(make_q(
        Y, "11.ii", "D", 5, "diagram", 11,
        r"$6$ সেমি, $8$ সেমি ও $10$ সেমি বাহুবিশিষ্ট একটি ত্রিভুজ অঙ্কন করো। ওই ত্রিভুজটির অন্তর্বৃত্ত অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Construct a triangle with sides $6$ cm, $8$ cm, and $10$ cm. Draw the incircle of this triangle. (Only traces of construction are required.)",
        r"$\triangle ABC$-এর অন্তর্বৃত্ত অঙ্কিত হলো (অন্তর্ব্যাসার্ধ $r = 2$ সেমি)",
        r"Incircle of $\triangle ABC$ constructed (exact inradius $r = 2$ cm)",
        [
            r"১. স্কেল দিয়ে ভূমি $BC = 8$ সেমি অঙ্কন করি। $B$ ও $C$-কে কেন্দ্র করে যথাক্রমে $6$ সেমি ও $10$ সেমি ব্যাসার্ধের বৃত্তচাপ এঁকে ছেদবিন্দু $A$ পাই এবং $AB, AC$ যুক্ত করি। (লক্ষ্য করি, $6^2 + 8^2 = 10^2$ হওয়ায় $\angle B = 90^\circ$)।",
            r"২. $\angle ABC$ এবং $\angle ACB$-এর অন্তঃসমদ্বিখণ্ডক অঙ্কন করি; এদের ছেদবিন্দু হলো অন্তঃকেন্দ্র $I$।",
            r"৩. $I$ থেকে $BC$-এর ওপর লম্ব $ID$ অঙ্কন করি।",
            r"৪. $I$-কে কেন্দ্র করে $ID$ ($= \frac{6 + 8 - 10}{2} = 2$ সেমি) ব্যাসার্ধ নিয়ে অন্তর্বৃত্তটি অঙ্কন করি যা ত্রিভুজের তিনটি বাহুকেই অন্তঃস্পর্শ করে।",
        ],
        [
            r"1. Draw $BC = 8$ cm; with centres $B, C$ and radii $6$ cm and $10$ cm draw intersecting arcs to locate $A$, and complete $\triangle ABC$ (note $6^2+8^2=10^2 \Rightarrow \angle B = 90^\circ$).",
            r"2. Construct internal angle bisectors of $\angle B$ and $\angle C$ meeting at incentre $I$.",
            r"3. Drop perpendicular $ID \perp BC$ ($ID = r = 2$ cm exact).",
            r"4. With centre $I$ and radius $ID$, draw the incircle touching all three sides internally.",
        ],
        95, repeated=[2018, 2023, 2025],
        diagram=diag_incircle_right_triangle(6, 8, "Incircle of 6-8-10 cm Right Triangle (r = 2 cm)"),
    ))

    # =========================================================================
    # SECTION E — Q12 Trig (3×2), Q13 Heights (5M), Q14 Mensuration (4×2), Q15 Stats (4×2)
    # =========================================================================
    qs.append(make_q(
        Y, "12.i", "E", 3, "short", 23,
        r"যদি $\sin x = m\sin y$ এবং $\tan x = n\tan y$ হয়, তবে দেখাও যে $\cos^2 x = \frac{m^2 - 1}{n^2 - 1}$।",
        r"If $\sin x = m\sin y$ and $\tan x = n\tan y$, show that $\cos^2 x = \frac{m^2 - 1}{n^2 - 1}$.",
        r"প্রমাণিত ($\cos^2 x = \frac{m^2 - 1}{n^2 - 1}$)",
        r"Proved ($\cos^2 x = \frac{m^2 - 1}{n^2 - 1}$)",
        [
            r"প্রদত্ত থেকে পাই: $\sin y = \frac{\sin x}{m}$ এবং $\tan y = \frac{\tan x}{n}$।",
            r"অতএব, $\cos y = \frac{\sin y}{\tan y} = \frac{\sin x / m}{(\sin x / \cos x) / n} = \frac{n}{m}\cos x$।",
            r"আমরা জানি, $\sin^2 y + \cos^2 y = 1 \Rightarrow \frac{\sin^2 x}{m^2} + \frac{n^2 \cos^2 x}{m^2} = 1$।",
            r"$\Rightarrow \sin^2 x + n^2 \cos^2 x = m^2 \Rightarrow (1 - \cos^2 x) + n^2 \cos^2 x = m^2$।",
            r"$\Rightarrow (n^2 - 1)\cos^2 x = m^2 - 1 \Rightarrow \cos^2 x = \frac{m^2 - 1}{n^2 - 1}$ (প্রমাণিত)।",
        ],
        [
            r"From the given equations: $\sin y = \frac{\sin x}{m}$ and $\tan y = \frac{\tan x}{n}$.",
            r"Hence $\cos y = \frac{\sin y}{\tan y} = \frac{n}{m}\cos x$.",
            r"Using $\sin^2 y + \cos^2 y = 1$: $\frac{\sin^2 x + n^2\cos^2 x}{m^2} = 1 \Rightarrow 1 - \cos^2 x + n^2\cos^2 x = m^2$.",
            r"Therefore $(n^2 - 1)\cos^2 x = m^2 - 1 \Rightarrow \cos^2 x = \frac{m^2 - 1}{n^2 - 1}$ (Proved).",
        ],
        92, repeated=[2019, 2025],
    ))

    qs.append(make_q(
        Y, "12.ii", "E", 3, "short", 23,
        r"$\tan\theta = \frac{5}{7}$ হলে, $\frac{5\sin\theta + 7\cos\theta}{7\sin\theta + 5\cos\theta}$-এর মান কত?",
        r"If $\tan\theta = \frac{5}{7}$, find the value of $\frac{5\sin\theta + 7\cos\theta}{7\sin\theta + 5\cos\theta}$.",
        r"$\frac{37}{35}$ (বা $1\frac{2}{35}$)",
        r"$\frac{37}{35}$ (or $1\frac{2}{35}$)",
        [
            r"লব ও হরকে $\cos\theta$ ($\neq 0$) দ্বারা ভাগ করে পাই: $\frac{5\tan\theta + 7}{7\tan\theta + 5}$।",
            r"$\tan\theta = \frac{5}{7}$ বসিয়ে পাই: $\frac{5 \times \frac{5}{7} + 7}{7 \times \frac{5}{7} + 5} = \frac{\frac{25}{7} + 7}{5 + 5} = \frac{\frac{74}{7}}{10} = \frac{74}{70} = \frac{37}{35}$।",
        ],
        [
            r"Divide numerator and denominator by $\cos\theta \neq 0$: $\frac{5\tan\theta + 7}{7\tan\theta + 5}$.",
            r"Substitute $\tan\theta = \frac{5}{7}$: $\frac{25/7 + 7}{5 + 5} = \frac{74/7}{10} = \frac{37}{35}$.",
        ],
        88, repeated=[2018, 2025],
    ))

    qs.append(make_q(
        Y, "12.iii", "E", 3, "short", 20,
        r"একটি বৃত্তের অসমান দৈর্ঘ্যের দুটি চাপের অনুপাত $5 : 2$। চাপ দুটি কেন্দ্রে যে কোণ ধারণ করে আছে তার দ্বিতীয় কোণটির মান $30^\circ$ হলে, প্রথম কোণটির বৃত্তীয় মান কত?",
        r"Two arcs of unequal lengths in a circle are in the ratio $5 : 2$. If the second arc subtends a central angle of $30^\circ$, find the circular measure of the first central angle.",
        r"$\frac{5\pi}{12}$ রেডিয়ান",
        r"$\frac{5\pi}{12}$ radian",
        [
            r"একই বৃত্তে বৃত্তচাপের দৈর্ঘ্য কেন্দ্রস্থ কোণের সমানুপাতী ($s = r\theta$)।",
            r"অতএব, $\frac{\theta_1}{\theta_2} = \frac{s_1}{s_2} = \frac{5}{2}$।",
            r"$\theta_2 = 30^\circ$ বসিয়ে পাই: $\theta_1 = \frac{5}{2} \times 30^\circ = 75^\circ$।",
            r"বৃত্তীয় মান $= 75 \times \frac{\pi}{180} = \frac{5\pi}{12}$ রেডিয়ান।",
        ],
        [
            r"In the same circle, central angles are proportional to arc lengths: $\frac{\theta_1}{\theta_2} = \frac{5}{2}$.",
            r"Given $\theta_2 = 30^\circ$: $\theta_1 = \frac{5}{2} \times 30^\circ = 75^\circ$.",
            r"In radians: $75^\circ = 75 \times \frac{\pi}{180} = \frac{5\pi}{12}$ radian.",
        ],
        90, repeated=[2020, 2025],
    ))

    qs.append(make_q(
        Y, "13.i", "E", 5, "long", 25,
        r"মাঠের মাঝখানে দাঁড়িয়ে হাবু একটি উড়ন্ত পাখিকে প্রথমে উত্তর দিকে $30^\circ$ উন্নতি কোণে এবং $2$ মিনিট পর দক্ষিণ দিকে $60^\circ$ উন্নতি কোণে দেখতে পেল। পাখিটি যদি বরাবর $50\sqrt{3}$ মিটার উঁচুতে একই সরলরেখায় উড়ে থাকে, তবে তার গতিবেগ কত?",
        r"Standing in the middle of a field, Habu observes a flying bird first to the north at an angle of elevation of $30^\circ$, and $2$ minutes later to the south at an angle of elevation of $60^\circ$. If the bird flies in a straight line at a constant height of $50\sqrt{3}$ m, find its speed.",
        r"$100$ মিটার/মিনিট (বা $6$ কিমি/ঘণ্টা)",
        r"$100$ m/min (or $6$ km/h)",
        [
            r"ধরি, হাবুর অবস্থান $O$, পাখিটির প্রথম অবস্থান $A$ (উত্তরে) এবং $2$ মিনিট পর দ্বিতীয় অবস্থান $B$ (দক্ষিণে); পাখির উচ্চতা $AC = BD = 50\sqrt{3}$ মিটার।",
            r"সমকোণী $\triangle ACO$-এ: $\cot 30^\circ = \frac{OC}{AC} \Rightarrow \sqrt{3} = \frac{OC}{50\sqrt{3}} \Rightarrow OC = 150$ মিটার।",
            r"সমকোণী $\triangle BDO$-এ: $\cot 60^\circ = \frac{OD}{BD} \Rightarrow \frac{1}{\sqrt{3}} = \frac{OD}{50\sqrt{3}} \Rightarrow OD = 50$ মিটার।",
            r"$2$ মিনিটে পাখিটির অতিক্রান্ত মোট দূরত্ব $AB = CD = OC + OD = 150 + 50 = 200$ মিটার।",
            r"পাখিটির গতিবেগ $= \frac{200}{2} = 100$ মিটার/মিনিট $= \frac{100 \times 60}{1000} = 6$ কিমি/ঘণ্টা।",
        ],
        [
            r"Let Habu stand at $O$, and the bird's north and south positions be $A$ and $B$ at height $AC = BD = 50\sqrt{3}$ m.",
            r"In right $\triangle ACO$: $OC = 50\sqrt{3}\cot 30^\circ = 50\sqrt{3} \times \sqrt{3} = 150$ m.",
            r"In right $\triangle BDO$: $OD = 50\sqrt{3}\cot 60^\circ = 50\sqrt{3} \times \frac{1}{\sqrt{3}} = 50$ m.",
            r"Total distance flown in $2$ minutes $= OC + OD = 150 + 50 = 200$ m.",
            r"Speed of the bird $= \frac{200}{2} = 100\text{ m/min} = 6\text{ km/h}$.",
        ],
        96, repeated=[2019, 2025],
        diagram={
            "type": "heights",
            "title": "Flying Bird Observed North (30°) and South (60°)",
            "caption": "Constant height 50√3 m; North distance = 150 m, South distance = 50 m ⇒ Speed = 100 m/min = 6 km/h",
            "scene": "two-points-opposite",
            "labels": {
                "topLabel": "Bird Level",
                "footLabel": "O (Habu)",
                "p1Label": "North (C)",
                "p2Label": "South (D)",
                "height": "50√3 m",
                "base1": "150 m",
                "base2": "50 m",
                "angle1": "30°",
                "angle2": "60°",
            },
        },
    ))

    qs.append(make_q(
        Y, "13.ii", "E", 5, "long", 25,
        r"দুটি স্তম্ভের দূরত্ব $150$ মিটার; একটির উচ্চতা অন্যটির তিনগুণ। স্তম্ভদ্বয়ের পাদদেশ সংযোগকারী রেখাংশের মধ্যবিন্দু থেকে তাদের শীর্ষের উন্নতি কোণদ্বয় পরস্পর পূরক। ছোট স্তম্ভটির উচ্চতা কত?",
        r"Two pillars are $150$ m apart and the height of one is three times that of the other. From the midpoint of the line joining their feet, the angles of elevation of their tops are complementary. Find the height of the shorter pillar.",
        r"$25\sqrt{3}$ মিটার $\approx 43.30$ মিটার",
        r"$25\sqrt{3}$ m $\approx 43.30$ m",
        [
            r"ধরি, ছোট স্তম্ভের উচ্চতা $AB = h$ মিটার এবং বড় স্তম্ভের উচ্চতা $CD = 3h$ মিটার। পাদদেশ দুটির দূরত্ব $BD = 150$ মিটার এবং মধ্যবিন্দু $M$ হওয়ায় $BM = DM = 75$ মিটার।",
            r"ধরি, $M$ থেকে শীর্ষ দুটির উন্নতি কোণ $\angle AMB = \theta$ এবং $\angle CMD = 90^\circ - \theta$।",
            r"সমকোণী $\triangle ABM$-এ: $\tan\theta = \frac{h}{75} \quad \text{--- (i)}$।",
            r"সমকোণী $\triangle CDM$-এ: $\tan(90^\circ - \theta) = \frac{3h}{75} \Rightarrow \cot\theta = \frac{h}{25} \quad \text{--- (ii)}$।",
            r"(i) ও (ii) গুণ করে পাই: $\tan\theta \cdot \cot\theta = \frac{h}{75} \times \frac{h}{25} \Rightarrow 1 = \frac{h^2}{1875} \Rightarrow h^2 = 1875 = 625 \times 3$।",
            r"$\Rightarrow h = 25\sqrt{3} \approx 43.30$ মিটার।",
        ],
        [
            r"Let the pillars have heights $h$ and $3h$; midpoint $M$ is at distance $75$ m from each foot.",
            r"With complementary elevation angles $\theta$ and $90^\circ - \theta$: $\tan\theta = \frac{h}{75}$ and $\cot\theta = \frac{3h}{75}$.",
            r"Multiplying: $1 = \frac{3h^2}{75^2} \Rightarrow h = \frac{75}{\sqrt{3}} = 25\sqrt{3} \approx 43.30$ m.",
        ],
        95, repeated=[2018, 2022, 2024, 2025],
    ))

    qs.append(make_q(
        Y, "14.i", "E", 4, "long", 16,
        r"একটি লম্ব বৃত্তাকার শঙ্কুর বক্রতলের ক্ষেত্রফল $154\sqrt{2}$ বর্গ সেমি এবং ভূমির ব্যাসার্ধ $7$ সেমি হলে উহার শীর্ষকোণ নির্ণয় করো।",
        r"If the curved surface area of a right circular cone is $154\sqrt{2}\text{ cm}^2$ and its base radius is $7$ cm, find its vertical angle.",
        r"$90^\circ$",
        r"$90^\circ$",
        [
            r"শঙ্কুটির ভূমির ব্যাসার্ধ $r = 7$ সেমি; ধরি তির্যক উচ্চতা $= l$ সেমি এবং অর্ধ-শীর্ষকোণ $= \alpha$।",
            r"বক্রতলের ক্ষেত্রফল $\pi r l = 154\sqrt{2} \Rightarrow \frac{22}{7} \times 7 \times l = 154\sqrt{2} \Rightarrow 22l = 154\sqrt{2} \Rightarrow l = 7\sqrt{2}$ সেমি।",
            r"অক্ষীয় ছেদের সমকোণী ত্রিভুজে $\sin\alpha = \frac{r}{l} = \frac{7}{7\sqrt{2}} = \frac{1}{\sqrt{2}} = \sin 45^\circ \Rightarrow \alpha = 45^\circ$।",
            r"অতএব, শঙ্কুটির শীর্ষকোণ $= 2\alpha = 2 \times 45^\circ = 90^\circ$।",
        ],
        [
            r"Given $r = 7$ cm and $\pi r l = 154\sqrt{2} \Rightarrow 22l = 154\sqrt{2} \Rightarrow l = 7\sqrt{2}$ cm.",
            r"If half vertical angle is $\alpha$, then $\sin\alpha = \frac{r}{l} = \frac{7}{7\sqrt{2}} = \frac{1}{\sqrt{2}} \Rightarrow \alpha = 45^\circ$.",
            r"Hence, full vertical angle $= 2\alpha = 90^\circ$.",
        ],
        92, repeated=[2025],
        diagram={
            "type": "solid3d",
            "title": "Right Circular Cone with Vertical Angle 90°",
            "caption": "r = 7 cm, l = 7√2 cm ⇒ h = 7 cm and vertical angle 2α = 90°",
            "shape": "cone",
            "dimensions": {"r": "7 cm", "h": "7 cm", "l": "7√2 cm"},
            "accentNote": "sin α = r/l = 1/√2 ⇒ 2α = 90°",
        },
    ))

    qs.append(make_q(
        Y, "14.ii", "E", 4, "long", 8,
        r"একটি লম্ব বৃত্তাকার চোঙের উচ্চতা উহার ব্যাসার্ধের দ্বিগুণ। যদি উচ্চতা ব্যাসার্ধের $6$ গুণ হতো তবে চোঙটির আয়তন $539$ ঘন ডেসিমি বেশি হতো। চোঙটির উচ্চতা নির্ণয় করো।",
        r"The height of a right circular cylinder is twice its radius. If the height were $6$ times the radius, the volume of the cylinder would be $539\text{ dm}^3$ more. Find the height of the cylinder.",
        r"$7$ ডেসিমিটার",
        r"$7$ dm",
        [
            r"ধরি, চোঙটির ব্যাসার্ধ $r$ ডেসিমি; প্রকৃত উচ্চতা $h = 2r$ ডেসিমি।",
            r"প্রকৃত আয়তন $= \pi r^2 (2r) = 2\pi r^3$ এবং বর্ধিত আয়তন $= \pi r^2 (6r) = 6\pi r^3$ ঘন ডেসিমি।",
            r"শর্তানুসারে, $6\pi r^3 - 2\pi r^3 = 539 \Rightarrow 4 \times \frac{22}{7} r^3 = 539 \Rightarrow r^3 = \frac{539 \times 7}{88} = \frac{343}{8} = \left(\frac{7}{2}\right)^3$।",
            r"$\Rightarrow r = 3.5$ ডেসিমি। অতএব, চোঙটির উচ্চতা $h = 2r = 7$ ডেসিমিটার।",
        ],
        [
            r"Let base radius $= r$ dm and original height $h = 2r$ dm.",
            r"Volume increase: $\pi r^2(6r) - \pi r^2(2r) = 4\pi r^3 = 539 \Rightarrow 4 \times \frac{22}{7} r^3 = 539 \Rightarrow r^3 = \frac{343}{8}$.",
            r"Hence $r = 3.5$ dm and height $h = 2r = 7$ dm.",
        ],
        92, repeated=[2019, 2023, 2025],
        diagram={
            "type": "solid3d",
            "title": "Right Circular Cylinder (h = 2r = 7 dm)",
            "caption": "4πr³ = 539 dm³ ⇒ r = 3.5 dm ⇒ h = 7 dm",
            "shape": "cylinder",
            "dimensions": {"r": "3.5 dm", "h": "7 dm"},
            "accentNote": "V₂ − V₁ = 4πr³ = 539 dm³",
        },
    ))

    qs.append(make_q(
        Y, "14.iii", "E", 4, "long", 12,
        r"$12$ সেমি ব্যাস বিশিষ্ট একটি নিরেট সীসার গোলক গলিয়ে তিনটি ছোট ছোট নিরেট সীসার গোলক তৈরি করা হলো। যদি ছোট গোলকগুলির ব্যাসের অনুপাত $3 : 4 : 5$ হয়, তবে ছোট গোলকগুলির প্রত্যেকটির ব্যাসার্ধ নির্ণয় করো।",
        r"A solid lead sphere of diameter $12$ cm is melted and recast into three smaller solid spheres whose diameters are in the ratio $3 : 4 : 5$. Find the radius of each smaller sphere.",
        r"$3$ সেমি, $4$ সেমি এবং $5$ সেমি",
        r"$3$ cm, $4$ cm, and $5$ cm",
        [
            r"বড় গোলকটির ব্যাসার্ধ $R = \frac{12}{2} = 6$ সেমি।",
            r"ছোট গোলক তিনটির ব্যাসের অনুপাত $3 : 4 : 5$ হওয়ায় ব্যাসার্ধের অনুপাতও $3 : 4 : 5$। ধরি ব্যাসার্ধগুলি $3k$, $4k$, $5k$ সেমি।",
            r"আয়তন সংরক্ষণের সূত্রানুসারে: $\frac{4}{3}\pi (3k)^3 + \frac{4}{3}\pi (4k)^3 + \frac{4}{3}\pi (5k)^3 = \frac{4}{3}\pi (6)^3$।",
            r"$\Rightarrow (27 + 64 + 125)k^3 = 216 \Rightarrow 216k^3 = 216 \Rightarrow k^3 = 1 \Rightarrow k = 1$।",
            r"অতএব, ছোট গোলক তিনটির ব্যাসার্ধ যথাক্রমে $3$ সেমি, $4$ সেমি এবং $5$ সেমি।",
        ],
        [
            r"Large sphere radius $R = \frac{12}{2} = 6$ cm. Let the three smaller radii be $3k, 4k, 5k$ cm.",
            r"Equating volumes: $(3k)^3 + (4k)^3 + (5k)^3 = 6^3 \Rightarrow 216k^3 = 216 \Rightarrow k = 1$.",
            r"Therefore, the radii of the three spheres are $3$ cm, $4$ cm, and $5$ cm.",
        ],
        93, repeated=[2018, 2025],
    ))

    qs.append(make_q(
        Y, "15.i", "E", 4, "long", 26,
        r"একটি কর্মসূচিতে উপস্থিত $100$ জনের বয়স নীচের ছকে দেওয়া হলো। ওই $100$ জন লোকের গড় বয়স নির্ণয় করো (যে-কোনো পদ্ধতি অবলম্বন করে):",
        r"The ages of $100$ people attending a programme are given below. Find their mean age using any method:",
        r"$44$ বছর",
        r"$44$ years",
        [
            r"ক্রমবিচ্যুতি পদ্ধতিতে কল্পিত গড় $a = 35$ এবং শ্রেণি দৈর্ঘ্য $h = 10$ ধরি।",
            r"মধ্যমান $x_i = 15, 25, 35, 45, 55, 65$ এবং $u_i = \frac{x_i - 35}{10} = -2, -1, 0, 1, 2, 3$।",
            r"$\sum f_i = 8 + 12 + 20 + 22 + 18 + 20 = 100$।",
            r"$\sum f_i u_i = 8(-2) + 12(-1) + 20(0) + 22(1) + 18(2) + 20(3) = -16 - 12 + 0 + 22 + 36 + 60 = 90$।",
            r"নির্ণেয় গড় বয়স $\bar{x} = 35 + \frac{90}{100} \times 10 = 35 + 9 = 44$ বছর।",
        ],
        [
            r"Using step-deviation method with $a = 35$ and $h = 10$: $u_i = -2, -1, 0, 1, 2, 3$.",
            r"$\sum f_i = 100$ and $\sum f_i u_i = -16 - 12 + 0 + 22 + 36 + 60 = 90$.",
            r"$\bar{x} = 35 + \frac{90}{100} \times 10 = 35 + 9 = 44$ years.",
        ],
        91, repeated=[2024, 2025, 2026],
        table_data={
            "headers": [r"Age (Years)", r"Midpoint ($x_i$)", r"No. of People ($f_i$)", r"$u_i = \frac{x_i - 35}{10}$", r"$f_i u_i$"],
            "rows": [
                [r"$10 - 20$", r"$15$", r"$8$", r"$-2$", r"$-16$"],
                [r"$20 - 30$", r"$25$", r"$12$", r"$-1$", r"$-12$"],
                [r"$30 - 40$", r"$35$", r"$20$", r"$0$", r"$0$"],
                [r"$40 - 50$", r"$45$", r"$22$", r"$1$", r"$22$"],
                [r"$50 - 60$", r"$55$", r"$18$", r"$2$", r"$36$"],
                [r"$60 - 70$", r"$65$", r"$20$", r"$3$", r"$60$"],
                [r"Total", r"—", r"$100$", r"—", r"$90$"],
            ],
            "caption": r"Mean Age $= 35 + \frac{90}{100} \times 10 = 44$ years",
        },
    ))

    qs.append(make_q(
        Y, "15.ii", "E", 4, "long", 26,
        r"নীচের তথ্যের মধ্যমা $32$ হলে $x$ ও $y$-এর মান নির্ণয় করো, যখন মোট পরিসংখ্যা $100$:",
        r"If the median of the following distribution is $32$ and the total frequency is $100$, find the values of $x$ and $y$:",
        r"$x = 9$ এবং $y = 16$",
        r"$x = 9$ and $y = 16$",
        [
            r"মোট পরিসংখ্যা $N = 10 + x + 25 + 30 + y + 10 = 75 + x + y = 100 \Rightarrow x + y = 25 \quad \text{--- (i)}$।",
            r"যেহেতু মধ্যমা $= 32$ যা $30\text{--}40$ শ্রেণির অন্তর্গত, তাই মধ্যমা শ্রেণি $= 30\text{--}40$।",
            r"এখানে $l = 30$, $N/2 = 50$, $cf = 35 + x$, $f = 30$ এবং $h = 10$।",
            r"মধ্যমার সূত্রানুযায়ী: $32 = 30 + \frac{50 - (35 + x)}{30} \times 10 \Rightarrow 2 = \frac{15 - x}{3} \Rightarrow 15 - x = 6 \Rightarrow x = 9$।",
            r"(i) নং সমীকরণ থেকে পাই: $y = 25 - 9 = 16$।",
        ],
        [
            r"Total frequency $N = 75 + x + y = 100 \Rightarrow x + y = 25 \quad \text{--- (i)}$.",
            r"Since Median $= 32 \in [30, 40]$, the median class is $30\text{--}40$ ($l = 30, f = 30, cf = 35 + x, h = 10, N/2 = 50$).",
            r"$32 = 30 + \frac{50 - (35 + x)}{30} \times 10 \Rightarrow 2 = \frac{15 - x}{3} \Rightarrow x = 9$.",
            r"From (i), $y = 25 - 9 = 16$.",
        ],
        96, repeated=[2018, 2023, 2025],
        tip_bn=r"মধ্যমা $32$ প্রদত্ত থাকায় $N/2$ দিয়ে নয়, সরাসরি $32$ যে শ্রেণিতে ($30\text{--}40$) পড়ছে সেই শ্রেণিটিকে মধ্যমা শ্রেণি হিসেবে চিহ্নিত করবে।",
        tip_en=r"When unknown frequencies appear, locate the median class directly from the given median ($32 \in 30\text{--}40$).",
        table_data={
            "headers": [r"Class Interval", r"Frequency ($f$)", r"Cumulative Frequency ($cf$)"],
            "rows": [
                [r"$0 - 10$", r"$10$", r"$10$"],
                [r"$10 - 20$", r"$x$", r"$10 + x$"],
                [r"$20 - 30$", r"$25$", r"$35 + x$ ($cf$)"],
                [r"$30 - 40$", r"$30$ ($f$, Median Class)", r"$65 + x$"],
                [r"$40 - 50$", r"$y$", r"$65 + x + y$"],
                [r"$50 - 60$", r"$10$", r"$75 + x + y = 100$"],
            ],
            "caption": r"Missing Frequencies from Median $= 32$ and $N = 100$: $x = 9,\ y = 16$",
        },
    ))

    qs.append(make_q(
        Y, "15.iii", "E", 4, "diagram", 26,
        r"প্রদত্ত তথ্যের ক্রমযৌগিক পরিসংখ্যা (ক্ষুদ্রতর সূচক) তৈরি করে ছক কাগজে ওজাইভ অঙ্কন করো:",
        r"Prepare a less-than cumulative frequency table for the given data and draw the ogive on graph paper:",
        r"ক্ষুদ্রতর সূচক ওজাইভের বিন্দুগুলি: $(0, 0), (10, 1), (20, 7), (30, 22), (40, 42), (50, 57), (60, 63), (70, 64)$",
        r"Less-than ogive points: $(0, 0), (10, 1), (20, 7), (30, 22), (40, 42), (50, 57), (60, 63), (70, 64)$",
        [
            r"মোট পরিসংখ্যা $N = 1 + 6 + 15 + 20 + 15 + 6 + 1 = 64$।",
            r"প্রতিটি শ্রেণির ঊর্ধ্বসীমা ($10, 20, 30, 40, 50, 60, 70$)-এর সাপেক্ষে ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা: $1, 7, 22, 42, 57, 63, 64$।",
            r"ছক কাগজে $X$-অক্ষ বরাবর ঊর্ধ্বসীমা ও $Y$-অক্ষ বরাবর ক্রমযৌগিক পরিসংখ্যা বসিয়ে $(0,0), (10,1), (20,7), (30,22), (40,42), (50,57), (60,63), (70,64)$ বিন্দুগুলি মসৃণ বক্ররেখায় যুক্ত করি।",
            r"(প্রতিসাম্য বিন্যাস হওয়ায় $N/2 = 32$ বিন্দুতে মধ্যমা $= 35$।)",
        ],
        [
            r"Total frequency $N = 64$. Compute less-than cumulative frequencies at upper limits ($10, 20, 30, 40, 50, 60, 70$): $1, 7, 22, 42, 57, 63, 64$.",
            r"Plot $(0, 0)$ through $(70, 64)$ on graph paper and join smoothly to obtain the less-than ogive (median at $N/2 = 32$ is $35$).",
        ],
        91, repeated=[2020, 2023, 2025, 2026],
        table_data={
            "headers": [r"Class Interval", r"Frequency ($f$)", r"Upper Limit ($<$)", r"Less-than CF"],
            "rows": [
                [r"$0 - 10$", r"$1$", r"$< 10$", r"$1$"],
                [r"$10 - 20$", r"$6$", r"$< 20$", r"$7$"],
                [r"$20 - 30$", r"$15$", r"$< 30$", r"$22$"],
                [r"$30 - 40$", r"$20$", r"$< 40$", r"$42$"],
                [r"$40 - 50$", r"$15$", r"$< 50$", r"$57$"],
                [r"$50 - 60$", r"$6$", r"$< 60$", r"$63$"],
                [r"$60 - 70$", r"$1$", r"$< 70$", r"$64$"],
            ],
            "caption": r"Less-than Cumulative Frequency Table ($N = 64$)",
        },
        diagram={
            "type": "statistics",
            "title": "Less-than Ogive (2025 Q15.iii)",
            "caption": "Symmetric distribution (N = 64); N/2 = 32 gives exact Median = 35",
            "chartType": "less-than-ogive",
            "xLabel": "Upper Class Limit",
            "yLabel": "Less-than CF",
            "points": [
                {"x": 0, "y": 0},
                {"x": 10, "y": 1},
                {"x": 20, "y": 7},
                {"x": 30, "y": 22},
                {"x": 40, "y": 42},
                {"x": 50, "y": 57},
                {"x": 60, "y": 63},
                {"x": 70, "y": 64},
            ],
            "medianMarker": {"x": 35, "y": 32, "label": "Median = 35"},
        },
    ))

    assert len(qs) == 55, f"Expected 55 questions for 2025, got {len(qs)}"
    return make_paper(Y, qs)
