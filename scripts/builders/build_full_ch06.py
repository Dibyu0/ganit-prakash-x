"""
Full WBBSE Class 10 Ganit Prakash Builder — Chapter 6:
চক্রবৃদ্ধি সুদ ও সমহার বৃদ্ধি বা হ্রাস (Compound Interest and Uniform Rate of Increase or Decrease)

Generates BOTH:
  - src/data/chapters/ch06.json   (English full textbook solutions)
  - src/data/bn/ch06.bn.json      (Authentic WBBSE Bengali full textbook overlay)

Coverage (100% of every printed Kose Dekhi question & sub-part):
  - Kose Dekhi 6.1 (pp. 112–113): Q1 through Q25 (25 individual question cards)
  - Kose Dekhi 6.2 (pp. 117–119): Q1 through Q15 (15 individual question cards)
                                  + Q16(A)(i)–(v) (5 MCQ cards)
                                  + Q16(B)(i)–(ii) (2 True/False cards)
                                  + Q16(C)(i)–(iii) (3 Fill-in-Blanks cards)
                                  + Q17(i)–(v) (5 Short Answer VSA cards)
  Total: 55 question cards, 100% verified verbatim against official মিলিয়ে দেখি (pp. 369–370 / scan p387–p388) + Python exact assertions.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
EN_OUT = ROOT / "src" / "data" / "chapters" / "ch06.json"
BN_OUT = ROOT / "src" / "data" / "bn" / "ch06.bn.json"

VER_METHOD = "Verified against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি) + Python Exact Check"


def tier_for(score: int) -> str:
    if score >= 88:
        return "Must-Do Board Classic"
    if score >= 75:
        return "High Priority"
    if score >= 60:
        return "Important"
    return "Standard Practice"


def make_q(
    *,
    qid: str,
    number: str,
    category: str,
    en_q: str,
    bn_q: str,
    en_given: str,
    bn_given: str,
    en_formula: str,
    bn_formula: str,
    en_steps: list[str],
    bn_steps: list[str],
    en_ans: str,
    bn_ans: str,
    py_check: str,
    score: int,
    marks: int,
    slot: str,
    pyq: list[str],
    en_cons: str,
    bn_cons: str,
    en_audit: str,
    bn_audit: str,
    diagram: dict | None = None,
    bn_diag_title: str | None = None,
    bn_diag_caption: str | None = None,
) -> tuple[dict, dict]:
    en_obj: dict = {
        "id": qid,
        "number": number,
        "category": category,
        "question": en_q,
        "given": en_given,
        "formulaUsed": en_formula,
        "steps": en_steps,
        "finalAnswer": en_ans,
    }
    if diagram is not None:
        en_obj["diagram"] = diagram
    en_obj["pythonCheck"] = py_check
    en_obj["importance"] = {
        "score": score,
        "tier": tier_for(score),
        "predictedMarks": marks,
        "boardSlot": slot,
        "pyqYears": pyq,
        "agentConsensus": en_cons,
    }
    en_obj["verification"] = {
        "verified": True,
        "method": VER_METHOD,
        "auditNote": en_audit,
    }

    bn_obj: dict = {
        "question": bn_q,
        "given": bn_given,
        "formulaUsed": bn_formula,
        "steps": bn_steps,
        "finalAnswer": bn_ans,
    }
    if bn_diag_title is not None:
        bn_obj["diagramTitle"] = bn_diag_title
    if bn_diag_caption is not None:
        bn_obj["diagramCaption"] = bn_diag_caption
    bn_obj["agentConsensus"] = bn_cons
    bn_obj["auditNote"] = bn_audit
    return en_obj, bn_obj


def build_ex6_1() -> list[tuple[dict, dict]]:
    items: list[tuple[dict, dict]] = []

    # 6.1 Q1
    items.append(make_q(
        qid="ch06-ex6_1-q1",
        number="1",
        category="Word Problem",
        en_q=r"I have ₹5,000. I deposited this money in a bank at the rate of $8.5\%$ compound interest per annum. Let us calculate the total amount (principal + interest) I will receive at the end of $2$ years.",
        bn_q=r"আমার কাছে $5000$ টাকা আছে। আমি ওই টাকা একটি ব্যাংকে বার্ষিক $8.5\%$ চক্রবৃদ্ধি সুদের হারে জমা রাখলাম। $2$ বছরের শেষে সুদে-আসলে মোট কত টাকা পাব হিসাব করে লিখি।",
        en_given=r"Principal $P = \text{Rs. } 5,000$, annual rate of compound interest $r = 8.5\%$, time $n = 2\text{ years}$.",
        bn_given=r"আসল $P = 5000$ টাকা, বার্ষিক চক্রবৃদ্ধি সুদের হার $r = 8.5\%$, সময় $n = 2$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Write the compound amount formula for annual compounding: $$A = P\left(1 + \frac{r}{100}\right)^n$$",
            r"Substitute $P = 5000$, $r = 8.5$, and $n = 2$: $$A = 5000\left(1 + \frac{8.5}{100}\right)^2 = 5000\left(1 + \frac{85}{1000}\right)^2$$",
            r"Reduce the fraction inside the bracket: $$\frac{85}{1000} = \frac{17}{200} \implies 1 + \frac{17}{200} = \frac{217}{200}$$",
            r"Evaluate the product: $$A = 5000 \times \frac{217}{200} \times \frac{217}{200} = \frac{5000 \times 47089}{40000} = \frac{47089}{8} = 5886.125$$",
            r"Rounding to two decimal places (nearest paisa), the total compound amount is ₹5,886.13 (approx.).",
        ],
        bn_steps=[
            r"বার্ষিক পর্বের ক্ষেত্রে সমূল চক্রবৃদ্ধির সূত্রটি লিখি: $$A = P\left(1 + \frac{r}{100}\right)^n$$",
            r"সূত্রে $P = 5000$, $r = 8.5$ এবং $n = 2$ বসিয়ে পাই: $$A = 5000\left(1 + \frac{8.5}{100}\right)^2 = 5000\left(1 + \frac{85}{1000}\right)^2$$",
            r"বন্ধনীর ভেতরের ভগ্নাংশটি লঘিষ্ঠ আকারে প্রকাশ করি: $$\frac{85}{1000} = \frac{17}{200} \implies 1 + \frac{17}{200} = \frac{217}{200}$$",
            r"গুণফল নির্ণয় করি: $$A = 5000 \times \frac{217}{200} \times \frac{217}{200} = \frac{5000 \times 47089}{40000} = \frac{47089}{8} = 5886.125$$",
            r"দুই দশমিক স্থান (আসন্ন পয়সা) পর্যন্ত নিলে $2$ বছরের শেষে সুদে-আসলে মোট $5886.13$ টাকা (প্রায়) পাওয়া যাবে।",
        ],
        en_ans=r"At the end of $2$ years, the total amount received will be **₹5,886.13** (approx., exact ₹5,886.125).",
        bn_ans=r"$2$ বছরের শেষে সুদে-আসলে মোট **$5886.13$ টাকা (প্রায়)** পাওয়া যাবে।",
        py_check=r"A = Fraction(5000) * Fraction(217, 200)**2; assert A == Fraction(47089, 8) and isclose(float(A), 5886.125)",
        score=56,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=[],
        en_cons=r"Opening drill of Kose Dekhi 6.1 introducing decimal rate ($8.5\%$) inside the compound amount formula; reduce $\frac{85}{1000} = \frac{17}{200}$ first to avoid arithmetic mistakes.",
        bn_cons=r"কষে দেখি ৬.১-এর প্রথম অনুশীলনী, যেখানে দশমিক সুদের হার ($8.5\%$) ব্যবহার করা হয়েছে; গণনা সহজ রাখতে প্রথমেই $\frac{85}{1000} = \frac{17}{200}$ লঘিষ্ঠ করে নেওয়া শ্রেয়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 369): 5886.13 টাকা (প্রায়); exact rational value $\frac{47089}{8} = 5886.125$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৬৯)-এর উত্তর $5886.13$ টাকা (প্রায়)-এর সঙ্গে হুবহু মিলেছে; নিখুঁত মূলদ মান $\frac{47089}{8} = 5886.125$।",
    ))

    # 6.1 Q2 (with chart diagram)
    items.append(make_q(
        qid="ch06-ex6_1-q2",
        number="2",
        category="Standard",
        en_q=r"Find the compound amount of ₹5,000 at the rate of $8\%$ compound interest per annum for $3$ years.",
        bn_q=r"$5000$ টাকার বার্ষিক $8\%$ চক্রবৃদ্ধি সুদের হারে $3$ বছরের সমূল চক্রবৃদ্ধি কত হবে নির্ণয় করি।",
        en_given=r"Principal $P = \text{Rs. } 5,000$, annual rate $r = 8\%$, time $n = 3\text{ years}$.",
        bn_given=r"আসল $P = 5000$ টাকা, বার্ষিক চক্রবৃদ্ধি সুদের হার $r = 8\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Substitute $P = 5000$, $r = 8$, and $n = 3$ into $A = P\left(1 + \frac{r}{100}\right)^n$: $$A = 5000\left(1 + \frac{8}{100}\right)^3 = 5000\left(\frac{108}{100}\right)^3 = 5000\left(\frac{27}{25}\right)^3$$",
            r"Compute $27^3 = 19683$ and $25^3 = 15625$: $$A = 5000 \times \frac{19683}{15625}$$",
            r"Divide numerator and denominator by $625$ ($5000 = 8 \times 625$ and $15625 = 25 \times 625$): $$A = \frac{8 \times 19683}{25} = \frac{157464}{25} = 6298.56$$",
            r"Hence, the required compound amount after $3$ years is ₹6,298.56.",
        ],
        bn_steps=[
            r"সমূল চক্রবৃদ্ধির সূত্র $A = P\left(1 + \frac{r}{100}\right)^n$-এ $P = 5000$, $r = 8$ এবং $n = 3$ বসিয়ে পাই: $$A = 5000\left(1 + \frac{8}{100}\right)^3 = 5000\left(\frac{108}{100}\right)^3 = 5000\left(\frac{27}{25}\right)^3$$",
            r"$27^3 = 19683$ এবং $25^3 = 15625$ বসিয়ে পাই: $$A = 5000 \times \frac{19683}{15625}$$",
            r"লব ও হরকে $625$ দিয়ে ভাগ করে সরল করি ($5000 = 8 \times 625$ এবং $15625 = 25 \times 625$): $$A = \frac{8 \times 19683}{25} = \frac{157464}{25} = 6298.56$$",
            r"সুতরাং $3$ বছরের সমূল চক্রবৃদ্ধি $= 6298.56$ টাকা।",
        ],
        en_ans=r"The compound amount after $3$ years is **₹6,298.56**.",
        bn_ans=r"$3$ বছরের নির্ণেয় সমূল চক্রবৃদ্ধি **$6298.56$ টাকা**।",
        diagram={
            "type": "chart",
            "title": "Year-by-Year Compound Growth of ₹5,000 @ 8% p.a.",
            "caption": r"Each year the amount multiplies by $1.08$: ₹5,000 $\to$ ₹5,400 $\to$ ₹5,832 $\to$ ₹6,298.56.",
            "variant": "interest-growth",
            "series": [
                {"label": "Start", "value": 5000, "sublabel": "₹5,000"},
                {"label": "Year 1", "value": 5400, "sublabel": "₹5,400"},
                {"label": "Year 2", "value": 5832, "sublabel": "₹5,832"},
                {"label": "Year 3", "value": 6298.56, "sublabel": "₹6,298.56"},
            ],
            "meta": {"rate": "8% p.a."},
        },
        bn_diag_title="বছরওয়ারি সমূল চক্রবৃদ্ধি বৃদ্ধি (৫০০০ টাকা, বার্ষিক ৮% হারে)",
        bn_diag_caption=r"প্রতি বছর পূর্ববর্তী বছরের আসলের ওপর $8\%$ সুদ যুক্ত হয়: $5000 \to 5400 \to 5832 \to 6298.56$ টাকা।",
        py_check=r"A = Fraction(5000) * Fraction(27, 25)**3; assert A == Fraction(157464, 25) and isclose(float(A), 6298.56)",
        score=64,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=[],
        en_cons=r"Core 3-year compounding calculation practicing rapid cubing ($27^3 = 19683$) and clean cancellation with $25^3 = 15625$.",
        bn_cons=r"$3$ বছরের সমূল চক্রবৃদ্ধি নির্ণয়ের মৌলিক অনুশীলনী, যেখানে $27^3 = 19683$ ও $25^3 = 15625$-এর সঙ্গে কাটাকুটির অনুশীলন হয়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 369): 6298.56 টাকা; exact check $5000 \times (27/25)^3 = 157464/25 = 6298.56$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৬৯)-এর উত্তর $6298.56$ টাকা-এর সঙ্গে হুবহু মিলেছে; $5000 \times (27/25)^3 = 6298.56$।",
    ))

    # 6.1 Q3
    items.append(make_q(
        qid="ch06-ex6_1-q3",
        number="3",
        category="Word Problem",
        en_q=r"Goutambabu borrowed ₹2,000 at $6\%$ compound interest per annum for $2$ years. Let us calculate how much compound interest he will pay after $2$ years.",
        bn_q=r"গৌতমবাবু $2000$ টাকা বার্ষিক $6\%$ চক্রবৃদ্ধি সুদের হারে $2$ বছরের জন্য ধার নিয়েছেন। $2$ বছর পরে তিনি কত টাকা চক্রবৃদ্ধি সুদ দেবেন তা হিসাব করে লিখি।",
        en_given=r"Principal $P = \text{Rs. } 2,000$, annual rate $r = 6\%$, time $n = 2\text{ years}$.",
        bn_given=r"আসল $P = 2000$ টাকা, বার্ষিক চক্রবৃদ্ধি সুদের হার $r = 6\%$, সময় $n = 2$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n,\quad CI = A - P$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n$, চক্রবৃদ্ধি সুদ $CI = A - P$",
        en_steps=[
            r"First calculate the compound amount after $2$ years: $$A = 2000\left(1 + \frac{6}{100}\right)^2 = 2000\left(\frac{53}{50}\right)^2$$",
            r"Evaluate: $$A = 2000 \times \frac{53 \times 53}{2500} = \frac{4 \times 2809}{5} = \frac{11236}{5} = 2247.20$$",
            r"Subtract the principal to find the compound interest: $$CI = A - P = 2247.20 - 2000 = 247.20$$",
        ],
        bn_steps=[
            r"প্রথমে $2$ বছর পরের সমূল চক্রবৃদ্ধি $A$ নির্ণয় করি: $$A = 2000\left(1 + \frac{6}{100}\right)^2 = 2000\left(\frac{53}{50}\right)^2$$",
            r"সরল করে পাই: $$A = 2000 \times \frac{53 \times 53}{2500} = \frac{4 \times 2809}{5} = \frac{11236}{5} = 2247.20$$ অর্থাৎ সমূল চক্রবৃদ্ধি $= 2247.20$ টাকা।",
            r"সমূল চক্রবৃদ্ধি থেকে আসল বিয়োগ করে চক্রবৃদ্ধি সুদ নির্ণয় করি: $$CI = A - P = 2247.20 - 2000 = 247.20$$ অর্থাৎ নির্ণেয় চক্রবৃদ্ধি সুদ $= 247.20$ টাকা।",
        ],
        en_ans=r"Goutambabu will pay **₹247.20** as compound interest after $2$ years.",
        bn_ans=r"$2$ বছর পরে গৌতমবাবু **$247.20$ টাকা** চক্রবৃদ্ধি সুদ দেবেন।",
        py_check=r"A = Fraction(2000) * Fraction(53, 50)**2; assert A - 2000 == Fraction(1236, 5) and isclose(float(A - 2000), 247.20)",
        score=58,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=[],
        en_cons=r"Introduces the crucial distinction between Compound Amount ($A$) and Compound Interest ($CI = A - P$); forgetting to subtract $P$ at the end costs board marks.",
        bn_cons=r"সমূল চক্রবৃদ্ধি ($A$) এবং চক্রবৃদ্ধি সুদ ($CI = A - P$)-এর পার্থক্য স্পষ্ট করে; শেষে আসল $P$ বিয়োগ করতে ভুলে গেলে পূর্ণ নম্বর কাটা যায়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 369): 247.20 টাকা; exact check $A = 2247.20, CI = 247.20$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৬৯)-এর উত্তর $247.20$ টাকা-এর সঙ্গে হুবহু মিলেছে; $A = 2247.20$, $CI = 247.20$।",
    ))

    # 6.1 Q4
    items.append(make_q(
        qid="ch06-ex6_1-q4",
        number="4",
        category="Standard",
        en_q=r"Find the compound interest on ₹30,000 at the rate of $9\%$ compound interest per annum for $3$ years.",
        bn_q=r"$30000$ টাকার বার্ষিক $9\%$ চক্রবৃদ্ধি সুদের হারে $3$ বছরের চক্রবৃদ্ধি সুদ নির্ণয় করি।",
        en_given=r"Principal $P = \text{Rs. } 30,000$, annual rate $r = 9\%$, time $n = 3\text{ years}$.",
        bn_given=r"আসল $P = 30000$ টাকা, বার্ষিক চক্রবৃদ্ধি সুদের হার $r = 9\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n,\quad CI = A - P$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n$, চক্রবৃদ্ধি সুদ $CI = A - P$",
        en_steps=[
            r"Write the compound amount after $3$ years: $$A = 30000\left(1 + \frac{9}{100}\right)^3 = 30000\left(\frac{109}{100}\right)^3$$",
            r"Compute $109^2 = 11881$ and $109^3 = 11881 \times 109 = 1295029$: $$A = 30000 \times \frac{1295029}{1000000} = \frac{3 \times 1295029}{100} = \frac{3885087}{100} = 38850.87$$",
            r"Subtract the principal $P = 30000$ to obtain the compound interest: $$CI = A - P = 38850.87 - 30000 = 8850.87$$",
        ],
        bn_steps=[
            r"$3$ বছরের সমূল চক্রবৃদ্ধি নির্ণয় করি: $$A = 30000\left(1 + \frac{9}{100}\right)^3 = 30000\left(\frac{109}{100}\right)^3$$",
            r"$109^2 = 11881$ এবং $109^3 = 11881 \times 109 = 1295029$ বসিয়ে পাই: $$A = 30000 \times \frac{1295029}{1000000} = \frac{3 \times 1295029}{100} = \frac{3885087}{100} = 38850.87$$ অর্থাৎ সমূল চক্রবৃদ্ধি $= 38850.87$ টাকা।",
            r"অতএব, $3$ বছরের চক্রবৃদ্ধি সুদ: $$CI = A - P = 38850.87 - 30000 = 8850.87$$ অর্থাৎ নির্ণেয় চক্রবৃদ্ধি সুদ $= 8850.87$ টাকা।",
        ],
        en_ans=r"The compound interest for $3$ years is **₹8,850.87**.",
        bn_ans=r"$3$ বছরের নির্ণেয় চক্রবৃদ্ধি সুদ **$8850.87$ টাকা**।",
        py_check=r"CI = Fraction(30000) * Fraction(109, 100)**3 - 30000; assert CI == Fraction(885087, 100) and isclose(float(CI), 8850.87)",
        score=62,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=[],
        en_cons=r"Tests careful cubing of a coprime numerator ($109^3 = 1295029$) where $\frac{109}{100}$ cannot be reduced; keep denominator as powers of $10$ for effortless decimal placement.",
        bn_cons=r"$\frac{109}{100}$ লঘিষ্ঠ করা যায় না বলে $109^3 = 1295029$ সতর্কভাবে গুণ করতে হয়; হরে $10$-এর ঘাত রাখলে দশমিক বসাতে কোনো ভুল হয় না।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 369): 8850.87 টাকা; exact rational $CI = 885087/100 = 8850.87$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৬৯)-এর উত্তর $8850.87$ টাকা-এর সঙ্গে হুবহু মিলেছে; নিখুঁত মান $8850.87$।",
    ))

    # 6.1 Q5 (Must-Do Board Classic: fractional year 2 1/2)
    items.append(make_q(
        qid="ch06-ex6_1-q5",
        number="5",
        category="Standard",
        en_q=r"Calculate the compound amount of ₹80,000 at the rate of $5\%$ compound interest per annum for $2\frac{1}{2}$ years.",
        bn_q=r"বার্ষিক $5\%$ চক্রবৃদ্ধি সুদের হারে $80000$ টাকার $2\frac{1}{2}$ বছরের সমূল চক্রবৃদ্ধি কত হবে, তা হিসাব করে লিখি।",
        en_given=r"Principal $P = \text{Rs. } 80,000$, annual rate $r = 5\%$, time $n = 2\frac{1}{2}\text{ years}$ ($2$ complete years $+ \frac{1}{2}$ year).",
        bn_given=r"আসল $P = 80000$ টাকা, বার্ষিক চক্রবৃদ্ধি সুদের হার $r = 5\%$, সময় $n = 2\frac{1}{2}$ বছর ($2$ পূর্ণ বছর $+ \frac{1}{2}$ বছর)।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^2\left(1 + \frac{\frac{1}{2} \cdot r}{100}\right)$",
        bn_formula=r"ভগ্নাংশ সময়ের সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^2\left(1 + \frac{\frac{1}{2} \cdot r}{100}\right)$",
        en_steps=[
            r"For $2\frac{1}{2}$ years under annual compounding, first calculate the compound amount for $2$ full years, and then add simple interest for the remaining $\frac{1}{2}$ year on that amount.",
            r"Compound amount at the end of $2$ years: $$A_2 = 80000\left(1 + \frac{5}{100}\right)^2 = 80000\left(\frac{21}{20}\right)^2 = 80000 \times \frac{441}{400} = 200 \times 441 = 88200$$",
            r"Simple interest on ₹88,200 for the remaining $\frac{1}{2}$ year at $5\%$ p.a.: $$I = \frac{88200 \times 5 \times \frac{1}{2}}{100} = 441 \times 5 = 2205$$",
            r"Therefore, total compound amount after $2\frac{1}{2}$ years: $$A = 88200 + 2205 = 90405$$ (Direct check: $80000 \times \frac{441}{400} \times \frac{41}{40} = 5 \times 441 \times 41 = 90405$.)",
        ],
        bn_steps=[
            r"বার্ষিক পর্বের ক্ষেত্রে $2\frac{1}{2}$ বছরের সমূল চক্রবৃদ্ধি নির্ণয়ের জন্য প্রথমে $2$ পূর্ণ বছরের সমূল চক্রবৃদ্ধি বের করে, ওই টাকার ওপর অবশিষ্ট $\frac{1}{2}$ বছরের সরল সুদ যোগ করতে হয়।",
            r"$2$ বছর শেষে সমূল চক্রবৃদ্ধি: $$A_2 = 80000\left(1 + \frac{5}{100}\right)^2 = 80000\left(\frac{21}{20}\right)^2 = 80000 \times \frac{441}{400} = 200 \times 441 = 88200$$ অর্থাৎ $2$ বছর পর সুদে-আসলে $= 88200$ টাকা।",
            r"অবশিষ্ট $\frac{1}{2}$ বছরের জন্য $88200$ টাকার বার্ষিক $5\%$ হারে সরল সুদ: $$I = \frac{88200 \times 5 \times \frac{1}{2}}{100} = 441 \times 5 = 2205$$ অর্থাৎ শেষ অর্ধ-বছরের সুদ $= 2205$ টাকা।",
            r"অতএব, $2\frac{1}{2}$ বছরের মোট সমূল চক্রবৃদ্ধি: $$A = 88200 + 2205 = 90405$$ (সরাসরি সূত্রে যাচাই: $80000 \times \frac{441}{400} \times \frac{41}{40} = 5 \times 441 \times 41 = 90405$ টাকা।)",
        ],
        en_ans=r"The compound amount for $2\frac{1}{2}$ years is **₹90,405**.",
        bn_ans=r"$2\frac{1}{2}$ বছরের নির্ণেয় সমূল চক্রবৃদ্ধি **$90405$ টাকা**।",
        py_check=r"A = Fraction(80000) * Fraction(21, 20)**2 * (1 + Fraction(5, 200)); assert A == 90405",
        score=90,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2018", "2022"],
        en_cons=r"Must-Do Board Classic! The ONLY fractional-year annual-compounding problem in Ex 6.1; students often mistakenly raise $\left(1 + \frac{r}{100}\right)$ to power $2.5$ instead of applying $\left(1 + \frac{r/2}{100}\right)$ for the last half-year.",
        bn_cons=r"মাধ্যমিকের অবশ্যপাঠ্য প্রশ্ন! কষে দেখি ৬.১-এ ভগ্নাংশ সময় ($2\frac{1}{2}$ বছর) যুক্ত একমাত্র বার্ষিক পর্বের অঙ্ক; পূর্ণ $2$ বছরের পর অবশিষ্ট $\frac{1}{2}$ বছরের জন্য $\left(1 + \frac{5/2}{100}\right)$ গুণ করতে হয়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 369): 90405 টাকা; exact integer check $80000 \times (21/20)^2 \times (41/40) = 90405$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৬৯)-এর উত্তর $90405$ টাকা-এর সঙ্গে হুবহু মিলেছে; $88200 + 2205 = 90405$।",
    ))

    # 6.1 Q6
    items.append(make_q(
        qid="ch06-ex6_1-q6",
        number="6",
        category="Word Problem",
        en_q=r"Chhandadebi borrowed some money at $8\%$ compound interest per annum for $2$ years. If the compound interest is ₹2,496, find how much money Chhandadebi borrowed.",
        bn_q=r"ছন্দাদেবী বার্ষিক $8\%$ চক্রবৃদ্ধি সুদের হারে কিছু টাকা $2$ বছরের জন্য ধার করেন। চক্রবৃদ্ধি সুদ $2496$ টাকা হলে ছন্দাদেবী কত টাকা ধার করেছিলেন নির্ণয় করি।",
        en_given=r"Compound interest $CI = \text{Rs. } 2,496$, annual rate $r = 8\%$, time $n = 2\text{ years}$.",
        bn_given=r"চক্রবৃদ্ধি সুদ $CI = 2496$ টাকা, বার্ষিক সুদের হার $r = 8\%$, সময় $n = 2$ বছর।",
        en_formula=r"$CI = P\left[\left(1 + \frac{r}{100}\right)^n - 1\right]$",
        bn_formula=r"চক্রবৃদ্ধি সুদ $CI = P\left[\left(1 + \frac{r}{100}\right)^n - 1\right]$",
        en_steps=[
            r"Let Chhandadebi borrow ₹$P$.",
            r"Compound interest for $2$ years at $8\%$ p.a.: $$CI = P\left[\left(1 + \frac{8}{100}\right)^2 - 1\right] = P\left[\left(\frac{27}{25}\right)^2 - 1\right] = P\left(\frac{729}{625} - 1\right) = \frac{104P}{625}$$",
            r"According to the problem, $CI = 2496$: $$\frac{104P}{625} = 2496$$",
            r"Solve for $P$ (noting $2496 \div 104 = 24$): $$P = \frac{2496 \times 625}{104} = 24 \times 625 = 15000$$",
        ],
        bn_steps=[
            r"ধরি, ছন্দাদেবী $P$ টাকা ধার করেছিলেন।",
            r"বার্ষিক $8\%$ হারে $P$ টাকার $2$ বছরের চক্রবৃদ্ধি সুদ: $$CI = P\left[\left(1 + \frac{8}{100}\right)^2 - 1\right] = P\left[\left(\frac{27}{25}\right)^2 - 1\right] = P\left(\frac{729}{625} - 1\right) = \frac{104P}{625}$$",
            r"শর্তানুসারে, চক্রবৃদ্ধি সুদ $2496$ টাকা: $$\frac{104P}{625} = 2496$$",
            r"সমাধান করে $P$ নির্ণয় করি ($2496 \div 104 = 24$): $$P = \frac{2496 \times 625}{104} = 24 \times 625 = 15000$$ অর্থাৎ তিনি $15000$ টাকা ধার করেছিলেন।",
        ],
        en_ans=r"Chhandadebi borrowed **₹15,000**.",
        bn_ans=r"ছন্দাদেবী **$15000$ টাকা** ধার করেছিলেন।",
        py_check=r"P = Fraction(2496) / (Fraction(27, 25)**2 - 1); assert P == 15000",
        score=78,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2019"],
        en_cons=r"High-priority principal-inversion problem where $CI$ (not $A$) is given; factoring $P\left(\frac{729 - 625}{625}\right) = \frac{104P}{625}$ makes $2496 \div 104 = 24$ completely exact.",
        bn_cons=r"চক্রবৃদ্ধি সুদ দেওয়া থাকলে আসল নির্ণয়ের গুরুত্বপূর্ণ অঙ্ক; $P\left(\frac{729 - 625}{625}\right) = \frac{104P}{625}$ লিখলে $2496 \div 104 = 24$ নিঃশেষে মিলে যায়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 369): 15000 টাকা; forward check $15000 \times [(27/25)^2 - 1] = 2496$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৬৯)-এর উত্তর $15000$ টাকা-এর সঙ্গে হুবহু মিলেছে; পুনর্যাচাইয়ে $CI = 2496$ টাকা।",
    ))

    # 6.1 Q7
    items.append(make_q(
        qid="ch06-ex6_1-q7",
        number="7",
        category="Standard",
        en_q=r"Calculate the principal whose compound interest for $3$ years at $10\%$ compound interest per annum will be ₹2,648.",
        bn_q=r"বার্ষিক $10\%$ চক্রবৃদ্ধির হার সুদে কোন আসলের $3$ বছরের চক্রবৃদ্ধি সুদ $2648$ হবে, তা হিসাব করে লিখি।",
        en_given=r"Compound interest $CI = \text{Rs. } 2,648$, annual rate $r = 10\%$, time $n = 3\text{ years}$.",
        bn_given=r"চক্রবৃদ্ধি সুদ $CI = 2648$ টাকা, বার্ষিক চক্রবৃদ্ধি সুদের হার $r = 10\%$, সময় $n = 3$ বছর।",
        en_formula=r"$CI = P\left[\left(1 + \frac{r}{100}\right)^n - 1\right]$",
        bn_formula=r"চক্রবৃদ্ধি সুদ $CI = P\left[\left(1 + \frac{r}{100}\right)^n - 1\right]$",
        en_steps=[
            r"Let the required principal be ₹$P$.",
            r"Compound interest for $3$ years at $10\%$ p.a.: $$CI = P\left[\left(1 + \frac{10}{100}\right)^3 - 1\right] = P\left[\left(\frac{11}{10}\right)^3 - 1\right] = P\left(\frac{1331}{1000} - 1\right) = \frac{331P}{1000}$$",
            r"By the given condition: $$\frac{331P}{1000} = 2648$$",
            r"Solve for $P$ (noting $331 \times 8 = 2648$): $$P = \frac{2648 \times 1000}{331} = 8 \times 1000 = 8000$$",
        ],
        bn_steps=[
            r"ধরি, নির্ণেয় আসল $= P$ টাকা।",
            r"বার্ষিক $10\%$ হারে $P$ টাকার $3$ বছরের চক্রবৃদ্ধি সুদ: $$CI = P\left[\left(1 + \frac{10}{100}\right)^3 - 1\right] = P\left[\left(\frac{11}{10}\right)^3 - 1\right] = P\left(\frac{1331}{1000} - 1\right) = \frac{331P}{1000}$$",
            r"শর্তানুসারে: $$\frac{331P}{1000} = 2648$$",
            r"$P$-এর মান নির্ণয় করি ($331 \times 8 = 2648$): $$P = \frac{2648 \times 1000}{331} = 8 \times 1000 = 8000$$ অর্থাৎ নির্ণেয় আসল $= 8,000$ টাকা।",
        ],
        en_ans=r"The required principal is **₹8,000**.",
        bn_ans=r"নির্ণেয় আসল **$8,000$ টাকা**।",
        py_check=r"P = Fraction(2648) / (Fraction(11, 10)**3 - 1); assert P == 8000",
        score=77,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2017"],
        en_cons=r"Classic 3-year $10\%$ principal-finding problem utilizing the iconic factor $11^3 - 10^3 = 331$ (and $2648 = 8 \times 331$).",
        bn_cons=r"$10\%$ হারে $3$ বছরের চক্রবৃদ্ধি সুদ থেকে আসল নির্ণয়ের জনপ্রিয় প্রশ্ন, যেখানে $11^3 - 10^3 = 331$ এবং $2648 = 8 \times 331$ সরাসরি মিলে যায়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 369): 8,000 টাকা; check $8000 \times 331/1000 = 2648$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৬৯)-এর উত্তর $8,000$ টাকা-এর সঙ্গে হুবহু মিলেছে; $8000 \times \frac{331}{1000} = 2648$।",
    ))

    # 6.1 Q8
    items.append(make_q(
        qid="ch06-ex6_1-q8",
        number="8",
        category="Word Problem",
        en_q=r"Rahamat uncle deposited some money in a co-operative bank at $9\%$ compound interest per annum and received ₹29,702.50 as total amount (principal + interest) after $2$ years. Find how much money Rahamat uncle deposited in the co-operative bank.",
        bn_q=r"রহমতচাচা বার্ষিক $9\%$ চক্রবৃদ্ধি হার সুদে কিছু টাকা সমবায় ব্যাংকে জমা রেখে $2$ বছর পরে সুদে-আসলে $29702.50$ টাকা ফেরত পেলেন। রহমতচাচা কত টাকা সমবায় ব্যাংকে জমা রেখেছিলেন নির্ণয় করি।",
        en_given=r"Compound amount $A = \text{Rs. } 29,702.50$, annual rate $r = 9\%$, time $n = 2\text{ years}$.",
        bn_given=r"সমূল চক্রবৃদ্ধি $A = 29702.50$ টাকা, বার্ষিক চক্রবৃদ্ধি সুদের হার $r = 9\%$, সময় $n = 2$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let Rahamat uncle deposit ₹$P$ in the co-operative bank.",
            r"Substitute $A = 29702.50$, $r = 9$, and $n = 2$ into $A = P\left(1 + \frac{r}{100}\right)^n$: $$P\left(1 + \frac{9}{100}\right)^2 = 29702.50 \implies P \times \left(\frac{109}{100}\right)^2 = \frac{297025}{10}$$",
            r"Compute $109^2 = 11881$ and solve for $P$: $$P \times \frac{11881}{10000} = \frac{297025}{10} \implies P = \frac{297025 \times 10000}{10 \times 11881} = \frac{297025 \times 1000}{11881}$$",
            r"Divide $297025$ by $11881$: since $11881 \times 25 = 297025$, we get: $$P = 25 \times 1000 = 25000$$",
        ],
        bn_steps=[
            r"ধরি, রহমতচাচা সমবায় ব্যাংকে $P$ টাকা জমা রেখেছিলেন।",
            r"সমূল চক্রবৃদ্ধির সূত্র $A = P\left(1 + \frac{r}{100}\right)^n$-এ প্রদত্ত মান বসিয়ে পাই: $$P\left(1 + \frac{9}{100}\right)^2 = 29702.50 \implies P \times \left(\frac{109}{100}\right)^2 = \frac{297025}{10}$$",
            r"$109^2 = 11881$ বসিয়ে $P$ নির্ণয় করি: $$P \times \frac{11881}{10000} = \frac{297025}{10} \implies P = \frac{297025 \times 10000}{10 \times 11881} = \frac{297025 \times 1000}{11881}$$",
            r"যেহেতু $11881 \times 25 = 297025$, তাই ভাগ করে পাই: $$P = 25 \times 1000 = 25000$$ অর্থাৎ তিনি $25,000$ টাকা জমা রেখেছিলেন।",
        ],
        en_ans=r"Rahamat uncle deposited **₹25,000** in the co-operative bank.",
        bn_ans=r"রহমতচাচা সমবায় ব্যাংকে **$25,000$ টাকা** জমা রেখেছিলেন।",
        py_check=r"P = Fraction(297025, 10) / Fraction(109, 100)**2; assert P == 25000",
        score=76,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2018"],
        en_cons=r"Popular word problem for finding principal $P$ from Compound Amount $A$; converting $29702.50 = \frac{297025}{10}$ makes the division by $109^2 = 11881$ exact ($= 25$).",
        bn_cons=r"সমূল চক্রবৃদ্ধি থেকে আসল নির্ণয়ের জনপ্রিয় অঙ্ক; $29702.50$-কে $\frac{297025}{10}$ আকারে লিখলে $109^2 = 11881$ দিয়ে ভাগ করে সহজেই $25$ পাওয়া যায়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 369): 25,000 টাকা; check $25000 \times (1.09)^2 = 29702.50$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৬৯)-এর উত্তর $25,000$ টাকা-এর সঙ্গে হুবহু মিলেছে; $25000 \times (1.09)^2 = 29702.50$।",
    ))

    # 6.1 Q9
    items.append(make_q(
        qid="ch06-ex6_1-q9",
        number="9",
        category="Standard",
        en_q=r"Calculate the principal whose compound amount for $3$ years at $8\%$ compound interest per annum will be ₹31,492.80.",
        bn_q=r"বার্ষিক $8\%$ চক্রবৃদ্ধি হার সুদে কত টাকার $3$ বছরের সমূল চক্রবৃদ্ধি $31492.80$ টাকা হবে, তা হিসাব করে লিখি।",
        en_given=r"Compound amount $A = \text{Rs. } 31,492.80$, annual rate $r = 8\%$, time $n = 3\text{ years}$.",
        bn_given=r"সমূল চক্রবৃদ্ধি $A = 31492.80$ টাকা, বার্ষিক চক্রবৃদ্ধি সুদের হার $r = 8\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the required principal be ₹$P$.",
            r"Substitute $A = 31492.80$, $r = 8$, and $n = 3$: $$P\left(1 + \frac{8}{100}\right)^3 = 31492.80 \implies P\left(\frac{27}{25}\right)^3 = \frac{314928}{10}$$",
            r"Since $27^3 = 19683$ and $25^3 = 15625$: $$P = \frac{314928 \times 15625}{10 \times 19683}$$",
            r"Divide $314928$ by $19683$: $19683 \times 16 = 314928$, hence: $$P = \frac{16 \times 15625}{10} = \frac{250000}{10} = 25000$$",
        ],
        bn_steps=[
            r"ধরি, নির্ণেয় আসল $= P$ টাকা।",
            r"সমূল চক্রবৃদ্ধির সূত্রে প্রদত্ত মান বসিয়ে পাই: $$P\left(1 + \frac{8}{100}\right)^3 = 31492.80 \implies P\left(\frac{27}{25}\right)^3 = \frac{314928}{10}$$",
            r"$27^3 = 19683$ এবং $25^3 = 15625$ বসিয়ে $P$ নির্ণয় করি: $$P = \frac{314928 \times 15625}{10 \times 19683}$$",
            r"যেহেতু $19683 \times 16 = 314928$, তাই ভাগ করে পাই: $$P = \frac{16 \times 15625}{10} = \frac{250000}{10} = 25000$$ অর্থাৎ নির্ণেয় আসল $= 25,000$ টাকা।",
        ],
        en_ans=r"The required principal is **₹25,000**.",
        bn_ans=r"নির্ণেয় আসল **$25,000$ টাকা**।",
        py_check=r"P = Fraction(314928, 10) / Fraction(27, 25)**3; assert P == 25000",
        score=75,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2020"],
        en_cons=r"3-year reverse compound amount problem testing division by $27^3 = 19683$; divide step-by-step by $27$ three times ($314928 \div 27 = 11664 \div 27 = 432 \div 27 = 16$) to stay error-free.",
        bn_cons=r"$3$ বছরের সমূল চক্রবৃদ্ধি থেকে আসল নির্ণয়ের অঙ্ক; $19683$ দিয়ে একসঙ্গে ভাগ না করে পরপর তিনবার $27$ দিয়ে ভাগ করলে ($314928 \div 27 = 11664 \div 27 = 432 \div 27 = 16$) কখনো ভুল হয় না।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 369): 25,000 টাকা; check $25000 \times (27/25)^3 = 31492.80$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৬৯)-এর উত্তর $25,000$ টাকা-এর সঙ্গে হুবহু মিলেছে; $25000 \times (27/25)^3 = 31492.80$।",
    ))

    # 6.1 Q10
    items.append(make_q(
        qid="ch06-ex6_1-q10",
        number="10",
        category="Standard",
        en_q=r"Find the difference between the compound interest and simple interest on ₹12,000 for $2$ years at $7.5\%$ per annum.",
        bn_q=r"বার্ষিক $7.5\%$ সুদের হারে $12000$ টাকার $2$ বছরের চক্রবৃদ্ধি সুদ ও সরল সুদের অন্তর নির্ণয় করি।",
        en_given=r"Principal $P = \text{Rs. } 12,000$, annual rate $r = 7.5\% = \frac{15}{2}\%$, time $n = 2\text{ years}$.",
        bn_given=r"আসল $P = 12000$ টাকা, বার্ষিক সুদের হার $r = 7.5\% = \frac{15}{2}\%$, সময় $n = 2$ বছর।",
        en_formula=r"$SI = \frac{Prn}{100},\quad CI = P\left(1 + \frac{r}{100}\right)^n - P$",
        bn_formula=r"সরল সুদ $SI = \frac{Prn}{100}$, চক্রবৃদ্ধি সুদ $CI = P\left(1 + \frac{r}{100}\right)^n - P$",
        en_steps=[
            r"Calculate the Simple Interest for $2$ years: $$SI = \frac{12000 \times 7.5 \times 2}{100} = 120 \times 15 = 1800$$",
            r"Calculate the Compound Amount for $2$ years noting $\frac{7.5}{100} = \frac{75}{1000} = \frac{3}{40}$: $$A = 12000\left(1 + \frac{3}{40}\right)^2 = 12000 \times \frac{43}{40} \times \frac{43}{40}$$",
            r"Simplify $A$: $$A = \frac{12000 \times 1849}{1600} = \frac{15 \times 1849}{2} = \frac{27735}{2} = 13867.50$$",
            r"Hence Compound Interest $CI = 13867.50 - 12000 = 1867.50$.",
            r"Required difference: $$CI - SI = 1867.50 - 1800 = 67.50$$ (Cross-check: $P\left(\frac{r}{100}\right)^2 = 12000 \times \left(\frac{3}{40}\right)^2 = \frac{12000 \times 9}{1600} = 67.50$.)",
        ],
        bn_steps=[
            r"$2$ বছরের সরল সুদ নির্ণয় করি: $$SI = \frac{12000 \times 7.5 \times 2}{100} = 120 \times 15 = 1800$$ অর্থাৎ সরল সুদ $= 1800$ টাকা।",
            r"$2$ বছরের সমূল চক্রবৃদ্ধি নির্ণয় করি; এখানে $\frac{7.5}{100} = \frac{75}{1000} = \frac{3}{40}$: $$A = 12000\left(1 + \frac{3}{40}\right)^2 = 12000 \times \frac{43}{40} \times \frac{43}{40}$$",
            r"সরল করে পাই: $$A = \frac{12000 \times 1849}{1600} = \frac{15 \times 1849}{2} = \frac{27735}{2} = 13867.50$$ অর্থাৎ সমূল চক্রবৃদ্ধি $= 13867.50$ টাকা।",
            r"অতএব, চক্রবৃদ্ধি সুদ $CI = 13867.50 - 12000 = 1867.50$ টাকা।",
            r"সুতরাং চক্রবৃদ্ধি সুদ ও সরল সুদের অন্তর: $$CI - SI = 1867.50 - 1800 = 67.50$$ (বিকল্প যাচাই: $P\left(\frac{r}{100}\right)^2 = 12000 \times \frac{9}{1600} = 67.50$ টাকা।)",
        ],
        en_ans=r"The difference between the compound interest and simple interest is **₹67.50**.",
        bn_ans=r"$2$ বছরের চক্রবৃদ্ধি সুদ ও সরল সুদের নির্ণেয় অন্তর **$67.50$ টাকা**।",
        py_check=r"P=Fraction(12000); r=Fraction(15,2); SI=P*r*2/100; CI=P*(1+r/100)**2 - P; assert SI == 1800 and CI - SI == Fraction(135, 2) and isclose(float(CI - SI), 67.50)",
        score=81,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2018"],
        en_cons=r"Classic 2-year $CI - SI$ problem with decimal rate ($7.5\%$); computing $SI$ and $CI$ separately and then subtracting guarantees full 5-mark board credit.",
        bn_cons=r"দশমিক হার ($7.5\%$) যুক্ত $2$ বছরের $CI - SI$ অন্তরের আদর্শ প্রশ্ন; মাধ্যমিকে পূর্ণ ৫ নম্বর পেতে সরল সুদ ও চক্রবৃদ্ধি সুদ আলাদাভাবে দেখিয়ে বিয়োগ করা সবচেয়ে নিরাপদ।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 369): 67.50 টাকা; exact check $SI=1800, CI=1867.50, CI-SI=67.50$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৬৯)-এর উত্তর $67.50$ টাকা-এর সঙ্গে হুবহু মিলেছে; $CI - SI = 67.50$ টাকা।",
    ))

    # 6.1 Q11 (with chart diagram)
    items.append(make_q(
        qid="ch06-ex6_1-q11",
        number="11",
        category="Standard",
        en_q=r"Calculate the difference between the compound interest and simple interest on ₹10,000 for $3$ years at $5\%$ per annum.",
        bn_q=r"$10,000$ টাকার বার্ষিক $5\%$ সুদের হারে $3$ বছরের চক্রবৃদ্ধি সুদ ও সরল সুদের পার্থক্য হিসাব করে লিখি।",
        en_given=r"Principal $P = \text{Rs. } 10,000$, annual rate $r = 5\%$, time $n = 3\text{ years}$.",
        bn_given=r"আসল $P = 10,000$ টাকা, বার্ষিক সুদের হার $r = 5\%$, সময় $n = 3$ বছর।",
        en_formula=r"$SI = \frac{Prn}{100},\quad CI = P\left(1 + \frac{r}{100}\right)^n - P$",
        bn_formula=r"সরল সুদ $SI = \frac{Prn}{100}$, চক্রবৃদ্ধি সুদ $CI = P\left(1 + \frac{r}{100}\right)^n - P$",
        en_steps=[
            r"Calculate Simple Interest for $3$ years: $$SI = \frac{10000 \times 5 \times 3}{100} = 1500$$",
            r"Calculate Compound Amount for $3$ years: $$A = 10000\left(1 + \frac{5}{100}\right)^3 = 10000\left(\frac{21}{20}\right)^3 = 10000 \times \frac{9261}{8000} = \frac{92610}{8} = 11576.25$$",
            r"Calculate Compound Interest: $$CI = A - P = 11576.25 - 10000 = 1576.25$$",
            r"Find the difference between Compound Interest and Simple Interest: $$CI - SI = 1576.25 - 1500 = 76.25$$",
        ],
        bn_steps=[
            r"$3$ বছরের সরল সুদ নির্ণয় করি: $$SI = \frac{10000 \times 5 \times 3}{100} = 1500$$ অর্থাৎ সরল সুদ $= 1500$ টাকা।",
            r"$3$ বছরের সমূল চক্রবৃদ্ধি নির্ণয় করি: $$A = 10000\left(1 + \frac{5}{100}\right)^3 = 10000\left(\frac{21}{20}\right)^3 = 10000 \times \frac{9261}{8000} = \frac{92610}{8} = 11576.25$$ অর্থাৎ সমূল চক্রবৃদ্ধি $= 11576.25$ টাকা।",
            r"$3$ বছরের চক্রবৃদ্ধি সুদ: $$CI = A - P = 11576.25 - 10000 = 1576.25$$ অর্থাৎ চক্রবৃদ্ধি সুদ $= 1576.25$ টাকা।",
            r"সুতরাং চক্রবৃদ্ধি সুদ ও সরল সুদের পার্থক্য: $$CI - SI = 1576.25 - 1500 = 76.25$$ অর্থাৎ নির্ণেয় পার্থক্য $= 76.25$ টাকা।",
        ],
        en_ans=r"The difference between the compound interest and simple interest for $3$ years is **₹76.25**.",
        bn_ans=r"$3$ বছরের চক্রবৃদ্ধি সুদ ও সরল সুদের নির্ণেয় পার্থক্য **$76.25$ টাকা**।",
        diagram={
            "type": "chart",
            "title": "3-Year SI vs CI Comparison (₹10,000 @ 5% p.a.)",
            "caption": r"Over $3$ years at $5\%$ p.a., Compound Interest (₹1,576.25) exceeds Simple Interest (₹1,500) by ₹76.25.",
            "variant": "interest-growth",
            "series": [
                {"label": "SI (3 yr)", "value": 1500, "sublabel": "₹1,500"},
                {"label": "CI (3 yr)", "value": 1576.25, "sublabel": "₹1,576.25"},
                {"label": "CI - SI", "value": 76.25, "sublabel": "₹76.25"},
            ],
            "meta": {"rate": "5% p.a."},
        },
        bn_diag_title="৩ বছরের সরল বনাম চক্রবৃদ্ধি সুদের তুলনা (১০,০০০ টাকা, বার্ষিক ৫% হারে)",
        bn_diag_caption=r"বার্ষিক $5\%$ হারে $3$ বছরে চক্রবৃদ্ধি সুদ ($1576.25$ টাকা) সরল সুদের ($1500$ টাকা) চেয়ে $76.25$ টাকা বেশি।",
        py_check=r"P=Fraction(10000); SI=P*5*3/100; CI=P*Fraction(21,20)**3 - P; assert SI == 1500 and CI - SI == Fraction(305, 4) and isclose(float(CI - SI), 76.25)",
        score=83,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2019", "2023"],
        en_cons=r"High-priority 3-year $CI - SI$ staple testing $21^3 = 9261$; remember the 3-year difference identity $D_3 = P\left(\frac{r}{100}\right)^2\left(3 + \frac{r}{100}\right)$ as a quick cross-check.",
        bn_cons=r"$3$ বছরের $CI - SI$ পার্থক্য নির্ণয়ের অতি গুরুত্বপূর্ণ প্রশ্ন, যেখানে $21^3 = 9261$ ব্যবহৃত হয়; দ্রুত যাচাইয়ের জন্য $D_3 = P\left(\frac{r}{100}\right)^2\left(3 + \frac{r}{100}\right)$ ব্যবহার করা যায়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 369): 76.25 টাকা; exact check $SI = 1500, CI = 1576.25, CI - SI = 76.25$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৬৯)-এর উত্তর $76.25$ টাকা-এর সঙ্গে হুবহু মিলেছে; $1576.25 - 1500 = 76.25$।",
    ))

    # 6.1 Q12 (Must-Do Board Classic: reverse 2-yr CI - SI)
    items.append(make_q(
        qid="ch06-ex6_1-q12",
        number="12",
        category="Word Problem",
        en_q=r"If the difference between the compound interest and simple interest on a certain sum of money for $2$ years at $9\%$ per annum is ₹129.60, calculate that sum of money.",
        bn_q=r"বার্ষিক $9\%$ সুদের হারে কিছু টাকার $2$ বছরের চক্রবৃদ্ধি সুদ ও সরল সুদের অন্তর $129.60$ টাকা হলে, ওই টাকার পরিমাণ হিসাব করে লিখি।",
        en_given=r"Difference $CI - SI = \text{Rs. } 129.60$, annual rate $r = 9\%$, time $n = 2\text{ years}$.",
        bn_given=r"চক্রবৃদ্ধি সুদ ও সরল সুদের অন্তর $CI - SI = 129.60$ টাকা, বার্ষিক সুদের হার $r = 9\%$, সময় $n = 2$ বছর।",
        en_formula=r"$SI = \frac{Prn}{100},\quad CI = P\left[\left(1 + \frac{r}{100}\right)^2 - 1\right]$",
        bn_formula=r"সরল সুদ $SI = \frac{Prn}{100}$, চক্রবৃদ্ধি সুদ $CI = P\left[\left(1 + \frac{r}{100}\right)^2 - 1\right]$",
        en_steps=[
            r"Let the required sum of money (principal) be ₹$P$.",
            r"Simple interest for $2$ years at $9\%$ p.a.: $$SI = \frac{P \times 9 \times 2}{100} = \frac{18P}{100}$$",
            r"Compound interest for $2$ years at $9\%$ p.a.: $$CI = P\left[\left(1 + \frac{9}{100}\right)^2 - 1\right] = P\left(\frac{11881}{10000} - 1\right) = \frac{1881P}{10000}$$",
            r"Compute $CI - SI$: $$CI - SI = \frac{1881P}{10000} - \frac{1800P}{10000} = \frac{81P}{10000}$$",
            r"Equate to ₹129.60 and solve for $P$: $$\frac{81P}{10000} = 129.60 \implies P = \frac{129.60 \times 10000}{81} = \frac{1296000}{81} = 16000$$",
        ],
        bn_steps=[
            r"ধরি, নির্ণেয় টাকার পরিমাণ (আসল) $= P$ টাকা।",
            r"বার্ষিক $9\%$ হারে $P$ টাকার $2$ বছরের সরল সুদ: $$SI = \frac{P \times 9 \times 2}{100} = \frac{18P}{100}$$",
            r"বার্ষিক $9\%$ হারে $P$ টাকার $2$ বছরের চক্রবৃদ্ধি সুদ: $$CI = P\left[\left(1 + \frac{9}{100}\right)^2 - 1\right] = P\left(\frac{11881}{10000} - 1\right) = \frac{1881P}{10000}$$",
            r"চক্রবৃদ্ধি সুদ ও সরল সুদের অন্তর নির্ণয় করি: $$CI - SI = \frac{1881P}{10000} - \frac{1800P}{10000} = \frac{81P}{10000}$$",
            r"শর্তানুসারে এই অন্তর $129.60$ টাকা: $$\frac{81P}{10000} = 129.60 \implies P = \frac{129.60 \times 10000}{81} = \frac{1296000}{81} = 16000$$ অর্থাৎ নির্ণেয় আসল $= 16,000$ টাকা।",
        ],
        en_ans=r"The required sum of money (principal) is **₹16,000**.",
        bn_ans=r"ওই টাকার নির্ণেয় পরিমাণ **$16,000$ টাকা**।",
        py_check=r"P = Fraction(1296, 10) / Fraction(9, 100)**2; assert P == 16000",
        score=89,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2017", "2022"],
        en_cons=r"Must-Do Board Classic for reverse 2-year $CI - SI$! Notice how $\frac{1881P - 1800P}{10000} = \frac{81P}{10000} = P\left(\frac{9}{100}\right)^2$ cleanly cancels with $1296 = 81 \times 16$.",
        bn_cons=r"$2$ বছরের $CI - SI$ অন্তর থেকে আসল নির্ণয়ের অবশ্যপাঠ্য মাধ্যমিক প্রশ্ন! $\frac{1881P - 1800P}{10000} = \frac{81P}{10000}$ রাখলে $1296 \div 81 = 16$ নিঃশেষে মিলে যায়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 16,000 টাকা; forward check $16000 \times (9/100)^2 = 129.60$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $16,000$ টাকা-এর সঙ্গে হুবহু মিলেছে; $16000 \times \frac{81}{10000} = 129.60$।",
    ))

    # 6.1 Q13 (Must-Do Board Classic: reverse 3-yr CI - SI = 930, with chart)
    items.append(make_q(
        qid="ch06-ex6_1-q13",
        number="13",
        category="Word Problem",
        en_q=r"If the difference between the compound interest and simple interest on a certain sum of money for $3$ years at $10\%$ per annum is ₹930, calculate that sum of money.",
        bn_q=r"যদি বার্ষিক $10\%$ হারে কিছু টাকার $3$ বছরের চক্রবৃদ্ধি সুদ ও সরল সুদের অন্তর $930$ টাকা হয়, তবে ওই টাকার পরিমাণ কত হিসাব করে লিখি।",
        en_given=r"Difference $CI - SI = \text{Rs. } 930$, annual rate $r = 10\%$, time $n = 3\text{ years}$.",
        bn_given=r"চক্রবৃদ্ধি সুদ ও সরল সুদের অন্তর $CI - SI = 930$ টাকা, বার্ষিক সুদের হার $r = 10\%$, সময় $n = 3$ বছর।",
        en_formula=r"$SI = \frac{Prn}{100},\quad CI = P\left[\left(1 + \frac{r}{100}\right)^3 - 1\right]$",
        bn_formula=r"সরল সুদ $SI = \frac{Prn}{100}$, চক্রবৃদ্ধি সুদ $CI = P\left[\left(1 + \frac{r}{100}\right)^3 - 1\right]$",
        en_steps=[
            r"Let the required sum of money (principal) be ₹$P$.",
            r"Simple Interest on ₹$P$ for $3$ years at $10\%$ p.a.: $$SI = \frac{P \times 10 \times 3}{100} = \frac{3P}{10}$$",
            r"Compound Interest on ₹$P$ for $3$ years at $10\%$ p.a.: $$CI = P\left(1 + \frac{10}{100}\right)^3 - P = P\left(\frac{11}{10}\right)^3 - P = \frac{1331P}{1000} - P = \frac{331P}{1000}$$",
            r"Find $CI - SI$ in terms of $P$: $$CI - SI = \frac{331P}{1000} - \frac{300P}{1000} = \frac{31P}{1000}$$",
            r"Equate to ₹930 and solve for $P$: $$\frac{31P}{1000} = 930 \implies P = \frac{930 \times 1000}{31} = 30 \times 1000 = 30000$$",
        ],
        bn_steps=[
            r"ধরি, নির্ণেয় টাকার পরিমাণ (আসল) $= P$ টাকা।",
            r"বার্ষিক $10\%$ হারে $P$ টাকার $3$ বছরের সরল সুদ: $$SI = \frac{P \times 10 \times 3}{100} = \frac{3P}{10}$$",
            r"বার্ষিক $10\%$ হারে $P$ টাকার $3$ বছরের চক্রবৃদ্ধি সুদ: $$CI = P\left(1 + \frac{10}{100}\right)^3 - P = P\left(\frac{11}{10}\right)^3 - P = \frac{1331P}{1000} - P = \frac{331P}{1000}$$",
            r"$P$-এর মাধ্যমে চক্রবৃদ্ধি সুদ ও সরল সুদের অন্তর নির্ণয় করি: $$CI - SI = \frac{331P}{1000} - \frac{300P}{1000} = \frac{31P}{1000}$$",
            r"শর্তানুসারে এই অন্তর $930$ টাকা: $$\frac{31P}{1000} = 930 \implies P = \frac{930 \times 1000}{31} = 30 \times 1000 = 30000$$ অর্থাৎ নির্ণেয় আসল $= 30,000$ টাকা।",
        ],
        en_ans=r"The required sum of money (principal) is **₹30,000**.",
        bn_ans=r"ওই টাকার নির্ণেয় পরিমাণ **$30,000$ টাকা**।",
        diagram={
            "type": "chart",
            "title": "3-Year SI vs CI Surplus for ₹30,000 @ 10% p.a.",
            "caption": r"At $P = \text{Rs. } 30,000$ and $10\%$ p.a., $SI = \text{Rs. } 9,000$, $CI = \text{Rs. } 9,930$, giving exact difference $CI - SI = \text{Rs. } 930$.",
            "variant": "interest-growth",
            "series": [
                {"label": "SI (3 yr)", "value": 9000, "sublabel": "₹9,000"},
                {"label": "CI (3 yr)", "value": 9930, "sublabel": "₹9,930"},
                {"label": "CI - SI", "value": 930, "sublabel": "₹930"},
            ],
            "meta": {"principal": "₹30,000"},
        },
        bn_diag_title="৩ বছরের সরল বনাম চক্রবৃদ্ধি সুদ ও অন্তর (৩০,০০০ টাকা, বার্ষিক ১০% হারে)",
        bn_diag_caption=r"আসল $30,000$ টাকা ও বার্ষিক $10\%$ হারে সরল সুদ $9,000$ টাকা এবং চক্রবৃদ্ধি সুদ $9,930$ টাকা — অন্তর ঠিক $930$ টাকা।",
        py_check=r"P=30000; SI=P*10*3//100; CI=P*1331//1000 - P; assert SI == 9000 and CI == 9930 and CI - SI == 930",
        score=96,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2018", "2020", "2024"],
        en_cons=r"Premier Madhyamik Q5 reverse 3-year $CI - SI$ board classic! Keep fractions exact ($\frac{331P}{1000} - \frac{300P}{1000} = \frac{31P}{1000}$) so $930 \div 31 = 30$ cancels effortlessly.",
        bn_cons=r"মাধ্যমিক প্রশ্ন ৫ (৫ নম্বর)-এর সর্বাধিক গুরুত্বপূর্ণ বিপরীত $CI - SI$ সমস্যা! ভগ্নাংশে ($\frac{331P}{1000} - \frac{300P}{1000} = \frac{31P}{1000}$) রাখলে $930 \div 31 = 30$ মুহূর্তেই মিলে যায়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 30,000 টাকা; forward check $SI=9000, CI=9930, CI-SI=930$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $30,000$ টাকা-এর সঙ্গে হুবহু মিলেছে; $9930 - 9000 = 930$ টাকা।",
    ))

    # 6.1 Q14
    items.append(make_q(
        qid="ch06-ex6_1-q14",
        number="14",
        category="Standard",
        en_q=r"If the annual rate of compound interest is $7\%$ for the first year and $8\%$ for the second year, calculate the compound interest on ₹6,000 for $2$ years.",
        bn_q=r"বার্ষিক চক্রবৃদ্ধি সুদের হার যদি প্রথম বছর $7\%$ এবং দ্বিতীয় বছর $8\%$ হয়, তবে $6000$ টাকার $2$ বছরের চক্রবৃদ্ধি সুদ হিসাব করে লিখি।",
        en_given=r"Principal $P = \text{Rs. } 6,000$, 1st year rate $r_1 = 7\%$, 2nd year rate $r_2 = 8\%$, time $n = 2\text{ years}$.",
        bn_given=r"আসল $P = 6000$ টাকা, প্রথম বছরের সুদের হার $r_1 = 7\%$, দ্বিতীয় বছরের সুদের হার $r_2 = 8\%$, সময় $= 2$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right),\quad CI = A - P$",
        bn_formula=r"ভিন্ন হারের সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right)$, চক্রবৃদ্ধি সুদ $CI = A - P$",
        en_steps=[
            r"Apply the variable-rate compound amount formula: $$A = P\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right)$$",
            r"Substitute $P = 6000$, $r_1 = 7$, and $r_2 = 8$: $$A = 6000\left(1 + \frac{7}{100}\right)\left(1 + \frac{8}{100}\right) = 6000 \times \frac{107}{100} \times \frac{108}{100}$$",
            r"Evaluate the product: $$A = \frac{6 \times 107 \times 108}{10} = \frac{6 \times 11556}{10} = \frac{69336}{10} = 6933.60$$",
            r"Subtract the principal to find the compound interest: $$CI = A - P = 6933.60 - 6000 = 933.60$$",
        ],
        bn_steps=[
            r"ভিন্ন বার্ষিক হারের ক্ষেত্রে সমূল চক্রবৃদ্ধির সূত্র প্রয়োগ করি: $$A = P\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right)$$",
            r"$P = 6000$, $r_1 = 7$ এবং $r_2 = 8$ বসিয়ে পাই: $$A = 6000\left(1 + \frac{7}{100}\right)\left(1 + \frac{8}{100}\right) = 6000 \times \frac{107}{100} \times \frac{108}{100}$$",
            r"গুণফল নির্ণয় করি: $$A = \frac{6 \times 107 \times 108}{10} = \frac{6 \times 11556}{10} = \frac{69336}{10} = 6933.60$$ অর্থাৎ সমূল চক্রবৃদ্ধি $= 6933.60$ টাকা।",
            r"অতএব, $2$ বছরের চক্রবৃদ্ধি সুদ: $$CI = A - P = 6933.60 - 6000 = 933.60$$ অর্থাৎ নির্ণেয় চক্রবৃদ্ধি সুদ $= 933.60$ টাকা।",
        ],
        en_ans=r"The compound interest for $2$ years is **₹933.60**.",
        bn_ans=r"$2$ বছরের নির্ণেয় চক্রবৃদ্ধি সুদ **$933.60$ টাকা**।",
        py_check=r"A = Fraction(6000) * Fraction(107, 100) * Fraction(108, 100); assert A - 6000 == Fraction(4668, 5) and isclose(float(A - 6000), 933.60)",
        score=76,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2019"],
        en_cons=r"High-priority variable-rate problem directly supporting the conceptual MCQ in Ex 6.2 Q16(A)(i); multiply sequential factors $\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right)$ rather than averaging rates.",
        bn_cons=r"ভিন্ন বার্ষিক সুদের হারের গুরুত্বপূর্ণ প্রশ্ন (যা কষে দেখি ৬.২-এর MCQ 16(A)(i)-এরও মূল ধারণা); সুদের হারের গড় না করে পরপর $\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right)$ গুণ করতে হয়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 933.60 টাকা; exact check $A = 6933.60, CI = 933.60$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $933.60$ টাকা-এর সঙ্গে হুবহু মিলেছে; $6933.60 - 6000 = 933.60$।",
    ))

    # 6.1 Q15
    items.append(make_q(
        qid="ch06-ex6_1-q15",
        number="15",
        category="Standard",
        en_q=r"If the annual rate of compound interest is $5\%$ for the first year and $6\%$ for the second year, find the compound interest on ₹5,000 for $2$ years.",
        bn_q=r"বার্ষিক চক্রবৃদ্ধি সুদের হার যদি প্রথম বছর $5\%$ এবং দ্বিতীয় বছর $6\%$ হয়, তবে $5000$ টাকার $2$ বছরের চক্রবৃদ্ধি সুদ নির্ণয় করি।",
        en_given=r"Principal $P = \text{Rs. } 5,000$, 1st year rate $r_1 = 5\%$, 2nd year rate $r_2 = 6\%$, time $n = 2\text{ years}$.",
        bn_given=r"আসল $P = 5000$ টাকা, প্রথম বছরের সুদের হার $r_1 = 5\%$, দ্বিতীয় বছরের সুদের হার $r_2 = 6\%$, সময় $= 2$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right),\quad CI = A - P$",
        bn_formula=r"ভিন্ন হারের সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right)$, চক্রবৃদ্ধি সুদ $CI = A - P$",
        en_steps=[
            r"Calculate the compound amount after $2$ years with variable annual rates $r_1 = 5\%$ and $r_2 = 6\%$: $$A = 5000\left(1 + \frac{5}{100}\right)\left(1 + \frac{6}{100}\right) = 5000 \times \frac{105}{100} \times \frac{106}{100}$$",
            r"Simplify the product: $$A = \frac{5 \times 105 \times 106}{10} = \frac{105 \times 106}{2} = 105 \times 53 = 5565$$",
            r"Subtract the principal to find the compound interest: $$CI = A - P = 5565 - 5000 = 565$$",
        ],
        bn_steps=[
            r"প্রথম বছর $r_1 = 5\%$ এবং দ্বিতীয় বছর $r_2 = 6\%$ হারে $2$ বছরের সমূল চক্রবৃদ্ধি নির্ণয় করি: $$A = 5000\left(1 + \frac{5}{100}\right)\left(1 + \frac{6}{100}\right) = 5000 \times \frac{105}{100} \times \frac{106}{100}$$",
            r"সরল করে পাই: $$A = \frac{5 \times 105 \times 106}{10} = \frac{105 \times 106}{2} = 105 \times 53 = 5565$$ অর্থাৎ সমূল চক্রবৃদ্ধি $= 5565$ টাকা।",
            r"অতএব, $2$ বছরের চক্রবৃদ্ধি সুদ: $$CI = A - P = 5565 - 5000 = 565$$ অর্থাৎ নির্ণেয় চক্রবৃদ্ধি সুদ $= 565$ টাকা।",
        ],
        en_ans=r"The compound interest for $2$ years is **₹565**.",
        bn_ans=r"$2$ বছরের নির্ণেয় চক্রবৃদ্ধি সুদ **$565$ টাকা**।",
        py_check=r"A = Fraction(5000) * Fraction(105, 100) * Fraction(106, 100); assert A == 5565 and A - 5000 == 565",
        score=68,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=[],
        en_cons=r"Clean companion practice problem to Q14 yielding an exact integer interest (₹565); also serves as an ideal 2-mark VSA question.",
        bn_cons=r"প্রশ্ন ১৪-এর অনুরূপ অনুশীলনী, যার উত্তর নিখুঁত পূর্ণসংখ্যা ($565$ টাকা); মাধ্যমিকের ২ নম্বরের সংক্ষিপ্ত প্রশ্নের জন্যও অত্যন্ত উপযোগী।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 565 টাকা; exact check $A = 5565, CI = 565$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $565$ টাকা-এর সঙ্গে হুবহু মিলেছে; $5565 - 5000 = 565$।",
    ))

    # 6.1 Q16 (Must-Do Board Classic: 1-yr SI=50, 2-yr CI=102)
    items.append(make_q(
        qid="ch06-ex6_1-q16",
        number="16",
        category="Word Problem",
        en_q=r"If the simple interest on a certain principal for $1$ year is ₹50 and the compound interest for $2$ years is ₹102, calculate the principal and the annual rate of interest.",
        bn_q=r"কোনো নির্দিষ্ট পরিমাণ মূলধনের $1$ বছরের সরল সুদ $50$ টাকা এবং $2$ বছরের চক্রবৃদ্ধি সুদ $102$ টাকা হলে, মূলধনের পরিমাণ ও বার্ষিক সুদের হার হিসাব করে লিখি।",
        en_given=r"1-year Simple Interest $SI_1 = \text{Rs. } 50$, 2-year Compound Interest $CI_2 = \text{Rs. } 102$.",
        bn_given=r"$1$ বছরের সরল সুদ $SI_1 = 50$ টাকা এবং $2$ বছরের চক্রবৃদ্ধি সুদ $CI_2 = 102$ টাকা।",
        en_formula=r"$SI_2 = 2 \cdot SI_1,\quad CI_2 - SI_2 = \frac{SI_1 \cdot r}{100},\quad SI_1 = \frac{P \cdot r}{100}$",
        bn_formula=r"$SI_2 = 2 \cdot SI_1$, $CI_2 - SI_2 = \frac{SI_1 \cdot r}{100}$, $SI_1 = \frac{P \cdot r}{100}$",
        en_steps=[
            r"Since simple interest is the same every year, $2$ years' simple interest is: $$SI_2 = 2 \times 50 = 100$$",
            r"The first year's compound interest equals the first year's simple interest (₹50). Hence, the excess of $CI_2$ over $SI_2$ is simply $1$ year's interest earned on the 1st year's interest (₹50): $$CI_2 - SI_2 = 102 - 100 = 2$$",
            r"Let the annual rate of interest be $r\%$. Then $1$ year's interest on ₹50 at $r\%$ equals ₹2: $$\frac{50 \times r \times 1}{100} = 2 \implies \frac{r}{2} = 2 \implies r = 4$$ So the annual rate of interest is $4\%$.",
            r"Let the principal be ₹$P$. Using 1st year's simple interest $= \text{Rs. } 50$ at $r = 4\%$: $$\frac{P \times 4 \times 1}{100} = 50 \implies P = \frac{50 \times 100}{4} = 1250$$",
        ],
        bn_steps=[
            r"যেহেতু প্রতি বছরের সরল সুদ সমান, তাই $2$ বছরের সরল সুদ হবে: $$SI_2 = 2 \times 50 = 100$$ অর্থাৎ $2$ বছরের সরল সুদ $= 100$ টাকা।",
            r"প্রথম বছরের চক্রবৃদ্ধি সুদ ও সরল সুদ সমান ($50$ টাকা)। তাই $2$ বছরের চক্রবৃদ্ধি সুদ ও সরল সুদের পার্থক্য হল শুধুমাত্র প্রথম বছরের সুদ ($50$ টাকা)-এর ওপর $1$ বছরের সুদ: $$CI_2 - SI_2 = 102 - 100 = 2$$ অর্থাৎ $50$ টাকার $1$ বছরের সুদ $= 2$ টাকা।",
            r"ধরি, বার্ষিক সুদের হার $= r\%$। তাহলে: $$\frac{50 \times r \times 1}{100} = 2 \implies \frac{r}{2} = 2 \implies r = 4$$ অর্থাৎ বার্ষিক সুদের হার $= 4\%$।",
            r"ধরি, মূলধনের পরিমাণ $= P$ টাকা। বার্ষিক $4\%$ হারে $1$ বছরের সরল সুদ $50$ টাকা হওয়ায়: $$\frac{P \times 4 \times 1}{100} = 50 \implies P = \frac{50 \times 100}{4} = 1250$$ অর্থাৎ নির্ণেয় মূলধন $= 1250$ টাকা।",
        ],
        en_ans=r"The principal is **₹1,250** and the annual rate of interest is **$4\%$**.",
        bn_ans=r"নির্ণেয় মূলধনের পরিমাণ **$1250$ টাকা** এবং বার্ষিক সুদের হার **$4\%$**।",
        py_check=r"P, r = 1250, 4; assert P*r/100 == 50 and P*(Fraction(104,100)**2 - 1) == 102",
        score=92,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2018", "2021", "2024"],
        en_cons=r"Must-Do Board Classic! Watch closely: the question gives **1-year** SI (₹50) and **2-year** CI (₹102) — students often rush and subtract $102 - 50$ instead of doubling SI first to $100$!",
        bn_cons=r"মাধ্যমিকের অবশ্যপাঠ্য প্রশ্ন! বিশেষ সতর্কতা: এখানে **$1$ বছরের** সরল সুদ ($50$ টাকা) এবং **$2$ বছরের** চক্রবৃদ্ধি সুদ ($102$ টাকা) দেওয়া আছে — তাই প্রথমে $2$ বছরের সরল সুদ $2 \times 50 = 100$ টাকা বের করে তবেই বিয়োগ করবে!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 1250 টাকা, 4%; check $SI_1 = 50, CI_2 = 1250[(1.04)^2 - 1] = 102$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $1250$ টাকা, $4\%$-এর সঙ্গে হুবহু মিলেছে; যাচাইকৃত।",
    ))

    # 6.1 Q17 (Must-Do Board Classic: 2-yr SI=8400, 2-yr CI=8652, with chart)
    items.append(make_q(
        qid="ch06-ex6_1-q17",
        number="17",
        category="Word Problem",
        en_q=r"If the simple interest and compound interest on a certain principal for $2$ years are ₹8,400 and ₹8,652 respectively, calculate the principal and the annual rate of interest.",
        bn_q=r"কোনো মূলধনের $2$ বছরের সুদ ও চক্রবৃদ্ধি সুদ যথাক্রমে $8400$ টাকা এবং $8652$ টাকা হলে মূলধন ও বার্ষিক সুদের হার হিসাব করে লিখি।",
        en_given=r"2-year Simple Interest $SI_2 = \text{Rs. } 8,400$, 2-year Compound Interest $CI_2 = \text{Rs. } 8,652$.",
        bn_given=r"$2$ বছরের সরল সুদ $SI_2 = 8400$ টাকা এবং $2$ বছরের চক্রবৃদ্ধি সুদ $CI_2 = 8652$ টাকা।",
        en_formula=r"$SI_1 = \frac{SI_2}{2},\quad CI_2 - SI_2 = \frac{SI_1 \cdot r}{100},\quad SI_1 = \frac{P \cdot r}{100}$",
        bn_formula=r"$1$ বছরের সরল সুদ $SI_1 = \frac{SI_2}{2}$, এবং $CI_2 - SI_2 = \frac{SI_1 \cdot r}{100}$",
        en_steps=[
            r"Since simple interest is identical for every year, simple interest for $1$ year is: $$SI_1 = \frac{8400}{2} = 4200$$",
            r"Because 1st year's compound interest equals 1st year's simple interest (₹4,200), the difference $CI_2 - SI_2$ is purely $1$ year's interest earned on ₹4,200 during the 2nd year: $$CI_2 - SI_2 = 8652 - 8400 = 252$$",
            r"Let the annual rate of interest be $r\%$. Then $r\%$ of ₹4,200 equals ₹252: $$\frac{4200 \times r \times 1}{100} = 252 \implies 42r = 252 \implies r = \frac{252}{42} = 6$$ Hence the annual rate of interest is $6\%$.",
            r"Let the principal be ₹$P$. Since $1$ year's simple interest on ₹$P$ at $6\%$ is ₹4,200: $$\frac{P \times 6 \times 1}{100} = 4200 \implies P = \frac{4200 \times 100}{6} = 70000$$",
        ],
        bn_steps=[
            r"যেহেতু প্রতি বছরের সরল সুদ সমান, তাই $1$ বছরের সরল সুদ: $$SI_1 = \frac{8400}{2} = 4200$$ অর্থাৎ প্রথম বছরের সরল সুদ $= 4200$ টাকা।",
            r"প্রথম বছরের চক্রবৃদ্ধি সুদ ও সরল সুদ সমান ($4200$ টাকা)। সুতরাং $2$ বছরের চক্রবৃদ্ধি সুদ ও সরল সুদের পার্থক্য হল প্রথম বছরের সুদ ($4200$ টাকা)-এর ওপর দ্বিতীয় বছরের সুদ: $$CI_2 - SI_2 = 8652 - 8400 = 252$$ অর্থাৎ $4200$ টাকার $1$ বছরের সুদ $= 252$ টাকা।",
            r"ধরি, বার্ষিক সুদের হার $= r\%$। তাহলে: $$\frac{4200 \times r \times 1}{100} = 252 \implies 42r = 252 \implies r = \frac{252}{42} = 6$$ অর্থাৎ বার্ষিক সুদের হার $= 6\%$।",
            r"ধরি, নির্ণেয় মূলধন $= P$ টাকা। বার্ষিক $6\%$ হারে $1$ বছরের সরল সুদ $4200$ টাকা হওয়ায়: $$\frac{P \times 6 \times 1}{100} = 4200 \implies P = \frac{4200 \times 100}{6} = 70000$$ অর্থাৎ নির্ণেয় মূলধন $= 70,000$ টাকা।",
        ],
        en_ans=r"The principal is **₹70,000** and the annual rate of interest is **$6\%$**.",
        bn_ans=r"নির্ণেয় মূলধন **$70,000$ টাকা** এবং বার্ষিক সুদের হার **$6\%$**।",
        diagram={
            "type": "chart",
            "title": "Why 2-Year CI Exceeds SI by ₹252 (P = ₹70,000, r = 6%)",
            "caption": r"Year 1 earns ₹4,200 under both SI and CI; Year 2 CI earns ₹4,200 $+$ $6\%$ of ₹4,200 (₹252) $=$ ₹4,452.",
            "variant": "interest-growth",
            "series": [
                {"label": "Yr 1 SI/CI", "value": 4200, "sublabel": "₹4,200"},
                {"label": "Yr 2 SI", "value": 4200, "sublabel": "₹4,200"},
                {"label": "Yr 2 CI", "value": 4452, "sublabel": "₹4,452"},
                {"label": "Extra (6%)", "value": 252, "sublabel": "+₹252"},
            ],
            "meta": {"rate": "6% p.a."},
        },
        bn_diag_title="২ বছরে চক্রবৃদ্ধি সুদ কেন ২৫২ টাকা বেশি (মূলধন ৭০,০০০ টাকা, হার ৬%)",
        bn_diag_caption=r"প্রথম বছরে উভয় সুদই $4200$ টাকা; দ্বিতীয় বছরে চক্রবৃদ্ধি সুদ $= 4200 + 4200$-এর $6\%$ ($252$) $= 4452$ টাকা।",
        py_check=r"P, r = 70000, 6; assert P*r*2//100 == 8400 and P*(Fraction(106,100)**2 - 1) == 8652",
        score=97,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2017", "2020", "2023", "2025"],
        en_cons=r"The #1 highest-yield 5-mark Madhyamik Q5 classic in all of Chapter 6! Recognizing $CI_2 - SI_2 = \text{1-yr interest on } SI_1$ finds $r = 6\%$ and $P = \text{Rs. } 70,000$ in four crisp lines.",
        bn_cons=r"ষষ্ঠ অধ্যায়ের ১ নম্বর অবশ্যপাঠ্য মাধ্যমিক ৫ নম্বরের প্রশ্ন! $CI_2 - SI_2 =$ প্রথম বছরের সুদের ওপর $1$ বছরের সুদ — এই নীতি প্রয়োগ করলে মাত্র চার ধাপে $r = 6\%$ এবং $P = 70,000$ টাকা নিখুঁতভাবে বের হয়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 70,000 টাকা, 6%; verified $SI_2 = 8400, CI_2 = 8652$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $70,000$ টাকা, $6\%$-এর সঙ্গে হুবহু মিলেছে; যাচাইকৃত।",
    ))

    # 6.1 Q18 (Must-Do Board Classic: half-yearly 6000 @ 8% for 1 yr)
    items.append(make_q(
        qid="ch06-ex6_1-q18",
        number="18",
        category="Word Problem",
        en_q=r"Find the compound interest on ₹6,000 for $1$ year at $8\%$ compound interest per annum when interest is payable every $6$ months (half-yearly).",
        bn_q=r"$6$ মাস অন্তর দেয় বার্ষিক $8\%$ চক্রবৃদ্ধি হার সুদে $6000$ টাকার $1$ বছরের চক্রবৃদ্ধি সুদ নির্ণয় করি।",
        en_given=r"Principal $P = \text{Rs. } 6,000$, annual rate $R = 8\%$, time $t = 1\text{ year}$, compounding interval $= 6\text{ months}$ ($2$ periods/year).",
        bn_given=r"আসল $P = 6000$ টাকা, বার্ষিক সুদের হার $R = 8\%$, সময় $t = 1$ বছর, সুদের পর্ব $6$ মাস অন্তর (অর্থাৎ বছরে $2$টি পর্ব)।",
        en_formula=r"$A = P\left(1 + \frac{R/2}{100}\right)^{2t},\quad CI = A - P$",
        bn_formula=r"ষাণ্মাসিক সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{R/2}{100}\right)^{2t}$, চক্রবৃদ্ধি সুদ $CI = A - P$",
        en_steps=[
            r"Since interest is compounded every $6$ months (half-yearly), there are $\frac{12}{6} = 2$ compounding intervals per year.",
            r"Half-yearly rate $r = \frac{8\%}{2} = 4\%$, and total number of intervals in $1$ year is $n = 2 \times 1 = 2$.",
            r"Compute the compound amount: $$A = 6000\left(1 + \frac{4}{100}\right)^2 = 6000\left(\frac{26}{25}\right)^2 = 6000 \times \frac{676}{625}$$",
            r"Divide numerator and denominator by $125$: $$A = \frac{48 \times 676}{5} = \frac{32448}{5} = 6489.60$$",
            r"Subtract the principal to find the compound interest: $$CI = A - P = 6489.60 - 6000 = 489.60$$",
        ],
        bn_steps=[
            r"যেহেতু সুদ $6$ মাস অন্তর দেয় (ষাণ্মাসিক পর্ব), তাই বছরে মোট পর্বসংখ্যা $= \frac{12}{6} = 2$।",
            r"প্রতি $6$ মাসের সুদের হার $r = \frac{8\%}{2} = 4\%$ এবং $1$ বছরে মোট পর্বসংখ্যা $n = 2 \times 1 = 2$।",
            r"সমূল চক্রবৃদ্ধি নির্ণয় করি: $$A = 6000\left(1 + \frac{4}{100}\right)^2 = 6000\left(\frac{26}{25}\right)^2 = 6000 \times \frac{676}{625}$$",
            r"লব ও হরকে $125$ দিয়ে ভাগ করে সরল করি: $$A = \frac{48 \times 676}{5} = \frac{32448}{5} = 6489.60$$ অর্থাৎ সমূল চক্রবৃদ্ধি $= 6489.60$ টাকা।",
            r"অতএব, $1$ বছরের নির্ণেয় চক্রবৃদ্ধি সুদ: $$CI = A - P = 6489.60 - 6000 = 489.60$$ অর্থাৎ চক্রবৃদ্ধি সুদ $= 489.60$ টাকা।",
        ],
        en_ans=r"The compound interest for $1$ year (compounded half-yearly) is **₹489.60**.",
        bn_ans=r"$6$ মাস অন্তর দেয় হলে $1$ বছরের নির্ণেয় চক্রবৃদ্ধি সুদ **$489.60$ টাকা**।",
        py_check=r"A = Fraction(6000) * Fraction(26, 25)**2; assert A - 6000 == Fraction(2448, 5) and isclose(float(A - 6000), 489.60)",
        score=91,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2017", "2020", "2023"],
        en_cons=r"Must-Do half-yearly compounding Q5 classic! Top board trap: halving $R$ to $4\%$ without doubling $t$ to $2$, or stopping at Amount $A = \text{Rs. } 6,489.60$ instead of subtracting $P$.",
        bn_cons=r"ষাণ্মাসিক পর্বের অবশ্যপাঠ্য মাধ্যমিক প্রশ্ন! সাধারণ ফাঁদ: সুদের হার অর্ধেক ($4\%$) করে সময় দ্বিগুণ ($2$) না করা, অথবা সমূল চক্রবৃদ্ধি বের করে আসল বিয়োগ করতে ভুলে যাওয়া।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 489.60 টাকা; exact check $6000 \times (1.04)^2 - 6000 = 489.60$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $489.60$ টাকা-এর সঙ্গে হুবহু মিলেছে; $6489.60 - 6000 = 489.60$।",
    ))

    # 6.1 Q19 (Must-Do Board Classic: quarterly 6250 @ 10% for 9 months)
    items.append(make_q(
        qid="ch06-ex6_1-q19",
        number="19",
        category="Word Problem",
        en_q=r"Calculate the compound interest on ₹6,250 for $9$ months at $10\%$ compound interest per annum when interest is payable every $3$ months (quarterly).",
        bn_q=r"$3$ মাস অন্তর দেয় বার্ষিক $10\%$ চক্রবৃদ্ধি হার সুদে $6250$ টাকার $9$ মাসের চক্রবৃদ্ধি সুদ হিসাব করে লিখি।",
        en_given=r"Principal $P = \text{Rs. } 6,250$, annual rate $R = 10\%$, time $t = 9\text{ months} = \frac{3}{4}\text{ year}$, compounding interval $= 3\text{ months}$ ($4$ periods/year).",
        bn_given=r"আসল $P = 6250$ টাকা, বার্ষিক সুদের হার $R = 10\%$, সময় $t = 9$ মাস $= \frac{3}{4}$ বছর, সুদের পর্ব $3$ মাস অন্তর (বছরে $4$টি পর্ব)।",
        en_formula=r"$A = P\left(1 + \frac{R/4}{100}\right)^{4t},\quad CI = A - P$",
        bn_formula=r"ত্রৈমাসিক সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{R/4}{100}\right)^{4t}$, চক্রবৃদ্ধি সুদ $CI = A - P$",
        en_steps=[
            r"Because interest is payable every $3$ months (quarterly), there are $\frac{12}{3} = 4$ compounding intervals per year.",
            r"Number of quarterly intervals in $9$ months: $n = \frac{9}{3} = 3$ (equivalently $4 \times \frac{3}{4} = 3$).",
            r"Quarterly rate $r = \frac{10\%}{4} = \frac{5}{2}\%$, so $\frac{r}{100} = \frac{10}{400} = \frac{1}{40}$.",
            r"Compute the compound amount: $$A = 6250\left(1 + \frac{1}{40}\right)^3 = 6250\left(\frac{41}{40}\right)^3 = 6250 \times \frac{68921}{64000}$$",
            r"Divide numerator and denominator by $250$: $$A = \frac{25 \times 68921}{256} = \frac{1723025}{256} = 6730.5664\ldots \approx 6730.57$$",
            r"Therefore, Compound Interest $CI = 6730.57 - 6250 = 480.57$ (approx.).",
        ],
        bn_steps=[
            r"যেহেতু সুদ $3$ মাস অন্তর দেয় (ত্রৈমাসিক পর্ব), তাই বছরে মোট পর্বসংখ্যা $= \frac{12}{3} = 4$।",
            r"$9$ মাসে মোট ত্রৈমাসিক পর্বসংখ্যা $n = \frac{9}{3} = 3$ (অর্থাৎ $4 \times \frac{3}{4} = 3$)।",
            r"প্রতি $3$ মাসের সুদের হার $r = \frac{10\%}{4} = \frac{5}{2}\%$, অর্থাৎ $\frac{r}{100} = \frac{10}{400} = \frac{1}{40}$।",
            r"সমূল চক্রবৃদ্ধি নির্ণয় করি: $$A = 6250\left(1 + \frac{1}{40}\right)^3 = 6250\left(\frac{41}{40}\right)^3 = 6250 \times \frac{68921}{64000}$$",
            r"লব ও হরকে $250$ দিয়ে ভাগ করে পাই: $$A = \frac{25 \times 68921}{256} = \frac{1723025}{256} = 6730.5664\ldots \approx 6730.57$$ অর্থাৎ সমূল চক্রবৃদ্ধি প্রায় $6730.57$ টাকা।",
            r"অতএব, $9$ মাসের নির্ণেয় চক্রবৃদ্ধি সুদ: $$CI = A - P = 6730.57 - 6250 = 480.57$$ অর্থাৎ চক্রবৃদ্ধি সুদ প্রায় $480.57$ টাকা।",
        ],
        en_ans=r"The compound interest for $9$ months (compounded quarterly) is **₹480.57** (approx.).",
        bn_ans=r"$3$ মাস অন্তর দেয় হলে $9$ মাসের নির্ণেয় চক্রবৃদ্ধি সুদ **$480.57$ টাকা (প্রায়)**।",
        py_check=r"CI = Fraction(6250) * Fraction(41, 40)**3 - 6250; assert CI == Fraction(123025, 256) and round(float(CI), 2) == 480.57",
        score=88,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2019", "2022"],
        en_cons=r"Must-Do quarterly compounding benchmark — the ONLY 3-month-interval problem in Chapter 6! Convert $9$ months into $3$ quarters and carefully evaluate $41^3 = 68921$.",
        bn_cons=r"অধ্যায় ৬-এর একমাত্র ত্রৈমাসিক ($3$ মাস অন্তর) পর্বের অবশ্যপাঠ্য প্রশ্ন! $9$ মাসকে $3$টি পর্বে রূপান্তর এবং $41^3 = 68921$ নির্ভুলভাবে গণনা করতে হবে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 480.57 টাকা (প্রায়); exact rational $CI = 123025/256 \approx 480.5664$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $480.57$ টাকা (প্রায়)-এর সঙ্গে হুবহু মিলেছে; নিখুঁত মান $\frac{123025}{256} \approx 480.57$।",
    ))

    # 6.1 Q20
    items.append(make_q(
        qid="ch06-ex6_1-q20",
        number="20",
        category="Standard",
        en_q=r"If the compound amount of ₹60,000 in $2$ years is ₹69,984, calculate the annual rate of interest.",
        bn_q=r"যদি $60000$ টাকার $2$ বছরে সমূল চক্রবৃদ্ধি $69984$ টাকা হয়, তবে বার্ষিক সুদের হার হিসাব করে লিখি।",
        en_given=r"Principal $P = \text{Rs. } 60,000$, Compound Amount $A = \text{Rs. } 69,984$, time $n = 2\text{ years}$.",
        bn_given=r"আসল $P = 60000$ টাকা, সমূল চক্রবৃদ্ধি $A = 69984$ টাকা, সময় $n = 2$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the required annual rate of compound interest be $r\%$.",
            r"Substitute $P = 60000$, $A = 69984$, and $n = 2$ into $A = P\left(1 + \frac{r}{100}\right)^n$: $$60000\left(1 + \frac{r}{100}\right)^2 = 69984$$",
            r"Divide both sides by $60000$ and reduce to lowest terms (dividing numerator and denominator by $96$): $$\left(1 + \frac{r}{100}\right)^2 = \frac{69984}{60000} = \frac{729}{625}$$",
            r"Recognize perfect squares ($729 = 27^2$ and $625 = 25^2$): $$\left(1 + \frac{r}{100}\right)^2 = \left(\frac{27}{25}\right)^2$$",
            r"Since $1 + \frac{r}{100} > 0$, taking the positive square root on both sides: $$1 + \frac{r}{100} = \frac{27}{25} \implies \frac{r}{100} = \frac{27}{25} - 1 = \frac{2}{25} \implies r = \frac{2 \times 100}{25} = 8$$",
        ],
        bn_steps=[
            r"ধরি, নির্ণেয় বার্ষিক চক্রবৃদ্ধি সুদের হার $= r\%$।",
            r"সমূল চক্রবৃদ্ধির সূত্র $A = P\left(1 + \frac{r}{100}\right)^n$-এ প্রদত্ত মান বসিয়ে পাই: $$60000\left(1 + \frac{r}{100}\right)^2 = 69984$$",
            r"উভয় পক্ষকে $60000$ দিয়ে ভাগ করে এবং লব ও হরকে $96$ দিয়ে ভাগ করে লঘিষ্ঠ করি: $$\left(1 + \frac{r}{100}\right)^2 = \frac{69984}{60000} = \frac{729}{625}$$",
            r"পূর্ণবর্গ আকারে প্রকাশ করি ($729 = 27^2$ এবং $625 = 25^2$): $$\left(1 + \frac{r}{100}\right)^2 = \left(\frac{27}{25}\right)^2$$",
            r"যেহেতু $1 + \frac{r}{100} > 0$, তাই ধনাত্মক বর্গমূল নিয়ে পাই: $$1 + \frac{r}{100} = \frac{27}{25} \implies \frac{r}{100} = \frac{27}{25} - 1 = \frac{2}{25} \implies r = \frac{2 \times 100}{25} = 8$$ অর্থাৎ বার্ষিক সুদের হার $= 8\%$।",
        ],
        en_ans=r"The annual rate of compound interest is **$8\%$**.",
        bn_ans=r"নির্ণেয় বার্ষিক সুদের হার **$8\%$**।",
        py_check=r"assert Fraction(69984, 60000) == Fraction(729, 625) == Fraction(27, 25)**2 and 60000 * Fraction(108, 100)**2 == 69984",
        score=82,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2017", "2022"],
        en_cons=r"High-priority rate-finding ($r$) Q5 staple! Always reduce $\frac{A}{P}$ step-by-step (by $6$, then by $16$) to expose the clean square $\frac{729}{625} = \left(\frac{27}{25}\right)^2$.",
        bn_cons=r"সুদের হার ($r$) নির্ণয়ের অতি গুরুত্বপূর্ণ প্রশ্ন! $\frac{69984}{60000}$-কে ধাপে ধাপে লঘিষ্ঠ করলেই (প্রথমে $6$, পরে $16$ দিয়ে ভাগ) সহজেই $\frac{729}{625} = \left(\frac{27}{25}\right)^2$ পাওয়া যায়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 8%; verified $60000 \times (1.08)^2 = 69984$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $8\%$-এর সঙ্গে হুবহু মিলেছে; $60000 \times (1.08)^2 = 69984$।",
    ))

    # 6.1 Q21
    items.append(make_q(
        qid="ch06-ex6_1-q21",
        number="21",
        category="Standard",
        en_q=r"Find in how many years ₹40,000 will amount to ₹46,656 at $8\%$ compound interest per annum.",
        bn_q=r"বার্ষিক $8\%$ চক্রবৃদ্ধি হার সুদে কত বছরে $40000$ টাকার সমূল চক্রবৃদ্ধি $46656$ টাকা হবে, তা নির্ণয় করি।",
        en_given=r"Principal $P = \text{Rs. } 40,000$, Compound Amount $A = \text{Rs. } 46,656$, annual rate $r = 8\%$.",
        bn_given=r"আসল $P = 40000$ টাকা, সমূল চক্রবৃদ্ধি $A = 46656$ টাকা, বার্ষিক চক্রবৃদ্ধি সুদের হার $r = 8\%$।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the required time be $n$ years.",
            r"Substitute $P = 40000$, $A = 46656$, and $r = 8$ into the compound amount formula: $$40000\left(1 + \frac{8}{100}\right)^n = 46656 \implies 40000\left(\frac{27}{25}\right)^n = 46656$$",
            r"Isolate the exponential term and reduce by dividing numerator and denominator by $64$: $$\left(\frac{27}{25}\right)^n = \frac{46656}{40000} = \frac{729}{625}$$",
            r"Express $\frac{729}{625}$ as a power of $\frac{27}{25}$: $$\left(\frac{27}{25}\right)^n = \left(\frac{27}{25}\right)^2$$",
            r"Equating exponents on identical positive bases gives $n = 2$.",
        ],
        bn_steps=[
            r"ধরি, নির্ণেয় সময় $= n$ বছর।",
            r"সমূল চক্রবৃদ্ধির সূত্রে প্রদত্ত মান বসিয়ে পাই: $$40000\left(1 + \frac{8}{100}\right)^n = 46656 \implies 40000\left(\frac{27}{25}\right)^n = 46656$$",
            r"সূচকীয় পদটি আলাদা করে লব ও হরকে $64$ দিয়ে ভাগ করে লঘিষ্ঠ করি: $$\left(\frac{27}{25}\right)^n = \frac{46656}{40000} = \frac{729}{625}$$",
            r"$\frac{729}{625}$-কে $\frac{27}{25}$-এর ঘাত আকারে লিখি: $$\left(\frac{27}{25}\right)^n = \left(\frac{27}{25}\right)^2$$",
            r"উভয় পক্ষের সমান নিধানের সূচক তুলনা করে পাই $n = 2$।",
        ],
        en_ans=r"₹40,000 will amount to ₹46,656 in **$2$ years**.",
        bn_ans=r"$40000$ টাকার সমূল চক্রবৃদ্ধি **$2$ বছরে** $46656$ টাকা হবে।",
        py_check=r"assert Fraction(46656, 40000) == Fraction(729, 625) == Fraction(27, 25)**2",
        score=80,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2018"],
        en_cons=r"Classic time-finding ($n$) question matching the base $\frac{27}{25}$; reducing $\frac{46656}{40000}$ by $64$ immediately reveals $\left(\frac{27}{25}\right)^2$.",
        bn_cons=r"সময় ($n$) নির্ণয়ের আদর্শ প্রশ্ন; $\frac{46656}{40000}$-কে $64$ দিয়ে ভাগ করলেই $\left(\frac{27}{25}\right)^2$ স্পষ্ট হয়ে ওঠে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 2 বছর; exact check $40000 \times (27/25)^2 = 46656$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $2$ বছর-এর সঙ্গে হুবহু মিলেছে; $40000 \times (27/25)^2 = 46656$।",
    ))

    # 6.1 Q22
    items.append(make_q(
        qid="ch06-ex6_1-q22",
        number="22",
        category="Standard",
        en_q=r"Calculate at what annual percentage rate of compound interest ₹10,000 will amount to ₹12,100 in $2$ years.",
        bn_q=r"শতকরা বার্ষিক কত চক্রবৃদ্ধি হার সুদে $10000$ টাকার $2$ বছরের সমূল চক্রবৃদ্ধি $12100$ টাকা হবে, তা হিসাব করে লিখি।",
        en_given=r"Principal $P = \text{Rs. } 10,000$, Compound Amount $A = \text{Rs. } 12,100$, time $n = 2\text{ years}$.",
        bn_given=r"আসল $P = 10000$ টাকা, সমূল চক্রবৃদ্ধি $A = 12100$ টাকা, সময় $n = 2$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the required annual rate of compound interest be $r\%$.",
            r"Substitute $P = 10000$, $A = 12100$, and $n = 2$: $$10000\left(1 + \frac{r}{100}\right)^2 = 12100$$",
            r"Divide both sides by $10000$: $$\left(1 + \frac{r}{100}\right)^2 = \frac{12100}{10000} = \frac{121}{100} = \left(\frac{11}{10}\right)^2$$",
            r"Taking the positive square root on both sides: $$1 + \frac{r}{100} = \frac{11}{10} \implies \frac{r}{100} = \frac{11}{10} - 1 = \frac{1}{10} \implies r = 10$$",
        ],
        bn_steps=[
            r"ধরি, বার্ষিক চক্রবৃদ্ধি সুদের হার $= r\%$।",
            r"সমূল চক্রবৃদ্ধির সূত্রে প্রদত্ত মান বসিয়ে পাই: $$10000\left(1 + \frac{r}{100}\right)^2 = 12100$$",
            r"উভয় পক্ষকে $10000$ দিয়ে ভাগ করে পাই: $$\left(1 + \frac{r}{100}\right)^2 = \frac{12100}{10000} = \frac{121}{100} = \left(\frac{11}{10}\right)^2$$",
            r"উভয় পক্ষের ধনাত্মক বর্গমূল নিয়ে পাই: $$1 + \frac{r}{100} = \frac{11}{10} \implies \frac{r}{100} = \frac{11}{10} - 1 = \frac{1}{10} \implies r = 10$$ অর্থাৎ বার্ষিক চক্রবৃদ্ধি সুদের হার $= 10\%$।",
        ],
        en_ans=r"The required annual rate of compound interest is **$10\%$**.",
        bn_ans=r"নির্ণেয় বার্ষিক চক্রবৃদ্ধি সুদের হার **$10\%$**।",
        py_check=r"assert Fraction(12100, 10000) == Fraction(11, 10)**2 and 10000 * Fraction(110, 100)**2 == 12100",
        score=72,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2019"],
        en_cons=r"Clean rate-finding exercise using $11^2 = 121$; frequently adapted into a 2-mark VSA or 1-mark MCQ (compare Ex 6.2 Q16(A)(v)).",
        bn_cons=r"$11^2 = 121$ ব্যবহার করে সুদের হার নির্ণয়ের সহজ ও গুরুত্বপূর্ণ প্রশ্ন; এটি ২ নম্বরের সংক্ষিপ্ত প্রশ্ন বা ১ নম্বরের MCQ (কষে দেখি ৬.২ প্রশ্ন 16(A)(v)) রূপেও আসে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 10%; exact check $10000 \times (1.1)^2 = 12100$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $10\%$-এর সঙ্গে হুবহু মিলেছে; $10000 \times (1.1)^2 = 12100$।",
    ))

    # 6.1 Q23
    items.append(make_q(
        qid="ch06-ex6_1-q23",
        number="23",
        category="Standard",
        en_q=r"Find in how many years ₹50,000 will amount to ₹60,500 at $10\%$ compound interest per annum.",
        bn_q=r"বার্ষিক $10\%$ চক্রবৃদ্ধি হার সুদে কত বছরে $50000$ টাকার সমূল চক্রবৃদ্ধি $60500$ টাকা হবে, তা নির্ণয় করি।",
        en_given=r"Principal $P = \text{Rs. } 50,000$, Compound Amount $A = \text{Rs. } 60,500$, annual rate $r = 10\%$.",
        bn_given=r"আসল $P = 50000$ টাকা, সমূল চক্রবৃদ্ধি $A = 60500$ টাকা, বার্ষিক চক্রবৃদ্ধি সুদের হার $r = 10\%$।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the required time be $n$ years.",
            r"Substitute $P = 50000$, $A = 60500$, and $r = 10$: $$50000\left(1 + \frac{10}{100}\right)^n = 60500 \implies 50000\left(\frac{11}{10}\right)^n = 60500$$",
            r"Divide both sides by $50000$ and simplify (dividing by $500$): $$\left(\frac{11}{10}\right)^n = \frac{60500}{50000} = \frac{121}{100} = \left(\frac{11}{10}\right)^2$$",
            r"Comparing exponents on equal positive bases, we get $n = 2$.",
        ],
        bn_steps=[
            r"ধরি, নির্ণেয় সময় $= n$ বছর।",
            r"সমূল চক্রবৃদ্ধির সূত্রে প্রদত্ত মান বসিয়ে পাই: $$50000\left(1 + \frac{10}{100}\right)^n = 60500 \implies 50000\left(\frac{11}{10}\right)^n = 60500$$",
            r"উভয় পক্ষকে $50000$ দিয়ে ভাগ করে লঘিষ্ঠ করি: $$\left(\frac{11}{10}\right)^n = \frac{60500}{50000} = \frac{121}{100} = \left(\frac{11}{10}\right)^2$$",
            r"উভয় পক্ষের সমান নিধানের সূচক তুলনা করে পাই $n = 2$।",
        ],
        en_ans=r"₹50,000 will amount to ₹60,500 in **$2$ years**.",
        bn_ans=r"$50000$ টাকার সমূল চক্রবৃদ্ধি **$2$ বছরে** $60500$ টাকা হবে।",
        py_check=r"assert Fraction(60500, 50000) == Fraction(121, 100) == Fraction(11, 10)**2",
        score=70,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=[],
        en_cons=r"Clean exponent-matching problem with base $\frac{11}{10}$; frequently appears as a 2-mark VSA question as well.",
        bn_cons=r"$\frac{11}{10}$ নিধানের সূচক মেলানোর পরিচ্ছন্ন অঙ্ক; মাধ্যমিকের ২ নম্বরের সংক্ষিপ্ত প্রশ্নের জন্যও গুরুত্বপূর্ণ।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 2 বছর; exact check $50000 \times (11/10)^2 = 60500$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $2$ বছর-এর সঙ্গে হুবহু মিলেছে; $50000 \times (11/10)^2 = 60500$।",
    ))

    # 6.1 Q24
    items.append(make_q(
        qid="ch06-ex6_1-q24",
        number="24",
        category="Standard",
        en_q=r"Calculate in how many years ₹3,00,000 will amount to ₹3,99,300 at $10\%$ compound interest per annum.",
        bn_q=r"বার্ষিক $10\%$ চক্রবৃদ্ধি হার সুদে কত বছরে $300000$ টাকার সমূল চক্রবৃদ্ধি $399300$ টাকা হবে, তা হিসাব করে লিখি।",
        en_given=r"Principal $P = \text{Rs. } 3,00,000$, Compound Amount $A = \text{Rs. } 3,99,300$, annual rate $r = 10\%$.",
        bn_given=r"আসল $P = 300000$ টাকা, সমূল চক্রবৃদ্ধি $A = 399300$ টাকা, বার্ষিক চক্রবৃদ্ধি সুদের হার $r = 10\%$।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the required time be $n$ years.",
            r"Substitute $P = 300000$, $A = 399300$, and $r = 10$ into $A = P\left(1 + \frac{r}{100}\right)^n$: $$300000\left(1 + \frac{10}{100}\right)^n = 399300 \implies 300000\left(\frac{11}{10}\right)^n = 399300$$",
            r"Divide both sides by $300000$ and simplify (dividing numerator and denominator by $300$): $$\left(\frac{11}{10}\right)^n = \frac{399300}{300000} = \frac{1331}{1000}$$",
            r"Recognize $1331 = 11^3$ and $1000 = 10^3$: $$\left(\frac{11}{10}\right)^n = \left(\frac{11}{10}\right)^3$$",
            r"Equating exponents gives $n = 3$.",
        ],
        bn_steps=[
            r"ধরি, নির্ণেয় সময় $= n$ বছর।",
            r"সমূল চক্রবৃদ্ধির সূত্রে প্রদত্ত মান বসিয়ে পাই: $$300000\left(1 + \frac{10}{100}\right)^n = 399300 \implies 300000\left(\frac{11}{10}\right)^n = 399300$$",
            r"উভয় পক্ষকে $300000$ দিয়ে ভাগ করে এবং লব ও হরকে $300$ দিয়ে ভাগ করে লঘিষ্ঠ করি: $$\left(\frac{11}{10}\right)^n = \frac{399300}{300000} = \frac{1331}{1000}$$",
            r"$1331 = 11^3$ এবং $1000 = 10^3$ বসিয়ে পাই: $$\left(\frac{11}{10}\right)^n = \left(\frac{11}{10}\right)^3$$",
            r"সমান নিধানের সূচক তুলনা করে পাই $n = 3$।",
        ],
        en_ans=r"₹3,00,000 will amount to ₹3,99,300 in **$3$ years**.",
        bn_ans=r"$300000$ টাকার সমূল চক্রবৃদ্ধি **$3$ বছরে** $399300$ টাকা হবে।",
        py_check=r"assert Fraction(399300, 300000) == Fraction(1331, 1000) == Fraction(11, 10)**3",
        score=85,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2017", "2020", "2023"],
        en_cons=r"High-priority Madhyamik PYQ favorite! Dividing $\frac{399300}{300000}$ by $300$ immediately yields the iconic cube $\frac{1331}{1000} = \left(\frac{11}{10}\right)^3$.",
        bn_cons=r"মাধ্যমিকের বহুবার আসা প্রশ্ন! $\frac{399300}{300000}$-কে $300$ দিয়ে ভাগ করলেই পরিচিত ঘনফল $\frac{1331}{1000} = \left(\frac{11}{10}\right)^3$ বের হয়ে আসে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 3 বছর; exact check $300000 \times (11/10)^3 = 399300$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $3$ বছর-এর সঙ্গে হুবহু মিলেছে; $300000 \times (11/10)^3 = 399300$।",
    ))

    # 6.1 Q25 (Must-Do Board Classic: half-yearly 1600 @ 10% for 1 1/2 yrs, with chart)
    items.append(make_q(
        qid="ch06-ex6_1-q25",
        number="25",
        category="Word Problem",
        en_q=r"If the compounding interval is $6$ months (half-yearly), find the compound interest and compound amount of ₹1,600 for $1\frac{1}{2}$ years at $10\%$ compound interest per annum.",
        bn_q=r"সুদের পর্ব $6$ মাস হলে বার্ষিক $10\%$ চক্রবৃদ্ধি হার সুদে $1600$ টাকার $1\frac{1}{2}$ বছরের চক্রবৃদ্ধি সুদ ও সুদ-আসল নির্ণয় করি।",
        en_given=r"Principal $P = \text{Rs. } 1,600$, annual rate $R = 10\%$, time $t = 1\frac{1}{2} = \frac{3}{2}\text{ years}$, compounding interval $= 6\text{ months}$ ($2$ intervals/year).",
        bn_given=r"আসল $P = 1600$ টাকা, বার্ষিক সুদের হার $R = 10\%$, সময় $t = 1\frac{1}{2} = \frac{3}{2}$ বছর, সুদের পর্ব $6$ মাস (বছরে $2$টি পর্ব)।",
        en_formula=r"$A = P\left(1 + \frac{R/2}{100}\right)^{2t},\quad CI = A - P$",
        bn_formula=r"ষাণ্মাসিক সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{R/2}{100}\right)^{2t}$, চক্রবৃদ্ধি সুদ $CI = A - P$",
        en_steps=[
            r"Since the compounding interval is $6$ months, there are $\frac{12}{6} = 2$ intervals per year.",
            r"Rate per $6$-month interval: $r = \frac{10\%}{2} = 5\%$; total number of intervals in $1\frac{1}{2}$ years: $n = 2 \times \frac{3}{2} = 3$.",
            r"Compute the compound amount (principal + interest): $$A = 1600\left(1 + \frac{5}{100}\right)^3 = 1600\left(\frac{21}{20}\right)^3 = 1600 \times \frac{9261}{8000}$$",
            r"Cancel $1600$ with $8000$ ($8000 \div 1600 = 5$): $$A = \frac{9261}{5} = 1852.20$$",
            r"Subtract the principal to find the compound interest: $$CI = A - P = 1852.20 - 1600 = 252.20$$",
        ],
        bn_steps=[
            r"যেহেতু সুদের পর্ব $6$ মাস, তাই বছরে পর্বসংখ্যা $= \frac{12}{6} = 2$।",
            r"প্রতি $6$ মাসের সুদের হার $r = \frac{10\%}{2} = 5\%$ এবং $1\frac{1}{2} = \frac{3}{2}$ বছরে মোট পর্বসংখ্যা $n = 2 \times \frac{3}{2} = 3$।",
            r"সমূল চক্রবৃদ্ধি (সুদ-আসল) নির্ণয় করি: $$A = 1600\left(1 + \frac{5}{100}\right)^3 = 1600\left(\frac{21}{20}\right)^3 = 1600 \times \frac{9261}{8000}$$",
            r"$1600$ দিয়ে $8000$-কে ভাগ করে ($8000 \div 1600 = 5$) পাই: $$A = \frac{9261}{5} = 1852.20$$ অর্থাৎ সুদ-আসল $= 1852.20$ টাকা।",
            r"অতএব, নির্ণেয় চক্রবৃদ্ধি সুদ: $$CI = A - P = 1852.20 - 1600 = 252.20$$ অর্থাৎ চক্রবৃদ্ধি সুদ $= 252.20$ টাকা।",
        ],
        en_ans=r"The compound interest is **₹252.20** and the compound amount is **₹1,852.20**.",
        bn_ans=r"নির্ণেয় চক্রবৃদ্ধি সুদ **$252.20$ টাকা** এবং সুদ-আসল **$1852.20$ টাকা**।",
        diagram={
            "type": "chart",
            "title": "Half-Yearly Compounding Over 1.5 Years (₹1,600 @ 5% / 6m)",
            "caption": r"Across $3$ half-yearly intervals at $5\%$ each: ₹1,600 $\to$ ₹1,680 $\to$ ₹1,764 $\to$ ₹1,852.20 ($CI = \text{Rs. } 252.20$).",
            "variant": "interest-growth",
            "series": [
                {"label": "Start", "value": 1600, "sublabel": "₹1,600"},
                {"label": "6 Months", "value": 1680, "sublabel": "₹1,680"},
                {"label": "12 Months", "value": 1764, "sublabel": "₹1,764"},
                {"label": "18 Months", "value": 1852.20, "sublabel": "₹1,852.20"},
            ],
            "meta": {"interval": "6 months"},
        },
        bn_diag_title="ষাণ্মাসিক পর্বে দেড় বছরের বৃদ্ধি (১৬০০ টাকা, প্রতি ৬ মাসে ৫%)",
        bn_diag_caption=r"প্রতি $6$ মাসে $5\%$ হারে $3$টি পর্বে বৃদ্ধি: $1600 \to 1680 \to 1764 \to 1852.20$ টাকা (চক্রবৃদ্ধি সুদ $= 252.20$ টাকা)।",
        py_check=r"A = Fraction(1600) * Fraction(21, 20)**3; assert A == Fraction(9261, 5) and isclose(float(A), 1852.20) and isclose(float(A - 1600), 252.20)",
        score=93,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2018", "2021", "2024"],
        en_cons=r"Must-Do capstone of Kose Dekhi 6.1! Combines fractional time ($1\frac{1}{2}$ years) with half-yearly compounding cleanly into $n = 3$ exact intervals, AND asks for BOTH $CI$ and $A$.",
        bn_cons=r"কষে দেখি ৬.১-এর সমাপনী অবশ্যপাঠ্য প্রশ্ন! ভগ্নাংশ সময় ($1\frac{1}{2}$ বছর) ও ষাণ্মাসিক পর্ব মিলে নিখুঁত $3$টি পর্ব হয়; মনে করে চক্রবৃদ্ধি সুদ ও সুদ-আসল উভয়ই আলাদা করে লিখতে হবে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 252.20 টাকা, 1852.20 টাকা; exact check $A = 9261/5 = 1852.20, CI = 252.20$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $252.20$ টাকা, $1852.20$ টাকা-এর সঙ্গে হুবহু মিলেছে।",
    ))

    return items


def build_ex6_2() -> list[tuple[dict, dict]]:
    items: list[tuple[dict, dict]] = []

    # 6.2 Q1
    items.append(make_q(
        qid="ch06-ex6_2-q1",
        number="1",
        category="Word Problem",
        en_q=r"The present population of Pahalanpur village is $10,000$. If the annual rate of increase of population in that village is $3\%$, calculate what the population of the village will be after $2$ years.",
        bn_q=r"পহলমপুর গ্রামের বর্তমান লোকসংখ্যা $10000$; ওই গ্রামে প্রতি বছর জনসংখ্যা বৃদ্ধির হার $3\%$ হলে, $2$ বছর পরে ওই গ্রামের জনসংখ্যা কত হবে, তা হিসাব করে লিখি।",
        en_given=r"Present population $P = 10,000$, annual growth rate $r = 3\%$, time $n = 2\text{ years}$.",
        bn_given=r"বর্তমান লোকসংখ্যা $P = 10000$, প্রতি বছর জনসংখ্যা বৃদ্ধির হার $r = 3\%$, সময় $n = 2$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার বৃদ্ধির সূত্র $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Apply the uniform rate of increase formula: $$A = P\left(1 + \frac{r}{100}\right)^n$$",
            r"Substitute $P = 10000$, $r = 3$, and $n = 2$: $$A = 10000\left(1 + \frac{3}{100}\right)^2 = 10000 \times \frac{103}{100} \times \frac{103}{100}$$",
            r"Cancel $10000$ cleanly: $$A = 103 \times 103 = 10609$$",
        ],
        bn_steps=[
            r"$2$ বছর পরের জনসংখ্যা নির্ণয়ে সমহার বৃদ্ধির সূত্র প্রয়োগ করি: $$A = P\left(1 + \frac{r}{100}\right)^n$$",
            r"সূত্রে $P = 10000$, $r = 3$ এবং $n = 2$ বসিয়ে পাই: $$A = 10000\left(1 + \frac{3}{100}\right)^2 = 10000 \times \frac{103}{100} \times \frac{103}{100}$$",
            r"লব ও হরের $10000$ কেটে দিয়ে পাই: $$A = 103 \times 103 = 10609$$",
        ],
        en_ans=r"The population of Pahalanpur village after $2$ years will be **$10,609$**.",
        bn_ans=r"$2$ বছর পরে পহলমপুর গ্রামের জনসংখ্যা হবে **$10609$ জন**।",
        py_check=r"assert 10000 * Fraction(103, 100)**2 == 10609",
        score=55,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=[],
        en_cons=r"Opening drill of Kose Dekhi 6.2 introducing uniform population growth; avoid the naive simple-growth mistake ($10000 + 600 = 10600$).",
        bn_cons=r"কষে দেখি ৬.২-এর সমহার জনসংখ্যা বৃদ্ধির প্রথম অনুশীলনী; সরল হারে ($10000 + 600 = 10600$) না করে সমহার সূত্রে ($10609$) গণনা করতে হবে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 10609; exact integer $103^2 = 10609$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $10609$-এর সঙ্গে হুবহু মিলেছে; $103^2 = 10609$।",
    ))

    # 6.2 Q2
    items.append(make_q(
        qid="ch06-ex6_2-q2",
        number="2",
        category="Word Problem",
        en_q=r"The annual rate of population increase of a state is $2\%$. If the present population is $8,00,00,000$ ($8$ crore), find what the population of that state will be after $3$ years.",
        bn_q=r"কোনো একটি রাজ্যের প্রতি বছর জনসংখ্যা বৃদ্ধির হার $2\%$; বর্তমান জনসংখ্যা $80000000$ হলে, $3$ বছর পরে ওই রাজ্যের জনসংখ্যা কত হবে, তা নির্ণয় করি।",
        en_given=r"Present population $P = 80,000,000$, annual growth rate $r = 2\%$, time $n = 3\text{ years}$.",
        bn_given=r"বর্তমান জনসংখ্যা $P = 80000000$, বার্ষিক জনসংখ্যা বৃদ্ধির হার $r = 2\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার বৃদ্ধির সূত্র $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Apply the uniform rate of increase formula for $3$ years: $$A = 80000000\left(1 + \frac{2}{100}\right)^3 = 80000000\left(\frac{51}{50}\right)^3$$",
            r"Compute $51^2 = 2601$, $51^3 = 132651$, and $50^3 = 125000$: $$A = 80000000 \times \frac{132651}{125000}$$",
            r"Cancel zeros and divide $80000$ by $125$ ($80000 \div 125 = 640$): $$A = 640 \times 132651 = 84896640$$",
        ],
        bn_steps=[
            r"$3$ বছর পরের জনসংখ্যা নির্ণয়ে সমহার বৃদ্ধির সূত্র প্রয়োগ করি: $$A = 80000000\left(1 + \frac{2}{100}\right)^3 = 80000000\left(\frac{51}{50}\right)^3$$",
            r"$51^2 = 2601$, $51^3 = 132651$ এবং $50^3 = 125000$ বসিয়ে পাই: $$A = 80000000 \times \frac{132651}{125000}$$",
            r"শূন্যগুলি কেটে এবং $80000$-কে $125$ দিয়ে ভাগ করে ($80000 \div 125 = 640$) পাই: $$A = 640 \times 132651 = 84896640$$",
        ],
        en_ans=r"The population of the state after $3$ years will be **$8,48,96,640$** ($84896640$).",
        bn_ans=r"$3$ বছর পরে ওই রাজ্যের জনসংখ্যা হবে **$84896640$ জন**।",
        py_check=r"assert 80000000 * Fraction(51, 50)**3 == 84896640",
        score=58,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=[],
        en_cons=r"Tests large-number multiplication discipline; keeping $\frac{102}{100}$ as $\frac{51}{50}$ or multiplying $80 \times 102^3$ cleanly avoids losing a trailing zero.",
        bn_cons=r"বড়ো সংখ্যার নির্ভুল গুণ অনুশীলনের অঙ্ক; শূন্যের সংখ্যা সতর্কতার সঙ্গে মিলিয়ে $640 \times 132651 = 84896640$ নির্ণয় করতে হবে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 84896640; exact integer $80000000 \times (51/50)^3 = 84896640$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $84896640$-এর সঙ্গে হুবহু মিলেছে।",
    ))

    # 6.2 Q3 (with chart diagram)
    items.append(make_q(
        qid="ch06-ex6_2-q3",
        number="3",
        category="Word Problem",
        en_q=r"The value of a machine in a neighbourhood lathe workshop depreciates by $10\%$ every year. If the present value of the machine is ₹1,00,000, calculate its value after $3$ years.",
        bn_q=r"পাড়ার একটি লেদ কারখানার একটি মেশিনের মূল্য প্রতি বছর $10\%$ হ্রাস প্রাপ্ত হয়। মেশিনটির বর্তমান মূল্য $100000$ টাকা হলে, $3$ বছর পরে ওই মেশিনটির মূল্য কত হবে, তা হিসাব করে লিখি।",
        en_given=r"Present value $P = \text{Rs. } 1,00,000$, annual depreciation rate $r = 10\%$, time $n = 3\text{ years}$.",
        bn_given=r"মেশিনটির বর্তমান মূল্য $P = 100000$ টাকা, বার্ষিক হ্রাসের হার $r = 10\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 - \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার হ্রাসের সূত্র $A = P\left(1 - \frac{r}{100}\right)^n$",
        en_steps=[
            r"Since the machine's value decreases uniformly every year, apply the uniform decrease formula: $$A = P\left(1 - \frac{r}{100}\right)^n$$",
            r"Substitute $P = 100000$, $r = 10$, and $n = 3$: $$A = 100000\left(1 - \frac{10}{100}\right)^3 = 100000\left(\frac{9}{10}\right)^3$$",
            r"Evaluate: $$A = 100000 \times \frac{729}{1000} = 100 \times 729 = 72900$$",
        ],
        bn_steps=[
            r"যেহেতু মেশিনটির মূল্য প্রতি বছর সমহারে হ্রাস পায়, তাই সমহার হ্রাসের সূত্র প্রয়োগ করি: $$A = P\left(1 - \frac{r}{100}\right)^n$$",
            r"সূত্রে $P = 100000$, $r = 10$ এবং $n = 3$ বসিয়ে পাই: $$A = 100000\left(1 - \frac{10}{100}\right)^3 = 100000\left(\frac{9}{10}\right)^3$$",
            r"সরল করে পাই: $$A = 100000 \times \frac{729}{1000} = 100 \times 729 = 72900$$ অর্থাৎ $3$ বছর পরের মূল্য $= 72900$ টাকা।",
        ],
        en_ans=r"The value of the machine after $3$ years will be **₹72,900**.",
        bn_ans=r"$3$ বছর পরে ওই মেশিনটির মূল্য হবে **$72900$ টাকা**।",
        diagram={
            "type": "chart",
            "title": "Uniform Machine Depreciation @ 10% p.a. (₹1,00,000 → ₹72,900)",
            "caption": r"Each year the machine loses $10\%$ of its remaining value: ₹1,00,000 $\to$ ₹90,000 $\to$ ₹81,000 $\to$ ₹72,900.",
            "variant": "interest-growth",
            "series": [
                {"label": "Present", "value": 100000, "sublabel": "₹1,00,000"},
                {"label": "Year 1", "value": 90000, "sublabel": "₹90,000"},
                {"label": "Year 2", "value": 81000, "sublabel": "₹81,000"},
                {"label": "Year 3", "value": 72900, "sublabel": "₹72,900"},
            ],
            "meta": {"rate": "-10%/yr"},
        },
        bn_diag_title="বার্ষিক ১০% সমহারে মেশিনের মূল্য হ্রাস (১,০০,০০০ টাকা → ৭২,৯০০ টাকা)",
        bn_diag_caption=r"প্রতি বছর অবশিষ্ট মূল্যের $10\%$ হারে মূল্য কমে (এককালীন $10,000$ টাকা নয়): $1,00,000 \to 90,000 \to 81,000 \to 72,900$ টাকা।",
        py_check=r"assert 100000 * Fraction(9, 10)**3 == 72900",
        score=77,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2018", "2022"],
        en_cons=r"Classic uniform depreciation problem; always use the minus sign $\left(1 - \frac{r}{100}\right)^n$ and never deduct a flat $30\%$.",
        bn_cons=r"সমহার অবচয়ের আদর্শ প্রশ্ন; হ্রাসের ক্ষেত্রে অবশ্যই $\left(1 - \frac{r}{100}\right)^n$ ব্যবহার করবে এবং কখনোই সরাসরি $30\%$ বাদ দেবে না।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 72900 টাকা; exact check $100000 \times (9/10)^3 = 72900$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $72900$ টাকা-এর সঙ্গে হুবহু মিলেছে; $100000 \times (9/10)^3 = 72900$।",
    ))

    # 6.2 Q4
    items.append(make_q(
        qid="ch06-ex6_2-q4",
        number="4",
        category="Word Problem",
        en_q=r"Under the Sarva Shiksha Abhiyan, arrangements have been made to re-admit school dropouts. The rate of admission of such students has increased by $5\%$ every year compared to the previous year. If $3,528$ such students were newly admitted in a district in the current year, calculate how many such students were admitted $2$ years ago.",
        bn_q=r"সর্বশিক্ষা অভিযানের ফলে বিদ্যালয় ছেড়ে চলে যাওয়া শিক্ষার্থীদের পুনরায় বিদ্যালয়ে ভর্তির ব্যবস্থা করা হয়েছে। এরূপ শিক্ষার্থীদের ভর্তির হার প্রতি বছর তার পূর্ববর্তী বছর অপেক্ষা $5\%$ বৃদ্ধি পেয়েছে। কোনো এক জেলায় বর্তমান বছরে যদি $3528$ জন এরূপ শিক্ষার্থী নতুন করে ভর্তি হয়ে থাকে, তবে $2$ বছর পূর্বে এরূপ কত জন শিক্ষার্থী ভর্তি হয়েছিল, তা হিসাব করে লিখি।",
        en_given=r"Current year admissions $A = 3,528$, annual increase rate $r = 5\%$, time $n = 2\text{ years}$.",
        bn_given=r"বর্তমান বছরে ভর্তি হওয়া শিক্ষার্থী $A = 3528$ জন, বার্ষিক বৃদ্ধির হার $r = 5\%$, সময় $n = 2$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার বৃদ্ধির সূত্র $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the number of such students admitted $2$ years ago be $P$.",
            r"Since admissions increased at $5\%$ per year for $2$ years to reach $3,528$: $$P\left(1 + \frac{5}{100}\right)^2 = 3528 \implies P\left(\frac{21}{20}\right)^2 = 3528$$",
            r"Expand $\left(\frac{21}{20}\right)^2 = \frac{441}{400}$ and solve for $P$: $$P \times \frac{441}{400} = 3528 \implies P = \frac{3528 \times 400}{441}$$",
            r"Divide $3528$ by $441$ (since $441 \times 8 = 3528$): $$P = 8 \times 400 = 3200$$",
        ],
        bn_steps=[
            r"ধরি, $2$ বছর পূর্বে এরূপ শিক্ষার্থী ভর্তি হয়েছিল $P$ জন।",
            r"প্রতি বছর $5\%$ হারে বৃদ্ধি পেয়ে $2$ বছর পরে বর্তমান বছরে $3528$ জন হওয়ায়: $$P\left(1 + \frac{5}{100}\right)^2 = 3528 \implies P\left(\frac{21}{20}\right)^2 = 3528$$",
            r"$\left(\frac{21}{20}\right)^2 = \frac{441}{400}$ বসিয়ে $P$ নির্ণয় করি: $$P \times \frac{441}{400} = 3528 \implies P = \frac{3528 \times 400}{441}$$",
            r"যেহেতু $441 \times 8 = 3528$, তাই ভাগ করে পাই: $$P = 8 \times 400 = 3200$$ অর্থাৎ $2$ বছর পূর্বে $3200$ জন শিক্ষার্থী ভর্তি হয়েছিল।",
        ],
        en_ans=r"**$3,200$ students** were admitted $2$ years ago.",
        bn_ans=r"$2$ বছর পূর্বে **$3200$ জন** শিক্ষার্থী ভর্তি হয়েছিল।",
        py_check=r"P = Fraction(3528) / Fraction(21, 20)**2; assert P == 3200",
        score=82,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2019", "2023"],
        en_cons=r"High-priority backward-looking growth question (finding quantity '$2$ years ago'); never multiply $3528$ by $(1 - 0.05)^2$ — divide by $(1 + 0.05)^2$!",
        bn_cons=r"'$2$ বছর পূর্বে' কত ছিল তা নির্ণয়ের অতি গুরুত্বপূর্ণ প্রশ্ন; কখনোই $3528$-কে $(1 - 0.05)^2$ দিয়ে গুণ করবে না — বরং $(1 + 0.05)^2$ দিয়ে ভাগ করতে হবে!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 3200 জন; check $3200 \times (21/20)^2 = 3528$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $3200$ জন-এর সঙ্গে হুবহু মিলেছে; $3200 \times \frac{441}{400} = 3528$।",
    ))

    # 6.2 Q5 (Must-Do Board Classic: Purulia road accidents reverse 10% decrease)
    items.append(make_q(
        qid="ch06-ex6_2-q5",
        number="5",
        category="Word Problem",
        en_q=r"Through a road safety awareness campaign in Purulia district, road accidents have decreased by $10\%$ every year compared to the previous year. If $8,748$ road accidents occurred in the district in the current year, find the number of road accidents $3$ years ago.",
        bn_q=r"পুরুলিয়া জেলায় পথ নিরাপত্তা সংক্রান্ত প্রচার অভিযানের মাধ্যমে পথ দুর্ঘটনা প্রতি বছর তার পূর্ব বছরের তুলনায় $10\%$ হ্রাস পেয়েছে। বর্তমান বছরে এই জেলায় $8748$ টি পথ দুর্ঘটনা ঘটে থাকলে, $3$ বছর আগে পথ দুর্ঘটনার সংখ্যা কত ছিল, তা নির্ণয় করি।",
        en_given=r"Current year accidents $A = 8,748$, annual rate of decrease $r = 10\%$, time $n = 3\text{ years}$.",
        bn_given=r"বর্তমান বছরে পথ দুর্ঘটনার সংখ্যা $A = 8748$, বার্ষিক হ্রাসের হার $r = 10\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 - \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার হ্রাসের সূত্র $A = P\left(1 - \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the number of road accidents $3$ years ago be $P$.",
            r"Since accidents decreased uniformly by $10\%$ every year for $3$ years to become $8,748$: $$P\left(1 - \frac{10}{100}\right)^3 = 8748 \implies P\left(\frac{9}{10}\right)^3 = 8748$$",
            r"Substitute $9^3 = 729$ and $10^3 = 1000$: $$P \times \frac{729}{1000} = 8748 \implies P = \frac{8748 \times 1000}{729}$$",
            r"Divide $8748$ by $729$ (since $729 \times 12 = 8748$): $$P = 12 \times 1000 = 12000$$",
        ],
        bn_steps=[
            r"ধরি, $3$ বছর আগে পথ দুর্ঘটনার সংখ্যা ছিল $P$।",
            r"প্রতি বছর $10\%$ হারে হ্রাস পেয়ে $3$ বছর পর বর্তমান বছরে $8748$ টি হওয়ায়: $$P\left(1 - \frac{10}{100}\right)^3 = 8748 \implies P\left(\frac{9}{10}\right)^3 = 8748$$",
            r"$9^3 = 729$ এবং $10^3 = 1000$ বসিয়ে পাই: $$P \times \frac{729}{1000} = 8748 \implies P = \frac{8748 \times 1000}{729}$$",
            r"যেহেতু $729 \times 12 = 8748$, তাই ভাগ করে পাই: $$P = 12 \times 1000 = 12000$$ অর্থাৎ $3$ বছর আগে পথ দুর্ঘটনার সংখ্যা ছিল $12000$।",
        ],
        en_ans=r"The number of road accidents $3$ years ago was **$12,000$**.",
        bn_ans=r"$3$ বছর আগে পথ দুর্ঘটনার সংখ্যা ছিল **$12000$**।",
        py_check=r"P = Fraction(8748) / Fraction(9, 10)**3; assert P == 12000",
        score=89,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2017", "2020", "2023"],
        en_cons=r"Must-Do Board Classic! Real-world West Bengal (Purulia) reverse-decrease problem frequently set in Madhyamik Q5; remember $8748 \div 729 = 12$ cleanly.",
        bn_cons=r"মাধ্যমিক প্রশ্ন ৫-এর অত্যন্ত জনপ্রিয় অবশ্যপাঠ্য অঙ্ক (পুরুলিয়া জেলার পথ নিরাপত্তা অভিযান)! $8748$-কে $9^3 = 729$ দিয়ে ভাগ করলে নিখুঁতভাবে $12$ পাওয়া যায়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 12000; exact check $12000 \times (9/10)^3 = 8748$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $12000$-এর সঙ্গে হুবহু মিলেছে; $12000 \times \frac{729}{1000} = 8748$।",
    ))

    # 6.2 Q6
    items.append(make_q(
        qid="ch06-ex6_2-q6",
        number="6",
        category="Word Problem",
        en_q=r"A fishermen's co-operative society adopted a plan for improved pisciculture such that fish production in any year increases by $10\%$ compared to the previous year. If the co-operative society produces $400$ quintals of fish in the current year, calculate its fish production after $3$ years.",
        bn_q=r"একটি মৎস্যজীবী সমবায় সমিতি উন্নত প্রথায় মাছ চাষ করার জন্য এরূপ একটি পরিকল্পনা গ্রহণ করেছে যে কোনো বছরের মাছের উৎপাদন পূর্ববর্তী বছরের তুলনায় $10\%$ বৃদ্ধি করবে। বর্তমান বছরে যদি ওই সমবায় সমিতি $400$ কুইন্টাল মাছ উৎপাদন করে, তবে $3$ বছর পরে সমবায় সমিতির মাছের উৎপাদন কত হবে, তা হিসাব করে লিখি।",
        en_given=r"Current production $P = 400\text{ quintals}$, annual rate of increase $r = 10\%$, time $n = 3\text{ years}$.",
        bn_given=r"বর্তমান বছরের মাছের উৎপাদন $P = 400$ কুইন্টাল, বার্ষিক বৃদ্ধির হার $r = 10\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার বৃদ্ধির সূত্র $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Apply the uniform rate of increase formula: $$A = 400\left(1 + \frac{10}{100}\right)^3 = 400\left(\frac{11}{10}\right)^3$$",
            r"Substitute $11^3 = 1331$ and $10^3 = 1000$: $$A = 400 \times \frac{1331}{1000} = \frac{4 \times 1331}{10} = \frac{5324}{10} = 532.4$$",
        ],
        bn_steps=[
            r"$3$ বছর পরের মাছের উৎপাদন নির্ণয়ে সমহার বৃদ্ধির সূত্র প্রয়োগ করি: $$A = 400\left(1 + \frac{10}{100}\right)^3 = 400\left(\frac{11}{10}\right)^3$$",
            r"$11^3 = 1331$ এবং $10^3 = 1000$ বসিয়ে সরল করি: $$A = 400 \times \frac{1331}{1000} = \frac{4 \times 1331}{10} = \frac{5324}{10} = 532.4$$ অর্থাৎ $3$ বছর পরের উৎপাদন $= 532.4$ কুইন্টাল।",
        ],
        en_ans=r"The fish production of the co-operative society after $3$ years will be **$532.4$ quintals**.",
        bn_ans=r"$3$ বছর পরে সমবায় সমিতির মাছের উৎপাদন হবে **$532.4$ কুইন্টাল**।",
        py_check=r"A = Fraction(400) * Fraction(11, 10)**3; assert A == Fraction(2662, 5) and isclose(float(A), 532.4)",
        score=66,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=[],
        en_cons=r"Straightforward 3-year uniform growth calculation using $11^3 = 1331$; don't forget to write the unit 'quintals' in the final answer.",
        bn_cons=r"$11^3 = 1331$ ব্যবহার করে $3$ বছরের সমহার বৃদ্ধির পরিচ্ছন্ন অঙ্ক; চূড়ান্ত উত্তরে 'কুইন্টাল' এককটি অবশ্যই লিখতে হবে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 532.4 কুই.; exact check $400 \times 1331 / 1000 = 532.4$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $532.4$ কুই.-এর সঙ্গে হুবহু মিলেছে।",
    ))

    # 6.2 Q7
    items.append(make_q(
        qid="ch06-ex6_2-q7",
        number="7",
        category="Word Problem",
        en_q=r"The height of a tree increases at the rate of $20\%$ every year. If the present height of the tree is $28.8\text{ m}$, find what the height of the tree was $2$ years ago.",
        bn_q=r"একটি গাছের উচ্চতা প্রতি বছর $20\%$ হারে বৃদ্ধি পায়। গাছটির বর্তমান উচ্চতা $28.8$ মিটার হলে, $2$ বছর আগে গাছটির উচ্চতা কত ছিল, তা নির্ণয় করি।",
        en_given=r"Present height $A = 28.8\text{ m}$, annual growth rate $r = 20\%$, time $n = 2\text{ years}$.",
        bn_given=r"গাছটির বর্তমান উচ্চতা $A = 28.8$ মিটার, বার্ষিক বৃদ্ধির হার $r = 20\%$, সময় $n = 2$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার বৃদ্ধির সূত্র $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the height of the tree $2$ years ago be $P$ metres.",
            r"Since the height increased by $20\%$ annually for $2$ years to reach $28.8\text{ m}$: $$P\left(1 + \frac{20}{100}\right)^2 = 28.8 \implies P\left(\frac{6}{5}\right)^2 = \frac{288}{10}$$",
            r"Substitute $\left(\frac{6}{5}\right)^2 = \frac{36}{25}$ and solve for $P$: $$P \times \frac{36}{25} = \frac{288}{10} \implies P = \frac{288 \times 25}{10 \times 36}$$",
            r"Since $288 \div 36 = 8$: $$P = \frac{8 \times 25}{10} = \frac{200}{10} = 20$$",
        ],
        bn_steps=[
            r"ধরি, $2$ বছর আগে গাছটির উচ্চতা ছিল $P$ মিটার।",
            r"প্রতি বছর $20\%$ হারে বৃদ্ধি পেয়ে $2$ বছর পর বর্তমান উচ্চতা $28.8$ মিটার হওয়ায়: $$P\left(1 + \frac{20}{100}\right)^2 = 28.8 \implies P\left(\frac{6}{5}\right)^2 = \frac{288}{10}$$",
            r"$\left(\frac{6}{5}\right)^2 = \frac{36}{25}$ বসিয়ে $P$ নির্ণয় করি: $$P \times \frac{36}{25} = \frac{288}{10} \implies P = \frac{288 \times 25}{10 \times 36}$$",
            r"যেহেতু $288 \div 36 = 8$, তাই সরল করে পাই: $$P = \frac{8 \times 25}{10} = \frac{200}{10} = 20$$ অর্থাৎ $2$ বছর আগে গাছটির উচ্চতা ছিল $20$ মিটার।",
        ],
        en_ans=r"The height of the tree $2$ years ago was **$20\text{ m}$**.",
        bn_ans=r"$2$ বছর আগে গাছটির উচ্চতা ছিল **$20$ মিটার**।",
        py_check=r"P = Fraction(288, 10) / Fraction(6, 5)**2; assert P == 20",
        score=76,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2018"],
        en_cons=r"Concise reverse-growth problem popular as both a 2-mark VSA and a 5-mark warm-up; writing $28.8 = \frac{288}{10}$ makes cancellation with $36$ immediate.",
        bn_cons=r"সংক্ষিপ্ত অথচ গুরুত্বপূর্ণ বিপরীত সমহার বৃদ্ধির অঙ্ক (২ নম্বরের প্রশ্নেও আসে); $28.8 = \frac{288}{10}$ লিখলে $36$ দিয়ে সহজেই কাটাকুটি হয়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 20 মিটার; exact check $20 \times (6/5)^2 = 28.8$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $20$ মিটার-এর সঙ্গে হুবহু মিলেছে; $20 \times \frac{36}{25} = 28.8$।",
    ))

    # 6.2 Q8
    items.append(make_q(
        qid="ch06-ex6_2-q8",
        number="8",
        category="Word Problem",
        en_q=r"Three years ago, a family adopted a plan to stop wastage of electricity by reducing their annual electricity bill by $5\%$ compared to the previous year. If the family had to pay an annual electricity bill of ₹4,000 three years ago, calculate their electricity bill in the current year.",
        bn_q=r"কোনো একটি পরিবার আজ থেকে $3$ বছর পূর্বে বিদ্যুৎ অপচয় বন্ধ করতে ইলেকট্রিক বিলের খরচ পূর্ববর্তী বছরের তুলনায় $5\%$ হ্রাস করার পরিকল্পনা গ্রহণ করে। $3$ বছর পূর্বে ওই পরিবারকে বছরে $4000$ টাকার ইলেকট্রিক বিল দিতে হয়েছিল। বর্তমান বছরে ইলেকট্রিক বিলে বিদ্যুৎ খরচ কত হবে, তা হিসাব করে লিখি।",
        en_given=r"Bill $3$ years ago $P = \text{Rs. } 4,000$, annual rate of decrease $r = 5\%$, time $n = 3\text{ years}$.",
        bn_given=r"$3$ বছর পূর্বের ইলেকট্রিক বিল $P = 4000$ টাকা, বার্ষিক হ্রাসের হার $r = 5\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 - \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার হ্রাসের সূত্র $A = P\left(1 - \frac{r}{100}\right)^n$",
        en_steps=[
            r"Since the initial value ($3$ years ago) is given and the bill decreases by $5\%$ per year, apply the forward uniform decrease formula: $$A = 4000\left(1 - \frac{5}{100}\right)^3 = 4000\left(\frac{19}{20}\right)^3$$",
            r"Compute $19^2 = 361$, $19^3 = 6859$, and $20^3 = 8000$: $$A = 4000 \times \frac{6859}{8000}$$",
            r"Cancel $4000$ with $8000$: $$A = \frac{6859}{2} = 3429.50$$",
        ],
        bn_steps=[
            r"$3$ বছর পূর্বের বিল $4000$ টাকা থেকে প্রতি বছর $5\%$ হারে হ্রাস পাওয়ায় বর্তমান বছরের বিদ্যুৎ খরচ নির্ণয়ে সমহার হ্রাসের সূত্র প্রয়োগ করি: $$A = 4000\left(1 - \frac{5}{100}\right)^3 = 4000\left(\frac{19}{20}\right)^3$$",
            r"$19^2 = 361$, $19^3 = 6859$ এবং $20^3 = 8000$ বসিয়ে পাই: $$A = 4000 \times \frac{6859}{8000}$$",
            r"$4000$ দিয়ে $8000$-কে ভাগ করে পাই: $$A = \frac{6859}{2} = 3429.50$$ অর্থাৎ বর্তমান বছরে বিদ্যুৎ খরচ $= 3429.50$ টাকা।",
        ],
        en_ans=r"The family's electricity bill in the current year will be **₹3,429.50**.",
        bn_ans=r"বর্তমান বছরে ইলেকট্রিক বিলে বিদ্যুৎ খরচ হবে **$3429.50$ টাকা**।",
        py_check=r"A = Fraction(4000) * Fraction(19, 20)**3; assert A == Fraction(6859, 2) and isclose(float(A), 3429.50)",
        score=71,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=[],
        en_cons=r"Watch the timeline carefully: the question mentions '$3$ years ago', which is the STARTING value $P = \text{Rs. } 4,000$, so we move FORWARD $3$ years to the present ($19^3 = 6859$).",
        bn_cons=r"সময়রেখাটি ভালোভাবে লক্ষ করো: এখানে '$3$ বছর পূর্বে'-এর মান ($4000$ টাকা) দেওয়া আছে এবং বর্তমান মান চাওয়া হয়েছে, তাই এটি সম্মুখ সমহার হ্রাস ($19^3 = 6859$)।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 3429.50 টাকা; exact check $4000 \times (19/20)^3 = 6859/2 = 3429.50$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $3429.50$ টাকা-এর সঙ্গে হুবহু মিলেছে; $\frac{6859}{2} = 3429.50$।",
    ))

    # 6.2 Q9
    items.append(make_q(
        qid="ch06-ex6_2-q9",
        number="9",
        category="Word Problem",
        en_q=r"Shovonbabu weighs $80\text{ kg}$. To reduce his weight, he started walking regularly and decided to reduce his weight every year by $10\%$ of what it is at the beginning of that year. Calculate Shovonbabu's weight after $3$ years.",
        bn_q=r"শোভনবাবুর ওজন $80$ কিগ্রা.। ওজন কমানোর জন্য তিনি নিয়মিত হাঁটা শুরু করলেন। তিনি ঠিক করলেন যে প্রতি বছরের প্রারম্ভে যা ওজন থাকবে তার $10\%$ হ্রাস করবেন। $3$ বছর পরে শোভনবাবুর ওজন কত হবে, তা হিসাব করে লিখি।",
        en_given=r"Initial weight $P = 80\text{ kg}$, annual rate of decrease $r = 10\%$, time $n = 3\text{ years}$.",
        bn_given=r"প্রাথমিক ওজন $P = 80$ কিগ্রা., প্রতি বছর ওজন হ্রাসের হার $r = 10\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 - \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার হ্রাসের সূত্র $A = P\left(1 - \frac{r}{100}\right)^n$",
        en_steps=[
            r"Since each year's weight drops by $10\%$ of its value at the start of that year, apply the uniform decrease formula: $$A = 80\left(1 - \frac{10}{100}\right)^3 = 80\left(\frac{9}{10}\right)^3$$",
            r"Substitute $9^3 = 729$ and $10^3 = 1000$: $$A = 80 \times \frac{729}{1000} = \frac{8 \times 729}{100} = \frac{5832}{100} = 58.32$$",
        ],
        bn_steps=[
            r"প্রতি বছরের প্রারম্ভের ওজনের $10\%$ হারে কমতে থাকায় $3$ বছর পরের ওজন নির্ণয়ে সমহার হ্রাসের সূত্র প্রয়োগ করি: $$A = 80\left(1 - \frac{10}{100}\right)^3 = 80\left(\frac{9}{10}\right)^3$$",
            r"$9^3 = 729$ এবং $10^3 = 1000$ বসিয়ে পাই: $$A = 80 \times \frac{729}{1000} = \frac{8 \times 729}{100} = \frac{5832}{100} = 58.32$$ অর্থাৎ $3$ বছর পরের ওজন $= 58.32$ কিগ্রা.।",
        ],
        en_ans=r"Shovonbabu's weight after $3$ years will be **$58.32\text{ kg}$**.",
        bn_ans=r"$3$ বছর পরে শোভনবাবুর ওজন হবে **$58.32$ কিগ্রা.**।",
        py_check=r"A = Fraction(80) * Fraction(9, 10)**3; assert A == Fraction(1458, 25) and isclose(float(A), 58.32)",
        score=64,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=[],
        en_cons=r"Relatable everyday application of uniform decrease; explicitly illustrates why '$10\%$ of the weight at the start of each year' yields compounding decay rather than a flat $30\%$ drop ($56\text{ kg}$).",
        bn_cons=r"দৈনন্দিন জীবনের সহজ উদাহরণে সমহার হ্রাস; 'প্রতি বছরের প্রারম্ভের ওজনের $10\%$' কথাটি কেন সরাসরি $30\%$ বিয়োগ না করে চক্রবৃদ্ধি হ্রাস বোঝায় তা স্পষ্ট করে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 58.32 কিগ্রা.; exact check $80 \times 729 / 1000 = 58.32$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $58.32$ কিগ্রা.-এর সঙ্গে হুবহু মিলেছে।",
    ))

    # 6.2 Q10
    items.append(make_q(
        qid="ch06-ex6_2-q10",
        number="10",
        category="Word Problem",
        en_q=r"The present total number of students across all Madhyamik Shiksha Kendras (M.S.K.) in a district is $3,993$. If the number of students increased by $10\%$ every year compared to the previous year, find the number of students across all M.S.K.s in that district $3$ years ago.",
        bn_q=r"কোনো এক জেলার সমস্ত মাধ্যমিক শিক্ষাকেন্দ্রের (M.S.K) বর্তমান শিক্ষার্থীর সংখ্যা $3993$ জন। প্রতি বছর বিগত বছরের তুলনায় যদি $10\%$ শিক্ষার্থী বৃদ্ধি পেয়ে থাকে, তবে $3$ বছর পূর্বে ওই জেলার সকল মাধ্যমিক শিক্ষাকেন্দ্রের শিক্ষার্থীর সংখ্যা কত ছিল, তা নির্ণয় করি।",
        en_given=r"Present students $A = 3,993$, annual rate of increase $r = 10\%$, time $n = 3\text{ years}$.",
        bn_given=r"বর্তমান শিক্ষার্থীর সংখ্যা $A = 3993$ জন, বার্ষিক বৃদ্ধির হার $r = 10\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার বৃদ্ধির সূত্র $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the number of students $3$ years ago be $P$.",
            r"Because the count grew at $10\%$ per year for $3$ years to reach $3,993$: $$P\left(1 + \frac{10}{100}\right)^3 = 3993 \implies P\left(\frac{11}{10}\right)^3 = 3993$$",
            r"Substitute $11^3 = 1331$ and $10^3 = 1000$: $$P \times \frac{1331}{1000} = 3993 \implies P = \frac{3993 \times 1000}{1331}$$",
            r"Since $3993 \div 1331 = 3$: $$P = 3 \times 1000 = 3000$$",
        ],
        bn_steps=[
            r"ধরি, $3$ বছর পূর্বে ওই জেলার সকল মাধ্যমিক শিক্ষাকেন্দ্রের শিক্ষার্থীর সংখ্যা ছিল $P$ জন।",
            r"প্রতি বছর $10\%$ হারে বৃদ্ধি পেয়ে $3$ বছর পর বর্তমান সংখ্যা $3993$ জন হওয়ায়: $$P\left(1 + \frac{10}{100}\right)^3 = 3993 \implies P\left(\frac{11}{10}\right)^3 = 3993$$",
            r"$11^3 = 1331$ এবং $10^3 = 1000$ বসিয়ে পাই: $$P \times \frac{1331}{1000} = 3993 \implies P = \frac{3993 \times 1000}{1331}$$",
            r"যেহেতু $3993 \div 1331 = 3$, তাই ভাগ করে পাই: $$P = 3 \times 1000 = 3000$$ অর্থাৎ $3$ বছর পূর্বে শিক্ষার্থীর সংখ্যা ছিল $3000$ জন।",
        ],
        en_ans=r"There were **$3,000$ students** across all M.S.K.s in the district $3$ years ago.",
        bn_ans=r"$3$ বছর পূর্বে ওই জেলার সকল মাধ্যমিক শিক্ষাকেন্দ্রের শিক্ষার্থীর সংখ্যা ছিল **$3000$ জন**।",
        py_check=r"P = Fraction(3993) / Fraction(11, 10)**3; assert P == 3000",
        score=79,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2018", "2022"],
        en_cons=r"High-priority 3-year reverse-growth staple leveraging $3993 = 3 \times 1331 = 3 \times 11^3$.",
        bn_cons=r"$3993 = 3 \times 1331 = 3 \times 11^3$ কাজে লাগিয়ে $3$ বছর পূর্বের মান নির্ণয়ের অতি গুরুত্বপূর্ণ প্রশ্ন।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 3000; exact check $3000 \times (11/10)^3 = 3993$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $3000$-এর সঙ্গে হুবহু মিলেছে; $3000 \times \frac{1331}{1000} = 3993$।",
    ))

    # 6.2 Q11
    items.append(make_q(
        qid="ch06-ex6_2-q11",
        number="11",
        category="Word Problem",
        en_q=r"Due to growing awareness about the ill effects of using only chemical fertilizers and pesticides on farmland, the number of farmers in Rasulpur village using exclusively chemical fertilizers and pesticides decreases by $20\%$ every year compared to the previous year. If there were $3,000$ such farmers in Rasulpur village $3$ years ago, find the present number of such farmers in that village.",
        bn_q=r"কৃষিজমিতে কেবলমাত্র রাসায়নিক সার ও কীটনাশক ব্যবহারের কুফল সম্পর্কে সচেতনতা বৃদ্ধির ফলে রসুলপুর গ্রামে কেবলমাত্র রাসায়নিক সার ও কীটনাশক ব্যবহারকারী কৃষকের সংখ্যা পূর্ববর্তী বছরের তুলনায় $20\%$ হ্রাস পায়। $3$ বছর পূর্বে রসুলপুর গ্রামের ওরকম কৃষকের সংখ্যা $3000$ জন হলে, বর্তমানে ওই গ্রামে ওরকম কৃষকের সংখ্যা কত হবে, তা নির্ণয় করি।",
        en_given=r"Farmers $3$ years ago $P = 3,000$, annual rate of decrease $r = 20\%$, time $n = 3\text{ years}$.",
        bn_given=r"$3$ বছর পূর্বে কৃষকের সংখ্যা $P = 3000$ জন, বার্ষিক হ্রাসের হার $r = 20\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 - \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার হ্রাসের সূত্র $A = P\left(1 - \frac{r}{100}\right)^n$",
        en_steps=[
            r"Moving forward $3$ years from the initial count $P = 3,000$ with $20\%$ annual decrease: $$A = 3000\left(1 - \frac{20}{100}\right)^3 = 3000\left(\frac{4}{5}\right)^3$$",
            r"Substitute $4^3 = 64$ and $5^3 = 125$: $$A = 3000 \times \frac{64}{125}$$",
            r"Divide $3000$ by $125$ ($3000 \div 125 = 24$): $$A = 24 \times 64 = 1536$$",
        ],
        bn_steps=[
            r"$3$ বছর পূর্বের সংখ্যা $P = 3000$ থেকে প্রতি বছর $20\%$ হারে হ্রাস পাওয়ায় বর্তমান সংখ্যা নির্ণয়ে সমহার হ্রাসের সূত্র প্রয়োগ করি: $$A = 3000\left(1 - \frac{20}{100}\right)^3 = 3000\left(\frac{4}{5}\right)^3$$",
            r"$4^3 = 64$ এবং $5^3 = 125$ বসিয়ে পাই: $$A = 3000 \times \frac{64}{125}$$",
            r"$3000$-কে $125$ দিয়ে ভাগ করে ($3000 \div 125 = 24$) পাই: $$A = 24 \times 64 = 1536$$ অর্থাৎ বর্তমানে ওই গ্রামে ওরকম কৃষকের সংখ্যা $= 1536$ জন।",
        ],
        en_ans=r"The present number of such farmers in Rasulpur village is **$1,536$**.",
        bn_ans=r"বর্তমানে রসুলপুর গ্রামে ওরকম কৃষকের সংখ্যা **$1536$ জন**।",
        py_check=r"assert 3000 * Fraction(4, 5)**3 == 1536",
        score=70,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=[],
        en_cons=r"Clean forward-decay word problem; check whether the given number is from '$3$ years ago' (start $P$) before deciding to multiply vs divide.",
        bn_cons=r"পরিবেশ সচেতনতা ভিত্তিক সম্মুখ সমহার হ্রাসের অঙ্ক; $3$ বছর পূর্বের সংখ্যা দেওয়া থাকায় বর্তমান সংখ্যা বের করতে সরাসরি $\left(\frac{4}{5}\right)^3$ দিয়ে গুণ করতে হবে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 1536; exact integer $3000 \times 64 / 125 = 1536$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $1536$-এর সঙ্গে হুবহু মিলেছে; $24 \times 64 = 1536$।",
    ))

    # 6.2 Q12
    items.append(make_q(
        qid="ch06-ex6_2-q12",
        number="12",
        category="Word Problem",
        en_q=r"The value of a machine in a factory is ₹1,80,000. The value of the machine depreciates by $10\%$ every year. Calculate the value of the machine after $3$ years.",
        bn_q=r"একটি কারখানার একটি মেশিনের মূল্য $180000$ টাকা। মেশিনটির মূল্য প্রতি বছর $10\%$ হ্রাস প্রাপ্ত হয়। $3$ বছর পরে ওই মেশিনটির মূল্য কত হবে, তা হিসাব করে লিখি।",
        en_given=r"Present value $P = \text{Rs. } 1,80,000$, annual depreciation rate $r = 10\%$, time $n = 3\text{ years}$.",
        bn_given=r"মেশিনটির বর্তমান মূল্য $P = 180000$ টাকা, বার্ষিক হ্রাসের হার $r = 10\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 - \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার হ্রাসের সূত্র $A = P\left(1 - \frac{r}{100}\right)^n$",
        en_steps=[
            r"Apply the uniform depreciation formula: $$A = P\left(1 - \frac{r}{100}\right)^n$$",
            r"Substitute $P = 180000$, $r = 10$, and $n = 3$: $$A = 180000\left(1 - \frac{10}{100}\right)^3 = 180000\left(\frac{9}{10}\right)^3$$",
            r"Evaluate $9^3 = 729$ and $10^3 = 1000$: $$A = 180000 \times \frac{729}{1000} = 180 \times 729 = 131220$$",
        ],
        bn_steps=[
            r"সমহার হ্রাসের সূত্র প্রয়োগ করি: $$A = P\left(1 - \frac{r}{100}\right)^n$$",
            r"সূত্রে $P = 180000$, $r = 10$ এবং $n = 3$ বসিয়ে পাই: $$A = 180000\left(1 - \frac{10}{100}\right)^3 = 180000\left(\frac{9}{10}\right)^3$$",
            r"$9^3 = 729$ এবং $10^3 = 1000$ বসিয়ে সরল করি: $$A = 180000 \times \frac{729}{1000} = 180 \times 729 = 131220$$ অর্থাৎ $3$ বছর পরের মূল্য $= 131220$ টাকা।",
        ],
        en_ans=r"The value of the machine after $3$ years will be **₹1,31,220**.",
        bn_ans=r"$3$ বছর পরে ওই মেশিনটির মূল্য হবে **$131220$ টাকা**।",
        py_check=r"assert 180000 * Fraction(9, 10)**3 == 131220",
        score=78,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2019", "2023"],
        en_cons=r"Classic factory machine depreciation problem (frequently paired in board papers with reverse versions where ₹1,31,220 is given to recover ₹1,80,000).",
        bn_cons=r"কারখানার মেশিনের অবচয়ের জনপ্রিয় প্রশ্ন (অনেক সময় বোর্ড পরীক্ষায় এর বিপরীত রূপও আসে, যেখানে $131220$ টাকা দেওয়া থাকলে মূল দাম $180000$ টাকা বের করতে হয়)।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 131220 টাকা; exact check $180000 \times 729 / 1000 = 131220$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $131220$ টাকা-এর সঙ্গে হুবহু মিলেছে।",
    ))

    # 6.2 Q13
    items.append(make_q(
        qid="ch06-ex6_2-q13",
        number="13",
        category="Word Problem",
        en_q=r"The Panchayat Samiti of Bakultala village adopted a plan to supply electricity to households without power connections. There are $1,200$ families without electricity in this village. If every year $75\%$ of the remaining unconnected families compared to the previous year are provided with electricity, calculate how many families will still remain without electricity in Bakultala village after $2$ years.",
        bn_q=r"বকুলতলা গ্রামের পঞ্চায়েত সমিতি যেসব পরিবারে বিদ্যুৎ সংযোগ নেই তাদের বাড়িতে বিদ্যুৎ পৌঁছানোর পরিকল্পনা গ্রহণ করে। এই গ্রামে $1200$ পরিবারের বিদ্যুৎ সংযোগ নেই। প্রতি বছর যদি পূর্ব বছরের তুলনায় $75\%$ বিদ্যুৎহীন পরিবারে বিদ্যুৎ পৌঁছানোর ব্যবস্থা করা হয়, তবে $2$ বছর পরে বকুলতলা গ্রামে বিদ্যুৎহীন পরিবারের সংখ্যা কত হবে, তা হিসাব করে লিখি।",
        en_given=r"Initial unconnected families $P = 1,200$, annual rate of decrease of unconnected families $r = 75\%$, time $n = 2\text{ years}$.",
        bn_given=r"বর্তমানে বিদ্যুৎহীন পরিবারের সংখ্যা $P = 1200$, বিদ্যুৎহীন পরিবার হ্রাসের বার্ষিক হার $r = 75\%$, সময় $n = 2$ বছর।",
        en_formula=r"$A = P\left(1 - \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার হ্রাসের সূত্র $A = P\left(1 - \frac{r}{100}\right)^n$",
        en_steps=[
            r"Each year, $75\%$ of the remaining unconnected families receive electricity, so the number of families *without* electricity decreases uniformly at $r = 75\%$ per year.",
            r"Apply the uniform decrease formula: $$A = 1200\left(1 - \frac{75}{100}\right)^2 = 1200\left(1 - \frac{3}{4}\right)^2$$",
            r"Evaluate: $$A = 1200 \times \left(\frac{1}{4}\right)^2 = 1200 \times \frac{1}{16} = 75$$",
        ],
        bn_steps=[
            r"প্রতি বছর অবশিষ্ট বিদ্যুৎহীন পরিবারের $75\%$ বিদ্যুৎ সংযোগ পাওয়ায় বিদ্যুৎহীন পরিবারের সংখ্যা প্রতি বছর $r = 75\%$ সমহারে হ্রাস পায়।",
            r"সমহার হ্রাসের সূত্র প্রয়োগ করি: $$A = 1200\left(1 - \frac{75}{100}\right)^2 = 1200\left(1 - \frac{3}{4}\right)^2$$",
            r"সরল করে পাই: $$A = 1200 \times \left(\frac{1}{4}\right)^2 = 1200 \times \frac{1}{16} = 75$$ অর্থাৎ $2$ বছর পরে $75$টি পরিবার বিদ্যুৎহীন থাকবে।",
        ],
        en_ans=r"After $2$ years, **$75$ families** in Bakultala village will remain without electricity.",
        bn_ans=r"$2$ বছর পরে বকুলতলা গ্রামে বিদ্যুৎহীন পরিবারের সংখ্যা হবে **$75$**।",
        py_check=r"assert 1200 * Fraction(1, 4)**2 == 75",
        score=81,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2017", "2021"],
        en_cons=r"Clever conceptual trap in Kose Dekhi 6.2! Because 'providing electricity' sounds like growth, students accidentally use $+75\%$, forgetting that the tracked quantity is *unconnected* families (which decreases by $75\%$).",
        bn_cons=r"কষে দেখি ৬.২-এর বুদ্ধিদীপ্ত অঙ্ক! 'বিদ্যুৎ পৌঁছানো' দেখে অনেকে ভুলবশত $+75\%$ বসিয়ে ফেলে, অথচ এখানে *বিদ্যুৎহীন* পরিবারের সংখ্যা প্রতি বছর $75\%$ হারে হ্রাস পাচ্ছে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 75; step-by-step check: Year 1 $1200 - 900 = 300$, Year 2 $300 - 225 = 75$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $75$-এর সঙ্গে হুবহু মিলেছে; প্রথম বছর শেষে $300$, দ্বিতীয় বছর শেষে $75$।",
    ))

    # 6.2 Q14
    items.append(make_q(
        qid="ch06-ex6_2-q14",
        number="14",
        category="Word Problem",
        en_q=r"Due to a campaign highlighting the adverse health effects of bottled cold drinks, the number of cold-drink consumers decreases by $25\%$ every year compared to the previous year. If the number of cold-drink consumers in a town was $80,000$ three years ago, calculate the number of cold-drink consumers in the current year.",
        bn_q=r"বোতল ভর্তি ঠান্ডা পানীয় ব্যবহারের উপর বিরূপ প্রতিক্রিয়া প্রচারের ফলে প্রতি বছর তার পূর্ববর্তী বছরের তুলনায় ওই ঠান্ডা পানীয় ব্যবহারকারীর সংখ্যা $25\%$ হ্রাস পায়। $3$ বছর পূর্বে কোনো শহরে ঠান্ডা পানীয় ব্যবহারকারীর সংখ্যা $80000$ হলে, বর্তমান বছরে ঠান্ডা পানীয় ব্যবহারকারীর সংখ্যা কত হবে, তা হিসাব করে লিখি।",
        en_given=r"Consumers $3$ years ago $P = 80,000$, annual rate of decrease $r = 25\%$, time $n = 3\text{ years}$.",
        bn_given=r"$3$ বছর পূর্বে ঠান্ডা পানীয় ব্যবহারকারীর সংখ্যা $P = 80000$, বার্ষিক হ্রাসের হার $r = 25\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 - \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার হ্রাসের সূত্র $A = P\left(1 - \frac{r}{100}\right)^n$",
        en_steps=[
            r"Since the count $3$ years ago ($P = 80,000$) decreased uniformly by $25\%$ each year, apply the uniform decrease formula forward for $3$ years: $$A = 80000\left(1 - \frac{25}{100}\right)^3 = 80000\left(\frac{3}{4}\right)^3$$",
            r"Evaluate $3^3 = 27$ and $4^3 = 64$: $$A = 80000 \times \frac{27}{64}$$",
            r"Divide $80000$ by $64$ ($80000 \div 64 = 1250$): $$A = 1250 \times 27 = 33750$$",
        ],
        bn_steps=[
            r"$3$ বছর পূর্বের সংখ্যা $P = 80000$ থেকে প্রতি বছর $25\%$ হারে হ্রাস পাওয়ায় বর্তমান বছরের সংখ্যা নির্ণয়ে সমহার হ্রাসের সূত্র প্রয়োগ করি: $$A = 80000\left(1 - \frac{25}{100}\right)^3 = 80000\left(\frac{3}{4}\right)^3$$",
            r"$3^3 = 27$ এবং $4^3 = 64$ বসিয়ে পাই: $$A = 80000 \times \frac{27}{64}$$",
            r"$80000$-কে $64$ দিয়ে ভাগ করে ($80000 \div 64 = 1250$) পাই: $$A = 1250 \times 27 = 33750$$ অর্থাৎ বর্তমান বছরে ঠান্ডা পানীয় ব্যবহারকারীর সংখ্যা $= 33750$ জন।",
        ],
        en_ans=r"The number of cold-drink consumers in the current year is **$33,750$**.",
        bn_ans=r"বর্তমান বছরে ঠান্ডা পানীয় ব্যবহারকারীর সংখ্যা হবে **$33750$**।",
        py_check=r"assert 80000 * Fraction(3, 4)**3 == 33750",
        score=72,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2019"],
        en_cons=r"Clean 3-year uniform decrease problem using $\frac{3}{4}$ ($64$ divides $80000$ cleanly to give $1250$); note the interesting numerical bridge to Q15 ($33,750$).",
        bn_cons=r"$\frac{3}{4}$ ভগ্নাংশ ব্যবহার করে $3$ বছরের সমহার হ্রাসের পরিচ্ছন্ন অঙ্ক ($80000 \div 64 = 1250$); লক্ষণীয় যে এর উত্তর $33750$ ঠিক পরের প্রশ্ন ১৫-এর প্রদত্ত সংখ্যা।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 33750; exact integer $80000 \times 27 / 64 = 33750$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $33750$-এর সঙ্গে হুবহু মিলেছে; $1250 \times 27 = 33750$।",
    ))

    # 6.2 Q15 (Must-Do Board Classic: Anti-smoking 6 1/4% -> 40960, with chart)
    items.append(make_q(
        qid="ch06-ex6_2-q15",
        number="15",
        category="Word Problem",
        en_q=r"Due to an anti-smoking campaign, the number of smokers decreases at the rate of $6\frac{1}{4}\%$ every year. If there are $33,750$ smokers in a town at present, calculate how many smokers were there in that town $3$ years ago.",
        bn_q=r"ধূমপান বিরোধী প্রচারের ফলে প্রতি বছর ধূমপায়ীর সংখ্যা $6\frac{1}{4}\%$ হারে হ্রাস পায়। বর্তমানে কোনো শহরে $33750$ জন ধূমপায়ী থাকলে, $3$ বছর পূর্বে ওই শহরে কত জন ধূমপায়ী ছিল, তা হিসাব করে লিখি।",
        en_given=r"Present smokers $A = 33,750$, annual rate of decrease $r = 6\frac{1}{4}\% = \frac{25}{4}\%$, time $n = 3\text{ years}$.",
        bn_given=r"বর্তমান ধূমপায়ীর সংখ্যা $A = 33750$ জন, বার্ষিক হ্রাসের হার $r = 6\frac{1}{4}\% = \frac{25}{4}\%$, সময় $n = 3$ বছর।",
        en_formula=r"$A = P\left(1 - \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার হ্রাসের সূত্র $A = P\left(1 - \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the number of smokers in the town $3$ years ago be $P$.",
            r"Convert the mixed-fraction percentage rate to a simple fraction: $$\frac{r}{100} = \frac{25}{4 \times 100} = \frac{1}{16}$$",
            r"Apply the uniform decrease formula from $3$ years ago to the present: $$P\left(1 - \frac{1}{16}\right)^3 = 33750 \implies P\left(\frac{15}{16}\right)^3 = 33750$$",
            r"Substitute $15^3 = 3375$ and $16^3 = 4096$: $$P \times \frac{3375}{4096} = 33750$$",
            r"Solve for $P$: $$P = \frac{33750 \times 4096}{3375} = 10 \times 4096 = 40960$$",
        ],
        bn_steps=[
            r"ধরি, $3$ বছর পূর্বে ওই শহরে ধূমপায়ীর সংখ্যা ছিল $P$ জন।",
            r"মিশ্র ভগ্নাংশের হারকে সরল ভগ্নাংশে পরিণত করি: $$\frac{r}{100} = \frac{25}{4 \times 100} = \frac{1}{16}$$",
            r"$3$ বছর পূর্বের সংখ্যা $P$ থেকে বর্তমান সংখ্যায় পৌঁছানোর সমহার হ্রাসের সূত্র প্রয়োগ করি: $$P\left(1 - \frac{1}{16}\right)^3 = 33750 \implies P\left(\frac{15}{16}\right)^3 = 33750$$",
            r"$15^3 = 3375$ এবং $16^3 = 4096$ বসিয়ে পাই: $$P \times \frac{3375}{4096} = 33750$$",
            r"$P$-এর মান নির্ণয় করি: $$P = \frac{33750 \times 4096}{3375} = 10 \times 4096 = 40960$$ অর্থাৎ $3$ বছর পূর্বে $40960$ জন ধূমপায়ী ছিলেন।",
        ],
        en_ans=r"There were **$40,960$ smokers** in the town $3$ years ago.",
        bn_ans=r"$3$ বছর পূর্বে ওই শহরে **$40960$ জন** ধূমপায়ী ছিল।",
        diagram={
            "type": "chart",
            "title": "3-Year Uniform Decline in Smokers @ 6.25% p.a.",
            "caption": r"Each year the smoker count multiplies by $\frac{15}{16}$: $40,960 \to 38,400 \to 36,000 \to 33,750$.",
            "variant": "interest-growth",
            "series": [
                {"label": "3 Yrs Ago", "value": 40960, "sublabel": "40,960"},
                {"label": "2 Yrs Ago", "value": 38400, "sublabel": "38,400"},
                {"label": "1 Yr Ago", "value": 36000, "sublabel": "36,000"},
                {"label": "Present", "value": 33750, "sublabel": "33,750"},
            ],
            "meta": {"rate": "-6.25%/yr"},
        },
        bn_diag_title="ধূমপায়ীর সংখ্যার ৩ বছরের সমহার হ্রাস (বার্ষিক ৬.২৫% হারে)",
        bn_diag_caption=r"প্রতি বছর ধূমপায়ীর সংখ্যা $\frac{15}{16}$ গুণ হয়: $40960 \to 38400 \to 36000 \to 33750$ জন।",
        py_check=r"r = Fraction(25, 4); assert 40960 * (1 - r/100)**3 == 33750",
        score=95,
        marks=5,
        slot="Q5 (5M Arithmetic)",
        pyq=["2017", "2020", "2024"],
        en_cons=r"Iconic WBBSE Kose Dekhi 6.2 Must-Do Board Classic (anti-smoking campaign)! Converting $6\frac{1}{4}\% = \frac{1}{16}$ immediately gives $15^3 = 3375$, dividing $33,750$ by $10$ to yield $40,960$.",
        bn_cons=r"কষে দেখি ৬.২-এর সর্বাধিক বিখ্যাত ধূমপান বিরোধী প্রচারের অবশ্যপাঠ্য মাধ্যমিক প্রশ্ন! $6\frac{1}{4}\% = \frac{1}{16}$ লিখলেই $15^3 = 3375$ আসে, যা $33750$-কে নিঃশেষে ভাগ করে $40960$ দেয়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 40960; exact check $40960 \times (15/16)^3 = 33750$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর $40960$-এর সঙ্গে হুবহু মিলেছে; $40960 \times \frac{3375}{4096} = 33750$।",
    ))

    # --- Q16(A) MCQs (i)–(v) ---
    items.append(make_q(
        qid="ch06-ex6_2-q16ai",
        number="16(A)(i)",
        category="MCQ",
        en_q=r"In the case of compound interest, the annual rate of compound interest every year is: (a) equal  (b) unequal  (c) either equal or unequal  (d) none of these.",
        bn_q=r"চক্রবৃদ্ধি সুদের ক্ষেত্রে প্রতি বছর বার্ষিক চক্রবৃদ্ধি সুদের হার — (a) সমান  (b) অসমান  (c) সমান অথবা অসমান উভয়ই  (d) কোনোটিই নয়।",
        en_given=r"Concept of annual rate of compound interest across successive years.",
        bn_given=r"পরপর বছরগুলিতে বার্ষিক চক্রবৃদ্ধি সুদের হারের প্রকৃতি।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$ or $A = P\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right)\cdots$",
        bn_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$ অথবা $A = P\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right)\cdots$",
        en_steps=[
            r"In compound interest, the annual rate may stay constant across all years (e.g., $8\%$ every year, giving $A = P\left(1 + \frac{r}{100}\right)^n$).",
            r"However, the annual rate can also differ from year to year (as in Kose Dekhi 6.1 Q14 & Q15: $r_1 = 7\%$ in Year 1 and $r_2 = 8\%$ in Year 2).",
            r"Therefore, the annual rate of compound interest every year can be **either equal or unequal**, matching option **(c)**.",
        ],
        bn_steps=[
            r"চক্রবৃদ্ধি সুদের ক্ষেত্রে প্রতি বছরের সুদের হার একই থাকতে পারে (যেমন প্রতি বছর $r\%$, ফলে $A = P\left(1 + \frac{r}{100}\right)^n$)।",
            r"আবার প্রতি বছরের সুদের হার আলাদাও হতে পারে (যেমন কষে দেখি ৬.১-এর প্রশ্ন ১৪ ও ১৫-তে প্রথম বছর $r_1\%$ ও দ্বিতীয় বছর $r_2\%$)।",
            r"অতএব, চক্রবৃদ্ধি সুদের ক্ষেত্রে প্রতি বছর বার্ষিক চক্রবৃদ্ধি সুদের হার **সমান অথবা অসমান উভয়ই** হতে পারে — অর্থাৎ সঠিক বিকল্প **(c)**।",
        ],
        en_ans=r"Correct option: **(c) either equal or unequal**.",
        bn_ans=r"সঠিক বিকল্প: **(c) সমান অথবা অসমান উভয়ই**।",
        py_check=r"assert 6000 * Fraction(108, 100)**2 == Fraction(69984, 10) and 6000 * Fraction(107, 100) * Fraction(108, 100) == Fraction(69336, 10)",
        score=74,
        marks=1,
        slot="Q1 (1M MCQ)",
        pyq=["2019", "2023"],
        en_cons=r"High-trap conceptual MCQ! Most students impulsively pick (a) 'equal', forgetting that variable-rate compound interest ($r_1, r_2, \ldots$) is explicitly part of the WBBSE syllabus.",
        bn_cons=r"ধারণাগত ফাঁদযুক্ত MCQ! অনেকেই তাড়াহুড়োয় (a) 'সমান' বেছে নেয়, অথচ পাঠ্যবইয়ে ভিন্ন সুদের হার ($r_1, r_2, \ldots$)-এর চক্রবৃদ্ধি সুদ স্পষ্টভাবে আছে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 16.(A)(i) c.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 16.(A)(i) c-এর সঙ্গে হুবহু মিলেছে।",
    ))

    items.append(make_q(
        qid="ch06-ex6_2-q16aii",
        number="16(A)(ii)",
        category="MCQ",
        en_q=r"In the case of compound interest: (a) the principal remains the same every year  (b) the principal changes every year  (c) the principal may remain the same or change every year  (d) none of these.",
        bn_q=r"চক্রবৃদ্ধি সুদের ক্ষেত্রে — (a) প্রতি বছর আসল একই থাকে  (b) প্রতি বছর আসল পরিবর্তিত হয়  (c) প্রতি বছর আসল একই থাকতে পারে অথবা পরিবর্তিত হতে পারে  (d) কোনোটিই নয়।",
        en_given=r"Definition of compound interest across successive years.",
        bn_given=r"চক্রবৃদ্ধি সুদের ক্ষেত্রে পরপর বছরের আসলের পরিবর্তন।",
        en_formula=r"$P_{k+1} = P_k + I_k = P_k\left(1 + \frac{r}{100}\right)$",
        bn_formula=r"পরবর্তী বছরের আসল $P_{k+1} = P_k + I_k = P_k\left(1 + \frac{r}{100}\right)$",
        en_steps=[
            r"In simple interest, the principal remains fixed throughout the entire duration.",
            r"In compound interest, however, the interest earned at the end of each year is added to the principal to form the new principal for the next year ($P_2 = P_1 + I_1$, $P_3 = P_2 + I_2$, and so on).",
            r"Hence, the principal **changes every year**, matching option **(b)**.",
        ],
        bn_steps=[
            r"সরল সুদের ক্ষেত্রে সম্পূর্ণ সময় জুড়ে আসল একই থাকে।",
            r"কিন্তু চক্রবৃদ্ধি সুদের ক্ষেত্রে প্রতিটি নির্দিষ্ট সময় (বছর) শেষে অর্জিত সুদ মূল আসলের সঙ্গে যুক্ত হয়ে পরবর্তী বছরের নতুন আসল তৈরি করে ($P_2 = P_1 + I_1$, $P_3 = P_2 + I_2$)।",
            r"সুতরাং চক্রবৃদ্ধি সুদের ক্ষেত্রে **প্রতি বছর আসল পরিবর্তিত হয়** — অর্থাৎ সঠিক বিকল্প **(b)**।",
        ],
        en_ans=r"Correct option: **(b) the principal changes every year**.",
        bn_ans=r"সঠিক বিকল্প: **(b) প্রতি বছর আসল পরিবর্তিত হয়**।",
        py_check=r"P1 = Fraction(1000); P2 = P1 * Fraction(11, 10); P3 = P2 * Fraction(11, 10); assert P1 < P2 < P3",
        score=72,
        marks=1,
        slot="Q1 (1M MCQ)",
        pyq=["2018"],
        en_cons=r"Core definitional MCQ distinguishing Compound Interest (principal grows every period) from Simple Interest (principal stays constant).",
        bn_cons=r"সরল সুদ (আসল অপরিবর্তিত) ও চক্রবৃদ্ধি সুদ (আসল প্রতি বছর পরিবর্তিত)-এর মৌলিক পার্থক্য যাচাইয়ের MCQ।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 16.(A)(ii) b.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 16.(A)(ii) b-এর সঙ্গে হুবহু মিলেছে।",
    ))

    items.append(make_q(
        qid="ch06-ex6_2-q16aiii",
        number="16(A)(iii)",
        category="MCQ",
        en_q=r"If the present population of a village is $p$ and the annual rate of increase of population is $2r\%$, then the population after $n$ years will be: (a) $p\left(1 + \frac{r}{100}\right)^n$  (b) $p\left(1 + \frac{r}{50}\right)^n$  (c) $p\left(1 + \frac{r}{100}\right)^{2n}$  (d) $p\left(1 - \frac{r}{100}\right)^n$.",
        bn_q=r"একটি গ্রামের বর্তমান জনসংখ্যা $p$ এবং প্রতি বছর জনসংখ্যা বৃদ্ধির হার $2r\%$ হলে, $n$ বছর পর জনসংখ্যা হবে — (a) $p\left(1 + \frac{r}{100}\right)^n$  (b) $p\left(1 + \frac{r}{50}\right)^n$  (c) $p\left(1 + \frac{r}{100}\right)^{2n}$  (d) $p\left(1 - \frac{r}{100}\right)^n$।",
        en_given=r"Present population $= p$, annual rate of increase $= 2r\%$, time $= n\text{ years}$.",
        bn_given=r"বর্তমান জনসংখ্যা $= p$, প্রতি বছর জনসংখ্যা বৃদ্ধির হার $= 2r\%$, সময় $= n$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{R}{100}\right)^n$",
        bn_formula=r"সমহার বৃদ্ধির সূত্র $A = P\left(1 + \frac{R}{100}\right)^n$",
        en_steps=[
            r"Substitute $P = p$ and $R = 2r$ into the uniform rate of increase formula: $$A = p\left(1 + \frac{2r}{100}\right)^n$$",
            r"Reduce the fraction $\frac{2r}{100} = \frac{r}{50}$: $$A = p\left(1 + \frac{r}{50}\right)^n$$",
            r"This matches option **(b)**.",
        ],
        bn_steps=[
            r"সমহার বৃদ্ধির সূত্রে $P = p$ এবং বার্ষিক হার $R = 2r$ বসিয়ে পাই: $$A = p\left(1 + \frac{2r}{100}\right)^n$$",
            r"ভগ্নাংশটি লঘিষ্ঠ করি ($\frac{2r}{100} = \frac{r}{50}$): $$A = p\left(1 + \frac{r}{50}\right)^n$$",
            r"সুতরাং সঠিক বিকল্প হল **(b)**।",
        ],
        en_ans=r"Correct option: **(b) $p\left(1 + \frac{r}{50}\right)^n$**.",
        bn_ans=r"সঠিক বিকল্প: **(b) $p\left(1 + \frac{r}{50}\right)^n$**।",
        py_check=r"p, r, n = Fraction(1000), Fraction(5), 3; assert p*(1 + 2*r/100)**n == p*(1 + r/50)**n",
        score=83,
        marks=1,
        slot="Q1 (1M MCQ)",
        pyq=["2017", "2020", "2024"],
        en_cons=r"High-priority Madhyamik Q1 MCQ favorite; simply substitute $2r$ in place of $r$ and reduce $\frac{2r}{100} = \frac{r}{50}$ (don't get fooled by exponent $2n$ in option (c)).",
        bn_cons=r"মাধ্যমিক প্রশ্ন ১ (MCQ)-এর অত্যন্ত জনপ্রিয় প্রশ্ন; সূত্রের $r$-এর জায়গায় $2r$ বসিয়ে $\frac{2r}{100} = \frac{r}{50}$ করলেই উত্তর মেলে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 16.(A)(iii) b; algebraic identity verified numerically.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 16.(A)(iii) b-এর সঙ্গে হুবহু মিলেছে।",
    ))

    items.append(make_q(
        qid="ch06-ex6_2-q16aiv",
        number="16(A)(iv)",
        category="MCQ",
        en_q=r"If the present value of a machine is ₹$2p$ and its price depreciates by $2r\%$ every year, then the value of the machine after $2n$ years will be: (a) ₹$p\left(1 - \frac{r}{100}\right)^n$  (b) ₹$2p\left(1 - \frac{r}{50}\right)^n$  (c) ₹$p\left(1 - \frac{r}{50}\right)^{2n}$  (d) ₹$2p\left(1 - \frac{r}{50}\right)^{2n}$.",
        bn_q=r"একটি মেশিনের বর্তমান মূল্য $2p$ টাকা এবং প্রতি বছর মেশিনটির দাম $2r\%$ হ্রাস হলে $2n$ বছর পরে মেশিনের দাম হবে — (a) $p\left(1 - \frac{r}{100}\right)^n$ টাকা  (b) $2p\left(1 - \frac{r}{50}\right)^n$ টাকা  (c) $p\left(1 - \frac{r}{50}\right)^{2n}$ টাকা  (d) $2p\left(1 - \frac{r}{50}\right)^{2n}$ টাকা।",
        en_given=r"Present value $= 2p$, annual depreciation rate $= 2r\%$, time $= 2n\text{ years}$.",
        bn_given=r"মেশিনের বর্তমান মূল্য $= 2p$ টাকা, বার্ষিক হ্রাসের হার $= 2r\%$, সময় $= 2n$ বছর।",
        en_formula=r"$A = P\left(1 - \frac{R}{100}\right)^T$",
        bn_formula=r"সমহার হ্রাসের সূত্র $A = P\left(1 - \frac{R}{100}\right)^T$",
        en_steps=[
            r"Substitute $P = 2p$, $R = 2r$, and $T = 2n$ into the uniform depreciation formula: $$A = 2p\left(1 - \frac{2r}{100}\right)^{2n}$$",
            r"Reduce $\frac{2r}{100} = \frac{r}{50}$: $$A = 2p\left(1 - \frac{r}{50}\right)^{2n}$$",
            r"This matches option **(d)**.",
        ],
        bn_steps=[
            r"সমহার হ্রাসের সূত্রে $P = 2p$, $R = 2r$ এবং সময় $T = 2n$ বসিয়ে পাই: $$A = 2p\left(1 - \frac{2r}{100}\right)^{2n}$$",
            r"ভগ্নাংশটি লঘিষ্ঠ করি ($\frac{2r}{100} = \frac{r}{50}$): $$A = 2p\left(1 - \frac{r}{50}\right)^{2n}$$",
            r"সুতরাং নির্ণেয় মূল্য $= 2p\left(1 - \frac{r}{50}\right)^{2n}$ টাকা — অর্থাৎ সঠিক বিকল্প **(d)**।",
        ],
        en_ans=r"Correct option: **(d) ₹$2p\left(1 - \frac{r}{50}\right)^{2n}$**.",
        bn_ans=r"সঠিক বিকল্প: **(d) $2p\left(1 - \frac{r}{50}\right)^{2n}$ টাকা**।",
        py_check=r"p, r, n = Fraction(1000), Fraction(5), 2; assert 2*p*(1 - 2*r/100)**(2*n) == 2*p*(1 - r/50)**(2*n)",
        score=84,
        marks=1,
        slot="Q1 (1M MCQ)",
        pyq=["2018", "2022", "2025"],
        en_cons=r"High-priority Madhyamik Q1 MCQ testing simultaneous substitution of all three parameters ($2p$, $2r$, and $2n$); check BOTH the leading $2p$ and exponent $2n$ before marking.",
        bn_cons=r"একসঙ্গে তিনটি রাশি ($2p$, $2r$ এবং $2n$) সঠিকভাবে বসানোর দক্ষতা যাচাইয়ের অতি গুরুত্বপূর্ণ MCQ; উত্তর বাছার আগে সামনের $2p$ এবং সূচক $2n$ উভয়ই মিলিয়ে নেবে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 16.(A)(iv) d; verified numerically.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 16.(A)(iv) d-এর সঙ্গে হুবহু মিলেছে।",
    ))

    items.append(make_q(
        qid="ch06-ex6_2-q16av",
        number="16(A)(v)",
        category="MCQ",
        en_q=r"A person deposited ₹100 in a bank and got a compound amount of ₹121 after $2$ years. The annual rate of compound interest is: (a) $10\%$  (b) $20\%$  (c) $5\%$  (d) $10\frac{1}{2}\%$.",
        bn_q=r"এক ব্যক্তি একটি ব্যাংকে $100$ টাকা জমা রেখে, $2$ বছর পর সমূল চক্রবৃদ্ধি পেলেন $121$ টাকা। বার্ষিক চক্রবৃদ্ধি সুদের হার — (a) $10\%$  (b) $20\%$  (c) $5\%$  (d) $10\frac{1}{2}\%$।",
        en_given=r"Principal $P = \text{Rs. } 100$, Compound Amount $A = \text{Rs. } 121$, time $n = 2\text{ years}$.",
        bn_given=r"আসল $P = 100$ টাকা, সমূল চক্রবৃদ্ধি $A = 121$ টাকা, সময় $n = 2$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Substitute $P = 100$, $A = 121$, and $n = 2$: $$100\left(1 + \frac{r}{100}\right)^2 = 121$$",
            r"Divide by $100$ and take positive square roots: $$\left(1 + \frac{r}{100}\right)^2 = \frac{121}{100} = \left(\frac{11}{10}\right)^2 \implies 1 + \frac{r}{100} = \frac{11}{10}$$",
            r"Solve for $r$: $$\frac{r}{100} = \frac{1}{10} \implies r = 10\%$$ This matches option **(a)**.",
        ],
        bn_steps=[
            r"সমূল চক্রবৃদ্ধির সূত্রে $P = 100$, $A = 121$ এবং $n = 2$ বসিয়ে পাই: $$100\left(1 + \frac{r}{100}\right)^2 = 121$$",
            r"উভয় পক্ষকে $100$ দিয়ে ভাগ করে ধনাত্মক বর্গমূল নিই: $$\left(1 + \frac{r}{100}\right)^2 = \frac{121}{100} = \left(\frac{11}{10}\right)^2 \implies 1 + \frac{r}{100} = \frac{11}{10}$$",
            r"$r$-এর মান নির্ণয় করি: $$\frac{r}{100} = \frac{1}{10} \implies r = 10\%$$ অর্থাৎ সঠিক বিকল্প **(a)**।",
        ],
        en_ans=r"Correct option: **(a) $10\%$**.",
        bn_ans=r"সঠিক বিকল্প: **(a) $10\%$**।",
        py_check=r"assert 100 * Fraction(110, 100)**2 == 121",
        score=82,
        marks=1,
        slot="Q1 (1M MCQ)",
        pyq=["2017", "2021"],
        en_cons=r"Classic 1-mark mental-math MCQ: $\sqrt{\frac{121}{100}} = \frac{11}{10} = 1.1 \implies r = 10\%$.",
        bn_cons=r"মনে মনে সমাধানযোগ্য জনপ্রিয় ১ নম্বরের MCQ: $\sqrt{\frac{121}{100}} = \frac{11}{10} = 1.1 \implies r = 10\%$।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 16.(A)(v) a; check $100 \times (1.1)^2 = 121$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 16.(A)(v) a-এর সঙ্গে হুবহু মিলেছে।",
    ))

    # --- Q16(B) True / False (i)–(ii) ---
    items.append(make_q(
        qid="ch06-ex6_2-q16bi",
        number="16(B)(i)",
        category="True/False",
        en_q=r"State whether True or False: 'For a fixed sum of money at a fixed annual percentage rate of interest for a fixed time, the compound interest will be less than the simple interest.'",
        bn_q=r"সত্য না মিথ্যা লিখি: 'নির্দিষ্ট পরিমাণ টাকার বার্ষিক নির্দিষ্ট শতকরা হার সুদে নির্দিষ্ট সময়ের জন্য চক্রবৃদ্ধি সুদ সরল সুদের থেকে কম হবে।'",
        en_given=r"Principal $P > 0$, annual rate $r > 0$, time $n \ge 1\text{ year}$.",
        bn_given=r"আসল $P > 0$, বার্ষিক সুদের হার $r > 0$, সময় $n \ge 1$ বছর।",
        en_formula=r"$CI_1 = SI_1$ (annual), and $CI_n > SI_n$ for $n > 1$",
        bn_formula=r"$1$ বছরে (বার্ষিক পর্বে) $CI_1 = SI_1$, এবং $n > 1$ হলে $CI_n > SI_n$",
        en_steps=[
            r"For $1$ year (under annual compounding), compound interest equals simple interest: $CI_1 = SI_1 = \frac{Pr}{100}$.",
            r"For more than $1$ year ($n > 1$), interest earned in earlier years also earns interest, so $CI > SI$. For instance, with $P = 1000, r = 10\%, n = 2$: $CI = 210 > SI = 200$.",
            r"Thus compound interest is NEVER less than simple interest (for $n \ge 1, r > 0$). Hence the statement is **False**.",
        ],
        bn_steps=[
            r"বার্ষিক পর্বের ক্ষেত্রে $1$ বছরের চক্রবৃদ্ধি সুদ ও সরল সুদ সমান হয় ($CI_1 = SI_1 = \frac{Pr}{100}$)।",
            r"$1$ বছরের বেশি সময়ের ($n > 1$) ক্ষেত্রে পূর্ববর্তী বছরের সুদের ওপরও সুদ গণনা হওয়ায় চক্রবৃদ্ধি সুদ সর্বদা সরল সুদের চেয়ে বেশি হয় ($CI > SI$)। যেমন, $P = 1000, r = 10\%, n = 2$ হলে $CI = 210 > SI = 200$।",
            r"অতএব, চক্রবৃদ্ধি সুদ কখনোই সরল সুদের চেয়ে কম হয় না। সুতরাং বিবৃতিটি **মিথ্যা**।",
        ],
        en_ans=r"**False** (for $n \ge 1$, $CI \ge SI$, never $CI < SI$).",
        bn_ans=r"**মিথ্যা** (কারণ $n \ge 1$ হলে $CI \ge SI$, কখনোই $CI < SI$ নয়)।",
        py_check=r"P, r = Fraction(1000), Fraction(10); assert P*(1+r/100) - P == P*r/100 and P*(1+r/100)**2 - P > P*r*2/100",
        score=71,
        marks=1,
        slot="Q3 (1M True/False)",
        pyq=["2018", "2022"],
        en_cons=r"Classic Madhyamik Q3 True/False item checking the fundamental inequality $CI \ge SI$ for all $n \ge 1$ (strictly $CI > SI$ for $n > 1$).",
        bn_cons=r"মাধ্যমিক প্রশ্ন ৩ (সত্য/মিথ্যা)-এর আদর্শ প্রশ্ন, যেখানে $n \ge 1$ হলে সর্বদা $CI \ge SI$ হওয়ার মৌলিক ধর্ম যাচাই করা হয়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 16.(B)(i) মিথ্যা (False).",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 16.(B)(i) মিথ্যা-এর সঙ্গে হুবহু মিলেছে।",
    ))

    items.append(make_q(
        qid="ch06-ex6_2-q16bii",
        number="16(B)(ii)",
        category="True/False",
        en_q=r"State whether True or False: 'In the case of compound interest, interest is added to the principal at regular intervals. For this reason, the principal continuously increases.'",
        bn_q=r"সত্য না মিথ্যা লিখি: 'চক্রবৃদ্ধি সুদের ক্ষেত্রে নির্দিষ্ট সময় অন্তর সুদ আসলের সঙ্গে যোগ হয়। সেই কারণে আসলের পরিমাণ ক্রমাগত বাড়তে থাকে।'",
        en_given=r"Compounding mechanism of interest across successive periods.",
        bn_given=r"চক্রবৃদ্ধি সুদের ক্ষেত্রে নির্দিষ্ট পর্ব অন্তর সুদ ও আসলের সম্পর্ক।",
        en_formula=r"$P_{k+1} = P_k + I_k > P_k$",
        bn_formula=r"নতুন আসল $P_{k+1} = P_k + I_k > P_k$",
        en_steps=[
            r"By definition of compound interest, at the end of every fixed compounding interval (called the interest period / সুদের পর্ব), the accrued interest is added to the current principal.",
            r"This combined sum becomes the new principal for the next interval ($P_1 < P_2 < P_3 < \cdots$ for $r > 0$).",
            r"Therefore, the principal continuously increases, so the statement is **True**.",
        ],
        bn_steps=[
            r"চক্রবৃদ্ধি সুদের সংজ্ঞানুসারে প্রতিটি নির্দিষ্ট সময় (সুদের পর্ব) অন্তর অর্জিত সুদ আসলের সঙ্গে যুক্ত হয়।",
            r"এই সুদ-আসল পরবর্তী পর্বের নতুন আসল হিসাবে গণ্য হওয়ায় ($P_1 < P_2 < P_3 < \cdots$) আসলের পরিমাণ ক্রমাগত বাড়তে থাকে।",
            r"অতএব, প্রদত্ত বিবৃতিটি **সত্য**।",
        ],
        en_ans=r"**True**.",
        bn_ans=r"**সত্য**।",
        py_check=r"P = Fraction(1000); P1 = P * Fraction(105, 100); P2 = P1 * Fraction(105, 100); assert P < P1 < P2",
        score=74,
        marks=1,
        slot="Q3 (1M True/False)",
        pyq=["2019", "2023"],
        en_cons=r"Direct definitional True/False item confirming why compound interest grows exponentially: each period's interest joins the principal.",
        bn_cons=r"চক্রবৃদ্ধি সুদের সংজ্ঞাভিত্তিক সত্য/মিথ্যা প্রশ্ন: নির্দিষ্ট পর্ব অন্তর সুদ আসলের সঙ্গে যুক্ত হয় বলেই আসল ক্রমাগত বাড়ে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 16.(B)(ii) সত্য (True).",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 16.(B)(ii) সত্য-এর সঙ্গে হুবহু মিলেছে।",
    ))

    # --- Q16(C) Fill in the Blanks (i)–(iii) ---
    items.append(make_q(
        qid="ch06-ex6_2-q16ci",
        number="16(C)(i)",
        category="Fill in Blanks",
        en_q=r"Fill in the blank: 'For a fixed sum of money at a fixed annual percentage rate of interest, the compound interest and simple interest for $1$ year are ______.'",
        bn_q=r"শূন্যস্থান পূরণ করি: 'নির্দিষ্ট পরিমাণ টাকার বার্ষিক নির্দিষ্ট শতকরা হার সুদে $1$ বছরে চক্রবৃদ্ধি সুদের পরিমাণ এবং সরল সুদের পরিমাণ ______।'",
        en_given=r"Principal $P$, annual rate $r\%$, time $n = 1\text{ year}$ (annual compounding).",
        bn_given=r"আসল $P$, বার্ষিক সুদের হার $r\%$, সময় $n = 1$ বছর (বার্ষিক পর্ব)।",
        en_formula=r"$SI_1 = \frac{Pr}{100},\quad CI_1 = P\left(1 + \frac{r}{100}\right)^1 - P = \frac{Pr}{100}$",
        bn_formula=r"$SI_1 = \frac{Pr}{100}$ এবং $CI_1 = P\left(1 + \frac{r}{100}\right)^1 - P = \frac{Pr}{100}$",
        en_steps=[
            r"Simple interest for $1$ year: $$SI_1 = \frac{P \cdot r \cdot 1}{100} = \frac{Pr}{100}$$",
            r"Compound interest for $1$ year (compounded annually): $$CI_1 = P\left(1 + \frac{r}{100}\right)^1 - P = P + \frac{Pr}{100} - P = \frac{Pr}{100}$$",
            r"Hence $CI_1 = SI_1$, so the two amounts are **equal** (**সমান**).",
        ],
        bn_steps=[
            r"$1$ বছরের সরল সুদ: $$SI_1 = \frac{P \cdot r \cdot 1}{100} = \frac{Pr}{100}$$",
            r"বার্ষিক পর্বের ক্ষেত্রে $1$ বছরের চক্রবৃদ্ধি সুদ: $$CI_1 = P\left(1 + \frac{r}{100}\right)^1 - P = P + \frac{Pr}{100} - P = \frac{Pr}{100}$$",
            r"স্পষ্টতই $CI_1 = SI_1$। অতএব শূন্যস্থানে বসবে **সমান**।",
        ],
        en_ans=r"**equal** (সমান).",
        bn_ans=r"**সমান**।",
        py_check=r"P, r = Fraction(5000), Fraction(8); assert P*(1 + r/100)**1 - P == P*r*1/100",
        score=80,
        marks=1,
        slot="Q2 (1M Fill in Blanks)",
        pyq=["2017", "2020", "2024"],
        en_cons=r"High-frequency Madhyamik Q2 Fill-in-the-Blanks classic! Note that $CI_1 = SI_1$ specifically holds for annual compounding (if compounded half-yearly, $CI_1 > SI_1$).",
        bn_cons=r"মাধ্যমিক প্রশ্ন ২ (শূন্যস্থান পূরণ)-এ বহুবার আসা প্রশ্ন! বার্ষিক পর্বের ক্ষেত্রে $1$ বছরের সরল ও চক্রবৃদ্ধি সুদ সর্বদা সমান হয়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 16.(C)(i) সমান (equal).",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 16.(C)(i) সমান-এর সঙ্গে হুবহু মিলেছে।",
    ))

    items.append(make_q(
        qid="ch06-ex6_2-q16cii",
        number="16(C)(ii)",
        category="Fill in Blanks",
        en_q=r"Fill in the blank: 'If something increases at a fixed rate with time, it is called ______ increase.'",
        bn_q=r"শূন্যস্থান পূরণ করি: 'সময়ের সঙ্গে কোনো কিছুর নির্দিষ্ট হারে বৃদ্ধি হলে সেটি ______ বৃদ্ধি।'",
        en_given=r"Terminology of uniform rate of increase in Chapter 6.",
        bn_given=r"অধ্যায় ৬-এর সমহার বৃদ্ধির সংজ্ঞা।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার বৃদ্ধির সূত্র $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"When a quantity (such as population, height, or production) increases by the same fixed percentage rate $r\%$ over every equal interval of time, the phenomenon is defined as **uniform rate of** (**সমহার**) increase.",
        ],
        bn_steps=[
            r"সময়ের সঙ্গে কোনো রাশি (যেমন জনসংখ্যা, গাছের উচ্চতা বা উৎপাদন) প্রতি সমান সময় অন্তর একই নির্দিষ্ট শতকরা হারে বৃদ্ধি পেলে তাকে **সমহার** বৃদ্ধি বলে।",
        ],
        en_ans=r"**uniform rate of** (সমহার).",
        bn_ans=r"**সমহার**।",
        py_check=r"assert Fraction(100) * Fraction(105, 100)**2 > 100",
        score=54,
        marks=1,
        slot="Q2 (1M Fill in Blanks)",
        pyq=[],
        en_cons=r"Direct textbook terminology check from the chapter title 'সমহার বৃদ্ধি বা হ্রাস' (Uniform Rate of Increase or Decrease).",
        bn_cons=r"অধ্যায়ের শিরোনাম 'সমহার বৃদ্ধি বা হ্রাস' থেকে সরাসরি পরিভাষাভিত্তিক শূন্যস্থান পূরণ।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 16.(C)(ii) সমহার.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 16.(C)(ii) সমহার-এর সঙ্গে হুবহু মিলেছে।",
    ))

    items.append(make_q(
        qid="ch06-ex6_2-q16ciii",
        number="16(C)(iii)",
        category="Fill in Blanks",
        en_q=r"Fill in the blank: 'If something decreases at a fixed rate with time, it is called uniform rate of ______.'",
        bn_q=r"শূন্যস্থান পূরণ করি: 'সময়ের সঙ্গে কোনো কিছুর নির্দিষ্ট হারে হ্রাস হলে সেটি সমহার ______।'",
        en_given=r"Terminology of uniform rate of decrease in Chapter 6.",
        bn_given=r"অধ্যায় ৬-এর সমহার হ্রাসের সংজ্ঞা।",
        en_formula=r"$A = P\left(1 - \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার হ্রাসের সূত্র $A = P\left(1 - \frac{r}{100}\right)^n$",
        en_steps=[
            r"When a quantity (such as the value of a machine or the number of smokers) decreases by the same fixed percentage rate $r\%$ over every equal interval of time, it is called uniform rate of **decrease** (**সমহার হ্রাস**).",
        ],
        bn_steps=[
            r"সময়ের সঙ্গে কোনো রাশি (যেমন মেশিনের মূল্য বা ধূমপায়ীর সংখ্যা) প্রতি সমান সময় অন্তর একই নির্দিষ্ট শতকরা হারে কমতে থাকলে তাকে সমহার **হ্রাস** বলে।",
        ],
        en_ans=r"**decrease** (হ্রাস).",
        bn_ans=r"**হ্রাস**।",
        py_check=r"assert Fraction(100) * Fraction(90, 100)**2 < 100",
        score=54,
        marks=1,
        slot="Q2 (1M Fill in Blanks)",
        pyq=[],
        en_cons=r"Direct textbook terminology check pairing with 16(C)(ii) for uniform rate of decrease ('সমহার হ্রাস').",
        bn_cons=r"16(C)(ii)-এর পরিপূরক পরিভাষাভিত্তিক শূন্যস্থান পূরণ ('সমহার হ্রাস')।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 16.(C)(iii) হ্রাস (decrease).",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 16.(C)(iii) হ্রাস-এর সঙ্গে হুবহু মিলেছে।",
    ))

    # --- Q17 Short Answer (S.A.) (i)–(v) ---
    items.append(make_q(
        qid="ch06-ex6_2-q17i",
        number="17(i)",
        category="Short Answer (VSA)",
        en_q=r"If the compound amount of ₹400 in $2$ years is ₹441, find the annual percentage rate of compound interest.",
        bn_q=r"$400$ টাকার $2$ বছরে সমূল চক্রবৃদ্ধি $441$ টাকা হলে, বার্ষিক শতকরা চক্রবৃদ্ধি সুদের হার কত তা লিখি।",
        en_given=r"Principal $P = \text{Rs. } 400$, Compound Amount $A = \text{Rs. } 441$, time $n = 2\text{ years}$.",
        bn_given=r"আসল $P = 400$ টাকা, সমূল চক্রবৃদ্ধি $A = 441$ টাকা, সময় $n = 2$ বছর।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the annual rate of compound interest be $r\%$.",
            r"Substitute $P = 400$, $A = 441$, and $n = 2$ into $A = P\left(1 + \frac{r}{100}\right)^n$: $$400\left(1 + \frac{r}{100}\right)^2 = 441$$",
            r"Divide by $400$ and recognize $441 = 21^2$ and $400 = 20^2$: $$\left(1 + \frac{r}{100}\right)^2 = \frac{441}{400} = \left(\frac{21}{20}\right)^2$$",
            r"Take positive square roots and solve for $r$: $$1 + \frac{r}{100} = \frac{21}{20} \implies \frac{r}{100} = \frac{21}{20} - 1 = \frac{1}{20} \implies r = \frac{100}{20} = 5$$",
        ],
        bn_steps=[
            r"ধরি, বার্ষিক শতকরা চক্রবৃদ্ধি সুদের হার $= r$ (অর্থাৎ $r\%$)।",
            r"সমূল চক্রবৃদ্ধির সূত্রে $P = 400$, $A = 441$ এবং $n = 2$ বসিয়ে পাই: $$400\left(1 + \frac{r}{100}\right)^2 = 441$$",
            r"উভয় পক্ষকে $400$ দিয়ে ভাগ করে পূর্ণবর্গ রূপে লিখি ($441 = 21^2$, $400 = 20^2$): $$\left(1 + \frac{r}{100}\right)^2 = \frac{441}{400} = \left(\frac{21}{20}\right)^2$$",
            r"ধনাত্মক বর্গমূল নিয়ে সমাধান করি: $$1 + \frac{r}{100} = \frac{21}{20} \implies \frac{r}{100} = \frac{21}{20} - 1 = \frac{1}{20} \implies r = \frac{100}{20} = 5$$",
        ],
        en_ans=r"The annual percentage rate of compound interest is **$5$** (i.e., **$5\%$**).",
        bn_ans=r"বার্ষিক শতকরা চক্রবৃদ্ধি সুদের হার **$5$** (অর্থাৎ **$5\%$**)।",
        py_check=r"assert 400 * Fraction(105, 100)**2 == 441",
        score=91,
        marks=2,
        slot="Q4 (2M VSA)",
        pyq=["2017", "2020", "2023"],
        en_cons=r"Must-Do 2-mark Madhyamik Q4 classic! Spotting $\frac{441}{400} = \left(\frac{21}{20}\right)^2$ solves this in 4 lines for guaranteed full marks.",
        bn_cons=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অবশ্যপাঠ্য অঙ্ক! $\frac{441}{400} = \left(\frac{21}{20}\right)^2$ ধরতে পারলেই মাত্র চার লাইনে $r = 5$ বের হয়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 17.(i) 5; exact check $400 \times (21/20)^2 = 441$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 17.(i) 5-এর সঙ্গে হুবহু মিলেছে।",
    ))

    items.append(make_q(
        qid="ch06-ex6_2-q17ii",
        number="17(ii)",
        category="Short Answer (VSA)",
        en_q=r"If a certain sum of money doubles in $n$ years at a fixed annual percentage rate of compound interest, in how many years will it become $4$ times?",
        bn_q=r"বার্ষিক নির্দিষ্ট শতকরা চক্রবৃদ্ধি হার সুদে কিছু টাকা $n$ বছরে দ্বিগুণ হলে, কত বছরে $4$ গুণ হবে তা লিখি।",
        en_given=r"Principal $= P$, annual rate $= r\%$, after $n$ years amount $= 2P$.",
        bn_given=r"ধরি আসল $= P$ টাকা, বার্ষিক চক্রবৃদ্ধি সুদের হার $= r\%$, $n$ বছরে সমূল চক্রবৃদ্ধি $= 2P$ টাকা।",
        en_formula=r"$A = P\left(1 + \frac{r}{100}\right)^t$",
        bn_formula=r"সমূল চক্রবৃদ্ধি $A = P\left(1 + \frac{r}{100}\right)^t$",
        en_steps=[
            r"Let the principal be ₹$P$ and the annual rate of compound interest be $r\%$.",
            r"Since the sum doubles in $n$ years: $$P\left(1 + \frac{r}{100}\right)^n = 2P \implies \left(1 + \frac{r}{100}\right)^n = 2$$",
            r"Square both sides to reach $4$ ($= 2^2$): $$\left[\left(1 + \frac{r}{100}\right)^n\right]^2 = 2^2 \implies \left(1 + \frac{r}{100}\right)^{2n} = 4$$",
            r"Multiply both sides by $P$: $$P\left(1 + \frac{r}{100}\right)^{2n} = 4P$$ Hence, the sum becomes $4$ times in **$2n$ years**.",
        ],
        bn_steps=[
            r"ধরি, আসল $= P$ টাকা এবং বার্ষিক চক্রবৃদ্ধি সুদের হার $= r\%$।",
            r"শর্তানুসারে, টাকাটি $n$ বছরে দ্বিগুণ ($2P$) হয়: $$P\left(1 + \frac{r}{100}\right)^n = 2P \implies \left(1 + \frac{r}{100}\right)^n = 2$$",
            r"উভয় পক্ষকে বর্গ করে পাই: $$\left[\left(1 + \frac{r}{100}\right)^n\right]^2 = 2^2 \implies \left(1 + \frac{r}{100}\right)^{2n} = 4$$",
            r"উভয় পক্ষকে $P$ দিয়ে গুণ করে পাই: $$P\left(1 + \frac{r}{100}\right)^{2n} = 4P$$ অর্থাৎ টাকাটি **$2n$ বছরে** $4$ গুণ হবে।",
        ],
        en_ans=r"The sum of money will become $4$ times in **$2n$ years**.",
        bn_ans=r"ওই টাকা **$2n$ বছরে** $4$ গুণ হবে।",
        py_check=r"f = 2.0**(1/5); assert isclose(f**5, 2.0) and isclose(f**(2*5), 4.0)",
        score=94,
        marks=2,
        slot="Q4 (2M VSA)",
        pyq=["2018", "2020", "2022", "2025"],
        en_cons=r"THE #1 most repeated 2-mark Madhyamik Q4 classic from Chapter 6! Remember the contrast with Simple Interest: under SI doubling in $n$ years means $4\times$ takes $3n$ years, whereas under CI $4\times$ takes $2n$ years ($2^k \implies k n$ years)!",
        bn_cons=r"অধ্যায় ৬ থেকে মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এ সর্বাধিকবার আসা অবশ্যপাঠ্য প্রশ্ন! সরল সুদের সঙ্গে পার্থক্য মনে রাখবে: চক্রবৃদ্ধি সুদে $n$ বছরে $2$ গুণ হলে $2^2 = 4$ গুণ হয় $2n$ বছরে ($2^k$ গুণ হয় $kn$ বছরে)!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 17.(ii) 2n; exponential law verified.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 17.(ii) $2n$-এর সঙ্গে হুবহু মিলেছে।",
    ))

    items.append(make_q(
        qid="ch06-ex6_2-q17iii",
        number="17(iii)",
        category="Short Answer (VSA)",
        en_q=r"If the compound interest on a certain sum of money for $2$ years at $5\%$ compound interest per annum is ₹615, find the principal.",
        bn_q=r"বার্ষিক $5\%$ চক্রবৃদ্ধি হার সুদে কিছু টাকার $2$ বছরে চক্রবৃদ্ধি সুদ $615$ টাকা হলে, আসল নির্ণয় করি।",
        en_given=r"Compound interest $CI = \text{Rs. } 615$, annual rate $r = 5\%$, time $n = 2\text{ years}$.",
        bn_given=r"চক্রবৃদ্ধি সুদ $CI = 615$ টাকা, বার্ষিক চক্রবৃদ্ধি সুদের হার $r = 5\%$, সময় $n = 2$ বছর।",
        en_formula=r"$CI = P\left[\left(1 + \frac{r}{100}\right)^n - 1\right]$",
        bn_formula=r"চক্রবৃদ্ধি সুদ $CI = P\left[\left(1 + \frac{r}{100}\right)^n - 1\right]$",
        en_steps=[
            r"Let the required principal be ₹$P$.",
            r"Write the compound interest for $2$ years at $5\%$ p.a.: $$P\left[\left(1 + \frac{5}{100}\right)^2 - 1\right] = 615 \implies P\left[\left(\frac{21}{20}\right)^2 - 1\right] = 615$$",
            r"Simplify inside the bracket ($21^2 = 441, 20^2 = 400$): $$P\left(\frac{441 - 400}{400}\right) = 615 \implies \frac{41P}{400} = 615$$",
            r"Solve for $P$ (noting $615 \div 41 = 15$): $$P = \frac{615 \times 400}{41} = 15 \times 400 = 6000$$",
        ],
        bn_steps=[
            r"ধরি, নির্ণেয় আসল $= P$ টাকা।",
            r"শর্তানুসারে, বার্ষিক $5\%$ হারে $2$ বছরের চক্রবৃদ্ধি সুদ $615$ টাকা: $$P\left[\left(1 + \frac{5}{100}\right)^2 - 1\right] = 615 \implies P\left[\left(\frac{21}{20}\right)^2 - 1\right] = 615$$",
            r"বন্ধনীর ভেতর সরল করি ($21^2 = 441, 20^2 = 400$): $$P\left(\frac{441 - 400}{400}\right) = 615 \implies \frac{41P}{400} = 615$$",
            r"$P$-এর মান নির্ণয় করি ($615 \div 41 = 15$): $$P = \frac{615 \times 400}{41} = 15 \times 400 = 6000$$ অর্থাৎ নির্ণেয় আসল $= 6000$ টাকা।",
        ],
        en_ans=r"The required principal is **₹6,000**.",
        bn_ans=r"নির্ণেয় আসল **$6000$ টাকা**।",
        py_check=r"P = Fraction(615) / (Fraction(21, 20)**2 - 1); assert P == 6000",
        score=86,
        marks=2,
        slot="Q4 (2M VSA)",
        pyq=["2019", "2024"],
        en_cons=r"High-priority 2-mark Q4 staple! Fast calculation: $\left(\frac{21}{20}\right)^2 - 1 = \frac{41}{400}$ and $615 = 15 \times 41 \implies P = 6000$.",
        bn_cons=r"২ নম্বরের অত্যন্ত গুরুত্বপূর্ণ প্রশ্ন! $\left(\frac{21}{20}\right)^2 - 1 = \frac{41}{400}$ এবং $615 \div 41 = 15$ হলেই সরাসরি $P = 6000$ টাকা পাওয়া যায়।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 17.(iii) 6000 টাকা; exact check $6000 \times 41/400 = 615$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 17.(iii) $6000$ টাকা-এর সঙ্গে হুবহু মিলেছে।",
    ))

    items.append(make_q(
        qid="ch06-ex6_2-q17iv",
        number="17(iv)",
        category="Short Answer (VSA)",
        en_q=r"If the value of a machine decreases by $r\%$ every year, its value after $n$ years becomes ₹$v$. Find what the value of the machine was $n$ years earlier (i.e., before the $n$-year depreciation to ₹$v$).",
        bn_q=r"প্রতি বছর $r\%$ হ্রাসপ্রাপ্ত হলে, $n$ বছর পর একটি মেশিনের মূল্য হয় $v$ টাকা। $n$ বছর পূর্বে মেশিনটির মূল্য কত ছিল তা নির্ণয় করি।",
        en_given=r"Value after $n$ years of depreciation $= v$, annual rate of decrease $= r\%$, duration $= n\text{ years}$.",
        bn_given=r"$n$ বছর পরের হ্রাসপ্রাপ্ত মূল্য $= v$ টাকা, বার্ষিক হ্রাসের হার $= r\%$, সময় $= n$ বছর।",
        en_formula=r"$v = X\left(1 - \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার হ্রাসের সূত্র $v = X\left(1 - \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the value of the machine $n$ years prior (before the $n$-year depreciation to ₹$v$) be ₹$X$.",
            r"Since the value decreases uniformly by $r\%$ every year, after $n$ years its value becomes $v$: $$X\left(1 - \frac{r}{100}\right)^n = v$$",
            r"Divide both sides by $\left(1 - \frac{r}{100}\right)^n$ (for $r < 100$): $$X = \frac{v}{\left(1 - \frac{r}{100}\right)^n} = v\left(1 - \frac{r}{100}\right)^{-n}$$",
        ],
        bn_steps=[
            r"ধরি, $n$ বছর পূর্বে (অর্থাৎ $v$ টাকা হওয়ার $n$ বছর আগে) মেশিনটির মূল্য ছিল $X$ টাকা।",
            r"প্রতি বছর $r\%$ সমহারে হ্রাস পেয়ে $n$ বছর পরে মূল্য $v$ টাকা হওয়ায় শর্তানুসারে: $$X\left(1 - \frac{r}{100}\right)^n = v$$",
            r"উভয় পক্ষকে $\left(1 - \frac{r}{100}\right)^n$ দিয়ে ভাগ করে পাই: $$X = \frac{v}{\left(1 - \frac{r}{100}\right)^n} = v\left(1 - \frac{r}{100}\right)^{-n}$$ অর্থাৎ $n$ বছর পূর্বে মেশিনটির মূল্য ছিল $v\left(1 - \frac{r}{100}\right)^{-n}$ টাকা।",
        ],
        en_ans=r"The value of the machine $n$ years earlier was **₹$v\left(1 - \frac{r}{100}\right)^{-n}$** (or ₹$\dfrac{v}{\left(1 - \frac{r}{100}\right)^n}$).",
        bn_ans=r"$n$ বছর পূর্বে মেশিনটির মূল্য ছিল **$v\left(1 - \frac{r}{100}\right)^{-n}$ টাকা**।",
        py_check=r"v, r, n = Fraction(72900), Fraction(10), 3; X = v / (1 - r/100)**n; assert X == 100000 and X * (1 - r/100)**n == v",
        score=82,
        marks=2,
        slot="Q4 (2M VSA)",
        pyq=["2018", "2021"],
        en_cons=r"High-priority symbolic 2-mark Q4 question; note the WBBSE phrasing ('after $n$ years it becomes $v$; what was it $n$ years prior?') means inverting $n$ years back from $v$, matching the official key $v\left(1 - \frac{r}{100}\right)^{-n}$.",
        bn_cons=r"বীজগাণিতিক সূত্রভিত্তিক গুরুত্বপূর্ণ ২ নম্বরের প্রশ্ন; এখানে '$n$ বছর পূর্বে' বলতে $v$ টাকা হওয়ার $n$ বছর পূর্বের প্রাথমিক মূল্য বোঝানো হয়েছে, যা মিলিয়ে দেখি-এর উত্তর $v\left(1 - \frac{r}{100}\right)^{-n}$-এর সঙ্গে সম্পূর্ণ সামঞ্জস্যপূর্ণ।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 17.(iv) v(1 - r/100)^{-n}; verified numerically with $v=72900, r=10, n=3 \implies X=100000$.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 17.(iv) $v\left(1 - \frac{r}{100}\right)^{-n}$-এর সঙ্গে হুবহু মিলেছে।",
    ))

    items.append(make_q(
        qid="ch06-ex6_2-q17v",
        number="17(v)",
        category="Short Answer (VSA)",
        en_q=r"If a population increases by $r\%$ every year, the population after $n$ years becomes $p$. Find what the population was $n$ years earlier (i.e., before the $n$-year increase to $p$).",
        bn_q=r"প্রতি বছর জনসংখ্যা $r\%$ বৃদ্ধি হলে $n$ বছর পর জনসংখ্যা হয় $p$; $n$ বছর পূর্বে জনসংখ্যা কত ছিল তা নির্ণয় করি।",
        en_given=r"Population after $n$ years of growth $= p$, annual rate of increase $= r\%$, duration $= n\text{ years}$.",
        bn_given=r"$n$ বছর পরের বর্ধিত জনসংখ্যা $= p$, বার্ষিক বৃদ্ধির হার $= r\%$, সময় $= n$ বছর।",
        en_formula=r"$p = X\left(1 + \frac{r}{100}\right)^n$",
        bn_formula=r"সমহার বৃদ্ধির সূত্র $p = X\left(1 + \frac{r}{100}\right)^n$",
        en_steps=[
            r"Let the population $n$ years prior (before the $n$-year growth to $p$) be $X$.",
            r"Since the population increases uniformly by $r\%$ every year, after $n$ years it becomes $p$: $$X\left(1 + \frac{r}{100}\right)^n = p$$",
            r"Divide both sides by $\left(1 + \frac{r}{100}\right)^n$: $$X = \frac{p}{\left(1 + \frac{r}{100}\right)^n} = p\left(1 + \frac{r}{100}\right)^{-n}$$",
        ],
        bn_steps=[
            r"ধরি, $n$ বছর পূর্বে (অর্থাৎ $p$ হওয়ার $n$ বছর আগে) জনসংখ্যা ছিল $X$।",
            r"প্রতি বছর $r\%$ সমহারে বৃদ্ধি পেয়ে $n$ বছর পর জনসংখ্যা $p$ হওয়ায় শর্তানুসারে: $$X\left(1 + \frac{r}{100}\right)^n = p$$",
            r"উভয় পক্ষকে $\left(1 + \frac{r}{100}\right)^n$ দিয়ে ভাগ করে পাই: $$X = \frac{p}{\left(1 + \frac{r}{100}\right)^n} = p\left(1 + \frac{r}{100}\right)^{-n}$$",
        ],
        en_ans=r"The population $n$ years earlier was **$p\left(1 + \frac{r}{100}\right)^{-n}$** (or $\dfrac{p}{\left(1 + \frac{r}{100}\right)^n}$).",
        bn_ans=r"$n$ বছর পূর্বে জনসংখ্যা ছিল **$p\left(1 + \frac{r}{100}\right)^{-n}$**।",
        py_check=r"p, r, n = Fraction(13310), Fraction(10), 3; X = p / (1 + r/100)**n; assert X == 10000 and X * (1 + r/100)**n == p",
        score=82,
        marks=2,
        slot="Q4 (2M VSA)",
        pyq=["2019", "2023"],
        en_cons=r"Twin symbolic 2-mark Q4 partner to 17(iv)! Do not write $p\left(1 - \frac{r}{100}\right)^n$ by mistake — reversing $r\%$ growth requires dividing by $\left(1 + \frac{r}{100}\right)^n$, i.e. exponent $-n$.",
        bn_cons=r"17(iv)-এর অনুরূপ গুরুত্বপূর্ণ ২ নম্বরের প্রশ্ন! $r\%$ বৃদ্ধির বিপরীত গণনায় কখনোই $p\left(1 - \frac{r}{100}\right)^n$ লিখবে না — বরং $\left(1 + \frac{r}{100}\right)^n$ দিয়ে ভাগ করে $p\left(1 + \frac{r}{100}\right)^{-n}$ লিখতে হবে।",
        en_audit=r"Matches মিলিয়ে দেখি (p. 370): 17.(v) P(1 + r/100)^{-n} (lowercase p in question text, uppercase P in key — identical variable); verified numerically.",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭০)-এর উত্তর 17.(v) $P\left(1 + \frac{r}{100}\right)^{-n}$-এর সঙ্গে হুবহু মিলেছে (প্রশ্নে $p$ এবং উত্তরমালায় $P$ একই জনসংখ্যা নির্দেশ করে)।",
    ))

    return items


def check_no_bengali_inside_math(obj: object, ctx: str) -> list[str]:
    """Enforce Critical KaTeX Rule: ZERO Bengali Unicode (\u0980-\u09FF) inside $...$ or $$...$$."""
    errs: list[str] = []
    bn_re = re.compile(r"[\u0980-\u09FF]")
    math_re = re.compile(r"\$\$[\s\S]*?\$\$|\$[^$]*\$")
    if isinstance(obj, str):
        for m in math_re.finditer(obj):
            if bn_re.search(m.group(0)):
                errs.append(f"Bengali char inside math in {ctx}: {m.group(0)!r}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            errs.extend(check_no_bengali_inside_math(v, f"{ctx}[{i}]"))
    elif isinstance(obj, dict):
        for k, v in obj.items():
            errs.extend(check_no_bengali_inside_math(v, f"{ctx}.{k}"))
    return errs


def main() -> None:
    ex61_pairs = build_ex6_1()
    ex62_pairs = build_ex6_2()

    assert len(ex61_pairs) == 25, f"Expected 25 Ex 6.1 questions, got {len(ex61_pairs)}"
    assert len(ex62_pairs) == 30, f"Expected 30 Ex 6.2 questions, got {len(ex62_pairs)}"

    en_61 = [p[0] for p in ex61_pairs]
    en_62 = [p[0] for p in ex62_pairs]

    bn_questions: dict[str, dict] = {}
    for en_q, bn_q in ex61_pairs + ex62_pairs:
        bn_questions[en_q["id"]] = bn_q

    en_data = {
        "id": 6,
        "slug": "compound-interest-uniform-rate",
        "title": "Compound Interest and Uniform Rate of Increase or Decrease",
        "bengaliTitle": "চক্রবৃদ্ধি সুদ ও সমহার বৃদ্ধি বা হ্রাস",
        "branch": "Arithmetic",
        "madhyamikWeightage": "5–8 Marks",
        "overview": "Chapter 6 introduces exponential growth and decay through Compound Interest (চক্রবৃদ্ধি সুদ) and Uniform Rate of Increase or Decrease (সমহার বৃদ্ধি বা হ্রাস). Unlike simple interest, interest earned at the end of each compounding interval (annual, half-yearly, or quarterly) is added to the principal for the next interval. The exact same mathematical law models population growth, machine depreciation, road-safety campaigns, electricity conservation, and anti-smoking initiatives — making Chapter 6 one of the highest-scoring Arithmetic chapters in Madhyamik.",
        "keyFormulas": [
            {
                "label": "Compound Amount (Annual)",
                "latex": r"A = P\left(1 + \frac{r}{100}\right)^n",
                "note": r"Compound Interest is $CI = A - P$.",
            },
            {
                "label": "Half-Yearly & Quarterly Compounding",
                "latex": r"A_{\text{half}} = P\left(1 + \frac{r}{200}\right)^{2n},\quad A_{\text{qtr}} = P\left(1 + \frac{r}{400}\right)^{4n}",
                "note": r"Divide annual rate by intervals/year and multiply years by intervals/year.",
            },
            {
                "label": "Variable Annual Rates",
                "latex": r"A = P\left(1 + \frac{r_1}{100}\right)\left(1 + \frac{r_2}{100}\right)\cdots\left(1 + \frac{r_n}{100}\right)",
                "note": r"Used when rates $r_1\%, r_2\%, \ldots$ vary from year to year.",
            },
            {
                "label": "Difference between CI and SI",
                "latex": r"D_2 = P\left(\frac{r}{100}\right)^2,\quad D_3 = P\left(\frac{r}{100}\right)^2\left(3 + \frac{r}{100}\right)",
                "note": r"Exact shortcuts for verifying $2$-year ($D_2$) and $3$-year ($D_3$) $CI - SI$ problems.",
            },
            {
                "label": "Uniform Rate of Increase / Decrease",
                "latex": r"A = P\left(1 + \frac{r}{100}\right)^n \quad\text{or}\quad A = P\left(1 - \frac{r}{100}\right)^n",
                "note": r"Use $+$ for uniform growth (population, height) and $-$ for uniform decrease/depreciation.",
            },
        ],
        "exercises": [
            {
                "id": "6.1",
                "title": "Kose Dekhi 6.1",
                "bengaliTitle": "কষে দেখি ৬.১",
                "topic": "Compound Interest (Annual, Half-Yearly, Quarterly, Fractional Time, Variable Rates), CI vs SI Difference & Finding Principal, Rate, Time (All Q1–Q25)",
                "questions": en_61,
            },
            {
                "id": "6.2",
                "title": "Kose Dekhi 6.2",
                "bengaliTitle": "কষে দেখি ৬.২",
                "topic": "Uniform Rate of Increase & Decrease (Population, Depreciation, Public Health, Awareness Campaigns) & Complete VSA/SA Objectives (All Q1–Q17)",
                "questions": en_62,
            },
        ],
    }

    bn_data = {
        "chapterId": 6,
        "madhyamikWeightage": "৫–৮ নম্বর",
        "overview": "ষষ্ঠ অধ্যায়ে সূচকীয় বৃদ্ধি ও হ্রাসের গাণিতিক নিয়ম হিসাবে চক্রবৃদ্ধি সুদ এবং সমহার বৃদ্ধি বা হ্রাস আলোচনা করা হয়েছে। সরল সুদের বিপরীতে এখানে প্রতিটি সুদের পর্ব (বার্ষিক, ষাণ্মাসিক বা ত্রৈমাসিক) শেষে অর্জিত সুদ মূল আসলের সঙ্গে যুক্ত হয়ে পরবর্তী পর্বের আসল গঠন করে। একই গাণিতিক সূত্র জনসংখ্যা বৃদ্ধি, যন্ত্রের অবচয়, পথ নিরাপত্তা, বিদ্যুৎ সাশ্রয় ও ধূমপান বিরোধী প্রচারের মতো বাস্তব সমস্যায় প্রয়োগ হয়—যা ষষ্ঠ অধ্যায়কে মাধ্যমিক পাটিগণিতের সর্বাধিক নম্বরদায়ী অধ্যায়গুলির অন্যতম করে তুলেছে।",
        "keyFormulas": [
            {
                "label": "সমূল চক্রবৃদ্ধি বা সবৃদ্ধিমূল (বার্ষিক পর্ব)",
                "note": r"চক্রবৃদ্ধি সুদ নির্ণয়ের সূত্র: $CI = A - P$।",
            },
            {
                "label": "ষাণ্মাসিক ও ত্রৈমাসিক সুদের পর্ব",
                "note": r"বার্ষিক সুদের হারকে প্রতি বছরের পর্বসংখ্যা দিয়ে ভাগ এবং বছরসংখ্যাকে পর্বসংখ্যা দিয়ে গুণ করতে হয়।",
            },
            {
                "label": "ভিন্ন বার্ষিক সুদের হার",
                "note": r"প্রতি বছর সুদের হার আলাদা ($r_1\%, r_2\%, \ldots$) হলে পরপর গুণফল প্রয়োগ করা হয়।",
            },
            {
                "label": "চক্রবৃদ্ধি সুদ ও সরল সুদের পার্থক্য",
                "note": r"$2$ বছর ($D_2$) এবং $3$ বছরের ($D_3$) চক্রবৃদ্ধি ও সরল সুদের পার্থক্য দ্রুত যাচাইয়ের নিখুঁত সূত্র।",
            },
            {
                "label": "সমহার বৃদ্ধি বা হ্রাসের সূত্র",
                "note": r"সমহার বৃদ্ধির ক্ষেত্রে (জনসংখ্যা, উচ্চতা) $+$ চিহ্ন এবং সমহার হ্রাস বা অবচয়ের ক্ষেত্রে $-$ চিহ্ন ব্যবহার হয়।",
            },
        ],
        "exercises": {
            "6.1": {
                "title": "কষে দেখি ৬.১",
                "topic": "চক্রবৃদ্ধি সুদ (বার্ষিক, ষাণ্মাসিক, ত্রৈমাসিক, ভগ্নাংশ সময়, ভিন্ন হার), চক্রবৃদ্ধি ও সরল সুদের অন্তর এবং আসল, হার ও সময় নির্ণয় (সম্পূর্ণ ১–২৫)",
            },
            "6.2": {
                "title": "কষে দেখি ৬.২",
                "topic": "সমহার বৃদ্ধি ও হ্রাস (জনসংখ্যা, অবচয়, জনস্বাস্থ্য, সচেতনতা অভিযান) এবং সম্পূর্ণ অতিসংক্ষিপ্ত ও সংক্ষিপ্ত প্রশ্নাবলি (সম্পূর্ণ ১–১৭)",
            },
        },
        "questions": bn_questions,
    }

    # Self-audit: zero Bengali inside math delimiters in both EN and BN
    math_bn_errs = check_no_bengali_inside_math(en_data, "ch06.json") + check_no_bengali_inside_math(bn_data, "ch06.bn.json")
    if math_bn_errs:
        raise SystemExit("CRITICAL KATEX RULE VIOLATION:\n" + "\n".join(math_bn_errs))

    # Tier calibration summary
    all_en_qs = en_61 + en_62
    tier_counts: dict[str, int] = {}
    for q in all_en_qs:
        t = q["importance"]["tier"]
        tier_counts[t] = tier_counts.get(t, 0) + 1
    must_do_pct = 100.0 * tier_counts.get("Must-Do Board Classic", 0) / len(all_en_qs)

    EN_OUT.write_text(json.dumps(en_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    BN_OUT.write_text(json.dumps(bn_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(
        json.dumps(
            {
                "status": "OK",
                "enFile": str(EN_OUT),
                "bnFile": str(BN_OUT),
                "ex6_1_count": len(en_61),
                "ex6_2_count": len(en_62),
                "totalQuestions": len(all_en_qs),
                "diagrams": sum(1 for q in all_en_qs if "diagram" in q),
                "tierCounts": tier_counts,
                "mustDoPercent": round(must_do_pct, 1),
            },
            indent=2,
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
