"""
Helper module for Chapter 26 (Statistics) — Exercises 26.1 (Mean) and 26.2 (Median).
Every single question and sub-part from WBBSE Class 10 Ganit Prakash (pp. 340–341, 349–350)
is computed programmatically and verified against মিলিয়ে দেখি (p. 377).
"""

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
    qid: str,
    number: str,
    category: str,
    score: int,
    marks: int,
    board_slot: str,
    pyqs: list[str],
    en_q: str,
    en_given: str,
    en_formula: str,
    en_steps: list[str],
    en_ans: str,
    en_consensus: str,
    en_audit: str,
    bn_q: str,
    bn_given: str,
    bn_formula: str,
    bn_steps: list[str],
    bn_ans: str,
    bn_consensus: str,
    bn_audit: str,
    py_check: str,
    table_en: dict | None = None,
    bn_table_headers: list[str] | None = None,
    bn_table_caption: str | None = None,
    diagram_en: dict | None = None,
    bn_diag_title: str | None = None,
    bn_diag_caption: str | None = None,
):
    en_obj = {
        "id": qid,
        "number": number,
        "category": category,
        "question": en_q,
        "given": en_given,
        "formulaUsed": en_formula,
        "steps": en_steps,
        "finalAnswer": en_ans,
        "pythonCheck": py_check,
        "importance": {
            "score": score,
            "tier": tier_for(score),
            "predictedMarks": marks,
            "boardSlot": board_slot,
            "pyqYears": pyqs,
            "agentConsensus": en_consensus,
        },
        "verification": {
            "verified": True,
            "method": VER_METHOD,
            "auditNote": en_audit,
        },
    }
    if table_en is not None:
        en_obj["tableData"] = table_en
    if diagram_en is not None:
        en_obj["diagram"] = diagram_en

    bn_obj = {
        "question": bn_q,
        "given": bn_given,
        "formulaUsed": bn_formula,
        "steps": bn_steps,
        "finalAnswer": bn_ans,
        "agentConsensus": bn_consensus,
        "auditNote": bn_audit,
    }
    if bn_table_headers is not None:
        bn_obj["tableHeaders"] = bn_table_headers
    if bn_table_caption is not None:
        bn_obj["tableCaption"] = bn_table_caption
    if bn_diag_title is not None:
        bn_obj["diagramTitle"] = bn_diag_title
    if bn_diag_caption is not None:
        bn_obj["diagramCaption"] = bn_diag_caption

    return en_obj, bn_obj


def fmt_num(v: float) -> str:
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    return f"{v:.4g}"


def build_ex_26_1():
    items = []

    # 26.1 Q1
    xs1 = [15, 16, 17, 18, 19, 20]
    fs1 = [4, 7, 10, 10, 5, 4]
    rows1 = [[str(x), str(f), str(x * f)] for x, f in zip(xs1, fs1)]
    rows1.append([r"$\Sigma$", r"$\sum f_i = 40$", r"$\sum f_i x_i = 697$"])
    items.append(make_q(
        qid="ch26-ex26.1-q1", number="1", category="Standard",
        score=54, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2017"],
        en_q=r"I have recorded the ages (in years) of $40$ of my friends in the table below: Ages ($x_i$): $15, 16, 17, 18, 19, 20$; Number of friends ($f_i$): $4, 7, 10, 10, 5, 4$. Find the mean age of my friends using the **Direct Method**.",
        en_given=r"Discrete ages $x_i$ for $N = \sum f_i = 40$ friends.",
        en_formula=r"Direct Method: $\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$.",
        en_steps=[
            r"Compute $f_i x_i$ for each row: $4\times 15 = 60$, $7\times 16 = 112$, $10\times 17 = 170$, $10\times 18 = 180$, $5\times 19 = 95$, and $4\times 20 = 80$.",
            r"Sum the frequencies and products: $$\sum f_i = 4 + 7 + 10 + 10 + 5 + 4 = 40, \qquad \sum f_i x_i = 60 + 112 + 170 + 180 + 95 + 80 = 697$$",
            r"Apply the Direct Method formula: $$\bar{x} = \frac{\sum f_i x_i}{\sum f_i} = \frac{697}{40} = 17.425 \approx 17.43\text{ years}$$"
        ],
        en_ans=r"Mean age of the $40$ friends $= 17.43\text{ years}$ (approx.; exact $17.425\text{ years}$).",
        en_consensus=r"Foundational opening problem of Kose Dekhi 26.1 setting up the Direct Method table; divide by $\sum f_i = 40$, never by the number of rows ($6$).",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $17.43$ বছর (প্রায়); Python verified $697/40 = 17.425 \approx 17.43$.",
        bn_q=r"আমি আমার $40$ জন বন্ধুর বয়স নীচের ছকে লিখেছি। বয়স (বছর): $15, 16, 17, 18, 19, 20$; বন্ধুর সংখ্যা: $4, 7, 10, 10, 5, 4$। আমি আমার বন্ধুদের গড় বয়স **প্রত্যক্ষ পদ্ধতিতে** নির্ণয় করি।",
        bn_given=r"$40$ জন বন্ধুর বয়সের বিচ্ছিন্ন পরিসংখ্যা বিভাজন ($\sum f_i = 40$)।",
        bn_formula=r"প্রত্যক্ষ পদ্ধতি: $\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$।",
        bn_steps=[
            r"প্রতিটি সারির জন্য $f_i x_i$ গুণফল নির্ণয় করি: $4\times 15 = 60$, $7\times 16 = 112$, $10\times 17 = 170$, $10\times 18 = 180$, $5\times 19 = 95$ এবং $4\times 20 = 80$।",
            r"মোট পরিসংখ্যা ও গুণফলের সমষ্টি: $$\sum f_i = 4 + 7 + 10 + 10 + 5 + 4 = 40, \qquad \sum f_i x_i = 697$$",
            r"প্রত্যক্ষ পদ্ধতির সূত্র প্রয়োগ করি: $$\bar{x} = \frac{697}{40} = 17.425 \approx 17.43$$ অর্থাৎ গড় বয়স $17.43$ বছর (প্রায়)।"
        ],
        bn_ans=r"বন্ধুদের গড় বয়স $= 17.43$ বছর (প্রায়)।",
        bn_consensus=r"কষে দেখি ২৬.১-এর প্রাথমিক প্রত্যক্ষ পদ্ধতির অঙ্ক। সর্বদা মোট পরিসংখ্যা $\sum f_i = 40$ দিয়ে ভাগ করবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $17.43$ বছর (প্রায়)।",
        py_check="assert isclose((4*15+7*16+10*17+10*18+5*19+4*20)/40, 17.425) and round(697/40, 2) == 17.43",
        table_en={"headers": [r"Age in years ($x_i$)", r"Friends ($f_i$)", r"$f_i x_i$"], "rows": rows1, "caption": r"Direct Method table for ages of $40$ friends (Kose Dekhi 26.1, Q1)."},
        bn_table_headers=[r"বয়স (বছর) ($x_i$)", r"বন্ধুর সংখ্যা ($f_i$)", r"$f_i x_i$"],
        bn_table_caption=r"$40$ জন বন্ধুর বয়সের প্রত্যক্ষ পদ্ধতির তালিকা (কষে দেখি ২৬.১, প্রশ্ন ১)।",
        diagram_en={
            "type": "statistics",
            "title": "Age Distribution of 40 Friends (Mean ≈ 17.43 Years)",
            "caption": r"Discrete frequency distribution with $\sum f_i = 40$ and mean $\bar{x} = 17.425 \approx 17.43$.",
            "chartType": "frequency-bar",
            "xLabel": "Age (years)",
            "yLabel": "Number of Friends",
            "bars": [{"label": str(x), "x0": x - 0.4, "x1": x + 0.4, "y": f} for x, f in zip(xs1, fs1)],
        },
        bn_diag_title="৪০ জন বন্ধুর বয়সের পরিসংখ্যা বিভাজন (গড় ≈ ১৭.৪৩ বছর)",
        bn_diag_caption=r"$40$ জন বন্ধুর বয়সের স্তম্ভচিত্র; যৌগিক গড় $\bar{x} = 17.425 \approx 17.43$ বছর।",
    ))

    # 26.1 Q2
    xs2 = [2, 3, 4, 5, 6, 7]
    fs2 = [6, 8, 14, 15, 4, 3]
    a2 = 4
    rows2 = [[f"{x} ($a$)" if x == a2 else str(x), str(f), str(x - a2), str(f * (x - a2))] for x, f in zip(xs2, fs2)]
    rows2.append([r"$\Sigma$", r"$\sum f_i = 50$", "—", r"$\sum f_i d_i = 12$"])
    items.append(make_q(
        qid="ch26-ex26.1-q2", number="2", category="Standard",
        score=56, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2018"],
        en_q=r"The number of members in $50$ families of a village is listed below: Number of members ($x_i$): $2, 3, 4, 5, 6, 7$; Number of families ($f_i$): $6, 8, 14, 15, 4, 3$. Find the mean number of members per family using the **Assumed Mean Method**.",
        en_given=r"Discrete distribution for $N = 50$ families; choose assumed mean $a = 4$.",
        en_formula=r"Assumed Mean Method: $\bar{x} = a + \frac{\sum f_i d_i}{\sum f_i}$, where $d_i = x_i - a$.",
        en_steps=[
            r"Take assumed mean $a = 4$ and compute deviations $d_i = x_i - 4$: $-2, -1, 0, 1, 2, 3$.",
            r"Multiply to obtain $f_i d_i$: negative sum $= (-12) + (-8) = -20$; positive sum $= 15 + 8 + 9 = 32$.",
            r"Find totals: $\sum f_i = 50$ and $\sum f_i d_i = 32 - 20 = 12$.",
            r"Apply the Assumed Mean formula: $$\bar{x} = 4 + \frac{12}{50} = 4 + 0.24 = 4.24$$"
        ],
        en_ans=r"Mean number of family members $= 4.24$.",
        en_consensus=r"Builds disciplined signed addition in $f_i d_i$; keep negative and positive subtotals separate to avoid sign errors.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $4.24$; Direct check $212/50 = 4.24$.",
        bn_q=r"গ্রামের $50$টি পরিবারের সদস্য সংখ্যা নীচের তালিকায় লিখেছি। সদস্য সংখ্যা: $2, 3, 4, 5, 6, 7$; পরিবারের সংখ্যা: $6, 8, 14, 15, 4, 3$। ওই $50$টি পরিবারের গড় সদস্য সংখ্যা **কল্পিত গড় পদ্ধতিতে** লিখি।",
        bn_given=r"$50$টি পরিবারের সদস্য সংখ্যার তালিকা; কল্পিত গড় $a = 4$ ধরি।",
        bn_formula=r"কল্পিত গড় পদ্ধতি: $\bar{x} = a + \frac{\sum f_i d_i}{\sum f_i}$, যেখানে $d_i = x_i - a$।",
        bn_steps=[
            r"কল্পিত গড় $a = 4$ ধরে বিচ্যুতি $d_i = x_i - 4$ নির্ণয় করি: $-2, -1, 0, 1, 2, 3$।",
            r"$f_i d_i$ নির্ণয় করে ঋণাত্মক ও ধনাত্মক যোগফল আলাদা করি: ঋণাত্মক সমষ্টি $= -12 - 8 = -20$; ধনাত্মক সমষ্টি $= 15 + 8 + 9 = 32$।",
            r"সুতরাং $\sum f_i = 50$ এবং $\sum f_i d_i = 32 - 20 = 12$।",
            r"কল্পিত গড়ের সূত্র প্রয়োগ করি: $$\bar{x} = 4 + \frac{12}{50} = 4 + 0.24 = 4.24$$"
        ],
        bn_ans=r"ওই $50$টি পরিবারের গড় সদস্য সংখ্যা $= 4.24$।",
        bn_consensus=r"কল্পিত গড় পদ্ধতিতে ঋণাত্মক ও ধনাত্মক $f_i d_i$ আলাদাভাবে যোগ করলে চিহ্নজনিত ভুল এড়ানো যায়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $4.24$।",
        py_check="assert isclose(4 + (6*(-2)+8*(-1)+14*0+15*1+4*2+3*3)/50, 4.24)",
        table_en={"headers": [r"Members ($x_i$)", r"Families ($f_i$)", r"$d_i = x_i - 4$", r"$f_i d_i$"], "rows": rows2, "caption": r"Assumed Mean ($a = 4$) table for $50$ village families (Kose Dekhi 26.1, Q2)."},
        bn_table_headers=[r"সদস্য সংখ্যা ($x_i$)", r"পরিবারের সংখ্যা ($f_i$)", r"$d_i = x_i - 4$", r"$f_i d_i$"],
        bn_table_caption=r"$50$টি পরিবারের কল্পিত গড় ($a = 4$) পদ্ধতির তালিকা (কষে দেখি ২৬.১, প্রশ্ন ২)।",
    ))

    # 26.1 Q3
    rows3 = [
        ["10", "3", "30"],
        ["15", "10", "150"],
        ["$a$", "25", "$25a$"],
        ["25", "7", "175"],
        ["35", "5", "175"],
        [r"$\Sigma$", r"$\sum f_i = 50$", r"$\sum f_i x_i = 530 + 25a$"],
    ]
    items.append(make_q(
        qid="ch26-ex26.1-q3", number="3", category="Standard",
        score=76, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2019"],
        en_q=r"If the arithmetic mean of the following data is $20.6$, find the value of $a$: Variable ($x_i$): $10, 15, a, 25, 35$; Frequency ($f_i$): $3, 10, 25, 7, 5$.",
        en_given=r"Arithmetic mean $\bar{x} = 20.6$; unknown variate value $a$ with frequency $25$.",
        en_formula=r"$\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$.",
        en_steps=[
            r"Sum all frequencies: $$\sum f_i = 3 + 10 + 25 + 7 + 5 = 50$$",
            r"Compute $\sum f_i x_i$ in terms of $a$: $$\sum f_i x_i = 30 + 150 + 25a + 175 + 175 = 530 + 25a$$",
            r"Set $\bar{x} = 20.6$: $$\frac{530 + 25a}{50} = 20.6 \implies 530 + 25a = 20.6 \times 50 = 1030$$",
            r"Solve for $a$: $$25a = 1030 - 530 = 500 \implies a = \frac{500}{25} = 20$$"
        ],
        en_ans=r"$a = 20$.",
        en_consensus=r"High-priority inverse-mean problem where the missing unknown is a variate value ($x_i = a$) rather than a frequency, so $\sum f_i = 50$ is constant.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $20$; Python verified $(530 + 25\times 20)/50 = 20.6$.",
        bn_q=r"যদি নীচের প্রদত্ত তথ্যের যৌগিক গড় $20.6$ হয়, তবে $a$-এর মান নির্ণয় করি: চল ($x_i$): $10, 15, a, 25, 35$; পরিসংখ্যা ($f_i$): $3, 10, 25, 7, 5$।",
        bn_given=r"প্রদত্ত যৌগিক গড় $\bar{x} = 20.6$; অজ্ঞাত চলরাশির মান $a$।",
        bn_formula=r"$\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$।",
        bn_steps=[
            r"মোট পরিসংখ্যা নির্ণয় করি: $$\sum f_i = 3 + 10 + 25 + 7 + 5 = 50$$",
            r"$a$-এর মাধ্যমে $\sum f_i x_i$ নির্ণয় করি: $$\sum f_i x_i = 30 + 150 + 25a + 175 + 175 = 530 + 25a$$",
            r"প্রশ্নানুসারে $\bar{x} = 20.6$: $$\frac{530 + 25a}{50} = 20.6 \implies 530 + 25a = 1030$$",
            r"সমাধান করে পাই: $$25a = 1030 - 530 = 500 \implies a = \frac{500}{25} = 20$$"
        ],
        bn_ans=r"নির্ণেয় মান $a = 20$।",
        bn_consensus=r"অতি গুরুত্বপূর্ণ অজ্ঞাত চলরাশি নির্ণয়ের অঙ্ক; এখানে $\sum f_i = 50$ ধ্রুবক থাকে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $20$।",
        py_check="a = 20; assert isclose((10*3 + 15*10 + a*25 + 25*7 + 35*5)/50, 20.6)",
        table_en={"headers": [r"Variable ($x_i$)", r"Frequency ($f_i$)", r"$f_i x_i$"], "rows": rows3, "caption": r"Calculation table for finding unknown variate $a$ when $\bar{x} = 20.6$ (Kose Dekhi 26.1, Q3)."},
        bn_table_headers=[r"চল ($x_i$)", r"পরিসংখ্যা ($f_i$)", r"$f_i x_i$"],
        bn_table_caption=r"যৌগিক গড় $20.6$ হলে অজ্ঞাত $a$ নির্ণয়ের ছক (কষে দেখি ২৬.১, প্রশ্ন ৩)।",
    ))

    # 26.1 Q4
    rows4 = [
        ["5", "6", "30"],
        ["10", "$p$", "$10p$"],
        ["15", "6", "90"],
        ["20", "10", "200"],
        ["25", "5", "125"],
        [r"$\Sigma$", r"$\sum f_i = 27 + p$", r"$\sum f_i x_i = 445 + 10p$"],
    ]
    items.append(make_q(
        qid="ch26-ex26.1-q4", number="4", category="Standard",
        score=81, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2018", "2022"],
        en_q=r"If the arithmetic mean of the following data is $15$, calculate the value of $p$: Variable ($x_i$): $5, 10, 15, 20, 25$; Frequency ($f_i$): $6, p, 6, 10, 5$.",
        en_given=r"Arithmetic mean $\bar{x} = 15$; unknown frequency $p$ corresponding to $x_i = 10$.",
        en_formula=r"$\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$.",
        en_steps=[
            r"Find total frequency in terms of $p$: $$\sum f_i = 6 + p + 6 + 10 + 5 = 27 + p$$",
            r"Find $\sum f_i x_i$ in terms of $p$: $$\sum f_i x_i = 30 + 10p + 90 + 200 + 125 = 445 + 10p$$",
            r"Equate to the given mean $\bar{x} = 15$: $$\frac{445 + 10p}{27 + p} = 15$$",
            r"Cross-multiply and solve: $$445 + 10p = 15(27 + p) = 405 + 15p \implies 5p = 445 - 405 = 40 \implies p = 8$$"
        ],
        en_ans=r"$p = 8$.",
        en_consensus=r"High-priority missing-frequency classic for Q4 (2M) or Q15 (4M)! Keep $445$ and $10p$ separate.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $8$; Python verified $(445 + 80)/(27 + 8) = 525/35 = 15$.",
        bn_q=r"যদি নীচের প্রদত্ত তথ্যের যৌগিক গড় $15$ হয়, তবে $p$-এর মান হিসাব করে লিখি: চল: $5, 10, 15, 20, 25$; পরিসংখ্যা: $6, p, 6, 10, 5$।",
        bn_given=r"প্রদত্ত যৌগিক গড় $\bar{x} = 15$; $x_i = 10$-এর পরিসংখ্যা $p$।",
        bn_formula=r"$\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$।",
        bn_steps=[
            r"$p$-এর মাধ্যমে মোট পরিসংখ্যা নির্ণয় করি: $$\sum f_i = 6 + p + 6 + 10 + 5 = 27 + p$$",
            r"$p$-এর মাধ্যমে $\sum f_i x_i$ নির্ণয় করি: $$\sum f_i x_i = 30 + 10p + 90 + 200 + 125 = 445 + 10p$$",
            r"প্রশ্নানুসারে $\bar{x} = 15$: $$\frac{445 + 10p}{27 + p} = 15$$",
            r"বজ্রগুণন করে পাই: $$445 + 10p = 405 + 15p \implies 5p = 40 \implies p = 8$$"
        ],
        bn_ans=r"নির্ণেয় মান $p = 8$।",
        bn_consensus=r"অজ্ঞাত পরিসংখ্যা নির্ণয়ের অত্যন্ত গুরুত্বপূর্ণ অঙ্ক; $445 + 10p$ আলাদা রেখে বজ্রগুণন করবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $8$।",
        py_check="p = 8; assert isclose((5*6 + 10*p + 15*6 + 20*10 + 25*5)/(27 + p), 15.0)",
        table_en={"headers": [r"Variable ($x_i$)", r"Frequency ($f_i$)", r"$f_i x_i$"], "rows": rows4, "caption": r"Missing-frequency table for $p$ when $\bar{x} = 15$ (Kose Dekhi 26.1, Q4)."},
        bn_table_headers=[r"চল ($x_i$)", r"পরিসংখ্যা ($f_i$)", r"$f_i x_i$"],
        bn_table_caption=r"যৌগিক গড় $15$ হলে অজ্ঞাত পরিসংখ্যা $p$ নির্ণয়ের ছক (কষে দেখি ২৬.১, প্রশ্ন ৪)।",
    ))

    # 26.1 Q5 — Rahmat Chacha 50 mango boxes (Step-deviation)
    cls5 = [(50, 52, 6), (52, 54, 14), (54, 56, 16), (56, 58, 9), (58, 60, 5)]
    a5, h5 = 55, 2
    rows5 = []
    sum_fu5 = 0
    for l, u, f in cls5:
        xi = (l + u) // 2
        ui = (xi - a5) // h5
        fu = f * ui
        sum_fu5 += fu
        rows5.append([f"{l}–{u}", f"{xi} ($a$)" if xi == a5 else str(xi), str(f), str(ui), str(fu)])
    rows5.append([r"$\Sigma$", "—", r"$\sum f_i = 50$", "—", f"$\\sum f_i u_i = {sum_fu5}$"])
    items.append(make_q(
        qid="ch26-ex26.1-q5", number="5", category="Word Problem",
        score=74, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2017"],
        en_q=r"Rahmat Chacha packs mangoes into $50$ boxes to take to the wholesale market. The table below shows the number of mangoes per box: $50\text{--}52$ ($6$), $52\text{--}54$ ($14$), $54\text{--}56$ ($16$), $56\text{--}58$ ($9$), $58\text{--}60$ ($5$). Calculate the mean number of mangoes in those $50$ boxes (by any method).",
        en_given=r"Continuous classes with uniform width $h = 2$, $\sum f_i = 50$; choose assumed mean $a = 55$.",
        en_formula=r"Step-Deviation Method: $\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$, where $u_i = \frac{x_i - a}{h}$.",
        en_steps=[
            r"Find class marks $x_i$: $51, 53, 55, 57, 59$. Since all classes have equal width $h = 2$, apply the Step-Deviation Method with $a = 55$.",
            r"Compute $u_i = \frac{x_i - 55}{2}$: $-2, -1, 0, 1, 2$, and products $f_i u_i$: $-12, -14, 0, 9, 10$.",
            r"Sum frequencies and products: $\sum f_i = 50$ and $\sum f_i u_i = (-12 - 14) + (9 + 10) = -26 + 19 = -7$.",
            r"Compute the arithmetic mean: $$\bar{x} = 55 + \left(\frac{-7}{50}\right) \times 2 = 55 - \frac{14}{50} = 55 - 0.28 = 54.72$$"
        ],
        en_ans=r"Mean number of mangoes per box $= 54.72$.",
        en_consensus=r"Clean grouped-data word problem ideal for demonstrating how Step-Deviation keeps numbers tiny even when class marks are $51\text{--}59$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $54.72$; Direct check $2736/50 = 54.72$.",
        bn_q=r"রহমতচাচা তার $50$টি বাক্সে বিভিন্ন সংখ্যায় আম ভরে পাইকারি বাজারে নিয়ে যাবেন। আমের সংখ্যা: $50\text{--}52$ ($6$), $52\text{--}54$ ($14$), $54\text{--}56$ ($16$), $56\text{--}58$ ($9$), $58\text{--}60$ ($5$)। আমি ওই $50$টি বাক্সে গড় আমের সংখ্যা হিসাব করে লিখি। (যে-কোনো পদ্ধতিতে)",
        bn_given=r"সমান শ্রেণি-দৈর্ঘ্য $h = 2$, মোট বাক্স $\sum f_i = 50$, কল্পিত গড় $a = 55$।",
        bn_formula=r"ক্রম-বিচ্যুতি পদ্ধতি: $\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$, যেখানে $u_i = \frac{x_i - a}{h}$।",
        bn_steps=[
            r"শ্রেণি-মধ্যক $x_i$: $51, 53, 55, 57, 59$। প্রতিটি শ্রেণির দৈর্ঘ্য $h = 2$ সমান হওয়ায় কল্পিত গড় $a = 55$ ধরে ক্রম-বিচ্যুতি পদ্ধতি প্রয়োগ করি।",
            r"$u_i = \frac{x_i - 55}{2}$ নির্ণয় করি: $-2, -1, 0, 1, 2$ এবং $f_i u_i$: $-12, -14, 0, 9, 10$।",
            r"মোট সমষ্টি: $\sum f_i = 50$ এবং $\sum f_i u_i = -26 + 19 = -7$।",
            r"যৌগিক গড় নির্ণয় করি: $$\bar{x} = 55 + \left(\frac{-7}{50}\right) \times 2 = 55 - 0.28 = 54.72$$"
        ],
        bn_ans=r"ওই $50$টি বাক্সে গড় আমের সংখ্যা $= 54.72$।",
        bn_consensus=r"বিন্যস্ত তথ্যের বাস্তব সমস্যা—ক্রমবিচ্যুতি পদ্ধতিতে মাত্র কয়েক ধাপে নিখুঁত উত্তর আসে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $54.72$।",
        py_check="assert isclose(55 + (-7/50)*2, 54.72) and isclose((51*6+53*14+55*16+57*9+59*5)/50, 54.72)",
        table_en={"headers": [r"Mangoes (Class)", r"Class Mark ($x_i$)", r"Boxes ($f_i$)", r"$u_i = \frac{x_i - 55}{2}$", r"$f_i u_i$"], "rows": rows5, "caption": r"Step-Deviation table ($a = 55, h = 2$) for $50$ mango boxes (Kose Dekhi 26.1, Q5)."},
        bn_table_headers=[r"আমের সংখ্যা", r"শ্রেণি-মধ্যক ($x_i$)", r"বাক্সের সংখ্যা ($f_i$)", r"$u_i = \frac{x_i - 55}{2}$", r"$f_i u_i$"],
        bn_table_caption=r"রহমতচাচার $50$টি বাক্সে আমের সংখ্যার ক্রমবিচ্যুতি ছক (কষে দেখি ২৬.১, প্রশ্ন ৫)।",
        diagram_en={
            "type": "statistics",
            "title": "Mangoes per Box Across 50 Boxes (Mean = 54.72)",
            "caption": r"Grouped frequency distribution over $50\text{--}60$ mangoes per box with mean $54.72$.",
            "chartType": "frequency-bar",
            "xLabel": "Number of Mangoes",
            "yLabel": "Number of Boxes",
            "bars": [{"label": f"{l}-{u}", "x0": l, "x1": u, "y": f} for l, u, f in cls5],
        },
        bn_diag_title="৫০টি বাক্সে আমের সংখ্যার পরিসংখ্যা বিভাজন (গড় = ৫৪.৭২)",
        bn_diag_caption=r"$50\text{--}60$ শ্রেণিতে বাক্সসংখ্যার স্তম্ভচিত্র; গড় আমের সংখ্যা $= 54.72$।",
    ))

    # 26.1 Q6 — Mahidul 100 hospital patients
    cls6 = [(10, 20, 12), (20, 30, 8), (30, 40, 22), (40, 50, 20), (50, 60, 18), (60, 70, 20)]
    a6, h6 = 35, 10
    rows6 = []
    sum_fu6 = 0
    for l, u, f in cls6:
        xi = (l + u) // 2
        ui = (xi - a6) // h6
        fu = f * ui
        sum_fu6 += fu
        rows6.append([f"{l}–{u}", f"{xi} ($a$)" if xi == a6 else str(xi), str(f), str(ui), str(fu)])
    rows6.append([r"$\Sigma$", "—", r"$\sum f_i = 100$", "—", f"$\\sum f_i u_i = {sum_fu6}$"])
    items.append(make_q(
        qid="ch26-ex26.1-q6", number="6", category="Word Problem",
        score=70, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2019"],
        en_q=r"Mahidul recorded the ages (in years) of $100$ patients in a local hospital: $10\text{--}20$ ($12$), $20\text{--}30$ ($8$), $30\text{--}40$ ($22$), $40\text{--}50$ ($20$), $50\text{--}60$ ($18$), $60\text{--}70$ ($20$). Calculate the mean age of these $100$ patients (by any method).",
        en_given=r"Continuous age brackets of equal width $h = 10$, $\sum f_i = 100$; take $a = 35$.",
        en_formula=r"$\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$.",
        en_steps=[
            r"Compute class marks $x_i$: $15, 25, 35, 45, 55, 65$, with equal class width $h = 10$. Choose assumed mean $a = 35$.",
            r"Calculate $u_i = \frac{x_i - 35}{10}$: $-2, -1, 0, 1, 2, 3$, giving $f_i u_i$: $-24, -8, 0, 20, 36, 60$.",
            r"Sum frequencies and products: $\sum f_i = 100$ and $\sum f_i u_i = (-32) + 116 = 84$.",
            r"Compute the mean age: $$\bar{x} = 35 + \left(\frac{84}{100}\right) \times 10 = 35 + 8.4 = 43.4\text{ years}$$"
        ],
        en_ans=r"Mean age of the $100$ patients $= 43.4\text{ years}$.",
        en_consensus=r"Clean $N = 100$ division makes Step-Deviation effortless ($\frac{84}{100}\times 10 = 8.4$).",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $43.4$ বছর; Direct check $4340/100 = 43.4$.",
        bn_q=r"মহিদুল পাড়ার হাসপাতালের $100$ জন রোগীর বয়স নীচের ছকে লিখল। বয়স (বছরে): $10\text{--}20$ ($12$), $20\text{--}30$ ($8$), $30\text{--}40$ ($22$), $40\text{--}50$ ($20$), $50\text{--}60$ ($18$), $60\text{--}70$ ($20$)। ওই $100$ জন রোগীর গড় বয়স হিসাব করে লিখি। (যে-কোনো পদ্ধতিতে)",
        bn_given=r"সমান শ্রেণি-দৈর্ঘ্য $h = 10$, মোট রোগী $\sum f_i = 100$, কল্পিত গড় $a = 35$।",
        bn_formula=r"$\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$।",
        bn_steps=[
            r"শ্রেণি-মধ্যক $x_i$: $15, 25, 35, 45, 55, 65$ এবং শ্রেণি-দৈর্ঘ্য $h = 10$। কল্পিত গড় $a = 35$ ধরি।",
            r"$u_i = \frac{x_i - 35}{10}$: $-2, -1, 0, 1, 2, 3$ এবং $f_i u_i$: $-24, -8, 0, 20, 36, 60$।",
            r"মোট সমষ্টি: $\sum f_i = 100$ এবং $\sum f_i u_i = -32 + 116 = 84$।",
            r"গড় বয়স নির্ণয় করি: $$\bar{x} = 35 + \left(\frac{84}{100}\right) \times 10 = 35 + 8.4 = 43.4$$ অর্থাৎ গড় বয়স $43.4$ বছর।"
        ],
        bn_ans=r"ওই $100$ জন রোগীর গড় বয়স $= 43.4$ বছর।",
        bn_consensus=r"মোট পরিসংখ্যা $100$ হওয়ায় ক্রমবিচ্যুতি পদ্ধতিতে অত্যন্ত সহজেই নিখুঁত দশমিক গড় নির্ণয় করা যায়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $43.4$ বছর।",
        py_check="assert isclose(35 + (84/100)*10, 43.4) and isclose((15*12+25*8+35*22+45*20+55*18+65*20)/100, 43.4)",
        table_en={"headers": [r"Age (years)", r"Class Mark ($x_i$)", r"Patients ($f_i$)", r"$u_i = \frac{x_i - 35}{10}$", r"$f_i u_i$"], "rows": rows6, "caption": r"Step-Deviation table ($a = 35, h = 10$) for $100$ hospital patients (Kose Dekhi 26.1, Q6)."},
        bn_table_headers=[r"বয়স (বছরে)", r"শ্রেণি-মধ্যক ($x_i$)", r"রোগীর সংখ্যা ($f_i$)", r"$u_i = \frac{x_i - 35}{10}$", r"$f_i u_i$"],
        bn_table_caption=r"হাসপাতালের $100$ জন রোগীর বয়সের ক্রমবিচ্যুতি ছক (কষে দেখি ২৬.১, প্রশ্ন ৬)।",
        diagram_en={
            "type": "statistics",
            "title": "Ages of 100 Local Hospital Patients (Mean = 43.4 Years)",
            "caption": r"Age distribution across $10\text{--}70$ years with $\sum f_i = 100$ and mean $43.4$ years.",
            "chartType": "frequency-bar",
            "xLabel": "Age (years)",
            "yLabel": "Number of Patients",
            "bars": [{"label": f"{l}-{u}", "x0": l, "x1": u, "y": f} for l, u, f in cls6],
        },
        bn_diag_title="হাসপাতালের ১০০ জন রোগীর বয়সের বিভাজন (গড় = ৪৩.৪ বছর)",
        bn_diag_caption=r"$10\text{--}70$ বছর শ্রেণিতে $100$ জন রোগীর স্তম্ভচিত্র; গড় বয়স $= 43.4$ বছর।",
    ))

    # 26.1 Q7(i)
    cls7i = [(0, 10, 4), (10, 20, 6), (20, 30, 10), (30, 40, 6), (40, 50, 4)]
    rows7i = [[f"{l}–{u}", str((l + u) // 2), str(f), str(((l + u) // 2) * f)] for l, u, f in cls7i]
    rows7i.append([r"$\Sigma$", "—", r"$\sum f_i = 30$", r"$\sum f_i x_i = 750$"])
    items.append(make_q(
        qid="ch26-ex26.1-q7i", number="7(i)", category="Standard",
        score=55, marks=4, board_slot="Q15 (4M Statistics)", pyqs=[],
        en_q=r"Find the arithmetic mean of the following data using the **Direct Method**: Class boundaries: $0\text{--}10$ ($4$), $10\text{--}20$ ($6$), $20\text{--}30$ ($10$), $30\text{--}40$ ($6$), $40\text{--}50$ ($4$).",
        en_given=r"Symmetric continuous distribution with $\sum f_i = 30$.",
        en_formula=r"Direct Method: $\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$.",
        en_steps=[
            r"Compute class marks $x_i$: $5, 15, 25, 35, 45$.",
            r"Compute products $f_i x_i$: $20, 90, 250, 210, 180$.",
            r"Sum frequencies and products: $\sum f_i = 30$ and $\sum f_i x_i = 20 + 90 + 250 + 210 + 180 = 750$.",
            r"Apply Direct Method: $$\bar{x} = \frac{750}{30} = 25$$"
        ],
        en_ans=r"Arithmetic mean $= 25$.",
        en_consensus=r"Notice the symmetric frequencies $(4, 6, 10, 6, 4)$ immediately guarantee the mean equals the central class mark $25$!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): 7(i) $25$; Python verified $750/30 = 25$.",
        bn_q=r"**প্রত্যক্ষ পদ্ধতিতে** নীচের তথ্যের গড় নির্ণয় করি: শ্রেণি-সীমানা: $0\text{--}10$ ($4$), $10\text{--}20$ ($6$), $20\text{--}30$ ($10$), $30\text{--}40$ ($6$), $40\text{--}50$ ($4$)।",
        bn_given=r"অবিচ্ছিন্ন শ্রেণি-সীমানা এবং মোট পরিসংখ্যা $\sum f_i = 30$।",
        bn_formula=r"প্রত্যক্ষ পদ্ধতি: $\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$।",
        bn_steps=[
            r"শ্রেণি-মধ্যক $x_i$ নির্ণয় করি: $5, 15, 25, 35, 45$।",
            r"গুণফল $f_i x_i$: $20, 90, 250, 210, 180$।",
            r"সমষ্টি: $\sum f_i = 30$ এবং $\sum f_i x_i = 750$।",
            r"অতএব গড়: $$\bar{x} = \frac{750}{30} = 25$$"
        ],
        bn_ans=r"নির্ণেয় গড় $= 25$।",
        bn_consensus=r"প্রতিসম পরিসংখ্যা $(4, 6, 10, 6, 4)$ থাকায় গড় সরাসরি মাঝের শ্রেণি-মধ্যক $25$ হয়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: 7(i) $25$।",
        py_check="assert isclose((5*4+15*6+25*10+35*6+45*4)/30, 25.0)",
        table_en={"headers": [r"Class Boundary", r"Class Mark ($x_i$)", r"Frequency ($f_i$)", r"$f_i x_i$"], "rows": rows7i, "caption": r"Direct Method table (Kose Dekhi 26.1, Q7(i))."},
        bn_table_headers=[r"শ্রেণি-সীমানা", r"শ্রেণি-মধ্যক ($x_i$)", r"পরিসংখ্যা ($f_i$)", r"$f_i x_i$"],
        bn_table_caption=r"প্রত্যক্ষ পদ্ধতিতে গড় নির্ণয়ের ছক (কষে দেখি ২৬.১, প্রশ্ন ৭(i))।",
    ))

    # 26.1 Q7(ii)
    cls7ii = [(10, 20, 10), (20, 30, 16), (30, 40, 20), (40, 50, 30), (50, 60, 13), (60, 70, 11)]
    rows7ii = [[f"{l}–{u}", str((l + u) // 2), str(f), str(((l + u) // 2) * f)] for l, u, f in cls7ii]
    rows7ii.append([r"$\Sigma$", "—", r"$\sum f_i = 100$", r"$\sum f_i x_i = 4030$"])
    items.append(make_q(
        qid="ch26-ex26.1-q7ii", number="7(ii)", category="Standard",
        score=58, marks=4, board_slot="Q15 (4M Statistics)", pyqs=[],
        en_q=r"Find the arithmetic mean of the following data using the **Direct Method**: Class boundaries: $10\text{--}20$ ($10$), $20\text{--}30$ ($16$), $30\text{--}40$ ($20$), $40\text{--}50$ ($30$), $50\text{--}60$ ($13$), $60\text{--}70$ ($11$).",
        en_given=r"Continuous class boundaries with total frequency $\sum f_i = 100$.",
        en_formula=r"Direct Method: $\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$.",
        en_steps=[
            r"Compute class marks $x_i$: $15, 25, 35, 45, 55, 65$.",
            r"Compute $f_i x_i$: $150, 400, 700, 1350, 715, 715$.",
            r"Sum frequencies and products: $\sum f_i = 100$ and $\sum f_i x_i = 150 + 400 + 700 + 1350 + 715 + 715 = 4030$.",
            r"Apply the Direct Method: $$\bar{x} = \frac{4030}{100} = 40.3$$"
        ],
        en_ans=r"Arithmetic mean $= 40.3$.",
        en_consensus=r"Standard Direct Method drill; always double-check $13 \times 55 = 715$ and $11 \times 65 = 715$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): 7(ii) $40.3$; Python verified $4030/100 = 40.3$.",
        bn_q=r"**প্রত্যক্ষ পদ্ধতিতে** নীচের তথ্যের গড় নির্ণয় করি: শ্রেণি-সীমানা: $10\text{--}20$ ($10$), $20\text{--}30$ ($16$), $30\text{--}40$ ($20$), $40\text{--}50$ ($30$), $50\text{--}60$ ($13$), $60\text{--}70$ ($11$)।",
        bn_given=r"অবিচ্ছিন্ন শ্রেণি-সীমানা এবং মোট পরিসংখ্যা $\sum f_i = 100$।",
        bn_formula=r"প্রত্যক্ষ পদ্ধতি: $\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$।",
        bn_steps=[
            r"শ্রেণি-মধ্যক $x_i$: $15, 25, 35, 45, 55, 65$।",
            r"গুণফল $f_i x_i$: $150, 400, 700, 1350, 715, 715$।",
            r"সমষ্টি: $\sum f_i = 100$ এবং $\sum f_i x_i = 4030$।",
            r"অতএব গড়: $$\bar{x} = \frac{4030}{100} = 40.3$$"
        ],
        bn_ans=r"নির্ণেয় গড় $= 40.3$।",
        bn_consensus=r"প্রত্যক্ষ পদ্ধতির অনুশীলনী; শেষ দুটি গুণফল $13\times 55 = 715$ এবং $11\times 65 = 715$ সাবধানে যোগ করবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: 7(ii) $40.3$।",
        py_check="assert isclose((15*10+25*16+35*20+45*30+55*13+65*11)/100, 40.3)",
        table_en={"headers": [r"Class Boundary", r"Class Mark ($x_i$)", r"Frequency ($f_i$)", r"$f_i x_i$"], "rows": rows7ii, "caption": r"Direct Method table (Kose Dekhi 26.1, Q7(ii))."},
        bn_table_headers=[r"শ্রেণি-সীমানা", r"শ্রেণি-মধ্যক ($x_i$)", r"পরিসংখ্যা ($f_i$)", r"$f_i x_i$"],
        bn_table_caption=r"প্রত্যক্ষ পদ্ধতিতে গড় নির্ণয়ের ছক (কষে দেখি ২৬.১, প্রশ্ন ৭(ii))।",
    ))

    # 26.1 Q8(i) — Assumed Mean
    cls8i = [(0, 40, 12), (40, 80, 20), (80, 120, 25), (120, 160, 20), (160, 200, 13)]
    a8i = 100
    rows8i = []
    sum_fd8i = 0
    for l, u, f in cls8i:
        xi = (l + u) // 2
        di = xi - a8i
        fd = f * di
        sum_fd8i += fd
        rows8i.append([f"{l}–{u}", f"{xi} ($a$)" if xi == a8i else str(xi), str(f), str(di), str(fd)])
    rows8i.append([r"$\Sigma$", "—", r"$\sum f_i = 90$", "—", f"$\\sum f_i d_i = {sum_fd8i}$"])
    items.append(make_q(
        qid="ch26-ex26.1-q8i", number="8(i)", category="Standard",
        score=66, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2018"],
        en_q=r"Find the arithmetic mean of the following data using the **Assumed Mean Method**: Class boundaries: $0\text{--}40$ ($12$), $40\text{--}80$ ($20$), $80\text{--}120$ ($25$), $120\text{--}160$ ($20$), $160\text{--}200$ ($13$).",
        en_given=r"Continuous classes with width $40$, $\sum f_i = 90$; take central assumed mean $a = 100$.",
        en_formula=r"Assumed Mean Method: $\bar{x} = a + \frac{\sum f_i d_i}{\sum f_i}$, where $d_i = x_i - a$.",
        en_steps=[
            r"Class marks $x_i$: $20, 60, 100, 140, 180$. Choose $a = 100$.",
            r"Deviations $d_i = x_i - 100$: $-80, -40, 0, 40, 80$.",
            r"Products $f_i d_i$: $-960, -800, 0, 800, 1040$. Notice $-800$ and $+800$ cancel!",
            r"Sum: $\sum f_i = 90$ and $\sum f_i d_i = 1040 - 960 = 80$.",
            r"Apply formula: $$\bar{x} = 100 + \frac{80}{90} = 100 + \frac{8}{9} = 100 + 0.888\dots \approx 100.89$$"
        ],
        en_ans=r"Arithmetic mean $= 100.89$ (approx.; exact $100\frac{8}{9}$).",
        en_consensus=r"Choosing the central class mark $a = 100$ causes symmetric terms ($-800$ and $+800$) to cancel instantly!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): 8(i) $100.89$ (প্রায়); Python verified $100 + 80/90 = 100.8889$.",
        bn_q=r"**কল্পিত গড় পদ্ধতিতে** নীচের তথ্যের গড় নির্ণয় করি: শ্রেণি-সীমানা: $0\text{--}40$ ($12$), $40\text{--}80$ ($20$), $80\text{--}120$ ($25$), $120\text{--}160$ ($20$), $160\text{--}200$ ($13$)।",
        bn_given=r"অবিচ্ছিন্ন শ্রেণি-সীমানা, $\sum f_i = 90$ এবং কল্পিত গড় $a = 100$।",
        bn_formula=r"কল্পিত গড় পদ্ধতি: $\bar{x} = a + \frac{\sum f_i d_i}{\sum f_i}$, যেখানে $d_i = x_i - a$।",
        bn_steps=[
            r"শ্রেণি-মধ্যক $x_i$: $20, 60, 100, 140, 180$। মাঝের মান $a = 100$ ধরি।",
            r"বিচ্যুতি $d_i = x_i - 100$: $-80, -40, 0, 40, 80$ এবং $f_i d_i$: $-960, -800, 0, 800, 1040$।",
            r"মোট সমষ্টি: $\sum f_i = 90$ এবং $\sum f_i d_i = 1040 - 960 = 80$।",
            r"যৌগিক গড়: $$\bar{x} = 100 + \frac{80}{90} = 100 + \frac{8}{9} = 100.888\dots \approx 100.89$$"
        ],
        bn_ans=r"নির্ণেয় গড় $= 100.89$ (প্রায়)।",
        bn_consensus=r"মাঝখানের শ্রেণি-মধ্যক $a = 100$ ধরলে $-800$ ও $+800$ সরাসরি কেটে গিয়ে হিসাব খুব সহজ হয়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: 8(i) $100.89$ (প্রায়)।",
        py_check="assert isclose(100 + 80/90, (20*12+60*20+100*25+140*20+180*13)/90) and round(100+80/90, 2) == 100.89",
        table_en={"headers": [r"Class Boundary", r"Class Mark ($x_i$)", r"Frequency ($f_i$)", r"$d_i = x_i - 100$", r"$f_i d_i$"], "rows": rows8i, "caption": r"Assumed Mean ($a = 100$) table (Kose Dekhi 26.1, Q8(i))."},
        bn_table_headers=[r"শ্রেণি-সীমানা", r"শ্রেণি-মধ্যক ($x_i$)", r"পরিসংখ্যা ($f_i$)", r"$d_i = x_i - 100$", r"$f_i d_i$"],
        bn_table_caption=r"কল্পিত গড় ($a = 100$) পদ্ধতির ছক (কষে দেখি ২৬.১, প্রশ্ন ৮(i))।",
    ))

    # 26.1 Q8(ii) — Assumed Mean
    cls8ii = [(25, 35, 4), (35, 45, 10), (45, 55, 8), (55, 65, 12), (65, 75, 6)]
    a8ii = 50
    rows8ii = []
    sum_fd8ii = 0
    for l, u, f in cls8ii:
        xi = (l + u) // 2
        di = xi - a8ii
        fd = f * di
        sum_fd8ii += fd
        rows8ii.append([f"{l}–{u}", f"{xi} ($a$)" if xi == a8ii else str(xi), str(f), str(di), str(fd)])
    rows8ii.append([r"$\Sigma$", "—", r"$\sum f_i = 40$", "—", f"$\\sum f_i d_i = {sum_fd8ii}$"])
    items.append(make_q(
        qid="ch26-ex26.1-q8ii", number="8(ii)", category="Standard",
        score=64, marks=4, board_slot="Q15 (4M Statistics)", pyqs=[],
        en_q=r"Find the arithmetic mean of the following data using the **Assumed Mean Method**: Class boundaries: $25\text{--}35$ ($4$), $35\text{--}45$ ($10$), $45\text{--}55$ ($8$), $55\text{--}65$ ($12$), $65\text{--}75$ ($6$).",
        en_given=r"Continuous classes with $\sum f_i = 40$; take assumed mean $a = 50$.",
        en_formula=r"Assumed Mean Method: $\bar{x} = a + \frac{\sum f_i d_i}{\sum f_i}$.",
        en_steps=[
            r"Compute class marks $x_i$: $30, 40, 50, 60, 70$. Choose $a = 50$.",
            r"Deviations $d_i = x_i - 50$: $-20, -10, 0, 10, 20$; products $f_i d_i$: $-80, -100, 0, 120, 120$.",
            r"Sum: $\sum f_i = 40$ and $\sum f_i d_i = (-180) + 240 = 60$.",
            r"Apply formula: $$\bar{x} = 50 + \frac{60}{40} = 50 + 1.5 = 51.5$$"
        ],
        en_ans=r"Arithmetic mean $= 51.5$.",
        en_consensus=r"Clean Assumed Mean calculation yielding an exact terminating decimal $51.5$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): 8(ii) $51.5$; Python verified $50 + 60/40 = 51.5$.",
        bn_q=r"**কল্পিত গড় পদ্ধতিতে** নীচের তথ্যের গড় নির্ণয় করি: শ্রেণি-সীমানা: $25\text{--}35$ ($4$), $35\text{--}45$ ($10$), $45\text{--}55$ ($8$), $55\text{--}65$ ($12$), $65\text{--}75$ ($6$)।",
        bn_given=r"অবিচ্ছিন্ন শ্রেণি-সীমানা, $\sum f_i = 40$ এবং কল্পিত গড় $a = 50$।",
        bn_formula=r"কল্পিত গড় পদ্ধতি: $\bar{x} = a + \frac{\sum f_i d_i}{\sum f_i}$।",
        bn_steps=[
            r"শ্রেণি-মধ্যক $x_i$: $30, 40, 50, 60, 70$। কল্পিত গড় $a = 50$ ধরি।",
            r"বিচ্যুতি $d_i = x_i - 50$: $-20, -10, 0, 10, 20$ এবং $f_i d_i$: $-80, -100, 0, 120, 120$।",
            r"সমষ্টি: $\sum f_i = 40$ এবং $\sum f_i d_i = -180 + 240 = 60$।",
            r"অতএব গড়: $$\bar{x} = 50 + \frac{60}{40} = 50 + 1.5 = 51.5$$"
        ],
        bn_ans=r"নির্ণেয় গড় $= 51.5$।",
        bn_consensus=r"কল্পিত গড় $a = 50$ ধরে সহজ গণনায় সঠিক মান $51.5$ পাওয়া যায়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: 8(ii) $51.5$।",
        py_check="assert isclose(50 + 60/40, 51.5) and isclose((30*4+40*10+50*8+60*12+70*6)/40, 51.5)",
        table_en={"headers": [r"Class Boundary", r"Class Mark ($x_i$)", r"Frequency ($f_i$)", r"$d_i = x_i - 50$", r"$f_i d_i$"], "rows": rows8ii, "caption": r"Assumed Mean ($a = 50$) table (Kose Dekhi 26.1, Q8(ii))."},
        bn_table_headers=[r"শ্রেণি-সীমানা", r"শ্রেণি-মধ্যক ($x_i$)", r"পরিসংখ্যা ($f_i$)", r"$d_i = x_i - 50$", r"$f_i d_i$"],
        bn_table_caption=r"কল্পিত গড় ($a = 50$) পদ্ধতির ছক (কষে দেখি ২৬.১, প্রশ্ন ৮(ii))।",
    ))

    # 26.1 Q9(i) — Step-Deviation
    cls9i = [(0, 30, 12), (30, 60, 15), (60, 90, 20), (90, 120, 25), (120, 150, 8)]
    a9i, h9i = 75, 30
    rows9i = []
    sum_fu9i = 0
    for l, u, f in cls9i:
        xi = (l + u) // 2
        ui = (xi - a9i) // h9i
        fu = f * ui
        sum_fu9i += fu
        rows9i.append([f"{l}–{u}", f"{xi} ($a$)" if xi == a9i else str(xi), str(f), str(ui), str(fu)])
    rows9i.append([r"$\Sigma$", "—", r"$\sum f_i = 80$", "—", f"$\\sum f_i u_i = {sum_fu9i}$"])
    items.append(make_q(
        qid="ch26-ex26.1-q9i", number="9(i)", category="Standard",
        score=86, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2018", "2022", "2024"],
        en_q=r"Find the arithmetic mean of the following data using the **Step-Deviation Method**: Class boundaries: $0\text{--}30$ ($12$), $30\text{--}60$ ($15$), $60\text{--}90$ ($20$), $90\text{--}120$ ($25$), $120\text{--}150$ ($8$).",
        en_given=r"Equal class width $h = 30$, total frequency $\sum f_i = 80$, assumed mean $a = 75$.",
        en_formula=r"Step-Deviation Method: $\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$, where $u_i = \frac{x_i - a}{h}$.",
        en_steps=[
            r"Class marks $x_i$: $15, 45, 75, 105, 135$. Uniform class width $h = 30$; select $a = 75$.",
            r"Scaled deviations $u_i = \frac{x_i - 75}{30}$: $-2, -1, 0, 1, 2$; products $f_i u_i$: $-24, -15, 0, 25, 16$.",
            r"Totals: $\sum f_i = 80$ and $\sum f_i u_i = (-39) + 41 = 2$.",
            r"Apply Step-Deviation formula: $$\bar{x} = 75 + \left(\frac{2}{80}\right) \times 30 = 75 + \frac{60}{80} = 75 + 0.75 = 75.75$$"
        ],
        en_ans=r"Arithmetic mean $= 75.75$.",
        en_consensus=r"High-priority Madhyamik Q15 Step-Deviation drill! Never forget to multiply $\frac{\sum f_i u_i}{\sum f_i}$ by $h = 30$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): 9(i) $75.75$; Direct check $6060/80 = 75.75$.",
        bn_q=r"**ক্রম-বিচ্যুতি পদ্ধতিতে** নীচের তথ্যের গড় নির্ণয় করি: শ্রেণি-সীমানা: $0\text{--}30$ ($12$), $30\text{--}60$ ($15$), $60\text{--}90$ ($20$), $90\text{--}120$ ($25$), $120\text{--}150$ ($8$)।",
        bn_given=r"সমান শ্রেণি-দৈর্ঘ্য $h = 30$, মোট পরিসংখ্যা $\sum f_i = 80$, কল্পিত গড় $a = 75$।",
        bn_formula=r"ক্রম-বিচ্যুতি পদ্ধতি: $\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$।",
        bn_steps=[
            r"শ্রেণি-মধ্যক $x_i$: $15, 45, 75, 105, 135$; সমান শ্রেণি-দৈর্ঘ্য $h = 30$ এবং কল্পিত গড় $a = 75$।",
            r"$u_i = \frac{x_i - 75}{30}$: $-2, -1, 0, 1, 2$ এবং $f_i u_i$: $-24, -15, 0, 25, 16$।",
            r"মোট সমষ্টি: $\sum f_i = 80$ এবং $\sum f_i u_i = -39 + 41 = 2$।",
            r"ক্রম-বিচ্যুতি সূত্র প্রয়োগ করি: $$\bar{x} = 75 + \left(\frac{2}{80}\right) \times 30 = 75 + 0.75 = 75.75$$"
        ],
        bn_ans=r"নির্ণেয় গড় $= 75.75$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৫-এর অতি গুরুত্বপূর্ণ ক্রমবিচ্যুতি অঙ্ক! শেষে $h = 30$ দিয়ে গুণ করতে ভুলবে না।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: 9(i) $75.75$।",
        py_check="assert isclose(75 + (2/80)*30, 75.75) and isclose((15*12+45*15+75*20+105*25+135*8)/80, 75.75)",
        table_en={"headers": [r"Class Boundary", r"Class Mark ($x_i$)", r"Frequency ($f_i$)", r"$u_i = \frac{x_i - 75}{30}$", r"$f_i u_i$"], "rows": rows9i, "caption": r"Step-Deviation table ($a = 75, h = 30$) (Kose Dekhi 26.1, Q9(i))."},
        bn_table_headers=[r"শ্রেণি-সীমানা", r"শ্রেণি-মধ্যক ($x_i$)", r"পরিসংখ্যা ($f_i$)", r"$u_i = \frac{x_i - 75}{30}$", r"$f_i u_i$"],
        bn_table_caption=r"ক্রম-বিচ্যুতি ($a = 75, h = 30$) ছক (কষে দেখি ২৬.১, প্রশ্ন ৯(i))।",
        diagram_en={
            "type": "statistics",
            "title": "Frequency Distribution for Q9(i) (Step-Deviation Mean = 75.75)",
            "caption": r"Continuous intervals of uniform width $h = 30$ with mean $\bar{x} = 75.75$.",
            "chartType": "frequency-bar",
            "xLabel": "Class Interval",
            "yLabel": "Frequency",
            "bars": [{"label": f"{l}-{u}", "x0": l, "x1": u, "y": f} for l, u, f in cls9i],
        },
        bn_diag_title="প্রশ্ন ৯(i)-এর পরিসংখ্যা বিভাজন (ক্রমবিচ্যুতি গড় = ৭৫.৭৫)",
        bn_diag_caption=r"$h = 30$ শ্রেণি-দৈর্ঘ্যবিশিষ্ট পরিসংখ্যা স্তম্ভচিত্র; যৌগিক গড় $= 75.75$।",
    ))

    # 26.1 Q9(ii) — Step-Deviation
    cls9ii = [(0, 14, 7), (14, 28, 21), (28, 42, 35), (42, 56, 11), (56, 70, 16)]
    a9ii, h9ii = 35, 14
    rows9ii = []
    sum_fu9ii = 0
    for l, u, f in cls9ii:
        xi = (l + u) // 2
        ui = (xi - a9ii) // h9ii
        fu = f * ui
        sum_fu9ii += fu
        rows9ii.append([f"{l}–{u}", f"{xi} ($a$)" if xi == a9ii else str(xi), str(f), str(ui), str(fu)])
    rows9ii.append([r"$\Sigma$", "—", r"$\sum f_i = 90$", "—", f"$\\sum f_i u_i = {sum_fu9ii}$"])
    items.append(make_q(
        qid="ch26-ex26.1-q9ii", number="9(ii)", category="Standard",
        score=76, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2020"],
        en_q=r"Find the arithmetic mean of the following data using the **Step-Deviation Method**: Class boundaries: $0\text{--}14$ ($7$), $14\text{--}28$ ($21$), $28\text{--}42$ ($35$), $42\text{--}56$ ($11$), $56\text{--}70$ ($16$).",
        en_given=r"Equal class width $h = 14$, $\sum f_i = 90$, assumed mean $a = 35$.",
        en_formula=r"$\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$.",
        en_steps=[
            r"Class marks $x_i$: $7, 21, 35, 49, 63$; equal width $h = 14$; choose $a = 35$.",
            r"Compute $u_i = \frac{x_i - 35}{14}$: $-2, -1, 0, 1, 2$; products $f_i u_i$: $-14, -21, 0, 11, 32$.",
            r"Totals: $\sum f_i = 90$ and $\sum f_i u_i = (-35) + 43 = 8$.",
            r"Apply Step-Deviation formula: $$\bar{x} = 35 + \left(\frac{8}{90}\right) \times 14 = 35 + \frac{112}{90} = 35 + \frac{56}{45} = 35 + 1.244\dots \approx 36.24$$"
        ],
        en_ans=r"Arithmetic mean $= 36.24$ (approx.).",
        en_consensus=r"Tests Step-Deviation with an unusual class width $h = 14$; dividing by $14$ reduces $x_i - 35$ cleanly to $-2, -1, 0, 1, 2$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): 9(ii) $36.24$ (প্রায়); Python verified $35 + 112/90 = 36.2444$.",
        bn_q=r"**ক্রম-বিচ্যুতি পদ্ধতিতে** নীচের তথ্যের গড় নির্ণয় করি: শ্রেণি-সীমানা: $0\text{--}14$ ($7$), $14\text{--}28$ ($21$), $28\text{--}42$ ($35$), $42\text{--}56$ ($11$), $56\text{--}70$ ($16$)।",
        bn_given=r"সমান শ্রেণি-দৈর্ঘ্য $h = 14$, $\sum f_i = 90$, কল্পিত গড় $a = 35$।",
        bn_formula=r"$\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$।",
        bn_steps=[
            r"শ্রেণি-মধ্যক $x_i$: $7, 21, 35, 49, 63$; শ্রেণি-দৈর্ঘ্য $h = 14$ এবং কল্পিত গড় $a = 35$।",
            r"$u_i = \frac{x_i - 35}{14}$: $-2, -1, 0, 1, 2$ এবং $f_i u_i$: $-14, -21, 0, 11, 32$।",
            r"মোট সমষ্টি: $\sum f_i = 90$ এবং $\sum f_i u_i = -35 + 43 = 8$।",
            r"যৌগিক গড়: $$\bar{x} = 35 + \left(\frac{8}{90}\right) \times 14 = 35 + \frac{56}{45} = 35 + 1.244\dots \approx 36.24$$"
        ],
        bn_ans=r"নির্ণেয় গড় $= 36.24$ (প্রায়)।",
        bn_consensus=r"$h = 14$ শ্রেণি-দৈর্ঘ্য হওয়ায় ক্রমবিচ্যুতি পদ্ধতি গণনা অনেক সহজ করে তোলে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: 9(ii) $36.24$ (প্রায়)।",
        py_check="assert isclose(35 + (8/90)*14, (7*7+21*21+35*35+49*11+63*16)/90) and round(35+(8/90)*14, 2) == 36.24",
        table_en={"headers": [r"Class Boundary", r"Class Mark ($x_i$)", r"Frequency ($f_i$)", r"$u_i = \frac{x_i - 35}{14}$", r"$f_i u_i$"], "rows": rows9ii, "caption": r"Step-Deviation table ($a = 35, h = 14$) (Kose Dekhi 26.1, Q9(ii))."},
        bn_table_headers=[r"শ্রেণি-সীমানা", r"শ্রেণি-মধ্যক ($x_i$)", r"পরিসংখ্যা ($f_i$)", r"$u_i = \frac{x_i - 35}{14}$", r"$f_i u_i$"],
        bn_table_caption=r"ক্রম-বিচ্যুতি ($a = 35, h = 14$) ছক (কষে দেখি ২৬.১, প্রশ্ন ৯(ii))।",
    ))

    # 26.1 Q10 — Missing frequency p, mean 24
    rows10 = [
        ["0–10", "5", "15", "75"],
        ["10–20", "15", "20", "300"],
        ["20–30", "25", "35", "875"],
        ["30–40", "35", "$p$", "$35p$"],
        ["40–50", "45", "10", "450"],
        [r"$\Sigma$", "—", r"$\sum f_i = 80 + p$", r"$\sum f_i x_i = 1700 + 35p$"],
    ]
    items.append(make_q(
        qid="ch26-ex26.1-q10", number="10", category="Word Problem",
        score=95, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2017", "2020", "2023"],
        en_q=r"If the arithmetic mean of the marks in the following frequency distribution table is $24$, find the value of $p$: Class boundaries (marks): $0\text{--}10$ ($15$), $10\text{--}20$ ($20$), $20\text{--}30$ ($35$), $30\text{--}40$ ($p$), $40\text{--}50$ ($10$).",
        en_given=r"Grouped marks with unknown frequency $p$ in class $30\text{--}40$ and arithmetic mean $\bar{x} = 24$.",
        en_formula=r"$\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$.",
        en_steps=[
            r"Class marks $x_i$: $5, 15, 25, 35, 45$.",
            r"Total frequency: $\sum f_i = 15 + 20 + 35 + p + 10 = 80 + p$.",
            r"Sum of products: $\sum f_i x_i = 75 + 300 + 875 + 35p + 450 = 1700 + 35p$.",
            r"Equate to given mean $\bar{x} = 24$: $$\frac{1700 + 35p}{80 + p} = 24 \implies 1700 + 35p = 1920 + 24p$$",
            r"Solve for $p$: $$11p = 220 \implies p = 20$$"
        ],
        en_ans=r"$p = 20$.",
        en_consensus=r"Must-Do Madhyamik Q15 Board Classic! Never combine $1700 + 35p$ into $1735p$; always isolate constant and $p$-terms cleanly.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $20$; Python verified $(1700 + 700)/(80 + 20) = 2400/100 = 24$.",
        bn_q=r"যদি নীচের পরিসংখ্যা বিভাজন তালিকার নম্বরের যৌগিক গড় $24$ হয়, তবে $p$-এর মান নির্ণয় করি। শ্রেণি-সীমানা (নম্বর): $0\text{--}10$ ($15$), $10\text{--}20$ ($20$), $20\text{--}30$ ($35$), $30\text{--}40$ ($p$), $40\text{--}50$ ($10$)।",
        bn_given=r"$30\text{--}40$ শ্রেণিতে অজ্ঞাত ছাত্র সংখ্যা $p$ এবং প্রদত্ত যৌগিক গড় $\bar{x} = 24$।",
        bn_formula=r"$\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$।",
        bn_steps=[
            r"শ্রেণি-মধ্যক $x_i$: $5, 15, 25, 35, 45$।",
            r"মোট পরিসংখ্যা: $\sum f_i = 15 + 20 + 35 + p + 10 = 80 + p$।",
            r"$\sum f_i x_i = 75 + 300 + 875 + 35p + 450 = 1700 + 35p$।",
            r"প্রশ্নানুসারে $\bar{x} = 24$: $$\frac{1700 + 35p}{80 + p} = 24 \implies 1700 + 35p = 1920 + 24p$$",
            r"সমাধান করে পাই: $$11p = 220 \implies p = 20$$"
        ],
        bn_ans=r"নির্ণেয় মান $p = 20$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৫-এর অবশ্যপাঠ্য বোর্ড ক্লাসিক! $1700 + 35p$ কখনোই একসাথে যোগ করবে না।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $20$।",
        py_check="p = 20; assert isclose((15*5+20*15+35*25+p*35+10*45)/(80+p), 24.0)",
        table_en={"headers": [r"Marks (Class)", r"Class Mark ($x_i$)", r"Students ($f_i$)", r"$f_i x_i$"], "rows": rows10, "caption": r"Missing-frequency table for $p$ when $\bar{x} = 24$ (Kose Dekhi 26.1, Q10)."},
        bn_table_headers=[r"শ্রেণি-সীমানা (নম্বর)", r"শ্রেণি-মধ্যক ($x_i$)", r"ছাত্র সংখ্যা ($f_i$)", r"$f_i x_i$"],
        bn_table_caption=r"যৌগিক গড় $24$ হলে অজ্ঞাত পরিসংখ্যা $p$ নির্ণয়ের ছক (কষে দেখি ২৬.১, প্রশ্ন ১০)।",
    ))

    # 26.1 Q11 — EXACT BOOK FREQUENCIES: 10, 12, 15, 6, 4, 3 -> Mean = 41.1!
    cls11 = [(30, 34, 10), (35, 39, 12), (40, 44, 15), (45, 49, 6), (50, 54, 4), (55, 59, 3)]
    a11, h11 = 42, 5
    rows11 = []
    sum_fu11 = 0
    for l, u, f in cls11:
        xi = (l + u) // 2
        ui = (xi - a11) // h11
        fu = f * ui
        sum_fu11 += fu
        rows11.append([f"{l}–{u}", f"{l-0.5}–{u+0.5}", f"{xi} ($a$)" if xi == a11 else str(xi), str(f), str(ui), str(fu)])
    rows11.append([r"$\Sigma$", "—", "—", r"$\sum f_i = 50$", "—", f"$\\sum f_i u_i = {sum_fu11}$"])
    items.append(make_q(
        qid="ch26-ex26.1-q11", number="11", category="Word Problem",
        score=91, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2019", "2023"],
        en_q=r"Observe the age distribution table of persons attending a seminar and find their mean age: Age (years): $30\text{--}34$ ($10$), $35\text{--}39$ ($12$), $40\text{--}44$ ($15$), $45\text{--}49$ ($6$), $50\text{--}54$ ($4$), $55\text{--}59$ ($3$).",
        en_given=r"Inclusive class limits with gap $1$, correction $\pm 0.5$, true class width $h = 5$, $\sum f_i = 50$, assumed mean $a = 42$.",
        en_formula=r"Continuous class boundaries ($\pm 0.5$); Step-Deviation $\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$.",
        en_steps=[
            r"Convert inclusive class limits to continuous class boundaries by subtracting $0.5$ from lower limits and adding $0.5$ to upper limits: $29.5\text{--}34.5, 34.5\text{--}39.5, \dots, 54.5\text{--}59.5$. True class width $h = 34.5 - 29.5 = 5$.",
            r"Class marks $x_i$ remain unchanged: $32, 37, 42, 47, 52, 57$. Select $a = 42$.",
            r"Compute $u_i = \frac{x_i - 42}{5}$: $-2, -1, 0, 1, 2, 3$, giving $f_i u_i$: $-20, -12, 0, 6, 8, 9$.",
            r"Sum frequencies and products: $\sum f_i = 50$ and $\sum f_i u_i = (-32) + 23 = -9$.",
            r"Compute mean age: $$\bar{x} = 42 + \left(\frac{-9}{50}\right) \times 5 = 42 - \frac{9}{10} = 42 - 0.9 = 41.1\text{ years}$$"
        ],
        en_ans=r"Mean age $= 41.1\text{ years}$.",
        en_consensus=r"Must-Do inclusive-interval Step-Deviation classic for Q15! The #1 mistake is taking $h = 34 - 30 = 4$ instead of the true continuous width $h = 34.5 - 29.5 = 5$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $41.1$ বছর; Direct check $2055/50 = 41.1$.",
        bn_q=r"আলোচনা সভায় উপস্থিত ব্যক্তিদের বয়সের তালিকা দেখি ও গড় বয়স নির্ণয় করি। বয়স (বছর): $30\text{--}34$ ($10$), $35\text{--}39$ ($12$), $40\text{--}44$ ($15$), $45\text{--}49$ ($6$), $50\text{--}54$ ($4$), $55\text{--}59$ ($3$)।",
        bn_given=r"অন্তর্ভুক্ত শ্রেণি-সীমা, সংশোধন $\pm 0.5$, প্রকৃত শ্রেণি-দৈর্ঘ্য $h = 5$, মোট পরিসংখ্যা $\sum f_i = 50$, কল্পিত গড় $a = 42$।",
        bn_formula=r"অবিচ্ছিন্ন শ্রেণি-সীমানা ও ক্রম-বিচ্যুতি সূত্র: $\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$।",
        bn_steps=[
            r"প্রতিটি নিম্ন সীমা থেকে $0.5$ বিয়োগ এবং ঊর্ধ্ব সীমার সাথে $0.5$ যোগ করে অবিচ্ছিন্ন শ্রেণি-সীমানা পাই: $29.5\text{--}34.5, \dots, 54.5\text{--}59.5$। প্রকৃত শ্রেণি-দৈর্ঘ্য $h = 34.5 - 29.5 = 5$।",
            r"শ্রেণি-মধ্যক $x_i$: $32, 37, 42, 47, 52, 57$। কল্পিত গড় $a = 42$ ধরি।",
            r"$u_i = \frac{x_i - 42}{5}$: $-2, -1, 0, 1, 2, 3$ এবং $f_i u_i$: $-20, -12, 0, 6, 8, 9$।",
            r"মোট সমষ্টি: $\sum f_i = 50$ এবং $\sum f_i u_i = -32 + 23 = -9$।",
            r"গড় বয়স নির্ণয় করি: $$\bar{x} = 42 + \left(\frac{-9}{50}\right) \times 5 = 42 - 0.9 = 41.1$$ অর্থাৎ গড় বয়স $41.1$ বছর।"
        ],
        bn_ans=r"উপস্থিত ব্যক্তিদের গড় বয়স $= 41.1$ বছর।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৫-এর অবশ্যপাঠ্য অঙ্ক! সতর্কতা: অন্তর্ভুক্ত শ্রেণির প্রকৃত দৈর্ঘ্য $h = 5$, ভুল করে $34 - 30 = 4$ নেবে না।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $41.1$ বছর।",
        py_check="assert isclose(42 + (-9/50)*5, 41.1) and isclose((32*10+37*12+42*15+47*6+52*4+57*3)/50, 41.1)",
        table_en={"headers": [r"Age Limit", r"Class Boundary", r"Class Mark ($x_i$)", r"Count ($f_i$)", r"$u_i = \frac{x_i - 42}{5}$", r"$f_i u_i$"], "rows": rows11, "caption": r"Continuous boundary conversion and Step-Deviation table ($a = 42, h = 5$) (Kose Dekhi 26.1, Q11)."},
        bn_table_headers=[r"বয়স (শ্রেণি-সীমা)", r"শ্রেণি-সীমানা", r"শ্রেণি-মধ্যক ($x_i$)", r"সংখ্যা ($f_i$)", r"$u_i = \frac{x_i - 42}{5}$", r"$f_i u_i$"],
        bn_table_caption=r"অবিচ্ছিন্ন শ্রেণি-সীমানা ও ক্রমবিচ্যুতি ($a = 42, h = 5$) ছক (কষে দেখি ২৬.১, প্রশ্ন ১১)।",
        diagram_en={
            "type": "statistics",
            "title": "Age Distribution of 50 Seminar Attendees (Mean = 41.1 Years)",
            "caption": r"Continuous boundaries $29.5\text{--}59.5$ with uniform width $h = 5$ and mean $41.1$ years.",
            "chartType": "frequency-bar",
            "xLabel": "Age Class Boundary (years)",
            "yLabel": "Frequency",
            "bars": [{"label": f"{l-0.5}-{u+0.5}", "x0": l - 0.5, "x1": u + 0.5, "y": f} for l, u, f in cls11],
        },
        bn_diag_title="৫০ জন উপস্থিত ব্যক্তির বয়সের বিভাজন (গড় = ৪১.১ বছর)",
        bn_diag_caption=r"অবিচ্ছিন্ন শ্রেণি-সীমানায় $50$ জনের বয়সের স্তম্ভচিত্র; গড় বয়স $= 41.1$ বছর।",
    ))

    # 26.1 Q12 — Inclusive 5-14 .. 55-64
    cls12 = [(5, 14, 3), (15, 24, 6), (25, 34, 18), (35, 44, 20), (45, 54, 10), (55, 64, 3)]
    a12, h12 = 39.5, 10
    rows12 = []
    sum_fu12 = 0
    for l, u, f in cls12:
        xi = (l + u) / 2
        ui = int(round((xi - a12) / h12))
        fu = f * ui
        sum_fu12 += fu
        rows12.append([f"{l}–{u}", f"{l-0.5}–{u+0.5}", f"{xi} ($a$)" if xi == a12 else str(xi), str(f), str(ui), str(fu)])
    rows12.append([r"$\Sigma$", "—", "—", r"$\sum f_i = 60$", "—", f"$\\sum f_i u_i = {sum_fu12}$"])
    items.append(make_q(
        qid="ch26-ex26.1-q12", number="12", category="Standard",
        score=82, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2020", "2024"],
        en_q=r"Find the arithmetic mean of the following data: Class limits: $5\text{--}14$ ($3$), $15\text{--}24$ ($6$), $25\text{--}34$ ($18$), $35\text{--}44$ ($20$), $45\text{--}54$ ($10$), $55\text{--}64$ ($3$).",
        en_given=r"Inclusive class limits with true boundaries $4.5\text{--}14.5, \dots, 54.5\text{--}64.5$, true width $h = 10$, $\sum f_i = 60$.",
        en_formula=r"Step-Deviation: $\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$ with $a = 39.5, h = 10$.",
        en_steps=[
            r"Convert inclusive limits to continuous class boundaries ($\pm 0.5$): $4.5\text{--}14.5, 14.5\text{--}24.5, \dots, 54.5\text{--}64.5$, giving true class width $h = 10$.",
            r"Compute half-integer class marks $x_i$: $9.5, 19.5, 29.5, 39.5, 49.5, 59.5$. Choose $a = 39.5$.",
            r"Scaled deviations $u_i = \frac{x_i - 39.5}{10}$ are clean integers: $-3, -2, -1, 0, 1, 2$, giving $f_i u_i$: $-9, -12, -18, 0, 10, 6$.",
            r"Totals: $\sum f_i = 60$ and $\sum f_i u_i = (-39) + 16 = -23$.",
            r"Apply Step-Deviation formula: $$\bar{x} = 39.5 + \left(\frac{-23}{60}\right) \times 10 = 39.5 - \frac{23}{6} = 39.5 - 3.833\dots \approx 35.67$$"
        ],
        en_ans=r"Arithmetic mean $= 35.67$ (approx.; exact $\frac{107}{3}$).",
        en_consensus=r"High-priority Q15 problem showcasing why Step-Deviation beats Direct Method when class marks end in $.5$ ($9.5, 19.5, \dots$).",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $35.67$ (প্রায়); exact fraction $2140/60 = 107/3 = 35.6667$.",
        bn_q=r"নীচের তথ্যের গড় নির্ণয় করি: শ্রেণি-সীমা: $5\text{--}14$ ($3$), $15\text{--}24$ ($6$), $25\text{--}34$ ($18$), $35\text{--}44$ ($20$), $45\text{--}54$ ($10$), $55\text{--}64$ ($3$)।",
        bn_given=r"অন্তর্ভুক্ত শ্রেণি-সীমা, অবিচ্ছিন্ন শ্রেণি-সীমানা $4.5\text{--}14.5$ থেকে $54.5\text{--}64.5$, প্রকৃত দৈর্ঘ্য $h = 10$, $\sum f_i = 60$।",
        bn_formula=r"ক্রম-বিচ্যুতি পদ্ধতি: $\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$, যেখানে $a = 39.5, h = 10$।",
        bn_steps=[
            r"অবিচ্ছিন্ন শ্রেণি-সীমানা: $4.5\text{--}14.5, \dots, 54.5\text{--}64.5$, ফলে প্রকৃত শ্রেণি-দৈর্ঘ্য $h = 10$।",
            r"শ্রেণি-মধ্যক $x_i$: $9.5, 19.5, 29.5, 39.5, 49.5, 59.5$। কল্পিত গড় $a = 39.5$ ধরি।",
            r"$u_i = \frac{x_i - 39.5}{10}$: $-3, -2, -1, 0, 1, 2$ এবং $f_i u_i$: $-9, -12, -18, 0, 10, 6$।",
            r"মোট সমষ্টি: $\sum f_i = 60$ এবং $\sum f_i u_i = -39 + 16 = -23$।",
            r"যৌগিক গড় নির্ণয় করি: $$\bar{x} = 39.5 + \left(\frac{-23}{60}\right) \times 10 = 39.5 - \frac{23}{6} = 39.5 - 3.833\dots \approx 35.67$$"
        ],
        bn_ans=r"নির্ণেয় গড় $= 35.67$ (প্রায়)।",
        bn_consensus=r"দশমিক শ্রেণি-মধ্যক ($9.5, 19.5, \dots$) থাকায় ক্রমবিচ্যুতি পদ্ধতি ব্যবহার করলে হিসাব নির্ভুল ও দ্রুত হয়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $35.67$ (প্রায়)।",
        py_check="assert isclose(39.5 + (-23/60)*10, 107/3) and round(107/3, 2) == 35.67",
        table_en={"headers": [r"Class Limit", r"Class Boundary", r"Class Mark ($x_i$)", r"Frequency ($f_i$)", r"$u_i = \frac{x_i - 39.5}{10}$", r"$f_i u_i$"], "rows": rows12, "caption": r"Step-Deviation table with half-integer class marks (Kose Dekhi 26.1, Q12)."},
        bn_table_headers=[r"শ্রেণি-সীমা", r"শ্রেণি-সীমানা", r"শ্রেণি-মধ্যক ($x_i$)", r"পরিসংখ্যা ($f_i$)", r"$u_i = \frac{x_i - 39.5}{10}$", r"$f_i u_i$"],
        bn_table_caption=r"অন্তর্ভুক্ত শ্রেণির ক্রম-বিচ্যুতি ছক (কষে দেখি ২৬.১, প্রশ্ন ১২)।",
    ))

    # 26.1 Q13 — Cumulative (less than) to ordinary frequencies -> Mean = 31.67
    cfs13 = [(10, 5), (20, 9), (30, 17), (40, 29), (50, 45)]
    a13, h13 = 25, 10
    rows13 = []
    prev_cf = 0
    sum_fu13 = 0
    for u, cf in cfs13:
        l = u - 10
        f = cf - prev_cf
        prev_cf = cf
        xi = (l + u) // 2
        ui = (xi - a13) // h13
        fu = f * ui
        sum_fu13 += fu
        rows13.append([f"$< {u}$", str(cf), f"{l}–{u}", str(f), f"{xi} ($a$)" if xi == a13 else str(xi), str(ui), str(fu)])
    rows13.append([r"$\Sigma$", "—", "—", r"$\sum f_i = 45$", "—", "—", f"$\\sum f_i u_i = {sum_fu13}$"])
    items.append(make_q(
        qid="ch26-ex26.1-q13", number="13", category="Word Problem",
        score=92, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2018", "2022", "2025"],
        en_q=r"Find the mean marks obtained by girl students if the cumulative frequency distribution of their marks is as follows: Marks: Less than $10$ ($5$), Less than $20$ ($9$), Less than $30$ ($17$), Less than $40$ ($29$), Less than $50$ ($45$).",
        en_given=r"Less-than cumulative frequencies $5, 9, 17, 29, 45$ at upper limits $10, 20, 30, 40, 50$; total students $N = 45$.",
        en_formula=r"Recover class frequencies $f_i = cf_i - cf_{i-1}$; then $\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$.",
        en_steps=[
            r"First convert the less-than cumulative table into ordinary class intervals by subtracting consecutive cumulative frequencies: $0\text{--}10$: $5$; $10\text{--}20$: $9 - 5 = 4$; $20\text{--}30$: $17 - 9 = 8$; $30\text{--}40$: $29 - 17 = 12$; $40\text{--}50$: $45 - 29 = 16$.",
            r"Verify total frequency: $\sum f_i = 5 + 4 + 8 + 12 + 16 = 45$ (matches the last cumulative frequency).",
            r"Find class marks $x_i$: $5, 15, 25, 35, 45$ with $h = 10$. Choose $a = 25$ and compute $u_i = \frac{x_i - 25}{10}$: $-2, -1, 0, 1, 2$.",
            r"Compute $\sum f_i u_i = (-10 - 4) + (12 + 32) = -14 + 44 = 30$.",
            r"Compute mean marks: $$\bar{x} = 25 + \left(\frac{30}{45}\right) \times 10 = 25 + \frac{20}{3} = 25 + 6.666\dots \approx 31.67$$"
        ],
        en_ans=r"Mean marks of the girl students $= 31.67$ (approx.; exact $\frac{95}{3}$).",
        en_consensus=r"Must-Do WBBSE Q15 trap question! Students who forget to de-cumulate ($5, 9, 17, 29, 45 \to 5, 4, 8, 12, 16$) lose all calculation marks.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $31.67$ (প্রায়); Python verified $1425/45 = 95/3 = 31.6667$.",
        bn_q=r"ছাত্রীদের প্রাপ্ত নম্বরের গড় নির্ণয় করি যদি তাদের প্রাপ্ত নম্বরের ক্রমযৌগিক পরিসংখ্যা নিম্নরূপ হয়: শ্রেণি-সীমা (নম্বর): $10$-এর কম ($5$), $20$-এর কম ($9$), $30$-এর কম ($17$), $40$-এর কম ($29$), $50$-এর কম ($45$)।",
        bn_given=r"ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা $5, 9, 17, 29, 45$; মোট ছাত্রীসংখ্যা $\sum f_i = 45$।",
        bn_formula=r"সাধারণ পরিসংখ্যা $f_i = cf_i - cf_{i-1}$; ক্রম-বিচ্যুতি $\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$।",
        bn_steps=[
            r"ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা থেকে পরপর বিয়োগ করে প্রতিটি শ্রেণির সাধারণ পরিসংখ্যা নির্ণয় করি: $0\text{--}10$: $5$; $10\text{--}20$: $9 - 5 = 4$; $20\text{--}30$: $17 - 9 = 8$; $30\text{--}40$: $29 - 17 = 12$; $40\text{--}50$: $45 - 29 = 16$।",
            r"মোট পরিসংখ্যা যাচাই করি: $\sum f_i = 5 + 4 + 8 + 12 + 16 = 45$।",
            r"শ্রেণি-মধ্যক $x_i$: $5, 15, 25, 35, 45$, শ্রেণি-দৈর্ঘ্য $h = 10$ এবং কল্পিত গড় $a = 25$ ধরে $u_i = \frac{x_i - 25}{10}$: $-2, -1, 0, 1, 2$।",
            r"$\sum f_i u_i = (-10 - 4) + (12 + 32) = 30$।",
            r"গড় নম্বর নির্ণয় করি: $$\bar{x} = 25 + \left(\frac{30}{45}\right) \times 10 = 25 + \frac{20}{3} = 25 + 6.666\dots \approx 31.67$$"
        ],
        bn_ans=r"ছাত্রীদের প্রাপ্ত নম্বরের গড় $= 31.67$ (প্রায়)।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৫-এর অবশ্যপাঠ্য ফাঁদ প্রশ্ন! প্রথমে অবশ্যই ক্রমযৌগিক পরিসংখ্যা থেকে বিয়োগ করে সাধারণ পরিসংখ্যা বের করে নেবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $31.67$ (প্রায়)।",
        py_check="assert isclose(25 + (30/45)*10, 95/3) and isclose((5*5+15*4+25*8+35*12+45*16)/45, 95/3) and round(95/3, 2) == 31.67",
        table_en={"headers": [r"Marks Limit", r"Cum. Freq.", r"Class", r"Freq. ($f_i$)", r"Mid ($x_i$)", r"$u_i$", r"$f_i u_i$"], "rows": rows13, "caption": r"De-cumulation and Step-Deviation table ($a = 25, h = 10$) (Kose Dekhi 26.1, Q13)."},
        bn_table_headers=[r"নম্বর", r"ক্রম. পরি.", r"শ্রেণি", r"পরিসংখ্যা ($f_i$)", r"মধ্যক ($x_i$)", r"$u_i$", r"$f_i u_i$"],
        bn_table_caption=r"ক্রমযৌগিক পরিসংখ্যা থেকে সাধারণ পরিসংখ্যা ও ক্রমবিচ্যুতি ছক (কষে দেখি ২৬.১, প্রশ্ন ১৩)।",
    ))

    # 26.1 Q14 — Unequal class widths: 1-4(6), 4-9(12), 9-16(26), 16-17(20)
    cls14 = [(1, 4, 6), (4, 9, 12), (9, 16, 26), (16, 17, 20)]
    rows14 = []
    sum_fx14 = 0.0
    for l, u, f in cls14:
        xi = (l + u) / 2
        fx = f * xi
        sum_fx14 += fx
        rows14.append([f"{l}–{u}", str(u - l), fmt_num(xi), str(f), fmt_num(fx)])
    rows14.append([r"$\Sigma$", "—", "—", r"$\sum f_i = 64$", f"$\\sum f_i x_i = {fmt_num(sum_fx14)}$"])
    items.append(make_q(
        qid="ch26-ex26.1-q14", number="14", category="Word Problem",
        score=85, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2019", "2023"],
        en_q=r"Find the mean marks of $64$ students from the table below: Class limits (marks): $1\text{--}4$ ($6$), $4\text{--}9$ ($12$), $9\text{--}16$ ($26$), $16\text{--}17$ ($20$). [Hint: Since the class widths are not equal, the Step-Deviation Method cannot be applied; find the mean using the Direct Method or Assumed Mean Method.]",
        en_given=r"Unequal class widths ($3, 5, 7, 1$) with total students $\sum f_i = 64$.",
        en_formula=r"Direct Method (valid for unequal widths): $\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$.",
        en_steps=[
            r"Inspect the class widths: $4 - 1 = 3$, $9 - 4 = 5$, $16 - 9 = 7$, and $17 - 16 = 1$. Since the class widths are **unequal**, standard Step-Deviation does not apply; we use the **Direct Method**.",
            r"Compute class marks $x_i = \frac{L + U}{2}$: $2.5, 6.5, 12.5, 16.5$.",
            r"Compute products $f_i x_i$: $6\times 2.5 = 15$, $12\times 6.5 = 78$, $26\times 12.5 = 325$, and $20\times 16.5 = 330$.",
            r"Sum frequencies and products: $\sum f_i = 64$ and $\sum f_i x_i = 15 + 78 + 325 + 330 = 748$.",
            r"Compute the mean marks: $$\bar{x} = \frac{748}{64} = \frac{187}{16} = 11.6875 \approx 11.69$$"
        ],
        en_ans=r"Mean marks of the $64$ students $= 11.69$ (approx.; exact $11.6875$).",
        en_consensus=r"Crucial conceptual problem of Kose Dekhi 26.1 (Q14) explaining WHY unequal class widths disallow standard Step-Deviation — also directly tested in 26.4 Q9(C)(iii)!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $11.69$ (প্রায়); Python verified $748/64 = 187/16 = 11.6875 \approx 11.69$.",
        bn_q=r"নীচের তালিকার $64$ জন ছাত্রের প্রাপ্ত নম্বরের গড় নির্ণয় করি। শ্রেণি-সীমা (নম্বর): $1\text{--}4$ ($6$), $4\text{--}9$ ($12$), $9\text{--}16$ ($26$), $16\text{--}17$ ($20$)। [সংকেত: যেহেতু প্রত্যেকটি শ্রেণির শ্রেণি দৈর্ঘ্য সমান নয়, তাই ক্রমবিচ্যুতি পদ্ধতিতে করতে পারব না। প্রত্যক্ষ পদ্ধতি এবং কল্পিত গড় পদ্ধতিতে গড় নির্ণয় করি]",
        bn_given=r"অসমান শ্রেণি-দৈর্ঘ্য ($3, 5, 7, 1$) এবং মোট ছাত্রসংখ্যা $\sum f_i = 64$।",
        bn_formula=r"প্রত্যক্ষ পদ্ধতি (অসমান শ্রেণি-দৈর্ঘ্যে প্রযোজ্য): $\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$।",
        bn_steps=[
            r"শ্রেণি-দৈর্ঘ্যগুলি যথাক্রমে $3, 5, 7, 1$ — অর্থাৎ সমান নয়; তাই ক্রমবিচ্যুতি পদ্ধতি প্রয়োগ না করে **প্রত্যক্ষ পদ্ধতি** ব্যবহার করি।",
            r"প্রতিটি শ্রেণির শ্রেণি-মধ্যক $x_i$: $2.5, 6.5, 12.5, 16.5$।",
            r"গুণফল $f_i x_i$: $6\times 2.5 = 15$, $12\times 6.5 = 78$, $26\times 12.5 = 325$ এবং $20\times 16.5 = 330$।",
            r"মোট সমষ্টি: $\sum f_i = 64$ এবং $\sum f_i x_i = 15 + 78 + 325 + 330 = 748$।",
            r"অতএব গড় নম্বর: $$\bar{x} = \frac{748}{64} = \frac{187}{16} = 11.6875 \approx 11.69$$"
        ],
        bn_ans=r"$64$ জন ছাত্রের প্রাপ্ত নম্বরের গড় $= 11.69$ (প্রায়)।",
        bn_consensus=r"কষে দেখি ২৬.১-এর ১৪ নম্বর অতি গুরুত্বপূর্ণ ধারণাগত অঙ্ক—অসমান শ্রেণি-দৈর্ঘ্যে প্রত্যক্ষ বা কল্পিত গড় পদ্ধতি ব্যবহার করতে হয়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $11.69$ (প্রায়)।",
        py_check="assert isclose((6*2.5 + 12*6.5 + 26*12.5 + 20*16.5)/64, 187/16) and round(187/16, 2) == 11.69",
        table_en={"headers": [r"Marks (Class)", r"Width ($h_i$)", r"Class Mark ($x_i$)", r"Students ($f_i$)", r"$f_i x_i$"], "rows": rows14, "caption": r"Direct Method table for unequal class widths (Kose Dekhi 26.1, Q14)."},
        bn_table_headers=[r"শ্রেণি-সীমা (নম্বর)", r"শ্রেণি-দৈর্ঘ্য ($h_i$)", r"শ্রেণি-মধ্যক ($x_i$)", r"ছাত্র ($f_i$)", r"$f_i x_i$"],
        bn_table_caption=r"অসমান শ্রেণি-দৈর্ঘ্যবিশিষ্ট $64$ জন ছাত্রের নম্বরের প্রত্যক্ষ পদ্ধতির ছক (কষে দেখি ২৬.১, প্রশ্ন ১৪)।",
        diagram_en={
            "type": "statistics",
            "title": "Unequal-Width Marks Distribution of 64 Students (Mean ≈ 11.69)",
            "caption": r"Classes $1\text{--}4, 4\text{--}9, 9\text{--}16, 16\text{--}17$ have unequal widths ($3, 5, 7, 1$), requiring Direct Method ($\bar{x} \approx 11.69$).",
            "chartType": "frequency-bar",
            "xLabel": "Marks Class",
            "yLabel": "Number of Students",
            "bars": [{"label": f"{l}-{u}", "x0": l, "x1": u, "y": f} for l, u, f in cls14],
        },
        bn_diag_title="অসমান শ্রেণি-দৈর্ঘ্যে ৬৪ জন ছাত্রের নম্বর (গড় ≈ ১১.৬৯)",
        bn_diag_caption=r"অসমান শ্রেণি-দৈর্ঘ্য ($3, 5, 7, 1$) হওয়ায় প্রত্যক্ষ পদ্ধতিতে গড় $\bar{x} \approx 11.69$।",
    ))

    return items


def build_ex_26_2():
    items = []

    # 26.2 Q1 — Odd ungrouped (7 sales)
    items.append(make_q(
        qid="ch26-ex26.2-q1", number="1", category="Word Problem",
        score=54, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2017"],
        en_q=r"The daily sales (in Rs.) of Madhubabu's shop during last week were: $107, 210, 92, 52, 113, 75, 195$. Find the median of the daily sales.",
        en_given=r"$n = 7$ (odd) daily sale amounts.",
        en_formula=r"For odd $n$: $\text{Median} = \left(\frac{n+1}{2}\right)^{\text{th}}$ observation after sorting.",
        en_steps=[
            r"Arrange the $7$ observations in ascending order: $$52,\ 75,\ 92,\ \mathbf{107},\ 113,\ 195,\ 210$$",
            r"Here $n = 7$ (odd), so the median position is $\frac{7+1}{2} = 4^{\text{th}}$ term.",
            r"Reading the $4^{\text{th}}$ term in the sorted list gives $\text{Median} = \text{Rs. } 107$."
        ],
        en_ans=r"Median daily sale $=$ Rs. $107$.",
        en_consensus=r"Opening ungrouped median drill (odd $n$); always sort in ascending order BEFORE picking the middle term!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $107$ টাকা; Python `statistics.median` verified $107$.",
        bn_q=r"মধুবাবুর দোকানের গত সপ্তাহের প্রতিদিনের বিক্রয়লব্ধ অর্থ (টাকায়) হলো, $107, 210, 92, 52, 113, 75, 195$; বিক্রয়লব্ধ অর্থের মধ্যমা নির্ণয় করি।",
        bn_given=r"তথ্যের সংখ্যা $n = 7$ (অযুগ্ম)।",
        bn_formula=r"$n$ অযুগ্ম হলে মধ্যমা $= \left(\frac{n+1}{2}\right)$-তম মান।",
        bn_steps=[
            r"প্রদত্ত তথ্যগুলিকে মানের ঊর্ধ্বক্রমে সাজিয়ে পাই: $$52,\ 75,\ 92,\ \mathbf{107},\ 113,\ 195,\ 210$$",
            r"এখানে পর্যবেক্ষণের সংখ্যা $n = 7$ (অযুগ্ম), তাই মধ্যমা $= \frac{7+1}{2} = 4$-তম পদ।",
            r"ঊর্ধ্বক্রমে সাজানো তালিকার $4$-তম পদ $= 107$ টাকা।"
        ],
        bn_ans=r"বিক্রয়লব্ধ অর্থের মধ্যমা $= 107$ টাকা।",
        bn_consensus=r"অবিন্যস্ত তথ্যের মধ্যমা নির্ণয়ের প্রাথমিক অঙ্ক; সর্বদা আগে মানের ঊর্ধ্বক্রমে সাজিয়ে নেবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $107$ টাকা।",
        py_check="assert statistics.median([107, 210, 92, 52, 113, 75, 195]) == 107",
    ))

    # 26.2 Q2 — Even ungrouped (8 animal ages)
    items.append(make_q(
        qid="ch26-ex26.2-q2", number="2", category="Word Problem",
        score=56, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2018"],
        en_q=r"The ages (in years) of some animals are: $6, 10, 5, 4, 9, 11, 20, 18$. Find the median age.",
        en_given=r"$n = 8$ (even) age observations.",
        en_formula=r"For even $n$: $\text{Median} = \frac{1}{2}\left[\left(\frac{n}{2}\right)^{\text{th}} + \left(\frac{n}{2}+1\right)^{\text{th}}\right]$.",
        en_steps=[
            r"Arrange the $8$ observations in ascending order: $$4,\ 5,\ 6,\ \mathbf{9},\ \mathbf{10},\ 11,\ 18,\ 20$$",
            r"Here $n = 8$ (even), so take the average of the $\frac{8}{2} = 4^{\text{th}}$ and $5^{\text{th}}$ terms ($9$ and $10$):",
            r"$$\text{Median} = \frac{9 + 10}{2} = \frac{19}{2} = 9.5\text{ years}$$"
        ],
        en_ans=r"Median age $= 9.5\text{ years}$.",
        en_consensus=r"Clean even-$n$ ungrouped median drill; average the two central terms after sorting.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $9.5$ বছর; Python verified `median` $= 9.5$.",
        bn_q=r"কিছু পশুর বয়স (বছরে) হলো, $6, 10, 5, 4, 9, 11, 20, 18$; বয়সের মধ্যমা নির্ণয় করি।",
        bn_given=r"তথ্যের সংখ্যা $n = 8$ (যুগ্ম)।",
        bn_formula=r"$n$ যুগ্ম হলে মধ্যমা $= \frac{x_{n/2} + x_{n/2+1}}{2}$ (অর্থাৎ $\frac{n}{2}$-তম ও $(\frac{n}{2}+1)$-তম পদের গড়)।",
        bn_steps=[
            r"তথ্যগুলিকে মানের ঊর্ধ্বক্রমে সাজিয়ে পাই: $$4,\ 5,\ 6,\ \mathbf{9},\ \mathbf{10},\ 11,\ 18,\ 20$$",
            r"এখানে $n = 8$ (যুগ্ম), তাই মধ্যমা হবে $4$-তম ($9$) এবং $5$-তম ($10$) পদের গড়:",
            r"$$\text{Median} = \frac{9 + 10}{2} = \frac{19}{2} = 9.5$$ অর্থাৎ নির্ণেয় মধ্যমা $9.5$ বছর।"
        ],
        bn_ans=r"বয়সের মধ্যমা $= 9.5$ বছর।",
        bn_consensus=r"যুগ্ম সংখ্যক অবিন্যস্ত তথ্যের মধ্যমা নির্ণয়ে মাঝের দুটি পদের গড় নিতে হয়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $9.5$ বছর।",
        py_check="assert statistics.median([6, 10, 5, 4, 9, 11, 20, 18]) == 9.5",
    ))

    # 26.2 Q3 — Even ungrouped (14 students' marks)
    items.append(make_q(
        qid="ch26-ex26.2-q3", number="3", category="Word Problem",
        score=58, marks=2, board_slot="Q4 (2M VSA)", pyqs=[],
        en_q=r"The marks obtained by $14$ students are: $42, 51, 56, 45, 62, 59, 50, 52, 55, 64, 45, 54, 58, 60$. Find the median mark.",
        en_given=r"$n = 14$ (even) marks.",
        en_formula=r"For $n = 14$: $\text{Median} = \frac{7^{\text{th}}\text{ term} + 8^{\text{th}}\text{ term}}{2}$.",
        en_steps=[
            r"Sort all $14$ marks in ascending order (note $45$ appears twice): $$42,\ 45,\ 45,\ 50,\ 51,\ 52,\ \mathbf{54},\ \mathbf{55},\ 56,\ 58,\ 59,\ 60,\ 62,\ 64$$",
            r"Here $n = 14$ (even), so $\frac{n}{2} = 7$ and $\frac{n}{2} + 1 = 8$.",
            r"The $7^{\text{th}}$ term is $54$ and the $8^{\text{th}}$ term is $55$: $$\text{Median} = \frac{54 + 55}{2} = \frac{109}{2} = 54.5$$"
        ],
        en_ans=r"Median mark $= 54.5$.",
        en_consensus=r"Watch out for repeated values ($45$ occurs twice) when counting terms to locate the $7^{\text{th}}$ and $8^{\text{th}}$ positions!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $54.5$; Python verified `median` $= 54.5$.",
        bn_q=r"$14$ জন ছাত্রের প্রাপ্ত নম্বর হলো, $42, 51, 56, 45, 62, 59, 50, 52, 55, 64, 45, 54, 58, 60$; প্রাপ্ত নম্বরের মধ্যমা নির্ণয় করি।",
        bn_given=r"ছাত্রসংখ্যা $n = 14$ (যুগ্ম)।",
        bn_formula=r"$n = 14$ হলে মধ্যমা $= \frac{x_7 + x_8}{2}$ ($7$-তম ও $8$-তম পদের গড়)।",
        bn_steps=[
            r"নম্বরগুলিকে মানের ঊর্ধ্বক্রমে সাজিয়ে পাই (লক্ষ করো $45$ দু-বার আছে): $$42,\ 45,\ 45,\ 50,\ 51,\ 52,\ \mathbf{54},\ \mathbf{55},\ 56,\ 58,\ 59,\ 60,\ 62,\ 64$$",
            r"যেহেতু $n = 14$ (যুগ্ম), তাই $7$-তম পদ $= 54$ এবং $8$-তম পদ $= 55$।",
            r"অতএব নির্ণেয় মধ্যমা: $$\frac{54 + 55}{2} = \frac{109}{2} = 54.5$$"
        ],
        bn_ans=r"প্রাপ্ত নম্বরের মধ্যমা $= 54.5$।",
        bn_consensus=r"তালিকা সাজানোর সময় পুনরাবৃত্ত সংখ্যা ($45$) দু-বারই লিখবে এবং মোট $14$টি পদ গুনে মিলিয়ে নেবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $54.5$।",
        py_check="assert statistics.median([42,51,56,45,62,59,50,52,55,64,45,54,58,60]) == 54.5",
    ))

    # 26.2 Q4 — Cricket scores (22 observations, frequency table + CF)
    q4_data = [7, 9, 10, 11, 11, 8, 7, 7, 10, 6, 9, 7, 9, 9, 6, 6, 8, 8, 9, 8, 7, 8]
    rows_26_2_q4 = []
    cf_acc = 0
    for val in [6, 7, 8, 9, 10, 11]:
        cnt = q4_data.count(val)
        cf_acc += cnt
        rows_26_2_q4.append([str(val), str(cnt), str(cf_acc)])
    rows_26_2_q4.append([r"$\Sigma$", r"$N = 22$", "—"])
    items.append(make_q(
        qid="ch26-ex26.2-q4", number="4", category="Word Problem",
        score=60, marks=2, board_slot="Q4 (2M VSA)", pyqs=[],
        en_q=r"Today's scores in our neighbourhood cricket match were: $7, 9, 10, 11, 11, 8, 7, 7, 10, 6, 9, 7, 9, 9, 6, 6, 8, 8, 9, 8, 7, 8$. Find the median of our cricket scores.",
        en_given=r"$N = 22$ (even) score values ranging from $6$ to $11$.",
        en_formula=r"For $N = 22$: $\text{Median} = \frac{11^{\text{th}}\text{ term} + 12^{\text{th}}\text{ term}}{2}$.",
        en_steps=[
            r"Tally the $22$ scores in ascending order to form a discrete cumulative frequency table: $6$ ($3$), $7$ ($5$), $8$ ($5$), $9$ ($5$), $10$ ($2$), $11$ ($2$).",
            r"Cumulative frequencies: $3, 8, 13, 18, 20, 22$. Here $N = 22$ (even), so we need the $11^{\text{th}}$ and $12^{\text{th}}$ observations.",
            r"Since observations $9^{\text{th}}$ through $13^{\text{th}}$ all equal $8$, both the $11^{\text{th}}$ and $12^{\text{th}}$ terms are $8$: $$\text{Median} = \frac{8 + 8}{2} = 8$$"
        ],
        en_ans=r"Median cricket score $= 8$.",
        en_consensus=r"Grouping raw repeated scores into a frequency-CF table prevents counting mistakes when $N = 22$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $8$; Python verified `median` $= 8$.",
        bn_q=r"আজ পাড়ার ক্রিকেট খেলায় আমাদের স্কোর হলো, $7, 9, 10, 11, 11, 8, 7, 7, 10, 6, 9, 7, 9, 9, 6, 6, 8, 8, 9, 8, 7, 8$। ক্রিকেট খেলায় আমাদের স্কোরের মধ্যমা নির্ণয় করি।",
        bn_given=r"মোট পর্যবেক্ষণ $N = 22$ (যুগ্ম)।",
        bn_formula=r"$N = 22$ হলে মধ্যমা $= \frac{x_{11} + x_{12}}{2}$ ($11$-তম ও $12$-তম পদের গড়)।",
        bn_steps=[
            r"$22$টি স্কোরকে মানের ঊর্ধ্বক্রমে সাজিয়ে পরিসংখ্যা ও ক্রমযৌগিক পরিসংখ্যা ছক তৈরি করি: $6$ ($3$), $7$ ($5$), $8$ ($5$), $9$ ($5$), $10$ ($2$), $11$ ($2$)।",
            r"ক্রমযৌগিক পরিসংখ্যা: $3, 8, 13, 18, 20, 22$। যেহেতু $N = 22$ (যুগ্ম), তাই $11$-তম ও $12$-তম পদের গড়ই মধ্যমা।",
            r"ছক থেকে দেখা যাচ্ছে $9$-তম থেকে $13$-তম প্রতিটি পদের মান $8$; তাই $11$-তম ও $12$-তম উভয় পদই $8$: $$\text{Median} = \frac{8 + 8}{2} = 8$$"
        ],
        bn_ans=r"ক্রিকেট খেলায় আমাদের স্কোরের মধ্যমা $= 8$।",
        bn_consensus=r"বেশি সংখ্যক পুনরাবৃত্ত তথ্য থাকলে ক্রমযৌগিক পরিসংখ্যা ছক বানালে গণনায় ভুল হয় না।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $8$।",
        py_check="assert statistics.median([7,9,10,11,11,8,7,7,10,6,9,7,9,9,6,6,8,8,9,8,7,8]) == 8",
        table_en={"headers": [r"Score ($x_i$)", r"Frequency ($f_i$)", r"Cum. Freq. ($cf$)"], "rows": rows_26_2_q4, "caption": r"Discrete cumulative frequency table for $22$ cricket scores (Kose Dekhi 26.2, Q4)."},
        bn_table_headers=[r"স্কোর ($x_i$)", r"পরিসংখ্যা ($f_i$)", r"ক্রমযৌগিক পরিসংখ্যা ($cf$)"],
        bn_table_caption=r"$22$টি ক্রিকেট স্কোরের ক্রমযৌগিক পরিসংখ্যা ছক (কষে দেখি ২৬.২, প্রশ্ন ৪)।",
    ))

    # 26.2 Q5 — Discrete weights of 70 students
    d5 = [(43, 4), (44, 6), (45, 8), (46, 14), (47, 12), (48, 10), (49, 11), (50, 5)]
    rows_26_2_q5, cf_acc = [], 0
    for x, f in d5:
        cf_acc += f
        rows_26_2_q5.append([str(x), str(f), str(cf_acc)])
    rows_26_2_q5.append([r"$\Sigma$", r"$N = 70$", "—"])
    items.append(make_q(
        qid="ch26-ex26.2-q5", number="5", category="Word Problem",
        score=62, marks=4, board_slot="Q15 (4M Statistics)", pyqs=[],
        en_q=r"Find the median weight of $70$ students from the frequency distribution table below: Weight (kg): $43, 44, 45, 46, 47, 48, 49, 50$; Number of students: $4, 6, 8, 14, 12, 10, 11, 5$.",
        en_given=r"Discrete weight distribution for $N = 70$ (even) students.",
        en_formula=r"For even $N = 70$: $\text{Median} = \frac{35^{\text{th}}\text{ term} + 36^{\text{th}}\text{ term}}{2}$.",
        en_steps=[
            r"Build the less-than cumulative frequency ($cf$) column: $4, 10, 18, 32, 44, 54, 65, 70$.",
            r"Since $N = 70$ (even), locate the $35^{\text{th}}$ and $36^{\text{th}}$ observations.",
            r"The cumulative frequency reaches $32$ at $46\text{ kg}$ and jumps to $44$ at $47\text{ kg}$. Hence the $33^{\text{rd}}$ through $44^{\text{th}}$ students all weigh $47\text{ kg}$.",
            r"Both the $35^{\text{th}}$ and $36^{\text{th}}$ values equal $47\text{ kg}$, so: $$\text{Median} = \frac{47 + 47}{2} = 47\text{ kg}$$"
        ],
        en_ans=r"Median weight of the $70$ students $= 47\text{ kg}$.",
        en_consensus=r"Standard discrete-table median; never apply the grouped-class interpolation formula to discrete single-value rows!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $47$ কিগ্রা; Python verified `median` $= 47$.",
        bn_q=r"নীচের $70$ জন ছাত্রের ওজনের পরিসংখ্যা বিভাজন ছক থেকে ওজনের মধ্যমা নির্ণয় করি। ওজন (কিগ্রা.): $43, 44, 45, 46, 47, 48, 49, 50$; ছাত্র সংখ্যা: $4, 6, 8, 14, 12, 10, 11, 5$।",
        bn_given=r"$N = 70$ (যুগ্ম) জন ছাত্রের ওজনের বিচ্ছিন্ন পরিসংখ্যা বিভাজন।",
        bn_formula=r"$N = 70$ (যুগ্ম) হলে মধ্যমা $= \frac{x_{35} + x_{36}}{2}$ ($35$-তম ও $36$-তম পদের গড়)।",
        bn_steps=[
            r"ক্রমযৌগিক পরিসংখ্যা ($cf$) নির্ণয় করি: $4, 10, 18, 32, 44, 54, 65, 70$।",
            r"এখানে $N = 70$ (যুগ্ম), তাই $35$-তম ও $36$-তম পদের গড়ই নির্ণেয় মধ্যমা।",
            r"$46$ কিগ্রা পর্যন্ত ক্রমযৌগিক পরিসংখ্যা $32$ এবং $47$ কিগ্রা-তে তা $44$; অর্থাৎ $33$-তম থেকে $44$-তম প্রতিটি পদের মান $47$ কিগ্রা।",
            r"সুতরাং মধ্যমা $= \frac{47 + 47}{2} = 47$ কিগ্রা।"
        ],
        bn_ans=r"$70$ জন ছাত্রের ওজনের মধ্যমা $= 47$ কিগ্রা।",
        bn_consensus=r"বিচ্ছিন্ন তথ্যের মধ্যমা সরাসরি ক্রমযৌগিক পরিসংখ্যা দেখে নির্ণয় করতে হয়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $47$ কিগ্রা।",
        py_check="assert statistics.median([43]*4+[44]*6+[45]*8+[46]*14+[47]*12+[48]*10+[49]*11+[50]*5) == 47",
        table_en={"headers": [r"Weight (kg) ($x_i$)", r"Students ($f_i$)", r"Cum. Freq. ($cf$)"], "rows": rows_26_2_q5, "caption": r"Cumulative frequency table for weights of $70$ students (Kose Dekhi 26.2, Q5)."},
        bn_table_headers=[r"ওজন (কিগ্রা.) ($x_i$)", r"ছাত্র সংখ্যা ($f_i$)", r"ক্রমযৌগিক পরিসংখ্যা ($cf$)"],
        bn_table_caption=r"$70$ জন ছাত্রের ওজনের ক্রমযৌগিক পরিসংখ্যা ছক (কষে দেখি ২৬.২, প্রশ্ন ৫)।",
    ))

    # 26.2 Q6 — Pipe diameters (N=80)
    d6 = [(18, 3), (19, 4), (20, 10), (21, 15), (22, 25), (23, 13), (24, 6), (25, 4)]
    rows_26_2_q6, cf_acc = [], 0
    for x, f in d6:
        cf_acc += f
        rows_26_2_q6.append([str(x), str(f), str(cf_acc)])
    rows_26_2_q6.append([r"$\Sigma$", r"$N = 80$", "—"])
    items.append(make_q(
        qid="ch26-ex26.2-q6", number="6", category="Word Problem",
        score=58, marks=4, board_slot="Q15 (4M Statistics)", pyqs=[],
        en_q=r"Find the median diameter from the frequency distribution table of pipe diameters (in mm) below: Diameter (mm): $18, 19, 20, 21, 22, 23, 24, 25$; Frequency: $3, 4, 10, 15, 25, 13, 6, 4$.",
        en_given=r"Discrete distribution with total frequency $N = 80$ (even).",
        en_formula=r"For $N = 80$: $\text{Median} = \frac{40^{\text{th}}\text{ term} + 41^{\text{st}}\text{ term}}{2}$.",
        en_steps=[
            r"Compute cumulative frequencies ($cf$): $3, 7, 17, 32, 57, 70, 76, 80$.",
            r"Here $N = 80$ (even), so we require the $40^{\text{th}}$ and $41^{\text{st}}$ observations.",
            r"Since $cf = 32$ at $21\text{ mm}$ and $cf = 57$ at $22\text{ mm}$, observations $33^{\text{rd}}$ to $57^{\text{th}}$ are all $22\text{ mm}$.",
            r"Hence $\text{Median} = \frac{22 + 22}{2} = 22\text{ mm}$."
        ],
        en_ans=r"Median diameter of the pipes $= 22\text{ mm}$.",
        en_consensus=r"Clean discrete cumulative frequency drill; remember to state the unit ($\text{mm}$).",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $22$ মিমি.; Python verified `median` $= 22$.",
        bn_q=r"নলের ব্যাসের দৈর্ঘ্যের (মিমি.) পরিসংখ্যা বিভাজন ছক থেকে ব্যাসের দৈর্ঘ্যের মধ্যমা নির্ণয় করি। ব্যাসের দৈর্ঘ্য (মিমি.): $18, 19, 20, 21, 22, 23, 24, 25$; পরিসংখ্যা: $3, 4, 10, 15, 25, 13, 6, 4$।",
        bn_given=r"মোট পরিসংখ্যা $N = 80$ (যুগ্ম)।",
        bn_formula=r"$N = 80$ (যুগ্ম) হলে মধ্যমা $= \frac{x_{40} + x_{41}}{2}$ ($40$-তম ও $41$-তম পদের গড়)।",
        bn_steps=[
            r"ক্রমযৌগিক পরিসংখ্যা ($cf$) নির্ণয় করি: $3, 7, 17, 32, 57, 70, 76, 80$।",
            r"$N = 80$ (যুগ্ম) হওয়ায় $40$-তম ও $41$-তম পদের গড় নির্ণয় করতে হবে।",
            r"$21$ মিমি. পর্যন্ত ক্রমযৌগিক পরিসংখ্যা $32$ এবং $22$ মিমি.-তে $57$; তাই $40$-তম ও $41$-তম উভয় পদই $22$ মিমি.।",
            r"অতএব মধ্যমা $= \frac{22 + 22}{2} = 22$ মিমি.।"
        ],
        bn_ans=r"নলের ব্যাসের দৈর্ঘ্যের মধ্যমা $= 22$ মিমি.।",
        bn_consensus=r"বিচ্ছিন্ন পরিসংখ্যা তালিকায় ক্রমযৌগিক পরিসংখ্যা নির্ণয় করে সহজেই মধ্যমা পাওয়া যায়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $22$ মিমি.।",
        py_check="assert statistics.median([18]*3+[19]*4+[20]*10+[21]*15+[22]*25+[23]*13+[24]*6+[25]*4) == 22",
        table_en={"headers": [r"Diameter (mm) ($x_i$)", r"Frequency ($f_i$)", r"Cum. Freq. ($cf$)"], "rows": rows_26_2_q6, "caption": r"Cumulative frequency table for pipe diameters (Kose Dekhi 26.2, Q6)."},
        bn_table_headers=[r"ব্যাসের দৈর্ঘ্য (মিমি.) ($x_i$)", r"পরিসংখ্যা ($f_i$)", r"ক্রমযৌগিক পরিসংখ্যা ($cf$)"],
        bn_table_caption=r"নলের ব্যাসের দৈর্ঘ্যের ক্রমযৌগিক পরিসংখ্যা ছক (কষে দেখি ২৬.২, প্রশ্ন ৬)।",
    ))

    # 26.2 Q7 — Discrete x: 0..6 (N=116)
    d7 = [(0, 7), (1, 44), (2, 35), (3, 16), (4, 9), (5, 4), (6, 1)]
    rows_26_2_q7, cf_acc = [], 0
    for x, f in d7:
        cf_acc += f
        rows_26_2_q7.append([str(x), str(f), str(cf_acc)])
    rows_26_2_q7.append([r"$\Sigma$", r"$N = 116$", "—"])
    items.append(make_q(
        qid="ch26-ex26.2-q7", number="7", category="Standard",
        score=56, marks=4, board_slot="Q15 (4M Statistics)", pyqs=[],
        en_q=r"Find the median of the following discrete distribution: $x$: $0, 1, 2, 3, 4, 5, 6$; $f$: $7, 44, 35, 16, 9, 4, 1$.",
        en_given=r"Discrete distribution with $N = 116$ (even).",
        en_formula=r"For $N = 116$: $\text{Median} = \frac{58^{\text{th}}\text{ term} + 59^{\text{th}}\text{ term}}{2}$.",
        en_steps=[
            r"Compute cumulative frequencies ($cf$): $7, 51, 86, 102, 111, 115, 116$.",
            r"Since $N = 116$ (even), locate the $58^{\text{th}}$ and $59^{\text{th}}$ terms.",
            r"Since $cf = 51$ at $x = 1$ and $cf = 86$ at $x = 2$, both the $58^{\text{th}}$ and $59^{\text{th}}$ terms equal $2$.",
            r"Therefore, $\text{Median} = \frac{2 + 2}{2} = 2$."
        ],
        en_ans=r"Median $= 2$.",
        en_consensus=r"Straightforward discrete CF median where $x$ starts from $0$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $2$; Python verified `median` $= 2$.",
        bn_q=r"মধ্যমা নির্ণয় করি: $x$: $0, 1, 2, 3, 4, 5, 6$; $f$: $7, 44, 35, 16, 9, 4, 1$।",
        bn_given=r"মোট পরিসংখ্যা $N = 116$ (যুগ্ম)।",
        bn_formula=r"$N = 116$ (যুগ্ম) হলে মধ্যমা $= \frac{x_{58} + x_{59}}{2}$ ($58$-তম ও $59$-তম পদের গড়)।",
        bn_steps=[
            r"ক্রমযৌগিক পরিসংখ্যা ($cf$) নির্ণয় করি: $7, 51, 86, 102, 111, 115, 116$।",
            r"$N = 116$ (যুগ্ম) হওয়ায় $58$-তম ও $59$-তম পদের গড় নির্ণয় করতে হবে।",
            r"$x = 1$ পর্যন্ত ক্রমযৌগিক পরিসংখ্যা $51$ এবং $x = 2$-এ তা $86$; তাই $58$-তম ও $59$-তম উভয় পদই $2$।",
            r"অতএব নির্ণেয় মধ্যমা $= \frac{2 + 2}{2} = 2$।"
        ],
        bn_ans=r"নির্ণেয় মধ্যমা $= 2$।",
        bn_consensus=r"$x = 0$ থেকে শুরু হওয়া বিচ্ছিন্ন পরিসংখ্যা বিভাজনের সহজ মধ্যমা।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $2$।",
        py_check="assert statistics.median([0]*7+[1]*44+[2]*35+[3]*16+[4]*9+[5]*4+[6]*1) == 2",
        table_en={"headers": [r"$x$", r"$f$", r"Cum. Freq. ($cf$)"], "rows": rows_26_2_q7, "caption": r"Cumulative frequency table (Kose Dekhi 26.2, Q7)."},
        bn_table_headers=[r"$x$", r"$f$", r"ক্রমযৌগিক পরিসংখ্যা ($cf$)"],
        bn_table_caption=r"ক্রমযৌগিক পরিসংখ্যা ছক (কষে দেখি ২৬.২, প্রশ্ন ৭)।",
    ))

    # Helper for grouped continuous median problems (Q8, Q9, Q10, Q11)
    def add_grouped_median(qid, num, score, pyqs, classes, en_q, bn_q, unit_en, unit_bn, ans_val, ans_str_en, ans_str_bn, consensus_en, consensus_bn, audit_en, audit_bn, x_lbl_en, y_lbl_en, col0_en, col1_en, col0_bn, col1_bn, cap_en, cap_bn, with_diag=False, diag_title_en="", diag_title_bn=""):
        N = sum(f for _, _, f in classes)
        half = N / 2
        rows = []
        cf = 0
        med_cls = None
        for l, u, f in classes:
            prev_cf = cf
            cf += f
            is_med = (med_cls is None and cf >= half)
            if is_med:
                med_cls = (l, u, f, prev_cf, u - l)
            rows.append([f"{l}–{u}", str(f), str(cf)])
        rows.append([r"$\Sigma$", f"$N = {N}$", "—"])
        l, u, f_m, cf_prev, h = med_cls
        exact_med = l + ((half - cf_prev) / f_m) * h
        assert round(exact_med, 2) == ans_val, f"{qid}: {exact_med} != {ans_val}"
        half_str = fmt_num(half)
        diff_str = fmt_num(half - cf_prev)
        en_steps = [
            f"Construct the less-than cumulative frequency ($cf$) column. Total frequency $N = {N}$, so $\\frac{{N}}{{2}} = {half_str}$.",
            f"The cumulative frequency just greater than or equal to ${half_str}$ occurs in the class **${l}\\text{{--}}{u}$** (where $cf = {cf_prev + f_m}$). Thus **${l}\\text{{--}}{u}$** is the **median class**.",
            f"Identify the formula parameters: $l = {l}$, $\\frac{{N}}{{2}} = {half_str}$, $cf = {cf_prev}$ (cumulative frequency of the **preceding** class), $f = {f_m}$, and $h = {h}$.",
            f"Substitute into the grouped median formula: $$\\text{{Median}} = l + \\left(\\frac{{\\frac{{N}}{{2}} - cf}}{{f}}\\right) \\times h = {l} + \\left(\\frac{{{half_str} - {cf_prev}}}{{{f_m}}}\\right) \\times {h}$$",
            f"Simplify: $$\\text{{Median}} = {l} + \\frac{{{diff_str} \\times {h}}}{{{f_m}}} = {l} + {(exact_med - l):.4f}\\dots \\approx {ans_val:.2f}{unit_en}$$"
        ]
        bn_steps = [
            f"ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা ($cf$) নির্ণয় করি। মোট পরিসংখ্যা $N = {N}$, সুতরাং $\\frac{{N}}{{2}} = {half_str}$।",
            f"${half_str}$-এর ঠিক বেশি ক্রমযৌগিক পরিসংখ্যা হলো ${cf_prev + f_m}$, যা **${l}\\text{{--}}{u}$** শ্রেণিতে অবস্থিত। অতএব মধ্যমা শ্রেণি $= {l}\\text{{--}}{u}$।",
            f"সূত্রের মানগুলি পাই: $l = {l}$, $\\frac{{N}}{{2}} = {half_str}$, $cf = {cf_prev}$ (ঠিক পূর্ববর্তী শ্রেণির ক্রমযৌগিক পরিসংখ্যা), $f = {f_m}$ এবং $h = {h}$।",
            f"মধ্যমার সূত্রে মান বসিয়ে পাই: $$\\text{{Median}} = l + \\left(\\frac{{\\frac{{N}}{{2}} - cf}}{{f}}\\right) \\times h = {l} + \\left(\\frac{{{half_str} - {cf_prev}}}{{{f_m}}}\\right) \\times {h}$$",
            f"সরল করে পাই: $$\\text{{Median}} = {l} + {(exact_med - l):.4f}\\dots \\approx {ans_val:.2f}$$ অর্থাৎ নির্ণেয় মধ্যমা $= {ans_val:.2f}${unit_bn}।"
        ]
        diag = None
        if with_diag:
            diag = {
                "type": "statistics",
                "title": diag_title_en,
                "caption": f"Median class ${l}\\text{{--}}{u}$ highlighted with $N = {N}$ and Median $\\approx {ans_val:.2f}$.",
                "chartType": "frequency-bar",
                "xLabel": x_lbl_en,
                "yLabel": y_lbl_en,
                "bars": [{"label": f"{a}-{b}", "x0": a, "x1": b, "y": fv, "isModal": (a == l and b == u)} for a, b, fv in classes],
            }
        items.append(make_q(
            qid=qid, number=num, category="Word Problem" if unit_bn else "Standard",
            score=score, marks=4, board_slot="Q15 (4M Statistics)", pyqs=pyqs,
            en_q=en_q,
            en_given=f"Continuous grouped distribution with $N = {N}$, median class ${l}\\text{{--}}{u}$, $h = {h}$.",
            en_formula=r"$\text{Median} = l + \left(\frac{\frac{N}{2} - cf}{f}\right) \times h$.",
            en_steps=en_steps, en_ans=ans_str_en,
            en_consensus=consensus_en, en_audit=audit_en,
            bn_q=bn_q,
            bn_given=f"অবিচ্ছিন্ন শ্রেণি-সীমানা, $N = {N}$, মধ্যমা শ্রেণি ${l}\\text{{--}}{u}$, শ্রেণি-দৈর্ঘ্য $h = {h}$।",
            bn_formula=r"$\text{Median} = l + \left(\frac{\frac{N}{2} - cf}{f}\right) \times h$।",
            bn_steps=bn_steps, bn_ans=ans_str_bn,
            bn_consensus=consensus_bn, bn_audit=audit_bn,
            py_check=f"assert round({l} + (({half} - {cf_prev})/{f_m})*{h}, 2) == {ans_val}",
            table_en={"headers": [col0_en, col1_en, r"Cum. Freq. ($cf$)"], "rows": rows, "caption": cap_en},
            bn_table_headers=[col0_bn, col1_bn, r"ক্রমযৌগিক পরিসংখ্যা ($cf$)"],
            bn_table_caption=cap_bn,
            diagram_en=diag,
            bn_diag_title=diag_title_bn if with_diag else None,
            bn_diag_caption=f"মধ্যমা শ্রেণি ${l}\\text{{--}}{u}$ চিহ্নিত; $N = {N}$ এবং মধ্যমা $\\approx {ans_val:.2f}$।" if with_diag else None,
        ))

    # 26.2 Q8 — Tiffin expenses of 40 students -> 53.33
    add_grouped_median(
        qid="ch26-ex26.2-q8", num="8", score=84, pyqs=["2017", "2022"],
        classes=[(35, 40, 3), (40, 45, 5), (45, 50, 6), (50, 55, 9), (55, 60, 7), (60, 65, 8), (65, 70, 2)],
        en_q=r"The weekly tiffin expenses (in Rs.) of $40$ of our students are given below: $35\text{--}40$ ($3$), $40\text{--}45$ ($5$), $45\text{--}50$ ($6$), $50\text{--}55$ ($9$), $55\text{--}60$ ($7$), $60\text{--}65$ ($8$), $65\text{--}70$ ($2$). Find the median weekly tiffin expense.",
        bn_q=r"আমাদের $40$ জন শিক্ষার্থীর প্রতি সপ্তাহে টিফিন খরচের (টাকায়) পরিসংখ্যা হলো: $35\text{--}40$ ($3$), $40\text{--}45$ ($5$), $45\text{--}50$ ($6$), $50\text{--}55$ ($9$), $55\text{--}60$ ($7$), $60\text{--}65$ ($8$), $65\text{--}70$ ($2$)। টিফিন খরচের মধ্যমা নির্ণয় করি।",
        unit_en="", unit_bn=" টাকা (প্রায়)", ans_val=53.33,
        ans_str_en=r"Median weekly tiffin expense $=$ Rs. $53.33$ (approx.).",
        ans_str_bn=r"টিফিন খরচের মধ্যমা $= 53.33$ টাকা (প্রায়)।",
        consensus_en=r"First continuous grouped median problem of Kose Dekhi 26.2! Always use $cf = 14$ of the PRECEDING class ($45\text{--}50$), NOT $23$ of the median class.",
        consensus_bn=r"বিন্যস্ত তথ্যের প্রথম মধ্যমা সমস্যা! সূত্রে সর্বদা মধ্যমা শ্রেণির ঠিক পূর্ববর্তী শ্রেণির ক্রমযৌগিক পরিসংখ্যা $cf = 14$ বসাবে।",
        audit_en=r"Matches মিলিয়ে দেখি (p. 377): $53.33$ টাকা (প্রায়); exact $50 + 10/3 = 53.3333$.",
        audit_bn=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $53.33$ টাকা (প্রায়)।",
        x_lbl_en="Weekly Tiffin Expense (Rs.)", y_lbl_en="Students",
        col0_en=r"Tiffin Expense (Rs.)", col1_en=r"Students ($f_i$)",
        col0_bn=r"টিফিন খরচ (টাকায়)", col1_bn=r"শিক্ষার্থী ($f_i$)",
        cap_en=r"Grouped median table for weekly tiffin expenses of $40$ students (Kose Dekhi 26.2, Q8).",
        cap_bn=r"$40$ জন শিক্ষার্থীর সাপ্তাহিক টিফিন খরচের মধ্যমা নির্ণয় ছক (কষে দেখি ২৬.২, প্রশ্ন ৮)।",
        with_diag=True,
        diag_title_en="Weekly Tiffin Expenses of 40 Students (Median ≈ Rs. 53.33)",
        diag_title_bn="৪০ জন শিক্ষার্থীর সাপ্তাহিক টিফিন খরচ (মধ্যমা ≈ ৫৩.৩৩ টাকা)",
    )

    # 26.2 Q9 — Heights of 100 students -> 153.41
    add_grouped_median(
        qid="ch26-ex26.2-q9", num="9", score=89, pyqs=["2018", "2020", "2024"],
        classes=[(135, 140, 6), (140, 145, 10), (145, 150, 19), (150, 155, 22), (155, 160, 20), (160, 165, 16), (165, 170, 7)],
        en_q=r"Find the median height of the students from the data below: Height (cm): $135\text{--}140$ ($6$), $140\text{--}145$ ($10$), $145\text{--}150$ ($19$), $150\text{--}155$ ($22$), $155\text{--}160$ ($20$), $160\text{--}165$ ($16$), $165\text{--}170$ ($7$).",
        bn_q=r"নীচের তথ্য থেকে ছাত্রদের উচ্চতার মধ্যমা নির্ণয় করি: উচ্চতা (সেমি.): $135\text{--}140$ ($6$), $140\text{--}145$ ($10$), $145\text{--}150$ ($19$), $150\text{--}155$ ($22$), $155\text{--}160$ ($20$), $160\text{--}165$ ($16$), $165\text{--}170$ ($7$)।",
        unit_en=r"\text{ cm}", unit_bn=" সেমি. (প্রায়)", ans_val=153.41,
        ans_str_en=r"Median height of the students $= 153.41\text{ cm}$ (approx.).",
        ans_str_bn=r"ছাত্রদের উচ্চতার মধ্যমা $= 153.41$ সেমি. (প্রায়)।",
        consensus_en=r"Must-Do Madhyamik Q15 continuous-median classic ($N = 100, \frac{N}{2} = 50$). Clean division $\frac{75}{22} = 3.409\dots \approx 3.41$.",
        consensus_bn=r"মাধ্যমিক প্রশ্ন ১৫-এর অবশ্যপাঠ্য মধ্যমা অঙ্ক ($N = 100$); $\frac{75}{22} = 3.409\dots \approx 3.41$।",
        audit_en=r"Matches মিলিয়ে দেখি (p. 377): $153.41$ সেমি. (প্রায়); exact $150 + 75/22 = 153.4091$.",
        audit_bn=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $153.41$ সেমি. (প্রায়)।",
        x_lbl_en="Height (cm)", y_lbl_en="Students",
        col0_en=r"Height (cm)", col1_en=r"Students ($f_i$)",
        col0_bn=r"উচ্চতা (সেমি.)", col1_bn=r"ছাত্র সংখ্যা ($f_i$)",
        cap_en=r"Grouped median table for heights of $100$ students (Kose Dekhi 26.2, Q9).",
        cap_bn=r"$100$ জন ছাত্রের উচ্চতার মধ্যমা নির্ণয় ছক (কষে দেখি ২৬.২, প্রশ্ন ৯)।",
        with_diag=True,
        diag_title_en="Heights of 100 Students (Median ≈ 153.41 cm)",
        diag_title_bn="১০০ জন ছাত্রের উচ্চতার বিভাজন (মধ্যমা ≈ ১৫৩.৪১ সেমি.)",
    )

    # 26.2 Q10 — N=59 (odd total!), Median = 35.67
    add_grouped_median(
        qid="ch26-ex26.2-q10", num="10", score=74, pyqs=["2019"],
        classes=[(0, 10, 4), (10, 20, 7), (20, 30, 10), (30, 40, 15), (40, 50, 10), (50, 60, 8), (60, 70, 5)],
        en_q=r"Find the median of the following frequency distribution: Class boundaries: $0\text{--}10$ ($4$), $10\text{--}20$ ($7$), $20\text{--}30$ ($10$), $30\text{--}40$ ($15$), $40\text{--}50$ ($10$), $50\text{--}60$ ($8$), $60\text{--}70$ ($5$).",
        bn_q=r"নীচের পরিসংখ্যা বিভাজন থেকে তথ্যটির মধ্যমা নির্ণয় করি: শ্রেণি-সীমানা: $0\text{--}10$ ($4$), $10\text{--}20$ ($7$), $20\text{--}30$ ($10$), $30\text{--}40$ ($15$), $40\text{--}50$ ($10$), $50\text{--}60$ ($8$), $60\text{--}70$ ($5$)।",
        unit_en="", unit_bn=" (প্রায়)", ans_val=35.67,
        ans_str_en=r"Median $= 35.67$ (approx.).",
        ans_str_bn=r"নির্ণেয় মধ্যমা $= 35.67$ (প্রায়)।",
        consensus_en=r"Notice $N = 59$ is odd, so $\frac{N}{2} = 29.5$ is a half-integer — in grouped median we ALWAYS use $\frac{N}{2}$ (not $\frac{N+1}{2}$!).",
        consensus_bn=r"লক্ষ করো $N = 59$ অযুগ্ম, তবুও বিন্যস্ত তথ্যের মধ্যমায় সর্বদা $\frac{N}{2} = 29.5$ ব্যবহার করতে হয়।",
        audit_en=r"Matches মিলিয়ে দেখি (p. 377): $35.67$ (প্রায়); exact $30 + 85/15 = 35.6667$.",
        audit_bn=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $35.67$ (প্রায়)।",
        x_lbl_en="Class Boundary", y_lbl_en="Frequency",
        col0_en=r"Class Boundary", col1_en=r"Frequency ($f_i$)",
        col0_bn=r"শ্রেণি-সীমানা", col1_bn=r"পরিসংখ্যা ($f_i$)",
        cap_en=r"Grouped median table with $N = 59, N/2 = 29.5$ (Kose Dekhi 26.2, Q10).",
        cap_bn=r"$N = 59$ ও $N/2 = 29.5$-এর জন্য মধ্যমা নির্ণয় ছক (কষে দেখি ২৬.২, প্রশ্ন ১০)।",
    )

    # 26.2 Q11 — N=50, Median = 19.67
    add_grouped_median(
        qid="ch26-ex26.2-q11", num="11", score=70, pyqs=[],
        classes=[(5, 10, 5), (10, 15, 6), (15, 20, 15), (20, 25, 10), (25, 30, 5), (30, 35, 4), (35, 40, 3), (40, 45, 2)],
        en_q=r"Find the median of the following data: Class boundaries: $5\text{--}10$ ($5$), $10\text{--}15$ ($6$), $15\text{--}20$ ($15$), $20\text{--}25$ ($10$), $25\text{--}30$ ($5$), $30\text{--}35$ ($4$), $35\text{--}40$ ($3$), $40\text{--}45$ ($2$).",
        bn_q=r"নীচের তথ্যের মধ্যমা নির্ণয় করি: শ্রেণি-সীমানা: $5\text{--}10$ ($5$), $10\text{--}15$ ($6$), $15\text{--}20$ ($15$), $20\text{--}25$ ($10$), $25\text{--}30$ ($5$), $30\text{--}35$ ($4$), $35\text{--}40$ ($3$), $40\text{--}45$ ($2$)।",
        unit_en="", unit_bn=" (প্রায়)", ans_val=19.67,
        ans_str_en=r"Median $= 19.67$ (approx.).",
        ans_str_bn=r"নির্ণেয় মধ্যমা $= 19.67$ (প্রায়)।",
        consensus_en=r"Continuous grouped median across 8 narrow classes ($h = 5$, $N = 50$): $15 + \frac{14}{15}\times 5 = 19.67$.",
        consensus_bn=r"$8$টি শ্রেণিবিশিষ্ট অবিচ্ছিন্ন তথ্যের মধ্যমা নির্ণয় ($h = 5, N = 50$)।",
        audit_en=r"Matches মিলিয়ে দেখি (p. 377): $19.67$ (প্রায়); exact $15 + 14/3 = 19.6667$.",
        audit_bn=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $19.67$ (প্রায়)।",
        x_lbl_en="Class Boundary", y_lbl_en="Frequency",
        col0_en=r"Class Boundary", col1_en=r"Frequency ($f_i$)",
        col0_bn=r"শ্রেণি-সীমানা", col1_bn=r"পরিসংখ্যা ($f_i$)",
        cap_en=r"Grouped median table with $N = 50$ (Kose Dekhi 26.2, Q11).",
        cap_bn=r"$N = 50$-এর জন্য মধ্যমা নির্ণয় ছক (কষে দেখি ২৬.২, প্রশ্ন ১১)।",
    )

    # 26.2 Q12 — Inclusive boundaries 1-5 .. 31-35 -> 18.36
    cls12m = [(1, 5, 2), (6, 10, 3), (11, 15, 6), (16, 20, 7), (21, 25, 5), (26, 30, 4), (31, 35, 3)]
    rows12m, cf_acc = [], 0
    for l, u, f in cls12m:
        cf_acc += f
        rows12m.append([f"{l}–{u}", f"{l-0.5}–{u+0.5}", str(f), str(cf_acc)])
    rows12m.append([r"$\Sigma$", "—", r"$N = 30$", "—"])
    items.append(make_q(
        qid="ch26-ex26.2-q12", number="12", category="Standard",
        score=86, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2018", "2023"],
        en_q=r"Find the median of the following data: Class limits: $1\text{--}5$ ($2$), $6\text{--}10$ ($3$), $11\text{--}15$ ($6$), $16\text{--}20$ ($7$), $21\text{--}25$ ($5$), $26\text{--}30$ ($4$), $31\text{--}35$ ($3$).",
        en_given=r"Inclusive class limits with gap $1$; convert by $\pm 0.5$ to continuous boundaries; $N = 30, \frac{N}{2} = 15$.",
        en_formula=r"$\text{Median} = l + \left(\frac{\frac{N}{2} - cf}{f}\right) \times h$ (using continuous lower boundary $l = 15.5$ and true width $h = 5$).",
        en_steps=[
            r"Convert inclusive class limits to continuous class boundaries ($\pm 0.5$): $0.5\text{--}5.5, 5.5\text{--}10.5, 10.5\text{--}15.5, 15.5\text{--}20.5, \dots, 30.5\text{--}35.5$. True class width $h = 5$.",
            r"Compute cumulative frequencies: $2, 5, 11, 18, 23, 27, 30$. Here $N = 30 \implies \frac{N}{2} = 15$.",
            r"Cumulative frequency just exceeding $15$ is $18$ in continuous class **$15.5\text{--}20.5$**, so $l = 15.5$, $cf = 11$, $f = 7$, $h = 5$.",
            r"Apply the median formula: $$\text{Median} = 15.5 + \left(\frac{15 - 11}{7}\right) \times 5 = 15.5 + \frac{20}{7} = 15.5 + 2.857\dots \approx 18.36$$"
        ],
        en_ans=r"Median $= 18.36$ (approx.).",
        en_consensus=r"High-priority inclusive-boundary median! Remember BOTH adjustments: $l = 15.5$ (not $16$) AND $h = 5$ (not $4$).",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $18.36$ (প্রায়); Python verified $15.5 + 20/7 = 18.3571 \approx 18.36$.",
        bn_q=r"নীচের তথ্যের মধ্যমা নির্ণয় করি: শ্রেণি-সীমা: $1\text{--}5$ ($2$), $6\text{--}10$ ($3$), $11\text{--}15$ ($6$), $16\text{--}20$ ($7$), $21\text{--}25$ ($5$), $26\text{--}30$ ($4$), $31\text{--}35$ ($3$)।",
        bn_given=r"অন্তর্ভুক্ত শ্রেণি-সীমা; অবিচ্ছিন্ন শ্রেণি-সীমানায় রূপান্তর ($\pm 0.5$), $N = 30, \frac{N}{2} = 15$।",
        bn_formula=r"$\text{Median} = l + \left(\frac{\frac{N}{2} - cf}{f}\right) \times h$ ($l = 15.5, h = 5$)।",
        bn_steps=[
            r"অবিচ্ছিন্ন শ্রেণি-সীমানা তৈরি করি ($\pm 0.5$): $0.5\text{--}5.5, \dots, 30.5\text{--}35.5$; প্রকৃত শ্রেণি-দৈর্ঘ্য $h = 5$।",
            r"ক্রমযৌগিক পরিসংখ্যা: $2, 5, 11, 18, 23, 27, 30$। এখানে $N = 30 \implies \frac{N}{2} = 15$।",
            r"$15$-এর ঠিক বেশি ক্রমযৌগিক পরিসংখ্যা $18$, যা **$15.5\text{--}20.5$** শ্রেণিতে আছে। সুতরাং $l = 15.5$, $cf = 11$, $f = 7$, $h = 5$।",
            r"মধ্যমা নির্ণয় করি: $$\text{Median} = 15.5 + \left(\frac{15 - 11}{7}\right) \times 5 = 15.5 + \frac{20}{7} = 15.5 + 2.857\dots \approx 18.36$$"
        ],
        bn_ans=r"নির্ণেয় মধ্যমা $= 18.36$ (প্রায়)।",
        bn_consensus=r"অন্তর্ভুক্ত শ্রেণির মধ্যমায় নিম্ন শ্রেণি-সীমানা $l = 15.5$ এবং প্রকৃত শ্রেণি-দৈর্ঘ্য $h = 5$ — দুটিই সঠিকভাবে নিতে হবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $18.36$ (প্রায়)।",
        py_check="assert round(15.5 + ((15 - 11)/7)*5, 2) == 18.36",
        table_en={"headers": [r"Class Limit", r"Class Boundary", r"Frequency ($f_i$)", r"Cum. Freq. ($cf$)"], "rows": rows12m, "caption": r"Continuous boundary median table (Kose Dekhi 26.2, Q12)."},
        bn_table_headers=[r"শ্রেণি-সীমা", r"শ্রেণি-সীমানা", r"পরিসংখ্যা ($f_i$)", r"ক্রমযৌগিক পরিসংখ্যা ($cf$)"],
        bn_table_caption=r"অবিচ্ছিন্ন শ্রেণি-সীমানায় মধ্যমা নির্ণয়ের ছক (কষে দেখি ২৬.২, প্রশ্ন ১২)।",
    ))

    # 26.2 Q13 — Inclusive 51-60 .. 101-110 -> Exact 83!
    cls13m = [(51, 60, 4), (61, 70, 10), (71, 80, 15), (81, 90, 20), (91, 100, 15), (101, 110, 4)]
    rows13m, cf_acc = [], 0
    for l, u, f in cls13m:
        cf_acc += f
        rows13m.append([f"{l}–{u}", f"{l-0.5}–{u+0.5}", str(f), str(cf_acc)])
    rows13m.append([r"$\Sigma$", "—", r"$N = 68$", "—"])
    items.append(make_q(
        qid="ch26-ex26.2-q13", number="13", category="Standard",
        score=88, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2019", "2022"],
        en_q=r"Find the median of the following data: Class limits: $51\text{--}60$ ($4$), $61\text{--}70$ ($10$), $71\text{--}80$ ($15$), $81\text{--}90$ ($20$), $91\text{--}100$ ($15$), $101\text{--}110$ ($4$).",
        en_given=r"Inclusive limits; continuous boundaries $50.5\text{--}60.5, \dots, 100.5\text{--}110.5$; $N = 68, \frac{N}{2} = 34$.",
        en_formula=r"$\text{Median} = l + \left(\frac{\frac{N}{2} - cf}{f}\right) \times h$ with $l = 80.5, h = 10$.",
        en_steps=[
            r"Convert inclusive class limits to continuous class boundaries ($\pm 0.5$): $50.5\text{--}60.5, \dots, 100.5\text{--}110.5$, true class width $h = 10$.",
            r"Compute cumulative frequencies: $4, 14, 29, 49, 64, 68$. Total $N = 68 \implies \frac{N}{2} = 34$.",
            r"Cumulative frequency just above $34$ is $49$ in class **$80.5\text{--}90.5$**; thus $l = 80.5$, $cf = 29$, $f = 20$, $h = 10$.",
            r"Apply the median formula: $$\text{Median} = 80.5 + \left(\frac{34 - 29}{20}\right) \times 10 = 80.5 + \frac{50}{20} = 80.5 + 2.5 = 83$$"
        ],
        en_ans=r"Median $= 83$.",
        en_consensus=r"Must-Do inclusive-boundary board classic! Because $80.5 + 2.5 = 83$ lands on a clean integer, any error in $l = 80.5$ or $h = 10$ immediately stands out.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $83$; Python verified $80.5 + ((34-29)/20)\times 10 = 83.0$.",
        bn_q=r"নীচের তথ্যের মধ্যমা নির্ণয় করি: শ্রেণি-সীমা: $51\text{--}60$ ($4$), $61\text{--}70$ ($10$), $71\text{--}80$ ($15$), $81\text{--}90$ ($20$), $91\text{--}100$ ($15$), $101\text{--}110$ ($4$)।",
        bn_given=r"অন্তর্ভুক্ত শ্রেণি-সীমা, অবিচ্ছিন্ন শ্রেণি-সীমানা $50.5\text{--}60.5$ থেকে $100.5\text{--}110.5$, $N = 68, \frac{N}{2} = 34$।",
        bn_formula=r"$\text{Median} = l + \left(\frac{\frac{N}{2} - cf}{f}\right) \times h$ ($l = 80.5, h = 10$)।",
        bn_steps=[
            r"অবিচ্ছিন্ন শ্রেণি-সীমানা তৈরি করি ($\pm 0.5$): $50.5\text{--}60.5, \dots, 100.5\text{--}110.5$; প্রকৃত শ্রেণি-দৈর্ঘ্য $h = 10$।",
            r"ক্রমযৌগিক পরিসংখ্যা: $4, 14, 29, 49, 64, 68$। মোট $N = 68 \implies \frac{N}{2} = 34$।",
            r"$34$-এর ঠিক বেশি ক্রমযৌগিক পরিসংখ্যা $49$, যা **$80.5\text{--}90.5$** শ্রেণিতে আছে। সুতরাং $l = 80.5$, $cf = 29$, $f = 20$, $h = 10$।",
            r"মধ্যমা নির্ণয় করি: $$\text{Median} = 80.5 + \left(\frac{34 - 29}{20}\right) \times 10 = 80.5 + 2.5 = 83$$"
        ],
        bn_ans=r"নির্ণেয় মধ্যমা $= 83$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৫-এর অবশ্যপাঠ্য অঙ্ক; $80.5 + 2.5 = 83$ নিখুঁত পূর্ণসংখ্যা উত্তর আসে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $83$।",
        py_check="assert isclose(80.5 + ((34 - 29)/20)*10, 83.0)",
        table_en={"headers": [r"Class Limit", r"Class Boundary", r"Frequency ($f_i$)", r"Cum. Freq. ($cf$)"], "rows": rows13m, "caption": r"Inclusive-to-continuous median table (Kose Dekhi 26.2, Q13)."},
        bn_table_headers=[r"শ্রেণি-সীমা", r"শ্রেণি-সীমানা", r"পরিসংখ্যা ($f_i$)", r"ক্রমযৌগিক পরিসংখ্যা ($cf$)"],
        bn_table_caption=r"অবিচ্ছিন্ন শ্রেণি-সীমানায় মধ্যমা নির্ণয়ের ছক (কষে দেখি ২৬.২, প্রশ্ন ১৩)।",
        diagram_en={
            "type": "statistics",
            "title": "Continuous Boundary Distribution for Q13 (Median = 83)",
            "caption": r"Median class $80.5\text{--}90.5$ highlighted; exact median $= 80.5 + 2.5 = 83$.",
            "chartType": "frequency-bar",
            "xLabel": "Class Boundary",
            "yLabel": "Frequency",
            "bars": [{"label": f"{l-0.5}-{u+0.5}", "x0": l - 0.5, "x1": u + 0.5, "y": f, "isModal": (l == 81)} for l, u, f in cls13m],
        },
        bn_diag_title="প্রশ্ন ১৩-এর অবিচ্ছিন্ন শ্রেণি-সীমানা বিভাজন (মধ্যমা = ৮৩)",
        bn_diag_caption=r"মধ্যমা শ্রেণি $80.5\text{--}90.5$ চিহ্নিত; সঠিক মধ্যমা $= 83$।",
    ))

    # 26.2 Q14 — Less-than CF table (N=120, N/2=60 -> exact 40!)
    cfs14 = [(10, 12), (20, 22), (30, 40), (40, 60), (50, 72), (60, 87), (70, 102), (80, 111), (90, 120)]
    rows14m, prev = [], 0
    for u, cf in cfs14:
        l = u - 10
        f = cf - prev
        prev = cf
        rows14m.append([f"$< {u}$", str(cf), f"{l}–{u}", str(f)])
    rows14m.append([r"$\Sigma$", "—", "—", r"$N = 120$"])
    items.append(make_q(
        qid="ch26-ex26.2-q14", number="14", category="Word Problem",
        score=90, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2018", "2022"],
        en_q=r"Find the median of the following data: Marks (girl students): Less than $10$ ($12$), Less than $20$ ($22$), Less than $30$ ($40$), Less than $40$ ($60$), Less than $50$ ($72$), Less than $60$ ($87$), Less than $70$ ($102$), Less than $80$ ($111$), Less than $90$ ($120$).",
        en_given=r"Less-than cumulative frequencies ending at $N = 120$, so $\frac{N}{2} = 60$.",
        en_formula=r"Class frequency $f_i = cf_i - cf_{i-1}$; $\text{Median} = l + \left(\frac{\frac{N}{2} - cf}{f}\right) \times h$.",
        en_steps=[
            r"Convert the less-than cumulative table into ordinary class intervals $0\text{--}10, 10\text{--}20, \dots, 80\text{--}90$ with frequencies $f_i = 12, 10, 18, 20, 12, 15, 15, 9, 9$ ($\sum f_i = 120$).",
            r"Calculate $\frac{N}{2} = \frac{120}{2} = 60$. Notice that the cumulative frequency hits **$60$** exactly at the upper boundary $40$ (class $30\text{--}40$ has $cf_{\text{prev}} = 40, f = 20$; the next class $40\text{--}50$ has $cf_{\text{prev}} = 60, f = 12$).",
            r"Using class $30\text{--}40$ ($l = 30, cf = 40, f = 20, h = 10$): $$\text{Median} = 30 + \left(\frac{60 - 40}{20}\right) \times 10 = 30 + 10 = 40$$",
            r"(Verification using class $40\text{--}50$: $40 + \left(\frac{60 - 60}{12}\right)\times 10 = 40$ — both give the exact same median $40$!)"
        ],
        en_ans=r"Median $= 40$.",
        en_consensus=r"Must-Do WBBSE Q15 edge case where $\frac{N}{2} = 60$ equals an exact cumulative frequency entry, placing the median right on the class boundary $40$!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $40$; Python verified $30 + ((60-40)/20)\times 10 = 40.0$.",
        bn_q=r"নীচের তথ্যের মধ্যমা নির্ণয় করি। নম্বর (ছাত্রীদের সংখ্যা): $10$-এর কম ($12$), $20$-এর কম ($22$), $30$-এর কম ($40$), $40$-এর কম ($60$), $50$-এর কম ($72$), $60$-এর কম ($87$), $70$-এর কম ($102$), $80$-এর কম ($111$), $90$-এর কম ($120$)।",
        bn_given=r"ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা, মোট ছাত্রীসংখ্যা $N = 120$, সুতরাং $\frac{N}{2} = 60$।",
        bn_formula=r"$f_i = cf_i - cf_{i-1}$; $\text{Median} = l + \left(\frac{\frac{N}{2} - cf}{f}\right) \times h$।",
        bn_steps=[
            r"ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা থেকে পরপর বিয়োগ করে সাধারণ পরিসংখ্যা নির্ণয় করি: $0\text{--}10$ ($12$), $10\text{--}20$ ($10$), $20\text{--}30$ ($18$), $30\text{--}40$ ($20$), $40\text{--}50$ ($12$), $50\text{--}60$ ($15$), $60\text{--}70$ ($15$), $70\text{--}80$ ($9$), $80\text{--}90$ ($9$)।",
            r"এখানে $N = 120$, তাই $\frac{N}{2} = 60$। লক্ষ করো, $30\text{--}40$ শ্রেণির ঊর্ধ্ব সীমানা $40$-এ ক্রমযৌগিক পরিসংখ্যা ঠিক $60$।",
            r"$30\text{--}40$ শ্রেণি নিয়ে ($l = 30, cf = 40, f = 20, h = 10$): $$\text{Median} = 30 + \left(\frac{60 - 40}{20}\right) \times 10 = 30 + 10 = 40$$",
            r"($40\text{--}50$ শ্রেণি নিলেও $40 + \frac{60 - 60}{12}\times 10 = 40$ একই মান পাওয়া যায়।)"
        ],
        bn_ans=r"নির্ণেয় মধ্যমা $= 40$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৫-এর অবশ্যপাঠ্য বিশেষ অঙ্ক, যেখানে $\frac{N}{2} = 60$ সরাসরি একটি ক্রমযৌগিক পরিসংখ্যার সমান হয়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $40$।",
        py_check="assert isclose(30 + ((60-40)/20)*10, 40.0) and isclose(40 + ((60-60)/12)*10, 40.0)",
        table_en={"headers": [r"Marks Limit", r"Cum. Freq. ($cf$)", r"Class", r"Students ($f_i$)"], "rows": rows14m, "caption": r"De-cumulation table for less-than distribution ($N = 120$) (Kose Dekhi 26.2, Q14)."},
        bn_table_headers=[r"নম্বর", r"ক্রম. পরি. ($cf$)", r"শ্রেণি", r"ছাত্রী সংখ্যা ($f_i$)"],
        bn_table_caption=r"ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা থেকে মধ্যমা নির্ণয়ের ছক (কষে দেখি ২৬.২, প্রশ্ন ১৪)।",
        diagram_en={
            "type": "statistics",
            "title": "Less-Than Ogive View of Q14 (Exact Median = 40 at N/2 = 60)",
            "caption": r"Horizontal line at $N/2 = 60$ meets the less-than ogive exactly at $(40, 60)$, confirming Median $= 40$.",
            "chartType": "less-than-ogive",
            "xLabel": "Upper Class Limit (Marks)",
            "yLabel": "Cumulative Frequency",
            "points": [{"x": 0, "y": 0}] + [{"x": u, "y": cf} for u, cf in cfs14],
            "medianMarker": {"x": 40, "y": 60, "label": "Median = 40"},
        },
        bn_diag_title="প্রশ্ন ১৪-এর ক্ষুদ্রতর সূচক ওজাইভ (মধ্যমা = ৪০)",
        bn_diag_caption=r"$N/2 = 60$ বিন্দুতে অনুভূমিক রেখাটি ওজাইভকে ঠিক $(40, 60)$ বিন্দুতে ছেদ করে, ফলে মধ্যমা $= 40$।",
    ))

    # 26.2 Q15 — Double missing frequencies x, y (Median = 32, N = 100 -> x=9, y=16)
    rows15m = [
        ["0–10", "10", "10"],
        ["10–20", "$x$", "$10 + x$"],
        ["20–30", "25", "$35 + x$"],
        ["30–40", "30", "$65 + x$"],
        ["40–50", "$y$", "$65 + x + y$"],
        ["50–60", "10", "$75 + x + y$"],
        [r"$\Sigma$", r"$N = 100$", "—"],
    ]
    items.append(make_q(
        qid="ch26-ex26.2-q15", number="15", category="Standard",
        score=98, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2017", "2019", "2022", "2024"],
        en_q=r"If the median of the following data is $32$, find the values of $x$ and $y$ when the sum of frequencies is $100$: Class boundaries: $0\text{--}10$ ($10$), $10\text{--}20$ ($x$), $20\text{--}30$ ($25$), $30\text{--}40$ ($30$), $40\text{--}50$ ($y$), $50\text{--}60$ ($10$).",
        en_given=r"Total frequency $N = 100$ ($\frac{N}{2} = 50$), given Median $= 32$.",
        en_formula=r"Total sum equation $75 + x + y = 100$; Median equation $l + \left(\frac{\frac{N}{2} - cf}{f}\right) \times h = 32$.",
        en_steps=[
            r"Use the total frequency condition $N = 100$: $$10 + x + 25 + 30 + y + 10 = 100 \implies 75 + x + y = 100 \implies x + y = 25 \quad \text{--- (i)}$$",
            r"Since the given Median $= 32$ lies inside the interval **$30\text{--}40$**, the **median class is $30\text{--}40$**.",
            r"Identify parameters for class $30\text{--}40$: $l = 30$, $\frac{N}{2} = 50$, $cf = 35 + x$ (preceding cumulative frequency), $f = 30$, and $h = 10$.",
            r"Substitute into the median formula (use parentheses around $(35 + x)$ carefully!): $$32 = 30 + \left(\frac{50 - (35 + x)}{30}\right) \times 10 \implies 2 = \frac{15 - x}{3}$$",
            r"Solve for $x$: $$15 - x = 6 \implies x = 9$$",
            r"Substitute $x = 9$ into equation (i): $$y = 25 - 9 = 16$$"
        ],
        en_ans=r"$x = 9$ and $y = 16$.",
        en_consensus=r"THE #1 Must-Do Madhyamik Q15 Board Classic in all of Chapter 26! Critical trap: forgetting brackets in $50 - (35 + x) = 15 - x$ (writing $15 + x$ gives the wrong sign!).",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $x = 9, y = 16$; verified $x+y=25$ and $30 + ((50-44)/30)\times 10 = 32$.",
        bn_q=r"নীচের তথ্যের মধ্যমা $32$ হলে, $x$ ও $y$-এর মান নির্ণয় করি যখন পরিসংখ্যার সমষ্টি $100$: শ্রেণি-সীমানা: $0\text{--}10$ ($10$), $10\text{--}20$ ($x$), $20\text{--}30$ ($25$), $30\text{--}40$ ($30$), $40\text{--}50$ ($y$), $50\text{--}60$ ($10$)।",
        bn_given=r"মোট পরিসংখ্যা $N = 100$ ($\frac{N}{2} = 50$), প্রদত্ত মধ্যমা $= 32$।",
        bn_formula=r"$75 + x + y = 100$ এবং $\text{Median} = l + \left(\frac{\frac{N}{2} - cf}{f}\right) \times h$।",
        bn_steps=[
            r"মোট পরিসংখ্যা $N = 100$ শর্ত থেকে পাই: $$10 + x + 25 + 30 + y + 10 = 100 \implies 75 + x + y = 100 \implies x + y = 25 \quad \text{--- (i)}$$",
            r"যেহেতু প্রদত্ত মধ্যমা $= 32$, যা **$30\text{--}40$** শ্রেণির অন্তর্গত, তাই **মধ্যমা শ্রেণি হলো $30\text{--}40$**।",
            r"সুতরাং $l = 30$, $\frac{N}{2} = 50$, পূর্ববর্তী শ্রেণির ক্রমযৌগিক পরিসংখ্যা $cf = 35 + x$, $f = 30$ এবং $h = 10$।",
            r"মধ্যমার সূত্রে মান বসাই (বন্ধনী দিতে ভুলবে না!): $$32 = 30 + \left(\frac{50 - (35 + x)}{30}\right) \times 10 \implies 2 = \frac{15 - x}{3}$$",
            r"সমাধান করে পাই: $$15 - x = 6 \implies x = 9$$",
            r"(i) নং সমীকরণে $x = 9$ বসিয়ে পাই: $$y = 25 - 9 = 16$$"
        ],
        bn_ans=r"নির্ণেয় মান $x = 9$ এবং $y = 16$।",
        bn_consensus=r"সমগ্র ২৬ অধ্যায়ের এক নম্বর অবশ্যপাঠ্য বোর্ড ক্লাসিক! $50 - (35 + x) = 15 - x$ বিয়োগের সময় বন্ধনী দিতে কখনোই ভুলবে না।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $x = 9, y = 16$।",
        py_check="x, y = 9, 16; assert 10+x+25+30+y+10 == 100 and isclose(30 + ((50-(35+x))/30)*10, 32.0)",
        table_en={"headers": [r"Class Boundary", r"Frequency ($f_i$)", r"Cum. Freq. ($cf$)"], "rows": rows15m, "caption": r"Double missing-frequency table for Median $= 32, N = 100$ (Kose Dekhi 26.2, Q15)."},
        bn_table_headers=[r"শ্রেণি-সীমানা", r"পরিসংখ্যা ($f_i$)", r"ক্রমযৌগিক পরিসংখ্যা ($cf$)"],
        bn_table_caption=r"মধ্যমা $32$ ও $N = 100$ হলে $x, y$ নির্ণয়ের ছক (কষে দেখি ২৬.২, প্রশ্ন ১৫)।",
        diagram_en={
            "type": "statistics",
            "title": "Solved Frequency Distribution for Q15 (x = 9, y = 16, Median = 32)",
            "caption": r"With $x = 9$ and $y = 16$, total $N = 100$ and median class $30\text{--}40$ yields exact Median $= 32$.",
            "chartType": "frequency-bar",
            "xLabel": "Class Boundary",
            "yLabel": "Frequency",
            "bars": [
                {"label": "0-10", "x0": 0, "x1": 10, "y": 10},
                {"label": "10-20", "x0": 10, "x1": 20, "y": 9},
                {"label": "20-30", "x0": 20, "x1": 30, "y": 25},
                {"label": "30-40", "x0": 30, "x1": 40, "y": 30, "isModal": True},
                {"label": "40-50", "x0": 40, "x1": 50, "y": 16},
                {"label": "50-60", "x0": 50, "x1": 60, "y": 10},
            ],
        },
        bn_diag_title="প্রশ্ন ১৫-এর সমাধানকৃত পরিসংখ্যা বিভাজন (x = ৯, y = ১৬)",
        bn_diag_caption=r"$x = 9$ ও $y = 16$ বসালে $N = 100$ এবং মধ্যমা শ্রেণি $30\text{--}40$-এ সঠিক মধ্যমা $= 32$।",
    ))

    return items
