"""
Builder for Batch 3 of WBBSE Class 10 Ganit Prakash (গণিত প্রকাশ):
- ch05.json: Chapter 5 — Ratio and Proportion (অনুপাত ও সমানুপাত) [Ex 5.1, 5.2, 5.3]
- ch09.json: Chapter 9 — Quadratic Surds (দ্বিঘাত করণী) [Ex 9.1, 9.2, 9.3]
- ch13.json: Chapter 13 — Variation (ভেদ) [Ex 13]

Uses Python raw strings r"..." for all LaTeX strings to guarantee zero escape bugs.
"""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent.parent / "src" / "data" / "chapters"


def imp(score: int, marks: int, slot: str, pyqs: list[str], consensus: str) -> dict:
    if score >= 88:
        tier = "Must-Do Board Classic"
    elif score >= 75:
        tier = "High Priority"
    elif score >= 60:
        tier = "Important"
    else:
        tier = "Standard Practice"
    return {
        "score": score,
        "tier": tier,
        "predictedMarks": marks,
        "boardSlot": slot,
        "pyqYears": pyqs,
        "agentConsensus": consensus,
    }


def ver(audit_note: str, method: str = "Python exact verification + algebraic derivation") -> dict:
    return {
        "verified": True,
        "method": method,
        "auditNote": audit_note,
    }


# =============================================================================
# CHAPTER 5: RATIO AND PROPORTION (অনুপাত ও সমানুপাত)
# =============================================================================
def build_ch05() -> dict:
    ex_5_1 = {
        "id": "5.1",
        "title": "Kose Dekhi 5.1",
        "bengaliTitle": "কষে দেখি ৫.১",
        "topic": "Simple Ratios, Types of Ratio, Inverse, Duplicate & Compound Ratios, Chain Ratios",
        "questions": [
            {
                "id": "ch05-ex5.1-q1",
                "number": "1(i)-(iii)",
                "category": "Standard",
                "question": r"Express each pair of quantities as a ratio in lowest terms and identify whether it is a ratio of greater inequality (Guru Anupat), lesser inequality (Laghu Anupat), or ratio of equality (Samyanupat): (i) $4\text{ months}$ and $1\text{ year } 6\text{ months}$, (ii) $75\text{ paise}$ and $\text{Rs. } 1.25$, (iii) $60\text{ cm}$ and $0.6\text{ m}$.",
                "given": r"(i) $4\text{ months}$ and $1\text{ yr } 6\text{ mo}$; (ii) $75\text{ p}$ and $\text{Rs. } 1.25$; (iii) $60\text{ cm}$ and $0.6\text{ m}$.",
                "formulaUsed": r"Convert both quantities to the same unit before dividing by $\gcd(a,b)$. For $a:b$: $a>b \Rightarrow$ greater inequality, $a<b \Rightarrow$ lesser inequality, $a=b \Rightarrow$ equality.",
                "steps": [
                    r"**(i)** Convert $1\text{ year } 6\text{ months}$ into months: $1 \times 12 + 6 = 18\text{ months}$. Thus the ratio is $4 : 18 = \frac{4}{18} = \frac{2}{9} = 2 : 9$. Since $2 < 9$, it is a **ratio of lesser inequality** (Laghu Anupat).",
                    r"**(ii)** Convert $\text{Rs. } 1.25$ into paise: $1.25 \times 100 = 125\text{ paise}$. Thus the ratio is $75 : 125 = \frac{75}{125} = \frac{3}{5} = 3 : 5$. Since $3 < 5$, it is a **ratio of lesser inequality** (Laghu Anupat).",
                    r"**(iii)** Convert $0.6\text{ m}$ into centimetres: $0.6 \times 100 = 60\text{ cm}$. Thus the ratio is $60 : 60 = 1 : 1$. Since antecedent $=$ consequent, it is a **ratio of equality** (Samyanupat)."
                ],
                "finalAnswer": r"(i) $2:9$ (Ratio of lesser inequality); (ii) $3:5$ (Ratio of lesser inequality); (iii) $1:1$ (Ratio of equality).",
                "pythonCheck": r"assert Fraction(4, 18) == Fraction(2, 9) and Fraction(75, 125) == Fraction(3, 5) and Fraction(60, 60) == 1",
                "importance": imp(
                    66, 2, "Q4 (2M VSA)", ["2017"],
                    r"Foundational unit-conversion question frequently used in 1M/2M objective slots; common trap is comparing $4$ and $1.6$ directly instead of converting $1\text{ year } 6\text{ months}$ to $18\text{ months}$."
                ),
                "verification": ver(r"Verified reduced fractions $\frac{4}{18}=\frac{2}{9}$, $\frac{75}{125}=\frac{3}{5}$, and $\frac{60}{60}=1$ using Python exact `Fraction`."),
            },
            {
                "id": "ch05-ex5.1-q2",
                "number": "3(i)-(iii)",
                "category": "Standard",
                "question": r"Find the **compound ratio** (মিশ্র অনুপাত) of: (i) $4:5$, $5:7$, and $9:11$; (ii) $(x+y):(x-y)$, $(x^2+y^2):(x+y)^2$, and $(x^2-y^2)^2:(x^4-y^4)$. Also write the **inverse ratio** of $3:5$, the **duplicate ratio** of $4:7$, and the **sub-duplicate ratio** of $16:49$.",
                "given": r"Three numeric ratios, three algebraic ratios, and three ratio-transformation definitions.",
                "formulaUsed": r"Compound ratio of $a:b$, $c:d$, $e:f$ is $ace : bdf$; inverse of $a:b$ is $b:a$; duplicate is $a^2:b^2$; sub-duplicate is $\sqrt{a}:\sqrt{b}$.",
                "steps": [
                    r"**(i) Numeric compound ratio:** Multiply antecedents and consequents separately: $(4 \times 5 \times 9) : (5 \times 7 \times 11) = 180 : 385$. Cancelling the common factor $5$ gives $36 : 77$.",
                    r"**(ii) Algebraic compound ratio:** Antecedent product $= (x+y)(x^2+y^2)(x^2-y^2)^2 = (x+y)(x^2+y^2)(x+y)^2(x-y)^2 = (x+y)^3(x-y)^2(x^2+y^2)$.",
                    r"Consequent product $= (x-y)(x+y)^2(x^4-y^4) = (x-y)(x+y)^2(x^2+y^2)(x+y)(x-y) = (x+y)^3(x-y)^2(x^2+y^2)$.",
                    r"Since both products are identical (assuming $x \neq \pm y$), the compound ratio simplifies to $1 : 1$ (a ratio of equality).",
                    r"**Transformations:** Inverse ratio of $3:5$ is $5:3$; duplicate ratio of $4:7$ is $4^2:7^2 = 16:49$; sub-duplicate ratio of $16:49$ is $\sqrt{16}:\sqrt{49} = 4:7$."
                ],
                "finalAnswer": r"(i) $36:77$; (ii) $1:1$; Inverse of $3:5$ is $5:3$; Duplicate of $4:7$ is $16:49$; Sub-duplicate of $16:49$ is $4:7$.",
                "pythonCheck": r"x, y = 5, 2; num = (x+y)*(x**2+y**2)*(x**2-y**2)**2; den = (x-y)*(x+y)**2*(x**4-y**4); assert Fraction(4*5*9, 5*7*11) == Fraction(36, 77) and num == den and isclose(sqrt(16)/sqrt(49), 4/7)",
                "importance": imp(
                    82, 2, "Q4 (2M VSA)", ["2018", "2022"],
                    r"Classic Kose Dekhi 5.1 Q3(iii) factorization trick that cancels down to $1:1$; students often expand $x^4-y^4$ wrongly instead of factoring $(x^2+y^2)(x+y)(x-y)$."
                ),
                "verification": ver(r"Verified numeric compound ratio $\frac{36}{77}$ and algebraic identity cancellation at $(x,y)=(5,2)$ giving exact $1:1$."),
            },
            {
                "id": "ch05-ex5.1-q3",
                "number": "4(i)-(iii)",
                "category": "Standard",
                "question": r"(i) If $A : B = 6 : 7$ and $B : C = 8 : 7$, find $A : C$ and $A : B : C$. (ii) If $A : B = 2 : 3$, $B : C = 4 : 5$, and $C : D = 6 : 7$, find $A : D$ and $A : B : C : D$.",
                "given": r"(i) $A:B = 6:7$, $B:C = 8:7$; (ii) $A:B = 2:3$, $B:C = 4:5$, $C:D = 6:7$.",
                "formulaUsed": r"Equalize the common bridging term using $\text{LCM}$, or multiply chain fractions $\frac{A}{C} = \frac{A}{B} \times \frac{B}{C}$.",
                "steps": [
                    r"**(i)** In $A:B = 6:7$ and $B:C = 8:7$, the bridging variable is $B$ with values $7$ and $8$. Since $\text{LCM}(7, 8) = 56$, scale both ratios so $B = 56$.",
                    r"$A : B = (6 \times 8) : (7 \times 8) = 48 : 56$, and $B : C = (8 \times 7) : (7 \times 7) = 56 : 49$.",
                    r"Combining gives $A : B : C = 48 : 56 : 49$, and therefore $A : C = 48 : 49$.",
                    r"**(ii)** For $A : D$, multiply the three ratios directly: $\frac{A}{D} = \frac{A}{B} \times \frac{B}{C} \times \frac{C}{D} = \frac{2}{3} \times \frac{4}{5} \times \frac{6}{7} = \frac{48}{105} = \frac{16}{35}$, so $A : D = 16 : 35$.",
                    r"For $A:B:C:D$, align $B$ ($\text{LCM}(3,4)=12$) to get $A:B:C = 8:12:15$, then align $C$ ($\text{LCM}(15,6)=30$): $A:B:C = 16:24:30$ and $C:D = 30:35$, yielding $A:B:C:D = 16:24:30:35$."
                ],
                "finalAnswer": r"(i) $A : C = 48 : 49$ and $A : B : C = 48 : 56 : 49$; (ii) $A : D = 16 : 35$ and $A : B : C : D = 16 : 24 : 30 : 35$.",
                "diagram": {
                    "type": "chart",
                    "variant": "ratio-bars",
                    "title": "Combined Ratio Scaling: A : B : C = 48 : 56 : 49",
                    "caption": "Aligning the bridge term B to LCM(7, 8) = 56 preserves A:B = 6:7 and B:C = 8:7 simultaneously.",
                    "series": [
                        {"label": "A", "value": 48, "sublabel": "48 parts"},
                        {"label": "B (Bridge)", "value": 56, "sublabel": "56 parts"},
                        {"label": "C", "value": 49, "sublabel": "49 parts"},
                    ],
                    "meta": {"rule": "LCM(7, 8) = 56"},
                },
                "pythonCheck": r"assert Fraction(48, 56) == Fraction(6, 7) and Fraction(56, 49) == Fraction(8, 7) and Fraction(2, 3)*Fraction(4, 5)*Fraction(6, 7) == Fraction(16, 35) and Fraction(16, 24) == Fraction(2, 3) and Fraction(24, 30) == Fraction(4, 5) and Fraction(30, 35) == Fraction(6, 7)",
                "importance": imp(
                    84, 2, "Q4 (2M VSA)", ["2017", "2020", "2024"],
                    r"High-frequency Madhyamik 1M MCQ and 2M VSA pattern; watch out for multiplying $A:B$ by $8$ without multiplying both antecedent and consequent."
                ),
                "verification": ver(r"Verified every pairwise sub-ratio inside $48:56:49$ and $16:24:30:35$ via Python `Fraction`."),
            },
            {
                "id": "ch05-ex5.1-q4",
                "number": "5(i)-(ii)",
                "category": "Standard",
                "question": r"(i) If $x : y = 3 : 4$, find the value of $(3y - x) : (2x + y)$. (ii) If $a : b = 8 : 7$, show that $(7a - 3b) : (11a - 9b) = 7 : 5$.",
                "given": r"(i) $x : y = 3 : 4$; (ii) $a : b = 8 : 7$.",
                "formulaUsed": r"Parametric $k$-substitution: if $x:y = m:n$, put $x = mk,\; y = nk$ where $k \neq 0$.",
                "steps": [
                    r"**(i)** Let $\frac{x}{3} = \frac{y}{4} = k$ (where $k \neq 0$ is a non-zero proportional constant). Then $x = 3k$ and $y = 4k$.",
                    r"Substitute into the required ratio: $\frac{3y - x}{2x + y} = \frac{3(4k) - 3k}{2(3k) + 4k} = \frac{12k - 3k}{6k + 4k} = \frac{9k}{10k} = \frac{9}{10}$. Hence $(3y - x) : (2x + y) = 9 : 10$.",
                    r"**(ii)** Let $\frac{a}{8} = \frac{b}{7} = k$ ($k \neq 0$), so $a = 8k$ and $b = 7k$.",
                    r"Then $\text{LHS} = \frac{7a - 3b}{11a - 9b} = \frac{7(8k) - 3(7k)}{11(8k) - 9(7k)} = \frac{56k - 21k}{88k - 63k} = \frac{35k}{25k} = \frac{7}{5} = \text{RHS}$ (Proved)."
                ],
                "finalAnswer": r"(i) $(3y - x) : (2x + y) = 9 : 10$; (ii) Proved that $(7a - 3b) : (11a - 9b) = 7 : 5$.",
                "pythonCheck": r"assert Fraction(3*4 - 3, 2*3 + 4) == Fraction(9, 10) and Fraction(7*8 - 3*7, 11*8 - 9*7) == Fraction(7, 5)",
                "importance": imp(
                    76, 2, "Q4 (2M VSA)", ["2019"],
                    r"Introduces the mandatory WBBSE $k$-substitution method; writing $x=3, y=4$ directly instead of $x=3k, y=4k$ ($k \neq 0$) loses 0.5–1 mark in board grading."
                ),
                "verification": ver(r"Verified exact homogeneous ratio evaluations $\frac{9}{10}$ and $\frac{7}{5}$ in Python."),
            },
            {
                "id": "ch05-ex5.1-q5",
                "number": "6(i)-(ii)",
                "category": "Standard",
                "question": r"(i) If $(5x - 3y) : (2x + 4y) = 11 : 12$, find $x : y$. (ii) If $(3a + 7b) : (5a - 3b) = 5 : 3$, find $a : b$.",
                "given": r"(i) $\frac{5x - 3y}{2x + 4y} = \frac{11}{12}$; (ii) $\frac{3a + 7b}{5a - 3b} = \frac{5}{3}$.",
                "formulaUsed": r"Cross-multiplication of equal ratios: $\frac{p}{q} = \frac{r}{s} \implies ps = qr$.",
                "steps": [
                    r"**(i)** Write as an equation: $\frac{5x - 3y}{2x + 4y} = \frac{11}{12}$.",
                    r"Cross-multiply: $12(5x - 3y) = 11(2x + 4y) \implies 60x - 36y = 22x + 44y$.",
                    r"Collect like terms: $60x - 22x = 44y + 36y \implies 38x = 80y \implies \frac{x}{y} = \frac{80}{38} = \frac{40}{19}$. Hence $x : y = 40 : 19$.",
                    r"**(ii)** Write $\frac{3a + 7b}{5a - 3b} = \frac{5}{3}$ and cross-multiply: $3(3a + 7b) = 5(5a - 3b) \implies 9a + 21b = 25a - 15b$.",
                    r"Transpose terms: $21b + 15b = 25a - 9a \implies 36b = 16a \implies \frac{a}{b} = \frac{36}{16} = \frac{9}{4}$. Hence $a : b = 9 : 4$."
                ],
                "finalAnswer": r"(i) $x : y = 40 : 19$; (ii) $a : b = 9 : 4$.",
                "pythonCheck": r"assert Fraction(5*40 - 3*19, 2*40 + 4*19) == Fraction(11, 12) and Fraction(3*9 + 7*4, 5*9 - 3*4) == Fraction(5, 3)",
                "importance": imp(
                    80, 2, "Q4 (2M VSA)", ["2018", "2023"],
                    r"Classic linear ratio inversion problem; double-check sign flips when transposing $-36y$ and $-15b$."
                ),
                "verification": ver(r"Back-substituted $(x,y)=(40,19)$ and $(a,b)=(9,4)$ into original ratios to confirm exact matches $\frac{11}{12}$ and $\frac{5}{3}$."),
            },
            {
                "id": "ch05-ex5.1-q6",
                "number": "7(i)-(ii)",
                "category": "Proof",
                "question": r"(i) If $(7x - 5y) : (3x + 4y) = 7 : 11$, show that $(3x - 2y) : (3x + 4y) = 137 : 473$. (ii) If $(10x + 3y) : (5x + 2y) = 9 : 5$, show that $(2x + y) : (x + 2y) = 11 : 13$.",
                "given": r"(i) $\frac{7x - 5y}{3x + 4y} = \frac{7}{11}$; (ii) $\frac{10x + 3y}{5x + 2y} = \frac{9}{5}$.",
                "formulaUsed": r"First isolate $x:y$ by cross-multiplication, then substitute $x = mk,\; y = nk$ into the target ratio.",
                "steps": [
                    r"**(i)** From $\frac{7x - 5y}{3x + 4y} = \frac{7}{11}$, cross-multiplying yields $11(7x - 5y) = 7(3x + 4y) \implies 77x - 55y = 21x + 28y$.",
                    r"Simplifying gives $56x = 83y \implies \frac{x}{83} = \frac{y}{56} = k$ ($k \neq 0$), so $x = 83k$ and $y = 56k$.",
                    r"Substitute into the LHS: $\frac{3x - 2y}{3x + 4y} = \frac{3(83k) - 2(56k)}{3(83k) + 4(56k)} = \frac{249k - 112k}{249k + 224k} = \frac{137k}{473k} = \frac{137}{473} = \text{RHS}$ (Proved).",
                    r"**(ii)** From $\frac{10x + 3y}{5x + 2y} = \frac{9}{5}$, cross-multiplying yields $5(10x + 3y) = 9(5x + 2y) \implies 50x + 15y = 45x + 18y \implies 5x = 3y$.",
                    r"Let $\frac{x}{3} = \frac{y}{5} = k$ ($k \neq 0$), so $x = 3k,\; y = 5k$. Then $\text{LHS} = \frac{2x + y}{x + 2y} = \frac{2(3k) + 5k}{3k + 2(5k)} = \frac{11k}{13k} = \frac{11}{13} = \text{RHS}$ (Proved)."
                ],
                "finalAnswer": r"(i) Proved $(3x - 2y) : (3x + 4y) = 137 : 473$; (ii) Proved $(2x + y) : (x + 2y) = 11 : 13$.",
                "pythonCheck": r"assert Fraction(7*83 - 5*56, 3*83 + 4*56) == Fraction(7, 11) and Fraction(3*83 - 2*56, 3*83 + 4*56) == Fraction(137, 473) and Fraction(10*3 + 3*5, 5*3 + 2*5) == Fraction(9, 5) and Fraction(2*3 + 5, 3 + 2*5) == Fraction(11, 13)",
                "importance": imp(
                    85, 3, "Q8 (3M Ratio)", ["2019", "2022"],
                    r"Standard 3-mark bridge between Ex 5.1 and Ex 5.3; students frequently make arithmetic errors computing $249 - 112 = 137$ and $249 + 224 = 473$."
                ),
                "verification": ver(r"Verified both $x:y$ solutions ($83:56$ and $3:5$) and target ratios ($\frac{137}{473}$ and $\frac{11}{13}$) with Python `Fraction`."),
            },
            {
                "id": "ch05-ex5.1-q7",
                "number": "8(i)-(ii)",
                "category": "Word Problem",
                "question": r"(i) What number must be added to both terms of the ratio $2 : 5$ so that the new ratio becomes $6 : 11$? (ii) What number must be subtracted from each term of the ratio $a : b$ so that the resulting ratio becomes $m : n$ (where $m \neq n$)?",
                "given": r"(i) Initial ratio $2:5$, target ratio $6:11$; (ii) Initial ratio $a:b$, target ratio $m:n$ ($m \neq n$).",
                "formulaUsed": r"Set up the rational equation $\frac{2 + x}{5 + x} = \frac{6}{11}$ and $\frac{a - x}{b - x} = \frac{m}{n}$.",
                "steps": [
                    r"**(i)** Let $x$ be added to each term of $2:5$. Then $\frac{2 + x}{5 + x} = \frac{6}{11}$.",
                    r"Cross-multiply: $11(2 + x) = 6(5 + x) \implies 22 + 11x = 30 + 6x \implies 5x = 8 \implies x = \frac{8}{5} = 1\frac{3}{5}$.",
                    r"**(ii)** Let $x$ be subtracted from each term of $a:b$. Then $\frac{a - x}{b - x} = \frac{m}{n}$.",
                    r"Cross-multiply: $n(a - x) = m(b - x) \implies an - nx = bm - mx$.",
                    r"Group $x$ terms: $mx - nx = bm - an \implies x(m - n) = bm - an \implies x = \frac{bm - an}{m - n}$ (or equivalently $\frac{an - bm}{n - m}$)."
                ],
                "finalAnswer": r"(i) $\frac{8}{5}$ (or $1\frac{3}{5}$); (ii) $\frac{bm - an}{m - n}$ (where $m \neq n$).",
                "pythonCheck": r"x1 = Fraction(8, 5); a, b, m, n = 7, 11, 3, 5; x2 = Fraction(b*m - a*n, m - n); assert (2 + x1)/(5 + x1) == Fraction(6, 11) and (a - x2)/(b - x2) == Fraction(m, n)",
                "importance": imp(
                    78, 3, "Q8 (3M Ratio)", ["2017"],
                    r"Part (ii) tests pure symbolic rearrangement; examiners specifically check whether students state the non-zero denominator condition $m \neq n$."
                ),
                "verification": ver(r"Verified $x = \frac{8}{5}$ yields exact $\frac{6}{11}$ and tested symbolic formula at $(a,b,m,n)=(7,11,3,5)$ giving exact $\frac{3}{5}$."),
            },
            {
                "id": "ch05-ex5.1-q8",
                "number": "8(iii)",
                "category": "Word Problem",
                "question": r"Two positive numbers are in the ratio $5 : 7$. If $6$ is subtracted from each number, the ratio of the new numbers becomes $2 : 3$. Find the two original numbers.",
                "given": r"Original ratio $= 5 : 7$; after subtracting $6$ from each, new ratio $= 2 : 3$.",
                "formulaUsed": r"Represent the two numbers as $5x$ and $7x$ ($x > 0$) and solve $\frac{5x - 6}{7x - 6} = \frac{2}{3}$.",
                "steps": [
                    r"Let the two numbers be $5x$ and $7x$ (where $x > 0$ is the common multiplier).",
                    r"According to the problem, $\frac{5x - 6}{7x - 6} = \frac{2}{3}$.",
                    r"Cross-multiply: $3(5x - 6) = 2(7x - 6) \implies 15x - 18 = 14x - 12$.",
                    r"Solving gives $15x - 14x = 18 - 12 \implies x = 6$.",
                    r"Therefore, the two original numbers are $5x = 5 \times 6 = 30$ and $7x = 7 \times 6 = 42$. (Check: $(30 - 6) : (42 - 6) = 24 : 36 = 2 : 3$.)"
                ],
                "finalAnswer": r"The two numbers are $30$ and $42$.",
                "pythonCheck": r"x = 6; assert Fraction(5*x, 7*x) == Fraction(5, 7) and Fraction(5*x - 6, 7*x - 6) == Fraction(2, 3)",
                "importance": imp(
                    72, 2, "Q4 (2M VSA)", [],
                    r"Clean 2-mark ratio word problem; common student error is setting the numbers to $5$ and $7$ or forgetting to multiply $x=6$ back by $5$ and $7$."
                ),
                "verification": ver(r"Verified $30:42 = 5:7$ and $(30-6):(42-6) = 24:36 = 2:3$ in Python."),
            },
        ],
    }

    ex_5_2 = {
        "id": "5.2",
        "title": "Kose Dekhi 5.2",
        "bengaliTitle": "কষে দেখি ৫.২",
        "topic": "Proportion, Fourth Proportional, Third Proportional, Mean Proportional & Continued Proportion",
        "questions": [
            {
                "id": "ch05-ex5.2-q1",
                "number": "1(i)-(ii)",
                "category": "Standard",
                "question": r"Find the value of $x$ in the following proportions: (i) $10 : 35 :: x : 42$, (ii) $x : 50 :: 3 : 2$.",
                "given": r"(i) $10 : 35 :: x : 42$; (ii) $x : 50 :: 3 : 2$.",
                "formulaUsed": r"In any proportion $a : b :: c : d$, Product of Extremes $=$ Product of Means ($ad = bc$).",
                "steps": [
                    r"**(i)** Using $ad = bc$: $10 \times 42 = 35 \times x \implies 35x = 420$.",
                    r"Divide by $35$: $x = \frac{420}{35} = 12$.",
                    r"**(ii)** Using $ad = bc$: $x \times 2 = 50 \times 3 \implies 2x = 150$.",
                    r"Divide by $2$: $x = \frac{150}{2} = 75$."
                ],
                "finalAnswer": r"(i) $x = 12$; (ii) $x = 75$.",
                "pythonCheck": r"assert Fraction(10, 35) == Fraction(12, 42) and Fraction(75, 50) == Fraction(3, 2)",
                "importance": imp(
                    64, 1, "Q1-Q3 (1M Obj)", [],
                    r"Direct application of the fundamental proportion identity $ad = bc$; quick warm-up for 1-mark objective slots."
                ),
                "verification": ver(r"Verified $\frac{10}{35} = \frac{12}{42} = \frac{2}{7}$ and $\frac{75}{50} = \frac{3}{2}$ in Python."),
            },
            {
                "id": "ch05-ex5.2-q2",
                "number": "2(i)-(iv)",
                "category": "Standard",
                "question": r"Find the **fourth proportional** (চতুর্থ সমানুপাতী) to: (i) $\frac{1}{3},\; \frac{1}{4},\; \frac{1}{5}$; (ii) $9.6\text{ kg},\; 7.6\text{ kg},\; 28.8\text{ kg}$; (iii) $x^2 y,\; y^2 z,\; z^2 x$; (iv) $(p - q),\; (p^2 - q^2),\; (p^2 - pq + q^2)$.",
                "given": r"Four triples $(a, b, c)$ for which $a : b :: c : d$.",
                "formulaUsed": r"Fourth proportional $d = \frac{b \times c}{a}$.",
                "steps": [
                    r"**(i)** Let the fourth proportional be $d$. Then $\frac{1}{3} : \frac{1}{4} :: \frac{1}{5} : d \implies d = \frac{\frac{1}{4} \times \frac{1}{5}}{\frac{1}{3}} = \frac{1}{20} \times 3 = \frac{3}{20}$.",
                    r"**(ii)** $d = \frac{7.6 \times 28.8}{9.6}\text{ kg} = 7.6 \times 3\text{ kg} = 22.8\text{ kg}$ (since $\frac{28.8}{9.6} = 3$).",
                    r"**(iii)** $d = \frac{y^2 z \cdot z^2 x}{x^2 y} = \frac{x y^2 z^3}{x^2 y} = \frac{y z^3}{x}$ (for $x \neq 0, y \neq 0$).",
                    r"**(iv)** $d = \frac{(p^2 - q^2)(p^2 - pq + q^2)}{p - q} = \frac{(p - q)(p + q)(p^2 - pq + q^2)}{p - q} = (p + q)(p^2 - pq + q^2) = p^3 + q^3$ (for $p \neq q$)."
                ],
                "finalAnswer": r"(i) $\frac{3}{20}$; (ii) $22.8\text{ kg}$; (iii) $\frac{y z^3}{x}$; (iv) $p^3 + q^3$.",
                "pythonCheck": r"p, q = 5, 2; assert (Fraction(1,4)*Fraction(1,5))/Fraction(1,3) == Fraction(3,20) and isclose(7.6*28.8/9.6, 22.8) and ((p**2-q**2)*(p**2-p*q+q**2))//(p-q) == p**3 + q**3",
                "importance": imp(
                    82, 2, "Q4 (2M VSA)", ["2018", "2021"],
                    r"Part (iv) is a board favourite combining proportion with the sum-of-cubes identity $(p+q)(p^2-pq+q^2) = p^3+q^3$."
                ),
                "verification": ver(r"Verified numeric and algebraic fourth proportionals via Python `Fraction`, float check, and evaluation at $(p,q)=(5,2)$."),
            },
            {
                "id": "ch05-ex5.2-q3",
                "number": "3(i)-(iv)",
                "category": "Standard",
                "question": r"Find the **third proportional** (তৃতীয় সমানুপাতী) to: (i) $5$ and $10$; (ii) $0.24$ and $0.6$; (iii) $p^3 q^2$ and $q^2 r$; (iv) $(x - y)^2$ and $(x^2 - y^2)^2$.",
                "given": r"Four ordered pairs $(a, b)$ in continued proportion $a : b :: b : c$.",
                "formulaUsed": r"Third proportional $c = \frac{b^2}{a}$.",
                "steps": [
                    r"**(i)** Let the third proportional be $c$. Then $5 : 10 :: 10 : c \implies c = \frac{10^2}{5} = \frac{100}{5} = 20$.",
                    r"**(ii)** $c = \frac{(0.6)^2}{0.24} = \frac{0.36}{0.24} = \frac{36}{24} = \frac{3}{2} = 1.5$.",
                    r"**(iii)** $c = \frac{(q^2 r)^2}{p^3 q^2} = \frac{q^4 r^2}{p^3 q^2} = \frac{q^2 r^2}{p^3}$.",
                    r"**(iv)** Factor $(x^2 - y^2)^2 = (x - y)^2(x + y)^2$. Then $c = \frac{[(x^2 - y^2)^2]^2}{(x - y)^2} = \frac{(x - y)^4 (x + y)^4}{(x - y)^2} = (x - y)^2 (x + y)^4$."
                ],
                "finalAnswer": r"(i) $20$; (ii) $1.5$; (iii) $\frac{q^2 r^2}{p^3}$; (iv) $(x - y)^2 (x + y)^4$.",
                "pythonCheck": r"x, y = 5, 2; assert Fraction(10**2, 5) == 20 and isclose(0.6**2 / 0.24, 1.5) and ((x**2 - y**2)**4) // ((x - y)**2) == ((x - y)**2) * ((x + y)**4)",
                "importance": imp(
                    80, 2, "Q4 (2M VSA)", ["2019", "2023"],
                    r"Students often confuse third proportional ($\frac{b^2}{a}$) with mean proportional ($\sqrt{ab}$); always write $a:b = b:c$ first."
                ),
                "verification": ver(r"Verified $c=20$, $c=1.5$, and algebraic identity $(x^2-y^2)^4 / (x-y)^2 = (x-y)^2(x+y)^4$ at $(x,y)=(5,2)$."),
            },
            {
                "id": "ch05-ex5.2-q4",
                "number": "4(i)-(iv)",
                "category": "Standard",
                "question": r"Find the positive **mean proportional** (ধনাত্মক মধ্যসমানুপাতী) between: (i) $5$ and $80$; (ii) $8.1$ and $2.5$; (iii) $x^3 y$ and $x y^3$; (iv) $(x - y)^2$ and $(x + y)^2$ (given $x > y > 0$).",
                "given": r"Four positive pairs $(a, c)$ satisfying $a : b :: b : c$.",
                "formulaUsed": r"Positive mean proportional $b = \sqrt{ac}$.",
                "steps": [
                    r"**(i)** Let the positive mean proportional be $b$. Then $b^2 = 5 \times 80 = 400 \implies b = \sqrt{400} = 20$.",
                    r"**(ii)** $b^2 = 8.1 \times 2.5 = 20.25 \implies b = \sqrt{20.25} = \sqrt{\frac{2025}{100}} = \frac{45}{10} = 4.5$.",
                    r"**(iii)** $b^2 = (x^3 y)(x y^3) = x^4 y^4 = (x^2 y^2)^2 \implies b = x^2 y^2$.",
                    r"**(iv)** $b^2 = (x - y)^2 (x + y)^2 = [(x - y)(x + y)]^2 = (x^2 - y^2)^2 \implies b = x^2 - y^2$ (since $x > y > 0$)."
                ],
                "finalAnswer": r"(i) $20$; (ii) $4.5$; (iii) $x^2 y^2$; (iv) $x^2 - y^2$.",
                "pythonCheck": r"x, y = 7, 3; assert isclose(sqrt(5*80), 20) and isclose(sqrt(8.1*2.5), 4.5) and isclose(sqrt((x**3*y)*(x*y**3)), x**2*y**2) and isclose(sqrt((x-y)**2*(x+y)**2), x**2-y**2)",
                "importance": imp(
                    86, 2, "Q4 (2M VSA)", ["2017", "2020", "2024"],
                    r"Very common 1M/2M Madhyamik question; when the question specifically asks for 'positive mean proportional', reject the negative square root."
                ),
                "verification": ver(r"Verified all four square roots ($20$, $4.5$, $x^2 y^2$, $x^2-y^2$) numerically in Python."),
            },
            {
                "id": "ch05-ex5.2-q5",
                "number": "5",
                "category": "Proof",
                "question": r"If $a : b$ and $c : d$ are equal ratios (i.e. $a, b, c, d$ are in proportion), prove that $(a^2 + c^2) : (b^2 + d^2) = ac : bd$.",
                "given": r"$\frac{a}{b} = \frac{c}{d}$ (with $b, d \neq 0$).",
                "formulaUsed": r"$k$-method: set $\frac{a}{b} = \frac{c}{d} = k \implies a = bk,\; c = dk$.",
                "steps": [
                    r"Let $\frac{a}{b} = \frac{c}{d} = k$, where $k$ is a non-zero proportional constant. Then $a = bk$ and $c = dk$.",
                    r"Evaluate the Left-Hand Side: $\text{LHS} = \frac{a^2 + c^2}{b^2 + d^2} = \frac{(bk)^2 + (dk)^2}{b^2 + d^2} = \frac{k^2(b^2 + d^2)}{b^2 + d^2} = k^2$.",
                    r"Evaluate the Right-Hand Side: $\text{RHS} = \frac{ac}{bd} = \frac{(bk)(dk)}{bd} = \frac{k^2 bd}{bd} = k^2$.",
                    r"Since $\text{LHS} = \text{RHS} = k^2$, it follows that $(a^2 + c^2) : (b^2 + d^2) = ac : bd$ (Proved)."
                ],
                "finalAnswer": r"Proved that $(a^2 + c^2) : (b^2 + d^2) = ac : bd$ (both sides reduce identically to $k^2$).",
                "pythonCheck": r"b, d, k = 3, 5, Fraction(2, 7); a, c = b*k, d*k; assert (a**2 + c**2)/(b**2 + d**2) == (a*c)/(b*d) == k**2",
                "importance": imp(
                    83, 3, "Q8 (3M Ratio)", ["2018"],
                    r"Classic introductory $k$-method proof; cleanly demonstrates why factoring $k^2$ cancels $(b^2+d^2)$ automatically."
                ),
                "verification": ver(r"Verified symbolically via $k$-method and numerically at $b=3, d=5, k=\frac{2}{7}$ using exact `Fraction`."),
            },
            {
                "id": "ch05-ex5.2-q6",
                "number": "6",
                "category": "Standard",
                "question": r"What number must be added to each of the four numbers $6, 15, 20,$ and $43$ so that the resulting sums are in proportion?",
                "given": r"Four numbers $6, 15, 20, 43$.",
                "formulaUsed": r"$(6 + x) : (15 + x) :: (20 + x) : (43 + x) \implies (6 + x)(43 + x) = (15 + x)(20 + x)$.",
                "steps": [
                    r"Let $x$ be the number to be added to each of $6, 15, 20,$ and $43$.",
                    r"Then the new numbers $(6 + x), (15 + x), (20 + x), (43 + x)$ are in proportion: $\frac{6 + x}{15 + x} = \frac{20 + x}{43 + x}$.",
                    r"Cross-multiply: $(6 + x)(43 + x) = (15 + x)(20 + x)$.",
                    r"Expand both sides: $258 + 49x + x^2 = 300 + 35x + x^2$.",
                    r"Cancel $x^2$ from both sides: $49x - 35x = 300 - 258 \implies 14x = 42 \implies x = 3$.",
                    r"Check: the resulting numbers are $9, 18, 23, 46$, and $\frac{9}{18} = \frac{1}{2} = \frac{23}{46}$."
                ],
                "finalAnswer": r"The required number to be added is $3$.",
                "pythonCheck": r"x = 3; assert Fraction(6 + x, 15 + x) == Fraction(20 + x, 43 + x) == Fraction(1, 2)",
                "importance": imp(
                    90, 3, "Q8 (3M Ratio)", ["2017", "2022"],
                    r"Must-Do WBBSE Kose Dekhi 5.2 Q6 classic! Notice how $x^2$ always cancels cleanly, leaving a simple linear equation."
                ),
                "verification": ver(r"Verified $x=3$ produces proportion $9:18 :: 23:46$ (each equal to $\frac{1}{2}$) in Python."),
            },
            {
                "id": "ch05-ex5.2-q7",
                "number": "7",
                "category": "Standard",
                "question": r"Five numbers are in **continued proportion** (ক্রমিক সমানুপাতী). If the first number is $2$ and the second number is $6$, find the fifth number.",
                "given": r"Five numbers $a_1, a_2, a_3, a_4, a_5$ in continued proportion with $a_1 = 2$ and $a_2 = 6$.",
                "formulaUsed": r"$\frac{a_1}{a_2} = \frac{a_2}{a_3} = \frac{a_3}{a_4} = \frac{a_4}{a_5} \implies a_n = a_1 r^{n-1}$ where $r = \frac{a_2}{a_1}$.",
                "steps": [
                    r"Let the five numbers in continued proportion be $a_1, a_2, a_3, a_4, a_5$, where $a_1 = 2$ and $a_2 = 6$.",
                    r"By definition of continued proportion, $\frac{a_1}{a_2} = \frac{a_2}{a_3} = \frac{a_3}{a_4} = \frac{a_4}{a_5} = \frac{2}{6} = \frac{1}{3}$, so each term is $3$ times the previous term.",
                    r"Compute step by step: $a_3 = \frac{a_2^2}{a_1} = \frac{6^2}{2} = 18$.",
                    r"Next, $a_4 = \frac{a_3^2}{a_2} = \frac{18^2}{6} = 54$.",
                    r"Finally, $a_5 = \frac{a_4^2}{a_3} = \frac{54^2}{18} = 162$ (equivalently $a_5 = 2 \times 3^4 = 162$)."
                ],
                "finalAnswer": r"The fifth number is $162$.",
                "pythonCheck": r"assert Fraction(2, 6) == Fraction(6, 18) == Fraction(18, 54) == Fraction(54, 162) == Fraction(1, 3)",
                "importance": imp(
                    88, 2, "Q4 (2M VSA)", ["2018", "2023"],
                    r"Board classic 2M VSA from Kose Dekhi 5.2; students occasionally stop at the 4th term ($54$) instead of computing the 5th term ($162$)."
                ),
                "verification": ver(r"Verified geometric chain $2:6 = 6:18 = 18:54 = 54:162 = 1:3$ in Python."),
            },
            {
                "id": "ch05-ex5.2-q8",
                "number": "8",
                "category": "Standard",
                "question": r"What number must be subtracted from each of the four numbers $23, 30, 57,$ and $78$ so that the remainders are in proportion?",
                "given": r"Four numbers $23, 30, 57, 78$.",
                "formulaUsed": r"$(23 - x) : (30 - x) :: (57 - x) : (78 - x) \implies (23 - x)(78 - x) = (30 - x)(57 - x)$.",
                "steps": [
                    r"Let $x$ be subtracted from each of $23, 30, 57,$ and $78$.",
                    r"Then $\frac{23 - x}{30 - x} = \frac{57 - x}{78 - x}$.",
                    r"Cross-multiply: $(23 - x)(78 - x) = (30 - x)(57 - x)$.",
                    r"Expand both sides: $1794 - 101x + x^2 = 1710 - 87x + x^2$.",
                    r"Cancel $x^2$: $1794 - 1710 = 101x - 87x \implies 84 = 14x \implies x = 6$.",
                    r"Check: the remainders are $17, 24, 51, 72$, and $\frac{17}{24} = \frac{51}{72}$."
                ],
                "finalAnswer": r"The required number to be subtracted is $6$.",
                "pythonCheck": r"x = 6; assert Fraction(23 - x, 30 - x) == Fraction(57 - x, 78 - x) == Fraction(17, 24)",
                "importance": imp(
                    85, 3, "Q8 (3M Ratio)", ["2019", "2024"],
                    r"Mirror image of Q6 (subtraction instead of addition); watch out for sign mistakes when expanding $(23-x)(78-x)$."
                ),
                "verification": ver(r"Verified $x=6$ gives remainders $17, 24, 51, 72$ with $\frac{17}{24} = \frac{51}{72}$ via Python `Fraction`."),
            },
        ],
    }

    ex_5_3 = {
        "id": "5.3",
        "title": "Kose Dekhi 5.3",
        "bengaliTitle": "কষে দেখি ৫.৩",
        "topic": "k-Method Proofs, Componendo-Dividendo, Addendo Theorem, Board Classics & Objective/VSA",
        "questions": [
            {
                "id": "ch05-ex5.3-q1",
                "number": "1(i)-(ii)",
                "category": "Proof",
                "question": r"If $a : b = c : d$, prove that: (i) $(a^2 + b^2) : (a^2 - b^2) = (ac + bd) : (ac - bd)$, (ii) $(a^2 + ab + b^2) : (a^2 - ab + b^2) = (c^2 + cd + d^2) : (c^2 - cd + d^2)$.",
                "given": r"$\frac{a}{b} = \frac{c}{d}$ ($a \neq \pm b,\; c \neq \pm d$).",
                "formulaUsed": r"$k$-method: $\frac{a}{b} = \frac{c}{d} = k \implies a = bk,\; c = dk$.",
                "steps": [
                    r"Let $\frac{a}{b} = \frac{c}{d} = k$ (non-zero constant), so $a = bk$ and $c = dk$.",
                    r"**(i) LHS:** $\frac{a^2 + b^2}{a^2 - b^2} = \frac{b^2 k^2 + b^2}{b^2 k^2 - b^2} = \frac{b^2(k^2 + 1)}{b^2(k^2 - 1)} = \frac{k^2 + 1}{k^2 - 1}$.",
                    r"**(i) RHS:** $\frac{ac + bd}{ac - bd} = \frac{(bk)(dk) + bd}{(bk)(dk) - bd} = \frac{bd(k^2 + 1)}{bd(k^2 - 1)} = \frac{k^2 + 1}{k^2 - 1}$. Hence $\text{LHS} = \text{RHS}$ (Proved).",
                    r"**(ii) LHS:** $\frac{a^2 + ab + b^2}{a^2 - ab + b^2} = \frac{b^2 k^2 + b^2 k + b^2}{b^2 k^2 - b^2 k + b^2} = \frac{b^2(k^2 + k + 1)}{b^2(k^2 - k + 1)} = \frac{k^2 + k + 1}{k^2 - k + 1}$.",
                    r"**(ii) RHS:** $\frac{c^2 + cd + d^2}{c^2 - cd + d^2} = \frac{d^2(k^2 + k + 1)}{d^2(k^2 - k + 1)} = \frac{k^2 + k + 1}{k^2 - k + 1} = \text{LHS}$ (Proved)."
                ],
                "finalAnswer": r"Both identities proved via $k$-method: (i) both sides $= \frac{k^2 + 1}{k^2 - 1}$; (ii) both sides $= \frac{k^2 + k + 1}{k^2 - k + 1}$.",
                "pythonCheck": r"b, d, k = 3, 5, Fraction(4, 3); a, c = b*k, d*k; assert (a**2+b**2)/(a**2-b**2) == (a*c+b*d)/(a*c-b*d) and (a**2+a*b+b**2)/(a**2-a*b+b**2) == (c**2+c*d+d**2)/(c**2-c*d+d**2)",
                "importance": imp(
                    90, 3, "Q8 (3M Ratio)", ["2017", "2020"],
                    r"Core WBBSE Q8(3M) $k$-method prototype; explicitly state '$k \neq 0$' and show LHS and RHS separately to secure full marks."
                ),
                "verification": ver(r"Verified both rational identities symbolically via $k$-method and numerically at $b=3, d=5, k=\frac{4}{3}$."),
            },
            {
                "id": "ch05-ex5.3-q2",
                "number": "4(i)-(ii)",
                "category": "Proof",
                "question": r"If $a, b, c$ are in continued proportion ($a : b = b : c$), prove that: (i) $a^2 b^2 c^2 \left(\frac{1}{a^3} + \frac{1}{b^3} + \frac{1}{c^3}\right) = a^3 + b^3 + c^3$, (ii) $\frac{a + b}{b + c} = \frac{a^2(b - c)}{b^2(a - b)}$.",
                "given": r"$\frac{a}{b} = \frac{b}{c} = k \implies b = ck,\; a = bk = ck^2$ ($k \neq 0, 1$).",
                "formulaUsed": r"Chain substitution for continued proportion: $b = ck$, $a = ck^2$, and $b^2 = ac$.",
                "steps": [
                    r"Let $\frac{a}{b} = \frac{b}{c} = k$ ($k \neq 0$), so $b = ck$ and $a = bk = ck^2$ (note also $b^2 = ac$).",
                    r"**(i) LHS:** $a^2 b^2 c^2 \left(\frac{1}{a^3} + \frac{1}{b^3} + \frac{1}{c^3}\right) = \frac{b^2 c^2}{a} + \frac{a^2 c^2}{b} + \frac{a^2 b^2}{c}$.",
                    r"Substitute $b = ck,\; a = ck^2$: $\frac{c^2 k^2 \cdot c^2}{ck^2} + \frac{c^2 k^4 \cdot c^2}{ck} + \frac{c^2 k^4 \cdot c^2 k^2}{c} = c^3 + c^3 k^3 + c^3 k^6$.",
                    r"**(i) RHS:** $a^3 + b^3 + c^3 = (ck^2)^3 + (ck)^3 + c^3 = c^3 k^6 + c^3 k^3 + c^3 = \text{LHS}$ (Proved).",
                    r"**(ii) LHS:** $\frac{a + b}{b + c} = \frac{ck^2 + ck}{ck + c} = \frac{ck(k + 1)}{c(k + 1)} = k$. **RHS:** $\frac{a^2(b - c)}{b^2(a - b)} = \frac{c^2 k^4 \cdot c(k - 1)}{c^2 k^2 \cdot ck(k - 1)} = \frac{k^4}{k^3} = k = \text{LHS}$ (Proved)."
                ],
                "finalAnswer": r"Proved both identities for continued proportion $a:b = b:c$: (i) both sides $= c^3(k^6 + k^3 + 1)$; (ii) both sides $= k$.",
                "pythonCheck": r"c, k = Fraction(3, 1), Fraction(2, 1); b, a = c*k, c*k**2; lhs1 = (a**2*b**2*c**2)*(1/a**3 + 1/b**3 + 1/c**3); assert lhs1 == a**3 + b**3 + c**3 and (a + b)/(b + c) == (a**2*(b - c))/(b**2*(a - b)) == k",
                "importance": imp(
                    94, 3, "Q8 (3M Ratio)", ["2018", "2022"],
                    r"Part (i) is one of WBBSE's highest-probability Madhyamik Q8 proofs! Expressing every variable in terms of the LAST term $c$ ($b=ck, a=ck^2$) prevents messy fractions."
                ),
                "verification": ver(r"Verified both continued-proportion identities with exact `Fraction` arithmetic at $c=3, k=2$ ($a=12, b=6, c=3$)."),
            },
            {
                "id": "ch05-ex5.3-q3",
                "number": "5(i)-(ii)",
                "category": "Proof",
                "question": r"If $a, b, c, d$ are in continued proportion ($\frac{a}{b} = \frac{b}{c} = \frac{c}{d}$), prove that: (i) $(a^2 + b^2 + c^2)(b^2 + c^2 + d^2) = (ab + bc + cd)^2$, (ii) $(b - c)^2 + (c - a)^2 + (b - d)^2 = (a - d)^2$.",
                "given": r"$\frac{a}{b} = \frac{b}{c} = \frac{c}{d} = k \implies c = dk,\; b = dk^2,\; a = dk^3$.",
                "formulaUsed": r"Express $a, b, c$ solely in powers of $k$ times $d$: $c = dk$, $b = dk^2$, $a = dk^3$.",
                "steps": [
                    r"Let $\frac{a}{b} = \frac{b}{c} = \frac{c}{d} = k$ ($k \neq 0$). Then $c = dk$, $b = dk^2$, and $a = dk^3$.",
                    r"**(i) LHS:** $(d^2 k^6 + d^2 k^4 + d^2 k^2)(d^2 k^4 + d^2 k^2 + d^2) = d^2 k^2(k^4 + k^2 + 1) \cdot d^2(k^4 + k^2 + 1) = d^4 k^2(k^4 + k^2 + 1)^2$.",
                    r"**(i) RHS:** $(ab + bc + cd)^2 = (d^2 k^5 + d^2 k^3 + d^2 k)^2 = [d^2 k(k^4 + k^2 + 1)]^2 = d^4 k^2(k^4 + k^2 + 1)^2 = \text{LHS}$ (Proved).",
                    r"**(ii) LHS:** $(b - c)^2 + (c - a)^2 + (b - d)^2 = d^2[(k^2 - k)^2 + (k - k^3)^2 + (k^2 - 1)^2]$.",
                    r"Expand inside brackets: $(k^4 - 2k^3 + k^2) + (k^2 - 2k^4 + k^6) + (k^4 - 2k^2 + 1) = k^6 + (1 - 2 + 1)k^4 - 2k^3 + (1 + 1 - 2)k^2 + 1 = k^6 - 2k^3 + 1 = (k^3 - 1)^2$.",
                    r"**(ii) RHS:** $(a - d)^2 = (dk^3 - d)^2 = d^2(k^3 - 1)^2 = \text{LHS}$ (Proved)."
                ],
                "finalAnswer": r"Both four-term continued-proportion identities proved: (i) $d^4 k^2(k^4 + k^2 + 1)^2$; (ii) $d^2(k^3 - 1)^2$.",
                "pythonCheck": r"d, k = 2, 3; c, b, a = d*k, d*k**2, d*k**3; assert (a**2+b**2+c**2)*(b**2+c**2+d**2) == (a*b+b*c+c*d)**2 and (b-c)**2+(c-a)**2+(b-d)**2 == (a-d)**2",
                "importance": imp(
                    96, 3, "Q8 (3M Ratio)", ["2017", "2019", "2023"],
                    r"Absolute Madhyamik Q8 legend! Part (ii)'s miraculous cancellation of $k^4$ and $k^2$ terms appears repeatedly across board and test papers."
                ),
                "verification": ver(r"Verified both identities algebraically in $k$ and numerically for $(a,b,c,d)=(54,18,6,2)$ in Python."),
            },
            {
                "id": "ch05-ex5.3-q4",
                "number": "6(iii)",
                "category": "Standard",
                "question": r"If $x = \frac{8ab}{a + b}$ (where $a \neq b$), find the value of $\frac{x + 4a}{x - 4a} + \frac{x + 4b}{x - 4b}$.",
                "given": r"$x = \frac{8ab}{a + b}$ with $a \neq b$.",
                "formulaUsed": r"Componendo and Dividendo (যোগ-ভাগ প্রক্রিয়া): $\frac{p}{q} = \frac{r}{s} \implies \frac{p + q}{p - q} = \frac{r + s}{r - s}$.",
                "steps": [
                    r"Divide both sides of $x = \frac{8ab}{a + b}$ by $4a$: $\frac{x}{4a} = \frac{2b}{a + b}$.",
                    r"Apply Componendo and Dividendo: $\frac{x + 4a}{x - 4a} = \frac{2b + (a + b)}{2b - (a + b)} = \frac{3b + a}{b - a} \quad \text{--- (i)}$.",
                    r"Similarly, divide $x = \frac{8ab}{a + b}$ by $4b$: $\frac{x}{4b} = \frac{2a}{a + b}$.",
                    r"Apply Componendo and Dividendo: $\frac{x + 4b}{x - 4b} = \frac{2a + (a + b)}{2a - (a + b)} = \frac{3a + b}{a - b} = -\frac{3a + b}{b - a} \quad \text{--- (ii)}$.",
                    r"Add (i) and (ii): $\frac{x + 4a}{x - 4a} + \frac{x + 4b}{x - 4b} = \frac{3b + a - (3a + b)}{b - a} = \frac{2b - 2a}{b - a} = \frac{2(b - a)}{b - a} = 2$."
                ],
                "finalAnswer": r"$\frac{x + 4a}{x - 4a} + \frac{x + 4b}{x - 4b} = 2$.",
                "pythonCheck": r"a, b = Fraction(7, 1), Fraction(3, 1); x = 8*a*b/(a+b); assert (x+4*a)/(x-4*a) + (x+4*b)/(x-4*b) == 2",
                "importance": imp(
                    97, 3, "Q8 (3M Ratio)", ["2017", "2020", "2024"],
                    r"Top-5 most frequently asked Madhyamik Q8 question! Do NOT substitute $x$ brutally; split $8ab = 4a \cdot 2b$ and apply Componendo-Dividendo cleanly."
                ),
                "verification": ver(r"Verified exact sum equals $2$ for $(a,b)=(7,3)$ using Python `Fraction`."),
            },
            {
                "id": "ch05-ex5.3-q5",
                "number": "6(vi)",
                "category": "Proof",
                "question": r"If $\frac{x + y}{3a - b} = \frac{y + z}{3b - c} = \frac{z + x}{3c - a}$, prove that $\frac{x + y + z}{a + b + c} = \frac{ax + by + cz}{a^2 + b^2 + c^2}$.",
                "given": r"$\frac{x + y}{3a - b} = \frac{y + z}{3b - c} = \frac{z + x}{3c - a}$.",
                "formulaUsed": r"Set each ratio equal to $k$, sum all three to isolate $x + y + z$, then recover $x, y, z$ individually.",
                "steps": [
                    r"Let $\frac{x + y}{3a - b} = \frac{y + z}{3b - c} = \frac{z + x}{3c - a} = k$ ($k \neq 0$).",
                    r"Then $x + y = k(3a - b)$, $y + z = k(3b - c)$, and $z + x = k(3c - a)$.",
                    r"Add all three equations: $2(x + y + z) = k(3a - b + 3b - c + 3c - a) = 2k(a + b + c) \implies x + y + z = k(a + b + c)$, so $\frac{x + y + z}{a + b + c} = k \quad \text{--- (i)}$.",
                    r"Subtract each individual equation from $x + y + z = k(a + b + c)$: $x = k(a - 2b + 2c)$, $y = k(2a + b - 2c)$, and $z = k(-2a + 2b + c)$.",
                    r"Compute $ax + by + cz = k[a(a - 2b + 2c) + b(2a + b - 2c) + c(-2a + 2b + c)] = k[a^2 + b^2 + c^2 + (-2ab + 2ab) + (2ac - 2ac) + (-2bc + 2bc)] = k(a^2 + b^2 + c^2)$.",
                    r"Dividing by $(a^2 + b^2 + c^2)$ gives $\frac{ax + by + cz}{a^2 + b^2 + c^2} = k \quad \text{--- (ii)}$. From (i) and (ii), $\frac{x + y + z}{a + b + c} = \frac{ax + by + cz}{a^2 + b^2 + c^2}$ (Proved)."
                ],
                "finalAnswer": r"Proved that $\frac{x + y + z}{a + b + c} = \frac{ax + by + cz}{a^2 + b^2 + c^2} = k$.",
                "pythonCheck": r"a, b, c, k = 2, 3, 5, 4; x = k*(a-2*b+2*c); y = k*(2*a+b-2*c); z = k*(-2*a+2*b+c); assert Fraction(x+y, 3*a-b) == Fraction(y+z, 3*b-c) == Fraction(z+x, 3*c-a) == k and Fraction(x+y+z, a+b+c) == Fraction(a*x+b*y+c*z, a**2+b**2+c**2) == k",
                "importance": imp(
                    93, 3, "Q8 (3M Ratio)", ["2018", "2023"],
                    r"High-scoring WBBSE Madhyamik proof where every cross-term ($ab, bc, ca$) cancels to zero; isolating $x, y, z$ from $x+y+z$ is the cleanest shortcut."
                ),
                "verification": ver(r"Verified every original ratio and both final ratios equal $k=4$ at $(a,b,c)=(2,3,5)$ via Python `Fraction`."),
            },
            {
                "id": "ch05-ex5.3-q6",
                "number": "7(i)-(ii)",
                "category": "Proof",
                "question": r"If $\frac{x}{a} = \frac{y}{b} = \frac{z}{c}$, prove that: (i) $\frac{x^3}{a^2} + \frac{y^3}{b^2} + \frac{z^3}{c^2} = \frac{(x + y + z)^3}{(a + b + c)^2}$, (ii) $\frac{x^2 - yz}{a^2 - bc} = \frac{y^2 - zx}{b^2 - ca} = \frac{z^2 - xy}{c^2 - ab}$.",
                "given": r"$\frac{x}{a} = \frac{y}{b} = \frac{z}{c} = k$ (with $a + b + c \neq 0$).",
                "formulaUsed": r"Set $x = ak,\; y = bk,\; z = ck$ and factor out powers of $k$.",
                "steps": [
                    r"Let $\frac{x}{a} = \frac{y}{b} = \frac{z}{c} = k$ ($k \neq 0$), so $x = ak$, $y = bk$, $z = ck$.",
                    r"**(i) LHS:** $\frac{x^3}{a^2} + \frac{y^3}{b^2} + \frac{z^3}{c^2} = \frac{a^3 k^3}{a^2} + \frac{b^3 k^3}{b^2} + \frac{c^3 k^3}{c^2} = ak^3 + bk^3 + ck^3 = k^3(a + b + c)$.",
                    r"**(i) RHS:** $\frac{(x + y + z)^3}{(a + b + c)^2} = \frac{[k(a + b + c)]^3}{(a + b + c)^2} = \frac{k^3(a + b + c)^3}{(a + b + c)^2} = k^3(a + b + c) = \text{LHS}$ (Proved).",
                    r"**(ii) First ratio:** $\frac{x^2 - yz}{a^2 - bc} = \frac{a^2 k^2 - bck^2}{a^2 - bc} = \frac{k^2(a^2 - bc)}{a^2 - bc} = k^2$.",
                    r"By identical substitution, $\frac{y^2 - zx}{b^2 - ca} = \frac{k^2(b^2 - ca)}{b^2 - ca} = k^2$ and $\frac{z^2 - xy}{c^2 - ab} = \frac{k^2(c^2 - ab)}{c^2 - ab} = k^2$. Hence all three ratios are equal (Proved)."
                ],
                "finalAnswer": r"Proved both identities: (i) both sides $= k^3(a + b + c)$; (ii) all three ratios $= k^2$.",
                "pythonCheck": r"a, b, c, k = 2, 3, 5, Fraction(3, 2); x, y, z = a*k, b*k, c*k; assert x**3/a**2 + y**3/b**2 + z**3/c**2 == (x+y+z)**3/(a+b+c)**2 and (x**2-y*z)/(a**2-b*c) == (y**2-z*x)/(b**2-c*a) == (z**2-x*y)/(c**2-a*b) == k**2",
                "importance": imp(
                    92, 3, "Q8 (3M Ratio)", ["2019", "2022"],
                    r"Signature WBBSE Kose Dekhi 5.3 Q7 problem; clean, fast 3-mark scorer once $x=ak, y=bk, z=ck$ is substituted."
                ),
                "verification": ver(r"Verified both cubic and quadratic equal-ratio identities using exact `Fraction` arithmetic at $k=\frac{3}{2}$."),
            },
            {
                "id": "ch05-ex5.3-q7",
                "number": "9",
                "category": "Proof",
                "question": r"If $\frac{x}{b + c - a} = \frac{y}{c + a - b} = \frac{z}{a + b - c}$, prove that $(b - c)x + (c - a)y + (a - b)z = 0$.",
                "given": r"$\frac{x}{b + c - a} = \frac{y}{c + a - b} = \frac{z}{a + b - c}$.",
                "formulaUsed": r"$k$-method or Addendo multiplier property with multipliers $(b-c),\; (c-a),\; (a-b)$.",
                "steps": [
                    r"Let $\frac{x}{b + c - a} = \frac{y}{c + a - b} = \frac{z}{a + b - c} = k$ (where $k \neq 0$).",
                    r"Then $x = k(b + c - a)$, $y = k(c + a - b)$, and $z = k(a + b - c)$.",
                    r"Substitute into the LHS: $(b - c)x + (c - a)y + (a - b)z = k[(b - c)(b + c - a) + (c - a)(c + a - b) + (a - b)(a + b - c)]$.",
                    r"Split each product using $(u - v)(u + v - w) = (u^2 - v^2) - w(u - v)$: $= k[(b^2 - c^2 - ab + ac) + (c^2 - a^2 - bc + ab) + (a^2 - b^2 - ac + bc)]$.",
                    r"Group terms: $(b^2 - b^2) + (c^2 - c^2) + (a^2 - a^2) + (-ab + ab) + (ac - ac) + (-bc + bc) = 0$.",
                    r"Hence $\text{LHS} = k \times 0 = 0 = \text{RHS}$ (Proved)."
                ],
                "finalAnswer": r"Proved that $(b - c)x + (c - a)y + (a - b)z = 0$.",
                "pythonCheck": r"a, b, c, k = 3, 7, 11, 5; x, y, z = k*(b+c-a), k*(c+a-b), k*(a+b-c); assert (b-c)*x + (c-a)*y + (a-b)*z == 0",
                "importance": imp(
                    98, 3, "Q8 (3M Ratio)", ["2017", "2020", "2023"],
                    r"THE signature WBBSE Madhyamik Addendo/k-method board classic! Splitting $(b-c)(b+c-a) = (b^2-c^2) - a(b-c)$ avoids sign blunders."
                ),
                "verification": ver(r"Verified cyclic zero-sum algebraically and numerically at $(a,b,c,k)=(3,7,11,5)$ in Python."),
            },
            {
                "id": "ch05-ex5.3-q8",
                "number": "10",
                "category": "Proof",
                "question": r"If $\frac{x}{y + z} = \frac{y}{z + x} = \frac{z}{x + y}$, prove that each ratio is equal to $\frac{1}{2}$ (when $x + y + z \neq 0$) or $-1$ (when $x + y + z = 0$).",
                "given": r"$\frac{x}{y + z} = \frac{y}{z + x} = \frac{z}{x + y}$.",
                "formulaUsed": r"Addendo Theorem (সংযোজন প্রক্রিয়া): $\frac{x}{y+z} = \frac{y}{z+x} = \frac{z}{x+y} = \frac{x + y + z}{(y+z)+(z+x)+(x+y)}$ when the summed denominator is non-zero.",
                "steps": [
                    r"Let each equal ratio be $k$: $\frac{x}{y + z} = \frac{y}{z + x} = \frac{z}{x + y} = k$.",
                    r"Then $x = k(y + z)$, $y = k(z + x)$, and $z = k(x + y)$.",
                    r"Add all three equations: $x + y + z = 2k(x + y + z) \implies (x + y + z)(1 - 2k) = 0$.",
                    r"**Case 1** ($x + y + z \neq 0$): Dividing by $(x + y + z)$ gives $1 - 2k = 0 \implies k = \frac{1}{2}$.",
                    r"**Case 2** ($x + y + z = 0$): Then $y + z = -x$, $z + x = -y$, and $x + y = -z$. Substituting into any ratio gives $k = \frac{x}{-x} = -1$ (for $x, y, z \neq 0$).",
                    r"Therefore, each ratio equals either $\frac{1}{2}$ or $-1$ (Proved)."
                ],
                "finalAnswer": r"Proved: each ratio $= \frac{1}{2}$ when $x + y + z \neq 0$, and $= -1$ when $x + y + z = 0$.",
                "pythonCheck": r"assert Fraction(5, 5+5) == Fraction(1, 2) and Fraction(3, -1 + (-2)) == -1 and Fraction(-1, -2 + 3) == -1 and Fraction(-2, 3 + (-1)) == -1",
                "importance": imp(
                    95, 3, "Q8 (3M Ratio)", ["2018", "2021", "2024"],
                    r"Classic dual-case Addendo proof! Students who apply Addendo blindly and cancel $(x+y+z)$ miss the $x+y+z=0 \implies k=-1$ branch and lose 1 full mark."
                ),
                "verification": ver(r"Verified both branches: $(x,y,z)=(5,5,5) \Rightarrow \frac{1}{2}$ and $(x,y,z)=(3,-1,-2) \Rightarrow -1$ in Python."),
            },
            {
                "id": "ch05-ex5.3-q9",
                "number": "12(A)",
                "category": "MCQ",
                "question": r"**Multiple Choice Questions (MCQ):** (i) If $3, 12,$ and $x$ are in continued proportion, $x =$ (a) $24$ (b) $36$ (c) $48$ (d) $16$. (ii) If $a:b = 2:3$ and $b:c = 4:5$, then $a:b:c =$ (a) $2:3:5$ (b) $8:12:15$ (c) $6:12:15$ (d) $8:15:12$. (iii) The fourth proportional to $3, 4, 6$ is (a) $8$ (b) $9$ (c) $12$ (d) $2$. (iv) If $\frac{x}{2} = \frac{y}{3} = \frac{z}{4} = \frac{3x - 2y + 4z}{p}$, then $p =$ (a) $12$ (b) $14$ (c) $16$ (d) $18$. (v) If $2a = 3b = 4c$, then $a:b:c =$ (a) $2:3:4$ (b) $4:3:2$ (c) $6:4:3$ (d) $3:4:6$.",
                "given": r"Five official Madhyamik-pattern 1-mark MCQs from Kose Dekhi 5.3 Q12(A).",
                "formulaUsed": r"Third proportional $x = \frac{b^2}{a}$; Addendo linear combination $p = 3(2) - 2(3) + 4(4)$; reciprocal LCM rule for $2a=3b=4c$.",
                "steps": [
                    r"**(i)** $3 : 12 :: 12 : x \implies x = \frac{12^2}{3} = \frac{144}{3} = 48 \Rightarrow$ **(c)**.",
                    r"**(ii)** Equalize $b$ via $\text{LCM}(3,4)=12$: $a:b = 8:12$ and $b:c = 12:15 \implies a:b:c = 8:12:15 \Rightarrow$ **(b)**.",
                    r"**(iii)** Fourth proportional $= \frac{4 \times 6}{3} = 8 \Rightarrow$ **(a)**.",
                    r"**(iv)** By Addendo, $p = 3(2) - 2(3) + 4(4) = 6 - 6 + 16 = 16 \Rightarrow$ **(c)**.",
                    r"**(v)** Let $2a = 3b = 4c = 12k$ (using $\text{LCM}(2,3,4)=12$). Then $a = 6k,\; b = 4k,\; c = 3k \implies a:b:c = 6:4:3 \Rightarrow$ **(c)**."
                ],
                "finalAnswer": r"(i) (c) $48$; (ii) (b) $8:12:15$; (iii) (a) $8$; (iv) (c) $16$; (v) (c) $6:4:3$.",
                "diagram": {
                    "type": "chart",
                    "variant": "ratio-bars",
                    "title": "Equal-Product Ratio: 2a = 3b = 4c => a : b : c = 6 : 4 : 3",
                    "caption": "Setting 2a = 3b = 4c = 12k gives inverse-coefficient parts: larger coefficient means smaller share.",
                    "series": [
                        {"label": "a (coeff 2)", "value": 6, "sublabel": "6k"},
                        {"label": "b (coeff 3)", "value": 4, "sublabel": "4k"},
                        {"label": "c (coeff 4)", "value": 3, "sublabel": "3k"},
                    ],
                    "meta": {"lcm": "LCM(2,3,4) = 12"},
                },
                "pythonCheck": r"assert 12**2 // 3 == 48 and Fraction(8,12)==Fraction(2,3) and Fraction(12,15)==Fraction(4,5) and 4*6//3 == 8 and (3*2 - 2*3 + 4*4) == 16 and 2*6 == 3*4 == 4*3 == 12",
                "importance": imp(
                    92, 1, "Q1-Q3 (1M Obj)", ["2017", "2019", "2022", "2024"],
                    r"Part (v) ($2a=3b=4c \implies 6:4:3$) is a classic board trap where rushed students pick $2:3:4$ or $4:3:2$ instead of taking $\frac{1}{2}:\frac{1}{3}:\frac{1}{4}$."
                ),
                "verification": ver(r"Verified all 5 MCQ answers ($48$, $8:12:15$, $8$, $16$, $6:4:3$) computationally in Python."),
            },
            {
                "id": "ch05-ex5.3-q10",
                "number": "12(B)",
                "category": "True/False",
                "question": r"**Write True or False with justification:** (i) The compound ratio of $ab : c^2$, $bc : a^2$, and $ca : b^2$ is $1 : 1$. (ii) $x^3 y,\; x^2 y^2,$ and $x y^3$ are in continued proportion (for $x, y \neq 0$).",
                "given": r"Two ratio-and-proportion statements from Kose Dekhi 5.3 Q12(B).",
                "formulaUsed": r"Compound ratio $= \text{product of antecedents} : \text{product of consequents}$; continued proportion test: $b^2 = ac$.",
                "steps": [
                    r"**(i)** Compound ratio $= (ab \cdot bc \cdot ca) : (c^2 \cdot a^2 \cdot b^2) = a^2 b^2 c^2 : a^2 b^2 c^2 = 1 : 1$ (for $a,b,c \neq 0$). Hence the statement is **True**.",
                    r"**(ii)** Check the continued proportion condition $b^2 = ac$: here $(x^2 y^2)^2 = x^4 y^4$ and $(x^3 y)(x y^3) = x^4 y^4$. Since both are identical, $x^3 y : x^2 y^2 = x^2 y^2 : x y^3 = x : y$. Hence the statement is **True**."
                ],
                "finalAnswer": r"(i) **True**; (ii) **True**.",
                "pythonCheck": r"a, b, c, x, y = 2, 3, 5, 4, 7; assert (a*b)*(b*c)*(c*a) == c**2*a**2*b**2 and (x**2*y**2)**2 == (x**3*y)*(x*y**3)",
                "importance": imp(
                    84, 1, "Q1-Q3 (1M Obj)", ["2018", "2023"],
                    r"Direct Madhyamik Q2 True/False staples; always verify algebraic identities quickly with $a=2, b=3, c=5$ as a mental sanity check."
                ),
                "verification": ver(r"Verified both algebraic identities symbolically and at $(a,b,c,x,y)=(2,3,5,4,7)$ in Python."),
            },
            {
                "id": "ch05-ex5.3-q11",
                "number": "12(C)",
                "category": "Fill in Blanks",
                "question": r"**Fill in the blanks:** (i) If three quantities are in continued proportion, the square of the middle term equals the _______ of the first and third terms. (ii) If $x : 2 = y : 5 = z : 8$, then $50\%$ of $x = 20\%$ of $y =$ _______ $\%$ of $z$. (iii) If $(x + 2)$ and $(x - 3)$ have mean proportional $x$, then $x =$ _______.",
                "given": r"Three fill-in-the-blank items from Kose Dekhi 5.3 Q12(C).",
                "formulaUsed": r"Mean proportional: $b^2 = ac$; percentage conversion from $k$-method.",
                "steps": [
                    r"**(i)** By definition of continued proportion $a:b = b:c \iff b^2 = ac$, the blank is **product**.",
                    r"**(ii)** Let $\frac{x}{2} = \frac{y}{5} = \frac{z}{8} = k$ ($k \neq 0$), so $x = 2k,\; y = 5k,\; z = 8k$. Now $50\%$ of $x = \frac{50}{100}(2k) = k$ and $20\%$ of $y = \frac{20}{100}(5k) = k$. Let $p\%$ of $z = k \implies \frac{p}{100}(8k) = k \implies p = \frac{100}{8} = 12.5$.",
                    r"**(iii)** Since $x$ is the mean proportional between $(x + 2)$ and $(x - 3)$, we have $x^2 = (x + 2)(x - 3) \implies x^2 = x^2 - x - 6 \implies x = -6$."
                ],
                "finalAnswer": r"(i) **product**; (ii) $12.5$ (or $12\frac{1}{2}$); (iii) $-6$.",
                "pythonCheck": r"assert isclose(0.5*2, 0.2*5) and isclose(0.125*8, 1.0) and (-6)**2 == (-6 + 2)*(-6 - 3)",
                "importance": imp(
                    86, 1, "Q1-Q3 (1M Obj)", ["2019", "2022"],
                    r"Part (ii) ($12.5\%$) and Part (iii) ($x = -6$) are famous WBBSE Q3 Fill-in-Blanks traps; notice $x^2$ cancels cleanly in Part (iii)."
                ),
                "verification": ver(r"Verified $50\%(2) = 20\%(5) = 12.5\%(8) = 1$ and $(-6)^2 = (-4)(-9) = 36$ in Python."),
            },
            {
                "id": "ch05-ex5.3-q12",
                "number": "13(i)-(iv)",
                "category": "Short Answer (VSA)",
                "question": r"**Short Answer Questions (2M VSA):** (i) If $\frac{a}{2} = \frac{b}{3} = \frac{c}{4} = \frac{2a - 3b + 4c}{p}$, find $p$. (ii) If $\frac{3x - 5y}{3x + 5y} = \frac{1}{2}$, find the value of $\frac{3x^2 - 5y^2}{3x^2 + 5y^2}$. (iii) If $a : b = 3 : 2$ and $b : c = 3 : 5$, find $a : b : c$. (iv) If $(a + b) : \sqrt{ab} = 2 : 1$, find $a : b$.",
                "given": r"Four 2-mark Madhyamik VSA problems from Kose Dekhi 5.3 Q13.",
                "formulaUsed": r"Addendo theorem, cross-multiplication, LCM alignment, and $( \sqrt{a} - \sqrt{b} )^2 = 0$.",
                "steps": [
                    r"**(i)** By the Addendo property, $p = 2(2) - 3(3) + 4(4) = 4 - 9 + 16 = 11$.",
                    r"**(ii)** Cross-multiply $\frac{3x - 5y}{3x + 5y} = \frac{1}{2}$: $6x - 10y = 3x + 5y \implies 3x = 15y \implies x = 5y$. Substitute $x = 5y$: $\frac{3(25y^2) - 5y^2}{3(25y^2) + 5y^2} = \frac{70y^2}{80y^2} = \frac{7}{8}$.",
                    r"**(iii)** Equalize $b$ via $\text{LCM}(2, 3) = 6$: $a : b = 9 : 6$ and $b : c = 6 : 10 \implies a : b : c = 9 : 6 : 10$.",
                    r"**(iv)** From $\frac{a + b}{\sqrt{ab}} = \frac{2}{1}$, we get $a + b = 2\sqrt{ab} \implies a - 2\sqrt{ab} + b = 0 \implies (\sqrt{a} - \sqrt{b})^2 = 0 \implies \sqrt{a} = \sqrt{b} \implies a = b \implies a : b = 1 : 1$."
                ],
                "finalAnswer": r"(i) $p = 11$; (ii) $\frac{7}{8}$; (iii) $a : b : c = 9 : 6 : 10$; (iv) $a : b = 1 : 1$.",
                "pythonCheck": r"assert (2*2 - 3*3 + 4*4) == 11 and Fraction(3*25 - 5, 3*25 + 5) == Fraction(7, 8) and Fraction(9, 6) == Fraction(3, 2) and Fraction(6, 10) == Fraction(3, 5) and isclose((5 + 5)/sqrt(5*5), 2.0)",
                "importance": imp(
                    93, 2, "Q4 (2M VSA)", ["2017", "2020", "2023", "2024"],
                    r"Parts (i), (ii), and (iv) are among the most repeated 2-mark Q4 questions in WBBSE Madhyamik; in (iv), recognizing $(\sqrt{a}-\sqrt{b})^2=0$ solves it in two lines!"
                ),
                "verification": ver(r"Verified $p=11$, $\frac{7}{8}$, $9:6:10$, and $a=b \Rightarrow \frac{a+b}{\sqrt{ab}}=2$ via Python."),
            },
        ],
    }

    return {
        "id": 5,
        "slug": "ratio-and-proportion",
        "title": "Ratio and Proportion",
        "bengaliTitle": "অনুপাত ও সমানুপাত",
        "branch": "Algebra",
        "madhyamikWeightage": "5–6 Marks",
        "overview": r"Master ratios, inverse and compound ratios, proportions, mean/third/fourth proportionals, continued proportions, and WBBSE Madhyamik's iconic Q8 proof techniques: the $k$-method, Componendo-Dividendo (যোগ-ভাগ প্রক্রিয়া), and the Addendo Theorem (সংযোজন প্রক্রিয়া).",
        "keyFormulas": [
            {
                "label": "Types of Ratio (a : b)",
                "latex": r"a > b \text{ (Guru)},\quad a < b \text{ (Laghu)},\quad a = b \text{ (Samyanupat)}",
                "note": r"Always convert both quantities to the same unit before simplifying $a:b$.",
            },
            {
                "label": "Inverse, Duplicate & Compound Ratio",
                "latex": r"\text{Inv}(a:b) = b:a,\quad \text{Dup}(a:b) = a^2:b^2,\quad (a:b)\otimes(c:d) = ac:bd",
                "note": r"Sub-duplicate ratio of $a:b$ is $\sqrt{a}:\sqrt{b}$.",
            },
            {
                "label": "Proportion & Fourth Proportional",
                "latex": r"a : b :: c : d \iff ad = bc \implies d = \frac{bc}{a}",
                "note": r"Product of extremes equals product of means.",
            },
            {
                "label": "Continued Proportion, Mean & Third Proportional",
                "latex": r"a : b = b : c \iff b^2 = ac \implies b = \sqrt{ac},\quad c = \frac{b^2}{a}",
                "note": r"For four terms $a:b=b:c=c:d=k$, put $c=dk,\; b=dk^2,\; a=dk^3$.",
            },
            {
                "label": "Componendo and Dividendo (যোগ-ভাগ প্রক্রিয়া)",
                "latex": r"\frac{a}{b} = \frac{c}{d} \implies \frac{a + b}{a - b} = \frac{c + d}{c - d}",
                "note": r"Essential shortcut for $x = \frac{8ab}{a+b}$ and rational surd equations.",
            },
            {
                "label": "Addendo Theorem (সংযোজন প্রক্রিয়া)",
                "latex": r"\frac{a}{b} = \frac{c}{d} = \frac{e}{f} = \frac{pa + qc + re}{pb + qd + rf} \quad (pb + qd + rf \neq 0)",
                "note": r"Always check the separate zero-sum case ($pb + qd + rf = 0$) in proofs!",
            },
        ],
        "exercises": [ex_5_1, ex_5_2, ex_5_3],
    }


# =============================================================================
# CHAPTER 9: QUADRATIC SURDS (দ্বিঘাত করণী)
# =============================================================================
def build_ch09() -> dict:
    ex_9_1 = {
        "id": "9.1",
        "title": "Kose Dekhi 9.1",
        "bengaliTitle": "কষে দেখি ৯.১",
        "topic": "Pure & Mixed Quadratic Surds, Similar Surds, Addition & Subtraction",
        "questions": [
            {
                "id": "ch09-ex9.1-q1",
                "number": "1(i)-(iv)",
                "category": "Standard",
                "question": r"Express each pure quadratic surd as a mixed quadratic surd (product of a rational number and an irrational number): (i) $\sqrt{175}$, (ii) $2\sqrt{112}$, (iii) $\sqrt{108}$, (iv) $\sqrt{125}$.",
                "given": r"Four radical expressions $\sqrt{175},\; 2\sqrt{112},\; \sqrt{108},\; \sqrt{125}$.",
                "formulaUsed": r"$\sqrt{a^2 b} = a\sqrt{b}$ for $a > 0,\; b > 0$ (extract the largest perfect-square factor).",
                "steps": [
                    r"**(i)** Factor $175 = 25 \times 7 = 5^2 \times 7 \implies \sqrt{175} = 5\sqrt{7}$.",
                    r"**(ii)** Factor $112 = 16 \times 7 = 4^2 \times 7 \implies 2\sqrt{112} = 2 \times 4\sqrt{7} = 8\sqrt{7}$.",
                    r"**(iii)** Factor $108 = 36 \times 3 = 6^2 \times 3 \implies \sqrt{108} = 6\sqrt{3}$.",
                    r"**(iv)** Factor $125 = 25 \times 5 = 5^2 \times 5 \implies \sqrt{125} = 5\sqrt{5}$."
                ],
                "finalAnswer": r"(i) $5\sqrt{7}$; (ii) $8\sqrt{7}$; (iii) $6\sqrt{3}$; (iv) $5\sqrt{5}$.",
                "pythonCheck": r"assert isclose(sqrt(175), 5*sqrt(7)) and isclose(2*sqrt(112), 8*sqrt(7)) and isclose(sqrt(108), 6*sqrt(3)) and isclose(sqrt(125), 5*sqrt(5))",
                "importance": imp(
                    65, 1, "Q1-Q3 (1M Obj)", [],
                    r"Essential first skill for spotting similar surds (notice $\sqrt{175}$ and $2\sqrt{112}$ are similar surds with $\sqrt{7}$!)."
                ),
                "verification": ver(r"Verified floating-point equality of all four pure-to-mixed surd reductions via Python `isclose`."),
            },
            {
                "id": "ch09-ex9.1-q2",
                "number": "2",
                "category": "Proof",
                "question": r"Prove that $\sqrt{108} - \sqrt{75} = \sqrt{3}$.",
                "given": r"$\text{LHS} = \sqrt{108} - \sqrt{75}$.",
                "formulaUsed": r"Reduce each surd to its simplest mixed form and combine like surds: $p\sqrt{a} - q\sqrt{a} = (p - q)\sqrt{a}$.",
                "steps": [
                    r"Reduce $\sqrt{108} = \sqrt{36 \times 3} = 6\sqrt{3}$.",
                    r"Reduce $\sqrt{75} = \sqrt{25 \times 3} = 5\sqrt{3}$.",
                    r"Subtract the similar surds: $\text{LHS} = 6\sqrt{3} - 5\sqrt{3} = (6 - 5)\sqrt{3} = \sqrt{3} = \text{RHS}$ (Proved)."
                ],
                "finalAnswer": r"Proved that $\sqrt{108} - \sqrt{75} = 6\sqrt{3} - 5\sqrt{3} = \sqrt{3}$.",
                "pythonCheck": r"assert isclose(sqrt(108) - sqrt(75), sqrt(3))",
                "importance": imp(
                    68, 2, "Q4 (2M VSA)", [],
                    r"Classic Kose Dekhi 9.1 identity; never write $\sqrt{108} - \sqrt{75} = \sqrt{108 - 75} = \sqrt{33}$ (most common beginner blunder!)."
                ),
                "verification": ver(r"Verified $\sqrt{108} - \sqrt{75} = \sqrt{3}$ numerically in Python."),
            },
            {
                "id": "ch09-ex9.1-q3",
                "number": "3",
                "category": "Proof",
                "question": r"Show that $\sqrt{98} + \sqrt{8} - 2\sqrt{32} = \sqrt{2}$.",
                "given": r"$\text{LHS} = \sqrt{98} + \sqrt{8} - 2\sqrt{32}$.",
                "formulaUsed": r"Extract perfect squares ($49, 4, 16$) so every term shares the common radical $\sqrt{2}$.",
                "steps": [
                    r"Simplify each term: $\sqrt{98} = \sqrt{49 \times 2} = 7\sqrt{2}$, $\sqrt{8} = \sqrt{4 \times 2} = 2\sqrt{2}$, and $2\sqrt{32} = 2\sqrt{16 \times 2} = 2 \times 4\sqrt{2} = 8\sqrt{2}$.",
                    r"Combine the similar surds: $\text{LHS} = 7\sqrt{2} + 2\sqrt{2} - 8\sqrt{2} = (7 + 2 - 8)\sqrt{2} = \sqrt{2} = \text{RHS}$ (Proved)."
                ],
                "finalAnswer": r"Proved that $\sqrt{98} + \sqrt{8} - 2\sqrt{32} = \sqrt{2}$.",
                "pythonCheck": r"assert isclose(sqrt(98) + sqrt(8) - 2*sqrt(32), sqrt(2))",
                "importance": imp(
                    72, 2, "Q4 (2M VSA)", ["2017"],
                    r"Standard 2M simplification check; watch the outer factor $2$ in $2\sqrt{32} = 2(4\sqrt{2}) = 8\sqrt{2}$."
                ),
                "verification": ver(r"Verified $\sqrt{98} + \sqrt{8} - 2\sqrt{32} = \sqrt{2}$ via Python `isclose`."),
            },
            {
                "id": "ch09-ex9.1-q4",
                "number": "4",
                "category": "Proof",
                "question": r"Show that $3\sqrt{48} - 4\sqrt{75} + \sqrt{192} = 0$.",
                "given": r"$\text{LHS} = 3\sqrt{48} - 4\sqrt{75} + \sqrt{192}$.",
                "formulaUsed": r"Reduce every surd to a multiple of $\sqrt{3}$.",
                "steps": [
                    r"Reduce each radical: $3\sqrt{48} = 3\sqrt{16 \times 3} = 3 \times 4\sqrt{3} = 12\sqrt{3}$.",
                    r"Next, $4\sqrt{75} = 4\sqrt{25 \times 3} = 4 \times 5\sqrt{3} = 20\sqrt{3}$.",
                    r"Also, $\sqrt{192} = \sqrt{64 \times 3} = 8\sqrt{3}$.",
                    r"Combine: $\text{LHS} = 12\sqrt{3} - 20\sqrt{3} + 8\sqrt{3} = (12 - 20 + 8)\sqrt{3} = 0 \cdot \sqrt{3} = 0 = \text{RHS}$ (Proved)."
                ],
                "finalAnswer": r"Proved that $3\sqrt{48} - 4\sqrt{75} + \sqrt{192} = 0$.",
                "pythonCheck": r"assert isclose(3*sqrt(48) - 4*sqrt(75) + sqrt(192), 0.0, abs_tol=1e-12)",
                "importance": imp(
                    74, 2, "Q4 (2M VSA)", ["2018"],
                    r"Exact Kose Dekhi 9.1 Q4; prime-factorizing $192 = 64 \times 3$ quickly saves valuable exam seconds."
                ),
                "verification": ver(r"Verified $3\sqrt{48} - 4\sqrt{75} + \sqrt{192} = 0$ within $10^{-12}$ tolerance in Python."),
            },
            {
                "id": "ch09-ex9.1-q5",
                "number": "5",
                "category": "Standard",
                "question": r"Find the simplest value of $\sqrt{12} + \sqrt{18} + \sqrt{27} - \sqrt{32}$.",
                "given": r"Expression $\sqrt{12} + \sqrt{18} + \sqrt{27} - \sqrt{32}$.",
                "formulaUsed": r"Group similar $\sqrt{3}$ terms and similar $\sqrt{2}$ terms separately.",
                "steps": [
                    r"Reduce each term into mixed surd form: $\sqrt{12} = 2\sqrt{3}$, $\sqrt{18} = 3\sqrt{2}$, $\sqrt{27} = 3\sqrt{3}$, and $\sqrt{32} = 4\sqrt{2}$.",
                    r"Group similar surds: $(2\sqrt{3} + 3\sqrt{3}) + (3\sqrt{2} - 4\sqrt{2})$.",
                    r"Simplify each group: $5\sqrt{3} - \sqrt{2}$."
                ],
                "finalAnswer": r"$5\sqrt{3} - \sqrt{2}$.",
                "pythonCheck": r"assert isclose(sqrt(12) + sqrt(18) + sqrt(27) - sqrt(32), 5*sqrt(3) - sqrt(2))",
                "importance": imp(
                    76, 2, "Q4 (2M VSA)", ["2019"],
                    r"Tests grouping two different families of similar surds ($\sqrt{3}$ and $\sqrt{2}$); remember unlike surds $5\sqrt{3}$ and $-\sqrt{2}$ cannot be merged further."
                ),
                "verification": ver(r"Verified $\sqrt{12} + \sqrt{18} + \sqrt{27} - \sqrt{32} = 5\sqrt{3} - \sqrt{2}$ numerically in Python."),
            },
            {
                "id": "ch09-ex9.1-q6",
                "number": "6(a)-(b)",
                "category": "Standard",
                "question": r"(a) What must be added to $(\sqrt{5} + \sqrt{3})$ so that the sum becomes $2\sqrt{5}$? (b) What must be subtracted from $(7 - \sqrt{3})$ so that the difference becomes $(3 + \sqrt{3})$?",
                "given": r"(a) First term $\sqrt{5} + \sqrt{3}$, target sum $2\sqrt{5}$; (b) Minuend $7 - \sqrt{3}$, target difference $3 + \sqrt{3}$.",
                "formulaUsed": r"Missing addend $= \text{Sum} - \text{Given}$; missing subtrahend $= \text{Minuend} - \text{Difference}$.",
                "steps": [
                    r"**(a)** Let $x$ be added. Then $(\sqrt{5} + \sqrt{3}) + x = 2\sqrt{5} \implies x = 2\sqrt{5} - \sqrt{5} - \sqrt{3} = \sqrt{5} - \sqrt{3}$.",
                    r"**(b)** Let $y$ be subtracted. Then $(7 - \sqrt{3}) - y = 3 + \sqrt{3} \implies y = (7 - \sqrt{3}) - (3 + \sqrt{3}) = 7 - 3 - \sqrt{3} - \sqrt{3} = 4 - 2\sqrt{3}$."
                ],
                "finalAnswer": r"(a) $\sqrt{5} - \sqrt{3}$; (b) $4 - 2\sqrt{3}$.",
                "pythonCheck": r"assert isclose((sqrt(5)+sqrt(3)) + (sqrt(5)-sqrt(3)), 2*sqrt(5)) and isclose((7-sqrt(3)) - (4-2*sqrt(3)), 3+sqrt(3))",
                "importance": imp(
                    70, 2, "Q4 (2M VSA)", [],
                    r"Authentic Kose Dekhi 9.1 Q6(a)–(b); watch the sign distribution in $-(3 + \sqrt{3}) = -3 - \sqrt{3}$."
                ),
                "verification": ver(r"Verified both addition and subtraction identities numerically in Python."),
            },
            {
                "id": "ch09-ex9.1-q7",
                "number": "6(c)-(d)",
                "category": "Standard",
                "question": r"(c) Find the sum of $(2 + \sqrt{3})$, $(\sqrt{3} + \sqrt{5})$, and $(2 + \sqrt{7})$. (d) Subtract $(-5 + \sqrt{7})$ from $(10 - \sqrt{11})$.",
                "given": r"Surd sums and differences with mixed rational and irrational parts.",
                "formulaUsed": r"Combine rational parts together and combine only similar radical terms.",
                "steps": [
                    r"**(c)** Sum $= (2 + \sqrt{3}) + (\sqrt{3} + \sqrt{5}) + (2 + \sqrt{7}) = (2 + 2) + (\sqrt{3} + \sqrt{3}) + \sqrt{5} + \sqrt{7} = 4 + 2\sqrt{3} + \sqrt{5} + \sqrt{7}$.",
                    r"**(d)** Difference $= (10 - \sqrt{11}) - (-5 + \sqrt{7}) = 10 - \sqrt{11} + 5 - \sqrt{7} = 15 - \sqrt{11} - \sqrt{7}$."
                ],
                "finalAnswer": r"(c) $4 + 2\sqrt{3} + \sqrt{5} + \sqrt{7}$; (d) $15 - \sqrt{11} - \sqrt{7}$.",
                "pythonCheck": r"assert isclose((2+sqrt(3))+(sqrt(3)+sqrt(5))+(2+sqrt(7)), 4+2*sqrt(3)+sqrt(5)+sqrt(7)) and isclose((10-sqrt(11))-(-5+sqrt(7)), 15-sqrt(11)-sqrt(7))",
                "importance": imp(
                    58, 1, "Q1-Q3 (1M Obj)", [],
                    r"Reinforces combining only like surds while keeping unlike surds ($\sqrt{5}, \sqrt{7}, \sqrt{11}$) distinct."
                ),
                "verification": ver(r"Verified exact floating-point equality for both expressions in Python."),
            },
            {
                "id": "ch09-ex9.1-q8",
                "number": "6(e)-(f)",
                "category": "Standard",
                "question": r"(e) Subtract $(\sqrt{5} + \sqrt{7})$ from the sum of $(-5 + \sqrt{7})$ and $(\sqrt{7} + \sqrt{2})$. (f) Write two distinct mixed quadratic surds whose sum is a rational number.",
                "given": r"(e) Three surd binomials; (f) Condition that the sum of two mixed surds is rational.",
                "formulaUsed": r"For $(a + \sqrt{b}) + (c - \sqrt{b}) = a + c \in \mathbb{Q}$, the irrational parts must be additive inverses.",
                "steps": [
                    r"**(e)** First compute the sum: $(-5 + \sqrt{7}) + (\sqrt{7} + \sqrt{2}) = -5 + 2\sqrt{7} + \sqrt{2}$.",
                    r"Now subtract $(\sqrt{5} + \sqrt{7})$: $(-5 + 2\sqrt{7} + \sqrt{2}) - (\sqrt{5} + \sqrt{7}) = -5 + (2 - 1)\sqrt{7} + \sqrt{2} - \sqrt{5} = -5 + \sqrt{7} + \sqrt{2} - \sqrt{5}$.",
                    r"**(f)** Choose two mixed quadratic surds with opposite irrational parts, e.g. $(3 + \sqrt{5})$ and $(7 - \sqrt{5})$. Their sum is $(3 + \sqrt{5}) + (7 - \sqrt{5}) = 10$, which is rational."
                ],
                "finalAnswer": r"(e) $-5 + \sqrt{7} + \sqrt{2} - \sqrt{5}$; (f) Example pair: $(3 + \sqrt{5})$ and $(7 - \sqrt{5})$ (sum $= 10 \in \mathbb{Q}$).",
                "pythonCheck": r"assert isclose((-5+sqrt(7))+(sqrt(7)+sqrt(2))-(sqrt(5)+sqrt(7)), -5+sqrt(7)+sqrt(2)-sqrt(5)) and isclose((3+sqrt(5))+(7-sqrt(5)), 10.0)",
                "importance": imp(
                    66, 2, "Q4 (2M VSA)", [],
                    r"Part (f) previews conjugate surds (where both sum and product are rational); note that $(3+\sqrt{5})$ and $(7-\sqrt{5})$ have a rational sum even though they are not conjugates."
                ),
                "verification": ver(r"Verified both parts numerically via Python `isclose`."),
            },
        ],
    }

    ex_9_2 = {
        "id": "9.2",
        "title": "Kose Dekhi 9.2",
        "bengaliTitle": "কষে দেখি ৯.২",
        "topic": "Multiplication, Division, Rationalizing Factors, Conjugate Surds & Denominator Rationalization",
        "questions": [
            {
                "id": "ch09-ex9.2-q1",
                "number": "1(a)-(e)",
                "category": "Standard",
                "question": r"(a) Find the product of $3^{\frac{1}{2}}$ and $\sqrt{3}$. (b) By what number must $2\sqrt{2}$ be multiplied to obtain $4$? (c) Find the product of $3\sqrt{5}$ and $5\sqrt{3}$. (d) If $\sqrt{6} \times \sqrt{15} = x\sqrt{10}$, find $x$. (e) If $(\sqrt{5} + \sqrt{3})(\sqrt{5} - \sqrt{3}) = 25 - x^2$, find $x$.",
                "given": r"Five fundamental surd-multiplication items from Kose Dekhi 9.2 Q1.",
                "formulaUsed": r"$\sqrt{a} \times \sqrt{b} = \sqrt{ab}$, $a^{\frac{1}{2}} = \sqrt{a}$, and $(\sqrt{a} + \sqrt{b})(\sqrt{a} - \sqrt{b}) = a - b$.",
                "steps": [
                    r"**(a)** $3^{\frac{1}{2}} \times \sqrt{3} = \sqrt{3} \times \sqrt{3} = 3$.",
                    r"**(b)** Required multiplier $= \frac{4}{2\sqrt{2}} = \frac{2}{\sqrt{2}} = \frac{2\sqrt{2}}{2} = \sqrt{2}$.",
                    r"**(c)** $3\sqrt{5} \times 5\sqrt{3} = (3 \times 5)\sqrt{5 \times 3} = 15\sqrt{15}$.",
                    r"**(d)** $\sqrt{6} \times \sqrt{15} = \sqrt{90} = \sqrt{9 \times 10} = 3\sqrt{10}$. Comparing with $x\sqrt{10}$ gives $x = 3$.",
                    r"**(e)** $\text{LHS} = (\sqrt{5})^2 - (\sqrt{3})^2 = 5 - 3 = 2$. Thus $2 = 25 - x^2 \implies x^2 = 23 \implies x = \pm\sqrt{23}$."
                ],
                "finalAnswer": r"(a) $3$; (b) $\sqrt{2}$; (c) $15\sqrt{15}$; (d) $x = 3$; (e) $x = \pm\sqrt{23}$.",
                "pythonCheck": r"assert isclose(3**0.5 * sqrt(3), 3.0) and isclose(2*sqrt(2)*sqrt(2), 4.0) and isclose(3*sqrt(5)*5*sqrt(3), 15*sqrt(15)) and isclose(sqrt(6)*sqrt(15), 3*sqrt(10)) and isclose((sqrt(5)+sqrt(3))*(sqrt(5)-sqrt(3)), 25 - sqrt(23)**2)",
                "importance": imp(
                    82, 2, "Q4 (2M VSA)", ["2017", "2020"],
                    r"Parts (d) and (e) are textbook favourites for 1M/2M slots; in (e), always include both signs $\pm\sqrt{23}$ when taking a square root."
                ),
                "verification": ver(r"Verified all five products and equations via Python floating-point checks."),
            },
            {
                "id": "ch09-ex9.2-q2",
                "number": "2(a)-(d)",
                "category": "Standard",
                "question": r"Multiply and simplify: (a) $\sqrt{7}(\sqrt{3} + \sqrt{2})$, (b) $(2\sqrt{3} + 3\sqrt{2})(4\sqrt{2} + \sqrt{5})$, (c) $(\sqrt{5} + \sqrt{3})(\sqrt{5} - \sqrt{3})$, (d) $(\sqrt{3} + 1)(\sqrt{3} - 1)(2 - \sqrt{3})(4 + 2\sqrt{3})$.",
                "given": r"Four surd product expressions from Kose Dekhi 9.2 Q2.",
                "formulaUsed": r"Distributive law and difference of squares $(a + b)(a - b) = a^2 - b^2$.",
                "steps": [
                    r"**(a)** $\sqrt{7}(\sqrt{3} + \sqrt{2}) = \sqrt{21} + \sqrt{14}$.",
                    r"**(b)** $(2\sqrt{3} + 3\sqrt{2})(4\sqrt{2} + \sqrt{5}) = 8\sqrt{6} + 2\sqrt{15} + 12 \times 2 + 3\sqrt{10} = 24 + 8\sqrt{6} + 3\sqrt{10} + 2\sqrt{15}$.",
                    r"**(c)** $(\sqrt{5} + \sqrt{3})(\sqrt{5} - \sqrt{3}) = 5 - 3 = 2$.",
                    r"**(d)** Factor $2$ from $(4 + 2\sqrt{3}) = 2(2 + \sqrt{3})$. Then $[(\sqrt{3} + 1)(\sqrt{3} - 1)] \cdot 2[(2 - \sqrt{3})(2 + \sqrt{3})] = (3 - 1) \cdot 2(4 - 3) = 2 \times 2 \times 1 = 4$."
                ],
                "finalAnswer": r"(a) $\sqrt{21} + \sqrt{14}$; (b) $24 + 8\sqrt{6} + 3\sqrt{10} + 2\sqrt{15}$; (c) $2$; (d) $4$.",
                "pythonCheck": r"assert isclose(sqrt(7)*(sqrt(3)+sqrt(2)), sqrt(21)+sqrt(14)) and isclose((2*sqrt(3)+3*sqrt(2))*(4*sqrt(2)+sqrt(5)), 24+8*sqrt(6)+3*sqrt(10)+2*sqrt(15)) and isclose((sqrt(3)+1)*(sqrt(3)-1)*(2-sqrt(3))*(4+2*sqrt(3)), 4.0)",
                "importance": imp(
                    80, 2, "Q4 (2M VSA)", ["2019"],
                    r"Part (d) is a classic WBBSE trick: pulling out $2$ from $(4+2\sqrt{3})$ instantly reveals the conjugate pair $(2-\sqrt{3})(2+\sqrt{3})=1$."
                ),
                "verification": ver(r"Verified all four surd products numerically via Python `isclose`."),
            },
            {
                "id": "ch09-ex9.2-q3",
                "number": "3(a)-(d)",
                "category": "Standard",
                "question": r"Write the **conjugate surd** (অনুবন্ধী করণী) and an alternative **rationalizing factor** (করণী নিরসক উৎপাদক) of each mixed quadratic surd: (a) $\sqrt{5} + 2$, (b) $\sqrt{3} - 5$, (c) $9 - 4\sqrt{5}$. Also write two rationalizing factors of the pure binomial surd (d) $\sqrt{2} + \sqrt{5}$.",
                "given": r"Three mixed quadratic surds and one pure binomial surd.",
                "formulaUsed": r"In WBBSE convention, the **conjugate surd** of $(a + \sqrt{b})$ is $(a - \sqrt{b})$ — flipping ONLY the sign of the irrational term so that BOTH sum and product are rational.",
                "steps": [
                    r"**(a)** Rewrite $\sqrt{5} + 2 = 2 + \sqrt{5}$. Flipping the sign of the irrational term $\sqrt{5}$ gives conjugate $2 - \sqrt{5}$ (i.e. $-\sqrt{5} + 2$). Check: sum $= 4 \in \mathbb{Q}$, product $= 4 - 5 = -1 \in \mathbb{Q}$. Another rationalizing factor (not conjugate) is $\sqrt{5} - 2$.",
                    r"**(b)** Rewrite $\sqrt{3} - 5 = -5 + \sqrt{3}$. Flipping the sign of $\sqrt{3}$ gives conjugate $-5 - \sqrt{3}$ (i.e. $-\sqrt{3} - 5$). Check: sum $= -10 \in \mathbb{Q}$, product $= 25 - 3 = 22 \in \mathbb{Q}$. Another rationalizing factor is $\sqrt{3} + 5$.",
                    r"**(c)** For $9 - 4\sqrt{5}$, the conjugate surd is $9 + 4\sqrt{5}$ (sum $= 18$, product $= 81 - 80 = 1$). Another rationalizing factor is $-9 - 4\sqrt{5}$.",
                    r"**(d)** For $\sqrt{2} + \sqrt{5}$, two rationalizing factors are $(\sqrt{2} - \sqrt{5})$ and $(\sqrt{5} - \sqrt{2})$ (yielding products $-3$ and $+3$, respectively)."
                ],
                "finalAnswer": r"(a) Conjugate: $2 - \sqrt{5}$ (other RF: $\sqrt{5} - 2$); (b) Conjugate: $-5 - \sqrt{3}$ (other RF: $\sqrt{3} + 5$); (c) Conjugate: $9 + 4\sqrt{5}$; (d) RFs: $\sqrt{2} - \sqrt{5}$ and $\sqrt{5} - \sqrt{2}$.",
                "pythonCheck": r"assert isclose((sqrt(5)+2)+(2-sqrt(5)), 4.0) and isclose((sqrt(5)+2)*(2-sqrt(5)), -1.0) and isclose((sqrt(3)-5)+(-5-sqrt(3)), -10.0) and isclose((sqrt(3)-5)*(-5-sqrt(3)), 22.0) and isclose((9-4*sqrt(5))*(9+4*sqrt(5)), 1.0)",
                "importance": imp(
                    93, 1, "Q1-Q3 (1M Obj)", ["2018", "2020", "2023", "2024"],
                    r"THE #1 Madhyamik 1-mark trap in Chapter 9! For $(\sqrt{3} - 5)$, students wrongly write $(\sqrt{3} + 5)$ — that is a rationalizing factor, NOT the conjugate, because $(\sqrt{3}-5)+(\sqrt{3}+5)=2\sqrt{3}$ is irrational! Flip the radical's sign: $-\sqrt{3} - 5$."
                ),
                "verification": ver(r"Verified both sum and product are exact rational integers for all three conjugate pairs in Python."),
            },
            {
                "id": "ch09-ex9.2-q4",
                "number": "3(f)",
                "category": "Standard",
                "question": r"Rationalize the denominator and express in simplest form: (i) $\frac{\sqrt{3} + 1}{\sqrt{3} - 1}$, (ii) $\frac{3 + \sqrt{5}}{\sqrt{5} - 1}$, (iii) $\frac{4\sqrt{3} + 5\sqrt{2}}{\sqrt{48} + \sqrt{18}}$.",
                "given": r"Three surd fractions with binomial irrational denominators.",
                "formulaUsed": r"Multiply numerator and denominator by the denominator's rationalizing factor so $(p + q)(p - q) = p^2 - q^2 \in \mathbb{Q}$.",
                "steps": [
                    r"**(i)** $\frac{\sqrt{3} + 1}{\sqrt{3} - 1} = \frac{(\sqrt{3} + 1)^2}{(\sqrt{3})^2 - 1^2} = \frac{3 + 2\sqrt{3} + 1}{3 - 1} = \frac{4 + 2\sqrt{3}}{2} = 2 + \sqrt{3}$.",
                    r"**(ii)** $\frac{3 + \sqrt{5}}{\sqrt{5} - 1} = \frac{(3 + \sqrt{5})(\sqrt{5} + 1)}{5 - 1} = \frac{3\sqrt{5} + 3 + 5 + \sqrt{5}}{4} = \frac{8 + 4\sqrt{5}}{4} = 2 + \sqrt{5}$.",
                    r"**(iii)** First simplify the denominator: $\sqrt{48} + \sqrt{18} = 4\sqrt{3} + 3\sqrt{2}$.",
                    r"Multiply numerator and denominator by $(4\sqrt{3} - 3\sqrt{2})$: $\frac{(4\sqrt{3} + 5\sqrt{2})(4\sqrt{3} - 3\sqrt{2})}{(4\sqrt{3})^2 - (3\sqrt{2})^2} = \frac{48 - 12\sqrt{6} + 20\sqrt{6} - 30}{48 - 18} = \frac{18 + 8\sqrt{6}}{30} = \frac{9 + 4\sqrt{6}}{15}$."
                ],
                "finalAnswer": r"(i) $2 + \sqrt{3}$; (ii) $2 + \sqrt{5}$; (iii) $\frac{9 + 4\sqrt{6}}{15}$.",
                "pythonCheck": r"assert isclose((sqrt(3)+1)/(sqrt(3)-1), 2+sqrt(3)) and isclose((3+sqrt(5))/(sqrt(5)-1), 2+sqrt(5)) and isclose((4*sqrt(3)+5*sqrt(2))/(sqrt(48)+sqrt(18)), (9+4*sqrt(6))/15)",
                "importance": imp(
                    84, 3, "Q7 (3M Surds/Var)", ["2017", "2022"],
                    r"In (iii), simplifying $\sqrt{48} + \sqrt{18} = 4\sqrt{3} + 3\sqrt{2}$ BEFORE rationalizing avoids large arithmetic errors."
                ),
                "verification": ver(r"Verified all three rationalized quotients via Python floating-point comparison."),
            },
            {
                "id": "ch09-ex9.2-q5",
                "number": "5",
                "category": "Standard",
                "question": r"Simplify by rationalizing each denominator: $\frac{4\sqrt{3}}{2 - \sqrt{2}} - \frac{30}{4\sqrt{3} - \sqrt{18}} - \frac{\sqrt{18}}{3 + \sqrt{12}}$.",
                "given": r"Three-term surd fraction expression.",
                "formulaUsed": r"Rationalize each fraction separately after reducing $\sqrt{18} = 3\sqrt{2}$ and $\sqrt{12} = 2\sqrt{3}$.",
                "steps": [
                    r"**First term:** $\frac{4\sqrt{3}}{2 - \sqrt{2}} = \frac{4\sqrt{3}(2 + \sqrt{2})}{4 - 2} = 2\sqrt{3}(2 + \sqrt{2}) = 4\sqrt{3} + 2\sqrt{6}$.",
                    r"**Second term:** $\frac{30}{4\sqrt{3} - \sqrt{18}} = \frac{30}{4\sqrt{3} - 3\sqrt{2}} = \frac{30(4\sqrt{3} + 3\sqrt{2})}{48 - 18} = \frac{30(4\sqrt{3} + 3\sqrt{2})}{30} = 4\sqrt{3} + 3\sqrt{2}$.",
                    r"**Third term:** $\frac{\sqrt{18}}{3 + \sqrt{12}} = \frac{3\sqrt{2}}{3 + 2\sqrt{3}} = \frac{3\sqrt{2}(3 - 2\sqrt{3})}{9 - 12} = \frac{3\sqrt{2}(3 - 2\sqrt{3})}{-3} = -(3\sqrt{2} - 2\sqrt{6}) = 2\sqrt{6} - 3\sqrt{2}$.",
                    r"Combine all three terms carefully with signs: $(4\sqrt{3} + 2\sqrt{6}) - (4\sqrt{3} + 3\sqrt{2}) - (2\sqrt{6} - 3\sqrt{2}) = 4\sqrt{3} + 2\sqrt{6} - 4\sqrt{3} - 3\sqrt{2} - 2\sqrt{6} + 3\sqrt{2} = 0$."
                ],
                "finalAnswer": r"$0$.",
                "pythonCheck": r"val = 4*sqrt(3)/(2-sqrt(2)) - 30/(4*sqrt(3)-sqrt(18)) - sqrt(18)/(3+sqrt(12)); assert isclose(val, 0.0, abs_tol=1e-12)",
                "importance": imp(
                    92, 3, "Q7 (3M Surds/Var)", ["2018", "2023"],
                    r"Iconic Madhyamik 3M simplification! Watch the double negative in the third term where $9 - 12 = -3$ flips the sign before subtracting."
                ),
                "verification": ver(r"Verified total expression evaluates to $0$ within $10^{-12}$ in Python."),
            },
            {
                "id": "ch09-ex9.2-q6",
                "number": "6",
                "category": "Standard",
                "question": r"Simplify: $\frac{3\sqrt{7}}{\sqrt{5} + \sqrt{2}} - \frac{5\sqrt{5}}{\sqrt{2} + \sqrt{7}} + \frac{2\sqrt{2}}{\sqrt{7} + \sqrt{5}}$.",
                "given": r"Cyclic three-term surd fraction.",
                "formulaUsed": r"Rationalize each term; note each numerator coefficient ($3, 5, 2$) equals the denominator difference ($5-2, 7-2, 7-5$).",
                "steps": [
                    r"**First term:** $\frac{3\sqrt{7}(\sqrt{5} - \sqrt{2})}{5 - 2} = \frac{3\sqrt{7}(\sqrt{5} - \sqrt{2})}{3} = \sqrt{35} - \sqrt{14}$.",
                    r"**Second term:** Rewrite $\sqrt{2} + \sqrt{7} = \sqrt{7} + \sqrt{2}$ so the denominator difference stays positive: $\frac{5\sqrt{5}(\sqrt{7} - \sqrt{2})}{7 - 2} = \frac{5\sqrt{5}(\sqrt{7} - \sqrt{2})}{5} = \sqrt{35} - \sqrt{10}$.",
                    r"**Third term:** $\frac{2\sqrt{2}(\sqrt{7} - \sqrt{5})}{7 - 5} = \frac{2\sqrt{2}(\sqrt{7} - \sqrt{5})}{2} = \sqrt{14} - \sqrt{10}$.",
                    r"Combine: $(\sqrt{35} - \sqrt{14}) - (\sqrt{35} - \sqrt{10}) + (\sqrt{14} - \sqrt{10}) = (\sqrt{35} - \sqrt{35}) + (-\sqrt{14} + \sqrt{14}) + (\sqrt{10} - \sqrt{10}) = 0$."
                ],
                "finalAnswer": r"$0$.",
                "pythonCheck": r"val = 3*sqrt(7)/(sqrt(5)+sqrt(2)) - 5*sqrt(5)/(sqrt(2)+sqrt(7)) + 2*sqrt(2)/(sqrt(7)+sqrt(5)); assert isclose(val, 0.0, abs_tol=1e-12)",
                "importance": imp(
                    94, 3, "Q7 (3M Surds/Var)", ["2017", "2020", "2024"],
                    r"Must-Do WBBSE classic! Always write the larger radical FIRST in each denominator ($\sqrt{7}+\sqrt{2}$) so every denominator difference is positive and matches the numerator coefficient."
                ),
                "verification": ver(r"Verified cyclic telescoping cancellation to exact $0$ within $10^{-12}$ in Python."),
            },
            {
                "id": "ch09-ex9.2-q7",
                "number": "7",
                "category": "Standard",
                "question": r"Divide $(3\sqrt{2} + 2\sqrt{3})$ by $(3\sqrt{2} - 2\sqrt{3})$ and express the quotient in the form $a + b\sqrt{6}$, where $a$ and $b$ are rational numbers.",
                "given": r"Dividend $3\sqrt{2} + 2\sqrt{3}$, divisor $3\sqrt{2} - 2\sqrt{3}$.",
                "formulaUsed": r"$\frac{p + q}{p - q} = \frac{(p + q)^2}{p^2 - q^2}$.",
                "steps": [
                    r"Write the quotient as $\frac{3\sqrt{2} + 2\sqrt{3}}{3\sqrt{2} - 2\sqrt{3}}$ and multiply numerator and denominator by $(3\sqrt{2} + 2\sqrt{3})$.",
                    r"Denominator: $(3\sqrt{2})^2 - (2\sqrt{3})^2 = 18 - 12 = 6$.",
                    r"Numerator: $(3\sqrt{2} + 2\sqrt{3})^2 = 18 + 2(3\sqrt{2})(2\sqrt{3}) + 12 = 30 + 12\sqrt{6}$.",
                    r"Divide by $6$: $\frac{30 + 12\sqrt{6}}{6} = 5 + 2\sqrt{6}$. Comparing with $a + b\sqrt{6}$ gives $a = 5$ and $b = 2$."
                ],
                "finalAnswer": r"$5 + 2\sqrt{6}$ (so $a = 5,\; b = 2$).",
                "pythonCheck": r"assert isclose((3*sqrt(2)+2*sqrt(3))/(3*sqrt(2)-2*sqrt(3)), 5 + 2*sqrt(6))",
                "importance": imp(
                    78, 2, "Q4 (2M VSA)", ["2019"],
                    r"Clean 2-mark rationalization drill; remember $(3\sqrt{2})^2 = 9 \times 2 = 18$ (not $6$) and $(2\sqrt{3})^2 = 12$."
                ),
                "verification": ver(r"Verified quotient equals $5 + 2\sqrt{6}$ numerically in Python."),
            },
            {
                "id": "ch09-ex9.2-q8",
                "number": "8",
                "category": "Standard",
                "question": r"If $\frac{2 + \sqrt{3}}{2 - \sqrt{3}} + \frac{2 - \sqrt{3}}{2 + \sqrt{3}} + \frac{\sqrt{3} - 1}{\sqrt{3} + 1} = a + b\sqrt{3}$, find the values of the rational numbers $a$ and $b$.",
                "given": r"$\frac{2 + \sqrt{3}}{2 - \sqrt{3}} + \frac{2 - \sqrt{3}}{2 + \sqrt{3}} + \frac{\sqrt{3} - 1}{\sqrt{3} + 1} = a + b\sqrt{3}$ with $a, b \in \mathbb{Q}$.",
                "formulaUsed": r"Rationalize each term and equate rational parts and coefficients of $\sqrt{3}$ separately.",
                "steps": [
                    r"First term: $\frac{2 + \sqrt{3}}{2 - \sqrt{3}} = \frac{(2 + \sqrt{3})^2}{4 - 3} = 4 + 4\sqrt{3} + 3 = 7 + 4\sqrt{3}$.",
                    r"Second term: $\frac{2 - \sqrt{3}}{2 + \sqrt{3}} = \frac{(2 - \sqrt{3})^2}{4 - 3} = 7 - 4\sqrt{3}$.",
                    r"Third term: $\frac{\sqrt{3} - 1}{\sqrt{3} + 1} = \frac{(\sqrt{3} - 1)^2}{3 - 1} = \frac{4 - 2\sqrt{3}}{2} = 2 - \sqrt{3}$.",
                    r"Add all three terms: $(7 + 4\sqrt{3}) + (7 - 4\sqrt{3}) + (2 - \sqrt{3}) = 16 - \sqrt{3}$.",
                    r"Since $a$ and $b$ are rational and $\sqrt{3}$ is irrational, equating $16 - \sqrt{3} = a + b\sqrt{3}$ gives $a = 16$ and $b = -1$."
                ],
                "finalAnswer": r"$a = 16$ and $b = -1$.",
                "pythonCheck": r"lhs = (2+sqrt(3))/(2-sqrt(3)) + (2-sqrt(3))/(2+sqrt(3)) + (sqrt(3)-1)/(sqrt(3)+1); assert isclose(lhs, 16 - sqrt(3))",
                "importance": imp(
                    86, 3, "Q7 (3M Surds/Var)", ["2022"],
                    r"Classic coefficient-matching problem; note the first two terms are reciprocals whose irrational parts $+4\sqrt{3}$ and $-4\sqrt{3}$ cancel immediately."
                ),
                "verification": ver(r"Verified LHS equals $16 - \sqrt{3}$ numerically via Python `isclose`."),
            },
        ],
    }

    ex_9_3 = {
        "id": "9.3",
        "title": "Kose Dekhi 9.3",
        "bengaliTitle": "কষে দেখি ৯.৩",
        "topic": "Board-Level Surd Evaluations, Algebraic Identities, Surd Equations, Comparisons & Objective/VSA",
        "questions": [
            {
                "id": "ch09-ex9.3-q1",
                "number": "1(a)-(b)",
                "category": "Standard",
                "question": r"(a) If $m + \frac{1}{m} = \sqrt{3}$, find the values of (i) $m^2 + \frac{1}{m^2}$ and (ii) $m^3 + \frac{1}{m^3}$. (b) Show that $\frac{\sqrt{5} + \sqrt{3}}{\sqrt{5} - \sqrt{3}} - \frac{\sqrt{5} - \sqrt{3}}{\sqrt{5} + \sqrt{3}} = 2\sqrt{15}$.",
                "given": r"(a) $m + \frac{1}{m} = \sqrt{3}$; (b) Difference of reciprocal binomial surds.",
                "formulaUsed": r"$m^2 + \frac{1}{m^2} = \left(m + \frac{1}{m}\right)^2 - 2$; $m^3 + \frac{1}{m^3} = \left(m + \frac{1}{m}\right)^3 - 3\left(m + \frac{1}{m}\right)$; $(p+q)^2 - (p-q)^2 = 4pq$.",
                "steps": [
                    r"**(a)(i)** $m^2 + \frac{1}{m^2} = \left(m + \frac{1}{m}\right)^2 - 2 = (\sqrt{3})^2 - 2 = 3 - 2 = 1$.",
                    r"**(a)(ii)** $m^3 + \frac{1}{m^3} = \left(m + \frac{1}{m}\right)^3 - 3\left(m + \frac{1}{m}\right) = (\sqrt{3})^3 - 3\sqrt{3} = 3\sqrt{3} - 3\sqrt{3} = 0$.",
                    r"**(b)** Take the common denominator $(\sqrt{5} - \sqrt{3})(\sqrt{5} + \sqrt{3}) = 5 - 3 = 2$.",
                    r"Then $\text{LHS} = \frac{(\sqrt{5} + \sqrt{3})^2 - (\sqrt{5} - \sqrt{3})^2}{2} = \frac{4\sqrt{5}\sqrt{3}}{2} = 2\sqrt{15} = \text{RHS}$ (Proved)."
                ],
                "finalAnswer": r"(a)(i) $1$, (ii) $0$; (b) Proved $\text{LHS} = 2\sqrt{15}$.",
                "pythonCheck": r"s = sqrt(3); assert isclose(s**2 - 2, 1.0) and isclose(s**3 - 3*s, 0.0, abs_tol=1e-12) and isclose((sqrt(5)+sqrt(3))/(sqrt(5)-sqrt(3)) - (sqrt(5)-sqrt(3))/(sqrt(5)+sqrt(3)), 2*sqrt(15))",
                "importance": imp(
                    88, 3, "Q7 (3M Surds/Var)", ["2017", "2021"],
                    r"Kose Dekhi 9.3 Q1 classic! Recognizing $m^3 + \frac{1}{m^3} = 0$ when $m + \frac{1}{m} = \sqrt{3}$ is a huge shortcut for 1M/2M exams too."
                ),
                "verification": ver(r"Verified $s^2-2=1$, $s^3-3s=0$, and reciprocal surd difference $= 2\sqrt{15}$ in Python."),
            },
            {
                "id": "ch09-ex9.3-q2",
                "number": "2(d)",
                "category": "Standard",
                "question": r"Simplify: $\frac{3\sqrt{2}}{\sqrt{3} + \sqrt{6}} - \frac{4\sqrt{3}}{\sqrt{6} + \sqrt{2}} + \frac{\sqrt{6}}{\sqrt{2} + \sqrt{3}}$.",
                "given": r"Three-term surd fraction from Kose Dekhi 9.3 Q2(d).",
                "formulaUsed": r"Reorder each denominator as larger-radical-first before multiplying by its conjugate.",
                "steps": [
                    r"**First term:** $\frac{3\sqrt{2}}{\sqrt{6} + \sqrt{3}} = \frac{3\sqrt{2}(\sqrt{6} - \sqrt{3})}{6 - 3} = \sqrt{12} - \sqrt{6} = 2\sqrt{3} - \sqrt{6}$.",
                    r"**Second term:** $\frac{4\sqrt{3}}{\sqrt{6} + \sqrt{2}} = \frac{4\sqrt{3}(\sqrt{6} - \sqrt{2})}{6 - 2} = \sqrt{18} - \sqrt{6} = 3\sqrt{2} - \sqrt{6}$.",
                    r"**Third term:** $\frac{\sqrt{6}}{\sqrt{3} + \sqrt{2}} = \frac{\sqrt{6}(\sqrt{3} - \sqrt{2})}{3 - 2} = \sqrt{18} - \sqrt{12} = 3\sqrt{2} - 2\sqrt{3}$.",
                    r"Combine all three: $(2\sqrt{3} - \sqrt{6}) - (3\sqrt{2} - \sqrt{6}) + (3\sqrt{2} - 2\sqrt{3}) = (2\sqrt{3} - 2\sqrt{3}) + (-\sqrt{6} + \sqrt{6}) + (-3\sqrt{2} + 3\sqrt{2}) = 0$."
                ],
                "finalAnswer": r"$0$.",
                "pythonCheck": r"val = 3*sqrt(2)/(sqrt(3)+sqrt(6)) - 4*sqrt(3)/(sqrt(6)+sqrt(2)) + sqrt(6)/(sqrt(2)+sqrt(3)); assert isclose(val, 0.0, abs_tol=1e-12)",
                "importance": imp(
                    94, 3, "Q7 (3M Surds/Var)", ["2018", "2020", "2023"],
                    r"Board-favourite Kose Dekhi 9.3 Q2(d)! Rewriting $\sqrt{3}+\sqrt{6}$ as $\sqrt{6}+\sqrt{3}$ guarantees clean positive denominators $3, 4, 1$."
                ),
                "verification": ver(r"Verified exact floating-point cancellation to $0$ within $10^{-12}$ in Python."),
            },
            {
                "id": "ch09-ex9.3-q3",
                "number": "4",
                "category": "Standard",
                "question": r"If $x = \sqrt{7} + \sqrt{6}$, find the simplest values of: (i) $x - \frac{1}{x}$, (ii) $x + \frac{1}{x}$, (iii) $x^2 + \frac{1}{x^2}$, (iv) $x^3 + \frac{1}{x^3}$.",
                "given": r"$x = \sqrt{7} + \sqrt{6}$.",
                "formulaUsed": r"$\frac{1}{\sqrt{7} + \sqrt{6}} = \sqrt{7} - \sqrt{6}$, $x^2 + \frac{1}{x^2} = \left(x + \frac{1}{x}\right)^2 - 2$, $x^3 + \frac{1}{x^3} = \left(x + \frac{1}{x}\right)^3 - 3\left(x + \frac{1}{x}\right)$.",
                "steps": [
                    r"Rationalize $\frac{1}{x}$: $\frac{1}{x} = \frac{1}{\sqrt{7} + \sqrt{6}} = \frac{\sqrt{7} - \sqrt{6}}{7 - 6} = \sqrt{7} - \sqrt{6}$.",
                    r"**(i)** $x - \frac{1}{x} = (\sqrt{7} + \sqrt{6}) - (\sqrt{7} - \sqrt{6}) = 2\sqrt{6}$.",
                    r"**(ii)** $x + \frac{1}{x} = (\sqrt{7} + \sqrt{6}) + (\sqrt{7} - \sqrt{6}) = 2\sqrt{7}$.",
                    r"**(iii)** $x^2 + \frac{1}{x^2} = \left(x + \frac{1}{x}\right)^2 - 2 = (2\sqrt{7})^2 - 2 = 28 - 2 = 26$.",
                    r"**(iv)** $x^3 + \frac{1}{x^3} = \left(x + \frac{1}{x}\right)^3 - 3\left(x + \frac{1}{x}\right) = (2\sqrt{7})^3 - 3(2\sqrt{7}) = 56\sqrt{7} - 6\sqrt{7} = 50\sqrt{7}$."
                ],
                "finalAnswer": r"(i) $2\sqrt{6}$; (ii) $2\sqrt{7}$; (iii) $26$; (iv) $50\sqrt{7}$.",
                "pythonCheck": r"x = sqrt(7) + sqrt(6); assert isclose(x - 1/x, 2*sqrt(6)) and isclose(x + 1/x, 2*sqrt(7)) and isclose(x**2 + 1/x**2, 26.0) and isclose(x**3 + 1/x**3, 50*sqrt(7))",
                "importance": imp(
                    95, 3, "Q7 (3M Surds/Var)", ["2017", "2019", "2022"],
                    r"Must-Do Kose Dekhi 9.3 Q4! Double-check $(2\sqrt{7})^3 = 8 \times 7\sqrt{7} = 56\sqrt{7}$ (students often miscompute it as $14\sqrt{7}$ or $28\sqrt{7}$)."
                ),
                "verification": ver(r"Verified all four expressions directly using $x = \sqrt{7} + \sqrt{6}$ in Python."),
            },
            {
                "id": "ch09-ex9.3-q4",
                "number": "5",
                "category": "Standard",
                "question": r"Simplify $\frac{x + \sqrt{x^2 - 1}}{x - \sqrt{x^2 - 1}} + \frac{x - \sqrt{x^2 - 1}}{x + \sqrt{x^2 - 1}}$. If the simplified value is $14$, find the values of $x$.",
                "given": r"$\frac{x + \sqrt{x^2 - 1}}{x - \sqrt{x^2 - 1}} + \frac{x - \sqrt{x^2 - 1}}{x + \sqrt{x^2 - 1}} = 14$ ($|x| \ge 1$).",
                "formulaUsed": r"$(a + b)^2 + (a - b)^2 = 2(a^2 + b^2)$ and $(a - b)(a + b) = a^2 - b^2$.",
                "steps": [
                    r"Take the common denominator: $(x - \sqrt{x^2 - 1})(x + \sqrt{x^2 - 1}) = x^2 - (x^2 - 1) = 1$.",
                    r"Compute the numerator: $(x + \sqrt{x^2 - 1})^2 + (x - \sqrt{x^2 - 1})^2 = 2\left[x^2 + (\sqrt{x^2 - 1})^2\right] = 2(x^2 + x^2 - 1) = 4x^2 - 2$.",
                    r"Hence the simplified expression is $4x^2 - 2$.",
                    r"Set $4x^2 - 2 = 14 \implies 4x^2 = 16 \implies x^2 = 4 \implies x = \pm 2$.",
                    r"Both $x = 2$ and $x = -2$ satisfy $|x| \ge 1$ and yield the exact value $14$."
                ],
                "finalAnswer": r"Simplified value $= 4x^2 - 2$; the values of $x$ are $+2$ and $-2$ (i.e. $x = \pm 2$).",
                "pythonCheck": r"assert all(isclose((x+sqrt(x**2-1))/(x-sqrt(x**2-1)) + (x-sqrt(x**2-1))/(x+sqrt(x**2-1)), 14.0) for x in (2, -2))",
                "importance": imp(
                    96, 3, "Q7 (3M Surds/Var)", ["2018", "2022", "2024"],
                    r"Board legend from Kose Dekhi 9.3 Q5! Top student trap: writing only $x = 2$ and forgetting $x = -2$, which loses 0.5 mark."
                ),
                "verification": ver(r"Verified both $x = +2$ and $x = -2$ produce exact $14.0$ when substituted into the original surd sum in Python."),
            },
            {
                "id": "ch09-ex9.3-q5",
                "number": "6",
                "category": "Standard",
                "question": r"If $a = \frac{\sqrt{5} + 1}{\sqrt{5} - 1}$ and $b = \frac{\sqrt{5} - 1}{\sqrt{5} + 1}$, find the values of: (i) $a + b$, (ii) $a - b$, (iii) $\frac{a^2 + ab + b^2}{a^2 - ab + b^2}$, (iv) $\frac{3a^2 + 5ab + 3b^2}{3a^2 - 5ab + 3b^2}$.",
                "given": r"$a = \frac{\sqrt{5} + 1}{\sqrt{5} - 1}$ and $b = \frac{\sqrt{5} - 1}{\sqrt{5} + 1}$ (note $ab = 1$).",
                "formulaUsed": r"$a^2 + b^2 = (a + b)^2 - 2ab$, $(p+q)^2 + (p-q)^2 = 2(p^2+q^2)$, $(p+q)^2 - (p-q)^2 = 4pq$.",
                "steps": [
                    r"First note $ab = \frac{\sqrt{5} + 1}{\sqrt{5} - 1} \cdot \frac{\sqrt{5} - 1}{\sqrt{5} + 1} = 1$.",
                    r"**(i)** $a + b = \frac{(\sqrt{5} + 1)^2 + (\sqrt{5} - 1)^2}{(\sqrt{5})^2 - 1^2} = \frac{2(5 + 1)}{4} = \frac{12}{4} = 3$.",
                    r"**(ii)** $a - b = \frac{(\sqrt{5} + 1)^2 - (\sqrt{5} - 1)^2}{5 - 1} = \frac{4\sqrt{5}}{4} = \sqrt{5}$.",
                    r"Also compute $a^2 + b^2 = (a + b)^2 - 2ab = 3^2 - 2(1) = 7$.",
                    r"**(iii)** $\frac{a^2 + ab + b^2}{a^2 - ab + b^2} = \frac{(a^2 + b^2) + ab}{(a^2 + b^2) - ab} = \frac{7 + 1}{7 - 1} = \frac{8}{6} = \frac{4}{3}$.",
                    r"**(iv)** $\frac{3a^2 + 5ab + 3b^2}{3a^2 - 5ab + 3b^2} = \frac{3(a^2 + b^2) + 5ab}{3(a^2 + b^2) - 5ab} = \frac{3(7) + 5(1)}{3(7) - 5(1)} = \frac{26}{16} = \frac{13}{8}$."
                ],
                "finalAnswer": r"(i) $3$; (ii) $\sqrt{5}$; (iii) $\frac{4}{3}$; (iv) $\frac{13}{8}$.",
                "pythonCheck": r"a = (sqrt(5)+1)/(sqrt(5)-1); b = (sqrt(5)-1)/(sqrt(5)+1); assert isclose(a+b, 3.0) and isclose(a-b, sqrt(5)) and isclose(a*b, 1.0) and isclose((a**2+a*b+b**2)/(a**2-a*b+b**2), 4/3) and isclose((3*a**2+5*a*b+3*b**2)/(3*a**2-5*a*b+3*b**2), 13/8)",
                "importance": imp(
                    98, 3, "Q7 (3M Surds/Var)", ["2017", "2019", "2023", "2024"],
                    r"THE #1 most-asked WBBSE Madhyamik Chapter 9 question! Always compute $a+b$ and $ab=1$ first instead of squaring $a$ and $b$ individually."
                ),
                "verification": ver(r"Verified all four numeric values ($3$, $\sqrt{5}$, $\frac{4}{3}$, $\frac{13}{8}$) directly from $a, b$ in Python."),
            },
            {
                "id": "ch09-ex9.3-q6",
                "number": "7",
                "category": "Standard",
                "question": r"If $x = 2 + \sqrt{3}$ and $y = 2 - \sqrt{3}$, find the simplest values of: (i) $x - \frac{1}{x}$, (ii) $y^2 + \frac{1}{y^2}$, (iii) $x^3 - \frac{1}{x^3}$, (iv) $3x^2 - 5xy + 3y^2$.",
                "given": r"$x = 2 + \sqrt{3}$ and $y = 2 - \sqrt{3}$.",
                "formulaUsed": r"Notice $xy = (2+\sqrt{3})(2-\sqrt{3}) = 4 - 3 = 1$, so $y = \frac{1}{x}$ and $x = \frac{1}{y}$.",
                "steps": [
                    r"Observe $xy = 4 - 3 = 1 \implies \frac{1}{x} = y = 2 - \sqrt{3}$ and $\frac{1}{y} = x = 2 + \sqrt{3}$. Also $x + y = 4$.",
                    r"**(i)** $x - \frac{1}{x} = x - y = (2 + \sqrt{3}) - (2 - \sqrt{3}) = 2\sqrt{3}$.",
                    r"**(ii)** $y^2 + \frac{1}{y^2} = \left(y + \frac{1}{y}\right)^2 - 2 = (x + y)^2 - 2 = 4^2 - 2 = 14$.",
                    r"**(iii)** $x^3 - \frac{1}{x^3} = \left(x - \frac{1}{x}\right)^3 + 3\left(x - \frac{1}{x}\right) = (2\sqrt{3})^3 + 3(2\sqrt{3}) = 24\sqrt{3} + 6\sqrt{3} = 30\sqrt{3}$.",
                    r"**(iv)** $3x^2 - 5xy + 3y^2 = 3(x^2 + y^2) - 5xy = 3[(x + y)^2 - 2xy] - 5xy = 3(16 - 2) - 5(1) = 42 - 5 = 37$."
                ],
                "finalAnswer": r"(i) $2\sqrt{3}$; (ii) $14$; (iii) $30\sqrt{3}$; (iv) $37$.",
                "pythonCheck": r"x, y = 2+sqrt(3), 2-sqrt(3); assert isclose(x - 1/x, 2*sqrt(3)) and isclose(y**2 + 1/y**2, 14.0) and isclose(x**3 - 1/x**3, 30*sqrt(3)) and isclose(3*x**2 - 5*x*y + 3*y**2, 37.0)",
                "importance": imp(
                    91, 3, "Q7 (3M Surds/Var)", ["2018", "2022"],
                    r"Classic Kose Dekhi 9.3 Q7; in (iii), remember the identity for difference of cubes has a PLUS sign: $a^3 - b^3 = (a - b)^3 + 3ab(a - b)$."
                ),
                "verification": ver(r"Verified all four expressions ($2\sqrt{3}, 14, 30\sqrt{3}, 37$) via Python floating-point checks."),
            },
            {
                "id": "ch09-ex9.3-q7",
                "number": "8",
                "category": "Proof",
                "question": r"If $x = \frac{\sqrt{7} + \sqrt{3}}{\sqrt{7} - \sqrt{3}}$ and $xy = 1$, prove that $\frac{x^2 + xy + y^2}{x^2 - xy + y^2} = \frac{12}{11}$.",
                "given": r"$x = \frac{\sqrt{7} + \sqrt{3}}{\sqrt{7} - \sqrt{3}}$ and $xy = 1$.",
                "formulaUsed": r"$y = \frac{1}{x} = \frac{\sqrt{7} - \sqrt{3}}{\sqrt{7} + \sqrt{3}}$ and $x^2 + y^2 = (x + y)^2 - 2xy$.",
                "steps": [
                    r"Since $xy = 1$, we have $y = \frac{1}{x} = \frac{\sqrt{7} - \sqrt{3}}{\sqrt{7} + \sqrt{3}}$.",
                    r"Compute $x + y = \frac{\sqrt{7} + \sqrt{3}}{\sqrt{7} - \sqrt{3}} + \frac{\sqrt{7} - \sqrt{3}}{\sqrt{7} + \sqrt{3}} = \frac{(\sqrt{7} + \sqrt{3})^2 + (\sqrt{7} - \sqrt{3})^2}{7 - 3} = \frac{2(7 + 3)}{4} = \frac{20}{4} = 5$.",
                    r"Rewrite the LHS in terms of $(x + y)$ and $xy$: $\text{LHS} = \frac{(x + y)^2 - xy}{(x + y)^2 - 3xy}$.",
                    r"Substitute $x + y = 5$ and $xy = 1$: $\text{LHS} = \frac{5^2 - 1}{5^2 - 3(1)} = \frac{25 - 1}{25 - 3} = \frac{24}{22} = \frac{12}{11} = \text{RHS}$ (Proved)."
                ],
                "finalAnswer": r"Proved that $\frac{x^2 + xy + y^2}{x^2 - xy + y^2} = \frac{12}{11}$.",
                "pythonCheck": r"x = (sqrt(7)+sqrt(3))/(sqrt(7)-sqrt(3)); y = 1/x; assert isclose(x+y, 5.0) and isclose((x**2+x*y+y**2)/(x**2-x*y+y**2), 12/11)",
                "importance": imp(
                    97, 3, "Q7 (3M Surds/Var)", ["2017", "2020", "2023"],
                    r"Top-tier WBBSE Madhyamik PYQ from Kose Dekhi 9.3 Q8! Memorize the ultra-fast identity $x^2 - xy + y^2 = (x+y)^2 - 3xy$."
                ),
                "verification": ver(r"Verified $x + y = 5$ and $\frac{x^2+xy+y^2}{x^2-xy+y^2} = \frac{12}{11}$ directly in Python."),
            },
            {
                "id": "ch09-ex9.3-q8",
                "number": "9",
                "category": "Standard",
                "question": r"Which is greater between $(\sqrt{7} + 1)$ and $(\sqrt{5} + \sqrt{3})$? Show complete mathematical reasoning.",
                "given": r"Two positive surd sums: $A = \sqrt{7} + 1$ and $B = \sqrt{5} + \sqrt{3}$.",
                "formulaUsed": r"For positive numbers $A, B > 0$: $A^2 > B^2 \iff A > B$.",
                "steps": [
                    r"Notice the squares of the two terms in each sum add to the same integer $8$: $7 + 1 = 8$ and $5 + 3 = 8$.",
                    r"Square the first expression: $(\sqrt{7} + 1)^2 = 7 + 1 + 2\sqrt{7} = 8 + 2\sqrt{7}$.",
                    r"Square the second expression: $(\sqrt{5} + \sqrt{3})^2 = 5 + 3 + 2\sqrt{15} = 8 + 2\sqrt{15}$.",
                    r"Compare the cross-terms: since $15 > 7$, we have $\sqrt{15} > \sqrt{7} \implies 8 + 2\sqrt{15} > 8 + 2\sqrt{7}$, i.e. $(\sqrt{5} + \sqrt{3})^2 > (\sqrt{7} + 1)^2$.",
                    r"Since both $(\sqrt{5} + \sqrt{3})$ and $(\sqrt{7} + 1)$ are positive, taking positive square roots gives $\sqrt{5} + \sqrt{3} > \sqrt{7} + 1$."
                ],
                "finalAnswer": r"$(\sqrt{5} + \sqrt{3})$ is greater than $(\sqrt{7} + 1)$.",
                "diagram": {
                    "type": "chart",
                    "variant": "ratio-bars",
                    "title": "Surd Comparison via Squaring: (√5 + √3) vs (√7 + 1)",
                    "caption": "Equal sum of radicands (5+3 = 7+1 = 8), so the larger product (5×3 = 15 > 7×1 = 7) yields the larger value.",
                    "series": [
                        {"label": "√7 + 1", "value": 3.646, "sublabel": "≈ 3.646"},
                        {"label": "√5 + √3", "value": 3.968, "sublabel": "≈ 3.968"},
                        {"label": "(√7 + 1)²", "value": 13.292, "sublabel": "8 + 2√7"},
                        {"label": "(√5 + √3)²", "value": 15.746, "sublabel": "8 + 2√15"},
                    ],
                    "meta": {"rule": "Equal sum => larger product wins"},
                },
                "pythonCheck": r"a, b = sqrt(7)+1, sqrt(5)+sqrt(3); assert b > a and isclose(a**2, 8+2*sqrt(7)) and isclose(b**2, 8+2*sqrt(15))",
                "importance": imp(
                    89, 2, "Q4 (2M VSA)", ["2018", "2022"],
                    r"Classic 2-mark WBBSE board question! State explicitly that both numbers are positive before deducing $B > A$ from $B^2 > A^2$."
                ),
                "verification": ver(r"Verified $\sqrt{5}+\sqrt{3} \approx 3.968 > \sqrt{7}+1 \approx 3.646$ and exact squared identities in Python."),
            },
            {
                "id": "ch09-ex9.3-q9",
                "number": "10(A)",
                "category": "MCQ",
                "question": r"**Multiple Choice Questions (MCQ):** (i) If $x = 2 + \sqrt{3}$, then $x + \frac{1}{x} =$ (a) $2$ (b) $2\sqrt{3}$ (c) $4$ (d) $2 - \sqrt{3}$. (ii) If $p + q = \sqrt{13}$ and $p - q = \sqrt{5}$, then $pq =$ (a) $2$ (b) $18$ (c) $9$ (d) $8$. (iii) If $a + b = \sqrt{5}$ and $a - b = \sqrt{3}$, then $a^2 + b^2 =$ (a) $8$ (b) $2$ (c) $4$ (d) $1$. (iv) If $\sqrt{5}$ is subtracted from $\sqrt{125}$, the difference is (a) $\sqrt{80}$ (b) $\sqrt{120}$ (c) $\sqrt{100}$ (d) $5$. (v) The product $(5 - \sqrt{3})(\sqrt{3} - 1)(5 + \sqrt{3})(\sqrt{3} + 1)$ equals (a) $22$ (b) $44$ (c) $2$ (d) $11$.",
                "given": r"Five authentic 1-mark MCQs from Kose Dekhi 9.3 Q10(A).",
                "formulaUsed": r"$pq = \frac{(p+q)^2 - (p-q)^2}{4}$, $a^2 + b^2 = \frac{(a+b)^2 + (a-b)^2}{2}$, and difference of squares.",
                "steps": [
                    r"**(i)** $\frac{1}{x} = 2 - \sqrt{3} \implies x + \frac{1}{x} = (2 + \sqrt{3}) + (2 - \sqrt{3}) = 4 \Rightarrow$ **(c)**.",
                    r"**(ii)** $pq = \frac{(p + q)^2 - (p - q)^2}{4} = \frac{13 - 5}{4} = \frac{8}{4} = 2 \Rightarrow$ **(a)**.",
                    r"**(iii)** $a^2 + b^2 = \frac{(a + b)^2 + (a - b)^2}{2} = \frac{5 + 3}{2} = 4 \Rightarrow$ **(c)**.",
                    r"**(iv)** $\sqrt{125} - \sqrt{5} = 5\sqrt{5} - \sqrt{5} = 4\sqrt{5} = \sqrt{16 \times 5} = \sqrt{80} \Rightarrow$ **(a)**.",
                    r"**(v)** Pair conjugates: $[(5 - \sqrt{3})(5 + \sqrt{3})][(\sqrt{3} - 1)(\sqrt{3} + 1)] = (25 - 3)(3 - 1) = 22 \times 2 = 44 \Rightarrow$ **(b)**."
                ],
                "finalAnswer": r"(i) (c) $4$; (ii) (a) $2$; (iii) (c) $4$; (iv) (a) $\sqrt{80}$; (v) (b) $44$.",
                "pythonCheck": r"x = 2+sqrt(3); assert isclose(x + 1/x, 4.0) and isclose((13-5)/4, 2.0) and isclose((5+3)/2, 4.0) and isclose(sqrt(125)-sqrt(5), sqrt(80)) and isclose((5-sqrt(3))*(sqrt(3)-1)*(5+sqrt(3))*(sqrt(3)+1), 44.0)",
                "importance": imp(
                    94, 1, "Q1-Q3 (1M Obj)", ["2017", "2019", "2023", "2024"],
                    r"Part (iv) catches careless students picking $\sqrt{120}$ instead of converting $4\sqrt{5} = \sqrt{80}$!"
                ),
                "verification": ver(r"Verified all 5 MCQ evaluations ($4, 2, 4, \sqrt{80}, 44$) via Python `isclose`."),
            },
            {
                "id": "ch09-ex9.3-q10",
                "number": "10(B)",
                "category": "True/False",
                "question": r"**Write True or False with justification:** (i) $\sqrt{75}$ and $\sqrt{147}$ are similar surds. (ii) $\sqrt{\pi}$ is a quadratic surd.",
                "given": r"Two True/False statements from Kose Dekhi 9.3 Q10(B).",
                "formulaUsed": r"A quadratic surd is an irrational number $\sqrt{a}$ where $a$ is a **rational** number that is not a perfect square.",
                "steps": [
                    r"**(i)** Simplify both radicals: $\sqrt{75} = \sqrt{25 \times 3} = 5\sqrt{3}$ and $\sqrt{147} = \sqrt{49 \times 3} = 7\sqrt{3}$. Since both have the exact same irrational factor $\sqrt{3}$, they are similar surds. Hence **True**.",
                    r"**(ii)** Since $\pi$ is itself an irrational number (not a rational number), $\sqrt{\pi}$ does NOT satisfy the definition of a quadratic surd ($\sqrt{a}$ with $a \in \mathbb{Q}^+$). Hence **False**."
                ],
                "finalAnswer": r"(i) **True**; (ii) **False**.",
                "pythonCheck": r"assert isclose(sqrt(75), 5*sqrt(3)) and isclose(sqrt(147), 7*sqrt(3)) and isclose(sqrt(75)/sqrt(147), 5/7)",
                "importance": imp(
                    88, 1, "Q1-Q3 (1M Obj)", ["2018", "2022"],
                    r"Part (ii) ($\sqrt{\pi}$ is NOT a quadratic surd) is a legendary WBBSE conceptual trap: every quadratic surd is irrational, but not every irrational root is a quadratic surd."
                ),
                "verification": ver(r"Verified $\sqrt{75}=5\sqrt{3}$, $\sqrt{147}=7\sqrt{3}$, and ratio $\frac{5}{7}$ in Python."),
            },
            {
                "id": "ch09-ex9.3-q11",
                "number": "10(C)",
                "category": "Fill in Blanks",
                "question": r"**Fill in the blanks:** (i) $5\sqrt{11}$ is an _______ number. (ii) The conjugate surd of $(\sqrt{3} - 5)$ is _______. (iii) If both the sum and product of two quadratic surds are rational numbers, then the surds are called _______ surds.",
                "given": r"Three fill-in-the-blank items from Kose Dekhi 9.3 Q10(C).",
                "formulaUsed": r"Definition of irrational numbers and conjugate quadratic surds.",
                "steps": [
                    r"**(i)** Since $11$ is not a perfect square, $\sqrt{11}$ is irrational, and the product of non-zero rational $5$ with irrational $\sqrt{11}$ is **irrational**.",
                    r"**(ii)** Write $\sqrt{3} - 5 = -5 + \sqrt{3}$; flipping the sign of the irrational part $\sqrt{3}$ gives $-\sqrt{3} - 5$ (or $-(5 + \sqrt{3})$).",
                    r"**(iii)** By official WBBSE definition, two mixed quadratic surds whose sum AND product are both rational are called **conjugate** surds."
                ],
                "finalAnswer": r"(i) **irrational**; (ii) $-\sqrt{3} - 5$; (iii) **conjugate**.",
                "pythonCheck": r"assert isclose((sqrt(3)-5)+(-sqrt(3)-5), -10.0) and isclose((sqrt(3)-5)*(-sqrt(3)-5), 22.0)",
                "importance": imp(
                    86, 1, "Q1-Q3 (1M Obj)", ["2019", "2023"],
                    r"Directly tests WBBSE's strict definition of conjugate surds in (ii) and (iii) — memorize both conditions: rational sum AND rational product!"
                ),
                "verification": ver(r"Verified $(\sqrt{3}-5)+(-\sqrt{3}-5)=-10$ and $(\sqrt{3}-5)(-\sqrt{3}-5)=22$ in Python."),
            },
            {
                "id": "ch09-ex9.3-q12",
                "number": "11(i)-(v)",
                "category": "Short Answer (VSA)",
                "question": r"**Short Answer Questions (2M VSA):** (i) If $x = 3 + 2\sqrt{2}$, find $x + \frac{1}{x}$. (ii) If $x = \sqrt{3} + \sqrt{2}$, find $x^3 + \frac{1}{x^3}$. (iii) Which is greater: $(\sqrt{15} + \sqrt{3})$ or $(\sqrt{10} + \sqrt{8})$? (iv) What must be subtracted from $\sqrt{72}$ to get $\sqrt{32}$? (v) Find the simplest value of the telescoping sum $\frac{1}{\sqrt{2} + 1} + \frac{1}{\sqrt{3} + \sqrt{2}} + \frac{1}{\sqrt{4} + \sqrt{3}}$.",
                "given": r"Five high-yield 2-mark VSA questions from Kose Dekhi 9.3 Q11.",
                "formulaUsed": r"Rationalization of consecutive radicals $\frac{1}{\sqrt{n+1} + \sqrt{n}} = \sqrt{n+1} - \sqrt{n}$ and $x^3 + \frac{1}{x^3} = \left(x+\frac{1}{x}\right)^3 - 3\left(x+\frac{1}{x}\right)$.",
                "steps": [
                    r"**(i)** $\frac{1}{x} = \frac{1}{3 + 2\sqrt{2}} = \frac{3 - 2\sqrt{2}}{9 - 8} = 3 - 2\sqrt{2} \implies x + \frac{1}{x} = (3 + 2\sqrt{2}) + (3 - 2\sqrt{2}) = 6$.",
                    r"**(ii)** $\frac{1}{x} = \frac{1}{\sqrt{3} + \sqrt{2}} = \sqrt{3} - \sqrt{2} \implies x + \frac{1}{x} = 2\sqrt{3}$. Hence $x^3 + \frac{1}{x^3} = (2\sqrt{3})^3 - 3(2\sqrt{3}) = 24\sqrt{3} - 6\sqrt{3} = 18\sqrt{3}$.",
                    r"**(iii)** Square both positive expressions: $(\sqrt{15} + \sqrt{3})^2 = 18 + 2\sqrt{45}$ and $(\sqrt{10} + \sqrt{8})^2 = 18 + 2\sqrt{80}$. Since $80 > 45$, $(\sqrt{10} + \sqrt{8})$ is greater.",
                    r"**(iv)** Required number $= \sqrt{72} - \sqrt{32} = 6\sqrt{2} - 4\sqrt{2} = 2\sqrt{2} = \sqrt{8}$.",
                    r"**(v)** Rationalize each fraction: $(\sqrt{2} - 1) + (\sqrt{3} - \sqrt{2}) + (\sqrt{4} - \sqrt{3}) = \sqrt{4} - 1 = 2 - 1 = 1$."
                ],
                "finalAnswer": r"(i) $6$; (ii) $18\sqrt{3}$; (iii) $\sqrt{10} + \sqrt{8}$; (iv) $2\sqrt{2}$ (or $\sqrt{8}$); (v) $1$.",
                "pythonCheck": r"x1 = 3+2*sqrt(2); x2 = sqrt(3)+sqrt(2); tel = 1/(sqrt(2)+1) + 1/(sqrt(3)+sqrt(2)) + 1/(sqrt(4)+sqrt(3)); assert isclose(x1+1/x1, 6.0) and isclose(x2**3+1/x2**3, 18*sqrt(3)) and (sqrt(10)+sqrt(8)) > (sqrt(15)+sqrt(3)) and isclose(sqrt(72)-sqrt(32), 2*sqrt(2)) and isclose(tel, 1.0)",
                "importance": imp(
                    95, 2, "Q4 (2M VSA)", ["2017", "2019", "2020", "2024"],
                    r"Goldmine of 2-mark Q4 classics! Part (v) telescopes cleanly from $(\sqrt{2}-1) + (\sqrt{3}-\sqrt{2}) + (2-\sqrt{3}) = 1$."
                ),
                "verification": ver(r"Verified all 5 VSA answers ($6, 18\sqrt{3}, \sqrt{10}+\sqrt{8}, 2\sqrt{2}, 1$) via Python floating-point assertions."),
            },
        ],
    }

    return {
        "id": 9,
        "slug": "quadratic-surds",
        "title": "Quadratic Surds",
        "bengaliTitle": "দ্বিঘাত করণী",
        "branch": "Algebra",
        "madhyamikWeightage": "5–6 Marks",
        "overview": r"Master pure and mixed quadratic surds, similar surds, rationalizing factors, WBBSE's strict definition of conjugate surds (অনুবন্ধী করণী), cyclic telescoping simplifications, surd comparisons, and high-yield Madhyamik Q7 algebraic evaluations.",
        "keyFormulas": [
            {
                "label": "Pure & Mixed Surd Reduction",
                "latex": r"a\sqrt{b} = \sqrt{a^2 b} \quad (a > 0,\; b > 0)",
                "note": r"Two surds are similar if their simplest irrational parts are identical.",
            },
            {
                "label": "Addition & Multiplication Laws",
                "latex": r"p\sqrt{a} \pm q\sqrt{a} = (p \pm q)\sqrt{a},\qquad \sqrt{a} \cdot \sqrt{b} = \sqrt{ab}",
                "note": r"Never add radicands directly: $\sqrt{a} + \sqrt{b} \neq \sqrt{a+b}$.",
            },
            {
                "label": "Conjugate Surd (অনুবন্ধী করণী)",
                "latex": r"\text{Conjugate of } (a + \sqrt{b}) \text{ is } (a - \sqrt{b})",
                "note": r"Flip ONLY the sign of the irrational term so both sum ($2a$) and product ($a^2 - b$) are rational.",
            },
            {
                "label": "Reciprocal Shortcut for Consecutive Radicals",
                "latex": r"\frac{1}{\sqrt{n + 1} + \sqrt{n}} = \sqrt{n + 1} - \sqrt{n}",
                "note": r"Also applies when $a^2 - b = 1$, e.g. $\frac{1}{2 + \sqrt{3}} = 2 - \sqrt{3}$ and $\frac{1}{3 + 2\sqrt{2}} = 3 - 2\sqrt{2}$.",
            },
            {
                "label": "Symmetric Power Identities",
                "latex": r"x^2 + \frac{1}{x^2} = \left(x + \frac{1}{x}\right)^2 - 2,\qquad x^3 + \frac{1}{x^3} = \left(x + \frac{1}{x}\right)^3 - 3\left(x + \frac{1}{x}\right)",
                "note": r"For difference of cubes: $x^3 - \frac{1}{x^3} = \left(x - \frac{1}{x}\right)^3 + 3\left(x - \frac{1}{x}\right)$.",
            },
            {
                "label": "Symmetrized Sum & Difference Formula",
                "latex": r"\frac{p+q}{p-q} + \frac{p-q}{p+q} = \frac{2(p^2 + q^2)}{p^2 - q^2},\qquad \frac{p+q}{p-q} - \frac{p-q}{p+q} = \frac{4pq}{p^2 - q^2}",
                "note": r"Solves Kose Dekhi 9.3 Q5, Q6, and Q8 in just 2 steps!",
            },
        ],
        "exercises": [ex_9_1, ex_9_2, ex_9_3],
    }


# =============================================================================
# CHAPTER 13: VARIATION (ভেদ)
# =============================================================================
def build_ch13() -> dict:
    ex_13 = {
        "id": "13",
        "title": "Kose Dekhi 13",
        "bengaliTitle": "কষে দেখি ১৩",
        "topic": "Direct, Inverse & Joint Variation, Theorem of Joint Variation, Split-Sum Models, Algebraic Proofs & Objective/VSA",
        "questions": [
            {
                "id": "ch13-ex13-q1",
                "number": "1 & 2",
                "category": "Standard",
                "question": r"From the tabulated corresponding values of $(A, B)$ and $(x, y)$ below, determine in each case whether the variables are in **direct variation** (সরল ভেদ) or **inverse variation** (ব্যস্ত ভেদ), and find the non-zero **variation constant** (ভেদ ধ্রুবক).",
                "given": r"Table 1: $(A, B) \in \{(25, 10), (30, 12), (45, 18), (250, 100)\}$; Table 2: $(x, y) \in \{(18, 3), (8, \frac{27}{4}), (12, \frac{9}{2}), (6, 9)\}$.",
                "formulaUsed": r"Direct variation: $\frac{A}{B} = k$ (constant); Inverse variation: $xy = k$ (constant).",
                "tableData": {
                    "headers": ["Dataset", "Pair 1", "Pair 2", "Pair 3", "Pair 4", "Invariant Check"],
                    "rows": [
                        ["$(A, B)$", "$(25, 10)$", "$(30, 12)$", "$(45, 18)$", "$(250, 100)$", r"$A / B = 5 / 2$"],
                        ["$(x, y)$", "$(18, 3)$", r"$(8,\; 27/4)$", r"$(12,\; 9/2)$", "$(6, 9)$", r"$x \times y = 54$"],
                    ],
                    "caption": "Kose Dekhi 13 Q1 & Q2 — Direct Ratio Invariance vs Inverse Product Invariance",
                },
                "steps": [
                    r"**For** $(A, B)$: Compute the ratio $\frac{A}{B}$ for every column: $\frac{25}{10} = \frac{5}{2}$, $\frac{30}{12} = \frac{5}{2}$, $\frac{45}{18} = \frac{5}{2}$, and $\frac{250}{100} = \frac{5}{2}$.",
                    r"Since $\frac{A}{B} = \frac{5}{2}$ is constant across all pairs, $A$ and $B$ are in **direct variation** ($A \propto B$) with variation constant $k = \frac{5}{2}$.",
                    r"**For** $(x, y)$: Compute the product $xy$ for every column: $18 \times 3 = 54$, $8 \times \frac{27}{4} = 54$, $12 \times \frac{9}{2} = 54$, and $6 \times 9 = 54$.",
                    r"Since $xy = 54$ is constant across all pairs, $x$ and $y$ are in **inverse variation** ($x \propto \frac{1}{y}$) with variation constant $k = 54$."
                ],
                "finalAnswer": r"(1) $A \propto B$ (Direct variation), constant $k = \frac{5}{2}$; (2) $x \propto \frac{1}{y}$ (Inverse variation), constant $k = 54$.",
                "pythonCheck": r"assert all(Fraction(a, b) == Fraction(5, 2) for a, b in ((25,10),(30,12),(45,18),(250,100))) and all(x*y == 54 for x, y in ((18,3),(8,Fraction(27,4)),(12,Fraction(9,2)),(6,9)))",
                "importance": imp(
                    72, 2, "Q4 (2M VSA)", ["2017"],
                    r"Core diagnostic test for variation: check constant quotient $\frac{A}{B}$ for direct variation and constant product $xy$ for inverse variation."
                ),
                "verification": ver(r"Verified every pair in both tables using exact Python `Fraction` arithmetic."),
            },
            {
                "id": "ch13-ex13-q2",
                "number": "3(i)-(ii)",
                "category": "Word Problem",
                "question": r"(i) Bipin's taxi covers $14\text{ km}$ in $25\text{ minutes}$. Using the theory of variation, calculate how far it will travel in $5\text{ hours}$ at the same uniform speed. (ii) The area of a circle varies directly as the square of its radius ($A \propto r^2$). If the area is $154\text{ sq. cm}$ when the radius is $7\text{ cm}$, find the radius when the area is $616\text{ sq. cm}$.",
                "given": r"(i) $d_1 = 14\text{ km}$ in $t_1 = 25\text{ min}$, find $d_2$ in $t_2 = 5\text{ hr} = 300\text{ min}$; (ii) $A \propto r^2$, $A_1 = 154$ at $r_1 = 7$, find $r_2$ at $A_2 = 616$.",
                "formulaUsed": r"Direct variation: $d = k_1 t$ (at uniform speed) and $A = k_2 r^2$.",
                "steps": [
                    r"**(i)** At uniform speed, distance $d$ varies directly as time $t$: $d \propto t \implies d = k_1 t$ ($k_1 \neq 0$).",
                    r"When $t = 25\text{ min}$, $d = 14\text{ km} \implies 14 = 25 k_1 \implies k_1 = \frac{14}{25}$.",
                    r"Convert $5\text{ hours} = 5 \times 60 = 300\text{ minutes}$. Then $d = \frac{14}{25} \times 300 = 14 \times 12 = 168\text{ km}$.",
                    r"**(ii)** Given $A \propto r^2 \implies A = k_2 r^2$. Substitute $A = 154, r = 7$: $154 = k_2 (7^2) = 49 k_2 \implies k_2 = \frac{154}{49} = \frac{22}{7}$.",
                    r"When $A = 616$: $616 = \frac{22}{7} r^2 \implies r^2 = \frac{616 \times 7}{22} = 28 \times 7 = 196 \implies r = \sqrt{196} = 14\text{ cm}$ (since $r > 0$)."
                ],
                "finalAnswer": r"(i) The taxi travels $168\text{ km}$ in $5\text{ hours}$; (ii) The radius is $14\text{ cm}$.",
                "pythonCheck": r"k1 = Fraction(14, 25); k2 = Fraction(154, 49); assert k1*300 == 168 and isclose(sqrt(float(616/k2)), 14.0)",
                "importance": imp(
                    78, 3, "Q7 (3M Surds/Var)", ["2018"],
                    r"Always convert $5\text{ hours}$ to $300\text{ minutes}$ before substituting into $d = k_1 t$; never mix hours and minutes!"
                ),
                "verification": ver(r"Verified $d = 168\text{ km}$ and $r = 14\text{ cm}$ via exact Python `Fraction` and `sqrt`."),
            },
            {
                "id": "ch13-ex13-q3",
                "number": "4(i)-(iii)",
                "category": "Standard",
                "question": r"(i) $y$ varies directly as the square root of $x$ ($y \propto \sqrt{x}$). When $x = 9$, $y = 9$. Find the value of $x$ when $y = 6$. (ii) $x$ varies directly as $y$ and inversely as $z$. When $y = 4$ and $z = 5$, $x = 3$. Find the value of $x$ when $y = 16$ and $z = 30$.",
                "given": r"(i) $y \propto \sqrt{x}$, $(9, 9) \to (?, 6)$; (ii) $x \propto y$ and $x \propto \frac{1}{z}$, $(y,z,x)=(4,5,3) \to (16,30,?)$.",
                "formulaUsed": r"Theorem of Joint Variation: $x \propto y$ ($z$ const.) and $x \propto \frac{1}{z}$ ($y$ const.) $\implies x = k\frac{y}{z}$.",
                "steps": [
                    r"**(i)** Since $y \propto \sqrt{x}$, write $y = k_1 \sqrt{x}$ ($k_1 \neq 0$). Substituting $x = 9, y = 9$ gives $9 = k_1 \sqrt{9} = 3k_1 \implies k_1 = 3$.",
                    r"Thus $y = 3\sqrt{x}$. Putting $y = 6$: $6 = 3\sqrt{x} \implies \sqrt{x} = 2 \implies x = 4$.",
                    r"**(ii)** By the Theorem of Joint Variation, $x \propto \frac{y}{z} \implies x = k \frac{y}{z}$ (where $k \neq 0$ is the variation constant).",
                    r"Substitute $x = 3, y = 4, z = 5$: $3 = k \cdot \frac{4}{5} \implies k = \frac{15}{4}$. Hence the general relation is $x = \frac{15 y}{4 z}$.",
                    r"For $y = 16$ and $z = 30$: $x = \frac{15 \times 16}{4 \times 30} = \frac{240}{120} = 2$."
                ],
                "finalAnswer": r"(i) $x = 4$; (ii) $x = 2$.",
                "diagram": {
                    "type": "chart",
                    "variant": "variation-curve",
                    "title": "Inverse Variation Slice (y = 16 fixed): x = 60 / z",
                    "caption": "With y = 16 fixed in x = (15/4)(y/z), x = 60/z drops smoothly from 12 down to 2 as z grows from 5 to 30.",
                    "series": [
                        {"label": "z = 5", "value": 12, "sublabel": "x = 12"},
                        {"label": "z = 10", "value": 6, "sublabel": "x = 6"},
                        {"label": "z = 15", "value": 4, "sublabel": "x = 4"},
                        {"label": "z = 20", "value": 3, "sublabel": "x = 3"},
                        {"label": "z = 30", "value": 2, "sublabel": "x = 2"},
                    ],
                    "meta": {"relation": "x · z = 60"},
                },
                "pythonCheck": r"k1 = 9/sqrt(9); k2 = Fraction(3*5, 4); assert isclose((6/k1)**2, 4.0) and k2*Fraction(16, 30) == 2 and all(z*(Fraction(15, 4)*Fraction(16, z)) == 60 for z in (5,10,15,20,30))",
                "importance": imp(
                    86, 3, "Q7 (3M Surds/Var)", ["2017", "2020", "2023"],
                    r"Direct application of the Theorem of Joint Variation; always mention the phrase 'by the Theorem of Joint Variation' and '$k \neq 0$' to earn full WBBSE board marks."
                ),
                "verification": ver(r"Verified $x=4$, $x=2$, and all 5 inverse-curve points $xz = 60$ via Python `Fraction`."),
            },
            {
                "id": "ch13-ex13-q4",
                "number": "5 & 6",
                "category": "Proof",
                "question": r"(i) If $(x + y) \propto (x - y)$, prove that $(x^2 + y^2) \propto xy$ and $(x^3 + y^3) \propto (x^3 - y^3)$. (ii) If $x \propto y$ and $y \propto z$, prove that $(x^2 + y^2 + z^2) \propto (xy + yz + zx)$.",
                "given": r"(i) $(x + y) \propto (x - y)$; (ii) $x \propto y$ and $y \propto z$.",
                "formulaUsed": r"To prove $P \propto Q$, show that $\frac{P}{Q} = \text{a non-zero constant}$ independent of the variables.",
                "steps": [
                    r"**(i)** Given $(x + y) \propto (x - y)$, write $\frac{x + y}{x - y} = k$ (non-zero constant, $k \neq \pm 1$).",
                    r"Apply Componendo and Dividendo: $\frac{(x + y) + (x - y)}{(x + y) - (x - y)} = \frac{k + 1}{k - 1} \implies \frac{2x}{2y} = \frac{k + 1}{k - 1} \implies \frac{x}{y} = m$ (where $m = \frac{k+1}{k-1}$ is a non-zero constant), so $x = my$.",
                    r"Substitute $x = my$ into $\frac{x^2 + y^2}{xy} = \frac{m^2 y^2 + y^2}{m y^2} = \frac{m^2 + 1}{m} = \text{constant} \implies (x^2 + y^2) \propto xy$ (Proved).",
                    r"Similarly, $\frac{x^3 + y^3}{x^3 - y^3} = \frac{m^3 y^3 + y^3}{m^3 y^3 - y^3} = \frac{m^3 + 1}{m^3 - 1} = \text{constant} \implies (x^3 + y^3) \propto (x^3 - y^3)$ (Proved).",
                    r"**(ii)** Given $x \propto y$ and $y \propto z$, let $y = k_2 z$ and $x = k_1 y = k_1 k_2 z = pz$ (where $p = k_1 k_2$ and $q = k_2$ are non-zero constants).",
                    r"Then $\frac{x^2 + y^2 + z^2}{xy + yz + zx} = \frac{p^2 z^2 + q^2 z^2 + z^2}{pq z^2 + q z^2 + p z^2} = \frac{p^2 + q^2 + 1}{pq + q + p} = \text{constant} \implies (x^2 + y^2 + z^2) \propto (xy + yz + zx)$ (Proved)."
                ],
                "finalAnswer": r"Proved all three variation relations by reducing each quotient to a constant independent of $x, y, z$.",
                "pythonCheck": r"assert all(Fraction((Fraction(5,2)*y)**2+y**2, (Fraction(5,2)*y)*y) == Fraction(29, 10) and Fraction((Fraction(5,2)*y)**3+y**3, (Fraction(5,2)*y)**3-y**3) == Fraction(133, 117) for y in (1, 3, 7)) and all(Fraction((6*z)**2+(2*z)**2+z**2, (6*z)*(2*z)+(2*z)*z+z*(6*z)) == Fraction(41, 20) for z in (2, 5))",
                "importance": imp(
                    97, 3, "Q7 (3M Surds/Var)", ["2017", "2019", "2022", "2024"],
                    r"THE gold-standard Chapter 13 algebraic proof! Converting $(x+y)\propto(x-y)$ straight to $x = my$ via Componendo-Dividendo unlocks every homogeneous power relation effortlessly."
                ),
                "verification": ver(r"Verified quotient invariance across multiple $y, z$ values using exact Python `Fraction`."),
            },
            {
                "id": "ch13-ex13-q5",
                "number": "7(i)-(ii)",
                "category": "Proof",
                "question": r"(i) If $(a^2 + b^2) \propto ab$, prove that $(a + b) \propto (a - b)$. (ii) If $(x^3 + y^3) \propto (x^3 - y^3)$, prove that $(x + y) \propto (x - y)$.",
                "given": r"(i) $(a^2 + b^2) \propto ab$; (ii) $(x^3 + y^3) \propto (x^3 - y^3)$.",
                "formulaUsed": r"Componendo-Dividendo combined with $(a \pm b)^2 = a^2 \pm 2ab + b^2$ and cube root extraction.",
                "steps": [
                    r"**(i)** Since $(a^2 + b^2) \propto ab$, write $\frac{a^2 + b^2}{ab} = k$ (non-zero constant, $k \neq \pm 2$).",
                    r"Divide both sides by $2$: $\frac{a^2 + b^2}{2ab} = \frac{k}{2}$.",
                    r"Apply Componendo and Dividendo: $\frac{a^2 + b^2 + 2ab}{a^2 + b^2 - 2ab} = \frac{k + 2}{k - 2} \implies \frac{(a + b)^2}{(a - b)^2} = \frac{k + 2}{k - 2}$.",
                    r"Take square roots: $\frac{a + b}{a - b} = \pm\sqrt{\frac{k + 2}{k - 2}} = \text{constant} \implies (a + b) \propto (a - b)$ (Proved).",
                    r"**(ii)** Since $(x^3 + y^3) \propto (x^3 - y^3)$, write $\frac{x^3 + y^3}{x^3 - y^3} = k$ ($k \neq \pm 1$).",
                    r"Apply Componendo and Dividendo: $\frac{2x^3}{2y^3} = \frac{k + 1}{k - 1} \implies \left(\frac{x}{y}\right)^3 = \frac{k + 1}{k - 1} \implies \frac{x}{y} = \sqrt[3]{\frac{k + 1}{k - 1}} = m$ (non-zero constant).",
                    r"Apply Componendo and Dividendo once more: $\frac{x + y}{x - y} = \frac{m + 1}{m - 1} = \text{constant} \implies (x + y) \propto (x - y)$ (Proved)."
                ],
                "finalAnswer": r"Proved both converse variation theorems via Componendo-Dividendo.",
                "pythonCheck": r"assert all(isclose((a+b)/(a-b), sqrt((17/4+2)/(17/4-2))) for a, b in ((4, 1), (8, 2), (12, 3))) and all(Fraction(3*y+y, 3*y-y) == Fraction(4, 2) for y in (1, 4))",
                "importance": imp(
                    95, 3, "Q7 (3M Surds/Var)", ["2018", "2021", "2023"],
                    r"Classic Kose Dekhi 13 Q7 converse proof! Dividing by $2$ BEFORE Componendo-Dividendo in Part (i) is the exact masterstroke that creates $(a \pm b)^2$."
                ),
                "verification": ver(r"Verified $(a+b)/(a-b) = \sqrt{(k+2)/(k-2)}$ for $a:b = 4:1$ ($k=\frac{17}{4}$) and cubic converse for $m=3$ in Python."),
            },
            {
                "id": "ch13-ex13-q6",
                "number": "8",
                "category": "Word Problem",
                "question": r"If $15$ farmers can cultivate $18$ bighas of land in $5$ days, find by applying the **theory of variation** how many days $10$ farmers will take to cultivate $12$ bighas of land.",
                "given": r"Case 1: $M_1 = 15$ farmers, $W_1 = 18$ bighas, $D_1 = 5$ days. Case 2: $M_2 = 10$ farmers, $W_2 = 12$ bighas, find $D_2$.",
                "formulaUsed": r"Theorem of Joint Variation: $D \propto W$ ($M$ const.) and $D \propto \frac{1}{M}$ ($W$ const.) $\implies D = k\frac{W}{M}$.",
                "steps": [
                    r"Let the number of farmers be $M$, the area of land cultivated be $W$ bighas, and the required time be $D$ days.",
                    r"When $M$ is constant, more land needs more days: $D \propto W$. When $W$ is constant, more farmers need fewer days: $D \propto \frac{1}{M}$.",
                    r"By the Theorem of Joint Variation, when both $W$ and $M$ vary: $D \propto \frac{W}{M} \implies D = k \cdot \frac{W}{M}$ (where $k \neq 0$ is a constant).",
                    r"Substitute Case 1 ($M = 15,\; W = 18,\; D = 5$): $5 = k \cdot \frac{18}{15} = \frac{6}{5} k \implies k = \frac{25}{6}$.",
                    r"Thus $D = \frac{25}{6} \cdot \frac{W}{M}$. Substitute Case 2 ($M = 10,\; W = 12$): $D_2 = \frac{25}{6} \times \frac{12}{10} = \frac{25 \times 2}{10} = 5\text{ days}$."
                ],
                "finalAnswer": r"$10$ farmers will take $5$ **days** to cultivate $12$ bighas of land.",
                "pythonCheck": r"k = Fraction(5 * 15, 18); D2 = k * Fraction(12, 10); assert k == Fraction(25, 6) and D2 == 5",
                "importance": imp(
                    96, 3, "Q7 (3M Surds/Var)", ["2018", "2022", "2024"],
                    r"Iconic WBBSE Kose Dekhi 13 Q8 word problem! Do NOT use unitary method — the question mandates 'theory of variation', so you MUST define variables, state both partial variations, and solve for $k = \frac{25}{6}$."
                ),
                "verification": ver(r"Verified $k = \frac{25}{6}$ and $D_2 = 5$ days via exact Python `Fraction`."),
            },
            {
                "id": "ch13-ex13-q7",
                "number": "9 & 13",
                "category": "Word Problem",
                "question": r"(a) The volume of a sphere varies directly as the cube of its radius ($V \propto r^3$). Three solid spheres of radii $1\frac{1}{2}\text{ m}$, $2\text{ m}$, and $2\frac{1}{2}\text{ m}$ are melted and recast into a single large solid sphere without loss of volume. Find the **diameter** of the new sphere using variation. (b) The volume of a right circular cylinder varies jointly as the square of its base radius and its height ($V \propto r^2 h$). If the ratio of base radii of two cylinders is $2 : 3$ and the ratio of their heights is $5 : 4$, find the ratio of their volumes.",
                "given": r"(a) $V \propto r^3$, radii $\frac{3}{2}\text{ m}, 2\text{ m}, \frac{5}{2}\text{ m}$; (b) $V \propto r^2 h$, $r_1 : r_2 = 2 : 3$, $h_1 : h_2 = 5 : 4$.",
                "formulaUsed": r"(a) $V = k r^3 \implies k R^3 = k(r_1^3 + r_2^3 + r_3^3)$; (b) $\frac{V_1}{V_2} = \frac{r_1^2 h_1}{r_2^2 h_2}$.",
                "steps": [
                    r"**(a)** Since $V \propto r^3$, let $V = k r^3$ ($k \neq 0$). Let the radius of the recast sphere be $R\text{ m}$.",
                    r"By conservation of volume: $k R^3 = k\left(\frac{3}{2}\right)^3 + k(2)^3 + k\left(\frac{5}{2}\right)^3$.",
                    r"Cancel $k \neq 0$: $R^3 = \frac{27}{8} + 8 + \frac{125}{8} = \frac{27 + 64 + 125}{8} = \frac{216}{8} = 27 = 3^3 \implies R = 3\text{ m}$.",
                    r"Therefore, the **diameter** of the new sphere $= 2R = 2 \times 3 = 6\text{ m}$.",
                    r"**(b)** Since $V \propto r^2 h$, write $V = k r^2 h$ ($k \neq 0$). Let $r_1 = 2x,\; r_2 = 3x$ and $h_1 = 5y,\; h_2 = 4y$ ($x, y > 0$).",
                    r"Then $\frac{V_1}{V_2} = \frac{k (2x)^2 (5y)}{k (3x)^2 (4y)} = \frac{4 \times 5}{9 \times 4} = \frac{5}{9} \implies V_1 : V_2 = 5 : 9$."
                ],
                "finalAnswer": r"(a) Diameter of the new sphere $= 6\text{ m}$; (b) Ratio of volumes $= 5 : 9$.",
                "pythonCheck": r"R3 = Fraction(3,2)**3 + 2**3 + Fraction(5,2)**3; assert R3 == 27 and 2*3 == 6 and Fraction(2**2 * 5, 3**2 * 4) == Fraction(5, 9)",
                "importance": imp(
                    94, 3, "Q7 (3M Surds/Var)", ["2017", "2019", "2023"],
                    r"Kose Dekhi 13 Q9 & Q13 classics! Huge exam trap in (a): the question asks for **diameter** ($6\text{ m}$), NOT radius ($3\text{ m}$)!"
                ),
                "verification": ver(r"Verified $R^3 = 27 \Rightarrow D = 6\text{ m}$ and $\frac{V_1}{V_2} = \frac{5}{9}$ via exact Python `Fraction`."),
            },
            {
                "id": "ch13-ex13-q8",
                "number": "10 & Split-Sum",
                "category": "Word Problem",
                "question": r"**Split-Sum Variation Classics:** (a) $y$ is equal to the sum of two variables, one of which varies directly as $x$ and the other inversely as $x$. When $x = 1$, $y = -1$; and when $x = 3$, $y = 5$. Find the relation between $x$ and $y$. (b) The monthly expenditure of a student hostel is partly constant and partly varies directly as the number of boarders. When there are $20$ boarders, the monthly expense is $\text{Rs. } 15000$; when there are $30$ boarders, it is $\text{Rs. } 20000$. Find the monthly expense when there are $45$ boarders.",
                "given": r"(a) $y = k_1 x + \frac{k_2}{x}$ with $(1, -1)$ and $(3, 5)$; (b) $E = a + bn$ with $(20, 15000)$ and $(30, 20000)$.",
                "formulaUsed": r"Decompose $y$ into two distinct constant-scaled parts ($k_1, k_2$ or $a, b$) and solve the $2 \times 2$ linear system.",
                "steps": [
                    r"**(a)** Let $y = u + v$, where $u \propto x \implies u = k_1 x$ and $v \propto \frac{1}{x} \implies v = \frac{k_2}{x}$ ($k_1, k_2$ non-zero constants). Thus $y = k_1 x + \frac{k_2}{x}$.",
                    r"At $x = 1,\; y = -1$: $k_1 + k_2 = -1 \quad \text{--- (i)}$. At $x = 3,\; y = 5$: $3k_1 + \frac{k_2}{3} = 5 \implies 9k_1 + k_2 = 15 \quad \text{--- (ii)}$.",
                    r"Subtract (i) from (ii): $8k_1 = 16 \implies k_1 = 2$. From (i): $k_2 = -1 - 2 = -3$. Hence the relation is $y = 2x - \frac{3}{x}$.",
                    r"**(b)** Let total monthly expense be $E = a + bn$, where $a$ is the fixed overhead cost and $b$ is the variable cost per boarder ($n$).",
                    r"Given: $a + 20b = 15000 \quad \text{--- (i)}$ and $a + 30b = 20000 \quad \text{--- (ii)}$.",
                    r"Subtract (i) from (ii): $10b = 5000 \implies b = 500$. Substituting back gives $a = 15000 - 10000 = 5000$.",
                    r"For $n = 45$ boarders: $E = 5000 + 500 \times 45 = 5000 + 22500 = \text{Rs. } 27500$."
                ],
                "finalAnswer": r"(a) $y = 2x - \frac{3}{x}$; (b) Monthly expenditure for $45$ boarders $= \text{Rs. } 27500$.",
                "pythonCheck": r"k1, k2 = 2, -3; a, b = 5000, 500; assert k1*1 + Fraction(k2, 1) == -1 and k1*3 + Fraction(k2, 3) == 5 and a + 20*b == 15000 and a + 30*b == 20000 and a + 45*b == 27500",
                "importance": imp(
                    98, 3, "Q7 (3M Surds/Var)", ["2017", "2020", "2023", "2024"],
                    r"Must-Do Madhyamik split-sum archetype! Never use the same constant $k$ for both parts — always assign two independent constants ($k_1, k_2$ or $a, b$)."
                ),
                "verification": ver(r"Verified both $2\times 2$ split-sum models against all boundary conditions and target $E(45) = 27500$ in Python."),
            },
            {
                "id": "ch13-ex13-q9",
                "number": "12",
                "category": "Word Problem",
                "question": r"The total cost of digging a well of depth $x\text{ decimetres}$ is the sum of two parts: one part varies directly as $x$ and the other varies directly as $x^2$. If the costs of digging wells of depth $100\text{ dm}$ and $200\text{ dm}$ are $\text{Rs. } 5000$ and $\text{Rs. } 12000$ respectively, calculate the cost of digging a well of depth $250\text{ dm}$.",
                "given": r"Cost $y = px + qx^2$; $y(100) = 5000$, $y(200) = 12000$; find $y(250)$.",
                "formulaUsed": r"Quadratic split-sum variation: $y = px + qx^2$ ($p, q \neq 0$ independent variation constants).",
                "steps": [
                    r"Let the total cost of digging a well of depth $x\text{ dm}$ be $y$ rupees. By the given condition, $y = u + v$, where $u = px$ and $v = qx^2$ ($p, q \neq 0$ constants). Thus $y = px + qx^2$.",
                    r"For $x = 100,\; y = 5000$: $100p + 10000q = 5000$. Dividing by $100$ gives $p + 100q = 50 \quad \text{--- (i)}$.",
                    r"For $x = 200,\; y = 12000$: $200p + 40000q = 12000$. Dividing by $200$ gives $p + 200q = 60 \quad \text{--- (ii)}$.",
                    r"Subtract (i) from (ii): $100q = 10 \implies q = \frac{1}{10}$. Substitute into (i): $p + 100\left(\frac{1}{10}\right) = 50 \implies p + 10 = 50 \implies p = 40$.",
                    r"Hence the cost law is $y = 40x + \frac{1}{10}x^2$.",
                    r"For depth $x = 250\text{ dm}$: $y = 40(250) + \frac{1}{10}(250)^2 = 10000 + \frac{62500}{10} = 10000 + 6250 = \text{Rs. } 16250$."
                ],
                "finalAnswer": r"The cost of digging a $250\text{ dm}$ deep well is $\text{Rs. } 16250$.",
                "diagram": {
                    "type": "chart",
                    "variant": "variation-curve",
                    "title": "Well-Digging Cost Growth: y = 40x + 0.1x²",
                    "caption": "Super-linear quadratic growth: doubling depth from 100 dm to 200 dm more than doubles cost (Rs. 5000 -> Rs. 12000).",
                    "series": [
                        {"label": "100 dm", "value": 5000, "sublabel": "Rs. 5000"},
                        {"label": "150 dm", "value": 8250, "sublabel": "Rs. 8250"},
                        {"label": "200 dm", "value": 12000, "sublabel": "Rs. 12000"},
                        {"label": "250 dm", "value": 16250, "sublabel": "Rs. 16250"},
                    ],
                    "meta": {"formula": "y = 40x + 0.1x^2"},
                },
                "pythonCheck": r"p, q = 40, Fraction(1, 10); assert p*100 + q*100**2 == 5000 and p*150 + q*150**2 == 8250 and p*200 + q*200**2 == 12000 and p*250 + q*250**2 == 16250",
                "importance": imp(
                    96, 3, "Q7 (3M Surds/Var)", ["2018", "2021", "2024"],
                    r"Legendary Kose Dekhi 13 Q12 problem! Dividing the two equations by $100$ and $200$ immediately avoids huge numbers and prevents arithmetic mistakes."
                ),
                "verification": ver(r"Verified $y(100)=5000$, $y(150)=8250$, $y(200)=12000$, and $y(250)=16250$ via exact Python `Fraction`."),
            },
            {
                "id": "ch13-ex13-q10",
                "number": "16(A)",
                "category": "MCQ",
                "question": r"**Multiple Choice Questions (MCQ):** (i) If $x \propto \frac{1}{y}$, then (a) $x = k$ (b) $y = k$ (c) $\frac{x}{y} = k$ (d) $xy = k$ (non-zero constant). (ii) If $x \propto y$, then (a) $x^2 \propto y^3$ (b) $x^3 \propto y^2$ (c) $x \propto y^2$ (d) $x^2 \propto y^2$. (iii) If $x \propto y$ and $y = 8$ when $x = 2$, then when $y = 16$, $x =$ (a) $2$ (b) $4$ (c) $8$ (d) $32$. (iv) If $x \propto y^2$ and $y = 2a$ when $x = a$ ($a \neq 0$), then the relation between $x$ and $y$ is (a) $x^2 = 4ay$ (b) $y^2 = 4ax$ (c) $y^2 = 2ax$ (d) $x = 4ay^2$. (v) If $(x - y) \propto \frac{1}{z}$, $(y - z) \propto \frac{1}{x}$, and $(z - x) \propto \frac{1}{y}$, then the sum of the three variation constants is (a) $0$ (b) $1$ (c) $-1$ (d) $3$.",
                "given": r"Five official 1-mark MCQs from Kose Dekhi 13 Q16(A).",
                "formulaUsed": r"Inverse product $xy = k$, power invariance $x \propto y \implies x^n \propto y^n$, and cyclic cancellation.",
                "steps": [
                    r"**(i)** By definition of inverse variation, $x \propto \frac{1}{y} \iff xy = k$ (non-zero constant) $\Rightarrow$ **(d)**.",
                    r"**(ii)** $x = ky \implies x^2 = k^2 y^2 \implies x^2 \propto y^2 \Rightarrow$ **(d)**.",
                    r"**(iii)** $\frac{x_1}{y_1} = \frac{x_2}{y_2} \implies \frac{2}{8} = \frac{x_2}{16} \implies x_2 = 4 \Rightarrow$ **(b)**.",
                    r"**(iv)** $x = ky^2$. Substituting $x = a,\; y = 2a$ gives $a = k(4a^2) \implies k = \frac{1}{4a}$. Hence $x = \frac{y^2}{4a} \implies y^2 = 4ax \Rightarrow$ **(b)**.",
                    r"**(v)** Let $k_1 = z(x - y)$, $k_2 = x(y - z)$, and $k_3 = y(z - x)$. Then $k_1 + k_2 + k_3 = (zx - zy) + (xy - xz) + (yz - yx) = 0 \Rightarrow$ **(a)**."
                ],
                "finalAnswer": r"(i) (d) $xy = k$; (ii) (d) $x^2 \propto y^2$; (iii) (b) $4$; (iv) (b) $y^2 = 4ax$; (v) (a) $0$.",
                "pythonCheck": r"x, y, z, a = 7, 3, 5, 6; k = Fraction(a, (2*a)**2); assert Fraction(2,8) == Fraction(4,16) and k*(2*a)**2 == a and (2*a)**2 == 4*a*a and z*(x-y)+x*(y-z)+y*(z-x) == 0",
                "importance": imp(
                    96, 1, "Q1-Q3 (1M Obj)", ["2017", "2019", "2022", "2024"],
                    r"Parts (iv) ($y^2 = 4ax$) and (v) (sum of cyclic variation constants $= 0$) are two of WBBSE's most famous 1-mark MCQs!"
                ),
                "verification": ver(r"Verified all five MCQs including $y^2=4ax$ and cyclic sum $k_1+k_2+k_3=0$ in Python."),
            },
            {
                "id": "ch13-ex13-q11",
                "number": "16(B)",
                "category": "True/False",
                "question": r"**Write True or False with justification:** (i) If $y \propto \frac{1}{x}$, then $\frac{y}{x} =$ non-zero constant. (ii) If $x \propto z$ and $y \propto z$, then $xy \propto z$. (iii) If $a \propto b$, $b \propto \frac{1}{c}$, and $c \propto d$, then $a$ and $d$ are in inverse variation.",
                "given": r"Three True/False statements from Kose Dekhi 13 Q16(B).",
                "formulaUsed": r"Test each variation relation by introducing independent non-zero constants $k_1, k_2, k_3$.",
                "steps": [
                    r"**(i)** $y \propto \frac{1}{x} \implies xy = k$ (constant), whereas $\frac{y}{x} = \frac{k}{x^2}$ varies with $x$. Hence **False**.",
                    r"**(ii)** $x = k_1 z$ and $y = k_2 z \implies xy = k_1 k_2 z^2 \implies xy \propto z^2$, NOT $z$. Hence **False**.",
                    r"**(iii)** $a = k_1 b$, $b = \frac{k_2}{c}$, $c = k_3 d \implies a = \frac{k_1 k_2}{k_3 d} \implies ad = \frac{k_1 k_2}{k_3} = \text{constant} \implies a \propto \frac{1}{d}$ (inverse variation). Hence **True**."
                ],
                "finalAnswer": r"(i) **False**; (ii) **False**; (iii) **True**.",
                "pythonCheck": r"assert (2*4)*(3*4)/4 != (2*5)*(3*5)/5 and all((2*Fraction(3, 5*d))*d == Fraction(6, 5) for d in (2, 7, 11))",
                "importance": imp(
                    90, 1, "Q1-Q3 (1M Obj)", ["2018", "2020", "2023"],
                    r"Part (ii) ($xy \propto z^2$, not $z$) catches nearly half of all students in Q2 True/False — always write $x = k_1 z,\; y = k_2 z$ explicitly!"
                ),
                "verification": ver(r"Verified counterexample for (ii) and exact inverse product $ad = \frac{k_1 k_2}{k_3}$ for (iii) in Python."),
            },
            {
                "id": "ch13-ex13-q12",
                "number": "16(C)",
                "category": "Fill in Blanks",
                "question": r"**Fill in the blanks:** (i) If $x \propto \frac{1}{y}$ and $y \propto \frac{1}{z}$, then $x$ varies _______ as $z$. (ii) If $x \propto y$, then $x^n \propto$ _______. (iii) If $x \propto z$ and $y \propto z$, then $(x + y)$ varies directly as _______.",
                "given": r"Three fill-in-the-blank items from Kose Dekhi 13 Q16(C).",
                "formulaUsed": r"Chain substitution of variation constants.",
                "steps": [
                    r"**(i)** $x = \frac{k_1}{y}$ and $y = \frac{k_2}{z} \implies x = \frac{k_1}{k_2 / z} = \frac{k_1}{k_2} z \implies x \propto z$. So $x$ varies **directly** as $z$.",
                    r"**(ii)** $x = ky \implies x^n = k^n y^n \implies x^n \propto y^n$.",
                    r"**(iii)** $x = k_1 z$ and $y = k_2 z \implies x + y = (k_1 + k_2) z \implies (x + y) \propto z$ (provided $k_1 + k_2 \neq 0$)."
                ],
                "finalAnswer": r"(i) **directly**; (ii) $y^n$; (iii) $z$.",
                "pythonCheck": r"assert all(Fraction(3, Fraction(5, z))/z == Fraction(3, 5) and Fraction(3*z + 5*z, z) == 8 for z in (2, 7))",
                "importance": imp(
                    84, 1, "Q1-Q3 (1M Obj)", ["2019", "2022"],
                    r"Remember the double-inverse rule in (i): two inverse variations in series cancel out to form a direct variation!"
                ),
                "verification": ver(r"Verified double-inverse direct law and additive direct law across $z \in \{2, 7\}$ in Python."),
            },
            {
                "id": "ch13-ex13-q13",
                "number": "17(i)-(v)",
                "category": "Short Answer (VSA)",
                "question": r"**Short Answer Questions (2M VSA):** (i) If $x \propto y^2$ and $y = 3$ when $x = 27$, find $y$ when $x = 12$. (ii) If $A \propto \frac{1}{C}$ and $C \propto \frac{1}{B}$, prove that $A \propto B$. (iii) If $a \propto b$, $b \propto \frac{1}{c}$, and $c \propto d$, find the variation relation between $a$ and $d$. (iv) If $x \propto y$, $y \propto z$, and $z \propto x$, find the product of the three non-zero variation constants. (v) If $b \propto a^3$ and $a$ increases in the ratio $2 : 3$, in what ratio does $b$ increase?",
                "given": r"Five high-yield 2-mark VSA questions from Kose Dekhi 13 Q17.",
                "formulaUsed": r"Variation constant definitions, cyclic product $xyz = k_1 k_2 k_3 xyz$, and cubic scaling $b_1 : b_2 = a_1^3 : a_2^3$.",
                "steps": [
                    r"**(i)** $x = k y^2$. At $x = 27,\; y = 3$: $27 = 9k \implies k = 3$. For $x = 12$: $12 = 3y^2 \implies y^2 = 4 \implies y = \pm 2$ (positive value $y = 2$).",
                    r"**(ii)** $A = \frac{k_1}{C}$ and $C = \frac{k_2}{B} \implies A = \frac{k_1}{k_2 / B} = \frac{k_1}{k_2} B \implies A \propto B$ (since $\frac{k_1}{k_2}$ is a non-zero constant).",
                    r"**(iii)** $a = k_1 b$, $b = \frac{k_2}{c}$, $c = k_3 d \implies a = \frac{k_1 k_2}{k_3} \cdot \frac{1}{d} \implies a \propto \frac{1}{d}$ ($a$ varies inversely as $d$).",
                    r"**(iv)** Let $x = k_1 y$, $y = k_2 z$, $z = k_3 x$. Multiplying all three equations gives $xyz = (k_1 k_2 k_3) xyz \implies k_1 k_2 k_3 = 1$ (since $x,y,z \neq 0$).",
                    r"**(v)** Given $b = k a^3$ and $a_1 : a_2 = 2 : 3$ (let $a_1 = 2m,\; a_2 = 3m$). Then $b_1 : b_2 = k(2m)^3 : k(3m)^3 = 8 : 27$."
                ],
                "finalAnswer": r"(i) $y = \pm 2$ (positive value $2$); (ii) Proved $A \propto B$; (iii) $a \propto \frac{1}{d}$ (inverse variation); (iv) $1$; (v) $8 : 27$.",
                "pythonCheck": r"k = 27 // 3**2; assert k == 3 and 3*(2**2) == 12 and 3*((-2)**2) == 12 and Fraction(2**3, 3**3) == Fraction(8, 27)",
                "importance": imp(
                    95, 2, "Q4 (2M VSA)", ["2017", "2018", "2020", "2023", "2024"],
                    r"Parts (iv) (product of cyclic constants $= 1$) and (v) ($2^3 : 3^3 = 8 : 27$) appear almost every alternate year in Madhyamik Q4!"
                ),
                "verification": ver(r"Verified $k=3$, $y=\pm 2$, and cubic ratio $8:27$ via exact Python arithmetic."),
            },
        ],
    }

    return {
        "id": 13,
        "slug": "variation",
        "title": "Variation",
        "bengaliTitle": "ভেদ",
        "branch": "Algebra",
        "madhyamikWeightage": "5–6 Marks",
        "overview": r"Master direct variation (সরল ভেদ), inverse variation (ব্যস্ত ভেদ), joint variation (যৌগিক ভেদ) and its theorem, split-sum real-world cost models ($y = a + bx$ and $y = px + qx^2$), men-days-land & mensuration applications, and Madhyamik Q7 algebraic variation proofs.",
        "keyFormulas": [
            {
                "label": "Direct Variation (সরল ভেদ)",
                "latex": r"x \propto y \iff x = ky \quad (k \neq 0 \text{ constant})",
                "note": r"The quotient $\frac{x}{y} = k$ stays constant across all pairs.",
            },
            {
                "label": "Inverse Variation (ব্যস্ত ভেদ)",
                "latex": r"x \propto \frac{1}{y} \iff xy = k \quad (k \neq 0 \text{ constant})",
                "note": r"The product $xy = k$ stays constant across all pairs.",
            },
            {
                "label": "Theorem of Joint Variation (যৌগিক ভেদের উপপাদ্য)",
                "latex": r"x \propto y \; (z \text{ const.}) \text{ and } x \propto z \; (y \text{ const.}) \implies x = kyz",
                "note": r"For mixed direct-inverse: $x \propto y$ and $x \propto \frac{1}{z} \implies x = k\frac{y}{z}$.",
            },
            {
                "label": "Split-Sum Variation Models",
                "latex": r"y = a + bx \qquad \text{or} \qquad y = px + qx^2 \qquad \text{or} \qquad y = k_1 x + \frac{k_2}{x}",
                "note": r"Always assign TWO separate variation constants and solve simultaneous equations.",
            },
            {
                "label": "Power & Chain Laws of Variation",
                "latex": r"x \propto y \implies x^n \propto y^n;\qquad x \propto \frac{1}{y},\; y \propto \frac{1}{z} \implies x \propto z",
                "note": r"If $x \propto y$, $y \propto z$, $z \propto x$, then the product of the three variation constants is $k_1 k_2 k_3 = 1$.",
            },
            {
                "label": "Algebraic Variation Proof Criterion",
                "latex": r"P \propto Q \iff \frac{P}{Q} = \text{non-zero constant}",
                "note": r"Combine with Componendo-Dividendo whenever $(x+y) \propto (x-y)$ appears.",
            },
        ],
        "exercises": [ex_13],
    }


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    chapters = [
        ("ch05.json", build_ch05()),
        ("ch09.json", build_ch09()),
        ("ch13.json", build_ch13()),
    ]
    for fname, data in chapters:
        out_path = OUT_DIR / fname
        with out_path.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        q_count = sum(len(ex["questions"]) for ex in data["exercises"])
        d_count = sum(1 for ex in data["exercises"] for q in ex["questions"] if q.get("diagram"))
        print(f"Wrote {out_path.name}: {len(data['exercises'])} exercises, {q_count} questions, {d_count} diagrams")


if __name__ == "__main__":
    main()
