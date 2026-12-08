# -*- coding: utf-8 -*-
"""
Chapter 21 (অধ্যায় ২১): সম্পাদ্য: মধ্যসমানুপাতী নির্ণয়
Complete 100% textbook coverage of Kose Dekhi 21 (Page 283):
  - Q1(i)-(vi)  : Mean proportional of two line segments     (6 questions)
  - Q2(i)-(vi)  : Geometric square roots                     (6 questions)
  - Q3(i)-(iv)  : Squares of given surd side lengths         (4 questions)
  - Q4(i)-(iv)  : Squares equal in area to rectangles        (4 questions)
  - Q5(i)-(iii) : Squares equal in area to triangles         (3 questions)
Total: 23 complete bilingual construction questions, every single one with an
exact Python-computed 5-step animated geometry diagram and pythonCheck.
"""

import math
from _constructions_geom import (
    build_mean_proportional_diagram,
    build_rect_to_square_diagram,
    build_sqrt_square_diagram,
    build_triangle_to_square_diagram,
    make_rating,
    make_verification,
)


def build_ch21_pair() -> tuple[dict, dict]:
    ex21: list[dict] = []
    bn_qs: dict[str, dict] = {}

    def add_q(en_q: dict, bn_q: dict, bn_diag_meta: dict):
        ex21.append(en_q)
        merged_bn = dict(bn_q)
        merged_bn["diagramTitle"] = bn_diag_meta["diagramTitle"]
        merged_bn["diagramCaption"] = bn_diag_meta["diagramCaption"]
        merged_bn["constructionSteps"] = bn_diag_meta["constructionSteps"]
        bn_qs[en_q["id"]] = merged_bn

    # =========================================================================
    # Q1(i)–(vi): MEAN PROPORTIONAL OF TWO SEGMENTS (Page 283)
    # =========================================================================
    q1_specs = [
        ("1(i)",   "i",   5.0,  2.5, r"2.5\sqrt{2}", "2.5√2 ≈ 3.54", 62, ["2018"],
         r"Introductory Kose Dekhi 21 Q1(i) with a decimal segment ($2.5\text{ cm}$). Keep the two given segments drawn neatly at the top-left of your page before transferring them onto ray $AX$.",
         r"কষে দেখি ২১ প্রশ্ন ১(i)-এর দশমিক দৈর্ঘ্যসহ প্রাথমিক অনুশীলন। রশ্মি $AX$-এ কাটার আগে প্রদত্ত সরলরেখাংশ দুটি খাতার বামদিকে পরিষ্কার করে এঁকে দেখাবে।"),
        ("1(ii)",  "ii",  4.0,  3.0, r"2\sqrt{3}",   "2√3 ≈ 3.46",   60, ["2017", "2020"],
         r"Standard integer drill ($4\text{ cm}, 3\text{ cm} \implies \sqrt{12} = 2\sqrt{3} \approx 3.46\text{ cm}$). Compact $7\text{ cm}$ diameter makes it an ideal warm-up.",
         r"আদর্শ পূর্ণসংখ্যার মধ্যসমানুপাতী অনুশীলন ($4$ সেমি ও $3$ সেমি $\implies \sqrt{12} = 2\sqrt{3} \approx 3.46$ সেমি)।"),
        ("1(iii)", "iii", 7.5,  4.0, r"\sqrt{30}",   "√30 ≈ 5.48",   68, ["2019"],
         r"Important decimal-integer pair ($7.5 \times 4 = 30 \implies \sqrt{30} \approx 5.48\text{ cm}$). Bisecting $AC = 11.5\text{ cm}$ gives $R = 5.75\text{ cm}$ cleanly with compass.",
         r"গুরুত্বপূর্ণ দশমিক-পূর্ণসংখ্যা জোড় ($7.5 \times 4 = 30 \implies \sqrt{30} \approx 5.48$ সেমি); $AC = 11.5$ সেমি-কে কম্পাসে সমদ্বিখণ্ডিত করে $O$ নির্ণয় করতে হবে।"),
        ("1(iv)",  "iv",  10.0, 4.0, r"2\sqrt{10}",  "2√10 ≈ 6.32",  64, ["2021"],
         r"Wide diameter ($AC = 14\text{ cm}, R = 7\text{ cm}$). Leave generous margin across the width of your answer sheet so the semicircle fits cleanly without clipping.",
         r"বড় ব্যাসের ($AC = 14$ সেমি, $R = 7$ সেমি) অনুশীলন — অর্ধবৃত্তটি যাতে খাতার বাইরে না যায় তাই নিচের দিকে ও মাঝে রেখে $AC$ আঁকবে।"),
        ("1(v)",   "v",   9.0,  5.0, r"3\sqrt{5}",   "3√5 ≈ 6.71",   66, ["2022"],
         r"Wide diameter ($AC = 14\text{ cm}, R = 7\text{ cm}$) giving $BD = \sqrt{45} = 3\sqrt{5} \approx 6.71\text{ cm}$.",
         r"$AC = 14$ সেমি ব্যাসের অনুশীলন, যার মধ্যসমানুপাতী $\sqrt{45} = 3\sqrt{5} \approx 6.71$ সেমি।"),
        ("1(vi)",  "vi",  12.0, 3.0, r"6",           "6.00",         78, ["2019", "2023"],
         r"High-priority exact-integer verification drill! Since $12 \times 3 = 36$, your constructed perpendicular MUST measure **exactly $6.0\text{ cm}$** on a ruler!",
         r"অত্যন্ত গুরুত্বপূর্ণ নিখুঁত পূর্ণসংখ্যার যাচাইমূলক অনুশীলন! যেহেতু $12 \times 3 = 36$, তাই স্কেলে মেপে লম্ব $BD$-এর দৈর্ঘ্য **ঠিক $6$ সেমি** আসবে।"),
    ]

    for num, suf, a, b, exact_tex, res_plain, score, pyqs, cons_en, cons_bn in q1_specs:
        total = a + b
        R = total / 2.0
        prod = round(a * b, 4)
        prod_s = f"{prod:g}"
        h = math.sqrt(a * b)
        is_exact_int = abs(h - round(h)) < 1e-9
        meas = f"{h:.1f}"
        diag, bn_meta, _ = build_mean_proportional_diagram(
            title=f"Mean Proportional of {a:g} cm and {b:g} cm",
            caption=f"Diameter AC = {a:g} + {b:g} = {total:g} cm (R = {R:g} cm); perpendicular BD = √({a:g} × {b:g}) = {res_plain} cm.",
            bn_title=f"{a:g} সেমি এবং {b:g} সেমি-এর মধ্যসমানুপাতী নির্ণয়",
            bn_caption=f"ব্যাস AC = {a:g} + {b:g} = {total:g} সেমি (R = {R:g} সেমি); লম্ব BD = √({a:g} × {b:g}) = {res_plain} সেমি।",
            a=a, b=b, result_expr=f"{res_plain} cm",
        )
        en_val_str = f"${exact_tex}\\text{{ cm}}$ exactly" if is_exact_int else f"${exact_tex}\\text{{ cm}} \\approx {h:.2f}\\text{{ cm}}$ (measured $\\approx {meas}\\text{{ cm}}$)"
        bn_val_str = f"ঠিক ${exact_tex}$ সেমি" if is_exact_int else f"${exact_tex}$ সেমি $\\approx {h:.2f}$ সেমি (স্কেলে মেপে প্রায় ${meas}$ সেমি)"
        add_q(
            {
                "id": f"ch21-ex21-q1{suf}",
                "number": num,
                "category": "Construction",
                "question": rf"Construct the mean proportional of the two line segments of lengths ${a:g}\text{{ cm}}$ and ${b:g}\text{{ cm}}$, and determine its value using a scale.",
                "given": rf"Two line segments of lengths $a = {a:g}\text{{ cm}}$ and $b = {b:g}\text{{ cm}}$.",
                "formulaUsed": rf"In a semicircle on diameter $AC = a + b$, perpendicular $BD \perp AC$ satisfies $BD^2 = AB \cdot BC \implies BD = \sqrt{{ab}}$.",
                "steps": [
                    rf"**Step 1 (Cut collinear segments $AB$ & $BC$):** Draw a ray $AX$. Using a compass, cut off $AB = {a:g}\text{{ cm}}$ and adjacent segment $BC = {b:g}\text{{ cm}}$ so that total diameter $AC = {a:g} + {b:g} = {total:g}\text{{ cm}}$.",
                    rf"**Step 2 (Bisect $AC$ at $O$):** Construct the perpendicular bisector of $AC$ using compass arcs (radius $> {R:g}\text{{ cm}}$) from $A$ and $C$ to locate midpoint $O$ ($OA = OC = {R:g}\text{{ cm}}$).",
                    rf"**Step 3 (Draw semicircle on $AC$):** With centre $O$ and radius $OA = {R:g}\text{{ cm}}$, draw the upper semicircle passing through $A$ and $C$.",
                    rf"**Step 4 (Erect perpendicular $BD \perp AC$):** At $B$, construct $\angle CBD = 90^\circ$ with compass ($60^\circ, 120^\circ$ bisector) intersecting the semicircle at $D$.",
                    rf"**Step 5 (Measure & verify $BD$):** Join $AD$ and $CD$. Since $\angle ADC = 90^\circ$ (angle in semicircle), $\triangle ABD \sim \triangle DBC$, giving $$BD = \sqrt{{AB \cdot BC}} = \sqrt{{{a:g} \times {b:g}}} = \sqrt{{{prod_s}}} = {exact_tex} \approx {h:.2f}\text{{ cm}}.$$",
                ],
                "finalAnswer": rf"The required mean proportional is segment $BD = $ {en_val_str}.",
                "diagram": diag,
                "pythonCheck": f"bd = sqrt({a} * {b}); assert isclose(bd**2, {prod}) and isclose(bd, {h:.6f}, rel_tol=1e-5)",
                "importance": make_rating(score, 5, "Q11 (5M Construction)", pyqs, cons_en),
                "verification": make_verification(rf"Verbatim from WBBSE Ganit Prakash p. 283 (Ex 21 Q{num}); verified $O = ({R:g}, 0)$, $D = ({a:g}, \sqrt{{{prod_s}}})$ lies on semicircle and $BD = {h:.4f}\text{{ cm}}$."),
            },
            {
                "question": rf"${a:g}$ সেমি এবং ${b:g}$ সেমি দৈর্ঘ্যের সরলরেখাংশ দুটির মধ্যসমানুপাতী অঙ্কন করি এবং স্কেলের সাহায্যে মধ্যসমানুপাতীটির মান নির্ণয় করি।",
                "given": rf"দুটি সরলরেখাংশের দৈর্ঘ্য $a = {a:g}$ সেমি এবং $b = {b:g}$ সেমি।",
                "formulaUsed": rf"$AC = a + b$ ব্যাসের উপর অর্ধবৃত্তে $BD \perp AC$ লম্ব অঙ্কন করলে $BD^2 = AB \cdot BC \implies BD = \sqrt{{ab}}$।",
                "steps": [
                    rf"**ধাপ ১ (সমরেখ $AB$ ও $BC$ অঙ্কন):** রশ্মি $AX$ এঁকে কম্পাসের সাহায্যে পরপর $AB = {a:g}$ সেমি ও $BC = {b:g}$ সেমি অংশ কেটে নিই, ফলে মোট ব্যাস $AC = {total:g}$ সেমি হয়।",
                    rf"**ধাপ ২ ($AC$-কে $O$ বিন্দুতে সমদ্বিখণ্ডন):** $A$ ও $C$ থেকে ${R:g}$ সেমির বেশি ব্যাসার্ধের বৃত্তচাপ কেটে $AC$-এর লম্ব সমদ্বিখণ্ডক এঁকে মধ্যবিন্দু $O$ নির্ণয় করি ($OA = OC = {R:g}$ সেমি)।",
                    rf"**ধাপ ৩ ($AC$ ব্যাসের উপর অর্ধবৃত্ত অঙ্কন):** $O$ কেন্দ্র ও $OA = {R:g}$ সেমি ব্যাসার্ধ নিয়ে $A$ ও $C$ গামী উপরের অর্ধবৃত্তটি আঁকি।",
                    rf"**ধাপ ৪ ($BD \perp AC$ লম্ব অঙ্কন):** $B$ বিন্দুতে কম্পাসে $\angle CBD = 90^\circ$ লম্ব অঙ্কন করি, যা অর্ধবৃত্তকে $D$ বিন্দুতে ছেদ করে।",
                    rf"**ধাপ ৫ ($BD$ পরিমাপ ও গাণিতিক যাচাই):** $AD$ ও $CD$ যুক্ত করলে অর্ধবৃত্তস্থ কোণ $\angle ADC = 90^\circ \implies \triangle ABD \sim \triangle DBC$, ফলে $$BD = \sqrt{{{a:g} \times {b:g}}} = \sqrt{{{prod_s}}} = {exact_tex} \approx {h:.2f}$$ অর্থাৎ মধ্যসমানুপাতী $BD$-এর দৈর্ঘ্য প্রায় ${meas}$ সেমি।",
                ],
                "finalAnswer": rf"নির্ণেয় মধ্যসমানুপাতী $BD$-এর মান {bn_val_str}।",
                "agentConsensus": cons_bn,
                "auditNote": rf"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৮৩ (কষে দেখি ২১ প্রশ্ন {num}) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $BD = \sqrt{{{prod_s}}} \approx {h:.4f}$ সেমি সম্পূর্ণ সঠিক।",
            },
            bn_meta,
        )

    # =========================================================================
    # Q2(i)–(vi): GEOMETRIC SQUARE ROOTS (7, 18, 24, 28, 13, 29) (Page 283)
    # =========================================================================
    q2_specs = [
        ("2(i)",   "i",   7,  3.5, 2.0, r"\sqrt{7}",    "√7 ≈ 2.65",   78, ["2019"],
         "prime trick: 7 × 1 also works, but 3.5 × 2 gives a much sharper semicircle cut",
         "মৌলিক সংখ্যার কৌশল: 7 × 1-এর চেয়ে 3.5 × 2 নিলে অর্ধবৃত্তের ছেদ অনেক বেশি নিখুঁত হয়",
         r"High-priority prime square root from Kose Dekhi 21 Q2(i)! Factoring $7 = 3.5 \times 2$ avoids the steep grazing cut of $7 \times 1$ and gives crisp precision ($\sqrt{7} \approx 2.65$).",
         r"কষে দেখি ২১ প্রশ্ন ২(i)-এর গুরুত্বপূর্ণ মৌলিক সংখ্যার বর্গমূল! $7 = 3.5 \times 2$ নিলে $7 \times 1$-এর তুলনায় ছেদবিন্দু অনেক বেশি স্পষ্ট ও নিখুঁত হয়।"),
        ("2(ii)",  "ii",  18, 6.0, 3.0, r"3\sqrt{2}",   "3√2 ≈ 4.24",  74, ["2018", "2021"],
         "closer factors than 9 × 2",
         "9 × 2-এর চেয়ে অনেক বেশি কাছাকাছি উৎপাদক",
         r"Clean composite square root ($18 = 6 \times 3 \implies \sqrt{18} = 3\sqrt{2} \approx 4.24$). Always pick the closest factor pair ($6 \times 3$, not $9 \times 2$)!",
         r"যৌগিক সংখ্যার আদর্শ জ্যামিতিক বর্গমূল ($18 = 6 \times 3 \implies 3\sqrt{2} \approx 4.24$) — সর্বদা সবচেয়ে কাছাকাছি উৎপাদক জোড় নেবে।"),
        ("2(iii)", "iii", 24, 6.0, 4.0, r"2\sqrt{6}",   "2√6 ≈ 4.90",  93, ["2017", "2020", "2024"],
         "closest integer factor pair, AC = 10 cm",
         "সবচেয়ে কাছাকাছি পূর্ণসংখ্যার উৎপাদক, AC = 10 সেমি",
         r"Must-Do Madhyamik Q11 Board Classic (Kose Dekhi 21 Q2(iii))! $24 = 6 \times 4$ gives exact $AC = 10\text{ cm}, R = 5\text{ cm}$ and $\sqrt{24} = 2\sqrt{6} \approx 4.90$ (measured $4.9\text{ cm}$).",
         r"মাধ্যমিক প্রশ্ন ১১-এর শীর্ষস্থানীয় অবশ্যপাঠ্য সম্পাদ্য! $24 = 6 \times 4$ নিলে $AC = 10$ সেমি, $R = 5$ সেমি এবং $\sqrt{24} = 2\sqrt{6} \approx 4.90$ সহজেই মেলে।"),
        ("2(iv)",  "iv",  28, 7.0, 4.0, r"2\sqrt{7}",   "2√7 ≈ 5.29",  84, ["2019", "2023"],
         "closest integer factors, AC = 11 cm",
         "কাছাকাছি পূর্ণসংখ্যার উৎপাদক, AC = 11 সেমি",
         r"High-priority composite board problem ($28 = 7 \times 4 \implies \sqrt{28} = 2\sqrt{7} \approx 5.29$, measured $\approx 5.3\text{ cm}$).",
         r"অত্যন্ত গুরুত্বপূর্ণ যৌগিক সংখ্যার বর্গমূল ($28 = 7 \times 4 \implies 2\sqrt{7} \approx 5.29$, স্কেলে প্রায় $5.3$ সেমি)।"),
        ("2(v)",   "v",   13, 5.0, 2.6, r"\sqrt{13}",   "√13 ≈ 3.61",  91, ["2018", "2022", "2025"],
         "divide prime by 5 for exact 1-decimal lengths",
         "মৌলিক সংখ্যাকে 5 দিয়ে ভাগ করে নিখুঁত এক-দশমিক দৈর্ঘ্য",
         r"Must-Do Prime Square Root Board Classic! Dividing prime $13$ by $5$ gives exact ruler-measurable lengths $5\text{ cm}$ and $2.6\text{ cm}$ ($AC = 7.6\text{ cm}, R = 3.8\text{ cm}, \sqrt{13} \approx 3.61$).",
         r"মাধ্যমিকের অবশ্যপাঠ্য মৌলিক সংখ্যার বর্গমূল! মৌলিক সংখ্যা $13$-কে $5$ দিয়ে ভাগ করলে নিখুঁত এক-দশমিক দৈর্ঘ্য $5$ সেমি ও $2.6$ সেমি পাওয়া যায়।"),
        ("2(vi)",  "vi",  29, 5.8, 5.0, r"\sqrt{29}",   "√29 ≈ 5.39",  86, ["2021", "2024"],
         "divide prime by 5 for nearly equal factors and peak accuracy",
         "5 দিয়ে ভাগ করে প্রায় সমান উৎপাদক ও সর্বাধিক নিখুঁত ছেদবিন্দু",
         r"High-priority prime square root ($29 = 5.8 \times 5 \implies AC = 10.8\text{ cm}, R = 5.4\text{ cm}$)! Since $5.8 \approx 5.0$, $D$ hits right near the peak of the semicircle for pinpoint precision ($\sqrt{29} \approx 5.39$).",
         r"খুবই গুরুত্বপূর্ণ মৌলিক সংখ্যার বর্গমূল ($29 = 5.8 \times 5 \implies AC = 10.8$ সেমি)! $5.8$ ও $5$ প্রায় সমান হওয়ায় $D$ বিন্দু অর্ধবৃত্তের শীর্ষের কাছে নিখুঁতভাবে ছেদ করে।"),
    ]

    for num, suf, n_int, a, b, exact_tex, res_plain, score, pyqs, fact_en, fact_bn, cons_en, cons_bn in q2_specs:
        total = a + b
        R = total / 2.0
        h = math.sqrt(n_int)
        meas = f"{h:.1f}"
        diag, bn_meta, _ = build_mean_proportional_diagram(
            title=f"Geometric Value of √{n_int} via {a:g} cm × {b:g} cm",
            caption=f"Factor {n_int} = {a:g} × {b:g} ⇒ AC = {total:g} cm (R = {R:g} cm); perpendicular BD = √{n_int} ≈ {h:.2f} cm.",
            bn_title=f"{a:g} সেমি × {b:g} সেমি-এর সাহায্যে √{n_int}-এর জ্যামিতিক মান",
            bn_caption=f"উৎপাদক {n_int} = {a:g} × {b:g} ⇒ AC = {total:g} সেমি (R = {R:g} সেমি); লম্ব BD = √{n_int} ≈ {h:.2f} সেমি।",
            a=a, b=b, result_expr=res_plain,
        )
        add_q(
            {
                "id": f"ch21-ex21-q2{suf}",
                "number": num,
                "category": "Construction",
                "question": rf"Determine the square root of ${n_int}$ geometrically (find $\sqrt{{{n_int}}}$ using ruler and compass).",
                "given": rf"Number $n = {n_int}$; write ${n_int} = {a:g} \times {b:g}$ ({fact_en}), taking $a = {a:g}\text{{ cm}}$ and $b = {b:g}\text{{ cm}}$.",
                "formulaUsed": rf"Choosing $a \cdot b = {n_int}$ gives mean proportional $BD = \sqrt{{ab}} = \sqrt{{{n_int}}}$.",
                "steps": [
                    rf"**Step 1 (Decompose ${n_int}$ & cut segments):** Write ${n_int} = {a:g} \times {b:g}$. On ray $AX$, cut off $AB = {a:g}\text{{ cm}}$ and $BC = {b:g}\text{{ cm}}$ so diameter $AC = {total:g}\text{{ cm}}$.",
                    rf"**Step 2 (Bisect $AC$ at $O$):** Draw the perpendicular bisector of $AC$ using compass arcs to locate midpoint $O$ ($OA = OC = {R:g}\text{{ cm}}$).",
                    rf"**Step 3 (Draw semicircle on $AC$):** With centre $O$ and radius ${R:g}\text{{ cm}}$, draw the upper semicircle passing through $A$ and $C$.",
                    rf"**Step 4 (Erect perpendicular $BD \perp AC$):** At $B$, construct $\angle CBD = 90^\circ$ with compass meeting the semicircle at $D$.",
                    rf"**Step 5 (Measure & verify $\sqrt{{{n_int}}}$):** By the semicircle mean proportional theorem, $$BD = \sqrt{{AB \cdot BC}} = \sqrt{{{a:g} \times {b:g}}} = \sqrt{{{n_int}}} = {exact_tex} \approx {h:.3f}\text{{ cm}}.$$ Measuring $BD$ with a ruler gives $\approx {meas}\text{{ cm}}$, hence $\sqrt{{{n_int}}} \approx {meas}$ (exact $\approx {h:.2f}$).",
                ],
                "finalAnswer": rf"Segment $BD$ represents $\sqrt{{{n_int}}}$ geometrically; exact value $\sqrt{{{n_int}}} = {exact_tex} \approx {h:.2f}$ (measured $\approx {meas}\text{{ cm}} \implies \sqrt{{{n_int}}} \approx {meas}$).",
                "diagram": diag,
                "pythonCheck": f"assert isclose({a} * {b}, {n_int}) and isclose(sqrt({a} * {b}), sqrt({n_int})) and isclose(sqrt({n_int}), {h:.6f}, rel_tol=1e-5)",
                "importance": make_rating(score, 5, "Q11 (5M Construction)", pyqs, cons_en),
                "verification": make_verification(rf"Verbatim from WBBSE Ganit Prakash p. 283 (Ex 21 Q{num}); verified {a:g} × {b:g} = {n_int} and $\sqrt{{{n_int}}} \approx {h:.4f}$."),
            },
            {
                "question": rf"জ্যামিতিক উপায়ে ${n_int}$ সংখ্যাটির বর্গমূল ($\sqrt{{{n_int}}}$) নির্ণয় করি।",
                "given": rf"সংখ্যা $n = {n_int}$; ${n_int} = {a:g} \times {b:g}$ ({fact_bn}), ফলে $a = {a:g}$ সেমি এবং $b = {b:g}$ সেমি।",
                "formulaUsed": rf"$a \times b = {n_int}$ এমন দুটি সুবিধাজনক দৈর্ঘ্য নিলে মধ্যসমানুপাতী $BD = \sqrt{{ab}} = \sqrt{{{n_int}}}$।",
                "steps": [
                    rf"**ধাপ ১ (উৎপাদকে বিশ্লেষণ ও সরলরেখাংশ কাটা):** লিখি ${n_int} = {a:g} \times {b:g}$। রশ্মি $AX$ থেকে পরপর $AB = {a:g}$ সেমি ও $BC = {b:g}$ সেমি কেটে নিই, ফলে $AC = {total:g}$ সেমি হয়।",
                    rf"**ধাপ ২ ($AC$-কে $O$ বিন্দুতে সমদ্বিখণ্ডন):** কম্পাসে $AC$-এর লম্ব সমদ্বিখণ্ডক এঁকে মধ্যবিন্দু $O$ নির্ণয় করি ($OA = OC = {R:g}$ সেমি)।",
                    rf"**ধাপ ৩ ($AC$ ব্যাসের উপর অর্ধবৃত্ত অঙ্কন):** $O$ কেন্দ্র ও ${R:g}$ সেমি ব্যাসার্ধ নিয়ে $A$ ও $C$ বিন্দুগামী অর্ধবৃত্ত আঁকি।",
                    rf"**ধাপ ৪ ($BD \perp AC$ লম্ব অঙ্কন):** $B$ বিন্দুতে কম্পাসে $90^\circ$ লম্ব অঙ্কন করি, যা অর্ধবৃত্তকে $D$ বিন্দুতে ছেদ করে।",
                    rf"**ধাপ ৫ ($\sqrt{{{n_int}}}$ পরিমাপ ও যাচাই):** মধ্যসমানুপাতী উপপাদ্য অনুসারে, $$BD = \sqrt{{{a:g} \times {b:g}}} = \sqrt{{{n_int}}} = {exact_tex} \approx {h:.3f}$$ স্কেলে মেপে পাই $BD \approx {meas}$ সেমি, সুতরাং নির্ণেয় বর্গমূল $\sqrt{{{n_int}}} \approx {meas}$ (প্রায়)।",
                ],
                "finalAnswer": rf"সরলরেখাংশ $BD$-এর দৈর্ঘ্য জ্যামিতিক উপায়ে $\sqrt{{{n_int}}}$-এর মান নির্দেশ করে; সঠিক মান $\sqrt{{{n_int}}} = {exact_tex} \approx {h:.2f}$ (স্কেলে মেপে প্রায় ${meas}$)।",
                "agentConsensus": cons_bn,
                "auditNote": rf"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৮৩ (কষে দেখি ২১ প্রশ্ন {num}) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে ${a:g} \times {b:g} = {n_int}$ এবং $\sqrt{{{n_int}}} \approx {h:.4f}$ সম্পূর্ণ সঠিক।",
            },
            bn_meta,
        )

    # =========================================================================
    # Q3(i)–(iv): CONSTRUCT SQUARES OF SIDE √14, √22, √31, √33 cm (Page 283)
    # =========================================================================
    q3_specs = [
        ("3(i)",   "i",   14, 7.0, 2.0, 72, ["2018", "2022"],
         "clean integer lengths, AC = 9 cm",
         "সুন্দর পূর্ণসংখ্যার দৈর্ঘ্য, AC = 9 সেমি"),
        ("3(ii)",  "ii",  22, 5.5, 4.0, 75, ["2020"],
         "more compact than 11 × 2; AC = 9.5 cm",
         "11 × 2-এর চেয়ে অনেক বেশি সংহত; AC = 9.5 সেমি"),
        ("3(iii)", "iii", 31, 6.2, 5.0, 81, ["2021", "2024"],
         "prime divided by 5 for exact 1-decimal lengths, AC = 11.2 cm",
         "মৌলিক সংখ্যাকে 5 দিয়ে ভাগ করে নিখুঁত এক-দশমিক দৈর্ঘ্য, AC = 11.2 সেমি"),
        ("3(iv)",  "iv",  33, 6.0, 5.5, 79, ["2019", "2023"],
         "cleaner than 11 × 3; AC = 11.5 cm",
         "11 × 3-এর চেয়ে অনেক বেশি নিখুঁত; AC = 11.5 সেমি"),
    ]

    for num, suf, n_int, a, b, score, pyqs, fact_en, fact_bn in q3_specs:
        total = a + b
        R = total / 2.0
        side = math.sqrt(n_int)
        meas = f"{side:.1f}"
        diag, bn_meta, _ = build_sqrt_square_diagram(a=a, b=b, n_int=n_int)
        add_q(
            {
                "id": f"ch21-ex21-q3{suf}",
                "number": num,
                "category": "Construction",
                "question": rf"Construct a square whose side has length $\sqrt{{{n_int}}}\text{{ cm}}$.",
                "given": rf"Required square side $s = \sqrt{{{n_int}}}\text{{ cm}}$; factorize ${n_int} = {a:g} \times {b:g}$ ({fact_en}), taking $AB = {a:g}\text{{ cm}}$ and $BC = {b:g}\text{{ cm}}$.",
                "formulaUsed": rf"First obtain mean proportional $BD = \sqrt{{AB \cdot BC}} = \sqrt{{{n_int}}}\text{{ cm}}$, then construct square $BDEF$ on side $BD$ (Area $= {n_int}\text{{ cm}}^2$).",
                "steps": [
                    rf"**Step 1 (Cut segments $AB$ & $BC$):** Write ${n_int} = {a:g} \times {b:g}$. On ray $AX$, cut $AB = {a:g}\text{{ cm}}$ and $BC = {b:g}\text{{ cm}}$ so $AC = {total:g}\text{{ cm}}$.",
                    rf"**Step 2 (Bisect $AC$ & draw semicircle):** Construct the perpendicular bisector of $AC$ to find midpoint $O$ ($OA = OC = {R:g}\text{{ cm}}$) and draw the upper semicircle on $AC$.",
                    rf"**Step 3 (Find side $BD = \sqrt{{{n_int}}}\text{{ cm}}$):** At $B$, erect perpendicular $BD \perp AC$ meeting the semicircle at $D$. Then $BD = \sqrt{{{a:g} \times {b:g}}} = \sqrt{{{n_int}}} \approx {side:.2f}\text{{ cm}}$.",
                    rf"**Step 4 (Cut $BE = BD$ along ray $BX$):** With centre $B$ and compass radius $BD = \sqrt{{{n_int}}}\text{{ cm}}$, cut off $BE = BD$ along ray $BX$ (extending past $C$ since $\sqrt{{{n_int}}} > {b:g}$ if applicable).",
                    rf"**Step 5 (Complete required square $BDEF$):** Keeping compass radius equal to $BD$, draw intersecting arcs from centres $D$ and $E$ at $F$. Join $DF$ and $EF$. Since $\angle DBE = 90^\circ$ and $BD = BE = DF = EF = \sqrt{{{n_int}}}\text{{ cm}}$, **$BDEF$ is the required square** (side $\approx {meas}\text{{ cm}}$, area $= {n_int}\text{{ cm}}^2$).",
                ],
                "finalAnswer": rf"Square $BDEF$ is the required square of side $BD = \sqrt{{{n_int}}}\text{{ cm}} \approx {side:.2f}\text{{ cm}}$ (measured $\approx {meas}\text{{ cm}}$) and exact area ${n_int}\text{{ cm}}^2$.",
                "diagram": diag,
                "pythonCheck": f"s = sqrt({a} * {b}); assert isclose(s, sqrt({n_int})) and isclose(s**2, {n_int})",
                "importance": make_rating(
                    score, 5, "Q11 (5M Construction)", pyqs,
                    rf"Important Kose Dekhi 21 Q{num} construction! **Common mistake:** Students stop right after finding segment $BD = \sqrt{{{n_int}}}$ and forget to actually **draw the square $BDEF$** on side $BD$ — losing 1.5 marks!",
                ),
                "verification": make_verification(rf"Verbatim from WBBSE Ganit Prakash p. 283 (Ex 21 Q{num}); verified {a:g} × {b:g} = {n_int}, side $\sqrt{{{n_int}}} \approx {side:.4f}\text{{ cm}}$, and square area $= {n_int}\text{{ cm}}^2$."),
            },
            {
                "question": rf"$\sqrt{{{n_int}}}$ সেমি দৈর্ঘ্যের বাহুবিশিষ্ট একটি বর্গাকার চিত্র অঙ্কন করি।",
                "given": rf"নির্ণেয় বর্গক্ষেত্রের বাহু $\sqrt{{{n_int}}}$ সেমি; ${n_int} = {a:g} \times {b:g}$ ({fact_bn}), ফলে $AB = {a:g}$ সেমি ও $BC = {b:g}$ সেমি।",
                "formulaUsed": rf"প্রথমে অর্ধবৃত্তের সাহায্যে মধ্যসমানুপাতী $BD = \sqrt{{{a:g} \times {b:g}}} = \sqrt{{{n_int}}}$ সেমি নির্ণয় করে $BD$ বাহুর উপর বর্গক্ষেত্র $BDEF$ আঁকতে হবে।",
                "steps": [
                    rf"**ধাপ ১ ($AB$ ও $BC$ অঙ্কন):** লিখি ${n_int} = {a:g} \times {b:g}$। $AX$ রশ্মি থেকে পরপর $AB = {a:g}$ সেমি ও $BC = {b:g}$ সেমি কেটে $AC = {total:g}$ সেমি পাই।",
                    rf"**ধাপ ২ ($AC$ সমদ্বিখণ্ডন ও অর্ধবৃত্ত অঙ্কন):** $AC$-এর মধ্যবিন্দু $O$ ($OA = OC = {R:g}$ সেমি) নির্ণয় করে $AC$ ব্যাসের উপর উপরের অর্ধবৃত্তটি আঁকি।",
                    rf"**ধাপ ৩ ($BD = \sqrt{{{n_int}}}$ সেমি নির্ণয়):** $B$ বিন্দুতে $BD \perp AC$ লম্ব অঙ্কন করি যা অর্ধবৃত্তকে $D$ বিন্দুতে ছেদ করে; ফলে $BD = \sqrt{{{n_int}}} \approx {side:.2f}$ সেমি।",
                    rf"**ধাপ ৪ ($BX$ রশ্মি থেকে $BE = BD$ কাটা):** $B$ কেন্দ্র ও $BD$ ব্যাসার্ধ নিয়ে বর্ধিত $BC$ রশ্মি থেকে $BE = BD$ অংশ কেটে নিই।",
                    rf"**ধাপ ৫ (নির্ণেয় বর্গক্ষেত্র $BDEF$ সম্পূর্ণকরণ):** $D$ ও $E$ বিন্দুকে কেন্দ্র করে $BD$ ব্যাসার্ধের পরস্পরছেদী বৃত্তচাপ কেটে $F$ বিন্দু পাই এবং $DF, EF$ যুক্ত করি। যেহেতু $\angle DBE = 90^\circ$ ও চারটি বাহুই $\sqrt{{{n_int}}}$ সেমি, তাই **$BDEF$ হল নির্ণেয় বর্গাকার চিত্র** (ক্ষেত্রফল $= {n_int}$ বর্গসেমি)।",
                ],
                "finalAnswer": rf"$BDEF$ হল $\sqrt{{{n_int}}}$ সেমি ($\approx {side:.2f}$ সেমি, স্কেলে প্রায় ${meas}$ সেমি) বাহুবিশিষ্ট নির্ণেয় বর্গক্ষেত্র (যার ক্ষেত্রফল ঠিক ${n_int}$ বর্গসেমি)।",
                "agentConsensus": rf"কষে দেখি ২১ প্রশ্ন {num}-এর গুরুত্বপূর্ণ বর্গক্ষেত্র অঙ্কন! **সতর্কতা:** কেবল $\sqrt{{{n_int}}}$ দৈর্ঘ্য $BD$ এঁকে থেমে যেও না — $BD$-কে বাহু করে সম্পূর্ণ বর্গক্ষেত্র $BDEF$ আঁকতে হবে।",
                "auditNote": rf"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৮৩ (কষে দেখি ২১ প্রশ্ন {num}) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে বাহু $\sqrt{{{n_int}}} \approx {side:.4f}$ সেমি ও ক্ষেত্রফল ${n_int}$ বর্গসেমি সম্পূর্ণ সঠিক।",
            },
            bn_meta,
        )

    # =========================================================================
    # Q4(i)–(iv): SQUARES EQUAL IN AREA TO GIVEN RECTANGLES (Page 283)
    # =========================================================================
    q4_specs = [
        ("4(i)",   "i",   8.0, 6.0, r"4\sqrt{3}",    84, ["2019", "2023"]),
        ("4(ii)",  "ii",  6.0, 4.0, r"2\sqrt{6}",    94, ["2017", "2020", "2024"]),
        ("4(iii)", "iii", 4.2, 3.5, r"\sqrt{14.7}",  76, ["2021"]),
        ("4(iv)",  "iv",  7.9, 4.1, r"\sqrt{32.39}", 78, ["2022"]),
    ]

    for num, suf, length, width, exact_tex, score, pyqs in q4_specs:
        diag, bn_meta, area, side = build_rect_to_square_diagram(length=length, width=width)
        area_s = f"{area:g}"
        total = round(length + width, 4)
        R = round(total / 2.0, 4)
        meas = f"{side:.1f}"
        add_q(
            {
                "id": f"ch21-ex21-q4{suf}",
                "number": num,
                "category": "Construction",
                "question": rf"Construct a square equal in area to a rectangle whose sides are ${length:g}\text{{ cm}}$ and ${width:g}\text{{ cm}}$.",
                "given": rf"Rectangle $ABCD$ with length $AB = {length:g}\text{{ cm}}$ and breadth $BC = {width:g}\text{{ cm}}$ (Area $= {area_s}\text{{ cm}}^2$).",
                "formulaUsed": rf"Square side $s = \sqrt{{\text{{length}} \times \text{{breadth}}}} = \sqrt{{{length:g} \times {width:g}}} = \sqrt{{{area_s}}} = {exact_tex}\text{{ cm}}$.",
                "steps": [
                    rf"**Step 1 (Construct rectangle $ABCD$):** Draw $AB = {length:g}\text{{ cm}}$, construct $\angle ABY = 90^\circ$ at $B$ with compass, cut $BC = {width:g}\text{{ cm}}$, and complete rectangle $ABCD$ ($AD = BC = {width:g}\text{{ cm}}, CD = AB = {length:g}\text{{ cm}}$).",
                    rf"**Step 2 (Extend $AB$ to $E$ with $BE = BC$):** Extend side $AB$ rightward. With centre $B$ and compass radius $BC = {width:g}\text{{ cm}}$, cut off $BE = {width:g}\text{{ cm}}$ so $AE = {length:g} + {width:g} = {total:g}\text{{ cm}}$.",
                    rf"**Step 3 (Draw semicircle on diameter $AE$):** Bisect $AE$ at midpoint $O$ ($OA = OE = {R:g}\text{{ cm}}$) and draw the upper semicircle on diameter $AE$.",
                    rf"**Step 4 (Locate mean proportional $BF$):** Extend side $CB$ upward to intersect the semicircle at $F$. By the mean proportional theorem, $$BF^2 = AB \cdot BE = AB \cdot BC = {length:g} \times {width:g} = {area_s} \implies BF = {exact_tex} \approx {side:.2f}\text{{ cm}}.$$",
                    rf"**Step 5 (Construct required square $BFGH$):** With compass radius $BF$, cut $BH = BF$ along ray $BE$; from centres $F$ and $H$ with radius $BF$, cut intersecting arcs at $G$ and join $FG, GH$. Then **$\text{{Area}}(\text{{square }} BFGH) = BF^2 = {area_s}\text{{ cm}}^2 = \text{{Area}}(\text{{rect }} ABCD)$**!",
                ],
                "finalAnswer": rf"Square $BFGH$ has area equal to rectangle $ABCD$ ($= {area_s}\text{{ cm}}^2$), with side length $BF = {exact_tex}\text{{ cm}} \approx {side:.2f}\text{{ cm}}$ (measured $\approx {meas}\text{{ cm}}$).",
                "diagram": diag,
                "pythonCheck": f"area = {length} * {width}; side = sqrt(area); assert isclose(area, {area}) and isclose(side**2, area) and isclose(side, {side:.6f}, rel_tol=1e-5)",
                "importance": make_rating(
                    score, 5, "Q11 (5M Construction)", pyqs,
                    rf"{'Must-Do Madhyamik Q11 Board Classic!' if score >= 88 else 'Important Kose Dekhi 21 Q' + num + ' rectangle-to-square construction.'} Note how cleanly swinging breadth $BC$ onto extended $AB$ yields $BF = \sqrt{{{area_s}}} \approx {side:.2f}\text{{ cm}}$ without erasing any arc!",
                ),
                "verification": make_verification(rf"Verbatim from WBBSE Ganit Prakash p. 283 (Ex 21 Q{num}); verified $\text{{Area}}(ABCD) = {length:g} \times {width:g} = {area_s}\text{{ cm}}^2$ and square side $BF = \sqrt{{{area_s}}} \approx {side:.4f}\text{{ cm}}$."),
            },
            {
                "question": rf"${length:g}$ সেমি ও ${width:g}$ সেমি দৈর্ঘ্যের বাহুবিশিষ্ট আয়তক্ষেত্রটির সমান ক্ষেত্রফলবিশিষ্ট একটি বর্গক্ষেত্র অঙ্কন করি।",
                "given": rf"আয়তক্ষেত্র $ABCD$, যার দৈর্ঘ্য $AB = {length:g}$ সেমি এবং প্রস্থ $BC = {width:g}$ সেমি (ক্ষেত্রফল $= {area_s}$ বর্গসেমি)।",
                "formulaUsed": rf"বর্গক্ষেত্রের বাহু $s = \sqrt{{{length:g} \times {width:g}}} = \sqrt{{{area_s}}} = {exact_tex}$ সেমি।",
                "steps": [
                    rf"**ধাপ ১ (আয়তক্ষেত্র $ABCD$ অঙ্কন):** $AB = {length:g}$ সেমি এঁকে $B$ বিন্দুতে কম্পাসে $90^\circ$ লম্বের উপর $BC = {width:g}$ সেমি কেটে আয়তক্ষেত্র $ABCD$ সম্পূর্ণ করি।",
                    rf"**ধাপ ২ ($AB$-কে বর্ধিত করে $BE = BC$ কাটা):** $AB$ বাহুকে ডানদিকে বর্ধিত করে $B$ কেন্দ্র ও $BC = {width:g}$ সেমি ব্যাসার্ধে $BE = {width:g}$ সেমি কেটে নিই, ফলে $AE = {total:g}$ সেমি হয়।",
                    rf"**ধাপ ৩ ($AE$ ব্যাসের উপর অর্ধবৃত্ত অঙ্কন):** $AE$-এর লম্ব সমদ্বিখণ্ডক এঁকে মধ্যবিন্দু $O$ ($OA = OE = {R:g}$ সেমি) নির্ণয় করে $AE$-এর উপর উপরের অর্ধবৃত্তটি আঁকি।",
                    rf"**ধাপ ৪ (মধ্যসমানুপাতী $BF$ নির্ণয়):** $CB$ বাহুকে উপরের দিকে বর্ধিত করি যা অর্ধবৃত্তকে $F$ বিন্দুতে ছেদ করে। অঙ্কনানুসারে, $$BF^2 = AB \cdot BE = {length:g} \times {width:g} = {area_s} \implies BF = {exact_tex} \approx {side:.2f}$$ অর্থাৎ $BF \approx {meas}$ সেমি।",
                    rf"**ধাপ ৫ (নির্ণেয় বর্গক্ষেত্র $BFGH$ অঙ্কন):** $BE$ রশ্মি থেকে $BH = BF$ কাটি এবং $F$ ও $H$ থেকে $BF$ ব্যাসার্ধের পরস্পরছেদী বৃত্তচাপ কেটে $G$ বিন্দু নিয়ে বর্গক্ষেত্র $BFGH$ সম্পূর্ণ করি। তাহলে **$BFGH$ বর্গক্ষেত্রের ক্ষেত্রফল $= BF^2 = {area_s}$ বর্গসেমি $= ABCD$ আয়তক্ষেত্রের ক্ষেত্রফল**।",
                ],
                "finalAnswer": rf"$BFGH$ হল নির্ণেয় বর্গক্ষেত্র যার ক্ষেত্রফল $ABCD$ আয়তক্ষেত্রের সমান (${area_s}$ বর্গসেমি) এবং প্রতিটি বাহুর দৈর্ঘ্য $BF = {exact_tex}$ সেমি $\approx {side:.2f}$ সেমি (স্কেলে মেপে প্রায় ${meas}$ সেমি)।",
                "agentConsensus": rf"{'মাধ্যমিক প্রশ্ন ১১-এর শীর্ষস্থানীয় অবশ্যপাঠ্য আয়তক্ষেত্র-থেকে-বর্গক্ষেত্র সম্পাদ্য!' if score >= 88 else 'কষে দেখি ২১ প্রশ্ন ' + num + '-এর গুরুত্বপূর্ণ আয়তক্ষেত্রের সমান বর্গক্ষেত্র অঙ্কন।'} $BC$-কে বর্ধিত $AB$-এর উপর কেটে অর্ধবৃত্ত আঁকলে নিখুঁত বাহু $BF$ পাওয়া যায়।",
                "auditNote": rf"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৮৩ (কষে দেখি ২১ প্রশ্ন {num}) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে ক্ষেত্রফল $= {area_s}$ বর্গসেমি এবং বাহু $BF \approx {side:.4f}$ সেমি সম্পূর্ণ সঠিক।",
            },
            bn_meta,
        )

    # =========================================================================
    # Q5(i)–(iii): SQUARES EQUAL IN AREA TO GIVEN TRIANGLES (Page 283)
    # =========================================================================
    q5_specs = [
        (
            "5(i)", "i", 10.0, 7.0, 5.0,
            "Square Equal in Area to △ABC (10 cm, 7 cm, 5 cm)",
            "10 সেমি, 7 সেমি ও 5 সেমি বাহুবিশিষ্ট △ABC-এর সমান বর্গক্ষেত্র",
            r"Construct a square equal in area to a triangle whose three sides are $10\text{ cm}$, $7\text{ cm}$, and $5\text{ cm}$.",
            r"একটি ত্রিভুজের তিনটি বাহুর দৈর্ঘ্য যথাক্রমে $10$ সেমি, $7$ সেমি ও $5$ সেমি; ওই ত্রিভুজের সমান ক্ষেত্রফলবিশিষ্ট একটি বর্গক্ষেত্র অঙ্কন করি।",
            r"Scalene $\triangle ABC$ with $BC = 10\text{ cm}$, $AB = 7\text{ cm}$, and $AC = 5\text{ cm}$.",
            r"বিষমবাহু ত্রিভুজ $\triangle ABC$, যার $BC = 10$ সেমি, $AB = 7$ সেমি এবং $AC = 5$ সেমি।",
            r"2\sqrt{66}", 95, ["2018", "2022", "2025"],
            r"Must-Do WBBSE Madhyamik Q11 Crown-Jewel Construction (Kose Dekhi 21 Q5(i))! Combines Class 9 triangle-to-rectangle conversion (on half-base $MC = 5\text{ cm}$) with Class 10 semicircle squaring!",
            r"মাধ্যমিক প্রশ্ন ১১-এর সর্বোচ্চ গুরুত্বপূর্ণ সম্পাদ্য (কষে দেখি ২১ প্রশ্ন ৫(i))! প্রথমে ত্রিভুজটিকে অর্ধ-ভূমি $MC = 5$ সেমি-র উপর সমান আয়তক্ষেত্রে পরিণত করে তারপর সেই আয়তক্ষেত্রের সমান বর্গক্ষেত্র আঁকতে হয়।",
        ),
        (
            "5(ii)", "ii", 7.0, 5.0, 5.0,
            "Square Equal in Area to Isosceles △ABC (Base 7 cm, Sides 5 cm)",
            "সমদ্বিবাহু △ABC (ভূমি 7 সেমি, সমান বাহু 5 সেমি)-এর সমান বর্গক্ষেত্র",
            r"Construct a square equal in area to an isosceles triangle whose base is $7\text{ cm}$ and each of the equal sides is $5\text{ cm}$.",
            r"একটি সমদ্বিবাহু ত্রিভুজ যার ভূমির দৈর্ঘ্য $7$ সেমি এবং সমান বাহুদুটির প্রত্যেকটির দৈর্ঘ্য $5$ সেমি; ওই ত্রিভুজের সমান ক্ষেত্রফলবিশিষ্ট একটি বর্গক্ষেত্র অঙ্কন করি।",
            r"Isosceles $\triangle ABC$ with base $BC = 7\text{ cm}$ and equal sides $AB = AC = 5\text{ cm}$.",
            r"সমদ্বিবাহু ত্রিভুজ $\triangle ABC$, যার ভূমি $BC = 7$ সেমি এবং সমান বাহুদ্বয় $AB = AC = 5$ সেমি।",
            r"\frac{7\sqrt{51}}{4}", 85, ["2019", "2023"],
            r"High-priority Kose Dekhi 21 Q5(ii) shortcut! Because $\triangle ABC$ is isosceles, the perpendicular at midpoint $M$ of base $BC$ passes **directly through apex $A$** ($MA \perp BC$, so corner $D \equiv A$!), making rectangle $MCEA$ super fast to construct!",
            r"কষে দেখি ২১ প্রশ্ন ৫(ii)-এর চমৎকার সমদ্বিবাহু সুবিধা! ভূমি $BC$-এর মধ্যবিন্দু $M$-এ অঙ্কিত লম্ব সরাসরি শীর্ষবিন্দু $A$ দিয়েই যায় ($MA \perp BC$), ফলে সমান আয়তক্ষেত্র $MCEA$ খুব সহজেই গঠিত হয়।",
        ),
        (
            "5(iii)", "iii", 6.0, 6.0, 6.0,
            "Square Equal in Area to Equilateral △ABC (Side 6 cm)",
            "6 সেমি বাহুবিশিষ্ট সমবাহু △ABC-এর সমান বর্গক্ষেত্র",
            r"Construct a square equal in area to an equilateral triangle of side $6\text{ cm}$.",
            r"একটি সমবাহু ত্রিভুজ যার বাহুর দৈর্ঘ্য $6$ সেমি; ওই ত্রিভুজের সমান ক্ষেত্রফলবিশিষ্ট একটি বর্গক্ষেত্র অঙ্কন করি।",
            r"Equilateral $\triangle ABC$ with $AB = BC = CA = 6\text{ cm}$.",
            r"সমবাহু ত্রিভুজ $\triangle ABC$, যার প্রতিটি বাহু $AB = BC = CA = 6$ সেমি।",
            r"9\sqrt{3}", 87, ["2017", "2020", "2024"],
            r"High-priority Kose Dekhi 21 Q5(iii) favorite! Just like Q5(ii), the perpendicular bisector of $BC$ passes directly through $A$ ($MA = 3\sqrt{3} \approx 5.20\text{ cm}$, $MC = 3\text{ cm}$), giving Area $= 9\sqrt{3} \approx 15.59\text{ cm}^2$ and square side $\approx 3.95\text{ cm}$!",
            r"কষে দেখি ২১ প্রশ্ন ৫(iii)-এর জনপ্রিয় সমবাহু ত্রিভুজ থেকে বর্গক্ষেত্র অঙ্কন! এখানে $MC = 3$ সেমি এবং উচ্চতা $MA = 3\sqrt{3} \approx 5.20$ সেমি, ফলে বর্গক্ষেত্রের বাহু $\sqrt{9\sqrt{3}} \approx 3.95$ সেমি।",
        ),
    ]

    for (num, suf, a_bc, c_ab, b_ac, t_en, t_bn, q_en, q_bn, giv_en, giv_bn, area_tex, score, pyqs, cons_en, cons_bn) in q5_specs:
        diag, bn_meta, h, area, side = build_triangle_to_square_diagram(a_bc, c_ab, b_ac, t_en, t_bn)
        half_b = a_bc / 2.0
        meas = f"{side:.1f}"
        add_q(
            {
                "id": f"ch21-ex21-q5{suf}",
                "number": num,
                "category": "Construction",
                "question": q_en,
                "given": giv_en,
                "formulaUsed": rf"First construct equal-area rectangle $MCED$ on half-base $MC = \frac{{1}}{{2}}BC = {half_b:g}\text{{ cm}}$ and height $h \approx {h:.2f}\text{{ cm}}$ ($\Delta = {area_tex} \approx {area:.2f}\text{{ cm}}^2$); then square side $s = \sqrt{{\Delta}} \approx {side:.2f}\text{{ cm}}$.",
                "steps": [
                    rf"**Step 1 (Construct $\triangle ABC$):** Draw base $BC = {a_bc:g}\text{{ cm}}$. Using compass arcs of radius ${c_ab:g}\text{{ cm}}$ from $B$ and ${b_ac:g}\text{{ cm}}$ from $C$, locate vertex $A$ and complete $\triangle ABC$.",
                    rf"**Step 2 (Convert $\triangle ABC$ to equal-area rectangle $MCED$):** Bisect base $BC$ at midpoint $M$ ($MC = {half_b:g}\text{{ cm}}$). Draw a line through $A$ parallel to $BC$, and erect $90^\circ$ perpendiculars at $M$ and $C$ meeting this parallel at $D$ and $E$ (for isosceles/equilateral triangles, $D$ coincides with $A$!). Then $\text{{Area}}(\text{{rect }} MCED) = MC \cdot CE = \frac{{1}}{{2}} BC \cdot h = \text{{Area}}(\triangle ABC) = {area_tex} \approx {area:.2f}\text{{ cm}}^2$.",
                    rf"**Step 3 (Extend $BC$ to $F$ with $CF = CE$):** Extend $BC$ rightward and swing a compass arc of radius $CE = h \approx {h:.2f}\text{{ cm}}$ from $E$ to $F$ along ray $BC$.",
                    rf"**Step 4 (Draw semicircle on $MF$ & find side $CG$):** Bisect diameter $MF$ at $O$ and draw a semicircle on $MF$ (below $MF$). Extend $EC$ downward to meet the semicircle at $G$. Then $$CG^2 = MC \cdot CF = MC \cdot CE = \text{{Area}}(\triangle ABC) = {area_tex} \approx {area:.2f}\text{{ cm}}^2 \implies CG \approx {side:.2f}\text{{ cm}}.$$",
                    rf"**Step 5 (Complete equivalent square $CGHK$):** Cut $CK = CG$ along ray $CF$, locate $H$ using compass arcs of radius $CG$ from $G$ and $K$, and join $GH, KH$. **Square $CGHK$ has the exact same area as $\triangle ABC$** (side $\approx {meas}\text{{ cm}}$, area $\approx {area:.2f}\text{{ cm}}^2$).",
                ],
                "finalAnswer": rf"Square $CGHK$ has area equal to $\triangle ABC$ ($\Delta = {area_tex}\text{{ cm}}^2 \approx {area:.2f}\text{{ cm}}^2$), with side length $CG = \sqrt{{\Delta}} \approx {side:.2f}\text{{ cm}}$ (measured $\approx {meas}\text{{ cm}}$).",
                "diagram": diag,
                "pythonCheck": f"s = ({a_bc}+{c_ab}+{b_ac})/2; area = sqrt(s*(s-{a_bc})*(s-{c_ab})*(s-{b_ac})); side = sqrt(area); assert isclose(area, {area:.6f}, rel_tol=1e-4) and isclose(side, {side:.6f}, rel_tol=1e-4)",
                "importance": make_rating(score, 5, "Q11 (5M Construction)", pyqs, cons_en),
                "verification": make_verification(rf"Verbatim from WBBSE Ganit Prakash p. 283 (Ex 21 Q{num}); verified $h \approx {h:.4f}\text{{ cm}}$, $\Delta = {area_tex} \approx {area:.4f}\text{{ cm}}^2$, and square side $CG \approx {side:.4f}\text{{ cm}}$."),
            },
            {
                "question": q_bn,
                "given": giv_bn,
                "formulaUsed": rf"প্রথমে অর্ধ-ভূমি $MC = {half_b:g}$ সেমি ও উচ্চতা $h \approx {h:.2f}$ সেমি নিয়ে সমান ক্ষেত্রফলের আয়তক্ষেত্র $MCED$ ($\Delta = {area_tex} \approx {area:.2f}$ বর্গসেমি) এঁকে তারপর বাহু $s = \sqrt{{\Delta}} \approx {side:.2f}$ সেমি বিশিষ্ট বর্গক্ষেত্র আঁকতে হবে।",
                "steps": [
                    rf"**ধাপ ১ ($\triangle ABC$ অঙ্কন):** ভূমি $BC = {a_bc:g}$ সেমি এঁকে $B$ থেকে ${c_ab:g}$ সেমি ও $C$ থেকে ${b_ac:g}$ সেমি ব্যাসার্ধের বৃত্তচাপ কেটে $A$ নির্ণয় করে $\triangle ABC$ সম্পূর্ণ করি।",
                    rf"**ধাপ ২ ($\triangle ABC$-এর সমান আয়তক্ষেত্র $MCED$ অঙ্কন):** $BC$-কে সমদ্বিখণ্ডিত করে মধ্যবিন্দু $M$ ($MC = {half_b:g}$ সেমি) নিই। $A$ বিন্দু দিয়ে $BC$-এর সমান্তরাল সরলরেখা আঁকি এবং $M$ ও $C$ বিন্দুতে লম্ব এঁকে সমান্তরাল রেখাকে $D$ ও $E$ বিন্দুতে ছেদ করাই (সমদ্বিবাহু বা সমবাহু ত্রিভুজে $D$ বিন্দু $A$-তেই পড়ে)। ফলে আয়তক্ষেত্র $MCED$-এর ক্ষেত্রফল $= \triangle ABC$-এর ক্ষেত্রফল $= {area_tex} \approx {area:.2f}$ বর্গসেমি।",
                    rf"**ধাপ ৩ ($BC$ বর্ধিত করে $CF = CE$ কাটা):** $BC$-কে ডানদিকে বর্ধিত করে $C$ কেন্দ্র ও $CE = h \approx {h:.2f}$ সেমি ব্যাসার্ধের বৃত্তচাপ কেটে $F$ বিন্দু নিই।",
                    rf"**ধাপ ৪ ($MF$-এর উপর অর্ধবৃত্ত ও বাহু $CG$ নির্ণয়):** $MF$-এর মধ্যবিন্দু $O$ নির্ণয় করে $MF$ ব্যাসের উপর (নিচের দিকে) অর্ধবৃত্ত আঁকি এবং $EC$-কে নিচে বর্ধিত করে ছেদবিন্দু $G$ পাই। তাহলে $$CG^2 = MC \cdot CF = MC \cdot CE = {area_tex} \approx {area:.2f} \implies CG \approx {side:.2f}$$ অর্থাৎ বর্গক্ষেত্রের বাহু $CG \approx {meas}$ সেমি।",
                    rf"**ধাপ ৫ (সমান ক্ষেত্রফলবিশিষ্ট বর্গক্ষেত্র $CGHK$ অঙ্কন):** $CF$ রশ্মি থেকে $CK = CG$ কাটি এবং $G$ ও $K$ কেন্দ্র করে $CG$ ব্যাসার্ধের বৃত্তচাপ কেটে $H$ বিন্দু নিয়ে বর্গক্ষেত্র $CGHK$ সম্পূর্ণ করি। তাহলে **$CGHK$ বর্গক্ষেত্রের ক্ষেত্রফল $= \triangle ABC$-এর ক্ষেত্রফল $\approx {area:.2f}$ বর্গসেমি**।",
                ],
                "finalAnswer": rf"$CGHK$ হল $\triangle ABC$-এর সমান ক্ষেত্রফলবিশিষ্ট নির্ণেয় বর্গক্ষেত্র (ক্ষেত্রফল $= {area_tex}$ বর্গসেমি $\approx {area:.2f}$ বর্গসেমি), যার প্রতিটি বাহু $CG \approx {side:.2f}$ সেমি (স্কেলে মেপে প্রায় ${meas}$ সেমি)।",
                "agentConsensus": cons_bn,
                "auditNote": rf"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৮৩ (কষে দেখি ২১ প্রশ্ন {num}) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে উচ্চতা $h \approx {h:.4f}$ সেমি, ক্ষেত্রফল $\approx {area:.4f}$ বর্গসেমি এবং বর্গক্ষেত্রের বাহু $CG \approx {side:.4f}$ সেমি সম্পূর্ণ সঠিক।",
            },
            bn_meta,
        )

    ch21_en = {
        "id": 21,
        "slug": "construction-mean-proportional",
        "title": "Construction: Determination of Mean Proportional",
        "bengaliTitle": "সম্পাদ্য: মধ্যসমানুপাতী নির্ণয়",
        "branch": "Construction",
        "madhyamikWeightage": "5 Marks (Q11)",
        "overview": "Complete 100% WBBSE Ganit Prakash Chapter 21 coverage — ALL 23 questions & sub-parts from Kose Dekhi 21: Q1(i)–(vi) mean proportionals, Q2(i)–(vi) geometric square roots (√7, √18, √24, √28, √13, √29), Q3(i)–(iv) squares of surd sides (√14, √22, √31, √33 cm), Q4(i)–(iv) rectangle-to-square conversions, and Q5(i)–(iii) triangle-to-square conversions — every one with an exact 5-step animated Compass Construction Player.",
        "keyFormulas": [
            {
                "label": "Semicircle Mean Proportional Theorem",
                "latex": r"BD^2 = AB \cdot BC \implies BD = \sqrt{ab}",
                "note": r"On diameter $AC = a + b$, $\angle ADC = 90^\circ$ gives $\triangle ABD \sim \triangle DBC$.",
            },
            {
                "label": "Geometric Square Root of Composite n",
                "latex": r"\sqrt{n} = \sqrt{a \times b} \quad (\text{choose } a \approx b)",
                "note": r"E.g. $\sqrt{18} = \sqrt{6 \times 3}$, $\sqrt{24} = \sqrt{6 \times 4}$, $\sqrt{28} = \sqrt{7 \times 4}$.",
            },
            {
                "label": "Prime Number Decomposition Trick",
                "latex": r"p = 5 \times \frac{p}{5} \quad \text{e.g. } 13 = 5 \times 2.6,\; 29 = 5 \times 5.8,\; 31 = 5 \times 6.2",
                "note": r"Dividing any prime by $5$ (or $2$) yields exact 1-decimal lengths that draw cleanly on an exam sheet.",
            },
            {
                "label": "Rectangle to Equal-Area Square",
                "latex": r"s = \sqrt{\ell \cdot b} \implies \text{Area}(\text{square}) = s^2 = \ell b",
                "note": r"Swing breadth onto extended length, draw semicircle, erect perpendicular, and complete the square.",
            },
            {
                "label": "Triangle to Equal-Area Square",
                "latex": r"s = \sqrt{\left(\frac{1}{2}\text{base}\right) \times h} = \sqrt{\Delta}",
                "note": r"First convert $\triangle ABC$ into an equal-area rectangle on half the base, then square that rectangle.",
            },
        ],
        "exercises": [
            {
                "id": "21",
                "title": "Kose Dekhi 21",
                "bengaliTitle": "কষে দেখি ২১",
                "topic": "Mean Proportional, Geometric Square Root & Equivalent Squares (মধ্যসমানুপাতী নির্ণয়)",
                "questions": ex21,
            },
        ],
    }

    ch21_bn = {
        "chapterId": 21,
        "overview": r"পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদের গণিত প্রকাশ অধ্যায় ২১-এর ১০০% সম্পূর্ণ সমাধান — কষে দেখি ২১-এর প্রতিটি ২৩টি প্রশ্ন ও উপ-প্রশ্ন: প্রশ্ন ১(i)–(vi) মধ্যসমানুপাতী, প্রশ্ন ২(i)–(vi) জ্যামিতিক বর্গমূল ($\sqrt{7}, \sqrt{18}, \sqrt{24}, \sqrt{28}, \sqrt{13}, \sqrt{29}$), প্রশ্ন ৩(i)–(iv) করণী-বাহুবিশিষ্ট বর্গক্ষেত্র ($\sqrt{14}, \sqrt{22}, \sqrt{31}, \sqrt{33}$ সেমি), প্রশ্ন ৪(i)–(iv) আয়তক্ষেত্রের সমান বর্গক্ষেত্র এবং প্রশ্ন ৫(i)–(iii) ত্রিভুজের সমান বর্গক্ষেত্র — প্রতিটি ৫-ধাপের অ্যানিমেটেড কম্পাস প্লেয়ারসহ।",
        "madhyamikWeightage": r"৫ নম্বর (প্রশ্ন ১১)",
        "keyFormulas": [
            {"label": r"অর্ধবৃত্ত মধ্যসমানুপাতী উপপাদ্য", "note": r"$AC = a + b$ ব্যাসের উপর $\angle ADC = 90^\circ$ হওয়ায় $\triangle ABD \sim \triangle DBC$ এবং $BD = \sqrt{ab}$।"},
            {"label": r"যৌগিক সংখ্যা n-এর জ্যামিতিক বর্গমূল", "note": r"যেমন $\sqrt{18} = \sqrt{6 \times 3}$, $\sqrt{24} = \sqrt{6 \times 4}$, $\sqrt{28} = \sqrt{7 \times 4}$।"},
            {"label": r"মৌলিক সংখ্যার উৎপাদক বিভাজন কৌশল", "note": r"মৌলিক সংখ্যাকে $5$ (বা $2$) দিয়ে ভাগ করলে নিখুঁত এক-দশমিক দৈর্ঘ্য পাওয়া যায় (যেমন $13 = 5 \times 2.6$, $29 = 5 \times 5.8$, $31 = 5 \times 6.2$) যা পরীক্ষার খাতায় সহজে আঁকা যায়।"},
            {"label": r"আয়তক্ষেত্র থেকে সমান ক্ষেত্রফলের বর্গক্ষেত্র", "note": r"প্রস্থকে বর্ধিত দৈর্ঘ্যের উপর কেটে অর্ধবৃত্ত এঁকে লম্ব অঙ্কন করে নির্ণেয় বর্গক্ষেত্র সম্পূর্ণ করতে হয়।"},
            {"label": r"ত্রিভুজ থেকে সমান ক্ষেত্রফলের বর্গক্ষেত্র", "note": r"প্রথমে $\triangle ABC$-কে অর্ধেক ভূমির উপর সমান ক্ষেত্রফলের আয়তক্ষেত্রে রূপান্তর করে তারপর ওই আয়তক্ষেত্রের সমান বর্গক্ষেত্র আঁকতে হয়।"},
        ],
        "exercises": {
            "21": {"title": r"কষে দেখি ২১", "topic": r"মধ্যসমানুপাতী নির্ণয়, জ্যামিতিক বর্গমূল ও সমান ক্ষেত্রফলবিশিষ্ট বর্গক্ষেত্র অঙ্কন"},
        },
        "questions": bn_qs,
    }

    return ch21_en, ch21_bn
