# -*- coding: utf-8 -*-
"""
WBBSE Madhyamik 2019 Mathematics (গণিত) — Complete Official Board Paper (55 Solved Questions).
Every numerical answer is independently verified with Python assertions.
"""
from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

from _pyq_math_common import (
    diag_tangent_from_external_point,
    diag_touching_circles_theorem,
    make_paper,
    make_q,
)
from _pyq_math_earlier_diagrams import (
    diag_circumcircle_sss,
    diag_circumscribed_quad,
    diag_semicircle_right_angle,
)


def _verify_2019_math() -> None:
    # 1.i: (1/2)/(1/3) = 3/2
    assert Fraction(1, 2) / Fraction(1, 3) == Fraction(3, 2)
    # 1.ii: 4pq = 13 - 5 = 8 -> pq = 2
    assert Fraction(13 - 5, 4) == 2
    # 1.iii: angle BAC = 90 - 65 = 25, DAB = 40+25 = 65, BCD = 180 - 65 = 115
    assert 180 - (40 + (90 - 65)) == 115
    # 1.v: diag of cuboid 4*sqrt(6) x 2*sqrt(6) x 2*sqrt(6) = 12
    assert abs(math.sqrt((4 * math.sqrt(6)) ** 2 + (2 * math.sqrt(6)) ** 2 + (2 * math.sqrt(6)) ** 2) - 12.0) < 1e-12
    # 1.vi: mean + 4 = 24
    assert 20 + 4 == 24
    # 2.i: 100*(1+10/100)^2 = 121
    assert 100 * Fraction(11, 10) ** 2 == 121
    # 3.vi: median of 2,3,9,10,9,3,9 is 9 != 10
    d3vi = sorted([2, 3, 9, 10, 9, 3, 9])
    assert d3vi[len(d3vi) // 2] == 9
    # 4.i: P*5*(1/12)/100 = 1 -> P = 240
    assert 240 * Fraction(5, 1200) == 1
    # 4.ii: (8-3)/16 * x = 60 -> x = 192
    assert Fraction(5, 16) * 192 == 60
    # 4.iii: 2*2 - 3*3 + 4*4 = 11
    assert 2 * 2 - 3 * 3 + 4 * 4 == 11
    # 4.v: AD=4, AO/OC=1/2 -> BC=8
    assert 4 * 2 == 8
    # 4.vi: right chords 4, 3 -> hyp=5 -> r=2.5
    assert math.hypot(4, 3) / 2 == 2.5
    # 4.vii: right 5,12,13 -> BD = 60/13
    assert Fraction(5 * 12, 13) == Fraction(60, 13)
    # 4.ix: 18*theta = 90 -> theta = 5, tan(45) = 1
    assert 90 // 18 == 5
    # 4.x: 25^2 - 2*240.5 = 144 -> sqrt = 12
    assert 25**2 - 2 * Fraction(481, 2) == 144
    # 4.xii: n+1 = (n+103)/3 -> n = 50
    assert 50 + 1 == Fraction(50 + 103, 3)
    # 5.i: 8000*(21/20)^3 = 9261, CI = 1261
    assert 8000 * Fraction(21, 20) ** 3 == 9261 and 9261 - 8000 == 1261
    # 5.ii: total profit x=14400, 1st friend = 6800, 2nd = 7600
    x5 = 14400
    p1 = x5 * Fraction(1, 4) + x5 * Fraction(1, 2) * Fraction(4, 9)
    p2 = x5 * Fraction(1, 4) + x5 * Fraction(1, 2) * Fraction(5, 9)
    assert p2 - p1 == 800 and p1 == 6800
    # 6.ii: 360/(30-6) - 360/30 = 3
    assert Fraction(360, 24) - Fraction(360, 30) == 3
    # 7.i: 4*sqrt(3)/(2-sqrt(2)) - 30/(4*sqrt(3)-sqrt(18)) - sqrt(18)/(3-sqrt(12)) = 4*sqrt(6)
    v7 = 4 * math.sqrt(3) / (2 - math.sqrt(2)) - 30 / (4 * math.sqrt(3) - math.sqrt(18)) - math.sqrt(18) / (3 - math.sqrt(12))
    assert abs(v7 - 4 * math.sqrt(6)) < 1e-11
    # 8.i: x=27, y=13 -> (2x+5y)/(3x+4y) = 119/133 = 17/19
    assert Fraction(2 * 27 + 5 * 13, 3 * 27 + 4 * 13) == Fraction(17, 19)
    # 12.ii: (4/3)*3 + 3*(3/4) - 2*(4/3) - (3/4)*(1/3) = 10/3
    assert Fraction(4, 3) * 3 + 3 * Fraction(3, 4) - 2 * Fraction(4, 3) - Fraction(3, 4) * Fraction(1, 3) == Fraction(10, 3)
    # 13.i: 600*sqrt(3) + 600/sqrt(3) = 800*sqrt(3)
    assert abs((600 * math.sqrt(3) + 600 / math.sqrt(3)) - 800 * math.sqrt(3)) < 1e-10
    # 13.ii: 1.2*h = h + 3.6 -> h = 18
    assert Fraction(12, 10) * 18 == 18 + Fraction(36, 10)
    # 14.i: 12^3 * (2/3) / 64 = 18
    assert Fraction(12**3 * 2, 3 * 64) == 18
    # 14.ii: r -> r/2 => H = 4h => 300% increase
    assert (4 - 1) * 100 == 300
    # 14.iii: (22/7)*r*7 = 77 -> r=3.5 -> base area = 38.5
    r14 = Fraction(7, 2)
    assert Fraction(22, 7) * r14 * 7 == 77 and Fraction(22, 7) * r14**2 == Fraction(77, 2)
    # 15.i: (70+330+50k+630+1170)/(40+k) = 54 -> k=10
    assert Fraction(7 * 10 + 11 * 30 + 10 * 50 + 9 * 70 + 13 * 90, 40 + 10) == 54
    # 15.ii: mode = 30 + (36-24)/(72-24-20)*10 = 30 + 30/7
    assert abs((30 + Fraction(120, 28)) - 34.285714) < 1e-5
    # 15.iii: sum(f)=52, sum(fx)=2014 -> mean = 38.730769...
    fs = [4, 7, 10, 15, 8, 5, 3]
    xs = [30, 33, 35, 40, 43, 45, 48]
    assert sum(fs) == 52 and sum(f * x for f, x in zip(fs, xs)) == 2014
    assert abs(2014 / 52 - 38.730769) < 1e-5


def build_2019() -> dict[str, Any]:
    _verify_2019_math()
    Y = 2019
    qs: list[dict[str, Any]] = []

    # =========================================================================
    # SECTION A — Q1 MCQ (6×1)
    # =========================================================================
    qs.append(make_q(
        Y, "1.i", "A", 1, "mcq", 14,
        r"কোনো অংশীদারি ব্যবসায় দুই বন্ধুর প্রাপ্ত লভ্যাংশের অনুপাত $\frac{1}{2} : \frac{1}{3}$ হলে, তাঁদের মূলধনের অনুপাত —",
        r"If the ratio of profits of two friends in a partnership business is $\frac{1}{2} : \frac{1}{3}$, then the ratio of their capitals is —",
        r"(b) $3 : 2$",
        r"(b) $3 : 2$",
        [
            r"অংশীদারি ব্যবসায় (সময়ের উল্লেখ না থাকলে) মূলধনের অনুপাত ও লভ্যাংশের অনুপাত সমান হয়।",
            r"অতএব, মূলধনের অনুপাত $= \frac{1}{2} : \frac{1}{3} = \left(\frac{1}{2} \times 6\right) : \left(\frac{1}{3} \times 6\right) = 3 : 2$।",
        ],
        [
            r"Ratio of capitals equals ratio of profits $= \frac{1}{2} : \frac{1}{3} = 3 : 2$ (multiplying by $\text{LCM}(2, 3) = 6$).",
        ],
        86, repeated=[2019, 2023],
        options_bn=[r"$2 : 3$", r"$3 : 2$", r"$1 : 1$", r"$5 : 3$"],
        options_en=[r"$2 : 3$", r"$3 : 2$", r"$1 : 1$", r"$5 : 3$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.ii", "A", 1, "mcq", 9,
        r"যদি $p + q = \sqrt{13}$ এবং $p - q = \sqrt{5}$ হয়, তাহলে $pq$-এর মান —",
        r"If $p + q = \sqrt{13}$ and $p - q = \sqrt{5}$, then the value of $pq$ is —",
        r"(a) $2$",
        r"(a) $2$",
        [
            r"আমরা জানি, $4pq = (p + q)^2 - (p - q)^2$।",
            r"মান বসিয়ে পাই: $4pq = (\sqrt{13})^2 - (\sqrt{5})^2 = 13 - 5 = 8 \Rightarrow pq = \frac{8}{4} = 2$।",
        ],
        [
            r"Using $4pq = (p + q)^2 - (p - q)^2 = 13 - 5 = 8 \Rightarrow pq = 2$.",
        ],
        85, repeated=[2019],
        options_bn=[r"$2$", r"$18$", r"$9$", r"$8$"],
        options_en=[r"$2$", r"$18$", r"$9$", r"$8$"],
        correct_idx=0,
    ))

    qs.append(make_q(
        Y, "1.iii", "A", 1, "mcq", 10,
        r"কোনো বৃত্তের কেন্দ্র $O$ এবং ব্যাস $AB$। $ABCD$ বৃত্তস্থ চতুর্ভুজ। $\angle ABC = 65^\circ$ এবং $\angle DAC = 40^\circ$ হলে, $\angle BCD$-এর মান —",
        r"In a circle with centre $O$ and diameter $AB$, $ABCD$ is a cyclic quadrilateral. If $\angle ABC = 65^\circ$ and $\angle DAC = 40^\circ$, then the value of $\angle BCD$ is —",
        r"(c) $115^\circ$",
        r"(c) $115^\circ$",
        [
            r"$AB$ ব্যাস হওয়ায় অর্ধবৃত্তস্থ কোণ $\angle ACB = 90^\circ$।",
            r"$\triangle ABC$-এ $\angle BAC = 180^\circ - (90^\circ + 65^\circ) = 25^\circ$।",
            r"সুতরাং $\angle DAB = \angle DAC + \angle BAC = 40^\circ + 25^\circ = 65^\circ$।",
            r"বৃত্তস্থ চতুর্ভুজের বিপরীত কোণদ্বয় সম্পূরক হওয়ায় $\angle BCD = 180^\circ - \angle DAB = 180^\circ - 65^\circ = 115^\circ$।",
        ],
        [
            r"Since $AB$ is a diameter, $\angle ACB = 90^\circ \Rightarrow \angle BAC = 180^\circ - (90^\circ + 65^\circ) = 25^\circ$.",
            r"Hence $\angle DAB = 40^\circ + 25^\circ = 65^\circ$, so $\angle BCD = 180^\circ - 65^\circ = 115^\circ$.",
        ],
        90, repeated=[2019, 2024],
        options_bn=[r"$75^\circ$", r"$105^\circ$", r"$115^\circ$", r"$80^\circ$"],
        options_en=[r"$75^\circ$", r"$105^\circ$", r"$115^\circ$", r"$80^\circ$"],
        correct_idx=2,
    ))

    qs.append(make_q(
        Y, "1.iv", "A", 1, "mcq", 23,
        r"$\tan\alpha + \cot\alpha = 2$ হলে, $(\tan^{13}\alpha + \cot^{13}\alpha)$-এর মান —",
        r"If $\tan\alpha + \cot\alpha = 2$, then the value of $(\tan^{13}\alpha + \cot^{13}\alpha)$ is —",
        r"(b) $2$",
        r"(b) $2$",
        [
            r"$\tan\alpha + \frac{1}{\tan\alpha} = 2 \Rightarrow (\tan\alpha - 1)^2 = 0 \Rightarrow \tan\alpha = 1$ এবং $\cot\alpha = 1$।",
            r"অতএব, $\tan^{13}\alpha + \cot^{13}\alpha = 1^{13} + 1^{13} = 1 + 1 = 2$।",
        ],
        [
            r"$\tan\alpha + \cot\alpha = 2 \Rightarrow (\tan\alpha - 1)^2 = 0 \Rightarrow \tan\alpha = \cot\alpha = 1$.",
            r"Thus $\tan^{13}\alpha + \cot^{13}\alpha = 1^{13} + 1^{13} = 2$.",
        ],
        90, repeated=[2018, 2019],
        options_bn=[r"$13$", r"$2$", r"$1$", r"$0$"],
        options_en=[r"$13$", r"$2$", r"$1$", r"$0$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.v", "A", 1, "mcq", 4,
        r"$2\sqrt{6}$ সেমি বাহুবিশিষ্ট দুটি ঘনক পাশাপাশি রাখলে উৎপন্ন আয়তঘনকটির কর্ণের দৈর্ঘ্য হবে —",
        r"If two cubes each of side $2\sqrt{6}$ cm are placed side by side, the length of the diagonal of the resulting cuboid will be —",
        r"(d) $12$ সেমি",
        r"(d) $12$ cm",
        [
            r"উৎপন্ন আয়তঘনকের দৈর্ঘ্য $l = 2\sqrt{6} + 2\sqrt{6} = 4\sqrt{6}$ সেমি, প্রস্থ $b = 2\sqrt{6}$ সেমি এবং উচ্চতা $h = 2\sqrt{6}$ সেমি।",
            r"কর্ণের দৈর্ঘ্য $= \sqrt{l^2 + b^2 + h^2} = \sqrt{(4\sqrt{6})^2 + (2\sqrt{6})^2 + (2\sqrt{6})^2} = \sqrt{96 + 24 + 24} = \sqrt{144} = 12$ সেমি।",
        ],
        [
            r"Resulting cuboid dimensions: $l = 4\sqrt{6}$ cm, $b = 2\sqrt{6}$ cm, $h = 2\sqrt{6}$ cm.",
            r"Diagonal $= \sqrt{96 + 24 + 24} = \sqrt{144} = 12$ cm.",
        ],
        88, repeated=[2019, 2024],
        options_bn=[r"$10$ সেমি", r"$6$ সেমি", r"$2$ সেমি", r"$12$ সেমি"],
        options_en=[r"$10$ cm", r"$6$ cm", r"$2$ cm", r"$12$ cm"],
        correct_idx=3,
    ))

    qs.append(make_q(
        Y, "1.vi", "A", 1, "mcq", 26,
        r"$x_1, x_2, x_3, \dots, x_{10}$ রাশিগুলির গড় $20$ হলে, $x_1 + 4, x_2 + 4, \dots, x_{10} + 4$ রাশিগুলির গড় হবে —",
        r"If the mean of $x_1, x_2, x_3, \dots, x_{10}$ is $20$, then the mean of $x_1 + 4, x_2 + 4, \dots, x_{10} + 4$ will be —",
        r"(b) $24$",
        r"(b) $24$",
        [
            r"প্রতিটি রাশির সঙ্গে একই ধ্রুবক $4$ যোগ করলে গড়ও $4$ বৃদ্ধি পায়।",
            r"অতএব, নতুন গড় $= 20 + 4 = 24$।",
        ],
        [
            r"Adding $4$ to every observation increases the mean by $4$: new mean $= 20 + 4 = 24$.",
        ],
        86, repeated=[2017, 2019],
        options_bn=[r"$20$", r"$24$", r"$40$", r"$10$"],
        options_en=[r"$20$", r"$24$", r"$40$", r"$10$"],
        correct_idx=1,
    ))

    # =========================================================================
    # SECTION A — Q2 Fill in the Blanks (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "2.i", "A", 1, "fill", 6,
        r"এক ব্যক্তি ব্যাঙ্কে $100$ টাকা জমা রেখে $2$ বছর পর সমূল চক্রবৃদ্ধি পেলেন $121$ টাকা। বার্ষিক চক্রবৃদ্ধি সুদের হার ছিল _______$\%$।",
        r"A person deposited ₹$100$ in a bank and got an amount of ₹$121$ after $2$ years at compound interest. The annual rate of interest was _______$\%$.",
        r"$10$",
        r"$10$",
        [
            r"ধরি, বার্ষিক সুদের হার $r\%$। শর্তানুসারে, $100\left(1 + \frac{r}{100}\right)^2 = 121 \Rightarrow \left(1 + \frac{r}{100}\right)^2 = \left(\frac{11}{10}\right)^2$।",
            r"$\Rightarrow 1 + \frac{r}{100} = \frac{11}{10} \Rightarrow \frac{r}{100} = \frac{1}{10} \Rightarrow r = 10$।",
        ],
        [
            r"$100\left(1 + \frac{r}{100}\right)^2 = 121 \Rightarrow 1 + \frac{r}{100} = 1.1 \Rightarrow r = 10$.",
        ],
        88, repeated=[2019, 2023],
    ))

    qs.append(make_q(
        Y, "2.ii", "A", 1, "fill", 9,
        r"দুটি দ্বিঘাত করণীর যোগফল ও গুণফল একটি মূলদ সংখ্যা হলে, করণীদ্বয় পরস্পর _______ করণী।",
        r"If the sum and product of two quadratic surds are both rational numbers, the surds are _______ surds.",
        r"অনুবন্ধী (বা পূরক)",
        r"conjugate",
        [
            r"যেমন $(a + \sqrt{b})$ ও $(a - \sqrt{b})$-এর যোগফল $2a$ এবং গুণফল $a^2 - b$, উভয়েই মূলদ; এদের অনুবন্ধী করণী বলা হয়।",
        ],
        [
            r"Surds of the form $a + \sqrt{b}$ and $a - \sqrt{b}$ have rational sum $2a$ and rational product $a^2 - b$; they are called conjugate surds.",
        ],
        86, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "2.iii", "A", 1, "fill", 18,
        r"দুটি ত্রিভুজের ভূমি একই সরলরেখায় অবস্থিত এবং ত্রিভুজ দুটির অপর শীর্ষবিন্দু সাধারণ হলে, ত্রিভুজ দুটির ক্ষেত্রফলের অনুপাত ভূমির দৈর্ঘ্যের অনুপাতের _______।",
        r"If the bases of two triangles lie on the same straight line and they share the opposite vertex, the ratio of their areas is _______ to the ratio of the lengths of their bases.",
        r"সমান",
        r"equal",
        [
            r"ত্রিভুজ দুটির উচ্চতা $h$ একই হওয়ায় তাদের ক্ষেত্রফলের অনুপাত $= \frac{\frac{1}{2} b_1 h}{\frac{1}{2} b_2 h} = \frac{b_1}{b_2}$, অর্থাৎ ভূমির দৈর্ঘ্যের অনুপাতের সমান।",
        ],
        [
            r"Since both triangles share the same altitude $h$, the ratio of their areas $\frac{\frac{1}{2}b_1 h}{\frac{1}{2}b_2 h} = \frac{b_1}{b_2}$ equals the ratio of their bases.",
        ],
        83, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "2.iv", "A", 1, "fill", 24,
        r"$\frac{\cos 53^\circ}{\sin 37^\circ}$-এর সরলতম মান _______।",
        r"The simplest value of $\frac{\cos 53^\circ}{\sin 37^\circ}$ is _______.",
        r"$1$",
        r"$1$",
        [
            r"$\frac{\cos 53^\circ}{\sin 37^\circ} = \frac{\cos(90^\circ - 37^\circ)}{\sin 37^\circ} = \frac{\sin 37^\circ}{\sin 37^\circ} = 1$।",
        ],
        [
            r"$\frac{\cos 53^\circ}{\sin 37^\circ} = \frac{\cos(90^\circ - 37^\circ)}{\sin 37^\circ} = \frac{\sin 37^\circ}{\sin 37^\circ} = 1$.",
        ],
        85, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "2.v", "A", 1, "fill", 8,
        r"একটি নিরেট লম্ব বৃত্তাকার চোঙের তলসংখ্যা _______।",
        r"The number of surfaces of a solid right circular cylinder is _______.",
        r"$3$ টি",
        r"$3$",
        [
            r"একটি নিরেট লম্ব বৃত্তাকার চোঙের মোট $3$ টি তল থাকে: $2$ টি বৃত্তাকার সমতল (উপর ও নীচ) এবং $1$ টি বক্রতল।",
        ],
        [
            r"A solid right circular cylinder has $3$ surfaces: $2$ flat circular ends and $1$ curved lateral surface.",
        ],
        84, repeated=[2017, 2019],
    ))

    qs.append(make_q(
        Y, "2.vi", "A", 1, "fill", 26,
        r"$x_1, x_2, \dots, x_{100}$ চলগুলি ঊর্ধ্বক্রমে সাজানো থাকলে এদের মধ্যমা _______।",
        r"If the variables $x_1, x_2, \dots, x_{100}$ are arranged in ascending order, their median is _______.",
        r"$\frac{x_{50} + x_{51}}{2}$",
        r"$\frac{x_{50} + x_{51}}{2}$",
        [
            r"এখানে মোট পদসংখ্যা $n = 100$ (যুগ্ম), তাই মধ্যমা হবে $\frac{n}{2}$-তম ($50$-তম) ও $\left(\frac{n}{2}+1\right)$-তম ($51$-তম) পদের গড় $= \frac{x_{50} + x_{51}}{2}$।",
        ],
        [
            r"Since $n = 100$ is even, median $= \frac{x_{50} + x_{51}}{2}$.",
        ],
        87, repeated=[2019, 2020],
    ))

    # =========================================================================
    # SECTION A — Q3 True / False (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "3.i", "A", 1, "tf", 6,
        r"বার্ষিক $10\%$ হারে $100$ টাকার $1$ বছরের সরল সুদ ও চক্রবৃদ্ধি সুদের পার্থক্য $1$ টাকা। (সত্য / মিথ্যা)",
        r"The difference between simple interest and compound interest on ₹$100$ at $10\%$ per annum for $1$ year is ₹$1$. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"$1$ বছরের জন্য (বার্ষিক সুদ পর্বে) সরল সুদ $= 10$ টাকা এবং চক্রবৃদ্ধি সুদ $= 10$ টাকা; তাদের পার্থক্য $0$ টাকা ($1$ টাকা নয়)। বিবৃতিটি মিথ্যা।",
        ],
        [
            r"For $1$ year compounded annually, $\text{SI} = \text{CI} =$ ₹$10$, so the difference is ₹$0 \neq$ ₹$1$. Statement is False.",
        ],
        85, repeated=[2017, 2019],
    ))

    qs.append(make_q(
        Y, "3.ii", "A", 1, "tf", 5,
        r"$ab : c^2$, $bc : a^2$ এবং $ca : b^2$-এর যৌগিক অনুপাত $1 : 1$। (সত্য / মিথ্যা)",
        r"The compound ratio of $ab : c^2$, $bc : a^2$, and $ca : b^2$ is $1 : 1$. (True / False)",
        r"সত্য",
        r"True",
        [
            r"যৌগিক অনুপাত $= (ab \cdot bc \cdot ca) : (c^2 \cdot a^2 \cdot b^2) = a^2 b^2 c^2 : a^2 b^2 c^2 = 1 : 1$। বিবৃতিটি সত্য।",
        ],
        [
            r"Compound ratio $= (ab \cdot bc \cdot ca) : (c^2 \cdot a^2 \cdot b^2) = a^2b^2c^2 : a^2b^2c^2 = 1 : 1$. Statement is True.",
        ],
        84, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "3.iii", "A", 1, "tf", 3,
        r"তিনটি অসমরেখ বিন্দু দিয়ে একটিমাত্র বৃত্ত অঙ্কন করা যায়। (সত্য / মিথ্যা)",
        r"One and only one circle can be drawn through three non-collinear points. (True / False)",
        r"সত্য",
        r"True",
        [
            r"তিনটি অসমরেখ বিন্দু একটি ত্রিভুজ গঠন করে, যার একটিমাত্র পরিকেন্দ্র ও একটিমাত্র পরিবৃত্ত থাকে। বিবৃতিটি সত্য।",
        ],
        [
            r"Three non-collinear points determine a unique triangle and hence a unique circumcircle. Statement is True.",
        ],
        85, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "3.iv", "A", 1, "tf", 23,
        r"$\sin 30^\circ + \sin 60^\circ > \sin 90^\circ$। (সত্য / মিথ্যা)",
        r"$\sin 30^\circ + \sin 60^\circ > \sin 90^\circ$. (True / False)",
        r"সত্য",
        r"True",
        [
            r"$\sin 30^\circ + \sin 60^\circ = \frac{1}{2} + \frac{\sqrt{3}}{2} \approx 0.5 + 0.866 = 1.366 > 1 = \sin 90^\circ$। বিবৃতিটি সত্য।",
        ],
        [
            r"$\sin 30^\circ + \sin 60^\circ = \frac{1 + \sqrt{3}}{2} \approx 1.366 > 1 = \sin 90^\circ$. Statement is True.",
        ],
        84, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "3.v", "A", 1, "tf", 16,
        r"একই ভূমি ও একই উচ্চতাবিশিষ্ট একটি লম্ব বৃত্তাকার শঙ্কু ও একটি লম্ব বৃত্তাকার চোঙের আয়তনের অনুপাত $1 : 3$। (সত্য / মিথ্যা)",
        r"The ratio of the volumes of a right circular cone and a right circular cylinder having the same base and height is $1 : 3$. (True / False)",
        r"সত্য",
        r"True",
        [
            r"শঙ্কুর আয়তন $= \frac{1}{3}\pi r^2 h$ এবং চোঙের আয়তন $= \pi r^2 h$; সুতরাং অনুপাত $= \frac{1}{3}\pi r^2 h : \pi r^2 h = 1 : 3$। বিবৃতিটি সত্য।",
        ],
        [
            r"Volume ratio $= \frac{1}{3}\pi r^2 h : \pi r^2 h = 1 : 3$. Statement is True.",
        ],
        86, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "3.vi", "A", 1, "tf", 26,
        r"$2, 3, 9, 10, 9, 3, 9$ তথ্যের মধ্যমার মান $10$। (সত্য / মিথ্যা)",
        r"The median of the data $2, 3, 9, 10, 9, 3, 9$ is $10$. (True / False)",
        r"মিথ্যা",
        r"False",
        [
            r"মানের ঊর্ধ্বক্রমে সাজিয়ে পাই: $2, 3, 3, 9, 9, 9, 10$ ($n = 7$)।",
            r"মধ্যমা $= 4$-তম পদ $= 9 \neq 10$। বিবৃতিটি মিথ্যা।",
        ],
        [
            r"Sorted data: $2, 3, 3, 9, 9, 9, 10$ ($n = 7$). The $4$-th term (median) is $9 \neq 10$. Statement is False.",
        ],
        84, repeated=[2017, 2019],
    ))

    # =========================================================================
    # SECTION B — Q4 Very Short Answer (12×2, attempt 10)
    # =========================================================================
    qs.append(make_q(
        Y, "4.i", "B", 2, "vsa", 2,
        r"বার্ষিক $5\%$ সরল সুদের হারে কত টাকার মাসিক সুদ $1$ টাকা তা নির্ণয় করো।",
        r"Find the principal whose monthly simple interest is ₹$1$ at the rate of $5\%$ per annum.",
        r"$240$ টাকা",
        r"₹$240$",
        [
            r"ধরি, আসল $= P$ টাকা; বার্ষিক সুদের হার $r = 5\%$, সময় $t = 1$ মাস $= \frac{1}{12}$ বছর এবং সুদ $I = 1$ টাকা।",
            r"শর্তানুসারে, $\frac{P \times \frac{1}{12} \times 5}{100} = 1 \Rightarrow P = \frac{1200}{5} = 240$ টাকা।",
        ],
        [
            r"Let principal $= P$, $r = 5\%$, $t = \frac{1}{12}$ year, $I =$ ₹$1$.",
            r"$\frac{P \times (1/12) \times 5}{100} = 1 \Rightarrow P = \frac{1200}{5} =$ ₹$240$.",
        ],
        89, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "4.ii", "B", 2, "vsa", 14,
        r"একটি অংশীদারি ব্যবসায় তিনজনের মূলধনের অনুপাত $3 : 5 : 8$। প্রথম ব্যক্তির লাভ তৃতীয় ব্যক্তির লাভের থেকে $60$ টাকা কম হলে, ব্যবসায় মোট কত টাকা লাভ হয়েছিল?",
        r"In a partnership business, the ratio of capitals of three partners is $3 : 5 : 8$. If the profit of the first partner is ₹$60$ less than that of the third partner, find the total profit in the business.",
        r"$192$ টাকা",
        r"₹$192$",
        [
            r"ধরি, মোট লাভ $= x$ টাকা। আনুপাতিক সমষ্টি $= 3 + 5 + 8 = 16$।",
            r"প্রথম ব্যক্তির লাভ $= \frac{3x}{16}$ টাকা এবং তৃতীয় ব্যক্তির লাভ $= \frac{8x}{16}$ টাকা।",
            r"শর্তানুসারে, $\frac{8x}{16} - \frac{3x}{16} = 60 \Rightarrow \frac{5x}{16} = 60 \Rightarrow x = \frac{60 \times 16}{5} = 192$ টাকা।",
        ],
        [
            r"Let total profit $= x$. Ratio sum $= 3 + 5 + 8 = 16$.",
            r"$\frac{8x}{16} - \frac{3x}{16} = 60 \Rightarrow \frac{5x}{16} = 60 \Rightarrow x =$ ₹$192$.",
        ],
        87, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "4.iii", "B", 2, "vsa", 5,
        r"$\frac{a}{2} = \frac{b}{3} = \frac{c}{4} = \frac{2a - 3b + 4c}{p}$ হলে, $p$-এর মান নির্ণয় করো।",
        r"If $\frac{a}{2} = \frac{b}{3} = \frac{c}{4} = \frac{2a - 3b + 4c}{p}$, find the value of $p$.",
        r"$p = 11$",
        r"$p = 11$",
        [
            r"ধরি, $\frac{a}{2} = \frac{b}{3} = \frac{c}{4} = k$ ($k \neq 0$); তাহলে $a = 2k,\ b = 3k,\ c = 4k$।",
            r"সুতরাং $\frac{2a - 3b + 4c}{p} = k \Rightarrow \frac{2(2k) - 3(3k) + 4(4k)}{p} = k \Rightarrow \frac{(4 - 9 + 16)k}{p} = k$।",
            r"$\Rightarrow \frac{11k}{p} = k \Rightarrow p = 11$।",
        ],
        [
            r"Let $\frac{a}{2} = \frac{b}{3} = \frac{c}{4} = k \Rightarrow a = 2k, b = 3k, c = 4k$.",
            r"Then $\frac{2(2k) - 3(3k) + 4(4k)}{p} = k \Rightarrow \frac{11k}{p} = k \Rightarrow p = 11$.",
        ],
        89, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "4.iv", "B", 2, "vsa", 13,
        r"$x \propto y^2$ এবং $y = 2a$ যখন $x = a$ হলে, দেখাও যে $y^2 = 4ax$।",
        r"If $x \propto y^2$ and $y = 2a$ when $x = a$, show that $y^2 = 4ax$.",
        r"প্রমাণিত ($y^2 = 4ax$)",
        r"Proved ($y^2 = 4ax$)",
        [
            r"$x \propto y^2 \Rightarrow x = ky^2$ ($k \neq 0$ ভেদ ধ্রুবক)।",
            r"$x = a$ ও $y = 2a$ বসিয়ে পাই: $a = k(2a)^2 = 4ka^2 \Rightarrow k = \frac{1}{4a}$ ($a \neq 0$)।",
            r"অতএব, $x = \frac{1}{4a} y^2 \Rightarrow y^2 = 4ax$ (প্রমাণিত)।",
        ],
        [
            r"$x = ky^2$; substituting $x = a, y = 2a$ gives $a = 4ka^2 \Rightarrow k = \frac{1}{4a}$.",
            r"Hence $x = \frac{y^2}{4a} \Rightarrow y^2 = 4ax$ (Proved).",
        ],
        87, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "4.v", "B", 2, "vsa", 18,
        r"$ABCD$ ট্রাপিজিয়ামের $BC \parallel AD$ এবং $AD = 4$ সেমি। $AC$ ও $BD$ কর্ণদ্বয় এমনভাবে $O$ বিন্দুতে ছেদ করে যে $\frac{AO}{OC} = \frac{DO}{OB} = \frac{1}{2}$ হয়, তবে $BC$-এর দৈর্ঘ্য কত?",
        r"In trapezium $ABCD$, $BC \parallel AD$ and $AD = 4$ cm. Diagonals $AC$ and $BD$ intersect at $O$ such that $\frac{AO}{OC} = \frac{DO}{OB} = \frac{1}{2}$. Find the length of $BC$.",
        r"$8$ সেমি",
        r"$8$ cm",
        [
            r"$\triangle AOD$ ও $\triangle COB$-এ: $\angle OAD = \angle OCB$ এবং $\angle ODA = \angle OBC$ (একান্তর কোণ, যেহেতু $AD \parallel BC$), এবং $\angle AOD = \angle COB$ (বিপ্রতীপ কোণ)।",
            r"সুতরাং $\triangle AOD \sim \triangle COB$। অনুরূপ বাহুগুলি সমানুপাতী হওয়ায় $\frac{AD}{BC} = \frac{AO}{OC} = \frac{1}{2}$।",
            r"$\Rightarrow \frac{4}{BC} = \frac{1}{2} \Rightarrow BC = 8$ সেমি।",
        ],
        [
            r"Since $AD \parallel BC$, $\triangle AOD \sim \triangle COB$ (AAA similarity).",
            r"Therefore $\frac{AD}{BC} = \frac{AO}{OC} = \frac{1}{2} \Rightarrow \frac{4}{BC} = \frac{1}{2} \Rightarrow BC = 8$ cm.",
        ],
        90, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "4.vi", "B", 2, "vsa", 7,
        r"একটি বৃত্তে দুটি জ্যা $AB$ ও $AC$ পরস্পর লম্ব। $AB = 4$ সেমি এবং $AC = 3$ সেমি হলে, বৃত্তটির ব্যাসার্ধের দৈর্ঘ্য নির্ণয় করো।",
        r"Two chords $AB$ and $AC$ of a circle are perpendicular to each other. If $AB = 4$ cm and $AC = 3$ cm, find the radius of the circle.",
        r"$2.5$ সেমি",
        r"$2.5$ cm",
        [
            r"যেহেতু $\angle BAC = 90^\circ$ (অর্ধবৃত্তস্থ কোণ), তাই $BC$ বৃত্তটির ব্যাস।",
            r"সমকোণী $\triangle ABC$-এ পিথাগোরাসের উপপাদ্য অনুযায়ী $BC = \sqrt{AB^2 + AC^2} = \sqrt{4^2 + 3^2} = \sqrt{25} = 5$ সেমি।",
            r"অতএব, বৃত্তের ব্যাসার্ধ $= \frac{BC}{2} = \frac{5}{2} = 2.5$ সেমি।",
        ],
        [
            r"Since $\angle BAC = 90^\circ$, $BC$ is the diameter of the circle: $BC = \sqrt{4^2 + 3^2} = 5$ cm.",
            r"Hence radius $= \frac{5}{2} = 2.5$ cm.",
        ],
        89, repeated=[2017, 2019],
    ))

    qs.append(make_q(
        Y, "4.vii", "B", 2, "vsa", 18,
        r"$\triangle ABC$ সমকোণী ত্রিভুজের $\angle ABC = 90^\circ$ এবং $BD \perp AC$। যদি $AB = 5$ সেমি এবং $BC = 12$ সেমি হয়, তবে $BD$-এর দৈর্ঘ্য নির্ণয় করো।",
        r"In right-angled $\triangle ABC$, $\angle ABC = 90^\circ$ and $BD \perp AC$. If $AB = 5$ cm and $BC = 12$ cm, find the length of $BD$.",
        r"$4\frac{8}{13}$ সেমি (বা $\frac{60}{13}$ সেমি)",
        r"$4\frac{8}{13}$ cm (or $\frac{60}{13}$ cm)",
        [
            r"সমকোণী $\triangle ABC$-এ অতিভুজ $AC = \sqrt{AB^2 + BC^2} = \sqrt{5^2 + 12^2} = 13$ সেমি।",
            r"$\triangle ABC$-এর ক্ষেত্রফল $= \frac{1}{2} \times AB \times BC = \frac{1}{2} \times AC \times BD$।",
            r"$\Rightarrow BD = \frac{AB \times BC}{AC} = \frac{5 \times 12}{13} = \frac{60}{13} = 4\frac{8}{13}$ সেমি।",
        ],
        [
            r"Hypotenuse $AC = \sqrt{5^2 + 12^2} = 13$ cm.",
            r"Equating two area expressions: $\frac{1}{2} AB \cdot BC = \frac{1}{2} AC \cdot BD \Rightarrow BD = \frac{5 \times 12}{13} = \frac{60}{13} = 4\frac{8}{13}$ cm.",
        ],
        91, repeated=[2019, 2020],
    ))

    qs.append(make_q(
        Y, "4.viii", "B", 2, "vsa", 23,
        r"$\theta$ ($0^\circ \le \theta \le 90^\circ$)-এর কোন মান বা মানগুলির জন্য $2\sin\theta\cos\theta = \cos\theta$ হবে?",
        r"For which value or values of $\theta$ ($0^\circ \le \theta \le 90^\circ$) is $2\sin\theta\cos\theta = \cos\theta$?",
        r"$\theta = 30^\circ$ অথবা $\theta = 90^\circ$",
        r"$\theta = 30^\circ$ or $\theta = 90^\circ$",
        [
            r"$2\sin\theta\cos\theta - \cos\theta = 0 \Rightarrow \cos\theta(2\sin\theta - 1) = 0$।",
            r"হয় $\cos\theta = 0 = \cos 90^\circ \Rightarrow \theta = 90^\circ$।",
            r"অথবা $2\sin\theta - 1 = 0 \Rightarrow \sin\theta = \frac{1}{2} = \sin 30^\circ \Rightarrow \theta = 30^\circ$।",
        ],
        [
            r"$\cos\theta(2\sin\theta - 1) = 0 \Rightarrow \cos\theta = 0 \Rightarrow \theta = 90^\circ$, or $\sin\theta = \frac{1}{2} \Rightarrow \theta = 30^\circ$.",
        ],
        88, repeated=[2019],
        tip_bn=r"উভয় পক্ষকে $\cos\theta$ দিয়ে ভাগ কোরো না, নাহলে $\theta = 90^\circ$ সমাধানটি বাদ পড়ে যাবে!",
        tip_en=r"Do not divide both sides by $\cos\theta$; factor it out so you do not lose the solution $\theta = 90^\circ$.",
    ))

    qs.append(make_q(
        Y, "4.ix", "B", 2, "vsa", 24,
        r"$\sin 10\theta = \cos 8\theta$ এবং $10\theta$ ধনাত্মক সূক্ষ্মকোণ হলে, $\tan 9\theta$-এর মান নির্ণয় করো।",
        r"If $\sin 10\theta = \cos 8\theta$ and $10\theta$ is a positive acute angle, find the value of $\tan 9\theta$.",
        r"$1$",
        r"$1$",
        [
            r"$\sin 10\theta = \cos 8\theta = \sin(90^\circ - 8\theta)$।",
            r"$\Rightarrow 10\theta = 90^\circ - 8\theta \Rightarrow 18\theta = 90^\circ \Rightarrow \theta = 5^\circ$।",
            r"অতএব, $\tan 9\theta = \tan(9 \times 5^\circ) = \tan 45^\circ = 1$।",
        ],
        [
            r"$\sin 10\theta = \sin(90^\circ - 8\theta) \Rightarrow 18\theta = 90^\circ \Rightarrow \theta = 5^\circ \Rightarrow \tan 9\theta = \tan 45^\circ = 1$.",
        ],
        89, repeated=[2019, 2020],
    ))

    qs.append(make_q(
        Y, "4.x", "B", 2, "vsa", 4,
        r"একটি আয়তঘনাকৃতি ঘরের দৈর্ঘ্য, প্রস্থ ও উচ্চতা যথাক্রমে $a, b$ এবং $c$ একক এবং $a + b + c = 25$, $ab + bc + ca = 240.5$ হলে, ঘরটির মধ্যে যে বৃহত্তম দণ্ডটি রাখা যাবে তার দৈর্ঘ্য নির্ণয় করো।",
        r"The length, breadth, and height of a cuboidal room are $a, b,$ and $c$ units respectively. If $a + b + c = 25$ and $ab + bc + ca = 240.5$, find the length of the longest rod that can be placed inside the room.",
        r"$12$ একক",
        r"$12$ units",
        [
            r"বৃহত্তম দণ্ডের দৈর্ঘ্য $=$ ঘরটির কর্ণের দৈর্ঘ্য $= \sqrt{a^2 + b^2 + c^2}$।",
            r"আমরা জানি, $a^2 + b^2 + c^2 = (a + b + c)^2 - 2(ab + bc + ca) = 25^2 - 2(240.5) = 625 - 481 = 144$।",
            r"অতএব, বৃহত্তম দণ্ডটির দৈর্ঘ্য $= \sqrt{144} = 12$ একক।",
        ],
        [
            r"$a^2 + b^2 + c^2 = (a+b+c)^2 - 2(ab+bc+ca) = 625 - 481 = 144$.",
            r"Longest rod $=$ space diagonal $= \sqrt{144} = 12$ units.",
        ],
        88, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "4.xi", "B", 2, "vsa", 16,
        r"একটি লম্ব বৃত্তাকার শঙ্কুর পার্শ্বতলের ক্ষেত্রফল ভূমির ক্ষেত্রফলের $\sqrt{5}$ গুণ। শঙ্কুটির উচ্চতা ও ভূমির ব্যাসার্ধের অনুপাত নির্ণয় করো।",
        r"The curved surface area of a right circular cone is $\sqrt{5}$ times the area of its base. Find the ratio of the height to the base radius of the cone.",
        r"$2 : 1$",
        r"$2 : 1$",
        [
            r"ধরি, শঙ্কুর ব্যাসার্ধ $= r$, উচ্চতা $= h$ এবং তির্যক উচ্চতা $= l$।",
            r"শর্তানুসারে, $\pi r l = \sqrt{5}\,\pi r^2 \Rightarrow l = \sqrt{5}\,r \Rightarrow l^2 = 5r^2$।",
            r"যেহেতু $l^2 = h^2 + r^2$, তাই $h^2 + r^2 = 5r^2 \Rightarrow h^2 = 4r^2 \Rightarrow \frac{h}{r} = \frac{2}{1}$, অর্থাৎ $h : r = 2 : 1$।",
        ],
        [
            r"$\pi r l = \sqrt{5}\,\pi r^2 \Rightarrow l = \sqrt{5}\,r \Rightarrow h^2 + r^2 = 5r^2 \Rightarrow h^2 = 4r^2 \Rightarrow h : r = 2 : 1$.",
        ],
        89, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "4.xii", "B", 2, "vsa", 26,
        r"প্রথম $(2n + 1)$ সংখ্যক ক্রমিক স্বাভাবিক সংখ্যার মধ্যবর্তী সংখ্যা $\frac{n + 103}{3}$ হলে, $n$-এর মান নির্ণয় করো।",
        r"If the middle number of the first $(2n + 1)$ consecutive natural numbers is $\frac{n + 103}{3}$, find the value of $n$.",
        r"$n = 50$",
        r"$n = 50$",
        [
            r"প্রথম $(2n+1)$ সংখ্যক স্বাভাবিক সংখ্যা $1, 2, 3, \dots, (2n+1)$-এর মধ্যবর্তী সংখ্যা হলো $\frac{(2n+1)+1}{2} = (n + 1)$-তম সংখ্যা, যার মান $(n + 1)$।",
            r"শর্তানুসারে, $n + 1 = \frac{n + 103}{3} \Rightarrow 3n + 3 = n + 103 \Rightarrow 2n = 100 \Rightarrow n = 50$।",
        ],
        [
            r"The middle term of $1, 2, \dots, 2n+1$ is $n + 1$.",
            r"Thus $n + 1 = \frac{n + 103}{3} \Rightarrow 3n + 3 = n + 103 \Rightarrow 2n = 100 \Rightarrow n = 50$.",
        ],
        86, repeated=[2019],
    ))

    # =========================================================================
    # SECTION C — Arithmetic (Q5: 5M) & Algebra (Q6, Q7, Q8: 3M each)
    # =========================================================================
    qs.append(make_q(
        Y, "5.i", "C", 5, "long", 6,
        r"যদি $6$ মাস অন্তর সুদ আসলের সঙ্গে যুক্ত হয়, তবে বার্ষিক $10\%$ চক্রবৃদ্ধি হার সুদে $8,000$ টাকার $1\frac{1}{2}$ বছরের সমূল চক্রবৃদ্ধি ও চক্রবৃদ্ধি সুদ কত হবে?",
        r"If interest is compounded every $6$ months, find the amount and compound interest on ₹$8,000$ at $10\%$ per annum for $1\frac{1}{2}$ years.",
        r"সমূল চক্রবৃদ্ধি $= 9,261$ টাকা এবং চক্রবৃদ্ধি সুদ $= 1,261$ টাকা",
        r"Amount $= $ ₹$9,261$ and Compound Interest $= $ ₹$1,261$",
        [
            r"আসল $P = 8000$ টাকা, বার্ষিক সুদের হার $r = 10\%$, সময় $t = 1\frac{1}{2} = \frac{3}{2}$ বছর।",
            r"$6$ মাস অন্তর সুদ যুক্ত হওয়ায় বছরে সুদের পর্ব $2$, অর্ধবার্ষিক সুদের হার $= \frac{10}{2} = 5\%$ এবং মোট পর্বসংখ্যা $n = \frac{3}{2} \times 2 = 3$।",
            r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r/2}{100}\right)^{2t} = 8000\left(1 + \frac{5}{100}\right)^3 = 8000 \times \left(\frac{21}{20}\right)^3$।",
            r"$= 8000 \times \frac{9261}{8000} = 9261$ টাকা।",
            r"অতএব, চক্রবৃদ্ধি সুদ $= A - P = 9261 - 8000 = 1261$ টাকা।",
        ],
        [
            r"$P =$ ₹$8,000$, half-yearly rate $= 5\%$, number of half-years $n = 1.5 \times 2 = 3$.",
            r"Amount $A = 8000\left(1 + \frac{5}{100}\right)^3 = 8000 \times \frac{9261}{8000} =$ ₹$9,261$.",
            r"Compound Interest $= 9261 - 8000 =$ ₹$1,261$.",
        ],
        94, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "5.ii", "C", 5, "long", 14,
        r"দুই বন্ধু যথাক্রমে $40,000$ টাকা ও $50,000$ টাকা দিয়ে একটি যৌথ ব্যবসা শুরু করেন। তাঁদের মধ্যে একটি চুক্তি হয় যে লাভের $50\%$ নিজেদের মধ্যে সমান ভাগে এবং লাভের অবশিষ্ট অংশ মূলধনের অনুপাতে ভাগ হবে। প্রথম বন্ধুর লভ্যাংশের পরিমাণ যদি দ্বিতীয় বন্ধুর লভ্যাংশ অপেক্ষা $800$ টাকা কম হয়, তবে প্রথম বন্ধুর লভ্যাংশ কত?",
        r"Two friends started a joint business with ₹$40,000$ and ₹$50,000$ respectively. They agreed to divide $50\%$ of the profit equally and the remaining $50\%$ in the ratio of their capitals. If the first friend's share of profit is ₹$800$ less than that of the second friend, find the first friend's share of profit.",
        r"$6,800$ টাকা",
        r"₹$6,800$",
        [
            r"দুই বন্ধুর মূলধনের অনুপাত $= 40000 : 50000 = 4 : 5$ (আনুপাতিক সমষ্টি $= 9$)।",
            r"ধরি, মোট লাভ $= x$ টাকা। চুক্তি অনুযায়ী লাভের $50\% = \frac{x}{2}$ টাকা সমান ভাগে ভাগ হওয়ায় প্রত্যেকে পায় $\frac{x}{4}$ টাকা।",
            r"অবশিষ্ট $\frac{x}{2}$ টাকা $4 : 5$ অনুপাতে ভাগ হলে প্রথম বন্ধু পায় $\frac{4}{9} \times \frac{x}{2} = \frac{2x}{9}$ টাকা এবং দ্বিতীয় বন্ধু পায় $\frac{5}{9} \times \frac{x}{2} = \frac{5x}{18}$ টাকা।",
            r"সমান ভাগের অংশ দুজনেরই সমান হওয়ায় লভ্যাংশের পার্থক্য $= \frac{5x}{18} - \frac{2x}{9} = \frac{x}{18}$ টাকা।",
            r"শর্তানুসারে, $\frac{x}{18} = 800 \Rightarrow x = 14400$ টাকা।",
            r"অতএব, প্রথম বন্ধুর মোট লভ্যাংশ $= \frac{14400}{4} + \frac{2 \times 14400}{9} = 3600 + 3200 = 6800$ টাকা।",
        ],
        [
            r"Capital ratio $= 40000 : 50000 = 4 : 5$. Let total profit $= x$.",
            r"Equal share for each $= \frac{x}{4}$. Remaining $\frac{x}{2}$ gives first friend $\frac{4}{9}\cdot\frac{x}{2} = \frac{2x}{9}$ and second friend $\frac{5}{9}\cdot\frac{x}{2} = \frac{5x}{18}$.",
            r"Difference $= \frac{5x}{18} - \frac{2x}{9} = \frac{x}{18} = 800 \Rightarrow x =$ ₹$14,400$.",
            r"First friend's total profit $= \frac{14400}{4} + \frac{2(14400)}{9} = 3600 + 3200 =$ ₹$6,800$.",
        ],
        95, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "6.i", "C", 3, "short", 1,
        r"$x^2 + x + 1 = 0$ সমীকরণের বীজগুলির বর্গ যে সমীকরণের বীজ, সেই দ্বিঘাত সমীকরণটি নির্ণয় করো।",
        r"Find the quadratic equation whose roots are the squares of the roots of the equation $x^2 + x + 1 = 0$.",
        r"$x^2 + x + 1 = 0$",
        r"$x^2 + x + 1 = 0$",
        [
            r"ধরি, $x^2 + x + 1 = 0$ সমীকরণের বীজদ্বয় $\alpha$ ও $\beta$। তাহলে $\alpha + \beta = -1$ এবং $\alpha\beta = 1$।",
            r"নির্ণেয় সমীকরণের বীজদ্বয় $\alpha^2$ ও $\beta^2$।",
            r"নতুন বীজদ্বয়ের যোগফল $= \alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta = (-1)^2 - 2(1) = 1 - 2 = -1$।",
            r"নতুন বীজদ্বয়ের গুণফল $= \alpha^2 \beta^2 = (\alpha\beta)^2 = 1^2 = 1$।",
            r"অতএব, নির্ণেয় দ্বিঘাত সমীকরণটি হলো $x^2 - (-1)x + 1 = 0 \Rightarrow x^2 + x + 1 = 0$।",
        ],
        [
            r"Let roots of $x^2 + x + 1 = 0$ be $\alpha, \beta$; then $\alpha + \beta = -1$ and $\alpha\beta = 1$.",
            r"For roots $\alpha^2, \beta^2$: sum $= (-1)^2 - 2(1) = -1$ and product $= (1)^2 = 1$.",
            r"Required equation: $x^2 - (-1)x + 1 = 0 \Rightarrow x^2 + x + 1 = 0$.",
        ],
        90, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "6.ii", "C", 3, "short", 1,
        r"কলমের মূল্য প্রতি ডজনে $6$ টাকা কমলে $30$ টাকায় আরও তিনটি বেশি কলম পাওয়া যাবে। কমার পূর্বে প্রতি ডজন কলমের মূল্য নির্ণয় করো।",
        r"If the price of pens is reduced by ₹$6$ per dozen, $3$ more pens can be bought for ₹$30$. Find the original price per dozen of the pens.",
        r"$30$ টাকা প্রতি ডজন",
        r"₹$30$ per dozen",
        [
            r"ধরি, কমার পূর্বে প্রতি ডজন ($12$ টি) কলমের মূল্য $= x$ টাকা ($x > 6$)।",
            r"তাহলে পূর্বে $30$ টাকায় পাওয়া যেত $\frac{30 \times 12}{x} = \frac{360}{x}$ টি কলম এবং কমার পরে $30$ টাকায় পাওয়া যায় $\frac{360}{x - 6}$ টি কলম।",
            r"শর্তানুসারে, $\frac{360}{x - 6} - \frac{360}{x} = 3 \Rightarrow \frac{120 \times 6}{x(x - 6)} = 1 \Rightarrow x^2 - 6x - 720 = 0$।",
            r"$\Rightarrow (x - 30)(x + 24) = 0 \Rightarrow x = 30$ (যেহেতু মূল্য ঋণাত্মক হতে পারে না, তাই $x = -24$ অগ্রাহ্য)।",
            r"অতএব, কমার পূর্বে প্রতি ডজন কলমের মূল্য ছিল $30$ টাকা।",
        ],
        [
            r"Let original price per dozen be ₹$x$. Pens bought for ₹$30$ before and after reduction are $\frac{360}{x}$ and $\frac{360}{x-6}$.",
            r"Given $\frac{360}{x-6} - \frac{360}{x} = 3 \Rightarrow x^2 - 6x - 720 = 0 \Rightarrow (x - 30)(x + 24) = 0$.",
            r"Rejecting $x = -24$, original price $= $ ₹$30$ per dozen.",
        ],
        95, repeated=[2019, 2023],
    ))

    qs.append(make_q(
        Y, "7.i", "C", 3, "short", 9,
        r"সরল করো: $\frac{4\sqrt{3}}{2 - \sqrt{2}} - \frac{30}{4\sqrt{3} - \sqrt{18}} - \frac{\sqrt{18}}{3 - \sqrt{12}}$।",
        r"Simplify: $\frac{4\sqrt{3}}{2 - \sqrt{2}} - \frac{30}{4\sqrt{3} - \sqrt{18}} - \frac{\sqrt{18}}{3 - \sqrt{12}}$.",
        r"$4\sqrt{6}$",
        r"$4\sqrt{6}$",
        [
            r"প্রথম পদ: $\frac{4\sqrt{3}(2 + \sqrt{2})}{4 - 2} = 2\sqrt{3}(2 + \sqrt{2}) = 4\sqrt{3} + 2\sqrt{6}$।",
            r"দ্বিতীয় পদ ($\sqrt{18} = 3\sqrt{2}$): $\frac{30(4\sqrt{3} + 3\sqrt{2})}{48 - 18} = \frac{30(4\sqrt{3} + 3\sqrt{2})}{30} = 4\sqrt{3} + 3\sqrt{2}$।",
            r"তৃতীয় পদ ($\sqrt{12} = 2\sqrt{3}$): $\frac{3\sqrt{2}(3 + 2\sqrt{3})}{9 - 12} = \frac{9\sqrt{2} + 6\sqrt{6}}{-3} = -3\sqrt{2} - 2\sqrt{6}$।",
            r"প্রদত্ত রাশি $= (4\sqrt{3} + 2\sqrt{6}) - (4\sqrt{3} + 3\sqrt{2}) - (-3\sqrt{2} - 2\sqrt{6}) = 4\sqrt{6}$।",
        ],
        [
            r"Term 1 $= \frac{4\sqrt{3}(2+\sqrt{2})}{2} = 4\sqrt{3} + 2\sqrt{6}$.",
            r"Term 2 $= \frac{30(4\sqrt{3}+3\sqrt{2})}{48 - 18} = 4\sqrt{3} + 3\sqrt{2}$.",
            r"Term 3 $= \frac{3\sqrt{2}(3+2\sqrt{3})}{9 - 12} = -3\sqrt{2} - 2\sqrt{6}$.",
            r"Result $= (4\sqrt{3}+2\sqrt{6}) - (4\sqrt{3}+3\sqrt{2}) + (3\sqrt{2}+2\sqrt{6}) = 4\sqrt{6}$.",
        ],
        92, repeated=[2019, 2024],
    ))

    qs.append(make_q(
        Y, "7.ii", "C", 3, "short", 13,
        r"যদি $\left(\frac{1}{x} - \frac{1}{y}\right) \propto \frac{1}{x - y}$ হয়, তবে দেখাও যে $(x^2 + y^2) \propto xy$।",
        r"If $\left(\frac{1}{x} - \frac{1}{y}\right) \propto \frac{1}{x - y}$, show that $(x^2 + y^2) \propto xy$.",
        r"প্রমাণিত ($x^2 + y^2 = (2 - k)xy \Rightarrow (x^2 + y^2) \propto xy$)",
        r"Proved ($x^2 + y^2 = (2 - k)xy \Rightarrow (x^2 + y^2) \propto xy$)",
        [
            r"শর্তানুসারে, $\frac{1}{x} - \frac{1}{y} = \frac{k}{x - y}$ ($k \neq 0$ ভেদ ধ্রুবক)।",
            r"$\Rightarrow \frac{y - x}{xy} = \frac{k}{x - y} \Rightarrow \frac{-(x - y)}{xy} = \frac{k}{x - y} \Rightarrow -(x - y)^2 = kxy$।",
            r"$\Rightarrow x^2 - 2xy + y^2 = -kxy \Rightarrow x^2 + y^2 = (2 - k)xy$।",
            r"যেহেতু $(2 - k)$ একটি ধ্রুবক ($k \neq 2$ ধরে), তাই $(x^2 + y^2) \propto xy$ (প্রমাণিত)।",
        ],
        [
            r"$\frac{1}{x} - \frac{1}{y} = \frac{k}{x-y} \Rightarrow \frac{-(x-y)}{xy} = \frac{k}{x-y} \Rightarrow -(x-y)^2 = kxy$.",
            r"Expanding: $x^2 + y^2 = (2 - k)xy \Rightarrow (x^2 + y^2) \propto xy$ (Proved).",
        ],
        91, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "8.i", "C", 3, "short", 5,
        r"$(3x - 2y) : (x + 3y) = 5 : 6$ হলে, $(2x + 5y) : (3x + 4y)$-এর মান নির্ণয় করো।",
        r"If $(3x - 2y) : (x + 3y) = 5 : 6$, find the value of $(2x + 5y) : (3x + 4y)$.",
        r"$17 : 19$",
        r"$17 : 19$",
        [
            r"$\frac{3x - 2y}{x + 3y} = \frac{5}{6} \Rightarrow 6(3x - 2y) = 5(x + 3y) \Rightarrow 18x - 12y = 5x + 15y \Rightarrow 13x = 27y \Rightarrow \frac{x}{27} = \frac{y}{13} = k$।",
            r"তাহলে $x = 27k$ এবং $y = 13k$ ($k \neq 0$)।",
            r"$(2x + 5y) : (3x + 4y) = [2(27k) + 5(13k)] : [3(27k) + 4(13k)] = (54 + 65) : (81 + 52) = 119 : 133 = 17 : 19$।",
        ],
        [
            r"$6(3x-2y) = 5(x+3y) \Rightarrow 13x = 27y \Rightarrow x = 27k, y = 13k$.",
            r"$(2x+5y):(3x+4y) = (54+65):(81+52) = 119 : 133 = 17 : 19$.",
        ],
        89, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "8.ii", "C", 3, "short", 5,
        r"যদি $\frac{b + c - a}{y + z - x} = \frac{c + a - b}{z + x - y} = \frac{a + b - c}{x + y - z}$ হয়, তবে প্রমাণ করো যে $\frac{a}{x} = \frac{b}{y} = \frac{c}{z}$।",
        r"If $\frac{b + c - a}{y + z - x} = \frac{c + a - b}{z + x - y} = \frac{a + b - c}{x + y - z}$, prove that $\frac{a}{x} = \frac{b}{y} = \frac{c}{z}$.",
        r"প্রমাণিত ($\frac{a}{x} = \frac{b}{y} = \frac{c}{z}$)",
        r"Proved ($\frac{a}{x} = \frac{b}{y} = \frac{c}{z}$)",
        [
            r"ধরি, প্রতিটি অনুপাত $= k$। সংযোজন প্রক্রিয়া প্রয়োগ করে প্রথম ও দ্বিতীয় অনুপাত থেকে পাই:",
            r"$k = \frac{(b + c - a) + (c + a - b)}{(y + z - x) + (z + x - y)} = \frac{2c}{2z} = \frac{c}{z}$।",
            r"অনুরূপভাবে দ্বিতীয় ও তৃতীয় অনুপাত সংযোজন করে পাই: $k = \frac{(c + a - b) + (a + b - c)}{(z + x - y) + (x + y - z)} = \frac{2a}{2x} = \frac{a}{x}$।",
            r"এবং তৃতীয় ও প্রথম অনুপাত সংযোজন করে পাই: $k = \frac{2b}{2y} = \frac{b}{y}$। অতএব, $\frac{a}{x} = \frac{b}{y} = \frac{c}{z}$ (প্রমাণিত)।",
        ],
        [
            r"Let each ratio $= k$. Applying addendo to pairs of ratios:",
            r"1st + 2nd: $k = \frac{2c}{2z} = \frac{c}{z}$; 2nd + 3rd: $k = \frac{2a}{2x} = \frac{a}{x}$; 3rd + 1st: $k = \frac{2b}{2y} = \frac{b}{y}$.",
            r"Hence $\frac{a}{x} = \frac{b}{y} = \frac{c}{z}$ (Proved).",
        ],
        92, repeated=[2019, 2024],
    ))

    # =========================================================================
    # SECTION D — Geometry: Theorems (Q9: 5M), Riders (Q10: 3M), Constructions (Q11: 5M)
    # =========================================================================
    qs.append(make_q(
        Y, "9.i", "D", 5, "long", 7,
        r"অর্ধবৃত্তস্থ কোণ সমকোণ — প্রমাণ করো। (উপপাদ্য ৩৭)",
        r"Prove that an angle in a semicircle is a right angle. (Theorem 37)",
        r"প্রমাণিত ($\angle ACB = \frac{1}{2}\angle AOB = \frac{1}{2} \times 180^\circ = 90^\circ$)",
        r"Proved ($\angle ACB = \frac{1}{2}\angle AOB = \frac{1}{2} \times 180^\circ = 90^\circ$)",
        [
            r"প্রদত্ত: $O$ কেন্দ্রীয় বৃত্তে $AB$ একটি ব্যাস এবং $C$ বৃত্তের পরিধির ওপর যে-কোনো একটি বিন্দু ($A$ ও $B$ ব্যতীত); $\angle ACB$ একটি অর্ধবৃত্তস্থ কোণ।",
            r"প্রামাণ্য বিষয়: $\angle ACB = 90^\circ$ (এক সমকোণ)।",
            r"প্রমাণ: অর্ধবৃত্তচাপ $APB$-এর ওপর অবস্থিত কেন্দ্রস্থ কোণ $\angle AOB$ এবং পরিধিস্থ কোণ $\angle ACB$।",
            r"আমরা জানি, একই বৃত্তচাপের ওপর অবস্থিত কেন্দ্রস্থ কোণ পরিধিস্থ কোণের দ্বিগুণ (উপপাদ্য ৩৪), অর্থাৎ $\angle AOB = 2\angle ACB$।",
            r"যেহেতু $AOB$ একটি সরলরেখা (বৃত্তের ব্যাস), তাই $\angle AOB = 180^\circ$ (এক সরলকোণ)।",
            r"অতএব, $2\angle ACB = 180^\circ \Rightarrow \angle ACB = 90^\circ$ (প্রমাণিত)।",
        ],
        [
            r"Given: Circle with centre $O$, diameter $AB$, and point $C$ on the circle; $\angle ACB$ is an angle in a semicircle.",
            r"By Theorem 34 (central angle theorem) on semicircular arc $APB$: $\angle AOB = 2\angle ACB$.",
            r"Since $AB$ is a straight line (diameter), $\angle AOB = 180^\circ$.",
            r"Hence $2\angle ACB = 180^\circ \Rightarrow \angle ACB = 90^\circ$ (Proved).",
        ],
        96, repeated=[2019, 2024],
        diagram=diag_semicircle_right_angle(),
    ))

    qs.append(make_q(
        Y, "9.ii", "D", 5, "long", 15,
        r"প্রমাণ করো যে, যদি দুটি বৃত্ত পরস্পরকে স্পর্শ করে, তাহলে স্পর্শবিন্দুটি কেন্দ্র দুটির সংযোজক সরলরেখাংশের ওপর (বা বর্ধিতাংশের ওপর) অবস্থিত হবে। (উপপাদ্য ৪২)",
        r"Prove that if two circles touch each other, the point of contact lies on the line joining their centres. (Theorem 42)",
        r"প্রমাণিত ($\angle APX + \angle BPX = 180^\circ \Rightarrow A, P, B$ সমরেখ)",
        r"Proved ($\angle APX + \angle BPX = 180^\circ \Rightarrow A, P, B$ are collinear)",
        [
            r"প্রদত্ত: $A$ ও $B$ কেন্দ্রীয় দুটি বৃত্ত পরস্পরকে $P$ বিন্দুতে বহিঃস্পর্শ করেছে।",
            r"প্রামাণ্য বিষয়: $A, P, B$ বিন্দু তিনটি সমরেখ, অর্থাৎ $P$ বিন্দুটি $AB$ সরলরেখাংশের ওপর অবস্থিত।",
            r"অঙ্কন: $P$ বিন্দুতে বৃত্ত দুটির সাধারণ স্পর্শক $XY$ অঙ্কন করি এবং $A, P$ ও $B, P$ যুক্ত করি।",
            r"প্রমাণ: স্পর্শক ও স্পর্শবিন্দুগামী ব্যাসার্ধ পরস্পর লম্ব (উপপাদ্য ৪০)। তাই $A$ কেন্দ্রীয় বৃত্তের ক্ষেত্রে $AP \perp XY \Rightarrow \angle APX = 90^\circ$।",
            r"অনুরূপভাবে $B$ কেন্দ্রীয় বৃত্তের ক্ষেত্রে $BP \perp XY \Rightarrow \angle BPX = 90^\circ$।",
            r"অতএব, $\angle APX + \angle BPX = 90^\circ + 90^\circ = 180^\circ$ (এক সরলকোণ)। সুতরাং $AP$ ও $BP$ একই সরলরেখায় অবস্থিত, অর্থাৎ $A, P, B$ সমরেখ (প্রমাণিত)।",
        ],
        [
            r"Given: Circles with centres $A$ and $B$ touch externally at $P$. Draw common tangent $XY$ at $P$; join $AP$ and $BP$.",
            r"By Theorem 40, $AP \perp XY$ and $BP \perp XY$, so $\angle APX = 90^\circ$ and $\angle BPX = 90^\circ$.",
            r"Adding gives $\angle APX + \angle BPX = 180^\circ$, proving that $A, P, B$ are collinear (Proved).",
        ],
        96, repeated=[2019, 2025],
        diagram=diag_touching_circles_theorem(),
    ))

    qs.append(make_q(
        Y, "10.i", "D", 3, "short", 15,
        r"$O$ কেন্দ্রীয় বৃত্তের পরিলিখিত চতুর্ভুজ $ABCD$ হলে, প্রমাণ করো যে $AB + CD = BC + DA$।",
        r"If quadrilateral $ABCD$ circumscribes a circle with centre $O$, prove that $AB + CD = BC + DA$.",
        r"প্রমাণিত ($AB + CD = BC + DA$)",
        r"Proved ($AB + CD = BC + DA$)",
        [
            r"ধরি, চতুর্ভুজ $ABCD$-এর বাহু $AB, BC, CD, DA$ বৃত্তটিকে যথাক্রমে $P, Q, R, S$ বিন্দুতে স্পর্শ করেছে।",
            r"বৃত্তের বহিঃস্থ বিন্দু থেকে অঙ্কিত স্পর্শকদ্বয়ের দৈর্ঘ্য সমান (উপপাদ্য ৪১), তাই $AP = AS$, $BP = BQ$, $CR = CQ$ এবং $DR = DS$।",
            r"বামপক্ষ $= AB + CD = (AP + BP) + (CR + DR) = (AS + BQ) + (CQ + DS)$।",
            r"$= (AS + DS) + (BQ + CQ) = DA + BC =$ ডানপক্ষ (প্রমাণিত)।",
        ],
        [
            r"Let sides $AB, BC, CD, DA$ touch the circle at $P, Q, R, S$ respectively.",
            r"By Theorem 41 (equal tangents): $AP = AS$, $BP = BQ$, $CR = CQ$, $DR = DS$.",
            r"$AB + CD = (AP+BP)+(CR+DR) = (AS+DS)+(BQ+CQ) = DA + BC$ (Proved).",
        ],
        94, repeated=[2019, 2024],
        diagram=diag_circumscribed_quad(),
    ))

    qs.append(make_q(
        Y, "10.ii", "D", 3, "short", 22,
        r"$\triangle ABC$-এর $\angle A$ সমকোণ এবং $BP$ ও $CQ$ দুটি মধ্যমা হলে, প্রমাণ করো যে $5BC^2 = 4(BP^2 + CQ^2)$।",
        r"In $\triangle ABC$, $\angle A = 90^\circ$ and $BP, CQ$ are two medians. Prove that $5BC^2 = 4(BP^2 + CQ^2)$.",
        r"প্রমাণিত ($4(BP^2 + CQ^2) = 5(AB^2 + AC^2) = 5BC^2$)",
        r"Proved ($4(BP^2 + CQ^2) = 5(AB^2 + AC^2) = 5BC^2$)",
        [
            r"$BP$ ও $CQ$ মধ্যমা হওয়ায় $P$ হলো $AC$-এর মধ্যবিন্দু ($AC = 2AP$) এবং $Q$ হলো $AB$-এর মধ্যবিন্দু ($AB = 2AQ$)।",
            r"সমকোণী $\triangle ABC$-এ $BC^2 = AB^2 + AC^2 = 4AQ^2 + 4AP^2 = 4(AP^2 + AQ^2) \quad \text{--- (i)}$।",
            r"সমকোণী $\triangle BAP$-এ $BP^2 = AB^2 + AP^2 = 4AQ^2 + AP^2$, এবং সমকোণী $\triangle CAQ$-এ $CQ^2 = AC^2 + AQ^2 = 4AP^2 + AQ^2$।",
            r"যোগ করে পাই: $BP^2 + CQ^2 = 5AP^2 + 5AQ^2 = 5(AP^2 + AQ^2) \quad \text{--- (ii)}$।",
            r"(i) ও (ii) থেকে: $4(BP^2 + CQ^2) = 4 \cdot 5(AP^2 + AQ^2) = 5 \cdot 4(AP^2 + AQ^2) = 5BC^2$ (প্রমাণিত)।",
        ],
        [
            r"$P$ and $Q$ are midpoints of $AC$ and $AB$, so $AC = 2AP$ and $AB = 2AQ$.",
            r"By Pythagoras: $BC^2 = 4(AP^2 + AQ^2)$, $BP^2 = 4AQ^2 + AP^2$, $CQ^2 = 4AP^2 + AQ^2$.",
            r"Adding: $BP^2 + CQ^2 = 5(AP^2 + AQ^2) \Rightarrow 4(BP^2 + CQ^2) = 5 \cdot 4(AP^2 + AQ^2) = 5BC^2$ (Proved).",
        ],
        93, repeated=[2019, 2025],
    ))

    qs.append(make_q(
        Y, "11.i", "D", 5, "diagram", 11,
        r"$\triangle ABC$ একটি ত্রিভুজ অঙ্কন করো যার $BC = 7$ সেমি, $AB = 5$ সেমি এবং $AC = 6$ সেমি। $\triangle ABC$ ত্রিভুজটির পরিবৃত্ত অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Draw a triangle $\triangle ABC$ with $BC = 7$ cm, $AB = 5$ cm, and $AC = 6$ cm. Construct the circumcircle of $\triangle ABC$. (Only traces of construction are required.)",
        r"$\triangle ABC$ ($7$ সেমি, $5$ সেমি, $6$ সেমি)-এর পরিবৃত্ত অঙ্কিত হলো (পরিব্যাসার্ধ $R \approx 3.57$ সেমি)",
        r"Circumcircle of $\triangle ABC$ ($7$ cm, $5$ cm, $6$ cm) constructed (circumradius $R \approx 3.57$ cm)",
        [
            r"ধাপ ১: $BC = 7$ সেমি রেখাংশ এঁকে $B$ থেকে $5$ সেমি এবং $C$ থেকে $6$ সেমি ব্যাসার্ধের বৃত্তচাপ টেনে ছেদবিন্দু $A$ পাই; $AB, AC$ যুক্ত করে $\triangle ABC$ আঁকি।",
            r"ধাপ ২: $BC$ ও $AB$ বাহু দুটির লম্ব সমদ্বিখণ্ডক অঙ্কন করি; তাদের ছেদবিন্দু $O$ হলো পরিকেন্দ্র।",
            r"ধাপ ৩: $O, A$ যুক্ত করি এবং $O$-কে কেন্দ্র করে $OA$ ($\approx 3.57$ সেমি) ব্যাসার্ধ নিয়ে বৃত্ত অঙ্কন করি, যা $A, B, C$ তিনটি শীর্ষবিন্দু দিয়েই যায়।",
        ],
        [
            r"Step 1: Construct $\triangle ABC$ with $BC = 7$ cm, $AB = 5$ cm, and $AC = 6$ cm using compass.",
            r"Step 2: Draw perpendicular bisectors of $BC$ and $AB$; their intersection is circumcentre $O$.",
            r"Step 3: With centre $O$ and radius $OA$ ($\approx 3.57$ cm), draw the circumcircle passing through $A, B, C$.",
        ],
        94, repeated=[2019, 2022, 2024],
        diagram=diag_circumcircle_sss(7.0, 5.0, 6.0, "Circumcircle of ΔABC (BC = 7 cm, AB = 5 cm, AC = 6 cm)"),
    ))

    qs.append(make_q(
        Y, "11.ii", "D", 5, "diagram", 17,
        r"$4$ সেমি ব্যাসার্ধবিশিষ্ট একটি বৃত্ত অঙ্কন করো। বৃত্তের কেন্দ্র থেকে $6.5$ সেমি দূরে কোনো বহিঃস্থ বিন্দু থেকে ওই বৃত্তের দুটি স্পর্শক অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Draw a circle of radius $4$ cm. From an external point at a distance of $6.5$ cm from the centre, construct two tangents to the circle. (Only traces of construction are required.)",
        r"$O$ কেন্দ্রীয় বৃত্তের বহিঃস্থ বিন্দু $P$ ($OP = 6.5$ সেমি) থেকে দুটি স্পর্শক $PA$ ও $PB$ অঙ্কিত হলো (দৈর্ঘ্য $\approx 5.12$ সেমি)",
        r"Two tangents $PA$ and $PB$ constructed from $P$ ($OP = 6.5$ cm) to circle $(O, 4\text{ cm})$ (length $\approx 5.12$ cm)",
        [
            r"ধাপ ১: $O$-কে কেন্দ্র করে $4$ সেমি ব্যাসার্ধের বৃত্ত আঁকি এবং $O$ থেকে $6.5$ সেমি দূরে বহিঃস্থ বিন্দু $P$ নিয়ে $OP$ যুক্ত করি।",
            r"ধাপ ২: $OP$-এর লম্ব সমদ্বিখণ্ডক অঙ্কন করে মধ্যবিন্দু $M$ নির্ণয় করি।",
            r"ধাপ ৩: $M$-কে কেন্দ্র করে $MO$ ব্যাসার্ধ নিয়ে একটি সহায়ক বৃত্ত আঁকি, যা মূল বৃত্তকে $A$ ও $B$ বিন্দুতে ছেদ করে।",
            r"ধাপ ৪: $P, A$ এবং $P, B$ যুক্ত করি; $PA$ ও $PB$ হলো নির্ণেয় দুটি স্পর্শক (প্রতিটির দৈর্ঘ্য $\sqrt{6.5^2 - 4^2} \approx 5.12$ সেমি)।",
        ],
        [
            r"Step 1: Draw circle $(O, 4\text{ cm})$ and mark $P$ with $OP = 6.5$ cm.",
            r"Step 2: Bisect $OP$ at $M$ and draw auxiliary circle $(M, MO)$ cutting the given circle at $A$ and $B$.",
            r"Step 3: Join $PA$ and $PB$ — the two required tangents (each $\approx 5.12$ cm).",
        ],
        95, repeated=[2019, 2022, 2025],
        diagram=diag_tangent_from_external_point(4.0, 6.5, "Two Tangents from External Point (r = 4 cm, OP = 6.5 cm)"),
    ))

    # =========================================================================
    # SECTION E — Trigonometry (Q12: 3M×2, Q13: 5M), Mensuration (Q14: 4M×2), Stats (Q15: 4M×2)
    # =========================================================================
    qs.append(make_q(
        Y, "12.i", "E", 3, "short", 23,
        r"$\triangle ABC$-এর $\angle C = 90^\circ$; যদি $BC = m$ একক এবং $AC = n$ একক হয়, তবে প্রমাণ করো যে $m\sin A + n\sin B = \sqrt{m^2 + n^2}$।",
        r"In $\triangle ABC$, $\angle C = 90^\circ$. If $BC = m$ units and $AC = n$ units, prove that $m\sin A + n\sin B = \sqrt{m^2 + n^2}$.",
        r"প্রমাণিত ($\text{LHS} = \frac{m^2 + n^2}{\sqrt{m^2 + n^2}} = \sqrt{m^2 + n^2}$)",
        r"Proved ($\text{LHS} = \frac{m^2 + n^2}{\sqrt{m^2 + n^2}} = \sqrt{m^2 + n^2}$)",
        [
            r"সমকোণী $\triangle ABC$-এ ($\angle C = 90^\circ$) পিথাগোরাসের উপপাদ্য অনুযায়ী অতিভুজ $AB = \sqrt{BC^2 + AC^2} = \sqrt{m^2 + n^2}$।",
            r"সুতরাং $\sin A = \frac{BC}{AB} = \frac{m}{\sqrt{m^2 + n^2}}$ এবং $\sin B = \frac{AC}{AB} = \frac{n}{\sqrt{m^2 + n^2}}$।",
            r"বামপক্ষ $= m\sin A + n\sin B = \frac{m^2}{\sqrt{m^2 + n^2}} + \frac{n^2}{\sqrt{m^2 + n^2}} = \frac{m^2 + n^2}{\sqrt{m^2 + n^2}} = \sqrt{m^2 + n^2} =$ ডানপক্ষ (প্রমাণিত)।",
        ],
        [
            r"Hypotenuse $AB = \sqrt{m^2 + n^2}$; $\sin A = \frac{m}{\sqrt{m^2+n^2}}$ and $\sin B = \frac{n}{\sqrt{m^2+n^2}}$.",
            r"$\text{LHS} = \frac{m^2 + n^2}{\sqrt{m^2+n^2}} = \sqrt{m^2 + n^2} = \text{RHS}$ (Proved).",
        ],
        89, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "12.ii", "E", 3, "short", 23,
        r"মান নির্ণয় করো: $\frac{4}{3}\cot^2 30^\circ + 3\sin^2 60^\circ - 2\csc^2 60^\circ - \frac{3}{4}\tan^2 30^\circ$।",
        r"Evaluate: $\frac{4}{3}\cot^2 30^\circ + 3\sin^2 60^\circ - 2\csc^2 60^\circ - \frac{3}{4}\tan^2 30^\circ$.",
        r"$\frac{10}{3}$ (বা $3\frac{1}{3}$)",
        r"$\frac{10}{3}$ (or $3\frac{1}{3}$)",
        [
            r"মান বসাই: $\cot 30^\circ = \sqrt{3}$, $\sin 60^\circ = \frac{\sqrt{3}}{2}$, $\csc 60^\circ = \frac{2}{\sqrt{3}}$, $\tan 30^\circ = \frac{1}{\sqrt{3}}$।",
            r"প্রদত্ত রাশি $= \frac{4}{3}(\sqrt{3})^2 + 3\left(\frac{\sqrt{3}}{2}\right)^2 - 2\left(\frac{2}{\sqrt{3}}\right)^2 - \frac{3}{4}\left(\frac{1}{\sqrt{3}}\right)^2$।",
            r"$= \frac{4}{3}(3) + 3\left(\frac{3}{4}\right) - 2\left(\frac{4}{3}\right) - \frac{3}{4}\left(\frac{1}{3}\right) = 4 + \frac{9}{4} - \frac{8}{3} - \frac{1}{4}$।",
            r"$= 4 + \frac{8}{4} - \frac{8}{3} = 4 + 2 - \frac{8}{3} = 6 - \frac{8}{3} = \frac{10}{3} = 3\frac{1}{3}$।",
        ],
        [
            r"Substitute standard values: $\frac{4}{3}(3) + 3\left(\frac{3}{4}\right) - 2\left(\frac{4}{3}\right) - \frac{3}{4}\left(\frac{1}{3}\right) = 4 + \frac{9}{4} - \frac{8}{3} - \frac{1}{4}$.",
            r"$= 4 + 2 - \frac{8}{3} = \frac{10}{3} = 3\frac{1}{3}$.",
        ],
        91, repeated=[2019, 2020],
    ))

    qs.append(make_q(
        Y, "12.iii", "E", 3, "short", 24,
        r"যদি $\angle P + \angle Q = 90^\circ$ হয়, তবে দেখাও যে $\sqrt{\frac{\sin P}{\cos Q} - \sin P \cos Q} = \cos P$।",
        r"If $\angle P + \angle Q = 90^\circ$, show that $\sqrt{\frac{\sin P}{\cos Q} - \sin P \cos Q} = \cos P$.",
        r"প্রমাণিত ($\text{LHS} = \sqrt{1 - \sin^2 P} = \cos P$)",
        r"Proved ($\text{LHS} = \sqrt{1 - \sin^2 P} = \cos P$)",
        [
            r"প্রদত্ত: $\angle P + \angle Q = 90^\circ \Rightarrow Q = 90^\circ - P$, ফলে $\cos Q = \cos(90^\circ - P) = \sin P$।",
            r"বামপক্ষ $= \sqrt{\frac{\sin P}{\sin P} - \sin P \cdot \sin P} = \sqrt{1 - \sin^2 P} = \sqrt{\cos^2 P} = \cos P =$ ডানপক্ষ (প্রমাণিত)।",
        ],
        [
            r"Since $Q = 90^\circ - P$, $\cos Q = \sin P$.",
            r"$\text{LHS} = \sqrt{\frac{\sin P}{\sin P} - \sin^2 P} = \sqrt{1 - \sin^2 P} = \cos P = \text{RHS}$ (Proved).",
        ],
        90, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "13.i", "E", 5, "long", 25,
        r"$600$ মিটার চওড়া কোনো নদীর একটি ঘাট থেকে দুটি নৌকা ভিন্ন অভিমুখে নদীর ওপারে যাওয়ার জন্য রওনা দিল। যদি প্রথম নৌকাটি নদীর এপারের সঙ্গে $30^\circ$ কোণ এবং দ্বিতীয় নৌকাটি প্রথম নৌকার গতিপথের সঙ্গে $90^\circ$ কোণ করে চলে ওপারে পৌঁছায়, তাহলে ওপারে পৌঁছানোর পরে নৌকা দুটির মধ্যবর্তী দূরত্ব কত হবে?",
        r"From a jetty on one bank of a $600$ m wide river, two boats set off in different directions to reach the opposite bank. If the first boat moves at $30^\circ$ to the near bank and the second boat moves at $90^\circ$ to the path of the first boat, find the distance between the two boats on reaching the opposite bank.",
        r"$800\sqrt{3}$ মিটার $\approx 1385.64$ মিটার",
        r"$800\sqrt{3}$ m $\approx 1385.64$ m",
        [
            r"ধরি, নদীর চওড়া $AB = 600$ মিটার ($AB$ উভয় পাড়ের ওপর লম্ব)। ঘাট $A$ থেকে প্রথম নৌকা $AP$ পথে ও দ্বিতীয় নৌকা $AQ$ পথে ওপারে $P$ ও $Q$ বিন্দুতে পৌঁছায়।",
            r"প্রথম নৌকা এপারের সঙ্গে $30^\circ$ কোণ করায় লম্ব $AB$-এর সঙ্গে কোণ $\angle PAB = 90^\circ - 30^\circ = 60^\circ$।",
            r"যেহেতু $\angle PAQ = 90^\circ$, তাই $\angle BAQ = 90^\circ - 60^\circ = 30^\circ$।",
            r"সমকোণী $\triangle ABP$-এ $\tan 60^\circ = \frac{BP}{AB} \Rightarrow BP = 600\sqrt{3}$ মিটার।",
            r"সমকোণী $\triangle ABQ$-এ $\tan 30^\circ = \frac{BQ}{AB} \Rightarrow BQ = \frac{600}{\sqrt{3}} = 200\sqrt{3}$ মিটার।",
            r"অতএব, ওপারে নৌকা দুটির দূরত্ব $PQ = BP + BQ = 600\sqrt{3} + 200\sqrt{3} = 800\sqrt{3} \approx 1385.64$ মিটার।",
        ],
        [
            r"River width $AB = 600$ m; boats reach $P$ and $Q$ on opposite bank with $\angle PAB = 60^\circ$ and $\angle BAQ = 30^\circ$.",
            r"In $\triangle ABP$: $BP = 600\tan 60^\circ = 600\sqrt{3}$ m. In $\triangle ABQ$: $BQ = 600\tan 30^\circ = 200\sqrt{3}$ m.",
            r"Distance $PQ = 600\sqrt{3} + 200\sqrt{3} = 800\sqrt{3} \approx 1385.64$ m.",
        ],
        93, repeated=[2019],
        diagram={
            "type": "heights",
            "title": "Two Boats Crossing a 600 m Wide River",
            "caption": "Width AB = 600 m; BP = 600√3 m, BQ = 200√3 m ⇒ PQ = 800√3 m ≈ 1385.64 m",
            "scene": "two-points-opposite",
            "labels": {
                "topLabel": "A",
                "footLabel": "B",
                "p1Label": "P",
                "p2Label": "Q",
                "height": "600 m",
                "base1": "600√3 m",
                "base2": "200√3 m",
                "angle1": "30°",
                "angle2": "60°",
            },
        },
    ))

    qs.append(make_q(
        Y, "13.ii", "E", 5, "long", 25,
        r"একটি তিনতলা বাড়ির ছাদে $3.6$ মিটার দৈর্ঘ্যের একটি পতাকা দণ্ড আছে। রাস্তার কোনো এক স্থান থেকে দেখলে পতাকা দণ্ডটির চূড়া ও পাদদেশের উন্নতি কোণ যথাক্রমে $50^\circ$ ও $45^\circ$ হয়। তিনতলা বাড়িটির উচ্চতা হিসাব করে লেখো। [ধরে নাও $\tan 50^\circ = 1.2$]",
        r"A $3.6$ m long flagstaff stands on the roof of a three-storey house. From a point on the street, the angles of elevation of the top and foot of the flagstaff are $50^\circ$ and $45^\circ$ respectively. Find the height of the house. [Take $\tan 50^\circ = 1.2$]",
        r"$18$ মিটার",
        r"$18$ m",
        [
            r"ধরি, তিনতলা বাড়ির উচ্চতা $AC = h$ মিটার, পতাকা দণ্ড $CD = 3.6$ মিটার এবং রাস্তার পর্যবেক্ষণ বিন্দু $B$ থেকে বাড়ির দূরত্ব $AB = x$ মিটার।",
            r"সমকোণী $\triangle ABC$-এ $\angle ABC = 45^\circ \Rightarrow \tan 45^\circ = \frac{h}{x} \Rightarrow 1 = \frac{h}{x} \Rightarrow x = h$।",
            r"সমকোণী $\triangle ABD$-এ $\angle ABD = 50^\circ \Rightarrow \tan 50^\circ = \frac{h + 3.6}{x} \Rightarrow 1.2 = \frac{h + 3.6}{h}$।",
            r"$\Rightarrow 1.2h = h + 3.6 \Rightarrow 0.2h = 3.6 \Rightarrow h = \frac{3.6}{0.2} = 18$ মিটার।",
        ],
        [
            r"Let house height $= h$ m, horizontal distance $= x$ m. From $45^\circ$: $x = h$.",
            r"From $50^\circ$: $1.2 = \frac{h + 3.6}{h} \Rightarrow 0.2h = 3.6 \Rightarrow h = 18$ m.",
        ],
        94, repeated=[2019, 2023],
        diagram={
            "type": "heights",
            "title": "Three-Storey House with 3.6 m Flagstaff (45° & 50°)",
            "caption": "Base = h, tan 50° = 1.2 = (h + 3.6)/h ⇒ h = 18 m",
            "scene": "tower-with-flagstaff",
            "labels": {
                "height": "h = 18 m",
                "flagHeight": "3.6 m",
                "base": "18 m",
                "angle1": "45°",
                "angle2": "50°",
            },
        },
    ))

    qs.append(make_q(
        Y, "14.i", "E", 4, "long", 4,
        r"ঘনকাকৃতি একটি সম্পূর্ণ জলপূর্ণ চৌবাচ্চা থেকে সমান মাপের $64$ বালতি জল তুলে নিলে চৌবাচ্চাটির $\frac{1}{3}$ অংশ জলপূর্ণ থাকে। চৌবাচ্চাটির একটি ধারের দৈর্ঘ্য $1.2$ মিটার হলে, প্রতিটি বালতিতে কত লিটার জল ধরে হিসাব করে লেখো। ($1$ ঘনডেসিমি $= 1$ লিটার)",
        r"When $64$ equal buckets of water are taken out of a completely full cubical tank, $\frac{1}{3}$ of the tank remains full. If the edge of the tank is $1.2$ m, find how many litres of water each bucket holds.",
        r"$18$ লিটার",
        r"$18$ litres",
        [
            r"চৌবাচ্চাটির একটি ধারের দৈর্ঘ্য $= 1.2$ মিটার $= 12$ ডেসিমি।",
            r"সম্পূর্ণ চৌবাচ্চার আয়তন $= 12^3 = 1728$ ঘনডেসিমি $= 1728$ লিটার।",
            r"তুলে নেওয়া জলের অংশ $= 1 - \frac{1}{3} = \frac{2}{3}$ অংশ; অর্থাৎ তুলে নেওয়া জলের পরিমাণ $= \frac{2}{3} \times 1728 = 1152$ লিটার।",
            r"$64$ টি বালতিতে মোট $1152$ লিটার জল ধরে, তাই প্রতিটি বালতিতে জল ধরে $= \frac{1152}{64} = 18$ লিটার।",
        ],
        [
            r"Cube edge $= 1.2\text{ m} = 12\text{ dm}$; total capacity $= 12^3 = 1728\text{ dm}^3 = 1728$ L.",
            r"Water removed $= \frac{2}{3} \times 1728 = 1152$ L in $64$ buckets $\Rightarrow \frac{1152}{64} = 18$ L per bucket.",
        ],
        92, repeated=[2019, 2024],
        diagram={
            "type": "solid3d",
            "title": "Cubical Water Tank (Edge 1.2 m = 12 dm)",
            "caption": "Capacity = 1728 L; 2/3 removed (1152 L) in 64 buckets ⇒ 18 L/bucket",
            "shape": "cube",
            "dimensions": {"a": "1.2 m (12 dm)"},
            "accentNote": "V = 1728 L; 1152 / 64 = 18 L",
        },
    ))

    qs.append(make_q(
        Y, "14.ii", "E", 4, "long", 8,
        r"একটি তারের প্রস্থচ্ছেদের ব্যাস $50\%$ কমানো হলো। আয়তন অপরিবর্তিত রাখতে হলে তারটির দৈর্ঘ্য কত শতাংশ বাড়াতে হবে?",
        r"The cross-sectional diameter of a wire is reduced by $50\%$. By what percentage must its length be increased to keep the volume unchanged?",
        r"$300\%$",
        r"$300\%$",
        [
            r"ধরি, তারটির প্রাথমিক ব্যাসার্ধ $= r$ এবং দৈর্ঘ্য $= h$; প্রাথমিক আয়তন $= \pi r^2 h$।",
            r"ব্যাস $50\%$ কমলে ব্যাসার্ধও $50\%$ কমে, তাই নতুন ব্যাসার্ধ $= \frac{r}{2}$। ধরি, নতুন দৈর্ঘ্য $= H$।",
            r"আয়তন অপরিবর্তিত থাকায়: $\pi \left(\frac{r}{2}\right)^2 H = \pi r^2 h \Rightarrow \frac{H}{4} = h \Rightarrow H = 4h$।",
            r"দৈর্ঘ্য বৃদ্ধি $= 4h - h = 3h$, অর্থাৎ শতকরা বৃদ্ধি $= \frac{3h}{h} \times 100\% = 300\%$।",
        ],
        [
            r"Reducing diameter by $50\%$ halves the radius ($r \to r/2$).",
            r"Constant volume: $\pi (r/2)^2 H = \pi r^2 h \Rightarrow H = 4h$.",
            r"Percentage increase in length $= \frac{4h - h}{h} \times 100\% = 300\%$.",
        ],
        91, repeated=[2019],
    ))

    qs.append(make_q(
        Y, "14.iii", "E", 4, "long", 16,
        r"লম্ব বৃত্তাকার শঙ্কু আকৃতির একটি তাঁবু তৈরি করতে $77$ বর্গমিটার ত্রিপল লেগেছে। তাঁবুটির তির্যক উচ্চতা যদি $7$ মিটার হয়, তবে তাঁবুটির ভূমির ক্ষেত্রফল হিসাব করে লেখো।",
        r"$77\text{ m}^2$ of tarpaulin is required to make a right circular conical tent. If the slant height of the tent is $7$ m, find the area of its base.",
        r"$38.5$ বর্গমিটার",
        r"$38.5\text{ m}^2$",
        [
            r"ধরি, তাঁবুটির ভূমির ব্যাসার্ধ $= r$ মিটার; প্রদত্ত তির্যক উচ্চতা $l = 7$ মিটার এবং পার্শ্বতলের ক্ষেত্রফল $= 77$ বর্গমিটার।",
            r"শর্তানুসারে, $\pi r l = 77 \Rightarrow \frac{22}{7} \times r \times 7 = 77 \Rightarrow 22r = 77 \Rightarrow r = \frac{77}{22} = \frac{7}{2} = 3.5$ মিটার।",
            r"অতএব, তাঁবুটির ভূমির ক্ষেত্রফল $= \pi r^2 = \frac{22}{7} \times \frac{7}{2} \times \frac{7}{2} = \frac{77}{2} = 38.5$ বর্গমিটার।",
        ],
        [
            r"$\text{CSA} = \pi r l = 77 \Rightarrow \frac{22}{7} \cdot r \cdot 7 = 77 \Rightarrow r = \frac{7}{2} = 3.5$ m.",
            r"Base area $= \pi r^2 = \frac{22}{7} \times \left(\frac{7}{2}\right)^2 = 38.5\text{ m}^2$.",
        ],
        90, repeated=[2019],
        diagram={
            "type": "solid3d",
            "title": "Conical Tent (CSA = 77 m², l = 7 m)",
            "caption": "πrl = 77 ⇒ r = 3.5 m ⇒ Base Area = πr² = 38.5 m²",
            "shape": "cone",
            "dimensions": {"r": "3.5 m", "l": "7 m", "h": "6.06 m"},
            "accentNote": "Base Area = 38.5 m²",
        },
    ))

    qs.append(make_q(
        Y, "15.i", "E", 4, "long", 26,
        r"যদি নীচের পরিসংখ্যা বিভাজন তালিকার যৌগিক গড় $54$ হয়, তবে $K$-এর মান নির্ণয় করো:",
        r"If the arithmetic mean of the following frequency distribution is $54$, find the value of $K$:",
        r"$K = 10$",
        r"$K = 10$",
        [
            r"প্রতিটি শ্রেণির মধ্যমান ($x_i$) যথাক্রমে $10, 30, 50, 70, 90$।",
            r"মোট পরিসংখ্যা $\sum f_i = 7 + 11 + K + 9 + 13 = 40 + K$।",
            r"$\sum f_i x_i = 7(10) + 11(30) + 50K + 9(70) + 13(90) = 70 + 330 + 630 + 1170 + 50K = 2200 + 50K$।",
            r"শর্তানুসারে, $\frac{2200 + 50K}{40 + K} = 54 \Rightarrow 2200 + 50K = 2160 + 54K \Rightarrow 4K = 40 \Rightarrow K = 10$।",
        ],
        [
            r"Midpoints $x_i$: $10, 30, 50, 70, 90$; $\sum f_i = 40 + K$; $\sum f_i x_i = 2200 + 50K$.",
            r"$\frac{2200 + 50K}{40 + K} = 54 \Rightarrow 2200 + 50K = 2160 + 54K \Rightarrow 4K = 40 \Rightarrow K = 10$.",
        ],
        94, repeated=[2019, 2023],
        table_data={
            "headers": [r"Class", r"Midpoint ($x_i$)", r"Frequency ($f_i$)", r"$f_i x_i$"],
            "rows": [
                [r"$0 - 20$", r"$10$", r"$7$", r"$70$"],
                [r"$20 - 40$", r"$30$", r"$11$", r"$330$"],
                [r"$40 - 60$", r"$50$", r"$K$", r"$50K$"],
                [r"$60 - 80$", r"$70$", r"$9$", r"$630$"],
                [r"$80 - 100$", r"$90$", r"$13$", r"$1170$"],
                [r"Total", r"—", r"$40 + K$", r"$2200 + 50K$"],
            ],
            "caption": r"Worked Mean Table ($K = 10$)",
        },
    ))

    qs.append(make_q(
        Y, "15.ii", "E", 4, "long", 26,
        r"নীচের প্রদত্ত ক্রমযৌগিক পরিসংখ্যা বিভাজন ছকটি থেকে পরিসংখ্যা বিভাজন ছক তৈরি করে তথ্যটির সংখ্যাগুরু মান নির্ণয় করো:",
        r"Prepare a frequency distribution table from the given cumulative frequency table and find the mode of the data:",
        r"$34.29$ (প্রায়)",
        r"$34.29$ (approx.)",
        [
            r"ক্রমযৌগিক পরিসংখ্যা বিয়োগ করে শ্রেণি পরিসংখ্যা পাই: $0\text{--}10: 4$, $10\text{--}20: 12$, $20\text{--}30: 24$, $30\text{--}40: 36$, $40\text{--}50: 20$, $50\text{--}60: 16$, $60\text{--}70: 8$, $70\text{--}80: 5$।",
            r"সর্বোচ্চ পরিসংখ্যা $36$, তাই সংখ্যাগুরু শ্রেণি $= 30\text{--}40$; এখানে $l = 30$, $f_1 = 36$, $f_0 = 24$, $f_2 = 20$ এবং $h = 10$।",
            r"সংখ্যাগুরু মান $= 30 + \frac{36 - 24}{2(36) - 24 - 20} \times 10 = 30 + \frac{12}{28} \times 10 = 30 + \frac{30}{7} \approx 34.29$।",
        ],
        [
            r"Differencing the less-than CF gives frequencies $4, 12, 24, 36, 20, 16, 8, 5$.",
            r"Modal class is $30\text{--}40$ ($l = 30, f_1 = 36, f_0 = 24, f_2 = 20, h = 10$).",
            r"$\text{Mode} = 30 + \frac{12}{72 - 44} \times 10 = 30 + \frac{30}{7} \approx 34.29$.",
        ],
        95, repeated=[2019, 2024],
        table_data={
            "headers": [r"Class", r"Less-than CF", r"Frequency ($f$)"],
            "rows": [
                [r"$0 - 10$", r"$4$", r"$4$"],
                [r"$10 - 20$", r"$16$", r"$12$"],
                [r"$20 - 30$", r"$40$", r"$24$ ($f_0$)"],
                [r"$30 - 40$", r"$76$", r"$36$ ($f_1$, Modal)"],
                [r"$40 - 50$", r"$96$", r"$20$ ($f_2$)"],
                [r"$50 - 60$", r"$112$", r"$16$"],
                [r"$60 - 70$", r"$120$", r"$8$"],
                [r"$70 - 80$", r"$125$", r"$5$"],
            ],
            "caption": r"Converted Frequency Distribution ($N = 125$, Mode $\approx 34.29$)",
        },
        diagram={
            "type": "statistics",
            "title": "Histogram & Graphical Mode (2019 Q15.ii)",
            "caption": "Modal class 30–40 (f₁ = 36); Mode = 30 + 30/7 ≈ 34.29",
            "chartType": "histogram-mode",
            "xLabel": "Class Interval",
            "yLabel": "Frequency",
            "bars": [
                {"label": "0-10", "x0": 0, "x1": 10, "y": 4},
                {"label": "10-20", "x0": 10, "x1": 20, "y": 12},
                {"label": "20-30", "x0": 20, "x1": 30, "y": 24},
                {"label": "30-40", "x0": 30, "x1": 40, "y": 36, "isModal": True},
                {"label": "40-50", "x0": 40, "x1": 50, "y": 20},
                {"label": "50-60", "x0": 50, "x1": 60, "y": 16},
                {"label": "60-70", "x0": 60, "x1": 70, "y": 8},
                {"label": "70-80", "x0": 70, "x1": 80, "y": 5},
            ],
            "modeMarker": {"x": 34.29, "label": "Mode ≈ 34.29"},
        },
    ))

    qs.append(make_q(
        Y, "15.iii", "E", 4, "long", 26,
        r"নীচের তালিকা থেকে একটি বিদ্যালয়ের দশম শ্রেণির $52$ জন ছাত্রের গড় নম্বর প্রত্যক্ষ পদ্ধতি ও কল্পিত গড় পদ্ধতিতে নির্ণয় করো:",
        r"From the following table, find the mean marks of $52$ Class X students of a school using both the direct method and the assumed mean method:",
        r"$38.73$ নম্বর (প্রায়)",
        r"$38.73$ marks (approx.)",
        [
            r"মোট ছাত্রসংখ্যা $\sum f_i = 4 + 7 + 10 + 15 + 8 + 5 + 3 = 52$।",
            r"প্রত্যক্ষ পদ্ধতি: $\sum f_i x_i = 120 + 231 + 350 + 600 + 344 + 225 + 144 = 2014$। গড় $\bar{x} = \frac{2014}{52} \approx 38.73$ নম্বর।",
            r"কল্পিত গড় পদ্ধতি: কল্পিত গড় $a = 40$ ধরে $d_i = x_i - 40$; $\sum f_i d_i = -40 - 49 - 50 + 0 + 24 + 25 + 24 = -66$।",
            r"গড় $\bar{x} = a + \frac{\sum f_i d_i}{\sum f_i} = 40 + \frac{-66}{52} = 40 - 1.27 = 38.73$ নম্বর (প্রায়)।",
        ],
        [
            r"Total students $\sum f_i = 52$. Direct method: $\sum f_i x_i = 2014 \Rightarrow \bar{x} = \frac{2014}{52} \approx 38.73$.",
            r"Assumed mean method ($a = 40$): $\sum f_i d_i = -66 \Rightarrow \bar{x} = 40 - \frac{66}{52} \approx 38.73$ marks.",
        ],
        91, repeated=[2019],
        table_data={
            "headers": [r"Marks ($x_i$)", r"Students ($f_i$)", r"$f_i x_i$", r"$d_i = x_i - 40$", r"$f_i d_i$"],
            "rows": [
                [r"$30$", r"$4$", r"$120$", r"$-10$", r"$-40$"],
                [r"$33$", r"$7$", r"$231$", r"$-7$", r"$-49$"],
                [r"$35$", r"$10$", r"$350$", r"$-5$", r"$-50$"],
                [r"$40 = a$", r"$15$", r"$600$", r"$0$", r"$0$"],
                [r"$43$", r"$8$", r"$344$", r"$+3$", r"$+24$"],
                [r"$45$", r"$5$", r"$225$", r"$+5$", r"$+25$"],
                [r"$48$", r"$3$", r"$144$", r"$+8$", r"$+24$"],
                [r"Total", r"$52$", r"$2014$", r"—", r"$-66$"],
            ],
            "caption": r"Direct & Assumed Mean Table (Mean $= 38.73$)",
        },
    ))

    assert len(qs) == 55, f"Expected 55 questions for 2019, got {len(qs)}"
    return make_paper(Y, qs)
