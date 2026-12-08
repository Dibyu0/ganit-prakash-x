"""
Chapter 23 Part A — Kose Dekhi 23.1 (ALL Q1–Q9, 10 cards) and Kose Dekhi 23.2 (ALL Q1–Q11, 14 cards).
100% verbatim WBBSE Ganit Prakash (pages 295–296, 302–303) & Answer Key (মিলিয়ে দেখি p.376).
"""

from __future__ import annotations

from typing import Any
from _trig_helpers import make_question_pair


def _rt_diag(title: str, caption: str, top: str, foot: str, p1: str, height: str, base: str, hyp: str, ang: str) -> dict[str, Any]:
    return {
        "type": "heights",
        "title": title,
        "caption": caption,
        "scene": "right-triangle",
        "labels": {
            "topLabel": top,
            "footLabel": foot,
            "p1Label": p1,
            "height": height,
            "base": base,
            "hypotenuse": hyp,
            "angle1": ang,
        },
    }


def _standard_angle_table() -> dict[str, Any]:
    return {
        "headers": ["Ratio", r"$0^\circ$", r"$30^\circ$", r"$45^\circ$", r"$60^\circ$", r"$90^\circ$"],
        "rows": [
            [r"$\sin\theta$", r"$0$", r"$\frac{1}{2}$", r"$\frac{1}{\sqrt{2}}$", r"$\frac{\sqrt{3}}{2}$", r"$1$"],
            [r"$\cos\theta$", r"$1$", r"$\frac{\sqrt{3}}{2}$", r"$\frac{1}{\sqrt{2}}$", r"$\frac{1}{2}$", r"$0$"],
            [r"$\tan\theta$", r"$0$", r"$\frac{1}{\sqrt{3}}$", r"$1$", r"$\sqrt{3}$", "Undefined"],
            [r"$\csc\theta$", "Undefined", r"$2$", r"$\sqrt{2}$", r"$\frac{2}{\sqrt{3}}$", r"$1$"],
            [r"$\sec\theta$", r"$1$", r"$\frac{2}{\sqrt{3}}$", r"$\sqrt{2}$", r"$2$", "Undefined"],
            [r"$\cot\theta$", "Undefined", r"$\sqrt{3}$", r"$1$", r"$\frac{1}{\sqrt{3}}$", r"$0$"],
        ],
        "caption": r"Master WBBSE Standard Angle Table ($0^\circ, 30^\circ, 45^\circ, 60^\circ, 90^\circ$) used across Kose Dekhi 23.2 and Ch 25.",
    }


def build_ex23_1() -> list[tuple[dict[str, Any], dict[str, Any]]]:
    return [
        # 23.1 Q1
        make_question_pair(
            qid="ch23-ex23_1-q1",
            number="1",
            category="Standard",
            en_question=r"I have drawn a right-angled triangle $ABC$ whose hypotenuse $AB = 10\text{ cm}$, base $BC = 8\text{ cm}$, and perpendicular $AC = 6\text{ cm}$. Determine the values of the Sine and Tangent of $\angle ABC$.",
            en_given=r"In right $\triangle ABC$ ($\angle C = 90^\circ$): hypotenuse $AB = 10\text{ cm}$, base $BC = 8\text{ cm}$, perpendicular $AC = 6\text{ cm}$.",
            en_formula=r"$\sin\theta = \frac{\text{Perpendicular}}{\text{Hypotenuse}}$, $\tan\theta = \frac{\text{Perpendicular}}{\text{Base}}$.",
            en_steps=[
                r"Since $AB = 10\text{ cm}$ is the hypotenuse, the right angle is at $\angle C = 90^\circ$ ($AC^2 + BC^2 = 6^2 + 8^2 = 100 = 10^2 = AB^2$).",
                r"With respect to $\angle ABC$: opposite side (perpendicular) $= AC = 6\text{ cm}$, adjacent side (base) $= BC = 8\text{ cm}$, hypotenuse $= AB = 10\text{ cm}$.",
                r"$$\sin\angle ABC = \frac{AC}{AB} = \frac{6}{10} = \frac{3}{5}$$",
                r"$$\tan\angle ABC = \frac{AC}{BC} = \frac{6}{8} = \frac{3}{4}$$",
            ],
            en_answer=r"$\sin\angle ABC = \frac{3}{5}$ and $\tan\angle ABC = \frac{3}{4}$.",
            en_consensus=r"Foundational Kose Dekhi 23.1 Q1! Notice the textbook sets hypotenuse $= AB$ (so $\angle C = 90^\circ$) — always identify the hypotenuse first.",
            en_audit=r"Verified $6^2+8^2=10^2$, $\sin\angle ABC = \frac{3}{5}$, $\tan\angle ABC = \frac{3}{4}$; matches মিলিয়ে দেখি (p.376).",
            bn_question=r"একটি সমকোণী ত্রিভুজ $ABC$ এঁকেছি যার অতিভুজ $AB = 10$ সেমি., ভূমি $BC = 8$ সেমি. এবং লম্ব $AC = 6$ সেমি.। $\angle ABC$-এর Sine এবং tangent-এর মান নির্ণয় করি।",
            bn_given=r"সমকোণী $\triangle ABC$-এ ($\angle C = 90^\circ$) অতিভুজ $AB = 10$ সেমি., ভূমি $BC = 8$ সেমি. ও লম্ব $AC = 6$ সেমি.।",
            bn_formula=r"$\sin\theta =$ লম্ব $/$ অতিভুজ এবং $\tan\theta =$ লম্ব $/$ ভূমি।",
            bn_steps=[
                r"অতিভুজ $AB = 10$ সেমি. হওয়ায় $\angle C = 90^\circ$ ($AC^2 + BC^2 = 6^2 + 8^2 = 100 = AB^2$)।",
                r"$\angle ABC$-এর সাপেক্ষে লম্ব (বিপরীত বাহু) $= AC = 6$ সেমি., ভূমি $= BC = 8$ সেমি. ও অতিভুজ $= AB = 10$ সেমি.।",
                r"$$\sin\angle ABC = \frac{AC}{AB} = \frac{6}{10} = \frac{3}{5}$$",
                r"$$\tan\angle ABC = \frac{AC}{BC} = \frac{6}{8} = \frac{3}{4}$$",
            ],
            bn_answer=r"$\sin\angle ABC = \frac{3}{5}$ এবং $\tan\angle ABC = \frac{3}{4}$।",
            bn_consensus=r"কষে দেখি ২৩.১-এর ১ নম্বর ভিত্তিমূলক অঙ্ক; অতিভুজ $AB$ হওয়ায় সমকোণ $\angle C$ — এই বিষয়টি খেয়াল রাখবে।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $\frac{3}{5}, \frac{3}{4}$-এর সাথে হুবহু মিলেছে।",
            score=52, marks=2, board_slot="Q4 (2M VSA)", pyq_years=[],
            python_check="assert 6**2+8**2==10**2 and Fraction(6,10)==Fraction(3,5) and Fraction(6,8)==Fraction(3,4)",
            diagram=_rt_diag(
                "Right Triangle ACB (Hypotenuse AB = 10 cm)",
                r"In right $\triangle ACB$ ($\angle C = 90^\circ$), opposite to $\angle ABC$ is $AC = 6\text{ cm}$ and adjacent is $BC = 8\text{ cm}$.",
                "A", "C", "B", "6 cm", "8 cm", "10 cm", "∠ABC",
            ),
            bn_diagram_title=r"সমকোণী ত্রিভুজ $ACB$ (অতিভুজ $AB = 10$ সেমি.)",
            bn_diagram_caption=r"$\angle C = 90^\circ$ সমকোণী ত্রিভুজে $\angle ABC$-এর বিপরীত বাহু $AC = 6$ সেমি. এবং সন্নিহিত বাহু $BC = 8$ সেমি.।",
        ),
        # 23.1 Q2
        make_question_pair(
            qid="ch23-ex23_1-q2",
            number="2",
            category="Standard",
            en_question=r"Soma has drawn a right-angled triangle $ABC$ in which $\angle ABC = 90^\circ$, $AB = 24\text{ cm}$, and $BC = 7\text{ cm}$. Calculate and write the values of $\sin A$, $\cos A$, $\tan A$, and $\csc A$.",
            en_given=r"Right $\triangle ABC$ with $\angle ABC = 90^\circ$, $AB = 24\text{ cm}$, $BC = 7\text{ cm}$.",
            en_formula=r"Pythagoras theorem $AC = \sqrt{AB^2 + BC^2}$; ratios with respect to $\angle A$ (opposite $= BC$, adjacent $= AB$).",
            en_steps=[
                r"By Pythagoras theorem in right $\triangle ABC$, find hypotenuse $AC$:",
                r"$$AC = \sqrt{AB^2 + BC^2} = \sqrt{24^2 + 7^2} = \sqrt{576 + 49} = \sqrt{625} = 25\text{ cm}$$",
                r"With respect to $\angle A$: perpendicular (opposite) $= BC = 7\text{ cm}$, base (adjacent) $= AB = 24\text{ cm}$, hypotenuse $= AC = 25\text{ cm}$.",
                r"$$\sin A = \frac{BC}{AC} = \frac{7}{25}, \qquad \cos A = \frac{AB}{AC} = \frac{24}{25}$$",
                r"$$\tan A = \frac{BC}{AB} = \frac{7}{24}, \qquad \csc A = \frac{AC}{BC} = \frac{25}{7}$$",
            ],
            en_answer=r"$\sin A = \frac{7}{25}$, $\cos A = \frac{24}{25}$, $\tan A = \frac{7}{24}$, $\csc A = \frac{25}{7}$.",
            en_consensus=r"Classic reference-angle trap: for $\angle A$, the opposite side is $BC = 7\text{ cm}$, not the vertical side $AB$!",
            en_audit=r"Verified $7^2+24^2=25^2$ and all 4 ratios match মিলিয়ে দেখি (p.376) verbatim.",
            bn_question=r"সোমা একটি সমকোণী ত্রিভুজ $ABC$ এঁকেছে যার $\angle ABC = 90^\circ$, $AB = 24$ সেমি. এবং $BC = 7$ সেমি.। হিসাব করে $\sin A$, $\cos A$, $\tan A$ ও $\csc A$-এর মান লিখি।",
            bn_given=r"সমকোণী $\triangle ABC$-এ $\angle ABC = 90^\circ$, $AB = 24$ সেমি. এবং $BC = 7$ সেমি.।",
            bn_formula=r"পিথাগোরাসের উপপাদ্য $AC = \sqrt{AB^2 + BC^2}$; $\angle A$-এর সাপেক্ষে লম্ব $= BC$ ও ভূমি $= AB$।",
            bn_steps=[
                r"পিথাগোরাসের উপপাদ্য অনুসারে অতিভুজ $AC$ নির্ণয় করি:",
                r"$$AC = \sqrt{AB^2 + BC^2} = \sqrt{24^2 + 7^2} = \sqrt{576 + 49} = \sqrt{625} = 25$$",
                r"অর্থাৎ অতিভুজ $AC = 25$ সেমি.।",
                r"$\angle A$-এর সাপেক্ষে লম্ব $= BC = 7$ সেমি., ভূমি $= AB = 24$ সেমি. ও অতিভুজ $= AC = 25$ সেমি.।",
                r"$$\sin A = \frac{7}{25},\quad \cos A = \frac{24}{25},\quad \tan A = \frac{7}{24},\quad \csc A = \frac{25}{7}$$",
            ],
            bn_answer=r"$\sin A = \frac{7}{25}$, $\cos A = \frac{24}{25}$, $\tan A = \frac{7}{24}$, $\csc A = \frac{25}{7}$।",
            bn_consensus=r"$\angle A$-এর সাপেক্ষে বিপরীত বাহু $BC$-কে লম্ব ধরাই এখানে মূল বিষয়, $AB$-কে নয়।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $\frac{7}{25}, \frac{24}{25}, \frac{7}{24}, \frac{25}{7}$-এর সাথে হুবহু মিলেছে।",
            score=58, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2017"],
            python_check="assert 24**2+7**2==25**2 and Fraction(7,25)**2+Fraction(24,25)**2==1",
            diagram=_rt_diag(
                "Right Triangle ABC (7-24-25 Triple, Reference ∠A)",
                r"Opposite to $\angle A$ is $BC = 7\text{ cm}$ and adjacent is $AB = 24\text{ cm}$.",
                "C", "B", "A", "7 cm", "24 cm", "25 cm", "∠A",
            ),
            bn_diagram_title=r"সমকোণী ত্রিভুজ $ABC$ ($7$-$24$-$25$ ত্রয়ী, কোণ $\angle A$-এর সাপেক্ষে)",
            bn_diagram_caption=r"$\angle A$-এর বিপরীত বাহু $BC = 7$ সেমি. এবং সন্নিহিত বাহু $AB = 24$ সেমি.।",
        ),
        # 23.1 Q3
        make_question_pair(
            qid="ch23-ex23_1-q3",
            number="3",
            category="Standard",
            en_question=r"If in a right-angled triangle $ABC$, $\angle C = 90^\circ$, $BC = 21\text{ units}$, and $AB = 29\text{ units}$, determine the values of $\sin A$, $\cos A$, $\sin B$, and $\cos B$.",
            en_given=r"Right $\triangle ABC$ with $\angle C = 90^\circ$, hypotenuse $AB = 29\text{ units}$, $BC = 21\text{ units}$.",
            en_formula=r"$AC = \sqrt{AB^2 - BC^2}$; sine and cosine definitions for both acute angles $A$ and $B$.",
            en_steps=[
                r"Since $\angle C = 90^\circ$, $AB = 29$ is the hypotenuse. By Pythagoras theorem:",
                r"$$AC = \sqrt{AB^2 - BC^2} = \sqrt{29^2 - 21^2} = \sqrt{(29+21)(29-21)} = \sqrt{50 \times 8} = \sqrt{400} = 20\text{ units}$$",
                r"For angle $A$ (opposite $= BC = 21$, adjacent $= AC = 20$): $\sin A = \frac{21}{29}$ and $\cos A = \frac{20}{29}$.",
                r"For angle $B$ (opposite $= AC = 20$, adjacent $= BC = 21$): $\sin B = \frac{20}{29}$ and $\cos B = \frac{21}{29}$.",
            ],
            en_answer=r"$\sin A = \frac{21}{29}$, $\cos A = \frac{20}{29}$, $\sin B = \frac{20}{29}$, $\cos B = \frac{21}{29}$.",
            en_consensus=r"Tests switching reference angles $A$ and $B$ in one triangle and previews complementary ratios ($\sin A = \cos B$).",
            en_audit=r"Verified $20^2+21^2=29^2$ and matches মিলিয়ে দেখি (p.376) verbatim.",
            bn_question=r"যদি $ABC$ একটি সমকোণী ত্রিভুজের $\angle C = 90^\circ$, $BC = 21$ একক এবং $AB = 29$ একক হয়, তাহলে $\sin A$, $\cos A$, $\sin B$ ও $\cos B$-এর মান নির্ণয় করি।",
            bn_given=r"সমকোণী $\triangle ABC$-এ $\angle C = 90^\circ$, অতিভুজ $AB = 29$ একক এবং $BC = 21$ একক।",
            bn_formula=r"$AC = \sqrt{AB^2 - BC^2}$; উভয় সূক্ষ্মকোণ $A$ ও $B$-এর সাপেক্ষে অনুপাত।",
            bn_steps=[
                r"$\angle C = 90^\circ$ হওয়ায় অতিভুজ $AB = 29$ একক। পিথাগোরাসের উপপাদ্য অনুসারে:",
                r"$$AC = \sqrt{29^2 - 21^2} = \sqrt{(29+21)(29-21)} = \sqrt{50 \times 8} = \sqrt{400} = 20$$",
                r"অর্থাৎ $AC = 20$ একক।",
                r"$A$ কোণের সাপেক্ষে (লম্ব $= BC = 21$, ভূমি $= AC = 20$): $\sin A = \frac{21}{29}$ এবং $\cos A = \frac{20}{29}$।",
                r"$B$ কোণের সাপেক্ষে (লম্ব $= AC = 20$, ভূমি $= BC = 21$): $\sin B = \frac{20}{29}$ এবং $\cos B = \frac{21}{29}$।",
            ],
            bn_answer=r"$\sin A = \frac{21}{29}$, $\cos A = \frac{20}{29}$, $\sin B = \frac{20}{29}$, $\cos B = \frac{21}{29}$।",
            bn_consensus=r"একই ত্রিভুজে দুটি সূক্ষ্মকোণের সাপেক্ষে লম্ব ও ভূমির বিনিময় যাচাই করে।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $\frac{21}{29}, \frac{20}{29}, \frac{20}{29}, \frac{21}{29}$-এর সাথে হুবহু মিলেছে।",
            score=62, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018"],
            python_check="assert 20**2+21**2==29**2 and Fraction(21,29)**2+Fraction(20,29)**2==1",
            diagram=_rt_diag(
                "Right Triangle ACB (20-21-29 Triple)",
                r"Notice $\sin A = \cos B = \frac{21}{29}$ and $\cos A = \sin B = \frac{20}{29}$ since $A + B = 90^\circ$.",
                "B", "C", "A", "21", "20", "29", "∠A",
            ),
            bn_diagram_title=r"সমকোণী ত্রিভুজ $ACB$ ($20$-$21$-$29$ ত্রয়ী)",
            bn_diagram_caption=r"$A + B = 90^\circ$ হওয়ায় $\sin A = \cos B = \frac{21}{29}$ এবং $\cos A = \sin B = \frac{20}{29}$।",
        ),
        # 23.1 Q4
        make_question_pair(
            qid="ch23-ex23_1-q4",
            number="4",
            category="Standard",
            en_question=r"If $\cos\theta = \frac{7}{25}$, determine the values of all trigonometric ratios of angle $\theta$.",
            en_given=r"$\cos\theta = \frac{7}{25}$ ($\theta$ is an acute angle).",
            en_formula=r"$\cos\theta = \frac{B}{H}$; introduce constant $k > 0$ and compute $P = \sqrt{H^2 - B^2}$.",
            en_steps=[
                r"Let base $B = 7k$ and hypotenuse $H = 25k$ where $k > 0$ is a positive proportionality constant.",
                r"By Pythagoras theorem, perpendicular $P$ is:",
                r"$$P = \sqrt{H^2 - B^2} = \sqrt{(25k)^2 - (7k)^2} = \sqrt{576k^2} = 24k$$",
                r"Therefore, all remaining trigonometric ratios of $\theta$ are:",
                r"$$\sin\theta = \frac{24}{25},\quad \tan\theta = \frac{24}{7},\quad \csc\theta = \frac{25}{24},\quad \sec\theta = \frac{25}{7},\quad \cot\theta = \frac{7}{24}$$",
            ],
            en_answer=r"$\sin\theta = \frac{24}{25}$, $\tan\theta = \frac{24}{7}$, $\csc\theta = \frac{25}{24}$, $\sec\theta = \frac{25}{7}$, $\cot\theta = \frac{7}{24}$ (with given $\cos\theta = \frac{7}{25}$).",
            en_consensus=r"High-priority WBBSE 23.1 staple: always write $B = 7k, H = 25k$ ($k > 0$) instead of setting $B = 7, H = 25$ directly.",
            en_audit=r"All 5 derived ratios match official Answer Key (মিলিয়ে দেখি p.376) verbatim.",
            bn_question=r"যদি $\cos\theta = \frac{7}{25}$ হয়, তাহলে $\theta$ কোণের সকল ত্রিকোণমিতিক অনুপাতের মান নির্ণয় করি।",
            bn_given=r"$\cos\theta = \frac{7}{25}$ ($\theta$ ধনাত্মক সূক্ষ্মকোণ)।",
            bn_formula=r"$\cos\theta = \frac{B}{H}$; অশূন্য ধ্রুবক $k > 0$ ধরে $P = \sqrt{H^2 - B^2}$।",
            bn_steps=[
                r"ধরি, সমকোণী ত্রিভুজের ভূমি $B = 7k$ এবং অতিভুজ $H = 25k$ ($k > 0$)।",
                r"পিথাগোরাসের উপপাদ্য অনুসারে লম্ব $P = \sqrt{(25k)^2 - (7k)^2} = \sqrt{576k^2} = 24k$।",
                r"অতএব অবশিষ্ট পাঁচটি ত্রিকোণমিতিক অনুপাত:",
                r"$$\sin\theta = \frac{24}{25},\quad \tan\theta = \frac{24}{7},\quad \csc\theta = \frac{25}{24},\quad \sec\theta = \frac{25}{7},\quad \cot\theta = \frac{7}{24}$$",
            ],
            bn_answer=r"$\sin\theta = \frac{24}{25}$, $\tan\theta = \frac{24}{7}$, $\csc\theta = \frac{25}{24}$, $\sec\theta = \frac{25}{7}$, $\cot\theta = \frac{7}{24}$।",
            bn_consensus=r"মাধ্যমিকে পূর্ণ নম্বর পেতে সরাসরি $7, 25$ না ধরে অবশ্যই আনুপাতিক ধ্রুবক $k > 0$ ধরে লিখবে।",
            bn_audit=r"পাঁচটি অনুপাতই মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=82, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2019", "2022"],
            python_check="assert 7**2+24**2==25**2 and Fraction(24,25)/Fraction(7,25)==Fraction(24,7)",
            diagram=_rt_diag(
                "Right Triangle for cos θ = 7/25 (7k-24k-25k)",
                r"Setting $B = 7k, H = 25k$ gives $P = 24k$.",
                "A", "B", "C", "24k", "7k", "25k", "θ",
            ),
            bn_diagram_title=r"$\cos\theta = \frac{7}{25}$-এর সমকোণী ত্রিভুজ ($7k$-$24k$-$25k$)",
            bn_diagram_caption=r"ভূমি $7k$ ও অতিভুজ $25k$ ধরলে লম্ব $24k$ পাওয়া যায়।",
        ),
        # 23.1 Q5
        make_question_pair(
            qid="ch23-ex23_1-q5",
            number="5",
            category="Proof",
            en_question=r"If $\cot\theta = 2$, determine the values of $\tan\theta$ and $\sec\theta$, and show that $1 + \tan^2\theta = \sec^2\theta$.",
            en_given=r"$\cot\theta = 2 = \frac{2}{1}$.",
            en_formula=r"$\cot\theta = \frac{B}{P}$, $\tan\theta = \frac{P}{B}$, $\sec\theta = \frac{H}{B}$.",
            en_steps=[
                r"Let base $B = 2k$ and perpendicular $P = k$ ($k > 0$).",
                r"By Pythagoras theorem, hypotenuse $H = \sqrt{(2k)^2 + k^2} = \sqrt{5}k$.",
                r"Hence $\tan\theta = \frac{k}{2k} = \frac{1}{2}$ and $\sec\theta = \frac{\sqrt{5}k}{2k} = \frac{\sqrt{5}}{2}$.",
                r"Verify $1 + \tan^2\theta = \sec^2\theta$:",
                r"$$\text{LHS} = 1 + \left(\frac{1}{2}\right)^2 = 1 + \frac{1}{4} = \frac{5}{4}, \qquad \text{RHS} = \left(\frac{\sqrt{5}}{2}\right)^2 = \frac{5}{4}$$",
                r"Therefore, $\text{LHS} = \text{RHS}$ (Proved).",
            ],
            en_answer=r"$\tan\theta = \frac{1}{2}$, $\sec\theta = \frac{\sqrt{5}}{2}$, and $1 + \tan^2\theta = \sec^2\theta = \frac{5}{4}$ (Proved).",
            en_consensus=r"Direct Kose Dekhi 23.1 Q5 bridging triangle ratios to the identity $1 + \tan^2\theta = \sec^2\theta$.",
            en_audit=r"Verified $\tan\theta = \frac{1}{2}$, $\sec\theta = \frac{\sqrt{5}}{2}$; matches মিলিয়ে দেখি (p.376).",
            bn_question=r"যদি $\cot\theta = 2$ হয়, তাহলে $\tan\theta$ ও $\sec\theta$-এর মান নির্ণয় করি এবং দেখাই যে, $1 + \tan^2\theta = \sec^2\theta$।",
            bn_given=r"$\cot\theta = 2 = \frac{2}{1}$।",
            bn_formula=r"$\cot\theta = \frac{B}{P}$, $\tan\theta = \frac{P}{B}$, $\sec\theta = \frac{H}{B}$।",
            bn_steps=[
                r"ধরি, ভূমি $B = 2k$ এবং লম্ব $P = k$ ($k > 0$)।",
                r"পিথাগোরাসের উপপাদ্য অনুসারে অতিভুজ $H = \sqrt{(2k)^2 + k^2} = \sqrt{5}k$।",
                r"অতএব $\tan\theta = \frac{1}{2}$ এবং $\sec\theta = \frac{\sqrt{5}}{2}$।",
                r"বামপক্ষ $= 1 + \tan^2\theta = 1 + \left(\frac{1}{2}\right)^2 = \frac{5}{4}$ এবং ডানপক্ষ $= \sec^2\theta = \left(\frac{\sqrt{5}}{2}\right)^2 = \frac{5}{4}$।",
                r"সুতরাং বামপক্ষ $=$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"$\tan\theta = \frac{1}{2}$, $\sec\theta = \frac{\sqrt{5}}{2}$ এবং $1 + \tan^2\theta = \sec^2\theta$ (প্রমাণিত)।",
            bn_consensus=r"কষে দেখি ২৩.১-এর ৫ নম্বর প্রশ্ন, যা বাহু-অনুপাত থেকে $1 + \tan^2\theta = \sec^2\theta$ যাচাই করায়।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $\tan\theta = \frac{1}{2}, \sec\theta = \frac{\sqrt{5}}{2}$-এর সাথে হুবহু মিলেছে।",
            score=66, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2020"],
            python_check="assert isclose(1+(0.5)**2, (sqrt(5)/2)**2)",
            diagram=_rt_diag(
                "Right Triangle for cot θ = 2 (k-2k-√5k)",
                r"$B = 2k, P = k \implies H = \sqrt{5}k$.",
                "A", "B", "C", "k", "2k", "√5 k", "θ",
            ),
            bn_diagram_title=r"$\cot\theta = 2$-এর সমকোণী ত্রিভুজ ($k$-$2k$-$\sqrt{5}k$)",
            bn_diagram_caption=r"ভূমি $2k$ ও লম্ব $k$ হলে অতিভুজ $\sqrt{5}k$।",
        ),
        # 23.1 Q6
        make_question_pair(
            qid="ch23-ex23_1-q6",
            number="6",
            category="Proof",
            en_question=r"If $\cos\theta = 0.6$, show that $(5\sin\theta - 3\tan\theta) = 0$.",
            en_given=r"$\cos\theta = 0.6 = \frac{3}{5}$.",
            en_formula=r"$\cos\theta = \frac{B}{H}$, $P = \sqrt{H^2 - B^2}$, $\sin\theta = \frac{P}{H}$, $\tan\theta = \frac{P}{B}$.",
            en_steps=[
                r"Rewrite $0.6$ as a reduced fraction: $\cos\theta = \frac{6}{10} = \frac{3}{5}$.",
                r"Let $B = 3k$ and $H = 5k$ ($k > 0$). Then $P = \sqrt{(5k)^2 - (3k)^2} = 4k$.",
                r"Hence $\sin\theta = \frac{4}{5}$ and $\tan\theta = \frac{4}{3}$.",
                r"Substitute into the LHS: $5\sin\theta - 3\tan\theta = 5\left(\frac{4}{5}\right) - 3\left(\frac{4}{3}\right) = 4 - 4 = 0 = \text{RHS}$ (Proved).",
            ],
            en_answer=r"Proved: $5\sin\theta - 3\tan\theta = 0$.",
            en_consensus=r"Popular 2M VSA from Kose Dekhi 23.1 Q6. Converting $0.6 \to \frac{3}{5}$ reveals the $3\text{-}4\text{-}5$ triple instantly.",
            en_audit=r"Exact Python Fraction check confirms $5(\frac{4}{5}) - 3(\frac{4}{3}) = 0$.",
            bn_question=r"$\cos\theta = 0.6$ হলে, দেখাই যে, $(5\sin\theta - 3\tan\theta) = 0$।",
            bn_given=r"$\cos\theta = 0.6 = \frac{3}{5}$।",
            bn_formula=r"$\cos\theta = \frac{B}{H}$, $P = \sqrt{H^2 - B^2}$।",
            bn_steps=[
                r"$\cos\theta = 0.6 = \frac{6}{10} = \frac{3}{5}$।",
                r"ধরি, ভূমি $B = 3k$ এবং অতিভুজ $H = 5k$ ($k > 0$)। তাহলে লম্ব $P = \sqrt{25k^2 - 9k^2} = 4k$।",
                r"অতএব $\sin\theta = \frac{4}{5}$ এবং $\tan\theta = \frac{4}{3}$।",
                r"বামপক্ষ $= 5\sin\theta - 3\tan\theta = 5\left(\frac{4}{5}\right) - 3\left(\frac{4}{3}\right) = 4 - 4 = 0 =$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"প্রমাণিত: $5\sin\theta - 3\tan\theta = 0$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর পরিচিত অঙ্ক; $0.6 = \frac{3}{5}$ থেকেই $3$-$4$-$5$ ত্রয়ী পাওয়া যায়।",
            bn_audit=r"নির্ভুল যাচাই: $5(\frac{4}{5}) - 3(\frac{4}{3}) = 0$।",
            score=76, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2023"],
            python_check="assert 5*Fraction(4,5)-3*Fraction(4,3)==0",
            diagram=_rt_diag(
                "Right Triangle for cos θ = 0.6 (3k-4k-5k)",
                r"$0.6 = \frac{3}{5} \implies B = 3k, P = 4k, H = 5k$.",
                "A", "B", "C", "4k", "3k", "5k", "θ",
            ),
            bn_diagram_title=r"$\cos\theta = 0.6$-এর সমকোণী ত্রিভুজ ($3k$-$4k$-$5k$)",
            bn_diagram_caption=r"$\cos\theta = \frac{3}{5}$ থেকে লম্ব $4k$, ভূমি $3k$ ও অতিভুজ $5k$।",
        ),
        # 23.1 Q7
        make_question_pair(
            qid="ch23-ex23_1-q7",
            number="7",
            category="Proof",
            en_question=r"If $\cot A = \frac{4}{7.5}$, determine the values of $\cos A$ and $\csc A$, and show that $1 + \cot^2 A = \csc^2 A$.",
            en_given=r"$\cot A = \frac{4}{7.5}$.",
            en_formula=r"Simplify $\cot A = \frac{8}{15}$; $H = \sqrt{B^2 + P^2}$.",
            en_steps=[
                r"Multiply numerator and denominator by $2$ to remove the decimal: $\cot A = \frac{4}{7.5} = \frac{8}{15}$.",
                r"Let $B = 8k$ and $P = 15k$ ($k > 0$). By Pythagoras theorem, $H = \sqrt{64k^2 + 225k^2} = \sqrt{289k^2} = 17k$.",
                r"Therefore, $\cos A = \frac{8}{17}$ and $\csc A = \frac{17}{15}$.",
                r"Verify $1 + \cot^2 A = \csc^2 A$: $\text{LHS} = 1 + \left(\frac{8}{15}\right)^2 = \frac{289}{225} = \left(\frac{17}{15}\right)^2 = \text{RHS}$ (Proved).",
            ],
            en_answer=r"$\cos A = \frac{8}{17}$, $\csc A = \frac{17}{15}$, and $1 + \cot^2 A = \csc^2 A = \frac{289}{225}$ (Proved).",
            en_consensus=r"Authentic Kose Dekhi 23.1 Q7 testing simplification of decimal ratios into the $8\text{-}15\text{-}17$ triple.",
            en_audit=r"Verified $\cos A = \frac{8}{17}$, $\csc A = \frac{17}{15}$; matches মিলিয়ে দেখি (p.376).",
            bn_question=r"যদি $\cot A = \frac{4}{7.5}$ হয়, তাহলে $\cos A$ এবং $\csc A$-এর মান নির্ণয় করি এবং দেখাই যে, $1 + \cot^2 A = \csc^2 A$।",
            bn_given=r"$\cot A = \frac{4}{7.5}$।",
            bn_formula=r"$\cot A = \frac{8}{15}$; $H = \sqrt{B^2 + P^2}$।",
            bn_steps=[
                r"লব ও হরকে $2$ দিয়ে গুণ করে পাই: $\cot A = \frac{4}{7.5} = \frac{8}{15}$।",
                r"ধরি, ভূমি $B = 8k$ এবং লম্ব $P = 15k$ ($k > 0$)। অতিভুজ $H = \sqrt{64k^2 + 225k^2} = 17k$।",
                r"অতএব $\cos A = \frac{8}{17}$ এবং $\csc A = \frac{17}{15}$।",
                r"বামপক্ষ $= 1 + \left(\frac{8}{15}\right)^2 = \frac{289}{225}$ এবং ডানপক্ষ $= \left(\frac{17}{15}\right)^2 = \frac{289}{225}$। সুতরাং বামপক্ষ $=$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"$\cos A = \frac{8}{17}$, $\csc A = \frac{17}{15}$ এবং $1 + \cot^2 A = \csc^2 A$ (প্রমাণিত)।",
            bn_consensus=r"দশমিকযুক্ত অনুপাত $\frac{4}{7.5}$-কে $\frac{8}{15}$ করে $8$-$15$-$17$ ত্রয়ী তৈরি করাই এই অঙ্কের চাবিকাঠি।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $\cos A = \frac{8}{17}, \csc A = \frac{17}{15}$-এর সাথে হুবহু মিলেছে।",
            score=71, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2019"],
            python_check="assert 8**2+15**2==17**2 and 1+Fraction(8,15)**2==Fraction(17,15)**2",
            diagram=_rt_diag(
                "Right Triangle for cot A = 8/15 (8k-15k-17k)",
                r"Clearing decimal in $\frac{4}{7.5}$ yields the exact $8k\text{-}15k\text{-}17k$ right triangle.",
                "B", "C", "A", "15k", "8k", "17k", "∠A",
            ),
            bn_diagram_title=r"$\cot A = \frac{8}{15}$-এর সমকোণী ত্রিভুজ ($8k$-$15k$-$17k$)",
            bn_diagram_caption=r"ভূমি $8k$ ও লম্ব $15k$ হলে অতিভুজ $17k$।",
        ),
        # 23.1 Q8
        make_question_pair(
            qid="ch23-ex23_1-q8",
            number="8",
            category="Standard",
            en_question=r"If $\sin C = \frac{2}{3}$, calculate and write the value of $\cos C \times \csc C$.",
            en_given=r"$\sin C = \frac{2}{3}$ ($C$ acute).",
            en_formula=r"$B = \sqrt{H^2 - P^2}$; $\cos C = \frac{B}{H}$, $\csc C = \frac{H}{P}$.",
            en_steps=[
                r"Let perpendicular $P = 2k$ and hypotenuse $H = 3k$ ($k > 0$).",
                r"By Pythagoras theorem, base $B = \sqrt{(3k)^2 - (2k)^2} = \sqrt{5}k$.",
                r"Compute $\cos C = \frac{\sqrt{5}}{3}$ and $\csc C = \frac{3}{2}$.",
                r"$$\cos C \times \csc C = \frac{\sqrt{5}}{3} \times \frac{3}{2} = \frac{\sqrt{5}}{2}$$",
            ],
            en_answer=r"$\frac{\sqrt{5}}{2}$.",
            en_consensus=r"Clean 2M VSA from Kose Dekhi 23.1 Q8 (also verifiable via $\cos C \cdot \csc C = \cot C = \frac{B}{P} = \frac{\sqrt{5}}{2}$).",
            en_audit=r"Verified $\frac{\sqrt{5}}{3} \times \frac{3}{2} = \frac{\sqrt{5}}{2}$; matches মিলিয়ে দেখি (p.376).",
            bn_question=r"যদি $\sin C = \frac{2}{3}$ হয়, তবে $\cos C \times \csc C$-এর মান হিসাব করে লিখি।",
            bn_given=r"$\sin C = \frac{2}{3}$ ($C$ সূক্ষ্মকোণ)।",
            bn_formula=r"$B = \sqrt{H^2 - P^2}$; $\cos C = \frac{B}{H}$, $\csc C = \frac{H}{P}$।",
            bn_steps=[
                r"ধরি, লম্ব $P = 2k$ এবং অতিভুজ $H = 3k$ ($k > 0$)।",
                r"পিথাগোরাসের উপপাদ্য অনুসারে ভূমি $B = \sqrt{9k^2 - 4k^2} = \sqrt{5}k$।",
                r"অতএব $\cos C = \frac{\sqrt{5}}{3}$ এবং $\csc C = \frac{3}{2}$।",
                r"$$\cos C \times \csc C = \frac{\sqrt{5}}{3} \times \frac{3}{2} = \frac{\sqrt{5}}{2}$$",
            ],
            bn_answer=r"$\frac{\sqrt{5}}{2}$।",
            bn_consensus=r"কষে দেখি ২৩.১-এর ৮ নম্বর অঙ্ক; $\cos C \times \csc C = \cot C$-এর মাধ্যমেও সহজেই উত্তর যাচাই করা যায়।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $\frac{\sqrt{5}}{2}$-এর সাথে হুবহু মিলেছে।",
            score=68, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2021", "2024"],
            python_check="assert isclose((sqrt(5)/3)*(3/2), sqrt(5)/2)",
            diagram=_rt_diag(
                "Right Triangle for sin C = 2/3 (2k-√5k-3k)",
                r"$P = 2k, H = 3k \implies B = \sqrt{5}k$.",
                "A", "B", "C", "2k", "√5 k", "3k", "∠C",
            ),
            bn_diagram_title=r"$\sin C = \frac{2}{3}$-এর সমকোণী ত্রিভুজ ($2k$-$\sqrt{5}k$-$3k$)",
            bn_diagram_caption=r"লম্ব $2k$ ও অতিভুজ $3k$ হলে ভূমি $\sqrt{5}k$।",
        ),
        # 23.1 Q9(i)-(iii)
        make_question_pair(
            qid="ch23-ex23_1-q9a",
            number="9(i)–(iii)",
            category="True/False",
            en_question=(
                r"**State with reasons whether the following statements are True or False:**" "\n"
                r"(i) The value of $\tan A$ is always greater than $1$." "\n"
                r"(ii) The value of $\cot A$ is always less than $1$." "\n"
                r"(iii) For some angle $\theta$, $\sin\theta = \frac{4}{3}$ is possible."
            ),
            en_given=r"Three range-bound statements on $\tan A$, $\cot A$, and $\sin\theta$ for acute angles.",
            en_formula=r"For acute angles: $\tan A, \cot A \in (0, \infty)$; $0 \le \sin\theta \le 1$ since perpendicular $\le$ hypotenuse.",
            en_steps=[
                r"**(i) False:** $\tan A = \frac{P}{B}$. Whenever $P < B$, $\tan A < 1$ (e.g., $\tan 30^\circ = \frac{1}{\sqrt{3}} < 1$). So $\tan A$ is NOT always greater than $1$.",
                r"**(ii) False:** $\cot A = \frac{B}{P}$. Whenever $B > P$, $\cot A > 1$ (e.g., $\cot 30^\circ = \sqrt{3} > 1$). So $\cot A$ is NOT always less than $1$.",
                r"**(iii) False:** In a right-angled triangle, the hypotenuse $H$ is the longest side, so $\sin\theta = \frac{P}{H} \le 1$. Since $\frac{4}{3} > 1$, $\sin\theta = \frac{4}{3}$ is impossible.",
            ],
            en_answer=r"(i) **False**; (ii) **False**; (iii) **False**.",
            en_consensus=r"Classic WBBSE Q3 True/False concept checks on the bounds of trigonometric ratios: memorize $0 \le \sin\theta, \cos\theta \le 1$ and $\tan\theta, \cot\theta \ge 0$ (unbounded above).",
            en_audit=r"All 3 statements match official Answer Key (মিলিয়ে দেখি p.376): মিথ্যা, মিথ্যা, মিথ্যা.",
            bn_question=(
                r"**নীচের বিবৃতিগুলি সত্য না মিথ্যা তা যুক্তি সহকারে লিখি:**" "\n"
                r"(i) $\tan A$-এর মান সর্বদা $1$ অপেক্ষা বড়ো।" "\n"
                r"(ii) $\cot A$-এর মান সর্বদা $1$ অপেক্ষা ছোটো।" "\n"
                r"(iii) একটি কোণ $\theta$-এর জন্য $\sin\theta = \frac{4}{3}$ হতে পারে।"
            ),
            bn_given=r"$\tan A$, $\cot A$ ও $\sin\theta$-এর মানের সীমা সংক্রান্ত তিনটি বিবৃতি।",
            bn_formula=r"সূক্ষ্মকোণের জন্য $\tan A, \cot A$-এর মান যেকোনো ধনাত্মক সংখ্যা হতে পারে; কিন্তু লম্ব $\le$ অতিভুজ হওয়ায় $\sin\theta \le 1$।",
            bn_steps=[
                r"**(i) মিথ্যা:** $\tan A = \frac{P}{B}$। লম্ব $P <$ ভূমি $B$ হলে $\tan A < 1$ হয় (যেমন $\tan 30^\circ = \frac{1}{\sqrt{3}} < 1$)। তাই $\tan A$ সর্বদা $1$-এর বেশি নয়।",
                r"**(ii) মিথ্যা:** $\cot A = \frac{B}{P}$। ভূমি $B >$ লম্ব $P$ হলে $\cot A > 1$ হয় (যেমন $\cot 30^\circ = \sqrt{3} > 1$)। তাই $\cot A$ সর্বদা $1$-এর কম নয়।",
                r"**(iii) মিথ্যা:** সমকোণী ত্রিভুজের অতিভুজ বৃহত্তম বাহু হওয়ায় $\sin\theta = \frac{P}{H} \le 1$। যেহেতু $\frac{4}{3} > 1$, তাই $\sin\theta = \frac{4}{3}$ অসম্ভব।",
            ],
            bn_answer=r"(i) **মিথ্যা**; (ii) **মিথ্যা**; (iii) **মিথ্যা**।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ৩-এর অত্যন্ত গুরুত্বপূর্ণ ধারণাগত প্রশ্ন; $\sin\theta$ ও $\cos\theta$ কখনো $1$-এর বেশি হয় না।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে: (i) মিথ্যা, (ii) মিথ্যা, (iii) মিথ্যা।",
            score=68, marks=1, board_slot="Q3 (1M T/F)", pyq_years=["2017", "2022"],
            python_check="assert tan(radians(30)) < 1 and (1/tan(radians(30))) > 1 and Fraction(4,3) > 1",
        ),
        # 23.1 Q9(iv)-(vi)
        make_question_pair(
            qid="ch23-ex23_1-q9b",
            number="9(iv)–(vi)",
            category="True/False",
            en_question=(
                r"**State with reasons whether the following statements are True or False:**" "\n"
                r"(iv) For some angle $\alpha$, $\sec\alpha = \frac{12}{5}$ is possible." "\n"
                r"(v) For some angle $\beta$ (Beta), $\csc\beta = \frac{5}{13}$ is possible." "\n"
                r"(vi) For some angle $\theta$, $\cos\theta = \frac{3}{5}$ is possible."
            ),
            en_given=r"Three range-bound statements on $\sec\alpha$, $\csc\beta$, and $\cos\theta$ for acute angles.",
            en_formula=r"Since hypotenuse $H$ is the longest side: $\sec\alpha = \frac{H}{B} \ge 1$, $\csc\beta = \frac{H}{P} \ge 1$, and $0 \le \cos\theta = \frac{B}{H} \le 1$.",
            en_steps=[
                r"**(iv) True:** Since $\sec\alpha = \frac{H}{B} \ge 1$ and $\frac{12}{5} > 1$ (valid with $H = 12k, B = 5k, P = \sqrt{119}k$), $\sec\alpha = \frac{12}{5}$ is possible.",
                r"**(v) False:** Since hypotenuse $H > P$, we must have $\csc\beta = \frac{H}{P} \ge 1$. Because $\frac{5}{13} < 1$, $\csc\beta = \frac{5}{13}$ is impossible.",
                r"**(vi) True:** Since $0 \le \cos\theta = \frac{B}{H} \le 1$ and $0 < \frac{3}{5} < 1$ (the $3\text{-}4\text{-}5$ right triangle), $\cos\theta = \frac{3}{5}$ is possible.",
            ],
            en_answer=r"(iv) **True**; (v) **False**; (vi) **True**.",
            en_consensus=r"Complements Q9(i)–(iii): remember $\sec\theta \ge 1$ and $\csc\theta \ge 1$ always (never strictly less than $1$ for acute angles).",
            en_audit=r"All 3 statements match official Answer Key (মিলিয়ে দেখি p.376): সত্য, মিথ্যা, সত্য.",
            bn_question=(
                r"**নীচের বিবৃতিগুলি সত্য না মিথ্যা তা যুক্তি সহকারে লিখি:**" "\n"
                r"(iv) একটি কোণ $\alpha$-এর জন্য $\sec\alpha = \frac{12}{5}$ হতে পারে।" "\n"
                r"(v) একটি কোণ $\beta$ (Beta)-এর জন্য $\csc\beta = \frac{5}{13}$ হতে পারে।" "\n"
                r"(vi) একটি কোণ $\theta$-এর জন্য $\cos\theta = \frac{3}{5}$ হতে পারে।"
            ),
            bn_given=r"$\sec\alpha$, $\csc\beta$ ও $\cos\theta$-এর মানের সীমা সংক্রান্ত তিনটি বিবৃতি।",
            bn_formula=r"অতিভুজ বৃহত্তম বাহু হওয়ায় $\sec\alpha \ge 1$, $\csc\beta \ge 1$ এবং $0 \le \cos\theta \le 1$।",
            bn_steps=[
                r"**(iv) সত্য:** $\sec\alpha = \frac{H}{B} \ge 1$ এবং $\frac{12}{5} > 1$ হওয়ায় $\sec\alpha = \frac{12}{5}$ সম্ভব।",
                r"**(v) মিথ্যা:** অতিভুজ লম্ব অপেক্ষা বড়ো হওয়ায় $\csc\beta = \frac{H}{P} \ge 1$। যেহেতু $\frac{5}{13} < 1$, তাই $\csc\beta = \frac{5}{13}$ সম্ভব নয়।",
                r"**(vi) সত্য:** $0 \le \cos\theta = \frac{B}{H} \le 1$ এবং $0 < \frac{3}{5} < 1$ হওয়ায় ($3$-$4$-$5$ সমকোণী ত্রিভুজে) $\cos\theta = \frac{3}{5}$ সম্ভব।",
            ],
            bn_answer=r"(iv) **সত্য**; (v) **মিথ্যা**; (vi) **সত্য**।",
            bn_consensus=r"$\sec\theta \ge 1$ এবং $\csc\theta \ge 1$ নিয়মটি মনে রাখলে Q3-এর সত্য/মিথ্যা মুহূর্তেই সমাধান করা যায়।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে: (iv) সত্য, (v) মিথ্যা, (vi) সত্য।",
            score=68, marks=1, board_slot="Q3 (1M T/F)", pyq_years=["2019", "2023"],
            python_check="assert Fraction(12,5)>=1 and Fraction(5,13)<1 and 0<=Fraction(3,5)<=1",
        ),
    ]


def build_ex23_2() -> list[tuple[dict[str, Any], dict[str, Any]]]:
    return [
        # 23.2 Q1
        make_question_pair(
            qid="ch23-ex23_2-q1",
            number="1",
            category="Word Problem",
            en_question=r"A ladder rests against a window of our house making an angle of $60^\circ$ with the ground. If the ladder is $2\sqrt{3}\text{ m}$ long, draw a diagram and calculate how high the window is above the ground.",
            en_given=r"Length of ladder (hypotenuse) $AC = 2\sqrt{3}\text{ m}$, angle with ground $\angle ACB = 60^\circ$, $\angle ABC = 90^\circ$.",
            en_formula=r"$\sin 60^\circ = \frac{AB}{AC} = \frac{\sqrt{3}}{2}$.",
            en_steps=[
                r"Let $AB$ be the vertical wall up to the window, $BC$ the horizontal ground, and $AC = 2\sqrt{3}\text{ m}$ the ladder with $\angle ACB = 60^\circ$.",
                r"In right-angled $\triangle ABC$ ($\angle B = 90^\circ$):",
                r"$$\sin 60^\circ = \frac{AB}{AC} \implies \frac{\sqrt{3}}{2} = \frac{AB}{2\sqrt{3}}$$",
                r"Solve for $AB$: $AB = 2\sqrt{3} \times \frac{\sqrt{3}}{2} = 3\text{ m}$.",
            ],
            en_answer=r"The window is $3\text{ m}$ above the ground.",
            en_consensus=r"Gentle real-world opener to Kose Dekhi 23.2 connecting standard angle $\sin 60^\circ = \frac{\sqrt{3}}{2}$ to ladder height.",
            en_audit=r"Verified $2\sqrt{3} \sin 60^\circ = 3\text{ m}$; matches মিলিয়ে দেখি (p.376).",
            bn_question=r"আমাদের বাড়ির জানালায় একটি মই ভূমির সঙ্গে $60^\circ$ কোণে রাখা আছে। মইটি $2\sqrt{3}$ মিটার লম্বা হলে আমাদের ওই জানালাটি ভূমি থেকে কত উপরে আছে ছবি এঁকে হিসাব করে লিখি।",
            bn_given=r"মইয়ের দৈর্ঘ্য (অতিভুজ) $AC = 2\sqrt{3}$ মিটার, ভূমির সঙ্গে কোণ $\angle ACB = 60^\circ$, $\angle B = 90^\circ$।",
            bn_formula=r"$\sin 60^\circ = \frac{AB}{AC} = \frac{\sqrt{3}}{2}$।",
            bn_steps=[
                r"ধরি, ভূমি থেকে জানালার উচ্চতা $AB$, অনুভূমিক ভূমি $BC$ এবং মই $AC = 2\sqrt{3}$ মিটার, যেখানে $\angle ACB = 60^\circ$ ও $\angle ABC = 90^\circ$।",
                r"সমকোণী $\triangle ABC$ থেকে পাই:",
                r"$$\sin 60^\circ = \frac{AB}{AC} \implies \frac{\sqrt{3}}{2} = \frac{AB}{2\sqrt{3}}$$",
                r"সুতরাং $AB = 2\sqrt{3} \times \frac{\sqrt{3}}{2} = 3$ মিটার।",
            ],
            bn_answer=r"জানালাটি ভূমি থেকে $3$ মিটার উপরে আছে।",
            bn_consensus=r"কষে দেখি ২৩.২-এর ১ নম্বর অঙ্ক, যা আদর্শ কোণ $\sin 60^\circ$-এর বাস্তব প্রয়োগ দেখায়।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $3$-এর সাথে হুবহু মিলেছে।",
            score=58, marks=2, board_slot="Q4 (2M VSA)", pyq_years=[],
            python_check="assert isclose(2*sqrt(3)*sin(radians(60)), 3.0)",
            diagram=_rt_diag(
                "Ladder Leaning Against Window (60° Elevation)",
                r"Ladder $AC = 2\sqrt{3}\text{ m}$ at $60^\circ$ gives window height $AB = 3\text{ m}$.",
                "A (Window)", "B", "C", "3 m", "BC", "2√3 m", "60°",
            ),
            bn_diagram_title=r"জানালায় হেলানো মই ($60^\circ$ কোণ)",
            bn_diagram_caption=r"মই $AC = 2\sqrt{3}$ মিটার ও $\angle ACB = 60^\circ$ হলে জানালার উচ্চতা $AB = 3$ মিটার।",
        ),
        # 23.2 Q2
        make_question_pair(
            qid="ch23-ex23_2-q2",
            number="2",
            category="Standard",
            en_question=r"In right-angled triangle $ABC$, $\angle B$ is a right angle. If $AB = 8\sqrt{3}\text{ cm}$ and $BC = 8\text{ cm}$, calculate and write the values of $\angle ACB$ and $\angle BAC$.",
            en_given=r"Right $\triangle ABC$ with $\angle B = 90^\circ$, $AB = 8\sqrt{3}\text{ cm}$, $BC = 8\text{ cm}$.",
            en_formula=r"$\tan\angle ACB = \frac{AB}{BC}$; $\tan 60^\circ = \sqrt{3}$; $\angle ACB + \angle BAC = 90^\circ$.",
            en_steps=[
                r"In right $\triangle ABC$ ($\angle B = 90^\circ$), for angle $\angle ACB$, opposite side $= AB = 8\sqrt{3}\text{ cm}$ and adjacent side $= BC = 8\text{ cm}$:",
                r"$$\tan\angle ACB = \frac{AB}{BC} = \frac{8\sqrt{3}}{8} = \sqrt{3} = \tan 60^\circ \implies \angle ACB = 60^\circ$$",
                r"Since the two acute angles of a right triangle sum to $90^\circ$:",
                r"$$\angle BAC = 90^\circ - \angle ACB = 90^\circ - 60^\circ = 30^\circ$$",
            ],
            en_answer=r"$\angle ACB = 60^\circ$ and $\angle BAC = 30^\circ$.",
            en_consensus=r"Direct standard-angle inverse lookup from side lengths: $\frac{8\sqrt{3}}{8} = \sqrt{3} = \tan 60^\circ$.",
            en_audit=r"Verified $\tan 60^\circ = \sqrt{3}$ and $\angle BAC = 30^\circ$; matches মিলিয়ে দেখি (p.376).",
            bn_question=r"$ABC$ সমকোণী ত্রিভুজের $\angle B$ সমকোণ। $AB = 8\sqrt{3}$ সেমি. এবং $BC = 8$ সেমি. হলে, $\angle ACB$ ও $\angle BAC$-এর মান হিসাব করে লিখি।",
            bn_given=r"সমকোণী $\triangle ABC$-এ $\angle B = 90^\circ$, $AB = 8\sqrt{3}$ সেমি. ও $BC = 8$ সেমি.।",
            bn_formula=r"$\tan\angle ACB = \frac{AB}{BC}$; $\tan 60^\circ = \sqrt{3}$; $\angle ACB + \angle BAC = 90^\circ$।",
            bn_steps=[
                r"সমকোণী $\triangle ABC$-এ $\angle ACB$-এর সাপেক্ষে লম্ব $AB = 8\sqrt{3}$ সেমি. ও ভূমি $BC = 8$ সেমি.:",
                r"$$\tan\angle ACB = \frac{AB}{BC} = \frac{8\sqrt{3}}{8} = \sqrt{3} = \tan 60^\circ \implies \angle ACB = 60^\circ$$",
                r"যেহেতু $\angle B = 90^\circ$, তাই অপর সূক্ষ্মকোণ:",
                r"$$\angle BAC = 90^\circ - 60^\circ = 30^\circ$$",
            ],
            bn_answer=r"$\angle ACB = 60^\circ$ এবং $\angle BAC = 30^\circ$।",
            bn_consensus=r"বাহুর অনুপাত থেকে সরাসরি আদর্শ কোণ নির্ণয়ের চমৎকার ২ নম্বরের প্রশ্ন।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $\angle ACB = 60^\circ, \angle BAC = 30^\circ$-এর সাথে হুবহু মিলেছে।",
            score=62, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019"],
            python_check="assert isclose(tan(radians(60)), 8*sqrt(3)/8) and 90-60==30",
            diagram=_rt_diag(
                "Right Triangle ABC (AB = 8√3 cm, BC = 8 cm)",
                r"$\tan\angle ACB = \frac{8\sqrt{3}}{8} = \sqrt{3} \implies \angle ACB = 60^\circ, \angle BAC = 30^\circ$.",
                "A (30°)", "B", "C", "8√3 cm", "8 cm", "16 cm", "60°",
            ),
            bn_diagram_title=r"সমকোণী ত্রিভুজ $ABC$ ($AB = 8\sqrt{3}$ সেমি., $BC = 8$ সেমি.)",
            bn_diagram_caption=r"$\tan\angle ACB = \sqrt{3}$ থেকে $\angle ACB = 60^\circ$ ও $\angle BAC = 30^\circ$।",
        ),
        # 23.2 Q3
        make_question_pair(
            qid="ch23-ex23_2-q3",
            number="3",
            category="Standard",
            en_question=r"In right-angled triangle $ABC$, $\angle B = 90^\circ$, $\angle A = 30^\circ$, and $AC = 20\text{ cm}$. Calculate and write the lengths of sides $BC$ and $AB$.",
            en_given=r"Right $\triangle ABC$ with $\angle B = 90^\circ$, $\angle A = 30^\circ$, hypotenuse $AC = 20\text{ cm}$.",
            en_formula=r"$\sin 30^\circ = \frac{BC}{AC} = \frac{1}{2}$ and $\cos 30^\circ = \frac{AB}{AC} = \frac{\sqrt{3}}{2}$.",
            en_steps=[
                r"With respect to $\angle A = 30^\circ$, opposite side is $BC$, adjacent side is $AB$, and hypotenuse is $AC = 20\text{ cm}$.",
                r"Using sine: $\sin 30^\circ = \frac{BC}{AC} \implies \frac{1}{2} = \frac{BC}{20} \implies BC = 10\text{ cm}$.",
                r"Using cosine: $\cos 30^\circ = \frac{AB}{AC} \implies \frac{\sqrt{3}}{2} = \frac{AB}{20} \implies AB = 10\sqrt{3}\text{ cm}$.",
            ],
            en_answer=r"$BC = 10\text{ cm}$ and $AB = 10\sqrt{3}\text{ cm}$.",
            en_consensus=r"Standard $30^\circ\text{-}60^\circ\text{-}90^\circ$ right triangle drill; always check $BC^2 + AB^2 = 100 + 300 = 400 = 20^2$.",
            en_audit=r"Verified $BC = 10$, $AB = 10\sqrt{3}$; matches মিলিয়ে দেখি (p.376) verbatim.",
            bn_question=r"$ABC$ সমকোণী ত্রিভুজের $\angle B = 90^\circ$, $\angle A = 30^\circ$ এবং $AC = 20$ সেমি.। $BC$ এবং $AB$ বাহুদ্বয়ের দৈর্ঘ্য হিসাব করে লিখি।",
            bn_given=r"সমকোণী $\triangle ABC$-এ $\angle B = 90^\circ$, $\angle A = 30^\circ$ এবং অতিভুজ $AC = 20$ সেমি.।",
            bn_formula=r"$\sin 30^\circ = \frac{BC}{AC} = \frac{1}{2}$ এবং $\cos 30^\circ = \frac{AB}{AC} = \frac{\sqrt{3}}{2}$।",
            bn_steps=[
                r"$\angle A = 30^\circ$-এর সাপেক্ষে লম্ব $BC$, ভূমি $AB$ এবং অতিভুজ $AC = 20$ সেমি.।",
                r"$\sin 30^\circ = \frac{BC}{20} \implies \frac{1}{2} = \frac{BC}{20} \implies BC = 10$ সেমি.।",
                r"$\cos 30^\circ = \frac{AB}{20} \implies \frac{\sqrt{3}}{2} = \frac{AB}{20} \implies AB = 10\sqrt{3}$ সেমি.।",
            ],
            bn_answer=r"$BC = 10$ সেমি. এবং $AB = 10\sqrt{3}$ সেমি.।",
            bn_consensus=r"$30^\circ$-$60^\circ$-$90^\circ$ সমকোণী ত্রিভুজের বাহু নির্ণয়ের মৌলিক অনুশীলনী।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $BC = 10$ সেমি., $AB = 10\sqrt{3}$ সেমি.-এর সাথে হুবহু মিলেছে।",
            score=60, marks=2, board_slot="Q4 (2M VSA)", pyq_years=[],
            python_check="assert isclose(20*sin(radians(30)), 10.0) and isclose(20*cos(radians(30)), 10*sqrt(3))",
            diagram=_rt_diag(
                "30°-60°-90° Right Triangle ABC (AC = 20 cm)",
                r"With $\angle A = 30^\circ$ and $AC = 20\text{ cm}$, opposite $BC = 10\text{ cm}$ and adjacent $AB = 10\sqrt{3}\text{ cm}$.",
                "C", "B", "A", "10 cm", "10√3 cm", "20 cm", "30°",
            ),
            bn_diagram_title=r"$30^\circ$-$60^\circ$-$90^\circ$ সমকোণী ত্রিভুজ $ABC$ ($AC = 20$ সেমি.)",
            bn_diagram_caption=r"$\angle A = 30^\circ$ ও অতিভুজ $20$ সেমি. থেকে $BC = 10$ সেমি. এবং $AB = 10\sqrt{3}$ সেমি.।",
        ),
        # 23.2 Q4
        make_question_pair(
            qid="ch23-ex23_2-q4",
            number="4",
            category="Standard",
            en_question=r"In right-angled triangle $PQR$, $\angle Q = 90^\circ$, $\angle R = 45^\circ$. If $PR = 3\sqrt{2}\text{ m}$, determine the lengths of sides $PQ$ and $QR$.",
            en_given=r"Right $\triangle PQR$ with $\angle Q = 90^\circ$, $\angle R = 45^\circ$, hypotenuse $PR = 3\sqrt{2}\text{ m}$.",
            en_formula=r"$\sin 45^\circ = \cos 45^\circ = \frac{1}{\sqrt{2}}$.",
            en_steps=[
                r"In right $\triangle PQR$ ($\angle Q = 90^\circ$), for $\angle R = 45^\circ$: opposite side $= PQ$, adjacent side $= QR$, hypotenuse $= PR = 3\sqrt{2}\text{ m}$.",
                r"$$PQ = PR \sin 45^\circ = 3\sqrt{2} \times \frac{1}{\sqrt{2}} = 3\text{ m}$$",
                r"$$QR = PR \cos 45^\circ = 3\sqrt{2} \times \frac{1}{\sqrt{2}} = 3\text{ m}$$",
            ],
            en_answer=r"$PQ = QR = 3\text{ m}$.",
            en_consensus=r"Standard $45^\circ\text{-}45^\circ\text{-}90^\circ$ isosceles right triangle drill ($PQ = QR = 3\text{ m}$).",
            en_audit=r"Verified $3^2 + 3^2 = (3\sqrt{2})^2 = 18$; matches মিলিয়ে দেখি (p.376) verbatim.",
            bn_question=r"$PQR$ সমকোণী ত্রিভুজের $\angle Q = 90^\circ$, $\angle R = 45^\circ$; যদি $PR = 3\sqrt{2}$ মিটার হয়, তাহলে $PQ$ ও $QR$ বাহুদ্বয়ের দৈর্ঘ্য নির্ণয় করি।",
            bn_given=r"সমকোণী $\triangle PQR$-এ $\angle Q = 90^\circ$, $\angle R = 45^\circ$ এবং অতিভুজ $PR = 3\sqrt{2}$ মিটার।",
            bn_formula=r"$\sin 45^\circ = \cos 45^\circ = \frac{1}{\sqrt{2}}$।",
            bn_steps=[
                r"সমকোণী $\triangle PQR$-এ $\angle R = 45^\circ$-এর সাপেক্ষে লম্ব $PQ$, ভূমি $QR$ ও অতিভুজ $PR = 3\sqrt{2}$ মি.।",
                r"$$PQ = PR \sin 45^\circ = 3\sqrt{2} \times \frac{1}{\sqrt{2}} = 3$$",
                r"$$QR = PR \cos 45^\circ = 3\sqrt{2} \times \frac{1}{\sqrt{2}} = 3$$",
                r"অতএব $PQ = QR = 3$ মি.।",
            ],
            bn_answer=r"$PQ = QR = 3$ মি.।",
            bn_consensus=r"$45^\circ$-$45^\circ$-$90^\circ$ সমকোণী সমদ্বিবাহু ত্রিভুজের বাহু নির্ণয়ের মৌলিক অঙ্ক।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $PQ = QR = 3$ মি.-এর সাথে হুবহু মিলেছে।",
            score=56, marks=2, board_slot="Q4 (2M VSA)", pyq_years=[],
            python_check="assert isclose(3*sqrt(2)*sin(radians(45)), 3.0) and isclose(3*sqrt(2)*cos(radians(45)), 3.0)",
            diagram=_rt_diag(
                "45°-45°-90° Right Triangle PQR (PR = 3√2 m)",
                r"$\angle R = 45^\circ$ gives $PQ = QR = 3\text{ m}$.",
                "P", "Q", "R", "3 m", "3 m", "3√2 m", "45°",
            ),
            bn_diagram_title=r"$45^\circ$-$45^\circ$-$90^\circ$ সমকোণী ত্রিভুজ $PQR$ ($PR = 3\sqrt{2}$ মি.)",
            bn_diagram_caption=r"$\angle R = 45^\circ$ ও অতিভুজ $3\sqrt{2}$ মি. হলে $PQ = QR = 3$ মি.।",
        ),
        # 23.2 Q5(i)-(iii) with Master Standard Angle Table!
        make_question_pair(
            qid="ch23-ex23_2-q5a",
            number="5(i)–(iii)",
            category="Standard",
            en_question=(
                r"**Evaluate the following expressions using standard trigonometric angle values:**" "\n"
                r"(i) $\sin^2 45^\circ - \csc^2 60^\circ + \sec^2 30^\circ$" "\n"
                r"(ii) $\sec^2 45^\circ - \cot^2 45^\circ - \sin^2 30^\circ - \sin^2 60^\circ$" "\n"
                r"(iii) $3\tan^2 45^\circ - \sin^2 60^\circ - \frac{1}{3}\cot^2 30^\circ - \frac{1}{8}\sec^2 45^\circ$"
            ),
            en_given=r"Standard angles $30^\circ, 45^\circ, 60^\circ$ (see Master Standard Angle Table below).",
            en_formula=r"$\sin 30^\circ = \frac{1}{2}$, $\sin 45^\circ = \frac{1}{\sqrt{2}}$, $\sin 60^\circ = \frac{\sqrt{3}}{2}$, $\tan 45^\circ = \cot 45^\circ = 1$, $\cot 30^\circ = \sqrt{3}$, $\sec 45^\circ = \sqrt{2}$, $\csc 60^\circ = \sec 30^\circ = \frac{2}{\sqrt{3}}$.",
            en_steps=[
                r"**(i)** $\left(\frac{1}{\sqrt{2}}\right)^2 - \left(\frac{2}{\sqrt{3}}\right)^2 + \left(\frac{2}{\sqrt{3}}\right)^2 = \frac{1}{2} - \frac{4}{3} + \frac{4}{3} = \frac{1}{2}$.",
                r"**(ii)** $(\sqrt{2})^2 - (1)^2 - \left(\frac{1}{2}\right)^2 - \left(\frac{\sqrt{3}}{2}\right)^2 = 2 - 1 - \frac{1}{4} - \frac{3}{4} = 1 - 1 = 0$.",
                r"**(iii)** $3(1)^2 - \left(\frac{\sqrt{3}}{2}\right)^2 - \frac{1}{3}(\sqrt{3})^2 - \frac{1}{8}(\sqrt{2})^2 = 3 - \frac{3}{4} - 1 - \frac{1}{4} = (3 - 1) - \left(\frac{3}{4} + \frac{1}{4}\right) = 2 - 1 = 1$.",
            ],
            en_answer=r"(i) $\frac{1}{2}$; (ii) $0$; (iii) $1$.",
            en_consensus=r"Essential standard-angle evaluation set (Q5(i)–(iii)) paired with the complete WBBSE Standard Angle Table. Watch $\cot 30^\circ = \sqrt{3}$ in (iii).",
            en_audit=r"All 3 evaluations numerically verified in Python and match মিলিয়ে দেখি (p.376): $\frac{1}{2}$, $0$, $1$.",
            bn_question=(
                r"**মান নির্ণয় করি:**" "\n"
                r"(i) $\sin^2 45^\circ - \csc^2 60^\circ + \sec^2 30^\circ$" "\n"
                r"(ii) $\sec^2 45^\circ - \cot^2 45^\circ - \sin^2 30^\circ - \sin^2 60^\circ$" "\n"
                r"(iii) $3\tan^2 45^\circ - \sin^2 60^\circ - \frac{1}{3}\cot^2 30^\circ - \frac{1}{8}\sec^2 45^\circ$"
            ),
            bn_given=r"আদর্শ কোণ $30^\circ, 45^\circ, 60^\circ$-যুক্ত তিনটি ত্রিকোণমিতিক রাশিমালা।",
            bn_formula=r"আদর্শ কোণের সারণি থেকে প্রাপ্ত মানসমূহ বসিয়ে বর্গ ও সরলীকরণ।",
            bn_steps=[
                r"**(i)** আদর্শ কোণের মান বসিয়ে পাই: $\left(\frac{1}{\sqrt{2}}\right)^2 - \left(\frac{2}{\sqrt{3}}\right)^2 + \left(\frac{2}{\sqrt{3}}\right)^2 = \frac{1}{2} - \frac{4}{3} + \frac{4}{3} = \frac{1}{2}$।",
                r"**(ii)** মান বসিয়ে সরল করি: $(\sqrt{2})^2 - (1)^2 - \left(\frac{1}{2}\right)^2 - \left(\frac{\sqrt{3}}{2}\right)^2 = 2 - 1 - \frac{1}{4} - \frac{3}{4} = 1 - 1 = 0$।",
                r"**(iii)** মান বসিয়ে পাই: $3(1)^2 - \left(\frac{\sqrt{3}}{2}\right)^2 - \frac{1}{3}(\sqrt{3})^2 - \frac{1}{8}(\sqrt{2})^2 = 3 - \frac{3}{4} - 1 - \frac{1}{4} = 2 - 1 = 1$।",
            ],
            bn_answer=r"(i) $\frac{1}{2}$; (ii) $0$; (iii) $1$।",
            bn_consensus=r"আদর্শ কোণের মান বসানোর মূল অনুশীলনী; (iii)-এ $\cot 30^\circ = \sqrt{3}$ মনে রাখবে।",
            bn_audit=r"তিনটি উত্তরই ($\frac{1}{2}, 0, 1$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=72, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2017", "2018", "2022"],
            python_check="assert isclose(sin(radians(45))**2-(1/sin(radians(60)))**2+(1/cos(radians(30)))**2, 0.5) and isclose((1/cos(radians(45)))**2-1-sin(radians(30))**2-sin(radians(60))**2, 0.0, abs_tol=1e-9) and isclose(3-sin(radians(60))**2-(1/3)*3-(1/8)*2, 1.0)",
            table_data=_standard_angle_table(),
            bn_table_headers=["অনুপাত", r"$0^\circ$", r"$30^\circ$", r"$45^\circ$", r"$60^\circ$", r"$90^\circ$"],
            bn_table_caption=r"পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদের আদর্শ কোণের ত্রিকোণমিতিক মানের সারণি ($0^\circ, 30^\circ, 45^\circ, 60^\circ, 90^\circ$)।",
        ),
        # 23.2 Q5(iv)-(vi)
        make_question_pair(
            qid="ch23-ex23_2-q5b",
            number="5(iv)–(vi)",
            category="Standard",
            en_question=(
                r"**Evaluate the following:**" "\n"
                r"(iv) $\frac{4}{3}\cot^2 30^\circ + 3\sin^2 60^\circ - 2\csc^2 60^\circ - \frac{3}{4}\tan^2 30^\circ$" "\n"
                r"(v) $\frac{\frac{1}{3}\cos 30^\circ}{\frac{1}{2}\sin 45^\circ} + \frac{\tan 60^\circ}{\cos 30^\circ}$" "\n"
                r"(vi) $\cot^2 30^\circ - 2\cos^2 60^\circ - \frac{3}{4}\sec^2 45^\circ - 4\sin^2 30^\circ$"
            ),
            en_given=r"Three compound standard-angle expressions from Kose Dekhi 23.2 Q5(iv)–(vi).",
            en_formula=r"$\cot 30^\circ = \tan 60^\circ = \sqrt{3}$, $\tan 30^\circ = \frac{1}{\sqrt{3}}$, $\sin 60^\circ = \cos 30^\circ = \frac{\sqrt{3}}{2}$, $\sin 30^\circ = \cos 60^\circ = \frac{1}{2}$, $\sin 45^\circ = \frac{1}{\sqrt{2}}$, $\sec 45^\circ = \sqrt{2}$, $\csc 60^\circ = \frac{2}{\sqrt{3}}$.",
            en_steps=[
                r"**(iv)** $\frac{4}{3}(\sqrt{3})^2 + 3\left(\frac{\sqrt{3}}{2}\right)^2 - 2\left(\frac{2}{\sqrt{3}}\right)^2 - \frac{3}{4}\left(\frac{1}{\sqrt{3}}\right)^2 = 4 + \frac{9}{4} - \frac{8}{3} - \frac{1}{4} = 4 + 2 - \frac{8}{3} = \frac{10}{3} = 3\frac{1}{3}$.",
                r"**(v)** Substitute into both fractions:",
                r"$$\frac{\frac{1}{3} \cdot \frac{\sqrt{3}}{2}}{\frac{1}{2} \cdot \frac{1}{\sqrt{2}}} + \frac{\sqrt{3}}{\frac{\sqrt{3}}{2}} = \frac{\sqrt{3}}{6} \times 2\sqrt{2} + 2 = \frac{\sqrt{6}}{3} + 2 = \frac{6 + \sqrt{6}}{3}$$",
                r"**(vi)** $(\sqrt{3})^2 - 2\left(\frac{1}{2}\right)^2 - \frac{3}{4}(\sqrt{2})^2 - 4\left(\frac{1}{2}\right)^2 = 3 - \frac{1}{2} - \frac{3}{2} - 1 = 3 - 2 - 1 = 0$.",
            ],
            en_answer=r"(iv) $3\frac{1}{3}$ (or $\frac{10}{3}$); (v) $\frac{6 + \sqrt{6}}{3}$; (vi) $0$.",
            en_consensus=r"High-priority Q12 (3M) evaluations: (iv) and (v) test neat surd & fraction handling without calculation slips.",
            en_audit=r"All 3 values match official Answer Key (মিলিয়ে দেখি p.376): $3\frac{1}{3}$, $\frac{6+\sqrt{6}}{3}$, $0$.",
            bn_question=(
                r"**মান নির্ণয় করি:**" "\n"
                r"(iv) $\frac{4}{3}\cot^2 30^\circ + 3\sin^2 60^\circ - 2\csc^2 60^\circ - \frac{3}{4}\tan^2 30^\circ$" "\n"
                r"(v) $\frac{\frac{1}{3}\cos 30^\circ}{\frac{1}{2}\sin 45^\circ} + \frac{\tan 60^\circ}{\cos 30^\circ}$" "\n"
                r"(vi) $\cot^2 30^\circ - 2\cos^2 60^\circ - \frac{3}{4}\sec^2 45^\circ - 4\sin^2 30^\circ$"
            ),
            bn_given=r"কষে দেখি ২৩.২-এর ৫(iv), ৫(v) ও ৫(vi) নং ত্রিকোণমিতিক রাশিমালা।",
            bn_formula=r"$30^\circ, 45^\circ, 60^\circ$ কোণগুলির প্রকৃত ত্রিকোণমিতিক মান ও ভগ্নাংশের সরলীকরণ।",
            bn_steps=[
                r"**(iv)** আদর্শ মান বসিয়ে পাই: $\frac{4}{3}(\sqrt{3})^2 + 3\left(\frac{\sqrt{3}}{2}\right)^2 - 2\left(\frac{2}{\sqrt{3}}\right)^2 - \frac{3}{4}\left(\frac{1}{\sqrt{3}}\right)^2 = 4 + \frac{9}{4} - \frac{8}{3} - \frac{1}{4} = 6 - \frac{8}{3} = \frac{10}{3} = 3\frac{1}{3}$।",
                r"**(v)** ভগ্নাংশ দুটি সরল করে পাই: $\frac{\frac{1}{3} \cdot \frac{\sqrt{3}}{2}}{\frac{1}{2} \cdot \frac{1}{\sqrt{2}}} + \frac{\sqrt{3}}{\frac{\sqrt{3}}{2}} = \frac{\sqrt{3}}{6} \times 2\sqrt{2} + 2 = \frac{\sqrt{6}}{3} + 2 = \frac{6 + \sqrt{6}}{3}$।",
                r"**(vi)** মান বসিয়ে পাই: $(\sqrt{3})^2 - 2\left(\frac{1}{2}\right)^2 - \frac{3}{4}(\sqrt{2})^2 - 4\left(\frac{1}{2}\right)^2 = 3 - \frac{1}{2} - \frac{3}{2} - 1 = 3 - 2 - 1 = 0$।",
            ],
            bn_answer=r"(iv) $3\frac{1}{3}$; (v) $\frac{6 + \sqrt{6}}{3}$; (vi) $0$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ১২ (৩ নম্বর)-এর অত্যন্ত জনপ্রিয় মান নির্ণয়; (v)-এ জটিল ভগ্নাংশটি ধাপে ধাপে উল্টে গুণ করলে ভুল হয় না।",
            bn_audit=r"তিনটি উত্তরই ($3\frac{1}{3}, \frac{6+\sqrt{6}}{3}, 0$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=78, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2019", "2023"],
            python_check="assert isclose((4/3)*3+3*(3/4)-2*(4/3)-(3/4)*(1/3), 10/3) and isclose(((1/3)*cos(radians(30)))/((1/2)*sin(radians(45)))+tan(radians(60))/cos(radians(30)), (6+sqrt(6))/3) and isclose(3-2*(1/4)-(3/4)*2-4*(1/4), 0.0, abs_tol=1e-9)",
        ),
        # 23.2 Q5(vii)-(ix)
        make_question_pair(
            qid="ch23-ex23_2-q5c",
            number="5(vii)–(ix)",
            category="Standard",
            en_question=(
                r"**Evaluate the following:**" "\n"
                r"(vii) $\sec^2 60^\circ - \cot^2 30^\circ - \frac{2\tan 30^\circ \csc 60^\circ}{1 + \tan^2 30^\circ}$" "\n"
                r"(viii) $\frac{\tan 60^\circ - \tan 30^\circ}{1 + \tan 60^\circ \tan 30^\circ} + \cos 60^\circ \cos 30^\circ + \sin 60^\circ \sin 30^\circ$" "\n"
                r"(ix) $\frac{1 - \sin^2 30^\circ}{1 + \sin^2 45^\circ} \times \frac{\cos^2 60^\circ + \cos^2 30^\circ}{\csc^2 90^\circ - \cot^2 90^\circ} \div (\sin 60^\circ \tan 30^\circ)$"
            ),
            en_given=r"Three advanced standard-angle evaluations from Kose Dekhi 23.2 Q5(vii)–(ix).",
            en_formula=r"Standard values of $30^\circ, 45^\circ, 60^\circ, 90^\circ$ ($\csc 90^\circ = 1$, $\cot 90^\circ = 0$).",
            en_steps=[
                r"**(vii)** Substitute $\sec 60^\circ = 2$, $\cot 30^\circ = \sqrt{3}$, $\tan 30^\circ = \frac{1}{\sqrt{3}}$, $\csc 60^\circ = \frac{2}{\sqrt{3}}$:",
                r"$$= (2)^2 - (\sqrt{3})^2 - \frac{2 \cdot \frac{1}{\sqrt{3}} \cdot \frac{2}{\sqrt{3}}}{1 + \left(\frac{1}{\sqrt{3}}\right)^2} = 4 - 3 - \frac{4/3}{4/3} = 1 - 1 = 0$$",
                r"**(viii)** Evaluate the fraction and products separately:",
                r"$$\frac{\sqrt{3} - \frac{1}{\sqrt{3}}}{1 + \sqrt{3} \cdot \frac{1}{\sqrt{3}}} + \frac{1}{2}\cdot\frac{\sqrt{3}}{2} + \frac{\sqrt{3}}{2}\cdot\frac{1}{2} = \frac{2/\sqrt{3}}{2} + \frac{\sqrt{3}}{2} = \frac{1}{\sqrt{3}} + \frac{\sqrt{3}}{2} = \frac{5}{2\sqrt{3}} \left(= \frac{5\sqrt{3}}{6}\right)$$",
                r"**(ix)** Evaluate each factor cleanly ($\csc 90^\circ = 1$, $\cot 90^\circ = 0$):",
                r"$$\frac{1 - \frac{1}{4}}{1 + \frac{1}{2}} \times \frac{\frac{1}{4} + \frac{3}{4}}{1^2 - 0^2} \div \left(\frac{\sqrt{3}}{2} \cdot \frac{1}{\sqrt{3}}\right) = \frac{3/4}{3/2} \times \frac{1}{1} \div \frac{1}{2} = \frac{1}{2} \times 1 \times 2 = 1$$",
            ],
            en_answer=r"(vii) $0$; (viii) $\frac{5}{2\sqrt{3}}$ (rationalized: $\frac{5\sqrt{3}}{6}$); (ix) $1$.",
            en_consensus=r"Must-Do Madhyamik Q12 (3M) trio! Parts (viii) and (ix) are the highest-yield multi-term evaluations in Ex 23.2; watch $\cot 90^\circ = 0$ (not undefined!) in (ix).",
            en_audit=r"All 3 values numerically verified in Python and match মিলিয়ে দেখি (p.376): $0$, $\frac{5}{2\sqrt{3}}$, $1$.",
            bn_question=(
                r"**মান নির্ণয় করি:**" "\n"
                r"(vii) $\sec^2 60^\circ - \cot^2 30^\circ - \frac{2\tan 30^\circ \csc 60^\circ}{1 + \tan^2 30^\circ}$" "\n"
                r"(viii) $\frac{\tan 60^\circ - \tan 30^\circ}{1 + \tan 60^\circ \tan 30^\circ} + \cos 60^\circ \cos 30^\circ + \sin 60^\circ \sin 30^\circ$" "\n"
                r"(ix) $\frac{1 - \sin^2 30^\circ}{1 + \sin^2 45^\circ} \times \frac{\cos^2 60^\circ + \cos^2 30^\circ}{\csc^2 90^\circ - \cot^2 90^\circ} \div (\sin 60^\circ \tan 30^\circ)$"
            ),
            bn_given=r"কষে দেখি ২৩.২-এর ৫(vii), ৫(viii) ও ৫(ix) নং রাশিমালা।",
            bn_formula=r"$30^\circ, 45^\circ, 60^\circ$ ও $90^\circ$ ($\csc 90^\circ = 1$, $\cot 90^\circ = 0$)-এর আদর্শ মান।",
            bn_steps=[
                r"**(vii)** $(2)^2 - (\sqrt{3})^2 - \frac{2 \cdot \frac{1}{\sqrt{3}} \cdot \frac{2}{\sqrt{3}}}{1 + \frac{1}{3}} = 4 - 3 - \frac{4/3}{4/3} = 1 - 1 = 0$।",
                r"**(viii)** $\frac{\sqrt{3} - \frac{1}{\sqrt{3}}}{1 + 1} + \frac{\sqrt{3}}{4} + \frac{\sqrt{3}}{4} = \frac{1}{\sqrt{3}} + \frac{\sqrt{3}}{2} = \frac{2 + 3}{2\sqrt{3}} = \frac{5}{2\sqrt{3}}$ (করণী নিরসন করলে $\frac{5\sqrt{3}}{6}$)।",
                r"**(ix)** $\frac{1 - \frac{1}{4}}{1 + \frac{1}{2}} \times \frac{\frac{1}{4} + \frac{3}{4}}{1 - 0} \div \left(\frac{\sqrt{3}}{2} \cdot \frac{1}{\sqrt{3}}\right) = \frac{3/4}{3/2} \times 1 \div \frac{1}{2} = \frac{1}{2} \times 2 = 1$।",
            ],
            bn_answer=r"(vii) $0$; (viii) $\frac{5}{2\sqrt{3}}$ (বা $\frac{5\sqrt{3}}{6}$); (ix) $1$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ১২ (৩ নম্বর)-এর অবশ্যপাঠ্য তিনটি অঙ্ক! (ix)-এ $\csc 90^\circ = 1$ ও $\cot 90^\circ = 0$ সঠিকভাবে বসাবে।",
            bn_audit=r"তিনটি উত্তরই ($0, \frac{5}{2\sqrt{3}}, 1$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=89, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2020", "2024"],
            python_check="assert isclose(4-3-(4/3)/(4/3), 0.0, abs_tol=1e-9) and isclose((tan(radians(60))-tan(radians(30)))/(1+tan(radians(60))*tan(radians(30)))+cos(radians(60))*cos(radians(30))+sin(radians(60))*sin(radians(30)), 5/(2*sqrt(3))) and isclose(((1-0.25)/(1+0.5))*(1/1)/(sin(radians(60))*tan(radians(30))), 1.0)",
        ),
        # 23.2 Q6(i)-(iv)
        make_question_pair(
            qid="ch23-ex23_2-q6a",
            number="6(i)–(iv)",
            category="Proof",
            en_question=(
                r"**Show that:**" "\n"
                r"(i) $\sin^2 45^\circ + \cos^2 45^\circ = 1$" "\n"
                r"(ii) $\cos 60^\circ = \cos^2 30^\circ - \sin^2 30^\circ$" "\n"
                r"(iii) $\frac{2\tan 30^\circ}{1 - \tan^2 30^\circ} = \sqrt{3}$" "\n"
                r"(iv) $\sqrt{\frac{1 + \cos 30^\circ}{1 - \cos 30^\circ}} = \sec 60^\circ + \tan 60^\circ$"
            ),
            en_given=r"Four standard-angle verification identities from Kose Dekhi 23.2 Q6(i)–(iv).",
            en_formula=r"Evaluate LHS and RHS separately using $30^\circ, 45^\circ, 60^\circ$ values.",
            en_steps=[
                r"**(i)** $\text{LHS} = \left(\frac{1}{\sqrt{2}}\right)^2 + \left(\frac{1}{\sqrt{2}}\right)^2 = \frac{1}{2} + \frac{1}{2} = 1 = \text{RHS}$ (Proved).",
                r"**(ii)** $\text{LHS} = \cos 60^\circ = \frac{1}{2}$. $\text{RHS} = \left(\frac{\sqrt{3}}{2}\right)^2 - \left(\frac{1}{2}\right)^2 = \frac{3}{4} - \frac{1}{4} = \frac{2}{4} = \frac{1}{2} = \text{LHS}$ (Proved).",
                r"**(iii)** $\text{LHS} = \frac{2 \cdot \frac{1}{\sqrt{3}}}{1 - \left(\frac{1}{\sqrt{3}}\right)^2} = \frac{2/\sqrt{3}}{2/3} = \frac{3}{\sqrt{3}} = \sqrt{3} = \text{RHS}$ (Proved).",
                r"**(iv)** $\text{LHS} = \sqrt{\frac{1 + \frac{\sqrt{3}}{2}}{1 - \frac{\sqrt{3}}{2}}} = \sqrt{\frac{2 + \sqrt{3}}{2 - \sqrt{3}}} = \sqrt{\frac{(2 + \sqrt{3})^2}{4 - 3}} = 2 + \sqrt{3}$. Also $\text{RHS} = \sec 60^\circ + \tan 60^\circ = 2 + \sqrt{3}$. Hence $\text{LHS} = \text{RHS}$ (Proved).",
            ],
            en_answer=r"All four identities (i)–(iv) proved by showing $\text{LHS} = \text{RHS}$.",
            en_consensus=r"Part (iv) is a favorite Madhyamik surd-rationalization verification: multiply numerator and denominator under the radical by $(2 + \sqrt{3})$.",
            en_audit=r"All 4 LHS = RHS checks verified numerically in Python.",
            bn_question=(
                r"**দেখাই যে:**" "\n"
                r"(i) $\sin^2 45^\circ + \cos^2 45^\circ = 1$" "\n"
                r"(ii) $\cos 60^\circ = \cos^2 30^\circ - \sin^2 30^\circ$" "\n"
                r"(iii) $\frac{2\tan 30^\circ}{1 - \tan^2 30^\circ} = \sqrt{3}$" "\n"
                r"(iv) $\sqrt{\frac{1 + \cos 30^\circ}{1 - \cos 30^\circ}} = \sec 60^\circ + \tan 60^\circ$"
            ),
            bn_given=r"কষে দেখি ২৩.২-এর ৬(i) থেকে ৬(iv) নং প্রমাণমূলক অভেদ।",
            bn_formula=r"$30^\circ, 45^\circ, 60^\circ$ কোণের মান বসিয়ে বামপক্ষ $=$ ডানপক্ষ প্রমাণ।",
            bn_steps=[
                r"**(i)** বামপক্ষ $= \left(\frac{1}{\sqrt{2}}\right)^2 + \left(\frac{1}{\sqrt{2}}\right)^2 = \frac{1}{2} + \frac{1}{2} = 1 =$ ডানপক্ষ (প্রমাণিত)।",
                r"**(ii)** বামপক্ষ $= \cos 60^\circ = \frac{1}{2}$; ডানপক্ষ $= \left(\frac{\sqrt{3}}{2}\right)^2 - \left(\frac{1}{2}\right)^2 = \frac{3}{4} - \frac{1}{4} = \frac{1}{2}$। সুতরাং বামপক্ষ $=$ ডানপক্ষ (প্রমাণিত)।",
                r"**(iii)** বামপক্ষ $= \frac{2 \cdot \frac{1}{\sqrt{3}}}{1 - \frac{1}{3}} = \frac{2/\sqrt{3}}{2/3} = \frac{3}{\sqrt{3}} = \sqrt{3} =$ ডানপক্ষ (প্রমাণিত)।",
                r"**(iv)** বামপক্ষ $= \sqrt{\frac{1 + \frac{\sqrt{3}}{2}}{1 - \frac{\sqrt{3}}{2}}} = \sqrt{\frac{2 + \sqrt{3}}{2 - \sqrt{3}}} = \sqrt{\frac{(2 + \sqrt{3})^2}{4 - 3}} = 2 + \sqrt{3}$ এবং ডানপক্ষ $= \sec 60^\circ + \tan 60^\circ = 2 + \sqrt{3}$। সুতরাং বামপক্ষ $=$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"চারটি অভেদ (i)–(iv)-ই বামপক্ষ $=$ ডানপক্ষ রূপে প্রমাণিত হলো।",
            bn_consensus=r"(iv) নম্বর অঙ্কে বর্গমূলের ভিতরে লব ও হরকে $(2 + \sqrt{3})$ দিয়ে গুণ করে হরের করণী নিরসন করলে প্রমাণটি অত্যন্ত সহজ হয়।",
            bn_audit=r"পাইথনে চারটি অভেদেরই বামপক্ষ $=$ ডানপক্ষ যাচাইকৃত।",
            score=76, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2022"],
            python_check="assert isclose(sin(radians(45))**2+cos(radians(45))**2, 1.0) and isclose(cos(radians(60)), cos(radians(30))**2-sin(radians(30))**2) and isclose(2*tan(radians(30))/(1-tan(radians(30))**2), sqrt(3)) and isclose(sqrt((1+cos(radians(30)))/(1-cos(radians(30)))), 1/cos(radians(60))+tan(radians(60)))",
        ),
        # 23.2 Q6(v)-(vii)
        make_question_pair(
            qid="ch23-ex23_2-q6b",
            number="6(v)–(vii)",
            category="Proof",
            en_question=(
                r"**Show that:**" "\n"
                r"(v) $\frac{2\tan^2 30^\circ}{1 - \tan^2 30^\circ} + \sec^2 45^\circ - \cot^2 45^\circ = \sec 60^\circ$" "\n"
                r"(vi) $\tan^2\frac{\pi}{4}\sin\frac{\pi}{3}\tan\frac{\pi}{6}\tan^2\frac{\pi}{3} = 1\frac{1}{2}$" "\n"
                r"(vii) $\sin\frac{\pi}{3}\tan\frac{\pi}{6} + \sin\frac{\pi}{2}\cos\frac{\pi}{3} = 2\sin^2\frac{\pi}{4}$"
            ),
            en_given=r"Three standard-angle proofs including circular-measure angles ($\frac{\pi}{6}=30^\circ, \frac{\pi}{4}=45^\circ, \frac{\pi}{3}=60^\circ, \frac{\pi}{2}=90^\circ$).",
            en_formula=r"Convert radian angles to standard degrees ($\pi = 180^\circ$) and evaluate LHS and RHS separately.",
            en_steps=[
                r"**(v)** $\text{LHS} = \frac{2\left(\frac{1}{\sqrt{3}}\right)^2}{1 - \left(\frac{1}{\sqrt{3}}\right)^2} + (\sqrt{2})^2 - 1^2 = \frac{2/3}{2/3} + 2 - 1 = 1 + 1 = 2$. Also $\text{RHS} = \sec 60^\circ = 2$. Proved.",
                r"**(vi)** Using $\frac{\pi}{4}=45^\circ$, $\frac{\pi}{3}=60^\circ$, $\frac{\pi}{6}=30^\circ$:",
                r"$$\text{LHS} = \tan^2 45^\circ \sin 60^\circ \tan 30^\circ \tan^2 60^\circ = (1)^2 \cdot \frac{\sqrt{3}}{2} \cdot \frac{1}{\sqrt{3}} \cdot (\sqrt{3})^2 = \frac{1}{2} \cdot 3 = \frac{3}{2} = 1\frac{1}{2} = \text{RHS}$$",
                r"**(vii)** Using $\frac{\pi}{2} = 90^\circ$:",
                r"$$\text{LHS} = \sin 60^\circ \tan 30^\circ + \sin 90^\circ \cos 60^\circ = \frac{\sqrt{3}}{2}\cdot\frac{1}{\sqrt{3}} + 1\cdot\frac{1}{2} = \frac{1}{2} + \frac{1}{2} = 1$$",
                r"$$\text{RHS} = 2\sin^2 45^\circ = 2\left(\frac{1}{\sqrt{2}}\right)^2 = 2 \cdot \frac{1}{2} = 1 = \text{LHS} \quad \text{(Proved)}$$",
            ],
            en_answer=r"All three identities (v)–(vii) proved ($\text{LHS} = \text{RHS}$).",
            en_consensus=r"Parts (vi) and (vii) test radian notation ($\frac{\pi}{6}, \frac{\pi}{4}, \frac{\pi}{3}, \frac{\pi}{2}$) inside trig ratios — super common in WBBSE Q12!",
            en_audit=r"Verified all 3 radian/degree identities numerically in Python.",
            bn_question=(
                r"**দেখাই যে:**" "\n"
                r"(v) $\frac{2\tan^2 30^\circ}{1 - \tan^2 30^\circ} + \sec^2 45^\circ - \cot^2 45^\circ = \sec 60^\circ$" "\n"
                r"(vi) $\tan^2\frac{\pi}{4}\sin\frac{\pi}{3}\tan\frac{\pi}{6}\tan^2\frac{\pi}{3} = 1\frac{1}{2}$" "\n"
                r"(vii) $\sin\frac{\pi}{3}\tan\frac{\pi}{6} + \sin\frac{\pi}{2}\cos\frac{\pi}{3} = 2\sin^2\frac{\pi}{4}$"
            ),
            bn_given=r"ষষ্টিক ও বৃত্তীয় ($\frac{\pi}{6}=30^\circ, \frac{\pi}{4}=45^\circ, \frac{\pi}{3}=60^\circ, \frac{\pi}{2}=90^\circ$) কোণযুক্ত তিনটি অভেদ।",
            bn_formula=r"বৃত্তীয় কোণকে আদর্শ ডিগ্রিতে প্রকাশ করে বামপক্ষ $=$ ডানপক্ষ প্রমাণ।",
            bn_steps=[
                r"**(v)** বামপক্ষ $= \frac{2 \cdot \frac{1}{3}}{1 - \frac{1}{3}} + (\sqrt{2})^2 - 1^2 = \frac{2/3}{2/3} + 2 - 1 = 2$ এবং ডানপক্ষ $= \sec 60^\circ = 2$। প্রমাণিত।",
                r"**(vi)** বামপক্ষ $= \tan^2 45^\circ \sin 60^\circ \tan 30^\circ \tan^2 60^\circ = 1^2 \cdot \frac{\sqrt{3}}{2} \cdot \frac{1}{\sqrt{3}} \cdot (\sqrt{3})^2 = \frac{3}{2} = 1\frac{1}{2} =$ ডানপক্ষ। প্রমাণিত।",
                r"**(vii)** বামপক্ষ $= \sin 60^\circ \tan 30^\circ + \sin 90^\circ \cos 60^\circ = \frac{\sqrt{3}}{2}\cdot\frac{1}{\sqrt{3}} + 1\cdot\frac{1}{2} = \frac{1}{2} + \frac{1}{2} = 1$; ডানপক্ষ $= 2\sin^2 45^\circ = 2\cdot\frac{1}{2} = 1$। সুতরাং বামপক্ষ $=$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"তিনটি সম্পর্ক (v)–(vii)-ই প্রমাণিত হলো।",
            bn_consensus=r"(vi) ও (vii)-এ রেডিয়ান কোণকে প্রথমে ডিগ্রিতে চিনে নিলে মান বসাতে কোনো ভুল হয় না।",
            bn_audit=r"পাইথনে তিনটি অভেদেরই বামপক্ষ $=$ ডানপক্ষ যাচাইকৃত।",
            score=75, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2017", "2023"],
            python_check="assert isclose((2*tan(radians(30))**2)/(1-tan(radians(30))**2)+2-1, 2.0) and isclose(tan(pi/4)**2*sin(pi/3)*tan(pi/6)*tan(pi/3)**2, 1.5) and isclose(sin(pi/3)*tan(pi/6)+sin(pi/2)*cos(pi/3), 2*sin(pi/4)**2)",
        ),
        # 23.2 Q7(i)-(iii)
        make_question_pair(
            qid="ch23-ex23_2-q7",
            number="7(i)–(iii)",
            category="Standard",
            en_question=(
                r"**Find the value(s) of $x$ in each of the following:**" "\n"
                r"(i) $x\sin 45^\circ \cos 45^\circ \tan 60^\circ = \tan^2 45^\circ - \cos 60^\circ$" "\n"
                r"(ii) $x\sin 60^\circ \cos^2 30^\circ = \frac{\tan^2 45^\circ \sec 60^\circ}{\csc 60^\circ}$" "\n"
                r"(iii) $x^2 = \sin^2 30^\circ + 4\cot^2 45^\circ - \sec^2 60^\circ$"
            ),
            en_given=r"Three equations in unknown $x$ involving standard trigonometric values.",
            en_formula=r"Substitute exact values for $30^\circ, 45^\circ, 60^\circ$ and solve algebraically for $x$.",
            en_steps=[
                r"**(i)** $x \cdot \frac{1}{\sqrt{2}} \cdot \frac{1}{\sqrt{2}} \cdot \sqrt{3} = 1^2 - \frac{1}{2} \implies \frac{\sqrt{3}}{2}x = \frac{1}{2} \implies x = \frac{1}{\sqrt{3}}$ (or $\frac{\sqrt{3}}{3}$).",
                r"**(ii)** Substitute $\sin 60^\circ = \cos 30^\circ = \frac{\sqrt{3}}{2}$, $\tan 45^\circ = 1$, $\sec 60^\circ = 2$, $\csc 60^\circ = \frac{2}{\sqrt{3}}$:",
                r"$$x \cdot \frac{\sqrt{3}}{2} \cdot \left(\frac{\sqrt{3}}{2}\right)^2 = \frac{1^2 \cdot 2}{2/\sqrt{3}} \implies \frac{3\sqrt{3}}{8}x = \sqrt{3} \implies x = \frac{8}{3} = 2\frac{2}{3}$$",
                r"**(iii)** $x^2 = \left(\frac{1}{2}\right)^2 + 4(1)^2 - (2)^2 = \frac{1}{4} + 4 - 4 = \frac{1}{4} \implies x = \pm\frac{1}{2}$.",
            ],
            en_answer=r"(i) $x = \frac{1}{\sqrt{3}}$; (ii) $x = 2\frac{2}{3}$ (or $\frac{8}{3}$); (iii) $x = \pm\frac{1}{2}$.",
            en_consensus=r"Must-Do Madhyamik Q12/Q4 equation pack! Every sub-part has appeared in board exams; NEVER drop the $\pm$ sign in (iii) when solving $x^2 = \frac{1}{4}$!",
            en_audit=r"All 3 solutions verified in Python and match official Answer Key (মিলিয়ে দেখি p.376): $\frac{1}{\sqrt{3}}$, $2\frac{2}{3}$, $\pm\frac{1}{2}$.",
            bn_question=(
                r"**নিম্নলিখিত সমীকরণগুলি থেকে $x$-এর মান নির্ণয় করি:**" "\n"
                r"(i) $x\sin 45^\circ \cos 45^\circ \tan 60^\circ = \tan^2 45^\circ - \cos 60^\circ$" "\n"
                r"(ii) $x\sin 60^\circ \cos^2 30^\circ = \frac{\tan^2 45^\circ \sec 60^\circ}{\csc 60^\circ}$" "\n"
                r"(iii) $x^2 = \sin^2 30^\circ + 4\cot^2 45^\circ - \sec^2 60^\circ$"
            ),
            bn_given=r"আদর্শ ত্রিকোণমিতিক কোণযুক্ত $x$-এর তিনটি সমীকরণ।",
            bn_formula=r"$30^\circ, 45^\circ, 60^\circ$ কোণের প্রকৃত মান বসিয়ে সমীকরণ সমাধান।",
            bn_steps=[
                r"**(i)** উভয় পক্ষে মান বসিয়ে পাই: $x \cdot \frac{1}{\sqrt{2}} \cdot \frac{1}{\sqrt{2}} \cdot \sqrt{3} = 1^2 - \frac{1}{2} \implies \frac{\sqrt{3}}{2}x = \frac{1}{2} \implies x = \frac{1}{\sqrt{3}}$।",
                r"**(ii)** মান বসিয়ে সরল করি: $x \cdot \frac{\sqrt{3}}{2} \cdot \left(\frac{\sqrt{3}}{2}\right)^2 = \frac{1^2 \cdot 2}{2/\sqrt{3}} \implies \frac{3\sqrt{3}}{8}x = \sqrt{3} \implies x = \frac{8}{3} = 2\frac{2}{3}$।",
                r"**(iii)** মান বসিয়ে পাই: $x^2 = \left(\frac{1}{2}\right)^2 + 4(1)^2 - (2)^2 = \frac{1}{4} + 4 - 4 = \frac{1}{4} \implies x = \pm\frac{1}{2}$।",
            ],
            bn_answer=r"(i) $x = \frac{1}{\sqrt{3}}$; (ii) $x = 2\frac{2}{3}$; (iii) $x = \pm\frac{1}{2}$।",
            bn_consensus=r"মাধ্যমিকের অবশ্যপাঠ্য তিনটি সমীকরণ! (iii) নম্বরে $x^2 = \frac{1}{4}$ থেকে অবশ্যই $\pm\frac{1}{2}$ লিখবে, কেবল $+\frac{1}{2}$ লিখলে নম্বর কাটা যায়।",
            bn_audit=r"তিনটি উত্তরই ($\frac{1}{\sqrt{3}}, 2\frac{2}{3}, \pm\frac{1}{2}$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=88, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2019", "2022", "2023"],
            python_check="assert isclose((1/sqrt(3))*0.5*sqrt(3), 0.5) and isclose((8/3)*sin(radians(60))*cos(radians(30))**2, (1*2)/(1/sin(radians(60)))) and isclose(0.25+4-4, (0.5)**2)",
        ),
        # 23.2 Q8
        make_question_pair(
            qid="ch23-ex23_2-q8",
            number="8",
            category="Standard",
            en_question=r"If $x\tan 30^\circ + y\cot 60^\circ = 0$ and $2x - y\tan 45^\circ = 1$, calculate and write the values of $x$ and $y$.",
            en_given=r"$x\tan 30^\circ + y\cot 60^\circ = 0$ and $2x - y\tan 45^\circ = 1$.",
            en_formula=r"$\tan 30^\circ = \cot 60^\circ = \frac{1}{\sqrt{3}}$, $\tan 45^\circ = 1$.",
            en_steps=[
                r"Substitute $\tan 30^\circ = \frac{1}{\sqrt{3}}$ and $\cot 60^\circ = \frac{1}{\sqrt{3}}$ into the first equation:",
                r"$$\frac{x}{\sqrt{3}} + \frac{y}{\sqrt{3}} = 0 \implies x + y = 0 \implies y = -x \quad \text{--- (i)}$$",
                r"Substitute $\tan 45^\circ = 1$ into the second equation: $2x - y = 1 \quad \text{--- (ii)}$.",
                r"Put $y = -x$ in (ii): $2x - (-x) = 1 \implies 3x = 1 \implies x = \frac{1}{3}$, so $y = -\frac{1}{3}$.",
            ],
            en_answer=r"$x = \frac{1}{3}$ and $y = -\frac{1}{3}$.",
            en_consensus=r"Clean 2×2 simultaneous linear system built from standard angles directly from Kose Dekhi 23.2 Q8.",
            en_audit=r"Verified $x = \frac{1}{3}, y = -\frac{1}{3}$; matches মিলিয়ে দেখি (p.376) verbatim.",
            bn_question=r"$x\tan 30^\circ + y\cot 60^\circ = 0$ এবং $2x - y\tan 45^\circ = 1$ হলে, $x$ ও $y$-এর মান হিসাব করে লিখি।",
            bn_given=r"$x\tan 30^\circ + y\cot 60^\circ = 0$ এবং $2x - y\tan 45^\circ = 1$।",
            bn_formula=r"$\tan 30^\circ = \cot 60^\circ = \frac{1}{\sqrt{3}}$, $\tan 45^\circ = 1$।",
            bn_steps=[
                r"প্রথম সমীকরণে মান বসিয়ে পাই: $\frac{x}{\sqrt{3}} + \frac{y}{\sqrt{3}} = 0 \implies x + y = 0 \implies y = -x$।",
                r"দ্বিতীয় সমীকরণে $\tan 45^\circ = 1$ বসিয়ে পাই: $2x - y = 1$।",
                r"$y = -x$ বসিয়ে পাই: $2x - (-x) = 1 \implies 3x = 1 \implies x = \frac{1}{3}$।",
                r"অতএব $y = -\frac{1}{3}$।",
            ],
            bn_answer=r"$x = \frac{1}{3}$ এবং $y = -\frac{1}{3}$।",
            bn_consensus=r"আদর্শ কোণের মান ও সহসমীকরণের যৌথ প্রয়োগ।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $\frac{1}{3}, -\frac{1}{3}$-এর সাথে হুবহু মিলেছে।",
            score=72, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2020"],
            python_check="assert isclose((1/3)*tan(radians(30))+(-1/3)/tan(radians(60)), 0.0, abs_tol=1e-9) and isclose(2*(1/3)-(-1/3)*1, 1.0)",
        ),
        # 23.2 Q9
        make_question_pair(
            qid="ch23-ex23_2-q9",
            number="9(i)–(ii)",
            category="Proof",
            en_question=(
                r"If $A = B = 45^\circ$, verify that:" "\n"
                r"(i) $\sin(A + B) = \sin A \cos B + \cos A \sin B$" "\n"
                r"(ii) $\cos(A + B) = \cos A \cos B - \sin A \sin B$"
            ),
            en_given=r"$A = 45^\circ$, $B = 45^\circ$, so $A + B = 90^\circ$.",
            en_formula=r"$\sin 90^\circ = 1$, $\cos 90^\circ = 0$, $\sin 45^\circ = \cos 45^\circ = \frac{1}{\sqrt{2}}$.",
            en_steps=[
                r"**(i)** $\text{LHS} = \sin(45^\circ + 45^\circ) = \sin 90^\circ = 1$.",
                r"$$\text{RHS} = \sin 45^\circ \cos 45^\circ + \cos 45^\circ \sin 45^\circ = \frac{1}{\sqrt{2}}\cdot\frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}}\cdot\frac{1}{\sqrt{2}} = \frac{1}{2} + \frac{1}{2} = 1 = \text{LHS}$$",
                r"**(ii)** $\text{LHS} = \cos(45^\circ + 45^\circ) = \cos 90^\circ = 0$.",
                r"$$\text{RHS} = \cos 45^\circ \cos 45^\circ - \sin 45^\circ \sin 45^\circ = \frac{1}{2} - \frac{1}{2} = 0 = \text{LHS}$$",
            ],
            en_answer=r"Both compound-angle identities verified at $A = B = 45^\circ$: (i) $1 = 1$; (ii) $0 = 0$.",
            en_consensus=r"Clean 2M verification previewing Class 11 compound-angle formulas ($\sin(A+B), \cos(A+B)$).",
            en_audit=r"Both LHS = RHS identities verified numerically in Python.",
            bn_question=(
                r"যদি $A = B = 45^\circ$ হয়, তবে যাচাই করি যে:" "\n"
                r"(i) $\sin(A + B) = \sin A \cos B + \cos A \sin B$" "\n"
                r"(ii) $\cos(A + B) = \cos A \cos B - \sin A \sin B$"
            ),
            bn_given=r"$A = B = 45^\circ$, ফলে $A + B = 90^\circ$।",
            bn_formula=r"$\sin 90^\circ = 1$, $\cos 90^\circ = 0$, $\sin 45^\circ = \cos 45^\circ = \frac{1}{\sqrt{2}}$।",
            bn_steps=[
                r"**(i)** বামপক্ষ $= \sin(45^\circ + 45^\circ) = \sin 90^\circ = 1$। ডানপক্ষ $= \frac{1}{\sqrt{2}}\cdot\frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}}\cdot\frac{1}{\sqrt{2}} = \frac{1}{2} + \frac{1}{2} = 1$। সুতরাং বামপক্ষ $=$ ডানপক্ষ (যাচাইকৃত)।",
                r"**(ii)** বামপক্ষ $= \cos(45^\circ + 45^\circ) = \cos 90^\circ = 0$। ডানপক্ষ $= \frac{1}{\sqrt{2}}\cdot\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}}\cdot\frac{1}{\sqrt{2}} = \frac{1}{2} - \frac{1}{2} = 0$। সুতরাং বামপক্ষ $=$ ডানপক্ষ (যাচাইকৃত)।",
            ],
            bn_answer=r"উভয় সম্পর্কই $A = B = 45^\circ$-এর জন্য সত্য বলে যাচাইকৃত হলো।",
            bn_consensus=r"যৌগিক কোণের সূত্র যাচাইয়ের সহজ ২ নম্বরের প্রশ্ন।",
            bn_audit=r"পাইথনে উভয় অভেদের বামপক্ষ $=$ ডানপক্ষ যাচাইকৃত।",
            score=62, marks=2, board_slot="Q4 (2M VSA)", pyq_years=[],
            python_check="assert isclose(sin(radians(90)), sin(radians(45))*cos(radians(45))+cos(radians(45))*sin(radians(45))) and isclose(cos(radians(90)), cos(radians(45))**2-sin(radians(45))**2, abs_tol=1e-9)",
        ),
        # 23.2 Q10(i)-(ii)
        make_question_pair(
            qid="ch23-ex23_2-q10",
            number="10(i)–(ii)",
            category="Proof",
            en_question=(
                r"**Geometric-Trigonometric Proofs:**" "\n"
                r"(i) $BD$ is a median of an equilateral triangle $ABC$. Prove that $\tan\angle ABD = \cot\angle BAD$." "\n"
                r"(ii) In an isosceles triangle $ABC$, $AB = AC$ and $\angle BAC = 90^\circ$; the bisector of $\angle BAC$ intersects side $BC$ at $D$. Prove that $\frac{\sec\angle ACD}{\sin\angle CAD} = \csc^2\angle CAD$."
            ),
            en_given=r"(i) Equilateral $\triangle ABC$ with median $BD$; (ii) Isosceles right $\triangle ABC$ ($AB=AC, \angle BAC = 90^\circ$) with angle bisector $AD$.",
            en_formula=r"Median of equilateral triangle bisects the vertex angle ($30^\circ$); base angles of isosceles right triangle are $45^\circ$.",
            en_steps=[
                r"**(i)** In equilateral $\triangle ABC$, each interior angle is $60^\circ$, so $\angle BAD = \angle BAC = 60^\circ$. Since median $BD$ of an equilateral triangle also bisects the vertex angle $\angle ABC$, we have $\angle ABD = \frac{60^\circ}{2} = 30^\circ$.",
                r"$$\text{LHS} = \tan\angle ABD = \tan 30^\circ = \frac{1}{\sqrt{3}}, \qquad \text{RHS} = \cot\angle BAD = \cot 60^\circ = \frac{1}{\sqrt{3}}$$",
                r"Hence $\text{LHS} = \text{RHS}$ (Proved).",
                r"**(ii)** Since $AB = AC$ and $\angle BAC = 90^\circ$, the two equal base angles are $\angle ABC = \angle ACB = \frac{180^\circ - 90^\circ}{2} = 45^\circ$, so $\angle ACD = 45^\circ$. Since $AD$ bisects $\angle BAC = 90^\circ$, we have $\angle CAD = \frac{90^\circ}{2} = 45^\circ$.",
                r"$$\text{LHS} = \frac{\sec 45^\circ}{\sin 45^\circ} = \frac{\sqrt{2}}{1/\sqrt{2}} = 2, \qquad \text{RHS} = \csc^2 45^\circ = (\sqrt{2})^2 = 2$$",
                r"Hence $\text{LHS} = \text{RHS}$ (Proved).",
            ],
            en_answer=r"Both geometric-trigonometric proofs (i) and (ii) proved.",
            en_consensus=r"High-priority geometry + standard angles bridge from Kose Dekhi 23.2 Q10! State why $\angle ABD = 30^\circ$ (median = angle bisector in equilateral $\triangle$) for full credit.",
            en_audit=r"Verified $\tan 30^\circ = \cot 60^\circ = \frac{1}{\sqrt{3}}$ and $\frac{\sec 45^\circ}{\sin 45^\circ} = \csc^2 45^\circ = 2$ in Python.",
            bn_question=(
                r"(i) $ABC$ সমবাহু ত্রিভুজের $BD$ একটি মধ্যমা। প্রমাণ করি যে, $\tan\angle ABD = \cot\angle BAD$।" "\n"
                r"(ii) $ABC$ সমদ্বিবাহু ত্রিভুজের $AB = AC$ এবং $\angle BAC = 90^\circ$; $\angle BAC$-এর সমদ্বিখণ্ডক $BC$ বাহুকে $D$ বিন্দুতে ছেদ করে। প্রমাণ করি যে, $\frac{\sec\angle ACD}{\sin\angle CAD} = \csc^2\angle CAD$।"
            ),
            bn_given=r"(i) সমবাহু $\triangle ABC$-এর মধ্যমা $BD$; (ii) সমদ্বিবাহু সমকোণী $\triangle ABC$ ($AB=AC, \angle BAC = 90^\circ$)-এর সমদ্বিখণ্ডক $AD$।",
            bn_formula=r"সমবাহু ত্রিভুজের মধ্যমা শীর্ষকোণকে সমদ্বিখণ্ডিত করে ($30^\circ$); সমকোণী সমদ্বিবাহু ত্রিভুজের সূক্ষ্মকোণ $45^\circ$।",
            bn_steps=[
                r"**(i)** সমবাহু $\triangle ABC$-এর প্রতিটি কোণ $60^\circ$, তাই $\angle BAD = 60^\circ$। সমবাহু ত্রিভুজের মধ্যমা $BD$ শীর্ষকোণ $\angle ABC$-কে সমদ্বিখণ্ডিত করে, ফলে $\angle ABD = 30^\circ$।",
                r"বামপক্ষ $= \tan 30^\circ = \frac{1}{\sqrt{3}}$ এবং ডানপক্ষ $= \cot 60^\circ = \frac{1}{\sqrt{3}}$। সুতরাং বামপক্ষ $=$ ডানপক্ষ (প্রমাণিত)।",
                r"**(ii)** $AB = AC$ ও $\angle BAC = 90^\circ$ হওয়ায় $\angle ACB = \angle ACD = \frac{180^\circ - 90^\circ}{2} = 45^\circ$। আবার $AD$ হলো $\angle BAC$-এর সমদ্বিখণ্ডক হওয়ায় $\angle CAD = 45^\circ$।",
                r"বামপক্ষ $= \frac{\sec 45^\circ}{\sin 45^\circ} = \frac{\sqrt{2}}{1/\sqrt{2}} = 2$ এবং ডানপক্ষ $= \csc^2 45^\circ = (\sqrt{2})^2 = 2$। সুতরাং বামপক্ষ $=$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"উভয় জ্যামিতিক-ত্রিকোণমিতিক প্রমাণ (i) ও (ii) প্রমাণিত হলো।",
            bn_consensus=r"জ্যামিতিক কোণের ধর্মের সাথে আদর্শ কোণের মানের সুন্দর মেলবন্ধন।",
            bn_audit=r"পাইথনে উভয় প্রমাণের সাংখ্যিক সমতা যাচাইকৃত।",
            score=78, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2019", "2024"],
            python_check="assert isclose(tan(radians(30)), 1/tan(radians(60))) and isclose((1/cos(radians(45)))/sin(radians(45)), (1/sin(radians(45)))**2)",
        ),
        # 23.2 Q11
        make_question_pair(
            qid="ch23-ex23_2-q11",
            number="11",
            category="Standard",
            en_question=r"Determine for which value(s) of $\theta$ ($0^\circ \le \theta \le 90^\circ$) the equation $2\cos^2\theta - 3\cos\theta + 1 = 0$ is true.",
            en_given=r"$2\cos^2\theta - 3\cos\theta + 1 = 0$, where $0^\circ \le \theta \le 90^\circ$.",
            en_formula=r"Factor quadratic in $\cos\theta$; $\cos 0^\circ = 1$ and $\cos 60^\circ = \frac{1}{2}$.",
            en_steps=[
                r"Factor the quadratic equation in $\cos\theta$ by splitting the middle term:",
                r"$$2\cos^2\theta - 2\cos\theta - \cos\theta + 1 = 0$$",
                r"$$2\cos\theta(\cos\theta - 1) - 1(\cos\theta - 1) = 0 \implies (2\cos\theta - 1)(\cos\theta - 1) = 0$$",
                r"Either $2\cos\theta - 1 = 0 \implies \cos\theta = \frac{1}{2} = \cos 60^\circ \implies \theta = 60^\circ$,",
                r"Or $\cos\theta - 1 = 0 \implies \cos\theta = 1 = \cos 0^\circ \implies \theta = 0^\circ$.",
                r"Both $0^\circ$ and $60^\circ$ lie within the allowed domain $0^\circ \le \theta \le 90^\circ$.",
            ],
            en_answer=r"$\theta = 0^\circ$ or $60^\circ$.",
            en_consensus=r"Must-Do Madhyamik Q12 quadratic trig equation! Always check the endpoint signs ($\le$ vs $<$) on $0^\circ \le \theta \le 90^\circ$ so you don't accidentally discard $\theta = 0^\circ$.",
            en_audit=r"Both roots $\theta = 0^\circ, 60^\circ$ verified in Python and match মিলিয়ে দেখি (p.376) verbatim.",
            bn_question=r"$\theta$ ($0^\circ \le \theta \le 90^\circ$)-এর কোন মান/মানগুলির জন্য $2\cos^2\theta - 3\cos\theta + 1 = 0$ সত্য হবে নির্ণয় করি।",
            bn_given=r"$2\cos^2\theta - 3\cos\theta + 1 = 0$, যেখানে $0^\circ \le \theta \le 90^\circ$।",
            bn_formula=r"$\cos\theta$-এর দ্বিঘাত সমীকরণের উৎপাদকে বিশ্লেষণ; $\cos 0^\circ = 1, \cos 60^\circ = \frac{1}{2}$।",
            bn_steps=[
                r"মধ্যসহগ বিশ্লেষণ করে পাই:",
                r"$$2\cos^2\theta - 2\cos\theta - \cos\theta + 1 = 0 \implies (2\cos\theta - 1)(\cos\theta - 1) = 0$$",
                r"হয় $2\cos\theta - 1 = 0 \implies \cos\theta = \frac{1}{2} = \cos 60^\circ \implies \theta = 60^\circ$,",
                r"অথবা $\cos\theta - 1 = 0 \implies \cos\theta = 1 = \cos 0^\circ \implies \theta = 0^\circ$।",
                r"উভয় মানই $0^\circ \le \theta \le 90^\circ$ সীমার মধ্যে অবস্থিত।",
            ],
            bn_answer=r"$\theta = 0^\circ, 60^\circ$।",
            bn_consensus=r"কষে দেখি ২৩.২-এর ১১ নম্বর অবশ্যপাঠ্য দ্বিঘাত ত্রিকোণমিতিক সমীকরণ! প্রান্তীয় শর্ত $0^\circ \le \theta \le 90^\circ$ থাকায় $0^\circ$-ও গ্রাহ্য।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $0^\circ, 60^\circ$-এর সাথে হুবহু মিলেছে।",
            score=90, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2023", "2025"],
            python_check="assert all(isclose(2*cos(radians(t))**2-3*cos(radians(t))+1, 0.0, abs_tol=1e-9) for t in [0, 60])",
        ),
    ]
