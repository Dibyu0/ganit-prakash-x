"""
Helper module for Chapter 26 (Statistics) — Exercises 26.3 (Ogive) and 26.4 (Mode & Objectives/SA).
Covers 100% of Ex 26.3 Q1–Q4 (every one with interactive `statistics` ogive plots) and
Ex 26.4 Q1–Q8 (every one with interactive `histogram-mode` plots) + Q9(A)(B)(C) + Q10(i)–(v).
Verified verbatim against official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি, p. 377).
"""

from collections import Counter
from ch26_part1 import make_q


def build_ex_26_3():
    items = []

    # 26.3 Q1 — Less-than ogive for 100 village shops
    cls1 = [(0, 50, 10), (50, 100, 16), (100, 150, 28), (150, 200, 22), (200, 250, 18), (250, 300, 6)]
    rows1, pts1, cf = [], [{"x": 0, "y": 0}], 0
    for l, u, f in cls1:
        cf += f
        pts1.append({"x": u, "y": cf})
        rows1.append([f"{l}–{u}", str(f), f"$< {u}$", str(cf), f"$({u}, {cf})$"])
    rows1.append([r"$\Sigma$", r"$N = 100$", "—", "—", "—"])
    items.append(make_q(
        qid="ch26-ex26.3-q1", number="1", category="Word Problem",
        score=82, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2017", "2020"],
        en_q=r"The daily profit (in Rs.) of $100$ shops in our village is given below: Profit per shop (Rs.): $0\text{--}50$ ($10$), $50\text{--}100$ ($16$), $100\text{--}150$ ($28$), $150\text{--}200$ ($22$), $200\text{--}250$ ($18$), $250\text{--}300$ ($6$). Prepare a less-than cumulative frequency table and draw the **Less-than Ogive** on graph paper.",
        en_given=r"Grouped daily profits for $N = 100$ shops across $6$ continuous intervals of width $50$.",
        en_formula=r"Less-than Ogive plots points $(\text{Upper Class Boundary},\ cf_{\le})$ starting from $(0, 0)$.",
        en_steps=[
            r"Prepare the less-than cumulative frequency ($cf_{\le}$) column by summing frequencies progressively: $10, 26, 54, 76, 94, 100$.",
            r"Form the plotting coordinates $(\text{Upper limit},\ cf_{\le})$ anchored at $(0, 0)$: $$(0, 0),\ (50, 10),\ (100, 26),\ (150, 54),\ (200, 76),\ (250, 94),\ (300, 100)$$",
            r"Choose suitable scales on graph paper — e.g., along the $X$-axis $1\text{ small square} = \text{Rs. } 5$ ($10\text{ squares} = \text{Rs. } 50$) and along the $Y$-axis $1\text{ small square} = 2\text{ shops}$ ($5\text{ squares} = 10\text{ shops}$).",
            r"Plot all points and join them smoothly freehand in ascending order to obtain the rising **Less-than Ogive**.",
            r"(Optional enrichment: reading at $N/2 = 50$ gives Median $\approx \text{Rs. } 142.86$, since $100 + \frac{50-26}{28}\times 50 = 142.86$.)"
        ],
        en_ans=r"Less-than Ogive plotted through $(0,0), (50,10), (100,26), (150,54), (200,76), (250,94), (300,100)$ (see interactive graph).",
        en_consensus=r"Foundational Less-than Ogive construction for Q15! Always plot against UPPER class boundaries and join smoothly freehand (never with jagged ruler segments).",
        en_audit=r"Verified cumulative sequence $10, 26, 54, 76, 94, 100$ summing to $N = 100$ and exact median check $142.86$.",
        bn_q=r"আমাদের গ্রামের $100$টি দোকানের দৈনিক লাভের (টাকায়) পরিমাণের ছকটি হলো: প্রতি দোকানের লাভ (টাকায়): $0\text{--}50$ ($10$), $50\text{--}100$ ($16$), $100\text{--}150$ ($28$), $150\text{--}200$ ($22$), $200\text{--}250$ ($18$), $250\text{--}300$ ($6$)। প্রদত্ত তথ্যের ক্রমযৌগিক পরিসংখ্যা (ক্ষুদ্রতর সূচক) তালিকা তৈরি করে ছক কাগজে **ওজাইভ** অঙ্কন করি।",
        bn_given=r"$N = 100$টি দোকানের দৈনিক লাভের শ্রেণিবদ্ধ তালিকা ($h = 50$)।",
        bn_formula=r"ক্ষুদ্রতর সূচক ওজাইভের বিন্দুগুলি $= (U_i,\ cf_{\le})$ (যেখানে $U_i$ হলো উচ্চ শ্রেণি-সীমানা)।",
        bn_steps=[
            r"ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা নির্ণয় করি: $10, 26, 54, 76, 94, 100$।",
            r"উচ্চ শ্রেণি-সীমানাকে $X$-অক্ষ এবং ক্রমযৌগিক পরিসংখ্যাকে $Y$-অক্ষ ধরে বিন্দুগুলি পাই: $$(0, 0),\ (50, 10),\ (100, 26),\ (150, 54),\ (200, 76),\ (250, 94),\ (300, 100)$$",
            r"ছক কাগজে উপযুক্ত স্কেল ধরে ($X$-অক্ষ বরাবর $1$ ক্ষুদ্রতম বর্গ $= 5$ টাকা এবং $Y$-অক্ষ বরাবর $1$ ক্ষুদ্রতম বর্গ $= 2$টি দোকান) বিন্দুগুলি স্থাপন করি।",
            r"বিন্দুগুলিকে স্কেল ছাড়া খালি হাতে (freehand) ক্রমান্বয়ে যুক্ত করে ঊর্ধ্বগামী **ক্ষুদ্রতর সূচক ওজাইভ** অঙ্কন করি।",
            r"(অতিরিক্ত যাচাই: $N/2 = 50$ বরাবর মধ্যমা $\approx 142.86$ টাকা।)"
        ],
        bn_ans=r"$(0,0), (50,10), (100,26), (150,54), (200,76), (250,94), (300,100)$ বিন্দুগুলি যুক্ত করে ক্ষুদ্রতর সূচক ওজাইভ অঙ্কিত হলো।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৫-এর আদর্শ ক্ষুদ্রতর সূচক ওজাইভ; সর্বদা উচ্চ শ্রেণি-সীমানা ব্যবহার করে খালি হাতে মসৃণ বক্ররেখা আঁকবে।",
        bn_audit=r"মোট দোকান $N = 100$ এবং সকল ক্রমযৌগিক বিন্দু $(50,10) \dots (300,100)$ Python দ্বারা যাচাইকৃত।",
        py_check="fs = [10,16,28,22,18,6]; cfs = [sum(fs[:i+1]) for i in range(len(fs))]; assert cfs == [10,26,54,76,94,100] and round(100+((50-26)/28)*50, 2) == 142.86",
        table_en={"headers": [r"Daily Profit (Rs.)", r"Shops ($f_i$)", r"Upper Limit", r"Less-than $cf$", r"Plotted Point"], "rows": rows1, "caption": r"Less-than cumulative frequency table for $100$ shops (Kose Dekhi 26.3, Q1)."},
        bn_table_headers=[r"দৈনিক লাভ (টাকায়)", r"দোকানের সংখ্যা ($f_i$)", r"উচ্চ সীমা", r"ক্ষুদ্রতর সূচক $cf$", r"স্থাপিত বিন্দু"],
        bn_table_caption=r"$100$টি দোকানের দৈনিক লাভের ক্ষুদ্রতর সূচক তালিকা (কষে দেখি ২৬.৩, প্রশ্ন ১)।",
        diagram_en={
            "type": "statistics",
            "title": "Less-Than Ogive: Daily Profit of 100 Village Shops",
            "caption": r"Hover points to inspect $(\text{Upper limit}, cf_{\le})$ coordinates; $N/2 = 50$ gives Median $\approx \text{Rs. } 142.86$.",
            "chartType": "less-than-ogive",
            "xLabel": "Upper Limit of Daily Profit (Rs.)",
            "yLabel": "Cumulative Frequency (Shops)",
            "points": pts1,
            "medianMarker": {"x": 142.86, "y": 50, "label": "N/2 = 50 (≈ 142.9)"},
        },
        bn_diag_title="ক্ষুদ্রতর সূচক ওজাইভ: গ্রামের ১০০টি দোকানের দৈনিক লাভ",
        bn_diag_caption=r"উচ্চ শ্রেণি-সীমানা বনাম ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা ওজাইভ ($N = 100$)।",
    ))

    # 26.3 Q2 — Nivedita's class 35 students weight (Less-than ogive + graphical median + formula verification = 46.69)
    raw2 = [(38, 0), (40, 4), (42, 6), (44, 9), (46, 12), (48, 28), (50, 32), (52, 35)]
    rows2, pts2 = [], []
    prev = 0
    for idx, (u, cf) in enumerate(raw2):
        pts2.append({"x": u, "y": cf})
        cls_lbl = "—" if idx == 0 else f"{u-2}–{u}"
        f_val = "0" if idx == 0 else str(cf - prev)
        prev = cf
        rows2.append([f"$< {u}$", str(cf), cls_lbl, f_val, f"$({u}, {cf})$"])
    items.append(make_q(
        qid="ch26-ex26.3-q2", number="2", category="Word Problem",
        score=94, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2018", "2022", "2024"],
        en_q=r"The weights (in kg) of $35$ students in Nivedita's class are given below: Less than $38$ ($0$), Less than $40$ ($4$), Less than $42$ ($6$), Less than $44$ ($9$), Less than $46$ ($12$), Less than $48$ ($28$), Less than $50$ ($32$), Less than $52$ ($35$). Draw the **Less-than Ogive** on graph paper, find the **Median** from the graph, and verify it using the formula.",
        en_given=r"Less-than cumulative distribution for $N = 35$ students ($\frac{N}{2} = 17.5$).",
        en_formula=r"Graphical median at $y = \frac{N}{2} = 17.5$; Formula verification $\text{Median} = l + \left(\frac{\frac{N}{2} - cf}{f}\right) \times h$.",
        en_steps=[
            r"Plot the given less-than cumulative points directly on graph paper: $$(38, 0),\ (40, 4),\ (42, 6),\ (44, 9),\ (46, 12),\ (48, 28),\ (50, 32),\ (52, 35)$$ (use a kink on the $X$-axis between $0$ and $38$).",
            r"Join the points smoothly freehand to obtain the **Less-than Ogive**.",
            r"**Graphical Median:** Locate $\frac{N}{2} = \frac{35}{2} = 17.5$ on the $Y$-axis. Draw a horizontal line from $y = 17.5$ to meet the ogive, and drop a perpendicular onto the $X$-axis; it reads approximately **$46.7\text{ kg}$**.",
            r"**Formula Verification:** Recover ordinary class frequencies: $38\text{--}40$ ($4$), $40\text{--}42$ ($2$), $42\text{--}44$ ($3$), $44\text{--}46$ ($3$), **$46\text{--}48$ ($16$)**, $48\text{--}50$ ($4$), $50\text{--}52$ ($3$).",
            r"For median class **$46\text{--}48$**: $l = 46$, $\frac{N}{2} = 17.5$, $cf = 12$, $f = 16$, $h = 2$: $$\text{Median} = 46 + \left(\frac{17.5 - 12}{16}\right) \times 2 = 46 + \frac{5.5}{8} = 46 + 0.6875 = 46.6875 \approx 46.69\text{ kg}$$"
        ],
        en_ans=r"Median weight from the Less-than Ogive and formula verification $= 46.69\text{ kg}$ (approx.).",
        en_consensus=r"Must-Do WBBSE Q15 Ogive + Formula Verification classic! Notice how the steepest jump from $(46,12)$ to $(48,28)$ pins the median cleanly at $46.69\text{ kg}$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $46.69$ (প্রায়); Python verified $46 + ((17.5-12)/16)\times 2 = 46.6875 \approx 46.69$.",
        bn_q=r"নিবেদিতাদের ক্লাসের $35$ জন শিক্ষার্থীর ওজনের তথ্য হলো: ওজন (কিগ্রা): $38$-এর কম ($0$), $40$-এর কম ($4$), $42$-এর কম ($6$), $44$-এর কম ($9$), $46$-এর কম ($12$), $48$-এর কম ($28$), $50$-এর কম ($32$), $52$-এর কম ($35$)। প্রদত্ত তথ্যের ক্রমযৌগিক পরিসংখ্যা (ক্ষুদ্রতর সূচক) তালিকা তৈরি করে ছক কাগজে ওজাইভ অঙ্কন করি এবং লেখচিত্র থেকে মধ্যমা নির্ণয় করি। সূত্রের সাহায্যে মধ্যমা নির্ণয় করে যাচাই করি।",
        bn_given=r"$N = 35$ জন শিক্ষার্থীর ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা ($\frac{N}{2} = 17.5$)।",
        bn_formula=r"লেখচিত্রে $y = \frac{N}{2} = 17.5$ বরাবর মধ্যমা; সূত্র: $\text{Median} = l + \left(\frac{\frac{N}{2} - cf}{f}\right) \times h$।",
        bn_steps=[
            r"ছক কাগজে প্রদত্ত ক্ষুদ্রতর সূচক বিন্দুগুলি স্থাপন করি ($X$-অক্ষে $0$ থেকে $38$-এর মাঝে ভাঙা চিহ্ন দিয়ে): $$(38, 0),\ (40, 4),\ (42, 6),\ (44, 9),\ (46, 12),\ (48, 28),\ (50, 32),\ (52, 35)$$",
            r"বিন্দুগুলি খালি হাতে যুক্ত করে **ক্ষুদ্রতর সূচক ওজাইভ** অঙ্কন করি।",
            r"**লেখচিত্র থেকে মধ্যমা:** $Y$-অক্ষে $\frac{N}{2} = \frac{35}{2} = 17.5$ চিহ্নিত করে $X$-অক্ষের সমান্তরাল সরলরেখা টানি এবং ছেদবিন্দু থেকে $X$-অক্ষের উপর লম্ব টানলে মধ্যমা পাই প্রায় **$46.7$ কিগ্রা**।",
            r"**সূত্রের সাহায্যে যাচাই:** সাধারণ পরিসংখ্যা: $38\text{--}40$ ($4$), $40\text{--}42$ ($2$), $42\text{--}44$ ($3$), $44\text{--}46$ ($3$), **$46\text{--}48$ ($16$)**, $48\text{--}50$ ($4$), $50\text{--}52$ ($3$)।",
            r"মধ্যমা শ্রেণি $46\text{--}48$-এ $l = 46, \frac{N}{2} = 17.5, cf = 12, f = 16, h = 2$: $$\text{Median} = 46 + \left(\frac{17.5 - 12}{16}\right) \times 2 = 46 + 0.6875 \approx 46.69$$ অর্থাৎ মধ্যমা $= 46.69$ কিগ্রা (প্রায়)।"
        ],
        bn_ans=r"ওজাইভ ও সূত্রের সাহায্যে নির্ণেয় মধ্যমা $= 46.69$ কিগ্রা (প্রায়)।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৫-এর অবশ্যপাঠ্য ওজাইভ ও সূত্র যাচাই অঙ্ক! $38$ থেকে শুরু হওয়ায় $X$-অক্ষে মূলবিন্দুর কাছে ভাঙা (kink) চিহ্ন দেবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $46.69$ (প্রায়)।",
        py_check="assert isclose(46 + ((17.5 - 12)/16)*2, 46.6875) and round(46.6875, 2) == 46.69",
        table_en={"headers": [r"Weight Limit (kg)", r"Less-than $cf$", r"Class", r"Freq. ($f_i$)", r"Plotted Point"], "rows": rows2, "caption": r"Less-than ogive & formula verification table for $35$ students (Kose Dekhi 26.3, Q2)."},
        bn_table_headers=[r"ওজন (কিগ্রা)", r"ক্ষুদ্রতর সূচক $cf$", r"শ্রেণি", r"পরিসংখ্যা ($f_i$)", r"স্থাপিত বিন্দু"],
        bn_table_caption=r"নিবেদিতাদের ক্লাসের $35$ জন শিক্ষার্থীর ওজাইভ ও মধ্যমা ছক (কষে দেখি ২৬.৩, প্রশ্ন ২)।",
        diagram_en={
            "type": "statistics",
            "title": "Less-Than Ogive: Weights of 35 Students (Median ≈ 46.69 kg)",
            "caption": r"Horizontal drop-line from $N/2 = 17.5$ meets the ogive at $x \approx 46.69\text{ kg}$, matching formula check.",
            "chartType": "less-than-ogive",
            "xLabel": "Weight Upper Limit (kg)",
            "yLabel": "Cumulative Frequency (Students)",
            "points": pts2,
            "medianMarker": {"x": 46.69, "y": 17.5, "label": "Median ≈ 46.69"},
        },
        bn_diag_title="ক্ষুদ্রতর সূচক ওজাইভ: ৩৫ জন শিক্ষার্থীর ওজন (মধ্যমা ≈ ৪৬.৬৯ কিগ্রা)",
        bn_diag_caption=r"$N/2 = 17.5$ থেকে টানা লম্ব $X$-অক্ষকে $46.69$ কিগ্রা বিন্দুতে ছেদ করে।",
    ))

    # 26.3 Q3 — More-than ogive (0-5..25-30, N=45)
    cls3 = [(0, 5, 4), (5, 10, 10), (10, 15, 15), (15, 20, 8), (20, 25, 3), (25, 30, 5)]
    N3 = sum(f for _, _, f in cls3)
    rows3, pts3 = [], []
    rem = N3
    for l, u, f in cls3:
        pts3.append({"x": l, "y": rem})
        rows3.append([f"{l}–{u}", str(f), f"$\\ge {l}$", str(rem), f"$({l}, {rem})$"])
        rem -= f
    pts3.append({"x": 30, "y": 0})
    rows3.append(["—", r"$N = 45$", r"$\ge 30$", "0", "$(30, 0)$"])
    items.append(make_q(
        qid="ch26-ex26.3-q3", number="3", category="Standard",
        score=80, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2019", "2023"],
        en_q=r"For the frequency distribution below, prepare a **More-than** cumulative frequency table and draw the **More-than Ogive** on graph paper: Class: $0\text{--}5$ ($4$), $5\text{--}10$ ($10$), $10\text{--}15$ ($15$), $15\text{--}20$ ($8$), $20\text{--}25$ ($3$), $25\text{--}30$ ($5$).",
        en_given=r"Continuous classes with total frequency $N = 45$.",
        en_formula=r"More-than Ogive plots $(\text{Lower Class Boundary},\ cf_{\ge})$ descending from $(0, 45)$ to $(30, 0)$.",
        en_steps=[
            r"Total frequency $N = 4 + 10 + 15 + 8 + 3 + 5 = 45$.",
            r"Build the **More-than (or equal to)** cumulative frequency ($cf_{\ge}$) column starting from $N = 45$ and subtracting each class frequency in turn: $\ge 0$: $45$; $\ge 5$: $45 - 4 = 41$; $\ge 10$: $41 - 10 = 31$; $\ge 15$: $31 - 15 = 16$; $\ge 20$: $16 - 8 = 8$; $\ge 25$: $8 - 3 = 5$; $\ge 30$: $0$.",
            r"Plot the coordinates $(\text{Lower limit},\ cf_{\ge})$ on graph paper: $$(0, 45),\ (5, 41),\ (10, 31),\ (15, 16),\ (20, 8),\ (25, 5),\ (30, 0)$$",
            r"Join the points smoothly freehand from left to right to obtain the descending **More-than Ogive**.",
            r"(Optional check: at $N/2 = 22.5$, formula median $= 10 + \frac{22.5 - 14}{15}\times 5 = 12.83$.)"
        ],
        en_ans=r"More-than Ogive plotted through $(0,45), (5,41), (10,31), (15,16), (20,8), (25,5), (30,0)$ (see interactive graph).",
        en_consensus=r"High-priority More-than Ogive problem! Common trap: plotting More-than CF against UPPER limits instead of LOWER limits — always plot $(\text{Lower limit}, cf_{\ge})$.",
        en_audit=r"Verified descending cumulative sequence $45, 41, 31, 16, 8, 5, 0$ summing cleanly to $N = 45$.",
        bn_q=r"শ্রেণি: $0\text{--}5$ ($4$), $5\text{--}10$ ($10$), $10\text{--}15$ ($15$), $15\text{--}20$ ($8$), $20\text{--}25$ ($3$), $25\text{--}30$ ($5$)। প্রদত্ত তথ্যের ক্রমযৌগিক পরিসংখ্যা (**বৃহত্তর সূচক**) তালিকা তৈরি করে ছক কাগজে **ওজাইভ** অঙ্কন করি।",
        bn_given=r"অবিচ্ছিন্ন শ্রেণি-অন্তর এবং মোট পরিসংখ্যা $N = 45$।",
        bn_formula=r"বৃহত্তর সূচক ওজাইভের বিন্দুগুলি $= (L_i,\ cf_{\ge})$ (যেখানে $L_i$ হলো নিম্ন শ্রেণি-সীমানা)।",
        bn_steps=[
            r"মোট পরিসংখ্যা $N = 4 + 10 + 15 + 8 + 3 + 5 = 45$।",
            r"$45$ থেকে পরপর প্রতিটি শ্রেণির পরিসংখ্যা বিয়োগ করে **বৃহত্তর সূচক** ক্রমযৌগিক পরিসংখ্যা নির্ণয় করি: $0$ বা তার বেশি: $45$; $5$ বা বেশি: $41$; $10$ বা বেশি: $31$; $15$ বা বেশি: $16$; $20$ বা বেশি: $8$; $25$ বা বেশি: $5$; $30$ বা বেশি: $0$।",
            r"ছক কাগজে নিম্ন শ্রেণি-সীমানাকে $X$-অক্ষ এবং বৃহত্তর সূচক ক্রমযৌগিক পরিসংখ্যাকে $Y$-অক্ষ ধরে বিন্দুগুলি স্থাপন করি: $$(0, 45),\ (5, 41),\ (10, 31),\ (15, 16),\ (20, 8),\ (25, 5),\ (30, 0)$$",
            r"বিন্দুগুলিকে খালি হাতে ক্রমান্বয়ে যুক্ত করে নিম্নগামী **বৃহত্তর সূচক ওজাইভ** অঙ্কন করি।"
        ],
        bn_ans=r"$(0,45), (5,41), (10,31), (15,16), (20,8), (25,5), (30,0)$ বিন্দুগুলি যুক্ত করে বৃহত্তর সূচক ওজাইভ অঙ্কিত হলো।",
        bn_consensus=r"বৃহত্তর সূচক ওজাইভ আঁকার সময় সর্বদা **নিম্ন শ্রেণি-সীমানার** বিপরীতে বৃহত্তর সূচক ক্রমযৌগিক পরিসংখ্যা বসাবে।",
        bn_audit=r"বৃহত্তর সূচক ক্রম $45, 41, 31, 16, 8, 5, 0$ এবং মোট পরিসংখ্যা $N = 45$ Python দ্বারা যাচাইকৃত।",
        py_check="fs = [4,10,15,8,3,5]; mt = [sum(fs[i:]) for i in range(len(fs)+1)]; assert mt == [45,41,31,16,8,5,0]",
        table_en={"headers": [r"Class", r"Freq. ($f_i$)", r"Lower Limit", r"More-than $cf$", r"Plotted Point"], "rows": rows3, "caption": r"More-than cumulative frequency table ($N = 45$) (Kose Dekhi 26.3, Q3)."},
        bn_table_headers=[r"শ্রেণি", r"পরিসংখ্যা ($f_i$)", r"নিম্ন সীমা", r"বৃহত্তর সূচক $cf$", r"স্থাপিত বিন্দু"],
        bn_table_caption=r"বৃহত্তর সূচক ক্রমযৌগিক পরিসংখ্যা তালিকা (কষে দেখি ২৬.৩, প্রশ্ন ৩)।",
        diagram_en={
            "type": "statistics",
            "title": "More-Than Ogive for Kose Dekhi 26.3 Q3 (N = 45)",
            "caption": r"Descending curve plotted against lower class limits from $(0, 45)$ down to $(30, 0)$.",
            "chartType": "more-than-ogive",
            "xLabel": "Lower Class Limit",
            "yLabel": "More-Than Cumulative Frequency",
            "points": pts3,
            "medianMarker": {"x": 12.83, "y": 22.5, "label": "N/2 = 22.5 (≈ 12.83)"},
        },
        bn_diag_title="বৃহত্তর সূচক ওজাইভ: কষে দেখি ২৬.৩ প্রশ্ন ৩ (N = ৪৫)",
        bn_diag_caption=r"নিম্ন শ্রেণি-সীমানা বনাম বৃহত্তর সূচক ক্রমযৌগিক পরিসংখ্যার নিম্নগামী ওজাইভ ($N = 45$)।",
    ))

    # 26.3 Q4 — Dual Ogive (Less-than + More-than) -> Median = 138.57
    cls4 = [(100, 120, 12), (120, 140, 14), (140, 160, 8), (160, 180, 6), (180, 200, 10)]
    N4 = 50
    lt4 = [{"x": 100, "y": 0}, {"x": 120, "y": 12}, {"x": 140, "y": 26}, {"x": 160, "y": 34}, {"x": 180, "y": 40}, {"x": 200, "y": 50}]
    mt4 = [{"x": 100, "y": 50}, {"x": 120, "y": 38}, {"x": 140, "y": 24}, {"x": 160, "y": 16}, {"x": 180, "y": 10}, {"x": 200, "y": 0}]
    rows4 = [
        ["100–120", "12", "$(120, 12)$", "$(100, 50)$"],
        ["120–140", "14", "$(140, 26)$", "$(120, 38)$"],
        ["140–160", "8", "$(160, 34)$", "$(140, 24)$"],
        ["160–180", "6", "$(180, 40)$", "$(160, 16)$"],
        ["180–200", "10", "$(200, 50)$", "$(180, 10)$"],
        [r"$\Sigma$", r"$N = 50$", r"Anchor $(100, 0)$", r"Anchor $(200, 0)$"],
    ]
    items.append(make_q(
        qid="ch26-ex26.3-q4", number="4", category="Standard",
        score=96, marks=4, board_slot="Q15 (4M Statistics)", pyqs=["2017", "2019", "2023", "2025"],
        en_q=r"For the frequency distribution below, draw both the **Less-than Ogive** and the **More-than Ogive** on the same axes on graph paper, and determine the **Median** from their point of intersection: Class: $100\text{--}120$ ($12$), $120\text{--}140$ ($14$), $140\text{--}160$ ($8$), $160\text{--}180$ ($6$), $180\text{--}200$ ($10$).",
        en_given=r"Continuous classes with $N = 50$ ($\frac{N}{2} = 25$), uniform width $h = 20$.",
        en_formula=r"Dual Ogive intersection $= \left(\text{Median},\ \frac{N}{2}\right)$; formula check $\text{Median} = l + \left(\frac{\frac{N}{2} - cf}{f}\right)\times h$.",
        en_steps=[
            r"**Less-than Ogive points** $(\text{Upper limit},\ cf_{\le})$: $$(100, 0),\ (120, 12),\ (140, 26),\ (160, 34),\ (180, 40),\ (200, 50)$$",
            r"**More-than Ogive points** $(\text{Lower limit},\ cf_{\ge})$: $$(100, 50),\ (120, 38),\ (140, 24),\ (160, 16),\ (180, 10),\ (200, 0)$$",
            r"Plot both sets of points on the **same axes** on graph paper (with a kink between $0$ and $100$ on the $X$-axis) and draw both smooth freehand curves.",
            r"The two ogives intersect at height $y = \frac{N}{2} = 25$. Drop a perpendicular from the intersection point onto the $X$-axis to read the **Median $\approx 138.6$**.",
            r"**Exact Formula Verification:** Median class is **$120\text{--}140$** ($l = 120, \frac{N}{2} = 25, cf = 12, f = 14, h = 20$): $$\text{Median} = 120 + \left(\frac{25 - 12}{14}\right) \times 20 = 120 + \frac{130}{7} = 120 + 18.571\dots \approx 138.57$$"
        ],
        en_ans=r"Median (from Dual Ogive intersection & formula verification) $= 138.57$ (approx.).",
        en_consensus=r"Must-Do #1 Ogive Board Classic in WBBSE Madhyamik Q15! Both curves MUST intersect cleanly at $y = N/2 = 25$ — an instant self-check in the exam hall.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $138.57$ (প্রায়); exact $120 + 130/7 = 138.5714 \approx 138.57$.",
        bn_q=r"শ্রেণি: $100\text{--}120$ ($12$), $120\text{--}140$ ($14$), $140\text{--}160$ ($8$), $160\text{--}180$ ($6$), $180\text{--}200$ ($10$)। প্রদত্ত তথ্যের একই অক্ষ বরাবর **ক্ষুদ্রতর সূচক ওজাইভ** ও **বৃহত্তর সূচক ওজাইভ** ছক কাগজে অঙ্কন করে **মধ্যমা** নির্ণয় করি।",
        bn_given=r"অবিচ্ছিন্ন শ্রেণি-অন্তর, মোট পরিসংখ্যা $N = 50$ ($\frac{N}{2} = 25$), শ্রেণি-দৈর্ঘ্য $h = 20$।",
        bn_formula=r"উভয় ওজাইভের ছেদবিন্দু $= \left(\text{Median},\ \frac{N}{2}\right)$; সূত্র: $l + \left(\frac{\frac{N}{2} - cf}{f}\right)\times h$।",
        bn_steps=[
            r"**ক্ষুদ্রতর সূচক ওজাইভের বিন্দুসমূহ** $(U_i,\ cf_{\le})$ (উচ্চ সীমা বনাম ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা): $$(100, 0),\ (120, 12),\ (140, 26),\ (160, 34),\ (180, 40),\ (200, 50)$$",
            r"**বৃহত্তর সূচক ওজাইভের বিন্দুসমূহ** $(L_i,\ cf_{\ge})$ (নিম্ন সীমা বনাম বৃহত্তর সূচক ক্রমযৌগিক পরিসংখ্যা): $$(100, 50),\ (120, 38),\ (140, 24),\ (160, 16),\ (180, 10),\ (200, 0)$$",
            r"ছক কাগজে একই অক্ষ বরাবর উভয় ওজাইভ অঙ্কন করি। ওজাইভ দুটি $y = \frac{N}{2} = 25$ উচ্চতায় পরস্পরকে ছেদ করে।",
            r"ছেদবিন্দু থেকে $X$-অক্ষের উপর লম্ব টেনে পাদবিন্দুর ভুজ পড়ে পাই নির্ণেয় মধ্যমা $\approx 138.6$।",
            r"**সূত্রের সাহায্যে যাচাই:** মধ্যমা শ্রেণি **$120\text{--}140$** ($l = 120, \frac{N}{2} = 25, cf = 12, f = 14, h = 20$): $$\text{Median} = 120 + \left(\frac{25 - 12}{14}\right) \times 20 = 120 + \frac{130}{7} = 138.571\dots \approx 138.57$$"
        ],
        bn_ans=r"উভয় ওজাইভের ছেদবিন্দু থেকে নির্ণেয় মধ্যমা $= 138.57$ (প্রায়)।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৫-এর সর্বাধিক সম্ভাব্য দ্বৈত-ওজাইভ অঙ্ক! দুটি ওজাইভ ঠিক $y = 25$ রেখায় ছেদ করলে বুঝবে তোমার লেখচিত্র নিখুঁত হয়েছে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $138.57$ (প্রায়)।",
        py_check="assert round(120 + ((25 - 12)/14)*20, 2) == 138.57",
        table_en={"headers": [r"Class", r"Freq. ($f_i$)", r"Less-than Point", r"More-than Point"], "rows": rows4, "caption": r"Dual Ogive plotting coordinates ($N = 50$) (Kose Dekhi 26.3, Q4)."},
        bn_table_headers=[r"শ্রেণি", r"পরিসংখ্যা ($f_i$)", r"ক্ষুদ্রতর সূচক বিন্দু", r"বৃহত্তর সূচক বিন্দু"],
        bn_table_caption=r"একই অক্ষে ক্ষুদ্রতর ও বৃহত্তর সূচক ওজাইভের বিন্দু তালিকা (কষে দেখি ২৬.৩, প্রশ্ন ৪)।",
        diagram_en={
            "type": "statistics",
            "title": "Dual Ogive Intersection: Less-Than & More-Than Ogives (Median ≈ 138.57)",
            "caption": r"Less-than (teal) and More-than (gold) ogives intersect at $(138.57, 25)$, pinpointing Median $\approx 138.57$.",
            "chartType": "dual-ogive",
            "xLabel": "Class Boundary",
            "yLabel": "Cumulative Frequency",
            "points": lt4,
            "secondaryPoints": mt4,
            "medianMarker": {"x": 138.57, "y": 25, "label": "Median ≈ 138.57"},
        },
        bn_diag_title="দ্বৈত ওজাইভ ছেদবিন্দু: ক্ষুদ্রতর ও বৃহত্তর সূচক ওজাইভ (মধ্যমা ≈ ১৩৮.৫৭)",
        bn_diag_caption=r"উভয় ওজাইভের ছেদবিন্দু $(138.57, 25)$ থেকে $X$-অক্ষের উপর লম্ব টানলে মধ্যমা $= 138.57$ পাওয়া যায়।",
    ))

    return items


def build_ex_26_4():
    items = []

    # Helper for discrete / ungrouped mode (Q1, Q2, Q3(i), Q3(ii), Q4) with `histogram-mode` plot
    def add_discrete_mode(qid, num, score, pyqs, counts_dict, en_q, bn_q, modes, unit_en, unit_bn, en_ans, bn_ans, en_cons, bn_cons, en_aud, bn_aud, col0_en, col0_bn, cap_en, cap_bn, diag_t_en, diag_t_bn, x_lbl_en, y_lbl_en, py_expr):
        keys = sorted(counts_dict.keys())
        max_f = max(counts_dict.values())
        N = sum(counts_dict.values())
        rows = [[str(k), str(counts_dict[k])] for k in keys]
        rows.append([r"$\Sigma$", f"$N = {N}$"])
        bars = []
        for idx, k in enumerate(keys):
            bars.append({"label": str(k), "x0": idx, "x1": idx + 1, "y": counts_dict[k], "isModal": (counts_dict[k] == max_f)})
        first_modal_idx = keys.index(modes[0])
        mode_lbl = ", ".join(str(m) for m in modes)
        diag = {
            "type": "statistics",
            "title": diag_t_en,
            "caption": f"Peak frequency ${max_f}$ occurs at ${mode_lbl}$ (highlighted in vermilion).",
            "chartType": "histogram-mode",
            "xLabel": x_lbl_en,
            "yLabel": y_lbl_en,
            "bars": bars,
            "modeMarker": {"x": first_modal_idx + 0.5, "label": f"Mode = {mode_lbl}"},
        }
        is_bimodal = len(modes) > 1
        en_steps = [
            f"Organize the ${N}$ observations into an ordered frequency table showing how often each distinct value appears.",
            f"Inspect the frequency column to locate the **maximum frequency**: $f_{{\\max}} = {max_f}$.",
            (f"Notice that TWO distinct values — **${modes[0]}$** and **${modes[1]}$** — share the highest frequency ${max_f}$ (bimodal distribution)."
             if is_bimodal else
             f"The single value attaining the highest frequency ${max_f}$ is **${modes[0]}$**."),
            f"Therefore, the mode is **${mode_lbl}${unit_en}**."
        ]
        bn_steps = [
            f"মোট ${N}$টি পর্যবেক্ষণকে মানের ঊর্ধ্বক্রমে সাজিয়ে পরিসংখ্যা তালিকা তৈরি করি।",
            f"তালিকায় **সর্বাধিক পরিসংখ্যা** হলো $f_{{\\max}} = {max_f}$।",
            (f"এখানে দুটি মান **${modes[0]}$** এবং **${modes[1]}$** উভয়েরই পরিসংখ্যা সর্বাধিক (${max_f}$), অর্থাৎ তথ্যটি দ্বি-সংখ্যাগুরুমানবিশিষ্ট।"
             if is_bimodal else
             f"একমাত্র **${modes[0]}$** মানটির পরিসংখ্যা সর্বাধিক (${max_f}$)।"),
            f"সুতরাং নির্ণেয় সংখ্যাগুরুমান $= {mode_lbl}${unit_bn}।"
        ]
        items.append(make_q(
            qid=qid, number=num, category="Word Problem" if unit_bn else "Standard",
            score=score, marks=2, board_slot="Q4 (2M VSA)", pyqs=pyqs,
            en_q=en_q,
            en_given=f"Discrete dataset of ${N}$ observations with maximum frequency ${max_f}$.",
            en_formula=r"Mode = observation(s) having the maximum frequency.",
            en_steps=en_steps, en_ans=en_ans, en_consensus=en_cons, en_audit=en_aud,
            bn_q=bn_q,
            bn_given=f"মোট ${N}$টি পর্যবেক্ষণ এবং সর্বাধিক পরিসংখ্যা ${max_f}$।",
            bn_formula=r"সংখ্যাগুরুমান = যে পর্যবেক্ষণের পরিসংখ্যা সর্বাধিক।",
            bn_steps=bn_steps, bn_ans=bn_ans, bn_consensus=bn_cons, bn_audit=bn_aud,
            py_check=py_expr,
            table_en={"headers": [col0_en, r"Frequency ($f_i$)"], "rows": rows, "caption": cap_en},
            bn_table_headers=[col0_bn, r"পরিসংখ্যা ($f_i$)"],
            bn_table_caption=cap_bn,
            diagram_en=diag,
            bn_diag_title=diag_t_bn,
            bn_diag_caption=f"সর্বাধিক পরিসংখ্যা ${max_f}$ পাওয়া যায় ${mode_lbl}$ বিন্দুতে (লাল রঙে চিহ্নিত)।",
        ))

    # 26.4 Q1 — 16 friends pocket money (bimodal: 15, 17)
    d_q1 = [15, 16, 17, 18, 17, 19, 17, 15, 15, 10, 17, 16, 15, 16, 18, 11]
    add_discrete_mode(
        qid="ch26-ex26.4-q1", num="1", score=60, pyqs=["2017"],
        counts_dict=dict(Counter(d_q1)),
        en_q=r"The daily money (in Rs.) received by $16$ of our friends for school transport and other expenses is: $15, 16, 17, 18, 17, 19, 17, 15, 15, 10, 17, 16, 15, 16, 18, 11$. Find the mode of the daily money received by our friends.",
        bn_q=r"আমাদের $16$ জন বন্ধুর প্রতিদিন স্কুলে যাতায়াত ও অন্যান্য খরচের জন্য প্রাপ্ত টাকার পরিমাণ: $15, 16, 17, 18, 17, 19, 17, 15, 15, 10, 17, 16, 15, 16, 18, 11$। আমাদের বন্ধুদের প্রতিদিন পাওয়া অর্থের সংখ্যাগুরুমান নির্ণয় করি।",
        modes=[15, 17], unit_en="", unit_bn=" টাকা",
        en_ans=r"Mode $=$ Rs. $15$ and Rs. $17$ (bimodal).",
        bn_ans=r"সংখ্যাগুরুমান $= 15$ টাকা, $17$ টাকা।",
        en_cons=r"Introduces bimodal data! Both Rs. $15$ and Rs. $17$ occur $4$ times — never drop the second mode.",
        bn_cons=r"দ্বি-সংখ্যাগুরুমানের প্রাথমিক অঙ্ক—$15$ এবং $17$ উভয়ই সর্বাধিক $4$ বার করে এসেছে।",
        en_aud=r"Matches মিলিয়ে দেখি (p. 377): $15$ টাকা, $17$ টাকা.",
        bn_aud=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $15$ টাকা, $17$ টাকা।",
        col0_en=r"Amount (Rs.)", col0_bn=r"টাকার পরিমাণ",
        cap_en=r"Frequency table for daily money of $16$ friends (Kose Dekhi 26.4, Q1).",
        cap_bn=r"$16$ জন বন্ধুর প্রাপ্ত টাকার পরিসংখ্যা তালিকা (কষে দেখি ২৬.৪, প্রশ্ন ১)।",
        diag_t_en="Bimodal Frequency Histogram of Friends' Daily Pocket Money (Modes: 15, 17)",
        diag_t_bn="১৬ জন বন্ধুর প্রাপ্ত টাকার পরিসংখ্যা চিত্র (সংখ্যাগুরুমান: ১৫, ১৭ টাকা)",
        x_lbl_en="Daily Amount (Rs.)", y_lbl_en="Friends",
        py_expr="assert sorted(statistics.multimode([15,16,17,18,17,19,17,15,15,10,17,16,15,16,18,11])) == [15, 17]",
    )

    # 26.4 Q2 — Heights of 27 students (unimodal: 131 cm)
    d_q2 = [131, 130, 130, 132, 131, 133, 131, 134, 131, 132, 132, 131, 133, 130, 132, 130, 133, 135, 131, 135, 131, 135, 130, 132, 135, 134, 133]
    add_discrete_mode(
        qid="ch26-ex26.4-q2", num="2", score=56, pyqs=[],
        counts_dict=dict(Counter(d_q2)),
        en_q=r"The heights (in cm) of some students in our class are: $131, 130, 130, 132, 131, 133, 131, 134, 131, 132, 132, 131, 133, 130, 132, 130, 133, 135, 131, 135, 131, 135, 130, 132, 135, 134, 133$. Find the mode of the students' heights.",
        bn_q=r"নীচে আমাদের শ্রেণির কিছু ছাত্রছাত্রীদের উচ্চতা (সেমি.) হলো: $131, 130, 130, 132, 131, 133, 131, 134, 131, 132, 132, 131, 133, 130, 132, 130, 133, 135, 131, 135, 131, 135, 130, 132, 135, 134, 133$। ছাত্রছাত্রীদের উচ্চতার সংখ্যাগুরুমান নির্ণয় করি।",
        modes=[131], unit_en=r"\text{ cm}", unit_bn=" সেমি.",
        en_ans=r"Mode of heights $= 131\text{ cm}$.",
        bn_ans=r"ছাত্রছাত্রীদের উচ্চতার সংখ্যাগুরুমান $= 131$ সেমি.।",
        en_cons=r"With $27$ raw entries, always tally systematically ($130\to 5, 131\to 7, 132\to 5, 133\to 4, 134\to 2, 135\to 4$) and verify total $= 27$.",
        bn_cons=r"$27$টি তথ্য থাকায় ছকে সাজিয়ে প্রতিটি মানের পরিসংখ্যা গুনলে নির্ভুলভাবে $131$ সেমি. ($7$ বার) চিহ্নিত হয়।",
        en_aud=r"Matches মিলিয়ে দেখি (p. 377): $131$ সেমি.; Python verified count($131$) $= 7$ (max).",
        bn_aud=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $131$ সেমি.।",
        col0_en=r"Height (cm)", col0_bn=r"উচ্চতা (সেমি.)",
        cap_en=r"Frequency tally of heights of $27$ students (Kose Dekhi 26.4, Q2).",
        cap_bn=r"$27$ জন ছাত্রছাত্রীর উচ্চতার পরিসংখ্যা তালিকা (কষে দেখি ২৬.৪, প্রশ্ন ২)।",
        diag_t_en="Student Heights Distribution (Mode = 131 cm, Frequency = 7)",
        diag_t_bn="ছাত্রছাত্রীদের উচ্চতার পরিসংখ্যা চিত্র (সংখ্যাগুরুমান = ১৩১ সেমি.)",
        x_lbl_en="Height (cm)", y_lbl_en="Students",
        py_expr="assert statistics.multimode([131,130,130,132,131,133,131,134,131,132,132,131,133,130,132,130,133,135,131,135,131,135,130,132,135,134,133]) == [131]",
    )

    # 26.4 Q3(i) — Mode = 4 (frequency 12 out of 30)
    d_q3i = [8, 5, 4, 6, 7, 4, 4, 3, 5, 4, 5, 4, 4, 5, 5, 4, 3, 3, 5, 4, 6, 5, 4, 5, 4, 5, 4, 2, 3, 4]
    add_discrete_mode(
        qid="ch26-ex26.4-q3i", num="3(i)", score=52, pyqs=[],
        counts_dict=dict(Counter(d_q3i)),
        en_q=r"Find the mode of the following data: $8, 5, 4, 6, 7, 4, 4, 3, 5, 4, 5, 4, 4, 5, 5, 4, 3, 3, 5, 4, 6, 5, 4, 5, 4, 5, 4, 2, 3, 4$.",
        bn_q=r"নীচের তথ্যের সংখ্যাগুরুমান নির্ণয় করি: $8, 5, 4, 6, 7, 4, 4, 3, 5, 4, 5, 4, 4, 5, 5, 4, 3, 3, 5, 4, 6, 5, 4, 5, 4, 5, 4, 2, 3, 4$।",
        modes=[4], unit_en="", unit_bn="",
        en_ans=r"Mode $= 4$.",
        bn_ans=r"নির্ণেয় সংখ্যাগুরুমান $= 4$।",
        en_cons=r"Clean frequency-tally drill: $4$ occurs $12$ times out of $30$ observations (vs. $5$ occurring $9$ times).",
        bn_cons=r"মোট $30$টি পদের মধ্যে $4$ সর্বাধিক $12$ বার এসেছে।",
        en_aud=r"Matches মিলিয়ে দেখি (p. 377): 3(i) $4$; count($4$) $= 12$.",
        bn_aud=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: 3(i) $4$।",
        col0_en=r"Value ($x_i$)", col0_bn=r"মান ($x_i$)",
        cap_en=r"Frequency distribution table for $30$ observations (Kose Dekhi 26.4, Q3(i)).",
        cap_bn=r"$30$টি পর্যবেক্ষণের পরিসংখ্যা তালিকা (কষে দেখি ২৬.৪, প্রশ্ন ৩(i))।",
        diag_t_en="Frequency Distribution for Q3(i) (Mode = 4, Frequency = 12)",
        diag_t_bn="প্রশ্ন ৩(i)-এর পরিসংখ্যা চিত্র (সংখ্যাগুরুমান = ৪)",
        x_lbl_en="Value", y_lbl_en="Frequency",
        py_expr="assert statistics.multimode([8,5,4,6,7,4,4,3,5,4,5,4,4,5,5,4,3,3,5,4,6,5,4,5,4,5,4,2,3,4]) == [4]",
    )

    # 26.4 Q3(ii) — Bimodal: 10, 15 (each frequency 5 out of 24)
    d_q3ii = [15, 11, 10, 8, 15, 18, 17, 15, 10, 19, 10, 11, 10, 8, 19, 15, 10, 18, 15, 3, 16, 14, 17, 2]
    add_discrete_mode(
        qid="ch26-ex26.4-q3ii", num="3(ii)", score=55, pyqs=[],
        counts_dict=dict(Counter(d_q3ii)),
        en_q=r"Find the mode of the following data: $15, 11, 10, 8, 15, 18, 17, 15, 10, 19, 10, 11, 10, 8, 19, 15, 10, 18, 15, 3, 16, 14, 17, 2$.",
        bn_q=r"নীচের তথ্যের সংখ্যাগুরুমান নির্ণয় করি: $15, 11, 10, 8, 15, 18, 17, 15, 10, 19, 10, 11, 10, 8, 19, 15, 10, 18, 15, 3, 16, 14, 17, 2$।",
        modes=[10, 15], unit_en="", unit_bn="",
        en_ans=r"Mode $= 10$ and $15$ (bimodal).",
        bn_ans=r"নির্ণেয় সংখ্যাগুরুমান $= 10, 15$।",
        en_cons=r"Bimodal dataset where both $10$ and $15$ occur $5$ times out of $24$ observations.",
        bn_cons=r"মোট $24$টি পদের মধ্যে $10$ এবং $15$ উভয়ই সর্বাধিক $5$ বার করে এসেছে।",
        en_aud=r"Matches মিলিয়ে দেখি (p. 377): 3(ii) $10, 15$; both have count $5$.",
        bn_aud=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: 3(ii) $10, 15$।",
        col0_en=r"Value ($x_i$)", col0_bn=r"মান ($x_i$)",
        cap_en=r"Frequency distribution table for $24$ observations (Kose Dekhi 26.4, Q3(ii)).",
        cap_bn=r"$24$টি পর্যবেক্ষণের পরিসংখ্যা তালিকা (কষে দেখি ২৬.৪, প্রশ্ন ৩(ii))।",
        diag_t_en="Bimodal Frequency Distribution for Q3(ii) (Modes = 10, 15)",
        diag_t_bn="প্রশ্ন ৩(ii)-এর পরিসংখ্যা চিত্র (সংখ্যাগুরুমান = ১০, ১৫)",
        x_lbl_en="Value", y_lbl_en="Frequency",
        py_expr="assert sorted(statistics.multimode([15,11,10,8,15,18,17,15,10,19,10,11,10,8,19,15,10,18,15,3,16,14,17,2])) == [10, 15]",
    )

    # 26.4 Q4 — Shoe sizes (bimodal: 4, 6)
    d_q4_counts = {2: 3, 3: 4, 4: 5, 5: 3, 6: 5, 7: 4, 8: 3, 9: 2}
    add_discrete_mode(
        qid="ch26-ex26.4-q4", num="4", score=58, pyqs=[],
        counts_dict=d_q4_counts,
        en_q=r"The frequency distribution table of shoe sales of a particular company in a local shoe shop is: Size ($x_i$): $2, 3, 4, 5, 6, 7, 8, 9$; Frequency ($f_i$): $3, 4, 5, 3, 5, 4, 3, 2$. Find the mode of the above frequency distribution.",
        bn_q=r"আমাদের পাড়ার একটি জুতোর দোকানে একটি বিশেষ কোম্পানির জুতো বিক্রির পরিসংখ্যা বিভাজন তালিকা হলো: সাইজ ($x_i$): $2, 3, 4, 5, 6, 7, 8, 9$; পরিসংখ্যা ($f_i$): $3, 4, 5, 3, 5, 4, 3, 2$। উপরের পরিসংখ্যা বিভাজনের সংখ্যাগুরুমান নির্ণয় করি।",
        modes=[4, 6], unit_en="", unit_bn="",
        en_ans=r"Mode (shoe sizes) $= 4$ and $6$ (bimodal).",
        bn_ans=r"নির্ণেয় সংখ্যাগুরুমান $= 4, 6$।",
        en_cons=r"Classic real-life application of Mode (retail inventory sizing) where sizes $4$ and $6$ tie at the highest sales frequency $5$.",
        bn_cons=r"বাস্তব জীবনে সংখ্যাগুরুমানের চমৎকার প্রয়োগ; এখানে সাইজ $4$ ও $6$ উভয়ের বিক্রি সর্বাধিক ($5$) হওয়ায় দুটি সংখ্যাগুরুমান পাওয়া যায়।",
        en_aud=r"Matches মিলিয়ে দেখি (p. 377): $4, 6$; Python verified max frequency $5$ at $x_i = 4, 6$.",
        bn_aud=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $4, 6$।",
        col0_en=r"Shoe Size ($x_i$)", col0_bn=r"সাইজ ($x_i$)",
        cap_en=r"Shoe sales frequency distribution (Kose Dekhi 26.4, Q4).",
        cap_bn=r"জুতো বিক্রির পরিসংখ্যা বিভাজন তালিকা (কষে দেখি ২৬.৪, প্রশ্ন ৪)।",
        diag_t_en="Shoe Shop Sales by Size (Bimodal: Sizes 4 and 6)",
        diag_t_bn="জুতো বিক্রির পরিসংখ্যা চিত্র (সংখ্যাগুরুমান: সাইজ ৪ ও ৬)",
        x_lbl_en="Shoe Size", y_lbl_en="Pairs Sold",
        py_expr="c={2:3,3:4,4:5,5:3,6:5,7:4,8:3,9:2}; assert sorted([k for k,v in c.items() if v==max(c.values())]) == [4, 6]",
    )

    # Helper for grouped continuous / inclusive mode (Q5, Q6, Q7, Q8) with exact `histogram-mode` plots!
    def add_grouped_mode(qid, num, score, pyqs, classes, inclusive, en_q, bn_q, unit_en, unit_bn, ans_val, en_ans, bn_ans, en_cons, bn_cons, en_aud, bn_aud, col0_en, col1_en, col0_bn, col1_bn, cap_en, cap_bn, diag_t_en, diag_t_bn, x_lbl_en, y_lbl_en):
        N = sum(f for _, _, f in classes)
        max_f = max(f for _, _, f in classes)
        m_idx = next(i for i, (_, _, f) in enumerate(classes) if f == max_f)
        l_raw, u_raw, f1 = classes[m_idx]
        f0 = classes[m_idx - 1][2] if m_idx > 0 else 0
        f2 = classes[m_idx + 1][2] if m_idx + 1 < len(classes) else 0
        l = l_raw - 0.5 if inclusive else l_raw
        u = u_raw + 0.5 if inclusive else u_raw
        h = u - l
        num_val = f1 - f0
        den_val = 2 * f1 - f0 - f2
        exact_mode = l + (num_val / den_val) * h
        assert round(exact_mode, 2) == ans_val, f"{qid}: {exact_mode} != {ans_val}"

        if inclusive:
            rows = [[f"{a}–{b}", f"{a-0.5}–{b+0.5}", str(fv)] for a, b, fv in classes]
            rows.append([r"$\Sigma$", "—", f"$N = {N}$"])
            hdr_en = [col0_en, "Class Boundary", col1_en]
            hdr_bn = [col0_bn, "শ্রেণি-সীমানা", col1_bn]
            bars = [{"label": f"{a-0.5}-{b+0.5}", "x0": a - 0.5, "x1": b + 0.5, "y": fv, "isModal": (i == m_idx)} for i, (a, b, fv) in enumerate(classes)]
        else:
            rows = [[f"{a}–{b}", str(fv)] for a, b, fv in classes]
            rows.append([r"$\Sigma$", f"$N = {N}$"])
            hdr_en = [col0_en, col1_en]
            hdr_bn = [col0_bn, col1_bn]
            bars = [{"label": f"{a}-{b}", "x0": a, "x1": b, "y": fv, "isModal": (i == m_idx)} for i, (a, b, fv) in enumerate(classes)]

        l_s = str(int(l)) if abs(l - round(l)) < 1e-9 else str(l)
        u_s = str(int(u)) if abs(u - round(u)) < 1e-9 else str(u)
        h_s = str(int(h)) if abs(h - round(h)) < 1e-9 else str(h)

        en_steps = []
        bn_steps = []
        if inclusive:
            en_steps.append(f"Convert inclusive class limits to continuous class boundaries by subtracting $0.5$ from lower limits and adding $0.5$ to upper limits. True class width $h = {h_s}$.")
            bn_steps.append(f"প্রতিটি নিম্ন সীমা থেকে $0.5$ বিয়োগ এবং ঊর্ধ্ব সীমার সাথে $0.5$ যোগ করে অবিচ্ছিন্ন শ্রেণি-সীমানা নির্ণয় করি। প্রকৃত শ্রেণি-দৈর্ঘ্য $h = {h_s}$।")
        en_steps += [
            f"The maximum frequency is $f_1 = {f1}$, which lies in the continuous class **${l_s}\\text{{--}}{u_s}$** — this is the **modal class**.",
            f"Identify the formula parameters: $l = {l_s}$, $f_1 = {f1}$, $f_0 = {f0}$ (preceding class frequency), $f_2 = {f2}$ (succeeding class frequency), and $h = {h_s}$.",
            f"Apply the grouped Mode formula: $$\\text{{Mode}} = l + \\left(\\frac{{f_1 - f_0}}{{2f_1 - f_0 - f_2}}\\right) \\times h = {l_s} + \\left(\\frac{{{f1} - {f0}}}{{2({f1}) - {f0} - {f2}}}\\right) \\times {h_s}$$",
            f"Simplify: $$\\text{{Mode}} = {l_s} + \\frac{{{num_val} \\times {h_s}}}{{{den_val}}} = {l_s} + {(exact_mode - l):.4f}\\dots \\approx {ans_val:.2f}{unit_en}$$"
        ]
        bn_steps += [
            f"সর্বাধিক পরিসংখ্যা $f_1 = {f1}$, যা **${l_s}\\text{{--}}{u_s}$** শ্রেণিতে অবস্থিত; সুতরাং সংখ্যাগুরুমান সংবলিত শ্রেণি হলো **${l_s}\\text{{--}}{u_s}$**।",
            f"সূত্রের মানগুলি পাই: $l = {l_s}$, $f_1 = {f1}$, ঠিক পূর্ববর্তী শ্রেণির পরিসংখ্যা $f_0 = {f0}$, ঠিক পরবর্তী শ্রেণির পরিসংখ্যা $f_2 = {f2}$ এবং শ্রেণি-দৈর্ঘ্য $h = {h_s}$।",
            f"সংখ্যাগুরুমান নির্ণয়ের সূত্রে মান বসাই: $$\\text{{Mode}} = l + \\left(\\frac{{f_1 - f_0}}{{2f_1 - f_0 - f_2}}\\right) \\times h = {l_s} + \\left(\\frac{{{f1} - {f0}}}{{2({f1}) - {f0} - {f2}}}\\right) \\times {h_s}$$",
            f"সরল করে পাই: $$\\text{{Mode}} = {l_s} + \\frac{{{num_val} \\times {h_s}}}{{{den_val}}} = {l_s} + {(exact_mode - l):.4f}\\dots \\approx {ans_val:.2f}$$ অর্থাৎ নির্ণেয় সংখ্যাগুরুমান $= {ans_val:.2f}${unit_bn}।"
        ]

        items.append(make_q(
            qid=qid, number=num, category="Word Problem" if unit_bn else "Standard",
            score=score, marks=4, board_slot="Q15 (4M Statistics)", pyqs=pyqs,
            en_q=en_q,
            en_given=f"Modal class ${l_s}\\text{{--}}{u_s}$, $l = {l_s}, f_1 = {f1}, f_0 = {f0}, f_2 = {f2}, h = {h_s}$.",
            en_formula=r"$\text{Mode} = l + \left(\frac{f_1 - f_0}{2f_1 - f_0 - f_2}\right) \times h$.",
            en_steps=en_steps, en_ans=en_ans, en_consensus=en_cons, en_audit=en_aud,
            bn_q=bn_q,
            bn_given=f"সংখ্যাগুরুমান শ্রেণি ${l_s}\\text{{--}}{u_s}$, $l = {l_s}, f_1 = {f1}, f_0 = {f0}, f_2 = {f2}, h = {h_s}$।",
            bn_formula=r"$\text{Mode} = l + \left(\frac{f_1 - f_0}{2f_1 - f_0 - f_2}\right) \times h$।",
            bn_steps=bn_steps, bn_ans=bn_ans, bn_consensus=bn_cons, bn_audit=bn_aud,
            py_check=f"assert round({l} + (({f1}-{f0})/(2*{f1}-{f0}-{f2}))*{h}, 2) == {ans_val}",
            table_en={"headers": hdr_en, "rows": rows, "caption": cap_en},
            bn_table_headers=hdr_bn,
            bn_table_caption=cap_bn,
            diagram_en={
                "type": "statistics",
                "title": diag_t_en,
                "caption": f"Modal bar ${l_s}\\text{{--}}{u_s}$ with classical X-diagonals locating Mode $\\approx {ans_val:.2f}$.",
                "chartType": "histogram-mode",
                "xLabel": x_lbl_en,
                "yLabel": y_lbl_en,
                "bars": bars,
                "modeMarker": {"x": round(exact_mode, 2), "label": f"Mode ≈ {ans_val:.2f}"},
            },
            bn_diag_title=diag_t_bn,
            bn_diag_caption=f"সংখ্যাগুরুমান শ্রেণি ${l_s}\\text{{--}}{u_s}$-এ কর্ণছেদ বিন্দু থেকে সংখ্যাগুরুমান $\\approx {ans_val:.2f}$।",
        ))

    # 26.4 Q5 — Entrance exam ages -> 18.90
    add_grouped_mode(
        qid="ch26-ex26.4-q5", num="5", score=88, pyqs=["2017", "2020", "2024"],
        classes=[(16, 18, 45), (18, 20, 75), (20, 22, 38), (22, 24, 22), (24, 26, 20)],
        inclusive=False,
        en_q=r"Find the mode from the age distribution table of examinees in an entrance examination: Age (years): $16\text{--}18$ ($45$), $18\text{--}20$ ($75$), $20\text{--}22$ ($38$), $22\text{--}24$ ($22$), $24\text{--}26$ ($20$).",
        bn_q=r"একটি প্রবেশিকা পরীক্ষায় পরীক্ষার্থীর বয়সের পরিসংখ্যা বিভাজন ছক থেকে সংখ্যাগুরুমান নির্ণয় করি: বয়স (বছরে): $16\text{--}18$ ($45$), $18\text{--}20$ ($75$), $20\text{--}22$ ($38$), $22\text{--}24$ ($22$), $24\text{--}26$ ($20$)।",
        unit_en=r"\text{ years}", unit_bn=" বছর (প্রায়)", ans_val=18.90,
        en_ans=r"Mode of ages $= 18.90\text{ years}$ (approx.).",
        bn_ans=r"পরীক্ষার্থীদের বয়সের সংখ্যাগুরুমান $= 18.90$ বছর (প্রায়)।",
        en_cons=r"Must-Do grouped Mode classic for Q15! Fastest 4-mark question in Madhyamik — requires NO extra table columns once $f_1, f_0, f_2$ are read cleanly.",
        bn_cons=r"মাধ্যমিক প্রশ্ন ১৫-এর অবশ্যপাঠ্য সংখ্যাগুরুমান অঙ্ক! দ্রুত ও নির্ভুলভাবে পূর্ণ ৪ নম্বর তোলার সেরা সুযোগ।",
        en_aud=r"Matches মিলিয়ে দেখি (p. 377): $18.90$ বছর (প্রায়); exact $18 + 60/67 = 18.8955 \approx 18.90$.",
        bn_aud=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $18.90$ বছর (প্রায়)।",
        col0_en=r"Age (years)", col1_en=r"Examinees ($f_i$)",
        col0_bn=r"বয়স (বছরে)", col1_bn=r"পরীক্ষার্থীর সংখ্যা ($f_i$)",
        cap_en=r"Age distribution of $200$ entrance examinees (Kose Dekhi 26.4, Q5).",
        cap_bn=r"প্রবেশিকা পরীক্ষার পরীক্ষার্থীদের বয়সের তালিকা (কষে দেখি ২৬.৪, প্রশ্ন ৫)।",
        diag_t_en="Histogram & Graphical Mode: Entrance Examinees' Ages (Mode ≈ 18.90)",
        diag_t_bn="প্রবেশিকা পরীক্ষার্থীদের বয়সের আয়তলেখ ও সংখ্যাগুরুমান (১৮.৯০ বছর)",
        x_lbl_en="Age (years)", y_lbl_en="Examinees",
    )

    # 26.4 Q6 — 80 students periodic test marks -> 21.76
    add_grouped_mode(
        qid="ch26-ex26.4-q6", num="6", score=86, pyqs=["2018", "2022"],
        classes=[(0, 5, 2), (5, 10, 6), (10, 15, 10), (15, 20, 16), (20, 25, 22), (25, 30, 11), (30, 35, 8), (35, 40, 5)],
        inclusive=False,
        en_q=r"Observe the frequency distribution table of marks obtained by $80$ students in a periodic class test and find the mode: Marks: $0\text{--}5$ ($2$), $5\text{--}10$ ($6$), $10\text{--}15$ ($10$), $15\text{--}20$ ($16$), $20\text{--}25$ ($22$), $25\text{--}30$ ($11$), $30\text{--}35$ ($8$), $35\text{--}40$ ($5$).",
        bn_q=r"শ্রেণির একটি পর্যায়ক্রমিক পরীক্ষায় $80$ জন ছাত্রছাত্রীর প্রাপ্ত নম্বরের পরিসংখ্যা বিভাজন তালিকা দেখি ও সংখ্যাগুরুমান নির্ণয় করি। নম্বর: $0\text{--}5$ ($2$), $5\text{--}10$ ($6$), $10\text{--}15$ ($10$), $15\text{--}20$ ($16$), $20\text{--}25$ ($22$), $25\text{--}30$ ($11$), $30\text{--}35$ ($8$), $35\text{--}40$ ($5$)।",
        unit_en="", unit_bn=" (প্রায়)", ans_val=21.76,
        en_ans=r"Mode of marks $= 21.76$ (approx.).",
        bn_ans=r"প্রাপ্ত নম্বরের সংখ্যাগুরুমান $= 21.76$ (প্রায়)।",
        en_cons=r"High-priority Q15 Mode problem: $20 + \frac{6}{17}\times 5 = 20 + \frac{30}{17} \approx 21.76$. Always verify the final mode lies inside the modal class $20\text{--}25$.",
        bn_cons=r"অতি গুরুত্বপূর্ণ সংখ্যাগুরুমান অঙ্ক; চূড়ান্ত উত্তর সর্বদা সংখ্যাগুরুমান শ্রেণির ($20\text{--}25$) মধ্যে থাকবে।",
        en_aud=r"Matches মিলিয়ে দেখি (p. 377): $21.76$ (প্রায়); exact $20 + 30/17 = 21.7647 \approx 21.76$.",
        bn_aud=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $21.76$ (প্রায়)।",
        col0_en=r"Marks", col1_en=r"Students ($f_i$)",
        col0_bn=r"নম্বর", col1_bn=r"ছাত্রছাত্রীর সংখ্যা ($f_i$)",
        cap_en=r"Periodic test marks of $80$ students (Kose Dekhi 26.4, Q6).",
        cap_bn=r"$80$ জন ছাত্রছাত্রীর পর্যায়ক্রমিক পরীক্ষার নম্বর তালিকা (কষে দেখি ২৬.৪, প্রশ্ন ৬)।",
        diag_t_en="Histogram & Graphical Mode: Periodic Test Marks (Mode ≈ 21.76)",
        diag_t_bn="৮০ জন ছাত্রছাত্রীর নম্বরের আয়তলেখ ও সংখ্যাগুরুমান (২১.৭৬)",
        x_lbl_en="Marks", y_lbl_en="Students",
    )

    # 26.4 Q7 — Continuous mode -> 17.38
    add_grouped_mode(
        qid="ch26-ex26.4-q7", num="7", score=80, pyqs=["2019"],
        classes=[(0, 5, 5), (5, 10, 12), (10, 15, 18), (15, 20, 28), (20, 25, 17), (25, 30, 12), (30, 35, 8)],
        inclusive=False,
        en_q=r"Find the mode of the following frequency distribution: Class: $0\text{--}5$ ($5$), $5\text{--}10$ ($12$), $10\text{--}15$ ($18$), $15\text{--}20$ ($28$), $20\text{--}25$ ($17$), $25\text{--}30$ ($12$), $30\text{--}35$ ($8$).",
        bn_q=r"নীচের পরিসংখ্যা বিভাজনের সংখ্যাগুরুমান নির্ণয় করি: শ্রেণি: $0\text{--}5$ ($5$), $5\text{--}10$ ($12$), $10\text{--}15$ ($18$), $15\text{--}20$ ($28$), $20\text{--}25$ ($17$), $25\text{--}30$ ($12$), $30\text{--}35$ ($8$)।",
        unit_en="", unit_bn=" (প্রায়)", ans_val=17.38,
        en_ans=r"Mode $= 17.38$ (approx.).",
        bn_ans=r"নির্ণেয় সংখ্যাগুরুমান $= 17.38$ (প্রায়)।",
        en_cons=r"Clean continuous grouped Mode drill ($N = 100$): $15 + \frac{10}{21}\times 5 = 15 + \frac{50}{21} \approx 17.38$.",
        bn_cons=r"অবিচ্ছিন্ন শ্রেণির সংখ্যাগুরুমান নির্ণয়: $15 + \frac{50}{21} \approx 17.38$।",
        en_aud=r"Matches মিলিয়ে দেখি (p. 377): $17.38$ (প্রায়); exact $15 + 50/21 = 17.3810 \approx 17.38$.",
        bn_aud=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $17.38$ (প্রায়)।",
        col0_en=r"Class", col1_en=r"Frequency ($f_i$)",
        col0_bn=r"শ্রেণি", col1_bn=r"পরিসংখ্যা ($f_i$)",
        cap_en=r"Continuous grouped frequency table (Kose Dekhi 26.4, Q7).",
        cap_bn=r"পরিসংখ্যা বিভাজন তালিকা (কষে দেখি ২৬.৪, প্রশ্ন ৭)।",
        diag_t_en="Histogram & Graphical Mode for Q7 (Mode ≈ 17.38)",
        diag_t_bn="প্রশ্ন ৭-এর আয়তলেখ ও সংখ্যাগুরুমান (১৭.৩৮)",
        x_lbl_en="Class Interval", y_lbl_en="Frequency",
    )

    # 26.4 Q8 — Inclusive boundaries 45-54 .. 95-104 -> 78.44
    add_grouped_mode(
        qid="ch26-ex26.4-q8", num="8", score=93, pyqs=["2019", "2023", "2025"],
        classes=[(45, 54, 8), (55, 64, 13), (65, 74, 19), (75, 84, 32), (85, 94, 12), (95, 104, 6)],
        inclusive=True,
        en_q=r"Find the mode of the following frequency distribution: Class: $45\text{--}54$ ($8$), $55\text{--}64$ ($13$), $65\text{--}74$ ($19$), $75\text{--}84$ ($32$), $85\text{--}94$ ($12$), $95\text{--}104$ ($6$). [Hint: Since the lower class boundary of the modal class is used, convert the class limits to continuous class boundaries.]",
        bn_q=r"নীচের পরিসংখ্যা বিভাজনের সংখ্যাগুরুমান নির্ণয় করি: শ্রেণি: $45\text{--}54$ ($8$), $55\text{--}64$ ($13$), $65\text{--}74$ ($19$), $75\text{--}84$ ($32$), $85\text{--}94$ ($12$), $95\text{--}104$ ($6$)। [সংকেত: যেহেতু সংখ্যাগুরুমান সংবলিত শ্রেণির নিম্ন শ্রেণি-সীমানা নেওয়া হয়, তাই শ্রেণি-সীমাকে শ্রেণি-সীমানায় পরিণত করতে হবে।]",
        unit_en="", unit_bn=" (প্রায়)", ans_val=78.44,
        en_ans=r"Mode $= 78.44$ (approx.).",
        bn_ans=r"নির্ণেয় সংখ্যাগুরুমান $= 78.44$ (প্রায়)।",
        en_cons=r"Must-Do inclusive-boundary Mode classic for Q15! Trap: taking $l = 75$ and $h = 9$ instead of continuous boundary $l = 74.5$ and true width $h = 10$!",
        bn_cons=r"মাধ্যমিক প্রশ্ন ১৫-এর অবশ্যপাঠ্য অন্তর্ভুক্ত শ্রেণির সংখ্যাগুরুমান! সর্বদা $l = 74.5$ এবং প্রকৃত শ্রেণি-দৈর্ঘ্য $h = 10$ নেবে।",
        en_aud=r"Matches মিলিয়ে দেখি (p. 377): $78.44$ (প্রায়); exact $74.5 + 130/33 = 78.4394 \approx 78.44$.",
        bn_aud=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $78.44$ (প্রায়)।",
        col0_en=r"Class Limit", col1_en=r"Frequency ($f_i$)",
        col0_bn=r"শ্রেণি-সীমা", col1_bn=r"পরিসংখ্যা ($f_i$)",
        cap_en=r"Continuous boundary conversion for inclusive Mode (Kose Dekhi 26.4, Q8).",
        cap_bn=r"অন্তর্ভুক্ত শ্রেণি থেকে অবিচ্ছিন্ন শ্রেণি-সীমানা ও সংখ্যাগুরুমান ছক (কষে দেখি ২৬.৪, প্রশ্ন ৮)।",
        diag_t_en="Continuous-Boundary Histogram & Mode for Q8 (Mode ≈ 78.44)",
        diag_t_bn="প্রশ্ন ৮-এর অবিচ্ছিন্ন আয়তলেখ ও সংখ্যাগুরুমান (৭৮.৪৪)",
        x_lbl_en="Continuous Class Boundary", y_lbl_en="Frequency",
    )

    # 26.4 Q9(A) — All 5 MCQs
    items.append(make_q(
        qid="ch26-ex26.4-q9a", number="9(A)", category="MCQ",
        score=86, marks=1, board_slot="Q1 (1M MCQ)", pyqs=["2017", "2019", "2022", "2024"],
        en_q=(
            r"**Multiple Choice Questions (M.C.Q.) — Solve all 5 sub-parts:**" "\n"
            r"(i) The graph from which the median of a frequency distribution is obtained is: (a) Frequency curve  (b) Frequency polygon  (c) Histogram  (d) Ogive" "\n"
            r"(ii) If the mean of the numbers $6, 7, x, 8, y, 14$ is $9$, then: (a) $x + y = 21$  (b) $x + y = 19$  (c) $x - y = 21$  (d) $x - y = 19$" "\n"
            r"(iii) If $35$ is removed from the data $30, 34, 35, 36, 37, 38, 39, 40$, the median increases by: (a) $2$  (b) $1.5$  (c) $1$  (d) $0.5$" "\n"
            r"(iv) If the mode of the data $16, 15, 17, 16, 15, x, 19, 17, 14$ is $15$, then the value of $x$ is: (a) $15$  (b) $16$  (c) $17$  (d) $19$" "\n"
            r"(v) If the median of the ascending data $8, 9, 12, 17, x+2, x+4, 30, 31, 34, 39$ is $24$, then the value of $x$ is: (a) $22$  (b) $21$  (c) $20$  (d) $24$"
        ),
        en_given=r"Five official WBBSE Madhyamik Statistics MCQs spanning Ogive, Mean, Median shift, Mode, and ascending-order Median.",
        en_formula=r"Mean $= \frac{\sum x_i}{n}$; Even/Odd Median definitions; Mode = most frequent value.",
        en_steps=[
            r"**(i)** The median of a frequency distribution is read graphically from an **Ogive** (cumulative frequency curve) $\implies$ **(d)**.",
            r"**(ii)** $\frac{6 + 7 + x + 8 + y + 14}{6} = 9 \implies 35 + x + y = 54 \implies x + y = 19$ $\implies$ **(b)**.",
            r"**(iii)** Original $8$ terms: $\text{Median}_1 = \frac{36 + 37}{2} = 36.5$. After removing $35$ ($7$ terms left: $30, 34, 36, 37, 38, 39, 40$): $\text{Median}_2 = 37$. Increase $= 37 - 36.5 = 0.5$ $\implies$ **(d)**.",
            r"**(iv)** Excluding $x$, frequencies are: $15$ ($2$), $16$ ($2$), $17$ ($2$), $14$ ($1$), $19$ ($1$). For $15$ to be the unique mode (frequency $3$), we must have $x = 15$ $\implies$ **(a)**.",
            r"**(v)** There are $10$ ascending terms, so median is the average of the $5^{\text{th}}$ and $6^{\text{th}}$ terms: $$\frac{(x + 2) + (x + 4)}{2} = 24 \implies \frac{2x + 6}{2} = 24 \implies x + 3 = 24 \implies x = 21$$ $\implies$ **(b)**."
        ],
        en_ans=r"(i) **(d)** Ogive; (ii) **(b)** $x + y = 19$; (iii) **(d)** $0.5$; (iv) **(a)** $15$; (v) **(b)** $21$.",
        en_consensus=r"Highest-frequency Statistics Q1 MCQ set in Madhyamik! Parts (ii), (iii), and (v) recur almost verbatim across board years.",
        en_audit=r"All 5 options match মিলিয়ে দেখি (p. 377) verbatim: (i) d, (ii) b, (iii) d, (iv) a, (v) b.",
        bn_q=(
            r"**বহুবিকল্পীয় প্রশ্ন (M.C.Q.) — ৫টি উপপ্রশ্নের সম্পূর্ণ সমাধান:**" "\n"
            r"(i) একটি পরিসংখ্যা বিভাজনের মধ্যমা যে লেখচিত্রের সাহায্যে পাওয়া যায় তা হলো: (a) পরিসংখ্যা রেখা  (b) পরিসংখ্যা বহুভুজ  (c) আয়তলেখ  (d) ওজাইভ" "\n"
            r"(ii) $6, 7, x, 8, y, 14$ সংখ্যাগুলির গড় $9$ হলে: (a) $x + y = 21$  (b) $x + y = 19$  (c) $x - y = 21$  (d) $x - y = 19$" "\n"
            r"(iii) $30, 34, 35, 36, 37, 38, 39, 40$ তথ্যে $35$ না থাকলে মধ্যমা বৃদ্ধি পায়: (a) $2$  (b) $1.5$  (c) $1$  (d) $0.5$" "\n"
            r"(iv) $16, 15, 17, 16, 15, x, 19, 17, 14$ তথ্যের সংখ্যাগুরুমান $15$ হলে $x$-এর মান: (a) $15$  (b) $16$  (c) $17$  (d) $19$" "\n"
            r"(v) ঊর্ধ্বক্রমানুসারে সাজানো $8, 9, 12, 17, x+2, x+4, 30, 31, 34, 39$ তথ্যের মধ্যমা $24$ হলে, $x$-এর মান: (a) $22$  (b) $21$  (c) $20$  (d) $24$"
        ),
        bn_given=r"ওজাইভ, গড়, মধ্যমা ও সংখ্যাগুরুমান ভিত্তিক ৫টি বহুবিকল্পীয় প্রশ্ন।",
        bn_formula=r"গড় $= \frac{\sum x_i}{n}$; যুগ্ম/অযুগ্ম মধ্যমা; সংখ্যাগুরুমান = সর্বাধিক পরিসংখ্যাযুক্ত মান।",
        bn_steps=[
            r"**(i)** পরিসংখ্যা বিভাজনের মধ্যমা **ওজাইভ** লেখচিত্রের সাহায্যে পাওয়া যায় $\implies$ **(d)**।",
            r"**(ii)** $\frac{6 + 7 + x + 8 + y + 14}{6} = 9 \implies 35 + x + y = 54 \implies x + y = 19$ $\implies$ **(b)**।",
            r"**(iii)** প্রথম মধ্যমা $= \frac{36 + 37}{2} = 36.5$। $35$ বাদ দিলে বাকি $7$টি পদের মধ্যমা $= 37$। সুতরাং বৃদ্ধি $= 37 - 36.5 = 0.5$ $\implies$ **(d)**।",
            r"**(iv)** $x$ বাদে $15, 16, 17$ প্রত্যেকেই $2$ বার করে আছে; সংখ্যাগুরুমান $15$ হতে হলে $15$-এর পরিসংখ্যা সর্বাধিক ($3$) হতে হবে, তাই $x = 15$ $\implies$ **(a)**।",
            r"**(v)** $10$টি পদের মধ্যমা $= \frac{(x + 2) + (x + 4)}{2} = x + 3 = 24 \implies x = 21$ $\implies$ **(b)**।"
        ],
        bn_ans=r"(i) **(d)** ওজাইভ; (ii) **(b)** $x + y = 19$; (iii) **(d)** $0.5$; (iv) **(a)** $15$; (v) **(b)** $21$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১ (MCQ)-এর অত্যন্ত সম্ভাব্য ৫টি প্রশ্ন; (iii) ও (v) নম্বর বারবার বোর্ডে আসে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে ৫টি উত্তরই হুবহু মিলেছে: (i) d, (ii) b, (iii) d, (iv) a, (v) b।",
        py_check="assert 9*6-(6+7+8+14)==19 and isclose(statistics.median([30,34,36,37,38,39,40])-statistics.median([30,34,35,36,37,38,39,40]), 0.5) and (2*24-6)//2==21",
    ))

    # 26.4 Q9(B) — True/False
    items.append(make_q(
        qid="ch26-ex26.4-q9b", number="9(B)", category="True/False",
        score=68, marks=1, board_slot="Q3 (1M T/F)", pyqs=["2018", "2023"],
        en_q=(
            r"**Write whether the following statements are True or False:**" "\n"
            r"(i) The mode of the data $2, 3, 9, 10, 9, 3, 9$ is $10$." "\n"
            r"(ii) The median of the data $3, 14, 18, 20, 5$ is $18$."
        ),
        en_given=r"(i) Raw list of $7$ numbers; (ii) Unsorted list of $5$ numbers.",
        en_formula=r"Mode = most frequent value (NOT maximum value!); Median requires sorting first.",
        en_steps=[
            r"**(i)** In $2, 3, 9, 10, 9, 3, 9$, the number $9$ appears $3$ times (highest frequency), whereas $10$ appears only once ($10$ is the maximum value, NOT the mode!). Therefore Mode $= 9 \neq 10$ $\implies$ **False**.",
            r"**(ii)** First sort $3, 14, 18, 20, 5$ in ascending order: $3, 5, \mathbf{14}, 18, 20$. The $3^{\text{rd}}$ (middle) term is $14 \neq 18$ (picking $18$ without sorting is a classic trap!). Hence **False**."
        ],
        en_ans=r"(i) **False**; (ii) **False**.",
        en_consensus=r"Classic Q3 True/False pair targeting the two biggest conceptual misconceptions: confusing Mode with Maximum, and finding Median without sorting!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): (i) মিথ্যা (False), (ii) মিথ্যা (False).",
        bn_q=(
            r"**নীচের বিবৃতিগুলি সত্য না মিথ্যা লিখি:**" "\n"
            r"(i) $2, 3, 9, 10, 9, 3, 9$ তথ্যের সংখ্যাগুরুমান $10$।" "\n"
            r"(ii) $3, 14, 18, 20, 5$ তথ্যের মধ্যমা $18$।"
        ),
        bn_given=r"(i) $7$টি পদের তালিকা; (ii) অসজ্জিত $5$টি পদের তালিকা।",
        bn_formula=r"সংখ্যাগুরুমান = সর্বাধিক বার আগত মান (বৃহত্তম মান নয়); মধ্যমার আগে ঊর্ধ্বক্রমে সাজাতে হয়।",
        bn_steps=[
            r"**(i)** প্রদত্ত তথ্যে $9$ সবচেয়ে বেশি ($3$ বার) আছে এবং $10$ আছে মাত্র $1$ বার। তাই সংখ্যাগুরুমান $= 9 \neq 10$ $\implies$ বিবৃতিটি **মিথ্যা**।",
            r"**(ii)** তথ্যগুলিকে ঊর্ধ্বক্রমে সাজিয়ে পাই: $3, 5, \mathbf{14}, 18, 20$। মাঝের পদ (মধ্যমা) $= 14 \neq 18$ $\implies$ বিবৃতিটি **মিথ্যা**।"
        ],
        bn_ans=r"(i) **মিথ্যা**; (ii) **মিথ্যা**।",
        bn_consensus=r"দুটি প্রচলিত ভুল ধারণা যাচাই করে: সংখ্যাগুরুমান মানে বৃহত্তম সংখ্যা নয়, এবং না সাজিয়ে মধ্যমা নির্ণয় করা যায় না।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: (i) মিথ্যা, (ii) মিথ্যা।",
        py_check="assert statistics.mode([2,3,9,10,9,3,9]) == 9 != 10 and statistics.median([3,14,18,20,5]) == 14 != 18",
    ))

    # 26.4 Q9(C) — Fill in Blanks
    items.append(make_q(
        qid="ch26-ex26.4-q9c", number="9(C)", category="Fill in Blanks",
        score=76, marks=1, board_slot="Q2 (1M Fill)", pyqs=["2018", "2020", "2024"],
        en_q=(
            r"**Fill in the blanks:**" "\n"
            r"(i) Arithmetic mean, median, and mode are measures of _____ tendency." "\n"
            r"(ii) If the mean of $x_1, x_2, x_3, \dots, x_n$ is $\bar{x}$, then the mean of $ax_1, ax_2, ax_3, \dots, ax_n$ is _____, where $a \neq 0$." "\n"
            r"(iii) While calculating the arithmetic mean of grouped data by the Step-Deviation Method, the class widths of all classes are _____."
        ),
        en_given=r"Three foundational definitions/properties of central tendency and Step-Deviation.",
        en_formula=r"Linearity of mean: $\overline{ax} = a\bar{x}$; Step-Deviation requires uniform class width $h$.",
        en_steps=[
            r"**(i)** Mean, median, and mode all measure the center of a distribution, so they are measures of **central** (কেন্দ্রীয়) tendency.",
            r"**(ii)** $\frac{ax_1 + ax_2 + \dots + ax_n}{n} = a \cdot \frac{x_1 + x_2 + \dots + x_n}{n} = a\bar{x}$.",
            r"**(iii)** Step-Deviation formula $\bar{x} = a + h\frac{\sum f_i u_i}{\sum f_i}$ requires a single common width $h$, so all class widths must be **equal** (সমান)."
        ],
        en_ans=r"(i) **central**; (ii) **$a\bar{x}$**; (iii) **equal**.",
        en_consensus=r"High-priority Q2 Fill-in-Blanks trio from Kose Dekhi 26.4 — all three appear repeatedly in Madhyamik question papers.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): (i) কেন্দ্রীয় (central), (ii) $a\cdot\bar{x}$, (iii) সমান (equal).",
        bn_q=(
            r"**শূন্যস্থান পূরণ করি:**" "\n"
            r"(i) যৌগিক গড়, মধ্যমা, সংখ্যাগুরুমান হলো _____ প্রবণতার মাপক।" "\n"
            r"(ii) $x_1, x_2, x_3, \dots, x_n$-এর গড় $\bar{x}$ হলে, $ax_1, ax_2, ax_3, \dots, ax_n$-এর গড় _____, যেখানে $a \neq 0$।" "\n"
            r"(iii) ক্রম-বিচ্যুতি পদ্ধতিতে বিন্যস্ত রাশিতথ্যের যৌগিক গড় নির্ণয়ের সময় সকল শ্রেণির শ্রেণি-দৈর্ঘ্য _____।"
        ),
        bn_given=r"কেন্দ্রীয় প্রবণতা, গড়ের রৈখিক ধর্ম এবং ক্রমবিচ্যুতি পদ্ধতির শর্ত।",
        bn_formula=r"$\frac{\sum ax_i}{n} = a\bar{x}$; ক্রম-বিচ্যুতির জন্য সমান শ্রেণি-দৈর্ঘ্য $h$ আবশ্যক।",
        bn_steps=[
            r"**(i)** যৌগিক গড়, মধ্যমা ও সংখ্যাগুরুমান হলো **কেন্দ্রীয়** প্রবণতার মাপক।",
            r"**(ii)** $\frac{ax_1 + ax_2 + \dots + ax_n}{n} = a \cdot \frac{x_1 + x_2 + \dots + x_n}{n} = a\bar{x}$।",
            r"**(iii)** ক্রম-বিচ্যুতি সূত্রে একটি নির্দিষ্ট শ্রেণি-দৈর্ঘ্য $h$ ব্যবহৃত হয়, তাই সকল শ্রেণির শ্রেণি-দৈর্ঘ্য **সমান** হতে হয়।"
        ],
        bn_ans=r"(i) **কেন্দ্রীয়**; (ii) **$a\bar{x}$**; (iii) **সমান**।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ২ (শূন্যস্থান পূরণ)-এর তিনটি অত্যন্ত গুরুত্বপূর্ণ নিয়ম।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: (i) কেন্দ্রীয়, (ii) $a\cdot\bar{x}$, (iii) সমান।",
        py_check="assert isclose(statistics.mean([3*2, 3*4, 3*6, 3*8]), 3 * statistics.mean([2, 4, 6, 8]))",
    ))

    # 26.4 Q10(i) — Upper limit of median class minus lower limit of modal class = 145 - 125 = 20
    cls10i = [(65, 85, 4), (85, 105, 15), (105, 125, 3), (125, 145, 20), (145, 165, 14), (165, 185, 7), (185, 205, 14)]
    rows10i, cf_acc = [], 0
    for l, u, f in cls10i:
        cf_acc += f
        rows10i.append([f"{l}–{u}", str(f), str(cf_acc)])
    rows10i.append([r"$\Sigma$", r"$N = 77$", "—"])
    items.append(make_q(
        qid="ch26-ex26.4-q10i", number="10(i)", category="Short Answer (VSA)",
        score=85, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2018", "2023"],
        en_q=r"Find the difference between the upper class boundary of the median class and the lower class boundary of the modal class from the following frequency distribution table: Class: $65\text{--}85$ ($4$), $85\text{--}105$ ($15$), $105\text{--}125$ ($3$), $125\text{--}145$ ($20$), $145\text{--}165$ ($14$), $165\text{--}185$ ($7$), $185\text{--}205$ ($14$).",
        en_given=r"Continuous frequency distribution with $N = 77$ ($\frac{N}{2} = 38.5$).",
        en_formula=r"Median class: first class with $cf \ge \frac{N}{2}$; Modal class: class with maximum $f_i$.",
        en_steps=[
            r"Compute cumulative frequencies ($cf$): $4, 19, 22, 42, 56, 63, 77$. Thus $N = 77$ and $\frac{N}{2} = 38.5$.",
            r"Since $cf = 42$ is the first cumulative frequency $\ge 38.5$, the **median class** is **$125\text{--}145$**, whose upper class boundary is **$145$**.",
            r"The maximum frequency is $20$ in class **$125\text{--}145$**, so the **modal class** is also **$125\text{--}145$**, whose lower class boundary is **$125$**.",
            r"Required difference $= 145 - 125 = 20$."
        ],
        en_ans=r"Required difference $= 20$.",
        en_consensus=r"Star 2-mark Q4 Board Favourite testing BOTH median class and modal class identification in one compact problem!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): 10(i) $20$; Python verified $145 - 125 = 20$.",
        bn_q=r"শ্রেণি: $65\text{--}85$ ($4$), $85\text{--}105$ ($15$), $105\text{--}125$ ($3$), $125\text{--}145$ ($20$), $145\text{--}165$ ($14$), $165\text{--}185$ ($7$), $185\text{--}205$ ($14$)। উপরের পরিসংখ্যা বিভাজন ছকের মধ্যমা শ্রেণির ঊর্ধ্ব শ্রেণি-সীমানা এবং সংখ্যাগুরুমান শ্রেণির নিম্ন শ্রেণি-সীমানার অন্তরফল নির্ণয় করি।",
        bn_given=r"মোট পরিসংখ্যা $N = 77$, সুতরাং $\frac{N}{2} = 38.5$।",
        bn_formula=r"মধ্যমা শ্রেণি: $cf \ge \frac{N}{2}$; সংখ্যাগুরুমান শ্রেণি: সর্বাধিক পরিসংখ্যাযুক্ত শ্রেণি।",
        bn_steps=[
            r"ক্রমযৌগিক পরিসংখ্যা ($cf$): $4, 19, 22, 42, 56, 63, 77$। মোট $N = 77 \implies \frac{N}{2} = 38.5$।",
            r"$38.5$-এর ঠিক বেশি ক্রমযৌগিক পরিসংখ্যা $42$ হওয়ায় **মধ্যমা শ্রেণি** $= 125\text{--}145$, যার ঊর্ধ্ব শ্রেণি-সীমানা $= 145$।",
            r"সর্বাধিক পরিসংখ্যা $20$ হওয়ায় **সংখ্যাগুরুমান শ্রেণি** $= 125\text{--}145$, যার নিম্ন শ্রেণি-সীমানা $= 125$।",
            r"অতএব নির্ণেয় অন্তরফল $= 145 - 125 = 20$।"
        ],
        bn_ans=r"নির্ণেয় অন্তরফল $= 20$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অতি জনপ্রিয় প্রশ্ন—একই ছক থেকে মধ্যমা শ্রেণি ও সংখ্যাগুরুমান শ্রেণি উভয়ই চিহ্নিত করতে হয়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: 10(i) $20$।",
        py_check="fs=[4,15,3,20,14,7,14]; assert sum(fs)==77 and sum(fs[:4])==42 >= 38.5 and max(fs)==20 and 145-125==20",
        table_en={"headers": [r"Class", r"Frequency ($f_i$)", r"Cum. Freq. ($cf$)"], "rows": rows10i, "caption": r"Cumulative frequency table for Q10(i) (Kose Dekhi 26.4)."},
        bn_table_headers=[r"শ্রেণি", r"পরিসংখ্যা ($f_i$)", r"ক্রমযৌগিক পরিসংখ্যা ($cf$)"],
        bn_table_caption=r"মধ্যমা ও সংখ্যাগুরুমান শ্রেণি নির্ণয়ের ছক (কষে দেখি ২৬.৪, প্রশ্ন ১০(i))।",
    ))

    # 26.4 Q10(ii) — 150 athletes 100m hurdles, completed in < 14.6 s = 82
    cls10ii = [("13.8–14", 2), ("14–14.2", 4), ("14.2–14.4", 5), ("14.4–14.6", 71), ("14.6–14.8", 48), ("14.8–15", 20)]
    rows10ii, cf_acc = [], 0
    for lbl, f in cls10ii:
        cf_acc += f
        rows10ii.append([lbl, str(f), str(cf_acc)])
    rows10ii.append([r"$\Sigma$", r"$N = 150$", "—"])
    items.append(make_q(
        qid="ch26-ex26.4-q10ii", number="10(ii)", category="Short Answer (VSA)",
        score=70, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2019"],
        en_q=r"The time (in seconds) taken by $150$ athletes to complete a $100\text{ m}$ hurdle race is given below: $13.8\text{--}14$ ($2$), $14\text{--}14.2$ ($4$), $14.2\text{--}14.4$ ($5$), $14.4\text{--}14.6$ ($71$), $14.6\text{--}14.8$ ($48$), $14.8\text{--}15$ ($20$). Find how many athletes completed the $100\text{ m}$ race in less than $14.6\text{ seconds}$.",
        en_given=r"Grouped time intervals for $150$ athletes; need cumulative frequency up to upper limit $14.6\text{ s}$.",
        en_formula=r"Number completing in $< 14.6\text{ s} =$ sum of frequencies of all classes ending at or below $14.6$.",
        en_steps=[
            r"Identify all time intervals strictly below $14.6\text{ seconds}$: $13.8\text{--}14$, $14\text{--}14.2$, $14.2\text{--}14.4$, and $14.4\text{--}14.6$.",
            r"Sum their frequencies (cumulative frequency at $< 14.6$): $$2 + 4 + 5 + 71 = 82$$"
        ],
        en_ans=r"$82$ athletes completed the $100\text{ m}$ race in less than $14.6\text{ seconds}$.",
        en_consensus=r"Direct 2-mark cumulative-frequency concept check (note $14.4\text{--}14.6$ excludes the upper boundary $14.6$, so all $71$ athletes finished in $< 14.6\text{ s}$).",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): 10(ii) $82$; Python verified $2+4+5+71 = 82$.",
        bn_q=r"$150$ জন অ্যাথলিট $100$ মিটার হার্ডল রেস যত সেকেন্ডে সম্পূর্ণ করে তার পরিসংখ্যা বিভাজন ছক: সময় (সেকেন্ডে): $13.8\text{--}14$ ($2$), $14\text{--}14.2$ ($4$), $14.2\text{--}14.4$ ($5$), $14.4\text{--}14.6$ ($71$), $14.6\text{--}14.8$ ($48$), $14.8\text{--}15$ ($20$)। $14.6$ সেকেন্ডের কম সময়ে কতজন অ্যাথলিট $100$ মিটার দৌড় সম্পন্ন করে নির্ণয় করি।",
        bn_given=r"$150$ জন অ্যাথলিটের সময়ের পরিসংখ্যা বিভাজন ছক।",
        bn_formula=r"$14.6$ সেকেন্ডের কম সময়ে দৌড় সম্পন্নকারীর সংখ্যা $= 14.6$ পর্যন্ত ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা।",
        bn_steps=[
            r"$14.6$ সেকেন্ডের কম সময়ের অন্তর্ভুক্ত শ্রেণিগুলি হলো $13.8\text{--}14$, $14\text{--}14.2$, $14.2\text{--}14.4$ এবং $14.4\text{--}14.6$।",
            r"এদের পরিসংখ্যাগুলির সমষ্টি নির্ণয় করি: $$2 + 4 + 5 + 71 = 82$$ অর্থাৎ $82$ জন অ্যাথলিট $14.6$ সেকেন্ডের কম সময়ে দৌড় সম্পন্ন করে।"
        ],
        bn_ans=r"$82$ জন অ্যাথলিট $14.6$ সেকেন্ডের কম সময়ে দৌড় সম্পন্ন করে।",
        bn_consensus=r"ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যার সহজ ২ নম্বরের প্রয়োগ।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: 10(ii) $82$।",
        py_check="assert 2+4+5+71 == 82 and 2+4+5+71+48+20 == 150",
        table_en={"headers": [r"Time (seconds)", r"Athletes ($f_i$)", r"Cum. Freq. ($cf$)"], "rows": rows10ii, "caption": r"Cumulative frequency table for $150$ hurdle athletes (Kose Dekhi 26.4, Q10(ii))."},
        bn_table_headers=[r"সময় (সেকেন্ডে)", r"অ্যাথলিটের সংখ্যা ($f_i$)", r"ক্রমযৌগিক পরিসংখ্যা ($cf$)"],
        bn_table_caption=r"$150$ জন অ্যাথলিটের দৌড়ের সময়ের ক্রমযৌগিক পরিসংখ্যা ছক (কষে দেখি ২৬.৪, প্রশ্ন ১০(ii))।",
    ))

    # 26.4 Q10(iii) — Mean = 8.1, sum(fx) = 132 + 5k, sum(f) = 20 -> k = 6
    items.append(make_q(
        qid="ch26-ex26.4-q10iii", number="10(iii)", category="Short Answer (VSA)",
        score=84, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2017", "2020", "2024"],
        en_q=r"If the mean of a frequency distribution is $8.1$, $\sum f_i x_i = 132 + 5k$, and $\sum f_i = 20$, find the value of $k$.",
        en_given=r"$\bar{x} = 8.1$, $\sum f_i x_i = 132 + 5k$, $\sum f_i = 20$.",
        en_formula=r"$\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$.",
        en_steps=[
            r"Substitute the given values into the Direct Method mean formula: $$8.1 = \frac{132 + 5k}{20}$$",
            r"Multiply both sides by $20$: $$132 + 5k = 8.1 \times 20 = 162$$",
            r"Solve for $k$: $$5k = 162 - 132 = 30 \implies k = \frac{30}{5} = 6$$"
        ],
        en_ans=r"$k = 6$.",
        en_consensus=r"Ultra-frequent Madhyamik Q4 (2M) algebraic mean equation!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): 10(iii) $6$; Python verified $(132 + 30)/20 = 8.1$.",
        bn_q=r"একটি পরিসংখ্যা বিভাজনের গড় $8.1$, $\sum f_i x_i = 132 + 5k$ এবং $\sum f_i = 20$ হলে, $k$-এর মান নির্ণয় করি।",
        bn_given=r"$\bar{x} = 8.1$, $\sum f_i x_i = 132 + 5k$ এবং $\sum f_i = 20$।",
        bn_formula=r"$\bar{x} = \frac{\sum f_i x_i}{\sum f_i}$।",
        bn_steps=[
            r"যৌগিক গড়ের সূত্রে প্রদত্ত মানগুলি বসাই: $$8.1 = \frac{132 + 5k}{20}$$",
            r"বজ্রগুণন করে পাই: $$132 + 5k = 8.1 \times 20 = 162$$",
            r"সমাধান করে পাই: $$5k = 162 - 132 = 30 \implies k = \frac{30}{5} = 6$$"
        ],
        bn_ans=r"নির্ণেয় মান $k = 6$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এ বারবার আসা সহজ সমীকরণভিত্তিক গড়ের প্রশ্ন।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: 10(iii) $6$।",
        py_check="k = 6; assert isclose((132 + 5*k)/20, 8.1)",
    ))

    # 26.4 Q10(iv) — u_i = (x_i - 25)/10, sum(fu) = 20, sum(f) = 100 -> xbar = 27
    items.append(make_q(
        qid="ch26-ex26.4-q10iv", number="10(iv)", category="Short Answer (VSA)",
        score=86, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2018", "2022", "2025"],
        en_q=r"If $u_i = \frac{x_i - 25}{10}$, $\sum f_i u_i = 20$, and $\sum f_i = 100$, find the value of $\bar{x}$.",
        en_given=r"Comparing $u_i = \frac{x_i - 25}{10}$ with $u_i = \frac{x_i - a}{h}$ gives $a = 25, h = 10$; also $\sum f_i u_i = 20, \sum f_i = 100$.",
        en_formula=r"Step-Deviation formula: $\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$.",
        en_steps=[
            r"Compare $u_i = \frac{x_i - 25}{10}$ with the standard transformation $u_i = \frac{x_i - a}{h}$ to read off $a = 25$ and $h = 10$.",
            r"Substitute $a = 25$, $h = 10$, $\sum f_i u_i = 20$, and $\sum f_i = 100$ into the Step-Deviation formula: $$\bar{x} = 25 + \left(\frac{20}{100}\right) \times 10 = 25 + 2 = 27$$"
        ],
        en_ans=r"$\bar{x} = 27$.",
        en_consensus=r"Top-frequency Madhyamik Q4 (2M) problem directly testing recognition of $a = 25$ and $h = 10$ inside $u_i = \frac{x_i - a}{h}$!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): 10(iv) $27$; Python verified $25 + (20/100)\times 10 = 27$.",
        bn_q=r"যদি $u_i = \frac{x_i - 25}{10}$, $\sum f_i u_i = 20$ এবং $\sum f_i = 100$ হয়, তাহলে $\bar{x}$-এর মান নির্ণয় করি।",
        bn_given=r"$u_i = \frac{x_i - 25}{10} \implies a = 25, h = 10$; $\sum f_i u_i = 20$, $\sum f_i = 100$।",
        bn_formula=r"$\bar{x} = a + \left(\frac{\sum f_i u_i}{\sum f_i}\right) \times h$।",
        bn_steps=[
            r"$u_i = \frac{x_i - 25}{10}$-কে আদর্শ সূত্র $u_i = \frac{x_i - a}{h}$-এর সাথে তুলনা করে পাই $a = 25$ এবং $h = 10$।",
            r"ক্রম-বিচ্যুতির সূত্রে মান বসিয়ে পাই: $$\bar{x} = 25 + \left(\frac{20}{100}\right) \times 10 = 25 + 2 = 27$$"
        ],
        bn_ans=r"নির্ণেয় মান $\bar{x} = 27$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অতি প্রিয় প্রশ্ন! $u_i$ থেকে $a = 25$ এবং $h = 10$ চিনতে পারলেই ২ লাইনে উত্তর।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: 10(iv) $27$।",
        py_check="assert isclose(25 + (20/100)*10, 27.0)",
    ))

    # 26.4 Q10(v) — Less-than CF table -> Modal class = 30-40
    cfs10v = [(10, 3), (20, 12), (30, 27), (40, 57), (50, 75), (60, 80)]
    rows10v, prev = [], 0
    for u, cf in cfs10v:
        f = cf - prev
        prev = cf
        rows10v.append([f"$< {u}$", str(cf), f"{u-10}–{u}", str(f)])
    rows10v.append([r"$\Sigma$", "—", "—", r"$N = 80$"])
    items.append(make_q(
        qid="ch26-ex26.4-q10v", number="10(v)", category="Short Answer (VSA)",
        score=82, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2019", "2023"],
        en_q=r"Write the **modal class** from the following cumulative frequency distribution table: Marks (students): Less than $10$ ($3$), Less than $20$ ($12$), Less than $30$ ($27$), Less than $40$ ($57$), Less than $50$ ($75$), Less than $60$ ($80$).",
        en_given=r"Less-than cumulative frequencies $3, 12, 27, 57, 75, 80$.",
        en_formula=r"De-cumulate $f_i = cf_i - cf_{i-1}$, then pick the class with maximum $f_i$.",
        en_steps=[
            r"Convert the less-than cumulative frequencies to ordinary class frequencies by subtracting consecutive values: $0\text{--}10$: $3$; $10\text{--}20$: $12 - 3 = 9$; $20\text{--}30$: $27 - 12 = 15$; **$30\text{--}40$: $57 - 27 = 30$**; $40\text{--}50$: $75 - 57 = 18$; $50\text{--}60$: $80 - 75 = 5$.",
            r"The highest class frequency is $30$, which occurs in the class **$30\text{--}40$**.",
            r"Therefore, the **modal class** is **$30\text{--}40$**."
        ],
        en_ans=r"Modal class $= 30\text{--}40$.",
        en_consensus=r"Classic Q4 (2M) trap! Students who fail to subtract consecutive cumulative frequencies mistakenly pick $50\text{--}60$ (cumulative $80$) instead of $30\text{--}40$ (frequency $30$).",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): 10(v) $30\text{--}40$; Python verified max $f_i = 30$ in $30\text{--}40$.",
        bn_q=r"নম্বর (ছাত্রছাত্রীর সংখ্যা): $10$-এর কম ($3$), $20$-এর কম ($12$), $30$-এর কম ($27$), $40$-এর কম ($57$), $50$-এর কম ($75$), $60$-এর কম ($80$)। উপরের পরিসংখ্যা বিভাজন ছক থেকে **সংখ্যাগুরুমান শ্রেণিটি** লিখি।",
        bn_given=r"ক্ষুদ্রতর সূচক ক্রমযৌগিক পরিসংখ্যা $3, 12, 27, 57, 75, 80$।",
        bn_formula=r"প্রতিটি শ্রেণির সাধারণ পরিসংখ্যা $f_i = cf_i - cf_{i-1}$ নির্ণয় করে সর্বাধিক পরিসংখ্যাযুক্ত শ্রেণি নির্বাচন।",
        bn_steps=[
            r"পরপর বিয়োগ করে প্রতিটি শ্রেণির সাধারণ পরিসংখ্যা নির্ণয় করি: $0\text{--}10$ ($3$), $10\text{--}20$ ($12 - 3 = 9$), $20\text{--}30$ ($27 - 12 = 15$), **$30\text{--}40$ ($57 - 27 = 30$)**, $40\text{--}50$ ($75 - 57 = 18$), $50\text{--}60$ ($80 - 75 = 5$)।",
            r"সর্বাধিক পরিসংখ্যা $30$ রয়েছে **$30\text{--}40$** শ্রেণিতে।",
            r"অতএব সংখ্যাগুরুমান শ্রেণিটি হলো **$30\text{--}40$**।"
        ],
        bn_ans=r"সংখ্যাগুরুমান শ্রেণি $= 30\text{--}40$।",
        bn_consensus=r"২ নম্বরের দারুণ ফাঁদ প্রশ্ন! ক্রমযৌগিক পরিসংখ্যা থেকে বিয়োগ না করেই শেষ শ্রেণিটিকে ($80$) সংখ্যাগুরুমান শ্রেণি লিখে ফেলবে না।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: 10(v) $30\text{--}40$।",
        py_check="cfs=[3,12,27,57,75,80]; fs=[cfs[0]]+[cfs[i]-cfs[i-1] for i in range(1,len(cfs))]; assert fs==[3,9,15,30,18,5] and fs.index(max(fs))==3",
        table_en={"headers": [r"Marks Limit", r"Cum. Freq. ($cf$)", r"Class", r"Students ($f_i$)"], "rows": rows10v, "caption": r"De-cumulation table to identify modal class $30\text{--}40$ (Kose Dekhi 26.4, Q10(v))."},
        bn_table_headers=[r"নম্বর", r"ক্রম. পরি. ($cf$)", r"শ্রেণি", r"ছাত্রছাত্রীর সংখ্যা ($f_i$)"],
        bn_table_caption=r"ক্রমযৌগিক পরিসংখ্যা থেকে সংখ্যাগুরুমান শ্রেণি নির্ণয়ের ছক (কষে দেখি ২৬.৪, প্রশ্ন ১০(v))।",
    ))

    return items
