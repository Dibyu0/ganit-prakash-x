"""
Full-Textbook Bilingual Builder for Chapter 20:
Trigonometry: Concept of Measurement of Angle (ত্রিকোণমিতি: কোণ পরিমাপের ধারণা)
Kose Dekhi 20 — 100% coverage of Q1 through Q15 & ALL sub-parts (18 cards, 36 items),
verified verbatim against WBBSE Ganit Prakash pages 276–277 & Answer Key (মিলিয়ে দেখি) p375.
"""

from __future__ import annotations

import math
from typing import Any
from _trig_helpers import make_question_pair


def _diag_q3_isosceles() -> dict[str, Any]:
    # B=(95,222), C=(245,222), D=(375,222), AC=BC=150, angle ACB=36 deg => angle ACD=144 deg
    cx, cy, r = 245.0, 222.0, 150.0
    ang = math.radians(144.0)
    ax = round(cx + r * math.cos(ang), 2)
    ay = round(cy - r * math.sin(ang), 2)
    return {
        "type": "geometry",
        "title": "Isosceles △ABC with AC = BC and Exterior ∠ACD = 144°",
        "caption": r"Since $B\text{-}C\text{-}D$ is a straight line, $\angle ACB = 180^\circ - 144^\circ = 36^\circ = \frac{\pi}{5}$ and $\angle A = \angle B = 72^\circ = \frac{2\pi}{5}$.",
        "viewBox": [0, 0, 440, 300],
        "points": [
            {"id": "B", "x": 95.0, "y": 222.0, "label": "B", "dx": -14, "dy": 14, "style": "vertex"},
            {"id": "C", "x": cx, "y": cy, "label": "C", "dx": 0, "dy": 18, "style": "vertex"},
            {"id": "D", "x": 375.0, "y": 222.0, "label": "D", "dx": 14, "dy": 14, "style": "dot"},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": -6, "dy": -14, "style": "vertex"},
        ],
        "polygons": [{"points": ["A", "B", "C"], "fill": "rgba(15, 118, 110, 0.08)", "stroke": "primary"}],
        "segments": [
            {"from": "B", "to": "C", "color": "primary", "ticks": 1, "thick": True},
            {"from": "C", "to": "A", "color": "primary", "ticks": 1, "thick": True},
            {"from": "A", "to": "B", "color": "primary"},
            {"from": "C", "to": "D", "color": "teal", "dashed": True, "arrows": True},
        ],
        "angleMarkers": [
            {"vertex": "C", "p1": "D", "p2": "A", "radius": 32, "label": "144°", "color": "vermilion"},
            {"vertex": "C", "p1": "A", "p2": "B", "radius": 28, "label": "36°", "color": "teal"},
            {"vertex": "B", "p1": "C", "p2": "A", "radius": 24, "label": "72°", "color": "primary"},
            {"vertex": "A", "p1": "B", "p2": "C", "radius": 24, "label": "72°", "color": "primary"},
        ],
        "annotations": [
            {"x": 220, "y": 272, "text": "∠A = 2π/5,  ∠B = 2π/5,  ∠C = π/5  (AC = BC)", "color": "teal"}
        ],
    }


def _diag_q8_arc() -> dict[str, Any]:
    # Circle center O(210,152), r=92, central angle illustrated cleanly (exaggerated slightly for visual clarity? Wait: keep accurate 22 deg or clear 30 deg with true label θ = π/16)
    cx, cy, r = 210.0, 152.0, 92.0
    ang_deg = 24.0
    bx = round(cx + r * math.cos(math.radians(ang_deg)), 2)
    by = round(cy - r * math.sin(math.radians(ang_deg)), 2)
    return {
        "type": "geometry",
        "title": "Central Angle Subtended by Arc s = 5.5 cm on Radius r = 28 cm",
        "caption": r"Using $s = r\theta$ with $s = 5.5\text{ cm}$ and $r = 28\text{ cm}$ gives $\theta = \frac{5.5}{28} = \frac{11}{56} = \frac{\pi}{16}\text{ rad}$ (taking $\pi = \frac{22}{7}$).",
        "viewBox": [0, 0, 440, 300],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": -14, "dy": 10, "style": "center"},
            {"id": "A", "x": cx + r, "y": cy, "label": "A", "dx": 14, "dy": 4, "style": "vertex"},
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": 14, "dy": -8, "style": "vertex"},
        ],
        "circles": [{"cx": cx, "cy": cy, "r": r, "color": "teal", "label": "r = 28 cm"}],
        "arcs": [{"cx": cx, "cy": cy, "r": r, "startAngle": 0, "endAngle": ang_deg, "color": "vermilion", "label": "s = 5.5 cm"}],
        "segments": [
            {"from": "O", "to": "A", "color": "primary", "label": "r = 28 cm", "labelOffset": [0, 15]},
            {"from": "O", "to": "B", "color": "primary"},
        ],
        "angleMarkers": [
            {"vertex": "O", "p1": "A", "p2": "B", "radius": 44, "label": "θ = π/16", "color": "vermilion"},
        ],
        "annotations": [
            {"x": 220, "y": 274, "text": "s = rθ  ⇒  θ = 5.5 / 28 = 11/56 = π/16 rad  (π = 22/7)", "color": "teal"}
        ],
    }


def _diag_q11_bisector() -> dict[str, Any]:
    # Isosceles △ABC with BA = BC = 185, ∠ABC = 45°, BD bisects ∠ABC
    bx, by, side = 220.0, 44.0, 186.0
    half = math.radians(22.5)
    ax = round(bx - side * math.sin(half), 2)
    ay = round(by + side * math.cos(half), 2)
    cx = round(bx + side * math.sin(half), 2)
    cy = ay
    dx, dy = bx, ay
    return {
        "type": "geometry",
        "title": "Isosceles △ABC (BA = BC, ∠ABC = 45°) with Angle Bisector BD",
        "caption": r"Bisector $BD$ divides $\angle ABC = 45^\circ$ into $\angle ABD = \angle CBD = 22.5^\circ = \frac{\pi}{8}$, while base angles $\angle BAD = \angle BCD = 67.5^\circ = \frac{3\pi}{8}$.",
        "viewBox": [0, 0, 440, 300],
        "points": [
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": 0, "dy": -14, "style": "vertex"},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": -14, "dy": 12, "style": "vertex"},
            {"id": "C", "x": cx, "y": cy, "label": "C", "dx": 14, "dy": 12, "style": "vertex"},
            {"id": "D", "x": dx, "y": dy, "label": "D", "dx": 0, "dy": 18, "style": "dot"},
        ],
        "polygons": [{"points": ["A", "B", "C"], "fill": "rgba(15, 118, 110, 0.08)", "stroke": "primary"}],
        "segments": [
            {"from": "B", "to": "A", "color": "primary", "ticks": 1, "thick": True},
            {"from": "B", "to": "C", "color": "primary", "ticks": 1, "thick": True},
            {"from": "A", "to": "C", "color": "primary"},
            {"from": "B", "to": "D", "color": "vermilion", "dashed": True, "label": "Bisector", "labelOffset": [28, 0]},
        ],
        "rightAngles": [{"vertex": "D", "p1": "B", "p2": "C", "size": 10}],
        "angleMarkers": [
            {"vertex": "B", "p1": "A", "p2": "D", "radius": 38, "label": "π/8", "color": "vermilion"},
            {"vertex": "B", "p1": "D", "p2": "C", "radius": 48, "label": "π/8", "color": "vermilion"},
            {"vertex": "A", "p1": "D", "p2": "B", "radius": 24, "label": "3π/8", "color": "teal"},
            {"vertex": "C", "p1": "B", "p2": "D", "radius": 24, "label": "3π/8", "color": "teal"},
        ],
        "annotations": [
            {"x": 220, "y": 274, "text": "∠ABD = ∠CBD = π/8   |   ∠BAD = ∠BCD = 3π/8", "color": "teal"}
        ],
    }


def _diag_q12_equilateral() -> dict[str, Any]:
    # Equilateral △ABC, BC=130, CE=130, join AE
    bx, by, side = 88.0, 220.0, 130.0
    cx, cy = bx + side, by
    ex, ey = cx + side, by
    ax = bx + side / 2.0
    ay = round(by - side * math.sqrt(3) / 2.0, 2)
    return {
        "type": "geometry",
        "title": "Equilateral △ABC with BC Extended to E (CE = BC)",
        "caption": r"Since $CA = BC = CE$ and $\angle ACE = 180^\circ - 60^\circ = 120^\circ = \frac{2\pi}{3}$, isosceles $\triangle ACE$ has angles $\frac{2\pi}{3}, \frac{\pi}{6}, \frac{\pi}{6}$.",
        "viewBox": [0, 0, 440, 300],
        "points": [
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": -14, "dy": 14, "style": "vertex"},
            {"id": "C", "x": cx, "y": cy, "label": "C", "dx": 0, "dy": 18, "style": "vertex"},
            {"id": "E", "x": ex, "y": ey, "label": "E", "dx": 14, "dy": 14, "style": "vertex"},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": 0, "dy": -14, "style": "vertex"},
        ],
        "polygons": [
            {"points": ["A", "B", "C"], "fill": "rgba(15, 118, 110, 0.08)", "stroke": "primary"},
            {"points": ["A", "C", "E"], "fill": "rgba(220, 38, 38, 0.07)", "stroke": "vermilion"},
        ],
        "segments": [
            {"from": "A", "to": "B", "color": "primary", "ticks": 1},
            {"from": "B", "to": "C", "color": "primary", "ticks": 1},
            {"from": "C", "to": "A", "color": "primary", "ticks": 1, "thick": True},
            {"from": "C", "to": "E", "color": "vermilion", "ticks": 1, "thick": True},
            {"from": "A", "to": "E", "color": "vermilion", "thick": True},
        ],
        "angleMarkers": [
            {"vertex": "C", "p1": "A", "p2": "B", "radius": 24, "label": "60°", "color": "teal"},
            {"vertex": "C", "p1": "E", "p2": "A", "radius": 28, "label": "120°", "color": "vermilion"},
            {"vertex": "E", "p1": "A", "p2": "C", "radius": 34, "label": "30°", "color": "vermilion"},
            {"vertex": "A", "p1": "C", "p2": "E", "radius": 30, "label": "30°", "color": "vermilion"},
        ],
        "annotations": [
            {"x": 220, "y": 274, "text": "Angles of △ACE:  ∠ACE = 2π/3,  ∠CAE = π/6,  ∠AEC = π/6", "color": "teal"}
        ],
    }


def _diag_1rad() -> dict[str, Any]:
    cx, cy, r = 220.0, 152.0, 90.0
    ang = math.radians(57.2958)
    bx = round(cx + r * math.cos(ang), 2)
    by = round(cy - r * math.sin(ang), 2)
    return {
        "type": "geometry",
        "title": "Constant Angle of 1 Radian (Arc Length s = Radius r)",
        "caption": r"When arc $AB$ has length equal to radius $r$, central angle $\angle AOB = 1\text{ rad} = \frac{180^\circ}{\pi} \approx 57^\circ 16' 22''$.",
        "viewBox": [0, 0, 440, 300],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": -14, "dy": 12, "style": "center"},
            {"id": "A", "x": cx + r, "y": cy, "label": "A", "dx": 14, "dy": 2, "style": "vertex"},
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": 12, "dy": -12, "style": "vertex"},
        ],
        "circles": [{"cx": cx, "cy": cy, "r": r, "color": "teal", "label": "Circle (O, r)"}],
        "arcs": [{"cx": cx, "cy": cy, "r": r, "startAngle": 0, "endAngle": 57.3, "color": "vermilion", "label": "s = r"}],
        "segments": [
            {"from": "O", "to": "A", "color": "primary", "label": "r", "labelOffset": [0, 14], "ticks": 1},
            {"from": "O", "to": "B", "color": "primary", "label": "r", "labelOffset": [-15, -6], "ticks": 1},
        ],
        "angleMarkers": [{"vertex": "O", "p1": "A", "p2": "B", "radius": 32, "label": "1 rad", "color": "vermilion"}],
        "annotations": [
            {"x": 220, "y": 274, "text": "1 rad = 180°/π ≈ 57° 16′ 22″ (constant angle)", "color": "teal"}
        ],
    }


def build_ch20() -> tuple[dict[str, Any], dict[str, Any]]:
    pairs = [
        # Q1(i)-(v)
        make_question_pair(
            qid="ch20-ex20-q1",
            number="1(i)–(v)",
            category="Standard",
            en_question=r"Express each of the following in degrees, minutes, and seconds: (i) $832'$, (ii) $6312''$, (iii) $375''$, (iv) $27\frac{1^\circ}{12}$, (v) $72.04^\circ$.",
            en_given=r"Five sexagesimal angle measures in minutes, seconds, fractional degrees, and decimal degrees.",
            en_formula=r"$1^\circ = 60'$, $1' = 60''$, and $1^\circ = 3600''$.",
            en_steps=[
                r"**(i) $832'$:** Divide $832$ by $60$: $832 = 13 \times 60 + 52 \implies 832' = 13^\circ 52'$.",
                r"**(ii) $6312''$:** First divide by $60$ to get minutes: $6312 = 105 \times 60 + 12 \implies 6312'' = 105' 12''$. Now divide $105'$ by $60$: $105 = 1 \times 60 + 45 \implies 105' 12'' = 1^\circ 45' 12''$.",
                r"**(iii) $375''$:** Divide $375$ by $60$: $375 = 6 \times 60 + 15 \implies 375'' = 6' 15''$.",
                r"**(iv) $27\frac{1^\circ}{12}$:** Convert the fractional degree into minutes: $\left(\frac{1}{12}\right)^\circ = \left(\frac{1}{12} \times 60\right)' = 5'$. Thus $27\frac{1^\circ}{12} = 27^\circ 5'$.",
                r"**(v) $72.04^\circ$:** Separate integer and decimal parts: $72.04^\circ = 72^\circ + (0.04 \times 60)' = 72^\circ + 2.4' = 72^\circ 2' + (0.4 \times 60)'' = 72^\circ 2' 24''$.",
            ],
            en_answer=r"(i) $13^\circ 52'$; (ii) $1^\circ 45' 12''$; (iii) $6' 15''$; (iv) $27^\circ 5'$; (v) $72^\circ 2' 24''$.",
            en_consensus=r"Foundational sexagesimal subdivision drill covering all five Q1 sub-parts. Watch the classic trap in (v): $0.04^\circ$ equals $2' 24''$, not $4'$.",
            en_audit=r"All 5 sub-parts match official Answer Key (মিলিয়ে দেখি p.375) and Python exact arithmetic.",
            bn_question=r"নিম্নলিখিতগুলিকে ডিগ্রি, মিনিট ও সেকেন্ডে প্রকাশ করি: (i) $832'$, (ii) $6312''$, (iii) $375''$, (iv) $27\frac{1^\circ}{12}$, (v) $72.04^\circ$।",
            bn_given=r"মিনিট, সেকেন্ড, মিশ্র ভগ্নাংশ ডিগ্রি ও দশমিক ডিগ্রিতে প্রদত্ত পাঁচটি কোণ।",
            bn_formula=r"$1^\circ = 60'$, $1' = 60''$ এবং $1^\circ = 3600''$।",
            bn_steps=[
                r"**(i) $832'$:** $832$-কে $60$ দিয়ে ভাগ করলে ভাগফল $13$ ও ভাগশেষ $52$ হয়। সুতরাং $832' = 13^\circ 52'$।",
                r"**(ii) $6312''$:** প্রথমে $60$ দিয়ে ভাগ করে মিনিট ও সেকেন্ডে নিই: $6312 = 105 \times 60 + 12 \implies 6312'' = 105' 12''$। পুনরায় $105'$-কে $60$ দিয়ে ভাগ করে পাই $105 = 1 \times 60 + 45$। অতএব $6312'' = 1^\circ 45' 12''$।",
                r"**(iii) $375''$:** $375$-কে $60$ দিয়ে ভাগ করে পাই $375 = 6 \times 60 + 15$, অর্থাৎ $375'' = 6' 15''$।",
                r"**(iv) $27\frac{1^\circ}{12}$:** ভগ্নাংশ ডিগ্রিটিকে মিনিটে পরিণত করি: $\left(\frac{1}{12}\right)^\circ = \left(\frac{1}{12} \times 60\right)' = 5'$। সুতরাং $27\frac{1^\circ}{12} = 27^\circ 5'$।",
                r"**(v) $72.04^\circ$:** $72.04^\circ = 72^\circ + (0.04 \times 60)' = 72^\circ + 2.4' = 72^\circ 2' + (0.4 \times 60)'' = 72^\circ 2' 24''$।",
            ],
            bn_answer=r"(i) $13^\circ 52'$; (ii) $1^\circ 45' 12''$; (iii) $6' 15''$; (iv) $27^\circ 5'$; (v) $72^\circ 2' 24''$।",
            bn_consensus=r"কষে দেখি ২০-এর ১ নম্বরের পাঁচটি প্রাথমিক ষষ্টিক রূপান্তর। সতর্কতা: (v) নম্বরে $0.04^\circ$-কে সরাসরি $4'$ না লিখে $60$ দিয়ে গুণ করে $2' 24''$ নির্ণয় করতে হবে।",
            bn_audit=r"পাঁচটি উপ-অংশই মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫) এবং পাইথন যাচাইয়ের সাথে হুবহু মিলেছে।",
            score=56, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2017", "2022"],
            python_check="assert 832==13*60+52 and 6312==1*3600+45*60+12 and 375==6*60+15 and Fraction(1,12)*60==5 and isclose(72+2/60+24/3600, 72.04)",
        ),
        # Q2(i)-(iv)
        make_question_pair(
            qid="ch20-ex20-q2a",
            number="2(i)–(iv)",
            category="Standard",
            en_question=r"Determine the circular (radian) value of each of the following: (i) $60^\circ$, (ii) $135^\circ$, (iii) $-150^\circ$, (iv) $72^\circ$.",
            en_given=r"Four angles given in degrees: $60^\circ$, $135^\circ$, $-150^\circ$, and $72^\circ$.",
            en_formula=r"$180^\circ = \pi\text{ rad} \implies D^\circ = D \times \frac{\pi}{180}\text{ rad}$.",
            en_steps=[
                r"**(i)** $60^\circ = 60 \times \frac{\pi}{180}\text{ rad} = \frac{\pi}{3}\text{ rad}$.",
                r"**(ii)** $135^\circ = 135 \times \frac{\pi}{180}\text{ rad} = \frac{3\pi}{4}\text{ rad}$ (dividing numerator and denominator by $45$).",
                r"**(iii)** $-150^\circ = -150 \times \frac{\pi}{180}\text{ rad} = -\frac{5\pi}{6}\text{ rad}$ (dividing by $30$; preserve the clockwise negative sign).",
                r"**(iv)** $72^\circ = 72 \times \frac{\pi}{180}\text{ rad} = \frac{2\pi}{5}\text{ rad}$ (dividing by $36$).",
            ],
            en_answer=r"(i) $\frac{\pi}{3}$; (ii) $\frac{3\pi}{4}$; (iii) $-\frac{5\pi}{6}$; (iv) $\frac{2\pi}{5}$ (all in radians).",
            en_consensus=r"Core degree-to-radian drill from Kose Dekhi 20 Q2(i)–(iv). Always retain the minus sign for negative clockwise angles such as $-150^\circ$.",
            en_audit=r"Verified against official Answer Key (মিলিয়ে দেখি p.375) and exact Fraction ratios in Python.",
            bn_question=r"নিম্নলিখিতগুলির বৃত্তীয় মান নির্ণয় করি: (i) $60^\circ$, (ii) $135^\circ$, (iii) $-150^\circ$, (iv) $72^\circ$।",
            bn_given=r"ষষ্টিক পদ্ধতিতে প্রদত্ত চারটি কোণ: $60^\circ$, $135^\circ$, $-150^\circ$ ও $72^\circ$।",
            bn_formula=r"$180^\circ = \pi$ রেডিয়ান $\implies D^\circ = D \times \frac{\pi}{180}$ রেডিয়ান।",
            bn_steps=[
                r"**(i)** $60^\circ = 60 \times \frac{\pi}{180}$ রেডিয়ান $= \frac{\pi}{3}$ রেডিয়ান।",
                r"**(ii)** $135^\circ = 135 \times \frac{\pi}{180}$ রেডিয়ান $= \frac{3\pi}{4}$ রেডিয়ান ($45$ দিয়ে কাটাকাটি করে)।",
                r"**(iii)** $-150^\circ = -150 \times \frac{\pi}{180}$ রেডিয়ান $= -\frac{5\pi}{6}$ রেডিয়ান (ঘড়ির কাঁটার দিকে ঋণাত্মক চিহ্ন বজায় রেখে)।",
                r"**(iv)** $72^\circ = 72 \times \frac{\pi}{180}$ রেডিয়ান $= \frac{2\pi}{5}$ রেডিয়ান ($36$ দিয়ে লঘিষ্ঠ করে)।",
            ],
            bn_answer=r"(i) $\frac{\pi}{3}$; (ii) $\frac{3\pi}{4}$; (iii) $-\frac{5\pi}{6}$; (iv) $\frac{2\pi}{5}$ (সকল মান রেডিয়ানে)।",
            bn_consensus=r"ষষ্টিক থেকে বৃত্তীয় রূপান্তরের মূল অনুশীলনী। ঋণাত্মক কোণ $-150^\circ$-এর মাইনাস চিহ্নটি উত্তরে বজায় রাখতে হবে।",
            bn_audit=r"চারটি উত্তরই মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫) ও পাইথন ভগ্নাংশ যাচাইয়ে নির্ভুল।",
            score=58, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019"],
            python_check="assert Fraction(60,180)==Fraction(1,3) and Fraction(135,180)==Fraction(3,4) and Fraction(-150,180)==Fraction(-5,6) and Fraction(72,180)==Fraction(2,5)",
        ),
        # Q2(v)-(viii)
        make_question_pair(
            qid="ch20-ex20-q2b",
            number="2(v)–(viii)",
            category="Standard",
            en_question=r"Determine the circular (radian) value of each of the following: (v) $22^\circ 30'$, (vi) $-62^\circ 30'$, (vii) $52^\circ 52' 30''$, (viii) $40^\circ 16' 24''$.",
            en_given=r"Four compound sexagesimal angles containing degrees, minutes, and seconds.",
            en_formula=r"Convert seconds to minutes ($\div 60$), minutes to degrees ($\div 60$), then multiply degrees by $\frac{\pi}{180}$.",
            en_steps=[
                r"**(v) $22^\circ 30'$:** $22^\circ 30' = \left(22 + \frac{30}{60}\right)^\circ = \frac{45^\circ}{2} = \frac{45}{2} \times \frac{\pi}{180} = \frac{\pi}{8}\text{ rad}$.",
                r"**(vi) $-62^\circ 30'$:** $-62^\circ 30' = -\left(62 + \frac{1}{2}\right)^\circ = -\frac{125^\circ}{2} = -\frac{125}{2} \times \frac{\pi}{180} = -\frac{25\pi}{72}\text{ rad}$.",
                r"**(vii) $52^\circ 52' 30''$:** First $30'' = \frac{1}{2}'$, so $52' 30'' = 52\frac{1}{2}' = \frac{105}{2}' = \frac{105}{2 \times 60}^\circ = \frac{7^\circ}{8}$. Thus $52^\circ + \frac{7^\circ}{8} = \frac{423^\circ}{8}$. Converting to radians: $\frac{423}{8} \times \frac{\pi}{180} = \frac{47\pi}{160}\text{ rad}$ (dividing $423$ and $180$ by $9$).",
                r"**(viii) $40^\circ 16' 24''$:** First $24'' = \frac{24}{60}' = \frac{2}{5}'$, so $16' 24'' = 16\frac{2}{5}' = \frac{82}{5}' = \frac{82}{5 \times 60}^\circ = \frac{41^\circ}{150}$. Total in degrees $= 40 + \frac{41}{150} = \frac{6041^\circ}{150}$. Converting to radians: $\frac{6041}{150} \times \frac{\pi}{180} = \frac{6041\pi}{27000}\text{ rad}$.",
            ],
            en_answer=r"(v) $\frac{\pi}{8}$; (vi) $-\frac{25\pi}{72}$; (vii) $\frac{47}{160}\pi$; (viii) $\frac{6041\pi}{27000}$ (all in radians).",
            en_consensus=r"High-value Q4/Q12 conversion skill: sub-parts (vii) and (viii) test careful step-by-step conversion from seconds $\to$ minutes $\to$ exact fraction of degrees before multiplying by $\frac{\pi}{180}$.",
            en_audit=r"All 4 exact rational coefficients verified against মিলিয়ে দেখি (p.375) via Python Fraction arithmetic.",
            bn_question=r"নিম্নলিখিতগুলির বৃত্তীয় মান নির্ণয় করি: (v) $22^\circ 30'$, (vi) $-62^\circ 30'$, (vii) $52^\circ 52' 30''$, (viii) $40^\circ 16' 24''$।",
            bn_given=r"ডিগ্রি, মিনিট ও সেকেন্ড যুক্ত চারটি মিশ্র ষষ্টিক কোণ।",
            bn_formula=r"প্রথমে সেকেন্ডকে মিনিটে ($\div 60$) ও মিনিটকে ডিগ্রিতে ($\div 60$) পরিণত করে তারপর $\frac{\pi}{180}$ দিয়ে গুণ করতে হবে।",
            bn_steps=[
                r"**(v) $22^\circ 30'$:** $22^\circ 30' = \left(22 + \frac{30}{60}\right)^\circ = \frac{45^\circ}{2} = \frac{45}{2} \times \frac{\pi}{180}$ রেডিয়ান $= \frac{\pi}{8}$ রেডিয়ান।",
                r"**(vi) $-62^\circ 30'$:** $-62^\circ 30' = -\left(62 + \frac{1}{2}\right)^\circ = -\frac{125^\circ}{2} = -\frac{125}{2} \times \frac{\pi}{180}$ রেডিয়ান $= -\frac{25\pi}{72}$ রেডিয়ান।",
                r"**(vii) $52^\circ 52' 30''$:** এখানে $30'' = \frac{1}{2}'$, তাই $52' 30'' = 52\frac{1}{2}' = \frac{105}{2}' = \frac{105}{120}^\circ = \frac{7^\circ}{8}$। অতএব সম্পূর্ণ কোণ $= 52\frac{7^\circ}{8} = \frac{423^\circ}{8}$। বৃত্তীয় মান $= \frac{423}{8} \times \frac{\pi}{180} = \frac{47}{160}\pi$ রেডিয়ান।",
                r"**(viii) $40^\circ 16' 24''$:** এখানে $24'' = \frac{24}{60}' = \frac{2}{5}'$, তাই $16' 24'' = 16\frac{2}{5}' = \frac{82}{5}' = \frac{82}{300}^\circ = \frac{41^\circ}{150}$। সম্পূর্ণ কোণ $= 40 + \frac{41}{150} = \frac{6041^\circ}{150}$। বৃত্তীয় মান $= \frac{6041}{150} \times \frac{\pi}{180} = \frac{6041\pi}{27000}$ রেডিয়ান।",
            ],
            bn_answer=r"(v) $\frac{\pi}{8}$; (vi) $-\frac{25\pi}{72}$; (vii) $\frac{47}{160}\pi$; (viii) $\frac{6041\pi}{27000}$ (সকল মান রেডিয়ানে)।",
            bn_consensus=r"সেকেন্ড ও মিনিট যুক্ত কোণকে বৃত্তীয় মানে নেওয়ার গুরুত্বপূর্ণ অঙ্ক; (vii) ও (viii)-এ ভগ্নাংশে নিখুঁত সরলীকরণ জরুরি।",
            bn_audit=r"চারটি উপ-অংশই মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫) ও পাইথন Fraction যাচাইয়ের সাথে সম্পূর্ণ অভিন্ন।",
            score=76, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023"],
            python_check="assert Fraction(45,2)/180==Fraction(1,8) and Fraction(-125,2)/180==Fraction(-25,72) and (52+Fraction(52,60)+Fraction(30,3600))/180==Fraction(47,160) and (40+Fraction(16,60)+Fraction(24,3600))/180==Fraction(6041,27000)",
        ),
        # Q3
        make_question_pair(
            qid="ch20-ex20-q3",
            number="3",
            category="Word Problem",
            en_question=r"In $\triangle ABC$, $AC = BC$ and side $BC$ is produced to $D$. If $\angle ACD = 144^\circ$, determine the circular value of each angle of $\triangle ABC$.",
            en_given=r"In $\triangle ABC$, $AC = BC$, $BC$ is produced to $D$, and exterior $\angle ACD = 144^\circ$.",
            en_formula=r"Linear pair sum $= 180^\circ$; opposite angles of equal sides are equal; $D^\circ = D \times \frac{\pi}{180}\text{ rad}$.",
            en_steps=[
                r"Since $BC$ is produced to $D$, $\angle ACB$ and $\angle ACD$ form a linear pair:",
                r"$$\angle ACB = 180^\circ - \angle ACD = 180^\circ - 144^\circ = 36^\circ$$",
                r"In $\triangle ABC$, $AC = BC$, so the angles opposite to them are equal: $\angle ABC = \angle BAC$.",
                r"By the exterior angle theorem, $\angle ABC + \angle BAC = \angle ACD = 144^\circ \implies 2\angle ABC = 144^\circ \implies \angle ABC = \angle BAC = 72^\circ$.",
                r"Convert all three interior angles to circular (radian) measure:",
                r"$$\angle BAC = 72 \times \frac{\pi}{180} = \frac{2\pi}{5},\qquad \angle ABC = 72 \times \frac{\pi}{180} = \frac{2\pi}{5},\qquad \angle ACB = 36 \times \frac{\pi}{180} = \frac{\pi}{5}$$",
            ],
            en_answer=r"Circular values of the angles of $\triangle ABC$: $\frac{2\pi}{5}$, $\frac{2\pi}{5}$, and $\frac{\pi}{5}$ radians.",
            en_consensus=r"Classic geometry-trigonometry blend from Kose Dekhi 20 Q3. Sketching the triangle with $AC = BC$ immediately prevents confusing which two angles are equal.",
            en_audit=r"Verified $\frac{2\pi}{5} + \frac{2\pi}{5} + \frac{\pi}{5} = \pi$ and matches মিলিয়ে দেখি (p.375) verbatim.",
            bn_question=r"$\triangle ABC$-এর $AC = BC$ এবং $BC$ বাহুকে $D$ পর্যন্ত বর্ধিত করলাম। যদি $\angle ACD = 144^\circ$ হয়, তবে $ABC$ ত্রিভুজের প্রতিটি কোণের বৃত্তীয় মান নির্ণয় করি।",
            bn_given=r"$\triangle ABC$-এ $AC = BC$, বর্ধিত $BC$-এর উপর $D$ বিন্দু এবং বহিঃস্থ $\angle ACD = 144^\circ$।",
            bn_formula=r"সরলকোণ $= 180^\circ$; সমদ্বিবাহু ত্রিভুজের সমান বাহুর বিপরীত কোণ সমান; $180^\circ = \pi$ রেডিয়ান।",
            bn_steps=[
                r"$BC$ বাহুকে $D$ পর্যন্ত বর্ধিত করায় $\angle ACB$ ও $\angle ACD$ পরস্পর সম্পূরক:",
                r"$$\angle ACB = 180^\circ - \angle ACD = 180^\circ - 144^\circ = 36^\circ$$",
                r"$\triangle ABC$-এ $AC = BC$ হওয়ায় এদের বিপরীত কোণদ্বয় সমান, অর্থাৎ $\angle ABC = \angle BAC$।",
                r"ত্রিভুজের বহিঃস্থ কোণ অন্তঃস্থ বিপরীত কোণদ্বয়ের সমষ্টির সমান: $\angle ABC + \angle BAC = 144^\circ \implies 2\angle ABC = 144^\circ \implies \angle ABC = \angle BAC = 72^\circ$।",
                r"এবার প্রতিটি কোণের বৃত্তীয় মান নির্ণয় করি:",
                r"$$\angle BAC = 72 \times \frac{\pi}{180} = \frac{2\pi}{5},\qquad \angle ABC = \frac{2\pi}{5},\qquad \angle ACB = 36 \times \frac{\pi}{180} = \frac{\pi}{5}$$",
            ],
            bn_answer=r"$\triangle ABC$-এর তিনটি কোণের বৃত্তীয় মান যথাক্রমে $\frac{2\pi}{5}$, $\frac{2\pi}{5}$ এবং $\frac{\pi}{5}$ রেডিয়ান।",
            bn_consensus=r"সমদ্বিবাহু ত্রিভুজ ও বহিঃস্থ কোণের ধর্মের সাথে বৃত্তীয় মানের চমৎকার সংযোগ। ছবি আঁকলে সমান কোণ দুটি ($\angle A = \angle B$) চিহ্নিত করতে ভুল হয় না।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর উত্তর $\frac{2\pi}{5}, \frac{2\pi}{5}, \frac{\pi}{5}$-এর সাথে হুবহু মিলেছে।",
            score=78, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018"],
            python_check="assert 180-144==36 and 144//2==72 and Fraction(72,180)==Fraction(2,5) and Fraction(36,180)==Fraction(1,5)",
            diagram=_diag_q3_isosceles(),
            bn_diagram_title=r"সমদ্বিবাহু $\triangle ABC$ ($AC = BC$) ও বহিঃস্থ কোণ $\angle ACD = 144^\circ$",
            bn_diagram_caption=r"$B\text{-}C\text{-}D$ সরলরেখা হওয়ায় $\angle ACB = 36^\circ = \frac{\pi}{5}$ এবং $\angle A = \angle B = 72^\circ = \frac{2\pi}{5}$।",
        ),
        # Q4
        make_question_pair(
            qid="ch20-ex20-q4",
            number="4",
            category="Word Problem",
            en_question=r"The difference of the two acute angles of a right-angled triangle is $\frac{2\pi}{5}$. Write the values of those two angles in the sexagesimal system.",
            en_given=r"Sum of acute angles $= 90^\circ$; difference $= \frac{2\pi}{5}\text{ rad}$.",
            en_formula=r"$\pi\text{ rad} = 180^\circ$; sum of two acute angles in a right triangle $= 90^\circ$.",
            en_steps=[
                r"Convert the given radian difference into degrees using $\pi\text{ rad} = 180^\circ$:",
                r"$$\frac{2\pi}{5}\text{ rad} = \frac{2 \times 180^\circ}{5} = 72^\circ$$",
                r"Let the two acute angles be $x$ and $y$ ($x > y$). Since the triangle is right-angled:",
                r"$$x + y = 90^\circ \quad \text{--- (i)}, \qquad x - y = 72^\circ \quad \text{--- (ii)}$$",
                r"Adding (i) and (ii): $2x = 162^\circ \implies x = 81^\circ$.",
                r"Substituting into (i): $y = 90^\circ - 81^\circ = 9^\circ$.",
            ],
            en_answer=r"$81^\circ$ and $9^\circ$.",
            en_consensus=r"THE #1 recurring Chapter 20 Madhyamik Q12 (3M) board classic! Always convert $\frac{2\pi}{5}$ to $72^\circ$ first before setting up simultaneous equations.",
            en_audit=r"Verified $81^\circ + 9^\circ = 90^\circ$ and $81^\circ - 9^\circ = 72^\circ = \frac{2\pi}{5}$; matches মিলিয়ে দেখি (p.375) verbatim.",
            bn_question=r"একটি সমকোণী ত্রিভুজের সূক্ষ্মকোণ দুটির অন্তর $\frac{2\pi}{5}$ হলে, ষষ্টিক পদ্ধতিতে ওই কোণদ্বয়ের মান লিখি।",
            bn_given=r"সমকোণী ত্রিভুজের সূক্ষ্মকোণ দুটির সমষ্টি $= 90^\circ$ এবং অন্তর $= \frac{2\pi}{5}$ রেডিয়ান।",
            bn_formula=r"$\pi$ রেডিয়ান $= 180^\circ$; সমকোণী ত্রিভুজের সূক্ষ্মকোণ দুটির যোগফল $= 90^\circ$।",
            bn_steps=[
                r"প্রথমে প্রদত্ত অন্তরটিকে বৃত্তীয় মান থেকে ষষ্টিক মানে রূপান্তর করি:",
                r"$$\frac{2\pi}{5} \implies \frac{2 \times 180^\circ}{5} = 72^\circ$$",
                r"ধরি, সূক্ষ্মকোণ দুটি $x$ এবং $y$ ($x > y$)। শর্তানুসারে:",
                r"$$x + y = 90^\circ \quad \text{--- (i)}, \qquad x - y = 72^\circ \quad \text{--- (ii)}$$",
                r"(i) ও (ii) নং সমীকরণ যোগ করে পাই: $2x = 162^\circ \implies x = 81^\circ$।",
                r"(i) নং সমীকরণে $x = 81^\circ$ বসিয়ে পাই: $y = 90^\circ - 81^\circ = 9^\circ$।",
            ],
            bn_answer=r"$81^\circ$ এবং $9^\circ$।",
            bn_consensus=r"অধ্যায় ২০-এর সবচেয়ে বেশি আসা মাধ্যমিক প্রশ্ন ১২ (৩ নম্বর)-এর অবশ্যপাঠ্য অঙ্ক! প্রথমেই $\frac{2\pi}{5} = 72^\circ$ বের করে নিলে সহসমীকরণটি এক লাইনে সমাধান হয়।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর উত্তর $81^\circ, 9^\circ$ এবং পাইথন যাচাইয়ে নির্ভুল।",
            score=93, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2017", "2023"],
            python_check="assert 81+9==90 and Fraction(81-9,180)==Fraction(2,5)",
        ),
        # Q5
        make_question_pair(
            qid="ch20-ex20-q5",
            number="5",
            category="Standard",
            en_question=r"One angle of a triangle measures $65^\circ$ and the second angle measures $\frac{\pi}{12}$. Calculate and write the sexagesimal and circular values of the third angle.",
            en_given=r"First angle $= 65^\circ$, second angle $= \frac{\pi}{12}\text{ rad}$.",
            en_formula=r"Sum of three angles of a triangle $= 180^\circ$; $\pi\text{ rad} = 180^\circ$.",
            en_steps=[
                r"Convert the second angle from radians to degrees:",
                r"$$\frac{\pi}{12}\text{ rad} = \frac{180^\circ}{12} = 15^\circ$$",
                r"Sum of the first two angles $= 65^\circ + 15^\circ = 80^\circ$.",
                r"Since the sum of all three angles of a triangle is $180^\circ$, the third angle is:",
                r"$$180^\circ - 80^\circ = 100^\circ$$",
                r"Convert $100^\circ$ into circular measure:",
                r"$$100^\circ = 100 \times \frac{\pi}{180}\text{ rad} = \frac{5\pi}{9}\text{ rad}$$",
            ],
            en_answer=r"Sexagesimal value: $100^\circ$; Circular value: $\frac{5\pi}{9}$ radians.",
            en_consensus=r"Clean 2M/3M mixed-unit triangle problem from Kose Dekhi 20 Q5. Make sure to write BOTH sexagesimal ($100^\circ$) and circular ($\frac{5\pi}{9}$) values.",
            en_audit=r"Verified $65^\circ + 15^\circ + 100^\circ = 180^\circ$ and $100/180 = 5/9$; matches মিলিয়ে দেখি (p.375).",
            bn_question=r"একটি ত্রিভুজের একটি কোণের পরিমাপ $65^\circ$ এবং দ্বিতীয়টির পরিমাপ $\frac{\pi}{12}$; তৃতীয় কোণটির ষষ্টিক ও বৃত্তীয় মান হিসাব করে লিখি।",
            bn_given=r"প্রথম কোণ $= 65^\circ$, দ্বিতীয় কোণ $= \frac{\pi}{12}$ রেডিয়ান।",
            bn_formula=r"ত্রিভুজের তিনটি কোণের সমষ্টি $= 180^\circ$; $\pi$ রেডিয়ান $= 180^\circ$।",
            bn_steps=[
                r"দ্বিতীয় কোণটিকে বৃত্তীয় মান থেকে ষষ্টিক মানে প্রকাশ করি:",
                r"$$\frac{\pi}{12} \implies \frac{180^\circ}{12} = 15^\circ$$",
                r"প্রদত্ত দুটি কোণের সমষ্টি $= 65^\circ + 15^\circ = 80^\circ$।",
                r"অতএব ত্রিভুজটির তৃতীয় কোণের ষষ্টিক মান $= 180^\circ - 80^\circ = 100^\circ$।",
                r"তৃতীয় কোণটিকে বৃত্তীয় মানে পরিণত করি:",
                r"$$100^\circ = 100 \times \frac{\pi}{180} = \frac{5\pi}{9}$$",
                r"সুতরাং তৃতীয় কোণের বৃত্তীয় মান $= \frac{5\pi}{9}$ রেডিয়ান।",
            ],
            bn_answer=r"ষষ্টিক মান $100^\circ$ এবং বৃত্তীয় মান $\frac{5\pi}{9}$ রেডিয়ান।",
            bn_consensus=r"মিশ্র এককে প্রদত্ত ত্রিভুজের কোণ নির্ণয়ের সহজ ও জনপ্রিয় প্রশ্ন। ষষ্টিক ও বৃত্তীয় উভয় মানই লিখবে।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর উত্তর $100^\circ, \frac{5\pi}{9}$-এর সাথে হুবহু মিলেছে।",
            score=72, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2020"],
            python_check="assert 180-(65+180//12)==100 and Fraction(100,180)==Fraction(5,9)",
        ),
        # Q6
        make_question_pair(
            qid="ch20-ex20-q6",
            number="6",
            category="Standard",
            en_question=r"If the sum of two angles is $135^\circ$ and their difference is $\frac{\pi}{12}$, calculate and write the sexagesimal and circular values of the two angles.",
            en_given=r"$x + y = 135^\circ$ and $x - y = \frac{\pi}{12}\text{ rad}$.",
            en_formula=r"$\pi\text{ rad} = 180^\circ$; solving simultaneous linear equations.",
            en_steps=[
                r"Convert the difference to degrees: $\frac{\pi}{12}\text{ rad} = \frac{180^\circ}{12} = 15^\circ$.",
                r"Let the two angles be $x$ and $y$ ($x > y$):",
                r"$$x + y = 135^\circ \quad \text{--- (i)}, \qquad x - y = 15^\circ \quad \text{--- (ii)}$$",
                r"Adding (i) and (ii): $2x = 150^\circ \implies x = 75^\circ$.",
                r"Subtracting (ii) from (i): $2y = 120^\circ \implies y = 60^\circ$.",
                r"Convert both angles to circular measure:",
                r"$$x = 75 \times \frac{\pi}{180} = \frac{5\pi}{12}\text{ rad}, \qquad y = 60 \times \frac{\pi}{180} = \frac{\pi}{3}\text{ rad}$$",
            ],
            en_answer=r"Sexagesimal: $75^\circ, 60^\circ$; Circular: $\frac{5\pi}{12}, \frac{\pi}{3}$ radians.",
            en_consensus=r"Must-Do Madhyamik Q12 (3M) mixed-unit linear system directly from Kose Dekhi 20 Q6! Always present both sexagesimal and circular measures.",
            en_audit=r"Verified $75+60=135$, $75-60=15=\frac{\pi}{12}$; exact match with মিলিয়ে দেখি (p.375).",
            bn_question=r"দুটি কোণের সমষ্টি $135^\circ$ এবং তাদের অন্তর $\frac{\pi}{12}$ হলে, কোণ দুটির ষষ্টিক ও বৃত্তীয় মান হিসাব করে লিখি।",
            bn_given=r"$x + y = 135^\circ$ এবং $x - y = \frac{\pi}{12}$ রেডিয়ান।",
            bn_formula=r"$\pi$ রেডিয়ান $= 180^\circ$; দুই চলবিশিষ্ট সহসমীকরণ সমাধান।",
            bn_steps=[
                r"কোণ দুটির অন্তরকে ডিগ্রিতে প্রকাশ করি: $\frac{\pi}{12}$ রেডিয়ান $= \frac{180^\circ}{12} = 15^\circ$।",
                r"ধরি, কোণ দুটি $x$ এবং $y$ ($x > y$)। শর্তানুসারে:",
                r"$$x + y = 135^\circ \quad \text{--- (i)}, \qquad x - y = 15^\circ \quad \text{--- (ii)}$$",
                r"(i) ও (ii) যোগ করে পাই: $2x = 150^\circ \implies x = 75^\circ$।",
                r"(i) থেকে (ii) বিয়োগ করে পাই: $2y = 120^\circ \implies y = 60^\circ$।",
                r"এখন উভয় কোণের বৃত্তীয় মান নির্ণয় করি:",
                r"$$x = 75 \times \frac{\pi}{180} = \frac{5\pi}{12}, \qquad y = 60 \times \frac{\pi}{180} = \frac{\pi}{3}$$",
            ],
            bn_answer=r"ষষ্টিক মান: $75^\circ, 60^\circ$; বৃত্তীয় মান: $\frac{5\pi}{12}, \frac{\pi}{3}$ রেডিয়ান।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ১২ (৩ নম্বর)-এর অবশ্যপাঠ্য সহসমীকরণ! উভয় সমীকরণকে একই এককে এনে সমাধান করবে এবং ষষ্টিক ও বৃত্তীয় উভয় মান লিখবে।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর উত্তর $75^\circ, 60^\circ; \frac{5\pi}{12}, \frac{\pi}{3}$-এর সাথে হুবহু মিলেছে।",
            score=90, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2019", "2024"],
            python_check="assert 75+60==135 and 75-60==15 and Fraction(75,180)==Fraction(5,12) and Fraction(60,180)==Fraction(1,3)",
        ),
        # Q7
        make_question_pair(
            qid="ch20-ex20-q7",
            number="7",
            category="Standard",
            en_question=r"If the ratio of the three angles of a triangle is $2 : 3 : 4$, calculate and write the circular value of the greatest angle of the triangle.",
            en_given=r"Ratio of angles of a triangle $= 2 : 3 : 4$.",
            en_formula=r"Sum of interior angles of a triangle $= 180^\circ = \pi\text{ rad}$.",
            en_steps=[
                r"Let the three angles of the triangle be $2x$, $3x$, and $4x$ ($x > 0$).",
                r"Since the sum of the three angles is $180^\circ$ (or $\pi$ radians):",
                r"$$2x + 3x + 4x = 180^\circ \implies 9x = 180^\circ \implies x = 20^\circ$$",
                r"Therefore, the greatest angle is $4x = 4 \times 20^\circ = 80^\circ$.",
                r"Convert $80^\circ$ into circular measure:",
                r"$$80^\circ = 80 \times \frac{\pi}{180}\text{ rad} = \frac{4\pi}{9}\text{ rad}$$",
                r"(Alternative direct radian shortcut: $\frac{4}{2+3+4} \times \pi = \frac{4\pi}{9}\text{ rad}$.)"
            ],
            en_answer=r"$\frac{4\pi}{9}$ radians.",
            en_consensus=r"High-priority Q4 (2M) ratio problem from Kose Dekhi 20 Q7. Using the direct radian proportion $\frac{4}{9}\pi$ solves it in two clean lines!",
            en_audit=r"Verified $\frac{4}{2+3+4}\pi = \frac{4\pi}{9}$ matches মিলিয়ে দেখি (p.375) verbatim.",
            bn_question=r"একটি ত্রিভুজের কোণ তিনটির অনুপাত $2 : 3 : 4$ হলে, ত্রিভুজটির বৃহত্তম কোণটির বৃত্তীয় মান হিসাব করে লিখি।",
            bn_given=r"ত্রিভুজের তিনটি কোণের অনুপাত $= 2 : 3 : 4$।",
            bn_formula=r"ত্রিভুজের তিনটি কোণের সমষ্টি $= 180^\circ = \pi$ রেডিয়ান।",
            bn_steps=[
                r"ধরি, ত্রিভুজটির তিনটি কোণ যথাক্রমে $2x$, $3x$ এবং $4x$ ($x > 0$)।",
                r"ত্রিভুজের তিন কোণের সমষ্টি $180^\circ$ হওয়ায়:",
                r"$$2x + 3x + 4x = 180^\circ \implies 9x = 180^\circ \implies x = 20^\circ$$",
                r"অতএব বৃহত্তম কোণটি $= 4x = 4 \times 20^\circ = 80^\circ$।",
                r"$80^\circ$-কে বৃত্তীয় মানে পরিণত করি:",
                r"$$80^\circ = 80 \times \frac{\pi}{180} = \frac{4\pi}{9}$$",
                r"সুতরাং বৃহত্তম কোণটির বৃত্তীয় মান $= \frac{4\pi}{9}$ রেডিয়ান।"
            ],
            bn_answer=r"$\frac{4\pi}{9}$ রেডিয়ান।",
            bn_consensus=r"প্রশ্ন ৪ (২ নম্বর)-এর অতি জনপ্রিয় অঙ্ক; সরাসরি আনুপাতিক ভাগহার $\frac{4}{2+3+4} \times \pi = \frac{4\pi}{9}$ ব্যবহার করেও উত্তর যাচাই করা যায়।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর উত্তর $\frac{4\pi}{9}$-এর সাথে হুবহু মিলেছে।",
            score=80, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2020", "2024"],
            python_check="assert Fraction(4, 2+3+4)==Fraction(4,9) and Fraction(80,180)==Fraction(4,9)",
        ),
        # Q8
        make_question_pair(
            qid="ch20-ex20-q8",
            number="8",
            category="Standard",
            en_question=r"The radius of a circle is $28\text{ cm}$. Calculate and write the circular value of the central angle subtended by an arc of length $5.5\text{ cm}$ in this circle.",
            en_given=r"Radius $r = 28\text{ cm}$, arc length $s = 5.5\text{ cm}$, $\pi = \frac{22}{7}$.",
            en_formula=r"$s = r\theta \implies \theta = \frac{s}{r}$ (where $\theta$ is in radians).",
            en_steps=[
                r"Apply the arc-length relation $s = r\theta$ to compute the central angle $\theta$ in radians:",
                r"$$\theta = \frac{s}{r} = \frac{5.5}{28} = \frac{55}{280} = \frac{11}{56}\text{ rad}$$",
                r"Express $\frac{11}{56}$ in terms of $\pi$ using $\pi = \frac{22}{7}$:",
                r"$$\theta = \frac{11}{56} = \frac{1}{16} \times \frac{22}{7} = \frac{\pi}{16}\text{ rad}$$",
            ],
            en_answer=r"$\frac{\pi}{16}$ radians (taking $\pi = \frac{22}{7}$).",
            en_consensus=r"Must-Do WBBSE Kose Dekhi 20 Q8 board classic uniting $s = r\theta$ with the exact $\pi = \frac{22}{7}$ substitution ($\frac{11}{56} = \frac{\pi}{16}$).",
            en_audit=r"Verified $\frac{5.5}{28} = \frac{11}{56} = \frac{1}{16} \times \frac{22}{7}$; exact match with মিলিয়ে দেখি (p.375).",
            bn_question=r"একটি বৃত্তের ব্যাসার্ধের দৈর্ঘ্য $28$ সেমি.। এই বৃত্তে $5.5$ সেমি. দৈর্ঘ্যের বৃত্তচাপ দ্বারা ধৃত কেন্দ্রীয় কোণটির বৃত্তীয় মান হিসাব করে লিখি।",
            bn_given=r"বৃত্তের ব্যাসার্ধ $r = 28$ সেমি., বৃত্তচাপের দৈর্ঘ্য $s = 5.5$ সেমি., $\pi = \frac{22}{7}$।",
            bn_formula=r"$s = r\theta \implies \theta = \frac{s}{r}$ (যেখানে $\theta$ বৃত্তীয় মানে প্রকাশিত)।",
            bn_steps=[
                r"$s = r\theta$ সূত্র প্রয়োগ করে কেন্দ্রে উৎপন্ন কোণ $\theta$-এর বৃত্তীয় মান নির্ণয় করি:",
                r"$$\theta = \frac{s}{r} = \frac{5.5}{28} = \frac{55}{280} = \frac{11}{56}$$",
                r"এখন $\pi = \frac{22}{7}$ ধরে $\frac{11}{56}$-কে $\pi$-এর মাধ্যমে প্রকাশ করি:",
                r"$$\theta = \frac{11}{56} = \frac{1}{16} \times \frac{22}{7} = \frac{\pi}{16}$$",
                r"সুতরাং কেন্দ্রীয় কোণটির বৃত্তীয় মান $= \frac{\pi}{16}$ রেডিয়ান।",
            ],
            bn_answer=r"$\frac{\pi}{16}$ রেডিয়ান ($\pi = \frac{22}{7}$ ধরে)।",
            bn_consensus=r"কষে দেখি ২০-এর ৮ নম্বর মাধ্যমিকের অবশ্যপাঠ্য অঙ্ক! $\frac{11}{56}$-কে $\frac{1}{16} \times \frac{22}{7} = \frac{\pi}{16}$ রূপে সাজানোই এই অঙ্কের মূল কৌশল।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর উত্তর $\frac{\pi}{16}$ এবং পাইথন Fraction যাচাইয়ে নির্ভুল।",
            score=91, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2023"],
            python_check="assert Fraction(55,280)==Fraction(11,56) and Fraction(11,56)==Fraction(22,7)/16",
            diagram=_diag_q8_arc(),
            bn_diagram_title=r"$r = 28$ সেমি. ব্যাসার্ধের বৃত্তে $s = 5.5$ সেমি. বৃত্তচাপের কেন্দ্রীয় কোণ",
            bn_diagram_caption=r"$s = r\theta$ সূত্রানুসারে $\theta = \frac{5.5}{28} = \frac{11}{56} = \frac{\pi}{16}$ রেডিয়ান ($\pi = \frac{22}{7}$ ধরে)।",
        ),
        # Q9
        make_question_pair(
            qid="ch20-ex20-q9",
            number="9",
            category="Standard",
            en_question=r"Two arcs of unequal lengths of a circle subtend angles at the centre in the ratio $5 : 2$. If the sexagesimal value of the second angle is $30^\circ$, calculate and write the sexagesimal and circular values of the first angle.",
            en_given=r"Ratio of central angles $= 5 : 2$; second angle $= 30^\circ$.",
            en_formula=r"Direct proportion; $D^\circ = D \times \frac{\pi}{180}\text{ rad}$.",
            en_steps=[
                r"Let the two central angles be $5x$ and $2x$ ($x > 0$).",
                r"By the given condition, the second angle is $30^\circ$:",
                r"$$2x = 30^\circ \implies x = 15^\circ$$",
                r"Therefore, the sexagesimal value of the first angle is:",
                r"$$5x = 5 \times 15^\circ = 75^\circ$$",
                r"Convert $75^\circ$ into circular measure:",
                r"$$75^\circ = 75 \times \frac{\pi}{180}\text{ rad} = \frac{5\pi}{12}\text{ rad}$$",
            ],
            en_answer=r"Sexagesimal value: $75^\circ$; Circular value: $\frac{5\pi}{12}$ radians.",
            en_consensus=r"Clean ratio-and-conversion question from Kose Dekhi 20 Q9 frequently tested in Q4 (2M VSA).",
            en_audit=r"Verified $75:30 = 5:2$ and $75/180 = 5/12$; matches মিলিয়ে দেখি (p.375).",
            bn_question=r"একটি বৃত্তের অসমান দৈর্ঘ্যের দুটি চাপ কেন্দ্রে যে কোণ ধারণ করে আছে তার অনুপাত $5 : 2$ এবং দ্বিতীয় কোণটির ষষ্টিক মান $30^\circ$ হলে, প্রথম কোণটির ষষ্টিক মান ও বৃত্তীয় মান হিসাব করে লিখি।",
            bn_given=r"কেন্দ্রস্থ কোণ দুটির অনুপাত $= 5 : 2$ এবং দ্বিতীয় কোণ $= 30^\circ$।",
            bn_formula=r"সরল অনুপাত এবং $D^\circ = D \times \frac{\pi}{180}$ রেডিয়ান।",
            bn_steps=[
                r"ধরি, কেন্দ্রস্থ কোণ দুটি যথাক্রমে $5x$ এবং $2x$ ($x > 0$)।",
                r"শর্তানুসারে দ্বিতীয় কোণটির মান $30^\circ$:",
                r"$$2x = 30^\circ \implies x = 15^\circ$$",
                r"অতএব প্রথম কোণটির ষষ্টিক মান $= 5x = 5 \times 15^\circ = 75^\circ$।",
                r"$75^\circ$-কে বৃত্তীয় মানে পরিণত করি:",
                r"$$75^\circ = 75 \times \frac{\pi}{180} = \frac{5\pi}{12}$$",
                r"সুতরাং প্রথম কোণটির বৃত্তীয় মান $= \frac{5\pi}{12}$ রেডিয়ান।",
            ],
            bn_answer=r"ষষ্টিক মান $75^\circ$ এবং বৃত্তীয় মান $\frac{5\pi}{12}$ রেডিয়ান।",
            bn_consensus=r"কষে দেখি ২০-এর ৯ নম্বর সহজ ও নম্বর-তোলা প্রশ্ন; প্রশ্ন ৪ (২ নম্বর)-এ আসার উপযোগী।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর উত্তর $75^\circ, \frac{5\pi}{12}$-এর সাথে হুবহু মিলেছে।",
            score=68, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2022"],
            python_check="assert 5*(30//2)==75 and Fraction(75,180)==Fraction(5,12)",
        ),
        # Q10
        make_question_pair(
            qid="ch20-ex20-q10",
            number="10",
            category="Word Problem",
            en_question=r"A rotating ray has generated an angle of $-5\frac{1}{12}\pi$. Calculate and write in which direction and how many complete revolutions the ray has made, and how many more degrees it has rotated thereafter.",
            en_given=r"Generated trigonometric angle $\theta = -5\frac{1}{12}\pi\text{ rad}$.",
            en_formula=r"Negative angle $\implies$ clockwise rotation; $1$ complete revolution $= 2\pi\text{ rad} = 360^\circ$.",
            en_steps=[
                r"Since the angle $-5\frac{1}{12}\pi$ carries a **negative ($-$) sign**, the rotating ray has rotated in the **clockwise direction**.",
                r"Express the magnitude as an improper fraction of $\pi$ and convert into degrees ($\pi = 180^\circ$):",
                r"$$5\frac{1}{12}\pi = \frac{61\pi}{12} = \frac{61 \times 180^\circ}{12} = 61 \times 15^\circ = 915^\circ$$",
                r"Divide $915^\circ$ by $360^\circ$ (one complete revolution):",
                r"$$915^\circ = 2 \times 360^\circ + 195^\circ$$",
                r"(Equivalently in radians: $5\frac{1}{12}\pi = 2(2\pi) + \frac{13\pi}{12}$, where $\frac{13\pi}{12} = 195^\circ$.)",
                r"Hence, the ray has made $2$ complete revolutions clockwise and then generated a further $195^\circ$ angle.",
            ],
            en_answer=r"The ray made $2$ complete revolutions in the clockwise direction and then generated a further angle of $195^\circ$.",
            en_consensus=r"Must-Do conceptual Q12 problem from Kose Dekhi 20 Q10 testing signed rotation direction (negative = clockwise) and decomposing large angles into full $360^\circ$ turns plus remainder.",
            en_audit=r"Verified $61 \times 15 = 915 = 2 \times 360 + 195$; exact match with মিলিয়ে দেখি (p.375).",
            bn_question=r"একটি ঘূর্ণায়মান রশ্মি $-5\frac{1}{12}\pi$ কোণ উৎপন্ন করেছে। রশ্মিটি কোনদিকে কতবার পূর্ণ আবর্তন করেছে এবং তারপরে আরও কত ডিগ্রি কোণ উৎপন্ন করেছে তা হিসাব করে লিখি।",
            bn_given=r"উৎপন্ন ত্রিকোণমিতিক কোণ $= -5\frac{1}{12}\pi$ রেডিয়ান।",
            bn_formula=r"ঋণাত্মক চিহ্ন $\implies$ ঘড়ির কাঁটার দিকে আবর্তন; $1$ বার পূর্ণ আবর্তন $= 2\pi$ রেডিয়ান $= 360^\circ$।",
            bn_steps=[
                r"কোণটি ঋণাত্মক ($-$) চিহ্নযুক্ত হওয়ায় ঘূর্ণায়মান রশ্মিটি **ঘড়ির কাঁটার দিকে** ঘুরেছে।",
                r"কোণটির সাংখ্যমানকে ষষ্টিক পদ্ধতিতে (ডিগ্রিতে) রূপান্তর করি ($\pi = 180^\circ$):",
                r"$$5\frac{1}{12}\pi = \frac{61\pi}{12} \implies \frac{61 \times 180^\circ}{12} = 61 \times 15^\circ = 915^\circ$$",
                r"এবার $915^\circ$-কে $360^\circ$ দিয়ে ভাগ করে পূর্ণ আবর্তন সংখ্যা ও অবশিষ্ট কোণ নির্ণয় করি:",
                r"$$915^\circ = 2 \times 360^\circ + 195^\circ$$",
                r"অতএব রশ্মিটি ঘড়ির কাঁটার দিকে $2$ বার পূর্ণ আবর্তন করেছে এবং তারপরে আরও $195^\circ$ কোণ উৎপন্ন করেছে।",
            ],
            bn_answer=r"ঘড়ির কাঁটার দিকে $2$ বার পূর্ণ আবর্তন করেছে এবং তারপরে আরও $195^\circ$ কোণ উৎপন্ন করেছে।",
            bn_consensus=r"কষে দেখি ২০-এর ১০ নম্বর অতি গুরুত্বপূর্ণ ধারণাগত অঙ্ক! ঋণাত্মক চিহ্ন থেকে 'ঘড়ির কাঁটার দিকে' উল্লেখ না করলে নম্বর কাটা যায়।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর উত্তর 'ঘড়ির কাঁটার দিকে 2বার পূর্ণ আবর্তন করেছে এবং তারপরে 195° কোণ উৎপন্ন করেছে'-এর সাথে হুবহু মিলেছে।",
            score=88, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2023"],
            python_check="assert Fraction(61,12)*180==915 and 915//360==2 and 915%360==195",
        ),
        # Q11
        make_question_pair(
            qid="ch20-ex20-q11",
            number="11",
            category="Word Problem",
            en_question=r"$ABC$ is an isosceles triangle whose included angle between the two equal sides is $\angle ABC = 45^\circ$. The bisector of $\angle ABC$ intersects side $AC$ at $D$. Determine the circular values of $\angle ABD$, $\angle BAD$, $\angle CBD$, and $\angle BCD$.",
            en_given=r"Isosceles $\triangle ABC$ with $BA = BC$, $\angle ABC = 45^\circ$, and $BD$ bisects $\angle ABC$ meeting $AC$ at $D$.",
            en_formula=r"Base angles of an isosceles triangle are equal; $D^\circ = D \times \frac{\pi}{180}\text{ rad}$.",
            en_steps=[
                r"Since $BD$ bisects $\angle ABC = 45^\circ$, the two half-angles are equal:",
                r"$$\angle ABD = \angle CBD = \frac{45^\circ}{2} = \frac{45}{2} \times \frac{\pi}{180}\text{ rad} = \frac{\pi}{8}\text{ rad}$$",
                r"In isosceles $\triangle ABC$, $BA = BC$ implies $\angle BAC = \angle BCA$. By angle-sum property:",
                r"$$\angle BAC + \angle BCA = 180^\circ - 45^\circ = 135^\circ \implies \angle BAC = \angle BCA = \frac{135^\circ}{2}$$",
                r"Notice $\angle BAD = \angle BAC$ and $\angle BCD = \angle BCA$. Convert $\frac{135^\circ}{2}$ to radians:",
                r"$$\angle BAD = \angle BCD = \frac{135}{2} \times \frac{\pi}{180}\text{ rad} = \frac{3\pi}{8}\text{ rad}$$",
            ],
            en_answer=r"$\angle ABD = \frac{\pi}{8}$, $\angle BAD = \frac{3\pi}{8}$, $\angle CBD = \frac{\pi}{8}$, $\angle BCD = \frac{3\pi}{8}$ (all in radians).",
            en_consensus=r"Important geometric-angle problem from Kose Dekhi 20 Q11. Notice that in each half-triangle $\triangle ABD$ and $\triangle CBD$, $\frac{\pi}{8} + \frac{3\pi}{8} = \frac{\pi}{2}$, confirming $BD \perp AC$!",
            en_audit=r"All four angles verified in Python and match মিলিয়ে দেখি (p.375) verbatim.",
            bn_question=r"$ABC$ একটি সমদ্বিবাহু ত্রিভুজ অঙ্কন করেছি যার সমান বাহুদ্বয়ের অন্তর্ভুক্ত কোণ $\angle ABC = 45^\circ$; $\angle ABC$-এর সমদ্বিখণ্ডক $AC$ বাহুকে $D$ বিন্দুতে ছেদ করেছে। $\angle ABD$, $\angle BAD$, $\angle CBD$ এবং $\angle BCD$-এর বৃত্তীয় মান নির্ণয় করি।",
            bn_given=r"সমদ্বিবাহু $\triangle ABC$-এ $BA = BC$, $\angle ABC = 45^\circ$ এবং $\angle ABC$-এর সমদ্বিখণ্ডক $BD$।",
            bn_formula=r"সমদ্বিবাহু ত্রিভুজের ভূমি-সংলগ্ন কোণ দুটি সমান; $D^\circ = D \times \frac{\pi}{180}$ রেডিয়ান।",
            bn_steps=[
                r"যেহেতু $BD$ রেখাংশ $\angle ABC = 45^\circ$-এর সমদ্বিখণ্ডক, তাই:",
                r"$$\angle ABD = \angle CBD = \frac{45^\circ}{2} = \frac{45}{2} \times \frac{\pi}{180} = \frac{\pi}{8}$$",
                r"অর্থাৎ $\angle ABD = \frac{\pi}{8}$ রেডিয়ান এবং $\angle CBD = \frac{\pi}{8}$ রেডিয়ান।",
                r"আবার $BA = BC$ হওয়ায় $\angle BAC = \angle BCA$। ত্রিভুজের তিন কোণের সমষ্টি $180^\circ$ অনুসারে:",
                r"$$\angle BAC = \angle BCA = \frac{180^\circ - 45^\circ}{2} = \frac{135^\circ}{2}$$",
                r"এখানে $\angle BAD = \angle BAC$ এবং $\angle BCD = \angle BCA$। বৃত্তীয় মানে প্রকাশ করে পাই:",
                r"$$\angle BAD = \angle BCD = \frac{135}{2} \times \frac{\pi}{180} = \frac{3\pi}{8}$$",
            ],
            bn_answer=r"$\angle ABD = \frac{\pi}{8}$, $\angle BAD = \frac{3\pi}{8}$, $\angle CBD = \frac{\pi}{8}$ এবং $\angle BCD = \frac{3\pi}{8}$ রেডিয়ান।",
            bn_consensus=r"সমদ্বিবাহু ত্রিভুজের শীর্ষকোণের সমদ্বিখণ্ডক সংক্রান্ত চমৎকার অঙ্ক; প্রতিটি অংশে $\frac{\pi}{8} + \frac{3\pi}{8} = \frac{\pi}{2}$ হওয়ায় $BD \perp AC$ যাচাই হয়।",
            bn_audit=r"চারটি কোণের মানই মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর সাথে হুবহু মিলেছে।",
            score=76, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2019"],
            python_check="assert Fraction(45,2)/180==Fraction(1,8) and Fraction(135,2)/180==Fraction(3,8) and Fraction(1,8)+Fraction(3,8)==Fraction(1,2)",
            diagram=_diag_q11_bisector(),
            bn_diagram_title=r"সমদ্বিবাহু $\triangle ABC$ ($BA = BC, \angle ABC = 45^\circ$) ও সমদ্বিখণ্ডক $BD$",
            bn_diagram_caption=r"$BD$ সমদ্বিখণ্ডক হওয়ায় $\angle ABD = \angle CBD = \frac{\pi}{8}$ এবং ভূমি-সংলগ্ন কোণ $\angle BAD = \angle BCD = \frac{3\pi}{8}$।",
        ),
        # Q12
        make_question_pair(
            qid="ch20-ex20-q12",
            number="12",
            category="Word Problem",
            en_question=r"The base $BC$ of an equilateral triangle $ABC$ is produced to a point $E$ such that $CE = BC$. Join $A, E$ and determine the circular values of the angles of $\triangle ACE$.",
            en_given=r"Equilateral $\triangle ABC$ ($AB = BC = CA$, each angle $= 60^\circ$) with $BC$ produced to $E$ so that $CE = BC$.",
            en_formula=r"Linear pair sum $= 180^\circ$; angles opposite equal sides are equal; $180^\circ = \pi\text{ rad}$.",
            en_steps=[
                r"Since $\triangle ABC$ is equilateral, $AB = BC = CA$ and $\angle ACB = 60^\circ$.",
                r"Since $B\text{-}C\text{-}E$ is a straight line, the adjacent supplementary angle is:",
                r"$$\angle ACE = 180^\circ - \angle ACB = 180^\circ - 60^\circ = 120^\circ$$",
                r"Given $CE = BC$ and $BC = CA$, we get $CA = CE$. Thus $\triangle ACE$ is isosceles with $\angle CAE = \angle CEA$.",
                r"By the angle-sum property of $\triangle ACE$:",
                r"$$\angle CAE = \angle CEA = \frac{180^\circ - 120^\circ}{2} = 30^\circ$$",
                r"Convert the three angles of $\triangle ACE$ into circular measure:",
                r"$$\angle ACE = 120 \times \frac{\pi}{180} = \frac{2\pi}{3},\qquad \angle CAE = \angle CEA = 30 \times \frac{\pi}{180} = \frac{\pi}{6}$$",
            ],
            en_answer=r"Circular values of the angles of $\triangle ACE$: $\frac{2\pi}{3}$, $\frac{\pi}{6}$, and $\frac{\pi}{6}$ radians.",
            en_consensus=r"Popular Kose Dekhi 20 Q12 geometry-trig bridge! Key link: $CE = BC = CA$ immediately makes $\triangle ACE$ isosceles.",
            en_audit=r"Verified $120^\circ = \frac{2\pi}{3}$, $30^\circ = \frac{\pi}{6}$, sum $= \pi$; matches মিলিয়ে দেখি (p.375).",
            bn_question=r"$ABC$ সমবাহু ত্রিভুজের $BC$ ভূমিকে $E$ বিন্দু পর্যন্ত এমনভাবে বর্ধিত করলাম যেন $CE = BC$ হয়। $A, E$ যুক্ত করে $ACE$ ত্রিভুজের কোণগুলির বৃত্তীয় মান নির্ণয় করি।",
            bn_given=r"সমবাহু $\triangle ABC$ ($AB = BC = CA$, প্রতিটি কোণ $= 60^\circ$) এবং বর্ধিত $BC$-এর উপর $CE = BC$।",
            bn_formula=r"সরলকোণ $= 180^\circ$; সমান বাহুর বিপরীত কোণ সমান; $180^\circ = \pi$ রেডিয়ান।",
            bn_steps=[
                r"$\triangle ABC$ সমবাহু হওয়ায় $AB = BC = CA$ এবং $\angle ACB = 60^\circ$।",
                r"$B\text{-}C\text{-}E$ একই সরলরেখায় থাকায়:",
                r"$$\angle ACE = 180^\circ - \angle ACB = 180^\circ - 60^\circ = 120^\circ$$",
                r"যেহেতু $CE = BC$ এবং $BC = CA$, তাই $CA = CE$। ফলে $\triangle ACE$ সমদ্বিবাহু এবং $\angle CAE = \angle CEA$।",
                r"ত্রিভুজটির তিন কোণের সমষ্টি $180^\circ$ হওয়ায়:",
                r"$$\angle CAE = \angle CEA = \frac{180^\circ - 120^\circ}{2} = 30^\circ$$",
                r"কোণ তিনটিকে বৃত্তীয় মানে প্রকাশ করে পাই:",
                r"$$\angle ACE = 120 \times \frac{\pi}{180} = \frac{2\pi}{3},\qquad \angle CAE = \angle CEA = 30 \times \frac{\pi}{180} = \frac{\pi}{6}$$",
            ],
            bn_answer=r"$\triangle ACE$-এর কোণগুলির বৃত্তীয় মান যথাক্রমে $\frac{2\pi}{3}$, $\frac{\pi}{6}$ এবং $\frac{\pi}{6}$ রেডিয়ান।",
            bn_consensus=r"সমবাহু ত্রিভুজ থেকে সমদ্বিবাহু $\triangle ACE$ গঠনের সুন্দর জ্যামিতিক প্রমাণ ও বৃত্তীয় মান নির্ণয়।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর উত্তর $\frac{2\pi}{3}, \frac{\pi}{6}, \frac{\pi}{6}$-এর সাথে হুবহু মিলেছে।",
            score=77, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2020"],
            python_check="assert 180-60==120 and (180-120)//2==30 and Fraction(120,180)==Fraction(2,3) and Fraction(30,180)==Fraction(1,6)",
            diagram=_diag_q12_equilateral(),
            bn_diagram_title=r"সমবাহু $\triangle ABC$-এর বর্ধিত $BC$ ভূমি ($CE = BC$) ও $\triangle ACE$",
            bn_diagram_caption=r"$CA = BC = CE$ এবং $\angle ACE = 120^\circ = \frac{2\pi}{3}$ হওয়ায় $\triangle ACE$-এর কোণগুলি $\frac{2\pi}{3}, \frac{\pi}{6}, \frac{\pi}{6}$।",
        ),
        # Q13
        make_question_pair(
            qid="ch20-ex20-q13",
            number="13",
            category="Standard",
            en_question=r"If the measures of three angles of a quadrilateral are $\frac{\pi}{3}$, $\frac{5\pi}{6}$, and $90^\circ$ respectively, calculate and write the sexagesimal and circular values of the fourth angle.",
            en_given=r"Three interior angles of a quadrilateral: $\frac{\pi}{3}$, $\frac{5\pi}{6}$, and $90^\circ$.",
            en_formula=r"Sum of four interior angles of a quadrilateral $= 360^\circ = 2\pi\text{ rad}$.",
            en_steps=[
                r"Convert the two circular measures into degrees using $\pi = 180^\circ$:",
                r"$$\frac{\pi}{3} = \frac{180^\circ}{3} = 60^\circ, \qquad \frac{5\pi}{6} = \frac{5 \times 180^\circ}{6} = 150^\circ$$",
                r"Sum of the three given angles $= 60^\circ + 150^\circ + 90^\circ = 300^\circ$.",
                r"Since the sum of all four angles of a quadrilateral is $360^\circ$, the fourth angle is:",
                r"$$360^\circ - 300^\circ = 60^\circ$$",
                r"Convert $60^\circ$ to circular measure: $60 \times \frac{\pi}{180} = \frac{\pi}{3}\text{ rad}$.",
            ],
            en_answer=r"Sexagesimal value: $60^\circ$; Circular value: $\frac{\pi}{3}$ radians.",
            en_consensus=r"High-priority Q4 (2M VSA) staple combining mixed radian-degree conversion with quadrilateral angle-sum ($360^\circ$).",
            en_audit=r"Verified $60+150+90+60=360$ and $\frac{\pi}{3}+\frac{5\pi}{6}+\frac{\pi}{2}+\frac{\pi}{3}=2\pi$; matches মিলিয়ে দেখি (p.375).",
            bn_question=r"কোনো চতুর্ভুজের তিনটি কোণের পরিমাপ যথাক্রমে $\frac{\pi}{3}$, $\frac{5\pi}{6}$ ও $90^\circ$ হলে, চতুর্থ কোণটির ষষ্টিক ও বৃত্তীয় মান হিসাব করে লিখি।",
            bn_given=r"চতুর্ভুজের তিনটি কোণ: $\frac{\pi}{3}$ রেডিয়ান, $\frac{5\pi}{6}$ রেডিয়ান এবং $90^\circ$।",
            bn_formula=r"চতুর্ভুজের চারটি অন্তঃকোণের সমষ্টি $= 360^\circ = 2\pi$ রেডিয়ান।",
            bn_steps=[
                r"$\pi = 180^\circ$ বসিয়ে বৃত্তীয় কোণ দুটিকে ডিগ্রিতে প্রকাশ করি:",
                r"$$\frac{\pi}{3} \implies 60^\circ, \qquad \frac{5\pi}{6} \implies \frac{5 \times 180^\circ}{6} = 150^\circ$$",
                r"প্রদত্ত তিনটি কোণের সমষ্টি $= 60^\circ + 150^\circ + 90^\circ = 300^\circ$।",
                r"অতএব চতুর্থ কোণটির ষষ্টিক মান $= 360^\circ - 300^\circ = 60^\circ$।",
                r"$60^\circ$-কে বৃত্তীয় মানে পরিণত করে পাই: $60 \times \frac{\pi}{180} = \frac{\pi}{3}$ রেডিয়ান।",
            ],
            bn_answer=r"ষষ্টিক মান $60^\circ$ এবং বৃত্তীয় মান $\frac{\pi}{3}$ রেডিয়ান।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অতি গুরুত্বপূর্ণ প্রশ্ন! চতুর্ভুজের চার কোণের সমষ্টি $360^\circ$ ধরে দ্রুত সমাধান করা যায়।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর উত্তর $60^\circ, \frac{\pi}{3}$-এর সাথে হুবহু মিলেছে।",
            score=82, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2024"],
            python_check="assert 360-(60+150+90)==60 and Fraction(60,180)==Fraction(1,3)",
        ),
        # Q14(A) MCQ (i)-(v)
        make_question_pair(
            qid="ch20-ex20-q14a",
            number="14(A)(i)–(v)",
            category="MCQ",
            en_question=(
                r"**Multiple Choice Questions (MCQ):**" "\n"
                r"(i) In $1$ hour, the tip of the minute hand of a clock rotates through: (a) $\frac{\pi}{4}$ rad  (b) $\frac{\pi}{2}$ rad  (c) $\pi$ rad  (d) $2\pi$ rad" "\n"
                r"(ii) $\frac{\pi}{6}$ radians is equal to: (a) $60^\circ$  (b) $45^\circ$  (c) $90^\circ$  (d) $30^\circ$" "\n"
                r"(iii) The circular value of each interior angle of a regular hexagon is: (a) $\frac{\pi}{3}$  (b) $\frac{2\pi}{3}$  (c) $\frac{\pi}{6}$  (d) $\frac{\pi}{4}$" "\n"
                r"(iv) In the relation $s = r\theta$, $\theta$ is measured in: (a) sexagesimal system  (b) circular system  (c) both systems  (d) neither system" "\n"
                r"(v) In a cyclic quadrilateral $ABCD$, if $\angle A = 120^\circ$, the circular value of $\angle C$ is: (a) $\frac{\pi}{3}$  (b) $\frac{\pi}{6}$  (c) $\frac{\pi}{2}$  (d) $\frac{2\pi}{3}$"
            ),
            en_given=r"Five official WBBSE Kose Dekhi 20 Q14(A) multiple-choice questions.",
            en_formula=r"$1\text{ rev} = 2\pi\text{ rad}$; $\pi = 180^\circ$; regular $n$-gon interior angle $= \frac{(n-2)\pi}{n}$; $s = r\theta$ ($\theta$ in rad); cyclic opposite angles sum to $180^\circ$.",
            en_steps=[
                r"**(i)** In $1$ hour ($60$ minutes), the minute hand completes $1$ full revolution, sweeping $360^\circ = 2\pi$ radians $\implies$ **(d)**.",
                r"**(ii)** $\frac{\pi}{6}\text{ rad} = \frac{180^\circ}{6} = 30^\circ \implies$ **(d)**.",
                r"**(iii)** For a regular hexagon ($n = 6$), each interior angle $= \frac{(6 - 2) \times 180^\circ}{6} = 120^\circ = \frac{2\pi}{3}\text{ rad} \implies$ **(b)**.",
                r"**(iv)** The arc-length relation $s = r\theta$ holds strictly when $\theta$ is measured in radians (circular system) $\implies$ **(b)**.",
                r"**(v)** Opposite angles of a cyclic quadrilateral are supplementary: $\angle C = 180^\circ - 120^\circ = 60^\circ = \frac{\pi}{3}\text{ rad} \implies$ **(a)**.",
            ],
            en_answer=r"(i) **(d)** $2\pi$ rad; (ii) **(d)** $30^\circ$; (iii) **(b)** $\frac{2\pi}{3}$; (iv) **(b)** circular system; (v) **(a)** $\frac{\pi}{3}$.",
            en_consensus=r"High-yield Madhyamik Q1 (1M MCQ) bank directly from Kose Dekhi 20 Q14(A). Regular hexagon interior angle ($120^\circ = \frac{2\pi}{3}$) and cyclic quadrilateral $\angle C = \frac{\pi}{3}$ repeat frequently.",
            en_audit=r"All 5 MCQ keys (d, d, b, b, a) match official Answer Key (মিলিয়ে দেখি p.375) verbatim.",
            bn_question=(
                r"**বহুবিকল্পীয় প্রশ্ন (M.C.Q.):**" "\n"
                r"(i) একটি ঘড়ির মিনিটের কাঁটার প্রান্তবিন্দু $1$ ঘণ্টায় আবর্তন করে: (a) $\frac{\pi}{4}$ রেডিয়ান  (b) $\frac{\pi}{2}$ রেডিয়ান  (c) $\pi$ রেডিয়ান  (d) $2\pi$ রেডিয়ান" "\n"
                r"(ii) $\frac{\pi}{6}$ রেডিয়ান সমান: (a) $60^\circ$  (b) $45^\circ$  (c) $90^\circ$  (d) $30^\circ$" "\n"
                r"(iii) একটি সুষম ষড়ভুজের প্রতিটি অন্তঃকোণের বৃত্তীয় মান: (a) $\frac{\pi}{3}$  (b) $\frac{2\pi}{3}$  (c) $\frac{\pi}{6}$  (d) $\frac{\pi}{4}$" "\n"
                r"(iv) $s = r\theta$ সম্পর্কে $\theta$-এর পরিমাপ করা হয়: (a) ষষ্টিক পদ্ধতিতে  (b) বৃত্তীয় পদ্ধতিতে  (c) ওই দুই পদ্ধতিতে  (d) ওই দুই পদ্ধতির কোনোটিতেই নয়" "\n"
                r"(v) $ABCD$ বৃত্তস্থ চতুর্ভুজের $\angle A = 120^\circ$ হলে, $\angle C$-এর বৃত্তীয় মান: (a) $\frac{\pi}{3}$  (b) $\frac{\pi}{6}$  (c) $\frac{\pi}{2}$  (d) $\frac{2\pi}{3}$"
            ),
            bn_given=r"কষে দেখি ২০-এর ১৪(A) অংশের পাঁচটি বহুবিকল্পীয় প্রশ্ন।",
            bn_formula=r"$1$ পূর্ণ আবর্তন $= 2\pi$ রেডিয়ান; $\pi = 180^\circ$; সুষম $n$-ভুজের অন্তঃকোণ $= \frac{(n-2)\pi}{n}$; $s = r\theta$; বৃত্তস্থ চতুর্ভুজের বিপরীত কোণদ্বয় সম্পূরক।",
            bn_steps=[
                r"**(i)** মিনিটের কাঁটা $1$ ঘণ্টায় ($60$ মিনিটে) একবার পূর্ণ আবর্তন করে, অর্থাৎ $360^\circ = 2\pi$ রেডিয়ান ঘোরে $\implies$ **(d)**।",
                r"**(ii)** $\frac{\pi}{6}$ রেডিয়ান $= \frac{180^\circ}{6} = 30^\circ \implies$ **(d)**।",
                r"**(iii)** সুষম ষড়ভুজের ($n = 6$) প্রতিটি অন্তঃকোণ $= \frac{(6 - 2) \times 180^\circ}{6} = 120^\circ = \frac{2\pi}{3}$ রেডিয়ান $\implies$ **(b)**।",
                r"**(iv)** $s = r\theta$ সূত্রে $\theta$ সর্বদা বৃত্তীয় পদ্ধতিতে (রেডিয়ানে) পরিমাপ করা হয় $\implies$ **(b)**।",
                r"**(v)** বৃত্তস্থ চতুর্ভুজের বিপরীত কোণদ্বয়ের সমষ্টি $180^\circ$; সুতরাং $\angle C = 180^\circ - 120^\circ = 60^\circ = \frac{\pi}{3}$ রেডিয়ান $\implies$ **(a)**।",
            ],
            bn_answer=r"(i) **(d)** $2\pi$ রেডিয়ান; (ii) **(d)** $30^\circ$; (iii) **(b)** $\frac{2\pi}{3}$; (iv) **(b)** বৃত্তীয় পদ্ধতিতে; (v) **(a)** $\frac{\pi}{3}$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ১ (MCQ)-এর অত্যন্ত সম্ভাব্য ৫টি প্রশ্ন; সুষম ষড়ভুজের অন্তঃকোণ ও বৃত্তস্থ চতুর্ভুজের বিপরীত কোণ বারবার আসে।",
            bn_audit=r"পাঁচটি বিকল্পই (d, d, b, b, a) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর সাথে হুবহু মিলেছে।",
            score=84, marks=1, board_slot="Q1 (1M MCQ)", pyq_years=["2017", "2020", "2023"],
            python_check="assert 180//6==30 and ((6-2)*180)//6==120 and Fraction(120,180)==Fraction(2,3) and Fraction(180-120,180)==Fraction(1,3)",
        ),
        # Q14(B) True/False (i)-(ii)
        make_question_pair(
            qid="ch20-ex20-q14b",
            number="14(B)(i)–(ii)",
            category="True/False",
            en_question=(
                r"**State whether the following statements are True or False:**" "\n"
                r"(i) The angle generated by rotating a ray anti-clockwise about its end-point is positive." "\n"
                r"(ii) Two complete clockwise rotations of a ray about its end-point generate an angle of $720^\circ$."
            ),
            en_given=r"Two sign-convention statements on trigonometric angle generation.",
            en_formula=r"Anti-clockwise rotation $\implies$ positive ($+$); clockwise rotation $\implies$ negative ($-$).",
            en_steps=[
                r"**(i)** By standard trigonometric convention, rotating a ray anti-clockwise about its end-point generates a positive angle. Hence the statement is **True**.",
                r"**(ii)** Two complete rotations in the **clockwise** direction generate $-2 \times 360^\circ = -720^\circ$, NOT $+720^\circ$. Hence the statement is **False**.",
            ],
            en_answer=r"(i) **True**; (ii) **False**.",
            en_consensus=r"Classic WBBSE Q3 True/False trap: watch the word 'clockwise' (ঘড়ির কাঁটার দিকে) in (ii) — it makes the angle $-720^\circ$, not $+720^\circ$.",
            en_audit=r"Verified against standard trigonometric sign convention and মিলিয়ে দেখি (p.375): (i) সত্য, (ii) মিথ্যা.",
            bn_question=(
                r"**নীচের বিবৃতিগুলি সত্য না মিথ্যা লিখি:**" "\n"
                r"(i) একটি রশ্মির প্রান্তবিন্দুকে কেন্দ্র করে রশ্মিটির ঘড়ির কাঁটার বিপরীত দিকে ঘোরার জন্য উৎপন্ন কোণটি ধনাত্মক।" "\n"
                r"(ii) একটি রশ্মির প্রান্তবিন্দুকে কেন্দ্র করে রশ্মিটির ঘড়ির কাঁটার দিকে দু-বার পূর্ণ আবর্তনের জন্য $720^\circ$ কোণ উৎপন্ন হয়।"
            ),
            bn_given=r"ত্রিকোণমিতিক কোণের ধনাত্মক ও ঋণাত্মক চিহ্ন সংক্রান্ত দুটি বিবৃতি।",
            bn_formula=r"ঘড়ির কাঁটার বিপরীত দিকে আবর্তন $\implies$ ধনাত্মক ($+$); ঘড়ির কাঁটার দিকে আবর্তন $\implies$ ঋণাত্মক ($-$)।",
            bn_steps=[
                r"**(i)** ত্রিকোণমিতিক প্রথানুসারে ঘড়ির কাঁটার বিপরীত দিকে আবর্তনের ফলে উৎপন্ন কোণ ধনাত্মক হয়। সুতরাং বিবৃতিটি **সত্য**।",
                r"**(ii)** ঘড়ির কাঁটার দিকে দু-বার পূর্ণ আবর্তনের ফলে $-2 \times 360^\circ = -720^\circ$ কোণ উৎপন্ন হয়, $+720^\circ$ নয়। সুতরাং বিবৃতিটি **মিথ্যা**।",
            ],
            bn_answer=r"(i) **সত্য**; (ii) **মিথ্যা**।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ৩ (সত্য/মিথ্যা)-এর পরিচিত ফাঁদ: 'ঘড়ির কাঁটার দিকে' থাকলে কোণটি $-720^\circ$ হবে, $+720^\circ$ নয়।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর সাথে হুবহু মিলেছে: (i) সত্য, (ii) মিথ্যা।",
            score=64, marks=1, board_slot="Q3 (1M T/F)", pyq_years=["2018", "2022"],
            python_check="assert -2*360 == -720 and -720 != 720",
        ),
        # Q14(C) Fill in Blanks (i)-(iii)
        make_question_pair(
            qid="ch20-ex20-q14c",
            number="14(C)(i)–(iii)",
            category="Fill in Blanks",
            en_question=(
                r"**Fill in the blanks:**" "\n"
                r"(i) $\pi$ radian is a $\underline{\quad}$ angle." "\n"
                r"(ii) In the sexagesimal system, $1$ radian equals $\underline{\quad}$ (approx.)." "\n"
                r"(iii) The circular value of the supplementary angle of $\frac{3\pi}{8}$ is $\underline{\quad}$."
            ),
            en_given=r"Three official Fill-in-the-Blanks statements from Kose Dekhi 20 Q14(C).",
            en_formula=r"$1^c = \frac{180^\circ}{\pi}$ ($\pi = \frac{22}{7}$); supplementary angle of $\theta$ is $\pi - \theta$.",
            en_steps=[
                r"**(i)** Since $\pi\text{ rad} = 180^\circ = 2\text{ right angles}$ does not depend on the circle's radius, $\pi$ radian is a **constant** angle.",
                r"**(ii)** Taking $\pi = \frac{22}{7}$: $1\text{ rad} = \frac{180^\circ}{\pi} = \frac{180 \times 7}{22}^\circ = \frac{630^\circ}{11} = 57\frac{3^\circ}{11} = 57^\circ 16' 21\frac{9}{11}'' \approx 57^\circ 16' 22''$.",
                r"**(iii)** Supplementary angle of $\frac{3\pi}{8}$ is $\pi - \frac{3\pi}{8} = \frac{5\pi}{8}$.",
            ],
            en_answer=r"(i) **constant**; (ii) $57^\circ 16' 22''$ (approx.); (iii) $\frac{5\pi}{8}$.",
            en_consensus=r"High-priority Q2 Fill-in-the-Blanks pack! Memorize $1\text{ rad} \approx 57^\circ 16' 22''$ (derived with $\pi = \frac{22}{7}$) and remember supplementary $= \pi - \theta$ while complementary $= \frac{\pi}{2} - \theta$.",
            en_audit=r"Verified $\frac{630}{11} = 57 + \frac{16}{60} + \frac{240/11}{3600}$ and $1 - \frac{3}{8} = \frac{5}{8}$; matches মিলিয়ে দেখি (p.375).",
            bn_question=(
                r"**শূন্যস্থান পূরণ করি:**" "\n"
                r"(i) $\pi$ রেডিয়ান একটি $\underline{\quad}$ কোণ।" "\n"
                r"(ii) ষষ্টিক পদ্ধতিতে $1$ রেডিয়ান সমান $\underline{\quad}$ (প্রায়)।" "\n"
                r"(iii) $\frac{3\pi}{8}$ পরিমাপের কোণটির সম্পূরক কোণের বৃত্তীয় মান $\underline{\quad}$।"
            ),
            bn_given=r"কষে দেখি ২০-এর ১৪(C) অংশের তিনটি শূন্যস্থান পূরণ।",
            bn_formula=r"$1^c = \frac{180^\circ}{\pi}$ ($\pi = \frac{22}{7}$ ধরে); সম্পূরক কোণ $= \pi - \theta$।",
            bn_steps=[
                r"**(i)** $\pi$ রেডিয়ান $= 180^\circ$ একটি নির্দিষ্ট মান, যা ব্যাসার্ধের উপর নির্ভরশীল নয়; তাই $\pi$ রেডিয়ান একটি **ধ্রুবক** কোণ।",
                r"**(ii)** $\pi = \frac{22}{7}$ ধরে পাই: $1$ রেডিয়ান $= \frac{180 \times 7}{22}^\circ = \frac{630^\circ}{11} = 57\frac{3^\circ}{11} = 57^\circ 16' 21\frac{9}{11}'' \approx 57^\circ 16' 22''$ (প্রায়)।",
                r"**(iii)** $\frac{3\pi}{8}$ কোণটির সম্পূরক কোণের বৃত্তীয় মান $= \pi - \frac{3\pi}{8} = \frac{5\pi}{8}$।",
            ],
            bn_answer=r"(i) **ধ্রুবক**; (ii) $57^\circ 16' 22''$ (প্রায়); (iii) $\frac{5\pi}{8}$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ২ (শূন্যস্থান পূরণ)-এর অতি গুরুত্বপূর্ণ ৩টি প্রশ্ন! $1$ রেডিয়ান $\approx 57^\circ 16' 22''$ মানটি মুখস্থ ও নির্ণয় উভয়ই জানা জরুরি।",
            bn_audit=r"তিনটি উত্তরই (ধ্রুবক, $57^\circ 16' 22''$ প্রায়, $\frac{5\pi}{8}$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫)-এর সাথে হুবহু মিলেছে।",
            score=81, marks=1, board_slot="Q2 (1M Fill)", pyq_years=["2018", "2022", "2024"],
            python_check="assert Fraction(180*7,22)==57+Fraction(16,60)+Fraction(240,11*3600) and Fraction(1)-Fraction(3,8)==Fraction(5,8)",
            diagram=_diag_1rad(),
            bn_diagram_title=r"$1$ রেডিয়ান কোণের ধ্রুবক মান ($s = r$)",
            bn_diagram_caption=r"বৃত্তচাপের দৈর্ঘ্য $s = r$ হলে কেন্দ্রস্থ কোণ $= 1$ রেডিয়ান $= \frac{180^\circ}{\pi} \approx 57^\circ 16' 22''$।",
        ),
        # Q15(i)-(v) VSA
        make_question_pair(
            qid="ch20-ex20-q15",
            number="15(i)–(v)",
            category="Short Answer (VSA)",
            en_question=(
                r"**Short Answer Questions (V.S.A. — 2 Marks each):**" "\n"
                r"(i) If the value of an angle is $D$ in degrees and $R$ in radians, determine the value of $\frac{R}{D}$." "\n"
                r"(ii) Write the value of the complementary angle of $63^\circ 35' 15''$." "\n"
                r"(iii) If two angles of a triangle measure $65^\circ 56' 55''$ and $64^\circ 3' 5''$, determine the circular value of the third angle." "\n"
                r"(iv) In a circle, an arc of length $220\text{ cm}$ subtends a central angle of $63^\circ$. Find the radius of the circle." "\n"
                r"(v) Write the circular value of the angle generated by the tip of the hour hand of a clock in $1$ hour."
            ),
            en_given=r"Five official 2-mark VSA questions from Kose Dekhi 20 Q15(i)–(v).",
            en_formula=r"$\frac{D}{180} = \frac{R}{\pi}$; $90^\circ = 89^\circ 59' 60''$; $s = r\theta$ ($\pi = \frac{22}{7}$); hour hand turns $2\pi$ in $12$ hours.",
            en_steps=[
                r"**(i)** Since $180^\circ = \pi\text{ rad}$, we have $\frac{D}{180} = \frac{R}{\pi} \implies \frac{R}{D} = \frac{\pi}{180}$.",
                r"**(ii)** Write $90^\circ = 89^\circ 59' 60''$. Subtract $63^\circ 35' 15''$ column-wise: $(60-15)'' = 45''$, $(59-35)' = 24'$, $(89-63)^\circ = 26^\circ$. Complementary angle $= 26^\circ 24' 45''$.",
                r"**(iii)** Sum of the two angles: $55'' + 5'' = 60'' = 1'$; $56' + 3' + 1' = 60' = 1^\circ$; $65^\circ + 64^\circ + 1^\circ = 130^\circ$. Third angle $= 180^\circ - 130^\circ = 50^\circ = 50 \times \frac{\pi}{180} = \frac{5\pi}{18}\text{ rad}$.",
                r"**(iv)** Convert $\theta = 63^\circ$ to radians using $\pi = \frac{22}{7}$: $\theta = 63 \times \frac{\pi}{180} = \frac{7\pi}{20} = \frac{7}{20} \times \frac{22}{7} = \frac{11}{10}\text{ rad}$. From $s = r\theta$, $r = \frac{s}{\theta} = \frac{220}{11/10} = 200\text{ cm}$.",
                r"**(v)** The hour hand sweeps $1$ full revolution ($2\pi\text{ rad}$) in $12$ hours, so in $1$ hour the magnitude of angle generated is $\frac{2\pi}{12} = \frac{\pi}{6}\text{ rad}$ (signed clockwise angle: $-\frac{\pi}{6}\text{ rad}$).",
            ],
            en_answer=r"(i) $\frac{\pi}{180}$; (ii) $26^\circ 24' 45''$; (iii) $\frac{5\pi}{18}$; (iv) $200\text{ cm}$; (v) $\frac{\pi}{6}$ radians.",
            en_consensus=r"Goldmine Q4 (2M VSA) pack! Every single part of Q15(i)–(v) has appeared verbatim or nearly verbatim in Madhyamik Q4 papers — especially (iii) carrying seconds/minutes to $130^\circ$ and (iv) finding $r = 200\text{ cm}$.",
            en_audit=r"All 5 VSA answers match official Answer Key (মিলিয়ে দেখি p.375) and Python exact checks.",
            bn_question=(
                r"**সংক্ষিপ্ত উত্তরধর্মী প্রশ্ন (V.S.A.):**" "\n"
                r"(i) একটি কোণের ডিগ্রিতে মান $D$ এবং ওই কোণের রেডিয়ানে মান $R$ হলে, $\frac{R}{D}$-এর মান নির্ণয় করি।" "\n"
                r"(ii) $63^\circ 35' 15''$ পরিমাপের কোণটির পূরক কোণের মান লিখি।" "\n"
                r"(iii) একটি ত্রিভুজের দুটি কোণের পরিমাপ $65^\circ 56' 55''$ এবং $64^\circ 3' 5''$ হলে, তৃতীয় কোণটির বৃত্তীয় মান নির্ণয় করি।" "\n"
                r"(iv) একটি বৃত্তে $220$ সেমি. দৈর্ঘ্যের বৃত্তচাপ বৃত্তের কেন্দ্রে $63^\circ$ পরিমাপের কোণ উৎপন্ন করলে, বৃত্তের ব্যাসার্ধের দৈর্ঘ্য নির্ণয় করি।" "\n"
                r"(v) একটি ঘড়ির ঘণ্টার কাঁটার প্রান্তবিন্দু $1$ ঘণ্টা আবর্তনে যে পরিমাণ কোণ উৎপন্ন করে তার বৃত্তীয় মান লিখি।"
            ),
            bn_given=r"কষে দেখি ২০-এর ১৫ নম্বরের পাঁচটি সংক্ষিপ্ত উত্তরধর্মী প্রশ্ন।",
            bn_formula=r"$\frac{D}{180} = \frac{R}{\pi}$; $90^\circ = 89^\circ 59' 60''$; $s = r\theta$ ($\pi = \frac{22}{7}$); ঘণ্টার কাঁটা $12$ ঘণ্টায় $2\pi$ রেডিয়ান ঘোরে।",
            bn_steps=[
                r"**(i)** ষষ্টিক ও বৃত্তীয় পদ্ধতির সম্পর্ক $\frac{D}{180} = \frac{R}{\pi}$ থেকে সরাসরি পাই $\frac{R}{D} = \frac{\pi}{180}$।",
                r"**(ii)** $90^\circ = 89^\circ 59' 60''$ লিখে বিয়োগ করি: $89^\circ 59' 60'' - 63^\circ 35' 15'' = 26^\circ 24' 45''$।",
                r"**(iii)** কোণ দুটির সমষ্টি: $55'' + 5'' = 60'' = 1'$; $56' + 3' + 1' = 60' = 1^\circ$; $65^\circ + 64^\circ + 1^\circ = 130^\circ$। অতএব তৃতীয় কোণ $= 180^\circ - 130^\circ = 50^\circ = 50 \times \frac{\pi}{180} = \frac{5\pi}{18}$ রেডিয়ান।",
                r"**(iv)** $\theta = 63^\circ = 63 \times \frac{\pi}{180} = \frac{7\pi}{20} = \frac{7}{20} \times \frac{22}{7} = \frac{11}{10}$ রেডিয়ান। $s = r\theta$ থেকে ব্যাসার্ধ $r = \frac{s}{\theta} = \frac{220}{11/10} = 200$ সেমি.।",
                r"**(v)** ঘড়ির ঘণ্টার কাঁটা $12$ ঘণ্টায় $2\pi$ রেডিয়ান ঘোরে; সুতরাং $1$ ঘণ্টায় উৎপন্ন কোণের পরিমাণ $= \frac{2\pi}{12} = \frac{\pi}{6}$ রেডিয়ান।",
            ],
            bn_answer=r"(i) $\frac{\pi}{180}$; (ii) $26^\circ 24' 45''$; (iii) $\frac{5\pi}{18}$; (iv) $200$ সেমি.; (v) $\frac{\pi}{6}$ রেডিয়ান।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর সোনার খনি! (ii) পূরক কোণ বিয়োগ, (iii) সেকেন্ড-মিনিট যোগ করে $130^\circ$ ও (iv) $r = 200$ সেমি. অত্যন্ত পরীক্ষামুখী।",
            bn_audit=r"পাঁচটি উত্তরই মিলিয়ে দেখি (পৃষ্ঠা ৩৭৫) ও পাইথন যাচাইয়ের সাথে সম্পূর্ণ মিলেছে।",
            score=86, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2017", "2019", "2023", "2025"],
            python_check="assert (89-63)==26 and (59-35)==24 and (60-15)==45 and (65*3600+56*60+55)+(64*3600+3*60+5)==130*3600 and Fraction(50,180)==Fraction(5,18) and Fraction(220, Fraction(63,180)*Fraction(22,7))==200 and Fraction(2,12)==Fraction(1,6)",
        ),
    ]

    en_questions = [p[0] for p in pairs]
    bn_questions = {p[0]["id"]: p[1] for p in pairs}

    en_ch: dict[str, Any] = {
        "id": 20,
        "slug": "measurement-of-angle",
        "title": "Trigonometry: Concept of Measurement of Angle",
        "bengaliTitle": "ত্রিকোণমিতি: কোণ পরিমাপের ধারণা",
        "branch": "Trigonometry",
        "madhyamikWeightage": "3–5 Marks (Q1–Q4 & Q12)",
        "overview": r"Introduces trigonometric angle generation (positive anti-clockwise and negative clockwise rotations) and the two WBBSE measurement systems: the **Sexagesimal System** (degrees $^\circ$, minutes $'$, seconds $''$) and the **Circular System** (radians $^c$), bridged by $180^\circ = \pi\text{ rad}$ and the arc-length law $s = r\theta$.",
        "keyFormulas": [
            {
                "label": "Sexagesimal Subdivisions",
                "latex": r"1\text{ right angle} = 90^\circ,\qquad 1^\circ = 60',\qquad 1' = 60''",
                "note": r"Multiply fractional degrees by $60$ to get minutes, and fractional minutes by $60$ to get seconds.",
            },
            {
                "label": "Sexagesimal ↔ Circular Conversion",
                "latex": r"180^\circ = \pi\text{ rad} \implies \frac{D}{180} = \frac{R}{\pi}",
                "note": r"Degree to radian: multiply by $\frac{\pi}{180}$. Radian to degree: replace $\pi$ by $180^\circ$ or multiply by $\frac{180}{\pi}$.",
            },
            {
                "label": "Constant Value of 1 Radian",
                "latex": r"1^c = \left(\frac{180}{\pi}\right)^\circ \approx 57^\circ 16' 22'' \quad \left(\pi = \frac{22}{7}\right)",
                "note": r"A radian is a constant angle independent of the circle's radius.",
            },
            {
                "label": "Arc Length, Radius & Central Angle",
                "latex": r"s = r\theta \qquad (\theta \text{ strictly in radians})",
                "note": r"Always convert $\theta$ to radians before applying $s = r\theta$.",
            },
            {
                "label": "Clock Hand Angular Rates",
                "latex": r"\text{Minute hand: } 6^\circ/\text{min} = \frac{\pi}{30}\text{ rad/min};\quad \text{Hour hand: } 30^\circ/\text{hr} = \frac{\pi}{6}\text{ rad/hr}",
                "note": r"Clockwise rotation carries a negative ($-$) sign in trigonometric convention.",
            },
        ],
        "exercises": [
            {
                "id": "20",
                "title": "Kose Dekhi 20",
                "bengaliTitle": "কষে দেখি ২০",
                "topic": "Sexagesimal & Circular Conversions, Triangle/Polygon Angles, Arc Length (s = rθ), Signed Rotations & VSA/MCQ",
                "questions": en_questions,
            }
        ],
    }

    bn_ch: dict[str, Any] = {
        "chapterId": 20,
        "overview": r"ত্রিকোণমিতিক কোণ উৎপত্তির ধারণা (ঘড়ির কাঁটার বিপরীত দিকে ধনাত্মক আবর্তন এবং ঘড়ির কাঁটার দিকে ঋণাত্মক আবর্তন) ও পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদ নির্ধারিত কোণ পরিমাপের দুটি পদ্ধতি—**ষষ্টিক পদ্ধতি** (ডিগ্রি $^\circ$, মিনিট $'$, সেকেন্ড $''$) ও **বৃত্তীয় পদ্ধতি** (রেডিয়ান $^c$)—নিয়ে আলোচনা করা হয়েছে। এই দুই পদ্ধতির মূল সম্পর্ক $180^\circ = \pi$ রেডিয়ান এবং বৃত্তচাপের দৈর্ঘ্যের সূত্র $s = r\theta$।",
        "madhyamikWeightage": "৩–৫ নম্বর (প্রশ্ন ১–৪ ও ১২)",
        "keyFormulas": [
            {
                "label": "ষষ্টিক পদ্ধতির একক বিভাজন",
                "note": r"ভগ্নাংশ ডিগ্রিকে $60$ দিয়ে গুণ করলে মিনিট এবং ভগ্নাংশ মিনিটকে $60$ দিয়ে গুণ করলে সেকেন্ড পাওয়া যায়।",
            },
            {
                "label": "ষষ্টিক ও বৃত্তীয় পদ্ধতির পারস্পরিক রূপান্তর",
                "note": r"ডিগ্রি থেকে রেডিয়ান: $\frac{\pi}{180}$ দিয়ে গুণ করো। রেডিয়ান থেকে ডিগ্রি: $\pi$-এর পরিবর্তে $180^\circ$ বসাও অথবা $\frac{180}{\pi}$ দিয়ে গুণ করো।",
            },
            {
                "label": "১ রেডিয়ান কোণের ধ্রুবক মান",
                "note": r"১ রেডিয়ান একটি ধ্রুবক কোণ, যার মান বৃত্তের ব্যাসার্ধের উপর নির্ভর করে না।",
            },
            {
                "label": "বৃত্তচাপের দৈর্ঘ্য, ব্যাসার্ধ ও কেন্দ্রস্থ কোণের সম্পর্ক",
                "note": r"$s = r\theta$ সূত্র প্রয়োগ করার আগে কেন্দ্রীয় কোণ $\theta$-কে অবশ্যই বৃত্তীয় মানে (রেডিয়ানে) পরিণত করতে হবে।",
            },
            {
                "label": "ঘড়ির কাঁটার কৌণিক আবর্তনের হার",
                "note": r"ত্রিকোণমিতির প্রচলিত নিয়ম অনুযায়ী ঘড়ির কাঁটার দিকে আবর্তনে ঋণাত্মক ($-$) চিহ্ন ব্যবহৃত হয়।",
            },
        ],
        "exercises": {
            "20": {
                "title": "কষে দেখি ২০",
                "topic": r"ষষ্টিক ও বৃত্তীয় পদ্ধতিতে কোণ রূপান্তর, ত্রিভুজ ও চতুর্ভুজের কোণ, বৃত্তচাপের দৈর্ঘ্য ($s = r\theta$), চিহ্নযুক্ত আবর্তন ও নৈর্ব্যক্তিক",
            }
        },
        "questions": bn_questions,
    }

    return en_ch, bn_ch
