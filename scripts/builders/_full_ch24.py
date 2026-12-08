"""
Full-Textbook Bilingual Builder for Chapter 24:
Trigonometric Ratios of Complementary Angle (পূরক কোণের ত্রিকোণমিতিক অনুপাত)
Kose Dekhi 24 — 100% coverage of Q1 through Q13 & ALL sub-parts (17 cards, 36 items),
verified verbatim against WBBSE Ganit Prakash pages 316–317 & Answer Key (মিলিয়ে দেখি p.377).
"""

from __future__ import annotations

import math
from typing import Any
from _trig_helpers import make_question_pair


def _diag_ch24_q1_comp() -> dict[str, Any]:
    return {
        "type": "heights",
        "title": "Right Triangle Complementary Angles θ and (90° − θ)",
        "caption": r"In right $\triangle ABC$ ($\angle B = 90^\circ$), $\angle A = 90^\circ - \theta$, so $\sin(90^\circ - \theta) = \frac{BC}{AC} = \cos\theta$.",
        "scene": "right-triangle",
        "labels": {
            "topLabel": "A (90°−θ)",
            "footLabel": "B",
            "p1Label": "C",
            "height": "AB = P",
            "base": "BC = B",
            "hypotenuse": "AC = H",
            "angle1": "θ",
        },
    }


def _diag_ch24_q10_semicircle() -> dict[str, Any]:
    ox, oy, r = 220.0, 156.0, 92.0
    ang = math.radians(56.0)
    cx = round(ox + r * math.cos(ang), 2)
    cy = round(oy - r * math.sin(ang), 2)
    return {
        "type": "geometry",
        "title": "Circle (O) with Diameter AOB and Semicircle Right Angle ∠ACB = 90°",
        "caption": r"Since $AOB$ is a diameter, $\angle ACB = 90^\circ$; also $OA = OB = OC$ implies $\angle ACO = \angle CAB$ and $\angle BCO = \angle ABC$.",
        "viewBox": [0, 0, 440, 300],
        "points": [
            {"id": "O", "x": ox, "y": oy, "label": "O", "dx": 0, "dy": 18, "style": "center"},
            {"id": "A", "x": ox - r, "y": oy, "label": "A", "dx": -16, "dy": 4, "style": "vertex"},
            {"id": "B", "x": ox + r, "y": oy, "label": "B", "dx": 16, "dy": 4, "style": "vertex"},
            {"id": "C", "x": cx, "y": cy, "label": "C", "dx": 10, "dy": -12, "style": "vertex"},
        ],
        "circles": [{"cx": ox, "cy": oy, "r": r, "color": "teal"}],
        "polygons": [{"points": ["A", "B", "C"], "fill": "rgba(15, 118, 110, 0.08)", "stroke": "primary"}],
        "segments": [
            {"from": "A", "to": "O", "color": "primary", "ticks": 1, "thick": True},
            {"from": "O", "to": "B", "color": "primary", "ticks": 1, "thick": True},
            {"from": "O", "to": "C", "color": "vermilion", "ticks": 1, "dashed": True},
            {"from": "A", "to": "C", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
        ],
        "rightAngles": [{"vertex": "C", "p1": "A", "p2": "B", "size": 12}],
        "angleMarkers": [
            {"vertex": "A", "p1": "B", "p2": "C", "radius": 28, "label": "α", "color": "teal"},
            {"vertex": "B", "p1": "C", "p2": "A", "radius": 24, "label": "90°−α", "color": "vermilion"},
        ],
        "annotations": [
            {"x": 220, "y": 274, "text": "∠ACB = 90°  |  ∠ACO = ∠CAB  &  ∠BCO = ∠ABC  ⇒  ∠ACO + ∠BCO = 90°", "color": "teal"}
        ],
    }


def _diag_ch24_q11_rectangle() -> dict[str, Any]:
    return {
        "type": "geometry",
        "title": "Rectangle ABCD with Diagonal AC",
        "caption": r"Since every vertex angle of rectangle $ABCD$ is $90^\circ$, diagonal $AC$ forms complementary pairs $\angle ACD + \angle ACB = 90^\circ$ and $\angle CAD + \angle BAC = 90^\circ$.",
        "viewBox": [0, 0, 440, 300],
        "points": [
            {"id": "A", "x": 100.0, "y": 218.0, "label": "A", "dx": -14, "dy": 14, "style": "vertex"},
            {"id": "B", "x": 340.0, "y": 218.0, "label": "B", "dx": 14, "dy": 14, "style": "vertex"},
            {"id": "C", "x": 340.0, "y": 78.0, "label": "C", "dx": 14, "dy": -12, "style": "vertex"},
            {"id": "D", "x": 100.0, "y": 78.0, "label": "D", "dx": -14, "dy": -12, "style": "vertex"},
        ],
        "polygons": [{"points": ["A", "B", "C", "D"], "fill": "rgba(15, 118, 110, 0.08)", "stroke": "primary"}],
        "segments": [
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "C", "to": "D", "color": "primary", "thick": True},
            {"from": "D", "to": "A", "color": "primary", "thick": True},
            {"from": "A", "to": "C", "color": "vermilion", "thick": True, "label": "Diagonal AC", "labelOffset": [-10, -14]},
        ],
        "rightAngles": [
            {"vertex": "B", "p1": "A", "p2": "C", "size": 12},
            {"vertex": "D", "p1": "C", "p2": "A", "size": 12},
        ],
        "angleMarkers": [
            {"vertex": "C", "p1": "D", "p2": "A", "radius": 32, "label": "∠ACD", "color": "teal"},
            {"vertex": "C", "p1": "A", "p2": "B", "radius": 24, "label": "∠ACB", "color": "vermilion"},
            {"vertex": "A", "p1": "C", "p2": "D", "radius": 24, "label": "∠CAD", "color": "vermilion"},
            {"vertex": "A", "p1": "B", "p2": "C", "radius": 34, "label": "∠BAC", "color": "teal"},
        ],
        "annotations": [
            {"x": 220, "y": 272, "text": "∠ACD + ∠ACB = 90°   |   ∠CAD + ∠BAC = 90°", "color": "teal"}
        ],
    }


def build_ch24() -> tuple[dict[str, Any], dict[str, Any]]:
    pairs = [
        # Q1(i)-(iii)
        make_question_pair(
            qid="ch24-ex24-q1",
            number="1(i)–(iii)",
            category="Standard",
            en_question=(
                r"**Determine the values of:**" "\n"
                r"(i) $\frac{\sin 38^\circ}{\cos 52^\circ}$   (ii) $\frac{\csc 79^\circ}{\sec 11^\circ}$   (iii) $\frac{\tan 27^\circ}{\cot 63^\circ}$"
            ),
            en_given=r"Complementary angle pairs: $38^\circ + 52^\circ = 90^\circ$, $79^\circ + 11^\circ = 90^\circ$, $27^\circ + 63^\circ = 90^\circ$.",
            en_formula=r"$\sin(90^\circ - \theta) = \cos\theta$, $\csc(90^\circ - \theta) = \sec\theta$, $\tan(90^\circ - \theta) = \cot\theta$.",
            en_steps=[
                r"**(i)** $\frac{\sin 38^\circ}{\cos 52^\circ} = \frac{\sin(90^\circ - 52^\circ)}{\cos 52^\circ} = \frac{\cos 52^\circ}{\cos 52^\circ} = 1$.",
                r"**(ii)** $\frac{\csc 79^\circ}{\sec 11^\circ} = \frac{\csc(90^\circ - 11^\circ)}{\sec 11^\circ} = \frac{\sec 11^\circ}{\sec 11^\circ} = 1$.",
                r"**(iii)** $\frac{\tan 27^\circ}{\cot 63^\circ} = \frac{\tan(90^\circ - 63^\circ)}{\cot 63^\circ} = \frac{\cot 63^\circ}{\cot 63^\circ} = 1$.",
            ],
            en_answer=r"(i) $1$; (ii) $1$; (iii) $1$.",
            en_consensus=r"Foundational Kose Dekhi 24 Q1 rule: always convert ONLY ONE angle in each complementary pair so the numerator and denominator match.",
            en_audit=r"All 3 ratios verified to equal $1.0$ in Python and match মিলিয়ে দেখি (p.377) verbatim.",
            bn_question=(
                r"**মান নির্ণয় করি:**" "\n"
                r"(i) $\frac{\sin 38^\circ}{\cos 52^\circ}$   (ii) $\frac{\csc 79^\circ}{\sec 11^\circ}$   (iii) $\frac{\tan 27^\circ}{\cot 63^\circ}$"
            ),
            bn_given=r"পূরক কোণজোড়া: $38^\circ + 52^\circ = 90^\circ$, $79^\circ + 11^\circ = 90^\circ$, $27^\circ + 63^\circ = 90^\circ$।",
            bn_formula=r"$\sin(90^\circ - \theta) = \cos\theta$, $\csc(90^\circ - \theta) = \sec\theta$, $\tan(90^\circ - \theta) = \cot\theta$।",
            bn_steps=[
                r"**(i)** পূরক কোণের সম্পর্ক প্রয়োগ করে পাই: $\frac{\sin 38^\circ}{\cos 52^\circ} = \frac{\sin(90^\circ - 52^\circ)}{\cos 52^\circ} = \frac{\cos 52^\circ}{\cos 52^\circ} = 1$।",
                r"**(ii)** একইভাবে $\frac{\csc 79^\circ}{\sec 11^\circ} = \frac{\csc(90^\circ - 11^\circ)}{\sec 11^\circ} = \frac{\sec 11^\circ}{\sec 11^\circ} = 1$।",
                r"**(iii)** এবং $\frac{\tan 27^\circ}{\cot 63^\circ} = \frac{\tan(90^\circ - 63^\circ)}{\cot 63^\circ} = \frac{\cot 63^\circ}{\cot 63^\circ} = 1$।",
            ],
            bn_answer=r"(i) $1$; (ii) $1$; (iii) $1$।",
            bn_consensus=r"কষে দেখি ২৪-এর ১ নম্বর ভিত্তিমূলক অঙ্ক: প্রতিটি পূরক জোড়ার কেবল একটি কোণকে পরিবর্তন করবে।",
            bn_audit=r"তিনটি উত্তরই ($1, 1, 1$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে।",
            score=55, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2017", "2022"],
            python_check="assert isclose(sin(radians(38))/cos(radians(52)), 1.0) and isclose((1/sin(radians(79)))/(1/cos(radians(11))), 1.0) and isclose(tan(radians(27))/(1/tan(radians(63))), 1.0)",
            diagram=_diag_ch24_q1_comp(),
            bn_diagram_title=r"সমকোণী ত্রিভুজে পূরক কোণ $\theta$ ও $(90^\circ - \theta)$",
            bn_diagram_caption=r"$\angle A = 90^\circ - \theta$ হওয়ায় $\sin(90^\circ - \theta) = \frac{BC}{AC} = \cos\theta$।",
        ),
        # Q2(i)-(iii)
        make_question_pair(
            qid="ch24-ex24-q2a",
            number="2(i)–(iii)",
            category="Proof",
            en_question=(
                r"**Show that:**" "\n"
                r"(i) $\sin 66^\circ - \cos 24^\circ = 0$" "\n"
                r"(ii) $\cos^2 57^\circ + \cos^2 33^\circ = 1$" "\n"
                r"(iii) $\cos^2 75^\circ - \sin^2 15^\circ = 0$"
            ),
            en_given=r"Complementary pairs: $66^\circ + 24^\circ = 90^\circ$, $57^\circ + 33^\circ = 90^\circ$, $75^\circ + 15^\circ = 90^\circ$.",
            en_formula=r"$\sin(90^\circ - \theta) = \cos\theta$, $\cos(90^\circ - \theta) = \sin\theta$, $\sin^2\theta + \cos^2\theta = 1$.",
            en_steps=[
                r"**(i)** $\text{LHS} = \sin(90^\circ - 24^\circ) - \cos 24^\circ = \cos 24^\circ - \cos 24^\circ = 0 = \text{RHS}$ (Proved).",
                r"**(ii)** $\text{LHS} = \cos^2(90^\circ - 33^\circ) + \cos^2 33^\circ = \sin^2 33^\circ + \cos^2 33^\circ = 1 = \text{RHS}$ (Proved).",
                r"**(iii)** $\text{LHS} = \cos^2(90^\circ - 15^\circ) - \sin^2 15^\circ = \sin^2 15^\circ - \sin^2 15^\circ = 0 = \text{RHS}$ (Proved).",
            ],
            en_answer=r"All three identities (i)–(iii) proved.",
            en_consensus=r"Core Kose Dekhi 24 Q2(i)–(iii) proofs uniting complementary co-functions with $\sin^2\theta + \cos^2\theta = 1$.",
            en_audit=r"All 3 identities verified numerically in Python.",
            bn_question=(
                r"**দেখাই যে:**" "\n"
                r"(i) $\sin 66^\circ - \cos 24^\circ = 0$" "\n"
                r"(ii) $\cos^2 57^\circ + \cos^2 33^\circ = 1$" "\n"
                r"(iii) $\cos^2 75^\circ - \sin^2 15^\circ = 0$"
            ),
            bn_given=r"পূরক জোড়া: $66^\circ + 24^\circ = 90^\circ$, $57^\circ + 33^\circ = 90^\circ$, $75^\circ + 15^\circ = 90^\circ$।",
            bn_formula=r"$\sin(90^\circ - \theta) = \cos\theta$, $\cos(90^\circ - \theta) = \sin\theta$, $\sin^2\theta + \cos^2\theta = 1$।",
            bn_steps=[
                r"**(i)** বামপক্ষ $= \sin(90^\circ - 24^\circ) - \cos 24^\circ = \cos 24^\circ - \cos 24^\circ = 0 =$ ডানপক্ষ (প্রমাণিত)।",
                r"**(ii)** বামপক্ষ $= \cos^2(90^\circ - 33^\circ) + \cos^2 33^\circ = \sin^2 33^\circ + \cos^2 33^\circ = 1 =$ ডানপক্ষ (প্রমাণিত)।",
                r"**(iii)** বামপক্ষ $= \cos^2(90^\circ - 15^\circ) - \sin^2 15^\circ = \sin^2 15^\circ - \sin^2 15^\circ = 0 =$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"তিনটি অভেদ (i)–(iii)-ই প্রমাণিত হলো।",
            bn_consensus=r"পূরক কোণের সাথে মৌলিক অভেদ $\sin^2\theta + \cos^2\theta = 1$ প্রয়োগের আদর্শ অনুশীলনী।",
            bn_audit=r"পাইথনে তিনটি অভেদই নির্ভুলভাবে যাচাইকৃত।",
            score=58, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018"],
            python_check="assert isclose(sin(radians(66))-cos(radians(24)), 0.0, abs_tol=1e-9) and isclose(cos(radians(57))**2+cos(radians(33))**2, 1.0) and isclose(cos(radians(75))**2-sin(radians(15))**2, 0.0, abs_tol=1e-9)",
        ),
        # Q2(iv)-(v)
        make_question_pair(
            qid="ch24-ex24-q2b",
            number="2(iv)–(v)",
            category="Proof",
            en_question=(
                r"**Show that:**" "\n"
                r"(iv) $\csc^2 48^\circ - \tan^2 42^\circ = 1$" "\n"
                r"(v) $\sec 70^\circ \sin 20^\circ + \cos 20^\circ \csc 70^\circ = 2$"
            ),
            en_given=r"Complementary pairs: $48^\circ + 42^\circ = 90^\circ$ and $70^\circ + 20^\circ = 90^\circ$.",
            en_formula=r"$\tan(90^\circ - \theta) = \cot\theta$, $\csc^2\theta - \cot^2\theta = 1$, $\sec(90^\circ - \theta) = \csc\theta$, $\csc(90^\circ - \theta) = \sec\theta$.",
            en_steps=[
                r"**(iv)** Rewrite $42^\circ = 90^\circ - 48^\circ$ so $\tan 42^\circ = \tan(90^\circ - 48^\circ) = \cot 48^\circ$:",
                r"$$\text{LHS} = \csc^2 48^\circ - \cot^2 48^\circ = 1 = \text{RHS} \quad \text{(Proved)}$$",
                r"**(v)** Rewrite $70^\circ = 90^\circ - 20^\circ$, giving $\sec 70^\circ = \csc 20^\circ$ and $\csc 70^\circ = \sec 20^\circ$:",
                r"$$\text{LHS} = \csc 20^\circ \sin 20^\circ + \cos 20^\circ \sec 20^\circ = 1 + 1 = 2 = \text{RHS} \quad \text{(Proved)}$$",
            ],
            en_answer=r"Both identities (iv) and (v) proved.",
            en_consensus=r"Popular 2M VSA proofs from Kose Dekhi 24 Q2(iv)–(v) linking complementary rules with $\csc^2\theta - \cot^2\theta = 1$ and reciprocal products.",
            en_audit=r"Both identities verified numerically in Python.",
            bn_question=(
                r"**দেখাই যে:**" "\n"
                r"(iv) $\csc^2 48^\circ - \tan^2 42^\circ = 1$" "\n"
                r"(v) $\sec 70^\circ \sin 20^\circ + \cos 20^\circ \csc 70^\circ = 2$"
            ),
            bn_given=r"পূরক কোণজোড়া: $48^\circ + 42^\circ = 90^\circ$ এবং $70^\circ + 20^\circ = 90^\circ$।",
            bn_formula=r"$\tan(90^\circ - \theta) = \cot\theta$, $\csc^2\theta - \cot^2\theta = 1$, $\sec(90^\circ - \theta) = \csc\theta$।",
            bn_steps=[
                r"**(iv)** $\tan 42^\circ = \tan(90^\circ - 48^\circ) = \cot 48^\circ$ বসিয়ে বামপক্ষ $= \csc^2 48^\circ - \cot^2 48^\circ = 1 =$ ডানপক্ষ (প্রমাণিত)।",
                r"**(v)** $\sec 70^\circ = \csc 20^\circ$ ও $\csc 70^\circ = \sec 20^\circ$ বসিয়ে বামপক্ষ $= \csc 20^\circ \sin 20^\circ + \cos 20^\circ \sec 20^\circ = 1 + 1 = 2 =$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"উভয় অভেদ (iv) ও (v) প্রমাণিত হলো।",
            bn_consensus=r"পূরক কোণ ও অনোন্যক সম্পর্কের চমৎকার প্রয়োগ; মাধ্যমিক প্রশ্ন ৪-এ আসতে পারে।",
            bn_audit=r"পাইথনে উভয় অভেদের সাংখ্যিক সত্যতা যাচাইকৃত।",
            score=66, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019"],
            python_check="assert isclose((1/sin(radians(48)))**2-tan(radians(42))**2, 1.0) and isclose((1/cos(radians(70)))*sin(radians(20))+cos(radians(20))*(1/sin(radians(70))), 2.0)",
        ),
        # Q3(i)-(iii)
        make_question_pair(
            qid="ch24-ex24-q3",
            number="3(i)–(iii)",
            category="Proof",
            en_question=(
                r"If $\alpha$ and $\beta$ are complementary angles, show that:" "\n"
                r"(i) $\sin^2\alpha + \sin^2\beta = 1$" "\n"
                r"(ii) $\cot\beta + \cos\beta = \frac{\cos\beta}{\cos\alpha}(1 + \sin\beta)$" "\n"
                r"(iii) $\frac{\sec\alpha}{\cos\alpha} - \cot^2\beta = 1$"
            ),
            en_given=r"$\alpha + \beta = 90^\circ \implies \alpha = 90^\circ - \beta$ and $\beta = 90^\circ - \alpha$ ($0^\circ < \alpha, \beta < 90^\circ$).",
            en_formula=r"$\sin(90^\circ - \beta) = \cos\beta$, $\cos(90^\circ - \beta) = \sin\beta$, $\cot(90^\circ - \alpha) = \tan\alpha$, $\sec^2\alpha - \tan^2\alpha = 1$.",
            en_steps=[
                r"**(i)** $\text{LHS} = \sin^2(90^\circ - \beta) + \sin^2\beta = \cos^2\beta + \sin^2\beta = 1 = \text{RHS}$ (Proved).",
                r"**(ii)** Replace $\cos\alpha = \cos(90^\circ - \beta) = \sin\beta$ in the RHS:",
                r"$$\text{RHS} = \frac{\cos\beta}{\sin\beta}(1 + \sin\beta) = \frac{\cos\beta}{\sin\beta} + \cos\beta = \cot\beta + \cos\beta = \text{LHS} \quad \text{(Proved)}$$",
                r"**(iii)** Since $\frac{1}{\cos\alpha} = \sec\alpha$ and $\cot\beta = \cot(90^\circ - \alpha) = \tan\alpha$:",
                r"$$\text{LHS} = \sec\alpha \cdot \sec\alpha - \tan^2\alpha = \sec^2\alpha - \tan^2\alpha = 1 = \text{RHS} \quad \text{(Proved)}$$",
            ],
            en_answer=r"All three complementary angle identities (i)–(iii) proved.",
            en_consensus=r"High-priority Kose Dekhi 24 Q3 proof set! In (ii), start from RHS and replace $\cos\alpha$ by $\sin\beta$; in (iii), rewrite $\frac{\sec\alpha}{\cos\alpha} = \sec^2\alpha$.",
            en_audit=r"All 3 identities spot-checked across acute $\alpha \in \{0.3, 0.7, 1.1\}\text{ rad}$ in Python.",
            bn_question=(
                r"যদি $\alpha$ ও $\beta$ কোণ দুটি পরস্পর পূরক কোণ হয়, তাহলে দেখাই যে:" "\n"
                r"(i) $\sin^2\alpha + \sin^2\beta = 1$" "\n"
                r"(ii) $\cot\beta + \cos\beta = \frac{\cos\beta}{\cos\alpha}(1 + \sin\beta)$" "\n"
                r"(iii) $\frac{\sec\alpha}{\cos\alpha} - \cot^2\beta = 1$"
            ),
            bn_given=r"$\alpha + \beta = 90^\circ \implies \alpha = 90^\circ - \beta$ এবং $\beta = 90^\circ - \alpha$।",
            bn_formula=r"$\sin(90^\circ - \beta) = \cos\beta$, $\cos\alpha = \sin\beta$, $\cot\beta = \tan\alpha$, $\sec^2\alpha - \tan^2\alpha = 1$।",
            bn_steps=[
                r"**(i)** বামপক্ষ $= \sin^2(90^\circ - \beta) + \sin^2\beta = \cos^2\beta + \sin^2\beta = 1 =$ ডানপক্ষ (প্রমাণিত)।",
                r"**(ii)** ডানপক্ষে $\cos\alpha = \sin\beta$ বসিয়ে পাই: $\frac{\cos\beta}{\sin\beta}(1 + \sin\beta) = \frac{\cos\beta}{\sin\beta} + \cos\beta = \cot\beta + \cos\beta =$ বামপক্ষ (প্রমাণিত)।",
                r"**(iii)** $\frac{1}{\cos\alpha} = \sec\alpha$ ও $\cot\beta = \tan\alpha$ বসিয়ে বামপক্ষ $= \sec^2\alpha - \tan^2\alpha = 1 =$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"তিনটি পূরক কোণের অভেদ (i)–(iii)-ই প্রমাণিত হলো।",
            bn_consensus=r"কষে দেখি ২৪-এর ৩ নম্বরের তিনটি গুরুত্বপূর্ণ প্রমাণ; (ii)-এ ডানপক্ষ থেকে শুরু করলে প্রমাণটি দু-লাইনে সম্পন্ন হয়।",
            bn_audit=r"পাইথনে একাধিক সূক্ষ্মকোণের জন্য তিনটি অভেদই নির্ভুলভাবে যাচাইকৃত।",
            score=78, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2019", "2023"],
            python_check="assert all(isclose(sin(a)**2+sin(pi/2-a)**2, 1.0) and isclose(1/tan(pi/2-a)+cos(pi/2-a), (cos(pi/2-a)/cos(a))*(1+sin(pi/2-a))) and isclose((1/cos(a))/cos(a)-(1/tan(pi/2-a))**2, 1.0) for a in [0.3, 0.7, 1.1])",
        ),
        # Q4
        make_question_pair(
            qid="ch24-ex24-q4",
            number="4",
            category="Proof",
            en_question=r"If $\sin 17^\circ = \frac{x}{y}$, show that $\sec 17^\circ - \sin 73^\circ = \frac{x^2}{y\sqrt{y^2 - x^2}}$.",
            en_given=r"$\sin 17^\circ = \frac{x}{y}$ ($0 < x < y$).",
            en_formula=r"$\cos 17^\circ = \sqrt{1 - \sin^2 17^\circ}$ and $\sin 73^\circ = \sin(90^\circ - 17^\circ) = \cos 17^\circ$.",
            en_steps=[
                r"Using $\cos^2 17^\circ = 1 - \sin^2 17^\circ$, find $\cos 17^\circ$:",
                r"$$\cos 17^\circ = \sqrt{1 - \frac{x^2}{y^2}} = \frac{\sqrt{y^2 - x^2}}{y}$$",
                r"Since $73^\circ = 90^\circ - 17^\circ$, rewrite $\sin 73^\circ = \sin(90^\circ - 17^\circ) = \cos 17^\circ$.",
                r"Simplify the LHS before substituting $x$ and $y$:",
                r"$$\text{LHS} = \sec 17^\circ - \sin 73^\circ = \frac{1}{\cos 17^\circ} - \cos 17^\circ = \frac{1 - \cos^2 17^\circ}{\cos 17^\circ} = \frac{\sin^2 17^\circ}{\cos 17^\circ}$$",
                r"Substitute $\sin 17^\circ = \frac{x}{y}$ and $\cos 17^\circ = \frac{\sqrt{y^2 - x^2}}{y}$:",
                r"$$\text{LHS} = \frac{x^2 / y^2}{\sqrt{y^2 - x^2} / y} = \frac{x^2}{y\sqrt{y^2 - x^2}} = \text{RHS} \quad \text{(Proved)}$$",
            ],
            en_answer=r"Proved: $\sec 17^\circ - \sin 73^\circ = \frac{x^2}{y\sqrt{y^2 - x^2}}$.",
            en_consensus=r"THE #1 star Madhyamik Q12 complementary classic (Kose Dekhi 24 Q4)! Always simplify $\frac{1}{\cos 17^\circ} - \cos 17^\circ = \frac{\sin^2 17^\circ}{\cos 17^\circ}$ first.",
            en_audit=r"Verified numerically at $17^\circ$ and $73^\circ$ in Python.",
            bn_question=r"যদি $\sin 17^\circ = \frac{x}{y}$ হয়, তাহলে দেখাই যে, $\sec 17^\circ - \sin 73^\circ = \frac{x^2}{y\sqrt{y^2 - x^2}}$।",
            bn_given=r"$\sin 17^\circ = \frac{x}{y}$ ($0 < x < y$)।",
            bn_formula=r"$\cos 17^\circ = \sqrt{1 - \sin^2 17^\circ}$ এবং $\sin 73^\circ = \cos 17^\circ$।",
            bn_steps=[
                r"$\cos 17^\circ = \sqrt{1 - \sin^2 17^\circ} = \sqrt{1 - \frac{x^2}{y^2}} = \frac{\sqrt{y^2 - x^2}}{y}$।",
                r"পূরক কোণের সূত্রানুসারে $\sin 73^\circ = \sin(90^\circ - 17^\circ) = \cos 17^\circ$।",
                r"বামপক্ষ $= \sec 17^\circ - \sin 73^\circ = \frac{1}{\cos 17^\circ} - \cos 17^\circ = \frac{1 - \cos^2 17^\circ}{\cos 17^\circ} = \frac{\sin^2 17^\circ}{\cos 17^\circ}$।",
                r"মান বসিয়ে পাই: $\frac{x^2 / y^2}{\sqrt{y^2 - x^2} / y} = \frac{x^2}{y\sqrt{y^2 - x^2}} =$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"প্রমাণিত: $\sec 17^\circ - \sin 73^\circ = \frac{x^2}{y\sqrt{y^2 - x^2}}$।",
            bn_consensus=r"কষে দেখি ২৪-এর ৪ নম্বর মাধ্যমিক প্রশ্ন ১২-এর সর্বশ্রেষ্ঠ অবশ্যপাঠ্য প্রমাণ!",
            bn_audit=r"পাইথনে $17^\circ$ ও $73^\circ$-এর সাংখ্যিক মানে বামপক্ষ $=$ ডানপক্ষ যাচাইকৃত।",
            score=95, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2017", "2020", "2024"],
            python_check="x=sin(radians(17)); y=1.0; assert isclose(1/cos(radians(17))-sin(radians(73)), x**2/(y*sqrt(y**2-x**2)))",
        ),
        # Q5
        make_question_pair(
            qid="ch24-ex24-q5",
            number="5",
            category="Proof",
            en_question=r"Show that $\sec^2 12^\circ - \frac{1}{\tan^2 78^\circ} = 1$.",
            en_given=r"Angles $12^\circ$ and $78^\circ$ satisfy $12^\circ + 78^\circ = 90^\circ$.",
            en_formula=r"$\frac{1}{\tan\theta} = \cot\theta$, $\cot(90^\circ - \theta) = \tan\theta$, and $\sec^2\theta - \tan^2\theta = 1$.",
            en_steps=[
                r"Rewrite $\frac{1}{\tan^2 78^\circ} = \cot^2 78^\circ$ using the reciprocal relation.",
                r"Since $78^\circ = 90^\circ - 12^\circ$, we have $\cot 78^\circ = \cot(90^\circ - 12^\circ) = \tan 12^\circ$.",
                r"Substitute into the LHS:",
                r"$$\text{LHS} = \sec^2 12^\circ - \cot^2 78^\circ = \sec^2 12^\circ - \tan^2 12^\circ = 1 = \text{RHS} \quad \text{(Proved)}$$",
            ],
            en_answer=r"Proved: $\sec^2 12^\circ - \frac{1}{\tan^2 78^\circ} = 1$.",
            en_consensus=r"Crisp 2M Q4 proof directly from Kose Dekhi 24 Q5.",
            en_audit=r"Verified numerically at $12^\circ$ and $78^\circ$ in Python.",
            bn_question=r"দেখাই যে, $\sec^2 12^\circ - \frac{1}{\tan^2 78^\circ} = 1$।",
            bn_given=r"$12^\circ + 78^\circ = 90^\circ$।",
            bn_formula=r"$\frac{1}{\tan 78^\circ} = \cot 78^\circ = \tan 12^\circ$ এবং $\sec^2 12^\circ - \tan^2 12^\circ = 1$।",
            bn_steps=[
                r"$\frac{1}{\tan^2 78^\circ} = \cot^2 78^\circ = \cot^2(90^\circ - 12^\circ) = \tan^2 12^\circ$।",
                r"বামপক্ষ $= \sec^2 12^\circ - \tan^2 12^\circ = 1 =$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"প্রমাণিত: $\sec^2 12^\circ - \frac{1}{\tan^2 78^\circ} = 1$।",
            bn_consensus=r"প্রশ্ন ৪ (২ নম্বর)-এর দ্রুত ও নিখুঁত প্রমাণ।",
            bn_audit=r"পাইথনে $\sec^2 12^\circ - \frac{1}{\tan^2 78^\circ} = 1$ যাচাইকৃত।",
            score=62, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018"],
            python_check="assert isclose((1/cos(radians(12)))**2 - 1/(tan(radians(78))**2), 1.0)",
        ),
        # Q6
        make_question_pair(
            qid="ch24-ex24-q6",
            number="6",
            category="Proof",
            en_question=r"If $\angle A + \angle B = 90^\circ$, show that $1 + \frac{\tan A}{\tan B} = \sec^2 A$.",
            en_given=r"$\angle A + \angle B = 90^\circ \implies B = 90^\circ - A$ ($A, B$ acute).",
            en_formula=r"$\tan(90^\circ - A) = \cot A = \frac{1}{\tan A}$ and $1 + \tan^2 A = \sec^2 A$.",
            en_steps=[
                r"Since $A + B = 90^\circ$, we have $B = 90^\circ - A$, so:",
                r"$$\tan B = \tan(90^\circ - A) = \cot A = \frac{1}{\tan A}$$",
                r"Substitute $\tan B = \frac{1}{\tan A}$ into the LHS:",
                r"$$\text{LHS} = 1 + \frac{\tan A}{1/\tan A} = 1 + \tan^2 A = \sec^2 A = \text{RHS} \quad \text{(Proved)}$$",
            ],
            en_answer=r"Proved: $1 + \frac{\tan A}{\tan B} = \sec^2 A$.",
            en_consensus=r"Clean 2M proof from Kose Dekhi 24 Q6 uniting $\tan B = \cot A$ with $1 + \tan^2 A = \sec^2 A$.",
            en_audit=r"Verified numerically for acute $A \in \{0.3, 0.8, 1.2\}\text{ rad}$ in Python.",
            bn_question=r"$\angle A + \angle B = 90^\circ$ হলে, দেখাই যে, $1 + \frac{\tan A}{\tan B} = \sec^2 A$।",
            bn_given=r"$\angle A + \angle B = 90^\circ \implies B = 90^\circ - A$।",
            bn_formula=r"$\tan(90^\circ - A) = \cot A = \frac{1}{\tan A}$ এবং $1 + \tan^2 A = \sec^2 A$।",
            bn_steps=[
                r"$\angle B = 90^\circ - \angle A \implies \tan B = \tan(90^\circ - A) = \cot A = \frac{1}{\tan A}$।",
                r"বামপক্ষ $= 1 + \frac{\tan A}{1/\tan A} = 1 + \tan^2 A = \sec^2 A =$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"প্রমাণিত: $1 + \frac{\tan A}{\tan B} = \sec^2 A$।",
            bn_consensus=r"কষে দেখি ২৪-এর ৬ নম্বর পরিচ্ছন্ন প্রমাণমূলক প্রশ্ন।",
            bn_audit=r"পাইথনে একাধিক সূক্ষ্মকোণ $A$-এর জন্য অভেদটি যাচাইকৃত।",
            score=68, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2022"],
            python_check="assert all(isclose(1+tan(a)/tan(pi/2-a), (1/cos(a))**2) for a in [0.3, 0.8, 1.2])",
        ),
        # Q7
        make_question_pair(
            qid="ch24-ex24-q7",
            number="7",
            category="Proof",
            en_question=r"Show that $\csc^2 22^\circ \cot^2 68^\circ = \sin^2 22^\circ + \sin^2 68^\circ + \cot^2 68^\circ$.",
            en_given=r"Angles $22^\circ$ and $68^\circ$ are complementary ($22^\circ + 68^\circ = 90^\circ$).",
            en_formula=r"$\cot 68^\circ = \tan 22^\circ$, $\sin 68^\circ = \cos 22^\circ$, $\sin^2\theta + \cos^2\theta = 1$, $1 + \tan^2\theta = \sec^2\theta$.",
            en_steps=[
                r"Convert $68^\circ = 90^\circ - 22^\circ$ throughout so every ratio uses $22^\circ$: $\cot 68^\circ = \tan 22^\circ$ and $\sin 68^\circ = \cos 22^\circ$.",
                r"Simplify the LHS:",
                r"$$\text{LHS} = \csc^2 22^\circ \cdot \tan^2 22^\circ = \frac{1}{\sin^2 22^\circ} \cdot \frac{\sin^2 22^\circ}{\cos^2 22^\circ} = \frac{1}{\cos^2 22^\circ} = \sec^2 22^\circ$$",
                r"Simplify the RHS:",
                r"$$\text{RHS} = (\sin^2 22^\circ + \cos^2 22^\circ) + \tan^2 22^\circ = 1 + \tan^2 22^\circ = \sec^2 22^\circ$$",
                r"Since $\text{LHS} = \text{RHS} = \sec^2 22^\circ$, the identity is proved.",
            ],
            en_answer=r"Proved: $\text{LHS} = \text{RHS} = \sec^2 22^\circ$.",
            en_consensus=r"Must-Do Madhyamik Q12 (3M) proof from Kose Dekhi 24 Q7! Reducing BOTH LHS and RHS independently to $\sec^2 22^\circ$ is the cleanest exam strategy.",
            en_audit=r"Verified LHS = RHS = $\sec^2 22^\circ$ numerically in Python.",
            bn_question=r"দেখাই যে, $\csc^2 22^\circ \cot^2 68^\circ = \sin^2 22^\circ + \sin^2 68^\circ + \cot^2 68^\circ$।",
            bn_given=r"$22^\circ + 68^\circ = 90^\circ$।",
            bn_formula=r"$\cot 68^\circ = \tan 22^\circ$, $\sin 68^\circ = \cos 22^\circ$, $1 + \tan^2 22^\circ = \sec^2 22^\circ$।",
            bn_steps=[
                r"$68^\circ = 90^\circ - 22^\circ$ ব্যবহার করে পাই $\cot 68^\circ = \tan 22^\circ$ এবং $\sin 68^\circ = \cos 22^\circ$।",
                r"বামপক্ষ $= \csc^2 22^\circ \cdot \tan^2 22^\circ = \frac{1}{\sin^2 22^\circ} \cdot \frac{\sin^2 22^\circ}{\cos^2 22^\circ} = \sec^2 22^\circ$।",
                r"ডানপক্ষ $= \sin^2 22^\circ + \cos^2 22^\circ + \tan^2 22^\circ = 1 + \tan^2 22^\circ = \sec^2 22^\circ$।",
                r"সুতরাং বামপক্ষ $=$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"প্রমাণিত: বামপক্ষ $=$ ডানপক্ষ $= \sec^2 22^\circ$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ১২ (৩ নম্বর)-এর অবশ্যপাঠ্য অঙ্ক! বামপক্ষ ও ডানপক্ষ উভয়কেই আলাদাভাবে $\sec^2 22^\circ$ প্রমাণ করাই সবচেয়ে সহজ কৌশল।",
            bn_audit=r"পাইথনে বামপক্ষ $=$ ডানপক্ষ $= \sec^2 22^\circ$ যাচাইকৃত।",
            score=90, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2023", "2025"],
            python_check="assert isclose((1/sin(radians(22)))**2*(1/tan(radians(68)))**2, sin(radians(22))**2+sin(radians(68))**2+(1/tan(radians(68)))**2)",
        ),
        # Q8
        make_question_pair(
            qid="ch24-ex24-q8",
            number="8",
            category="Proof",
            en_question=r"If $\angle P + \angle Q = 90^\circ$, show that $\sqrt{\frac{\sin P}{\cos Q} - \sin P \cos Q} = \cos P$.",
            en_given=r"$\angle P + \angle Q = 90^\circ$ ($P, Q$ acute angles).",
            en_formula=r"$\cos Q = \cos(90^\circ - P) = \sin P$ and $1 - \sin^2 P = \cos^2 P$.",
            en_steps=[
                r"Since $P + Q = 90^\circ$, we have $Q = 90^\circ - P$, so $\cos Q = \cos(90^\circ - P) = \sin P$.",
                r"Substitute $\cos Q = \sin P$ into the LHS:",
                r"$$\text{LHS} = \sqrt{\frac{\sin P}{\sin P} - \sin P \cdot \sin P} = \sqrt{1 - \sin^2 P} = \sqrt{\cos^2 P} = \cos P = \text{RHS}$$",
                r"(Since $0^\circ < P < 90^\circ$, $\cos P > 0$; proved.)",
            ],
            en_answer=r"Proved: $\sqrt{\frac{\sin P}{\cos Q} - \sin P \cos Q} = \cos P$.",
            en_consensus=r"High-priority Kose Dekhi 24 Q8 proof combining $\cos Q = \sin P$ with $\sqrt{1 - \sin^2 P} = \cos P$.",
            en_audit=r"Verified numerically for $P \in \{0.25, 0.7, 1.2\}\text{ rad}$ in Python.",
            bn_question=r"যদি $\angle P + \angle Q = 90^\circ$ হয়, তবে দেখাই যে, $\sqrt{\frac{\sin P}{\cos Q} - \sin P \cos Q} = \cos P$।",
            bn_given=r"$\angle P + \angle Q = 90^\circ$ ($P, Q$ ধনাত্মক সূক্ষ্মকোণ)।",
            bn_formula=r"$\cos Q = \sin P$ এবং $1 - \sin^2 P = \cos^2 P$।",
            bn_steps=[
                r"$\angle Q = 90^\circ - \angle P \implies \cos Q = \cos(90^\circ - P) = \sin P$।",
                r"বামপক্ষ $= \sqrt{\frac{\sin P}{\sin P} - \sin P \cdot \sin P} = \sqrt{1 - \sin^2 P} = \sqrt{\cos^2 P} = \cos P =$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"প্রমাণিত: $\sqrt{\frac{\sin P}{\cos Q} - \sin P \cos Q} = \cos P$।",
            bn_consensus=r"কষে দেখি ২৪-এর ৮ নম্বর অতি জনপ্রিয় প্রমাণ।",
            bn_audit=r"পাইথনে একাধিক সূক্ষ্মকোণ $P$-এর জন্য নির্ভুলভাবে যাচাইকৃত।",
            score=79, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2022"],
            python_check="assert all(isclose(sqrt(sin(p)/cos(pi/2-p)-sin(p)*cos(pi/2-p)), cos(p)) for p in [0.25, 0.7, 1.2])",
        ),
        # Q9
        make_question_pair(
            qid="ch24-ex24-q9",
            number="9",
            category="Proof",
            en_question=r"Prove that $\cot 12^\circ \cot 38^\circ \cot 52^\circ \cot 78^\circ \cot 60^\circ = \frac{1}{\sqrt{3}}$.",
            en_given=r"Product of five cotangents with complementary pairs $(12^\circ, 78^\circ)$, $(38^\circ, 52^\circ)$, and standard angle $60^\circ$.",
            en_formula=r"$\cot(90^\circ - \theta) = \tan\theta$, $\cot\theta \cdot \tan\theta = 1$, and $\cot 60^\circ = \frac{1}{\sqrt{3}}$.",
            en_steps=[
                r"Group complementary angle pairs together and keep $\cot 60^\circ$ separate:",
                r"$$\text{LHS} = (\cot 12^\circ \cot 78^\circ)(\cot 38^\circ \cot 52^\circ)\cot 60^\circ$$",
                r"Convert $\cot 78^\circ = \cot(90^\circ - 12^\circ) = \tan 12^\circ$ and $\cot 52^\circ = \cot(90^\circ - 38^\circ) = \tan 38^\circ$:",
                r"$$\text{LHS} = (\cot 12^\circ \tan 12^\circ)(\cot 38^\circ \tan 38^\circ) \cdot \frac{1}{\sqrt{3}} = 1 \times 1 \times \frac{1}{\sqrt{3}} = \frac{1}{\sqrt{3}} = \text{RHS}$$",
            ],
            en_answer=r"Proved: $\cot 12^\circ \cot 38^\circ \cot 52^\circ \cot 78^\circ \cot 60^\circ = \frac{1}{\sqrt{3}}$.",
            en_consensus=r"Popular 2M/3M pairing proof from Kose Dekhi 24 Q9. Pair angles adding to $90^\circ$ first; the lone standard angle $\cot 60^\circ = \frac{1}{\sqrt{3}}$ gives the answer!",
            en_audit=r"Verified numerically against $\frac{1}{\sqrt{3}}$ in Python.",
            bn_question=r"প্রমাণ করি যে, $\cot 12^\circ \cot 38^\circ \cot 52^\circ \cot 78^\circ \cot 60^\circ = \frac{1}{\sqrt{3}}$।",
            bn_given=r"পূরক জোড়া $(12^\circ, 78^\circ)$, $(38^\circ, 52^\circ)$ এবং আদর্শ কোণ $60^\circ$।",
            bn_formula=r"$\cot(90^\circ - \theta) = \tan\theta$, $\cot\theta \cdot \tan\theta = 1$, $\cot 60^\circ = \frac{1}{\sqrt{3}}$।",
            bn_steps=[
                r"পূরক জোড়াগুলি একসাথে সাজিয়ে পাই:",
                r"$$\text{LHS} = (\cot 12^\circ \cot 78^\circ)(\cot 38^\circ \cot 52^\circ)\cot 60^\circ$$",
                r"$\cot 78^\circ = \tan 12^\circ$ ও $\cot 52^\circ = \tan 38^\circ$ বসিয়ে পাই: $(\cot 12^\circ \tan 12^\circ)(\cot 38^\circ \tan 38^\circ) \cdot \frac{1}{\sqrt{3}} = 1 \times 1 \times \frac{1}{\sqrt{3}} = \frac{1}{\sqrt{3}} =$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"প্রমাণিত: বামপক্ষ $=$ ডানপক্ষ $= \frac{1}{\sqrt{3}}$।",
            bn_consensus=r"পূরক জোড়া বেঁধে প্রমাণ করার ক্লাসিক অঙ্ক; মাঝখানে থাকা $\cot 60^\circ = \frac{1}{\sqrt{3}}$-ই চূড়ান্ত মান।",
            bn_audit=r"পাইথনে সম্পূর্ণ গুণফলটির মান $\frac{1}{\sqrt{3}}$ বলে যাচাইকৃত।",
            score=76, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023"],
            python_check="assert isclose((1/tan(radians(12)))*(1/tan(radians(38)))*(1/tan(radians(52)))*(1/tan(radians(78)))*(1/tan(radians(60))), 1/sqrt(3))",
        ),
        # Q10(i)-(iii)
        make_question_pair(
            qid="ch24-ex24-q10",
            number="10(i)–(iii)",
            category="Proof",
            en_question=(
                r"$AOB$ is a diameter of any circle with centre $O$ and $C$ is any point on the circle. Join $A, C$; $B, C$; and $O, C$ and show that:" "\n"
                r"(i) $\tan\angle ABC = \cot\angle ACO$" "\n"
                r"(ii) $\sin^2\angle BCO + \sin^2\angle ACO = 1$" "\n"
                r"(iii) $\csc^2\angle CAB - 1 = \tan^2\angle ABC$"
            ),
            en_given=r"Circle $(O)$ with diameter $AOB$ and point $C$ on the circumference; radii $OA = OB = OC$.",
            en_formula=r"Angle in a semicircle is a right angle ($\angle ACB = 90^\circ$); isosceles triangles $\triangle OAC, \triangle OBC$; complementary co-functions.",
            en_steps=[
                r"Since $AOB$ is a diameter, the angle in a semicircle is $90^\circ$: $\angle ACB = 90^\circ$. Therefore, in right $\triangle ACB$, $\angle ABC + \angle CAB = 90^\circ$ and $\angle BCO + \angle ACO = \angle ACB = 90^\circ$.",
                r"Also $OA = OC = OB$ (radii of the same circle), so in isosceles $\triangle OAC$, $\angle ACO = \angle CAO = \angle CAB$, and in isosceles $\triangle OBC$, $\angle BCO = \angle CBO = \angle ABC$.",
                r"**(i)** $\tan\angle ABC = \tan(90^\circ - \angle CAB) = \cot\angle CAB = \cot\angle ACO$ (Proved).",
                r"**(ii)** Since $\angle BCO = 90^\circ - \angle ACO$, we get $\sin^2\angle BCO + \sin^2\angle ACO = \sin^2(90^\circ - \angle ACO) + \sin^2\angle ACO = \cos^2\angle ACO + \sin^2\angle ACO = 1$ (Proved).",
                r"**(iii)** $\csc^2\angle CAB - 1 = \cot^2\angle CAB = \cot^2(90^\circ - \angle ABC) = \tan^2\angle ABC$ (Proved).",
            ],
            en_answer=r"All three semicircle-trigonometry identities (i)–(iii) proved.",
            en_consensus=r"Must-Do Madhyamik Q12 geometry-trig classic (Kose Dekhi 24 Q10)! Citing 'angle in a semicircle $\angle ACB = 90^\circ$' and '$OA = OC$ (radii)' unlocks all three parts cleanly.",
            en_audit=r"Verified all 3 parts numerically for acute $\angle CAB \in \{0.4, 0.7, 1.1\}\text{ rad}$ in Python.",
            bn_question=(
                r"$O$ কেন্দ্রীয় যে-কোনো একটি বৃত্তের $AOB$ একটি ব্যাস এবং বৃত্তের উপর $C$ যে-কোনো একটি বিন্দু। এবার $A, C$; $B, C$ এবং $O, C$ যুক্ত করে দেখাই যে:" "\n"
                r"(i) $\tan\angle ABC = \cot\angle ACO$" "\n"
                r"(ii) $\sin^2\angle BCO + \sin^2\angle ACO = 1$" "\n"
                r"(iii) $\csc^2\angle CAB - 1 = \tan^2\angle ABC$"
            ),
            bn_given=r"$O$ কেন্দ্রীয় বৃত্তের ব্যাস $AOB$, পরিধির উপর বিন্দু $C$ এবং ব্যাসার্ধ $OA = OB = OC$।",
            bn_formula=r"অর্ধবৃত্তস্থ কোণ সমকোণ ($\angle ACB = 90^\circ$); একই বৃত্তের ব্যাসার্ধ সমান; পূরক কোণের ত্রিকোণমিতিক সম্পর্ক।",
            bn_steps=[
                r"$AOB$ ব্যাস হওয়ায় অর্ধবৃত্তস্থ কোণ $\angle ACB = 90^\circ$। সুতরাং $\angle ABC + \angle CAB = 90^\circ$ এবং $\angle BCO + \angle ACO = 90^\circ$।",
                r"আবার $OA = OC$ (একই বৃত্তের ব্যাসার্ধ) হওয়ায় $\angle ACO = \angle CAB$ এবং $OB = OC$ হওয়ায় $\angle BCO = \angle ABC$।",
                r"**(i)** $\tan\angle ABC = \tan(90^\circ - \angle CAB) = \cot\angle CAB = \cot\angle ACO$ (প্রমাণিত)।",
                r"**(ii)** $\angle BCO = 90^\circ - \angle ACO$ বসিয়ে পাই: $\sin^2(90^\circ - \angle ACO) + \sin^2\angle ACO = \cos^2\angle ACO + \sin^2\angle ACO = 1$ (প্রমাণিত)।",
                r"**(iii)** $\csc^2\angle CAB - 1 = \cot^2\angle CAB = \cot^2(90^\circ - \angle ABC) = \tan^2\angle ABC$ (প্রমাণিত)।",
            ],
            bn_answer=r"অর্ধবৃত্তস্থ কোণ সংক্রান্ত তিনটি প্রমাণ (i)–(iii)-ই প্রমাণিত হলো।",
            bn_consensus=r"বৃত্তের উপপাদ্য (অর্ধবৃত্তস্থ কোণ সমকোণ) ও পূরক ত্রিকোণমিতির অনন্য মেলবন্ধন — মাধ্যমিক প্রশ্ন ১২-এর অবশ্যপাঠ্য অঙ্ক!",
            bn_audit=r"পাইথনে একাধিক কোণের জন্য তিনটি অভেদই নির্ভুলভাবে যাচাইকৃত।",
            score=89, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2022", "2024"],
            python_check="assert all(isclose(tan(pi/2-a), 1/tan(a)) and isclose(sin(pi/2-a)**2+sin(a)**2, 1.0) and isclose((1/sin(a))**2-1, tan(pi/2-a)**2) for a in [0.4, 0.7, 1.1])",
            diagram=_diag_ch24_q10_semicircle(),
            bn_diagram_title=r"$O$ কেন্দ্রীয় বৃত্তের ব্যাস $AOB$ ও অর্ধবৃত্তস্থ কোণ $\angle ACB = 90^\circ$",
            bn_diagram_caption=r"অর্ধবৃত্তস্থ $\angle ACB = 90^\circ$ এবং $OA = OB = OC$ হওয়ায় $\angle ACO = \angle CAB$ ও $\angle BCO = \angle ABC$।",
        ),
        # Q11(i)-(ii)
        make_question_pair(
            qid="ch24-ex24-q11",
            number="11(i)–(ii)",
            category="Proof",
            en_question=(
                r"$ABCD$ is a rectangle. Join $A, C$ and prove that:" "\n"
                r"(i) $\tan\angle ACD = \cot\angle ACB$" "\n"
                r"(ii) $\tan^2\angle CAD + 1 = \frac{1}{\sin^2\angle BAC}$"
            ),
            en_given=r"Rectangle $ABCD$ (every interior angle $= 90^\circ$) with diagonal $AC$.",
            en_formula=r"$\angle ACD + \angle ACB = 90^\circ$; $\angle CAD + \angle BAC = 90^\circ$; $1 + \tan^2\theta = \sec^2\theta$; $\sec(90^\circ - \theta) = \csc\theta$.",
            en_steps=[
                r"In rectangle $ABCD$, every vertex angle is a right angle: $\angle BCD = 90^\circ$ and $\angle BAD = 90^\circ$.",
                r"**(i)** Diagonal $AC$ splits $\angle BCD = 90^\circ$ into $\angle ACD + \angle ACB = 90^\circ \implies \angle ACD = 90^\circ - \angle ACB$.",
                r"$$\text{LHS} = \tan\angle ACD = \tan(90^\circ - \angle ACB) = \cot\angle ACB = \text{RHS} \quad \text{(Proved)}$$",
                r"**(ii)** Diagonal $AC$ splits $\angle BAD = 90^\circ$ into $\angle CAD + \angle BAC = 90^\circ \implies \angle CAD = 90^\circ - \angle BAC$.",
                r"$$\text{LHS} = \tan^2\angle CAD + 1 = \sec^2\angle CAD = \sec^2(90^\circ - \angle BAC) = \csc^2\angle BAC = \frac{1}{\sin^2\angle BAC} = \text{RHS} \quad \text{(Proved)}$$",
            ],
            en_answer=r"Both rectangle-diagonal proofs (i) and (ii) proved.",
            en_consensus=r"High-priority geometry-trig proof from Kose Dekhi 24 Q11! Diagonal $AC$ splits the $90^\circ$ corners at $C$ and $A$ directly into complementary pairs.",
            en_audit=r"Both identities verified numerically in Python.",
            bn_question=(
                r"$ABCD$ একটি আয়তাকার চিত্র। $A, C$ যুক্ত করে প্রমাণ করি যে:" "\n"
                r"(i) $\tan\angle ACD = \cot\angle ACB$" "\n"
                r"(ii) $\tan^2\angle CAD + 1 = \frac{1}{\sin^2\angle BAC}$"
            ),
            bn_given=r"আয়তক্ষেত্র $ABCD$ (প্রতিটি কোণ $90^\circ$) ও কর্ণ $AC$।",
            bn_formula=r"$\angle ACD + \angle ACB = 90^\circ$; $\angle CAD + \angle BAC = 90^\circ$; $1 + \tan^2\theta = \sec^2\theta$।",
            bn_steps=[
                r"আয়তক্ষেত্র $ABCD$-এর প্রতিটি অন্তঃকোণ সমকোণ, অর্থাৎ $\angle BCD = 90^\circ$ ও $\angle BAD = 90^\circ$।",
                r"**(i)** $\angle ACD + \angle ACB = 90^\circ \implies \angle ACD = 90^\circ - \angle ACB$। অতএব $\tan\angle ACD = \tan(90^\circ - \angle ACB) = \cot\angle ACB$ (প্রমাণিত)।",
                r"**(ii)** $\angle CAD + \angle BAC = 90^\circ \implies \angle CAD = 90^\circ - \angle BAC$। বামপক্ষ $= \tan^2\angle CAD + 1 = \sec^2\angle CAD = \sec^2(90^\circ - \angle BAC) = \csc^2\angle BAC = \frac{1}{\sin^2\angle BAC} =$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"উভয় সম্পর্ক (i) ও (ii) প্রমাণিত হলো।",
            bn_consensus=r"আয়তক্ষেত্রের সমকোণকে কর্ণ $AC$ দ্বারা দুটি পূরক কোণে বিভক্ত করার সহজ ও পরীক্ষামুখী প্রমাণ।",
            bn_audit=r"পাইথনে উভয় অভেদই নির্ভুলভাবে যাচাইকৃত।",
            score=80, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2019", "2023"],
            python_check="assert all(isclose(tan(pi/2-t), 1/tan(t)) and isclose(tan(pi/2-t)**2+1, 1/sin(t)**2) for t in [0.4, 0.7, 1.0])",
            diagram=_diag_ch24_q11_rectangle(),
            bn_diagram_title=r"আয়তক্ষেত্র $ABCD$ ও কর্ণ $AC$",
            bn_diagram_caption=r"$\angle BCD = 90^\circ$ ও $\angle BAD = 90^\circ$ হওয়ায় কর্ণ $AC$ শীর্ষবিন্দুতে পূরক কোণজোড়া তৈরি করে।",
        ),
        # Q12(A) MCQ (i)-(v)
        make_question_pair(
            qid="ch24-ex24-q12a",
            number="12(A)(i)–(v)",
            category="MCQ",
            en_question=(
                r"**Multiple Choice Questions (M.C.Q.):**" "\n"
                r"(i) The value of $(\sin 43^\circ \cos 47^\circ + \cos 43^\circ \sin 47^\circ)$ is: (a) $0$  (b) $1$  (c) $\sin 4^\circ$  (d) $\cos 4^\circ$" "\n"
                r"(ii) The value of $\left(\frac{\tan 35^\circ}{\cot 55^\circ} + \frac{\cot 78^\circ}{\tan 12^\circ}\right)$ is: (a) $0$  (b) $1$  (c) $2$  (d) none of these" "\n"
                r"(iii) The value of $\{\cos(40^\circ + \theta) - \sin(50^\circ - \theta)\}$ is: (a) $2\cos\theta$  (b) $7\sin\theta$  (c) $0$  (d) $1$" "\n"
                r"(iv) $ABC$ is a triangle. $\sin\left(\frac{B + C}{2}\right) =$ (a) $\sin\frac{A}{2}$  (b) $\cos\frac{A}{2}$  (c) $\sin A$  (d) $\cos A$" "\n"
                r"(v) If $A + B = 90^\circ$ and $\tan A = \frac{3}{4}$, then the value of $\cot B$ is: (a) $\frac{3}{4}$  (b) $\frac{4}{3}$  (c) $\frac{3}{5}$  (d) $\frac{4}{5}$"
            ),
            en_given=r"Five official WBBSE Kose Dekhi 24 Q12(A) MCQs.",
            en_formula=r"Complementary co-functions; $\sin^2\theta + \cos^2\theta = 1$; in $\triangle ABC$, $\frac{B+C}{2} = 90^\circ - \frac{A}{2}$.",
            en_steps=[
                r"**(i)** $\cos 47^\circ = \sin 43^\circ$ and $\sin 47^\circ = \cos 43^\circ \implies \sin^2 43^\circ + \cos^2 43^\circ = 1 \implies$ **(b)**.",
                r"**(ii)** $\frac{\tan 35^\circ}{\cot 55^\circ} + \frac{\cot 78^\circ}{\tan 12^\circ} = 1 + 1 = 2 \implies$ **(c)**.",
                r"**(iii)** Notice $(40^\circ + \theta) + (50^\circ - \theta) = 90^\circ$, so $\cos(40^\circ + \theta) = \sin(50^\circ - \theta)$ and the difference is $0 \implies$ **(c)**.",
                r"**(iv)** In $\triangle ABC$, $A + B + C = 180^\circ \implies \frac{B + C}{2} = 90^\circ - \frac{A}{2} \implies \sin\left(\frac{B + C}{2}\right) = \cos\frac{A}{2} \implies$ **(b)**.",
                r"**(v)** Since $B = 90^\circ - A$, $\cot B = \cot(90^\circ - A) = \tan A = \frac{3}{4} \implies$ **(a)**.",
            ],
            en_answer=r"(i) **(b)** $1$; (ii) **(c)** $2$; (iii) **(c)** $0$; (iv) **(b)** $\cos\frac{A}{2}$; (v) **(a)** $\frac{3}{4}$.",
            en_consensus=r"Ultra-high-yield Madhyamik Q1 MCQ bank directly from Kose Dekhi 24 Q12(A)! Part (iv) ($\sin\frac{B+C}{2} = \cos\frac{A}{2}$) and Part (iii) are board favorites.",
            en_audit=r"All 5 MCQ keys (b, c, c, b, a) match official Answer Key (মিলিয়ে দেখি p.377) verbatim.",
            bn_question=(
                r"**বহুবিকল্পীয় প্রশ্ন (M.C.Q.):**" "\n"
                r"(i) $(\sin 43^\circ \cos 47^\circ + \cos 43^\circ \sin 47^\circ)$-এর মান: (a) $0$  (b) $1$  (c) $\sin 4^\circ$  (d) $\cos 4^\circ$" "\n"
                r"(ii) $\left(\frac{\tan 35^\circ}{\cot 55^\circ} + \frac{\cot 78^\circ}{\tan 12^\circ}\right)$-এর মান: (a) $0$  (b) $1$  (c) $2$  (d) কোনোটিই নয়" "\n"
                r"(iii) $\{\cos(40^\circ + \theta) - \sin(50^\circ - \theta)\}$-এর মান: (a) $2\cos\theta$  (b) $7\sin\theta$  (c) $0$  (d) $1$" "\n"
                r"(iv) $ABC$ একটি ত্রিভুজ। $\sin\left(\frac{B + C}{2}\right) =$ (a) $\sin\frac{A}{2}$  (b) $\cos\frac{A}{2}$  (c) $\sin A$  (d) $\cos A$" "\n"
                r"(v) $A + B = 90^\circ$ এবং $\tan A = \frac{3}{4}$ হলে, $\cot B$-এর মান: (a) $\frac{3}{4}$  (b) $\frac{4}{3}$  (c) $\frac{3}{5}$  (d) $\frac{4}{5}$"
            ),
            bn_given=r"কষে দেখি ২৪-এর ১২(A) অংশের পাঁচটি বহুবিকল্পীয় প্রশ্ন।",
            bn_formula=r"পূরক কোণের সম্পর্ক; $\sin^2\theta + \cos^2\theta = 1$; ত্রিভুজে $\frac{B+C}{2} = 90^\circ - \frac{A}{2}$।",
            bn_steps=[
                r"**(i)** $\sin^2 43^\circ + \cos^2 43^\circ = 1 \implies$ **(b)**।",
                r"**(ii)** $1 + 1 = 2 \implies$ **(c)**।",
                r"**(iii)** $(40^\circ + \theta) + (50^\circ - \theta) = 90^\circ \implies \cos(40^\circ + \theta) = \sin(50^\circ - \theta)$, তাই বিয়োগফল $0 \implies$ **(c)**।",
                r"**(iv)** $\frac{B+C}{2} = 90^\circ - \frac{A}{2} \implies \sin\left(\frac{B+C}{2}\right) = \cos\frac{A}{2} \implies$ **(b)**।",
                r"**(v)** $\cot B = \cot(90^\circ - A) = \tan A = \frac{3}{4} \implies$ **(a)**।",
            ],
            bn_answer=r"(i) **(b)** $1$; (ii) **(c)** $2$; (iii) **(c)** $0$; (iv) **(b)** $\cos\frac{A}{2}$; (v) **(a)** $\frac{3}{4}$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ১ (MCQ)-এর অত্যন্ত সম্ভাব্য ৫টি প্রশ্ন; সবগুলোই পূরক কোণের সরাসরি প্রয়োগ।",
            bn_audit=r"পাঁচটি বিকল্পই (b, c, c, b, a) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে।",
            score=85, marks=1, board_slot="Q1 (1M MCQ)", pyq_years=["2017", "2020", "2023", "2024"],
            python_check="assert isclose(sin(radians(43))*cos(radians(47))+cos(radians(43))*sin(radians(47)), 1.0) and isclose(tan(radians(35))*tan(radians(55))+tan(radians(12))**(-1)/tan(radians(78)), 2.0) and isclose(cos(radians(50))-sin(radians(40)), 0.0, abs_tol=1e-9)",
        ),
        # Q12(B) True/False (i)-(ii)
        make_question_pair(
            qid="ch24-ex24-q12b",
            number="12(B)(i)–(ii)",
            category="True/False",
            en_question=(
                r"**State whether the following statements are True or False:**" "\n"
                r"(i) The values of $\cos 54^\circ$ and $\sin 36^\circ$ are equal." "\n"
                r"(ii) The simplest value of $(\sin 12^\circ - \cos 78^\circ)$ is $1$."
            ),
            en_given=r"Two True/False statements from Kose Dekhi 24 Q12(B).",
            en_formula=r"$\cos(90^\circ - \theta) = \sin\theta$.",
            en_steps=[
                r"**(i) True:** Since $54^\circ + 36^\circ = 90^\circ$, $\cos 54^\circ = \cos(90^\circ - 36^\circ) = \sin 36^\circ$.",
                r"**(ii) False:** Since $\cos 78^\circ = \cos(90^\circ - 12^\circ) = \sin 12^\circ$, we get $\sin 12^\circ - \cos 78^\circ = \sin 12^\circ - \sin 12^\circ = 0 \ne 1$.",
            ],
            en_answer=r"(i) **True**; (ii) **False**.",
            en_consensus=r"Quick 1M Q3 True/False pair; watch difference $= 0$ vs ratio $= 1$ in (ii).",
            en_audit=r"Both answers match official Answer Key (মিলিয়ে দেখি p.377): (i) সত্য, (ii) মিথ্যা.",
            bn_question=(
                r"**নীচের বিবৃতিগুলি সত্য না মিথ্যা লিখি:**" "\n"
                r"(i) $\cos 54^\circ$ এবং $\sin 36^\circ$-এর মান সমান।" "\n"
                r"(ii) $(\sin 12^\circ - \cos 78^\circ)$-এর সরলতম মান $1$।"
            ),
            bn_given=r"কষে দেখি ২৪-এর ১২(B) অংশের দুটি সত্য/মিথ্যা বিবৃতি।",
            bn_formula=r"$\cos(90^\circ - \theta) = \sin\theta$।",
            bn_steps=[
                r"**(i) সত্য:** $\cos 54^\circ = \cos(90^\circ - 36^\circ) = \sin 36^\circ$।",
                r"**(ii) মিথ্যা:** $\sin 12^\circ - \cos 78^\circ = \sin 12^\circ - \sin 12^\circ = 0$, যা $1$ নয়।",
            ],
            bn_answer=r"(i) **সত্য**; (ii) **মিথ্যা**।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ৩-এর সহজ দুটি বিবৃতি।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: (i) সত্য, (ii) মিথ্যা।",
            score=58, marks=1, board_slot="Q3 (1M T/F)", pyq_years=["2018"],
            python_check="assert isclose(cos(radians(54)), sin(radians(36))) and isclose(sin(radians(12))-cos(radians(78)), 0.0, abs_tol=1e-9)",
        ),
        # Q12(C) Fill in Blanks (i)-(iii)
        make_question_pair(
            qid="ch24-ex24-q12c",
            number="12(C)(i)–(iii)",
            category="Fill in Blanks",
            en_question=(
                r"**Fill in the blanks:**" "\n"
                r"(i) The value of $(\tan 15^\circ \times \tan 45^\circ \times \tan 60^\circ \times \tan 75^\circ)$ is $\underline{\quad}$." "\n"
                r"(ii) The value of $(\sin 12^\circ \times \cos 18^\circ \times \sec 78^\circ \times \csc 72^\circ)$ is $\underline{\quad}$." "\n"
                r"(iii) If $A$ and $B$ are complementary angles, then $\sin A = \underline{\quad}$."
            ),
            en_given=r"Three Fill-in-the-Blanks statements from Kose Dekhi 24 Q12(C).",
            en_formula=r"$\tan 75^\circ = \cot 15^\circ$; $\sec 78^\circ = \csc 12^\circ$; $\csc 72^\circ = \sec 18^\circ$; $\sin(90^\circ - B) = \cos B$.",
            en_steps=[
                r"**(i)** $(\tan 15^\circ \tan 75^\circ) \times \tan 45^\circ \times \tan 60^\circ = (\tan 15^\circ \cot 15^\circ) \times 1 \times \sqrt{3} = \sqrt{3}$.",
                r"**(ii)** Replace $\sec 78^\circ = \csc 12^\circ$ and $\csc 72^\circ = \sec 18^\circ$: $(\sin 12^\circ \csc 12^\circ)(\cos 18^\circ \sec 18^\circ) = 1 \times 1 = 1$.",
                r"**(iii)** Since $A + B = 90^\circ$, $\sin A = \sin(90^\circ - B) = \cos B$.",
            ],
            en_answer=r"(i) $\sqrt{3}$; (ii) $1$; (iii) $\cos B$.",
            en_consensus=r"Popular Q2 Fill-in-the-Blanks trio! Notice how complementary pairing reduces (i) and (ii) instantly.",
            en_audit=r"All 3 blanks ($\sqrt{3}, 1, \cos B$) verified in Python and match মিলিয়ে দেখি (p.377) verbatim.",
            bn_question=(
                r"**শূন্যস্থান পূরণ করি:**" "\n"
                r"(i) $(\tan 15^\circ \times \tan 45^\circ \times \tan 60^\circ \times \tan 75^\circ)$-এর মান $\underline{\quad}$।" "\n"
                r"(ii) $(\sin 12^\circ \times \cos 18^\circ \times \sec 78^\circ \times \csc 72^\circ)$-এর মান $\underline{\quad}$।" "\n"
                r"(iii) $A$ এবং $B$ পরস্পর পূরক কোণ হলে, $\sin A = \underline{\quad}$।"
            ),
            bn_given=r"কষে দেখি ২৪-এর ১২(C) অংশের তিনটি শূন্যস্থান পূরণ।",
            bn_formula=r"$\tan 75^\circ = \cot 15^\circ$, $\sec 78^\circ = \csc 12^\circ$, $\csc 72^\circ = \sec 18^\circ$, $\sin(90^\circ - B) = \cos B$।",
            bn_steps=[
                r"**(i)** পূরক জোড়া সাজিয়ে পাই: $(\tan 15^\circ \cot 15^\circ) \times 1 \times \sqrt{3} = \sqrt{3}$।",
                r"**(ii)** পূরক ও অনোন্যক সম্পর্ক থেকে পাই: $(\sin 12^\circ \csc 12^\circ)(\cos 18^\circ \sec 18^\circ) = 1 \times 1 = 1$।",
                r"**(iii)** যেহেতু $A = 90^\circ - B$, তাই $\sin A = \sin(90^\circ - B) = \cos B$।",
            ],
            bn_answer=r"(i) $\sqrt{3}$; (ii) $1$; (iii) $\cos B$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ২-এর জন্য অত্যন্ত সম্ভাব্য তিনটি শূন্যস্থান।",
            bn_audit=r"তিনটি উত্তরই ($\sqrt{3}, 1, \cos B$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে।",
            score=72, marks=1, board_slot="Q2 (1M Fill)", pyq_years=["2019", "2023"],
            python_check="assert isclose(tan(radians(15))*tan(radians(45))*tan(radians(60))*tan(radians(75)), sqrt(3)) and isclose(sin(radians(12))*cos(radians(18))*(1/cos(radians(78)))*(1/sin(radians(72))), 1.0)",
        ),
        # Q13(i)-(iii) S.A.
        make_question_pair(
            qid="ch24-ex24-q13a",
            number="13(i)–(iii)",
            category="Short Answer (VSA)",
            en_question=(
                r"**Short Answer Questions (S.A. — 2 Marks each):**" "\n"
                r"(i) If $\sin 10\theta = \cos 8\theta$ and $10\theta$ is a positive acute angle, determine the value of $\tan 9\theta$." "\n"
                r"(ii) If $\tan 4\theta \times \tan 6\theta = 1$ and $6\theta$ is a positive acute angle, determine the value of $\theta$." "\n"
                r"(iii) Determine the value of $\frac{2\sin^2 63^\circ + 1 + 2\sin^2 27^\circ}{3\cos^2 17^\circ - 2 + 3\cos^2 73^\circ}$."
            ),
            en_given=r"Three official 2-mark S.A. questions from Kose Dekhi 24 Q13(i)–(iii).",
            en_formula=r"$\sin A = \cos B \implies A + B = 90^\circ$; $\tan A \tan B = 1 \implies A + B = 90^\circ$; $\sin^2\theta + \cos^2\theta = 1$.",
            en_steps=[
                r"**(i)** $\sin 10\theta = \cos 8\theta = \sin(90^\circ - 8\theta) \implies 10\theta = 90^\circ - 8\theta \implies 18\theta = 90^\circ \implies 9\theta = 45^\circ$. Hence $\tan 9\theta = \tan 45^\circ = 1$.",
                r"**(ii)** $\tan 4\theta = \frac{1}{\tan 6\theta} = \cot 6\theta = \tan(90^\circ - 6\theta) \implies 4\theta = 90^\circ - 6\theta \implies 10\theta = 90^\circ \implies \theta = 9^\circ$ (check: $6\theta = 54^\circ < 90^\circ$).",
                r"**(iii)** Convert $\sin 27^\circ = \cos 63^\circ$ and $\cos 73^\circ = \sin 17^\circ$:",
                r"$$\frac{2(\sin^2 63^\circ + \cos^2 63^\circ) + 1}{3(\cos^2 17^\circ + \sin^2 17^\circ) - 2} = \frac{2(1) + 1}{3(1) - 2} = \frac{3}{1} = 3$$",
            ],
            en_answer=r"(i) $1$; (ii) $9^\circ$; (iii) $3$.",
            en_consensus=r"Must-Do Madhyamik Q4 (2M) S.A. super-trio! Every single one of (i), (ii), (iii) has appeared multiple times in board exams.",
            en_audit=r"All 3 answers ($1, 9^\circ, 3$) verified in Python and match মিলিয়ে দেখি (p.377) verbatim.",
            bn_question=(
                r"**সংক্ষিপ্ত উত্তরধর্মী প্রশ্ন (S.A.):**" "\n"
                r"(i) $\sin 10\theta = \cos 8\theta$ এবং $10\theta$ ধনাত্মক সূক্ষ্মকোণ হলে, $\tan 9\theta$-এর মান নির্ণয় করি।" "\n"
                r"(ii) $\tan 4\theta \times \tan 6\theta = 1$ এবং $6\theta$ ধনাত্মক সূক্ষ্মকোণ হলে, $\theta$-এর মান নির্ণয় করি।" "\n"
                r"(iii) $\frac{2\sin^2 63^\circ + 1 + 2\sin^2 27^\circ}{3\cos^2 17^\circ - 2 + 3\cos^2 73^\circ}$-এর মান নির্ণয় করি।"
            ),
            bn_given=r"কষে দেখি ২৪-এর ১৩(i), ১৩(ii) ও ১৩(iii) নং সংক্ষিপ্ত প্রশ্ন।",
            bn_formula=r"$\sin A = \cos B \implies A + B = 90^\circ$; $\tan A \tan B = 1 \implies A + B = 90^\circ$; $\sin^2\theta + \cos^2\theta = 1$।",
            bn_steps=[
                r"**(i)** $\sin 10\theta = \sin(90^\circ - 8\theta) \implies 18\theta = 90^\circ \implies 9\theta = 45^\circ \implies \tan 9\theta = \tan 45^\circ = 1$।",
                r"**(ii)** $\tan 4\theta = \cot 6\theta = \tan(90^\circ - 6\theta) \implies 10\theta = 90^\circ \implies \theta = 9^\circ$।",
                r"**(iii)** $\sin 27^\circ = \cos 63^\circ$ ও $\cos 73^\circ = \sin 17^\circ$ বসিয়ে পাই: $\frac{2(\sin^2 63^\circ + \cos^2 63^\circ) + 1}{3(\cos^2 17^\circ + \sin^2 17^\circ) - 2} = \frac{2 + 1}{3 - 2} = 3$।",
            ],
            bn_answer=r"(i) $1$; (ii) $9^\circ$; (iii) $3$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অবশ্যপাঠ্য তিনটি অঙ্ক! প্রায় প্রতি বছরই এর একটি সরাসরি পরীক্ষায় আসে।",
            bn_audit=r"তিনটি উত্তরই ($1, 9^\circ, 3$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে।",
            score=92, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2017", "2019", "2022", "2024"],
            python_check="assert isclose(tan(radians(9*5)), 1.0) and isclose(tan(radians(4*9))*tan(radians(6*9)), 1.0) and isclose((2*sin(radians(63))**2+1+2*sin(radians(27))**2)/(3*cos(radians(17))**2-2+3*cos(radians(73))**2), 3.0)",
        ),
        # Q13(iv)-(v) S.A.
        make_question_pair(
            qid="ch24-ex24-q13b",
            number="13(iv)–(v)",
            category="Short Answer (VSA)",
            en_question=(
                r"**Short Answer Questions (S.A. — 2 Marks each):**" "\n"
                r"(iv) Determine the value of $(\tan 1^\circ \times \tan 2^\circ \times \tan 3^\circ \times \cdots \times \tan 89^\circ)$." "\n"
                r"(v) If $\sec 5A = \csc(A + 36^\circ)$ and $5A$ is a positive acute angle, determine the value of $A$."
            ),
            en_given=r"Two official 2-mark S.A. questions from Kose Dekhi 24 Q13(iv)–(v).",
            en_formula=r"$\tan\theta \cdot \tan(90^\circ - \theta) = 1$, $\tan 45^\circ = 1$; $\sec 5A = \csc(90^\circ - 5A)$.",
            en_steps=[
                r"**(iv)** Pair each angle $k^\circ$ ($1^\circ$ to $44^\circ$) with its complement $(90 - k)^\circ$ ($89^\circ$ down to $46^\circ$), leaving $\tan 45^\circ$ in the middle:",
                r"$$(\tan 1^\circ \tan 89^\circ)(\tan 2^\circ \tan 88^\circ)\cdots(\tan 44^\circ \tan 46^\circ)\cdot\tan 45^\circ = 1^{44} \times 1 = 1$$",
                r"**(v)** Rewrite $\sec 5A = \csc(90^\circ - 5A)$:",
                r"$$\csc(90^\circ - 5A) = \csc(A + 36^\circ) \implies 90^\circ - 5A = A + 36^\circ \implies 6A = 54^\circ \implies A = 9^\circ$$",
                r"Check: $5A = 45^\circ$ is indeed a positive acute angle.",
            ],
            en_answer=r"(iv) $1$; (v) $A = 9^\circ$.",
            en_consensus=r"High-priority Madhyamik Q4 classics: telescoping tangent product $= 1$ and $\sec 5A = \csc(A + 36^\circ) \implies A = 9^\circ$.",
            en_audit=r"Both answers ($1$ and $9^\circ$) verified in Python and match মিলিয়ে দেখি (p.377) verbatim.",
            bn_question=(
                r"**সংক্ষিপ্ত উত্তরধর্মী প্রশ্ন (S.A.):**" "\n"
                r"(iv) $(\tan 1^\circ \times \tan 2^\circ \times \tan 3^\circ \times \cdots \times \tan 89^\circ)$-এর মান নির্ণয় করি।" "\n"
                r"(v) $\sec 5A = \csc(A + 36^\circ)$ এবং $5A$ ধনাত্মক সূক্ষ্মকোণ হলে, $A$-এর মান নির্ণয় করি।"
            ),
            bn_given=r"কষে দেখি ২৪-এর ১৩(iv) ও ১৩(v) নং সংক্ষিপ্ত প্রশ্ন।",
            bn_formula=r"$\tan\theta \cdot \tan(90^\circ - \theta) = 1$, $\tan 45^\circ = 1$; $\sec 5A = \csc(90^\circ - 5A)$।",
            bn_steps=[
                r"**(iv)** পূরক জোড়ায় সাজিয়ে পাই: $(\tan 1^\circ \tan 89^\circ)(\tan 2^\circ \tan 88^\circ)\cdots(\tan 44^\circ \tan 46^\circ)\cdot\tan 45^\circ = 1 \times 1 \times \cdots \times 1 = 1$।",
                r"**(v)** $\sec 5A = \csc(90^\circ - 5A)$ বসিয়ে পাই: $90^\circ - 5A = A + 36^\circ \implies 6A = 54^\circ \implies A = 9^\circ$ (যাচাই: $5A = 45^\circ$ সূক্ষ্মকোণ)।",
            ],
            bn_answer=r"(iv) $1$; (v) $9^\circ$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অতি গুরুত্বপূর্ণ দুটি অঙ্ক।",
            bn_audit=r"উভয় উত্তরই ($1$ ও $9^\circ$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে।",
            score=86, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2020", "2023", "2025"],
            python_check="assert all(isclose(tan(radians(k))*tan(radians(90-k)), 1.0) for k in range(1,45)) and isclose(1/cos(radians(5*9)), 1/sin(radians(9+36)))",
        ),
    ]

    en_questions = [p[0] for p in pairs]
    bn_questions = {p[0]["id"]: p[1] for p in pairs}

    en_ch: dict[str, Any] = {
        "id": 24,
        "slug": "trigonometric-ratios-of-complementary-angle",
        "title": "Trigonometric Ratios of Complementary Angle",
        "bengaliTitle": "পূরক কোণের ত্রিকোণমিতিক অনুপাত",
        "branch": "Trigonometry",
        "madhyamikWeightage": "3–5 Marks (Q1–Q4 & Q12)",
        "overview": r"Explores how the six trigonometric ratios pair up across complementary angles ($\alpha + \beta = 90^\circ$). High-scoring Madhyamik chapter delivering rapid marks in Q1–Q4 objectives and Q12 proofs involving non-standard angles, telescoping tangent products, semicircles, and rectangles.",
        "keyFormulas": [
            {
                "label": "Sine–Cosine Co-Function Rule",
                "latex": r"\sin(90^\circ - \theta) = \cos\theta,\qquad \cos(90^\circ - \theta) = \sin\theta",
                "note": r"Valid for $0^\circ \le \theta \le 90^\circ$.",
            },
            {
                "label": "Tangent–Cotangent Co-Function Rule",
                "latex": r"\tan(90^\circ - \theta) = \cot\theta,\qquad \cot(90^\circ - \theta) = \tan\theta",
                "note": r"Gives the instant shortcut $\tan\alpha \cdot \tan\beta = 1$ whenever $\alpha + \beta = 90^\circ$.",
            },
            {
                "label": "Secant–Cosecant Co-Function Rule",
                "latex": r"\sec(90^\circ - \theta) = \csc\theta,\qquad \csc(90^\circ - \theta) = \sec\theta",
                "note": r"Used to solve angle equations like $\sec 5A = \csc(A + 36^\circ)$.",
            },
            {
                "label": "Complementary Squares Sum",
                "latex": r"\alpha + \beta = 90^\circ \implies \sin^2\alpha + \sin^2\beta = 1,\quad \cos^2\alpha + \cos^2\beta = 1",
                "note": r"Convert one angle using $90^\circ - \theta$ and apply $\sin^2\theta + \cos^2\theta = 1$.",
            },
            {
                "label": "Triangle & Cyclic Quad Half-Angles",
                "latex": r"\triangle ABC:\;\frac{B+C}{2} = 90^\circ - \frac{A}{2};\qquad \text{Cyclic } ABCD:\;\frac{A}{2} + \frac{C}{2} = 90^\circ",
                "note": r"Essential for proving $\sin\left(\frac{B+C}{2}\right)=\cos\frac{A}{2}$ and $\tan\frac{A}{2}\tan\frac{C}{2}=1$.",
            },
        ],
        "exercises": [
            {
                "id": "24",
                "title": "Kose Dekhi 24",
                "bengaliTitle": "কষে দেখি ২৪",
                "topic": "Complementary Co-Function Identities, Proofs, Semicircle/Rectangle Riders, Angle Equations & MCQ/VSA (Q1–Q13)",
                "questions": en_questions,
            }
        ],
    }

    bn_ch: dict[str, Any] = {
        "chapterId": 24,
        "overview": r"পূরক কোণদ্বয়ের ($\alpha + \beta = 90^\circ$) ক্ষেত্রে ছয়টি ত্রিকোণমিতিক অনুপাত কীভাবে পরস্পরের সাথে সম্পর্কিত হয়, তা এই অধ্যায়ে আলোচনা করা হয়েছে। মাধ্যমিক পরীক্ষায় প্রশ্ন ১–৪ নৈর্ব্যক্তিক ও সংক্ষিপ্ত অংশ এবং প্রশ্ন ১২-এ অ-আদর্শ কোণের মান নির্ণয়, ট্যানজেন্টের ধারাবাহিক গুণফল, অর্ধবৃত্ত ও আয়তক্ষেত্র সংক্রান্ত প্রমাণে দ্রুত পূর্ণ নম্বর অর্জনের জন্য এটি অত্যন্ত গুরুত্বপূর্ণ অধ্যায়।",
        "madhyamikWeightage": "৩–৫ নম্বর (প্রশ্ন ১–৪ ও ১২)",
        "keyFormulas": [
            {
                "label": "সাইন–কোসাইন পূরক কোণের সম্পর্ক",
                "note": r"$0^\circ \le \theta \le 90^\circ$-এর জন্য প্রযোজ্য।",
            },
            {
                "label": "ট্যানজেন্ট–কট্যানজেন্ট পূরক কোণের সম্পর্ক",
                "note": r"$\alpha + \beta = 90^\circ$ হলেই সরাসরি $\tan\alpha \cdot \tan\beta = 1$ পাওয়া যায়।",
            },
            {
                "label": "সেক্যান্ট–কোসেক্যান্ট পূরক কোণের সম্পর্ক",
                "note": r"$\sec 5A = \csc(A + 36^\circ)$-জাতীয় কোণের সমীকরণ সমাধানে ব্যবহৃত হয়।",
            },
            {
                "label": "পূরক কোণের বর্গের সমষ্টি",
                "note": r"যেকোনো একটি কোণকে $(90^\circ - \theta)$ আকারে রূপান্তর করে $\sin^2\theta + \cos^2\theta = 1$ প্রয়োগ করতে হয়।",
            },
            {
                "label": "ত্রিভুজ ও বৃত্তস্থ চতুর্ভুজের অর্ধকোণ সম্পর্ক",
                "note": r"$\sin\left(\frac{B+C}{2}\right) = \cos\frac{A}{2}$ এবং $\tan\frac{A}{2}\tan\frac{C}{2} = 1$ প্রমাণের জন্য অপরিহার্য।",
            },
        ],
        "exercises": {
            "24": {
                "title": "কষে দেখি ২৪",
                "topic": "পূরক কোণের ত্রিকোণমিতিক সম্পর্ক, প্রমাণ, অর্ধবৃত্ত ও আয়তক্ষেত্র সংক্রান্ত প্রয়োগ, সমীকরণ ও নৈর্ব্যক্তিক (প্রশ্ন ১–১৩)",
            }
        },
        "questions": bn_questions,
    }

    return en_ch, bn_ch
