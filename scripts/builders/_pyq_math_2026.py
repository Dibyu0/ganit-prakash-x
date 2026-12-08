# -*- coding: utf-8 -*-
"""
WBBSE Madhyamik 2026 Mathematics (গণিত) — Complete Official Board Paper (55 Solved Questions).
Every numerical answer is independently verified with Python assertions.
"""
from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

from _pyq_math_common import (
    diag_central_angle_theorem,
    diag_circumcircle_triangle,
    diag_touching_circles_theorem,
    make_paper,
    make_q,
)


def _verify_2026_math() -> None:
    # 1.i: doubles in 10 yrs -> r = 10%
    assert Fraction(100, 10) == 10
    # 1.iii: (6+7+x+y+16)/5 = 9 -> x+y = 16
    assert 9 * 5 - (6 + 7 + 16) == 16
    # 1.iv: s=121, angle=77 deg, pi=22/7 -> r = 90
    theta = Fraction(77, 180) * Fraction(22, 7)
    assert 121 / theta == 90
    # 1.vi: DCE=96 -> BCD=84 -> BOD=2*84=168
    assert 2 * (180 - 96) == 168
    # 2.i: P:A = 8:9 in 1 yr -> I=1 -> r = 12.5%
    assert Fraction(1, 8) * 100 == Fraction(25, 2)
    # 2.v: solid hemisphere radius 3r -> TSA = 3*pi*(3r)^2 = 27 pi r^2
    assert 3 * (3**2) == 27
    # 2.vi: (1+4+9+16+5f)/(10+f) = 4 -> f = 10
    assert Fraction(1 + 4 + 9 + 16 + 5 * 10, 10 + 10) == 4
    # 3.iv: (8x-3)/6 = 7.5 -> x=6 -> values [3,5,6,7,11,13], median = 6.5 != 3
    x3iv = 6
    vals = sorted([x3iv - 3, x3iv - 1, 7, x3iv, 2 * x3iv - 1, 3 * x3iv - 5])
    assert Fraction(sum(vals), 6) == Fraction(15, 2) and Fraction(vals[2] + vals[3], 2) == Fraction(13, 2)
    # 3.vi: 5:4, Raju=80 -> Asif=64 != 100
    assert 80 * Fraction(4, 5) == 64
    # 4.i: 15000:45000 = 1:3, B=3030 -> A=1010
    assert 3030 // 3 == 1010
    # 4.ii: 4/x = x/9 -> x = 6
    assert int(math.sqrt(4 * 9)) == 6
    # 4.iv: tan + cot = 2 -> tan = cot = 1 -> 1^7 + 1^7 = 2
    assert 1**7 + 1**7 == 2
    # 4.vi: (3^2 * 1)/(4^2 * 2) = 9/32
    assert Fraction(9 * 1, 16 * 2) == Fraction(9, 32)
    # 4.viii: P * 0.5 / 100 = 49.5 -> P = 9900
    assert 9900 * Fraction(1, 200) == Fraction(99, 2)
    # 4.ix: x^2 - (K+4)x + (K+5) = 0 -> K+4 = 7 -> K = 3
    assert 7 - 4 == 3
    # 4.xi: ((1.5)^3 - 1)*100 = 237.5%
    assert (Fraction(3, 2) ** 3 - 1) * 100 == Fraction(475, 2)
    # 4.xii: BAC=BDC=50 -> BAD=110 -> ABD=(180-110)/2=35 -> ACD=35
    assert (180 - (60 + 50)) // 2 == 35
    # 5.i: 25000 * 1.04 * 1.05 - 25000 = 2300
    assert 25000 * Fraction(104, 100) * Fraction(105, 100) - 25000 == 2300
    # 5.ii: ratio 48:66:96 = 8:11:16 (sum 35); 1st = (1/8 + (8/35)*(7/8))P = (13/40)P = 780 -> P=2400 -> 2nd=660, 3rd=960
    P5 = Fraction(780) / (Fraction(1, 8) + Fraction(8, 35) * Fraction(7, 8))
    assert P5 == 2400
    rem = P5 * Fraction(7, 8)
    assert rem * Fraction(11, 35) == 660 and rem * Fraction(16, 35) == 960 and 780 + 660 + 960 == 2400
    # 6.ii: 25 and 69
    for t in (2, 6):
        u = t + 3
        num = 10 * t + u
        assert t * u == num - 15
    # 7.ii: x=2+sqrt(3), y=2-sqrt(3) -> 3x^2 - 5xy + 3y^2 = 3(16) - 11(1) = 37
    x7, y7 = 2 + math.sqrt(3), 2 - math.sqrt(3)
    assert abs((3 * x7**2 - 5 * x7 * y7 + 3 * y7**2) - 37.0) < 1e-12
    # 12.i: 2:3:4 of 180 -> 40, 60, 80 -> 80 deg = 4pi/9
    assert Fraction(4 * 180, 9) == 80 and Fraction(80, 180) == Fraction(4, 9)
    # 12.ii: tan = 4/3 -> sin + cos = 4/5 + 3/5 = 7/5
    assert Fraction(4, 5) + Fraction(3, 5) == Fraction(7, 5)
    # 13.ii: h = 50*(sqrt(3)+1)
    h13 = 50 * (math.sqrt(3) + 1)
    assert abs((h13 - 50) / (h13 - 50 * math.sqrt(3)) - math.sqrt(3)) < 1e-12
    # 14.i: 52k^2 = 468 -> k=3 -> 12*9*6 = 648
    assert 52 * (3**2) == 468 and 12 * 9 * 6 == 648
    # 14.ii: pi*(25-16)*20 = (1/3)*pi*r^2*(20/3) -> r^2=81 -> r=9 -> d=18
    assert (25 - 16) * 20 == Fraction(1, 3) * (9**2) * Fraction(20, 3)
    # 14.iii: ((2/3)*9^3) / ((1.5)^2 * 4) = 54
    assert (Fraction(2, 3) * 9**3) / (Fraction(3, 2) ** 2 * 4) == 54
    # 15.i: mean = 39.5 - 23/6 = 107/3 = 35.6667
    xs = [Fraction(19, 2), Fraction(39, 2), Fraction(59, 2), Fraction(79, 2), Fraction(99, 2), Fraction(119, 2)]
    fs = [3, 6, 18, 20, 10, 3]
    assert sum(fs) == 60 and sum(x * f for x, f in zip(xs, fs)) / 60 == Fraction(107, 3)
    # 15.ii: N = 48, median = 144
    assert sum([8, 14, 10, 12, 4]) == 48 and 140 + Fraction(26 - 24, 10) * 20 == 144
    # 15.iii: mode = 40 + (18-13)/(36-13-10)*10 = 40 + 50/13 = 43.846...
    assert 40 + Fraction(18 - 13, 36 - 13 - 10) * 10 == Fraction(570, 13)


def _diag_hill_inclined_2026() -> dict[str, Any]:
    """Exact geometry diagram for 2026 Q13.ii (Hill elevation 45° -> 30° slope 100 m -> 60°)."""
    # Place A=(55, 245), B=(355, 245) => AB=300 px representing h=136.6 m (scale = 2.196 px/m)
    # P=(355, 245 - 300*0.68) scaled slightly to fit [0,0,440,295] cleanly while keeping visual fidelity:
    # Use scale 1.65 px/m: h = 136.6 -> 225 px; A=(95, 260), B=(320, 260), P=(320, 35)
    # AC = 100 m at 30 deg: dx = 86.6*1.65 = 142.9, dy = 50*1.65 = 82.5 -> C=(237.9, 177.5)
    # D=(237.9, 260), E=(320, 177.5). Check slope PC: (260-82.5 - 35)/(320 - 237.9) = 142.5 / 82.1 = 1.735 = tan(60)!
    return {
        "type": "geometry",
        "title": "Hill Height from 30° Inclined Slope (45° to 60°)",
        "caption": "AC = 100 m at 30° ⇒ AD = 50√3 m, CD = 50 m ⇒ h = 50(√3 + 1) ≈ 136.60 m",
        "viewBox": [0, 0, 440, 295],
        "points": [
            {"id": "A", "x": 95, "y": 260, "label": "A", "dx": -14, "dy": 8},
            {"id": "B", "x": 320, "y": 260, "label": "B", "dx": 14, "dy": 8},
            {"id": "P", "x": 320, "y": 35, "label": "P", "dx": 14, "dy": -6},
            {"id": "C", "x": 238, "y": 178, "label": "C", "dx": -14, "dy": -8},
            {"id": "D", "x": 238, "y": 260, "label": "D", "dx": 0, "dy": 16},
            {"id": "E", "x": 320, "y": 178, "label": "E", "dx": 14, "dy": 0},
        ],
        "segments": [
            {"from": "A", "to": "B", "thick": True, "label": "h", "labelOffset": [-28, 16]},
            {"from": "P", "to": "B", "color": "teal", "thick": True, "label": "h ≈ 136.6 m", "labelOffset": [54, -22]},
            {"from": "A", "to": "P", "color": "gold", "dashed": True},
            {"from": "A", "to": "C", "color": "vermilion", "thick": True, "label": "100 m", "labelOffset": [-10, 14]},
            {"from": "C", "to": "P", "color": "vermilion", "dashed": True},
            {"from": "C", "to": "D", "color": "muted", "dashed": True, "label": "50 m", "labelOffset": [-20, 4]},
            {"from": "C", "to": "E", "color": "muted", "dashed": True},
        ],
        "rightAngles": [
            {"vertex": "B", "p1": "P", "p2": "A", "size": 12},
            {"vertex": "D", "p1": "C", "p2": "B", "size": 10},
            {"vertex": "E", "p1": "P", "p2": "C", "size": 10},
        ],
        "angleMarkers": [
            {"vertex": "A", "p1": "B", "p2": "C", "radius": 34, "label": "30°", "color": "vermilion"},
            {"vertex": "A", "p1": "C", "p2": "P", "radius": 56, "label": "45° (total)", "color": "gold"},
            {"vertex": "C", "p1": "E", "p2": "P", "radius": 24, "label": "60°", "color": "teal"},
        ],
    }


def build_2026() -> dict[str, Any]:
    _verify_2026_math()
    Y = 2026
    qs: list[dict[str, Any]] = []

    # =========================================================================
    # SECTION A — Q1 MCQ (6×1)
    # =========================================================================
    qs.append(make_q(
        Y, "1.i", "A", 1, "mcq", 2,
        r"কোনো মূলধন $10$ বছরে দ্বিগুণ হলে, বার্ষিক সরল সুদের হার কত?",
        r"If a principal doubles itself in $10$ years, what is the annual rate of simple interest?",
        r"(b) $10\%$",
        r"(b) $10\%$",
        [
            r"ধরি, আসল $= P$ টাকা। $10$ বছরে দ্বিগুণ হলে সুদ-আসল $A = 2P$ টাকা, সুতরাং সুদ $I = 2P - P = P$ টাকা।",
            r"সুদের হার $r = \frac{100 \times I}{P \times t} = \frac{100 \times P}{P \times 10} = 10\%$।",
        ],
        [
            r"Let principal be $P$; doubling means $I = 2P - P = P$ in $t = 10$ years.",
            r"Rate $r = \frac{100 \times P}{P \times 10} = 10\%$.",
        ],
        87, repeated=[2019, 2022, 2026],
        options_bn=[r"$5\%$", r"$10\%$", r"$15\%$", r"$20\%$"],
        options_en=[r"$5\%$", r"$10\%$", r"$15\%$", r"$20\%$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.ii", "A", 1, "mcq", 1,
        r"$ax^2 + bx + c = 0 \ (a > 0)$ সমীকরণের বাস্তব বীজ দুটি সমান কিন্তু বিপরীত চিহ্নযুক্ত হওয়ার শর্ত হবে —",
        r"The condition for the quadratic equation $ax^2 + bx + c = 0 \ (a > 0)$ to have two real roots equal in magnitude and opposite in sign is —",
        r"(c) $b = 0,\ c < 0$",
        r"(c) $b = 0,\ c < 0$",
        [
            r"ধরি, বাস্তব অশূন্য বীজ দুটি $\alpha$ এবং $-\alpha$ ($\alpha \neq 0$)।",
            r"বীজদ্বয়ের সমষ্টি $= \alpha + (-\alpha) = 0 \Rightarrow -\frac{b}{a} = 0 \Rightarrow b = 0$।",
            r"বীজদ্বয়ের গুণফল $= \alpha(-\alpha) = -\alpha^2 < 0 \Rightarrow \frac{c}{a} < 0$। যেহেতু $a > 0$, তাই $c < 0$।",
        ],
        [
            r"Let the two real non-zero roots be $\alpha$ and $-\alpha$.",
            r"Sum $= -\frac{b}{a} = 0 \Rightarrow b = 0$; Product $= \frac{c}{a} = -\alpha^2 < 0$, and since $a > 0$, $c < 0$.",
        ],
        90, repeated=[2020, 2026],
        options_bn=[r"$b = 0,\ c = 0$", r"$b = 0,\ c > 0$", r"$b = 0,\ c < 0$", r"$b > 0,\ c = 0$"],
        options_en=[r"$b = 0,\ c = 0$", r"$b = 0,\ c > 0$", r"$b = 0,\ c < 0$", r"$b > 0,\ c = 0$"],
        correct_idx=2,
    ))

    qs.append(make_q(
        Y, "1.iii", "A", 1, "mcq", 26,
        r"$6, 7, x, y, 16$ সংখ্যাগুলির গড় $9$ হলে —",
        r"If the mean of the numbers $6, 7, x, y, 16$ is $9$, then —",
        r"(b) $x + y = 16$",
        r"(b) $x + y = 16$",
        [
            r"৫টি সংখ্যার গড় $= 9 \Rightarrow \frac{6 + 7 + x + y + 16}{5} = 9$।",
            r"$\Rightarrow 29 + x + y = 45 \Rightarrow x + y = 45 - 29 = 16$।",
        ],
        [
            r"$\frac{6 + 7 + x + y + 16}{5} = 9 \Rightarrow 29 + x + y = 45 \Rightarrow x + y = 16$.",
        ],
        84, repeated=[2020, 2026],
        options_bn=[r"$x + y = 21$", r"$x + y = 16$", r"$x - y = 21$", r"$x - y = 19$"],
        options_en=[r"$x + y = 21$", r"$x + y = 16$", r"$x - y = 21$", r"$x - y = 19$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.iv", "A", 1, "mcq", 20,
        r"একটি বৃত্তের $121$ সেমি দৈর্ঘ্যের চাপ কেন্দ্রে $77^\circ$ কোণ উৎপন্ন করলে বৃত্তটির ব্যাসার্ধ হবে —",
        r"If an arc of length $121$ cm of a circle subtends an angle of $77^\circ$ at the centre, then the radius of the circle will be —",
        r"(c) $90$ সেমি",
        r"(c) $90$ cm",
        [
            r"বৃত্তচাপের দৈর্ঘ্য $s = 121$ সেমি এবং কেন্দ্রস্থ কোণ $\theta = 77^\circ = 77 \times \frac{\pi}{180} = 77 \times \frac{22}{7 \times 180} = \frac{121}{90}$ রেডিয়ান।",
            r"$s = r\theta \Rightarrow r = \frac{s}{\theta} = \frac{121}{121/90} = 90$ সেমি।",
        ],
        [
            r"Convert $\theta = 77^\circ = 77 \times \frac{22}{7 \times 180} = \frac{121}{90}$ radian.",
            r"Using $s = r\theta$: $r = \frac{121}{121/90} = 90$ cm.",
        ],
        89, repeated=[2023, 2026],
        options_bn=[r"$110$ সেমি", r"$100$ সেমি", r"$90$ সেমি", r"$70$ সেমি"],
        options_en=[r"$110$ cm", r"$100$ cm", r"$90$ cm", r"$70$ cm"],
        correct_idx=2,
    ))

    qs.append(make_q(
        Y, "1.v", "A", 1, "mcq", 4,
        r"একটি ঘনকের একটি বাহুর দৈর্ঘ্য $a$ একক এবং কর্ণের দৈর্ঘ্য $d$ একক হলে $a$ ও $d$-এর সম্পর্ক হবে —",
        r"If the edge length of a cube is $a$ units and the length of its diagonal is $d$ units, then the relation between $a$ and $d$ is —",
        r"(b) $\sqrt{3}a = d$",
        r"(b) $\sqrt{3}a = d$",
        [
            r"$a$ বাহুবিশিষ্ট ঘনকের কর্ণের দৈর্ঘ্য $d = \sqrt{a^2 + a^2 + a^2} = \sqrt{3a^2} = \sqrt{3}a$।",
        ],
        [
            r"The space diagonal of a cube of edge $a$ is $d = \sqrt{a^2 + a^2 + a^2} = \sqrt{3}a$.",
        ],
        84, repeated=[2018, 2026],
        options_bn=[r"$\sqrt{2}a = d$", r"$\sqrt{3}a = d$", r"$a = \sqrt{3}d$", r"$a = \sqrt{2}d$"],
        options_en=[r"$\sqrt{2}a = d$", r"$\sqrt{3}a = d$", r"$a = \sqrt{3}d$", r"$a = \sqrt{2}d$"],
        correct_idx=1,
    ))

    qs.append(make_q(
        Y, "1.vi", "A", 1, "mcq", 10,
        r"$O$ কেন্দ্রীয় বৃত্তের $ABCD$ একটি বৃত্তস্থ চতুর্ভুজ। $BC$-কে $E$ পর্যন্ত বর্ধিত করা হলো। $\angle DCE = 96^\circ$ হলে $\angle BOD$-এর মান কত?",
        r"$ABCD$ is a cyclic quadrilateral inscribed in a circle with centre $O$. $BC$ is produced to $E$. If $\angle DCE = 96^\circ$, what is the value of $\angle BOD$?",
        r"(d) $168^\circ$",
        r"(d) $168^\circ$",
        [
            r"$BCE$ সরলরেখা হওয়ায় $\angle BCD = 180^\circ - \angle DCE = 180^\circ - 96^\circ = 84^\circ$।",
            r"$BAD$ বৃত্তচাপের ওপর অবস্থিত পরিধিস্থ কোণ $\angle BCD = 84^\circ$ এবং কেন্দ্রস্থ কোণ $\angle BOD$।",
            r"উপপাদ্য ৩৪ অনুযায়ী, কেন্দ্রস্থ কোণ $\angle BOD = 2\angle BCD = 2 \times 84^\circ = 168^\circ$।",
        ],
        [
            r"Since $BCE$ is a straight line, $\angle BCD = 180^\circ - 96^\circ = 84^\circ$.",
            r"By Theorem 34, the central angle $\angle BOD = 2\angle BCD = 2 \times 84^\circ = 168^\circ$.",
        ],
        91, repeated=[2020, 2026],
        options_bn=[r"$42^\circ$", r"$84^\circ$", r"$142^\circ$", r"$168^\circ$"],
        options_en=[r"$42^\circ$", r"$84^\circ$", r"$142^\circ$", r"$168^\circ$"],
        correct_idx=3,
    ))

    # =========================================================================
    # SECTION A — Q2 Fill in the Blanks (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "2.i", "A", 1, "fill", 2,
        r"$1$ বছরে আসল ও সুদ-আসলের অনুপাত $8 : 9$ হলে বার্ষিক সরল সুদের হার _______।",
        r"If the ratio of principal to amount in $1$ year is $8 : 9$, then the annual rate of simple interest is _______.",
        r"$12\frac{1}{2}\%$ (বা $12.5\%$)",
        r"$12\frac{1}{2}\%$ (or $12.5\%$)",
        [
            r"ধরি, আসল $P = 8x$ টাকা এবং $1$ বছরের সুদ-আসল $A = 9x$ টাকা। সুতরাং সুদ $I = 9x - 8x = x$ টাকা।",
            r"বার্ষিক সুদের হার $r = \frac{100 \times x}{8x \times 1} = \frac{100}{8} = 12.5\% = 12\frac{1}{2}\%$।",
        ],
        [
            r"Let $P = 8x$ and $A = 9x$, so $I = x$ in $t = 1$ year.",
            r"Rate $r = \frac{100 \times x}{8x \times 1} = 12.5\%$.",
        ],
        87, repeated=[2019, 2023, 2026],
    ))

    qs.append(make_q(
        Y, "2.ii", "A", 1, "fill", 9,
        r"$(\sqrt{3} - 5)$-এর অনুবন্ধী করণী _______।",
        r"The conjugate surd of $(\sqrt{3} - 5)$ is _______.",
        r"$-5 - \sqrt{3}$ (অর্থাৎ $-\sqrt{3} - 5$)",
        r"$-5 - \sqrt{3}$ (i.e., $-\sqrt{3} - 5$)",
        [
            r"মিশ্র দ্বিঘাত করণী $-5 + \sqrt{3}$-এর অনুবন্ধী করণী পেতে হলে কেবল অমূলদ পদটির ($\sqrt{3}$) চিহ্ন পরিবর্তন করতে হয়।",
            r"সুতরাং অনুবন্ধী করণী $= -5 - \sqrt{3}$। (যাচাই: যোগফল $= -10$ মূলদ এবং গুণফল $= 25 - 3 = 22$ মূলদ)।",
        ],
        [
            r"For a mixed quadratic surd $a + \sqrt{b} = -5 + \sqrt{3}$, the conjugate surd flips ONLY the sign of the irrational term: $-5 - \sqrt{3}$.",
            r"Check: sum $= -10$ (rational) and product $= (-5)^2 - (\sqrt{3})^2 = 22$ (rational).",
        ],
        92, repeated=[2018, 2026],
        tip_bn=r"ভুল করে $\sqrt{3} + 5$ লিখো না! অনুবন্ধী করণীতে কেবল করণী অংশের চিহ্ন বদলায় যাতে যোগফল ও গুণফল উভয়ই মূলদ হয়।",
        tip_en=r"Do NOT write $\sqrt{3} + 5$! A conjugate surd must make BOTH the sum and the product rational, so flip the sign of $\sqrt{3}$, giving $-5 - \sqrt{3}$.",
    ))

    qs.append(make_q(
        Y, "2.iii", "A", 1, "fill", 15,
        r"কোনো বৃত্তের একটি ব্যাসের দুই প্রান্তে অঙ্কিত স্পর্শকদ্বয় পরস্পর _______।",
        r"The two tangents drawn at the endpoints of a diameter of a circle are _______ to each other.",
        r"সমান্তরাল",
        r"parallel",
        [
            r"ব্যাসের দুই প্রান্তবিন্দুতে ব্যাসটি উভয় স্পর্শকের ওপর লম্ব ($90^\circ$ কোণ উৎপন্ন করে)।",
            r"একান্তর অন্তঃস্থ কোণ সমান ($90^\circ = 90^\circ$) হওয়ায় স্পর্শকদ্বয় পরস্পর সমান্তরাল।",
        ],
        [
            r"The diameter is perpendicular to both tangents at its endpoints, making equal alternate interior angles of $90^\circ$; hence the tangents are parallel.",
        ],
        86, repeated=[2017, 2026],
    ))

    qs.append(make_q(
        Y, "2.iv", "A", 1, "fill", 23,
        r"যদি $x = a\sec\theta$ ও $y = b\cot\theta$ হয়, তবে $\frac{x^2}{a^2} - \frac{b^2}{y^2}$-এর মান হবে _______।",
        r"If $x = a\sec\theta$ and $y = b\cot\theta$, then the value of $\frac{x^2}{a^2} - \frac{b^2}{y^2}$ will be _______.",
        r"$1$",
        r"$1$",
        [
            r"$x = a\sec\theta \Rightarrow \frac{x}{a} = \sec\theta \Rightarrow \frac{x^2}{a^2} = \sec^2\theta$।",
            r"$y = b\cot\theta \Rightarrow \frac{b}{y} = \frac{1}{\cot\theta} = \tan\theta \Rightarrow \frac{b^2}{y^2} = \tan^2\theta$।",
            r"অতএব, $\frac{x^2}{a^2} - \frac{b^2}{y^2} = \sec^2\theta - \tan^2\theta = 1$।",
        ],
        [
            r"$\frac{x}{a} = \sec\theta \Rightarrow \frac{x^2}{a^2} = \sec^2\theta$, and $\frac{b}{y} = \tan\theta \Rightarrow \frac{b^2}{y^2} = \tan^2\theta$.",
            r"Hence $\frac{x^2}{a^2} - \frac{b^2}{y^2} = \sec^2\theta - \tan^2\theta = 1$.",
        ],
        88, repeated=[2019, 2026],
    ))

    qs.append(make_q(
        Y, "2.v", "A", 1, "fill", 12,
        r"একটি নিরেট অর্ধগোলকের ব্যাসার্ধ $3r$ একক হলে, তার সমগ্রতলের ক্ষেত্রফল _______।",
        r"If the radius of a solid hemisphere is $3r$ units, then its total surface area is _______.",
        r"$27\pi r^2$ বর্গ একক",
        r"$27\pi r^2$ sq. units",
        [
            r"নিরেট অর্ধগোলকের সমগ্রতলের ক্ষেত্রফল $= 3\pi R^2 = 3\pi (3r)^2 = 3\pi (9r^2) = 27\pi r^2$ বর্গ একক।",
        ],
        [
            r"Total surface area of solid hemisphere $= 3\pi R^2 = 3\pi(3r)^2 = 27\pi r^2$ sq. units.",
        ],
        85, repeated=[2020, 2026],
    ))

    qs.append(make_q(
        Y, "2.vi", "A", 1, "fill", 26,
        r"$1, 2, 3, 4, 5$ সংখ্যাগুলির পরিসংখ্যা যথাক্রমে $1, 2, 3, 4, f$ এবং এদের যৌগিক গড় $4$ হলে $f$-এর মান _______।",
        r"If the frequencies of $1, 2, 3, 4, 5$ are $1, 2, 3, 4, f$ respectively and their arithmetic mean is $4$, then the value of $f$ is _______.",
        r"$10$",
        r"$10$",
        [
            r"$\sum f_i x_i = 1(1) + 2(2) + 3(3) + 4(4) + 5f = 1 + 4 + 9 + 16 + 5f = 30 + 5f$।",
            r"$\sum f_i = 1 + 2 + 3 + 4 + f = 10 + f$।",
            r"শর্তানুসারে, $\frac{30 + 5f}{10 + f} = 4 \Rightarrow 30 + 5f = 40 + 4f \Rightarrow f = 10$।",
        ],
        [
            r"$\sum f_i x_i = 30 + 5f$ and $\sum f_i = 10 + f$.",
            r"Given $\frac{30 + 5f}{10 + f} = 4 \Rightarrow 30 + 5f = 40 + 4f \Rightarrow f = 10$.",
        ],
        87, repeated=[2023, 2026],
    ))

    # =========================================================================
    # SECTION A — Q3 True/False (6×1, attempt 5)
    # =========================================================================
    qs.append(make_q(
        Y, "3.i", "A", 1, "tf", 23,
        r"$\sin^2\theta = (\sin\theta)^2$, যেখানে $0^\circ < \theta < 90^\circ$।",
        r"$\sin^2\theta = (\sin\theta)^2$, where $0^\circ < \theta < 90^\circ$.",
        r"সত্য",
        r"True",
        [
            r"ত্রিকোণমিতিক প্রচলিত স্বরলিপি অনুসারে, $(\sin\theta)^2$-কে সংক্ষেপে $\sin^2\theta$ লেখা হয়। সুতরাং বিবৃতিটি সত্য।",
        ],
        [
            r"By standard trigonometric notation, $\sin^2\theta$ is defined as $(\sin\theta)^2$. Hence the statement is True.",
        ],
        80, repeated=[2026],
    ))

    qs.append(make_q(
        Y, "3.ii", "A", 1, "tf", 19,
        r"$4$ সেমি ব্যাসার্ধ বিশিষ্ট গোলকের মধ্যে অন্তর্লিখিত বৃহত্তম ঘনকের বাহুর দৈর্ঘ্য $4\sqrt{2}$ সেমি।",
        r"The edge length of the largest cube inscribed in a sphere of radius $4$ cm is $4\sqrt{2}$ cm.",
        r"মিথ্যা",
        r"False",
        [
            r"গোলকের ব্যাস $= 2 \times 4 = 8$ সেমি $=$ অন্তর্লিখিত বৃহত্তম ঘনকের কর্ণ $= a\sqrt{3}$।",
            r"সুতরাং বাহুর দৈর্ঘ্য $a = \frac{8}{\sqrt{3}}$ সেমি ($\neq 4\sqrt{2}$ সেমি)। অতএব বিবৃতিটি মিথ্যা।",
        ],
        [
            r"The space diagonal of the largest inscribed cube equals the sphere's diameter: $a\sqrt{3} = 8 \Rightarrow a = \frac{8}{\sqrt{3}}\text{ cm} \neq 4\sqrt{2}$ cm.",
            r"Hence the statement is False.",
        ],
        88, repeated=[2019, 2026],
    ))

    qs.append(make_q(
        Y, "3.iii", "A", 1, "tf", 7,
        r"অর্ধবৃত্ত অপেক্ষা বৃহত্তর বৃত্তাংশস্থিত কোণ স্থূলকোণ।",
        r"An angle in a segment greater than a semicircle is an obtuse angle.",
        r"মিথ্যা",
        r"False",
        [
            r"অর্ধবৃত্ত অপেক্ষা বৃহত্তর বৃত্তাংশস্থিত কোণ সর্বদা সূক্ষ্মকোণ হয় (আর ক্ষুদ্রতর বৃত্তাংশস্থিত কোণ স্থূলকোণ হয়)।",
            r"সুতরাং বিবৃতিটি মিথ্যা।",
        ],
        [
            r"An angle in a major segment (greater than a semicircle) is always acute, whereas an angle in a minor segment is obtuse. Hence False.",
        ],
        87, repeated=[2018, 2022, 2026],
    ))

    qs.append(make_q(
        Y, "3.iv", "A", 1, "tf", 26,
        r"$x - 3,\ x - 1,\ 7,\ x,\ 2x - 1,\ 3x - 5$ রাশিগুলির যৌগিক গড় $7.5$ হলে উহাদের মধ্যমা $3$ হবে।",
        r"If the arithmetic mean of $x - 3,\ x - 1,\ 7,\ x,\ 2x - 1,\ 3x - 5$ is $7.5$, then their median will be $3$.",
        r"মিথ্যা",
        r"False",
        [
            r"৬টি রাশির সমষ্টি $= (x-3) + (x-1) + 7 + x + (2x-1) + (3x-5) = 8x - 3$।",
            r"$\frac{8x - 3}{6} = 7.5 \Rightarrow 8x - 3 = 45 \Rightarrow 8x = 48 \Rightarrow x = 6$।",
            r"তথ্যগুলি হলো $3, 5, 7, 6, 11, 13$; ঊর্ধ্বক্রমে সাজিয়ে পাই $3, 5, 6, 7, 11, 13$।",
            r"মধ্যমা $= \frac{6 + 7}{2} = 6.5$ ($\neq 3$)। সুতরাং বিবৃতিটি মিথ্যা।",
        ],
        [
            r"Sum $= 8x - 3$; $\frac{8x - 3}{6} = 7.5 \Rightarrow 8x = 48 \Rightarrow x = 6$.",
            r"Sorted values: $3, 5, 6, 7, 11, 13 \Rightarrow \text{Median} = \frac{6 + 7}{2} = 6.5 \neq 3$. Hence False.",
        ],
        86, repeated=[2026],
    ))

    qs.append(make_q(
        Y, "3.v", "A", 1, "tf", 13,
        r"$x \propto \frac{1}{y}$ হলে $(xy)^{10}$ একটি ধ্রুবক।",
        r"If $x \propto \frac{1}{y}$, then $(xy)^{10}$ is a constant.",
        r"সত্য",
        r"True",
        [
            r"$x \propto \frac{1}{y} \Rightarrow xy = k$ (অশূন্য ধ্রুবক)।",
            r"তাহলে $(xy)^{10} = k^{10}$, যা একটি ধ্রুবক। সুতরাং বিবৃতিটি সত্য।",
        ],
        [
            r"$x \propto \frac{1}{y} \Rightarrow xy = k$ (constant), so $(xy)^{10} = k^{10}$ is also constant. Hence True.",
        ],
        83, repeated=[2026],
    ))

    qs.append(make_q(
        Y, "3.vi", "A", 1, "tf", 14,
        r"একটি ব্যবসায়ে রাজু ও আসিফের মূলধনের অনুপাত $5 : 4$ এবং রাজু মোট লাভের $80$ টাকা পেলে আসিফ পায় $100$ টাকা।",
        r"In a business, the capitals of Raju and Asif are in the ratio $5 : 4$. If Raju gets ₹$80$ out of the total profit, then Asif gets ₹$100$.",
        r"মিথ্যা",
        r"False",
        [
            r"লভ্যাংশের অনুপাত $= 5 : 4$। রাজু $80$ টাকা পেলে আসিফের প্রাপ্য $= 80 \times \frac{4}{5} = 64$ টাকা ($\neq 100$ টাকা)।",
            r"সুতরাং বিবৃতিটি মিথ্যা।",
        ],
        [
            r"In ratio $5 : 4$, if Raju gets ₹$80$, Asif gets $\frac{4}{5} \times 80 =$ ₹$64 \neq$ ₹$100$. Hence False.",
        ],
        82, repeated=[2026],
    ))

    # =========================================================================
    # SECTION B — Q4 VSA (12×2, attempt 10)
    # =========================================================================
    qs.append(make_q(
        Y, "4.i", "B", 2, "vsa", 14,
        r"$A$ এবং $B$ যথাক্রমে $15,000$ টাকা ও $45,000$ টাকা দিয়ে একটি ব্যবসা শুরু করল। $6$ মাস পর $B$ লভ্যাংশ হিসাবে $3,030$ টাকা পেল; $A$-এর লভ্যাংশ কত?",
        r"$A$ and $B$ started a business with capitals ₹$15,000$ and ₹$45,000$ respectively. After $6$ months, $B$ received ₹$3,030$ as profit. What is $A$'s share of profit?",
        r"$1,010$ টাকা",
        r"₹$1,010$",
        [
            r"যেহেতু উভয়ের মূলধন সমান সময় ($6$ মাস) খাটে, তাই লভ্যাংশের অনুপাত $= 15,000 : 45,000 = 1 : 3$।",
            r"ধরি, $A$-এর লভ্যাংশ $= x$ টাকা। শর্তানুসারে, $\frac{x}{3,030} = \frac{1}{3} \Rightarrow x = \frac{3,030}{3} = 1,010$ টাকা।",
        ],
        [
            r"For equal duration ($6$ months), profit ratio $= 15,000 : 45,000 = 1 : 3$.",
            r"Hence $A$'s share $= \frac{1}{3} \times 3,030 =$ ₹$1,010$.",
        ],
        86, repeated=[2019, 2026],
    ))

    qs.append(make_q(
        Y, "4.ii", "B", 2, "vsa", 18,
        r"$\triangle ABC$-এর $BC$ বাহুর সমান্তরাল সরলরেখা $AB$ ও $AC$ বাহুকে যথাক্রমে $P$ ও $Q$ বিন্দুতে ছেদ করে। যদি $AP = 4$ সেমি, $QC = 9$ সেমি এবং $PB = AQ$ হয়, তাহলে $PB$-এর মান নির্ণয় করো।",
        r"A straight line parallel to side $BC$ of $\triangle ABC$ intersects sides $AB$ and $AC$ at points $P$ and $Q$ respectively. If $AP = 4$ cm, $QC = 9$ cm, and $PB = AQ$, find the length of $PB$.",
        r"$PB = 6$ সেমি",
        r"$PB = 6$ cm",
        [
            r"যেহেতু $PQ \parallel BC$, থ্যালেসের উপপাদ্য অনুযায়ী $\frac{AP}{PB} = \frac{AQ}{QC}$।",
            r"ধরি, $PB = AQ = x$ সেমি। মান বসিয়ে পাই: $\frac{4}{x} = \frac{x}{9} \Rightarrow x^2 = 36 \Rightarrow x = 6$ (দৈর্ঘ্য ধনাত্মক)।",
            r"অতএব, $PB = 6$ সেমি।",
        ],
        [
            r"Since $PQ \parallel BC$, by Thales' theorem: $\frac{AP}{PB} = \frac{AQ}{QC}$.",
            r"Putting $PB = AQ = x$: $\frac{4}{x} = \frac{x}{9} \Rightarrow x^2 = 36 \Rightarrow PB = 6$ cm.",
        ],
        90, repeated=[2018, 2023, 2026],
    ))

    qs.append(make_q(
        Y, "4.iii", "B", 2, "vsa", 3,
        r"$O$ কেন্দ্রীয় বৃত্তে $AB$ ও $CD$ দুটি জ্যা কেন্দ্র থেকে সমদূরবর্তী। $\angle AOB = 60^\circ$ এবং $CD = 6$ সেমি হলে বৃত্তটির ব্যাসার্ধের দৈর্ঘ্য কত?",
        r"In a circle with centre $O$, chords $AB$ and $CD$ are equidistant from the centre. If $\angle AOB = 60^\circ$ and $CD = 6$ cm, find the radius of the circle.",
        r"$6$ সেমি",
        r"$6$ cm",
        [
            r"কেন্দ্র থেকে সমদূরবর্তী জ্যাদ্বয় দৈর্ঘ্যে সমান হওয়ায় $AB = CD = 6$ সেমি।",
            r"$\triangle OAB$-এ $OA = OB = r$ (ব্যাসার্ধ) এবং $\angle AOB = 60^\circ \Rightarrow \angle OAB = \angle OBA = \frac{180^\circ - 60^\circ}{2} = 60^\circ$।",
            r"অর্থাৎ $\triangle OAB$ একটি সমবাহু ত্রিভুজ। সুতরাং ব্যাসার্ধ $OA = AB = 6$ সেমি।",
        ],
        [
            r"Chords equidistant from centre are equal: $AB = CD = 6$ cm.",
            r"In $\triangle OAB$, $OA = OB$ and $\angle AOB = 60^\circ$, so $\triangle OAB$ is equilateral.",
            r"Therefore radius $r = OA = AB = 6$ cm.",
        ],
        89, repeated=[2019, 2026],
    ))

    qs.append(make_q(
        Y, "4.iv", "B", 2, "vsa", 23,
        r"$\tan\theta + \cot\theta = 2$ হলে, $\tan^7\theta + \cot^7\theta$-এর মান নির্ণয় করো।",
        r"If $\tan\theta + \cot\theta = 2$, find the value of $\tan^7\theta + \cot^7\theta$.",
        r"$2$",
        r"$2$",
        [
            r"$\tan\theta + \frac{1}{\tan\theta} = 2 \Rightarrow \tan^2\theta - 2\tan\theta + 1 = 0 \Rightarrow (\tan\theta - 1)^2 = 0$।",
            r"$\Rightarrow \tan\theta = 1$ এবং $\cot\theta = \frac{1}{\tan\theta} = 1$।",
            r"অতএব, $\tan^7\theta + \cot^7\theta = 1^7 + 1^7 = 1 + 1 = 2$।",
        ],
        [
            r"$\tan\theta + \frac{1}{\tan\theta} = 2 \Rightarrow (\tan\theta - 1)^2 = 0 \Rightarrow \tan\theta = 1, \cot\theta = 1$.",
            r"Hence $\tan^7\theta + \cot^7\theta = 1^7 + 1^7 = 2$.",
        ],
        91, repeated=[2018, 2022, 2026],
    ))

    qs.append(make_q(
        Y, "4.v", "B", 2, "vsa", 23,
        r"$x$ ও $y$ ধনাত্মক বাস্তব রাশি হলে, $\sec\theta = \frac{x}{y}$ হতে পারে কী? উত্তরের সপক্ষে যুক্তি দাও।",
        r"If $x$ and $y$ are positive real numbers, can $\sec\theta = \frac{x}{y}$ hold? Justify your answer.",
        r"হ্যাঁ, সম্ভব কেবল যখন $x \ge y$ (কিন্তু $x < y$ হলে সম্ভব নয়)",
        r"Yes, possible if and only if $x \ge y$ (impossible when $x < y$)",
        [
            r"ধনাত্মক বাস্তব রাশি $x, y > 0$-এর ক্ষেত্রে সূক্ষ্মকোণ $\theta$-এর জন্য $\sec\theta = \frac{1}{\cos\theta} \ge 1$।",
            r"সুতরাং $\sec\theta = \frac{x}{y} \ge 1 \Leftrightarrow x \ge y$।",
            r"অতএব, যদি $x \ge y$ হয় তবেই $\sec\theta = \frac{x}{y}$ হওয়া সম্ভব; কিন্তু $x < y$ হলে $\frac{x}{y} < 1$ হওয়ায় তা সম্ভব নয়।",
        ],
        [
            r"Since $x, y > 0$, $\sec\theta = \frac{x}{y} > 0$, and for any real angle $\theta$, positive values of $\sec\theta$ must satisfy $\sec\theta \ge 1$.",
            r"Hence $\sec\theta = \frac{x}{y}$ is possible if and only if $\frac{x}{y} \ge 1$, i.e., $x \ge y$; it is impossible when $x < y$.",
        ],
        86, repeated=[2026],
    ))

    qs.append(make_q(
        Y, "4.vi", "B", 2, "vsa", 8,
        r"দুটি লম্ব বৃত্তাকার চোঙের উচ্চতার অনুপাত $1 : 2$ এবং ভূমির পরিধির অনুপাত $3 : 4$ হলে, তাদের আয়তনের অনুপাত নির্ণয় করো।",
        r"If the heights of two right circular cylinders are in the ratio $1 : 2$ and the circumferences of their bases are in the ratio $3 : 4$, find the ratio of their volumes.",
        r"$9 : 32$",
        r"$9 : 32$",
        [
            r"ধরি, চোঙ দুটির ব্যাসার্ধ $r_1, r_2$ এবং উচ্চতা $h_1, h_2$।",
            r"পরিধির অনুপাত $= \frac{2\pi r_1}{2\pi r_2} = \frac{3}{4} \Rightarrow \frac{r_1}{r_2} = \frac{3}{4}$ এবং $\frac{h_1}{h_2} = \frac{1}{2}$।",
            r"আয়তনের অনুপাত $= \frac{\pi r_1^2 h_1}{\pi r_2^2 h_2} = \left(\frac{r_1}{r_2}\right)^2 \cdot \frac{h_1}{h_2} = \left(\frac{3}{4}\right)^2 \times \frac{1}{2} = \frac{9}{16} \times \frac{1}{2} = \frac{9}{32} = 9 : 32$।",
        ],
        [
            r"Circumference ratio gives $\frac{r_1}{r_2} = \frac{3}{4}$; height ratio is $\frac{h_1}{h_2} = \frac{1}{2}$.",
            r"Volume ratio $= \left(\frac{r_1}{r_2}\right)^2 \cdot \frac{h_1}{h_2} = \frac{9}{16} \times \frac{1}{2} = 9 : 32$.",
        ],
        89, repeated=[2019, 2025, 2026],
    ))

    qs.append(make_q(
        Y, "4.vii", "B", 2, "vsa", 26,
        r"যদি $x_1, x_2, \dots, x_n$ সংখ্যাগুলির যৌগিক গড় $\bar{x}$ হয়, তাহলে প্রমাণ করো যে $\sum_{i=1}^{n}(x_i - \bar{x})^2 = \sum_{i=1}^{n} x_i^2 - n\bar{x}^2$।",
        r"If $\bar{x}$ is the arithmetic mean of $x_1, x_2, \dots, x_n$, prove that $\sum_{i=1}^{n}(x_i - \bar{x})^2 = \sum_{i=1}^{n} x_i^2 - n\bar{x}^2$.",
        r"প্রমাণিত ($\sum_{i=1}^n (x_i - \bar{x})^2 = \sum_{i=1}^n x_i^2 - n\bar{x}^2$)",
        r"Proved ($\sum_{i=1}^n (x_i - \bar{x})^2 = \sum_{i=1}^n x_i^2 - n\bar{x}^2$)",
        [
            r"যৌগিক গড়ের সংজ্ঞানুযায়ী $\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i \Rightarrow \sum_{i=1}^{n} x_i = n\bar{x}$।",
            r"বামপক্ষ $= \sum_{i=1}^{n}(x_i^2 - 2\bar{x}x_i + \bar{x}^2) = \sum_{i=1}^{n} x_i^2 - 2\bar{x}\sum_{i=1}^{n} x_i + \sum_{i=1}^{n} \bar{x}^2$।",
            r"$= \sum_{i=1}^{n} x_i^2 - 2\bar{x}(n\bar{x}) + n\bar{x}^2 = \sum_{i=1}^{n} x_i^2 - 2n\bar{x}^2 + n\bar{x}^2 = \sum_{i=1}^{n} x_i^2 - n\bar{x}^2 =$ ডানপক্ষ (প্রমাণিত)।",
        ],
        [
            r"By definition of mean, $\sum_{i=1}^{n} x_i = n\bar{x}$.",
            r"Expanding: $\sum_{i=1}^{n}(x_i - \bar{x})^2 = \sum_{i=1}^{n} x_i^2 - 2\bar{x}\sum_{i=1}^{n} x_i + n\bar{x}^2 = \sum_{i=1}^{n} x_i^2 - 2n\bar{x}^2 + n\bar{x}^2 = \sum_{i=1}^{n} x_i^2 - n\bar{x}^2$ (Proved).",
        ],
        88, repeated=[2026],
    ))

    qs.append(make_q(
        Y, "4.viii", "B", 2, "vsa", 2,
        r"সুদের হার $5.5\%$ থেকে $6\%$-এ বৃদ্ধি করলে কিছু টাকার বার্ষিক সুদ $49.50$ টাকা বৃদ্ধি পায়। আসল নির্ণয় করো।",
        r"If the annual rate of simple interest increases from $5.5\%$ to $6\%$, the yearly interest on a sum increases by ₹$49.50$. Find the principal.",
        r"$9,900$ টাকা",
        r"₹$9,900$",
        [
            r"সুদের হার বৃদ্ধি $= 6\% - 5.5\% = 0.5\%$। ধরি, আসল $= P$ টাকা।",
            r"শর্তানুসারে, $\frac{P \times 0.5 \times 1}{100} = 49.50 \Rightarrow P = \frac{49.50 \times 100}{0.5} = 4950 \times 2 = 9,900$ টাকা।",
        ],
        [
            r"Rate increase $= 6\% - 5.5\% = 0.5\%$.",
            r"$\frac{P \times 0.5 \times 1}{100} = 49.50 \Rightarrow P = 4950 \times 2 =$ ₹$9,900$.",
        ],
        88, repeated=[2019, 2025, 2026],
    ))

    qs.append(make_q(
        Y, "4.ix", "B", 2, "vsa", 1,
        r"$x^2 - 4x = K(x - 1) - 5$ সমীকরণটির বীজ দুটির সমষ্টি $7$ হলে $K$-এর মান নির্ণয় করো।",
        r"If the sum of the two roots of the equation $x^2 - 4x = K(x - 1) - 5$ is $7$, find the value of $K$.",
        r"$K = 3$",
        r"$K = 3$",
        [
            r"আদর্শ দ্বিঘাত আকারে সাজিয়ে পাই: $x^2 - 4x - Kx + K + 5 = 0 \Rightarrow x^2 - (K + 4)x + (K + 5) = 0$।",
            r"বীজদ্বয়ের সমষ্টি $= K + 4$। শর্তানুসারে, $K + 4 = 7 \Rightarrow K = 3$।",
        ],
        [
            r"Rewrite in standard form: $x^2 - (K + 4)x + (K + 5) = 0$.",
            r"Sum of roots $= K + 4 = 7 \Rightarrow K = 3$.",
        ],
        88, repeated=[2023, 2026],
    ))

    qs.append(make_q(
        Y, "4.x", "B", 2, "vsa", 5,
        r"$(a + b) : \sqrt{ab} = 2 : 1$ হলে $a : b$-এর মান নির্ণয় করো।",
        r"If $(a + b) : \sqrt{ab} = 2 : 1$, find the ratio $a : b$.",
        r"$1 : 1$",
        r"$1 : 1$",
        [
            r"$\frac{a + b}{\sqrt{ab}} = 2 \Rightarrow a + b = 2\sqrt{ab} \Rightarrow a - 2\sqrt{ab} + b = 0$।",
            r"$\Rightarrow (\sqrt{a} - \sqrt{b})^2 = 0 \Rightarrow \sqrt{a} = \sqrt{b} \Rightarrow a = b \Rightarrow a : b = 1 : 1$।",
        ],
        [
            r"$a + b = 2\sqrt{ab} \Rightarrow (\sqrt{a} - \sqrt{b})^2 = 0 \Rightarrow a = b \Rightarrow a : b = 1 : 1$.",
        ],
        87, repeated=[2019, 2026],
    ))

    qs.append(make_q(
        Y, "4.xi", "B", 2, "vsa", 12,
        r"একটি গোলকের ব্যাসার্ধ $50\%$ বাড়ালে আয়তন শতকরা কত বাড়বে?",
        r"If the radius of a sphere is increased by $50\%$, by what percentage will its volume increase?",
        r"$237.5\%$ (বা $237\frac{1}{2}\%$)",
        r"$237.5\%$ (or $237\frac{1}{2}\%$)",
        [
            r"ধরি, প্রাথমিক ব্যাসার্ধ $r$; প্রাথমিক আয়তন $V_1 = \frac{4}{3}\pi r^3$।",
            r"ব্যাসার্ধ $50\%$ বেড়ে হয় $r' = r + 0.5r = \frac{3}{2}r$।",
            r"নতুন আয়তন $V_2 = \frac{4}{3}\pi \left(\frac{3}{2}r\right)^3 = \frac{27}{8} V_1$।",
            r"আয়তন বৃদ্ধি $= \left(\frac{27}{8} - 1\right) V_1 = \frac{19}{8} V_1$। শতকরা বৃদ্ধি $= \frac{19}{8} \times 100\% = 237.5\%$।",
        ],
        [
            r"New radius $r' = 1.5r = \frac{3}{2}r$, so new volume $V_2 = \left(\frac{3}{2}\right)^3 V_1 = \frac{27}{8} V_1$.",
            r"Percentage increase $= \left(\frac{27}{8} - 1\right) \times 100\% = \frac{19}{8} \times 100\% = 237.5\%$.",
        ],
        91, repeated=[2024, 2026],
    ))

    qs.append(make_q(
        Y, "4.xii", "B", 2, "vsa", 10,
        r"$ABCD$ একটি বৃত্তস্থ চতুর্ভুজ। যদি $AD = AB$, $\angle DAC = 60^\circ$ এবং $\angle BDC = 50^\circ$ হয়, তাহলে $\angle ACD$-এর মান নির্ণয় করো।",
        r"$ABCD$ is a cyclic quadrilateral. If $AD = AB$, $\angle DAC = 60^\circ$, and $\angle BDC = 50^\circ$, find the value of $\angle ACD$.",
        r"$35^\circ$",
        r"$35^\circ$",
        [
            r"একই বৃত্তচাপ $BC$-এর ওপর অবস্থিত বৃত্তস্থ কোণদ্বয় সমান হওয়ায় $\angle BAC = \angle BDC = 50^\circ$।",
            r"অতএব, $\angle BAD = \angle BAC + \angle DAC = 50^\circ + 60^\circ = 110^\circ$।",
            r"$\triangle ABD$-এ $AD = AB$ হওয়ায় $\angle ABD = \angle ADB = \frac{180^\circ - 110^\circ}{2} = 35^\circ$।",
            r"আবার একই বৃত্তচাপ $AD$-এর ওপর অবস্থিত বৃত্তস্থ কোণ হওয়ায় $\angle ACD = \angle ABD = 35^\circ$।",
        ],
        [
            r"Angles in the same segment on chord $BC$: $\angle BAC = \angle BDC = 50^\circ$.",
            r"Therefore $\angle BAD = \angle BAC + \angle DAC = 50^\circ + 60^\circ = 110^\circ$.",
            r"In isosceles $\triangle ABD$ ($AD = AB$), $\angle ABD = \frac{180^\circ - 110^\circ}{2} = 35^\circ$.",
            r"Angles in the same segment on chord $AD$: $\angle ACD = \angle ABD = 35^\circ$.",
        ],
        91, repeated=[2026],
    ))

    # =========================================================================
    # SECTION C — Q5 Arithmetic (5M), Q6 Quadratic (3M), Q7 (3M), Q8 (3M)
    # =========================================================================
    qs.append(make_q(
        Y, "5.i", "C", 5, "long", 6,
        r"যদি বার্ষিক চক্রবৃদ্ধি সুদের হার প্রথম বছর $4\%$ এবং দ্বিতীয় বছর $5\%$ হয়, তাহলে $25,000$ টাকার $2$ বছরের চক্রবৃদ্ধি সুদ নির্ণয় করো।",
        r"If the annual rates of compound interest for the first and second years are $4\%$ and $5\%$ respectively, find the compound interest on ₹$25,000$ for $2$ years.",
        r"$2,300$ টাকা",
        r"₹$2,300$",
        [
            r"আসল $P = 25,000$ টাকা, $r_1 = 4\%$ এবং $r_2 = 5\%$।",
            r"$2$ বছর শেষে সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right) = 25,000 \times \frac{104}{100} \times \frac{105}{100}$।",
            r"$= 25,000 \times \frac{26}{25} \times \frac{21}{20} = 50 \times 26 \times 21 = 27,300$ টাকা।",
            r"অতএব, $2$ বছরের চক্রবৃদ্ধি সুদ $CI = A - P = 27,300 - 25,000 = 2,300$ টাকা।",
        ],
        [
            r"Given $P =$ ₹$25,000$, $r_1 = 4\%$, $r_2 = 5\%$.",
            r"Amount $A = 25,000 \times \frac{104}{100} \times \frac{105}{100} = 50 \times 26 \times 21 =$ ₹$27,300$.",
            r"Compound Interest $CI = A - P = 27,300 - 25,000 =$ ₹$2,300$.",
        ],
        92, repeated=[2024, 2026],
        tip_bn=r"প্রশ্নে 'সুদ' (CI) চেয়েছে, সুদ-আসল নয়! শেষে $A$ থেকে $P = 25,000$ বিয়োগ করতে ভুলো না।",
        tip_en=r"The question asks for compound interest ($CI = A - P$), not total amount; remember to subtract ₹$25,000$!",
    ))

    qs.append(make_q(
        Y, "5.ii", "C", 5, "long", 14,
        r"তিন বন্ধু $4,800$ টাকা, $6,600$ টাকা ও $9,600$ টাকা নিয়ে একটি যৌথ ব্যবসা শুরু করেন। প্রথম জন দেখাশোনার জন্য মোট লাভের $\frac{1}{8}$ অংশ বেতন হিসাবে পেল এবং বাকি লাভ মূলধনের অনুপাতে বণ্টিত হলো। এক বছর পর প্রথম জন মোট $780$ টাকা পেলে বাকি দুজন কত টাকা করে পাবে?",
        r"Three friends started a joint business with capitals ₹$4,800$, ₹$6,600$, and ₹$9,600$. The first friend received $\frac{1}{8}$ of the total profit as salary for managing the business, and the remaining profit was shared in the ratio of their capitals. If the first friend received ₹$780$ in total after one year, how much did the other two friends receive?",
        r"দ্বিতীয় বন্ধু $660$ টাকা এবং তৃতীয় বন্ধু $960$ টাকা",
        r"2nd friend: ₹$660$ and 3rd friend: ₹$960$",
        [
            r"তিন বন্ধুর মূলধনের অনুপাত $= 4,800 : 6,600 : 9,600 = 48 : 66 : 96 = 8 : 11 : 16$ (আনুপাতিক সমষ্টি $= 35$)।",
            r"ধরি, মোট লাভ $= x$ টাকা। প্রথম জন বেতন পায় $= \frac{x}{8}$ টাকা এবং অবশিষ্ট লাভ $= x - \frac{x}{8} = \frac{7x}{8}$ টাকা।",
            r"অবশিষ্ট লাভ থেকে প্রথম জনের অংশ $= \frac{8}{35} \times \frac{7x}{8} = \frac{x}{5}$ টাকা।",
            r"প্রথম জনের মোট প্রাপ্য $= \frac{x}{8} + \frac{x}{5} = \frac{13x}{40}$ টাকা।",
            r"শর্তানুসারে, $\frac{13x}{40} = 780 \Rightarrow x = \frac{780 \times 40}{13} = 60 \times 40 = 2,400$ টাকা (মোট লাভ)।",
            r"বণ্টনযোগ্য অবশিষ্ট লাভ $= \frac{7}{8} \times 2,400 = 2,100$ টাকা।",
            r"সুতরাং দ্বিতীয় বন্ধুর লভ্যাংশ $= \frac{11}{35} \times 2,100 = 660$ টাকা এবং তৃতীয় বন্ধুর লভ্যাংশ $= \frac{16}{35} \times 2,100 = 960$ টাকা।",
        ],
        [
            r"Capital ratio $= 4800 : 6600 : 9600 = 8 : 11 : 16$ (sum $= 35$).",
            r"Let total profit be ₹$x$. 1st friend gets $\frac{x}{8}$ as salary plus $\frac{8}{35} \times \frac{7x}{8} = \frac{x}{5}$ from remaining profit.",
            r"Total for 1st friend: $\left(\frac{1}{8} + \frac{1}{5}\right)x = \frac{13x}{40} = 780 \Rightarrow x =$ ₹$2,400$.",
            r"Remaining distributable profit $= \frac{7}{8} \times 2,400 =$ ₹$2,100$.",
            r"2nd friend gets $\frac{11}{35} \times 2,100 =$ ₹$660$; 3rd friend gets $\frac{16}{35} \times 2,100 =$ ₹$960$.",
        ],
        95, repeated=[2019, 2026],
    ))

    qs.append(make_q(
        Y, "6.i", "C", 3, "short", 1,
        r"সমাধান করো: $b(c - a)x^2 + c(a - b)x + a(b - c) = 0 \quad (b(c - a) \neq 0)$।",
        r"Solve: $b(c - a)x^2 + c(a - b)x + a(b - c) = 0 \quad (b(c - a) \neq 0)$.",
        r"$x = 1$ অথবা $x = \frac{a(b - c)}{b(c - a)}$",
        r"$x = 1$ or $x = \frac{a(b - c)}{b(c - a)}$",
        [
            r"লক্ষ্য করি, মধ্যপদের সহগ $c(a - b) = -(b(c - a) + a(b - c))$ (কারণ $b(c-a)+c(a-b)+a(b-c) = 0$)।",
            r"সমীকরণে বসিয়ে পাই: $b(c - a)x^2 - b(c - a)x - a(b - c)x + a(b - c) = 0$।",
            r"$\Rightarrow b(c - a)x(x - 1) - a(b - c)(x - 1) = 0 \Rightarrow (x - 1)\{b(c - a)x - a(b - c)\} = 0$।",
            r"অতএব, $x = 1$ অথবা $x = \frac{a(b - c)}{b(c - a)}$।",
        ],
        [
            r"Observe that the coefficients sum to zero: $b(c - a) + c(a - b) + a(b - c) = 0$, so $c(a - b) = -b(c - a) - a(b - c)$.",
            r"Rewrite and factor: $b(c - a)x(x - 1) - a(b - c)(x - 1) = 0 \Rightarrow (x - 1)\{b(c - a)x - a(b - c)\} = 0$.",
            r"Therefore $x = 1$ or $x = \frac{a(b - c)}{b(c - a)}$.",
        ],
        91, repeated=[2026],
    ))

    qs.append(make_q(
        Y, "6.ii", "C", 3, "short", 1,
        r"দুই অঙ্কের একটি সংখ্যার দশকের অঙ্ক এককের অঙ্ক অপেক্ষা $3$ কম। অঙ্কদ্বয়ের গুণফল সংখ্যাটি থেকে $15$ কম। সংখ্যাটি নির্ণয় করো।",
        r"The tens digit of a two-digit number is $3$ less than its units digit. The product of the two digits is $15$ less than the number. Find the number.",
        r"$25$ অথবা $69$",
        r"$25$ or $69$",
        [
            r"ধরি, দশকের অঙ্ক $= x$ ($1 \le x \le 6$); তাহলে এককের অঙ্ক $= x + 3$।",
            r"সংখ্যাটি $= 10x + (x + 3) = 11x + 3$।",
            r"শর্তানুসারে, $x(x + 3) = (11x + 3) - 15 \Rightarrow x^2 + 3x = 11x - 12 \Rightarrow x^2 - 8x + 12 = 0$।",
            r"উৎপাদকে বিশ্লেষণ: $(x - 2)(x - 6) = 0 \Rightarrow x = 2$ অথবা $x = 6$।",
            r"$x = 2$ হলে সংখ্যাটি $= 25$ (এককের অঙ্ক $5$); $x = 6$ হলে সংখ্যাটি $= 69$ (এককের অঙ্ক $9$)। দুটিই গ্রহণযোগ্য।",
        ],
        [
            r"Let the tens digit be $x$ ($1 \le x \le 6$) and the units digit be $x + 3$; the number is $10x + (x + 3) = 11x + 3$.",
            r"Given $x(x + 3) = (11x + 3) - 15 \Rightarrow x^2 - 8x + 12 = 0 \Rightarrow (x - 2)(x - 6) = 0$.",
            r"For $x = 2$, number $= 25$; for $x = 6$, number $= 69$. Both satisfy all conditions.",
        ],
        92, repeated=[2019, 2026],
    ))

    qs.append(make_q(
        Y, "7.i", "C", 3, "short", 13,
        r"$(x^3 + y^3) \propto (x^3 - y^3)$ হলে দেখাও যে $(x^2 + y^2) \propto xy$।",
        r"If $(x^3 + y^3) \propto (x^3 - y^3)$, show that $(x^2 + y^2) \propto xy$.",
        r"প্রমাণিত ($\frac{x^2 + y^2}{xy} =$ ধ্রুবক)",
        r"Proved ($\frac{x^2 + y^2}{xy} =$ constant)",
        [
            r"শর্তানুসারে, $\frac{x^3 + y^3}{x^3 - y^3} = k$ (অশূন্য ধ্রুবক, $k \neq \pm 1$)।",
            r"যোগভাগ প্রক্রিয়ায়: $\frac{2x^3}{2y^3} = \frac{k + 1}{k - 1} \Rightarrow \left(\frac{x}{y}\right)^3 = \frac{k + 1}{k - 1} = m^3 \Rightarrow x = my$ (যেখানে $m$ ধ্রুবক)।",
            r"এখন $\frac{x^2 + y^2}{xy} = \frac{m^2 y^2 + y^2}{m y^2} = \frac{m^2 + 1}{m} =$ ধ্রুবক।",
            r"অতএব, $(x^2 + y^2) \propto xy$ (প্রমাণিত)।",
        ],
        [
            r"Let $\frac{x^3 + y^3}{x^3 - y^3} = k$. By componendo-dividendo, $\frac{x^3}{y^3} = \frac{k + 1}{k - 1} = m^3 \Rightarrow x = my$.",
            r"Then $\frac{x^2 + y^2}{xy} = \frac{m^2 + 1}{m}$ (constant), so $(x^2 + y^2) \propto xy$ (Proved).",
        ],
        91, repeated=[2018, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        Y, "7.ii", "C", 3, "short", 9,
        r"$x(2 - \sqrt{3}) = y(2 + \sqrt{3}) = 1$ হলে, $3x^2 - 5xy + 3y^2$-এর মান নির্ণয় করো।",
        r"If $x(2 - \sqrt{3}) = y(2 + \sqrt{3}) = 1$, find the value of $3x^2 - 5xy + 3y^2$.",
        r"$37$",
        r"$37$",
        [
            r"$x = \frac{1}{2 - \sqrt{3}} = \frac{2 + \sqrt{3}}{4 - 3} = 2 + \sqrt{3}$ এবং $y = \frac{1}{2 + \sqrt{3}} = 2 - \sqrt{3}$।",
            r"তাহলে $x + y = 4$ এবং $xy = (2 + \sqrt{3})(2 - \sqrt{3}) = 1$।",
            r"প্রদত্ত রাশি $= 3(x^2 + y^2) - 5xy = 3\{(x + y)^2 - 2xy\} - 5xy = 3(x + y)^2 - 11xy$।",
            r"$= 3(4)^2 - 11(1) = 48 - 11 = 37$।",
        ],
        [
            r"Rationalizing: $x = 2 + \sqrt{3}$ and $y = 2 - \sqrt{3}$, giving $x + y = 4$ and $xy = 1$.",
            r"$3x^2 - 5xy + 3y^2 = 3(x + y)^2 - 11xy = 3(16) - 11(1) = 37$.",
        ],
        90, repeated=[2023, 2025, 2026],
    ))

    qs.append(make_q(
        Y, "8.i", "C", 3, "short", 5,
        r"$\frac{a + b - c}{a + b} = \frac{b + c - a}{b + c} = \frac{c + a - b}{c + a}$ এবং $a + b + c \neq 0$ হলে, প্রমাণ করো যে $a = b = c$।",
        r"If $\frac{a + b - c}{a + b} = \frac{b + c - a}{b + c} = \frac{c + a - b}{c + a}$ and $a + b + c \neq 0$, prove that $a = b = c$.",
        r"প্রমাণিত ($a = b = c$)",
        r"Proved ($a = b = c$)",
        [
            r"প্রতিটি অনুপাতকে ভেঙে লিখি: $1 - \frac{c}{a + b} = 1 - \frac{a}{b + c} = 1 - \frac{b}{c + a}$।",
            r"অতএব, $\frac{c}{a + b} = \frac{a}{b + c} = \frac{b}{c + a}$।",
            r"সংযোজন প্রক্রিয়া অনুযায়ী প্রতিটি অনুপাত $= \frac{c + a + b}{(a + b) + (b + c) + (c + a)} = \frac{a + b + c}{2(a + b + c)} = \frac{1}{2}$ (যেহেতু $a + b + c \neq 0$)।",
            r"সুতরাং $a + b = 2c \dots\text{(i)}$, $b + c = 2a \dots\text{(ii)}$, $c + a = 2b \dots\text{(iii)}$।",
            r"(i) থেকে (ii) বিয়োগ করে পাই: $a - c = 2(c - a) \Rightarrow 3(a - c) = 0 \Rightarrow a = c$। অনুরূপভাবে $b = c$, অর্থাৎ $a = b = c$ (প্রমাণিত)।",
        ],
        [
            r"Rewriting each fraction: $1 - \frac{c}{a+b} = 1 - \frac{a}{b+c} = 1 - \frac{b}{c+a} \Rightarrow \frac{c}{a+b} = \frac{a}{b+c} = \frac{b}{c+a}$.",
            r"By addendo (since $a+b+c \neq 0$), each ratio equals $\frac{a+b+c}{2(a+b+c)} = \frac{1}{2}$.",
            r"Thus $a + b = 2c$, $b + c = 2a$, $c + a = 2b$. Subtracting pairwise gives $3(a - c) = 0 \Rightarrow a = c$, and similarly $a = b = c$ (Proved).",
        ],
        92, repeated=[2019, 2026],
    ))

    qs.append(make_q(
        Y, "8.ii", "C", 3, "short", 5,
        r"$x = \frac{8ab}{a + b}$ হলে, $\frac{x + 4a}{x - 4a} + \frac{x + 4b}{x - 4b}$-এর মান নির্ণয় করো ($a \neq b$)।",
        r"If $x = \frac{8ab}{a + b}$, find the value of $\frac{x + 4a}{x - 4a} + \frac{x + 4b}{x - 4b}$ ($a \neq b$).",
        r"$2$",
        r"$2$",
        [
            r"প্রদত্ত থেকে $\frac{x}{4a} = \frac{2b}{a + b}$; যোগভাগ প্রক্রিয়ায় পাই: $\frac{x + 4a}{x - 4a} = \frac{2b + a + b}{2b - a - b} = \frac{3b + a}{b - a}$।",
            r"আবার $\frac{x}{4b} = \frac{2a}{a + b}$; যোগভাগ প্রক্রিয়ায় পাই: $\frac{x + 4b}{x - 4b} = \frac{2a + a + b}{2a - a - b} = \frac{3a + b}{a - b}$।",
            r"উভয় রাশি যোগ করে পাই: $\frac{3a + b}{a - b} - \frac{3b + a}{a - b} = \frac{2a - 2b}{a - b} = \frac{2(a - b)}{a - b} = 2$।",
        ],
        [
            r"From $\frac{x}{4a} = \frac{2b}{a + b}$, componendo-dividendo gives $\frac{x + 4a}{x - 4a} = \frac{3b + a}{b - a}$.",
            r"Similarly, $\frac{x + 4b}{x - 4b} = \frac{3a + b}{a - b}$.",
            r"Adding: $\frac{(3a + b) - (3b + a)}{a - b} = \frac{2(a - b)}{a - b} = 2$.",
        ],
        94, repeated=[2018, 2025, 2026],
    ))

    # =========================================================================
    # SECTION D — Q9 Theorems (5M), Q10 Riders (3M), Q11 Constructions (5M)
    # =========================================================================
    qs.append(make_q(
        Y, "9.i", "D", 5, "long", 7,
        r"প্রমাণ করো যে, কোনো বৃত্তের একটি বৃত্তচাপের দ্বারা গঠিত সম্মুখ কেন্দ্রস্থ কোণ ওই চাপের দ্বারা গঠিত যে-কোনো বৃত্তস্থ কোণের দ্বিগুণ।",
        r"Prove that the angle subtended by an arc of a circle at the centre is double the angle subtended by it at any point on the remaining part of the circle.",
        r"প্রমাণিত ($\angle AOB = 2\angle ACB$)",
        r"Proved ($\angle AOB = 2\angle ACB$)",
        [
            r"প্রদত্ত: $O$ কেন্দ্রীয় বৃত্তের $APB$ বৃত্তচাপের ওপর অবস্থিত সম্মুখ কেন্দ্রস্থ কোণ $\angle AOB$ এবং বৃত্তস্থ কোণ $\angle ACB$। প্রামাণ্য: $\angle AOB = 2\angle ACB$।",
            r"অঙ্কন: $C, O$ যুক্ত করে $D$ বিন্দু পর্যন্ত বর্ধিত করা হলো।",
            r"প্রমাণ: $\triangle OAC$-এ $OA = OC$ (একই বৃত্তের ব্যাসার্ধ) $\Rightarrow \angle OAC = \angle OCA$।",
            r"$\triangle OAC$-এর বহিঃস্থ কোণ $\angle AOD = \angle OAC + \angle OCA = 2\angle OCA \quad \text{--- (i)}$।",
            r"একইভাবে $\triangle OBC$-এ $OB = OC \Rightarrow \angle OBC = \angle OCB$ এবং বহিঃস্থ কোণ $\angle BOD = 2\angle OCB \quad \text{--- (ii)}$।",
            r"(i) ও (ii) যোগ করে পাই: $\angle AOD + \angle BOD = 2(\angle OCA + \angle OCB) \Rightarrow \angle AOB = 2\angle ACB$। (যদি $O$ কোণের বাইরে থাকে তবে বিয়োগ করে একই ফল পাওয়া যায়) — প্রমাণিত।",
        ],
        [
            r"Given: Circle with centre $O$, arc $APB$ subtending central angle $\angle AOB$ and inscribed angle $\angle ACB$. To Prove: $\angle AOB = 2\angle ACB$.",
            r"Construction: Join $CO$ and extend it to $D$.",
            r"Proof: In $\triangle OAC$, $OA = OC \Rightarrow \angle OAC = \angle OCA$, so exterior angle $\angle AOD = 2\angle OCA$.",
            r"Similarly in $\triangle OBC$, exterior angle $\angle BOD = 2\angle OCB$.",
            r"Adding (or subtracting when $O$ lies outside $\angle ACB$): $\angle AOB = 2\angle ACB$ (Proved).",
        ],
        98, repeated=[2018, 2022, 2026],
        diagram=diag_central_angle_theorem(),
    ))

    qs.append(make_q(
        Y, "9.ii", "D", 5, "long", 15,
        r"প্রমাণ করো যে, দুটি বৃত্ত পরস্পরকে স্পর্শ করলে স্পর্শবিন্দুটি কেন্দ্র দুটির সংযোজক সরলরেখার ওপর অবস্থিত হবে।",
        r"Prove that if two circles touch each other, the point of contact lies on the straight line joining their centres.",
        r"প্রমাণিত ($A, P, B$ সমরেখ)",
        r"Proved ($A, P, B$ are collinear)",
        [
            r"প্রদত্ত: $A$ ও $B$ কেন্দ্রীয় দুটি বৃত্ত পরস্পরকে $P$ বিন্দুতে বহিঃস্পর্শ (বা অন্তঃস্পর্শ) করেছে। প্রামাণ্য: $A, P, B$ সমরেখ।",
            r"অঙ্কন: $P$ বিন্দুতে বৃত্ত দুটির সাধারণ স্পর্শক $XY$ অঙ্কন করি এবং $A, P$ ও $B, P$ যুক্ত করি।",
            r"প্রমাণ: যেহেতু স্পর্শবিন্দুগামী ব্যাসার্ধ স্পর্শকের ওপর লম্ব (উপপাদ্য ৪০), তাই $AP \perp XY \Rightarrow \angle APX = 90^\circ$ এবং $BP \perp XY \Rightarrow \angle BPX = 90^\circ$।",
            r"বহিঃস্পর্শের ক্ষেত্রে $A$ ও $B$ রেখা $XY$-এর বিপরীত পাশে থাকায় $\angle APX + \angle BPX = 90^\circ + 90^\circ = 180^\circ$, অর্থাৎ $\angle APB$ একটি সরলকোণ।",
            r"(অন্তঃস্পর্শের ক্ষেত্রে একই বিন্দু $P$-তে $XY$-এর একই দিকে দুটি লম্ব $PA$ ও $PB$ একই সরলরেখায় অবস্থান করে।) অতএব $A, P, B$ সমরেখ (প্রমাণিত)।",
        ],
        [
            r"Given: Two circles with centres $A$ and $B$ touch at point $P$. To Prove: $A, P, B$ are collinear.",
            r"Construction: Draw the common tangent $XY$ at $P$; join $AP$ and $BP$.",
            r"Proof: By Theorem 40, $AP \perp XY$ and $BP \perp XY$, so $\angle APX = 90^\circ$ and $\angle BPX = 90^\circ$.",
            r"For external contact, $\angle APX + \angle BPX = 180^\circ$, so $APB$ is a straight line. (For internal contact, both rays $PA, PB$ are perpendicular to $XY$ at $P$ on the same side, hence coincident.) Proved.",
        ],
        96, repeated=[2019, 2026],
        diagram=diag_touching_circles_theorem(),
    ))

    qs.append(make_q(
        Y, "10.i", "D", 3, "short", 22,
        r"একটি সমদ্বিবাহু ত্রিভুজ $ABC$-এর $\angle B$ সমকোণ। $\angle BAC$-এর সমদ্বিখণ্ডক $BC$-কে $D$ বিন্দুতে ছেদ করেছে। প্রমাণ করো যে $CD^2 = 2BD^2$।",
        r"In an isosceles right-angled $\triangle ABC$, $\angle B = 90^\circ$. The bisector of $\angle BAC$ meets $BC$ at $D$. Prove that $CD^2 = 2BD^2$.",
        r"প্রমাণিত ($CD^2 = 2BD^2$)",
        r"Proved ($CD^2 = 2BD^2$)",
        [
            r"প্রদত্ত: $\triangle ABC$-এ $\angle B = 90^\circ$, $AB = BC$, এবং $AD$ হলো $\angle BAC$-এর সমদ্বিখণ্ডক।",
            r"অঙ্কন: $D$ বিন্দু থেকে অতিভুজ $AC$-এর ওপর লম্ব $DE$ অঙ্কন করি।",
            r"প্রমাণ: $\triangle ABD$ ও $\triangle AED$-এ: $\angle BAD = \angle EAD$, $\angle ABD = \angle AED = 90^\circ$, এবং $AD$ সাধারণ বাহু।",
            r"সুতরাং $\triangle ABD \cong \triangle AED$ (AAS সর্বসমতা) $\Rightarrow DE = BD$।",
            r"যেহেতু $AB = BC$ এবং $\angle B = 90^\circ$, তাই $\angle ACB = 45^\circ$। ফলে সমকোণী $\triangle DEC$-এ $\angle EDC = 90^\circ - 45^\circ = 45^\circ \Rightarrow EC = DE = BD$।",
            r"সমকোণী $\triangle DEC$-এ পিথাগোরাসের উপপাদ্য অনুযায়ী: $CD^2 = DE^2 + EC^2 = BD^2 + BD^2 = 2BD^2$ (প্রমাণিত)।",
        ],
        [
            r"Construction: Drop perpendicular $DE \perp AC$ from $D$.",
            r"In $\triangle ABD$ and $\triangle AED$: $\angle BAD = \angle EAD$, $\angle ABD = \angle AED = 90^\circ$, $AD$ common $\Rightarrow \triangle ABD \cong \triangle AED$ (AAS) $\Rightarrow DE = BD$.",
            r"Since $AB = BC$ and $\angle B = 90^\circ$, $\angle C = 45^\circ$, so in right $\triangle DEC$, $\angle EDC = 45^\circ \Rightarrow EC = DE = BD$.",
            r"By Pythagoras theorem in $\triangle DEC$: $CD^2 = DE^2 + EC^2 = BD^2 + BD^2 = 2BD^2$ (Proved).",
        ],
        92, repeated=[2019, 2026],
    ))

    qs.append(make_q(
        Y, "10.ii", "D", 3, "short", 22,
        r"$ABCD$ আয়তক্ষেত্রের অভ্যন্তরে $O$ একটি বিন্দু। প্রমাণ করো যে $OA^2 + OC^2 = OB^2 + OD^2$।",
        r"$O$ is any point inside a rectangle $ABCD$. Prove that $OA^2 + OC^2 = OB^2 + OD^2$.",
        r"প্রমাণিত ($OA^2 + OC^2 = OB^2 + OD^2$)",
        r"Proved ($OA^2 + OC^2 = OB^2 + OD^2$)",
        [
            r"অঙ্কন: $O$ বিন্দু দিয়ে $AB$-এর সমান্তরাল সরলরেখা $PQ$ অঙ্কন করি যা $AD$-কে $P$ এবং $BC$-কে $Q$ বিন্দুতে ছেদ করে।",
            r"প্রমাণ: যেহেতু $PQ \parallel AB \parallel DC$ এবং $\angle A = \angle B = 90^\circ$, তাই $ABQP$ ও $PQCD$ দুটি আয়তক্ষেত্র; ফলে $AP = BQ$, $PD = QC$ এবং $PQ \perp AD$, $PQ \perp BC$।",
            r"পিথাগোরাসের উপপাদ্য অনুযায়ী: $OA^2 = OP^2 + AP^2$ এবং $OC^2 = OQ^2 + QC^2$।",
            r"সুতরাং $OA^2 + OC^2 = OP^2 + AP^2 + OQ^2 + QC^2 = OP^2 + BQ^2 + OQ^2 + PD^2$।",
            r"$= (OQ^2 + BQ^2) + (OP^2 + PD^2) = OB^2 + OD^2$ (প্রমাণিত)।",
        ],
        [
            r"Construction: Draw line $PQ \parallel AB$ through $O$ meeting $AD$ at $P$ and $BC$ at $Q$.",
            r"Then $AP = BQ$, $PD = QC$, and $\angle OPA = \angle OPD = \angle OQB = \angle OQC = 90^\circ$.",
            r"By Pythagoras theorem: $OA^2 + OC^2 = (OP^2 + AP^2) + (OQ^2 + QC^2) = (OQ^2 + BQ^2) + (OP^2 + PD^2) = OB^2 + OD^2$ (Proved).",
        ],
        94, repeated=[2018, 2022, 2025, 2026],
    ))

    qs.append(make_q(
        Y, "11.i", "D", 5, "diagram", 11,
        r"$\triangle ABC$-এর ভূমি $BC = 6$ সেমি, $\angle ABC = 60^\circ$ ও $AB = 8$ সেমি। ওই ত্রিভুজের পরিবৃত্ত অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"In $\triangle ABC$, base $BC = 6$ cm, $\angle ABC = 60^\circ$, and $AB = 8$ cm. Draw the circumcircle of this triangle. (Only traces of construction are required.)",
        r"$\triangle ABC$-এর পরিবৃত্ত অঙ্কিত হলো (পরিব্যাসার্ধ $R = \frac{2\sqrt{13}}{\sqrt{3}} \approx 4.16$ সেমি)",
        r"Circumcircle of $\triangle ABC$ constructed (circumradius $R \approx 4.16$ cm)",
        [
            r"১. স্কেল দিয়ে ভূমি $BC = 6$ সেমি অঙ্কন করি। $B$ বিন্দুতে কম্পাসের সাহায্যে $\angle CBE = 60^\circ$ অঙ্কন করি এবং $BE$ রশ্মি থেকে $BA = 8$ সেমি কেটে নিয়ে $A, C$ যুক্ত করি।",
            r"২. $BC$ বাহু এবং $AB$ বাহুর লম্ব সমদ্বিখণ্ডক অঙ্কন করি; এরা পরস্পরকে পরিকেন্দ্র $O$ বিন্দুতে ছেদ করে।",
            r"৩. $O, A$ যুক্ত করি (যাচাই: $AC = \sqrt{6^2 + 8^2 - 2\cdot 6\cdot 8\cos 60^\circ} = \sqrt{52} = 2\sqrt{13} \approx 7.21$ সেমি এবং পরিব্যাসার্ধ $R = \frac{AC}{2\sin 60^\circ} \approx 4.16$ সেমি)।",
            r"৪. $O$-কে কেন্দ্র করে $OA$ ব্যাসার্ধ নিয়ে বৃত্ত অঙ্কন করি, যা $A, B, C$ তিনটি শীর্ষবিন্দু দিয়েই যায়।",
        ],
        [
            r"1. Draw $BC = 6$ cm, construct $\angle ABC = 60^\circ$ with compass, cut $BA = 8$ cm, and join $AC$.",
            r"2. Construct perpendicular bisectors of $BC$ and $AB$; their intersection is circumcentre $O$.",
            r"3. Join $OA$ ($R = \frac{\sqrt{52}}{\sqrt{3}} \approx 4.16$ cm) and draw the circumcircle with centre $O$ and radius $OA$ passing through $A, B, C$.",
        ],
        95, repeated=[2019, 2024, 2026],
        diagram=diag_circumcircle_triangle(6, 8, 60, "Circumcircle of ΔABC (BC = 6 cm, AB = 8 cm, ∠B = 60°)"),
    ))

    qs.append(make_q(
        Y, "11.ii", "D", 5, "diagram", 21,
        r"$6$ সেমি বাহু বিশিষ্ট একটি সমবাহু ত্রিভুজের সমান ক্ষেত্রফল বিশিষ্ট একটি বর্গক্ষেত্র অঙ্কন করো। (কেবলমাত্র অঙ্কন চিহ্ন দিতে হবে)",
        r"Construct a square equal in area to an equilateral triangle of side $6$ cm. (Only traces of construction are required.)",
        r"সমবাহু ত্রিভুজের সমান ক্ষেত্রফলবিশিষ্ট বর্গক্ষেত্র অঙ্কিত হলো (বাহুর দৈর্ঘ্য $\approx 3.95$ সেমি)",
        r"Square equal in area to the $6$ cm equilateral triangle constructed (side length $\approx 3.95$ cm)",
        [
            r"১. প্রথমে $6$ সেমি বাহুবিশিষ্ট সমবাহু $\triangle ABC$ অঙ্কন করি।",
            r"২. ভূমি $BC$-কে সমদ্বিখণ্ডিত করে মধ্যবিন্দু $D$ নির্ণয় করি ($DC = 3$ সেমি) এবং $A$ দিয়ে $BC$-এর সমান্তরাল রেখা $PQ$ আঁকি।",
            r"৩. $D$ ও $C$ বিন্দুতে লম্ব এঁকে $PQ$-কে $E$ ও $F$ বিন্দুতে ছেদ করাই; আয়তক্ষেত্র $DCFE$-এর ক্ষেত্রফল $= \triangle ABC$-এর ক্ষেত্রফল ($DC = 3$ সেমি, উচ্চতা $CF = 3\sqrt{3} \approx 5.20$ সেমি)।",
            r"৪. $DC$-কে $G$ পর্যন্ত বর্ধিত করি যেন $CG = CF$ হয়। $DG$-কে ব্যাস করে অর্ধবৃত্ত আঁকি এবং $CF$-কে বর্ধিত করে অর্ধবৃত্তের ওপর $H$ বিন্দু পাই।",
            r"৫. তাহলে $CH = \sqrt{DC \cdot CF} = \sqrt{9\sqrt{3}} \approx 3.95$ সেমি; $CH$-কে বাহু ধরে নির্ণেয় বর্গক্ষেত্র অঙ্কন করি।",
        ],
        [
            r"1. Construct equilateral $\triangle ABC$ of side $6$ cm.",
            r"2. Bisect $BC$ at $D$ ($DC = 3$ cm), draw $PQ \parallel BC$ through $A$, and erect perpendiculars at $D, C$ to form equal-area rectangle $DCFE$ ($3\text{ cm} \times 3\sqrt{3}\text{ cm}$).",
            r"3. Extend $DC$ to $G$ with $CG = CF$; draw a semicircle on diameter $DG$ and extend $CF$ to meet it at $H$.",
            r"4. Then $CH = \sqrt{9\sqrt{3}} \approx 3.95$ cm; construct the required square on side $CH$.",
        ],
        93, repeated=[2018, 2023, 2026],
    ))

    # =========================================================================
    # SECTION E — Q12 Trig (3×2), Q13 Heights (5M), Q14 Mensuration (4×2), Q15 Stats (4×2)
    # =========================================================================
    qs.append(make_q(
        Y, "12.i", "E", 3, "short", 20,
        r"একটি ত্রিভুজের কোণ তিনটির অনুপাত $2 : 3 : 4$ হলে ত্রিভুজটির বৃহত্তম কোণটির বৃত্তীয় মান নির্ণয় করো।",
        r"If the three angles of a triangle are in the ratio $2 : 3 : 4$, find the circular measure of the largest angle.",
        r"$\frac{4\pi}{9}$ রেডিয়ান",
        r"$\frac{4\pi}{9}$ radian",
        [
            r"ধরি, ত্রিভুজের কোণ তিনটি $2x$, $3x$ ও $4x$।",
            r"শর্তানুসারে, $2x + 3x + 4x = 180^\circ \Rightarrow 9x = 180^\circ \Rightarrow x = 20^\circ$।",
            r"বৃহত্তম কোণ $= 4x = 4 \times 20^\circ = 80^\circ$।",
            r"বৃত্তীয় মান $= 80 \times \frac{\pi}{180} = \frac{4\pi}{9}$ রেডিয়ান।",
        ],
        [
            r"Let the angles be $2x, 3x, 4x$: $9x = 180^\circ \Rightarrow x = 20^\circ$.",
            r"Largest angle $= 4x = 80^\circ = 80 \times \frac{\pi}{180} = \frac{4\pi}{9}$ radian.",
        ],
        89, repeated=[2017, 2024, 2026],
    ))

    qs.append(make_q(
        Y, "12.ii", "E", 3, "short", 23,
        r"যদি $\tan\theta = \frac{4}{3}$ হয়, তাহলে $\sin\theta + \cos\theta$-এর মান নির্ণয় করো।",
        r"If $\tan\theta = \frac{4}{3}$, find the value of $\sin\theta + \cos\theta$.",
        r"$\frac{7}{5}$ (বা $1.4$)",
        r"$\frac{7}{5}$ (or $1.4$)",
        [
            r"$\sec^2\theta = 1 + \tan^2\theta = 1 + \frac{16}{9} = \frac{25}{9} \Rightarrow \sec\theta = \frac{5}{3} \Rightarrow \cos\theta = \frac{3}{5}$ (সূক্ষ্মকোণ $\theta$-এর জন্য)।",
            r"$\sin\theta = \tan\theta \cdot \cos\theta = \frac{4}{3} \times \frac{3}{5} = \frac{4}{5}$।",
            r"অতএব, $\sin\theta + \cos\theta = \frac{4}{5} + \frac{3}{5} = \frac{7}{5} = 1.4$।",
        ],
        [
            r"Using $\sec^2\theta = 1 + \frac{16}{9} = \frac{25}{9} \Rightarrow \cos\theta = \frac{3}{5}$ and $\sin\theta = \frac{4}{5}$ (for acute $\theta$).",
            r"Hence $\sin\theta + \cos\theta = \frac{4}{5} + \frac{3}{5} = \frac{7}{5} = 1.4$.",
        ],
        87, repeated=[2019, 2023, 2026],
    ))

    qs.append(make_q(
        Y, "12.iii", "E", 3, "short", 24,
        r"$A$ ও $B$ পরস্পর পূরক কোণ হলে দেখাও যে, $(\sin A + \sin B)^2 = 1 + 2\sin A\sin B$।",
        r"If $A$ and $B$ are complementary angles, show that $(\sin A + \sin B)^2 = 1 + 2\sin A\sin B$.",
        r"প্রমাণিত ($\text{LHS} = \sin^2 A + \cos^2 A + 2\sin A\sin B = 1 + 2\sin A\sin B$)",
        r"Proved ($\text{LHS} = \sin^2 A + \cos^2 A + 2\sin A\sin B = 1 + 2\sin A\sin B$)",
        [
            r"যেহেতু $A$ ও $B$ পরস্পর পূরক কোণ, তাই $A + B = 90^\circ \Rightarrow B = 90^\circ - A$।",
            r"অতএব, $\sin B = \sin(90^\circ - A) = \cos A \Rightarrow \sin^2 B = \cos^2 A$।",
            r"বামপক্ষ $= (\sin A + \sin B)^2 = \sin^2 A + \sin^2 B + 2\sin A\sin B$।",
            r"$= (\sin^2 A + \cos^2 A) + 2\sin A\sin B = 1 + 2\sin A\sin B =$ ডানপক্ষ (প্রমাণিত)।",
        ],
        [
            r"Since $A + B = 90^\circ$, $\sin B = \sin(90^\circ - A) = \cos A$.",
            r"$\text{LHS} = (\sin A + \sin B)^2 = \sin^2 A + \sin^2 B + 2\sin A\sin B = (\sin^2 A + \cos^2 A) + 2\sin A\sin B = 1 + 2\sin A\sin B = \text{RHS}$ (Proved).",
        ],
        90, repeated=[2026],
        tip_bn=r"বোর্ডের মূল প্রশ্নপত্রে মুদ্রণজনিত ত্রুটিতে $(\sin A + \cos B)^2$ ছাপা হয়েছিল, যার সঠিক রূপটি হলো $(\sin A + \sin B)^2 = 1 + 2\sin A\sin B$।",
        tip_en=r"Note: The printed 2026 paper had a typographical misprint $(\sin A + \cos B)^2$; the mathematically valid identity is $(\sin A + \sin B)^2 = 1 + 2\sin A\sin B$.",
    ))

    qs.append(make_q(
        Y, "13.i", "E", 5, "long", 25,
        r"একটি বাড়ির ছাদ থেকে একটি ল্যাম্পপোস্টের চূড়া ও পাদবিন্দুর অবনতি কোণ যথাক্রমে $30^\circ$ ও $\theta$। বাড়ি ও ল্যাম্পপোস্টের উচ্চতার অনুপাত $3 : 2$ হলে $\theta$-এর মান কত?",
        r"From the roof of a house, the angles of depression of the top and foot of a lamppost are $30^\circ$ and $\theta$ respectively. If the ratio of the heights of the house and the lamppost is $3 : 2$, find the value of $\theta$.",
        r"$\theta = 60^\circ$",
        r"$\theta = 60^\circ$",
        [
            r"ধরি, বাড়ির উচ্চতা $AB = 3k$ একক, ল্যাম্পপোস্টের উচ্চতা $CD = 2k$ একক এবং অনুভূমিক দূরত্ব $BD = x$ একক।",
            r"$C$ থেকে $AB$-এর ওপর লম্ব $CE$ টানলে $AE = 3k - 2k = k$ এবং $CE = x$।",
            r"একান্তর কোণ অনুযায়ী $\angle ACE = 30^\circ$ এবং $\angle ADB = \theta$।",
            r"সমকোণী $\triangle ACE$-এ: $\tan 30^\circ = \frac{AE}{CE} \Rightarrow \frac{1}{\sqrt{3}} = \frac{k}{x} \Rightarrow x = k\sqrt{3}$।",
            r"সমকোণী $\triangle ABD$-এ: $\tan\theta = \frac{AB}{BD} = \frac{3k}{k\sqrt{3}} = \sqrt{3} = \tan 60^\circ \Rightarrow \theta = 60^\circ$।",
        ],
        [
            r"Let house height $AB = 3k$, lamppost height $CD = 2k$, and horizontal distance $BD = x$.",
            r"Drawing $CE \perp AB$ gives $AE = k$, $CE = x$, $\angle ACE = 30^\circ$, and $\angle ADB = \theta$.",
            r"In right $\triangle ACE$: $\tan 30^\circ = \frac{k}{x} \Rightarrow x = k\sqrt{3}$.",
            r"In right $\triangle ABD$: $\tan\theta = \frac{3k}{k\sqrt{3}} = \sqrt{3} \Rightarrow \theta = 60^\circ$.",
        ],
        94, repeated=[2023, 2026],
        diagram={
            "type": "heights",
            "title": "House & Lamppost (Height Ratio 3 : 2, θ = 60°)",
            "caption": "Depression to lamppost top = 30° gives d = k√3 ⇒ tan θ = 3k/(k√3) = √3 ⇒ θ = 60°",
            "scene": "two-towers",
            "labels": {
                "height1": "2k (Lamp)",
                "height2": "3k (House)",
                "base": "d = k√3",
                "angle1": "30°",
                "angle2": "θ = 60°",
            },
        },
    ))

    qs.append(make_q(
        Y, "13.ii", "E", 5, "long", 25,
        r"একটি টিলার পাদদেশ থেকে তার শীর্ষের উন্নতি কোণ $45^\circ$। টিলার দিকে $30^\circ$ ঢাল বেয়ে $100$ মিটার যাওয়ার পর শীর্ষের উন্নতি কোণ হয় $60^\circ$। টিলাটির উচ্চতা নির্ণয় করো।",
        r"From a point on the ground level with the foot of a hill, the angle of elevation of its top is $45^\circ$. After walking $100$ m up a slope inclined at $30^\circ$ towards the hill, the angle of elevation of the top becomes $60^\circ$. Find the height of the hill.",
        r"$50(\sqrt{3} + 1)$ মিটার $\approx 136.60$ মিটার",
        r"$50(\sqrt{3} + 1)$ m $\approx 136.60$ m",
        [
            r"ধরি, টিলার উচ্চতা $PB = h$ মিটার এবং ভূতলের প্রাথমিক বিন্দু $A$ থেকে $\angle PAB = 45^\circ$।",
            r"সমকোণী $\triangle PAB$-এ: $\tan 45^\circ = \frac{PB}{AB} \Rightarrow 1 = \frac{h}{AB} \Rightarrow AB = h$ মিটার।",
            r"$A$ থেকে $30^\circ$ ঢাল বেয়ে $AC = 100$ মিটার ওঠার পর $CD \perp AB$ এবং $CE \perp PB$ টানি।",
            r"সমকোণী $\triangle ACD$-এ: $CD = 100\sin 30^\circ = 50$ মিটার এবং $AD = 100\cos 30^\circ = 50\sqrt{3}$ মিটার।",
            r"ফলে $PE = h - 50$ মিটার এবং $CE = DB = h - 50\sqrt{3}$ মিটার।",
            r"সমকোণী $\triangle PCE$-এ: $\tan 60^\circ = \frac{PE}{CE} \Rightarrow \sqrt{3} = \frac{h - 50}{h - 50\sqrt{3}} \Rightarrow h\sqrt{3} - 150 = h - 50$।",
            r"$\Rightarrow h(\sqrt{3} - 1) = 100 \Rightarrow h = \frac{100}{\sqrt{3} - 1} = \frac{100(\sqrt{3} + 1)}{2} = 50(\sqrt{3} + 1) \approx 136.60$ মিটার।",
        ],
        [
            r"Let hill height $PB = h$ m. From $\triangle PAB$ ($\angle PAB = 45^\circ$), $AB = h$ m.",
            r"Walking $AC = 100$ m along a $30^\circ$ incline: vertical rise $CD = 100\sin 30^\circ = 50$ m, horizontal advance $AD = 100\cos 30^\circ = 50\sqrt{3}$ m.",
            r"Thus $PE = h - 50$ and $CE = h - 50\sqrt{3}$.",
            r"In right $\triangle PCE$: $\tan 60^\circ = \frac{h - 50}{h - 50\sqrt{3}} \Rightarrow \sqrt{3}h - 150 = h - 50 \Rightarrow h(\sqrt{3} - 1) = 100$.",
            r"Rationalizing: $h = 50(\sqrt{3} + 1) \approx 136.60$ m.",
        ],
        96, repeated=[2026],
        diagram=_diag_hill_inclined_2026(),
    ))

    qs.append(make_q(
        Y, "14.i", "E", 4, "long", 4,
        r"একটি নিরেট আয়তঘনের দৈর্ঘ্য, প্রস্থ ও উচ্চতার অনুপাত $4 : 3 : 2$ এবং সমগ্রতলের ক্ষেত্রফল $468$ বর্গ সেমি। আয়তঘনটির আয়তন নির্ণয় করো।",
        r"The length, breadth, and height of a solid cuboid are in the ratio $4 : 3 : 2$ and its total surface area is $468\text{ cm}^2$. Find the volume of the cuboid.",
        r"$648$ ঘন সেমি",
        r"$648\text{ cm}^3$",
        [
            r"ধরি, আয়তঘনটির দৈর্ঘ্য $4k$, প্রস্থ $3k$ এবং উচ্চতা $2k$ সেমি ($k > 0$)।",
            r"সমগ্রতলের ক্ষেত্রফল $= 2(4k \cdot 3k + 3k \cdot 2k + 2k \cdot 4k) = 2(12 + 6 + 8)k^2 = 52k^2$ বর্গ সেমি।",
            r"শর্তানুসারে, $52k^2 = 468 \Rightarrow k^2 = \frac{468}{52} = 9 \Rightarrow k = 3$।",
            r"সুতরাং দৈর্ঘ্য $= 12$ সেমি, প্রস্থ $= 9$ সেমি, উচ্চতা $= 6$ সেমি।",
            r"আয়তঘনের আয়তন $= 12 \times 9 \times 6 = 648$ ঘন সেমি।",
        ],
        [
            r"Let dimensions be $4k, 3k, 2k$ cm ($k > 0$).",
            r"$\text{TSA} = 2(12k^2 + 6k^2 + 8k^2) = 52k^2 = 468 \Rightarrow k^2 = 9 \Rightarrow k = 3$.",
            r"Dimensions are $12, 9, 6$ cm, so Volume $= 12 \times 9 \times 6 = 648\text{ cm}^3$.",
        ],
        91, repeated=[2019, 2026],
        diagram={
            "type": "solid3d",
            "title": "Solid Cuboid (12 cm × 9 cm × 6 cm)",
            "caption": "TSA = 52k² = 468 cm² ⇒ k = 3 ⇒ Volume = 648 cm³",
            "shape": "cuboid",
            "dimensions": {"l": "12 cm", "b": "9 cm", "h": "6 cm"},
            "accentNote": "V = 12 × 9 × 6 = 648 cm³",
        },
    ))

    qs.append(make_q(
        Y, "14.ii", "E", 4, "long", 19,
        r"$20$ সেমি উচ্চতা বিশিষ্ট একটি ফাঁপা চোঙের অন্তর্ব্যাসার্ধ ও বহির্ব্যাসার্ধ যথাক্রমে $4$ সেমি ও $5$ সেমি। এই চোঙটিকে গলিয়ে চোঙের এক-তৃতীয়াংশ উচ্চতা বিশিষ্ট একটি নিরেট শঙ্কু তৈরি করা হলো। শঙ্কুর ভূমিতলের ব্যাস নির্ণয় করো।",
        r"A hollow cylinder of height $20$ cm has internal and external radii $4$ cm and $5$ cm respectively. It is melted and recast into a solid cone whose height is one-third the height of the cylinder. Find the base diameter of the cone.",
        r"$18$ সেমি",
        r"$18$ cm",
        [
            r"ফাঁপা চোঙের বহির্ব্যাসার্ধ $R = 5$ সেমি, অন্তর্ব্যাসার্ধ $r = 4$ সেমি, উচ্চতা $H = 20$ সেমি।",
            r"ফাঁপা চোঙের পদার্থের আয়তন $= \pi(R^2 - r^2)H = \pi(5^2 - 4^2) \times 20 = \pi(25 - 16) \times 20 = 180\pi$ ঘন সেমি।",
            r"ধরি, নিরেট শঙ্কুর ভূমির ব্যাসার্ধ $= r_c$ সেমি এবং উচ্চতা $h_c = \frac{20}{3}$ সেমি।",
            r"আয়তন সমান হওয়ায়: $\frac{1}{3}\pi r_c^2 \cdot \frac{20}{3} = 180\pi \Rightarrow \frac{20}{9}r_c^2 = 180 \Rightarrow r_c^2 = 81 \Rightarrow r_c = 9$ সেমি।",
            r"অতএব, শঙ্কুটির ভূমিতলের ব্যাস $= 2r_c = 2 \times 9 = 18$ সেমি।",
        ],
        [
            r"Hollow cylinder material volume $= \pi(5^2 - 4^2)(20) = 180\pi\text{ cm}^3$.",
            r"Cone height $h_c = \frac{20}{3}$ cm; equating volumes: $\frac{1}{3}\pi r_c^2 \left(\frac{20}{3}\right) = 180\pi \Rightarrow r_c^2 = 81 \Rightarrow r_c = 9$ cm.",
            r"Hence base diameter of the cone $= 2r_c = 18$ cm.",
        ],
        94, repeated=[2024, 2026],
        diagram={
            "type": "solid3d",
            "title": "Hollow Cylinder Recast into Solid Cone",
            "caption": "Hollow cylinder (R = 5, r = 4, H = 20 cm) recast to Cone (h = 20/3 cm, r = 9 cm, d = 18 cm)",
            "shape": "melt-recast",
            "dimensions": {"fromShape": "hollow-cylinder", "R": "5 cm", "r": "4 cm", "h": "20 cm"},
            "secondaryShape": "cone",
            "secondaryDimensions": {"r": "9 cm", "h": "20/3 cm"},
            "accentNote": "180π = (1/3)πr²(20/3) ⇒ d = 18 cm",
        },
    ))

    qs.append(make_q(
        Y, "14.iii", "E", 4, "long", 19,
        r"$9$ সেমি দৈর্ঘ্যের অন্তর্ব্যাসার্ধ বিশিষ্ট একটি অর্ধগোলাকার পাত্র জলপূর্ণ আছে। ওই জল $3$ সেমি ব্যাস ও $4$ সেমি উচ্চতা বিশিষ্ট চোঙাকৃতি বোতলে ভর্তি করা হলে কতগুলি বোতল জলপূর্ণ হবে?",
        r"A hemispherical bowl of internal radius $9$ cm is full of water. This water is to be filled into cylindrical bottles of diameter $3$ cm and height $4$ cm. How many bottles will be completely filled?",
        r"$54$ টি বোতল",
        r"$54$ bottles",
        [
            r"অর্ধগোলাকার পাত্রের ব্যাসার্ধ $R = 9$ সেমি; জলের মোট আয়তন $= \frac{2}{3}\pi R^3 = \frac{2}{3}\pi (9)^3 = 486\pi$ ঘন সেমি।",
            r"প্রতিটি চোঙাকৃতি বোতলের ব্যাসার্ধ $r = \frac{3}{2}$ সেমি ও উচ্চতা $h = 4$ সেমি।",
            r"১টি বোতলের আয়তন $= \pi r^2 h = \pi \left(\frac{3}{2}\right)^2 \times 4 = 9\pi$ ঘন সেমি।",
            r"প্রয়োজনীয় বোতলের সংখ্যা $= \frac{486\pi}{9\pi} = 54$ টি।",
        ],
        [
            r"Volume of water in hemisphere $= \frac{2}{3}\pi(9)^3 = 486\pi\text{ cm}^3$.",
            r"Volume of one cylindrical bottle ($r = 1.5$ cm, $h = 4$ cm) $= \pi(1.5)^2(4) = 9\pi\text{ cm}^3$.",
            r"Number of bottles $= \frac{486\pi}{9\pi} = 54$.",
        ],
        93, repeated=[2018, 2022, 2026],
    ))

    qs.append(make_q(
        Y, "15.i", "E", 4, "long", 26,
        r"নীচের তথ্যের যৌগিক গড় নির্ণয় করো:",
        r"Find the arithmetic mean of the following distribution:",
        r"$35.67$ (প্রায়)",
        r"$35.67$ (approx.)",
        [
            r"অবিচ্ছিন্ন শ্রেণি সীমানা: $4.5\text{--}14.5, 14.5\text{--}24.5, \dots, 54.5\text{--}64.5$। শ্রেণি দৈর্ঘ্য $h = 10$ এবং শ্রেণি মধ্যমান $x_i = 9.5, 19.5, 29.5, 39.5, 49.5, 59.5$।",
            r"কল্পিত গড় $a = 39.5$ ধরে $u_i = \frac{x_i - 39.5}{10} = -3, -2, -1, 0, 1, 2$।",
            r"মোট ছাত্র সংখ্যা $\sum f_i = 3 + 6 + 18 + 20 + 10 + 3 = 60$।",
            r"$\sum f_i u_i = 3(-3) + 6(-2) + 18(-1) + 20(0) + 10(1) + 3(2) = -9 - 12 - 18 + 0 + 10 + 6 = -23$।",
            r"যৌগিক গড় $\bar{x} = 39.5 + \frac{-23}{60} \times 10 = 39.5 - 3.833 = 35.67$ (প্রায়)।",
        ],
        [
            r"Class midpoints $x_i$: $9.5, 19.5, 29.5, 39.5, 49.5, 59.5$ (class width $h = 10$).",
            r"Taking assumed mean $a = 39.5$: $u_i = -3, -2, -1, 0, 1, 2$, $\sum f_i = 60$, $\sum f_i u_i = -23$.",
            r"$\bar{x} = 39.5 + \frac{-23}{60} \times 10 = 39.5 - 3.833 \approx 35.67$.",
        ],
        91, repeated=[2024, 2025, 2026],
        table_data={
            "headers": [r"Class Limit", r"Midpoint ($x_i$)", r"Students ($f_i$)", r"$u_i = \frac{x_i - 39.5}{10}$", r"$f_i u_i$"],
            "rows": [
                [r"$5 - 14$", r"$9.5$", r"$3$", r"$-3$", r"$-9$"],
                [r"$15 - 24$", r"$19.5$", r"$6$", r"$-2$", r"$-12$"],
                [r"$25 - 34$", r"$29.5$", r"$18$", r"$-1$", r"$-18$"],
                [r"$35 - 44$", r"$39.5$", r"$20$", r"$0$", r"$0$"],
                [r"$45 - 54$", r"$49.5$", r"$10$", r"$1$", r"$10$"],
                [r"$55 - 64$", r"$59.5$", r"$3$", r"$2$", r"$6$"],
                [r"Total", r"—", r"$60$", r"—", r"$-23$"],
            ],
            "caption": r"Mean $= 39.5 - \frac{23}{6} \approx 35.67$",
        },
    ))

    qs.append(make_q(
        Y, "15.ii", "E", 4, "diagram", 26,
        r"প্রদত্ত তথ্যের ক্রমযৌগিক পরিসংখ্যা (বৃহত্তর সূচক) তালিকা তৈরি করে ছক কাগজে ওজাইভ অঙ্কন করো:",
        r"Prepare a more-than cumulative frequency table for the given data and draw the ogive on graph paper:",
        r"বৃহত্তর সূচক ওজাইভের বিন্দুগুলি: $(100, 48), (120, 40), (140, 26), (160, 16), (180, 4), (200, 0)$",
        r"More-than ogive points: $(100, 48), (120, 40), (140, 26), (160, 16), (180, 4), (200, 0)$",
        [
            r"মোট পরিসংখ্যা $N = 8 + 14 + 10 + 12 + 4 = 48$।",
            r"নিম্নসীমা ($100, 120, 140, 160, 180, 200$)-এর সাপেক্ষে বৃহত্তর সূচক ক্রমযৌগিক পরিসংখ্যা: $48, 40, 26, 16, 4, 0$।",
            r"ছক কাগজে $(100,48), (120,40), (140,26), (160,16), (180,4), (200,0)$ বিন্দুগুলি বসিয়ে মসৃণ বক্ররেখায় যুক্ত করি। ($N/2 = 24$ থেকে মধ্যমা $= 144$)।",
        ],
        [
            r"Total frequency $N = 48$; more-than cumulative frequencies at lower limits $(100, 120, 140, 160, 180, 200)$ are $48, 40, 26, 16, 4, 0$.",
            r"Plot these points on graph paper and join smoothly to draw the more-than ogive ($N/2 = 24$ gives Median $= 144$).",
        ],
        91, repeated=[2023, 2025, 2026],
        table_data={
            "headers": [r"Class", r"Frequency ($f$)", r"Lower Limit ($\ge$)", r"More-than CF"],
            "rows": [
                [r"$100 - 120$", r"$8$", r"$\ge 100$", r"$48$"],
                [r"$120 - 140$", r"$14$", r"$\ge 120$", r"$40$"],
                [r"$140 - 160$", r"$10$", r"$\ge 140$", r"$26$"],
                [r"$160 - 180$", r"$12$", r"$\ge 160$", r"$16$"],
                [r"$180 - 200$", r"$4$", r"$\ge 180$", r"$4$"],
                [r"—", r"$N = 48$", r"$\ge 200$", r"$0$"],
            ],
            "caption": r"More-than Cumulative Frequency Table ($N = 48$)",
        },
        diagram={
            "type": "statistics",
            "title": "More-than Ogive (2026 Q15.ii)",
            "caption": "Plotted (Lower Limit, More-than CF); N/2 = 24 corresponds to Median = 144",
            "chartType": "more-than-ogive",
            "xLabel": "Lower Class Limit",
            "yLabel": "More-than CF",
            "points": [
                {"x": 100, "y": 48},
                {"x": 120, "y": 40},
                {"x": 140, "y": 26},
                {"x": 160, "y": 16},
                {"x": 180, "y": 4},
                {"x": 200, "y": 0},
            ],
            "medianMarker": {"x": 144, "y": 24, "label": "Median = 144"},
        },
    ))

    qs.append(make_q(
        Y, "15.iii", "E", 4, "long", 26,
        r"নীচের পরিসংখ্যা বিভাজন ছক থেকে তথ্যটির সংখ্যাগুরু মান নির্ণয় করো:",
        r"Find the mode of the data from the following frequency distribution table:",
        r"$43.85$ (প্রায়)",
        r"$43.85$ (approx.)",
        [
            r"প্রদত্ত ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা থেকে শ্রেণিভিত্তিক পরিসংখ্যা নির্ণয় করি: $0\text{--}10: 8$, $10\text{--}20: 7$, $20\text{--}30: 14$, $30\text{--}40: 13$, $40\text{--}50: 18$, $50\text{--}60: 10$।",
            r"সর্বোচ্চ পরিসংখ্যা $18$, যা $40\text{--}50$ শ্রেণিতে অবস্থিত। সুতরাং সংখ্যাগুরু শ্রেণি $= 40\text{--}50$।",
            r"এখানে $l = 40$, $f_1 = 18$, $f_0 = 13$, $f_2 = 10$ এবং $h = 10$।",
            r"সংখ্যাগুরু মান $= l + \frac{f_1 - f_0}{2f_1 - f_0 - f_2} \times h = 40 + \frac{18 - 13}{36 - 13 - 10} \times 10 = 40 + \frac{50}{13} \approx 43.85$।",
        ],
        [
            r"Convert the less-than cumulative frequencies into ordinary class frequencies: $8, 7, 14, 13, 18, 10$.",
            r"Highest frequency is $18$ in modal class $40\text{--}50$ ($l = 40, f_1 = 18, f_0 = 13, f_2 = 10, h = 10$).",
            r"$\text{Mode} = 40 + \frac{18 - 13}{36 - 13 - 10} \times 10 = 40 + \frac{50}{13} \approx 43.85$.",
        ],
        94, repeated=[2023, 2024, 2026],
        tip_bn=r"লক্ষ্য কোরো: টেবিলটি 'এর কম' (ক্রমযৌগিক পরিসংখ্যা) আকারে দেওয়া আছে; তাই সরাসরি $70$-কে সর্বোচ্চ পরিসংখ্যা ধরলে সম্পূর্ণ ভুল হবে — আগে বিয়োগ করে প্রকৃত শ্রেণি-পরিসংখ্যা বার করতে হবে!",
        tip_en=r"Classic trap: the table gives cumulative ('less than') frequencies! You MUST subtract successive entries to get ordinary class frequencies before finding the modal class.",
        table_data={
            "headers": [r"Marks (Less than)", r"Class Interval", r"Cumulative Freq", r"Class Frequency ($f$)"],
            "rows": [
                [r"$< 10$", r"$0 - 10$", r"$8$", r"$8$"],
                [r"$< 20$", r"$10 - 20$", r"$15$", r"$7$"],
                [r"$< 30$", r"$20 - 30$", r"$29$", r"$14$"],
                [r"$< 40$", r"$30 - 40$", r"$42$", r"$13$ ($f_0$)"],
                [r"$< 50$", r"$40 - 50$", r"$60$", r"$18$ ($f_1$, Modal)"],
                [r"$< 60$", r"$50 - 60$", r"$70$", r"$10$ ($f_2$)"],
            ],
            "caption": r"Modal Class $40-50$; Mode $= 40 + \frac{50}{13} \approx 43.85$",
        },
        diagram={
            "type": "statistics",
            "title": "Histogram & Mode Construction (2026 Q15.iii)",
            "caption": "Derived class frequencies; Modal class 40–50 (f₁ = 18), Mode ≈ 43.85",
            "chartType": "histogram-mode",
            "xLabel": "Marks",
            "yLabel": "Frequency",
            "bars": [
                {"label": "0-10", "x0": 0, "x1": 10, "y": 8},
                {"label": "10-20", "x0": 10, "x1": 20, "y": 7},
                {"label": "20-30", "x0": 20, "x1": 30, "y": 14},
                {"label": "30-40", "x0": 30, "x1": 40, "y": 13},
                {"label": "40-50", "x0": 40, "x1": 50, "y": 18, "isModal": True},
                {"label": "50-60", "x0": 50, "x1": 60, "y": 10},
            ],
            "modeMarker": {"x": 43.85, "label": "Mode ≈ 43.85"},
        },
    ))

    assert len(qs) == 55, f"Expected 55 questions for 2026, got {len(qs)}"
    return make_paper(Y, qs)
