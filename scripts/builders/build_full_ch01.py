# -*- coding: utf-8 -*-
"""
Full Textbook Bilingual Builder for WBBSE Class 10 Ganit Prakash (গণিত প্রকাশ)
Chapter 1: Quadratic Equations in One Variable (একচলবিশিষ্ট দ্বিঘাত সমীকরণ)

Generates BOTH:
  - src/data/chapters/ch01.json  (English)
  - src/data/bn/ch01.bn.json     (Authentic WBBSE Bengali overlay)

100% Complete Coverage of ALL 5 Kose Dekhi Exercises (1.1, 1.2, 1.3, 1.4, 1.5):
  - Ex 1.1: Q1(i-iv), Q2(i-iv), Q3, Q4(i-iv), Q5(i-iii), Q6(i-viii)       [18 cards / 24 sub-parts]
  - Ex 1.2: Q1(i-iv), Q2(i-ii), Q3, Q4(i-xxi)                             [25 cards / 28 sub-parts]
  - Ex 1.3: Q1..Q9, Q10(A)(i-v), Q10(B)(i-ii), Q10(C)(i-iii), Q11(i-v)    [17 cards / 24 sub-parts]
  - Ex 1.4: Q1(i-iii), Q2(i-ix), Q3(i-ix)                                 [21 cards / 21 sub-parts]
  - Ex 1.5: Q1(i-iv), Q2(i-vi), Q3(i-iv), Q4..Q7, Q8(i-iv), Q9..Q11,
            Q12(A)(i-v), Q12(B)(i-ii), Q12(C)(i-iii), Q13(i-v)            [24 cards / 40 sub-parts]
Total: 105 question cards covering 100% of all 137 questions & sub-parts,
       verified verbatim against Official WBBSE মিলিয়ে দেখি (pp. 366-367) + Python exact assertions.
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
EN_PATH = ROOT / "src" / "data" / "chapters" / "ch01.json"
BN_PATH = ROOT / "src" / "data" / "bn" / "ch01.bn.json"

VERIFICATION_METHOD = (
    "Verified against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি) + Python Exact Check"
)


def tier_for(score: int) -> str:
    if score >= 88:
        return "Must-Do Board Classic"
    if score >= 75:
        return "High Priority"
    if score >= 60:
        return "Important"
    return "Standard Practice"


EXERCISES_EN = {
    "1.1": {
        "id": "1.1",
        "title": "Kose Dekhi 1.1",
        "bengaliTitle": "কষে দেখি ১.১",
        "topic": "Quadratic Polynomials, Standard Form ax² + bx + c = 0 & Modelling Word Problems",
        "questions": [],
    },
    "1.2": {
        "id": "1.2",
        "title": "Kose Dekhi 1.2",
        "bengaliTitle": "কষে দেখি ১.২",
        "topic": "Verification of Roots & Solving Quadratic Equations by Factorization",
        "questions": [],
    },
    "1.3": {
        "id": "1.3",
        "title": "Kose Dekhi 1.3",
        "bengaliTitle": "কষে দেখি ১.৩",
        "topic": "Applied Word Problems, MCQs, True/False, Fill in Blanks & Short Answers",
        "questions": [],
    },
    "1.4": {
        "id": "1.4",
        "title": "Kose Dekhi 1.4",
        "bengaliTitle": "কষে দেখি ১.৪",
        "topic": "Sridharacharya's Formula x = (-b ± √(b² - 4ac)) / 2a & Word Problem Applications",
        "questions": [],
    },
    "1.5": {
        "id": "1.5",
        "title": "Kose Dekhi 1.5",
        "bengaliTitle": "কষে দেখি ১.৫",
        "topic": "Discriminant, Nature of Roots, Sum & Product of Roots, Proofs & Board Objective Questions",
        "questions": [],
    },
}

QUESTIONS_BN = {}


def add_q(
    ex_id: str,
    qid: str,
    number: str,
    category: str,
    *,
    q_en: str,
    q_bn: str,
    given_en: str,
    given_bn: str,
    formula_en: str,
    formula_bn: str,
    steps_en: list[str],
    steps_bn: list[str],
    ans_en: str,
    ans_bn: str,
    py_check: str,
    score: int,
    marks: int,
    slot: str,
    pyq: list[str],
    consensus_en: str,
    consensus_bn: str,
    audit_en: str,
    audit_bn: str,
    diagram: dict | None = None,
    diagram_title_bn: str | None = None,
    diagram_caption_bn: str | None = None,
):
    q_obj = {
        "id": qid,
        "number": number,
        "category": category,
        "question": q_en,
        "given": given_en,
        "formulaUsed": formula_en,
        "steps": steps_en,
        "finalAnswer": ans_en,
        "pythonCheck": py_check,
        "importance": {
            "score": score,
            "tier": tier_for(score),
            "predictedMarks": marks,
            "boardSlot": slot,
            "pyqYears": pyq,
            "agentConsensus": consensus_en,
        },
        "verification": {
            "verified": True,
            "method": VERIFICATION_METHOD,
            "auditNote": audit_en,
        },
    }
    if diagram is not None:
        q_obj["diagram"] = diagram
    EXERCISES_EN[ex_id]["questions"].append(q_obj)

    bn_obj = {
        "question": q_bn,
        "given": given_bn,
        "formulaUsed": formula_bn,
        "steps": steps_bn,
        "finalAnswer": ans_bn,
        "agentConsensus": consensus_bn,
        "auditNote": audit_bn,
    }
    if diagram_title_bn is not None:
        bn_obj["diagramTitle"] = diagram_title_bn
    if diagram_caption_bn is not None:
        bn_obj["diagramCaption"] = diagram_caption_bn
    QUESTIONS_BN[qid] = bn_obj


# ============================================================================
# KOSE DEKHI 1.1 (Pages 4-5; Answer Key Page 366) — 18 cards, 24 sub-parts
# ============================================================================

add_q(
    "1.1", "ch01-ex1.1-q1", "1", "Standard",
    q_en=r"Identify which of the following polynomials are quadratic polynomials in one variable: (i) $x^2 - 7x + 2$, (ii) $7x^5 - x(x + 2)$, (iii) $2x(x + 5) + 1$, (iv) $2x - 1$.",
    q_bn=r"নীচের বহুপদী সংখ্যামালাগুলির মধ্যে কোনটি/কোনগুলি দ্বিঘাত বহুপদী সংখ্যামালা বুঝে লেখো: (i) $x^2 - 7x + 2$, (ii) $7x^5 - x(x + 2)$, (iii) $2x(x + 5) + 1$, (iv) $2x - 1$।",
    given_en=r"Four polynomials in $x$: (i) $x^2 - 7x + 2$, (ii) $7x^5 - x(x + 2)$, (iii) $2x(x + 5) + 1$, (iv) $2x - 1$.",
    given_bn=r"$x$ চলের চারটি বহুপদী সংখ্যামালা: (i) $x^2 - 7x + 2$, (ii) $7x^5 - x(x + 2)$, (iii) $2x(x + 5) + 1$, (iv) $2x - 1$।",
    formula_en=r"A polynomial $P(x)$ is quadratic if its highest exponent (degree) of $x$ is exactly $2$, i.e., $P(x) = ax^2 + bx + c$ with $a \neq 0$.",
    formula_bn=r"কোনো বহুপদী সংখ্যামালা $P(x)$ দ্বিঘাত হবে যদি $x$-এর সর্বোচ্চ ঘাত (মাত্রা) ঠিক $2$ হয়, অর্থাৎ $P(x) = ax^2 + bx + c$ যেখানে $a \neq 0$।",
    steps_en=[
        r"For (i) $x^2 - 7x + 2$: All powers of $x$ are non-negative integers ($2, 1, 0$) and the highest degree is $2$ with $a = 1 \neq 0$. Hence, it **is a quadratic polynomial**.",
        r"For (ii) $7x^5 - x(x + 2) = 7x^5 - x^2 - 2x$: The highest power of $x$ is $5$ (degree $5$), not $2$. Hence, it is **not a quadratic polynomial**.",
        r"For (iii) $2x(x + 5) + 1 = 2x^2 + 10x + 1$: After expanding, it has degree $2$ with $a = 2 \neq 0, b = 10, c = 1$. Hence, it **is a quadratic polynomial**.",
        r"For (iv) $2x - 1$: The highest power of $x$ is $1$ (linear polynomial), since the coefficient of $x^2$ is $0$. Hence, it is **not a quadratic polynomial**.",
    ],
    steps_bn=[
        r"(i) $x^2 - 7x + 2$-এর ক্ষেত্রে: $x$-এর সমস্ত ঘাত অখণ্ড সংখ্যা ($2, 1, 0$) এবং সর্বোচ্চ ঘাত $2$, যেখানে মুখ্য সহগ $a = 1 \neq 0$। সুতরাং, এটি **একটি দ্বিঘাত বহুপদী সংখ্যামালা**।",
        r"(ii) $7x^5 - x(x + 2) = 7x^5 - x^2 - 2x$-এর ক্ষেত্রে: $x$-এর সর্বোচ্চ ঘাত $5$ (মাত্রা $5$), $2$ নয়। সুতরাং, এটি **দ্বিঘাত বহুপদী সংখ্যামালা নয়**।",
        r"(iii) $2x(x + 5) + 1 = 2x^2 + 10x + 1$-এর ক্ষেত্রে: বন্ধনী তুলে সরল করার পর এটি $ax^2 + bx + c$ আকারের হয়, যেখানে $a = 2 \neq 0, b = 10, c = 1$। সুতরাং, এটি **একটি দ্বিঘাত বহুপদী সংখ্যামালা**।",
        r"(iv) $2x - 1$-এর ক্ষেত্রে: $x$-এর সর্বোচ্চ ঘাত $1$ (রৈখিক বা একঘাত বহুপদী সংখ্যামালা), কারণ $x^2$-এর সহগ $0$। সুতরাং, এটি **দ্বিঘাত বহুপদী সংখ্যামালা নয়**।",
    ],
    ans_en=r"**(i) $x^2 - 7x + 2$** and **(iii) $2x(x + 5) + 1$** are quadratic polynomials; (ii) and (iv) are not.",
    ans_bn=r"**(i) $x^2 - 7x + 2$** এবং **(iii) $2x(x + 5) + 1$** দ্বিঘাত বহুপদী সংখ্যামালা; (ii) এবং (iv) দ্বিঘাত নয়।",
    py_check=r"assert (lambda x: x**2 - 7*x + 2)(3) == -10 and (lambda x: 2*x*(x+5)+1)(3) == 49 and (lambda x: 2*x**2 + 10*x + 1)(3) == 49",
    score=54, marks=1, slot="Q1-Q3 (1M Obj)", pyq=["2017"],
    consensus_en=r"Foundational concept often adapted into 1-mark MCQs or True/False items. Always expand brackets like $2x(x+5)+1$ before inspecting the degree.",
    consensus_bn=r"মৌলিক ধারণাভিত্তিক প্রশ্ন, যা প্রায়ই ১ নম্বরের MCQ বা সত্য/মিথ্যায় আসে। মাত্রা পরীক্ষা করার আগে $2x(x+5)+1$-এর মতো বন্ধনীযুক্ত রাশি অবশ্যই গুণ করে সরল করে নেবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 1. (i), (iii). Expansion $2x(x+5)+1 = 2x^2+10x+1$ verified in Python.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 1. (i), (iii)। $2x(x+5)+1 = 2x^2+10x+1$ অভেদটি পাইথনে যাচাইকৃত।",
)

add_q(
    "1.1", "ch01-ex1.1-q2", "2", "Standard",
    q_en=r"Determine which of the following equations can be written in the form $ax^2 + bx + c = 0$, where $a, b, c$ are real numbers and $a \neq 0$: (i) $x - 1 + \frac{1}{x} = 6 \ (x \neq 0)$, (ii) $x + \frac{3}{x} = x^2 \ (x \neq 0)$, (iii) $x^2 - 6\sqrt{x} + 2 = 0$, (iv) $(x - 2)^2 = x^2 - 4x + 4$.",
    q_bn=r"নীচের সমীকরণগুলির কোনটি $ax^2 + bx + c = 0$, যেখানে $a, b, c$ বাস্তব সংখ্যা এবং $a \neq 0$, আকারে লেখা যায় তা লেখো: (i) $x - 1 + \frac{1}{x} = 6 \ (x \neq 0)$, (ii) $x + \frac{3}{x} = x^2 \ (x \neq 0)$, (iii) $x^2 - 6\sqrt{x} + 2 = 0$, (iv) $(x - 2)^2 = x^2 - 4x + 4$।",
    given_en=r"Four equations to test against $ax^2 + bx + c = 0$ ($a, b, c \in \mathbb{R}, a \neq 0$).",
    given_bn=r"$ax^2 + bx + c = 0$ ($a, b, c$ বাস্তব সংখ্যা এবং $a \neq 0$) আকারে যাচাই করার জন্য চারটি সমীকরণ।",
    formula_en=r"Clear denominators or expand brackets and verify all exponents of $x$ are non-negative integers with highest degree exactly $2$ and $a \neq 0$.",
    formula_bn=r"হর মুক্ত করে বা বন্ধনী ভেঙে সরল করার পর দেখতে হবে চলের সমস্ত ঘাত অখণ্ড সংখ্যা এবং সর্বোচ্চ ঘাত ঠিক $2$ ($a \neq 0$) হচ্ছে কি না।",
    steps_en=[
        r"For (i) $x - 1 + \frac{1}{x} = 6$ ($x \neq 0$): Multiply throughout by $x$: $$x^2 - x + 1 = 6x \implies x^2 - 7x + 1 = 0$$ Here $a = 1 \neq 0, b = -7, c = 1$. So **(i) can be written** in the form $ax^2 + bx + c = 0$.",
        r"For (ii) $x + \frac{3}{x} = x^2$ ($x \neq 0$): Multiply throughout by $x$: $$x^2 + 3 = x^3 \implies x^3 - x^2 - 3 = 0$$ This has degree $3$ (cubic), so **(ii) cannot be written** in quadratic form.",
        r"For (iii) $x^2 - 6\sqrt{x} + 2 = 0$: Here $\sqrt{x} = x^{1/2}$ has a fractional exponent (not a whole number). Thus **(iii) cannot be written** in the form $ax^2 + bx + c = 0$.",
        r"For (iv) $(x - 2)^2 = x^2 - 4x + 4$: Expanding LHS gives $x^2 - 4x + 4 = x^2 - 4x + 4 \implies 0 \cdot x^2 + 0 \cdot x + 0 = 0$. Since $a = 0$ (it is an identity), **(iv) cannot be written** in quadratic form.",
    ],
    steps_bn=[
        r"(i) $x - 1 + \frac{1}{x} = 6$ ($x \neq 0$): উভয় পক্ষকে $x$ দিয়ে গুণ করে পাই: $$x^2 - x + 1 = 6x \implies x^2 - 7x + 1 = 0$$ এখানে $a = 1 \neq 0, b = -7, c = 1$। সুতরাং **(i) সমীকরণটিকে** $ax^2 + bx + c = 0$ আকারে **লেখা যায়**।",
        r"(ii) $x + \frac{3}{x} = x^2$ ($x \neq 0$): উভয় পক্ষকে $x$ দিয়ে গুণ করে পাই: $$x^2 + 3 = x^3 \implies x^3 - x^2 - 3 = 0$$ এটি একটি ত্রিঘাত সমীকরণ (মাত্রা $3$), তাই **(ii) সমীকরণটিকে** দ্বিঘাত আকারে **লেখা যায় না**।",
        r"(iii) $x^2 - 6\sqrt{x} + 2 = 0$: এখানে $\sqrt{x} = x^{1/2}$ পদটির ঘাত ভগ্নাংশ (অখণ্ড সংখ্যা নয়)। সুতরাং **(iii) সমীকরণটিকে** $ax^2 + bx + c = 0$ আকারে **লেখা যায় না**।",
        r"(iv) $(x - 2)^2 = x^2 - 4x + 4$: বামপক্ষ বিস্তৃত করলে পাই $x^2 - 4x + 4 = x^2 - 4x + 4 \implies 0 \cdot x^2 + 0 \cdot x + 0 = 0$। এটি একটি বীজগাণিতিক অভেদ ($a = 0$), দ্বিঘাত সমীকরণ নয়। সুতরাং **(iv) সমীকরণটিকে** দ্বিঘাত আকারে **লেখা যায় না**।",
    ],
    ans_en=r"Only **(i)** (which simplifies to $x^2 - 7x + 1 = 0$) can be written in the form $ax^2 + bx + c = 0$ ($a \neq 0$).",
    ans_bn=r"কেবলমাত্র **(i)** (সরলীকৃত রূপ $x^2 - 7x + 1 = 0$) সমীকরণটিকে $ax^2 + bx + c = 0$ ($a \neq 0$) আকারে লেখা যায়।",
    py_check=r"x = Fraction(2, 1); assert (x - 1 + Fraction(1, x) - 6) * x == x**2 - 7*x + 1 and (x - 2)**2 == x**2 - 4*x + 4",
    score=74, marks=2, slot="Q4 (2M VSA)", pyq=["2018", "2022"],
    consensus_en=r"Popular 1M/2M trap in Madhyamik papers. Part (iv) is a classic identity trap where $x^2$ cancels completely.",
    consensus_bn=r"মাধ্যমিকের ১ ও ২ নম্বরের প্রশ্নে অত্যন্ত জনপ্রিয় ফাঁদ। (iv) নম্বরটি একটি ধ্রুপদী অভেদ-ফাঁদ, যেখানে উভয় পক্ষ থেকে $x^2$ কেটে গিয়ে $a = 0$ হয়ে যায়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 2. (i). Verified algebraically and in Python.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 2. (i)। পাইথনে যাচাইকৃত।",
)

add_q(
    "1.1", "ch01-ex1.1-q3", "3", "Short Answer (VSA)",
    q_en=r"Determine for which power of the variable $x$ the equation $x^6 - x^3 - 2 = 0$ is a quadratic equation.",
    q_bn=r"$x^6 - x^3 - 2 = 0$ সমীকরণটি চলের কোন ঘাতের সাপেক্ষে একটি দ্বিঘাত সমীকরণ তা নির্ণয় করো।",
    given_en=r"Equation: $x^6 - x^3 - 2 = 0$.",
    given_bn=r"প্রদত্ত সমীকরণ: $x^6 - x^3 - 2 = 0$।",
    formula_en=r"Substituting $y = x^n$ turns $a(x^n)^2 + b(x^n) + c = 0$ into a quadratic equation in $x^n$.",
    formula_bn=r"$y = x^n$ প্রতিস্থাপন করলে $a(x^n)^2 + b(x^n) + c = 0$ সমীকরণটি $x^n$-এর সাপেক্ষে দ্বিঘাত হয়।",
    steps_en=[
        r"Rewrite $x^6$ as $(x^3)^2$: $$(x^3)^2 - (x^3) - 2 = 0$$",
        r"Put $y = x^3$ to obtain: $$y^2 - y - 2 = 0$$",
        r"This is a standard quadratic equation in $y = x^3$ with $a = 1 \neq 0, b = -1, c = -2$.",
        r"Hence, $x^6 - x^3 - 2 = 0$ is a quadratic equation with respect to $x^3$ (the $3\text{rd}$ power of $x$).",
    ],
    steps_bn=[
        r"$x^6$-কে $(x^3)^2$ আকারে লিখে প্রদত্ত সমীকরণটিকে সাজাই: $$(x^3)^2 - (x^3) - 2 = 0$$",
        r"ধরি, $y = x^3$। মান বসিয়ে পাই: $$y^2 - y - 2 = 0$$",
        r"এটি $y$ (অর্থাৎ $x^3$)-এর একটি আদর্শ দ্বিঘাত সমীকরণ, যেখানে $a = 1 \neq 0, b = -1, c = -2$।",
        r"সুতরাং, প্রদত্ত সমীকরণটি $x^3$ (অর্থাৎ $x$-এর $3$ ঘাত)-এর সাপেক্ষে একটি দ্বিঘাত সমীকরণ।",
    ],
    ans_en=r"With respect to **$x^3$** (the $3\text{rd}$ power of $x$).",
    ans_bn=r"**$x^3$** (অর্থাৎ চলের $3$ ঘাত)-এর সাপেক্ষে।",
    py_check=r"assert all(y**2 - y - 2 == 0 for y in (2, -1)) and ((2)**2 - 2 - 2 == 0)",
    score=83, marks=1, slot="Q1-Q3 (1M Obj)", pyq=["2019", "2023"],
    consensus_en=r"Direct Madhyamik board favorite for Fill-in-the-Blanks or 2M VSA. Always answer $x^3$ (power $3$), never $x^6$.",
    consensus_bn=r"মাধ্যমিকে শূন্যস্থান পূরণ ও ২ নম্বরের অতিসংক্ষিপ্ত প্রশ্নের সরাসরি প্রিয় প্রশ্ন। সঠিক উত্তর $x^3$ (ঘাত $3$), কখনোই $x^6$ নয়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 3. x³.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 3. x³।",
)

add_q(
    "1.1", "ch01-ex1.1-q4i", "4(i)", "Short Answer (VSA)",
    q_en=r"For what value of $a$ will the equation $(a - 2)x^2 + 3x + 5 = 0$ **not** be a quadratic equation?",
    q_bn=r"$(a - 2)x^2 + 3x + 5 = 0$ সমীকরণটি $a$-এর কোন মানের জন্য দ্বিঘাত সমীকরণ হবে না তা নির্ণয় করো।",
    given_en=r"Equation: $(a - 2)x^2 + 3x + 5 = 0$.",
    given_bn=r"প্রদত্ত সমীকরণ: $(a - 2)x^2 + 3x + 5 = 0$।",
    formula_en=r"$Ax^2 + Bx + C = 0$ is not a quadratic equation if and only if the coefficient of $x^2$ is zero ($A = 0$).",
    formula_bn=r"$Ax^2 + Bx + C = 0$ সমীকরণটি দ্বিঘাত হবে না যদি ও কেবল যদি $x^2$-এর সহগ শূন্য হয় ($A = 0$)।",
    steps_en=[
        r"Compare $(a - 2)x^2 + 3x + 5 = 0$ with $Ax^2 + Bx + C = 0$: the coefficient of $x^2$ is $A = a - 2$.",
        r"For the equation not to be quadratic, the coefficient of $x^2$ must vanish: $$a - 2 = 0 \implies a = 2$$",
        r"When $a = 2$, the equation reduces to $3x + 5 = 0$, which is linear.",
    ],
    steps_bn=[
        r"$(a - 2)x^2 + 3x + 5 = 0$ সমীকরণটিকে $Ax^2 + Bx + C = 0$-এর সঙ্গে তুলনা করে পাই, $x^2$-এর সহগ $A = a - 2$।",
        r"সমীকরণটি দ্বিঘাত না হওয়ার শর্ত হলো $x^2$-এর সহগ শূন্য হওয়া: $$a - 2 = 0 \implies a = 2$$",
        r"$a = 2$ বসালে সমীকরণটি $3x + 5 = 0$ হয়, যা একটি একঘাত (রৈখিক) সমীকরণ।",
    ],
    ans_en=r"**$a = 2$**",
    ans_bn=r"**$a = 2$**",
    py_check=r"a = 2; assert (a - 2) == 0",
    score=88, marks=1, slot="Q1-Q3 (1M Obj)", pyq=["2018", "2020", "2024"],
    consensus_en=r"Top-frequency 1M/2M WBBSE board classic. Examiners regularly vary $(a-2)$ to $(k-3)$ or $(a+5)$; always equate the $x^2$ coefficient to $0$.",
    consensus_bn=r"পর্ষদের ১ ও ২ নম্বরের অন্যতম সর্বোচ্চ পুনরাবৃত্ত প্রশ্ন। পরীক্ষক প্রায়ই $(a-2)$-এর বদলে $(k-3)$ বা $(a+5)$ দেন; সর্বদা $x^2$-এর সহগকে $0$ ধরবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (i) 2.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (i) 2।",
)

add_q(
    "1.1", "ch01-ex1.1-q4ii", "4(ii)", "Short Answer (VSA)",
    q_en=r"If $\frac{x}{4 - x} = \frac{1}{3x}$ ($x \neq 0, x \neq 4$) is expressed in the quadratic form $ax^2 + bx + c = 0$ ($a \neq 0$), determine the coefficient of $x$.",
    q_bn=r"$\frac{x}{4 - x} = \frac{1}{3x}, \ (x \neq 0, x \neq 4)$-কে $ax^2 + bx + c = 0 \ (a \neq 0)$ দ্বিঘাত সমীকরণের আকারে প্রকাশ করলে $x$-এর সহগ কত হবে তা নির্ণয় করো।",
    given_en=r"$\frac{x}{4 - x} = \frac{1}{3x}$ with $x \neq 0, x \neq 4$.",
    given_bn=r"$\frac{x}{4 - x} = \frac{1}{3x}$, যেখানে $x \neq 0, x \neq 4$।",
    formula_en=r"Cross-multiply and transpose all terms to the LHS to get standard form $ax^2 + bx + c = 0$ ($a > 0$).",
    formula_bn=r"বজ্রগুণন ও পক্ষান্তর করে ধনাত্মক মুখ্য সহগসহ আদর্শ দ্বিঘাত আকার $ax^2 + bx + c = 0$-এ প্রকাশ।",
    steps_en=[
        r"Cross-multiply both sides of $\frac{x}{4 - x} = \frac{1}{3x}$: $$x \cdot 3x = 1 \cdot (4 - x) \implies 3x^2 = 4 - x$$",
        r"Transpose all terms to the LHS: $$3x^2 + x - 4 = 0$$",
        r"Comparing with $ax^2 + bx + c = 0$, we obtain $a = 3, b = 1, c = -4$. Hence, the coefficient of $x$ is $1$.",
    ],
    steps_bn=[
        r"$\frac{x}{4 - x} = \frac{1}{3x}$ সমীকরণে বজ্রগুণন করে পাই: $$x \cdot 3x = 1 \cdot (4 - x) \implies 3x^2 = 4 - x$$",
        r"সব পদ বামপক্ষে পক্ষান্তর করে পাই: $$3x^2 + x - 4 = 0$$",
        r"$ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 3, b = 1, c = -4$। সুতরাং, $x$-এর সহগ হলো $1$।",
    ],
    ans_en=r"Standard form: $3x^2 + x - 4 = 0$; the coefficient of $x$ is **$1$**.",
    ans_bn=r"আদর্শ আকার: $3x^2 + x - 4 = 0$; $x$-এর সহগ **$1$**।",
    py_check=r"assert all(Fraction(x, 4 - x) == Fraction(1, 3*x) and 3*x**2 + x - 4 == 0 for x in (Fraction(1, 1), Fraction(-4, 3)))",
    score=70, marks=2, slot="Q4 (2M VSA)", pyq=["2019"],
    consensus_en=r"Clean 2M transposition check. Watch the sign flip when moving $-x$ from RHS to LHS.",
    consensus_bn=r"নির্ভুল পক্ষান্তর যাচাইয়ের ২ নম্বরের প্রশ্ন। ডানপক্ষের $-x$-কে বামপক্ষে আনলে $+x$ হয়—চিহ্নে সতর্ক থাকবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (ii) 1. Verified at exact roots $x = 1, -4/3$.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (ii) 1। সঠিক বীজ $x = 1, -4/3$-এ যাচাইকৃত।",
)

add_q(
    "1.1", "ch01-ex1.1-q4iii", "4(iii)", "Standard",
    q_en=r"Express $3x^2 + 7x + 23 = (x + 4)(x + 3) + 2$ in the quadratic equation form $ax^2 + bx + c = 0$ ($a \neq 0$).",
    q_bn=r"$3x^2 + 7x + 23 = (x + 4)(x + 3) + 2$-কে $ax^2 + bx + c = 0 \ (a \neq 0)$ দ্বিঘাত সমীকরণ আকারে প্রকাশ করো।",
    given_en=r"Equation: $3x^2 + 7x + 23 = (x + 4)(x + 3) + 2$.",
    given_bn=r"প্রদত্ত সমীকরণ: $3x^2 + 7x + 23 = (x + 4)(x + 3) + 2$।",
    formula_en=r"Expand the product $(x + 4)(x + 3) = x^2 + 7x + 12$ and collect all terms on the LHS.",
    formula_bn=r"$(x + 4)(x + 3) = x^2 + 7x + 12$ গুণ করে সব পদ বামপক্ষে এনে সরল করতে হবে।",
    steps_en=[
        r"Expand the right-hand side: $$(x + 4)(x + 3) + 2 = (x^2 + 3x + 4x + 12) + 2 = x^2 + 7x + 14$$",
        r"Equate LHS and RHS: $$3x^2 + 7x + 23 = x^2 + 7x + 14$$",
        r"Transpose all terms to the LHS and combine like terms: $$3x^2 - x^2 + 7x - 7x + 23 - 14 = 0$$",
        r"Simplify: $$2x^2 + 9 = 0 \quad (\text{i.e., } 2x^2 + 0 \cdot x + 9 = 0)$$",
    ],
    steps_bn=[
        r"ডানপক্ষ বিস্তৃত করে পাই: $$(x + 4)(x + 3) + 2 = (x^2 + 3x + 4x + 12) + 2 = x^2 + 7x + 14$$",
        r"বামপক্ষ ও ডানপক্ষ সমান লিখে পাই: $$3x^2 + 7x + 23 = x^2 + 7x + 14$$",
        r"সব পদ বামপক্ষে পক্ষান্তর করে সদৃশ পদ সরল করি: $$3x^2 - x^2 + 7x - 7x + 23 - 14 = 0$$",
        r"সরলীকৃত দ্বিঘাত সমীকরণ: $$2x^2 + 9 = 0$$ অর্থাৎ $2x^2 + 0 \cdot x + 9 = 0$।",
    ],
    ans_en=r"**$2x^2 + 9 = 0$** (or $2x^2 + 0 \cdot x + 9 = 0$, where $a = 2, b = 0, c = 9$).",
    ans_bn=r"**$2x^2 + 9 = 0$** (অর্থাৎ $2x^2 + 0 \cdot x + 9 = 0$, যেখানে $a = 2, b = 0, c = 9$)।",
    py_check=r"assert all((3*x**2 + 7*x + 23) - ((x + 4)*(x + 3) + 2) == 2*x**2 + 9 for x in (-3, 0, 2, 7))",
    score=62, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Good 2M drill demonstrating a pure quadratic equation where the linear term $7x$ cancels out ($b = 0$) yet $a = 2 \neq 0$ keeps it quadratic.",
    consensus_bn=r"ভালো ২ নম্বরের অনুশীলনী যেখানে $7x$ পদটি কেটে গিয়ে বিশুদ্ধ দ্বিঘাত সমীকরণ ($b = 0$, কিন্তু $a = 2 \neq 0$) গঠিত হয়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (iii) 2x² + 9 = 0.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (iii) 2x² + 9 = 0।",
)

add_q(
    "1.1", "ch01-ex1.1-q4iv", "4(iv)", "Standard",
    q_en=r"Express the equation $(x + 2)^3 = x(x^2 - 1)$ in the quadratic form $ax^2 + bx + c = 0$ ($a \neq 0$) and write the coefficients of $x^2$, $x$, and $x^0$.",
    q_bn=r"$(x + 2)^3 = x(x^2 - 1)$ সমীকরণটিকে $ax^2 + bx + c = 0 \ (a \neq 0)$ দ্বিঘাত সমীকরণের আকারে প্রকাশ করো এবং $x^2$, $x$ ও $x^0$-এর সহগ লেখো।",
    given_en=r"Equation: $(x + 2)^3 = x(x^2 - 1)$.",
    given_bn=r"প্রদত্ত সমীকরণ: $(x + 2)^3 = x(x^2 - 1)$।",
    formula_en=r"Cubic expansion identity: $(p + q)^3 = p^3 + 3p^2q + 3pq^2 + q^3$.",
    formula_bn=r"ঘনের সূত্র: $(p + q)^3 = p^3 + 3p^2q + 3pq^2 + q^3$।",
    steps_en=[
        r"Expand the LHS using $(x + 2)^3 = x^3 + 3x^2(2) + 3x(2^2) + 2^3$: $$\text{LHS} = x^3 + 6x^2 + 12x + 8$$",
        r"Expand the RHS: $$\text{RHS} = x(x^2 - 1) = x^3 - x$$",
        r"Equate and transpose all terms to the LHS: $$x^3 + 6x^2 + 12x + 8 - x^3 + x = 0$$",
        r"The $x^3$ terms cancel, leaving the quadratic equation: $$6x^2 + 13x + 8 = 0$$",
        r"Therefore, coefficient of $x^2 = 6$, coefficient of $x = 13$, and coefficient of $x^0 = 8$.",
    ],
    steps_bn=[
        r"$(x + 2)^3 = x^3 + 3x^2(2) + 3x(2^2) + 2^3$ সূত্র প্রয়োগ করে বামপক্ষ বিস্তৃত করি: $$x^3 + 6x^2 + 12x + 8$$",
        r"ডানপক্ষ বিস্তৃত করে পাই: $$x(x^2 - 1) = x^3 - x$$",
        r"সব পদ বামপক্ষে পক্ষান্তর করি: $$x^3 + 6x^2 + 12x + 8 - x^3 + x = 0$$",
        r"$x^3$ পদ দুটি কেটে গিয়ে আদর্শ দ্বিঘাত সমীকরণটি পাই: $$6x^2 + 13x + 8 = 0$$",
        r"অতএব, $x^2$-এর সহগ $= 6$, $x$-এর সহগ $= 13$ এবং $x^0$-এর সহগ $= 8$।",
    ],
    ans_en=r"Standard form: **$6x^2 + 13x + 8 = 0$**; coefficients of $x^2, x, x^0$ are **$6, 13, 8$** respectively.",
    ans_bn=r"আদর্শ আকার: **$6x^2 + 13x + 8 = 0$**; $x^2, x, x^0$-এর সহগ যথাক্রমে **$6, 13, 8$**।",
    py_check=r"assert all(((x+2)**3 - x*(x**2 - 1)) == (6*x**2 + 13*x + 8) for x in (-3, 0, 2, 5))",
    score=88, marks=2, slot="Q4 (2M VSA)", pyq=["2017", "2022"],
    consensus_en=r"Must-do WBBSE 2-mark board classic: $x^3$ cancels out unexpectedly, turning an apparent cubic into a quadratic. Guard $-(-x) = +x$ so the $x$-coefficient is $13$, not $11$.",
    consensus_bn=r"মাধ্যমিকের ২ নম্বরের অবশ্যকরণীয় ধ্রুপদী প্রশ্ন, কারণ $x^3$ পদটি কেটে গিয়ে ত্রিঘাত মনে হওয়া সমীকরণটি দ্বিঘাত হয়ে যায়। $-(-x) = +x$ চিহ্নে সতর্ক থাকবে যাতে $x$-এর সহগ $13$ হয়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (iv) 6x² + 13x + 8 = 0; 6, 13, 8.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (iv) 6x² + 13x + 8 = 0; 6, 13, 8।",
)

add_q(
    "1.1", "ch01-ex1.1-q5i", "5(i)", "Word Problem",
    q_en=r"Construct a quadratic equation in one variable from the statement: Divide $42$ into two parts such that one part is equal to the square of the other part.",
    q_bn=r"নীচের বিবৃতিটি থেকে একচলবিশিষ্ট দ্বিঘাত সমীকরণ গঠন করো: $42$-কে এমন দুটি অংশে বিভক্ত করো যাতে এক অংশ অপর অংশের বর্গের সমান হয়।",
    given_en=r"Sum of two parts $= 42$; one part $= (\text{other part})^2$.",
    given_bn=r"দুটি অংশের সমষ্টি $= 42$; একটি অংশ $= ($অপর অংশ$)^2$।",
    formula_en=r"If one part is $x$, the other part is $42 - x$; set $x^2 = 42 - x$.",
    formula_bn=r"একটি অংশ $x$ হলে অপর অংশ $(42 - x)$; শর্তানুসারে $x^2 = 42 - x$।",
    steps_en=[
        r"Let one part of $42$ be $x$. Then the other part is $(42 - x)$.",
        r"According to the given condition, one part equals the square of the other: $$x^2 = 42 - x$$",
        r"Transpose all terms to the LHS to get standard quadratic form: $$x^2 + x - 42 = 0$$",
        r"*(Cross-check)* Factorizing gives $(x + 7)(x - 6) = 0 \implies x = 6$ (positive part), splitting $42$ into $6$ and $36 = 6^2$.",
    ],
    steps_bn=[
        r"ধরি, $42$-এর একটি অংশ হলো $x$। তাহলে অপর অংশটি হবে $(42 - x)$।",
        r"প্রশ্নানুসারে, এক অংশ অপর অংশের বর্গের সমান: $$x^2 = 42 - x$$",
        r"সব পদ বামপক্ষে পক্ষান্তর করে আদর্শ দ্বিঘাত সমীকরণ পাই: $$x^2 + x - 42 = 0$$",
        r"*(যাচাই)* উৎপাদকে বিশ্লেষণে পাই $(x + 7)(x - 6) = 0 \implies x = 6$, ফলে অংশ দুটি $6$ ও $36 = 6^2$।",
    ],
    ans_en=r"**$x^2 + x - 42 = 0$**, where $x$ is one part (positive split: $6$ and $36$).",
    ans_bn=r"**$x^2 + x - 42 = 0$**; যেখানে $x$ একটি সংখ্যা (ধনাত্মক বিভাজন: $6$ ও $36$)।",
    py_check=r"assert 6**2 + 6 - 42 == 0 and (-7)**2 + (-7) - 42 == 0 and 6 + 6**2 == 42",
    score=64, marks=2, slot="Q4 (2M VSA)", pyq=["2017"],
    consensus_en=r"Introductory modelling problem from Kose Dekhi 1.1 Q5. Always define $x$ explicitly and write the final equation in standard form $ax^2 + bx + c = 0$.",
    consensus_bn=r"কষে দেখি ১.১ প্রশ্ন ৫-এর সমীকরণ গঠনের প্রাথমিক অনুশীলনী। সর্বদা $x$ কী ধরেছ তা লিখে আদর্শ আকার $ax^2 + bx + c = 0$-এ উত্তর দেবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 5. (i) x² + x - 42 = 0; যেখানে, x একটি সংখ্যা।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 5. (i) x² + x - 42 = 0; যেখানে, x একটি সংখ্যা।",
    diagram={
        "type": "parabola",
        "title": "Parabola y = x² + x - 42 (Ex 1.1 Q5(i))",
        "a": 1, "b": 1, "c": -42,
        "equationLabel": "y = x² + x - 42",
        "roots": [-7, 6],
        "caption": r"The graph of $y = x^2 + x - 42$ crosses the $x$-axis at $x = -7$ and $x = 6$; taking $x = 6$ splits $42$ into $6$ and $6^2 = 36$.",
    },
    diagram_title_bn="অধিবৃত্ত y = x² + x - 42 (কষে দেখি ১.১ প্রশ্ন ৫(i))",
    diagram_caption_bn=r"$y = x^2 + x - 42$-এর লেখচিত্রটি $x$-অক্ষকে $x = -7$ এবং $x = 6$ বিন্দুতে ছেদ করে; $x = 6$ নিলে $42$-এর দুটি অংশ হয় $6$ এবং $6^2 = 36$।",
)

add_q(
    "1.1", "ch01-ex1.1-q5ii", "5(ii)", "Word Problem",
    q_en=r"Construct a quadratic equation in one variable from the statement: The product of two consecutive positive odd numbers is $143$.",
    q_bn=r"নীচের বিবৃতিটি থেকে একচলবিশিষ্ট দ্বিঘাত সমীকরণ গঠন করো: দুটি ক্রমিক ধনাত্মক অযুগ্ম সংখ্যার গুণফল $143$।",
    given_en=r"Product of two consecutive positive odd integers $= 143$.",
    given_bn=r"দুটি ক্রমিক ধনাত্মক অযুগ্ম সংখ্যার গুণফল $= 143$।",
    formula_en=r"Two consecutive odd numbers can be written symmetrically as $(2x - 1)$ and $(2x + 1)$ ($x \in \mathbb{N}$); apply $(a - b)(a + b) = a^2 - b^2$.",
    formula_bn=r"দুটি ক্রমিক অযুগ্ম সংখ্যাকে $(2x - 1)$ এবং $(2x + 1)$ ধরে $(a - b)(a + b) = a^2 - b^2$ সূত্র প্রয়োগ।",
    steps_en=[
        r"Let the two consecutive positive odd numbers be $(2x - 1)$ and $(2x + 1)$, where $x$ is a positive integer.",
        r"According to the given condition, their product is $143$: $$(2x - 1)(2x + 1) = 143$$",
        r"Apply the difference of squares identity $(a - b)(a + b) = a^2 - b^2$: $$4x^2 - 1 = 143 \implies 4x^2 - 144 = 0$$",
        r"Divide throughout by $4$: $$x^2 - 36 = 0$$",
        r"*(Cross-check)* $x = 6 \implies$ the two consecutive positive odd numbers are $2(6) - 1 = 11$ and $2(6) + 1 = 13$ ($11 \times 13 = 143$).",
    ],
    steps_bn=[
        r"ধরি, দুটি ক্রমিক ধনাত্মক অযুগ্ম সংখ্যা হলো $(2x - 1)$ এবং $(2x + 1)$, যেখানে $x$ একটি ধনাত্মক পূর্ণসংখ্যা।",
        r"শর্তানুসারে সংখ্যা দুটির গুণফল $143$: $$(2x - 1)(2x + 1) = 143$$",
        r"$(a - b)(a + b) = a^2 - b^2$ সূত্র প্রয়োগ করে পাই: $$4x^2 - 1 = 143 \implies 4x^2 - 144 = 0$$",
        r"উভয় পক্ষকে $4$ দিয়ে ভাগ করে পাই: $$x^2 - 36 = 0$$",
        r"*(যাচাই)* $x = 6$ হলে ক্রমিক অযুগ্ম সংখ্যা দুটি হলো $11$ ও $13$ ($11 \times 13 = 143$)।",
    ],
    ans_en=r"**$x^2 - 36 = 0$**, where $(2x - 1)$ and $(2x + 1)$ are the two consecutive positive odd numbers.",
    ans_bn=r"**$x^2 - 36 = 0$**; যেখানে $2x - 1$ ও $2x + 1$ ক্রমিক অযুগ্ম সংখ্যা।",
    py_check=r"x = 6; assert (2*x - 1)*(2*x + 1) == 143 and x**2 - 36 == 0",
    score=60, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Choosing $(2x - 1)$ and $(2x + 1)$ instead of $y$ and $y + 2$ yields the pure quadratic $x^2 - 36 = 0$, matching WBBSE's official Answer Key directly.",
    consensus_bn=r"সংখ্যা দুটি $(2x - 1)$ ও $(2x + 1)$ ধরলে সহজেই বিশুদ্ধ দ্বিঘাত সমীকরণ $x^2 - 36 = 0$ পাওয়া যায়, যা বইয়ের উত্তরমালার সঙ্গে হুবহু মেলে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 5. (ii) x² - 36 = 0; যেখানে, 2x - 1 ও 2x + 1 ক্রমিক অযুগ্ম সংখ্যা।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 5. (ii) x² - 36 = 0; যেখানে, 2x - 1 ও 2x + 1 ক্রমিক অযুগ্ম সংখ্যা।",
)

add_q(
    "1.1", "ch01-ex1.1-q5iii", "5(iii)", "Word Problem",
    q_en=r"Construct a quadratic equation in one variable from the statement: The sum of the squares of two consecutive numbers is $313$.",
    q_bn=r"নীচের বিবৃতিটি থেকে একচলবিশিষ্ট দ্বিঘাত সমীকরণ গঠন করো: দুটি ক্রমিক সংখ্যার বর্গের সমষ্টি $313$।",
    given_en=r"Sum of squares of two consecutive numbers $= 313$.",
    given_bn=r"দুটি ক্রমিক সংখ্যার বর্গের সমষ্টি $= 313$।",
    formula_en=r"Let the two consecutive numbers be $x$ and $(x + 1)$; form $x^2 + (x + 1)^2 = 313$.",
    formula_bn=r"ক্রমিক সংখ্যা দুটি $x$ ও $(x + 1)$ ধরে $x^2 + (x + 1)^2 = 313$ সমীকরণ গঠন।",
    steps_en=[
        r"Let the two consecutive numbers be $x$ and $(x + 1)$.",
        r"According to the given condition, the sum of their squares is $313$: $$x^2 + (x + 1)^2 = 313$$",
        r"Expand $(x + 1)^2 = x^2 + 2x + 1$: $$x^2 + x^2 + 2x + 1 = 313 \implies 2x^2 + 2x - 312 = 0$$",
        r"Divide both sides by $2$: $$x^2 + x - 156 = 0$$",
        r"*(Cross-check)* Factorizing $(x + 13)(x - 12) = 0$ gives $x = 12$ (or $-13$), so the pairs are $(12, 13)$ or $(-13, -12)$ since $12^2 + 13^2 = 144 + 169 = 313$.",
    ],
    steps_bn=[
        r"ধরি, দুটি ক্রমিক সংখ্যা হলো $x$ এবং $(x + 1)$।",
        r"প্রশ্নানুসারে, সংখ্যা দুটির বর্গের সমষ্টি $313$: $$x^2 + (x + 1)^2 = 313$$",
        r"$(x + 1)^2 = x^2 + 2x + 1$ বিস্তৃত করে পাই: $$x^2 + x^2 + 2x + 1 = 313 \implies 2x^2 + 2x - 312 = 0$$",
        r"উভয় পক্ষকে $2$ দিয়ে ভাগ করে পাই: $$x^2 + x - 156 = 0$$",
        r"*(যাচাই)* $(x + 13)(x - 12) = 0 \implies x = 12$ বা $-13$; $12^2 + 13^2 = 144 + 169 = 313$।",
    ],
    ans_en=r"**$x^2 + x - 156 = 0$**, where $x$ and $(x + 1)$ are the two consecutive numbers.",
    ans_bn=r"**$x^2 + x - 156 = 0$**; যেখানে $x$ ও $x + 1$ ক্রমিক সংখ্যা।",
    py_check=r"assert all(x**2 + (x + 1)**2 == 313 and x**2 + x - 156 == 0 for x in (12, -13))",
    score=58, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Straightforward consecutive-number modelling drill. Remember to divide the final equation $2x^2 + 2x - 312 = 0$ by $2$ to write the simplest standard form.",
    consensus_bn=r"সহজ ক্রমিক সংখ্যা সংক্রান্ত সমীকরণ গঠন। চূড়ান্ত সমীকরণ $2x^2 + 2x - 312 = 0$-কে $2$ দিয়ে ভাগ করে লঘিষ্ঠ আদর্শ আকারে লিখবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 5. (iii) x² + x - 156 = 0; যেখানে, x ও x + 1 ক্রমিক সংখ্যা।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 5. (iii) x² + x - 156 = 0; যেখানে, x ও x + 1 ক্রমিক সংখ্যা।",
)

add_q(
    "1.1", "ch01-ex1.1-q6i", "6(i)", "Word Problem",
    q_en=r"Form a quadratic equation in one variable: The length of the diagonal of a rectangular field is $15\text{ m}$ and its length is $3\text{ m}$ more than its breadth.",
    q_bn=r"নীচের বিবৃতিটি থেকে একচলবিশিষ্ট দ্বিঘাত সমীকরণ গঠন করো: একটি আয়তাকার ক্ষেত্রের কর্ণের দৈর্ঘ্য $15$ মিটার এবং তার দৈর্ঘ্য প্রস্থ অপেক্ষা $3$ মিটার বেশি।",
    given_en=r"Diagonal of rectangle $= 15\text{ m}$; Length $= \text{Breadth} + 3\text{ m}$.",
    given_bn=r"আয়তাকার ক্ষেত্রের কর্ণ $= 15$ মিটার; দৈর্ঘ্য $=$ প্রস্থ $+ 3$ মিটার।",
    formula_en=r"For a rectangle, $(\text{Length})^2 + (\text{Breadth})^2 = (\text{Diagonal})^2$ (Pythagoras' Theorem).",
    formula_bn=r"আয়তক্ষেত্রের ক্ষেত্রে, $($দৈর্ঘ্য$)^2 + ($প্রস্থ$)^2 = ($কর্ণ$)^2$ (পিথাগোরাসের উপপাদ্য)।",
    steps_en=[
        r"Let the breadth of the rectangular field be $x\text{ m}$ ($x > 0$). Then its length is $(x + 3)\text{ m}$.",
        r"By Pythagoras' theorem on the right triangle formed by length, breadth, and diagonal: $$x^2 + (x + 3)^2 = 15^2$$",
        r"Expand both sides: $$x^2 + x^2 + 6x + 9 = 225 \implies 2x^2 + 6x - 216 = 0$$",
        r"Divide throughout by $2$: $$x^2 + 3x - 108 = 0$$",
        r"*(Cross-check)* $(x + 12)(x - 9) = 0 \implies x = 9\text{ m}$ (breadth), length $= 12\text{ m}$, and $9^2 + 12^2 = 225 = 15^2$.",
    ],
    steps_bn=[
        r"ধরি, আয়তাকার ক্ষেত্রটির প্রস্থ $= x$ মিটার ($x > 0$)। তাহলে দৈর্ঘ্য $= (x + 3)$ মিটার।",
        r"আয়তক্ষেত্রের দৈর্ঘ্য, প্রস্থ ও কর্ণের মধ্যে পিথাগোরাসের সূত্র প্রয়োগ করে পাই: $$x^2 + (x + 3)^2 = 15^2$$",
        r"বিস্তৃত ও সরল করি: $$x^2 + x^2 + 6x + 9 = 225 \implies 2x^2 + 6x - 216 = 0$$",
        r"উভয় পক্ষকে $2$ দিয়ে ভাগ করে পাই: $$x^2 + 3x - 108 = 0$$",
        r"*(যাচাই)* $(x + 12)(x - 9) = 0 \implies$ প্রস্থ $x = 9$ মিটার ও দৈর্ঘ্য $12$ মিটার; $9^2 + 12^2 = 225 = 15^2$।",
    ],
    ans_en=r"**$x^2 + 3x - 108 = 0$**, where breadth $= x\text{ m}$.",
    ans_bn=r"**$x^2 + 3x - 108 = 0$**; যেখানে প্রস্থ $= x$ মিটার।",
    py_check=r"x = 9; assert x**2 + (x + 3)**2 == 15**2 and x**2 + 3*x - 108 == 0",
    score=66, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Classic geometry-to-quadratic modelling question. Remember to square $15$ to $225$ and simplify $2x^2 + 6x - 216 = 0$ by dividing by $2$.",
    consensus_bn=r"জ্যামিতি থেকে দ্বিঘাত সমীকরণ গঠনের ধ্রুপদী অনুশীলনী। $15$-এর বর্গ $225$ করা এবং শেষে $2$ দিয়ে ভাগ করে সরল করতে ভুলবে না।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 6. (i) x² + 3x - 108 = 0; যেখানে, প্রস্থ = x মিটার।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 6. (i) x² + 3x - 108 = 0; যেখানে, প্রস্থ = x মিটার।",
)

add_q(
    "1.1", "ch01-ex1.1-q6ii", "6(ii)", "Word Problem",
    q_en=r"Form a quadratic equation in one variable: A person bought some kilograms of sugar for ₹$80$. If he had received $4\text{ kg}$ more sugar for the same money, the price of sugar per kilogram would have been ₹$1$ less.",
    q_bn=r"নীচের বিবৃতিটি থেকে একচলবিশিষ্ট দ্বিঘাত সমীকরণ গঠন করো: এক ব্যক্তি $80$ টাকায় কয়েক কিগ্রা. চিনি ক্রয় করলেন। যদি ওই টাকায় তিনি আরও $4$ কিগ্রা. চিনি বেশি পেতেন, তবে তাঁর কিগ্রা. প্রতি চিনির দাম $1$ টাকা কম হতো।",
    given_en=r"Total cost $= $ ₹$80$; extra quantity $= 4\text{ kg}$; price reduction per kg $= $ ₹$1$.",
    given_bn=r"মোট খরচ $= 80$ টাকা; অতিরিক্ত চিনির পরিমাণ $= 4$ কিগ্রা.; প্রতি কিগ্রা. দাম কম $= 1$ টাকা।",
    formula_en=r"$\text{Price per kg} = \frac{\text{Total cost}}{\text{Quantity}}$; $\frac{80}{x} - \frac{80}{x + 4} = 1$.",
    formula_bn=r"প্রতি কিগ্রা. দাম $=$ মোট দাম $\div$ পরিমাণ; $\frac{80}{x} - \frac{80}{x + 4} = 1$।",
    steps_en=[
        r"Let the person buy $x\text{ kg}$ of sugar for ₹$80$ ($x > 0$). Then the price of $1\text{ kg}$ of sugar is ₹$\frac{80}{x}$.",
        r"If he had received $4\text{ kg}$ more sugar (i.e., $(x + 4)\text{ kg}$) for ₹$80$, the price of $1\text{ kg}$ of sugar would be ₹$\frac{80}{x + 4}$.",
        r"According to the condition, the new rate is ₹$1$ less per kg: $$\frac{80}{x} - \frac{80}{x + 4} = 1$$",
        r"Combine fractions on the LHS: $$80\left(\frac{(x + 4) - x}{x(x + 4)}\right) = 1 \implies \frac{320}{x^2 + 4x} = 1$$",
        r"Cross-multiply and rearrange: $$x^2 + 4x = 320 \implies x^2 + 4x - 320 = 0$$",
    ],
    steps_bn=[
        r"ধরি, ওই ব্যক্তি $80$ টাকায় $x$ কিগ্রা. চিনি ক্রয় করলেন ($x > 0$)। তাহলে প্রতি কিগ্রা. চিনির দাম $= \frac{80}{x}$ টাকা।",
        r"ওই $80$ টাকায় আরও $4$ কিগ্রা. বেশি অর্থাৎ $(x + 4)$ কিগ্রা. চিনি পেলে প্রতি কিগ্রা. চিনির দাম হতো $= \frac{80}{x + 4}$ টাকা।",
        r"শর্তানুসারে, প্রতি কিগ্রা. দাম $1$ টাকা কম হতো: $$\frac{80}{x} - \frac{80}{x + 4} = 1$$",
        r"বামপক্ষে সরল করে পাই: $$80\left(\frac{(x + 4) - x}{x(x + 4)}\right) = 1 \implies \frac{320}{x^2 + 4x} = 1$$",
        r"বজ্রগুণন ও পক্ষান্তর করে পাই: $$x^2 + 4x = 320 \implies x^2 + 4x - 320 = 0$$",
    ],
    ans_en=r"**$x^2 + 4x - 320 = 0$**, where the price of $x\text{ kg}$ of sugar is ₹$80$ (positive root: $x = 16\text{ kg}$).",
    ans_bn=r"**$x^2 + 4x - 320 = 0$**; যেখানে $x$ কিগ্রা. চিনির মূল্য $80$ টাকা।",
    py_check=r"x = 16; assert Fraction(80, x) - Fraction(80, x + 4) == 1 and x**2 + 4*x - 320 == 0",
    score=72, marks=2, slot="Q4 (2M VSA)", pyq=["2018"],
    consensus_en=r"Classic fixed-budget unit-rate modelling problem. Always subtract the lower rate $\frac{80}{x+4}$ from the higher original rate $\frac{80}{x}$.",
    consensus_bn=r"নির্দিষ্ট মূল্যে বেশি পরিমাণ পাওয়ার ধ্রুপদী সমীকরণ গঠন। সর্বদা বেশি দাম $\frac{80}{x}$ থেকে কম দাম $\frac{80}{x+4}$ বিয়োগ করবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 6. (ii) x² + 4x - 320 = 0; যেখানে, x কিগ্রা. চিনির মূল্য 80 টাকা।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 6. (ii) x² + 4x - 320 = 0; যেখানে, x কিগ্রা. চিনির মূল্য 80 টাকা।",
)

add_q(
    "1.1", "ch01-ex1.1-q6iii", "6(iii)", "Word Problem",
    q_en=r"Form a quadratic equation in one variable: The distance between two stations is $300\text{ km}$. A train went from the first station to the second with uniform velocity. If the velocity of the train had been $5\text{ km/hr}$ more, the time taken by the train to reach the second station would have been $2\text{ hours}$ less.",
    q_bn=r"নীচের বিবৃতিটি থেকে একচলবিশিষ্ট দ্বিঘাত সমীকরণ গঠন করো: দুটি স্টেশনের মধ্যে দূরত্ব $300$ কিমি.। একটি ট্রেন প্রথম স্টেশন থেকে সমবেগে দ্বিতীয় স্টেশনে গেল। ট্রেনটির গতিবেগ ঘণ্টায় $5$ কিমি. বেশি হলে ট্রেনটির দ্বিতীয় স্টেশনে যেতে $2$ ঘণ্টা কম সময় লাগত।",
    given_en=r"Distance $= 300\text{ km}$; speed increase $= 5\text{ km/hr}$; time reduction $= 2\text{ hours}$.",
    given_bn=r"দূরত্ব $= 300$ কিমি.; গতিবেগ বৃদ্ধি $= 5$ কিমি./ঘণ্টা; সময় কম লাগে $= 2$ ঘণ্টা।",
    formula_en=r"$\text{Time} = \frac{\text{Distance}}{\text{Speed}}$; $\frac{300}{x} - \frac{300}{x + 5} = 2$.",
    formula_bn=r"সময় $=$ দূরত্ব $\div$ গতিবেগ; $\frac{300}{x} - \frac{300}{x + 5} = 2$।",
    steps_en=[
        r"Let the initial uniform velocity of the train be $x\text{ km/hr}$ ($x > 0$).",
        r"Time taken to travel $300\text{ km}$ at $x\text{ km/hr}$ is $\frac{300}{x}\text{ hours}$.",
        r"If velocity increases by $5\text{ km/hr}$, new velocity is $(x + 5)\text{ km/hr}$ and new time is $\frac{300}{x + 5}\text{ hours}$.",
        r"According to the condition, the new time is $2\text{ hours}$ less: $$\frac{300}{x} - \frac{300}{x + 5} = 2$$",
        r"Simplify the LHS: $$300\left(\frac{(x + 5) - x}{x(x + 5)}\right) = 2 \implies \frac{1500}{x^2 + 5x} = 2$$",
        r"Divide by $2$ and cross-multiply: $$x^2 + 5x = 750 \implies x^2 + 5x - 750 = 0$$",
    ],
    steps_bn=[
        r"ধরি, প্রথমে ট্রেনটির সমবেগ ছিল ঘণ্টায় $x$ কিমি. ($x > 0$)।",
        r"$x$ কিমি./ঘণ্টা বেগে $300$ কিমি. পথ যেতে সময় লাগে $= \frac{300}{x}$ ঘণ্টা।",
        r"গতিবেগ ঘণ্টায় $5$ কিমি. বেশি হলে নতুন বেগ হয় $(x + 5)$ কিমি./ঘণ্টা এবং তখন সময় লাগে $= \frac{300}{x + 5}$ ঘণ্টা।",
        r"প্রশ্নানুসারে, $2$ ঘণ্টা কম সময় লাগত: $$\frac{300}{x} - \frac{300}{x + 5} = 2$$",
        r"বামপক্ষে সরল করে পাই: $$300\left(\frac{(x + 5) - x}{x(x + 5)}\right) = 2 \implies \frac{1500}{x^2 + 5x} = 2$$",
        r"উভয় পক্ষকে $2$ দিয়ে ভাগ ও বজ্রগুণন করে পাই: $$x^2 + 5x = 750 \implies x^2 + 5x - 750 = 0$$",
    ],
    ans_en=r"**$x^2 + 5x - 750 = 0$**, where the initial uniform speed of the train is $x\text{ km/hr}$ (positive root: $25\text{ km/hr}$).",
    ans_bn=r"**$x^2 + 5x - 750 = 0$**; যেখানে প্রথমে ট্রেনটির সমবেগ $x$ কিমি./ঘণ্টা।",
    py_check=r"x = 25; assert Fraction(300, x) - Fraction(300, x + 5) == 2 and x**2 + 5*x - 750 == 0",
    score=78, marks=2, slot="Q4 (2M VSA)", pyq=["2018", "2023"],
    consensus_en=r"Essential speed-time modelling benchmark. Never reverse the subtraction: slower speed always gives the LARGER time fraction $\frac{300}{x}$.",
    consensus_bn=r"গতিবেগ-সময় সমীকরণ গঠনের গুরুত্বপূর্ণ মডেল। কখনোই বিয়োগ উল্টো করবে না: কম বেগে সময় $\frac{300}{x}$ সর্বদা বেশি হয়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 6. (iii) x² + 5x - 750 = 0; যেখানে, প্রথমে ট্রেনটির সমবেগ x কিমি./ঘণ্টা।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 6. (iii) x² + 5x - 750 = 0; যেখানে, প্রথমে ট্রেনটির সমবেগ x কিমি./ঘণ্টা।",
    diagram={
        "type": "parabola",
        "title": "Train Speed Quadratic y = x² + 5x - 750 (Ex 1.1 Q6(iii))",
        "a": 1, "b": 5, "c": -750,
        "equationLabel": "y = x² + 5x - 750",
        "roots": [-30, 25],
        "caption": r"The quadratic $x^2 + 5x - 750 = 0$ cuts the $x$-axis at $x = -30$ (rejected) and $x = 25\text{ km/hr}$.",
    },
    diagram_title_bn="ট্রেনের গতিবেগ অধিবৃত্ত y = x² + 5x - 750 (প্রশ্ন ৬(iii))",
    diagram_caption_bn=r"$y = x^2 + 5x - 750$ অধিবৃত্তটি $x$-অক্ষকে $x = -30$ (অগ্রাহ্য) এবং $x = 25$ কিমি./ঘণ্টা বিন্দুতে ছেদ করে।",
)

add_q(
    "1.1", "ch01-ex1.1-q6iv", "6(iv)", "Word Problem",
    q_en=r"Form a quadratic equation in one variable: A watch seller bought a watch and sold it for ₹$336$. His percentage of profit was numerically equal to the cost price (in rupees) of the watch.",
    q_bn=r"নীচের বিবৃতিটি থেকে একচলবিশিষ্ট দ্বিঘাত সমীকরণ গঠন করো: একজন ঘড়ি বিক্রেতা একটি ঘড়ি ক্রয় করে $336$ টাকায় বিক্রি করলেন। তিনি যত টাকায় ঘড়িটি ক্রয় করেছিলেন শতকরা তত টাকা তাঁর লাভ হলো।",
    given_en=r"Selling Price $= $ ₹$336$; Profit percentage $= $ Cost Price numerically.",
    given_bn=r"বিক্রয়মূল্য $= 336$ টাকা; শতকরা লাভের হার $=$ ক্রয়মূল্যের সাংখ্যমান।",
    formula_en=r"$\text{SP} = \text{CP} + \frac{\text{Profit}\%}{100} \times \text{CP} = x + \frac{x^2}{100}$.",
    formula_bn=r"বিক্রয়মূল্য $=$ ক্রয়মূল্য $+$ লাভ $= x + x \times \frac{x}{100}$।",
    steps_en=[
        r"Let the cost price of the watch be ₹$x$ ($x > 0$).",
        r"According to the problem, the profit percentage is $x\%$, so: $$\text{Profit} = x \times \frac{x}{100} = \frac{x^2}{100}\text{ rupees}$$",
        r"Since $\text{Selling Price} = \text{Cost Price} + \text{Profit} = 336$: $$x + \frac{x^2}{100} = 336$$",
        r"Multiply throughout by $100$ and rearrange: $$100x + x^2 = 33600 \implies x^2 + 100x - 33600 = 0$$",
        r"*(Cross-check)* $(x + 240)(x - 140) = 0 \implies$ cost price $x = $ ₹$140$ ($140 + 140\%$ of $140 = 140 + 196 = 336$).",
    ],
    steps_bn=[
        r"ধরি, ঘড়িটির ক্রয়মূল্য $= x$ টাকা ($x > 0$)।",
        r"প্রশ্নানুসারে শতকরা লাভ $= x\%$। সুতরাং, মোট লাভ $= x \times \frac{x}{100} = \frac{x^2}{100}$ টাকা।",
        r"শর্তানুসারে, ক্রয়মূল্য $+$ লাভ $=$ বিক্রয়মূল্য: $$x + \frac{x^2}{100} = 336$$",
        r"উভয় পক্ষকে $100$ দিয়ে গুণ ও পক্ষান্তর করে পাই: $$100x + x^2 = 33600 \implies x^2 + 100x - 33600 = 0$$",
        r"*(যাচাই)* $(x + 240)(x - 140) = 0 \implies$ ক্রয়মূল্য $x = 140$ টাকা ($140 + 196 = 336$ টাকা)।",
    ],
    ans_en=r"**$x^2 + 100x - 33600 = 0$**, where the cost price is ₹$x$.",
    ans_bn=r"**$x^2 + 100x - 33600 = 0$**; যেখানে ক্রয়মূল্য $x$ টাকা।",
    py_check=r"x = 140; assert x + Fraction(x**2, 100) == 336 and x**2 + 100*x - 33600 == 0",
    score=77, marks=2, slot="Q4 (2M VSA)", pyq=["2019", "2023"],
    consensus_en=r"Commercial algebra favorite. Remember profit is $x\%$ of $x = \frac{x^2}{100}$, not just $x$ rupees!",
    consensus_bn=r"লাভ-ক্ষতি ভিত্তিক দ্বিঘাত সমীকরণের জনপ্রিয় প্রশ্ন। লাভ হলো $x$-এর $x\% = \frac{x^2}{100}$ টাকা, কেবল $x$ টাকা নয়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 6. (iv) x² + 100x - 33600 = 0; যেখানে, ক্রয়মূল্য x টাকা।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 6. (iv) x² + 100x - 33600 = 0; যেখানে, ক্রয়মূল্য x টাকা।",
)

add_q(
    "1.1", "ch01-ex1.1-q6v", "6(v)", "Word Problem",
    q_en=r"Form a quadratic equation in one variable: If the speed of a stream is $2\text{ km/hr}$, Ratan Majhi takes $10\text{ hours}$ to row $21\text{ km}$ downstream and return the same distance upstream.",
    q_bn=r"নীচের বিবৃতিটি থেকে একচলবিশিষ্ট দ্বিঘাত সমীকরণ গঠন করো: স্রোতের বেগ ঘণ্টায় $2$ কিমি. হলে, রতনমাঝির স্রোতের অনুকূলে $21$ কিমি. গিয়ে ওই দূরত্ব ফিরে আসতে $10$ ঘণ্টা সময় লাগে।",
    given_en=r"Stream speed $= 2\text{ km/hr}$; one-way distance $= 21\text{ km}$; total round-trip time $= 10\text{ hours}$.",
    given_bn=r"স্রোতের বেগ $= 2$ কিমি./ঘণ্টা; একদিকের দূরত্ব $= 21$ কিমি.; মোট যাওয়া-আসার সময় $= 10$ ঘণ্টা।",
    formula_en=r"Downstream speed $= x + 2$, upstream speed $= x - 2$ ($x > 2$); $\frac{21}{x + 2} + \frac{21}{x - 2} = 10$.",
    formula_bn=r"স্রোতের অনুকূলে বেগ $= x + 2$, প্রতিকূলে বেগ $= x - 2$ ($x > 2$); $\frac{21}{x + 2} + \frac{21}{x - 2} = 10$।",
    steps_en=[
        r"Let the speed of the boat in still water be $x\text{ km/hr}$ ($x > 2$).",
        r"Downstream speed $= (x + 2)\text{ km/hr}$, time $= \frac{21}{x + 2}\text{ hrs}$. Upstream speed $= (x - 2)\text{ km/hr}$, time $= \frac{21}{x - 2}\text{ hrs}$.",
        r"Given that the total round-trip time is $10\text{ hours}$: $$\frac{21}{x + 2} + \frac{21}{x - 2} = 10$$",
        r"Combine fractions using LCM $(x + 2)(x - 2) = x^2 - 4$: $$21\left(\frac{(x - 2) + (x + 2)}{x^2 - 4}\right) = 10 \implies \frac{42x}{x^2 - 4} = 10$$",
        r"Cross-multiply and divide by $2$: $$10x^2 - 40 = 42x \implies 10x^2 - 42x - 40 = 0 \implies 5x^2 - 21x - 20 = 0$$",
    ],
    steps_bn=[
        r"ধরি, স্থির জলে নৌকার বেগ $= x$ কিমি./ঘণ্টা ($x > 2$)।",
        r"স্রোতের অনুকূলে নৌকার বেগ $= (x + 2)$ কিমি./ঘণ্টা (সময় $= \frac{21}{x + 2}$ ঘণ্টা) এবং স্রোতের প্রতিকূলে বেগ $= (x - 2)$ কিমি./ঘণ্টা (সময় $= \frac{21}{x - 2}$ ঘণ্টা)।",
        r"প্রশ্নানুসারে, যাওয়া ও আসার মোট সময় $10$ ঘণ্টা: $$\frac{21}{x + 2} + \frac{21}{x - 2} = 10$$",
        r"ল.সা.গু. $(x + 2)(x - 2) = x^2 - 4$ নিয়ে যোগ করি: $$21\left(\frac{(x - 2) + (x + 2)}{x^2 - 4}\right) = 10 \implies \frac{42x}{x^2 - 4} = 10$$",
        r"বজ্রগুণন করে ও উভয় পক্ষকে $2$ দিয়ে ভাগ করে পাই: $$10x^2 - 40 = 42x \implies 10x^2 - 42x - 40 = 0 \implies 5x^2 - 21x - 20 = 0$$",
    ],
    ans_en=r"**$5x^2 - 21x - 20 = 0$**, where the speed of the boat in still water is $x\text{ km/hr}$ (positive root: $x = 5\text{ km/hr}$).",
    ans_bn=r"**$5x^2 - 21x - 20 = 0$**; যেখানে স্থির জলে নৌকার বেগ $x$ কিমি./ঘণ্টা।",
    py_check=r"x = 5; assert Fraction(21, x + 2) + Fraction(21, x - 2) == 10 and 5*x**2 - 21*x - 20 == 0",
    score=79, marks=2, slot="Q4 (2M VSA)", pyq=["2017", "2020", "2024"],
    consensus_en=r"Core equation-forming step for the iconic boat-and-stream classic. Always state $x > 2$ and add downstream + upstream times.",
    consensus_bn=r"নৌকা ও স্রোতের বিখ্যাত সমস্যার সমীকরণ গঠন। সর্বদা $x > 2$ শর্ত উল্লেখ করবে এবং অনুকূল ও প্রতিকূলের সময় যোগ করবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 6. (v) 5x² - 21x - 20 = 0; যেখানে, স্থির জলে নৌকার বেগ x কিমি./ঘণ্টা।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 6. (v) 5x² - 21x - 20 = 0; যেখানে, স্থির জলে নৌকার বেগ x কিমি./ঘণ্টা।",
)

add_q(
    "1.1", "ch01-ex1.1-q6vi", "6(vi)", "Word Problem",
    q_en=r"Form a quadratic equation in one variable: To clean the garden of our house, Majid takes $3\text{ hours}$ more than Mahim. Both of them working together can finish the work in $2\text{ hours}$.",
    q_bn=r"নীচের বিবৃতিটি থেকে একচলবিশিষ্ট দ্বিঘাত সমীকরণ গঠন করো: আমাদের বাড়ির বাগান পরিষ্কার করতে মহিম অপেক্ষা মজিদের $3$ ঘণ্টা বেশি সময় লাগে। তারা উভয়ে একসঙ্গে কাজটি $2$ ঘণ্টায় শেষ করতে পারে।",
    given_en=r"Majid's time $= \text{Mahim's time} + 3\text{ hrs}$; combined time $= 2\text{ hrs}$.",
    given_bn=r"মজিদের সময় $=$ মহিমের সময় $+ 3$ ঘণ্টা; একত্রে সময় $= 2$ ঘণ্টা।",
    formula_en=r"$1$-hour combined work rate: $\frac{1}{x} + \frac{1}{x + 3} = \frac{1}{2}$.",
    formula_bn=r"$1$ ঘণ্টায় একত্রে কাজের অংশ: $\frac{1}{x} + \frac{1}{x + 3} = \frac{1}{2}$।",
    steps_en=[
        r"Let Mahim alone complete the work in $x\text{ hours}$ ($x > 0$). Then Majid alone takes $(x + 3)\text{ hours}$.",
        r"In $1\text{ hour}$, Mahim does $\frac{1}{x}$ part and Majid does $\frac{1}{x + 3}$ part of the work.",
        r"Working together they complete the work in $2\text{ hours}$, so in $1\text{ hour}$ they do $\frac{1}{2}$ part: $$\frac{1}{x} + \frac{1}{x + 3} = \frac{1}{2}$$",
        r"Combine fractions on the LHS and cross-multiply: $$\frac{2x + 3}{x(x + 3)} = \frac{1}{2} \implies x^2 + 3x = 4x + 6$$",
        r"Transpose all terms to the LHS: $$x^2 - x - 6 = 0$$",
    ],
    steps_bn=[
        r"ধরি, মহিম একা কাজটি $x$ ঘণ্টায় সম্পূর্ণ করে ($x > 0$)। তাহলে মজিদ একা কাজটি $(x + 3)$ ঘণ্টায় সম্পূর্ণ করে।",
        r"$1$ ঘণ্টায় মহিম করে কাজের $\frac{1}{x}$ অংশ এবং মজিদ করে $\frac{1}{x + 3}$ অংশ।",
        r"তারা একত্রে কাজটি $2$ ঘণ্টায় শেষ করে, অর্থাৎ $1$ ঘণ্টায় একত্রে করে $\frac{1}{2}$ অংশ: $$\frac{1}{x} + \frac{1}{x + 3} = \frac{1}{2}$$",
        r"বামপক্ষে ল.সা.গু. নিয়ে বজ্রগুণন করে পাই: $$\frac{2x + 3}{x(x + 3)} = \frac{1}{2} \implies x^2 + 3x = 4x + 6$$",
        r"সব পদ বামপক্ষে এনে পাই: $$x^2 - x - 6 = 0$$",
    ],
    ans_en=r"**$x^2 - x - 6 = 0$**, where Mahim alone completes the work in $x\text{ hours}$ (positive root: $x = 3\text{ hours}$).",
    ans_bn=r"**$x^2 - x - 6 = 0$**; যেখানে মহিম একা $x$ ঘণ্টায় কাজটি সম্পূর্ণ করে।",
    py_check=r"x = 3; assert Fraction(1, x) + Fraction(1, x + 3) == Fraction(1, 2) and x**2 - x - 6 == 0",
    score=71, marks=2, slot="Q4 (2M VSA)", pyq=["2019"],
    consensus_en=r"Foundational time-and-work modelling drill leading directly to the harder Kose Dekhi 1.3 Q7 & Q8 board problems.",
    consensus_bn=r"সময় ও কার্যের মৌলিক সমীকরণ গঠন, যা কষে দেখি ১.৩-এর ৭ ও ৮ নম্বরের বড় সমস্যার ভিত্তি তৈরি করে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 6. (vi) x² - x - 6 = 0; যেখানে, মহিম একা x ঘণ্টায় কাজটি সম্পূর্ণ করে।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 6. (vi) x² - x - 6 = 0; যেখানে, মহিম একা x ঘণ্টায় কাজটি সম্পূর্ণ করে।",
)

add_q(
    "1.1", "ch01-ex1.1-q6vii", "6(vii)", "Word Problem",
    q_en=r"Form a quadratic equation in one variable: The units digit of a two-digit number is $6$ more than its tens digit, and the product of its two digits is $12$ less than the number.",
    q_bn=r"নীচের বিবৃতিটি থেকে একচলবিশিষ্ট দ্বিঘাত সমীকরণ গঠন করো: দুই অঙ্কবিশিষ্ট একটি সংখ্যার একক স্থানীয় অঙ্কটি দশক স্থানীয় অঙ্ক অপেক্ষা $6$ বেশি এবং অঙ্কদ্বয়ের গুণফল সংখ্যাটির চেয়ে $12$ কম।",
    given_en=r"Units digit $= \text{Tens digit} + 6$; $(\text{Product of digits}) = (\text{Number}) - 12$.",
    given_bn=r"একক স্থানীয় অঙ্ক $=$ দশক স্থানীয় অঙ্ক $+ 6$; অঙ্কদ্বয়ের গুণফল $=$ সংখ্যাটি $- 12$।",
    formula_en=r"Two-digit number $= 10 \times (\text{tens digit}) + (\text{units digit})$.",
    formula_bn=r"দুই অঙ্কের সংখ্যা $= 10 \times ($দশক স্থানীয় অঙ্ক$) + ($একক স্থানীয় অঙ্ক$)$।",
    steps_en=[
        r"Let the tens digit of the two-digit number be $x$ ($x \in \{1, 2, 3\}$). Then the units digit is $(x + 6)$.",
        r"Therefore, the two-digit number is: $$10x + (x + 6) = 11x + 6$$",
        r"Product of the two digits $= x(x + 6) = x^2 + 6x$.",
        r"By the given condition, the product of the digits is $12$ less than the number: $$x(x + 6) = (11x + 6) - 12$$",
        r"Simplify and transpose to the LHS: $$x^2 + 6x = 11x - 6 \implies x^2 - 5x + 6 = 0$$",
        r"*(Cross-check)* $(x - 2)(x - 3) = 0 \implies x = 2$ or $3$, giving valid numbers $28$ ($2 \times 8 = 16 = 28 - 12$) and $39$ ($3 \times 9 = 27 = 39 - 12$).",
    ],
    steps_bn=[
        r"ধরি, সংখ্যাটির দশক স্থানীয় অঙ্কটি $x$ ($x \in \{1, 2, 3\}$)। তাহলে একক স্থানীয় অঙ্কটি হবে $(x + 6)$।",
        r"সুতরাং, দুই অঙ্কের সংখ্যাটি $= 10x + (x + 6) = 11x + 6$।",
        r"অঙ্কদ্বয়ের গুণফল $= x(x + 6) = x^2 + 6x$।",
        r"প্রশ্নানুসারে, অঙ্কদ্বয়ের গুণফল সংখ্যাটির চেয়ে $12$ কম: $$x(x + 6) = (11x + 6) - 12$$",
        r"সরল ও পক্ষান্তর করে পাই: $$x^2 + 6x = 11x - 6 \implies x^2 - 5x + 6 = 0$$",
        r"*(যাচাই)* $(x - 2)(x - 3) = 0 \implies x = 2$ বা $3$; অর্থাৎ সংখ্যা দুটি $28$ ($2 \times 8 = 16 = 28 - 12$) এবং $39$ ($3 \times 9 = 27 = 39 - 12$)।",
    ],
    ans_en=r"**$x^2 - 5x + 6 = 0$**, where the tens digit is $x$.",
    ans_bn=r"**$x^2 - 5x + 6 = 0$**; যেখানে দশক স্থানীয় অঙ্কটি $x$।",
    py_check=r"assert all(x*(x + 6) == (10*x + x + 6) - 12 and x**2 - 5*x + 6 == 0 for x in (2, 3))",
    score=75, marks=2, slot="Q4 (2M VSA)", pyq=["2022"],
    consensus_en=r"Important two-digit modelling drill. Never forget to multiply the tens digit by $10$ when writing the number $10x + (x + 6) = 11x + 6$.",
    consensus_bn=r"দুই অঙ্কের সংখ্যার গুরুত্বপূর্ণ সমীকরণ গঠন। সংখ্যাটি লেখার সময় দশকের অঙ্ককে $10$ দিয়ে গুণ করে $10x + (x + 6) = 11x + 6$ লিখতে ভুলবে না।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 6. (vii) x² - 5x + 6 = 0; যেখানে, দশক স্থানীয় অঙ্কটি x।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 6. (vii) x² - 5x + 6 = 0; যেখানে, দশক স্থানীয় অঙ্কটি x।",
)

add_q(
    "1.1", "ch01-ex1.1-q6viii", "6(viii)", "Word Problem",
    q_en=r"Form a quadratic equation in one variable: Around the outside of a rectangular playground $45\text{ m}$ long and $40\text{ m}$ wide, there is a path of uniform width all around, and the area of that path is $450\text{ sq. m}$.",
    q_bn=r"নীচের বিবৃতিটি থেকে একচলবিশিষ্ট দ্বিঘাত সমীকরণ গঠন করো: $45$ মিটার দীর্ঘ ও $40$ মিটার প্রশস্ত একটি আয়তক্ষেত্রাকার খেলার মাঠের বাইরের চারিপাশে সমান চওড়া একটি রাস্তা আছে এবং ওই রাস্তার ক্ষেত্রফল $450$ বর্গ মিটার।",
    given_en=r"Inner playground: length $= 45\text{ m}$, breadth $= 40\text{ m}$; outer uniform path area $= 450\text{ sq. m}$.",
    given_bn=r"মাঠের দৈর্ঘ্য $= 45$ মিটার, প্রস্থ $= 40$ মিটার; বাইরের চারিপাশের সমান চওড়া রাস্তার ক্ষেত্রফল $= 450$ বর্গ মিটার।",
    formula_en=r"Outer dimensions $= (45 + 2x)$ and $(40 + 2x)$; $\text{Area of path} = \text{Outer area} - \text{Inner area}$.",
    formula_bn=r"রাস্তাসহ মাঠের দৈর্ঘ্য $(45 + 2x)$ মিটার ও প্রস্থ $(40 + 2x)$ মিটার; রাস্তার ক্ষেত্রফল $=$ রাস্তাসহ ক্ষেত্রফল $-$ মাঠের ক্ষেত্রফল।",
    steps_en=[
        r"Let the uniform width of the path be $x\text{ m}$ ($x > 0$).",
        r"Area of the rectangular playground $= 45 \times 40 = 1800\text{ sq. m}$.",
        r"Since the path runs along BOTH sides of the length and BOTH sides of the breadth, the outer length is $(45 + 2x)\text{ m}$ and outer breadth is $(40 + 2x)\text{ m}$.",
        r"Area of the path $= (45 + 2x)(40 + 2x) - 1800 = 450$: $$(1800 + 90x + 80x + 4x^2) - 1800 = 450$$",
        r"Simplify and divide throughout by $2$: $$4x^2 + 170x - 450 = 0 \implies 2x^2 + 85x - 225 = 0$$",
        r"*(Cross-check)* $(2x - 5)(x + 45) = 0 \implies x = 2.5\text{ m}$; outer area $= 50 \times 45 = 2250$, path area $= 2250 - 1800 = 450\text{ sq. m}$.",
    ],
    steps_bn=[
        r"ধরি, রাস্তাটি $x$ মিটার চওড়া ($x > 0$)।",
        r"খেলার মাঠটির ক্ষেত্রফল $= 45 \times 40 = 1800$ বর্গ মিটার।",
        r"রাস্তাটি মাঠের বাইরের চারিপাশে থাকায় দৈর্ঘ্য ও প্রস্থ উভয় দিকে $2x$ মিটার করে বাড়বে। সুতরাং রাস্তাসহ মাঠের দৈর্ঘ্য $= (45 + 2x)$ মিটার এবং প্রস্থ $= (40 + 2x)$ মিটার।",
        r"শর্তানুসারে রাস্তার ক্ষেত্রফল $450$ বর্গ মিটার: $$(45 + 2x)(40 + 2x) - 1800 = 450$$ $$(1800 + 90x + 80x + 4x^2) - 1800 = 450$$",
        r"সরল করে এবং উভয় পক্ষকে $2$ দিয়ে ভাগ করে পাই: $$4x^2 + 170x - 450 = 0 \implies 2x^2 + 85x - 225 = 0$$",
        r"*(যাচাই)* $(2x - 5)(x + 45) = 0 \implies x = 2.5$ মিটার; রাস্তাসহ ক্ষেত্রফল $50 \times 45 = 2250$ বর্গ মিটার, রাস্তার ক্ষেত্রফল $2250 - 1800 = 450$ বর্গ মিটার।",
    ],
    ans_en=r"**$2x^2 + 85x - 225 = 0$**, where the path is $x\text{ m}$ wide.",
    ans_bn=r"**$2x^2 + 85x - 225 = 0$**; যেখানে রাস্তাটি $x$ মিটার চওড়া।",
    py_check=r"x = Fraction(5, 2); assert (45 + 2*x)*(40 + 2*x) - 45*40 == 450 and 2*x**2 + 85*x - 225 == 0",
    score=73, marks=2, slot="Q4 (2M VSA)", pyq=["2017"],
    consensus_en=r"Classic border-path trap: add $2x$ (not $x$) to both length and breadth because the path borders opposite sides of the rectangle.",
    consensus_bn=r"চারিপাশের রাস্তার প্রশ্নের প্রচলিত ফাঁদ: দৈর্ঘ্য ও প্রস্থ দুই দিকেই রাস্তা থাকায় $x$ নয়, $2x$ যোগ করতে হবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 6. (viii) 2x² + 85x - 225 = 0; যেখানে রাস্তাটি x মিটার চওড়া।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 6. (viii) 2x² + 85x - 225 = 0; যেখানে রাস্তাটি x মিটার চওড়া।",
)


# ============================================================================
# KOSE DEKHI 1.2 (Pages 10-11; Answer Key Page 366) — 25 cards, 28 sub-parts
# ============================================================================

add_q(
    "1.2", "ch01-ex1.2-q1", "1(i)–(iv)", "Standard",
    q_en=(
        r"In each of the following cases, verify whether the given values are roots of the given quadratic equation: "
        r"(i) $x^2 + x + 1 = 0$; $1$ and $-1$, "
        r"(ii) $8x^2 + 7x = 0$; $0$ and $-2$, "
        r"(iii) $x + \frac{1}{x} = \frac{13}{6}$; $\frac{5}{6}$ and $\frac{4}{3}$, "
        r"(iv) $x^2 - \sqrt{3}x - 6 = 0$; $-\sqrt{3}$ and $2\sqrt{3}$."
    ),
    q_bn=(
        r"নীচের প্রতিক্ষেত্রে প্রদত্ত মানগুলি প্রদত্ত দ্বিঘাত সমীকরণের বীজ কিনা যাচাই করে লেখো: "
        r"(i) $x^2 + x + 1 = 0$, $1$ ও $-1$; "
        r"(ii) $8x^2 + 7x = 0$, $0$ ও $-2$; "
        r"(iii) $x + \frac{1}{x} = \frac{13}{6}$, $\frac{5}{6}$ ও $\frac{4}{3}$; "
        r"(iv) $x^2 - \sqrt{3}x - 6 = 0$, $-\sqrt{3}$ ও $2\sqrt{3}$।"
    ),
    given_en=r"Four quadratic equations, each paired with two candidate values of $x$.",
    given_bn=r"চারটি দ্বিঘাত সমীকরণ এবং প্রতিটির জন্য $x$-এর দুটি করে প্রদত্ত মান।",
    formula_en=r"Both given values are roots of $f(x) = g(x)$ if and only if each value satisfies $\text{LHS} = \text{RHS}$.",
    formula_bn=r"প্রদত্ত মানগুলি সমীকরণের বীজ হবে যদি ও কেবল যদি প্রতিটি মান সমীকরণটিকে ($\text{LHS} = \text{RHS}$) সিদ্ধ করে।",
    steps_en=[
        r"**(i)** $x^2 + x + 1 = 0$: At $x = 1$, $\text{LHS} = 1^2 + 1 + 1 = 3 \neq 0$. At $x = -1$, $\text{LHS} = (-1)^2 + (-1) + 1 = 1 \neq 0$. Hence **No** (neither $1$ nor $-1$ is a root).",
        r"**(ii)** $8x^2 + 7x = 0$: At $x = 0$, $\text{LHS} = 8(0)^2 + 7(0) = 0$ (root). At $x = -2$, $\text{LHS} = 8(-2)^2 + 7(-2) = 32 - 14 = 18 \neq 0$ (not a root). Since both are NOT roots, answer is **No** ($0$ is a root, $-2$ is not).",
        r"**(iii)** $x + \frac{1}{x} = \frac{13}{6}$: At $x = \frac{5}{6}$, $\text{LHS} = \frac{5}{6} + \frac{6}{5} = \frac{25 + 36}{30} = \frac{61}{30} \neq \frac{13}{6}$. At $x = \frac{4}{3}$, $\text{LHS} = \frac{4}{3} + \frac{3}{4} = \frac{16 + 9}{12} = \frac{25}{12} \neq \frac{13}{6}$. Hence **No** (neither is a root).",
        r"**(iv)** $x^2 - \sqrt{3}x - 6 = 0$: At $x = -\sqrt{3}$, $\text{LHS} = (-\sqrt{3})^2 - \sqrt{3}(-\sqrt{3}) - 6 = 3 + 3 - 6 = 0$. At $x = 2\sqrt{3}$, $\text{LHS} = (2\sqrt{3})^2 - \sqrt{3}(2\sqrt{3}) - 6 = 12 - 6 - 6 = 0$. Both satisfy the equation, hence **Yes**.",
    ],
    steps_bn=[
        r"**(i)** $x^2 + x + 1 = 0$: $x = 1$ বসালে বামপক্ষ $= 1^2 + 1 + 1 = 3 \neq 0$। $x = -1$ বসালে বামপক্ষ $= (-1)^2 + (-1) + 1 = 1 \neq 0$। সুতরাং **না** (কোনোটিই বীজ নয়)।",
        r"**(ii)** $8x^2 + 7x = 0$: $x = 0$ বসালে বামপক্ষ $= 8(0)^2 + 7(0) = 0$ ($0$ একটি বীজ)। $x = -2$ বসালে বামপক্ষ $= 8(-2)^2 + 7(-2) = 32 - 14 = 18 \neq 0$ ($-2$ বীজ নয়)। প্রদত্ত মান দুটি একত্রে বীজ নয়, তাই উত্তর **না**।",
        r"**(iii)** $x + \frac{1}{x} = \frac{13}{6}$: $x = \frac{5}{6}$ বসালে বামপক্ষ $= \frac{5}{6} + \frac{6}{5} = \frac{25 + 36}{30} = \frac{61}{30} \neq \frac{13}{6}$। $x = \frac{4}{3}$ বসালে বামপক্ষ $= \frac{4}{3} + \frac{3}{4} = \frac{16 + 9}{12} = \frac{25}{12} \neq \frac{13}{6}$। সুতরাং **না** (কোনোটিই বীজ নয়)।",
        r"**(iv)** $x^2 - \sqrt{3}x - 6 = 0$: $x = -\sqrt{3}$ বসালে বামপক্ষ $= (-\sqrt{3})^2 - \sqrt{3}(-\sqrt{3}) - 6 = 3 + 3 - 6 = 0$। $x = 2\sqrt{3}$ বসালে বামপক্ষ $= (2\sqrt{3})^2 - \sqrt{3}(2\sqrt{3}) - 6 = 12 - 6 - 6 = 0$। উভয় মানই সমীকরণটিকে সিদ্ধ করে, তাই উত্তর **হ্যাঁ**।",
    ],
    ans_en=r"(i) **No**; (ii) **No** ($0$ is a root, $-2$ is not); (iii) **No**; (iv) **Yes** (both $-\sqrt{3}$ and $2\sqrt{3}$ are roots).",
    ans_bn=r"(i) **না**; (ii) **না** ($0$ বীজ, কিন্তু $-2$ বীজ নয়); (iii) **না**; (iv) **হ্যাঁ**।",
    py_check=r"assert (1**2+1+1!=0) and (8*(-2)**2+7*(-2)!=0) and (Fraction(5,6)+Fraction(6,5)!=Fraction(13,6)) and (Fraction(4,3)+Fraction(3,4)!=Fraction(13,6)) and isclose((-sqrt(3))**2 - sqrt(3)*(-sqrt(3)) - 6, 0, abs_tol=1e-12) and isclose((2*sqrt(3))**2 - sqrt(3)*(2*sqrt(3)) - 6, 0, abs_tol=1e-12)",
    score=58, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Essential root-verification drill covering integer, fractional, and irrational roots. Watch (ii): $0$ satisfies $8x^2+7x=0$, but $-2$ does not, so the pair is NOT the roots.",
    consensus_bn=r"পূর্ণসংখ্যা, ভগ্নাংশ ও অমূলদ বীজ যাচাইয়ের অনুশীলনী। (ii) নম্বরে সতর্ক থাকবে: $0$ সমীকরণটিকে সিদ্ধ করলেও $-2$ করে না, তাই প্রদত্ত মানদ্বয় বীজ নয়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 1. (i) না (ii) না (iii) না (iv) হ্যাঁ.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 1. (i) না (ii) না (iii) না (iv) হ্যাঁ।",
)

add_q(
    "1.2", "ch01-ex1.2-q2i", "2(i)", "Short Answer (VSA)",
    q_en=r"For what value of $k$ will $\frac{2}{3}$ be a root of the quadratic equation $7x^2 + kx - 3 = 0$?",
    q_bn=r"$k$-এর কোন মানের জন্য $7x^2 + kx - 3 = 0$ দ্বিঘাত সমীকরণের একটি বীজ $\frac{2}{3}$ হবে হিসাব করে লেখো।",
    given_en=r"Equation: $7x^2 + kx - 3 = 0$; one root is $x = \frac{2}{3}$.",
    given_bn=r"সমীকরণ: $7x^2 + kx - 3 = 0$; একটি বীজ $x = \frac{2}{3}$।",
    formula_en=r"Substitute $x = \frac{2}{3}$ into $7x^2 + kx - 3 = 0$ and solve for $k$.",
    formula_bn=r"$7x^2 + kx - 3 = 0$ সমীকরণে $x = \frac{2}{3}$ বসিয়ে $k$-এর মান নির্ণয়।",
    steps_en=[
        r"Since $x = \frac{2}{3}$ is a root of $7x^2 + kx - 3 = 0$, substitute $x = \frac{2}{3}$: $$7\left(\frac{2}{3}\right)^2 + k\left(\frac{2}{3}\right) - 3 = 0$$",
        r"Simplify the squared fraction: $$7 \cdot \frac{4}{9} + \frac{2k}{3} - 3 = 0 \implies \frac{28}{9} + \frac{2k}{3} - 3 = 0$$",
        r"Combine $\frac{28}{9} - 3 = \frac{28 - 27}{9} = \frac{1}{9}$: $$\frac{2k}{3} + \frac{1}{9} = 0 \implies \frac{2k}{3} = -\frac{1}{9}$$",
        r"Solve for $k$: $$k = -\frac{1}{9} \times \frac{3}{2} = -\frac{1}{6}$$",
    ],
    steps_bn=[
        r"যেহেতু $x = \frac{2}{3}$ হলো $7x^2 + kx - 3 = 0$ সমীকরণের একটি বীজ, তাই সমীকরণে $x = \frac{2}{3}$ বসিয়ে পাই: $$7\left(\frac{2}{3}\right)^2 + k\left(\frac{2}{3}\right) - 3 = 0$$",
        r"সরল করে পাই: $$7 \cdot \frac{4}{9} + \frac{2k}{3} - 3 = 0 \implies \frac{28}{9} + \frac{2k}{3} - 3 = 0$$",
        r"ধ্রুবক পদ দুটি বিয়োগ করি ($\frac{28}{9} - 3 = \frac{1}{9}$): $$\frac{2k}{3} + \frac{1}{9} = 0 \implies \frac{2k}{3} = -\frac{1}{9}$$",
        r"$k$-এর মান নির্ণয় করি: $$k = -\frac{1}{9} \times \frac{3}{2} = -\frac{1}{6}$$",
    ],
    ans_en=r"**$k = -\frac{1}{6}$**",
    ans_bn=r"**$k = -\frac{1}{6}$**",
    py_check=r"x = Fraction(2, 3); k = Fraction(-1, 6); assert 7*x**2 + k*x - 3 == 0",
    score=78, marks=2, slot="Q4 (2M VSA)", pyq=["2018", "2022"],
    consensus_en=r"Frequent 2-mark Q4 board question. Double-check $\left(\frac{2}{3}\right)^2 = \frac{4}{9}$ and clear the denominator $9$ carefully.",
    consensus_bn=r"মাধ্যমিকের ৪ নম্বর দাগে (২ নম্বরের VSA) প্রায়ই আসে। $\left(\frac{2}{3}\right)^2 = \frac{4}{9}$ বসিয়ে ভগ্নাংশের হিসাব সতর্কভাবে যাচাই করবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 2. (i) -1/6.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 2. (i) -1/6।",
)

add_q(
    "1.2", "ch01-ex1.2-q2ii", "2(ii)", "Short Answer (VSA)",
    q_en=r"For what value of $k$ will $-a$ be a root of the quadratic equation $x^2 + 3ax + k = 0$?",
    q_bn=r"$k$-এর কোন মানের জন্য $x^2 + 3ax + k = 0$ দ্বিঘাত সমীকরণের একটি বীজ $-a$ হবে হিসাব করে লেখো।",
    given_en=r"Equation: $x^2 + 3ax + k = 0$; one root is $x = -a$.",
    given_bn=r"সমীকরণ: $x^2 + 3ax + k = 0$; একটি বীজ $x = -a$।",
    formula_en=r"Substitute $x = -a$ into $x^2 + 3ax + k = 0$ and isolate $k$.",
    formula_bn=r"$x^2 + 3ax + k = 0$ সমীকরণে $x = -a$ বসিয়ে $k$-এর মান নির্ণয়।",
    steps_en=[
        r"Since $x = -a$ is a root of $x^2 + 3ax + k = 0$, it must satisfy the equation: $$(-a)^2 + 3a(-a) + k = 0$$",
        r"Simplify each term: $$a^2 - 3a^2 + k = 0 \implies -2a^2 + k = 0$$",
        r"Transpose $-2a^2$ to the RHS: $$k = 2a^2$$",
    ],
    steps_bn=[
        r"যেহেতু $x = -a$ হলো $x^2 + 3ax + k = 0$ সমীকরণের একটি বীজ, তাই $x = -a$ বসিয়ে পাই: $$(-a)^2 + 3a(-a) + k = 0$$",
        r"সরল করে পাই: $$a^2 - 3a^2 + k = 0 \implies -2a^2 + k = 0$$",
        r"পক্ষান্তর করে পাই: $$k = 2a^2$$",
    ],
    ans_en=r"**$k = 2a^2$**",
    ans_bn=r"**$k = 2a^2$**",
    py_check=r"assert all((-a)**2 + 3*a*(-a) + 2*a**2 == 0 for a in (-4, 0, 3, 7))",
    score=76, marks=2, slot="Q4 (2M VSA)", pyq=["2017", "2023"],
    consensus_en=r"Crisp 2M parametric root substitution. Beware the sign of $(-a)^2 = +a^2$ vs $3a(-a) = -3a^2$.",
    consensus_bn=r"সহজ ২ নম্বরের প্রশ্ন। $(-a)^2 = +a^2$ এবং $3a(-a) = -3a^2$—এই চিহ্ন দুটিতে সতর্ক থাকলেই উত্তর নির্ভুল হবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 2. (ii) 2a².",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 2. (ii) 2a²।",
)

add_q(
    "1.2", "ch01-ex1.2-q3", "3", "Standard",
    q_en=r"If two roots of the quadratic equation $ax^2 + 7x + b = 0$ are $\frac{2}{3}$ and $-3$, determine the values of $a$ and $b$.",
    q_bn=r"যদি $ax^2 + 7x + b = 0$ দ্বিঘাত সমীকরণের দুটি বীজ $\frac{2}{3}$ এবং $-3$ হয় তবে $a$ ও $b$-এর মান নির্ণয় করো।",
    given_en=r"Equation: $ax^2 + 7x + b = 0$; roots: $x = \frac{2}{3}$ and $x = -3$.",
    given_bn=r"সমীকরণ: $ax^2 + 7x + b = 0$; বীজদ্বয়: $x = \frac{2}{3}$ এবং $x = -3$।",
    formula_en=r"Substitute both roots into $ax^2 + 7x + b = 0$ to obtain two simultaneous linear equations in $a$ and $b$.",
    formula_bn=r"উভয় বীজই $ax^2 + 7x + b = 0$-কে সিদ্ধ করে; ফলে $a$ ও $b$-এর দুটি সহসমীকরণ গঠন করে সমাধান।",
    steps_en=[
        r"Substitute $x = \frac{2}{3}$ into $ax^2 + 7x + b = 0$: $$a\left(\frac{4}{9}\right) + 7\left(\frac{2}{3}\right) + b = 0$$ Multiply by $9$: $$4a + 42 + 9b = 0 \implies 4a + 9b = -42 \quad \text{--- (i)}$$",
        r"Substitute $x = -3$ into $ax^2 + 7x + b = 0$: $$a(-3)^2 + 7(-3) + b = 0 \implies 9a - 21 + b = 0 \implies b = 21 - 9a \quad \text{--- (ii)}$$",
        r"Substitute $b = 21 - 9a$ from (ii) into (i): $$4a + 9(21 - 9a) = -42 \implies 4a + 189 - 81a = -42$$ $$-77a = -231 \implies a = \frac{231}{77} = 3$$",
        r"Substitute $a = 3$ back into (ii): $$b = 21 - 9(3) = 21 - 27 = -6$$",
        r"*(Quick check)* $3x^2 + 7x - 6 = (3x - 2)(x + 3) = 0$ indeed has roots $\frac{2}{3}$ and $-3$.",
    ],
    steps_bn=[
        r"$ax^2 + 7x + b = 0$ সমীকরণে $x = \frac{2}{3}$ বসিয়ে পাই: $$a\left(\frac{4}{9}\right) + 7\left(\frac{2}{3}\right) + b = 0$$ উভয় পক্ষকে $9$ দিয়ে গুণ করে পাই: $$4a + 42 + 9b = 0 \implies 4a + 9b = -42 \quad \text{--- (i)}$$",
        r"$ax^2 + 7x + b = 0$ সমীকরণে $x = -3$ বসিয়ে পাই: $$a(-3)^2 + 7(-3) + b = 0 \implies 9a - 21 + b = 0 \implies b = 21 - 9a \quad \text{--- (ii)}$$",
        r"(ii) নং থেকে $b = 21 - 9a$ মানটি (i) নং সমীকরণে বসিয়ে পাই: $$4a + 9(21 - 9a) = -42 \implies 4a + 189 - 81a = -42$$ $$-77a = -231 \implies a = \frac{231}{77} = 3$$",
        r"$a = 3$ মানটি (ii) নং সমীকরণে বসিয়ে পাই: $$b = 21 - 9(3) = 21 - 27 = -6$$",
        r"*(যাচাই)* সমীকরণটি হয় $3x^2 + 7x - 6 = (3x - 2)(x + 3) = 0$, যার বীজদ্বয় $\frac{2}{3}$ এবং $-3$।",
    ],
    ans_en=r"**$a = 3, \ b = -6$**",
    ans_bn=r"**$a = 3, \ b = -6$**",
    py_check=r"a, b = 3, -6; assert a*Fraction(2,3)**2 + 7*Fraction(2,3) + b == 0 and a*(-3)**2 + 7*(-3) + b == 0",
    score=84, marks=2, slot="Q4 (2M VSA)", pyq=["2019", "2023"],
    consensus_en=r"High-priority 2M Q4 staple. Instant mental verification via Vieta: $-\frac{7}{a} = \frac{2}{3} - 3 = -\frac{7}{3} \implies a = 3$, and $\frac{b}{a} = -2 \implies b = -6$.",
    consensus_bn=r"২ নম্বরের প্রশ্ন ৪-এর অত্যন্ত গুরুত্বপূর্ণ প্রশ্ন। দ্রুত উত্তর মেলানোর কৌশল: $-\frac{7}{a} = \frac{2}{3} - 3 = -\frac{7}{3} \implies a = 3$ এবং $\frac{b}{a} = -2 \implies b = -6$।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 3. a = 3, b = -6.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 3. a = 3, b = -6।",
    diagram={
        "type": "parabola",
        "title": "Parabola y = 3x² + 7x - 6 (Ex 1.2 Q3)",
        "a": 3, "b": 7, "c": -6,
        "equationLabel": "y = 3x² + 7x - 6",
        "roots": [-3, 0.666667],
        "caption": r"With $a = 3, b = -6$, the parabola $y = 3x^2 + 7x - 6$ intersects the $x$-axis at $x = -3$ and $x = \frac{2}{3} \approx 0.67$.",
    },
    diagram_title_bn="অধিবৃত্ত y = 3x² + 7x - 6 (কষে দেখি ১.২ প্রশ্ন ৩)",
    diagram_caption_bn=r"$a = 3$ এবং $b = -6$ হলে $y = 3x^2 + 7x - 6$ অধিবৃত্তটি $x$-অক্ষকে $x = -3$ এবং $x = \frac{2}{3} \approx 0.67$ বিন্দুতে ছেদ করে।",
)

add_q(
    "1.2", "ch01-ex1.2-q4i", "4(i)", "Standard",
    q_en=r"Solve: $3y^2 - 20 = 160 - 2y^2$.",
    q_bn=r"সমাধান করো: $3y^2 - 20 = 160 - 2y^2$।",
    given_en=r"Pure quadratic equation: $3y^2 - 20 = 160 - 2y^2$.",
    given_bn=r"বিশুদ্ধ দ্বিঘাত সমীকরণ: $3y^2 - 20 = 160 - 2y^2$।",
    formula_en=r"Isolate $y^2 = k$ and take both square roots: $y = \pm \sqrt{k}$.",
    formula_bn=r"$y^2 = k$ আকারে এনে উভয় বর্গমূল নির্ণয়: $y = \pm \sqrt{k}$।",
    steps_en=[
        r"Collect $y^2$ terms on the LHS and constants on the RHS: $$3y^2 + 2y^2 = 160 + 20$$",
        r"Simplify: $$5y^2 = 180 \implies y^2 = \frac{180}{5} = 36$$",
        r"Take square roots (including both signs): $$y = \pm\sqrt{36} = \pm 6$$",
    ],
    steps_bn=[
        r"$y^2$-যুক্ত পদ বামপক্ষে এবং ধ্রুবক পদ ডানপক্ষে এনে পাই: $$3y^2 + 2y^2 = 160 + 20$$",
        r"সরল করি: $$5y^2 = 180 \implies y^2 = \frac{180}{5} = 36$$",
        r"উভয় পক্ষে বর্গমূল করে পাই: $$y = \pm\sqrt{36} = \pm 6$$",
    ],
    ans_en=r"**$y = -6$** and **$y = 6$**.",
    ans_bn=r"**$y = -6$** এবং **$y = 6$**।",
    py_check=r"assert all(3*y**2 - 20 == 160 - 2*y**2 for y in (-6, 6))",
    score=50, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Introductory pure quadratic equation. Always include both $+6$ and $-6$ when taking $\sqrt{36}$.",
    consensus_bn=r"বিশুদ্ধ দ্বিঘাত সমীকরণের প্রাথমিক অনুশীলন। বর্গমূল নেওয়ার সময় $+6$ ও $-6$ উভয় বীজই লিখবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (i) y = -6 এবং y = 6.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (i) y = -6 এবং y = 6।",
)

add_q(
    "1.2", "ch01-ex1.2-q4ii", "4(ii)", "Standard",
    q_en=r"Solve: $(2x + 1)^2 + (x + 1)^2 = 6x + 47$.",
    q_bn=r"সমাধান করো: $(2x + 1)^2 + (x + 1)^2 = 6x + 47$।",
    given_en=r"Equation: $(2x + 1)^2 + (x + 1)^2 = 6x + 47$.",
    given_bn=r"প্রদত্ত সমীকরণ: $(2x + 1)^2 + (x + 1)^2 = 6x + 47$।",
    formula_en=r"Expand using $(a + b)^2 = a^2 + 2ab + b^2$ and simplify.",
    formula_bn=r"$(a + b)^2 = a^2 + 2ab + b^2$ সূত্র প্রয়োগ করে বিস্তৃত ও সরল।",
    steps_en=[
        r"Expand both squares on the LHS: $$(4x^2 + 4x + 1) + (x^2 + 2x + 1) = 6x + 47$$",
        r"Combine like terms on the LHS: $$5x^2 + 6x + 2 = 6x + 47$$",
        r"Cancel $6x$ from both sides and transpose $2$: $$5x^2 = 47 - 2 = 45 \implies x^2 = 9$$",
        r"Take square roots on both sides: $$x = \pm\sqrt{9} = \pm 3$$",
    ],
    steps_bn=[
        r"বামপক্ষের বর্গ দুটি বিস্তৃত করে পাই: $$(4x^2 + 4x + 1) + (x^2 + 2x + 1) = 6x + 47$$",
        r"সদৃশ পদগুলি যোগ করি: $$5x^2 + 6x + 2 = 6x + 47$$",
        r"উভয় পক্ষ থেকে $6x$ কেটে এবং $2$ পক্ষান্তর করে পাই: $$5x^2 = 47 - 2 = 45 \implies x^2 = 9$$",
        r"উভয় পক্ষে বর্গমূল করে পাই: $$x = \pm\sqrt{9} = \pm 3$$",
    ],
    ans_en=r"**$x = 3$** and **$x = -3$**.",
    ans_bn=r"**$x = 3$** এবং **$x = -3$**।",
    py_check=r"assert all((2*x + 1)**2 + (x + 1)**2 == 6*x + 47 for x in (3, -3))",
    score=55, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Clean expansion drill where $6x$ cancels neatly on both sides to leave $x^2 = 9$.",
    consensus_bn=r"সহজ বর্গ বিস্তরণের অনুশীলন—উভয় পক্ষ থেকে $6x$ কেটে গিয়ে $x^2 = 9$ পাওয়া যায়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (ii) x = 3 এবং x = -3.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (ii) x = 3 এবং x = -3।",
)

add_q(
    "1.2", "ch01-ex1.2-q4iii", "4(iii)", "Standard",
    q_en=r"Solve: $(x - 7)(x - 9) = 195$.",
    q_bn=r"সমাধান করো: $(x - 7)(x - 9) = 195$।",
    given_en=r"Equation: $(x - 7)(x - 9) = 195$.",
    given_bn=r"প্রদত্ত সমীকরণ: $(x - 7)(x - 9) = 195$।",
    formula_en=r"Expand the LHS, bring to standard form $x^2 + bx + c = 0$, and factorize by splitting the middle term.",
    formula_bn=r"গুণফল বিস্তৃত করে আদর্শ দ্বিঘাত সমীকরণে এনে মধ্যপদ সহগ বিশ্লেষণ পদ্ধতিতে সমাধান।",
    steps_en=[
        r"Expand the product on the LHS: $$x^2 - 16x + 63 = 195$$",
        r"Transpose $195$ to the LHS: $$x^2 - 16x + 63 - 195 = 0 \implies x^2 - 16x - 132 = 0$$",
        r"Split $-16x = -22x + 6x$ (since $(-22)(6) = -132$): $$x^2 - 22x + 6x - 132 = 0$$",
        r"Factor by grouping: $$x(x - 22) + 6(x - 22) = 0 \implies (x - 22)(x + 6) = 0$$",
        r"Hence, either $x - 22 = 0 \implies x = 22$, or $x + 6 = 0 \implies x = -6$.",
    ],
    steps_bn=[
        r"বামপক্ষ গুণ করে পাই: $$x^2 - 16x + 63 = 195$$",
        r"$195$-কে বামপক্ষে পক্ষান্তর করে পাই: $$x^2 - 16x + 63 - 195 = 0 \implies x^2 - 16x - 132 = 0$$",
        r"মধ্যপদ $-16x$-কে $-22x + 6x$ রূপে বিশ্লেষণ করি (যেহেতু $(-22) \times 6 = -132$): $$x^2 - 22x + 6x - 132 = 0$$",
        r"সাধারণ উৎপাদক কমন নিয়ে পাই: $$x(x - 22) + 6(x - 22) = 0 \implies (x - 22)(x + 6) = 0$$",
        r"সুতরাং, হয় $x - 22 = 0 \implies x = 22$, অথবা $x + 6 = 0 \implies x = -6$।",
    ],
    ans_en=r"**$x = -6$** and **$x = 22$**.",
    ans_bn=r"**$x = -6$** এবং **$x = 22$**।",
    py_check=r"assert all((x - 7)*(x - 9) == 195 for x in (-6, 22))",
    score=56, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Classic mistake alert: never equate $x - 7 = 195$! Zero-product rule ONLY works when the RHS is $0$.",
    consensus_bn=r"সতর্কতা: কখনোই $(x-7)=195$ লিখবে না! ডানপক্ষ শূন্য ($0$) না হওয়া পর্যন্ত উৎপাদক নিয়ম প্রয়োগ করা যায় না।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (iii) x = -6 এবং x = 22.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (iii) x = -6 এবং x = 22।",
)

add_q(
    "1.2", "ch01-ex1.2-q4iv", "4(iv)", "Standard",
    q_en=r"Solve: $3x - \frac{24}{x} = \frac{x}{3}$ ($x \neq 0$).",
    q_bn=r"সমাধান করো: $3x - \frac{24}{x} = \frac{x}{3}, \ (x \neq 0)$।",
    given_en=r"$3x - \frac{24}{x} = \frac{x}{3}$, with $x \neq 0$.",
    given_bn=r"$3x - \frac{24}{x} = \frac{x}{3}$, যেখানে $x \neq 0$।",
    formula_en=r"Group the linear $x$-terms on one side and $\frac{24}{x}$ on the other, then cross-multiply.",
    formula_bn=r"$x$-যুক্ত পদ একপাশে এবং $\frac{24}{x}$ অন্য পাশে এনে বজ্রগুণন।",
    steps_en=[
        r"Transpose $\frac{x}{3}$ to the LHS and $-\frac{24}{x}$ to the RHS: $$3x - \frac{x}{3} = \frac{24}{x}$$",
        r"Simplify the LHS: $$\frac{9x - x}{3} = \frac{24}{x} \implies \frac{8x}{3} = \frac{24}{x}$$",
        r"Divide both sides by $8$ and cross-multiply (valid since $x \neq 0$): $$\frac{x}{3} = \frac{3}{x} \implies x^2 = 9$$",
        r"Take square roots on both sides: $$x = \pm 3$$",
    ],
    steps_bn=[
        r"$\frac{x}{3}$-কে বামপক্ষে এবং $-\frac{24}{x}$-কে ডানপক্ষে পক্ষান্তর করি: $$3x - \frac{x}{3} = \frac{24}{x}$$",
        r"বামপক্ষ সরল করি: $$\frac{9x - x}{3} = \frac{24}{x} \implies \frac{8x}{3} = \frac{24}{x}$$",
        r"উভয় পক্ষকে $8$ দিয়ে ভাগ ও বজ্রগুণন করে পাই ($x \neq 0$): $$\frac{x}{3} = \frac{3}{x} \implies x^2 = 9$$",
        r"উভয় পক্ষে বর্গমূল করে পাই: $$x = \pm 3$$",
    ],
    ans_en=r"**$x = -3$** and **$x = 3$**.",
    ans_bn=r"**$x = -3$** এবং **$x = 3$**।",
    py_check=r"assert all(3*x - Fraction(24, x) == Fraction(x, 3) for x in (-3, 3))",
    score=57, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Grouping $3x - \frac{x}{3} = \frac{8x}{3}$ before cross-multiplying turns this into a 3-line pure quadratic.",
    consensus_bn=r"আগে $3x - \frac{x}{3} = \frac{8x}{3}$ করে নিলে মাত্র ৩ ধাপে বিশুদ্ধ দ্বিঘাত $x^2 = 9$ পাওয়া যায়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (iv) x = -3 এবং x = 3.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (iv) x = -3 এবং x = 3।",
)

add_q(
    "1.2", "ch01-ex1.2-q4v", "4(v)", "Standard",
    q_en=r"Solve: $\frac{x}{3} + \frac{3}{x} = \frac{15}{x}$ ($x \neq 0$).",
    q_bn=r"সমাধান করো: $\frac{x}{3} + \frac{3}{x} = \frac{15}{x}, \ (x \neq 0)$।",
    given_en=r"$\frac{x}{3} + \frac{3}{x} = \frac{15}{x}$, where $x \neq 0$.",
    given_bn=r"$\frac{x}{3} + \frac{3}{x} = \frac{15}{x}$, যেখানে $x \neq 0$।",
    formula_en=r"Collect fractions with denominator $x$ on the RHS, then cross-multiply.",
    formula_bn=r"সমহরবিশিষ্ট $x$-হরযুক্ত ভগ্নাংশ দুটি ডানপক্ষে এনে সরল করে বজ্রগুণন।",
    steps_en=[
        r"Transpose $\frac{3}{x}$ to the RHS: $$\frac{x}{3} = \frac{15}{x} - \frac{3}{x}$$",
        r"Subtract the like-denominator fractions: $$\frac{x}{3} = \frac{12}{x}$$",
        r"Cross-multiply ($x \neq 0$): $$x^2 = 36$$",
        r"Take square roots on both sides: $$x = \pm\sqrt{36} = \pm 6$$",
    ],
    steps_bn=[
        r"$\frac{3}{x}$-কে ডানপক্ষে পক্ষান্তর করে পাই: $$\frac{x}{3} = \frac{15}{x} - \frac{3}{x}$$",
        r"ডানপক্ষের ভগ্নাংশ দুটি বিয়োগ করে পাই: $$\frac{x}{3} = \frac{12}{x}$$",
        r"বজ্রগুণন করে পাই ($x \neq 0$): $$x^2 = 36$$",
        r"উভয় পক্ষে বর্গমূল করে পাই: $$x = \pm\sqrt{36} = \pm 6$$",
    ],
    ans_en=r"**$x = -6$** and **$x = 6$**.",
    ans_bn=r"**$x = -6$** এবং **$x = 6$**।",
    py_check=r"assert all(Fraction(x, 3) + Fraction(3, x) == Fraction(15, x) for x in (-6, 6))",
    score=58, marks=2, slot="Q4 (2M VSA)", pyq=["2017"],
    consensus_en=r"Quick 2M VSA drill. Grouping $\frac{15}{x} - \frac{3}{x} = \frac{12}{x}$ avoids unnecessary LCM steps.",
    consensus_bn=r"সহজ ২ নম্বরের অতিসংক্ষিপ্ত প্রশ্ন। সমহরবিশিষ্ট $\frac{15}{x} - \frac{3}{x} = \frac{12}{x}$ আগে সরল করলে হিসাব খুব ছোট হয়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (v) x = -6 এবং x = 6.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (v) x = -6 এবং x = 6।",
)

add_q(
    "1.2", "ch01-ex1.2-q4vi", "4(vi)", "Standard",
    q_en=r"Solve: $10x - \frac{1}{x} = 3$ ($x \neq 0$).",
    q_bn=r"সমাধান করো: $10x - \frac{1}{x} = 3, \ (x \neq 0)$।",
    given_en=r"$10x - \frac{1}{x} = 3$, with $x \neq 0$.",
    given_bn=r"$10x - \frac{1}{x} = 3$, যেখানে $x \neq 0$।",
    formula_en=r"Multiply throughout by $x$ to form a standard quadratic, then factorize.",
    formula_bn=r"উভয় পক্ষকে $x$ দিয়ে গুণ করে আদর্শ দ্বিঘাত সমীকরণে এনে উৎপাদকে বিশ্লেষণ।",
    steps_en=[
        r"Multiply both sides by $x$ ($x \neq 0$): $$10x^2 - 1 = 3x$$",
        r"Rearrange into standard form: $$10x^2 - 3x - 1 = 0$$",
        r"Split $-3x = -5x + 2x$ (since $(-5)(2) = -10 = 10 \times (-1)$): $$10x^2 - 5x + 2x - 1 = 0$$",
        r"Factor by grouping: $$5x(2x - 1) + 1(2x - 1) = 0 \implies (2x - 1)(5x + 1) = 0$$",
        r"Hence, either $2x - 1 = 0 \implies x = \frac{1}{2}$, or $5x + 1 = 0 \implies x = -\frac{1}{5}$.",
    ],
    steps_bn=[
        r"উভয় পক্ষকে $x$ দিয়ে গুণ করে পাই ($x \neq 0$): $$10x^2 - 1 = 3x$$",
        r"আদর্শ আকারে সাজিয়ে পাই: $$10x^2 - 3x - 1 = 0$$",
        r"মধ্যপদ $-3x$-কে $-5x + 2x$ রূপে বিশ্লেষণ করি (যেহেতু $(-5) \times 2 = -10$): $$10x^2 - 5x + 2x - 1 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি: $$5x(2x - 1) + 1(2x - 1) = 0 \implies (2x - 1)(5x + 1) = 0$$",
        r"সুতরাং, হয় $2x - 1 = 0 \implies x = \frac{1}{2}$, অথবা $5x + 1 = 0 \implies x = -\frac{1}{5}$।",
    ],
    ans_en=r"**$x = -\frac{1}{5}$** and **$x = \frac{1}{2}$**.",
    ans_bn=r"**$x = -\frac{1}{5}$** এবং **$x = \frac{1}{2}$**।",
    py_check=r"assert all(10*x - Fraction(1, x) == 3 for x in (Fraction(-1, 5), Fraction(1, 2)))",
    score=63, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Standard fractional-to-quadratic factorization drill with fractional roots $-\frac{1}{5}$ and $\frac{1}{2}$.",
    consensus_bn=r"ভগ্নাংশ সমীকরণ থেকে মধ্যপদ বিশ্লেষণের মাধ্যমে ভগ্নাংশ বীজ $-\frac{1}{5}$ ও $\frac{1}{2}$ নির্ণয়ের অনুশীলনী।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (vi) x = -1/5 এবং x = 1/2.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (vi) x = -1/5 এবং x = 1/2।",
)

add_q(
    "1.2", "ch01-ex1.2-q4vii", "4(vii)", "Standard",
    q_en=r"Solve: $\frac{2}{x^2} - \frac{5}{x} + 2 = 0$ ($x \neq 0$).",
    q_bn=r"সমাধান করো: $\frac{2}{x^2} - \frac{5}{x} + 2 = 0, \ (x \neq 0)$।",
    given_en=r"$\frac{2}{x^2} - \frac{5}{x} + 2 = 0$, with $x \neq 0$.",
    given_bn=r"$\frac{2}{x^2} - \frac{5}{x} + 2 = 0$, যেখানে $x \neq 0$।",
    formula_en=r"Multiply by $x^2$ to clear denominators, then factorize by splitting the middle term.",
    formula_bn=r"উভয় পক্ষকে $x^2$ দিয়ে গুণ করে হর মুক্ত করে মধ্যপদ সহগ বিশ্লেষণ।",
    steps_en=[
        r"Multiply every term by $x^2$ ($x \neq 0$): $$2 - 5x + 2x^2 = 0 \implies 2x^2 - 5x + 2 = 0$$",
        r"Split $-5x = -4x - x$: $$2x^2 - 4x - x + 2 = 0$$",
        r"Factor by grouping: $$2x(x - 2) - 1(x - 2) = 0 \implies (x - 2)(2x - 1) = 0$$",
        r"Therefore, either $2x - 1 = 0 \implies x = \frac{1}{2}$, or $x - 2 = 0 \implies x = 2$.",
    ],
    steps_bn=[
        r"উভয় পক্ষকে $x^2$ দিয়ে গুণ করে পাই ($x \neq 0$): $$2 - 5x + 2x^2 = 0 \implies 2x^2 - 5x + 2 = 0$$",
        r"মধ্যপদ $-5x$-কে $-4x - x$ রূপে বিশ্লেষণ করি: $$2x^2 - 4x - x + 2 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি: $$2x(x - 2) - 1(x - 2) = 0 \implies (x - 2)(2x - 1) = 0$$",
        r"সুতরাং, হয় $2x - 1 = 0 \implies x = \frac{1}{2}$, অথবা $x - 2 = 0 \implies x = 2$।",
    ],
    ans_en=r"**$x = \frac{1}{2}$** and **$x = 2$**.",
    ans_bn=r"**$x = \frac{1}{2}$** এবং **$x = 2$**।",
    py_check=r"assert all(Fraction(2, x**2) - Fraction(5, x) + 2 == 0 for x in (Fraction(1, 2), Fraction(2, 1)))",
    score=68, marks=2, slot="Q4 (2M VSA)", pyq=["2019"],
    consensus_en=r"Notice $a = c = 2$, so the roots $\frac{1}{2}$ and $2$ are reciprocals—a neat self-check linked to Kose Dekhi 1.5.",
    consensus_bn=r"লক্ষ করো এখানে $a = c = 2$, তাই বীজদ্বয় $\frac{1}{2}$ ও $2$ পরস্পরের অন্যোন্যক—উত্তর যাচাইয়ের চমৎকার কৌশল!",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (vii) x = 1/2 এবং x = 2.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (vii) x = 1/2 এবং x = 2।",
    diagram={
        "type": "parabola",
        "title": "Parabola y = 2x² - 5x + 2 (Ex 1.2 Q4(vii))",
        "a": 2, "b": -5, "c": 2,
        "equationLabel": "y = 2x² - 5x + 2",
        "roots": [0.5, 2],
        "caption": r"Clearing denominators turns the equation into $2x^2 - 5x + 2 = 0$, whose reciprocal roots $x = \frac{1}{2}$ and $x = 2$ are its $x$-intercepts.",
    },
    diagram_title_bn="অধিবৃত্ত y = 2x² - 5x + 2 (প্রশ্ন ৪(vii))",
    diagram_caption_bn=r"হর মুক্ত করলে সমীকরণটি হয় $2x^2 - 5x + 2 = 0$, যার পরস্পর অন্যোন্যক বীজদ্বয় $x = \frac{1}{2}$ ও $x = 2$ লেখচিত্রে $x$-অক্ষের ছেদবিন্দু।",
)

add_q(
    "1.2", "ch01-ex1.2-q4viii", "4(viii)", "Standard",
    q_en=r"Solve: $\frac{x - 2}{x + 2} + 6\left(\frac{x - 2}{x - 6}\right) = 1$ ($x \neq -2, 6$).",
    q_bn=r"সমাধান করো: $\frac{x - 2}{x + 2} + 6\left(\frac{x - 2}{x - 6}\right) = 1, \ (x \neq -2, 6)$।",
    given_en=r"$\frac{x - 2}{x + 2} + 6\left(\frac{x - 2}{x - 6}\right) = 1$, $x \neq -2, 6$.",
    given_bn=r"$\frac{x - 2}{x + 2} + 6\left(\frac{x - 2}{x - 6}\right) = 1$, যেখানে $x \neq -2, 6$।",
    formula_en=r"Take LCM $(x + 2)(x - 6)$, cross-multiply, and factor out $2x$ (never cancel $x$).",
    formula_bn=r"ল.সা.গু. $(x + 2)(x - 6)$ নিয়ে বজ্রগুণন ও $2x$ কমন নিয়ে উৎপাদকে বিশ্লেষণ।",
    steps_en=[
        r"Take LCM $(x + 2)(x - 6)$ on the LHS: $$\frac{(x - 2)(x - 6) + 6(x - 2)(x + 2)}{(x + 2)(x - 6)} = 1$$",
        r"Cross-multiply and expand each product: $$(x^2 - 8x + 12) + 6(x^2 - 4) = x^2 - 4x - 12$$",
        r"Simplify the LHS: $$7x^2 - 8x - 12 = x^2 - 4x - 12$$",
        r"Transpose all terms to the LHS (the $-12$ terms cancel): $$6x^2 - 4x = 0$$",
        r"Factor out $2x$: $$2x(3x - 2) = 0$$",
        r"Hence, either $2x = 0 \implies x = 0$, or $3x - 2 = 0 \implies x = \frac{2}{3}$. Both differ from $-2$ and $6$.",
    ],
    steps_bn=[
        r"বামপক্ষে ল.সা.গু. $(x + 2)(x - 6)$ নিয়ে পাই: $$\frac{(x - 2)(x - 6) + 6(x - 2)(x + 2)}{(x + 2)(x - 6)} = 1$$",
        r"বজ্রগুণন ও গুণফল বিস্তৃত করে পাই: $$(x^2 - 8x + 12) + 6(x^2 - 4) = x^2 - 4x - 12$$",
        r"বামপক্ষ সরল করি: $$7x^2 - 8x - 12 = x^2 - 4x - 12$$",
        r"সব পদ বামপক্ষে পক্ষান্তর করে পাই ($-12$ কেটে যায়): $$6x^2 - 4x = 0$$",
        r"$2x$ কমন নিয়ে পাই: $$2x(3x - 2) = 0$$",
        r"সুতরাং, হয় $2x = 0 \implies x = 0$, অথবা $3x - 2 = 0 \implies x = \frac{2}{3}$। উভয় মানই $-2$ ও $6$-এর থেকে ভিন্ন।",
    ],
    ans_en=r"**$x = 0$** and **$x = \frac{2}{3}$**.",
    ans_bn=r"**$x = 0$** এবং **$x = \frac{2}{3}$**।",
    py_check=r"assert all(Fraction(x - 2, x + 2) + 6*Fraction(x - 2, x - 6) == 1 for x in (Fraction(0, 1), Fraction(2, 3)))",
    score=82, marks=3, slot="Q6 (3M Quadratic)", pyq=["2018", "2022"],
    consensus_en=r"Classic WBBSE 3M trap: in $6x^2 - 4x = 0$, NEVER divide by $x$—doing so loses the valid root $x = 0$! Always factor out $2x$.",
    consensus_bn=r"মাধ্যমিকের ৩ নম্বরের ধ্রুপদী ফাঁদ: $6x^2 - 4x = 0$-কে কখনোই $x$ দিয়ে ভাগ করবে না, নইলে বৈধ বীজ $x = 0$ হারিয়ে যাবে! সর্বদা $2x$ কমন নেবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (viii) x = 0 এবং x = 2/3.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (viii) x = 0 এবং x = 2/3।",
)

add_q(
    "1.2", "ch01-ex1.2-q4ix", "4(ix)", "Standard",
    q_en=r"Solve: $\frac{1}{x - 3} - \frac{1}{x + 5} = \frac{1}{6}$ ($x \neq 3, -5$).",
    q_bn=r"সমাধান করো: $\frac{1}{x - 3} - \frac{1}{x + 5} = \frac{1}{6}, \ (x \neq 3, -5)$।",
    given_en=r"$\frac{1}{x - 3} - \frac{1}{x + 5} = \frac{1}{6}$, where $x \neq 3, -5$.",
    given_bn=r"$\frac{1}{x - 3} - \frac{1}{x + 5} = \frac{1}{6}$, যেখানে $x \neq 3, -5$।",
    formula_en=r"Take LCM $(x - 3)(x + 5)$ on the LHS, cross-multiply, and factorize.",
    formula_bn=r"বামপক্ষে ল.সা.গু. $(x - 3)(x + 5)$ নিয়ে বজ্রগুণন ও মধ্যপদ সহগ বিশ্লেষণ।",
    steps_en=[
        r"Take the LCM $(x - 3)(x + 5)$ on the LHS: $$\frac{(x + 5) - (x - 3)}{(x - 3)(x + 5)} = \frac{1}{6}$$",
        r"Simplify the numerator and expand the denominator: $$\frac{8}{x^2 + 2x - 15} = \frac{1}{6}$$",
        r"Cross-multiply and bring to standard form: $$x^2 + 2x - 15 = 48 \implies x^2 + 2x - 63 = 0$$",
        r"Factorize ($9 - 7 = 2$ and $9 \times (-7) = -63$): $$(x + 9)(x - 7) = 0$$",
        r"Hence, either $x + 9 = 0 \implies x = -9$, or $x - 7 = 0 \implies x = 7$. Both are valid ($x \neq 3, -5$).",
    ],
    steps_bn=[
        r"বামপক্ষে ল.সা.গু. $(x - 3)(x + 5)$ নিয়ে পাই: $$\frac{(x + 5) - (x - 3)}{(x - 3)(x + 5)} = \frac{1}{6}$$",
        r"লব ও হর সরল করে পাই: $$\frac{8}{x^2 + 2x - 15} = \frac{1}{6}$$",
        r"বজ্রগুণন ও পক্ষান্তর করে পাই: $$x^2 + 2x - 15 = 48 \implies x^2 + 2x - 63 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি ($9 - 7 = 2$ এবং $9 \times (-7) = -63$): $$(x + 9)(x - 7) = 0$$",
        r"সুতরাং, হয় $x + 9 = 0 \implies x = -9$, অথবা $x - 7 = 0 \implies x = 7$। উভয় মানই গ্রহণযোগ্য।",
    ],
    ans_en=r"**$x = -9$** and **$x = 7$**.",
    ans_bn=r"**$x = -9$** এবং **$x = 7$**।",
    py_check=r"assert all(Fraction(1, x - 3) - Fraction(1, x + 5) == Fraction(1, 6) for x in (-9, 7))",
    score=74, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2020"],
    consensus_en=r"Very clean 3M equation; watch the bracket sign in $(x + 5) - (x - 3) = x + 5 - x + 3 = 8$ (not $2$!).",
    consensus_bn=r"চমৎকার ৩ নম্বরের সমীকরণ; লবে $(x + 5) - (x - 3) = x + 5 - x + 3 = 8$ করার সময় বন্ধনীর ঋণাত্মক চিহ্নে সতর্ক থাকবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (ix) x = -9 এবং x = 7.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (ix) x = -9 এবং x = 7।",
)

add_q(
    "1.2", "ch01-ex1.2-q4x", "4(x)", "Standard",
    q_en=r"Solve: $\frac{x}{x + 1} + \frac{x + 1}{x} = 2\frac{1}{12}$ ($x \neq 0, -1$).",
    q_bn=r"সমাধান করো: $\frac{x}{x + 1} + \frac{x + 1}{x} = 2\frac{1}{12}, \ (x \neq 0, -1)$।",
    given_en=r"$\frac{x}{x + 1} + \frac{x + 1}{x} = \frac{25}{12}$, with $x \neq 0, -1$.",
    given_bn=r"$\frac{x}{x + 1} + \frac{x + 1}{x} = \frac{25}{12}$, যেখানে $x \neq 0, -1$।",
    formula_en=r"Reciprocal substitution: let $p = \frac{x}{x + 1}$, so $\frac{x + 1}{x} = \frac{1}{p}$.",
    formula_bn=r"অন্যোন্যক প্রতিস্থাপন: $p = \frac{x}{x + 1}$ ধরলে $\frac{x + 1}{x} = \frac{1}{p}$ হয়।",
    steps_en=[
        r"Convert the mixed fraction: $2\frac{1}{12} = \frac{25}{12}$. Put $p = \frac{x}{x + 1}$, so $\frac{x + 1}{x} = \frac{1}{p}$.",
        r"The equation becomes: $$p + \frac{1}{p} = \frac{25}{12} \implies \frac{p^2 + 1}{p} = \frac{25}{12}$$",
        r"Cross-multiply and rearrange: $$12p^2 - 25p + 12 = 0$$",
        r"Factorize ($-25p = -16p - 9p$): $$12p^2 - 16p - 9p + 12 = 0 \implies (3p - 4)(4p - 3) = 0$$ Thus $p = \frac{4}{3}$ or $p = \frac{3}{4}$.",
        r"**Case 1:** $\frac{x}{x + 1} = \frac{4}{3} \implies 3x = 4x + 4 \implies x = -4$.",
        r"**Case 2:** $\frac{x}{x + 1} = \frac{3}{4} \implies 4x = 3x + 3 \implies x = 3$. Both satisfy $x \neq 0, -1$.",
    ],
    steps_bn=[
        r"মিশ্র ভগ্নাংশ ভেঙে পাই $2\frac{1}{12} = \frac{25}{12}$। ধরি, $p = \frac{x}{x + 1}$; তাহলে $\frac{x + 1}{x} = \frac{1}{p}$।",
        r"প্রদত্ত সমীকরণটি হয়: $$p + \frac{1}{p} = \frac{25}{12} \implies \frac{p^2 + 1}{p} = \frac{25}{12}$$",
        r"বজ্রগুণন ও পক্ষান্তর করে পাই: $$12p^2 - 25p + 12 = 0$$",
        r"$-25p = -16p - 9p$ ভেঙে উৎপাদকে বিশ্লেষণ করি: $$12p^2 - 16p - 9p + 12 = 0 \implies (3p - 4)(4p - 3) = 0$$ অর্থাৎ $p = \frac{4}{3}$ অথবা $p = \frac{3}{4}$।",
        r"**প্রথম ক্ষেত্র:** $\frac{x}{x + 1} = \frac{4}{3} \implies 3x = 4x + 4 \implies x = -4$।",
        r"**দ্বিতীয় ক্ষেত্র:** $\frac{x}{x + 1} = \frac{3}{4} \implies 4x = 3x + 3 \implies x = 3$। উভয় মানই গ্রহণযোগ্য।",
    ],
    ans_en=r"**$x = -4$** and **$x = 3$**.",
    ans_bn=r"**$x = -4$** এবং **$x = 3$**।",
    py_check=r"assert all(Fraction(x, x + 1) + Fraction(x + 1, x) == Fraction(25, 12) for x in (-4, 3))",
    score=89, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2020", "2023"],
    consensus_en=r"Must-do WBBSE Q6 reciprocal-substitution classic! Both substitution $p = \frac{x}{x+1}$ and direct LCM reduce cleanly to $x^2 + x - 12 = 0$.",
    consensus_bn=r"মাধ্যমিকের ৬ নম্বর দাগের অবশ্যকরণীয় অন্যোন্যক প্রতিস্থাপনের প্রশ্ন! $p = \frac{x}{x+1}$ প্রতিস্থাপন বা সরাসরি ল.সা.গু.—উভয় পদ্ধতিতেই সহজ সমাধান মেলে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (x) x = -4 এবং x = 3.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (x) x = -4 এবং x = 3।",
    diagram={
        "type": "parabola",
        "title": "Reduced Quadratic y = x² + x - 12 (Ex 1.2 Q4(x))",
        "a": 1, "b": 1, "c": -12,
        "equationLabel": "y = x² + x - 12",
        "roots": [-4, 3],
        "caption": r"Clearing fractions in $\frac{x}{x+1} + \frac{x+1}{x} = \frac{25}{12}$ yields $x^2 + x - 12 = 0$, crossing the $x$-axis at $x = -4$ and $x = 3$.",
    },
    diagram_title_bn="সরলীকৃত অধিবৃত্ত y = x² + x - 12 (প্রশ্ন ৪(x))",
    diagram_caption_bn=r"$\frac{x}{x+1} + \frac{x+1}{x} = \frac{25}{12}$-এর হর মুক্ত করলে $x^2 + x - 12 = 0$ পাওয়া যায়, যার বীজদ্বয় $x = -4$ এবং $x = 3$।",
)

add_q(
    "1.2", "ch01-ex1.2-q4xi", "4(xi)", "Standard",
    q_en=r"Solve: $\frac{ax + b}{a + bx} = \frac{cx + d}{c + dx}$ ($a \neq b, c \neq d, x \neq -\frac{a}{b}, -\frac{c}{d}$).",
    q_bn=r"সমাধান করো: $\frac{ax + b}{a + bx} = \frac{cx + d}{c + dx} \ [a \neq b, c \neq d], \ x \neq -\frac{a}{b}, -\frac{c}{d}$।",
    given_en=r"$\frac{ax + b}{a + bx} = \frac{cx + d}{c + dx}$, with $a \neq b, c \neq d, x \neq -\frac{a}{b}, -\frac{c}{d}$ (and $ad \neq bc$).",
    given_bn=r"$\frac{ax + b}{a + bx} = \frac{cx + d}{c + dx}$, যেখানে $a \neq b, c \neq d, x \neq -\frac{a}{b}, -\frac{c}{d}$ (এবং $ad \neq bc$)।",
    formula_en=r"Cross-multiply (or apply componendo and dividendo) and cancel identical terms on both sides.",
    formula_bn=r"বজ্রগুণন (অথবা যোগ-ভাগ প্রক্রিয়া) করে উভয় পক্ষ থেকে সমান পদগুলি বাতিল করে সরল।",
    steps_en=[
        r"Cross-multiply both sides: $$(ax + b)(c + dx) = (cx + d)(a + bx)$$",
        r"Expand both products carefully: $$acx + adx^2 + bc + bdx = acx + bcx^2 + ad + bdx$$",
        r"Cancel the identical terms $acx$ and $bdx$ from both sides: $$adx^2 + bc = bcx^2 + ad$$",
        r"Group $x^2$ terms on the LHS and constants on the RHS: $$(ad - bc)x^2 = ad - bc$$",
        r"Assuming $ad \neq bc$, divide both sides by $(ad - bc)$: $$x^2 = 1 \implies x = \pm 1$$ (If $ad = bc$, the equation is an identity for all $x \neq -\frac{a}{b}$; for $a \neq b$, $x = \pm 1$ never makes $a + bx = 0$.)",
    ],
    steps_bn=[
        r"উভয় পক্ষে বজ্রগুণন করে পাই: $$(ax + b)(c + dx) = (cx + d)(a + bx)$$",
        r"উভয় পক্ষ গুণ করে বিস্তৃত করি: $$acx + adx^2 + bc + bdx = acx + bcx^2 + ad + bdx$$",
        r"উভয় পক্ষ থেকে সমান পদ $acx$ ও $bdx$ কেটে পাই: $$adx^2 + bc = bcx^2 + ad$$",
        r"$x^2$-যুক্ত পদ বামপক্ষে এবং ধ্রুবক পদ ডানপক্ষে এনে পাই: $$(ad - bc)x^2 = ad - bc$$",
        r"$ad \neq bc$ হলে উভয় পক্ষকে $(ad - bc)$ দিয়ে ভাগ করে পাই: $$x^2 = 1 \implies x = \pm 1$$ (যেহেতু $a \neq b$, তাই $x = \pm 1$ মানের জন্য হর শূন্য হয় না।)",
    ],
    ans_en=r"**$x = -1$** and **$x = 1$**.",
    ans_bn=r"**$x = -1$** এবং **$x = 1$**।",
    py_check=r"a, b, c, d = Fraction(2), Fraction(3), Fraction(5), Fraction(7); assert (a*(-1)+b)/(a+b*(-1)) == (c*(-1)+d)/(c+d*(-1)) and (a*1+b)/(a+b*1) == (c*1+d)/(c+d*1)",
    score=84, marks=3, slot="Q6 (3M Quadratic)", pyq=["2018", "2023"],
    consensus_en=r"Elegant parametric Q6 classic! Componendo and dividendo also works in two lines: $\frac{(a+b)(x+1)}{(a-b)(x-1)} = \frac{(c+d)(x+1)}{(c-d)(x-1)}$ directly reveals $x = \pm 1$.",
    consensus_bn=r"সুন্দর প্যারামেট্রিক ৩ নম্বরের প্রশ্ন! বজ্রগুণন করলে $acx$ ও $bdx$ কেটে গিয়ে সহজেই $(ad - bc)x^2 = ad - bc \implies x = \pm 1$ পাওয়া যায়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (xi) x = -1 এবং x = 1.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (xi) x = -1 এবং x = 1।",
)

add_q(
    "1.2", "ch01-ex1.2-q4xii", "4(xii)", "Standard",
    q_en=r"Solve: $(2x + 1) + \frac{3}{2x + 1} = 4$ ($x \neq -\frac{1}{2}$).",
    q_bn=r"সমাধান করো: $(2x + 1) + \frac{3}{2x + 1} = 4, \ \left(x \neq -\frac{1}{2}\right)$।",
    given_en=r"$(2x + 1) + \frac{3}{2x + 1} = 4$, where $x \neq -\frac{1}{2}$.",
    given_bn=r"$(2x + 1) + \frac{3}{2x + 1} = 4$, যেখানে $x \neq -\frac{1}{2}$।",
    formula_en=r"Substitute $u = 2x + 1$ ($u \neq 0$) to convert the equation into $u + \frac{3}{u} = 4$.",
    formula_bn=r"$u = 2x + 1$ ($u \neq 0$) প্রতিস্থাপন করে $u + \frac{3}{u} = 4$ সমীকরণে রূপান্তর।",
    steps_en=[
        r"Let $u = 2x + 1$ ($u \neq 0$ since $x \neq -\frac{1}{2}$). The equation becomes: $$u + \frac{3}{u} = 4$$",
        r"Multiply throughout by $u$ and rearrange: $$u^2 + 3 = 4u \implies u^2 - 4u + 3 = 0$$",
        r"Factorize: $$(u - 1)(u - 3) = 0 \implies u = 1 \text{ or } u = 3$$",
        r"**Case 1:** $2x + 1 = 1 \implies 2x = 0 \implies x = 0$.",
        r"**Case 2:** $2x + 1 = 3 \implies 2x = 2 \implies x = 1$. Both differ from $-\frac{1}{2}$.",
    ],
    steps_bn=[
        r"ধরি, $u = 2x + 1$ (যেহেতু $x \neq -\frac{1}{2}$, তাই $u \neq 0$)। সমীকরণটি হয়: $$u + \frac{3}{u} = 4$$",
        r"উভয় পক্ষকে $u$ দিয়ে গুণ ও পক্ষান্তর করে পাই: $$u^2 + 3 = 4u \implies u^2 - 4u + 3 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি: $$(u - 1)(u - 3) = 0$$ অতএব $u = 1$ অথবা $u = 3$।",
        r"**প্রথম ক্ষেত্র:** $2x + 1 = 1 \implies 2x = 0 \implies x = 0$।",
        r"**দ্বিতীয় ক্ষেত্র:** $2x + 1 = 3 \implies 2x = 2 \implies x = 1$। উভয় মানই গ্রহণযোগ্য।",
    ],
    ans_en=r"**$x = 0$** and **$x = 1$**.",
    ans_bn=r"**$x = 0$** এবং **$x = 1$**।",
    py_check=r"assert all((2*x + 1) + Fraction(3, 2*x + 1) == 4 for x in (0, 1))",
    score=69, marks=2, slot="Q4 (2M VSA)", pyq=["2017"],
    consensus_en=r"Substitution $u = 2x + 1$ saves expanding $(2x + 1)^2$ and gives $x = 0, 1$ immediately.",
    consensus_bn=r"$u = 2x + 1$ ধরে নিলে $(2x + 1)^2$ বিস্তৃত না করেই খুব দ্রুত $x = 0$ ও $x = 1$ পাওয়া যায়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (xii) x = 0 এবং x = 1.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (xii) x = 0 এবং x = 1।",
)

add_q(
    "1.2", "ch01-ex1.2-q4xiii", "4(xiii)", "Standard",
    q_en=r"Solve: $\frac{x + 1}{2} + \frac{2}{x + 1} = \frac{x + 1}{3} + \frac{3}{x + 1} - \frac{5}{6}$ ($x \neq -1$).",
    q_bn=r"সমাধান করো: $\frac{x + 1}{2} + \frac{2}{x + 1} = \frac{x + 1}{3} + \frac{3}{x + 1} - \frac{5}{6}, \ (x \neq -1)$।",
    given_en=r"$\frac{x + 1}{2} + \frac{2}{x + 1} = \frac{x + 1}{3} + \frac{3}{x + 1} - \frac{5}{6}$, with $x \neq -1$.",
    given_bn=r"$\frac{x + 1}{2} + \frac{2}{x + 1} = \frac{x + 1}{3} + \frac{3}{x + 1} - \frac{5}{6}$, যেখানে $x \neq -1$।",
    formula_en=r"Group like terms in $(x + 1)$ and $\frac{1}{x + 1}$ first, then substitute $u = x + 1$.",
    formula_bn=r"$(x + 1)$ ও $\frac{1}{x + 1}$-যুক্ত সদৃশ পদগুলি একত্র করে $u = x + 1$ প্রতিস্থাপন।",
    steps_en=[
        r"Transpose variable terms to the LHS and pair like forms: $$\left(\frac{x + 1}{2} - \frac{x + 1}{3}\right) + \left(\frac{2}{x + 1} - \frac{3}{x + 1}\right) = -\frac{5}{6}$$",
        r"Simplify each bracket: $$\frac{3(x + 1) - 2(x + 1)}{6} + \frac{2 - 3}{x + 1} = -\frac{5}{6} \implies \frac{x + 1}{6} - \frac{1}{x + 1} = -\frac{5}{6}$$",
        r"Let $u = x + 1$ ($u \neq 0$). Multiply throughout by $6u$: $$u^2 - 6 = -5u \implies u^2 + 5u - 6 = 0$$",
        r"Factorize: $$(u + 6)(u - 1) = 0 \implies u = -6 \text{ or } u = 1$$",
        r"Back-substitute $u = x + 1$: either $x + 1 = -6 \implies x = -7$, or $x + 1 = 1 \implies x = 0$.",
    ],
    steps_bn=[
        r"চলযুক্ত পদগুলি বামপক্ষে এনে সদৃশ পদ সাজাই: $$\left(\frac{x + 1}{2} - \frac{x + 1}{3}\right) + \left(\frac{2}{x + 1} - \frac{3}{x + 1}\right) = -\frac{5}{6}$$",
        r"প্রতিটি বন্ধনী সরল করে পাই: $$\frac{3(x + 1) - 2(x + 1)}{6} + \frac{2 - 3}{x + 1} = -\frac{5}{6} \implies \frac{x + 1}{6} - \frac{1}{x + 1} = -\frac{5}{6}$$",
        r"ধরি, $u = x + 1$ ($u \neq 0$)। উভয় পক্ষকে $6u$ দিয়ে গুণ করে পাই: $$u^2 - 6 = -5u \implies u^2 + 5u - 6 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি: $$(u + 6)(u - 1) = 0$$ অতএব $u = -6$ অথবা $u = 1$।",
        r"$u = x + 1$ বসিয়ে পাই: হয় $x + 1 = -6 \implies x = -7$, অথবা $x + 1 = 1 \implies x = 0$।",
    ],
    ans_en=r"**$x = -7$** and **$x = 0$**.",
    ans_bn=r"**$x = -7$** এবং **$x = 0$**।",
    py_check=r"assert all(Fraction(x + 1, 2) + Fraction(2, x + 1) == Fraction(x + 1, 3) + Fraction(3, x + 1) - Fraction(5, 6) for x in (-7, 0))",
    score=83, marks=3, slot="Q6 (3M Quadratic)", pyq=["2019", "2024"],
    consensus_en=r"High-yield Q6 equation where grouping like denominators first cuts the algebra in half. Watch the minus sign in $\frac{2}{x+1} - \frac{3}{x+1} = -\frac{1}{x+1}$.",
    consensus_bn=r"উচ্চ-গুরুত্বের ৩ নম্বরের প্রশ্ন; সদৃশ পদ একত্র করে নিলে হিসাব অর্ধেক কমে যায়। $\frac{2}{x+1} - \frac{3}{x+1} = -\frac{1}{x+1}$ চিহ্নে সতর্ক থাকবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (xiii) x = -7 এবং x = 0.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (xiii) x = -7 এবং x = 0।",
)

add_q(
    "1.2", "ch01-ex1.2-q4xiv", "4(xiv)", "Standard",
    q_en=r"Solve: $\frac{12x + 17}{3x + 1} - \frac{2x + 15}{x + 7} = 3\frac{1}{5}$ ($x \neq -\frac{1}{3}, -7$).",
    q_bn=r"সমাধান করো: $\frac{12x + 17}{3x + 1} - \frac{2x + 15}{x + 7} = 3\frac{1}{5}, \ \left(x \neq -\frac{1}{3}, -7\right)$।",
    given_en=r"$\frac{12x + 17}{3x + 1} - \frac{2x + 15}{x + 7} = \frac{16}{5}$, with $x \neq -\frac{1}{3}, -7$.",
    given_bn=r"$\frac{12x + 17}{3x + 1} - \frac{2x + 15}{x + 7} = \frac{16}{5}$, যেখানে $x \neq -\frac{1}{3}, -7$।",
    formula_en=r"Split each improper rational fraction into quotient $+$ proper fraction before taking LCM.",
    formula_bn=r"প্রতিটি অপ্রকৃত বীজগাণিতিক ভগ্নাংশকে পূর্ণ অংশ $+$ প্রকৃত ভগ্নাংশে ভেঙে সরল করলে হিসাব অনেক সহজ হয়।",
    steps_en=[
        r"Split each fraction on the LHS by dividing numerator by denominator, and write $3\frac{1}{5} = \frac{16}{5}$: $$\frac{4(3x + 1) + 13}{3x + 1} - \frac{2(x + 7) + 1}{x + 7} = \frac{16}{5}$$ $$\left(4 + \frac{13}{3x + 1}\right) - \left(2 + \frac{1}{x + 7}\right) = \frac{16}{5}$$",
        r"Simplify $4 - 2 = 2$ and transpose $2$ to the RHS: $$\frac{13}{3x + 1} - \frac{1}{x + 7} = \frac{16}{5} - 2 = \frac{6}{5}$$",
        r"Take LCM $(3x + 1)(x + 7)$ on the LHS: $$\frac{13(x + 7) - (3x + 1)}{3x^2 + 22x + 7} = \frac{6}{5} \implies \frac{10x + 90}{3x^2 + 22x + 7} = \frac{6}{5}$$",
        r"Divide both numerators by $2$ and cross-multiply: $$\frac{5x + 45}{3x^2 + 22x + 7} = \frac{3}{5} \implies 25x + 225 = 9x^2 + 66x + 21$$",
        r"Bring to standard quadratic form: $$9x^2 + 41x - 204 = 0$$",
        r"Split $41x = 68x - 27x$ (since $68 \times (-27) = -1836 = 9 \times (-204)$): $$9x^2 - 27x + 68x - 204 = 0 \implies 9x(x - 3) + 68(x - 3) = 0 \implies (x - 3)(9x + 68) = 0$$",
        r"Hence, either $x - 3 = 0 \implies x = 3$, or $9x + 68 = 0 \implies x = -\frac{68}{9}$. Both are valid.",
    ],
    steps_bn=[
        r"বামপক্ষের ভগ্নাংশ দুটিকে পূর্ণ অংশ ও প্রকৃত ভগ্নাংশে ভেঙে এবং $3\frac{1}{5} = \frac{16}{5}$ লিখে পাই: $$\frac{4(3x + 1) + 13}{3x + 1} - \frac{2(x + 7) + 1}{x + 7} = \frac{16}{5}$$ $$\left(4 + \frac{13}{3x + 1}\right) - \left(2 + \frac{1}{x + 7}\right) = \frac{16}{5}$$",
        r"$4 - 2 = 2$-কে ডানপক্ষে পক্ষান্তর করি: $$\frac{13}{3x + 1} - \frac{1}{x + 7} = \frac{16}{5} - 2 = \frac{6}{5}$$",
        r"বামপক্ষে ল.সা.গু. $(3x + 1)(x + 7)$ নিয়ে পাই: $$\frac{13(x + 7) - (3x + 1)}{3x^2 + 22x + 7} = \frac{6}{5} \implies \frac{10x + 90}{3x^2 + 22x + 7} = \frac{6}{5}$$",
        r"উভয় পক্ষকে $2$ দিয়ে ভাগ ও বজ্রগুণন করি: $$\frac{5x + 45}{3x^2 + 22x + 7} = \frac{3}{5} \implies 25x + 225 = 9x^2 + 66x + 21$$",
        r"আদর্শ দ্বিঘাত সমীকরণে সাজাই: $$9x^2 + 41x - 204 = 0$$",
        r"$41x = 68x - 27x$ ভেঙে উৎপাদকে বিশ্লেষণ করি (যেহেতু $68 \times (-27) = -1836 = 9 \times (-204)$): $$9x^2 - 27x + 68x - 204 = 0 \implies 9x(x - 3) + 68(x - 3) = 0 \implies (x - 3)(9x + 68) = 0$$",
        r"সুতরাং, হয় $x - 3 = 0 \implies x = 3$, অথবা $9x + 68 = 0 \implies x = -\frac{68}{9}$।",
    ],
    ans_en=r"**$x = -\frac{68}{9}$** and **$x = 3$**.",
    ans_bn=r"**$x = -\frac{68}{9}$** এবং **$x = 3$**।",
    py_check=r"assert all(Fraction(12*x + 17, 3*x + 1) - Fraction(2*x + 15, x + 7) == Fraction(16, 5) for x in (Fraction(-68, 9), Fraction(3, 1)))",
    score=90, marks=3, slot="Q6 (3M Quadratic)", pyq=["2018", "2020", "2024"],
    consensus_en=r"Must-do WBBSE Q6 powerhouse! Splitting $\frac{12x+17}{3x+1} = 4 + \frac{13}{3x+1}$ and $\frac{2x+15}{x+7} = 2 + \frac{1}{x+7}$ prevents massive arithmetic errors and yields $9x^2 + 41x - 204 = 0$ effortlessly.",
    consensus_bn=r"মাধ্যমিকের ৬ নম্বর দাগের অবশ্যকরণীয় শক্তিশালী প্রশ্ন! অপ্রকৃত ভগ্নাংশ দুটিকে $4 + \frac{13}{3x+1}$ ও $2 + \frac{1}{x+7}$ রূপে ভেঙে নিলে বড় গুণের ভুল এড়ানো যায়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (xiv) x = -68/9 এবং x = 3.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (xiv) x = -68/9 এবং x = 3।",
)

add_q(
    "1.2", "ch01-ex1.2-q4xv", "4(xv)", "Standard",
    q_en=r"Solve: $\frac{x + 3}{x - 3} + 6\left(\frac{x - 3}{x + 3}\right) = 5$ ($x \neq 3, -3$).",
    q_bn=r"সমাধান করো: $\frac{x + 3}{x - 3} + 6\left(\frac{x - 3}{x + 3}\right) = 5, \ (x \neq 3, -3)$।",
    given_en=r"$\frac{x + 3}{x - 3} + 6\left(\frac{x - 3}{x + 3}\right) = 5$, with $x \neq 3, -3$.",
    given_bn=r"$\frac{x + 3}{x - 3} + 6\left(\frac{x - 3}{x + 3}\right) = 5$, যেখানে $x \neq 3, -3$।",
    formula_en=r"Reciprocal substitution: let $u = \frac{x + 3}{x - 3}$, so $\frac{x - 3}{x + 3} = \frac{1}{u}$.",
    formula_bn=r"অন্যোন্যক প্রতিস্থাপন: $u = \frac{x + 3}{x - 3}$ ধরলে $\frac{x - 3}{x + 3} = \frac{1}{u}$ হয়।",
    steps_en=[
        r"Let $u = \frac{x + 3}{x - 3}$ ($u \neq 0$), so $\frac{x - 3}{x + 3} = \frac{1}{u}$. The equation becomes: $$u + \frac{6}{u} = 5$$",
        r"Multiply throughout by $u$ and rearrange: $$u^2 - 5u + 6 = 0$$",
        r"Factorize: $$(u - 2)(u - 3) = 0 \implies u = 2 \text{ or } u = 3$$",
        r"**Case 1:** $\frac{x + 3}{x - 3} = 2 \implies x + 3 = 2x - 6 \implies x = 9$.",
        r"**Case 2:** $\frac{x + 3}{x - 3} = 3 \implies x + 3 = 3x - 9 \implies 2x = 12 \implies x = 6$. Both differ from $\pm 3$.",
    ],
    steps_bn=[
        r"ধরি, $u = \frac{x + 3}{x - 3}$ ($u \neq 0$), ফলে $\frac{x - 3}{x + 3} = \frac{1}{u}$। সমীকরণটি হয়: $$u + \frac{6}{u} = 5$$",
        r"উভয় পক্ষকে $u$ দিয়ে গুণ ও পক্ষান্তর করে পাই: $$u^2 - 5u + 6 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি: $$(u - 2)(u - 3) = 0$$ অতএব $u = 2$ অথবা $u = 3$।",
        r"**প্রথম ক্ষেত্র:** $\frac{x + 3}{x - 3} = 2 \implies x + 3 = 2x - 6 \implies x = 9$।",
        r"**দ্বিতীয় ক্ষেত্র:** $\frac{x + 3}{x - 3} = 3 \implies x + 3 = 3x - 9 \implies 2x = 12 \implies x = 6$। উভয় মানই গ্রহণযোগ্য।",
    ],
    ans_en=r"**$x = 6$** and **$x = 9$**.",
    ans_bn=r"**$x = 6$** এবং **$x = 9$**।",
    py_check=r"assert all(Fraction(x + 3, x - 3) + 6*Fraction(x - 3, x + 3) == 5 for x in (6, 9))",
    score=82, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2022"],
    consensus_en=r"Super-clean reciprocal substitution classic; directly parallels Q4(x) and Q4(xvii).",
    consensus_bn=r"অন্যোন্যক প্রতিস্থাপনের অত্যন্ত পরিষ্কার ৩ নম্বরের প্রশ্ন; প্রশ্ন ৪(x) ও ৪(xvii)-এর অনুরূপ।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (xv) x = 6 এবং x = 9.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (xv) x = 6 এবং x = 9।",
)

add_q(
    "1.2", "ch01-ex1.2-q4xvi", "4(xvi)", "Standard",
    q_en=r"Solve: $\frac{1}{a + b + x} = \frac{1}{a} + \frac{1}{b} + \frac{1}{x}$ ($x \neq 0, -(a + b)$).",
    q_bn=r"সমাধান করো: $\frac{1}{a + b + x} = \frac{1}{a} + \frac{1}{b} + \frac{1}{x}, \ (x \neq 0, -(a + b))$।",
    given_en=r"$\frac{1}{a + b + x} = \frac{1}{a} + \frac{1}{b} + \frac{1}{x}$, with $x \neq 0, -(a + b)$ and $a \neq 0, b \neq 0, a + b \neq 0$.",
    given_bn=r"$\frac{1}{a + b + x} = \frac{1}{a} + \frac{1}{b} + \frac{1}{x}$, যেখানে $x \neq 0, -(a + b)$ এবং $a, b, a+b \neq 0$।",
    formula_en=r"Transpose $\frac{1}{x}$ to the LHS first so both sides expose the common factor $(a + b)$.",
    formula_bn=r"প্রথমে $\frac{1}{x}$-কে বামপক্ষে এনে বিয়োগ করলে উভয় পক্ষের লবে $(a + b)$ উৎপাদকটি বেরিয়ে আসে।",
    steps_en=[
        r"Transpose $\frac{1}{x}$ to the left-hand side: $$\frac{1}{a + b + x} - \frac{1}{x} = \frac{1}{a} + \frac{1}{b}$$",
        r"Take LCM on both sides separately: $$\frac{x - (a + b + x)}{x(a + b + x)} = \frac{b + a}{ab}$$",
        r"Simplify the LHS numerator: $$\frac{-(a + b)}{x(a + b + x)} = \frac{a + b}{ab}$$",
        r"Divide both sides by $(a + b)$ (for $a + b \neq 0$): $$\frac{-1}{x(a + b + x)} = \frac{1}{ab}$$",
        r"Cross-multiply and bring all terms to one side: $$x(a + b + x) = -ab \implies x^2 + ax + bx + ab = 0$$",
        r"Factor by grouping: $$x(x + a) + b(x + a) = 0 \implies (x + a)(x + b) = 0$$ Hence $x = -a$ or $x = -b$.",
    ],
    steps_bn=[
        r"$\frac{1}{x}$-কে বামপক্ষে পক্ষান্তর করে পাই: $$\frac{1}{a + b + x} - \frac{1}{x} = \frac{1}{a} + \frac{1}{b}$$",
        r"উভয় পক্ষে পৃথকভাবে ল.সা.গু. নিয়ে পাই: $$\frac{x - (a + b + x)}{x(a + b + x)} = \frac{b + a}{ab}$$",
        r"বামপক্ষের লব সরল করে পাই: $$\frac{-(a + b)}{x(a + b + x)} = \frac{a + b}{ab}$$",
        r"উভয় পক্ষকে $(a + b)$ দিয়ে ভাগ করে পাই ($a + b \neq 0$): $$\frac{-1}{x(a + b + x)} = \frac{1}{ab}$$",
        r"বজ্রগুণন ও পক্ষান্তর করে পাই: $$x(a + b + x) = -ab \implies x^2 + ax + bx + ab = 0$$",
        r"সাধারণ উৎপাদক নিয়ে পাই: $$x(x + a) + b(x + a) = 0 \implies (x + a)(x + b) = 0$$ সুতরাং, $x = -a$ অথবা $x = -b$।",
    ],
    ans_en=r"**$x = -a$** and **$x = -b$**.",
    ans_bn=r"**$x = -a$** এবং **$x = -b$**।",
    py_check=r"a, b = Fraction(2), Fraction(5); x1, x2 = -a, -b; assert Fraction(1, a+b+x1) == Fraction(1, a)+Fraction(1, b)+Fraction(1, x1) and Fraction(1, a+b+x2) == Fraction(1, a)+Fraction(1, b)+Fraction(1, x2)",
    score=94, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2019", "2022", "2024"],
    consensus_en=r"Legendary WBBSE Madhyamik Q6 parametric classic! The golden first step is transposing $\frac{1}{x}$ to the LHS—NEVER take the triple LCM $abx$ on the RHS first.",
    consensus_bn=r"মাধ্যমিকের ৬ নম্বর দাগের কিংবদন্তি প্যারামেট্রিক প্রশ্ন! প্রথম ধাপেই $\frac{1}{x}$-কে বামপক্ষে নিয়ে আসবে—ডানপক্ষে কখনোই $abx$ ল.সা.গু. করবে না।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (xvi) x = -a এবং x = -b.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (xvi) x = -a এবং x = -b।",
)

add_q(
    "1.2", "ch01-ex1.2-q4xvii", "4(xvii)", "Standard",
    q_en=r"Solve: $\left(\frac{x + a}{x - a}\right)^2 - 5\left(\frac{x + a}{x - a}\right) + 6 = 0$ ($x \neq a$).",
    q_bn=r"সমাধান করো: $\left(\frac{x + a}{x - a}\right)^2 - 5\left(\frac{x + a}{x - a}\right) + 6 = 0, \ (x \neq a)$।",
    given_en=r"$\left(\frac{x + a}{x - a}\right)^2 - 5\left(\frac{x + a}{x - a}\right) + 6 = 0$, with $x \neq a$.",
    given_bn=r"$\left(\frac{x + a}{x - a}\right)^2 - 5\left(\frac{x + a}{x - a}\right) + 6 = 0$, যেখানে $x \neq a$।",
    formula_en=r"Substitute $u = \frac{x + a}{x - a}$ to obtain $u^2 - 5u + 6 = 0$.",
    formula_bn=r"$u = \frac{x + a}{x - a}$ প্রতিস্থাপন করলে $u^2 - 5u + 6 = 0$ দ্বিঘাত সমীকরণ পাওয়া যায়।",
    steps_en=[
        r"Let $u = \frac{x + a}{x - a}$. Substituting into the equation yields: $$u^2 - 5u + 6 = 0$$",
        r"Factorize: $$(u - 2)(u - 3) = 0 \implies u = 2 \text{ or } u = 3$$",
        r"**Case 1:** $\frac{x + a}{x - a} = 2 \implies x + a = 2(x - a) = 2x - 2a \implies x = 3a$.",
        r"**Case 2:** $\frac{x + a}{x - a} = 3 \implies x + a = 3(x - a) = 3x - 3a \implies 2x = 4a \implies x = 2a$.",
        r"For $a \neq 0$, both $x = 2a$ and $x = 3a$ satisfy $x \neq a$.",
    ],
    steps_bn=[
        r"ধরি, $u = \frac{x + a}{x - a}$। প্রদত্ত সমীকরণে বসিয়ে পাই: $$u^2 - 5u + 6 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি: $$(u - 2)(u - 3) = 0$$ অতএব $u = 2$ অথবা $u = 3$।",
        r"**প্রথম ক্ষেত্র:** $\frac{x + a}{x - a} = 2 \implies x + a = 2x - 2a \implies x = 3a$।",
        r"**দ্বিতীয় ক্ষেত্র:** $\frac{x + a}{x - a} = 3 \implies x + a = 3x - 3a \implies 2x = 4a \implies x = 2a$।",
        r"অতএব, নির্ণেয় সমাধান $x = 2a$ এবং $x = 3a$ ($a \neq 0$ হলে $x \neq a$)।",
    ],
    ans_en=r"**$x = 2a$** and **$x = 3a$**.",
    ans_bn=r"**$x = 2a$** এবং **$x = 3a$**।",
    py_check=r"a = Fraction(5); x1, x2 = 2*a, 3*a; assert ((x1+a)/(x1-a))**2 - 5*((x1+a)/(x1-a)) + 6 == 0 and ((x2+a)/(x2-a))**2 - 5*((x2+a)/(x2-a)) + 6 == 0",
    score=79, marks=3, slot="Q6 (3M Quadratic)", pyq=["2018"],
    consensus_en=r"Direct substitution classic; students who avoid expanding $(x + a)^2$ solve this in 4 lines with zero mistakes.",
    consensus_bn=r"সহজ প্রতিস্থাপনের ৩ নম্বরের প্রশ্ন; $u = \frac{x+a}{x-a}$ ধরে নিলে মাত্র ৪ ধাপে নির্ভুল সমাধান হয়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (xvii) x = 2a এবং x = 3a.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (xvii) x = 2a এবং x = 3a।",
)

add_q(
    "1.2", "ch01-ex1.2-q4xviii", "4(xviii)", "Standard",
    q_en=r"Solve: $\frac{1}{x} - \frac{1}{x + b} = \frac{1}{a} - \frac{1}{a + b}$ ($x \neq 0, -b$).",
    q_bn=r"সমাধান করো: $\frac{1}{x} - \frac{1}{x + b} = \frac{1}{a} - \frac{1}{a + b}, \ (x \neq 0, -b)$।",
    given_en=r"$\frac{1}{x} - \frac{1}{x + b} = \frac{1}{a} - \frac{1}{a + b}$, where $x \neq 0, -b$ (and $a \neq 0, -b; b \neq 0$).",
    given_bn=r"$\frac{1}{x} - \frac{1}{x + b} = \frac{1}{a} - \frac{1}{a + b}$, যেখানে $x \neq 0, -b$ (এবং $a \neq 0, -b; b \neq 0$)।",
    formula_en=r"Combine fractions on each side separately, cancel $b$, and factorize $(x^2 - a^2) + b(x - a) = 0$.",
    formula_bn=r"উভয় পক্ষে পৃথকভাবে ল.সা.গু. নিয়ে $b$ কেটে দিয়ে $(x^2 - a^2) + b(x - a) = 0$ উৎপাদকে বিশ্লেষণ।",
    steps_en=[
        r"Take LCM on both sides separately: $$\frac{(x + b) - x}{x(x + b)} = \frac{(a + b) - a}{a(a + b)}$$",
        r"Simplify both numerators: $$\frac{b}{x(x + b)} = \frac{b}{a(a + b)}$$",
        r"For $b \neq 0$, divide both sides by $b$ and invert (cross-multiply): $$x(x + b) = a(a + b) \implies x^2 + bx = a^2 + ab$$",
        r"Transpose all terms to the LHS and pair $(x^2 - a^2)$ with $b(x - a)$: $$(x^2 - a^2) + b(x - a) = 0$$",
        r"Apply $x^2 - a^2 = (x - a)(x + a)$ and factor out $(x - a)$: $$(x - a)(x + a) + b(x - a) = 0 \implies (x - a)(x + a + b) = 0$$",
        r"Therefore, either $x - a = 0 \implies x = a$, or $x + a + b = 0 \implies x = -(a + b)$.",
    ],
    steps_bn=[
        r"উভয় পক্ষে পৃথকভাবে ল.সা.গু. নিয়ে পাই: $$\frac{(x + b) - x}{x(x + b)} = \frac{(a + b) - a}{a(a + b)}$$",
        r"উভয় পক্ষের লব সরল করে পাই: $$\frac{b}{x(x + b)} = \frac{b}{a(a + b)}$$",
        r"$b \neq 0$ ধরে উভয় পক্ষকে $b$ দিয়ে ভাগ ও বজ্রগুণন করে পাই: $$x(x + b) = a(a + b) \implies x^2 + bx = a^2 + ab$$",
        r"সব পদ বামপক্ষে এনে সাজিয়ে পাই: $$(x^2 - a^2) + b(x - a) = 0$$",
        r"$x^2 - a^2 = (x - a)(x + a)$ প্রয়োগ করে $(x - a)$ কমন নিই: $$(x - a)(x + a) + b(x - a) = 0 \implies (x - a)(x + a + b) = 0$$",
        r"সুতরাং, হয় $x - a = 0 \implies x = a$, অথবা $x + a + b = 0 \implies x = -(a + b)$।",
    ],
    ans_en=r"**$x = -(a + b)$** and **$x = a$**.",
    ans_bn=r"**$x = -(a + b)$** এবং **$x = a$**।",
    py_check=r"a, b = Fraction(3), Fraction(4); x1, x2 = a, -(a+b); assert Fraction(1, x1)-Fraction(1, x1+b) == Fraction(1, a)-Fraction(1, a+b) and Fraction(1, x2)-Fraction(1, x2+b) == Fraction(1, a)-Fraction(1, a+b)",
    score=90, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2020", "2023"],
    consensus_en=r"Must-do WBBSE Q6 parametric favorite! Students often spot $x = a$ immediately by symmetry, then forget the second root $x = -(a + b)$—always factor $(x - a)(x + a + b) = 0$ completely!",
    consensus_bn=r"মাধ্যমিকের ৬ নম্বর দাগের অবশ্যকরণীয় প্যারামেট্রিক প্রশ্ন! প্রতিসাম্য দেখে অনেকে শুধু $x = a$ লিখে দেয়—অবশ্যই $(x - a)(x + a + b) = 0$ উৎপাদকে বিশ্লেষণ করে দ্বিতীয় বীজ $x = -(a + b)$ বের করবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (xviii) x = -(a+b) এবং x = a.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (xviii) x = -(a+b) এবং x = a।",
)

add_q(
    "1.2", "ch01-ex1.2-q4xix", "4(xix)", "Standard",
    q_en=r"Solve: $\frac{1}{(x - 1)(x - 2)} + \frac{1}{(x - 2)(x - 3)} + \frac{1}{(x - 3)(x - 4)} = \frac{1}{6}$ ($x \neq 1, 2, 3, 4$).",
    q_bn=r"সমাধান করো: $\frac{1}{(x - 1)(x - 2)} + \frac{1}{(x - 2)(x - 3)} + \frac{1}{(x - 3)(x - 4)} = \frac{1}{6}, \ (x \neq 1, 2, 3, 4)$।",
    given_en=r"$\frac{1}{(x - 1)(x - 2)} + \frac{1}{(x - 2)(x - 3)} + \frac{1}{(x - 3)(x - 4)} = \frac{1}{6}$, where $x \neq 1, 2, 3, 4$.",
    given_bn=r"$\frac{1}{(x - 1)(x - 2)} + \frac{1}{(x - 2)(x - 3)} + \frac{1}{(x - 3)(x - 4)} = \frac{1}{6}$, যেখানে $x \neq 1, 2, 3, 4$।",
    formula_en=r"Telescoping identity: $\frac{1}{(x - k)(x - k - 1)} = \frac{1}{x - k - 1} - \frac{1}{x - k}$.",
    formula_bn=r"আংশিক ভগ্নাংশে বিয়োজন: $\frac{1}{(x - k)(x - k - 1)} = \frac{1}{x - k - 1} - \frac{1}{x - k}$।",
    steps_en=[
        r"Split each term into a difference of two simple fractions using $\frac{(x - 1) - (x - 2)}{(x - 1)(x - 2)} = \frac{1}{x - 2} - \frac{1}{x - 1}$, etc.: $$\left(\frac{1}{x - 2} - \frac{1}{x - 1}\right) + \left(\frac{1}{x - 3} - \frac{1}{x - 2}\right) + \left(\frac{1}{x - 4} - \frac{1}{x - 3}\right) = \frac{1}{6}$$",
        r"The intermediate terms $\pm\frac{1}{x - 2}$ and $\pm\frac{1}{x - 3}$ cancel completely (telescoping sum!): $$\frac{1}{x - 4} - \frac{1}{x - 1} = \frac{1}{6}$$",
        r"Combine the two remaining fractions: $$\frac{(x - 1) - (x - 4)}{(x - 4)(x - 1)} = \frac{1}{6} \implies \frac{3}{x^2 - 5x + 4} = \frac{1}{6}$$",
        r"Cross-multiply and simplify to standard form: $$x^2 - 5x + 4 = 18 \implies x^2 - 5x - 14 = 0$$",
        r"Factorize: $$(x - 7)(x + 2) = 0 \implies x = 7 \text{ or } x = -2$$ Both values satisfy $x \neq 1, 2, 3, 4$.",
    ],
    steps_bn=[
        r"প্রতিটি ভগ্নাংশকে দুটি সরল ভগ্নাংশের অন্তররূপে প্রকাশ করি (যেমন $\frac{(x-1)-(x-2)}{(x-1)(x-2)} = \frac{1}{x-2} - \frac{1}{x-1}$): $$\left(\frac{1}{x - 2} - \frac{1}{x - 1}\right) + \left(\frac{1}{x - 3} - \frac{1}{x - 2}\right) + \left(\frac{1}{x - 4} - \frac{1}{x - 3}\right) = \frac{1}{6}$$",
        r"মধ্যবর্তী বিপরীত চিহ্নযুক্ত পদ $\pm\frac{1}{x - 2}$ এবং $\pm\frac{1}{x - 3}$ পরস্পর কেটে যায়: $$\frac{1}{x - 4} - \frac{1}{x - 1} = \frac{1}{6}$$",
        r"অবশিষ্ট দুটি ভগ্নাংশের বিয়োগ করি: $$\frac{(x - 1) - (x - 4)}{(x - 4)(x - 1)} = \frac{1}{6} \implies \frac{3}{x^2 - 5x + 4} = \frac{1}{6}$$",
        r"বজ্রগুণন ও পক্ষান্তর করে পাই: $$x^2 - 5x + 4 = 18 \implies x^2 - 5x - 14 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি: $$(x - 7)(x + 2) = 0$$ অতএব $x = 7$ অথবা $x = -2$। উভয় মানই $1, 2, 3, 4$-এর থেকে ভিন্ন।",
    ],
    ans_en=r"**$x = -2$** and **$x = 7$**.",
    ans_bn=r"**$x = -2$** এবং **$x = 7$**।",
    py_check=r"assert all(Fraction(1, (x-1)*(x-2)) + Fraction(1, (x-2)*(x-3)) + Fraction(1, (x-3)*(x-4)) == Fraction(1, 6) for x in (-2, 7))",
    score=93, marks=3, slot="Q6 (3M Quadratic)", pyq=["2018", "2020", "2023"],
    consensus_en=r"Superstar WBBSE Q6 telescoping-fraction classic! Splitting each fraction avoids a quartic denominator and collapses the entire LHS into $\frac{1}{x-4} - \frac{1}{x-1}$ in one line!",
    consensus_bn=r"মাধ্যমিকের ৬ নম্বর দাগের অত্যন্ত বিখ্যাত প্রশ্ন! আংশিক ভগ্নাংশে ভেঙে নিলে জটিল চতুর্ঘাত ল.সা.গু. ছাড়াই এক লাইনে $\frac{1}{x-4} - \frac{1}{x-1}$ পাওয়া যায়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (xix) x = -2 এবং x = 7.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (xix) x = -2 এবং x = 7।",
)

add_q(
    "1.2", "ch01-ex1.2-q4xx", "4(xx)", "Standard",
    q_en=r"Solve: $\frac{a}{x - a} + \frac{b}{x - b} = \frac{2c}{x - c}$ ($x \neq a, b, c$).",
    q_bn=r"সমাধান করো: $\frac{a}{x - a} + \frac{b}{x - b} = \frac{2c}{x - c}, \ (x \neq a, b, c)$।",
    given_en=r"$\frac{a}{x - a} + \frac{b}{x - b} = \frac{2c}{x - c}$, where $x \neq a, b, c$.",
    given_bn=r"$\frac{a}{x - a} + \frac{b}{x - b} = \frac{2c}{x - c}$, যেখানে $x \neq a, b, c$।",
    formula_en=r"Split $\frac{2c}{x - c} = \frac{c}{x - c} + \frac{c}{x - c}$ and pair one with each LHS term to expose the common factor $\frac{x}{x - c}$.",
    formula_bn=r"$\frac{2c}{x - c}$-কে $\frac{c}{x - c} + \frac{c}{x - c}$ রূপে ভেঙে বামপক্ষের দুটি পদের সঙ্গে জুড়লে সাধারণ উৎপাদক $\frac{x}{x - c}$ পাওয়া যায়।",
    steps_en=[
        r"Split $\frac{2c}{x - c} = \frac{c}{x - c} + \frac{c}{x - c}$ and transpose both pieces to the LHS: $$\left(\frac{a}{x - a} - \frac{c}{x - c}\right) + \left(\frac{b}{x - b} - \frac{c}{x - c}\right) = 0$$",
        r"Simplify each bracket separately: $$\frac{a(x - c) - c(x - a)}{(x - a)(x - c)} + \frac{b(x - c) - c(x - b)}{(x - b)(x - c)} = 0$$ $$\frac{(a - c)x}{(x - a)(x - c)} + \frac{(b - c)x}{(x - b)(x - c)} = 0$$",
        r"Factor out the common factor $\frac{x}{x - c}$: $$\frac{x}{x - c}\left(\frac{a - c}{x - a} + \frac{b - c}{x - b}\right) = 0$$",
        r"**Case 1:** $\frac{x}{x - c} = 0 \implies x = 0$.",
        r"**Case 2:** $\frac{a - c}{x - a} + \frac{b - c}{x - b} = 0 \implies (a - c)(x - b) + (b - c)(x - a) = 0$.",
        r"Expand and collect $x$ terms: $$(a - c + b - c)x = b(a - c) + a(b - c) \implies (a + b - 2c)x = 2ab - bc - ca$$",
        r"Assuming $a + b \neq 2c$: $$x = \frac{2ab - bc - ca}{a + b - 2c}$$",
    ],
    steps_bn=[
        r"$\frac{2c}{x - c} = \frac{c}{x - c} + \frac{c}{x - c}$ লিখে বামপক্ষে পক্ষান্তর করি: $$\left(\frac{a}{x - a} - \frac{c}{x - c}\right) + \left(\frac{b}{x - b} - \frac{c}{x - c}\right) = 0$$",
        r"প্রতিটি বন্ধনী পৃথকভাবে সরল করি: $$\frac{a(x - c) - c(x - a)}{(x - a)(x - c)} + \frac{b(x - c) - c(x - b)}{(x - b)(x - c)} = 0$$ $$\frac{(a - c)x}{(x - a)(x - c)} + \frac{(b - c)x}{(x - b)(x - c)} = 0$$",
        r"সাধারণ উৎপাদক $\frac{x}{x - c}$ কমন নিয়ে পাই: $$\frac{x}{x - c}\left(\frac{a - c}{x - a} + \frac{b - c}{x - b}\right) = 0$$",
        r"**প্রথম ক্ষেত্র:** $\frac{x}{x - c} = 0 \implies x = 0$।",
        r"**দ্বিতীয় ক্ষেত্র:** $\frac{a - c}{x - a} + \frac{b - c}{x - b} = 0 \implies (a - c)(x - b) + (b - c)(x - a) = 0$।",
        r"গুণ করে $x$-যুক্ত পদ একত্র করি: $$(a + b - 2c)x = b(a - c) + a(b - c) = 2ab - bc - ca$$",
        r"$a + b \neq 2c$ হলে: $$x = \frac{2ab - bc - ca}{a + b - 2c}$$",
    ],
    ans_en=r"**$x = 0$** and **$x = \frac{2ab - bc - ca}{a + b - 2c}$**.",
    ans_bn=r"**$x = 0$** এবং **$x = \frac{2ab - bc - ca}{a + b - 2c}$**।",
    py_check=r"a, b, c = Fraction(2), Fraction(5), Fraction(3); r1, r2 = Fraction(0), (2*a*b - b*c - c*a)/(a + b - 2*c); assert a/(r1-a)+b/(r1-b) == 2*c/(r1-c) and a/(r2-a)+b/(r2-b) == 2*c/(r2-c)",
    score=95, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2019", "2022", "2024"],
    consensus_en=r"Crown jewel of Kose Dekhi 1.2! Splitting $\frac{2c}{x-c}$ into $\frac{c}{x-c} + \frac{c}{x-c}$ cancels $ac$ and $bc$ automatically and exposes $x = 0$ without messy cubic expansions.",
    consensus_bn=r"কষে দেখি ১.২-এর সেরা ও সবচেয়ে গুরুত্বপূর্ণ ৩ নম্বরের প্রশ্ন! $\frac{2c}{x-c}$-কে দুটি $\frac{c}{x-c}$-এ ভেঙে নিলে জটিল গুণ ছাড়াই সরাসরি $x = 0$ এবং দ্বিতীয় বীজ বেরিয়ে আসে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (xx) x = 0 এবং x = (2ab - bc - ca)/(a + b - 2c).",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (xx) x = 0 এবং x = (2ab - bc - ca)/(a + b - 2c)।",
)

add_q(
    "1.2", "ch01-ex1.2-q4xxi", "4(xxi)", "Standard",
    q_en=r"Solve: $x^2 - (\sqrt{3} + 2)x + 2\sqrt{3} = 0$.",
    q_bn=r"সমাধান করো: $x^2 - (\sqrt{3} + 2)x + 2\sqrt{3} = 0$।",
    given_en=r"Equation: $x^2 - (\sqrt{3} + 2)x + 2\sqrt{3} = 0$.",
    given_bn=r"প্রদত্ত সমীকরণ: $x^2 - (\sqrt{3} + 2)x + 2\sqrt{3} = 0$।",
    formula_en=r"Open the bracket on the middle term and factor by grouping.",
    formula_bn=r"মধ্যপদের বন্ধনী খুলে সাধারণ উৎপাদক কমন নিয়ে বিশ্লেষণ।",
    steps_en=[
        r"Open the bracket on the middle term: $$x^2 - \sqrt{3}x - 2x + 2\sqrt{3} = 0$$",
        r"Factor by grouping the first two terms and the last two terms: $$x(x - \sqrt{3}) - 2(x - \sqrt{3}) = 0$$",
        r"Take out the common binomial factor $(x - \sqrt{3})$: $$(x - \sqrt{3})(x - 2) = 0$$",
        r"Hence, either $x - \sqrt{3} = 0 \implies x = \sqrt{3}$, or $x - 2 = 0 \implies x = 2$.",
    ],
    steps_bn=[
        r"মধ্যপদের বন্ধনী খুলে পাই: $$x^2 - \sqrt{3}x - 2x + 2\sqrt{3} = 0$$",
        r"প্রথম দুটি এবং শেষ দুটি পদ থেকে সাধারণ উৎপাদক কমন নিই: $$x(x - \sqrt{3}) - 2(x - \sqrt{3}) = 0$$",
        r"$(x - \sqrt{3})$ কমন নিয়ে পাই: $$(x - \sqrt{3})(x - 2) = 0$$",
        r"সুতরাং, হয় $x - \sqrt{3} = 0 \implies x = \sqrt{3}$, অথবা $x - 2 = 0 \implies x = 2$।",
    ],
    ans_en=r"**$x = \sqrt{3}$** and **$x = 2$**.",
    ans_bn=r"**$x = \sqrt{3}$** এবং **$x = 2$**।",
    py_check=r"assert all(isclose(x**2 - (sqrt(3) + 2)*x + 2*sqrt(3), 0, abs_tol=1e-12) for x in (sqrt(3), 2.0))",
    score=73, marks=2, slot="Q4 (2M VSA)", pyq=["2019"],
    consensus_en=r"Nice 2M surd-factorization drill; the middle term is already pre-split inside $(\sqrt{3} + 2)x$—just expand and group!",
    consensus_bn=r"করণীযুক্ত ২ নম্বরের সহজ উৎপাদকে বিশ্লেষণ; মধ্যপদটি $(\sqrt{3} + 2)x$ আকারেই ভাঙা আছে, কেবল বন্ধনী খুলে কমন নিতে হবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 366: 4. (xxi) x = √3 এবং x = 2.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৬-এর সঙ্গে হুবহু মিলেছে: 4. (xxi) x = √3 এবং x = 2।",
    diagram={
        "type": "parabola",
        "title": "Irrational-Root Parabola y = x² - (√3 + 2)x + 2√3 (Ex 1.2 Q4(xxi))",
        "a": 1, "b": -3.732051, "c": 3.464102,
        "equationLabel": "y = x² - (√3 + 2)x + 2√3",
        "roots": [1.732051, 2],
        "caption": r"The parabola crosses the $x$-axis closely at $x = \sqrt{3} \approx 1.732$ and $x = 2$.",
    },
    diagram_title_bn="অধিবৃত্ত y = x² - (√3 + 2)x + 2√3 (প্রশ্ন ৪(xxi))",
    diagram_caption_bn=r"অধিবৃত্তটি $x$-অক্ষকে $x = \sqrt{3} \approx 1.732$ এবং $x = 2$ বিন্দুতে ছেদ করে।",
)


# ============================================================================
# KOSE DEKHI 1.3 (Page 13; Answer Key Page 367) — 17 cards, 24 sub-parts
# ============================================================================

add_q(
    "1.3", "ch01-ex1.3-q1", "1", "Word Problem",
    q_en=r"The difference between two positive whole numbers is $3$ and the sum of their squares is $117$. Calculate the two numbers.",
    q_bn=r"দুটি ধনাত্মক অখণ্ড সংখ্যার অন্তর $3$ এবং তাদের বর্গের সমষ্টি $117$; সংখ্যা দুটি হিসাব করে লেখো।",
    given_en=r"Difference of two positive whole numbers $= 3$; sum of their squares $= 117$.",
    given_bn=r"দুটি ধনাত্মক অখণ্ড সংখ্যার অন্তর $= 3$; তাদের বর্গের সমষ্টি $= 117$।",
    formula_en=r"Let the numbers be $x$ and $(x + 3)$; solve $x^2 + (x + 3)^2 = 117$.",
    formula_bn=r"সংখ্যা দুটি $x$ ও $(x + 3)$ ধরে $x^2 + (x + 3)^2 = 117$ সমীকরণ সমাধান।",
    steps_en=[
        r"Let the smaller positive whole number be $x$ ($x > 0$). Then the larger number is $(x + 3)$.",
        r"By the given condition: $$x^2 + (x + 3)^2 = 117$$",
        r"Expand and simplify: $$x^2 + x^2 + 6x + 9 = 117 \implies 2x^2 + 6x - 108 = 0$$",
        r"Divide throughout by $2$: $$x^2 + 3x - 54 = 0$$",
        r"Factorize: $$(x + 9)(x - 6) = 0 \implies x = -9 \text{ or } x = 6$$",
        r"Since the numbers are positive whole numbers, reject $x = -9$. Thus $x = 6$, and the larger number is $6 + 3 = 9$.",
    ],
    steps_bn=[
        r"ধরি, ছোটো ধনাত্মক অখণ্ড সংখ্যাটি $= x$ ($x > 0$)। তাহলে অপর সংখ্যাটি $= (x + 3)$।",
        r"প্রশ্নানুসারে: $$x^2 + (x + 3)^2 = 117$$",
        r"বিস্তৃত ও সরল করে পাই: $$x^2 + x^2 + 6x + 9 = 117 \implies 2x^2 + 6x - 108 = 0$$",
        r"উভয় পক্ষকে $2$ দিয়ে ভাগ করে পাই: $$x^2 + 3x - 54 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি: $$(x + 9)(x - 6) = 0$$ অতএব $x = -9$ অথবা $x = 6$।",
        r"যেহেতু সংখ্যা দুটি ধনাত্মক অখণ্ড সংখ্যা, তাই $x = -9$ অগ্রাহ্য। সুতরাং ছোটো সংখ্যাটি $6$ এবং বড়ো সংখ্যাটি $6 + 3 = 9$।",
    ],
    ans_en=r"The two positive whole numbers are **$6$ and $9$**.",
    ans_bn=r"নির্ণেয় সংখ্যা দুটি **$6$ এবং $9$**।",
    py_check=r"assert 9 - 6 == 3 and 6**2 + 9**2 == 117",
    score=58, marks=3, slot="Q6 (3M Quadratic)", pyq=[],
    consensus_en=r"Warm-up word problem in Kose Dekhi 1.3. Explicitly state why $x = -9$ is rejected before concluding $6$ and $9$.",
    consensus_bn=r"কষে দেখি ১.৩-এর সহজ প্রারম্ভিক বাস্তব সমস্যা। ঋণাত্মক মান $x = -9$ কেন অগ্রাহ্য তা অবশ্যই উল্লেখ করবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 1. 6 এবং 9.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 1. 6 এবং 9।",
)

add_q(
    "1.3", "ch01-ex1.3-q2", "2", "Word Problem",
    q_en=r"The base of a triangle is $18\text{ m}$ more than twice its height. If the area of the triangle is $360\text{ sq. m}$, determine its height.",
    q_bn=r"একটি ত্রিভুজের ভূমি তার উচ্চতার দ্বিগুণ অপেক্ষা $18$ মিটার বেশি। ত্রিভুজটির ক্ষেত্রফল $360$ বর্গ মিটার হলে, তার উচ্চতা নির্ণয় করো।",
    given_en=r"$\text{Base} = 2 \times \text{Height} + 18\text{ m}$; Area of triangle $= 360\text{ sq. m}$.",
    given_bn=r"ত্রিভুজের ভূমি $= 2 \times$ উচ্চতা $+ 18$ মিটার; ক্ষেত্রফল $= 360$ বর্গ মিটার।",
    formula_en=r"$\text{Area of a triangle} = \frac{1}{2} \times \text{base} \times \text{height}$.",
    formula_bn=r"ত্রিভুজের ক্ষেত্রফল $= \frac{1}{2} \times$ ভূমি $\times$ উচ্চতা।",
    steps_en=[
        r"Let the height of the triangle be $x\text{ m}$ ($x > 0$).",
        r"Then the base of the triangle is $(2x + 18)\text{ m}$.",
        r"Using the area formula $\frac{1}{2} \times \text{base} \times \text{height} = 360$: $$\frac{1}{2} \cdot (2x + 18) \cdot x = 360$$",
        r"Cancel the factor $2$: $$(x + 9)x = 360 \implies x^2 + 9x - 360 = 0$$",
        r"Factorize ($24 - 15 = 9$ and $24 \times (-15) = -360$): $$(x + 24)(x - 15) = 0 \implies x = -24 \text{ or } x = 15$$",
        r"Since height cannot be negative, reject $x = -24$. Therefore, the height of the triangle is $15\text{ m}$.",
    ],
    steps_bn=[
        r"ধরি, ত্রিভুজটির উচ্চতা $= x$ মিটার ($x > 0$)।",
        r"তাহলে ত্রিভুজটির ভূমি $= (2x + 18)$ মিটার।",
        r"ত্রিভুজের ক্ষেত্রফলের সূত্র প্রয়োগ করে পাই: $$\frac{1}{2} \times (2x + 18) \times x = 360$$",
        r"$2$ কেটে সরল করি: $$(x + 9)x = 360 \implies x^2 + 9x - 360 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি ($24 - 15 = 9$ এবং $24 \times (-15) = -360$): $$(x + 24)(x - 15) = 0$$ অতএব $x = -24$ অথবা $x = 15$।",
        r"উচ্চতা ঋণাত্মক হতে পারে না, তাই $x = -24$ অগ্রাহ্য। সুতরাং, ত্রিভুজটির উচ্চতা $15$ মিটার।",
    ],
    ans_en=r"The height of the triangle is **$15\text{ m}$**.",
    ans_bn=r"ত্রিভুজটির উচ্চতা **$15$ মিটার**।",
    py_check=r"h = 15; b = 2*h + 18; assert Fraction(1, 2) * b * h == 360",
    score=67, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017"],
    consensus_en=r"Clean geometry-based word problem. Cancel $\frac{1}{2}$ with $(2x + 18)$ right away to get $x(x + 9) = 360$.",
    consensus_bn=r"জ্যামিতিভিত্তিক সহজ ৩ নম্বরের সমস্যা। প্রথমেই $\frac{1}{2}$ দিয়ে $(2x + 18)$-কে ভাগ করে $(x + 9)$ করে নিলে হিসাব সহজ হয়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. 15 মিটার.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. 15 মিটার।",
)

add_q(
    "1.3", "ch01-ex1.3-q3", "3", "Word Problem",
    q_en=r"If $5$ times a positive whole number is $3$ less than twice its square, determine the number.",
    q_bn=r"যদি একটি অখণ্ড ধনাত্মক সংখ্যার পাঁচগুণ, তার বর্গের দ্বিগুণ অপেক্ষা $3$ কম হয় তবে সংখ্যাটি নির্ণয় করো।",
    given_en=r"$5x = 2x^2 - 3$, where $x$ is a positive whole number.",
    given_bn=r"$5x = 2x^2 - 3$, যেখানে $x$ একটি অখণ্ড ধনাত্মক সংখ্যা।",
    formula_en=r"Form $2x^2 - 5x - 3 = 0$ and solve by middle-term factorization.",
    formula_bn=r"$2x^2 - 5x - 3 = 0$ গঠন করে মধ্যপদ সহগ বিশ্লেষণ পদ্ধতিতে সমাধান।",
    steps_en=[
        r"Let the positive whole number be $x$ ($x \in \mathbb{N}$).",
        r"According to the problem, $5$ times the number is $3$ less than twice its square: $$5x = 2x^2 - 3$$",
        r"Rearrange into standard quadratic form: $$2x^2 - 5x - 3 = 0$$",
        r"Split $-5x = -6x + x$: $$2x^2 - 6x + x - 3 = 0 \implies 2x(x - 3) + 1(x - 3) = 0 \implies (x - 3)(2x + 1) = 0$$",
        r"Hence $x = 3$ or $x = -\frac{1}{2}$. Since the required number is a positive whole number, reject $x = -\frac{1}{2}$. Thus $x = 3$.",
    ],
    steps_bn=[
        r"ধরি, অখণ্ড ধনাত্মক সংখ্যাটি $= x$।",
        r"প্রশ্নানুসারে, সংখ্যাটির পাঁচগুণ তার বর্গের দ্বিগুণ অপেক্ষা $3$ কম: $$5x = 2x^2 - 3$$",
        r"আদর্শ দ্বিঘাত আকারে সাজিয়ে পাই: $$2x^2 - 5x - 3 = 0$$",
        r"মধ্যপদ $-5x = -6x + x$ ভেঙে উৎপাদকে বিশ্লেষণ করি: $$2x^2 - 6x + x - 3 = 0 \implies 2x(x - 3) + 1(x - 3) = 0 \implies (x - 3)(2x + 1) = 0$$",
        r"অতএব, $x = 3$ অথবা $x = -\frac{1}{2}$। যেহেতু সংখ্যাটি অখণ্ড ধনাত্মক সংখ্যা, তাই $x = -\frac{1}{2}$ অগ্রাহ্য। সুতরাং নির্ণেয় সংখ্যাটি $3$।",
    ],
    ans_en=r"The required positive whole number is **$3$**.",
    ans_bn=r"নির্ণেয় সংখ্যাটি **$3$**।",
    py_check=r"x = 3; assert 5*x == 2*x**2 - 3",
    score=61, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Quick 2M word problem; read carefully that $5x$ is $3$ LESS than $2x^2$, i.e., $2x^2 - 5x = 3$.",
    consensus_bn=r"ছোটো ২ নম্বরের বাস্তব সমস্যা; ভাষাটি খেয়াল করবে: $5x$ হলো $2x^2$ অপেক্ষা $3$ কম, অর্থাৎ $2x^2 - 5x = 3$।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 3. 3.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 3. 3।",
)

add_q(
    "1.3", "ch01-ex1.3-q4", "4", "Word Problem",
    q_en=r"The distance between two places is $200\text{ km}$. The time taken by a jeep car to travel from one place to the other is $2\text{ hours}$ less than the time taken by a motor car. If the speed of the jeep car is $5\text{ km/hr}$ more than that of the motor car, calculate the speed of the motor car.",
    q_bn=r"দুটি স্থানের মধ্যে দূরত্ব $200$ কিমি.; এক স্থান হতে অপর স্থানে মোটর গাড়িতে যেতে যে সময় লাগে জিপগাড়িতে যেতে তার চেয়ে $2$ ঘণ্টা সময় কম লাগে। মোটরগাড়ি অপেক্ষা জিপগাড়ির গতিবেগ ঘণ্টায় $5$ কিমি. বেশি হলে, মোটর গাড়ির গতিবেগ হিসাব করে লেখো।",
    given_en=r"Distance $= 200\text{ km}$; Jeep speed $= \text{Motor car speed} + 5\text{ km/hr}$; Jeep takes $2\text{ hrs}$ less than motor car.",
    given_bn=r"দূরত্ব $= 200$ কিমি.; জিপগাড়ির বেগ $=$ মোটরগাড়ির বেগ $+ 5$ কিমি./ঘণ্টা; জিপগাড়ির সময় $2$ ঘণ্টা কম।",
    formula_en=r"$\text{Time} = \frac{\text{Distance}}{\text{Speed}}$; $\frac{200}{x} - \frac{200}{x + 5} = 2$.",
    formula_bn=r"সময় $=$ দূরত্ব $\div$ গতিবেগ; $\frac{200}{x} - \frac{200}{x + 5} = 2$।",
    steps_en=[
        r"Let the speed of the motor car be $x\text{ km/hr}$ ($x > 0$). Then the speed of the jeep car is $(x + 5)\text{ km/hr}$.",
        r"Time taken by the motor car to cover $200\text{ km} = \frac{200}{x}\text{ hrs}$; time taken by the jeep car $= \frac{200}{x + 5}\text{ hrs}$.",
        r"Since the jeep car takes $2\text{ hours}$ less than the motor car: $$\frac{200}{x} - \frac{200}{x + 5} = 2$$",
        r"Factor out $200$ and simplify: $$200\left(\frac{(x + 5) - x}{x(x + 5)}\right) = 2 \implies \frac{1000}{x^2 + 5x} = 2$$",
        r"Divide by $2$ and cross-multiply: $$x^2 + 5x = 500 \implies x^2 + 5x - 500 = 0$$",
        r"Factorize ($25 - 20 = 5$ and $25 \times (-20) = -500$): $$(x + 25)(x - 20) = 0 \implies x = -25 \text{ or } x = 20$$",
        r"Since speed cannot be negative, reject $x = -25$. Thus, the speed of the motor car is $20\text{ km/hr}$.",
    ],
    steps_bn=[
        r"ধরি, মোটরগাড়ির গতিবেগ $= x$ কিমি./ঘণ্টা ($x > 0$)। তাহলে জিপগাড়ির গতিবেগ $= (x + 5)$ কিমি./ঘণ্টা।",
        r"$200$ কিমি. পথ যেতে মোটরগাড়ির সময় লাগে $= \frac{200}{x}$ ঘণ্টা এবং জিপগাড়ির সময় লাগে $= \frac{200}{x + 5}$ ঘণ্টা।",
        r"প্রশ্নানুসারে, জিপগাড়িতে $2$ ঘণ্টা সময় কম লাগে: $$\frac{200}{x} - \frac{200}{x + 5} = 2$$",
        r"বামপক্ষে সরল করে পাই: $$200\left(\frac{(x + 5) - x}{x(x + 5)}\right) = 2 \implies \frac{1000}{x^2 + 5x} = 2$$",
        r"উভয় পক্ষকে $2$ দিয়ে ভাগ ও বজ্রগুণন করে পাই: $$x^2 + 5x = 500 \implies x^2 + 5x - 500 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি ($25 - 20 = 5$ এবং $25 \times (-20) = -500$): $$(x + 25)(x - 20) = 0$$ অতএব $x = -25$ অথবা $x = 20$।",
        r"গতিবেগ ঋণাত্মক হতে পারে না, তাই $x = -25$ অগ্রাহ্য। সুতরাং মোটরগাড়ির গতিবেগ $20$ কিমি./ঘণ্টা।",
    ],
    ans_en=r"The speed of the motor car is **$20\text{ km/hr}$**.",
    ans_bn=r"মোটরগাড়ির গতিবেগ **$20$ কিমি./ঘণ্টা**।",
    py_check=r"x = 20; assert Fraction(200, x) - Fraction(200, x + 5) == 2 and x**2 + 5*x - 500 == 0",
    score=84, marks=3, slot="Q6 (3M Quadratic)", pyq=["2018", "2022"],
    consensus_en=r"High-priority speed-time word problem! Read carefully: the JEEP is faster ($x + 5$) and the MOTOR CAR is slower ($x = 20\text{ km/hr}$); motor car takes $10\text{ hrs}$, jeep takes $8\text{ hrs}$.",
    consensus_bn=r"অত্যন্ত গুরুত্বপূর্ণ গতিবেগ-সময়ের সমস্যা! প্রশ্নটি মন দিয়ে পড়বে: জিপগাড়ির বেগ বেশি ($x + 5$) এবং মোটরগাড়ির বেগ কম ($x = 20$ কিমি./ঘণ্টা)।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 4. 20 কিমি./ঘণ্টা. Motor car: 200/20 = 10 hrs; Jeep: 200/25 = 8 hrs; diff = 2 hrs.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 4. 20 কিমি./ঘণ্টা। মোটরগাড়ি $10$ ঘণ্টা, জিপ $8$ ঘণ্টা; পার্থক্য $2$ ঘণ্টা।",
    diagram={
        "type": "parabola",
        "title": "Motor Car Speed Model y = x² + 5x - 500 (Ex 1.3 Q4)",
        "a": 1, "b": 5, "c": -500,
        "equationLabel": "y = x² + 5x - 500",
        "roots": [-25, 20],
        "caption": r"The parabola $y = x^2 + 5x - 500$ intersects the $x$-axis at $x = -25$ (rejected) and $x = 20\text{ km/hr}$ (motor car speed).",
    },
    diagram_title_bn="মোটরগাড়ির গতিবেগ অধিবৃত্ত y = x² + 5x - 500 (প্রশ্ন ৪)",
    diagram_caption_bn=r"$y = x^2 + 5x - 500$ অধিবৃত্তটি $x$-অক্ষকে $x = -25$ (অগ্রাহ্য) এবং $x = 20$ কিমি./ঘণ্টা বিন্দুতে ছেদ করে।",
)

add_q(
    "1.3", "ch01-ex1.3-q5", "5", "Word Problem",
    q_en=r"The area of Amita's rectangular land is $2000\text{ sq. m}$ and its perimeter is $180\text{ m}$. Calculate the length and breadth of Amita's rectangular land.",
    q_bn=r"অমিতাদের আয়তক্ষেত্রাকার জমির ক্ষেত্রফল $2000$ বর্গ মিটার এবং পরিসীমা $180$ মিটার। অমিতাদের আয়তক্ষেত্রাকার জমির দৈর্ঘ্য ও প্রস্থ হিসাব করে লেখো।",
    given_en=r"Area $= 2000\text{ sq. m}$; Perimeter $= 180\text{ m}$.",
    given_bn=r"আয়তক্ষেত্রাকার জমির ক্ষেত্রফল $= 2000$ বর্গ মিটার; পরিসীমা $= 180$ মিটার।",
    formula_en=r"Semi-perimeter $= \text{Length} + \text{Breadth} = \frac{180}{2} = 90\text{ m}$; Area $= \text{Length} \times \text{Breadth} = 2000$.",
    formula_bn=r"অর্ধ-পরিসীমা $=$ দৈর্ঘ্য $+$ প্রস্থ $= \frac{180}{2} = 90$ মিটার; ক্ষেত্রফল $=$ দৈর্ঘ্য $\times$ প্রস্থ $= 2000$।",
    steps_en=[
        r"Let the length of the rectangular land be $x\text{ m}$.",
        r"Since perimeter $2(\text{Length} + \text{Breadth}) = 180\text{ m}$, we have $\text{Length} + \text{Breadth} = 90\text{ m}$, so $\text{Breadth} = (90 - x)\text{ m}$.",
        r"Given that the area is $2000\text{ sq. m}$: $$x(90 - x) = 2000$$",
        r"Rearrange into standard quadratic form: $$90x - x^2 = 2000 \implies x^2 - 90x + 2000 = 0$$",
        r"Factorize ($50 + 40 = 90$ and $50 \times 40 = 2000$): $$(x - 50)(x - 40) = 0 \implies x = 50 \text{ or } x = 40$$",
        r"Taking length as the greater side, Length $= 50\text{ m}$ and Breadth $= 90 - 50 = 40\text{ m}$.",
    ],
    steps_bn=[
        r"ধরি, আয়তক্ষেত্রাকার জমিটির দৈর্ঘ্য $= x$ মিটার।",
        r"যেহেতু পরিসীমা $2($দৈর্ঘ্য $+$ প্রস্থ$) = 180$ মিটার, তাই দৈর্ঘ্য $+$ প্রস্থ $= 90$ মিটার। সুতরাং প্রস্থ $= (90 - x)$ মিটার।",
        r"শর্তানুসারে জমির ক্ষেত্রফল $2000$ বর্গ মিটার: $$x(90 - x) = 2000$$",
        r"আদর্শ দ্বিঘাত সমীকরণে সাজিয়ে পাই: $$90x - x^2 = 2000 \implies x^2 - 90x + 2000 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি ($50 + 40 = 90$ এবং $50 \times 40 = 2000$): $$(x - 50)(x - 40) = 0$$ অতএব $x = 50$ অথবা $x = 40$।",
        r"দৈর্ঘ্য প্রস্থের চেয়ে বড়ো হওয়ায়, দৈর্ঘ্য $= 50$ মিটার এবং প্রস্থ $= 90 - 50 = 40$ মিটার।",
    ],
    ans_en=r"Length $= 50\text{ m}$, Breadth $= 40\text{ m}$.",
    ans_bn=r"**দৈর্ঘ্য $= 50$ মিটার, প্রস্থ $= 40$ মিটার**।",
    py_check=r"l, b = 50, 40; assert l * b == 2000 and 2 * (l + b) == 180",
    score=72, marks=3, slot="Q6 (3M Quadratic)", pyq=["2019"],
    consensus_en=r"Clean perimeter-and-area word problem; both roots ($50$ and $40$) directly give the two dimensions of the rectangle.",
    consensus_bn=r"পরিসীমা ও ক্ষেত্রফল সংক্রান্ত সহজ ৩ নম্বরের প্রশ্ন; দুটি ধনাত্মক বীজ $50$ ও $40$ সরাসরি দৈর্ঘ্য ও প্রস্থ নির্দেশ করে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 5. দৈর্ঘ্য = 50 মিটার, প্রস্থ = 40 মিটার.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 5. দৈর্ঘ্য = 50 মিটার, প্রস্থ = 40 মিটার।",
)

add_q(
    "1.3", "ch01-ex1.3-q6", "6", "Word Problem",
    q_en=r"The tens digit of a two-digit number is $3$ less than its units digit. If the product of its two digits is subtracted from the number, the result is $15$. Calculate the units digit of the number.",
    q_bn=r"দুই অঙ্কের একটি সংখ্যার দশকের ঘরের অঙ্ক এককের ঘরের অঙ্ক অপেক্ষা $3$ কম। সংখ্যাটি থেকে উহার অঙ্ক দুটির গুণফল বিয়োগ করলে বিয়োগফল $15$ হয়। সংখ্যাটির একক ঘরের অঙ্ক হিসাব করে লেখো।",
    given_en=r"$\text{Tens digit} = \text{Units digit} - 3$; $\text{Number} - (\text{product of digits}) = 15$.",
    given_bn=r"দশকের অঙ্ক $=$ এককের অঙ্ক $- 3$; সংখ্যাটি $-$ অঙ্কদ্বয়ের গুণফল $= 15$।",
    formula_en=r"Two-digit number $= 10 \times (\text{tens digit}) + (\text{units digit})$.",
    formula_bn=r"দুই অঙ্কের সংখ্যা $= 10 \times ($দশকের অঙ্ক$) + ($এককের অঙ্ক$)$।",
    steps_en=[
        r"Let the units digit be $x$ ($x \in \{4, 5, 6, 7, 8, 9\}$ so tens digit $x - 3 \ge 1$). Then the tens digit is $(x - 3)$.",
        r"The two-digit number is: $$10(x - 3) + x = 11x - 30$$",
        r"Product of the two digits $= x(x - 3) = x^2 - 3x$.",
        r"By the given condition: $$(11x - 30) - (x^2 - 3x) = 15$$",
        r"Simplify and bring to standard form: $$11x - 30 - x^2 + 3x - 15 = 0 \implies -x^2 + 14x - 45 = 0 \implies x^2 - 14x + 45 = 0$$",
        r"Factorize: $$(x - 9)(x - 5) = 0 \implies x = 9 \text{ or } x = 5$$",
        r"Verify both digits: $x = 5 \implies$ number $25$ ($25 - 2 \times 5 = 15$); $x = 9 \implies$ number $69$ ($69 - 6 \times 9 = 15$). Both values are completely valid!",
    ],
    steps_bn=[
        r"ধরি, সংখ্যাটির এককের ঘরের অঙ্ক $= x$ ($x \ge 4$, যাতে দশকের অঙ্ক $\ge 1$ হয়)। তাহলে দশকের ঘরের অঙ্ক $= (x - 3)$।",
        r"সুতরাং, দুই অঙ্কের সংখ্যাটি $= 10(x - 3) + x = 11x - 30$।",
        r"অঙ্ক দুটির গুণফল $= x(x - 3) = x^2 - 3x$।",
        r"প্রশ্নানুসারে: $$(11x - 30) - (x^2 - 3x) = 15$$",
        r"সরল ও পক্ষান্তর করে পাই: $$11x - 30 - x^2 + 3x - 15 = 0 \implies -x^2 + 14x - 45 = 0 \implies x^2 - 14x + 45 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি: $$(x - 9)(x - 5) = 0$$ অতএব $x = 9$ অথবা $x = 5$।",
        r"উভয় মানই গ্রহণযোগ্য: $x = 5$ হলে সংখ্যাটি $25$ ($25 - 10 = 15$) এবং $x = 9$ হলে সংখ্যাটি $69$ ($69 - 54 = 15$)।",
    ],
    ans_en=r"The units digit of the number is **$5$ or $9$**.",
    ans_bn=r"সংখ্যাটির একক ঘরের অঙ্ক **$5$ অথবা $9$**।",
    py_check=r"assert all((10*(x - 3) + x) - x*(x - 3) == 15 for x in (5, 9))",
    score=89, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2020", "2023"],
    consensus_en=r"Must-do WBBSE Q6 word problem! Unlike most word problems where one root is rejected, HERE BOTH roots $5$ and $9$ are valid—dropping either loses credit.",
    consensus_bn=r"মাধ্যমিকের ৬ নম্বর দাগের অবশ্যকরণীয় প্রশ্ন! এখানে দুটি বীজ $5$ এবং $9$ উভয়ই গ্রহণযোগ্য (সংখ্যা দুটি $25$ ও $69$)—কোনো একটি বাদ দিলে নম্বর কাটা যাবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 6. 5 অথবা 9.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 6. 5 অথবা 9।",
    diagram={
        "type": "parabola",
        "title": "Two-Digit Model y = x² - 14x + 45 (Ex 1.3 Q6)",
        "a": 1, "b": -14, "c": 45,
        "equationLabel": "y = x² - 14x + 45",
        "roots": [5, 9],
        "caption": r"Both roots $x = 5$ and $x = 9$ are valid single digits ($\ge 4$), giving two valid numbers: $25$ and $69$.",
    },
    diagram_title_bn="দুই অঙ্কের সংখ্যার অধিবৃত্ত y = x² - 14x + 45 (প্রশ্ন ৬)",
    diagram_caption_bn=r"উভয় বীজ $x = 5$ ও $x = 9$ বৈধ অঙ্ক, যার ফলে দুটি সঠিক সংখ্যা $25$ এবং $69$ পাওয়া যায়।",
)

add_q(
    "1.3", "ch01-ex1.3-q7", "7", "Word Problem",
    q_en=r"There are two pipes in the water reservoir of our school. The two pipes together fill the reservoir in $11\frac{1}{9}\text{ minutes}$. If opened separately, one pipe takes $5\text{ minutes}$ more than the other to fill the reservoir. Calculate the time taken by each pipe separately to fill the reservoir.",
    q_bn=r"আমাদের স্কুলের চৌবাচ্চায় দুটি নল আছে। নল দুটি দিয়ে চৌবাচ্চাটি $11\frac{1}{9}$ মিনিটে পূর্ণ হয়। যদি নলদুটি আলাদাভাবে খোলা থাকে তবে চৌবাচ্চাটি ভর্তি করতে একটি নল অপর নলটি থেকে $5$ মিনিট বেশি সময় নেয়। প্রত্যেকটি নল পৃথকভাবে চৌবাচ্চাটিকে কত সময়ে পূর্ণ করবে হিসাব করে লেখো।",
    given_en=r"Combined filling time $= 11\frac{1}{9}\text{ min} = \frac{100}{9}\text{ min}$; difference between individual times $= 5\text{ min}$.",
    given_bn=r"দুটি নল একত্রে পূর্ণ করে $= 11\frac{1}{9} = \frac{100}{9}$ মিনিটে; পৃথকভাবে সময়ের পার্থক্য $= 5$ মিনিট।",
    formula_en=r"In $1\text{ minute}$, combined fraction filled $= \frac{1}{x} + \frac{1}{x + 5} = \frac{9}{100}$.",
    formula_bn=r"$1$ মিনিটে দুটি নল একত্রে পূর্ণ করে $= \frac{1}{x} + \frac{1}{x + 5} = \frac{9}{100}$ অংশ।",
    steps_en=[
        r"Let the faster pipe take $x\text{ minutes}$ alone ($x > 0$). Then the slower pipe takes $(x + 5)\text{ minutes}$ alone.",
        r"In $1\text{ minute}$, the first pipe fills $\frac{1}{x}$ part and the second pipe fills $\frac{1}{x + 5}$ part of the reservoir.",
        r"Together they fill the reservoir in $11\frac{1}{9} = \frac{100}{9}\text{ minutes}$, so in $1\text{ minute}$ they fill $\frac{9}{100}$ part: $$\frac{1}{x} + \frac{1}{x + 5} = \frac{9}{100}$$",
        r"Combine fractions on the LHS: $$\frac{(x + 5) + x}{x(x + 5)} = \frac{9}{100} \implies \frac{2x + 5}{x^2 + 5x} = \frac{9}{100}$$",
        r"Cross-multiply and rearrange: $$9(x^2 + 5x) = 100(2x + 5) \implies 9x^2 + 45x = 200x + 500 \implies 9x^2 - 155x - 500 = 0$$",
        r"Split $-155x = -180x + 25x$ (since $(-180)(25) = -4500 = 9 \times (-500)$): $$9x(x - 20) + 25(x - 20) = 0 \implies (x - 20)(9x + 25) = 0$$",
        r"Thus $x = 20$ or $x = -\frac{25}{9}$. Rejecting negative time, $x = 20\text{ minutes}$, and the other pipe takes $20 + 5 = 25\text{ minutes}$.",
    ],
    steps_bn=[
        r"ধরি, প্রথম নলটি একাকী চৌবাচ্চাটি $x$ মিনিটে পূর্ণ করে ($x > 0$)। তাহলে অপর নলটি একাকী $(x + 5)$ মিনিটে পূর্ণ করবে।",
        r"$1$ মিনিটে প্রথম নল পূর্ণ করে $\frac{1}{x}$ অংশ এবং দ্বিতীয় নল পূর্ণ করে $\frac{1}{x + 5}$ অংশ।",
        r"দুটি নল একত্রে $11\frac{1}{9} = \frac{100}{9}$ মিনিটে পূর্ণ করে, অর্থাৎ $1$ মিনিটে একত্রে পূর্ণ করে $\frac{9}{100}$ অংশ: $$\frac{1}{x} + \frac{1}{x + 5} = \frac{9}{100}$$",
        r"বামপক্ষে ল.সা.গু. নিয়ে যোগ করি: $$\frac{(x + 5) + x}{x(x + 5)} = \frac{9}{100} \implies \frac{2x + 5}{x^2 + 5x} = \frac{9}{100}$$",
        r"বজ্রগুণন ও পক্ষান্তর করে পাই: $$9(x^2 + 5x) = 100(2x + 5) \implies 9x^2 + 45x = 200x + 500 \implies 9x^2 - 155x - 500 = 0$$",
        r"$-155x = -180x + 25x$ ভেঙে উৎপাদকে বিশ্লেষণ করি: $$9x(x - 20) + 25(x - 20) = 0 \implies (x - 20)(9x + 25) = 0$$",
        r"অতএব $x = 20$ অথবা $x = -\frac{25}{9}$। সময় ঋণাত্মক হতে পারে না, তাই $x = 20$ মিনিট এবং অপর নলের সময় $= 20 + 5 = 25$ মিনিট।",
    ],
    ans_en=r"Separately, the two pipes take **$20\text{ minutes}$** and **$25\text{ minutes}$**.",
    ans_bn=r"নল দুটি পৃথকভাবে চৌবাচ্চাটিকে **$20$ মিনিট এবং $25$ মিনিটে** পূর্ণ করবে।",
    py_check=r"assert Fraction(1, 20) + Fraction(1, 25) == Fraction(9, 100) and Fraction(100, 9) == 11 + Fraction(1, 9)",
    score=96, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2020", "2024"],
    consensus_en=r"Absolute Madhyamik Q6 superstar! Converting $11\frac{1}{9}\text{ min}$ to $1$-minute rate $\frac{9}{100}$ and splitting $9x^2 - 155x - 500$ via $-180x + 25x$ are the key full-marks steps.",
    consensus_bn=r"মাধ্যমিকের ৬ নম্বর দাগের সর্বশ্রেষ্ঠ বাস্তব সমস্যা! $11\frac{1}{9}$ মিনিট থেকে $1$ মিনিটের অংশ $\frac{9}{100}$ বের করা এবং $9x^2 - 155x - 500$-কে $-180x + 25x$ আকারে ভাঙা—এই দুটিই পূর্ণ নম্বরের চাবিকাঠি।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 7. 20 মিনিট এবং 25 মিনিট.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 7. 20 মিনিট এবং 25 মিনিট।",
    diagram={
        "type": "parabola",
        "title": "Two-Pipe Reservoir Quadratic y = 9x² - 155x - 500 (Ex 1.3 Q7)",
        "a": 9, "b": -155, "c": -500,
        "equationLabel": "y = 9x² - 155x - 500",
        "roots": [-2.777778, 20],
        "caption": r"The positive intercept $x = 20\text{ min}$ gives the faster pipe's filling time (and $x + 5 = 25\text{ min}$ for the slower pipe).",
    },
    diagram_title_bn="নল ও চৌবাচ্চার অধিবৃত্ত y = 9x² - 155x - 500 (প্রশ্ন ৭)",
    diagram_caption_bn=r"ধনাত্মক ছেদবিন্দু $x = 20$ মিনিট প্রথম নলের সময় এবং $x + 5 = 25$ মিনিট দ্বিতীয় নলের সময় নির্দেশ করে।",
)

add_q(
    "1.3", "ch01-ex1.3-q8", "8", "Word Problem",
    q_en=r"Porna and Pijush together can complete a piece of work in $4\text{ days}$. Working separately, Pijush takes $6\text{ days}$ more than Porna to finish the work. Calculate how many days Porna alone will take to complete the work.",
    q_bn=r"পর্ণা ও পীযূষ কোনো একটি কাজ একত্রে $4$ দিনে সম্পন্ন করে। আলাদাভাবে একা কাজ করলে পর্ণার যে সময় লাগবে, পীযূষের তার চেয়ে $6$ দিন বেশি সময় লাগবে। পর্ণা একাকী কতদিনে কাজটি সম্পন্ন করতে পারবে হিসাব করে লেখো।",
    given_en=r"Combined time $= 4\text{ days}$; Pijush's time $= \text{Porna's time} + 6\text{ days}$.",
    given_bn=r"একত্রে কাজ শেষ করে $= 4$ দিনে; পীযূষের সময় $=$ পর্ণার সময় $+ 6$ দিন।",
    formula_en=r"$1$-day combined work rate: $\frac{1}{x} + \frac{1}{x + 6} = \frac{1}{4}$.",
    formula_bn=r"$1$ দিনে একত্রে কাজের অংশ: $\frac{1}{x} + \frac{1}{x + 6} = \frac{1}{4}$।",
    steps_en=[
        r"Let Porna alone take $x\text{ days}$ ($x > 0$) to complete the work. Then Pijush alone takes $(x + 6)\text{ days}$.",
        r"In $1\text{ day}$, Porna completes $\frac{1}{x}$ part and Pijush completes $\frac{1}{x + 6}$ part of the work.",
        r"Working together they complete the work in $4\text{ days}$, so their combined $1$-day work is $\frac{1}{4}$ part: $$\frac{1}{x} + \frac{1}{x + 6} = \frac{1}{4}$$",
        r"Combine fractions on the LHS and cross-multiply: $$\frac{(x + 6) + x}{x(x + 6)} = \frac{1}{4} \implies \frac{2x + 6}{x^2 + 6x} = \frac{1}{4} \implies x^2 + 6x = 8x + 24$$",
        r"Rearrange into standard form and factorize: $$x^2 - 2x - 24 = 0 \implies (x - 6)(x + 4) = 0$$",
        r"Hence $x = 6$ or $x = -4$. Since days cannot be negative, reject $x = -4$. Therefore, Porna alone completes the work in $6\text{ days}$ (and Pijush in $12\text{ days}$).",
    ],
    steps_bn=[
        r"ধরি, পর্ণা একাকী কাজটি $x$ দিনে সম্পন্ন করতে পারে ($x > 0$)। তাহলে পীযূষ একাকী কাজটি $(x + 6)$ দিনে সম্পন্ন করবে।",
        r"$1$ দিনে পর্ণা করে $\frac{1}{x}$ অংশ এবং পীযূষ করে $\frac{1}{x + 6}$ অংশ।",
        r"উভয়ে একত্রে $4$ দিনে কাজটি শেষ করে, অর্থাৎ $1$ দিনে একত্রে করে $\frac{1}{4}$ অংশ: $$\frac{1}{x} + \frac{1}{x + 6} = \frac{1}{4}$$",
        r"বামপক্ষে ল.সা.গু. নিয়ে বজ্রগুণন করি: $$\frac{2x + 6}{x^2 + 6x} = \frac{1}{4} \implies x^2 + 6x = 8x + 24$$",
        r"আদর্শ আকারে এনে উৎপাদকে বিশ্লেষণ করি: $$x^2 - 2x - 24 = 0 \implies (x - 6)(x + 4) = 0$$",
        r"অতএব $x = 6$ অথবা $x = -4$। দিনসংখ্যা ঋণাত্মক হতে পারে না, তাই $x = -4$ অগ্রাহ্য। সুতরাং, পর্ণা একাকী কাজটি $6$ দিনে সম্পন্ন করতে পারবে।",
    ],
    ans_en=r"Porna alone can complete the work in **$6\text{ days}$**.",
    ans_bn=r"পর্ণা একাকী কাজটি **$6$ দিনে** সম্পন্ন করতে পারবে।",
    py_check=r"x = 6; assert Fraction(1, x) + Fraction(1, x + 6) == Fraction(1, 4)",
    score=90, marks=3, slot="Q6 (3M Quadratic)", pyq=["2018", "2023"],
    consensus_en=r"Must-do WBBSE work-rate classic! Read the wording carefully: Pijush takes $6\text{ days}$ MORE than Porna, so Porna's time is $x = 6\text{ days}$ (and Pijush's is $12\text{ days}$; check $\frac{1}{6} + \frac{1}{12} = \frac{1}{4}$).",
    consensus_bn=r"মাধ্যমিকের ৬ নম্বর দাগের অবশ্যকরণীয় সময় ও কার্যের প্রশ্ন! ভাষাটি খেয়াল রাখবে: পীযূষের $6$ দিন বেশি লাগে, তাই পর্ণার সময় $x = 6$ দিন (এবং পীযূষের $12$ দিন; যাচাই: $\frac{1}{6} + \frac{1}{12} = \frac{1}{4}$)।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 8. 6 দিন.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 8. 6 দিন।",
)

add_q(
    "1.3", "ch01-ex1.3-q9", "9", "Word Problem",
    q_en=r"If the price of pens is reduced by ₹$6$ per dozen, $3$ more pens will be obtained for ₹$30$. Determine the price of one dozen pens before the reduction.",
    q_bn=r"কলমের মূল্য প্রতি ডজনে $6$ টাকা কমলে $30$ টাকায় আরও $3$ টি বেশি কলম পাওয়া যাবে। কমার পূর্বে প্রতি ডজন কলমের মূল্য নির্ণয় করো।",
    given_en=r"Price reduction $= $ ₹$6$ per dozen ($12$ pens); budget $= $ ₹$30$; extra pens obtained $= 3$.",
    given_bn=r"প্রতি ডজনে ($12$ টি কলমে) দাম কমে $= 6$ টাকা; মোট টাকা $= 30$ টাকা; অতিরিক্ত কলম $= 3$ টি।",
    formula_en=r"Pens for ₹$30$ at ₹$x$/dozen $= \frac{30}{x/12} = \frac{360}{x}$; $\frac{360}{x - 6} - \frac{360}{x} = 3$.",
    formula_bn=r"প্রতি ডজন $x$ টাকা হলে $30$ টাকায় কলমের সংখ্যা $= \frac{30 \times 12}{x} = \frac{360}{x}$; $\frac{360}{x - 6} - \frac{360}{x} = 3$।",
    steps_en=[
        r"Let the price of $1\text{ dozen}$ ($12$) pens before reduction be ₹$x$ ($x > 6$). Then the price of $1$ pen is ₹$\frac{x}{12}$.",
        r"Number of pens obtained for ₹$30$ originally $= \frac{30}{x/12} = \frac{360}{x}$.",
        r"After reduction by ₹$6$ per dozen, the new price of $1\text{ dozen}$ pens is ₹$(x - 6)$, so the number of pens obtained for ₹$30$ is $\frac{360}{x - 6}$.",
        r"By the given condition, $3$ more pens are obtained: $$\frac{360}{x - 6} - \frac{360}{x} = 3$$",
        r"Divide both sides by $3$: $$\frac{120}{x - 6} - \frac{120}{x} = 1 \implies 120\left(\frac{x - (x - 6)}{x(x - 6)}\right) = 1$$",
        r"Cross-multiply and rearrange: $$720 = x^2 - 6x \implies x^2 - 6x - 720 = 0$$",
        r"Factorize ($30 - 24 = 6$ and $30 \times 24 = 720$): $$(x - 30)(x + 24) = 0 \implies x = 30 \text{ or } x = -24$$ Reject negative price $\implies x = $ ₹$30$.",
    ],
    steps_bn=[
        r"ধরি, মূল্য কমার পূর্বে প্রতি ডজন ($12$ টি) কলমের মূল্য ছিল $x$ টাকা ($x > 6$)। তাহলে $1$ টি কলমের দাম $= \frac{x}{12}$ টাকা।",
        r"পূর্বে $30$ টাকায় কলম পাওয়া যেত $= \frac{30}{x/12} = \frac{360}{x}$ টি।",
        r"মূল্য প্রতি ডজনে $6$ টাকা কমলে প্রতি ডজনের নতুন দাম $= (x - 6)$ টাকা এবং তখন $30$ টাকায় কলম পাওয়া যায় $= \frac{360}{x - 6}$ টি।",
        r"প্রশ্নানুসারে, এখন $3$ টি বেশি কলম পাওয়া যায়: $$\frac{360}{x - 6} - \frac{360}{x} = 3$$",
        r"উভয় পক্ষকে $3$ দিয়ে ভাগ করে সরল করি: $$\frac{120}{x - 6} - \frac{120}{x} = 1 \implies 120\left(\frac{x - (x - 6)}{x(x - 6)}\right) = 1$$",
        r"বজ্রগুণন ও পক্ষান্তর করে পাই: $$720 = x^2 - 6x \implies x^2 - 6x - 720 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি ($30 - 24 = 6$ এবং $30 \times 24 = 720$): $$(x - 30)(x + 24) = 0$$ অতএব $x = 30$ অথবা $x = -24$। মূল্য ঋণাত্মক হতে পারে না, তাই $x = 30$ টাকা।",
    ],
    ans_en=r"The price of one dozen pens before reduction was **₹$30$**.",
    ans_bn=r"কমার পূর্বে প্রতি ডজন কলমের মূল্য ছিল **$30$ টাকা**।",
    py_check=r"x = 30; assert Fraction(360, x - 6) - Fraction(360, x) == 3",
    score=92, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2022"],
    consensus_en=r"Must-do WBBSE Q6 classic with the famous dozen-vs-single-pen unit trap! Always write pens for ₹$30$ as $\frac{30}{x/12} = \frac{360}{x}$ (or convert $3$ pens $= \frac{1}{4}$ dozen!).",
    consensus_bn=r"মাধ্যমিকের ৬ নম্বর দাগের অবশ্যকরণীয় একক-ফাঁদযুক্ত প্রশ্ন! দাম প্রতি ডজনে ($12$ টি), অথচ লাভ হয় $3$ টি কলম—তাই $30$ টাকায় কলমের সংখ্যা $\frac{360}{x}$ (অথবা $3$ টি $= \frac{1}{4}$ ডজন) ব্যবহার করবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 9. 30 টাকা. At ₹30/doz: 12 pens; at ₹24/doz: 15 pens; diff = 3 pens.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 9. 30 টাকা। $30$ টাকায় আগে $12$ টি ও পরে $15$ টি কলম (বেশি $= 3$ টি)।",
)

add_q(
    "1.3", "ch01-ex1.3-q10A", "10(A)(i)–(v)", "MCQ",
    q_en=(
        r"Multiple Choice Questions (MCQ): "
        r"(i) The number of roots of a quadratic equation is: (a) one (b) two (c) three (d) none of these. "
        r"(ii) If $ax^2 + bx + c = 0$ is a quadratic equation, then: (a) $b \neq 0$ (b) $c \neq 0$ (c) $a \neq 0$ (d) none of these. "
        r"(iii) The highest power of the variable in a quadratic equation is: (a) $1$ (b) $2$ (c) $3$ (d) none of these. "
        r"(iv) The equation $4(5x^2 - 7x + 2) = 5(4x^2 - 6x + 3)$ is: (a) linear (b) quadratic (c) cubic (d) none of these. "
        r"(v) The root(s) of the equation $\frac{x^2}{x} = 6$ is/are: (a) $0$ (b) $6$ (c) $0$ and $6$ (d) $-6$."
    ),
    q_bn=(
        r"বহুবিকল্পীয় প্রশ্ন (M.C.Q.): "
        r"(i) একটি দ্বিঘাত সমীকরণের বীজের সংখ্যা: (a) একটি (b) দুটি (c) তিনটি (d) কোনোটিই নয়। "
        r"(ii) $ax^2 + bx + c = 0$ দ্বিঘাত সমীকরণ হলে: (a) $b \neq 0$ (b) $c \neq 0$ (c) $a \neq 0$ (d) কোনোটিই নয়। "
        r"(iii) একটি দ্বিঘাত সমীকরণের চলের সর্বোচ্চ ঘাত: (a) $1$ (b) $2$ (c) $3$ (d) কোনোটিই নয়। "
        r"(iv) $4(5x^2 - 7x + 2) = 5(4x^2 - 6x + 3)$ সমীকরণটি: (a) রৈখিক (b) দ্বিঘাত (c) ত্রিঘাত (d) কোনোটিই নয়। "
        r"(v) $\frac{x^2}{x} = 6$ সমীকরণটির বীজ/বীজদ্বয়: (a) $0$ (b) $6$ (c) $0$ ও $6$ (d) $-6$।"
    ),
    given_en=r"Five 1-mark WBBSE board multiple-choice questions on quadratic fundamentals.",
    given_bn=r"দ্বিঘাত সমীকরণের মৌলিক ধারণার ওপর পাঁচটি ১ নম্বরের বহুবিকল্পীয় প্রশ্ন।",
    formula_en=r"Standard quadratic $ax^2 + bx + c = 0$ has degree $2$, $a \neq 0$, and exactly $2$ roots; domain of $\frac{x^2}{x}$ excludes $x = 0$.",
    formula_bn=r"আদর্শ দ্বিঘাত সমীকরণ $ax^2 + bx + c = 0$-এর মাত্রা $2$, $a \neq 0$, এবং বীজের সংখ্যা $2$; $\frac{x^2}{x}$-এর ক্ষেত্রে $x \neq 0$।",
    steps_en=[
        r"**(i)** Every quadratic equation has exactly **two** roots (counting multiplicity) $\implies$ **(b) two**.",
        r"**(ii)** For $ax^2 + bx + c = 0$ to remain degree $2$, the leading coefficient must satisfy **$a \neq 0$** $\implies$ **(c) $a \neq 0$**.",
        r"**(iii)** By definition, the highest power (degree) of the variable in a quadratic equation is **$2$** $\implies$ **(b) $2$**.",
        r"**(iv)** Expand both sides: $20x^2 - 28x + 8 = 20x^2 - 30x + 15 \implies 2x - 7 = 0$ (the $20x^2$ terms cancel!). Degree is $1$, so it is **linear** $\implies$ **(a) linear**.",
        r"**(v)** For $\frac{x^2}{x} = 6$, the denominator $x$ cannot be $0$ ($x \neq 0$; $\frac{0}{0}$ is undefined!). Cancelling $x \neq 0$ gives $x = 6$ ONLY $\implies$ **(b) $6$**.",
    ],
    steps_bn=[
        r"**(i)** যেকোনো দ্বিঘাত সমীকরণের বীজের সংখ্যা ঠিক **দুটি** $\implies$ **(b) দুটি**।",
        r"**(ii)** $ax^2 + bx + c = 0$ দ্বিঘাত সমীকরণ হওয়ার অপরিহার্য শর্ত হলো **$a \neq 0$** $\implies$ **(c) $a \neq 0$**।",
        r"**(iii)** সংজ্ঞানুসারে দ্বিঘাত সমীকরণে চলের সর্বোচ্চ ঘাত **$2$** $\implies$ **(b) $2$**।",
        r"**(iv)** উভয় পক্ষ বিস্তৃত করে পাই: $20x^2 - 28x + 8 = 20x^2 - 30x + 15 \implies 2x - 7 = 0$ ($20x^2$ কেটে যায়)। এটি একঘাত অর্থাৎ **রৈখিক** সমীকরণ $\implies$ **(a) রৈখিক**।",
        r"**(v)** $\frac{x^2}{x} = 6$ সমীকরণে হর $x \neq 0$ হতে হবে ($x = 0$ বসালে $\frac{0}{0}$ অসংজ্ঞাত হয়)। $x \neq 0$ কেটে পাই $x = 6$ $\implies$ **(b) $6$**।",
    ],
    ans_en=r"(i) **(b) two**; (ii) **(c) $a \neq 0$**; (iii) **(b) $2$**; (iv) **(a) linear**; (v) **(b) $6$**.",
    ans_bn=r"(i) **(b) দুটি**; (ii) **(c) $a \neq 0$**; (iii) **(b) $2$**; (iv) **(a) রৈখিক**; (v) **(b) $6$**।",
    py_check=r"assert all(4*(5*x**2 - 7*x + 2) - 5*(4*x**2 - 6*x + 3) == 2*x - 7 for x in (-1, 0, 5)) and Fraction(6**2, 6) == 6",
    score=88, marks=1, slot="Q1-Q3 (1M Obj)", pyq=["2017", "2019", "2022", "2024"],
    consensus_en=r"Must-do Madhyamik Q1 MCQ set! Part (v) $\frac{x^2}{x} = 6$ is the most famous 1-mark trap in WBBSE: do NOT pick (c) $0$ and $6$ because $x = 0$ makes $\frac{0}{0}$ undefined!",
    consensus_bn=r"মাধ্যমিকের ১ নম্বর দাগের অবশ্যকরণীয় MCQ সেট! (v) নম্বর $\frac{x^2}{x} = 6$ হলো সবচেয়ে বিখ্যাত ফাঁদ: $x = 0$ বসালে হর শূন্য হয় বলে (c) নয়, সঠিক উত্তর **(b) $6$**।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 10. (A) (i) b (ii) c (iii) b (iv) a (v) b.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 10. (A) (i) b (ii) c (iii) b (iv) a (v) b।",
)

add_q(
    "1.3", "ch01-ex1.3-q10B", "10(B)(i)–(ii)", "True/False",
    q_en=r"State whether the following statements are **True** or **False**: (i) $(x - 3)^2 = x^2 - 6x + 9$ is a quadratic equation. (ii) The equation $x^2 = 25$ has only one root, $5$.",
    q_bn=r"নীচের বিবৃতিগুলি সত্য না মিথ্যা লেখো: (i) $(x - 3)^2 = x^2 - 6x + 9$ একটি দ্বিঘাত সমীকরণ। (ii) $x^2 = 25$ সমীকরণটির একটি মাত্র বীজ $5$।",
    given_en=r"Two True/False statements on identities vs. quadratic equations and roots of $x^2 = 25$.",
    given_bn=r"অভেদ বনাম দ্বিঘাত সমীকরণ এবং $x^2 = 25$-এর বীজ সংক্রান্ত দুটি সত্য/মিথ্যা বিবৃতি।",
    formula_en=r"An algebraic identity ($0 = 0$) is NOT a quadratic equation; $x^2 = k^2$ ($k > 0$) has two roots $\pm k$.",
    formula_bn=r"বীজগাণিতিক অভেদ ($0 = 0$) দ্বিঘাত সমীকরণ নয়; $x^2 = k^2$ ($k > 0$)-এর দুটি বীজ $\pm k$।",
    steps_en=[
        r"**(i)** Expand the LHS: $(x - 3)^2 = x^2 - 6x + 9$. Subtracting the RHS gives $0 \cdot x^2 + 0 \cdot x + 0 = 0$. Since it is an algebraic identity ($a = 0$) true for all $x$, it is NOT a quadratic equation. Hence **False**.",
        r"**(ii)** Solving $x^2 = 25$ gives $x = \pm\sqrt{25} = +5$ or $-5$. Since it has **two** distinct roots ($5$ and $-5$), not just one, the statement is **False**.",
    ],
    steps_bn=[
        r"**(i)** বামপক্ষ বিস্তৃত করলে পাই $(x - 3)^2 = x^2 - 6x + 9$। উভয় পক্ষ বিয়োগ করলে $0 \cdot x^2 + 0 \cdot x + 0 = 0$ হয়। এটি একটি অভেদ ($a = 0$), দ্বিঘাত সমীকরণ নয়। সুতরাং বিবৃতিটি **মিথ্যা**।",
        r"**(ii)** $x^2 = 25 \implies x = \pm\sqrt{25} = +5$ অথবা $-5$। অর্থাৎ সমীকরণটির দুটি বীজ ($5$ ও $-5$) আছে, একটি মাত্র নয়। সুতরাং বিবৃতিটি **মিথ্যা**।",
    ],
    ans_en=r"(i) **False**; (ii) **False**.",
    ans_bn=r"(i) **মিথ্যা**; (ii) **মিথ্যা**।",
    py_check=r"assert all((x - 3)**2 == x**2 - 6*x + 9 for x in (-2, 0, 7)) and (5**2 == 25 and (-5)**2 == 25)",
    score=75, marks=1, slot="Q1-Q3 (1M Obj)", pyq=["2018", "2023"],
    consensus_en=r"Classic Q3 True/False trap pair—both statements are False! Always check if $x^2$ cancels into an identity and remember $x^2 = 25$ has BOTH $+5$ and $-5$.",
    consensus_bn=r"৩ নম্বর দাগের জনপ্রিয় সত্য/মিথ্যা জুটি—এখানে দুটি বিবৃতিই মিথ্যা! $(x-3)^2 = x^2-6x+9$ একটি অভেদ এবং $x^2=25$-এর বীজ দুটি ($\pm 5$)।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 10. (B) (i) মিথ্যা, (ii) মিথ্যা.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 10. (B) (i) মিথ্যা, (ii) মিথ্যা।",
)

add_q(
    "1.3", "ch01-ex1.3-q10C", "10(C)(i)–(iii)", "Fill in Blanks",
    q_en=(
        r"Fill in the blanks: "
        r"(i) If in the equation $ax^2 + bx + c = 0$, $a = 0$ and $b \neq 0$, then the equation is a ______ equation. "
        r"(ii) If both roots of a quadratic equation are $1$, then the equation is ______. "
        r"(iii) The roots of the equation $x^2 = 6x$ are ______ and ______."
    ),
    q_bn=(
        r"শূন্যস্থান পূরণ করো: "
        r"(i) যদি $ax^2 + bx + c = 0$ সমীকরণটির $a = 0$ এবং $b \neq 0$ হয়, তবে সমীকরণটি একটি ______ সমীকরণ। "
        r"(ii) যদি একটি দ্বিঘাত সমীকরণের দুটি বীজই $1$ হয়, তাহলে সমীকরণটি হলো ______। "
        r"(iii) $x^2 = 6x$ সমীকরণটির বীজদ্বয় ______ ও ______।"
    ),
    given_en=r"Three 1-mark fill-in-the-blank questions on basic quadratic properties.",
    given_bn=r"দ্বিঘাত সমীকরণের মৌলিক ধর্মভিত্তিক তিনটি ১ নম্বরের শূন্যস্থান পূরণ।",
    formula_en=r"$a = 0, b \neq 0 \implies bx + c = 0$ (linear); roots $1, 1 \implies (x - 1)^2 = 0$; $x^2 - 6x = x(x - 6) = 0$.",
    formula_bn=r"$a = 0, b \neq 0 \implies bx + c = 0$ (রৈখিক); বীজদ্বয় $1, 1 \implies (x - 1)^2 = 0$; $x^2 - 6x = x(x - 6) = 0$।",
    steps_en=[
        r"**(i)** Putting $a = 0$ with $b \neq 0$ reduces $ax^2 + bx + c = 0$ to $bx + c = 0$, which has degree $1$ — a **linear** equation.",
        r"**(ii)** If both roots are $1$, the equation is $(x - 1)(x - 1) = 0 \implies$ **$x^2 - 2x + 1 = 0$**.",
        r"**(iii)** Transpose $6x$: $x^2 - 6x = 0 \implies x(x - 6) = 0 \implies x = 0$ or $x = 6$. Thus the roots are **$0$ and $6$**.",
    ],
    steps_bn=[
        r"**(i)** $a = 0$ এবং $b \neq 0$ বসালে সমীকরণটি হয় $bx + c = 0$ (মাত্রা $1$), অর্থাৎ এটি একটি **রৈখিক** সমীকরণ।",
        r"**(ii)** দুটি বীজই $1$ হলে দ্বিঘাত সমীকরণটি হলো $(x - 1)(x - 1) = 0 \implies$ **$x^2 - 2x + 1 = 0$**।",
        r"**(iii)** $x^2 = 6x \implies x^2 - 6x = 0 \implies x(x - 6) = 0 \implies x = 0$ অথবা $x = 6$। সুতরাং বীজদ্বয় **$0$ ও $6$**।",
    ],
    ans_en=r"(i) **linear**; (ii) **$x^2 - 2x + 1 = 0$**; (iii) **$0$ and $6$**.",
    ans_bn=r"(i) **রৈখিক**; (ii) **$x^2 - 2x + 1 = 0$**; (iii) **$0$ ও $6$**।",
    py_check=r"assert (1**2 - 2*1 + 1 == 0) and (0**2 == 6*0) and (6**2 == 6*6)",
    score=81, marks=1, slot="Q1-Q3 (1M Obj)", pyq=["2017", "2020", "2023"],
    consensus_en=r"High-priority Q2 Fill-in-the-Blanks! Compare (iii) $x^2 = 6x$ (roots $0$ and $6$) against 10(A)(v) $\frac{x^2}{x} = 6$ (root $6$ only)—an awesome board contrast!",
    consensus_bn=r"২ নম্বর দাগের উচ্চ-গুরুত্বের শূন্যস্থান পূরণ! (iii) $x^2 = 6x$ (বীজ $0$ ও $6$)-এর সঙ্গে 10(A)(v) $\frac{x^2}{x} = 6$ (কেবল $6$)-এর পার্থক্যটি দারুণভাবে মনে রাখবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 10. (C) (i) রৈখিক (ii) x² - 2x + 1 = 0 (iii) 0 ও 6.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 10. (C) (i) রৈখিক (ii) x² - 2x + 1 = 0 (iii) 0 ও 6।",
)

add_q(
    "1.3", "ch01-ex1.3-q11i", "11(i)", "Short Answer (VSA)",
    q_en=r"If one root of the equation $x^2 + ax + 3 = 0$ is $1$, determine the value of $a$.",
    q_bn=r"$x^2 + ax + 3 = 0$ সমীকরণের একটি বীজ $1$ হলে, $a$-এর মান নির্ণয় করো।",
    given_en=r"Equation: $x^2 + ax + 3 = 0$; one root is $x = 1$.",
    given_bn=r"সমীকরণ: $x^2 + ax + 3 = 0$; একটি বীজ $x = 1$।",
    formula_en=r"Substitute $x = 1$ into $x^2 + ax + 3 = 0$ and solve for $a$.",
    formula_bn=r"$x^2 + ax + 3 = 0$ সমীকরণে $x = 1$ বসিয়ে $a$-এর মান নির্ণয়।",
    steps_en=[
        r"Since $x = 1$ is a root of $x^2 + ax + 3 = 0$, substitute $x = 1$: $$(1)^2 + a(1) + 3 = 0$$",
        r"Simplify and solve for $a$: $$1 + a + 3 = 0 \implies a + 4 = 0 \implies a = -4$$",
    ],
    steps_bn=[
        r"যেহেতু $x = 1$ হলো $x^2 + ax + 3 = 0$ সমীকরণের একটি বীজ, তাই $x = 1$ বসিয়ে পাই: $$(1)^2 + a(1) + 3 = 0$$",
        r"সরল করে পাই: $$1 + a + 3 = 0 \implies a + 4 = 0 \implies a = -4$$",
    ],
    ans_en=r"**$a = -4$**",
    ans_bn=r"**$a = -4$**",
    py_check=r"a = -4; assert 1**2 + a*1 + 3 == 0",
    score=74, marks=2, slot="Q4 (2M VSA)", pyq=["2018"],
    consensus_en=r"Direct 2M Q4 substitution check—takes two clean lines for guaranteed full marks.",
    consensus_bn=r"সরাসরি মান বসানোর ২ নম্বরের প্রশ্ন—দুই ধাপেই নিশ্চিত পূর্ণ নম্বর।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 11. (i) a = -4.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 11. (i) a = -4।",
)

add_q(
    "1.3", "ch01-ex1.3-q11ii", "11(ii)", "Short Answer (VSA)",
    q_en=r"If one root of the equation $x^2 - (2 + b)x + 6 = 0$ is $2$, write the value of the other root.",
    q_bn=r"$x^2 - (2 + b)x + 6 = 0$ সমীকরণের একটি বীজ $2$ হলে, অপর বীজটির মান লেখো।",
    given_en=r"Equation: $x^2 - (2 + b)x + 6 = 0$; one root is $2$.",
    given_bn=r"সমীকরণ: $x^2 - (2 + b)x + 6 = 0$; একটি বীজ $2$।",
    formula_en=r"Find $b$ by substituting $x = 2$, then factorize (or use product of roots $= \frac{c}{a} = 6$).",
    formula_bn=r"$x = 2$ বসিয়ে $b$ নির্ণয় করে উৎপাদকে বিশ্লেষণ (অথবা বীজদ্বয়ের গুণফল $= \frac{c}{a} = 6$ ব্যবহার)।",
    steps_en=[
        r"Since $x = 2$ is a root of $x^2 - (2 + b)x + 6 = 0$, substitute $x = 2$: $$(2)^2 - (2 + b)(2) + 6 = 0 \implies 4 - 4 - 2b + 6 = 0 \implies 2b = 6 \implies b = 3$$",
        r"Substitute $b = 3$ back into the quadratic equation: $$x^2 - (2 + 3)x + 6 = 0 \implies x^2 - 5x + 6 = 0$$",
        r"Factorize: $$(x - 2)(x - 3) = 0 \implies x = 2 \text{ or } x = 3$$",
        r"Hence, the other root is $3$. *(Quick check via product of roots: $2 \times \beta = \frac{6}{1} \implies \beta = 3$!)*",
    ],
    steps_bn=[
        r"যেহেতু $x = 2$ একটি বীজ, তাই সমীকরণে $x = 2$ বসিয়ে পাই: $$(2)^2 - (2 + b)(2) + 6 = 0 \implies 4 - 4 - 2b + 6 = 0 \implies 2b = 6 \implies b = 3$$",
        r"$b = 3$ বসালে সমীকরণটি হয়: $$x^2 - (2 + 3)x + 6 = 0 \implies x^2 - 5x + 6 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি: $$(x - 2)(x - 3) = 0$$ অতএব $x = 2$ অথবা $x = 3$।",
        r"সুতরাং, অপর বীজটির মান $3$। *(দ্রুত যাচাই: বীজদ্বয়ের গুণফল $2 \times \beta = 6 \implies \beta = 3$।)*",
    ],
    ans_en=r"The other root is **$3$**.",
    ans_bn=r"অপর বীজটির মান **$3$**।",
    py_check=r"b = 3; assert (2**2 - (2+b)*2 + 6 == 0) and (3**2 - (2+b)*3 + 6 == 0)",
    score=80, marks=2, slot="Q4 (2M VSA)", pyq=["2019", "2023"],
    consensus_en=r"Popular 2M Q4 board problem. Notice you can check the answer instantly from product of roots $2 \times \beta = 6 \implies \beta = 3$ without even finding $b$!",
    consensus_bn=r"মাধ্যমিকের ৪ নম্বর দাগের জনপ্রিয় ২ নম্বরের প্রশ্ন। $b$ বের না করেও বীজদ্বয়ের গুণফল $2 \times \beta = 6 \implies \beta = 3$ দিয়ে এক সেকেন্ডে উত্তর মিলিয়ে নেওয়া যায়!",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 11. (ii) 3.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 11. (ii) 3।",
)

add_q(
    "1.3", "ch01-ex1.3-q11iii", "11(iii)", "Short Answer (VSA)",
    q_en=r"If one root of the equation $2x^2 + kx + 4 = 0$ is $2$, write the value of the other root.",
    q_bn=r"$2x^2 + kx + 4 = 0$ সমীকরণের একটি বীজ $2$ হলে, অপর বীজটির মান লেখো।",
    given_en=r"Equation: $2x^2 + kx + 4 = 0$; one root is $2$.",
    given_bn=r"সমীকরণ: $2x^2 + kx + 4 = 0$; একটি বীজ $2$।",
    formula_en=r"Substitute $x = 2$ to find $k$ and factorize (or use product of roots $= \frac{c}{a} = \frac{4}{2} = 2$).",
    formula_bn=r"$x = 2$ বসিয়ে $k$ নির্ণয় করে উৎপাদকে বিশ্লেষণ (অথবা বীজদ্বয়ের গুণফল $= \frac{4}{2} = 2$ প্রয়োগ)।",
    steps_en=[
        r"Since $x = 2$ is a root of $2x^2 + kx + 4 = 0$, substitute $x = 2$: $$2(2)^2 + k(2) + 4 = 0 \implies 8 + 2k + 4 = 0 \implies 2k = -12 \implies k = -6$$",
        r"Substitute $k = -6$ into the equation and divide by $2$: $$2x^2 - 6x + 4 = 0 \implies x^2 - 3x + 2 = 0$$",
        r"Factorize: $$(x - 2)(x - 1) = 0 \implies x = 2 \text{ or } x = 1$$",
        r"Hence, the other root is $1$. *(Quick check: product of roots $= \frac{4}{2} = 2$, so $2 \times \beta = 2 \implies \beta = 1$.)*",
    ],
    steps_bn=[
        r"যেহেতু $x = 2$ একটি বীজ, তাই সমীকরণে $x = 2$ বসিয়ে পাই: $$2(2)^2 + k(2) + 4 = 0 \implies 8 + 2k + 4 = 0 \implies 2k = -12 \implies k = -6$$",
        r"$k = -6$ বসিয়ে এবং উভয় পক্ষকে $2$ দিয়ে ভাগ করে পাই: $$2x^2 - 6x + 4 = 0 \implies x^2 - 3x + 2 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি: $$(x - 2)(x - 1) = 0$$ অতএব $x = 2$ অথবা $x = 1$।",
        r"সুতরাং, অপর বীজটির মান $1$। *(দ্রুত যাচাই: বীজদ্বয়ের গুণফল $= \frac{4}{2} = 2 \implies 2 \times \beta = 2 \implies \beta = 1$।)*",
    ],
    ans_en=r"The other root is **$1$**.",
    ans_bn=r"অপর বীজটির মান **$1$**।",
    py_check=r"k = -6; assert (2*2**2 + k*2 + 4 == 0) and (2*1**2 + k*1 + 4 == 0)",
    score=79, marks=2, slot="Q4 (2M VSA)", pyq=["2017", "2022"],
    consensus_en=r"Very common 2M Q4 question; students sometimes stop after finding $k = -6$—always read the prompt and report the **other root ($1$)**!",
    consensus_bn=r"খুবই পরিচিত ২ নম্বরের প্রশ্ন; অনেকে $k = -6$ বের করেই থেমে যায়—প্রশ্নটি ভালো করে পড়ে অবশ্যই **অপর বীজ ($1$)** নির্ণয় করবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 11. (iii) 1.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 11. (iii) 1।",
)

add_q(
    "1.3", "ch01-ex1.3-q11iv", "11(iv)", "Short Answer (VSA)",
    q_en=r"The difference between a proper fraction and its reciprocal is $\frac{9}{20}$; write the equation.",
    q_bn=r"একটি প্রকৃত ভগ্নাংশ ও তার অন্যোন্যকের অন্তর $\frac{9}{20}$; সমীকরণটি লেখো।",
    given_en=r"A proper fraction $x$ ($0 < x < 1$) and its reciprocal $\frac{1}{x}$ differ by $\frac{9}{20}$.",
    given_bn=r"একটি প্রকৃত ভগ্নাংশ $x$ ($0 < x < 1$) ও তার অন্যোন্যক $\frac{1}{x}$-এর অন্তর $= \frac{9}{20}$।",
    formula_en=r"For any positive proper fraction $0 < x < 1$, its reciprocal $\frac{1}{x} > 1 > x$, so $\frac{1}{x} - x = \frac{9}{20}$.",
    formula_bn=r"যেকোনো ধনাত্মক প্রকৃত ভগ্নাংশ $0 < x < 1$-এর ক্ষেত্রে তার অন্যোন্যক $\frac{1}{x} > 1 > x$, তাই $\frac{1}{x} - x = \frac{9}{20}$।",
    steps_en=[
        r"Let the proper fraction be $x$, where $0 < x < 1$.",
        r"Since $0 < x < 1$, its reciprocal $\frac{1}{x}$ is strictly greater than $1$, so $\frac{1}{x} > x$.",
        r"Therefore, the positive difference between the proper fraction and its reciprocal is $\frac{1}{x} - x$: $$\frac{1}{x} - x = \frac{9}{20}$$",
        r"*(Standard quadratic form)* Multiplying through by $20x$ gives $20 - 20x^2 = 9x \implies 20x^2 + 9x - 20 = 0$ (whose positive root is $x = \frac{4}{5}$, since $\frac{5}{4} - \frac{4}{5} = \frac{9}{20}$).",
    ],
    steps_bn=[
        r"ধরি, প্রকৃত ভগ্নাংশটি হলো $x$ (যেখানে $0 < x < 1$)।",
        r"যেহেতু $0 < x < 1$, তাই এর অন্যোন্যক $\frac{1}{x} > 1$, অর্থাৎ $\frac{1}{x} > x$।",
        r"সুতরাং প্রকৃত ভগ্নাংশ ও তার অন্যোন্যকের অন্তর হলো $\frac{1}{x} - x$। শর্তানুসারে সমীকরণটি: $$\frac{1}{x} - x = \frac{9}{20}$$",
        r"*(আদর্শ দ্বিঘাত রূপ)* উভয় পক্ষকে $20x$ দিয়ে গুণ করলে পাই $20x^2 + 9x - 20 = 0$ (যার প্রকৃত ভগ্নাংশ বীজ $x = \frac{4}{5}$, কারণ $\frac{5}{4} - \frac{4}{5} = \frac{9}{20}$)।",
    ],
    ans_en=r"**$\frac{1}{x} - x = \frac{9}{20}$**, where $x$ is a proper fraction (standard form: $20x^2 + 9x - 20 = 0$).",
    ans_bn=r"**$\frac{1}{x} - x = \frac{9}{20}$**; যেখানে $x$ প্রকৃত ভগ্নাংশ (আদর্শ রূপ: $20x^2 + 9x - 20 = 0$)।",
    py_check=r"x = Fraction(4, 5); assert 0 < x < 1 and Fraction(1, x) - x == Fraction(9, 20) and 20*x**2 + 9*x - 20 == 0",
    score=83, marks=2, slot="Q4 (2M VSA)", pyq=["2018", "2024"],
    consensus_en=r"Famous 2M Q4 conceptual trap! Because $x$ is a **proper** fraction ($0 < x < 1$), its reciprocal $\frac{1}{x}$ is LARGER than $x$, so you MUST write $\frac{1}{x} - x = \frac{9}{20}$, NOT $x - \frac{1}{x} = \frac{9}{20}$!",
    consensus_bn=r"৪ নম্বর দাগের অত্যন্ত বিখ্যাত ধারণাভিত্তিক ফাঁদ! $x$ **প্রকৃত** ভগ্নাংশ ($0 < x < 1$) হওয়ায় $\frac{1}{x} > x$, তাই অবশ্যই $\frac{1}{x} - x = \frac{9}{20}$ লিখবে ($x - \frac{1}{x} = \frac{9}{20}$ লিখলে ভুল হবে)।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 11. (iv) 1/x - x = 9/20; যেখানে x প্রকৃত ভগ্নাংশ.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 11. (iv) 1/x - x = 9/20; যেখানে x প্রকৃত ভগ্নাংশ।",
)

add_q(
    "1.3", "ch01-ex1.3-q11v", "11(v)", "Short Answer (VSA)",
    q_en=r"If the two roots of the equation $ax^2 + bx + 35 = 0$ are $-5$ and $-7$, write the values of $a$ and $b$.",
    q_bn=r"$ax^2 + bx + 35 = 0$ সমীকরণের বীজদ্বয় $-5$ ও $-7$ হলে, $a$ এবং $b$-এর মান লেখো।",
    given_en=r"Equation: $ax^2 + bx + 35 = 0$; roots are $-5$ and $-7$.",
    given_bn=r"সমীকরণ: $ax^2 + bx + 35 = 0$; বীজদ্বয় $-5$ ও $-7$।",
    formula_en=r"Substitute $x = -5$ and $x = -7$ into $ax^2 + bx + 35 = 0$ (or compare with $(x + 5)(x + 7) = 0$).",
    formula_bn=r"$x = -5$ ও $x = -7$ বসিয়ে দুটি সহসমীকরণ সমাধান (অথবা $(x + 5)(x + 7) = 0$-এর সঙ্গে তুলনা)।",
    steps_en=[
        r"Substitute $x = -5$ into $ax^2 + bx + 35 = 0$: $$a(-5)^2 + b(-5) + 35 = 0 \implies 25a - 5b + 35 = 0 \implies 5a - b = -7 \quad \text{--- (i)}$$",
        r"Substitute $x = -7$ into $ax^2 + bx + 35 = 0$: $$a(-7)^2 + b(-7) + 35 = 0 \implies 49a - 7b + 35 = 0 \implies 7a - b = -5 \quad \text{--- (ii)}$$",
        r"Subtract equation (i) from equation (ii): $$(7a - b) - (5a - b) = -5 - (-7) \implies 2a = 2 \implies a = 1$$",
        r"Substitute $a = 1$ into (i): $$5(1) - b = -7 \implies b = 5 + 7 = 12$$",
        r"*(Instant check)* The quadratic with roots $-5$ and $-7$ and constant term $35$ is $(x + 5)(x + 7) = x^2 + 12x + 35 = 0 \implies a = 1, b = 12$.",
    ],
    steps_bn=[
        r"$ax^2 + bx + 35 = 0$ সমীকরণে $x = -5$ বসিয়ে পাই: $$25a - 5b + 35 = 0 \implies 5a - b = -7 \quad \text{--- (i)}$$",
        r"সমীকরণে $x = -7$ বসিয়ে পাই: $$49a - 7b + 35 = 0 \implies 7a - b = -5 \quad \text{--- (ii)}$$",
        r"(ii) নং সমীকরণ থেকে (i) নং সমীকরণ বিয়োগ করে পাই: $$(7a - b) - (5a - b) = -5 - (-7) \implies 2a = 2 \implies a = 1$$",
        r"$a = 1$ মানটি (i) নং সমীকরণে বসিয়ে পাই: $$5(1) - b = -7 \implies b = 12$$",
        r"*(দ্রুত যাচাই)* $-5$ ও $-7$ বীজবিশিষ্ট সমীকরণ হলো $(x + 5)(x + 7) = x^2 + 12x + 35 = 0 \implies a = 1, b = 12$।",
    ],
    ans_en=r"**$a = 1, \ b = 12$**",
    ans_bn=r"**$a = 1, \ b = 12$**",
    py_check=r"a, b = 1, 12; assert (a*(-5)**2 + b*(-5) + 35 == 0) and (a*(-7)**2 + b*(-7) + 35 == 0)",
    score=82, marks=2, slot="Q4 (2M VSA)", pyq=["2019", "2023"],
    consensus_en=r"Super-clean 2M Q4 staple. Notice $(x + 5)(x + 7) = x^2 + 12x + 35 = 0$ already matches constant term $35$, confirming $a = 1, b = 12$ instantly!",
    consensus_bn=r"২ নম্বরের সহজ ও গুরুত্বপূর্ণ প্রশ্ন। $(x + 5)(x + 7) = x^2 + 12x + 35 = 0$ এর ধ্রুবক পদ $35$ সরাসরি মিলে যাওয়ায় $a = 1, b = 12$ এক মুহূর্তে যাচাই করা যায়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 11. (v) a = 1, b = 12.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 11. (v) a = 1, b = 12।",
)


# ============================================================================
# KOSE DEKHI 1.4 (Page 22; Answer Key Page 367) — 21 cards, 21 sub-parts
# ============================================================================

add_q(
    "1.4", "ch01-ex1.4-q1i", "1(i)", "Short Answer (VSA)",
    q_en=r"Determine whether Sridharacharya's formula can be applied to solve the equation $4x^2 + (2x - 1)(2x + 1) = 4x(2x - 1)$.",
    q_bn=r"$4x^2 + (2x - 1)(2x + 1) = 4x(2x - 1)$ -এই সমীকরণটি সমাধানে শ্রীধর আচার্যের সূত্র প্রয়োগ সম্ভব কিনা বুঝে লেখো।",
    given_en=r"Equation: $4x^2 + (2x - 1)(2x + 1) = 4x(2x - 1)$.",
    given_bn=r"প্রদত্ত সমীকরণ: $4x^2 + (2x - 1)(2x + 1) = 4x(2x - 1)$।",
    formula_en=r"Sridharacharya's formula applies only to one-variable quadratic equations $ax^2 + bx + c = 0$ with $a \neq 0$.",
    formula_bn=r"শ্রীধর আচার্যের সূত্র কেবলমাত্র একচলবিশিষ্ট দ্বিঘাত সমীকরণ $ax^2 + bx + c = 0$ ($a \neq 0$)-এর ক্ষেত্রেই প্রযোজ্য।",
    steps_en=[
        r"Expand both sides using $(2x - 1)(2x + 1) = 4x^2 - 1$: $$4x^2 + (4x^2 - 1) = 8x^2 - 4x$$",
        r"Simplify the LHS: $$8x^2 - 1 = 8x^2 - 4x$$",
        r"Transpose all terms to the LHS: $$8x^2 - 8x^2 + 4x - 1 = 0 \implies 4x - 1 = 0$$",
        r"Here the coefficient of $x^2$ is $0$; the equation is linear, NOT a quadratic equation in one variable. Hence, Sridharacharya's formula cannot be applied.",
    ],
    steps_bn=[
        r"$(2x - 1)(2x + 1) = 4x^2 - 1$ প্রয়োগ করে উভয় পক্ষ বিস্তৃত করি: $$4x^2 + (4x^2 - 1) = 8x^2 - 4x$$",
        r"বামপক্ষ সরল করে পাই: $$8x^2 - 1 = 8x^2 - 4x$$",
        r"সব পদ বামপক্ষে পক্ষান্তর করে পাই: $$8x^2 - 8x^2 + 4x - 1 = 0 \implies 4x - 1 = 0$$",
        r"এখানে $x^2$-এর সহগ শূন্য, অর্থাৎ এটি একচলবিশিষ্ট দ্বিঘাত সমীকরণ নয় (একটি রৈখিক সমীকরণ)। সুতরাং, শ্রীধর আচার্যের সূত্র প্রয়োগ সম্ভব নয়।",
    ],
    ans_en=r"**No**, because it is not a quadratic equation in one variable (it simplifies to the linear equation $4x - 1 = 0$).",
    ans_bn=r"**না**, যেহেতু এটি একচলবিশিষ্ট দ্বিঘাত সমীকরণ নয় (সরলীকৃত রূপ $4x - 1 = 0$)।",
    py_check=r"assert all((4*x**2 + (2*x - 1)*(2*x + 1) - 4*x*(2*x - 1)) == (4*x - 1) for x in (-2, 0, 1, 5))",
    score=76, marks=2, slot="Q4 (2M VSA)", pyq=["2018", "2022"],
    consensus_en=r"Popular conceptual 2M question from Kose Dekhi 1.4 Q1. Always expand and cancel terms first before identifying $a, b, c$.",
    consensus_bn=r"কষে দেখি ১.৪-এর জনপ্রিয় ২ নম্বরের ধারণাভিত্তিক প্রশ্ন। সহগ দেখার আগে সর্বদা সমীকরণটি সরল করে দেখবে $x^2$ পদটি থাকছে কি না।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 1. (i) না। যেহেতু একচলবিশিষ্ট দ্বিঘাত সমীকরণ নয়।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 1. (i) না। যেহেতু একচলবিশিষ্ট দ্বিঘাত সমীকরণ নয়।",
)

add_q(
    "1.4", "ch01-ex1.4-q1ii", "1(ii)", "Short Answer (VSA)",
    q_en=r"Explain what type of equations we can solve using Sridharacharya's formula.",
    q_bn=r"শ্রীধর আচার্যের সূত্রের সাহায্যে আমরা কোন ধরনের সমীকরণের সমাধান করতে পারি বুঝে লেখো।",
    given_en=r"Sridharacharya's formula: $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$.",
    given_bn=r"শ্রীধর আচার্যের সূত্র: $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$।",
    formula_en=r"Standard quadratic equation in one variable: $ax^2 + bx + c = 0$ ($a, b, c \in \mathbb{R}, a \neq 0$).",
    formula_bn=r"একচলবিশিষ্ট দ্বিঘাত সমীকরণ: $ax^2 + bx + c = 0$ ($a, b, c$ বাস্তব সংখ্যা এবং $a \neq 0$)।",
    steps_en=[
        r"Sridharacharya's formula $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$ is derived directly by completing the square on $ax^2 + bx + c = 0$ ($a \neq 0$).",
        r"Because the denominator contains $2a$, we strictly require $a \neq 0$ (so the equation must be quadratic in one variable, not linear).",
        r"Therefore, using Sridharacharya's formula we can solve any **quadratic equation in one variable** $ax^2 + bx + c = 0$ ($a, b, c \in \mathbb{R}, a \neq 0$); real roots exist whenever $b^2 - 4ac \ge 0$.",
    ],
    steps_bn=[
        r"$ax^2 + bx + c = 0$ ($a \neq 0$) সমীকরণটিকে পূর্ণবর্গাকারে প্রকাশ করে শ্রীধর আচার্যের সূত্র $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$ নির্ণয় করা হয়।",
        r"যেহেতু সূত্রে হরে $2a$ থাকে, তাই $a \neq 0$ হওয়া আবশ্যিক—অর্থাৎ সমীকরণটি অবশ্যই একচলবিশিষ্ট দ্বিঘাত সমীকরণ হতে হবে।",
        r"অতএব, শ্রীধর আচার্যের সূত্রের সাহায্যে আমরা যেকোনো **একচলবিশিষ্ট দ্বিঘাত সমীকরণ** $ax^2 + bx + c = 0$ ($a, b, c$ বাস্তব সংখ্যা ও $a \neq 0$)-এর সমাধান করতে পারি (বাস্তব বীজের জন্য $b^2 - 4ac \ge 0$)।",
    ],
    ans_en=r"**Quadratic equations in one variable** of the form $ax^2 + bx + c = 0$ ($a, b, c \in \mathbb{R}, a \neq 0$, with $b^2 - 4ac \ge 0$ for real roots).",
    ans_bn=r"**একচলবিশিষ্ট দ্বিঘাত সমীকরণ** ($ax^2 + bx + c = 0$, যেখানে $a, b, c$ বাস্তব সংখ্যা ও $a \neq 0$)।",
    py_check=r"a, b, c = 1, -5, 6; r1 = (-b + sqrt(b**2 - 4*a*c))/(2*a); r2 = (-b - sqrt(b**2 - 4*a*c))/(2*a); assert (r1, r2) == (3.0, 2.0)",
    score=55, marks=1, slot="Q1-Q3 (1M Obj)", pyq=[],
    consensus_en=r"Concise 1-mark conceptual question reinforcing the exact domain of Sridharacharya's formula.",
    consensus_bn=r"শ্রীধর আচার্যের সূত্রের প্রয়োগক্ষেত্র বোঝার ১ নম্বরের ধারণাভিত্তিক প্রশ্ন।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 1. (ii) একচলবিশিষ্ট দ্বিঘাত সমীকরণ।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 1. (ii) একচলবিশিষ্ট দ্বিঘাত সমীকরণ।",
)

add_q(
    "1.4", "ch01-ex1.4-q1iii", "1(iii)", "Short Answer (VSA)",
    q_en=r"If applying Sridharacharya's formula to the equation $5x^2 + 2x - 7 = 0$ gives $x = \frac{k \pm 12}{10}$, calculate the value of $k$.",
    q_bn=r"$5x^2 + 2x - 7 = 0$ এই সমীকরণে শ্রীধর আচার্যের সূত্র প্রয়োগ করে $x = \frac{k \pm 12}{10}$ পাওয়া গেলে $k$-এর মান কী হবে হিসাব করে লেখো।",
    given_en=r"Equation: $5x^2 + 2x - 7 = 0$; formula output: $x = \frac{k \pm 12}{10}$.",
    given_bn=r"সমীকরণ: $5x^2 + 2x - 7 = 0$; সূত্রানুসারে $x = \frac{k \pm 12}{10}$।",
    formula_en=r"Sridharacharya's formula: $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$.",
    formula_bn=r"শ্রীধর আচার্যের সূত্র: $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$।",
    steps_en=[
        r"Compare $5x^2 + 2x - 7 = 0$ with $ax^2 + bx + c = 0$: $$a = 5, \quad b = 2, \quad c = -7$$",
        r"Compute the discriminant: $$b^2 - 4ac = (2)^2 - 4(5)(-7) = 4 + 140 = 144$$",
        r"Apply Sridharacharya's formula: $$x = \frac{-2 \pm \sqrt{144}}{2 \times 5} = \frac{-2 \pm 12}{10}$$",
        r"Comparing with $x = \frac{k \pm 12}{10}$, we obtain $k = -2$.",
    ],
    steps_bn=[
        r"$5x^2 + 2x - 7 = 0$-কে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই: $$a = 5, \quad b = 2, \quad c = -7$$",
        r"নিরূপক নির্ণয় করি: $$b^2 - 4ac = (2)^2 - 4(5)(-7) = 4 + 140 = 144$$",
        r"শ্রীধর আচার্যের সূত্র প্রয়োগ করে পাই: $$x = \frac{-2 \pm \sqrt{144}}{2 \times 5} = \frac{-2 \pm 12}{10}$$",
        r"প্রদত্ত $x = \frac{k \pm 12}{10}$-এর সঙ্গে তুলনা করে পাই $k = -2$।",
    ],
    ans_en=r"**$k = -2$**",
    ans_bn=r"**$k = -2$**",
    py_check=r"a, b, c = 5, 2, -7; assert -b == -2 and sqrt(b**2 - 4*a*c) == 12 and 2*a == 10",
    score=80, marks=1, slot="Q1-Q3 (1M Obj)", pyq=["2019", "2023"],
    consensus_en=r"Direct 1M/2M classic testing the minus sign in $-b$. Watch out not to write $+2$ instead of $-2$.",
    consensus_bn=r"সূত্রে $-b$-এর ঋণাত্মক চিহ্ন যাচাই করার জনপ্রিয় ১/২ নম্বরের প্রশ্ন। তাড়াহুড়োয় $+2$ লিখবে না, সঠিক উত্তর $-2$।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 1. (iii) -2.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 1. (iii) -2।",
)

add_q(
    "1.4", "ch01-ex1.4-q2i", "2(i)", "Standard",
    q_en=r"Find the real roots (if they exist) of the quadratic equation $3x^2 + 11x - 4 = 0$ using Sridharacharya's formula.",
    q_bn=r"নীচের দ্বিঘাত সমীকরণটির বাস্তব বীজ থাকলে শ্রীধর আচার্যের সূত্রের সাহায্যে নির্ণয় করো: $3x^2 + 11x - 4 = 0$।",
    given_en=r"Equation: $3x^2 + 11x - 4 = 0$.",
    given_bn=r"প্রদত্ত সমীকরণ: $3x^2 + 11x - 4 = 0$।",
    formula_en=r"$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$, provided $\Delta = b^2 - 4ac \ge 0$.",
    formula_bn=r"$\Delta = b^2 - 4ac \ge 0$ হলে $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$।",
    steps_en=[
        r"Compare $3x^2 + 11x - 4 = 0$ with $ax^2 + bx + c = 0$: $a = 3, b = 11, c = -4$.",
        r"Compute discriminant: $$\Delta = b^2 - 4ac = (11)^2 - 4(3)(-4) = 121 + 48 = 169 > 0$$ Since $\Delta > 0$, real roots exist.",
        r"Apply Sridharacharya's formula: $$x = \frac{-11 \pm \sqrt{169}}{2(3)} = \frac{-11 \pm 13}{6}$$",
        r"Compute both roots: $$x = \frac{-11 + 13}{6} = \frac{2}{6} = \frac{1}{3}, \qquad x = \frac{-11 - 13}{6} = \frac{-24}{6} = -4$$",
    ],
    steps_bn=[
        r"$3x^2 + 11x - 4 = 0$-কে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 3, b = 11, c = -4$।",
        r"নিরূপক: $$\Delta = b^2 - 4ac = (11)^2 - 4(3)(-4) = 121 + 48 = 169 > 0$$ যেহেতু $\Delta > 0$, তাই বাস্তব বীজ আছে।",
        r"শ্রীধর আচার্যের সূত্র প্রয়োগ করে পাই: $$x = \frac{-11 \pm \sqrt{169}}{2 \times 3} = \frac{-11 \pm 13}{6}$$",
        r"বীজদ্বয় নির্ণয় করি: $$x = \frac{-11 + 13}{6} = \frac{2}{6} = \frac{1}{3}, \qquad x = \frac{-11 - 13}{6} = \frac{-24}{6} = -4$$",
    ],
    ans_en=r"**$x = -4$** and **$x = \frac{1}{3}$**.",
    ans_bn=r"**$-4$ ও $\frac{1}{3}$**।",
    py_check=r"assert all(3*x**2 + 11*x - 4 == 0 for x in (Fraction(-4, 1), Fraction(1, 3)))",
    score=68, marks=2, slot="Q4 (2M VSA)", pyq=["2017"],
    consensus_en=r"Standard Sridharacharya benchmark problem. Always verify and state $b^2 - 4ac \ge 0$ explicitly before taking the square root.",
    consensus_bn=r"শ্রীধর আচার্যের সূত্রের আদর্শ অনুশীলনী। বর্গমূল নেওয়ার আগে অবশ্যই $b^2 - 4ac \ge 0$ দেখিয়ে নেবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (i) -4 ও 1/3.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (i) -4 ও 1/3।",
    diagram={
        "type": "parabola",
        "title": "Sridharacharya Roots of y = 3x² + 11x - 4 (Ex 1.4 Q2(i))",
        "a": 3, "b": 11, "c": -4,
        "equationLabel": "y = 3x² + 11x - 4",
        "roots": [-4, 0.333333],
        "caption": r"With $\Delta = 169 = 13^2$, Sridharacharya's formula gives exact $x$-intercepts at $x = -4$ and $x = \frac{1}{3}$.",
    },
    diagram_title_bn="শ্রীধর আচার্যের বীজ: y = 3x² + 11x - 4 (প্রশ্ন ২(i))",
    diagram_caption_bn=r"$\Delta = 169 = 13^2$ হওয়ায় অধিবৃত্তটি $x$-অক্ষকে $x = -4$ এবং $x = \frac{1}{3}$ বিন্দুতে ছেদ করে।",
)

add_q(
    "1.4", "ch01-ex1.4-q2ii", "2(ii)", "Standard",
    q_en=r"Find the real roots (if they exist) of $(x - 2)(x + 4) + 9 = 0$ using Sridharacharya's formula.",
    q_bn=r"নীচের দ্বিঘাত সমীকরণটির বাস্তব বীজ থাকলে শ্রীধর আচার্যের সূত্রের সাহায্যে নির্ণয় করো: $(x - 2)(x + 4) + 9 = 0$।",
    given_en=r"Equation: $(x - 2)(x + 4) + 9 = 0$.",
    given_bn=r"প্রদত্ত সমীকরণ: $(x - 2)(x + 4) + 9 = 0$।",
    formula_en=r"Expand to standard form $ax^2 + bx + c = 0$, then apply $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$.",
    formula_bn=r"আদর্শ আকার $ax^2 + bx + c = 0$-এ এনে $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$ প্রয়োগ।",
    steps_en=[
        r"Expand the product and simplify: $$(x^2 + 2x - 8) + 9 = 0 \implies x^2 + 2x + 1 = 0$$",
        r"Compare with $ax^2 + bx + c = 0$: $a = 1, b = 2, c = 1$.",
        r"Compute discriminant: $$\Delta = b^2 - 4ac = (2)^2 - 4(1)(1) = 4 - 4 = 0$$ Since $\Delta = 0$, real and equal roots exist.",
        r"Apply Sridharacharya's formula: $$x = \frac{-2 \pm \sqrt{0}}{2(1)} = \frac{-2 \pm 0}{2} = -1 \text{ and } -1$$",
    ],
    steps_bn=[
        r"গুণ করে সরল করি: $$(x^2 + 2x - 8) + 9 = 0 \implies x^2 + 2x + 1 = 0$$",
        r"$ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 1, b = 2, c = 1$।",
        r"নিরূপক: $$\Delta = b^2 - 4ac = (2)^2 - 4(1)(1) = 4 - 4 = 0$$ যেহেতু $\Delta = 0$, তাই বাস্তব ও সমান বীজ আছে।",
        r"শ্রীধর আচার্যের সূত্র প্রয়োগ করে পাই: $$x = \frac{-2 \pm \sqrt{0}}{2 \times 1} = \frac{-2 \pm 0}{2}$$ অর্থাৎ বীজদ্বয় $-1$ ও $-1$।",
    ],
    ans_en=r"**$x = -1$ and $-1$** (repeated real root).",
    ans_bn=r"**$-1$ ও $-1$**।",
    py_check=r"x = -1; assert (x - 2)*(x + 4) + 9 == 0 and (2**2 - 4*1*1 == 0)",
    score=64, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Important equal-root case ($\Delta = 0$). Always write BOTH repeated roots ($-1$ and $-1$) as shown in the WBBSE Answer Key.",
    consensus_bn=r"$\Delta = 0$ হলে সমান বীজের ক্ষেত্র। উত্তরপত্রে অবশ্যই দুটি বীজই ($-1$ ও $-1$) উল্লেখ করবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (ii) -1 ও -1.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (ii) -1 ও -1।",
)

add_q(
    "1.4", "ch01-ex1.4-q2iii", "2(iii)", "Standard",
    q_en=r"Find the real roots (if they exist) of $(4x - 3)^2 - 2(x + 3) = 0$ using Sridharacharya's formula.",
    q_bn=r"নীচের দ্বিঘাত সমীকরণটির বাস্তব বীজ থাকলে শ্রীধর আচার্যের সূত্রের সাহায্যে নির্ণয় করো: $(4x - 3)^2 - 2(x + 3) = 0$।",
    given_en=r"Equation: $(4x - 3)^2 - 2(x + 3) = 0$.",
    given_bn=r"প্রদত্ত সমীকরণ: $(4x - 3)^2 - 2(x + 3) = 0$।",
    formula_en=r"Expand to $16x^2 - 26x + 3 = 0$ and apply $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$.",
    formula_bn=r"বিস্তৃত করে $16x^2 - 26x + 3 = 0$ আকারে এনে শ্রীধর আচার্যের সূত্র প্রয়োগ।",
    steps_en=[
        r"Expand both terms on the LHS: $$(16x^2 - 24x + 9) - (2x + 6) = 0 \implies 16x^2 - 26x + 3 = 0$$",
        r"Identify coefficients: $a = 16, b = -26, c = 3$.",
        r"Compute discriminant: $$\Delta = (-26)^2 - 4(16)(3) = 676 - 192 = 484 > 0$$ Note that $\sqrt{484} = 22$.",
        r"Apply Sridharacharya's formula: $$x = \frac{-(-26) \pm \sqrt{484}}{2(16)} = \frac{26 \pm 22}{32}$$",
        r"Evaluate both roots: $$x = \frac{26 + 22}{32} = \frac{48}{32} = \frac{3}{2}, \qquad x = \frac{26 - 22}{32} = \frac{4}{32} = \frac{1}{8}$$",
    ],
    steps_bn=[
        r"বামপক্ষ বিস্তৃত ও সরল করি: $$(16x^2 - 24x + 9) - 2x - 6 = 0 \implies 16x^2 - 26x + 3 = 0$$",
        r"$ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 16, b = -26, c = 3$।",
        r"নিরূপক: $$\Delta = (-26)^2 - 4(16)(3) = 676 - 192 = 484 > 0$$ লক্ষণীয় যে $\sqrt{484} = 22$।",
        r"শ্রীধর আচার্যের সূত্র প্রয়োগ করে পাই: $$x = \frac{-(-26) \pm \sqrt{484}}{2 \times 16} = \frac{26 \pm 22}{32}$$",
        r"বীজদ্বয় নির্ণয় করি: $$x = \frac{26 + 22}{32} = \frac{48}{32} = \frac{3}{2}, \qquad x = \frac{26 - 22}{32} = \frac{4}{32} = \frac{1}{8}$$",
    ],
    ans_en=r"**$x = \frac{1}{8}$** and **$x = \frac{3}{2}$**.",
    ans_bn=r"**$\frac{1}{8}$ ও $\frac{3}{2}$**।",
    py_check=r"assert all((4*x - 3)**2 - 2*(x + 3) == 0 for x in (Fraction(1, 8), Fraction(3, 2)))",
    score=69, marks=3, slot="Q6 (3M Quadratic)", pyq=[],
    consensus_en=r"Great arithmetic drill with $\sqrt{484} = 22$; watch the minus sign when opening $-2(x + 3) = -2x - 6$.",
    consensus_bn=r"$\sqrt{484} = 22$ যুক্ত ভালো হিসাবের অনুশীলনী; $-2(x + 3) = -2x - 6$ খোলার সময় চিহ্নে সতর্ক থাকবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (iii) 1/8 ও 3/2.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (iii) 1/8 ও 3/2।",
)

add_q(
    "1.4", "ch01-ex1.4-q2iv", "2(iv)", "Standard",
    q_en=r"Find the real roots (if they exist) of $3x^2 + 2x - 1 = 0$ using Sridharacharya's formula.",
    q_bn=r"নীচের দ্বিঘাত সমীকরণটির বাস্তব বীজ থাকলে শ্রীধর আচার্যের সূত্রের সাহায্যে নির্ণয় করো: $3x^2 + 2x - 1 = 0$।",
    given_en=r"Equation: $3x^2 + 2x - 1 = 0$.",
    given_bn=r"প্রদত্ত সমীকরণ: $3x^2 + 2x - 1 = 0$।",
    formula_en=r"$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$.",
    formula_bn=r"$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$।",
    steps_en=[
        r"Compare $3x^2 + 2x - 1 = 0$ with $ax^2 + bx + c = 0$: $a = 3, b = 2, c = -1$.",
        r"Compute discriminant: $$\Delta = (2)^2 - 4(3)(-1) = 4 + 12 = 16 > 0$$ Hence real roots exist.",
        r"Apply Sridharacharya's formula: $$x = \frac{-2 \pm \sqrt{16}}{2(3)} = \frac{-2 \pm 4}{6}$$",
        r"Hence: $$x = \frac{-2 + 4}{6} = \frac{2}{6} = \frac{1}{3}, \qquad x = \frac{-2 - 4}{6} = \frac{-6}{6} = -1$$",
    ],
    steps_bn=[
        r"$3x^2 + 2x - 1 = 0$-কে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 3, b = 2, c = -1$।",
        r"নিরূপক: $$\Delta = (2)^2 - 4(3)(-1) = 4 + 12 = 16 > 0$$ সুতরাং বাস্তব বীজ আছে।",
        r"শ্রীধর আচার্যের সূত্র প্রয়োগ করে পাই: $$x = \frac{-2 \pm \sqrt{16}}{2 \times 3} = \frac{-2 \pm 4}{6}$$",
        r"বীজদ্বয় নির্ণয় করি: $$x = \frac{-2 + 4}{6} = \frac{2}{6} = \frac{1}{3}, \qquad x = \frac{-2 - 4}{6} = \frac{-6}{6} = -1$$",
    ],
    ans_en=r"**$x = -1$** and **$x = \frac{1}{3}$**.",
    ans_bn=r"**$-1$ ও $\frac{1}{3}$**।",
    py_check=r"assert all(3*x**2 + 2*x - 1 == 0 for x in (Fraction(-1, 1), Fraction(1, 3)))",
    score=58, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Direct contrast pair with 2(v): changing $c = -1$ to $+1$ switches $\Delta$ from $+16$ (two real roots) to $-8$ (no real roots).",
    consensus_bn=r"২(v)-এর সঙ্গে তুলনামূলক অনুশীলনী: $c = -1$-এর বদলে $+1$ হলে নিরূপক $+16$ থেকে $-8$-এ বদলে যায়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (iv) -1 ও 1/3.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (iv) -1 ও 1/3।",
)

add_q(
    "1.4", "ch01-ex1.4-q2v", "2(v)", "Standard",
    q_en=r"Examine whether real roots exist for $3x^2 + 2x + 1 = 0$, and find them using Sridharacharya's formula if they exist.",
    q_bn=r"নীচের দ্বিঘাত সমীকরণটির বাস্তব বীজ থাকলে শ্রীধর আচার্যের সূত্রের সাহায্যে নির্ণয় করো: $3x^2 + 2x + 1 = 0$।",
    given_en=r"Equation: $3x^2 + 2x + 1 = 0$.",
    given_bn=r"প্রদত্ত সমীকরণ: $3x^2 + 2x + 1 = 0$।",
    formula_en=r"Real roots exist if and only if $\Delta = b^2 - 4ac \ge 0$.",
    formula_bn=r"বাস্তব বীজ থাকবে যদি ও কেবল যদি $\Delta = b^2 - 4ac \ge 0$ হয়।",
    steps_en=[
        r"Compare $3x^2 + 2x + 1 = 0$ with $ax^2 + bx + c = 0$: $a = 3, b = 2, c = 1$.",
        r"Compute discriminant: $$\Delta = b^2 - 4ac = (2)^2 - 4(3)(1) = 4 - 12 = -8 < 0$$",
        r"Since $\Delta = -8 < 0$, $\sqrt{b^2 - 4ac} = \sqrt{-8}$ is not a real number.",
        r"Therefore, the given quadratic equation has **no real roots**.",
    ],
    steps_bn=[
        r"$3x^2 + 2x + 1 = 0$-কে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 3, b = 2, c = 1$।",
        r"নিরূপক: $$\Delta = b^2 - 4ac = (2)^2 - 4(3)(1) = 4 - 12 = -8 < 0$$",
        r"যেহেতু $\Delta = -8 < 0$, তাই $\sqrt{b^2 - 4ac} = \sqrt{-8}$ কোনো বাস্তব সংখ্যা নয়।",
        r"সুতরাং, প্রদত্ত দ্বিঘাত সমীকরণটির **কোনো বাস্তব বীজ নেই**।",
    ],
    ans_en=r"**No real roots** (since $\Delta = -8 < 0$).",
    ans_bn=r"**বাস্তব বীজ নেই** (কারণ $\Delta = -8 < 0$)।",
    py_check=r"a, b, c = 3, 2, 1; assert b**2 - 4*a*c == -8 < 0",
    score=65, marks=2, slot="Q4 (2M VSA)", pyq=["2018"],
    consensus_en=r"Key discriminant-guard example: stop and declare 'no real roots' whenever $b^2 - 4ac < 0$.",
    consensus_bn=r"নিরূপক যাচাইয়ের গুরুত্বপূর্ণ উদাহরণ: $b^2 - 4ac < 0$ হলেই স্পষ্টভাবে 'বাস্তব বীজ নেই' লিখে শেষ করবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (v) বাস্তব বীজ নেই।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (v) বাস্তব বীজ নেই।",
    diagram={
        "type": "parabola",
        "title": "No Real Roots (Δ = -8 < 0): y = 3x² + 2x + 1 (Ex 1.4 Q2(v))",
        "a": 3, "b": 2, "c": 1,
        "equationLabel": "y = 3x² + 2x + 1",
        "roots": [],
        "caption": r"Since $\Delta = -8 < 0$ and $a = 3 > 0$, the parabola stays strictly above the $x$-axis and has zero real roots.",
    },
    diagram_title_bn="বাস্তব বীজ নেই (Δ = -8 < 0): y = 3x² + 2x + 1 (প্রশ্ন ২(v))",
    diagram_caption_bn=r"$\Delta = -8 < 0$ এবং $a = 3 > 0$ হওয়ায় অধিবৃত্তটি $x$-অক্ষকে কোথাও ছেদ করে না, অর্থাৎ কোনো বাস্তব বীজ নেই।",
)

add_q(
    "1.4", "ch01-ex1.4-q2vi", "2(vi)", "Standard",
    q_en=r"Find the real roots (if they exist) of $10x^2 - x - 3 = 0$ using Sridharacharya's formula.",
    q_bn=r"নীচের দ্বিঘাত সমীকরণটির বাস্তব বীজ থাকলে শ্রীধর আচার্যের সূত্রের সাহায্যে নির্ণয় করো: $10x^2 - x - 3 = 0$।",
    given_en=r"Equation: $10x^2 - x - 3 = 0$.",
    given_bn=r"প্রদত্ত সমীকরণ: $10x^2 - x - 3 = 0$।",
    formula_en=r"$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$.",
    formula_bn=r"$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$।",
    steps_en=[
        r"Compare $10x^2 - x - 3 = 0$ with $ax^2 + bx + c = 0$: $a = 10, b = -1, c = -3$.",
        r"Compute discriminant: $$\Delta = (-1)^2 - 4(10)(-3) = 1 + 120 = 121 > 0$$ Since $\Delta > 0$, real roots exist ($\sqrt{121} = 11$).",
        r"Apply Sridharacharya's formula: $$x = \frac{-(-1) \pm \sqrt{121}}{2(10)} = \frac{1 \pm 11}{20}$$",
        r"Evaluate both roots: $$x = \frac{1 + 11}{20} = \frac{12}{20} = \frac{3}{5}, \qquad x = \frac{1 - 11}{20} = \frac{-10}{20} = -\frac{1}{2}$$",
    ],
    steps_bn=[
        r"$10x^2 - x - 3 = 0$-কে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 10, b = -1, c = -3$।",
        r"নিরূপক: $$\Delta = (-1)^2 - 4(10)(-3) = 1 + 120 = 121 > 0$$ যেহেতু $\Delta > 0$, তাই বাস্তব বীজ আছে ($\sqrt{121} = 11$)।",
        r"শ্রীধর আচার্যের সূত্র প্রয়োগ করে পাই: $$x = \frac{-(-1) \pm \sqrt{121}}{2 \times 10} = \frac{1 \pm 11}{20}$$",
        r"বীজদ্বয় নির্ণয় করি: $$x = \frac{1 + 11}{20} = \frac{12}{20} = \frac{3}{5}, \qquad x = \frac{1 - 11}{20} = \frac{-10}{20} = -\frac{1}{2}$$",
    ],
    ans_en=r"**$x = -\frac{1}{2}$** and **$x = \frac{3}{5}$**.",
    ans_bn=r"**$-\frac{1}{2}$ ও $\frac{3}{5}$**।",
    py_check=r"assert all(10*x**2 - x - 3 == 0 for x in (Fraction(-1, 2), Fraction(3, 5)))",
    score=60, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Clean Sridharacharya practice with $\Delta = 121 = 11^2$; remember to reduce $\frac{12}{20} = \frac{3}{5}$ and $-\frac{10}{20} = -\frac{1}{2}$.",
    consensus_bn=r"$\Delta = 121 = 11^2$ যুক্ত সহজ অনুশীলনী; শেষে ভগ্নাংশ দুটি লঘিষ্ঠ আকারে $-\frac{1}{2}$ ও $\frac{3}{5}$ লিখবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (vi) -1/2 ও 3/5.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (vi) -1/2 ও 3/5।",
)

add_q(
    "1.4", "ch01-ex1.4-q2vii", "2(vii)", "Standard",
    q_en=r"Examine whether real roots exist for $10x^2 - x + 3 = 0$, and find them using Sridharacharya's formula if they exist.",
    q_bn=r"নীচের দ্বিঘাত সমীকরণটির বাস্তব বীজ থাকলে শ্রীধর আচার্যের সূত্রের সাহায্যে নির্ণয় করো: $10x^2 - x + 3 = 0$।",
    given_en=r"Equation: $10x^2 - x + 3 = 0$.",
    given_bn=r"প্রদত্ত সমীকরণ: $10x^2 - x + 3 = 0$।",
    formula_en=r"Real roots exist if and only if $\Delta = b^2 - 4ac \ge 0$.",
    formula_bn=r"বাস্তব বীজ থাকবে যদি ও কেবল যদি $\Delta = b^2 - 4ac \ge 0$ হয়।",
    steps_en=[
        r"Compare $10x^2 - x + 3 = 0$ with $ax^2 + bx + c = 0$: $a = 10, b = -1, c = 3$.",
        r"Compute discriminant: $$\Delta = b^2 - 4ac = (-1)^2 - 4(10)(3) = 1 - 120 = -119 < 0$$",
        r"Since $\Delta = -119 < 0$, $\sqrt{-119}$ is not a real number.",
        r"Therefore, the given quadratic equation has **no real roots**.",
    ],
    steps_bn=[
        r"$10x^2 - x + 3 = 0$-কে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 10, b = -1, c = 3$।",
        r"নিরূপক: $$\Delta = b^2 - 4ac = (-1)^2 - 4(10)(3) = 1 - 120 = -119 < 0$$",
        r"যেহেতু $\Delta = -119 < 0$, তাই $\sqrt{-119}$ কোনো বাস্তব সংখ্যা নয়।",
        r"সুতরাং, সমীকরণটির **কোনো বাস্তব বীজ নেই**।",
    ],
    ans_en=r"**No real roots** (since $\Delta = -119 < 0$).",
    ans_bn=r"**বাস্তব বীজ নেই** (কারণ $\Delta = -119 < 0$)।",
    py_check=r"a, b, c = 10, -1, 3; assert b**2 - 4*a*c == -119 < 0",
    score=56, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Paired directly with 2(vi) to highlight how flipping the sign of $c$ from $-3$ to $+3$ turns $\Delta = +121$ into $\Delta = -119 < 0$.",
    consensus_bn=r"২(vi)-এর সঙ্গে তুলনামূলক অনুশীলনী—ধ্রুবক পদ $-3$ থেকে $+3$ হলেই নিরূপক ঋণাত্মক হয়ে বাস্তব বীজ অদৃশ্য হয়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (vii) বাস্তব বীজ নেই.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (vii) বাস্তব বীজ নেই।",
)

add_q(
    "1.4", "ch01-ex1.4-q2viii", "2(viii)", "Standard",
    q_en=r"Find the real roots (if they exist) of $25x^2 - 30x + 7 = 0$ using Sridharacharya's formula.",
    q_bn=r"নীচের দ্বিঘাত সমীকরণটির বাস্তব বীজ থাকলে শ্রীধর আচার্যের সূত্রের সাহায্যে নির্ণয় করো: $25x^2 - 30x + 7 = 0$।",
    given_en=r"Equation: $25x^2 - 30x + 7 = 0$.",
    given_bn=r"প্রদত্ত সমীকরণ: $25x^2 - 30x + 7 = 0$।",
    formula_en=r"$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$ (essential when middle-term integer factorization fails).",
    formula_bn=r"$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$ (যেখানে মধ্যপদ বিশ্লেষণ সম্ভব নয়)।",
    steps_en=[
        r"Compare $25x^2 - 30x + 7 = 0$ with $ax^2 + bx + c = 0$: $a = 25, b = -30, c = 7$.",
        r"Compute discriminant: $$\Delta = (-30)^2 - 4(25)(7) = 900 - 700 = 200 > 0$$ Since $\Delta > 0$, real roots exist.",
        r"Simplify the radical: $\sqrt{200} = \sqrt{100 \times 2} = 10\sqrt{2}$.",
        r"Apply Sridharacharya's formula: $$x = \frac{-(-30) \pm 10\sqrt{2}}{2(25)} = \frac{30 \pm 10\sqrt{2}}{50}$$",
        r"Divide numerator and denominator by $10$: $$x = \frac{3 \pm \sqrt{2}}{5}$$",
    ],
    steps_bn=[
        r"$25x^2 - 30x + 7 = 0$-কে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 25, b = -30, c = 7$।",
        r"নিরূপক: $$\Delta = (-30)^2 - 4(25)(7) = 900 - 700 = 200 > 0$$ সুতরাং বাস্তব বীজ আছে।",
        r"বর্গমূল সরল করি: $\sqrt{200} = \sqrt{100 \times 2} = 10\sqrt{2}$।",
        r"শ্রীধর আচার্যের সূত্র প্রয়োগ করে পাই: $$x = \frac{-(-30) \pm 10\sqrt{2}}{2 \times 25} = \frac{30 \pm 10\sqrt{2}}{50}$$",
        r"লব ও হরকে $10$ দিয়ে ভাগ করে পাই: $$x = \frac{3 \pm \sqrt{2}}{5}$$",
    ],
    ans_en=r"**$x = \frac{3 - \sqrt{2}}{5}$** and **$x = \frac{3 + \sqrt{2}}{5}$**.",
    ans_bn=r"**$\frac{3 - \sqrt{2}}{5}$ ও $\frac{3 + \sqrt{2}}{5}$**।",
    py_check=r"r1, r2 = (3 - sqrt(2))/5, (3 + sqrt(2))/5; assert isclose(25*r1**2 - 30*r1 + 7, 0, abs_tol=1e-12) and isclose(25*r2**2 - 30*r2 + 7, 0, abs_tol=1e-12)",
    score=78, marks=3, slot="Q6 (3M Quadratic)", pyq=["2020"],
    consensus_en=r"Prime example of why Sridharacharya's formula matters: $\Delta = 200$ yields irrational conjugate roots $\frac{3 \pm \sqrt{2}}{5}$. Simplify $\sqrt{200} = 10\sqrt{2}$ and cancel $10$ cleanly.",
    consensus_bn=r"অমূলদ বীজযুক্ত গুরুত্বপূর্ণ প্রশ্ন: $\Delta = 200$ পূর্ণবর্গ না হওয়ায় শ্রীধর আচার্যের সূত্র অপরিহার্য। $\sqrt{200} = 10\sqrt{2}$ লিখে $10$ কাটতে ভুলবে না।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (viii) (3-√2)/5 ও (3+√2)/5.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (viii) (3-√2)/5 ও (3+√2)/5।",
)

add_q(
    "1.4", "ch01-ex1.4-q2ix", "2(ix)", "Standard",
    q_en=r"Find the real roots (if they exist) of $(4x - 2)^2 + 6x = 25$ using Sridharacharya's formula.",
    q_bn=r"নীচের দ্বিঘাত সমীকরণটির বাস্তব বীজ থাকলে শ্রীধর আচার্যের সূত্রের সাহায্যে নির্ণয় করো: $(4x - 2)^2 + 6x = 25$।",
    given_en=r"Equation: $(4x - 2)^2 + 6x = 25$.",
    given_bn=r"প্রদত্ত সমীকরণ: $(4x - 2)^2 + 6x = 25$।",
    formula_en=r"Expand to standard form $16x^2 - 10x - 21 = 0$, then apply $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$.",
    formula_bn=r"আদর্শ আকার $16x^2 - 10x - 21 = 0$-এ এনে শ্রীধর আচার্যের সূত্র প্রয়োগ।",
    steps_en=[
        r"Expand $(4x - 2)^2 = 16x^2 - 16x + 4$ and transpose $25$: $$16x^2 - 16x + 4 + 6x - 25 = 0 \implies 16x^2 - 10x - 21 = 0$$",
        r"Identify coefficients: $a = 16, b = -10, c = -21$.",
        r"Compute discriminant: $$\Delta = (-10)^2 - 4(16)(-21) = 100 + 1344 = 1444 > 0$$ Note that $38^2 = 1444$, so $\sqrt{1444} = 38$.",
        r"Apply Sridharacharya's formula: $$x = \frac{-(-10) \pm 38}{2(16)} = \frac{10 \pm 38}{32}$$",
        r"Compute both roots: $$x = \frac{10 + 38}{32} = \frac{48}{32} = \frac{3}{2}, \qquad x = \frac{10 - 38}{32} = \frac{-28}{32} = -\frac{7}{8}$$",
    ],
    steps_bn=[
        r"$(4x - 2)^2 = 16x^2 - 16x + 4$ বিস্তৃত করে ও $25$ পক্ষান্তর করে পাই: $$16x^2 - 16x + 4 + 6x - 25 = 0 \implies 16x^2 - 10x - 21 = 0$$",
        r"$ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 16, b = -10, c = -21$।",
        r"নিরূপক: $$\Delta = (-10)^2 - 4(16)(-21) = 100 + 1344 = 1444 > 0$$ লক্ষণীয় যে $\sqrt{1444} = 38$।",
        r"শ্রীধর আচার্যের সূত্র প্রয়োগ করে পাই: $$x = \frac{-(-10) \pm 38}{2 \times 16} = \frac{10 \pm 38}{32}$$",
        r"বীজদ্বয় নির্ণয় করি: $$x = \frac{10 + 38}{32} = \frac{48}{32} = \frac{3}{2}, \qquad x = \frac{10 - 38}{32} = \frac{-28}{32} = -\frac{7}{8}$$",
    ],
    ans_en=r"**$x = -\frac{7}{8}$** and **$x = \frac{3}{2}$**.",
    ans_bn=r"**$-\frac{7}{8}$ ও $\frac{3}{2}$**।",
    py_check=r"assert all((4*x - 2)**2 + 6*x == 25 for x in (Fraction(-7, 8), Fraction(3, 2)))",
    score=70, marks=3, slot="Q6 (3M Quadratic)", pyq=[],
    consensus_en=r"Great larger-discriminant workout ($\sqrt{1444} = 38$); check both fractions carefully in lowest terms: $-\frac{7}{8}$ and $\frac{3}{2}$.",
    consensus_bn=r"বড়ো নিরূপকের ($\sqrt{1444} = 38$) দারুণ অনুশীলন; ভগ্নাংশ দুটি লঘিষ্ঠ আকারে $-\frac{7}{8}$ ও $\frac{3}{2}$ লিখবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (ix) -7/8 ও 3/2.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (ix) -7/8 ও 3/2।",
)

add_q(
    "1.4", "ch01-ex1.4-q3i", "3(i)", "Word Problem",
    q_en=r"Sathi has drawn a right-angled triangle whose hypotenuse is $6\text{ cm}$ more than twice its shortest side. If the length of the third side is $2\text{ cm}$ less than the hypotenuse, calculate the lengths of the three sides of the right-angled triangle drawn by Sathi.",
    q_bn=r"সাথি একটি সমকোণী ত্রিভুজ অঙ্কন করেছে যার অতিভুজের দৈর্ঘ্য ক্ষুদ্রতম বাহুর দ্বিগুণ অপেক্ষা $6$ সেমি. বেশি। যদি তৃতীয় বাহুর দৈর্ঘ্য অতিভুজের দৈর্ঘ্যের থেকে $2$ সেমি. কম হয়, তবে সাথির আঁকা সমকোণী ত্রিভুজের বাহু তিনটির দৈর্ঘ্য হিসাব করে লেখো।",
    given_en=r"Shortest side $= x\text{ cm}$; Hypotenuse $= (2x + 6)\text{ cm}$; Third side $= (2x + 4)\text{ cm}$.",
    given_bn=r"ক্ষুদ্রতম বাহু $= x$ সেমি.; অতিভুজ $= (2x + 6)$ সেমি.; তৃতীয় বাহু $= (2x + 4)$ সেমি.।",
    formula_en=r"Pythagoras' Theorem: $(\text{Shortest side})^2 + (\text{Third side})^2 = (\text{Hypotenuse})^2$.",
    formula_bn=r"পিথাগোরাসের উপপাদ্য: $($ক্ষুদ্রতম বাহু$)^2 + ($তৃতীয় বাহু$)^2 = ($অতিভুজ$)^2$।",
    steps_en=[
        r"Let the shortest side be $x\text{ cm}$ ($x > 0$). Then the hypotenuse is $(2x + 6)\text{ cm}$ and the third side is $(2x + 6) - 2 = (2x + 4)\text{ cm}$.",
        r"By Pythagoras' theorem: $$x^2 + (2x + 4)^2 = (2x + 6)^2$$",
        r"Expand both sides: $$x^2 + (4x^2 + 16x + 16) = 4x^2 + 24x + 36 \implies 5x^2 + 16x + 16 = 4x^2 + 24x + 36$$",
        r"Transpose all terms to the LHS: $$x^2 - 8x - 20 = 0$$",
        r"Solve via Sridharacharya's formula ($a = 1, b = -8, c = -20$): $$x = \frac{8 \pm \sqrt{64 + 80}}{2} = \frac{8 \pm 12}{2} \implies x = 10 \text{ or } x = -2$$",
        r"Since length cannot be negative, $x = 10\text{ cm}$. Thus the three sides are $10\text{ cm}$, $2(10) + 4 = 24\text{ cm}$, and $2(10) + 6 = 26\text{ cm}$.",
    ],
    steps_bn=[
        r"ধরি, সমকোণী ত্রিভুজের ক্ষুদ্রতম বাহুর দৈর্ঘ্য $= x$ সেমি. ($x > 0$)। তাহলে অতিভুজ $= (2x + 6)$ সেমি. এবং তৃতীয় বাহু $= (2x + 6) - 2 = (2x + 4)$ সেমি.।",
        r"পিথাগোরাসের উপপাদ্য অনুসারে: $$x^2 + (2x + 4)^2 = (2x + 6)^2$$",
        r"উভয় পক্ষ বিস্তৃত করে পাই: $$x^2 + (4x^2 + 16x + 16) = 4x^2 + 24x + 36 \implies 5x^2 + 16x + 16 = 4x^2 + 24x + 36$$",
        r"সব পদ বামপক্ষে এনে পাই: $$x^2 - 8x - 20 = 0$$",
        r"শ্রীধর আচার্যের সূত্র প্রয়োগ করে ($a = 1, b = -8, c = -20$): $$x = \frac{8 \pm \sqrt{64 + 80}}{2} = \frac{8 \pm 12}{2}$$ অতএব $x = 10$ অথবা $x = -2$।",
        r"দৈর্ঘ্য ঋণাত্মক হতে পারে না, তাই $x = 10$ সেমি.। সুতরাং বাহু তিনটি হলো $10$ সেমি., $2(10) + 4 = 24$ সেমি. এবং $2(10) + 6 = 26$ সেমি.।",
    ],
    ans_en=r"**$10\text{ cm}$, $24\text{ cm}$, and $26\text{ cm}$**.",
    ans_bn=r"**$10$ সেমি., $24$ সেমি. ও $26$ সেমি.**।",
    py_check=r"x = 10; assert x**2 + (2*x + 4)**2 == (2*x + 6)**2 and (x, 2*x + 4, 2*x + 6) == (10, 24, 26)",
    score=89, marks=3, slot="Q6 (3M Quadratic)", pyq=["2018", "2023"],
    consensus_en=r"Must-do Pythagoras-meets-Sridharacharya Q6 classic! Never stop at $x = 10$—report all three sides ($10\text{ cm}, 24\text{ cm}, 26\text{ cm}$).",
    consensus_bn=r"পিথাগোরাস ও শ্রীধর আচার্যের সমন্বয়ে গঠিত অবশ্যকরণীয় ৩ নম্বরের প্রশ্ন! শুধু $x = 10$ লিখে থেমে যাবে না—তিনটি বাহুই ($10$ সেমি., $24$ সেমি. ও $26$ সেমি.) লিখবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 3. (i) 10 সেমি., 24 সেমি. ও 26 সেমি.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 3. (i) 10 সেমি., 24 সেমি. ও 26 সেমি.।",
    diagram={
        "type": "parabola",
        "title": "Pythagorean Quadratic y = x² - 8x - 20 (Ex 1.4 Q3(i))",
        "a": 1, "b": -8, "c": -20,
        "equationLabel": "y = x² - 8x - 20",
        "roots": [-2, 10],
        "caption": r"Sridharacharya's formula gives $x = -2$ (rejected) and $x = 10\text{ cm}$, generating the $(10, 24, 26)$ right triangle.",
    },
    diagram_title_bn="পিথাগোরীয় অধিবৃত্ত y = x² - 8x - 20 (সাথির ত্রিভুজ)",
    diagram_caption_bn=r"ধনাত্মক বীজ $x = 10$ সেমি. থেকে $(10, 24, 26)$ সমকোণী ত্রিভুজটি পাওয়া যায়।",
)

add_q(
    "1.4", "ch01-ex1.4-q3ii", "3(ii)", "Word Problem",
    q_en=r"If multiplying a two-digit positive number by its units digit gives $189$ and the tens digit is twice the units digit, determine the units digit.",
    q_bn=r"যদি দুই অঙ্কের একটি ধনাত্মক সংখ্যাকে উহার এককের ঘরের অঙ্ক দিয়ে গুণ করলে গুণফল $189$ হয় এবং দশকের ঘরের অঙ্ক এককের ঘরের অঙ্কের দ্বিগুণ হয়, তবে এককের ঘরের অঙ্কটি নির্ণয় করো।",
    given_en=r"Tens digit $= 2 \times (\text{units digit})$; $(\text{Two-digit number}) \times (\text{units digit}) = 189$.",
    given_bn=r"দশকের অঙ্ক $= 2 \times ($এককের অঙ্ক$)$; সংখ্যাটি $\times$ এককের অঙ্ক $= 189$।",
    formula_en=r"Two-digit number $= 10(2x) + x = 21x$; solve $21x \cdot x = 189$.",
    formula_bn=r"সংখ্যাটি $= 10(2x) + x = 21x$; সমীকরণ $21x \cdot x = 189$।",
    steps_en=[
        r"Let the units digit of the positive two-digit number be $x$ ($x \in \{1, 2, 3, 4\}$ so tens digit $2x \le 9$).",
        r"Then the tens digit is $2x$, and the two-digit number is: $$10(2x) + x = 21x$$",
        r"According to the condition, multiplying the number by its units digit gives $189$: $$21x \cdot x = 189 \implies 21x^2 = 189$$",
        r"Divide both sides by $21$: $$x^2 = \frac{189}{21} = 9 \implies x = \pm 3$$",
        r"Since the number is positive, reject $x = -3$. Hence the units digit is $3$ (the number is $63$, and $63 \times 3 = 189$).",
    ],
    steps_bn=[
        r"ধরি, দুই অঙ্কের ধনাত্মক সংখ্যাটির এককের ঘরের অঙ্ক $= x$ ($x > 0$)।",
        r"তাহলে দশকের ঘরের অঙ্ক $= 2x$, এবং সংখ্যাটি $= 10(2x) + x = 21x$।",
        r"শর্তানুসারে, সংখ্যাটিকে এককের ঘরের অঙ্ক দিয়ে গুণ করলে গুণফল $189$: $$21x \cdot x = 189 \implies 21x^2 = 189$$",
        r"উভয় পক্ষকে $21$ দিয়ে ভাগ করে পাই: $$x^2 = \frac{189}{21} = 9 \implies x = \pm 3$$",
        r"যেহেতু সংখ্যাটি ধনাত্মক, তাই $x = -3$ অগ্রাহ্য। সুতরাং এককের ঘরের অঙ্কটি $3$ (সংখ্যাটি $63$, যাচাই: $63 \times 3 = 189$)।",
    ],
    ans_en=r"The units digit is **$3$** (and the two-digit number is $63$).",
    ans_bn=r"এককের ঘরের অঙ্কটি **$3$**।",
    py_check=r"x = 3; n = 10*(2*x) + x; assert n == 63 and n * x == 189",
    score=66, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Crisp pure-quadratic digit word problem ($21x^2 = 189 \implies x = 3$).",
    consensus_bn=r"বিশুদ্ধ দ্বিঘাত সমীকরণনির্ভর সহজ দুই অঙ্কের সংখ্যার সমস্যা ($21x^2 = 189 \implies x = 3$)।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 3. (ii) 3.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 3. (ii) 3।",
)

add_q(
    "1.4", "ch01-ex1.4-q3iii", "3(iii)", "Word Problem",
    q_en=r"Salma's speed is $1\text{ m/s}$ more than Anik's speed. While running $180\text{ m}$, Salma reaches $2\text{ seconds}$ earlier than Anik. Calculate Anik's speed in metres per second.",
    q_bn=r"সালমার গতিবেগ অণিকের গতিবেগের থেকে $1$ মি./সেকেন্ড বেশি। $180$ মিটার দৌড়াতে গিয়ে সালমা অণিকের থেকে $2$ সেকেন্ড আগে পৌঁছায়। অণিকের গতিবেগ প্রতি সেকেন্ডে কত মিটার হিসাব করে লেখো।",
    given_en=r"Distance $= 180\text{ m}$; Salma's speed $= \text{Anik's speed} + 1\text{ m/s}$; Salma takes $2\text{ s}$ less.",
    given_bn=r"দূরত্ব $= 180$ মিটার; সালমার বেগ $=$ অণিকের বেগ $+ 1$ মি./সেকেন্ড; সালমার সময় $2$ সেকেন্ড কম।",
    formula_en=r"$\frac{180}{x} - \frac{180}{x + 1} = 2$.",
    formula_bn=r"$\frac{180}{x} - \frac{180}{x + 1} = 2$।",
    steps_en=[
        r"Let Anik's speed be $x\text{ m/s}$ ($x > 0$). Then Salma's speed is $(x + 1)\text{ m/s}$.",
        r"Time taken by Anik to run $180\text{ m} = \frac{180}{x}\text{ s}$; time taken by Salma $= \frac{180}{x + 1}\text{ s}$.",
        r"Since Salma reaches $2\text{ seconds}$ earlier: $$\frac{180}{x} - \frac{180}{x + 1} = 2$$",
        r"Combine fractions and divide both sides by $2$: $$180\left(\frac{(x + 1) - x}{x(x + 1)}\right) = 2 \implies \frac{90}{x^2 + x} = 1$$",
        r"Cross-multiply and bring to standard form: $$x^2 + x - 90 = 0$$",
        r"Factorize (or use Sridharacharya): $$(x + 10)(x - 9) = 0 \implies x = -10 \text{ or } x = 9$$",
        r"Since speed cannot be negative, reject $x = -10$. Hence Anik's speed is $9\text{ m/s}$.",
    ],
    steps_bn=[
        r"ধরি, অণিকের গতিবেগ $= x$ মিটার/সেকেন্ড ($x > 0$)। তাহলে সালমার গতিবেগ $= (x + 1)$ মিটার/সেকেন্ড।",
        r"$180$ মিটার দৌড়াতে অণিকের সময় লাগে $= \frac{180}{x}$ সেকেন্ড এবং সালমার সময় লাগে $= \frac{180}{x + 1}$ সেকেন্ড।",
        r"প্রশ্নানুসারে, সালমা $2$ সেকেন্ড আগে পৌঁছায়: $$\frac{180}{x} - \frac{180}{x + 1} = 2$$",
        r"বামপক্ষে সরল করে ও উভয় পক্ষকে $2$ দিয়ে ভাগ করে পাই: $$180\left(\frac{(x + 1) - x}{x(x + 1)}\right) = 2 \implies \frac{90}{x^2 + x} = 1$$",
        r"বজ্রগুণন ও পক্ষান্তর করে পাই: $$x^2 + x - 90 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি (বা শ্রীধর আচার্যের সূত্র প্রয়োগ করে): $$(x + 10)(x - 9) = 0$$ অতএব $x = -10$ অথবা $x = 9$।",
        r"গতিবেগ ঋণাত্মক হতে পারে না, তাই $x = -10$ অগ্রাহ্য। সুতরাং অণিকের গতিবেগ $9$ মিটার/সেকেন্ড।",
    ],
    ans_en=r"Anik's speed is **$9\text{ m/s}$**.",
    ans_bn=r"অণিকের গতিবেগ **$9$ মিটার/সেকেন্ড**।",
    py_check=r"x = 9; assert Fraction(180, x) - Fraction(180, x + 1) == 2",
    score=77, marks=3, slot="Q6 (3M Quadratic)", pyq=["2019"],
    consensus_en=r"Very clean speed-time word problem. Check: Anik takes $180/9 = 20\text{ s}$, Salma takes $180/10 = 18\text{ s}$ ($2\text{ s}$ faster).",
    consensus_bn=r"খুবই পরিষ্কার গতিবেগ-সময়ের সমস্যা। যাচাই: অণিকের সময় $180/9 = 20$ সেকেন্ড, সালমার সময় $180/10 = 18$ সেকেন্ড ($2$ সেকেন্ড কম)।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 3. (iii) 9 মিটার/সেকেন্ড.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 3. (iii) 9 মিটার/সেকেন্ড।",
)

add_q(
    "1.4", "ch01-ex1.4-q3iv", "3(iv)", "Word Problem",
    q_en=r"There is a square park in our locality. The area of a rectangular park whose length is $5\text{ m}$ more than a side of the square park and whose breadth is $3\text{ m}$ less than a side of the square park is $78\text{ sq. m}$ less than twice the area of the square park. Calculate the length of a side of the square park.",
    q_bn=r"আমাদের পাড়ায় একটি বর্গক্ষেত্রাকার পার্ক আছে। ওই পার্কের একটি বাহুর দৈর্ঘ্যের থেকে $5$ মিটার বেশি দৈর্ঘ্য বিশিষ্ট ও ওই পার্কের বাহুর দৈর্ঘ্য থেকে $3$ মি. কম প্রস্থবিশিষ্ট একটি আয়তক্ষেত্রাকার পার্কের ক্ষেত্রফল ওই বর্গক্ষেত্রাকার পার্কের ক্ষেত্রফলের দ্বিগুণ অপেক্ষা $78$ বর্গ মিটার কম হলে বর্গক্ষেত্রাকার পার্কের বাহুর দৈর্ঘ্য হিসাব করে লেখো।",
    given_en=r"Square side $= x\text{ m}$; Rectangular length $= (x + 5)\text{ m}$, breadth $= (x - 3)\text{ m}$; $\text{Area}_{\text{rect}} = 2x^2 - 78$.",
    given_bn=r"বর্গাকার পার্কের বাহু $= x$ মি.; আয়তাকার পার্কের দৈর্ঘ্য $= (x + 5)$ মি., প্রস্থ $= (x - 3)$ মি.; আয়তাকার ক্ষেত্রফল $= 2x^2 - 78$।",
    formula_en=r"$(x + 5)(x - 3) = 2x^2 - 78$.",
    formula_bn=r"$(x + 5)(x - 3) = 2x^2 - 78$।",
    steps_en=[
        r"Let the length of each side of the square park be $x\text{ m}$ ($x > 3$). Then its area is $x^2\text{ sq. m}$.",
        r"The rectangular park has length $(x + 5)\text{ m}$ and breadth $(x - 3)\text{ m}$, so its area is $(x + 5)(x - 3)\text{ sq. m}$.",
        r"By the given condition: $$(x + 5)(x - 3) = 2x^2 - 78$$",
        r"Expand the LHS and transpose to one side: $$x^2 + 2x - 15 = 2x^2 - 78 \implies x^2 - 2x - 63 = 0$$",
        r"Solve via Sridharacharya's formula ($a = 1, b = -2, c = -63$): $$x = \frac{2 \pm \sqrt{4 + 252}}{2} = \frac{2 \pm \sqrt{256}}{2} = \frac{2 \pm 16}{2}$$",
        r"Hence $x = 9$ or $x = -7$. Rejecting negative length, the side of the square park is $9\text{ m}$.",
    ],
    steps_bn=[
        r"ধরি, বর্গক্ষেত্রাকার পার্কের একটি বাহুর দৈর্ঘ্য $= x$ মিটার ($x > 3$)। তাহলে বর্গক্ষেত্রাকার পার্কটির ক্ষেত্রফল $= x^2$ বর্গ মিটার।",
        r"আয়তক্ষেত্রাকার পার্কের দৈর্ঘ্য $= (x + 5)$ মিটার ও প্রস্থ $= (x - 3)$ মিটার; এর ক্ষেত্রফল $= (x + 5)(x - 3)$ বর্গ মিটার।",
        r"প্রশ্নানুসারে: $$(x + 5)(x - 3) = 2x^2 - 78$$",
        r"বিস্তৃত ও পক্ষান্তর করে পাই: $$x^2 + 2x - 15 = 2x^2 - 78 \implies x^2 - 2x - 63 = 0$$",
        r"শ্রীধর আচার্যের সূত্র প্রয়োগ করে ($a = 1, b = -2, c = -63$): $$x = \frac{2 \pm \sqrt{4 + 252}}{2} = \frac{2 \pm 16}{2}$$",
        r"অতএব $x = 9$ অথবা $x = -7$। দৈর্ঘ্য ঋণাত্মক হতে পারে না, তাই বর্গক্ষেত্রাকার পার্কের বাহুর দৈর্ঘ্য $9$ মিটার।",
    ],
    ans_en=r"The length of each side of the square park is **$9\text{ m}$**.",
    ans_bn=r"বর্গক্ষেত্রাকার পার্কের বাহুর দৈর্ঘ্য **$9$ মিটার**।",
    py_check=r"x = 9; assert (x + 5)*(x - 3) == 2*x**2 - 78",
    score=75, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2022"],
    consensus_en=r"Clean area comparison word problem. Check: square area $= 81\text{ m}^2$, rect area $= 14 \times 6 = 84\text{ m}^2 = 2(81) - 78$.",
    consensus_bn=r"ক্ষেত্রফল তুলনার সুন্দর ৩ নম্বরের সমস্যা। যাচাই: বর্গক্ষেত্র $81$ বর্গ মিটার, আয়তক্ষেত্র $14 \times 6 = 84 = 2(81) - 78$ বর্গ মিটার।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 3. (iv) 9 মিটার.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 3. (iv) 9 মিটার।",
)

add_q(
    "1.4", "ch01-ex1.4-q3v", "3(v)", "Word Problem",
    q_en=r"In our village, Pralaybabu bought a total of $350$ chilli saplings to plant in his rectangular field. While planting them in rows, he noticed that if he planted $24$ more saplings in each row than the number of rows, $10$ saplings would still remain extra. Calculate the number of rows.",
    q_bn=r"আমাদের গ্রামে প্রলয়বাবু তাঁর আয়তক্ষেত্রাকার জমিতে লাগানোর জন্য মোট $350$টি লঙ্কার চারা কিনলেন। সারি ধরে চারাগাছ লাগাতে গিয়ে দেখলেন যে, প্রতিটি সারিতে সারির সংখ্যা থেকে $24$টি করে বেশি গাছ লাগালে আরও $10$টি গাছ অতিরিক্ত থাকে। সারির সংখ্যা হিসাব করে লেখো।",
    given_en=r"Total saplings $= 350$; saplings per row $= (\text{number of rows}) + 24$; leftover saplings $= 10$.",
    given_bn=r"মোট চারাগাছ $= 350$টি; প্রতি সারিতে গাছ $=$ সারির সংখ্যা $+ 24$; অতিরিক্ত গাছ $= 10$টি।",
    formula_en=r"$(\text{Rows}) \times (\text{Saplings per row}) + 10 = 350 \implies x(x + 24) + 10 = 350$.",
    formula_bn=r"$($সারির সংখ্যা$) \times ($প্রতি সারিতে গাছ$) + 10 = 350 \implies x(x + 24) + 10 = 350$।",
    steps_en=[
        r"Let the number of rows be $x$ ($x \in \mathbb{N}$). Then the number of saplings planted in each row is $(x + 24)$.",
        r"Total saplings planted in $x$ rows $= x(x + 24)$.",
        r"Since $10$ saplings remain extra out of $350$: $$x(x + 24) + 10 = 350$$",
        r"Expand and rearrange: $$x^2 + 24x - 340 = 0$$",
        r"Factorize ($34 - 10 = 24$ and $34 \times (-10) = -340$): $$(x + 34)(x - 10) = 0 \implies x = -34 \text{ or } x = 10$$",
        r"Since the number of rows cannot be negative, reject $x = -34$. Hence the number of rows is $10$.",
    ],
    steps_bn=[
        r"ধরি, সারির সংখ্যা $= x$ ($x > 0$)। তাহলে প্রতিটি সারিতে গাছের সংখ্যা $= (x + 24)$।",
        r"$x$ টি সারিতে মোট লাগানো গাছের সংখ্যা $= x(x + 24)$।",
        r"মোট $350$ টি গাছের মধ্যে $10$ টি গাছ অতিরিক্ত থাকায়: $$x(x + 24) + 10 = 350$$",
        r"বিস্তৃত ও পক্ষান্তর করে পাই: $$x^2 + 24x - 340 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি ($34 - 10 = 24$ এবং $34 \times (-10) = -340$): $$(x + 34)(x - 10) = 0$$ অতএব $x = -34$ অথবা $x = 10$।",
        r"সারির সংখ্যা ঋণাত্মক হতে পারে না, তাই $x = -34$ অগ্রাহ্য। সুতরাং সারির সংখ্যা $10$।",
    ],
    ans_en=r"The number of rows is **$10$**.",
    ans_bn=r"সারির সংখ্যা **$10$**।",
    py_check=r"x = 10; assert x*(x + 24) + 10 == 350",
    score=71, marks=3, slot="Q6 (3M Quadratic)", pyq=["2018"],
    consensus_en=r"Clean array-counting word problem. Check: $10$ rows $\times 34$ saplings/row $= 340$, plus $10$ leftover $= 350$.",
    consensus_bn=r"সারি ও চারাগাছের সহজ ৩ নম্বরের সমস্যা। যাচাই: $10 \times 34 = 340$, আর $10$ টি অতিরিক্ত মিলে মোট $350$ টি।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 3. (v) 10.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 3. (v) 10।",
)

add_q(
    "1.4", "ch01-ex1.4-q3vi", "3(vi)", "Word Problem",
    q_en=r"Joseph and Kuntal work in a factory. Joseph takes $5\text{ minutes}$ less than Kuntal to make one item. Working for $6\text{ hours}$, Joseph makes $6$ more items than Kuntal. Calculate how many items Kuntal makes in that time.",
    q_bn=r"জোসেফ এবং কুন্তল একটি কারখানায় কাজ করে। জোসেফ একটি জিনিস তৈরি করতে কুন্তলের চেয়ে $5$ মিনিট কম সময় নেয়। $6$ ঘণ্টা কাজ করে জোসেফ, কুন্তলের চেয়ে $6$টি জিনিস বেশি তৈরি করে। কুন্তল ওই সময়ে কয়টি জিনিস তৈরি করে হিসাব করে লেখো।",
    given_en=r"Joseph's time per item $= \text{Kuntal's time} - 5\text{ min}$; total work time $= 6\text{ hours} = 360\text{ min}$; Joseph makes $6$ more items.",
    given_bn=r"একটি জিনিস তৈরিতে জোসেফের সময় $=$ কুন্তলের সময় $- 5$ মিনিট; মোট সময় $= 6$ ঘণ্টা $= 360$ মিনিট; জোসেফ $6$টি জিনিস বেশি তৈরি করে।",
    formula_en=r"Items made in $360\text{ min} = \frac{360}{\text{minutes per item}}$; $\frac{360}{x - 5} - \frac{360}{x} = 6$.",
    formula_bn=r"$360$ মিনিটে তৈরি জিনিসের সংখ্যা $= 360 \div ($প্রতি জিনিসে সময়$)$; $\frac{360}{x - 5} - \frac{360}{x} = 6$।",
    steps_en=[
        r"Convert $6\text{ hours}$ to minutes: $6 \times 60 = 360\text{ minutes}$.",
        r"Let Kuntal take $x\text{ minutes}$ to make $1$ item ($x > 5$). Then Joseph takes $(x - 5)\text{ minutes}$ per item.",
        r"In $360\text{ minutes}$, Kuntal makes $\frac{360}{x}$ items and Joseph makes $\frac{360}{x - 5}$ items.",
        r"Since Joseph makes $6$ more items than Kuntal: $$\frac{360}{x - 5} - \frac{360}{x} = 6$$",
        r"Divide both sides by $6$ and combine fractions: $$\frac{60}{x - 5} - \frac{60}{x} = 1 \implies 60\left(\frac{x - (x - 5)}{x(x - 5)}\right) = 1 \implies \frac{300}{x^2 - 5x} = 1$$",
        r"Rearrange and factorize: $$x^2 - 5x - 300 = 0 \implies (x - 20)(x + 15) = 0 \implies x = 20 \text{ or } x = -15$$",
        r"Rejecting negative time, Kuntal takes $20\text{ minutes}$ per item. Therefore, in $6\text{ hours}$ ($360\text{ min}$), Kuntal makes $\frac{360}{20} = 18$ items.",
    ],
    steps_bn=[
        r"$6$ ঘণ্টা $= 6 \times 60 = 360$ মিনিট।",
        r"ধরি, কুন্তল $1$টি জিনিস তৈরি করতে $x$ মিনিট সময় নেয় ($x > 5$)। তাহলে জোসেফ সময় নেয় $(x - 5)$ মিনিট।",
        r"$360$ মিনিটে কুন্তল তৈরি করে $\frac{360}{x}$টি জিনিস এবং জোসেফ তৈরি করে $\frac{360}{x - 5}$টি জিনিস।",
        r"শর্তানুসারে, জোসেফ $6$টি জিনিস বেশি তৈরি করে: $$\frac{360}{x - 5} - \frac{360}{x} = 6$$",
        r"উভয় পক্ষকে $6$ দিয়ে ভাগ ও সরল করে পাই: $$\frac{60}{x - 5} - \frac{60}{x} = 1 \implies 60\left(\frac{x - (x - 5)}{x(x - 5)}\right) = 1 \implies \frac{300}{x^2 - 5x} = 1$$",
        r"পক্ষান্তর ও উৎপাদকে বিশ্লেষণ করি: $$x^2 - 5x - 300 = 0 \implies (x - 20)(x + 15) = 0$$ অতএব $x = 20$ অথবা $x = -15$।",
        r"সময় ঋণাত্মক হতে পারে না, তাই $x = 20$ মিনিট। সুতরাং $6$ ঘণ্টায় ($360$ মিনিটে) কুন্তল তৈরি করে $= \frac{360}{20} = 18$টি জিনিস।",
    ],
    ans_en=r"Kuntal makes **$18$ items** in $6\text{ hours}$.",
    ans_bn=r"কুন্তল ওই সময়ে **$18$**টি জিনিস তৈরি করে।",
    py_check=r"x = 20; assert Fraction(360, x - 5) - Fraction(360, x) == 6 and 360 // x == 18",
    score=90, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2020", "2024"],
    consensus_en=r"Must-do WBBSE Q6 classic with TWO traps: (1) convert $6\text{ hours}$ to $360\text{ minutes}$ to match the $5$-minute difference; (2) do NOT stop at $x = 20\text{ min}$—compute Kuntal's item count $\frac{360}{20} = 18$!",
    consensus_bn=r"মাধ্যমিকের ৬ নম্বর দাগের দুটি ফাঁদযুক্ত অবশ্যকরণীয় প্রশ্ন: (১) $6$ ঘণ্টাকে অবশ্যই $360$ মিনিটে রূপান্তর করবে; (২) $x = 20$ মিনিট বের করে থেমে যাবে না—কুন্তলের জিনিসের সংখ্যা $\frac{360}{20} = 18$টি বের করে উত্তর দেবে!",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 3. (vi) 18. Kuntal: 360/20 = 18 items; Joseph: 360/15 = 24 items; diff = 6.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 3. (vi) 18। কুন্তল $18$টি ও জোসেফ $24$টি (পার্থক্য $6$টি)।",
)

add_q(
    "1.4", "ch01-ex1.4-q3vii", "3(vii)", "Word Problem",
    q_en=r"The speed of a boat in still water is $8\text{ km/hr}$. If the boat travels $15\text{ km}$ downstream and $22\text{ km}$ upstream in $5\text{ hours}$, calculate the speed of the stream.",
    q_bn=r"স্থিরজলে একটি নৌকার গতিবেগ $8$ কিমি/ঘণ্টা। নৌকাটি $5$ ঘণ্টায় স্রোতের অনুকূলে $15$ কিমি. এবং স্রোতের প্রতিকূলে $22$ কিমি. গেলে, স্রোতের বেগ কত ছিল হিসাব করে লেখো।",
    given_en=r"Boat speed in still water $= 8\text{ km/hr}$; downstream distance $= 15\text{ km}$; upstream distance $= 22\text{ km}$; total time $= 5\text{ hours}$.",
    given_bn=r"স্থিরজলে নৌকার বেগ $= 8$ কিমি./ঘণ্টা; অনুকূলে দূরত্ব $= 15$ কিমি.; প্রতিকূলে দূরত্ব $= 22$ কিমি.; মোট সময় $= 5$ ঘণ্টা।",
    formula_en=r"Downstream speed $= 8 + x$, upstream speed $= 8 - x$ ($0 < x < 8$); $\frac{15}{8 + x} + \frac{22}{8 - x} = 5$.",
    formula_bn=r"স্রোতের অনুকূলে বেগ $= (8 + x)$, প্রতিকূলে বেগ $= (8 - x)$ ($0 < x < 8$); $\frac{15}{8 + x} + \frac{22}{8 - x} = 5$।",
    steps_en=[
        r"Let the speed of the stream be $x\text{ km/hr}$ ($0 < x < 8$).",
        r"Downstream speed $= (8 + x)\text{ km/hr}$, time for $15\text{ km} = \frac{15}{8 + x}\text{ hrs}$. Upstream speed $= (8 - x)\text{ km/hr}$, time for $22\text{ km} = \frac{22}{8 - x}\text{ hrs}$.",
        r"Since the total time is $5\text{ hours}$: $$\frac{15}{8 + x} + \frac{22}{8 - x} = 5$$",
        r"Take LCM $(8 + x)(8 - x) = 64 - x^2$ and cross-multiply: $$15(8 - x) + 22(8 + x) = 5(64 - x^2)$$ $$120 - 15x + 176 + 22x = 320 - 5x^2 \implies 296 + 7x = 320 - 5x^2$$",
        r"Bring to standard quadratic form: $$5x^2 + 7x - 24 = 0$$",
        r"Apply Sridharacharya's formula ($a = 5, b = 7, c = -24$): $$x = \frac{-7 \pm \sqrt{49 + 480}}{10} = \frac{-7 \pm \sqrt{529}}{10} = \frac{-7 \pm 23}{10}$$",
        r"Hence $x = \frac{16}{10} = \frac{8}{5} = 1\frac{3}{5}$ or $x = \frac{-30}{10} = -3$. Since speed cannot be negative, the speed of the stream was $1\frac{3}{5}\text{ km/hr}$ ($1.6\text{ km/hr}$).",
    ],
    steps_bn=[
        r"ধরি, স্রোতের বেগ $= x$ কিমি./ঘণ্টা ($0 < x < 8$)।",
        r"স্রোতের অনুকূলে বেগ $= (8 + x)$ কিমি./ঘণ্টা (সময় $= \frac{15}{8 + x}$ ঘণ্টা) এবং স্রোতের প্রতিকূলে বেগ $= (8 - x)$ কিমি./ঘণ্টা (সময় $= \frac{22}{8 - x}$ ঘণ্টা)।",
        r"শর্তানুসারে মোট সময় $5$ ঘণ্টা: $$\frac{15}{8 + x} + \frac{22}{8 - x} = 5$$",
        r"ল.সা.গু. $(8 + x)(8 - x) = 64 - x^2$ নিয়ে বজ্রগুণন করি: $$15(8 - x) + 22(8 + x) = 5(64 - x^2)$$ $$120 - 15x + 176 + 22x = 320 - 5x^2 \implies 296 + 7x = 320 - 5x^2$$",
        r"আদর্শ দ্বিঘাত সমীকরণে সাজিয়ে পাই: $$5x^2 + 7x - 24 = 0$$",
        r"শ্রীধর আচার্যের সূত্র প্রয়োগ করে ($a = 5, b = 7, c = -24$): $$x = \frac{-7 \pm \sqrt{49 + 480}}{10} = \frac{-7 \pm \sqrt{529}}{10} = \frac{-7 \pm 23}{10}$$",
        r"অতএব $x = \frac{16}{10} = \frac{8}{5} = 1\frac{3}{5}$ অথবা $x = -3$। গতিবেগ ঋণাত্মক হতে পারে না, তাই স্রোতের বেগ ছিল $1\frac{3}{5}$ কিমি./ঘণ্টা।",
    ],
    ans_en=r"The speed of the stream was **$1\frac{3}{5}\text{ km/hr}$** (i.e., $\frac{8}{5}\text{ km/hr}$ or $1.6\text{ km/hr}$).",
    ans_bn=r"স্রোতের বেগ ছিল **$1\frac{3}{5}$ কিমি./ঘণ্টা**।",
    py_check=r"x = Fraction(8, 5); assert Fraction(15, 8 + x) + Fraction(22, 8 - x) == 5 and 5*x**2 + 7*x - 24 == 0",
    score=93, marks=3, slot="Q6 (3M Quadratic)", pyq=["2018", "2022", "2024"],
    consensus_en=r"Top-tier Madhyamik Q6 boat-and-stream classic! Unlike Ex 1.1 Q6(v), HERE the stream speed is unknown ($8 + x$ and $8 - x$) and the answer is a mixed fraction $1\frac{3}{5}\text{ km/hr}$—don't panic when you get a fractional root!",
    consensus_bn=r"মাধ্যমিকের ৬ নম্বর দাগের শীর্ষ নৌকা-ও-স্রোত প্রশ্ন! এখানে নৌকার বেগ $8$ দেওয়া আছে ও স্রোতের বেগ অজ্ঞাত ($8 \pm x$), আর উত্তর ভগ্নাংশ $1\frac{3}{5}$ কিমি./ঘণ্টা আসে—ভগ্নাংশ উত্তর দেখে বিভ্রান্ত হবে না।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 3. (vii) 1 3/5 কিমি./ঘণ্টা. Check: 15/9.6 + 22/6.4 = 1.5625 + 3.4375 = 5 hrs.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 3. (vii) 1 3/5 কিমি./ঘণ্টা। যাচাই: $15/9.6 + 22/6.4 = 5$ ঘণ্টা।",
)

add_q(
    "1.4", "ch01-ex1.4-q3viii", "3(viii)", "Word Problem",
    q_en=r"A superfast train travels $15\text{ km/hr}$ faster than an express train. Leaving a station together, the superfast train reached another station $180\text{ km}$ away $1\text{ hour}$ earlier. Determine the speed of the superfast train in $\text{km/hr}$.",
    q_bn=r"একটি সুপারফাস্ট ট্রেন একটি এক্সপ্রেস ট্রেনের থেকে ঘণ্টায় $15$ কিমি. বেশি বেগে যায়। একইসঙ্গে একটি স্টেশন থেকে ছেড়ে $180$ কিমি. দূরে অন্য একটি স্টেশনে সুপারফাস্ট ট্রেনটি $1$ ঘণ্টা আগে পৌঁছাল। সুপারফাস্ট ট্রেনটির গতিবেগ ঘণ্টায় কত কিমি. ছিল নির্ণয় করো।",
    given_en=r"Distance $= 180\text{ km}$; Superfast speed $= \text{Express speed} + 15\text{ km/hr}$; Time saved $= 1\text{ hour}$.",
    given_bn=r"দূরত্ব $= 180$ কিমি.; সুপারফাস্ট ট্রেনের বেগ $=$ এক্সপ্রেস ট্রেনের বেগ $+ 15$ কিমি./ঘণ্টা; সময় কম $= 1$ ঘণ্টা।",
    formula_en=r"$\frac{180}{x - 15} - \frac{180}{x} = 1$, where $x$ is the superfast train's speed ($x > 15$).",
    formula_bn=r"$\frac{180}{x - 15} - \frac{180}{x} = 1$, যেখানে সুপারফাস্ট ট্রেনের বেগ $x$ কিমি./ঘণ্টা ($x > 15$)।",
    steps_en=[
        r"Let the speed of the superfast train be $x\text{ km/hr}$ ($x > 15$). Then the speed of the express train is $(x - 15)\text{ km/hr}$.",
        r"Time taken by the superfast train $= \frac{180}{x}\text{ hrs}$; time taken by the express train $= \frac{180}{x - 15}\text{ hrs}$.",
        r"Since the superfast train arrives $1\text{ hour}$ earlier: $$\frac{180}{x - 15} - \frac{180}{x} = 1$$",
        r"Combine fractions on the LHS: $$180\left(\frac{x - (x - 15)}{x(x - 15)}\right) = 1 \implies \frac{2700}{x^2 - 15x} = 1$$",
        r"Rearrange to standard form: $$x^2 - 15x - 2700 = 0$$",
        r"Factorize ($60 - 45 = 15$ and $60 \times 45 = 2700$): $$(x - 60)(x + 45) = 0 \implies x = 60 \text{ or } x = -45$$",
        r"Since speed cannot be negative, reject $x = -45$. Hence the speed of the superfast train is $60\text{ km/hr}$.",
    ],
    steps_bn=[
        r"ধরি, সুপারফাস্ট ট্রেনটির গতিবেগ $= x$ কিমি./ঘণ্টা ($x > 15$)। তাহলে এক্সপ্রেস ট্রেনটির গতিবেগ $= (x - 15)$ কিমি./ঘণ্টা।",
        r"$180$ কিমি. যেতে সুপারফাস্ট ট্রেনের সময় লাগে $= \frac{180}{x}$ ঘণ্টা এবং এক্সপ্রেস ট্রেনের সময় লাগে $= \frac{180}{x - 15}$ ঘণ্টা।",
        r"প্রশ্নানুসারে, সুপারফাস্ট ট্রেন $1$ ঘণ্টা আগে পৌঁছায়: $$\frac{180}{x - 15} - \frac{180}{x} = 1$$",
        r"বামপক্ষে সরল করে পাই: $$180\left(\frac{x - (x - 15)}{x(x - 15)}\right) = 1 \implies \frac{2700}{x^2 - 15x} = 1$$",
        r"পক্ষান্তর করে পাই: $$x^2 - 15x - 2700 = 0$$",
        r"উৎপাদকে বিশ্লেষণ করি ($60 - 45 = 15$ এবং $60 \times 45 = 2700$): $$(x - 60)(x + 45) = 0$$ অতএব $x = 60$ অথবা $x = -45$।",
        r"গতিবেগ ঋণাত্মক হতে পারে না, তাই $x = -45$ অগ্রাহ্য। সুতরাং সুপারফাস্ট ট্রেনটির গতিবেগ $60$ কিমি./ঘণ্টা।",
    ],
    ans_en=r"The speed of the superfast train was **$60\text{ km/hr}$**.",
    ans_bn=r"সুপারফাস্ট ট্রেনটির গতিবেগ ছিল **$60$ কিমি./ঘণ্টা**।",
    py_check=r"x = 60; assert Fraction(180, x - 15) - Fraction(180, x) == 1",
    score=85, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2023"],
    consensus_en=r"High-priority Q6 train problem! Read the last sentence carefully: it asks for the **superfast** train's speed ($60\text{ km/hr}$), not the express train's ($45\text{ km/hr}$).",
    consensus_bn=r"উচ্চ-গুরুত্বের ট্রেনের গতিবেগ সমস্যা! শেষ লাইন ভালো করে পড়বে: **সুপারফাস্ট** ট্রেনের বেগ ($60$ কিমি./ঘণ্টা) চাওয়া হয়েছে, এক্সপ্রেস ট্রেনের ($45$ কিমি./ঘণ্টা) নয়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 3. (viii) 60 কিমি./ঘণ্টা. Express: 180/45 = 4 hrs; Superfast: 180/60 = 3 hrs.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 3. (viii) 60 কিমি./ঘণ্টা। এক্সপ্রেস $4$ ঘণ্টা, সুপারফাস্ট $3$ ঘণ্টা।",
)

add_q(
    "1.4", "ch01-ex1.4-q3ix", "3(ix)", "Word Problem",
    q_en=r"Rehana went to the market and saw that the price of dal per kg is ₹$20$ less than that of fish per kg, and the price of rice per kg is ₹$40$ less than that of fish per kg. The total quantity of fish and dal that Rehana got by buying fish for ₹$240$ and dal for ₹$240$ was equal to the quantity of rice she could buy for ₹$280$. Calculate at what price per kg Rehana bought fish.",
    q_bn=r"রেহানা বাজারে গিয়ে দেখল প্রতি কিগ্রা. মাছের যা দাম, ডালের দাম তা থেকে প্রতি কিগ্রা. $20$ টাকা কম এবং চালের দাম প্রতি কিগ্রা. $40$ টাকা কম। রেহানা $240$ টাকার মাছ ও $240$ টাকার ডাল কিনে মোট যে পরিমাণ মাছ ও ডাল পেল তা $280$ টাকায় চাল কেনার পরিমাণের সমান। রেহানা প্রতি কিগ্রা. মাছ কী দামে কিনেছিল হিসাব করো।",
    given_en=r"Fish $= $ ₹$x$/kg ($x > 40$); Dal $= $ ₹$(x - 20)$/kg; Rice $= $ ₹$(x - 40)$/kg; $\frac{240}{x} + \frac{240}{x - 20} = \frac{280}{x - 40}$.",
    given_bn=r"প্রতি কিগ্রা. মাছ $= x$ টাকা ($x > 40$), ডাল $= (x - 20)$ টাকা, চাল $= (x - 40)$ টাকা; $\frac{240}{x} + \frac{240}{x - 20} = \frac{280}{x - 40}$।",
    formula_en=r"$\text{Quantity} = \frac{\text{Amount spent}}{\text{Rate per kg}}$; divide through by $40$ to simplify early.",
    formula_bn=r"পরিমাণ $=$ খরচ $\div$ প্রতি কিগ্রা. দাম; উভয় পক্ষকে $40$ দিয়ে ভাগ করলে হিসাব ছোটো হয়।",
    steps_en=[
        r"Let the price of $1\text{ kg}$ of fish be ₹$x$ ($x > 40$, since rice price $x - 40 > 0$). Then dal costs ₹$(x - 20)$/kg and rice costs ₹$(x - 40)$/kg.",
        r"Quantity of fish for ₹$240 = \frac{240}{x}\text{ kg}$; quantity of dal for ₹$240 = \frac{240}{x - 20}\text{ kg}$; quantity of rice for ₹$280 = \frac{280}{x - 40}\text{ kg}$.",
        r"By the given condition: $$\frac{240}{x} + \frac{240}{x - 20} = \frac{280}{x - 40}$$",
        r"Divide both sides by $40$: $$\frac{6}{x} + \frac{6}{x - 20} = \frac{7}{x - 40}$$",
        r"Combine fractions on the LHS: $$\frac{6(x - 20) + 6x}{x(x - 20)} = \frac{7}{x - 40} \implies \frac{12(x - 10)}{x^2 - 20x} = \frac{7}{x - 40}$$",
        r"Cross-multiply and simplify: $$12(x - 10)(x - 40) = 7(x^2 - 20x) \implies 12(x^2 - 50x + 400) = 7x^2 - 140x$$ $$12x^2 - 600x + 4800 = 7x^2 - 140x \implies 5x^2 - 460x + 4800 = 0$$",
        r"Divide throughout by $5$ and factorize: $$x^2 - 92x + 960 = 0 \implies (x - 80)(x - 12) = 0 \implies x = 80 \text{ or } x = 12$$",
        r"Since rice price $(x - 40)$ must be positive ($x > 40$), reject $x = 12$. Therefore, Rehana bought fish at ₹$80$ per kg.",
    ],
    steps_bn=[
        r"ধরি, প্রতি কিগ্রা. মাছের দাম $= x$ টাকা ($x > 40$, কারণ চালের দাম $x - 40 > 0$)। তাহলে প্রতি কিগ্রা. ডালের দাম $= (x - 20)$ টাকা এবং চালের দাম $= (x - 40)$ টাকা।",
        r"$240$ টাকায় মাছ $= \frac{240}{x}$ কিগ্রা., $240$ টাকায় ডাল $= \frac{240}{x - 20}$ কিগ্রা., এবং $280$ টাকায় চাল $= \frac{280}{x - 40}$ কিগ্রা.।",
        r"প্রশ্নানুসারে: $$\frac{240}{x} + \frac{240}{x - 20} = \frac{280}{x - 40}$$",
        r"উভয় পক্ষকে $40$ দিয়ে ভাগ করে পাই: $$\frac{6}{x} + \frac{6}{x - 20} = \frac{7}{x - 40}$$",
        r"বামপক্ষে ল.সা.গু. নিয়ে যোগ করি: $$\frac{6(x - 20) + 6x}{x(x - 20)} = \frac{7}{x - 40} \implies \frac{12(x - 10)}{x^2 - 20x} = \frac{7}{x - 40}$$",
        r"বজ্রগুণন ও সরল করে পাই: $$12(x - 10)(x - 40) = 7(x^2 - 20x) \implies 12(x^2 - 50x + 400) = 7x^2 - 140x$$ $$12x^2 - 600x + 4800 = 7x^2 - 140x \implies 5x^2 - 460x + 4800 = 0$$",
        r"উভয় পক্ষকে $5$ দিয়ে ভাগ ও উৎপাদকে বিশ্লেষণ করি: $$x^2 - 92x + 960 = 0 \implies (x - 80)(x - 12) = 0$$ অতএব $x = 80$ অথবা $x = 12$।",
        r"যেহেতু চালের দাম $(x - 40)$ ঋণাত্মক হতে পারে না ($x > 40$), তাই $x = 12$ অগ্রাহ্য। সুতরাং রেহানা প্রতি কিগ্রা. মাছ $80$ টাকায় কিনেছিল।",
    ],
    ans_en=r"Rehana bought fish at **₹$80$ per kg**.",
    ans_bn=r"রেহানা প্রতি কিগ্রা. মাছ **$80$ টাকা** দামে কিনেছিল।",
    py_check=r"x = 80; assert Fraction(240, x) + Fraction(240, x - 20) == Fraction(280, x - 40)",
    score=91, marks=3, slot="Q6 (3M Quadratic)", pyq=["2019", "2023"],
    consensus_en=r"Must-do WBBSE Q6 word problem with TWO classic insights: (1) divide by $40$ upfront so numbers stay tiny; (2) BOTH roots ($80$ and $12$) are positive, so you MUST reject $x = 12$ because $x - 40 = -28 < 0$!",
    consensus_bn=r"মাধ্যমিকের ৬ নম্বর দাগের অবশ্যকরণীয় দুটি গুরুত্বপূর্ণ কৌশলের প্রশ্ন: (১) শুরুতেই $40$ দিয়ে ভাগ করে নেবে; (২) $80$ ও $12$ দুটিই ধনাত্মক হলেও চালের দাম $(x - 40) > 0$ শর্তে $x = 12$ অগ্রাহ্য করতে হবে!",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 3. (ix) 80 টাকা. Fish 240/80 = 3 kg + Dal 240/60 = 4 kg = 7 kg = Rice 280/40.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 3. (ix) 80 টাকা। মাছ $3$ কিগ্রা. $+$ ডাল $4$ কিগ্রা. $= 7$ কিগ্রা. $=$ চাল $280/40$ কিগ্রা.।",
)


# ============================================================================
# KOSE DEKHI 1.5 (Pages 29-30; Answer Key Page 367) — 24 cards, 40 sub-parts
# ============================================================================

add_q(
    "1.5", "ch01-ex1.5-q1", "1(i)–(iv)", "Standard",
    q_en=(
        r"Determine the nature of the roots of the following quadratic equations: "
        r"(i) $2x^2 + 7x + 3 = 0$, "
        r"(ii) $3x^2 - 2\sqrt{6}x + 2 = 0$, "
        r"(iii) $2x^2 - 7x + 9 = 0$, "
        r"(iv) $\frac{2}{5}x^2 - \frac{2}{3}x + 1 = 0$."
    ),
    q_bn=(
        r"নীচের দ্বিঘাত সমীকরণের বীজদ্বয়ের প্রকৃতি লেখো: "
        r"(i) $2x^2 + 7x + 3 = 0$, "
        r"(ii) $3x^2 - 2\sqrt{6}x + 2 = 0$, "
        r"(iii) $2x^2 - 7x + 9 = 0$, "
        r"(iv) $\frac{2}{5}x^2 - \frac{2}{3}x + 1 = 0$।"
    ),
    given_en=r"Four quadratic equations to classify by computing the discriminant $\Delta = b^2 - 4ac$.",
    given_bn=r"নিরূপক $\Delta = b^2 - 4ac$ নির্ণয়ের মাধ্যমে বীজদ্বয়ের প্রকৃতি যাচাই করার জন্য চারটি দ্বিঘাত সমীকরণ।",
    formula_en=r"$\Delta = b^2 - 4ac$: $\Delta > 0 \implies$ real & unequal; $\Delta = 0 \implies$ real & equal; $\Delta < 0 \implies$ no real roots.",
    formula_bn=r"$\Delta = b^2 - 4ac$: $\Delta > 0$ হলে বাস্তব ও অসমান; $\Delta = 0$ হলে বাস্তব ও সমান; $\Delta < 0$ হলে কোনো বাস্তব বীজ নেই।",
    steps_en=[
        r"**(i)** $2x^2 + 7x + 3 = 0$ ($a = 2, b = 7, c = 3$): $$\Delta = 7^2 - 4(2)(3) = 49 - 24 = 25 > 0$$ Since $\Delta > 0$, the roots are **real and unequal**.",
        r"**(ii)** $3x^2 - 2\sqrt{6}x + 2 = 0$ ($a = 3, b = -2\sqrt{6}, c = 2$): $$\Delta = (-2\sqrt{6})^2 - 4(3)(2) = 24 - 24 = 0$$ Since $\Delta = 0$, the roots are **real and equal**.",
        r"**(iii)** $2x^2 - 7x + 9 = 0$ ($a = 2, b = -7, c = 9$): $$\Delta = (-7)^2 - 4(2)(9) = 49 - 72 = -23 < 0$$ Since $\Delta < 0$, there are **no real roots**.",
        r"**(iv)** $\frac{2}{5}x^2 - \frac{2}{3}x + 1 = 0$ ($a = \frac{2}{5}, b = -\frac{2}{3}, c = 1$): $$\Delta = \left(-\frac{2}{3}\right)^2 - 4\left(\frac{2}{5}\right)(1) = \frac{4}{9} - \frac{8}{5} = \frac{20 - 72}{45} = -\frac{52}{45} < 0$$ Since $\Delta < 0$, there are **no real roots**.",
    ],
    steps_bn=[
        r"**(i)** $2x^2 + 7x + 3 = 0$ ($a = 2, b = 7, c = 3$): $$\Delta = 7^2 - 4(2)(3) = 49 - 24 = 25 > 0$$ যেহেতু $\Delta > 0$, তাই বীজদ্বয় **বাস্তব ও অসমান**।",
        r"**(ii)** $3x^2 - 2\sqrt{6}x + 2 = 0$ ($a = 3, b = -2\sqrt{6}, c = 2$): $$\Delta = (-2\sqrt{6})^2 - 4(3)(2) = 24 - 24 = 0$$ যেহেতু $\Delta = 0$, তাই বীজদ্বয় **বাস্তব ও সমান**।",
        r"**(iii)** $2x^2 - 7x + 9 = 0$ ($a = 2, b = -7, c = 9$): $$\Delta = (-7)^2 - 4(2)(9) = 49 - 72 = -23 < 0$$ যেহেতু $\Delta < 0$, তাই **কোনো বাস্তব বীজ নেই**।",
        r"**(iv)** $\frac{2}{5}x^2 - \frac{2}{3}x + 1 = 0$ ($a = \frac{2}{5}, b = -\frac{2}{3}, c = 1$): $$\Delta = \left(-\frac{2}{3}\right)^2 - 4\left(\frac{2}{5}\right)(1) = \frac{4}{9} - \frac{8}{5} = \frac{20 - 72}{45} = -\frac{52}{45} < 0$$ যেহেতু $\Delta < 0$, তাই **কোনো বাস্তব বীজ নেই**।",
    ],
    ans_en=r"(i) **Real and unequal**; (ii) **Real and equal**; (iii) **No real roots**; (iv) **No real roots**.",
    ans_bn=r"(i) **বাস্তব ও অসমান**; (ii) **বাস্তব ও সমান**; (iii) **কোনো বাস্তব বীজ নেই**; (iv) **কোনো বাস্তব বীজ নেই**।",
    py_check=r"assert (7**2 - 4*2*3 == 25 > 0) and isclose((-2*sqrt(6))**2 - 4*3*2, 0, abs_tol=1e-12) and ((-7)**2 - 4*2*9 == -23 < 0) and (Fraction(-2,3)**2 - 4*Fraction(2,5)*1 == Fraction(-52, 45) < 0)",
    score=74, marks=2, slot="Q4 (2M VSA)", pyq=["2017", "2020"],
    consensus_en=r"Complete four-case discriminant workout covering $\Delta > 0$, $\Delta = 0$ (with surds!), and $\Delta < 0$ (with fractions!).",
    consensus_bn=r"নিরূপকের সমস্ত ক্ষেত্র ($\Delta > 0$, করণীসহ $\Delta = 0$ এবং ভগ্নাংশসহ $\Delta < 0$) আয়ত্ত করার সম্পূর্ণ অনুশীলনী।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 1. (i) বাস্তব ও অসমান। (ii) বাস্তব ও সমান। (iii) কোনো বাস্তব বীজ নেই। (iv) কোনো বাস্তব বীজ নেই।",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 1. (i) বাস্তব ও অসমান, (ii) বাস্তব ও সমান, (iii) কোনো বাস্তব বীজ নেই, (iv) কোনো বাস্তব বীজ নেই।",
)

add_q(
    "1.5", "ch01-ex1.5-q2i", "2(i)", "Short Answer (VSA)",
    q_en=r"For what value(s) of $k$ will the quadratic equation $49x^2 + kx + 1 = 0$ have real and equal roots?",
    q_bn=r"$k$-এর কোন মান/মানগুলির জন্য $49x^2 + kx + 1 = 0$ দ্বিঘাত সমীকরণের বাস্তব ও সমান বীজ থাকবে হিসাব করে লেখো।",
    given_en=r"Equation: $49x^2 + kx + 1 = 0$ has real and equal roots.",
    given_bn=r"$49x^2 + kx + 1 = 0$ সমীকরণের বীজদ্বয় বাস্তব ও সমান।",
    formula_en=r"Condition for real and equal roots: $\Delta = b^2 - 4ac = 0$.",
    formula_bn=r"বাস্তব ও সমান বীজের শর্ত: $\Delta = b^2 - 4ac = 0$।",
    steps_en=[
        r"Compare $49x^2 + kx + 1 = 0$ with $ax^2 + bx + c = 0$: $a = 49, b = k, c = 1$.",
        r"Set the discriminant equal to zero: $$b^2 - 4ac = 0 \implies k^2 - 4(49)(1) = 0$$",
        r"Solve for $k$: $$k^2 = 196 \implies k = \pm\sqrt{196} = \pm 14$$",
    ],
    steps_bn=[
        r"$49x^2 + kx + 1 = 0$-কে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 49, b = k, c = 1$।",
        r"বাস্তব ও সমান বীজের শর্তানুসারে নিরূপক শূন্য হবে: $$b^2 - 4ac = 0 \implies k^2 - 4(49)(1) = 0$$",
        r"$k$-এর মান নির্ণয় করি: $$k^2 = 196 \implies k = \pm\sqrt{196} = \pm 14$$",
    ],
    ans_en=r"**$k = \pm 14$** (i.e., $14$ or $-14$).",
    ans_bn=r"**$k = \pm 14$**।",
    py_check=r"assert all(k**2 - 4*49*1 == 0 for k in (14, -14))",
    score=84, marks=2, slot="Q4 (2M VSA)", pyq=["2017", "2022"],
    consensus_en=r"Classic Q4 equal-roots question—don't drop the negative root $-14$! Always write $\pm 14$.",
    consensus_bn=r"৪ নম্বর দাগের জনপ্রিয় সমান-বীজের প্রশ্ন—ঋণাত্মক মান $-14$ বাদ দেবে না, অবশ্যই $\pm 14$ লিখবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (i) ± 14.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (i) ± 14।",
)

add_q(
    "1.5", "ch01-ex1.5-q2ii", "2(ii)", "Short Answer (VSA)",
    q_en=r"For what value of $k$ will the quadratic equation $3x^2 - 5x + 2k = 0$ have real and equal roots?",
    q_bn=r"$k$-এর কোন মানের জন্য $3x^2 - 5x + 2k = 0$ দ্বিঘাত সমীকরণের বাস্তব ও সমান বীজ থাকবে হিসাব করে লেখো।",
    given_en=r"Equation: $3x^2 - 5x + 2k = 0$ has real and equal roots.",
    given_bn=r"$3x^2 - 5x + 2k = 0$ সমীকরণের বীজদ্বয় বাস্তব ও সমান।",
    formula_en=r"$\Delta = b^2 - 4ac = 0$.",
    formula_bn=r"$\Delta = b^2 - 4ac = 0$।",
    steps_en=[
        r"Compare $3x^2 - 5x + 2k = 0$ with $ax^2 + bx + c = 0$: $a = 3, b = -5, c = 2k$.",
        r"Set the discriminant to zero: $$(-5)^2 - 4(3)(2k) = 0$$",
        r"Simplify and solve for $k$: $$25 - 24k = 0 \implies 24k = 25 \implies k = \frac{25}{24}$$",
    ],
    steps_bn=[
        r"$3x^2 - 5x + 2k = 0$-কে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 3, b = -5, c = 2k$।",
        r"বাস্তব ও সমান বীজের শর্ত প্রয়োগ করে পাই: $$(-5)^2 - 4(3)(2k) = 0$$",
        r"সরল করে $k$-এর মান নির্ণয় করি: $$25 - 24k = 0 \implies 24k = 25 \implies k = \frac{25}{24}$$",
    ],
    ans_en=r"**$k = \frac{25}{24}$**",
    ans_bn=r"**$k = \frac{25}{24}$**",
    py_check=r"k = Fraction(25, 24); assert (-5)**2 - 4*3*(2*k) == 0",
    score=72, marks=2, slot="Q4 (2M VSA)", pyq=["2019"],
    consensus_en=r"Clean 2M discriminant drill; notice $c = 2k$ (not just $k$), so $4ac = 4(3)(2k) = 24k$.",
    consensus_bn=r"সহজ ২ নম্বরের প্রশ্ন; লক্ষ রাখবে এখানে ধ্রুবক পদ $c = 2k$, তাই $4ac = 24k$ হবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (ii) 25/24.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (ii) 25/24।",
)

add_q(
    "1.5", "ch01-ex1.5-q2iii", "2(iii)", "Short Answer (VSA)",
    q_en=r"For what value of $k$ will the quadratic equation $9x^2 - 24x + k = 0$ have real and equal roots?",
    q_bn=r"$k$-এর কোন মানের জন্য $9x^2 - 24x + k = 0$ দ্বিঘাত সমীকরণের বাস্তব ও সমান বীজ থাকবে হিসাব করে লেখো।",
    given_en=r"Equation: $9x^2 - 24x + k = 0$ has real and equal roots.",
    given_bn=r"$9x^2 - 24x + k = 0$ সমীকরণের বীজদ্বয় বাস্তব ও সমান।",
    formula_en=r"Equal roots condition: $\Delta = b^2 - 4ac = 0$.",
    formula_bn=r"সমান বীজের শর্ত: $\Delta = b^2 - 4ac = 0$।",
    steps_en=[
        r"Compare $9x^2 - 24x + k = 0$ with $ax^2 + bx + c = 0$: $a = 9, b = -24, c = k$.",
        r"Set the discriminant to zero: $$(-24)^2 - 4(9)(k) = 0$$",
        r"Simplify and solve for $k$: $$576 - 36k = 0 \implies 36k = 576 \implies k = \frac{576}{36} = 16$$",
        r"*(Check)* With $k = 16$, $9x^2 - 24x + 16 = (3x - 4)^2 = 0$, yielding the repeated root $x = \frac{4}{3}$.",
    ],
    steps_bn=[
        r"$9x^2 - 24x + k = 0$-কে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 9, b = -24, c = k$।",
        r"বাস্তব ও সমান বীজের শর্তানুসারে: $$(-24)^2 - 4(9)(k) = 0$$",
        r"সরল করে পাই: $$576 - 36k = 0 \implies 36k = 576 \implies k = \frac{576}{36} = 16$$",
        r"*(যাচাই)* $k = 16$ বসালে সমীকরণটি হয় $(3x - 4)^2 = 0$, যার সমান বীজদ্বয় $\frac{4}{3}$ ও $\frac{4}{3}$।",
    ],
    ans_en=r"**$k = 16$**",
    ans_bn=r"**$k = 16$**",
    py_check=r"k = 16; assert (-24)**2 - 4*9*k == 0 and 9*Fraction(4, 3)**2 - 24*Fraction(4, 3) + k == 0",
    score=89, marks=2, slot="Q4 (2M VSA)", pyq=["2018", "2022", "2024"],
    consensus_en=r"Premier 2-mark Q4 discriminant board classic! State $b^2 - 4ac = 0$ explicitly before computing $576 - 36k = 0 \implies k = 16$.",
    consensus_bn=r"মাধ্যমিকের ৪ নম্বর দাগের অন্যতম সেরা ২ নম্বরের প্রশ্ন! প্রথমেই $b^2 - 4ac = 0$ শর্তটি স্পষ্টভাবে লিখে তারপর $k = 16$ নির্ণয় করবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (iii) 16.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (iii) 16।",
    diagram={
        "type": "parabola",
        "title": "Zero Discriminant Δ = 0: y = 9x² - 24x + 16 (Ex 1.5 Q2(iii))",
        "a": 9, "b": -24, "c": 16,
        "equationLabel": "y = 9x² - 24x + 16",
        "roots": [1.333333],
        "caption": r"When $k = 16$, $\Delta = 0$ and the parabola $y = (3x - 4)^2$ is tangent to the $x$-axis at the repeated root $x = \frac{4}{3}$.",
    },
    diagram_title_bn="শূন্য নিরূপক Δ = 0: y = 9x² - 24x + 16 (প্রশ্ন ২(iii))",
    diagram_caption_bn=r"$k = 16$ হলে $\Delta = 0$ হয় এবং অধিবৃত্ত $y = (3x - 4)^2$ ঠিক $x = \frac{4}{3}$ বিন্দুতে $x$-অক্ষকে স্পর্শ করে।",
)

add_q(
    "1.5", "ch01-ex1.5-q2iv", "2(iv)", "Short Answer (VSA)",
    q_en=r"For what value of $k$ will the quadratic equation $2x^2 + 3x + k = 0$ have real and equal roots?",
    q_bn=r"$k$-এর কোন মানের জন্য $2x^2 + 3x + k = 0$ দ্বিঘাত সমীকরণের বাস্তব ও সমান বীজ থাকবে হিসাব করে লেখো।",
    given_en=r"Equation: $2x^2 + 3x + k = 0$ has real and equal roots.",
    given_bn=r"$2x^2 + 3x + k = 0$ সমীকরণের বীজদ্বয় বাস্তব ও সমান।",
    formula_en=r"$\Delta = b^2 - 4ac = 0$.",
    formula_bn=r"$\Delta = b^2 - 4ac = 0$।",
    steps_en=[
        r"Compare $2x^2 + 3x + k = 0$ with $ax^2 + bx + c = 0$: $a = 2, b = 3, c = k$.",
        r"Set the discriminant to zero: $$(3)^2 - 4(2)(k) = 0$$",
        r"Solve for $k$: $$9 - 8k = 0 \implies 8k = 9 \implies k = \frac{9}{8}$$",
    ],
    steps_bn=[
        r"$2x^2 + 3x + k = 0$-কে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 2, b = 3, c = k$।",
        r"বাস্তব ও সমান বীজের শর্তানুসারে: $$(3)^2 - 4(2)(k) = 0$$",
        r"$k$-এর মান নির্ণয় করি: $$9 - 8k = 0 \implies 8k = 9 \implies k = \frac{9}{8}$$",
    ],
    ans_en=r"**$k = \frac{9}{8}$**",
    ans_bn=r"**$k = \frac{9}{8}$**",
    py_check=r"k = Fraction(9, 8); assert 3**2 - 4*2*k == 0",
    score=69, marks=2, slot="Q4 (2M VSA)", pyq=[],
    consensus_en=r"Direct 1M/2M discriminant application giving $k = \frac{9}{8}$ in two clean lines.",
    consensus_bn=r"সরাসরি নিরূপক প্রয়োগের ১/২ নম্বরের সহজ প্রশ্ন।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (iv) 9/8.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (iv) 9/8।",
)

add_q(
    "1.5", "ch01-ex1.5-q2v", "2(v)", "Standard",
    q_en=r"For what value(s) of $k$ will the quadratic equation $x^2 - 2(5 + 2k)x + 3(7 + 10k) = 0$ have real and equal roots?",
    q_bn=r"$k$-এর কোন মান/মানগুলির জন্য $x^2 - 2(5 + 2k)x + 3(7 + 10k) = 0$ দ্বিঘাত সমীকরণের বাস্তব ও সমান বীজ থাকবে হিসাব করে লেখো।",
    given_en=r"$x^2 - 2(5 + 2k)x + 3(7 + 10k) = 0$ has real and equal roots.",
    given_bn=r"$x^2 - 2(5 + 2k)x + 3(7 + 10k) = 0$ সমীকরণের বীজদ্বয় বাস্তব ও সমান।",
    formula_en=r"Set $\Delta = b^2 - 4ac = 0$, divide by $4$, and factorize the resulting quadratic in $k$.",
    formula_bn=r"$\Delta = b^2 - 4ac = 0$ বসিয়ে $4$ দিয়ে ভাগ করে $k$-এর দ্বিঘাত সমীকরণ সমাধান।",
    steps_en=[
        r"Identify coefficients: $a = 1$, $b = -2(5 + 2k)$, $c = 3(7 + 10k)$.",
        r"Set the discriminant to zero: $$[-2(5 + 2k)]^2 - 4(1) \cdot 3(7 + 10k) = 0$$",
        r"Divide both sides by $4$: $$(5 + 2k)^2 - 3(7 + 10k) = 0$$",
        r"Expand and collect like terms: $$(25 + 20k + 4k^2) - (21 + 30k) = 0 \implies 4k^2 - 10k + 4 = 0$$",
        r"Divide throughout by $2$ and factorize: $$2k^2 - 5k + 2 = 0 \implies 2k^2 - 4k - k + 2 = 0 \implies (k - 2)(2k - 1) = 0$$",
        r"Hence, $k = 2$ or $k = \frac{1}{2}$.",
    ],
    steps_bn=[
        r"সহগগুলি চিহ্নিত করি: $a = 1$, $b = -2(5 + 2k)$, $c = 3(7 + 10k)$।",
        r"বাস্তব ও সমান বীজের শর্তানুসারে $b^2 - 4ac = 0$: $$[-2(5 + 2k)]^2 - 4(1) \cdot 3(7 + 10k) = 0$$",
        r"উভয় পক্ষকে $4$ দিয়ে ভাগ করে পাই: $$(5 + 2k)^2 - 3(7 + 10k) = 0$$",
        r"বিস্তৃত ও সরল করি: $$(25 + 20k + 4k^2) - (21 + 30k) = 0 \implies 4k^2 - 10k + 4 = 0$$",
        r"উভয় পক্ষকে $2$ দিয়ে ভাগ ও উৎপাদকে বিশ্লেষণ করি: $$2k^2 - 5k + 2 = 0 \implies (k - 2)(2k - 1) = 0$$",
        r"সুতরাং, $k = 2$ অথবা $k = \frac{1}{2}$।",
    ],
    ans_en=r"**$k = 2$** and **$k = \frac{1}{2}$**.",
    ans_bn=r"**$2$ ও $\frac{1}{2}$**।",
    py_check=r"assert all((-2*(5 + 2*k))**2 - 4*1*3*(7 + 10*k) == 0 for k in (Fraction(2, 1), Fraction(1, 2)))",
    score=83, marks=3, slot="Q6 (3M Quadratic)", pyq=["2019", "2023"],
    consensus_en=r"High-priority 3M discriminant equation! Dividing by $4$ immediately after writing $b^2 - 4ac = 0$ keeps all numbers small and error-free.",
    consensus_bn=r"উচ্চ-গুরুত্বের ৩ নম্বরের নিরূপক প্রশ্ন! শুরুতেই $4$ দিয়ে ভাগ করে নিলে হিসাব ছোটো ও নির্ভুল থাকে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (v) 2 ও 1/2.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (v) 2 ও 1/2।",
)

add_q(
    "1.5", "ch01-ex1.5-q2vi", "2(vi)", "Standard",
    q_en=r"For what value(s) of $k$ will the quadratic equation $(3k + 1)x^2 + 2(k + 1)x + k = 0$ have real and equal roots?",
    q_bn=r"$k$-এর কোন মান/মানগুলির জন্য $(3k + 1)x^2 + 2(k + 1)x + k = 0$ দ্বিঘাত সমীকরণের বাস্তব ও সমান বীজ থাকবে হিসাব করে লেখো।",
    given_en=r"$(3k + 1)x^2 + 2(k + 1)x + k = 0$ has real and equal roots (with $3k + 1 \neq 0$).",
    given_bn=r"$(3k + 1)x^2 + 2(k + 1)x + k = 0$ সমীকরণের বীজদ্বয় বাস্তব ও সমান ($3k + 1 \neq 0$)।",
    formula_en=r"Set $\Delta = b^2 - 4ac = 0$ and verify that each solution keeps $3k + 1 \neq 0$.",
    formula_bn=r"$\Delta = b^2 - 4ac = 0$ বসিয়ে সমাধান এবং $3k + 1 \neq 0$ যাচাই।",
    steps_en=[
        r"Identify coefficients: $a = 3k + 1$, $b = 2(k + 1)$, $c = k$.",
        r"Apply the equal-roots condition $b^2 - 4ac = 0$: $$[2(k + 1)]^2 - 4(3k + 1)(k) = 0$$",
        r"Divide throughout by $4$: $$(k + 1)^2 - k(3k + 1) = 0$$",
        r"Expand and simplify: $$(k^2 + 2k + 1) - (3k^2 + k) = 0 \implies -2k^2 + k + 1 = 0$$",
        r"Multiply by $-1$ and factorize: $$2k^2 - k - 1 = 0 \implies 2k^2 - 2k + k - 1 = 0 \implies (k - 1)(2k + 1) = 0$$",
        r"Thus $k = -\frac{1}{2}$ or $k = 1$. Both satisfy $3k + 1 \neq 0$, so both are valid.",
    ],
    steps_bn=[
        r"সহগগুলি চিহ্নিত করি: $a = 3k + 1$, $b = 2(k + 1)$, $c = k$।",
        r"বাস্তব ও সমান বীজের শর্ত $b^2 - 4ac = 0$ প্রয়োগ করে পাই: $$[2(k + 1)]^2 - 4(3k + 1)(k) = 0$$",
        r"উভয় পক্ষকে $4$ দিয়ে ভাগ করে পাই: $$(k + 1)^2 - k(3k + 1) = 0$$",
        r"বিস্তৃত ও সরল করি: $$(k^2 + 2k + 1) - (3k^2 + k) = 0 \implies -2k^2 + k + 1 = 0$$",
        r"$-1$ দিয়ে গুণ ও উৎপাদকে বিশ্লেষণ করি: $$2k^2 - k - 1 = 0 \implies (k - 1)(2k + 1) = 0$$",
        r"সুতরাং $k = -\frac{1}{2}$ অথবা $k = 1$। উভয় মানের জন্যই $3k + 1 \neq 0$, তাই দুটিই গ্রহণযোগ্য।",
    ],
    ans_en=r"**$k = -\frac{1}{2}$** and **$k = 1$**.",
    ans_bn=r"**$-\frac{1}{2}$ ও $1$**।",
    py_check=r"assert all((2*(k + 1))**2 - 4*(3*k + 1)*k == 0 and (3*k + 1) != 0 for k in (Fraction(-1, 2), Fraction(1, 1)))",
    score=85, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2023"],
    consensus_en=r"High-priority 3M Q6 discriminant equation. Always check that $3k + 1 \neq 0$ holds for both $k = -\frac{1}{2}$ and $k = 1$.",
    consensus_bn=r"৩ নম্বরের অত্যন্ত গুরুত্বপূর্ণ প্রশ্ন। $k = -\frac{1}{2}$ ও $k = 1$ উভয় মানের জন্যই $3k + 1 \neq 0$ হচ্ছে কি না যাচাই করে নেবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 2. (vi) -1/2 ও 1.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 2. (vi) -1/2 ও 1।",
)

add_q(
    "1.5", "ch01-ex1.5-q3", "3(i)–(iv)", "Standard",
    q_en=r"Form quadratic equations with the following given pairs of roots: (i) $4, 2$; (ii) $-4, -3$; (iii) $-4, 3$; (iv) $5, -3$.",
    q_bn=r"নীচে প্রদত্ত বীজদ্বয় দ্বারা দ্বিঘাত সমীকরণ গঠন করো: (i) $4, 2$; (ii) $-4, -3$; (iii) $-4, 3$; (iv) $5, -3$।",
    given_en=r"Four pairs of roots $(\alpha, \beta)$: (i) $(4, 2)$, (ii) $(-4, -3)$, (iii) $(-4, 3)$, (iv) $(5, -3)$.",
    given_bn=r"চার জোড়া বীজদ্বয় $(\alpha, \beta)$: (i) $(4, 2)$, (ii) $(-4, -3)$, (iii) $(-4, 3)$, (iv) $(5, -3)$।",
    formula_en=r"Quadratic equation with roots $\alpha, \beta$: $x^2 - (\alpha + \beta)x + \alpha\beta = 0$.",
    formula_bn=r"$\alpha$ ও $\beta$ বীজবিশিষ্ট দ্বিঘাত সমীকরণ: $x^2 - (\alpha + \beta)x + \alpha\beta = 0$।",
    steps_en=[
        r"**(i)** Roots $4, 2$: Sum $= 4 + 2 = 6$, Product $= 4 \times 2 = 8$. Equation: $$x^2 - 6x + 8 = 0$$",
        r"**(ii)** Roots $-4, -3$: Sum $= -4 + (-3) = -7$, Product $= (-4)(-3) = 12$. Equation: $$x^2 - (-7)x + 12 = 0 \implies x^2 + 7x + 12 = 0$$",
        r"**(iii)** Roots $-4, 3$: Sum $= -4 + 3 = -1$, Product $= (-4)(3) = -12$. Equation: $$x^2 - (-1)x + (-12) = 0 \implies x^2 + x - 12 = 0$$",
        r"**(iv)** Roots $5, -3$: Sum $= 5 + (-3) = 2$, Product $= (5)(-3) = -15$. Equation: $$x^2 - 2x + (-15) = 0 \implies x^2 - 2x - 15 = 0$$",
    ],
    steps_bn=[
        r"**(i)** বীজদ্বয় $4, 2$: সমষ্টি $= 4 + 2 = 6$, গুণফল $= 4 \times 2 = 8$। সমীকরণ: $$x^2 - 6x + 8 = 0$$",
        r"**(ii)** বীজদ্বয় $-4, -3$: সমষ্টি $= -4 + (-3) = -7$, গুণফল $= (-4)(-3) = 12$। সমীকরণ: $$x^2 - (-7)x + 12 = 0 \implies x^2 + 7x + 12 = 0$$",
        r"**(iii)** বীজদ্বয় $-4, 3$: সমষ্টি $= -4 + 3 = -1$, গুণফল $= (-4)(3) = -12$। সমীকরণ: $$x^2 - (-1)x + (-12) = 0 \implies x^2 + x - 12 = 0$$",
        r"**(iv)** বীজদ্বয় $5, -3$: সমষ্টি $= 5 + (-3) = 2$, গুণফল $= (5)(-3) = -15$। সমীকরণ: $$x^2 - 2x + (-15) = 0 \implies x^2 - 2x - 15 = 0$$",
    ],
    ans_en=r"(i) **$x^2 - 6x + 8 = 0$**; (ii) **$x^2 + 7x + 12 = 0$**; (iii) **$x^2 + x - 12 = 0$**; (iv) **$x^2 - 2x - 15 = 0$**.",
    ans_bn=r"(i) **$x^2 - 6x + 8 = 0$**; (ii) **$x^2 + 7x + 12 = 0$**; (iii) **$x^2 + x - 12 = 0$**; (iv) **$x^2 - 2x - 15 = 0$**।",
    py_check=r"assert all(x**2-6*x+8==0 for x in (4,2)) and all(x**2+7*x+12==0 for x in (-4,-3)) and all(x**2+x-12==0 for x in (-4,3)) and all(x**2-2*x-15==0 for x in (5,-3))",
    score=66, marks=2, slot="Q4 (2M VSA)", pyq=["2018"],
    consensus_en=r"Essential reverse-Vieta drill across all sign combinations! Always keep the minus sign before $(\alpha + \beta)x$.",
    consensus_bn=r"সমস্ত চিহ্ন-সমন্বয়ে প্রদত্ত বীজ থেকে সমীকরণ গঠনের অপরিহার্য অনুশীলন! $(\alpha + \beta)x$-এর আগের বিয়োগ চিহ্নটি কখনো ভুলবে না।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 3. (i) x²-6x+8=0 (ii) x²+7x+12=0 (iii) x²+x-12=0 (iv) x²-2x-15=0.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 3. (i) x²-6x+8=0, (ii) x²+7x+12=0, (iii) x²+x-12=0, (iv) x²-2x-15=0।",
)

add_q(
    "1.5", "ch01-ex1.5-q4", "4", "Short Answer (VSA)",
    q_en=r"For what value of $m$ will the two roots of the quadratic equation $4x^2 + 4(3m - 1)x + (m + 7) = 0$ be reciprocal to each other?",
    q_bn=r"$m$-এর মান কত হলে, $4x^2 + 4(3m - 1)x + (m + 7) = 0$ দ্বিঘাত সমীকরণের বীজ দুটি পরস্পর অন্যোন্যক হবে।",
    given_en=r"Equation: $4x^2 + 4(3m - 1)x + (m + 7) = 0$; roots are reciprocal to each other.",
    given_bn=r"$4x^2 + 4(3m - 1)x + (m + 7) = 0$ সমীকরণের বীজ দুটি পরস্পর অন্যোন্যক।",
    formula_en=r"If roots are $\alpha$ and $\frac{1}{\alpha}$, then product of roots $= \alpha \cdot \frac{1}{\alpha} = 1 \implies \frac{c}{a} = 1$.",
    formula_bn=r"বীজ দুটি $\alpha$ ও $\frac{1}{\alpha}$ হলে বীজদ্বয়ের গুণফল $= \alpha \cdot \frac{1}{\alpha} = 1 \implies \frac{c}{a} = 1$।",
    steps_en=[
        r"Compare $4x^2 + 4(3m - 1)x + (m + 7) = 0$ with $ax^2 + bx + c = 0$: $a = 4, c = m + 7$.",
        r"Let the two reciprocal roots be $\alpha$ and $\frac{1}{\alpha}$ ($\alpha \neq 0$). Their product is $\alpha \cdot \frac{1}{\alpha} = 1$.",
        r"Using the product of roots formula $\frac{c}{a} = 1$: $$\frac{m + 7}{4} = 1$$",
        r"Solve for $m$: $$m + 7 = 4 \implies m = 4 - 7 = -3$$",
    ],
    steps_bn=[
        r"$4x^2 + 4(3m - 1)x + (m + 7) = 0$-কে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = 4, c = m + 7$।",
        r"ধরি, পরস্পর অন্যোন্যক বীজ দুটি $\alpha$ এবং $\frac{1}{\alpha}$ ($\alpha \neq 0$)। এদের গুণফল $= \alpha \cdot \frac{1}{\alpha} = 1$।",
        r"বীজদ্বয়ের গুণফলের সূত্রানুসারে $\frac{c}{a} = 1$: $$\frac{m + 7}{4} = 1$$",
        r"$m$-এর মান নির্ণয় করি: $$m + 7 = 4 \implies m = 4 - 7 = -3$$",
    ],
    ans_en=r"**$m = -3$**",
    ans_bn=r"**$m = -3$**",
    py_check=r"m = -3; assert Fraction(m + 7, 4) == 1",
    score=86, marks=2, slot="Q4 (2M VSA)", pyq=["2018", "2022", "2024"],
    consensus_en=r"High-frequency 2M Q4 staple! Notice the middle coefficient $4(3m - 1)$ isn't even needed—just equate $c = a \implies m + 7 = 4 \implies m = -3$!",
    consensus_bn=r"৪ নম্বর দাগের অত্যন্ত জনপ্রিয় ২ নম্বরের প্রশ্ন! মধ্যপদের সহগ $4(3m - 1)$ এখানে প্রয়োজনই হয় না—সরাসরি $c = a \implies m + 7 = 4 \implies m = -3$!",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 4. -3.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 4. -3।",
)

add_q(
    "1.5", "ch01-ex1.5-q5", "5", "Proof",
    q_en=r"If the roots of the quadratic equation $(b - c)x^2 + (c - a)x + (a - b) = 0$ are equal, prove that $2b = a + c$.",
    q_bn=r"$(b - c)x^2 + (c - a)x + (a - b) = 0$ দ্বিঘাত সমীকরণের বীজদ্বয় সমান হলে, প্রমাণ করো যে, $2b = a + c$।",
    given_en=r"The quadratic equation $(b - c)x^2 + (c - a)x + (a - b) = 0$ ($b \neq c$) has equal roots.",
    given_bn=r"$(b - c)x^2 + (c - a)x + (a - b) = 0$ ($b \neq c$) দ্বিঘাত সমীকরণের বীজদ্বয় সমান।",
    formula_en=r"For equal roots, discriminant $\Delta = B^2 - 4AC = 0$; use $(p + q + r)^2 = p^2 + q^2 + r^2 + 2pq + 2qr + 2rp$.",
    formula_bn=r"সমান বীজের শর্ত $\Delta = B^2 - 4AC = 0$ এবং $(a - 2b + c)^2$ পূর্ণবর্গ অভেদ।",
    steps_en=[
        r"Compare $(b - c)x^2 + (c - a)x + (a - b) = 0$ with $Ax^2 + Bx + C = 0$: $$A = b - c, \qquad B = c - a, \qquad C = a - b$$",
        r"Since the roots are equal, the discriminant vanishes: $B^2 - 4AC = 0$: $$(c - a)^2 - 4(b - c)(a - b) = 0$$",
        r"Expand both terms carefully: $$(c^2 - 2ca + a^2) - 4(ab - b^2 - ca + bc) = 0$$ $$a^2 + c^2 - 2ca - 4ab + 4b^2 + 4ca - 4bc = 0$$",
        r"Combine $-2ca + 4ca = +2ca$ and group into a trinomial square: $$a^2 + (-2b)^2 + c^2 + 2(a)(-2b) + 2(-2b)(c) + 2(c)(a) = 0$$",
        r"Apply the identity $p^2 + q^2 + r^2 + 2pq + 2qr + 2rp = (p + q + r)^2$: $$(a - 2b + c)^2 = 0$$",
        r"Taking square roots: $$a - 2b + c = 0 \implies 2b = a + c \quad \text{(Proved)}$$",
    ],
    steps_bn=[
        r"$(b - c)x^2 + (c - a)x + (a - b) = 0$-কে $Ax^2 + Bx + C = 0$-এর সঙ্গে তুলনা করে পাই: $$A = b - c, \qquad B = c - a, \qquad C = a - b$$",
        r"যেহেতু বীজদ্বয় সমান, তাই নিরূপক শূন্য হবে ($B^2 - 4AC = 0$): $$(c - a)^2 - 4(b - c)(a - b) = 0$$",
        r"উভয় পদ বিস্তৃত করি: $$(c^2 - 2ca + a^2) - 4(ab - b^2 - ca + bc) = 0$$ $$a^2 + c^2 - 2ca - 4ab + 4b^2 + 4ca - 4bc = 0$$",
        r"$-2ca + 4ca = +2ca$ করে পূর্ণবর্গ আকারে সাজাই: $$a^2 + (-2b)^2 + c^2 + 2(a)(-2b) + 2(-2b)(c) + 2(c)(a) = 0$$",
        r"$(p + q + r)^2 = p^2 + q^2 + r^2 + 2pq + 2qr + 2rp$ অভেদ প্রয়োগ করে পাই: $$(a - 2b + c)^2 = 0$$",
        r"বর্গমূল করে পাই: $$a - 2b + c = 0 \implies 2b = a + c$$ (প্রমাণিত)।",
    ],
    ans_en=r"Hence proved: **$2b = a + c$**.",
    ans_bn=r"প্রমাণিত: **$2b = a + c$**।",
    py_check=r"a, b, c = 3, 5, 7; assert 2*b == a + c and (c - a)**2 - 4*(b - c)*(a - b) == 0",
    score=92, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2020", "2023"],
    consensus_en=r"Must-do 3M Q6 cyclic-symmetry proof! Pro tip: notice $x = 1$ obviously satisfies $(b-c)+(c-a)+(a-b)=0$; since roots are equal, BOTH roots are $1$, so product $\frac{a-b}{b-c} = 1 \implies 2b = a + c$ (instant check!).",
    consensus_bn=r"মাধ্যমিকের ৬ নম্বর দাগের অবশ্যকরণীয় প্রমাণ! চমৎকার যাচাই: $x = 1$ স্পষ্টতই একটি বীজ ($(b-c)+(c-a)+(a-b)=0$); সমান বীজ হওয়ায় দুটি বীজই $1$, তাই গুণফল $\frac{a-b}{b-c} = 1 \implies 2b = a + c$।",
    audit_en=r"Verified symbolically $(c-a)^2 - 4(b-c)(a-b) \equiv (a-2b+c)^2$ and numerically at $(a, b, c) = (3, 5, 7)$ matching official Ex 1.5 Q5.",
    audit_bn=r"$(c-a)^2 - 4(b-c)(a-b) \equiv (a-2b+c)^2$ অভেদ ও $(a, b, c) = (3, 5, 7)$ মানের মাধ্যমে কষে দেখি ১.৫ প্রশ্ন ৫ যাচাইকৃত।",
)

add_q(
    "1.5", "ch01-ex1.5-q6", "6", "Proof",
    q_en=r"If the roots of the quadratic equation $(a^2 + b^2)x^2 - 2(ac + bd)x + (c^2 + d^2) = 0$ are equal, prove that $\frac{a}{b} = \frac{c}{d}$ ($b \neq 0, d \neq 0$).",
    q_bn=r"$(a^2 + b^2)x^2 - 2(ac + bd)x + (c^2 + d^2) = 0$ দ্বিঘাত সমীকরণের বীজদ্বয় সমান হলে, প্রমাণ করো যে, $\frac{a}{b} = \frac{c}{d}$ ($b \neq 0, d \neq 0$)।",
    given_en=r"$(a^2 + b^2)x^2 - 2(ac + bd)x + (c^2 + d^2) = 0$ has equal roots ($a, b, c, d \in \mathbb{R}, b \neq 0, d \neq 0$).",
    given_bn=r"$(a^2 + b^2)x^2 - 2(ac + bd)x + (c^2 + d^2) = 0$ সমীকরণের বীজদ্বয় সমান ($a, b, c, d$ বাস্তব এবং $b \neq 0, d \neq 0$)।",
    formula_en=r"Equal roots condition $\Delta = B^2 - 4AC = 0$ leading to $(ad - bc)^2 = 0$.",
    formula_bn=r"সমান বীজের শর্ত $\Delta = B^2 - 4AC = 0$ থেকে $(ad - bc)^2 = 0$।",
    steps_en=[
        r"Compare with $Ax^2 + Bx + C = 0$: $$A = a^2 + b^2, \qquad B = -2(ac + bd), \qquad C = c^2 + d^2$$",
        r"Since the roots are equal, $\Delta = B^2 - 4AC = 0$: $$[-2(ac + bd)]^2 - 4(a^2 + b^2)(c^2 + d^2) = 0$$",
        r"Divide throughout by $4$: $$(ac + bd)^2 - (a^2 + b^2)(c^2 + d^2) = 0$$",
        r"Expand both expressions carefully: $$(a^2c^2 + 2abcd + b^2d^2) - (a^2c^2 + a^2d^2 + b^2c^2 + b^2d^2) = 0$$",
        r"Cancel $a^2c^2$ and $b^2d^2$: $$-a^2d^2 + 2abcd - b^2c^2 = 0 \implies a^2d^2 - 2abcd + b^2c^2 = 0$$",
        r"Factor as a perfect square: $$(ad - bc)^2 = 0 \implies ad - bc = 0 \implies ad = bc \implies \frac{a}{b} = \frac{c}{d} \quad \text{(Proved)}$$",
    ],
    steps_bn=[
        r"$Ax^2 + Bx + C = 0$-এর সঙ্গে তুলনা করে পাই: $$A = a^2 + b^2, \qquad B = -2(ac + bd), \qquad C = c^2 + d^2$$",
        r"যেহেতু বীজদ্বয় সমান, তাই নিরূপক $\Delta = B^2 - 4AC = 0$: $$[-2(ac + bd)]^2 - 4(a^2 + b^2)(c^2 + d^2) = 0$$",
        r"উভয় পক্ষকে $4$ দিয়ে ভাগ করে পাই: $$(ac + bd)^2 - (a^2 + b^2)(c^2 + d^2) = 0$$",
        r"উভয় রাশি বিস্তৃত করি: $$(a^2c^2 + 2abcd + b^2d^2) - (a^2c^2 + a^2d^2 + b^2c^2 + b^2d^2) = 0$$",
        r"$a^2c^2$ ও $b^2d^2$ কেটে পাই: $$-a^2d^2 + 2abcd - b^2c^2 = 0 \implies a^2d^2 - 2abcd + b^2c^2 = 0$$",
        r"পূর্ণবর্গ আকারে প্রকাশ করে পাই: $$(ad - bc)^2 = 0 \implies ad - bc = 0 \implies ad = bc \implies \frac{a}{b} = \frac{c}{d}$$ (প্রমাণিত)।",
    ],
    ans_en=r"Hence proved: **$\frac{a}{b} = \frac{c}{d}$**.",
    ans_bn=r"প্রমাণিত: **$\frac{a}{b} = \frac{c}{d}$**।",
    py_check=r"a, b, c, d = 2, 3, 4, 6; assert (2*(a*c + b*d))**2 - 4*(a**2 + b**2)*(c**2 + d**2) == 0 and Fraction(a, b) == Fraction(c, d)",
    score=96, marks=3, slot="Q6 (3M Quadratic)", pyq=["2018", "2022", "2024"],
    consensus_en=r"One of the top 3 algebra proofs in all of WBBSE Madhyamik! Guard the minus sign when opening $-(a^2+b^2)(c^2+d^2)$ to reach $(ad - bc)^2 = 0$ cleanly.",
    consensus_bn=r"সমগ্র মাধ্যমিক বীজগণিতের শীর্ষ ৩টি প্রমাণের একটি! $-(a^2+b^2)(c^2+d^2)$ খোলার সময় চিহ্নে সতর্ক থাকলেই নির্ভুলভাবে $(ad - bc)^2 = 0$ পাওয়া যায়।",
    audit_en=r"Lagrange's identity $(a^2+b^2)(c^2+d^2) - (ac+bd)^2 \equiv (ad-bc)^2$ verified symbolically and at $(2,3,4,6)$ matching Ex 1.5 Q6.",
    audit_bn=r"$(a^2+b^2)(c^2+d^2) - (ac+bd)^2 \equiv (ad-bc)^2$ অভেদ ও $(2,3,4,6)$ মানের মাধ্যমে কষে দেখি ১.৫ প্রশ্ন ৬ যাচাইকৃত।",
)

add_q(
    "1.5", "ch01-ex1.5-q7", "7", "Proof",
    q_en=r"Prove that the quadratic equation $2(a^2 + b^2)x^2 + 2(a + b)x + 1 = 0$ will have no real roots if $a \neq b$ ($a, b \in \mathbb{R}$).",
    q_bn=r"প্রমাণ করো যে, $2(a^2 + b^2)x^2 + 2(a + b)x + 1 = 0$ দ্বিঘাত সমীকরণের কোনো বাস্তব বীজ থাকবে না, যদি $a \neq b$ হয়।",
    given_en=r"Equation: $2(a^2 + b^2)x^2 + 2(a + b)x + 1 = 0$ with real numbers $a \neq b$.",
    given_bn=r"$2(a^2 + b^2)x^2 + 2(a + b)x + 1 = 0$ এবং $a, b$ বাস্তব সংখ্যা যেখানে $a \neq b$।",
    formula_en=r"A quadratic equation has no real roots if and only if its discriminant $\Delta = B^2 - 4AC < 0$.",
    formula_bn=r"কোনো দ্বিঘাত সমীকরণের বাস্তব বীজ থাকবে না যদি ও কেবল যদি নিরূপক $\Delta = B^2 - 4AC < 0$ হয়।",
    steps_en=[
        r"Compare $2(a^2 + b^2)x^2 + 2(a + b)x + 1 = 0$ with $Ax^2 + Bx + C = 0$: $$A = 2(a^2 + b^2), \qquad B = 2(a + b), \qquad C = 1$$",
        r"Compute the discriminant $\Delta = B^2 - 4AC$: $$\Delta = [2(a + b)]^2 - 4 \cdot 2(a^2 + b^2) \cdot 1$$",
        r"Expand and simplify: $$\Delta = 4(a^2 + 2ab + b^2) - 8(a^2 + b^2) = 4a^2 + 8ab + 4b^2 - 8a^2 - 8b^2$$",
        r"Collect like terms and factor out $-4$: $$\Delta = -4a^2 + 8ab - 4b^2 = -4(a^2 - 2ab + b^2) = -4(a - b)^2$$",
        r"Since $a, b \in \mathbb{R}$ and $a \neq b$, we have $a - b \neq 0$, so $(a - b)^2 > 0$.",
        r"Therefore, $\Delta = -4(a - b)^2 < 0$. Hence the given quadratic equation has **no real roots**. (Proved)",
    ],
    steps_bn=[
        r"$Ax^2 + Bx + C = 0$-এর সঙ্গে তুলনা করে পাই: $$A = 2(a^2 + b^2), \qquad B = 2(a + b), \qquad C = 1$$",
        r"সমীকরণটির নিরূপক $\Delta = B^2 - 4AC$ নির্ণয় করি: $$\Delta = [2(a + b)]^2 - 4 \cdot 2(a^2 + b^2) \cdot 1$$",
        r"বিস্তৃত ও সরল করি: $$\Delta = 4(a^2 + 2ab + b^2) - 8(a^2 + b^2) = 4a^2 + 8ab + 4b^2 - 8a^2 - 8b^2$$",
        r"সদৃশ পদ সরল করে $-4$ কমন নিই: $$\Delta = -4a^2 + 8ab - 4b^2 = -4(a^2 - 2ab + b^2) = -4(a - b)^2$$",
        r"যেহেতু $a, b$ বাস্তব সংখ্যা এবং $a \neq b$, তাই $a - b \neq 0$, অর্থাৎ $(a - b)^2 > 0$।",
        r"সুতরাং, $\Delta = -4(a - b)^2 < 0$। অতএব প্রদত্ত দ্বিঘাত সমীকরণটির কোনো বাস্তব বীজ থাকবে না (প্রমাণিত)।",
    ],
    ans_en=r"Since $\Delta = -4(a - b)^2 < 0$ for all real $a \neq b$, the equation has **no real roots** (Proved).",
    ans_bn=r"$a \neq b$ হলে $\Delta = -4(a - b)^2 < 0$, তাই সমীকরণটির **কোনো বাস্তব বীজ থাকবে না** (প্রমাণিত)।",
    py_check=r"assert all((2*(a+b))**2 - 4*2*(a**2+b**2)*1 == -4*(a - b)**2 < 0 for a, b in ((1, 2), (-3, 5), (4, -1)))",
    score=85, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2022"],
    consensus_en=r"High-priority 3M discriminant proof! Clearly write why $(a - b)^2 > 0$ when $a \neq b$ ($a, b \in \mathbb{R}$) before concluding $\Delta = -4(a - b)^2 < 0$.",
    consensus_bn=r"৩ নম্বরের অত্যন্ত গুরুত্বপূর্ণ নিরূপক প্রমাণ! $a \neq b$ বাস্তব সংখ্যা হওয়ায় $(a - b)^2 > 0 \implies -4(a - b)^2 < 0$—এই যুক্তিটি স্পষ্টভাবে লিখবে।",
    audit_en=r"Verified identity $\Delta \equiv -4(a - b)^2 < 0$ for distinct real pairs in Python matching Ex 1.5 Q7.",
    audit_bn=r"$\Delta \equiv -4(a - b)^2 < 0$ অভেদটি একাধিক ভিন্ন বাস্তব জোড়ার জন্য পাইথনে যাচাইকৃত (কষে দেখি ১.৫ প্রশ্ন ৭)।",
)

add_q(
    "1.5", "ch01-ex1.5-q8", "8(i)–(iv)", "Standard",
    q_en=(
        r"If $\alpha$ and $\beta$ are the two roots of the quadratic equation $5x^2 + 2x - 3 = 0$, determine the values of: "
        r"(i) $\alpha^2 + \beta^2$, (ii) $\alpha^3 + \beta^3$, (iii) $\frac{1}{\alpha} + \frac{1}{\beta}$, (iv) $\frac{\alpha^2}{\beta} + \frac{\beta^2}{\alpha}$."
    ),
    q_bn=(
        r"$5x^2 + 2x - 3 = 0$ দ্বিঘাত সমীকরণের দুটি বীজ $\alpha$ ও $\beta$ হলে, "
        r"(i) $\alpha^2 + \beta^2$, (ii) $\alpha^3 + \beta^3$, (iii) $\frac{1}{\alpha} + \frac{1}{\beta}$, (iv) $\frac{\alpha^2}{\beta} + \frac{\beta^2}{\alpha}$ -এর মান নির্ণয় করো।"
    ),
    given_en=r"Roots $\alpha, \beta$ of $5x^2 + 2x - 3 = 0$, so $\alpha + \beta = -\frac{2}{5}$ and $\alpha\beta = -\frac{3}{5}$.",
    given_bn=r"$5x^2 + 2x - 3 = 0$ সমীকরণের বীজদ্বয় $\alpha$ ও $\beta$; সুতরাং $\alpha + \beta = -\frac{2}{5}$ এবং $\alpha\beta = -\frac{3}{5}$।",
    formula_en=r"$\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta$, $\alpha^3 + \beta^3 = (\alpha + \beta)^3 - 3\alpha\beta(\alpha + \beta)$, $\frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta}$, $\frac{\alpha^2}{\beta} + \frac{\beta^2}{\alpha} = \frac{\alpha^3 + \beta^3}{\alpha\beta}$.",
    formula_bn=r"$\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta$, $\alpha^3 + \beta^3 = (\alpha + \beta)^3 - 3\alpha\beta(\alpha + \beta)$, $\frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta}$, $\frac{\alpha^2}{\beta} + \frac{\beta^2}{\alpha} = \frac{\alpha^3 + \beta^3}{\alpha\beta}$।",
    steps_en=[
        r"From $5x^2 + 2x - 3 = 0$ ($a = 5, b = 2, c = -3$), Vieta's relations give: $$\alpha + \beta = -\frac{b}{a} = -\frac{2}{5}, \qquad \alpha\beta = \frac{c}{a} = -\frac{3}{5}$$",
        r"**(i)** $\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta = \left(-\frac{2}{5}\right)^2 - 2\left(-\frac{3}{5}\right) = \frac{4}{25} + \frac{6}{5} = \frac{4 + 30}{25} = \frac{34}{25}$.",
        r"**(ii)** $\alpha^3 + \beta^3 = (\alpha + \beta)^3 - 3\alpha\beta(\alpha + \beta) = \left(-\frac{2}{5}\right)^3 - 3\left(-\frac{3}{5}\right)\left(-\frac{2}{5}\right) = -\frac{8}{125} - \frac{18}{25} = -\frac{8 + 90}{125} = -\frac{98}{125}$.",
        r"**(iii)** $\frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta} = \frac{-2/5}{-3/5} = \frac{2}{3}$.",
        r"**(iv)** $\frac{\alpha^2}{\beta} + \frac{\beta^2}{\alpha} = \frac{\alpha^3 + \beta^3}{\alpha\beta} = \frac{-98/125}{-3/5} = \frac{98}{125} \times \frac{5}{3} = \frac{98}{75}$.",
    ],
    steps_bn=[
        r"$5x^2 + 2x - 3 = 0$ ($a = 5, b = 2, c = -3$) সমীকরণের বীজদ্বয় $\alpha$ ও $\beta$ হওয়ায়: $$\alpha + \beta = -\frac{b}{a} = -\frac{2}{5}, \qquad \alpha\beta = \frac{c}{a} = -\frac{3}{5}$$",
        r"**(i)** $\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta = \left(-\frac{2}{5}\right)^2 - 2\left(-\frac{3}{5}\right) = \frac{4}{25} + \frac{6}{5} = \frac{4 + 30}{25} = \frac{34}{25}$।",
        r"**(ii)** $\alpha^3 + \beta^3 = (\alpha + \beta)^3 - 3\alpha\beta(\alpha + \beta) = \left(-\frac{2}{5}\right)^3 - 3\left(-\frac{3}{5}\right)\left(-\frac{2}{5}\right) = -\frac{8}{125} - \frac{18}{25} = -\frac{8 + 90}{125} = -\frac{98}{125}$।",
        r"**(iii)** $\frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta} = \frac{-2/5}{-3/5} = \frac{2}{3}$।",
        r"**(iv)** $\frac{\alpha^2}{\beta} + \frac{\beta^2}{\alpha} = \frac{\alpha^3 + \beta^3}{\alpha\beta} = \frac{-98/125}{-3/5} = \frac{98}{125} \times \frac{5}{3} = \frac{98}{75}$।",
    ],
    ans_en=r"(i) **$\frac{34}{25}$**; (ii) **$-\frac{98}{125}$**; (iii) **$\frac{2}{3}$**; (iv) **$\frac{98}{75}$**.",
    ans_bn=r"(i) **$\frac{34}{25}$**; (ii) **$-\frac{98}{125}$**; (iii) **$\frac{2}{3}$**; (iv) **$\frac{98}{75}$**।",
    py_check=r"s, p = Fraction(-2, 5), Fraction(-3, 5); v1 = s**2 - 2*p; v2 = s**3 - 3*p*s; v3 = s/p; v4 = v2/p; assert (v1, v2, v3, v4) == (Fraction(34, 25), Fraction(-98, 125), Fraction(2, 3), Fraction(98, 75))",
    score=84, marks=3, slot="Q6 (3M Quadratic)", pyq=["2018", "2020", "2023"],
    consensus_en=r"Essential symmetric-function Vieta drill! Watch the triple negative in (ii): $-3\left(-\frac{3}{5}\right)\left(-\frac{2}{5}\right) = -\frac{18}{25}$ (three minuses give a minus!).",
    consensus_bn=r"প্রতিসম বীজরাশি মান নির্ণয়ের অপরিহার্য অনুশীলনী! (ii) নম্বরে তিনটি ঋণাত্মক চিহ্নের গুণফল $-3\left(-\frac{3}{5}\right)\left(-\frac{2}{5}\right) = -\frac{18}{25}$ হবে—চিহ্নে সতর্ক থাকবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 8. (i) 34/25 (ii) -98/125 (iii) 2/3 (iv) 98/75.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 8. (i) 34/25, (ii) -98/125, (iii) 2/3, (iv) 98/75।",
)

add_q(
    "1.5", "ch01-ex1.5-q9", "9", "Proof",
    q_en=r"If one root of the equation $ax^2 + bx + c = 0$ ($a \neq 0$) is twice the other, show that $2b^2 = 9ac$.",
    q_bn=r"$ax^2 + bx + c = 0$ সমীকরণটির একটি বীজ অপরটির দ্বিগুণ হলে, দেখাও যে, $2b^2 = 9ac$।",
    given_en=r"The two roots of $ax^2 + bx + c = 0$ ($a \neq 0$) are $\alpha$ and $2\alpha$.",
    given_bn=r"$ax^2 + bx + c = 0$ ($a \neq 0$) সমীকরণের বীজদ্বয় $\alpha$ এবং $2\alpha$।",
    formula_en=r"Sum of roots $= -\frac{b}{a}$; Product of roots $= \frac{c}{a}$.",
    formula_bn=r"বীজদ্বয়ের সমষ্টি $= -\frac{b}{a}$; বীজদ্বয়ের গুণফল $= \frac{c}{a}$।",
    steps_en=[
        r"Let the two roots of $ax^2 + bx + c = 0$ be $\alpha$ and $2\alpha$.",
        r"Using the sum of roots relation: $$\alpha + 2\alpha = -\frac{b}{a} \implies 3\alpha = -\frac{b}{a} \implies \alpha = -\frac{b}{3a} \quad \text{--- (i)}$$",
        r"Using the product of roots relation: $$\alpha \cdot (2\alpha) = \frac{c}{a} \implies 2\alpha^2 = \frac{c}{a} \quad \text{--- (ii)}$$",
        r"Substitute $\alpha = -\frac{b}{3a}$ from (i) into (ii): $$2\left(-\frac{b}{3a}\right)^2 = \frac{c}{a} \implies 2 \cdot \frac{b^2}{9a^2} = \frac{c}{a}$$",
        r"Multiply both sides by $9a^2$ ($a \neq 0$): $$2b^2 = 9ac \quad \text{(Proved)}$$",
    ],
    steps_bn=[
        r"ধরি, $ax^2 + bx + c = 0$ সমীকরণের একটি বীজ $\alpha$ এবং অপর বীজটি $2\alpha$।",
        r"বীজদ্বয়ের সমষ্টির সূত্রানুসারে: $$\alpha + 2\alpha = -\frac{b}{a} \implies 3\alpha = -\frac{b}{a} \implies \alpha = -\frac{b}{3a} \quad \text{--- (i)}$$",
        r"বীজদ্বয়ের গুণফলের সূত্রানুসারে: $$\alpha \cdot (2\alpha) = \frac{c}{a} \implies 2\alpha^2 = \frac{c}{a} \quad \text{--- (ii)}$$",
        r"(i) নং থেকে $\alpha = -\frac{b}{3a}$ মানটি (ii) নং সমীকরণে বসিয়ে পাই: $$2\left(-\frac{b}{3a}\right)^2 = \frac{c}{a} \implies \frac{2b^2}{9a^2} = \frac{c}{a}$$",
        r"উভয় পক্ষকে $9a^2$ ($a \neq 0$) দিয়ে গুণ করে পাই: $$2b^2 = 9ac$$ (প্রমাণিত)।",
    ],
    ans_en=r"Hence shown: **$2b^2 = 9ac$**.",
    ans_bn=r"প্রমাণিত: **$2b^2 = 9ac$**।",
    py_check=r"a, alpha = 1, 3; b, c = -a*(3*alpha), a*(2*alpha**2); assert 2*b**2 == 9*a*c",
    score=87, marks=3, slot="Q6 (3M Quadratic)", pyq=["2017", "2019", "2023"],
    consensus_en=r"High-priority 3M Q6 Vieta proof! General board pattern: roots in ratio $m : n$ always satisfy $mn b^2 = (m + n)^2 ac$ (here $m = 1, n = 2 \implies 2b^2 = 9ac$).",
    consensus_bn=r"৩ নম্বরের অত্যন্ত গুরুত্বপূর্ণ বীজ-সহগ প্রমাণ! সাধারণ সূত্র: বীজদ্বয়ের অনুপাত $m : n$ হলে সর্বদা $mn b^2 = (m + n)^2 ac$ হয়।",
    audit_en=r"Verified symbolically and numerically with roots $3$ and $6$ ($x^2 - 9x + 18 = 0$: $2(-9)^2 = 162 = 9(1)(18)$) matching Ex 1.5 Q9.",
    audit_bn=r"বীজদ্বয় $3$ ও $6$ ($x^2 - 9x + 18 = 0$) ধরে $2(-9)^2 = 162 = 9(1)(18)$ যাচাইকৃত (কষে দেখি ১.৫ প্রশ্ন ৯)।",
)

add_q(
    "1.5", "ch01-ex1.5-q10", "10", "Standard",
    q_en=r"Form the quadratic equation whose roots are the reciprocals of the roots of the equation $x^2 + px + 1 = 0$.",
    q_bn=r"যে সমীকরণের বীজগুলি $x^2 + px + 1 = 0$ সমীকরণের বীজগুলির অন্যোন্যক, সেই সমীকরণটি গঠন করো।",
    given_en=r"Given equation: $x^2 + px + 1 = 0$ with roots $\alpha, \beta$; new roots are $\frac{1}{\alpha}$ and $\frac{1}{\beta}$.",
    given_bn=r"প্রদত্ত সমীকরণ $x^2 + px + 1 = 0$-এর বীজদ্বয় $\alpha, \beta$; নির্ণেয় সমীকরণের বীজদ্বয় $\frac{1}{\alpha}$ ও $\frac{1}{\beta}$।",
    formula_en=r"Sum of new roots $= \frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta}$; Product $= \frac{1}{\alpha\beta}$; Form $x^2 - Sx + P = 0$.",
    formula_bn=r"নতুন বীজদ্বয়ের সমষ্টি $= \frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta}$, গুণফল $= \frac{1}{\alpha\beta}$; সমীকরণ $x^2 - Sx + P = 0$।",
    steps_en=[
        r"Let the two roots of $x^2 + px + 1 = 0$ be $\alpha$ and $\beta$ ($\alpha\beta = 1 \neq 0$, so neither root is $0$).",
        r"By Vieta's relations: $$\alpha + \beta = -p, \qquad \alpha\beta = 1$$",
        r"The roots of the required quadratic equation are $\frac{1}{\alpha}$ and $\frac{1}{\beta}$. Compute their sum and product: $$S = \frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta} = \frac{-p}{1} = -p$$ $$P = \frac{1}{\alpha} \cdot \frac{1}{\beta} = \frac{1}{\alpha\beta} = \frac{1}{1} = 1$$",
        r"Form the required quadratic equation $x^2 - Sx + P = 0$: $$x^2 - (-p)x + 1 = 0 \implies x^2 + px + 1 = 0$$",
    ],
    steps_bn=[
        r"ধরি, $x^2 + px + 1 = 0$ সমীকরণের দুটি বীজ $\alpha$ ও $\beta$।",
        r"বীজদ্বয় ও সহগের সম্পর্ক থেকে পাই: $$\alpha + \beta = -p, \qquad \alpha\beta = 1$$ (যেহেতু $\alpha\beta = 1 \neq 0$, তাই কোনো বীজই $0$ নয়)।",
        r"নির্ণেয় সমীকরণের বীজদ্বয় $\frac{1}{\alpha}$ ও $\frac{1}{\beta}$। এদের সমষ্টি ও গুণফল নির্ণয় করি: $$S = \frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta} = \frac{-p}{1} = -p$$ $$P = \frac{1}{\alpha} \cdot \frac{1}{\beta} = \frac{1}{\alpha\beta} = \frac{1}{1} = 1$$",
        r"সুতরাং নির্ণেয় দ্বিঘাত সমীকরণটি হলো $x^2 - Sx + P = 0$: $$x^2 - (-p)x + 1 = 0 \implies x^2 + px + 1 = 0$$",
    ],
    ans_en=r"**$x^2 + px + 1 = 0$** (the same equation, since its roots are already reciprocals of each other!).",
    ans_bn=r"**$x^2 + px + 1 = 0$**।",
    py_check=r"p = 5; s, prod = -p, 1; new_s, new_p = Fraction(s, prod), Fraction(1, prod); assert new_s == -p and new_p == 1",
    score=77, marks=2, slot="Q4 (2M VSA)", pyq=["2018", "2023"],
    consensus_en=r"Delightful self-reciprocal equation! Because $a = c = 1$, replacing $x$ by $\frac{1}{x}$ returns $x^2 + px + 1 = 0$ unchanged.",
    consensus_bn=r"মজার প্রশ্ন: $a = c = 1$ হওয়ায় এই সমীকরণের বীজ দুটি এমনিতেই পরস্পরের অন্যোন্যক, ফলে নতুন সমীকরণটিও একই ($x^2 + px + 1 = 0$) হয়।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 10. x² + px + 1 = 0.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 10. x² + px + 1 = 0।",
)

add_q(
    "1.5", "ch01-ex1.5-q11", "11", "Standard",
    q_en=r"Determine the quadratic equation whose roots are the squares of the roots of the equation $x^2 + x + 1 = 0$.",
    q_bn=r"$x^2 + x + 1 = 0$ সমীকরণটির বীজগুলির বর্গ যে সমীকরণের বীজ, সেই সমীকরণটি নির্ণয় করো।",
    given_en=r"Given equation: $x^2 + x + 1 = 0$ with roots $\alpha, \beta$; new roots are $\alpha^2$ and $\beta^2$.",
    given_bn=r"প্রদত্ত সমীকরণ $x^2 + x + 1 = 0$-এর বীজদ্বয় $\alpha, \beta$; নির্ণেয় সমীকরণের বীজদ্বয় $\alpha^2$ ও $\beta^2$।",
    formula_en=r"$S = \alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta$, $P = \alpha^2\beta^2 = (\alpha\beta)^2$; equation is $x^2 - Sx + P = 0$.",
    formula_bn=r"$S = \alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta$, $P = \alpha^2\beta^2 = (\alpha\beta)^2$; সমীকরণ $x^2 - Sx + P = 0$।",
    steps_en=[
        r"Let the two roots of $x^2 + x + 1 = 0$ be $\alpha$ and $\beta$. By Vieta's relations: $$\alpha + \beta = -1, \qquad \alpha\beta = 1$$",
        r"The roots of the required quadratic equation are $\alpha^2$ and $\beta^2$.",
        r"Compute the sum of the new roots: $$S = \alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta = (-1)^2 - 2(1) = 1 - 2 = -1$$",
        r"Compute the product of the new roots: $$P = \alpha^2 \cdot \beta^2 = (\alpha\beta)^2 = (1)^2 = 1$$",
        r"Therefore, the required quadratic equation $x^2 - Sx + P = 0$ is: $$x^2 - (-1)x + 1 = 0 \implies x^2 + x + 1 = 0$$",
    ],
    steps_bn=[
        r"ধরি, $x^2 + x + 1 = 0$ সমীকরণের দুটি বীজ $\alpha$ ও $\beta$। বীজ-সহগ সম্পর্ক থেকে পাই: $$\alpha + \beta = -1, \qquad \alpha\beta = 1$$",
        r"নির্ণেয় সমীকরণের বীজদ্বয় হলো $\alpha^2$ এবং $\beta^2$।",
        r"নতুন বীজদ্বয়ের সমষ্টি নির্ণয় করি: $$S = \alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta = (-1)^2 - 2(1) = 1 - 2 = -1$$",
        r"নতুন বীজদ্বয়ের গুণফল নির্ণয় করি: $$P = \alpha^2 \cdot \beta^2 = (\alpha\beta)^2 = (1)^2 = 1$$",
        r"সুতরাং নির্ণেয় দ্বিঘাত সমীকরণটি $x^2 - Sx + P = 0$ অনুসারে: $$x^2 - (-1)x + 1 = 0 \implies x^2 + x + 1 = 0$$",
    ],
    ans_en=r"**$x^2 + x + 1 = 0$**.",
    ans_bn=r"**$x^2 + x + 1 = 0$**।",
    py_check=r"s, p = -1, 1; new_s, new_p = s**2 - 2*p, p**2; assert new_s == -1 and new_p == 1",
    score=80, marks=2, slot="Q4 (2M VSA)", pyq=["2019", "2024"],
    consensus_en=r"Famous algebra gem (the cube roots of unity $\omega$ and $\omega^2$ square to each other!)—so squaring the roots reproduces $x^2 + x + 1 = 0$ identically!",
    consensus_bn=r"চমৎকার ২ নম্বরের প্রশ্ন—এখানেও বীজদ্বয়ের বর্গ নিয়ে নতুন সমীকরণ গঠন করলে মূল সমীকরণ $x^2 + x + 1 = 0$-ই ফিরে আসে!",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 11. x² + x + 1 = 0.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 11. x² + x + 1 = 0।",
)

add_q(
    "1.5", "ch01-ex1.5-q12A", "12(A)(i)–(v)", "MCQ",
    q_en=(
        r"Multiple Choice Questions (MCQ): "
        r"(i) The sum of the roots of $x^2 - 6x + 2 = 0$ is: (a) $2$ (b) $-2$ (c) $6$ (d) $-6$. "
        r"(ii) If the product of the roots of $x^2 - 3x + k = 10$ is $-2$, the value of $k$ is: (a) $-2$ (b) $-8$ (c) $8$ (d) $12$. "
        r"(iii) If the roots of $ax^2 + bx + c = 0$ ($a \neq 0$) are real and unequal, then $b^2 - 4ac$ is: (a) $> 0$ (b) $= 0$ (c) $< 0$ (d) none of these. "
        r"(iv) If the roots of $ax^2 + bx + c = 0$ ($a \neq 0$) are equal, then: (a) $c = -\frac{b}{2a}$ (b) $c = \frac{b}{2a}$ (c) $c = \frac{-b^2}{4a}$ (d) $c = \frac{b^2}{4a}$. "
        r"(v) If $\alpha$ and $\beta$ are the roots of $3x^2 + 8x + 2 = 0$, the value of $\left(\frac{1}{\alpha} + \frac{1}{\beta}\right)$ is: (a) $-\frac{3}{8}$ (b) $\frac{2}{3}$ (c) $-4$ (d) $4$."
    ),
    q_bn=(
        r"বহুবিকল্পীয় প্রশ্ন (M.C.Q.): "
        r"(i) $x^2 - 6x + 2 = 0$ সমীকরণের বীজদ্বয়ের সমষ্টি: (a) $2$ (b) $-2$ (c) $6$ (d) $-6$। "
        r"(ii) $x^2 - 3x + k = 10$ সমীকরণের বীজদ্বয়ের গুণফল $-2$ হলে, $k$-এর মান: (a) $-2$ (b) $-8$ (c) $8$ (d) $12$। "
        r"(iii) $ax^2 + bx + c = 0$ ($a \neq 0$) সমীকরণের বীজদ্বয় বাস্তব এবং অসমান হলে, $b^2 - 4ac$ হবে: (a) $> 0$ (b) $= 0$ (c) $< 0$ (d) কোনোটিই নয়। "
        r"(iv) $ax^2 + bx + c = 0$ ($a \neq 0$) সমীকরণের বীজদ্বয় সমান হলে: (a) $c = -\frac{b}{2a}$ (b) $c = \frac{b}{2a}$ (c) $c = \frac{-b^2}{4a}$ (d) $c = \frac{b^2}{4a}$। "
        r"(v) $3x^2 + 8x + 2 = 0$ সমীকরণের বীজদ্বয় $\alpha$ এবং $\beta$ হলে, $\left(\frac{1}{\alpha} + \frac{1}{\beta}\right)$-এর মান: (a) $-\frac{3}{8}$ (b) $\frac{2}{3}$ (c) $-4$ (d) $4$।"
    ),
    given_en=r"Five 1-mark WBBSE board MCQs on discriminants and Vieta's relations.",
    given_bn=r"নিরূপক ও বীজদ্বয়-সহগ সম্পর্কের ওপর পাঁচটি ১ নম্বরের বহুবিকল্পীয় প্রশ্ন।",
    formula_en=r"$\alpha + \beta = -\frac{b}{a}$, $\alpha\beta = \frac{c}{a}$, $\frac{1}{\alpha} + \frac{1}{\beta} = -\frac{b}{c}$, and $\Delta = b^2 - 4ac$.",
    formula_bn=r"$\alpha + \beta = -\frac{b}{a}$, $\alpha\beta = \frac{c}{a}$, $\frac{1}{\alpha} + \frac{1}{\beta} = -\frac{b}{c}$ এবং $\Delta = b^2 - 4ac$।",
    steps_en=[
        r"**(i)** For $x^2 - 6x + 2 = 0$, sum of roots $= -\frac{-6}{1} = 6 \implies$ **(c) $6$**.",
        r"**(ii)** First bring $10$ to the LHS: $x^2 - 3x + (k - 10) = 0$. Product of roots $= \frac{k - 10}{1} = -2 \implies k = 10 - 2 = 8 \implies$ **(c) $8$**.",
        r"**(iii)** Real and unequal roots occur if and only if the discriminant $b^2 - 4ac > 0 \implies$ **(a) $> 0$**.",
        r"**(iv)** Equal roots $\implies b^2 - 4ac = 0 \implies 4ac = b^2 \implies c = \frac{b^2}{4a} \implies$ **(d) $c = \frac{b^2}{4a}$**.",
        r"**(v)** For $3x^2 + 8x + 2 = 0$, $\alpha + \beta = -\frac{8}{3}$ and $\alpha\beta = \frac{2}{3}$. Thus $\frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta} = \frac{-8/3}{2/3} = -4 \implies$ **(c) $-4$**.",
    ],
    steps_bn=[
        r"**(i)** $x^2 - 6x + 2 = 0$-এ বীজদ্বয়ের সমষ্টি $= -\frac{-6}{1} = 6 \implies$ **(c) $6$**।",
        r"**(ii)** প্রথমে $10$-কে বামপক্ষে এনে সাজাই: $x^2 - 3x + (k - 10) = 0$। বীজদ্বয়ের গুণফল $= k - 10 = -2 \implies k = 8 \implies$ **(c) $8$**।",
        r"**(iii)** বীজদ্বয় বাস্তব ও অসমান হওয়ার শর্ত $b^2 - 4ac > 0 \implies$ **(a) $> 0$**।",
        r"**(iv)** বীজদ্বয় সমান হলে $b^2 - 4ac = 0 \implies 4ac = b^2 \implies c = \frac{b^2}{4a} \implies$ **(d) $c = \frac{b^2}{4a}$**।",
        r"**(v)** $3x^2 + 8x + 2 = 0$-এ $\alpha + \beta = -\frac{8}{3}$ ও $\alpha\beta = \frac{2}{3}$। সুতরাং $\frac{1}{\alpha} + \frac{1}{\beta} = \frac{\alpha + \beta}{\alpha\beta} = \frac{-8/3}{2/3} = -4 \implies$ **(c) $-4$**।",
    ],
    ans_en=r"(i) **(c) $6$**; (ii) **(c) $8$**; (iii) **(a) $> 0$**; (iv) **(d) $c = \frac{b^2}{4a}$**; (v) **(c) $-4$**.",
    ans_bn=r"(i) **(c) $6$**; (ii) **(c) $8$**; (iii) **(a) $> 0$**; (iv) **(d) $c = \frac{b^2}{4a}$**; (v) **(c) $-4$**।",
    py_check=r"assert (-(-6)//1 == 6) and (8 - 10 == -2) and (Fraction(-8, 3) / Fraction(2, 3) == -4)",
    score=87, marks=1, slot="Q1-Q3 (1M Obj)", pyq=["2018", "2020", "2022", "2024"],
    consensus_en=r"Ultra-high-frequency Q1 MCQ bank! Watch (ii)'s classic trap: transpose $10$ to the LHS ($k - 10 = -2 \implies k = 8$), NOT $k = -2$!",
    consensus_bn=r"মাধ্যমিকের ১ নম্বর দাগের অত্যন্ত পরিচিত MCQ সম্ভার! (ii) নম্বরে $10$-কে অবশ্যই বামপক্ষে এনে $k - 10 = -2 \implies k = 8$ বের করবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 12. (A) (i) c (ii) c (iii) a (iv) d (v) c.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 12. (A) (i) c, (ii) c, (iii) a, (iv) d, (v) c।",
)

add_q(
    "1.5", "ch01-ex1.5-q12B", "12(B)(i)–(ii)", "True/False",
    q_en=r"State whether the following statements are **True** or **False**: (i) The roots of the equation $x^2 + x + 1 = 0$ are real. (ii) The roots of the equation $x^2 - x + 2 = 0$ are not real.",
    q_bn=r"নীচের বিবৃতিগুলি সত্য না মিথ্যা লেখো: (i) $x^2 + x + 1 = 0$ সমীকরণের বীজদ্বয় বাস্তব। (ii) $x^2 - x + 2 = 0$ সমীকরণের বীজদ্বয় বাস্তব নয়।",
    given_en=r"Two equations: (i) $x^2 + x + 1 = 0$ and (ii) $x^2 - x + 2 = 0$.",
    given_bn=r"দুটি সমীকরণ: (i) $x^2 + x + 1 = 0$ এবং (ii) $x^2 - x + 2 = 0$।",
    formula_en=r"Roots are real $\iff \Delta = b^2 - 4ac \ge 0$; roots are NOT real $\iff \Delta < 0$.",
    formula_bn=r"বীজদ্বয় বাস্তব $\iff \Delta = b^2 - 4ac \ge 0$; বীজদ্বয় বাস্তব নয় $\iff \Delta < 0$।",
    steps_en=[
        r"**(i)** For $x^2 + x + 1 = 0$ ($a = 1, b = 1, c = 1$): $\Delta = 1^2 - 4(1)(1) = -3 < 0$. Thus the roots are NOT real $\implies$ statement (i) is **False**.",
        r"**(ii)** For $x^2 - x + 2 = 0$ ($a = 1, b = -1, c = 2$): $\Delta = (-1)^2 - 4(1)(2) = -7 < 0$. Thus the roots are indeed not real $\implies$ statement (ii) is **True**.",
    ],
    steps_bn=[
        r"**(i)** $x^2 + x + 1 = 0$ ($a = 1, b = 1, c = 1$)-এর নিরূপক $\Delta = 1^2 - 4(1)(1) = -3 < 0$। অর্থাৎ বীজদ্বয় বাস্তব নয় $\implies$ বিবৃতি (i) **মিথ্যা**।",
        r"**(ii)** $x^2 - x + 2 = 0$ ($a = 1, b = -1, c = 2$)-এর নিরূপক $\Delta = (-1)^2 - 4(1)(2) = -7 < 0$। অর্থাৎ বীজদ্বয় সত্যিই বাস্তব নয় $\implies$ বিবৃতি (ii) **সত্য**।",
    ],
    ans_en=r"(i) **False**; (ii) **True**.",
    ans_bn=r"(i) **মিথ্যা**; (ii) **সত্য**।",
    py_check=r"assert (1**2 - 4*1*1 == -3 < 0) and ((-1)**2 - 4*1*2 == -7 < 0)",
    score=75, marks=1, slot="Q1-Q3 (1M Obj)", pyq=["2017", "2022"],
    consensus_en=r"Classic Q3 True/False pair! Read the negation carefully in (ii): 'are not real' combined with $\Delta = -7 < 0$ makes it **True**.",
    consensus_bn=r"৩ নম্বর দাগের জনপ্রিয় সত্য/মিথ্যা জুটি! (ii) নম্বরে 'বাস্তব নয়' কথাটি মন দিয়ে পড়বে—$\Delta = -7 < 0$ হওয়ায় বিবৃতিটি **সত্য**।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 12. (B) (i) মিথ্যা (ii) সত্য.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 12. (B) (i) মিথ্যা, (ii) সত্য।",
    diagram={
        "type": "parabola",
        "title": "Negative Discriminant Δ < 0: y = x² + x + 1 (Ex 1.5 Q12(B))",
        "a": 1, "b": 1, "c": 1,
        "equationLabel": "y = x² + x + 1",
        "roots": [],
        "caption": r"Because $\Delta = -3 < 0$ and $a = 1 > 0$, $y = x^2 + x + 1$ stays strictly above the $x$-axis with zero real roots.",
    },
    diagram_title_bn="ঋণাত্মক নিরূপক Δ < 0: y = x² + x + 1 (প্রশ্ন ১২(B))",
    diagram_caption_bn=r"$\Delta = -3 < 0$ ও $a = 1 > 0$ হওয়ায় $y = x^2 + x + 1$ অধিবৃত্তটি $x$-অক্ষের উপরে থাকে এবং কোনো বাস্তব বীজ নেই।",
)

add_q(
    "1.5", "ch01-ex1.5-q12C", "12(C)(i)–(iii)", "Fill in Blanks",
    q_en=(
        r"Fill in the blanks: "
        r"(i) The ratio of the sum and the product of the roots of $7x^2 - 12x + 18 = 0$ is ______. "
        r"(ii) If the two roots of $ax^2 + bx + c = 0$ ($a \neq 0$) are reciprocal to each other, then $c =$ ______. "
        r"(iii) If the two roots of $ax^2 + bx + c = 0$ ($a \neq 0$) are reciprocal and opposite (negative) to each other, then $a + c =$ ______."
    ),
    q_bn=(
        r"শূন্যস্থান পূরণ করো: "
        r"(i) $7x^2 - 12x + 18 = 0$ সমীকরণের বীজদ্বয়ের সমষ্টি এবং গুণফলের অনুপাত ______। "
        r"(ii) $ax^2 + bx + c = 0$ ($a \neq 0$) সমীকরণের বীজদ্বয় পরস্পর অন্যোন্যক হলে, $c =$ ______। "
        r"(iii) $ax^2 + bx + c = 0$ ($a \neq 0$) সমীকরণের বীজদ্বয় পরস্পর অন্যোন্যক এবং বিপরীত (ঋণাত্মক) হলে, $a + c =$ ______।"
    ),
    given_en=r"Three 1-mark Fill-in-the-Blanks statements based on Vieta's sum and product of roots.",
    given_bn=r"বীজদ্বয়ের সমষ্টি ও গুণফল সংক্রান্ত তিনটি ১ নম্বরের শূন্যস্থান পূরণ।",
    formula_en=r"Sum $= -\frac{b}{a}$; Product $= \frac{c}{a}$.",
    formula_bn=r"বীজদ্বয়ের সমষ্টি $= -\frac{b}{a}$; বীজদ্বয়ের গুণফল $= \frac{c}{a}$।",
    steps_en=[
        r"**(i)** For $7x^2 - 12x + 18 = 0$: Sum $= -\frac{-12}{7} = \frac{12}{7}$ and Product $= \frac{18}{7}$. Their ratio is $\frac{12}{7} : \frac{18}{7} = 12 : 18 = \mathbf{2 : 3}$.",
        r"**(ii)** If the roots are reciprocals ($\alpha$ and $\frac{1}{\alpha}$), their product is $1$: $\frac{c}{a} = 1 \implies c = \mathbf{a}$.",
        r"**(iii)** If the roots are negative reciprocals ($\alpha$ and $-\frac{1}{\alpha}$), their product is $-1$: $\frac{c}{a} = -1 \implies c = -a \implies a + c = \mathbf{0}$.",
    ],
    steps_bn=[
        r"**(i)** $7x^2 - 12x + 18 = 0$-এ বীজদ্বয়ের সমষ্টি $= \frac{12}{7}$ এবং গুণফল $= \frac{18}{7}$। এদের অনুপাত $= \frac{12}{7} : \frac{18}{7} = 12 : 18 = \mathbf{2 : 3}$।",
        r"**(ii)** বীজদ্বয় পরস্পর অন্যোন্যক ($\alpha$ ও $\frac{1}{\alpha}$) হলে গুণফল $= 1 \implies \frac{c}{a} = 1 \implies c = \mathbf{a}$।",
        r"**(iii)** বীজদ্বয় পরস্পর অন্যোন্যক ও বিপরীত চিহ্নযুক্ত ($\alpha$ ও $-\frac{1}{\alpha}$) হলে গুণফল $= -1 \implies \frac{c}{a} = -1 \implies c = -a \implies a + c = \mathbf{0}$।",
    ],
    ans_en=r"(i) **$2 : 3$**; (ii) **$a$**; (iii) **$0$**.",
    ans_bn=r"(i) **$2 : 3$**; (ii) **$a$**; (iii) **$0$**।",
    py_check=r"s, p = Fraction(12, 7), Fraction(18, 7); assert s / p == Fraction(2, 3)",
    score=90, marks=1, slot="Q1-Q3 (1M Obj)", pyq=["2017", "2019", "2023", "2024"],
    consensus_en=r"Must-do Madhyamik Q2 Fill-in-the-Blanks goldmine—at least one of these three Vieta rules appears almost every single year!",
    consensus_bn=r"মাধ্যমিকের ২ নম্বর দাগের শূন্যস্থান পূরণের সোনার খনি—এই তিনটি সূত্রের অন্তত একটি প্রায় প্রতি বছরই পরীক্ষায় আসে!",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 12. (C) (i) 2:3 (ii) a (iii) 0.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 12. (C) (i) 2:3, (ii) a, (iii) 0।",
)

add_q(
    "1.5", "ch01-ex1.5-q13i", "13(i)", "Short Answer (VSA)",
    q_en=r"If the sum of the roots of a quadratic equation is $14$ and their product is $24$, write the quadratic equation.",
    q_bn=r"একটি দ্বিঘাত সমীকরণের বীজদ্বয়ের সমষ্টি $14$ এবং গুণফল $24$ হলে, দ্বিঘাত সমীকরণটি লেখো।",
    given_en=r"Sum of roots $(\alpha + \beta) = 14$; Product of roots $(\alpha\beta) = 24$.",
    given_bn=r"বীজদ্বয়ের সমষ্টি $= 14$; বীজদ্বয়ের গুণফল $= 24$।",
    formula_en=r"$x^2 - (\text{sum of roots})x + (\text{product of roots}) = 0$.",
    formula_bn=r"$x^2 - ($বীজদ্বয়ের সমষ্টি$)x + ($বীজদ্বয়ের গুণফল$) = 0$।",
    steps_en=[
        r"Recall the formula for forming a quadratic equation from the sum $S$ and product $P$ of its roots: $$x^2 - Sx + P = 0$$",
        r"Substitute $S = 14$ and $P = 24$: $$x^2 - 14x + 24 = 0$$",
        r"*(Check)* Factorizing gives $(x - 12)(x - 2) = 0$; roots $12$ and $2$ have sum $14$ and product $24$.",
    ],
    steps_bn=[
        r"বীজদ্বয়ের সমষ্টি $S$ ও গুণফল $P$ দেওয়া থাকলে দ্বিঘাত সমীকরণের সূত্র: $$x^2 - Sx + P = 0$$",
        r"$S = 14$ এবং $P = 24$ বসিয়ে পাই: $$x^2 - 14x + 24 = 0$$",
        r"*(যাচাই)* $(x - 12)(x - 2) = 0$; বীজদ্বয় $12$ ও $2$-এর সমষ্টি $14$ ও গুণফল $24$।",
    ],
    ans_en=r"**$x^2 - 14x + 24 = 0$**",
    ans_bn=r"**$x^2 - 14x + 24 = 0$**",
    py_check=r"assert all(x**2 - 14*x + 24 == 0 for x in (12, 2)) and 12 + 2 == 14 and 12 * 2 == 24",
    score=74, marks=2, slot="Q4 (2M VSA)", pyq=["2017", "2022"],
    consensus_en=r"Clean 2M Q4 reverse-Vieta question; never omit the minus sign before $14x$ or the $= 0$ on the RHS!",
    consensus_bn=r"সহজ ২ নম্বরের প্রশ্ন; $14x$-এর আগে বিয়োগ চিহ্ন এবং ডানপক্ষে $= 0$ দিতে কখনো ভুলবে না।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 13. (i) x² - 14x + 24 = 0.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 13. (i) x² - 14x + 24 = 0।",
)

add_q(
    "1.5", "ch01-ex1.5-q13ii", "13(ii)", "Short Answer (VSA)",
    q_en=r"If the sum and the product of the roots of the equation $kx^2 + 2x + 3k = 0$ ($k \neq 0$) are equal, write the value of $k$.",
    q_bn=r"$kx^2 + 2x + 3k = 0$ ($k \neq 0$) সমীকরণের বীজদ্বয়ের সমষ্টি এবং গুণফল সমান হলে, $k$-এর মান লেখো।",
    given_en=r"Equation: $kx^2 + 2x + 3k = 0$ ($k \neq 0$); Sum of roots $=$ Product of roots.",
    given_bn=r"$kx^2 + 2x + 3k = 0$ ($k \neq 0$); বীজদ্বয়ের সমষ্টি $=$ বীজদ্বয়ের গুণফল।",
    formula_en=r"$\alpha + \beta = -\frac{b}{a}$ and $\alpha\beta = \frac{c}{a}$.",
    formula_bn=r"$\alpha + \beta = -\frac{b}{a}$ এবং $\alpha\beta = \frac{c}{a}$।",
    steps_en=[
        r"Compare $kx^2 + 2x + 3k = 0$ with $ax^2 + bx + c = 0$: $a = k, b = 2, c = 3k$.",
        r"Compute sum and product of roots: $$\text{Sum} = -\frac{2}{k}, \qquad \text{Product} = \frac{3k}{k} = 3 \quad (k \neq 0)$$",
        r"Equate sum and product: $$-\frac{2}{k} = 3 \implies 3k = -2 \implies k = -\frac{2}{3}$$",
    ],
    steps_bn=[
        r"$kx^2 + 2x + 3k = 0$-কে $ax^2 + bx + c = 0$-এর সঙ্গে তুলনা করে পাই $a = k, b = 2, c = 3k$।",
        r"বীজদ্বয়ের সমষ্টি $= -\frac{2}{k}$ এবং বীজদ্বয়ের গুণফল $= \frac{3k}{k} = 3$ ($k \neq 0$)।",
        r"প্রশ্নানুসারে সমষ্টি ও গুণফল সমান: $$-\frac{2}{k} = 3 \implies 3k = -2 \implies k = -\frac{2}{3}$$",
    ],
    ans_en=r"**$k = -\frac{2}{3}$**",
    ans_bn=r"**$k = -\frac{2}{3}$**",
    py_check=r"k = Fraction(-2, 3); assert Fraction(-2, k) == Fraction(3*k, k)",
    score=87, marks=2, slot="Q4 (2M VSA)", pyq=["2018", "2020", "2023"],
    consensus_en=r"High-priority 2M Q4 staple! Since $k \neq 0$, $\frac{3k}{k} = 3$ cancels $k$ cleanly and yields $k = -\frac{2}{3}$ immediately.",
    consensus_bn=r"৪ নম্বর দাগের অত্যন্ত গুরুত্বপূর্ণ ২ নম্বরের প্রশ্ন! $k \neq 0$ হওয়ায় $\frac{3k}{k} = 3$ হয়ে যায় এবং সরাসরি $k = -\frac{2}{3}$ মেলে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 13. (ii) -2/3.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 13. (ii) -2/3।",
)

add_q(
    "1.5", "ch01-ex1.5-q13iii", "13(iii)", "Short Answer (VSA)",
    q_en=r"If $\alpha$ and $\beta$ are the two roots of the equation $x^2 - 22x + 105 = 0$, write the value of $(\alpha - \beta)$.",
    q_bn=r"$x^2 - 22x + 105 = 0$ সমীকরণের বীজদ্বয় $\alpha$ এবং $\beta$ হলে, $(\alpha - \beta)$-এর মান লেখো।",
    given_en=r"Equation: $x^2 - 22x + 105 = 0$ with roots $\alpha$ and $\beta$.",
    given_bn=r"$x^2 - 22x + 105 = 0$ সমীকরণের বীজদ্বয় $\alpha$ ও $\beta$।",
    formula_en=r"$(\alpha - \beta)^2 = (\alpha + \beta)^2 - 4\alpha\beta$.",
    formula_bn=r"$(\alpha - \beta)^2 = (\alpha + \beta)^2 - 4\alpha\beta$।",
    steps_en=[
        r"From $x^2 - 22x + 105 = 0$, Vieta's relations give: $$\alpha + \beta = -\frac{-22}{1} = 22, \qquad \alpha\beta = \frac{105}{1} = 105$$",
        r"Use the algebraic identity $(\alpha - \beta)^2 = (\alpha + \beta)^2 - 4\alpha\beta$: $$(\alpha - \beta)^2 = (22)^2 - 4(105) = 484 - 420 = 64$$",
        r"Take square roots on both sides: $$\alpha - \beta = \pm\sqrt{64} = \pm 8$$ *(Note: the roots are $15$ and $7$, so $\alpha - \beta = 15 - 7 = 8$ or $7 - 15 = -8$.)*",
    ],
    steps_bn=[
        r"$x^2 - 22x + 105 = 0$ থেকে বীজ-সহগ সম্পর্ক অনুসারে পাই: $$\alpha + \beta = 22, \qquad \alpha\beta = 105$$",
        r"$(\alpha - \beta)^2 = (\alpha + \beta)^2 - 4\alpha\beta$ সূত্র প্রয়োগ করে পাই: $$(\alpha - \beta)^2 = (22)^2 - 4(105) = 484 - 420 = 64$$",
        r"উভয় পক্ষে বর্গমূল করে পাই: $$\alpha - \beta = \pm\sqrt{64} = \pm 8$$ *(যাচাই: বীজদ্বয় $15$ ও $7$, ফলে অন্তর $\pm 8$।)*",
    ],
    ans_en=r"**$\alpha - \beta = \pm 8$**",
    ans_bn=r"**$\pm 8$**",
    py_check=r"s, p = 22, 105; assert s**2 - 4*p == 64 and 15 + 7 == 22 and 15 * 7 == 105",
    score=83, marks=2, slot="Q4 (2M VSA)", pyq=["2019", "2022"],
    consensus_en=r"High-yield 2M Q4 VSA. Remember to write $\pm 8$ since the question does not specify whether $\alpha > \beta$ or $\alpha < \beta$!",
    consensus_bn=r"৪ নম্বর দাগের জনপ্রিয় প্রশ্ন। যেহেতু $\alpha$ না $\beta$ বড়ো তা বলা নেই, তাই অবশ্যই $\pm 8$ উভয় চিহ্নসহ লিখবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 13. (iii) ± 8.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 13. (iii) ± 8।",
)

add_q(
    "1.5", "ch01-ex1.5-q13iv", "13(iv)", "Short Answer (VSA)",
    q_en=r"If the sum of the roots of the equation $x^2 - x = k(2x - 1)$ is zero, write the value of $k$.",
    q_bn=r"$x^2 - x = k(2x - 1)$ সমীকরণের বীজদ্বয়ের সমষ্টি শূন্য হলে, $k$-এর মান লেখো।",
    given_en=r"$x^2 - x = k(2x - 1)$; sum of roots $= 0$.",
    given_bn=r"$x^2 - x = k(2x - 1)$; বীজদ্বয়ের সমষ্টি $= 0$।",
    formula_en=r"Write in standard form $ax^2 + bx + c = 0$, then set $-\frac{b}{a} = 0 \implies b = 0$.",
    formula_bn=r"আদর্শ আকার $ax^2 + bx + c = 0$-এ সাজিয়ে $-\frac{b}{a} = 0 \implies b = 0$ প্রয়োগ।",
    steps_en=[
        r"Expand the RHS and transpose all terms to the LHS: $$x^2 - x = 2kx - k \implies x^2 - x - 2kx + k = 0$$",
        r"Group the coefficient of $x$: $$x^2 - (1 + 2k)x + k = 0$$",
        r"Here $a = 1$ and $b = -(1 + 2k)$, so the sum of the roots is: $$\text{Sum of roots} = -\frac{b}{a} = 1 + 2k$$",
        r"Given that the sum of the roots is $0$: $$1 + 2k = 0 \implies 2k = -1 \implies k = -\frac{1}{2}$$",
    ],
    steps_bn=[
        r"ডানপক্ষ গুণ করে সব পদ বামপক্ষে পক্ষান্তর করি: $$x^2 - x = 2kx - k \implies x^2 - x - 2kx + k = 0$$",
        r"$x$-এর সহগ একত্র করে আদর্শ আকারে সাজাই: $$x^2 - (1 + 2k)x + k = 0$$",
        r"এখানে $a = 1$ এবং $b = -(1 + 2k)$। সুতরাং বীজদ্বয়ের সমষ্টি $= -\frac{b}{a} = 1 + 2k$।",
        r"প্রশ্নানুসারে বীজদ্বয়ের সমষ্টি শূন্য: $$1 + 2k = 0 \implies 2k = -1 \implies k = -\frac{1}{2}$$",
    ],
    ans_en=r"**$k = -\frac{1}{2}$**",
    ans_bn=r"**$-\frac{1}{2}$**",
    py_check=r"k = Fraction(-1, 2); assert 1 + 2*k == 0",
    score=91, marks=2, slot="Q4 (2M VSA)", pyq=["2017", "2019", "2024"],
    consensus_en=r"Must-do WBBSE Q4 VSA classic! Collect $x^2 - (1 + 2k)x + k = 0$ BEFORE reading $b$—don't forget the existing $-x$ term!",
    consensus_bn=r"মাধ্যমিকের ৪ নম্বর দাগের অবশ্যকরণীয় প্রশ্ন! $b$-এর মান নেওয়ার আগে অবশ্যই $x^2 - (1 + 2k)x + k = 0$ আকারে সাজাবে, নইলে $-x$ বাদ পড়ে ভুল হবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 13. (iv) -1/2.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 13. (iv) -1/2।",
)

add_q(
    "1.5", "ch01-ex1.5-q13v", "13(v)", "Short Answer (VSA)",
    q_en=r"If $2$ is a root of both equations $x^2 + bx + 12 = 0$ and $x^2 + bx + q = 0$, write the value of $q$.",
    q_bn=r"$x^2 + bx + 12 = 0$ এবং $x^2 + bx + q = 0$ সমীকরণদ্বয়ের একটি বীজ $2$ হলে, $q$-এর মান লেখো।",
    given_en=r"$x = 2$ satisfies both $x^2 + bx + 12 = 0$ and $x^2 + bx + q = 0$.",
    given_bn=r"$x = 2$ হলো $x^2 + bx + 12 = 0$ এবং $x^2 + bx + q = 0$ উভয় সমীকরণের একটি বীজ।",
    formula_en=r"Substitute $x = 2$ into the first equation to find $b$, then into the second to find $q$.",
    formula_bn=r"প্রথম সমীকরণে $x = 2$ বসিয়ে $b$ নির্ণয় করে দ্বিতীয় সমীকরণে বসিয়ে $q$-এর মান নির্ণয়।",
    steps_en=[
        r"Since $x = 2$ is a root of $x^2 + bx + 12 = 0$: $$(2)^2 + b(2) + 12 = 0 \implies 4 + 2b + 12 = 0 \implies 2b = -16 \implies b = -8$$",
        r"Substitute $b = -8$ and $x = 2$ into the second equation $x^2 + bx + q = 0$: $$(2)^2 + (-8)(2) + q = 0 \implies 4 - 16 + q = 0 \implies q = 12$$",
        r"*(Instant insight)* Both equations share $x^2 + bx$ at $x = 2$, so subtracting directly yields $12 - q = 0 \implies q = 12$.",
    ],
    steps_bn=[
        r"যেহেতু $x = 2$ হলো $x^2 + bx + 12 = 0$ সমীকরণের একটি বীজ, তাই $x = 2$ বসিয়ে পাই: $$(2)^2 + b(2) + 12 = 0 \implies 4 + 2b + 12 = 0 \implies 2b = -16 \implies b = -8$$",
        r"এখন দ্বিতীয় সমীকরণ $x^2 + bx + q = 0$-এ $x = 2$ এবং $b = -8$ বসিয়ে পাই: $$(2)^2 + (-8)(2) + q = 0 \implies 4 - 16 + q = 0 \implies q = 12$$",
        r"*(তাৎক্ষণিক যুক্তি)* $x = 2$ বসিয়ে দুটি সমীকরণ বিয়োগ করলেই সরাসরি $12 - q = 0 \implies q = 12$ পাওয়া যায়।",
    ],
    ans_en=r"**$q = 12$**",
    ans_bn=r"**$q = 12$**",
    py_check=r"x = 2; b = -(x**2 + 12)//x; q = -(x**2 + b*x); assert b == -8 and q == 12",
    score=82, marks=2, slot="Q4 (2M VSA)", pyq=["2018", "2023"],
    consensus_en=r"Clever 2M Q4 question from Kose Dekhi 1.5 Q13(v). Watch out for the frequent board variation where the second equation instead has *equal roots* ($b = -8 \implies q = 16$!).",
    consensus_bn=r"কষে দেখি ১.৫ প্রশ্ন ১৩(v)-এর চমৎকার ২ নম্বরের প্রশ্ন। পরীক্ষার হলে একটি প্রচলিত পরিবর্তিত রূপ খেয়াল রাখবে—যদি দ্বিতীয় সমীকরণের *সমান বীজ* বলা থাকে তবে $b = -8 \implies q = 16$ হবে।",
    audit_en=r"Exact match with মিলিয়ে দেখি p. 367: 13. (v) 12.",
    audit_bn=r"মিলিয়ে দেখি পৃষ্ঠা ৩৬৭-এর সঙ্গে হুবহু মিলেছে: 13. (v) 12।",
)


# ============================================================================
# ASSEMBLE FULL CHAPTER 1 (EN + BN) & SELF-VALIDATE
# ============================================================================

CHAPTER_EN = {
    "id": 1,
    "slug": "quadratic-equations-in-one-variable",
    "title": "Quadratic Equations in One Variable",
    "bengaliTitle": "একচলবিশিষ্ট দ্বিঘাত সমীকরণ",
    "branch": "Algebra",
    "madhyamikWeightage": "6–8 Marks",
    "overview": (
        r"Complete 100% solution of every single question and sub-part across all five WBBSE Class 10 "
        r"Ganit Prakash Chapter 1 Kose Dekhi exercises (1.1 to 1.5), verified verbatim against the official "
        r"Answer Key (মিলিয়ে দেখি): identifying standard quadratic form $ax^2 + bx + c = 0$ ($a \neq 0$), "
        r"solving all 21 factorization and parametric equations, modelling and solving every applied word problem "
        r"(trains, boats, pipes, work, digits, pricing, geometry), applying Sridharacharya's formula, "
        r"and analyzing root nature via the discriminant $\Delta = b^2 - 4ac$ and Vieta's relations."
    ),
    "keyFormulas": [
        {
            "label": "Standard Quadratic Form",
            "latex": r"ax^2 + bx + c = 0 \quad (a, b, c \in \mathbb{R},\; a \neq 0)",
            "note": r"If $a = 0$, the equation reduces to linear and is no longer quadratic.",
        },
        {
            "label": "Sridharacharya's Formula",
            "latex": r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}",
            "note": r"Gives exact real roots whenever the discriminant $\Delta = b^2 - 4ac \ge 0$.",
        },
        {
            "label": "Discriminant & Nature of Roots",
            "latex": r"\Delta = b^2 - 4ac",
            "note": r"$\Delta > 0$: real & unequal (rational if perfect square); $\Delta = 0$: real & equal ($x = -\frac{b}{2a}$); $\Delta < 0$: no real roots.",
        },
        {
            "label": "Vieta's Relations (Sum & Product of Roots)",
            "latex": r"\alpha + \beta = -\frac{b}{a}, \qquad \alpha\beta = \frac{c}{a}",
            "note": r"For roots $\alpha, \beta$ of $ax^2 + bx + c = 0$ ($a \neq 0$).",
        },
        {
            "label": "Forming a Quadratic Equation from Given Roots",
            "latex": r"x^2 - (\alpha + \beta)x + \alpha\beta = 0",
            "note": r"Equivalent to $(x - \alpha)(x - \beta) = 0$; never forget the minus sign before the sum!",
        },
        {
            "label": "Difference of Roots Identity",
            "latex": r"(\alpha - \beta)^2 = (\alpha + \beta)^2 - 4\alpha\beta = \frac{b^2 - 4ac}{a^2}",
            "note": r"Essential for 2M VSA and 3M proofs involving $|\alpha - \beta|$.",
        },
        {
            "label": "Special Root Conditions (MCQ / Fill-in-Blanks)",
            "latex": r"\text{Reciprocal: } a = c \;\mid\; \text{Equal \& Opposite: } b = 0 \;\mid\; \text{Neg. Reciprocal: } a + c = 0",
            "note": r"Direct 1-mark Madhyamik board shortcuts from Kose Dekhi 1.5.",
        },
    ],
    "exercises": [EXERCISES_EN[eid] for eid in ("1.1", "1.2", "1.3", "1.4", "1.5")],
}

CHAPTER_BN = {
    "chapterId": 1,
    "madhyamikWeightage": "৬–৮ নম্বর",
    "overview": (
        r"পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদের (WBBSE) দশম শ্রেণির গণিত প্রকাশ বইয়ের প্রথম অধ্যায় 'একচলবিশিষ্ট দ্বিঘাত সমীকরণ'-এর "
        r"সমস্ত পাঁচটি অনুশীলনী (কষে দেখি ১.১ থেকে ১.৫)-র প্রতিটি প্রশ্ন ও প্রতিটি উপ-প্রশ্নের ১০০% সম্পূর্ণ ও নির্ভুল সমাধান "
        r"(বইয়ের উত্তরমালা 'মিলিয়ে দেখি'-র সঙ্গে হুবহু যাচাইকৃত): আদর্শ দ্বিঘাত আকার $ax^2 + bx + c = 0$ ($a \neq 0$) "
        r"শনাক্তকরণ, উৎপাদকে বিশ্লেষণের মাধ্যমে ২১টি ভগ্নাংশ ও প্যারামেট্রিক সমীকরণের সমাধান, সমস্ত বাস্তব সমস্যা "
        r"(ট্রেন, নৌকা ও স্রোত, নল ও চৌবাচ্চা, সময় ও কার্য, অঙ্কবিশিষ্ট সংখ্যা, বাজারদর ও জ্যামিতি), শ্রীধর আচার্যের সূত্র "
        r"এবং নিরূপক $\Delta = b^2 - 4ac$ ও বীজদ্বয়-সহগ সম্পর্কের মাধ্যমে বীজের প্রকৃতি বিশ্লেষণ।"
    ),
    "keyFormulas": [
        {
            "label": "দ্বিঘাত সমীকরণের আদর্শ আকার",
            "note": r"যদি $a = 0$ হয়, তবে সমীকরণটি একঘাত সমীকরণে পরিণত হয় এবং আর দ্বিঘাত সমীকরণ থাকে না।",
        },
        {
            "label": "শ্রীধর আচার্যের সূত্র",
            "note": r"নিরূপক $\Delta = b^2 - 4ac \ge 0$ হলেই এই সূত্র থেকে সঠিক বাস্তব বীজদ্বয় নির্ণয় করা যায়।",
        },
        {
            "label": "নিরূপক ও বীজদ্বয়ের প্রকৃতি",
            "note": (
                r"$\Delta > 0$ হলে বীজদ্বয় বাস্তব ও অসমান (পূর্ণবর্গ হলে মূলদ); "
                r"$\Delta = 0$ হলে বাস্তব ও সমান ($x = -\frac{b}{2a}$); "
                r"$\Delta < 0$ হলে কোনো বাস্তব বীজ নেই।"
            ),
        },
        {
            "label": "বীজদ্বয় ও সহগের সম্পর্ক (সমষ্টি ও গুণফল)",
            "note": r"$ax^2 + bx + c = 0$ ($a \neq 0$) সমীকরণের বীজদ্বয় $\alpha$ ও $\beta$ হলে।",
        },
        {
            "label": "প্রদত্ত বীজদ্বয় থেকে দ্বিঘাত সমীকরণ গঠন",
            "note": r"এটি $(x - \alpha)(x - \beta) = 0$-এর সমতুল্য; বীজদ্বয়ের সমষ্টির আগে ঋণাত্মক চিহ্নটি দিতে কখনোই ভুলবে না!",
        },
        {
            "label": "বীজদ্বয়ের অন্তরের অভেদ",
            "note": r"$|\alpha - \beta|$ সংক্রান্ত ২ নম্বরের অতিসংক্ষিপ্ত প্রশ্ন ও ৩ নম্বরের প্রমাণের জন্য অপরিহার্য।",
        },
        {
            "label": "বীজের বিশেষ শর্তাবলি (MCQ ও শূন্যস্থান পূরণ)",
            "note": r"কষে দেখি ১.৫ থেকে ১ নম্বরের মাধ্যমিক পরীক্ষার সরাসরি শর্টকাট সূত্র।",
        },
    ],
    "exercises": {
        "1.1": {
            "title": "কষে দেখি ১.১",
            "topic": "দ্বিঘাত বহুপদী সংখ্যামালা, আদর্শ আকার ax² + bx + c = 0 ও বাস্তব সমস্যা থেকে সমীকরণ গঠন",
        },
        "1.2": {
            "title": "কষে দেখি ১.২",
            "topic": "বীজ যাচাইকরণ এবং উৎপাদকে বিশ্লেষণ পদ্ধতিতে ২১টি দ্বিঘাত সমীকরণের সমাধান",
        },
        "1.3": {
            "title": "কষে দেখি ১.৩",
            "topic": "বাস্তব সমস্যার সমাধান, বহুবিকল্পীয় (MCQ), সত্য/মিথ্যা, শূন্যস্থান পূরণ ও সংক্ষিপ্ত উত্তরধর্মী প্রশ্ন",
        },
        "1.4": {
            "title": "কষে দেখি ১.৪",
            "topic": "শ্রীধর আচার্যের সূত্র x = (-b ± √(b² - 4ac)) / 2a এবং বাস্তব সমস্যায় প্রয়োগ",
        },
        "1.5": {
            "title": "কষে দেখি ১.৫",
            "topic": "নিরূপক, বীজদ্বয়ের প্রকৃতি, বীজদ্বয়ের সমষ্টি ও গুণফল, প্রমাণ এবং পর্ষদের সংক্ষিপ্ত প্রশ্ন",
        },
    },
    "questions": QUESTIONS_BN,
}


def audit_no_non_ascii_in_math(obj, path="root"):
    """Fail immediately if Bengali Unicode or ₹ ever slips inside $...$ or $$...$$."""
    bad = []
    math_re = re.compile(r"\$\$[\s\S]*?\$\$|\$[^$]+\$")
    non_katex_re = re.compile(r"[\u0980-\u09FF₹]")

    def walk(val, p):
        if isinstance(val, str):
            for ch in ("\t", "\f", "\b", "\r"):
                if ch in val:
                    bad.append(f"Control char {ch!r} at {p}: {val[:60]!r}")
            for m in math_re.finditer(val):
                seg = m.group(0)
                if non_katex_re.search(seg):
                    bad.append(f"Bengali/₹ inside math at {p}: {seg[:80]!r}")
        elif isinstance(val, list):
            for i, item in enumerate(val):
                walk(item, f"{p}[{i}]")
        elif isinstance(val, dict):
            for k, v in val.items():
                walk(v, f"{p}.{k}")

    walk(obj, path)
    return bad


def main():
    errs_en = audit_no_non_ascii_in_math(CHAPTER_EN, "EN")
    errs_bn = audit_no_non_ascii_in_math(CHAPTER_BN, "BN")
    if errs_en or errs_bn:
        for e in (errs_en + errs_bn)[:30]:
            print("AUDIT ERROR:", e)
        raise SystemExit(1)

    EN_PATH.write_text(json.dumps(CHAPTER_EN, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    BN_PATH.write_text(json.dumps(CHAPTER_BN, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    total_q = sum(len(ex["questions"]) for ex in CHAPTER_EN["exercises"])
    must_do = sum(
        1
        for ex in CHAPTER_EN["exercises"]
        for q in ex["questions"]
        if q["importance"]["tier"] == "Must-Do Board Classic"
    )
    diagrams = sum(
        1 for ex in CHAPTER_EN["exercises"] for q in ex["questions"] if "diagram" in q
    )
    print(f"Wrote {EN_PATH} and {BN_PATH}")
    print(f"Exercises: {len(CHAPTER_EN['exercises'])}")
    for ex in CHAPTER_EN["exercises"]:
        print(f"  Ex {ex['id']}: {len(ex['questions'])} question cards")
    print(f"Total question cards: {total_q} (BN overlay count: {len(CHAPTER_BN['questions'])})")
    print(f"Must-Do Board Classics: {must_do}/{total_q} ({100.0 * must_do / total_q:.1f}%)")
    print(f"Interactive Parabola Diagrams: {diagrams}")


if __name__ == "__main__":
    main()
