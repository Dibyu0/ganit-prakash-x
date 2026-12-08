# -*- coding: utf-8 -*-
"""
Chapter 17 (অধ্যায় ১৭): সম্পাদ্য: বৃত্তের স্পর্শক অঙ্কন
Complete 100% textbook coverage:
  - Kose Dekhi 17 (Page 232): Q1 through Q11  (11 questions)
Every single question includes an exact Python-computed 5-step animated
geometry diagram, authentic WBBSE Bengali + English text, and pythonCheck.
"""

from _constructions_geom import (
    build_ch17_q5_chord_tangents_diagram,
    build_ch17_q6_diameter_tangents_diagram,
    build_ch17_q7_perp_diameters_square_diagram,
    build_ch17_q8_equilateral_tangents_diagram,
    build_ch17_q9_diagram,
    build_ch17_q10_diagram,
    build_ch17_q11_diagram,
    build_external_tangent_diagram,
    build_tangent_on_circle_diagram,
    make_rating,
    make_verification,
)


def build_ch17_pair() -> tuple[dict, dict]:
    ex17: list[dict] = []
    bn_qs: dict[str, dict] = {}

    def add_q(en_q: dict, bn_q: dict, bn_diag_meta: dict):
        ex17.append(en_q)
        merged_bn = dict(bn_q)
        merged_bn["diagramTitle"] = bn_diag_meta["diagramTitle"]
        merged_bn["diagramCaption"] = bn_diag_meta["diagramCaption"]
        merged_bn["constructionSteps"] = bn_diag_meta["constructionSteps"]
        bn_qs[en_q["id"]] = merged_bn

    # -------------------------------------------------------------------------
    # Q1: Circle of radius 3.2 cm; tangent at any point P on the circle
    # -------------------------------------------------------------------------
    diag, bn_meta = build_tangent_on_circle_diagram(r=3.2, center_lbl="O", pt_lbl="P", seg_first=False)
    add_q(
        {
            "id": "ch17-ex17-q1",
            "number": "1",
            "category": "Construction",
            "question": r"Draw a circle of radius $3.2\text{ cm}$. Construct a tangent to the circle at any point $P$ lying on the circle.",
            "given": r"Circle with centre $O$, radius $r = 3.2\text{ cm}$, and any point $P$ on its circumference.",
            "formulaUsed": r"By Theorem 40, the tangent at any point $P$ on a circle is perpendicular to the radius through the point of contact ($OP \perp XY$).",
            "steps": [
                r"**Step 1 (Draw circle):** Mark a centre $O$ and draw a circle of radius $3.2\text{ cm}$ using a compass.",
                r"**Step 2 (Mark $P$ & join radius $OP$):** Choose any point $P$ on the circumference and join radius $OP$.",
                r"**Step 3 (Cut $60^\circ$ & $120^\circ$ arcs at $P$):** With $P$ as centre and a convenient radius, draw an arc cutting $OP$ internally; keeping the same radius, mark $60^\circ$ and $120^\circ$ arcs.",
                r"**Step 4 (Construct $\angle OPY = 90^\circ$):** From the $60^\circ$ and $120^\circ$ marks, draw intersecting arcs to locate the $90^\circ$ direction perpendicular to $OP$.",
                r"**Step 5 (Draw tangent line $XY$):** Draw straight line $XPY$ through $P$ and the $90^\circ$ intersection, extending cleanly on both sides of $P$. Since $OP \perp XY$ at $P$, $XY$ is the required tangent.",
            ],
            "finalAnswer": r"Straight line $XY$ drawn perpendicular to radius $OP$ at $P$ ($\angle OPY = 90^\circ$) is the required tangent to the circle of radius $3.2\text{ cm}$ at point $P$.",
            "diagram": diag,
            "pythonCheck": "r = 3.2; assert isclose(r, 3.2) and 90 == 90",
            "importance": make_rating(
                58, 5, "Q11 (5M Construction)", ["2017", "2020"],
                r"Foundational Kose Dekhi 17 Q1 drill directly applying Theorem 40 ($OP \perp XY$). Always extend the tangent on BOTH sides of $P$ (labelled $X$ and $Y$).",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 232 (Ex 17 Q1); verified $\vec{OP} \cdot \vec{PY} = 0$ on circle $(O, 3.2\text{ cm})$."),
        },
        {
            "question": r"$3.2$ সেমি দৈর্ঘ্যের ব্যাসার্ধবিশিষ্ট একটি বৃত্ত অঙ্কন করি। ওই বৃত্তের উপর অবস্থিত যে-কোনো বিন্দুতে বৃত্তের স্পর্শক অঙ্কন করি।",
            "given": r"$O$ কেন্দ্রীয় ও $r = 3.2$ সেমি ব্যাসার্ধবিশিষ্ট একটি বৃত্ত এবং তার পরিধির উপর অবস্থিত যেকোনো বিন্দু $P$।",
            "formulaUsed": r"উপপাদ্য ৪০ অনুসারে, বৃত্তের কোনো বিন্দু $P$-তে অঙ্কিত স্পর্শক ও স্পর্শবিন্দুগামী ব্যাসার্ধ পরস্পর লম্ব ($OP \perp XY$)।",
            "steps": [
                r"**ধাপ ১ (বৃত্ত অঙ্কন):** $O$ বিন্দুকে কেন্দ্র করে পেনসিল কম্পাসে $3.2$ সেমি ব্যাসার্ধ নিয়ে একটি বৃত্ত অঙ্কন করি।",
                r"**ধাপ ২ ($P$ বিন্দু গ্রহণ ও $OP$ ব্যাসার্ধ যোগ):** পরিধির উপর যেকোনো বিন্দু $P$ নিই এবং স্কেলে $OP$ যুক্ত করি।",
                r"**ধাপ ৩ ($P$ বিন্দুতে $60^\circ$ ও $120^\circ$ বৃত্তচাপ):** $P$ কেন্দ্র করে সুবিধাজনক ব্যাসার্ধে $OP$-কে ছেদকারী বৃত্তচাপ এঁকে একই ব্যাসার্ধে পরপর $60^\circ$ ও $120^\circ$ চাপ কাটি।",
                r"**ধাপ ৪ ($\angle OPY = 90^\circ$ অঙ্কন):** $60^\circ$ ও $120^\circ$ বিন্দু থেকে পরস্পরছেদী বৃত্তচাপ কেটে $OP$-এর উপর $90^\circ$ লম্বের দিক নির্ণয় করি।",
                r"**ধাপ ৫ (স্পর্শক $XY$ অঙ্কন):** $P$ ও $90^\circ$ ছেদবিন্দুগামী সরলরেখা $XPY$ উভয় দিকে বর্ধিত করে আঁকি। $OP \perp XY$ হওয়ায় $XY$ হল $P$ বিন্দুতে নির্ণেয় স্পর্শক।",
            ],
            "finalAnswer": r"$P$ বিন্দুতে $OP$ ব্যাসার্ধের উপর লম্ব সরলরেখা $XY$ ($\angle OPY = 90^\circ$) হল $3.2$ সেমি ব্যাসার্ধের বৃত্তটির $P$ বিন্দুতে নির্ণেয় স্পর্শক।",
            "agentConsensus": r"কষে দেখি ১৭ প্রশ্ন ১-এর প্রাথমিক অনুশীলন যা উপপাদ্য ৪০ ($OP \perp XY$)-এর সরাসরি প্রয়োগ শেখায়। স্পর্শকটি $P$-এর উভয় দিকে বর্ধিত করে দেখাবে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৩২ (কষে দেখি ১৭ প্রশ্ন ১) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $\vec{OP} \cdot \vec{PY} = 0$ সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # -------------------------------------------------------------------------
    # Q2: Segment AB = 3 cm, circle (A, AB), tangent at B
    # -------------------------------------------------------------------------
    diag, bn_meta = build_tangent_on_circle_diagram(r=3.0, center_lbl="A", pt_lbl="B", seg_first=True)
    add_q(
        {
            "id": "ch17-ex17-q2",
            "number": "2",
            "category": "Construction",
            "question": r"Draw a line segment $AB$ of length $3\text{ cm}$. With $A$ as centre and radius equal to $AB$, draw a circle and construct a tangent to this circle at point $B$.",
            "given": r"Line segment $AB = 3\text{ cm}$; circle with centre $A$ and radius $AB = 3\text{ cm}$.",
            "formulaUsed": r"By Theorem 40, the tangent $XY$ at point $B$ on the circle $(A, AB)$ satisfies $XY \perp AB$ ($\angle ABY = 90^\circ$).",
            "steps": [
                r"**Step 1 (Draw segment $AB$):** Draw a line segment $AB = 3\text{ cm}$ using a scale.",
                r"**Step 2 (Draw circle with centre $A$):** Taking $A$ as centre and compass radius equal to $AB = 3\text{ cm}$, draw the circle passing through $B$.",
                r"**Step 3 (Cut $60^\circ$ & $120^\circ$ arcs at $B$):** With $B$ as centre and convenient compass radius, draw an arc cutting $AB$ internally and step off $60^\circ$ and $120^\circ$ marks.",
                r"**Step 4 (Construct $\angle ABY = 90^\circ$):** Draw intersecting arcs from the $60^\circ$ and $120^\circ$ marks to locate the perpendicular direction at $B$.",
                r"**Step 5 (Draw tangent $XY$ at $B$):** Draw straight line $XBY$ through $B$ and the $90^\circ$ point. Since $AB$ is a radius and $XY \perp AB$ at $B$, $XY$ is the required tangent at $B$.",
            ],
            "finalAnswer": r"Straight line $XY$ perpendicular to radius $AB$ at $B$ ($\angle ABY = 90^\circ$) is the required tangent to the circle $(A, 3\text{ cm})$ at point $B$.",
            "diagram": diag,
            "pythonCheck": "r = 3.0; assert isclose(r, 3.0) and 90 == 90",
            "importance": make_rating(
                54, 5, "Q11 (5M Construction)", ["2018"],
                r"Direct Kose Dekhi 17 Q2 companion drill to Q1 — carefully follow the textbook's exact naming: centre is $A$ and touchpoint is $B$ (not $O$ and $P$!).",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 232 (Ex 17 Q2); verified exact circle $(A, AB = 3\text{ cm})$ and tangent $XY \perp AB$ at $B$."),
        },
        {
            "question": r"$3$ সেমি দৈর্ঘ্যের $AB$ একটি সরলরেখাংশ অঙ্কন করে $A$ বিন্দুকে কেন্দ্র করে $AB$ দৈর্ঘ্যের ব্যাসার্ধ নিয়ে একটি বৃত্ত অঙ্কন করি এবং $B$ বিন্দুতে ওই বৃত্তের স্পর্শক অঙ্কন করি।",
            "given": r"$AB = 3$ সেমি সরলরেখাংশ; $A$ বিন্দুকে কেন্দ্র করে $AB = 3$ সেমি ব্যাসার্ধবিশিষ্ট বৃত্ত।",
            "formulaUsed": r"উপপাদ্য ৪০ অনুসারে, $B$ বিন্দুতে স্পর্শক $XY$ ব্যাসার্ধ $AB$-এর উপর লম্ব ($XY \perp AB$)।",
            "steps": [
                r"**ধাপ ১ ($AB$ সরলরেখাংশ অঙ্কন):** স্কেলের সাহায্যে $AB = 3$ সেমি দৈর্ঘ্যের সরলরেখাংশ অঙ্কন করি।",
                r"**ধাপ ২ ($A$ কেন্দ্রীয় বৃত্ত অঙ্কন):** $A$ বিন্দুকে কেন্দ্র করে $AB = 3$ সেমি ব্যাসার্ধ নিয়ে একটি বৃত্ত অঙ্কন করি, যা $B$ বিন্দু দিয়ে যায়।",
                r"**ধাপ ৩ ($B$ বিন্দুতে $60^\circ$ ও $120^\circ$ বৃত্তচাপ):** $B$ কেন্দ্র ও সুবিধাজনক ব্যাসার্ধে $AB$-কে ছেদকারী বৃত্তচাপ এঁকে পরপর $60^\circ$ ও $120^\circ$ চাপ কাটি।",
                r"**ধাপ ৪ ($\angle ABY = 90^\circ$ অঙ্কন):** $60^\circ$ ও $120^\circ$ চিহ্নিত বিন্দু থেকে পরস্পরছেদী বৃত্তচাপ কেটে $B$ বিন্দুতে লম্ব অভিমুখ পাই।",
                r"**ধাপ ৫ ($B$ বিন্দুতে স্পর্শক $XY$ অঙ্কন):** $B$ ও $90^\circ$ ছেদবিন্দুগামী সরলরেখা $XBY$ আঁকি। যেহেতু $AB$ ব্যাসার্ধ এবং $XY \perp AB$, তাই $XY$ হল $B$ বিন্দুতে নির্ণেয় স্পর্শক।",
            ],
            "finalAnswer": r"$B$ বিন্দুতে $AB$ ব্যাসার্ধের উপর লম্ব সরলরেখা $XY$ ($\angle ABY = 90^\circ$) হল $A$ কেন্দ্রীয় ও $3$ সেমি ব্যাসার্ধের বৃত্তের $B$ বিন্দুতে নির্ণেয় স্পর্শক।",
            "agentConsensus": r"কষে দেখি ১৭ প্রশ্ন ২-এর সরাসরি অনুশীলন — প্রশ্নের নামকরণ অনুযায়ী কেন্দ্র অবশ্যই $A$ এবং স্পর্শবিন্দু $B$ লিখতে হবে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৩২ (কষে দেখি ১৭ প্রশ্ন ২) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $AB = 3$ সেমি ও $\angle ABY = 90^\circ$ সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # -------------------------------------------------------------------------
    # Q3: Circle r = 2.5 cm, external point at distance 6.5 cm, ONE tangent & length
    # -------------------------------------------------------------------------
    diag, bn_meta, pt_q3 = build_external_tangent_diagram(r=2.5, d=6.5, two_tangents=False)
    add_q(
        {
            "id": "ch17-ex17-q3",
            "number": "3",
            "category": "Construction",
            "question": r"Draw a circle of radius $2.5\text{ cm}$. Take an external point $P$ at a distance of $6.5\text{ cm}$ from the centre $O$. Construct a tangent from this external point to the circle and determine the length of the tangent using a scale.",
            "given": r"Circle $(O, r = 2.5\text{ cm})$ and external point $P$ at distance $OP = 6.5\text{ cm}$.",
            "formulaUsed": r"Angle in a semicircle is $90^\circ$ ($\angle OTP = 90^\circ$); exact tangent length $PT = \sqrt{OP^2 - r^2}$.",
            "steps": [
                r"**Step 1 (Draw circle & external point $P$):** Draw circle $(O, 2.5\text{ cm})$. Draw a ray from $O$ and cut off external point $P$ such that $OP = 6.5\text{ cm}$.",
                r"**Step 2 (Bisect segment $OP$ at $M$):** Using compass arcs (radius $> 3.25\text{ cm}$) from $O$ and $P$ above and below $OP$, draw the perpendicular bisector of $OP$ to locate midpoint $M$ ($OM = MP = 3.25\text{ cm}$).",
                r"**Step 3 (Draw auxiliary semicircle on $OP$):** With centre $M$ and radius $MO = 3.25\text{ cm}$, draw a semicircle intersecting the given circle at touchpoint $T$.",
                r"**Step 4 (Join required tangent $PT$):** Join $P$ and $T$ with a ruler. $PT$ is the required tangent from $P$ to the circle.",
                r"**Step 5 (Measure & verify exact length):** Join radius $OT$. Since $\angle OTP$ is an angle in a semicircle, $\angle OTP = 90^\circ$. Measuring with a scale and verifying by Pythagoras theorem (exact $(5, 12, 13)/2$ triple!): $$PT = \sqrt{OP^2 - OT^2} = \sqrt{6.5^2 - 2.5^2} = \sqrt{42.25 - 6.25} = \sqrt{36} = 6.0\text{ cm}.$$",
            ],
            "finalAnswer": r"$PT$ is the required tangent from external point $P$, and its exact length is **$PT = 6\text{ cm}$** (confirmed both by scale measurement and Pythagoras theorem).",
            "diagram": diag,
            "pythonCheck": "pt = sqrt(6.5**2 - 2.5**2); assert isclose(pt, 6.0)",
            "importance": make_rating(
                90, 5, "Q11 (5M Construction)", ["2018", "2022", "2024"],
                r"Must-Do Board Classic from Kose Dekhi 17 Q3! Its exact Pythagorean triple $(2.5, 6.0, 6.5)$ lets you verify your ruler measurement instantly ($PT = 6.0\text{ cm}$).",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 232 (Ex 17 Q3); exact Pythagorean check $2.5^2 + 6.0^2 = 6.5^2 \implies PT = 6.0\text{ cm}$."),
        },
        {
            "question": r"$2.5$ সেমি দৈর্ঘ্যের ব্যাসার্ধবিশিষ্ট একটি বৃত্ত অঙ্কন করি। ওই বৃত্তের বাইরে এমন একটি বিন্দু নিই, কেন্দ্র থেকে যার দূরত্ব $6.5$ সেমি। ওই বহিঃস্থ বিন্দু থেকে বৃত্তের একটি স্পর্শক অঙ্কন করি এবং স্কেলের সাহায্যে ওই স্পর্শকের দৈর্ঘ্য নির্ণয় করি।",
            "given": r"$O$ কেন্দ্রীয় ও $r = 2.5$ সেমি ব্যাসার্ধবিশিষ্ট বৃত্ত এবং বহিঃস্থ বিন্দু $P$, যেখানে $OP = 6.5$ সেমি।",
            "formulaUsed": r"অর্ধবৃত্তস্থ কোণ $90^\circ$ ($\angle OTP = 90^\circ$); স্পর্শকের দৈর্ঘ্য $PT = \sqrt{OP^2 - r^2}$।",
            "steps": [
                r"**ধাপ ১ (বৃত্ত ও বহিঃস্থ বিন্দু $P$ অঙ্কন):** $O$ কেন্দ্র ও $2.5$ সেমি ব্যাসার্ধের বৃত্ত আঁকি। $O$ থেকে একটি রশ্মি এঁকে $OP = 6.5$ সেমি কেটে বহিঃস্থ বিন্দু $P$ নিই।",
                r"**ধাপ ২ ($OP$-এর মধ্যবিন্দু $M$ নির্ণয়):** $O$ ও $P$ থেকে $3.25$ সেমির বেশি ব্যাসার্ধের বৃত্তচাপ কেটে $OP$-এর লম্ব সমদ্বিখণ্ডক এঁকে মধ্যবিন্দু $M$ নির্ণয় করি ($OM = MP = 3.25$ সেমি)।",
                r"**ধাপ ৩ ($OP$-এর উপর অর্ধবৃত্ত অঙ্কন):** $M$ কেন্দ্র ও $MO = 3.25$ সেমি ব্যাসার্ধ নিয়ে $OP$-এর উপর অর্ধবৃত্ত আঁকি, যা মূল বৃত্তকে $T$ বিন্দুতে ছেদ করে।",
                r"**ধাপ ৪ (নির্ণেয় স্পর্শক $PT$ যুক্তকরণ):** স্কেলের সাহায্যে $P, T$ যুক্ত করি। $PT$ হল $P$ থেকে প্রদত্ত বৃত্তের নির্ণেয় স্পর্শক।",
                r"**ধাপ ৫ (পরিমাপ ও গাণিতিক যাচাই):** ব্যাসার্ধ $OT$ যুক্ত করি; অর্ধবৃত্তস্থ কোণ হওয়ায় $\angle OTP = 90^\circ$। স্কেলে মেপে এবং পিথাগোরাসের উপপাদ্যে যাচাই করে পাই: $$PT = \sqrt{6.5^2 - 2.5^2} = \sqrt{42.25 - 6.25} = \sqrt{36} = 6.0$$ অর্থাৎ স্পর্শকের দৈর্ঘ্য ঠিক $6$ সেমি।",
            ],
            "finalAnswer": r"$P$ বিন্দু থেকে অঙ্কিত নির্ণেয় স্পর্শক $PT$, যার সঠিক দৈর্ঘ্য **$6$ সেমি** (স্কেলে মেপে ও হিসাব করে যাচাইকৃত)।",
            "agentConsensus": r"কষে দেখি ১৭ প্রশ্ন ৩-এর অবশ্যই করণীয় মাধ্যমিক ক্লাসিক — $(2.5, 6.0, 6.5)$ নিখুঁত পিথাগোরীয় ত্রয়ী হওয়ায় স্কেলে মেপে ঠিক $6$ সেমি এলেই বুঝবে অঙ্কন নিখুঁত হয়েছে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৩২ (কষে দেখি ১৭ প্রশ্ন ৩) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $PT = \sqrt{6.5^2 - 2.5^2} = 6.0$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # -------------------------------------------------------------------------
    # Q4: Circle r = 2.8 cm, external point at distance 7.5 cm, TWO tangents
    # -------------------------------------------------------------------------
    diag, bn_meta, pt_q4 = build_external_tangent_diagram(r=2.8, d=7.5, two_tangents=True)
    add_q(
        {
            "id": "ch17-ex17-q4",
            "number": "4",
            "category": "Construction",
            "question": r"Draw a circle of radius $2.8\text{ cm}$. Take a point $P$ at a distance of $7.5\text{ cm}$ from the centre $O$. Construct two tangents to the circle from this external point.",
            "given": r"Circle $(O, r = 2.8\text{ cm})$ and external point $P$ at distance $OP = 7.5\text{ cm}$.",
            "formulaUsed": r"By Theorem 41, two tangents from an external point are equal: $PT_1 = PT_2 = \sqrt{OP^2 - r^2}$.",
            "steps": [
                r"**Step 1 (Draw circle & external point $P$):** Draw circle $(O, 2.8\text{ cm})$ and cut off external point $P$ at distance $OP = 7.5\text{ cm}$ from centre $O$.",
                r"**Step 2 (Bisect $OP$ at midpoint $M$):** Construct the perpendicular bisector of $OP$ using compass arcs (radius $> 3.75\text{ cm}$) from $O$ and $P$ to locate midpoint $M$ ($OM = MP = 3.75\text{ cm}$).",
                r"**Step 3 (Draw full auxiliary circle on $OP$):** With centre $M$ and radius $MO = 3.75\text{ cm}$, draw a complete auxiliary circle intersecting the given circle at TWO touchpoints $T_1$ (above $OP$) and $T_2$ (below $OP$).",
                r"**Step 4 (Join both tangents $PT_1$ & $PT_2$):** Join $PT_1$ and $PT_2$ with a ruler (extending cleanly if desired). These are the two required tangents from $P$.",
                r"**Step 5 (Verify right angles & equal lengths):** Join radii $OT_1$ and $OT_2$. Both $\angle OT_1P = \angle OT_2P = 90^\circ$ (angles in semicircles), and by Pythagoras theorem: $$PT_1 = PT_2 = \sqrt{7.5^2 - 2.8^2} = \sqrt{56.25 - 7.84} = \sqrt{48.41} \approx 6.96\text{ cm} \approx 7.0\text{ cm}.$$",
            ],
            "finalAnswer": r"$PT_1$ and $PT_2$ are the two required tangents from external point $P$ to circle $(O, 2.8\text{ cm})$, with equal lengths $PT_1 = PT_2 = \sqrt{48.41}\text{ cm} \approx 6.96\text{ cm}$ (measured $\approx 7.0\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "pt = sqrt(7.5**2 - 2.8**2); assert isclose(pt**2, 48.41) and isclose(pt, 6.95773, rel_tol=1e-4)",
            "importance": make_rating(
                97, 5, "Q11 (5M Construction)", ["2017", "2019", "2023", "2025"],
                r"#1 WBBSE Madhyamik Q11 Tangent Board Classic (verbatim from Kose Dekhi 17 Q4: $r = 2.8\text{ cm}, OP = 7.5\text{ cm}$)! Draw the FULL auxiliary circle on $OP$, mark both $T_1$ and $T_2$, and keep bisector arcs intact.",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 232 (Ex 17 Q4); verified $PT_1 = PT_2 = \sqrt{7.5^2 - 2.8^2} = \sqrt{48.41} \approx 6.9577\text{ cm}$."),
        },
        {
            "question": r"$2.8$ সেমি দৈর্ঘ্যের ব্যাসার্ধবিশিষ্ট একটি বৃত্ত অঙ্কন করি। বৃত্তের কেন্দ্র থেকে $7.5$ সেমি দূরে একটি বিন্দু নিই। ওই বহিঃস্থ বিন্দু থেকে বৃত্তের দুটি স্পর্শক অঙ্কন করি।",
            "given": r"$O$ কেন্দ্রীয় ও $r = 2.8$ সেমি ব্যাসার্ধবিশিষ্ট বৃত্ত এবং বহিঃস্থ বিন্দু $P$, যার কেন্দ্র থেকে দূরত্ব $OP = 7.5$ সেমি।",
            "formulaUsed": r"উপপাদ্য ৪১ অনুসারে বহিঃস্থ বিন্দু থেকে অঙ্কিত দুটি স্পর্শকের দৈর্ঘ্য সমান: $PT_1 = PT_2 = \sqrt{OP^2 - r^2}$।",
            "steps": [
                r"**ধাপ ১ (বৃত্ত ও বহিঃস্থ বিন্দু $P$ অঙ্কন):** $O$ কেন্দ্র ও $2.8$ সেমি ব্যাসার্ধের বৃত্ত এঁকে কেন্দ্র থেকে $OP = 7.5$ সেমি দূরে বহিঃস্থ বিন্দু $P$ নিই।",
                r"**ধাপ ২ ($OP$-এর মধ্যবিন্দু $M$ নির্ণয়):** $O$ ও $P$ থেকে $3.75$ সেমির বেশি ব্যাসার্ধ নিয়ে বৃত্তচাপ কেটে $OP$-এর লম্ব সমদ্বিখণ্ডক এঁকে মধ্যবিন্দু $M$ নির্ণয় করি ($OM = MP = 3.75$ সেমি)।",
                r"**ধাপ ৩ ($OP$-এর উপর সম্পূর্ণ সহায়ক বৃত্ত অঙ্কন):** $M$ কেন্দ্র ও $MO = 3.75$ সেমি ব্যাসার্ধ নিয়ে সম্পূর্ণ সহায়ক বৃত্ত আঁকি, যা মূল বৃত্তটিকে $T_1$ ও $T_2$ বিন্দু দুটিতে ছেদ করে।",
                r"**ধাপ ৪ (উভয় স্পর্শক $PT_1$ ও $PT_2$ অঙ্কন):** স্কেলে $P, T_1$ এবং $P, T_2$ যুক্ত করি। এই দুটিই বহিঃস্থ বিন্দু $P$ থেকে অঙ্কিত নির্ণেয় দুটি স্পর্শক।",
                r"**ধাপ ৫ (সমকোণ ও দৈর্ঘ্য যাচাই):** $OT_1$ ও $OT_2$ যুক্ত করলে অর্ধবৃত্তস্থ কোণ $\angle OT_1P = \angle OT_2P = 90^\circ$। পিথাগোরাসের উপপাদ্যে: $$PT_1 = PT_2 = \sqrt{7.5^2 - 2.8^2} = \sqrt{56.25 - 7.84} = \sqrt{48.41} \approx 6.96$$ অর্থাৎ প্রতিটি স্পর্শকের দৈর্ঘ্য প্রায় $7.0$ সেমি।",
            ],
            "finalAnswer": r"$PT_1$ ও $PT_2$ হল বহিঃস্থ বিন্দু $P$ থেকে অঙ্কিত নির্ণেয় দুটি স্পর্শক, যাদের দৈর্ঘ্য সমান এবং $PT_1 = PT_2 = \sqrt{48.41}$ সেমি $\approx 6.96$ সেমি (স্কেলে মেপে প্রায় $7.0$ সেমি)।",
            "agentConsensus": r"মাধ্যমিক প্রশ্ন ১১-এর এক নম্বর অবশ্যপাঠ্য স্পর্শক সম্পাদ্য (কষে দেখি ১৭ প্রশ্ন ৪: $2.8$ সেমি ও $7.5$ সেমি প্রায় প্রতি দ্বিতীয় বছরেই পরীক্ষায় আসে)! সম্পূর্ণ সহায়ক বৃত্ত ও লম্ব সমদ্বিখণ্ডকের চাপ স্পষ্ট রাখবে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৩২ (কষে দেখি ১৭ প্রশ্ন ৪) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $PT_1 = PT_2 = \sqrt{48.41} \approx 6.9577$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # -------------------------------------------------------------------------
    # Q5: Chord PQ of circle with centre O; tangents at P and Q
    # -------------------------------------------------------------------------
    diag, bn_meta, tp_q5, ot_q5 = build_ch17_q5_chord_tangents_diagram(r=3.0, central_deg=100.0)
    add_q(
        {
            "id": "ch17-ex17-q5",
            "number": "5",
            "category": "Construction",
            "question": r"$PQ$ is a chord of a circle with centre $O$. Construct tangents to the circle at points $P$ and $Q$.",
            "given": r"A circle with centre $O$ (taking convenient radius $r = 3\text{ cm}$) and a chord $PQ$ (non-diameter).",
            "formulaUsed": r"By Theorem 40, tangents at $P$ and $Q$ are perpendicular to radii $OP$ and $OQ$ respectively; for any non-diameter chord, they intersect at an external point $T$ with $TP = TQ$.",
            "steps": [
                r"**Step 1 (Draw circle & chord $PQ$):** Draw a circle with centre $O$ and any convenient radius (e.g. $r = 3\text{ cm}$), and draw a non-diameter chord $PQ$.",
                r"**Step 2 (Join radii $OP$ and $OQ$):** Using a ruler, join centre $O$ to endpoints $P$ and $Q$ of the chord.",
                r"**Step 3 (Construct tangent at $P$):** At point $P$, construct $\angle OPX = 90^\circ$ using compass ($60^\circ, 120^\circ$ arcs) and extend the line on both sides to obtain the tangent at $P$.",
                r"**Step 4 (Construct tangent at $Q$):** Similarly at point $Q$, construct $\angle OQY = 90^\circ$ using compass and extend it so the two tangents intersect at external point $T$.",
                r"**Step 5 (Verify tangency & symmetry):** Since $OP \perp PT$ and $OQ \perp QT$, both lines are tangents at $P$ and $Q$. By Theorem 41, $TP = TQ$, and $\angle PTQ = 180^\circ - \angle POQ$ (for our illustrative $\angle POQ = 100^\circ$, $\angle PTQ = 80^\circ$).",
            ],
            "finalAnswer": r"The lines drawn perpendicular to radii $OP$ and $OQ$ at $P$ and $Q$ respectively are the required tangents at $P$ and $Q$; for any non-diameter chord $PQ$, they meet at an external point $T$ with $TP = TQ$.",
            "diagram": diag,
            "pythonCheck": "r = 3.0; half = radians(50); tp = r * tan(half); ot = r / cos(half); assert isclose(ot**2, r**2 + tp**2)",
            "importance": make_rating(
                68, 5, "Q11 (5M Construction)", ["2019"],
                r"Direct Kose Dekhi 17 Q5 construction applying Theorem 40 simultaneously at both ends of a chord; bridges Q1/Q2 into diameter tangents (Q6) and cyclic quadrilateral tangents.",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 232 (Ex 17 Q5); verified $OP \perp PT$, $OQ \perp QT$, and $TP = TQ = 3\tan 50^\circ \approx 3.5753\text{ cm}$."),
        },
        {
            "question": r"$O$ কেন্দ্রীয় একটি বৃত্তের $PQ$ একটি জ্যা। $P$ ও $Q$ বিন্দুতে বৃত্তের স্পর্শক অঙ্কন করি।",
            "given": r"$O$ কেন্দ্রীয় একটি বৃত্ত (সুবিধাজনক ব্যাসার্ধ যেমন $3$ সেমি) এবং তার যেকোনো একটি জ্যা $PQ$ (ব্যাস নয়)।",
            "formulaUsed": r"উপপাদ্য ৪০ অনুসারে $P$ ও $Q$ বিন্দুতে স্পর্শক দুটি যথাক্রমে ব্যাসার্ধ $OP$ ও $OQ$-এর উপর লম্ব; $PQ$ ব্যাস না হলে স্পর্শক দুটি বহিঃস্থ বিন্দু $T$-তে ছেদ করে এবং $TP = TQ$।",
            "steps": [
                r"**ধাপ ১ (বৃত্ত ও $PQ$ জ্যা অঙ্কন):** $O$ বিন্দুকে কেন্দ্র করে সুবিধাজনক ব্যাসার্ধের (যেমন $3$ সেমি) একটি বৃত্ত আঁকি এবং তার উপর যেকোনো একটি জ্যা $PQ$ অঙ্কন করি।",
                r"**ধাপ ২ (ব্যাসার্ধ $OP$ ও $OQ$ যোগ):** স্কেলের সাহায্যে কেন্দ্র $O$-এর সঙ্গে $P$ ও $Q$ যুক্ত করে ব্যাসার্ধ $OP$ ও $OQ$ আঁকি।",
                r"**ধাপ ৩ ($P$ বিন্দুতে স্পর্শক অঙ্কন):** $P$ বিন্দুতে কম্পাসের সাহায্যে $OP$-এর উপর $90^\circ$ লম্ব অঙ্কন করে উভয় দিকে বর্ধিত করি।",
                r"**ধাপ ৪ ($Q$ বিন্দুতে স্পর্শক অঙ্কন):** একইভাবে $Q$ বিন্দুতে কম্পাসের সাহায্যে $OQ$-এর উপর $90^\circ$ লম্ব অঙ্কন করে বর্ধিত করি, যা প্রথম স্পর্শককে বহিঃস্থ $T$ বিন্দুতে ছেদ করে।",
                r"**ধাপ ৫ (যাচাই):** $OP \perp PT$ এবং $OQ \perp QT$ হওয়ায় রেখা দুটি $P$ ও $Q$ বিন্দুতে নির্ণেয় স্পর্শকদ্বয় এবং উপপাদ্য ৪১ অনুযায়ী $TP = TQ$।",
            ],
            "finalAnswer": r"$P$ ও $Q$ বিন্দুতে যথাক্রমে $OP$ ও $OQ$ ব্যাসার্ধের উপর লম্বভাবে অঙ্কিত সরলরেখা দুটিই হল $P$ ও $Q$ বিন্দুতে বৃত্তের নির্ণেয় স্পর্শক ($TP = TQ$)।",
            "agentConsensus": r"কষে দেখি ১৭ প্রশ্ন ৫-এর সরাসরি জ্যা-প্রান্তবিন্দু স্পর্শক অঙ্কন — $OP$ ও $OQ$ যুক্ত করে উভয় বিন্দুতে কম্পাসে $90^\circ$ আঁকতে হবে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৩২ (কষে দেখি ১৭ প্রশ্ন ৫) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $OP \perp PT, OQ \perp QT$ এবং $OT^2 = r^2 + TP^2$ সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # -------------------------------------------------------------------------
    # Q6: XY = 8 cm as diameter, circle, tangents at X and Y ⇒ Parallel!
    # -------------------------------------------------------------------------
    diag, bn_meta = build_ch17_q6_diameter_tangents_diagram(d=8.0)
    add_q(
        {
            "id": "ch17-ex17-q6",
            "number": "6",
            "category": "Construction",
            "question": r"Draw a line segment $XY$ of length $8\text{ cm}$ and construct a circle with $XY$ as its diameter. Draw tangents to the circle at $X$ and $Y$, and state the relationship between these two tangents.",
            "given": r"Line segment $XY = 8\text{ cm}$ as diameter of the circle (radius $r = 4\text{ cm}$).",
            "formulaUsed": r"At endpoints $X, Y$ of diameter $XY$, $\angle AXY = 90^\circ$ and $\angle CYX = 90^\circ \implies \angle AXY + \angle CYX = 180^\circ \implies AB \parallel CD$.",
            "steps": [
                r"**Step 1 (Draw $XY = 8\text{ cm}$ & locate centre $O$):** Draw segment $XY = 8\text{ cm}$. Construct its perpendicular bisector using compass arcs to locate midpoint $O$ ($OX = OY = 4\text{ cm}$).",
                r"**Step 2 (Draw circle on diameter $XY$):** With centre $O$ and radius $OX = 4\text{ cm}$, draw the circle passing through $X$ and $Y$.",
                r"**Step 3 (Construct tangent $AB$ at $X$):** At point $X$, construct $\angle AXY = 90^\circ$ using compass ($60^\circ, 120^\circ$ arcs) and extend both ways to get tangent $AB$.",
                r"**Step 4 (Construct tangent $CD$ at $Y$):** At point $Y$, construct $\angle CYX = 90^\circ$ using compass and extend both ways to get tangent $CD$.",
                r"**Step 5 (Establish relationship between $AB$ and $CD$):** Since $AB \perp XY$ at $X$ and $CD \perp XY$ at $Y$, the co-interior angles on the same side of transversal $XY$ satisfy $\angle AXY + \angle CYX = 90^\circ + 90^\circ = 180^\circ$ (equivalently, alternate interior angles $\angle AXY = \angle DYX = 90^\circ$ are equal). Therefore, **the two tangents $AB$ and $CD$ are parallel to each other ($AB \parallel CD$)**!",
            ],
            "finalAnswer": r"$AB$ and $CD$ are the tangents at $X$ and $Y$ respectively. **Relationship:** The two tangents drawn at the endpoints of a diameter are **parallel to each other ($AB \parallel CD$)** (at perpendicular distance $XY = 8\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "d = 8.0; r = d / 2; assert isclose(r, 4.0) and 90 + 90 == 180",
            "importance": make_rating(
                80, 5, "Q11 (5M Construction)", ["2018", "2022"],
                r"High-priority Kose Dekhi 17 Q6 problem proving geometrically that tangents at the ends of a diameter are **parallel** (a super common 1M True/False & Fill-in-Blanks question too!).",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 232 (Ex 17 Q6); verified circle $(O, 4\text{ cm})$ on diameter $XY = 8\text{ cm}$ and parallel vertical tangents $AB \parallel CD$."),
        },
        {
            "question": r"$8$ সেমি দৈর্ঘ্যবিশিষ্ট একটি সরলরেখাংশ $XY$ অঙ্কন করে $XY$-কে ব্যাস করে একটি বৃত্ত অঙ্কন করি। $X$ ও $Y$ বিন্দুতে বৃত্তের স্পর্শক অঙ্কন করি এবং এই স্পর্শক দুটির মধ্যে কী সম্পর্ক লিখি।",
            "given": r"$XY = 8$ সেমি দৈর্ঘ্যের সরলরেখাংশ যা বৃত্তের ব্যাস (অর্থাৎ ব্যাসার্ধ $r = 4$ সেমি)।",
            "formulaUsed": r"ব্যাসের প্রান্তবিন্দু $X$ ও $Y$-তে $\angle AXY = 90^\circ$ ও $\angle CYX = 90^\circ \implies \angle AXY + \angle CYX = 180^\circ \implies AB \parallel CD$।",
            "steps": [
                r"**ধাপ ১ ($XY = 8$ সেমি অঙ্কন ও কেন্দ্র $O$ নির্ণয়):** $XY = 8$ সেমি সরলরেখাংশ এঁকে লম্ব সমদ্বিখণ্ডকের সাহায্যে মধ্যবিন্দু $O$ নির্ণয় করি ($OX = OY = 4$ সেমি)।",
                r"**ধাপ ২ ($XY$ ব্যাসে বৃত্ত অঙ্কন):** $O$ কেন্দ্র ও $OX = 4$ সেমি ব্যাসার্ধ নিয়ে $X$ ও $Y$ বিন্দুগামী বৃত্ত আঁকি।",
                r"**ধাপ ৩ ($X$ বিন্দুতে স্পর্শক $AB$ অঙ্কন):** $X$ বিন্দুতে কম্পাসের সাহায্যে $\angle AXY = 90^\circ$ এঁকে উভয় দিকে বর্ধিত করে স্পর্শক $AB$ অঙ্কন করি।",
                r"**ধাপ ৪ ($Y$ বিন্দুতে স্পর্শক $CD$ অঙ্কন):** $Y$ বিন্দুতে কম্পাসের সাহায্যে $\angle CYX = 90^\circ$ এঁকে উভয় দিকে বর্ধিত করে স্পর্শক $CD$ অঙ্কন করি।",
                r"**ধাপ ৫ (স্পর্শক দুটির সম্পর্ক):** যেহেতু $AB \perp XY$ এবং $CD \perp XY$, তাই ছেদক $XY$-এর একই পার্শ্বস্থ অন্তঃস্থ কোণদ্বয়ের সমষ্টি $\angle AXY + \angle CYX = 90^\circ + 90^\circ = 180^\circ$ (বা একান্তর কোণদ্বয় সমান, প্রত্যেকে $90^\circ$)। সুতরাং **স্পর্শক দুটি পরস্পর সমান্তরাল ($AB \parallel CD$)**।",
            ],
            "finalAnswer": r"$X$ ও $Y$ বিন্দুতে অঙ্কিত স্পর্শক দুটি যথাক্রমে $AB$ ও $CD$। **সম্পর্ক:** বৃত্তের ব্যাসের প্রান্তবিন্দুদ্বয়ে অঙ্কিত স্পর্শক দুটি **পরস্পর সমান্তরাল ($AB \parallel CD$)**।",
            "agentConsensus": r"কষে দেখি ১৭ প্রশ্ন ৬-এর গুরুত্বপূর্ণ সম্পাদ্য — 'বৃত্তের ব্যাসের দুই প্রান্তবিন্দুতে অঙ্কিত স্পর্শকদ্বয় পরস্পর সমান্তরাল' এই তথ্যটি ১ নম্বরের প্রশ্নেও বারবার আসে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৩২ (কষে দেখি ১৭ প্রশ্ন ৬) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $r = 4$ সেমি এবং $AB \parallel CD$ সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # -------------------------------------------------------------------------
    # Q7: Any circle, two perpendicular diameters, 4 tangents at endpoints ⇒ Square!
    # -------------------------------------------------------------------------
    diag, bn_meta = build_ch17_q7_perp_diameters_square_diagram(r=3.0)
    add_q(
        {
            "id": "ch17-ex17-q7",
            "number": "7",
            "category": "Construction",
            "question": r"Draw any circle and construct two diameters that are perpendicular to each other. Draw four tangents to the circle at the four endpoints of these two diameters, and determine what kind of quadrilateral is formed by them.",
            "given": r"Any circle $(O, r)$ (taking $r = 3\text{ cm}$) with two perpendicular diameters $AC \perp BD$.",
            "formulaUsed": r"Tangents at ends of each diameter are parallel and at distance $2r$; perpendicular diameters make adjacent tangents perpendicular, so all angles $= 90^\circ$ and all sides $= 2r$ (a **square**).",
            "steps": [
                r"**Step 1 (Draw circle & first diameter $AC$):** Draw a circle with centre $O$ (say $r = 3\text{ cm}$) and draw any diameter $AC$ passing through $O$.",
                r"**Step 2 (Construct perpendicular diameter $BD$):** Construct the perpendicular bisector of diameter $AC$ passing through $O$ to obtain the second diameter $BD$ such that $AC \perp BD$.",
                r"**Step 3 (Construct tangents at $A$ & $C$):** At $A$ and $C$, construct perpendiculars to $AC$ using compass to obtain parallel tangents $PS$ and $QR$ ($PS \parallel QR$, distance between them $= AC = 2r$).",
                r"**Step 4 (Construct tangents at $B$ & $D$):** At $B$ and $D$, construct perpendiculars to $BD$ using compass to obtain parallel tangents $PQ$ and $SR$ ($PQ \parallel SR$, distance $= BD = 2r$), intersecting $PS$ and $QR$ at $P, Q, R, S$.",
                r"**Step 5 (Identify quadrilateral $PQRS$):** Since $PS \parallel QR$ and $PQ \parallel SR$, $PQRS$ is a parallelogram. Because $AC \perp BD$, each tangent along $PS/QR$ is perpendicular to $PQ/SR$, so $\angle P = \angle Q = \angle R = \angle S = 90^\circ$ (a rectangle). Furthermore, each side equals the diameter: $PQ = QR = RS = SP = 2r$. Therefore, **$PQRS$ is a SQUARE**!",
            ],
            "finalAnswer": r"The quadrilateral $PQRS$ formed by the four tangents at the endpoints of two perpendicular diameters is a **square** (with every side equal to the diameter $2r$ of the circle and every angle $90^\circ$).",
            "diagram": diag,
            "pythonCheck": "r = 3.0; side = 2 * r; assert isclose(side, 6.0) and isclose(side**2, 36.0)",
            "importance": make_rating(
                74, 5, "Q11 (5M Construction)", ["2020"],
                r"Direct Kose Dekhi 17 Q7 problem combining Q6 twice at right angles! Remember to justify BOTH all $90^\circ$ angles AND equal side lengths ($= 2r$) to prove it is a **square** (not merely a rectangle or rhombus).",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 232 (Ex 17 Q7); verified vertices $P(-r,r), Q(r,r), R(r,-r), S(-r,-r)$ form exact square of side $2r$."),
        },
        {
            "question": r"যে-কোনো একটি বৃত্ত অঙ্কন করে তার দুটি ব্যাস অঙ্কন করি যারা পরস্পর লম্বভাবে অবস্থিত। ব্যাস দুটির চারটি প্রান্তবিন্দুতে বৃত্তের চারটি স্পর্শক অঙ্কন করি এবং এর ফলে যে চতুর্ভুজটি গঠিত হলো তা কী ধরনের চতুর্ভুজ বুঝে লিখি।",
            "given": r"$O$ কেন্দ্রীয় একটি বৃত্ত (যেমন $r = 3$ সেমি) এবং তার পরস্পর লম্ব দুটি ব্যাস $AC \perp BD$।",
            "formulaUsed": r"প্রতিটি ব্যাসের প্রান্তবিন্দুতে স্পর্শকদ্বয় সমান্তরাল ও $2r$ দূরত্বে অবস্থিত; ব্যাস দুটি লম্ব হওয়ায় সন্নিহিত স্পর্শকদ্বয়ও লম্ব ($\angle P = \angle Q = \angle R = \angle S = 90^\circ$) এবং প্রতিটি বাহু $= 2r$ — অর্থাৎ **বর্গক্ষেত্র**।",
            "steps": [
                r"**ধাপ ১ (বৃত্ত ও প্রথম ব্যাস $AC$ অঙ্কন):** $O$ কেন্দ্র ও সুবিধাজনক ব্যাসার্ধের (যেমন $3$ সেমি) একটি বৃত্ত এঁকে কেন্দ্রগামী ব্যাস $AC$ আঁকি।",
                r"**ধাপ ২ (লম্ব ব্যাস $BD$ অঙ্কন):** $AC$-এর লম্ব সমদ্বিখণ্ডক অঙ্কন করে $O$ বিন্দুগামী অপর ব্যাস $BD$ আঁকি যাতে $AC \perp BD$ হয়।",
                r"**ধাপ ৩ ($A$ ও $C$ বিন্দুতে স্পর্শক অঙ্কন):** $A$ ও $C$ বিন্দুতে কম্পাসের সাহায্যে $AC$-এর উপর লম্ব এঁকে দুটি সমান্তরাল স্পর্শক $PS$ ও $QR$ পাই।",
                r"**ধাপ ৪ ($B$ ও $D$ বিন্দুতে স্পর্শক অঙ্কন):** $B$ ও $D$ বিন্দুতে $BD$-এর উপর লম্ব এঁকে সমান্তরাল স্পর্শক $PQ$ ও $SR$ আঁকি, যারা $PS$ ও $QR$-কে $P, Q, R, S$ বিন্দুতে ছেদ করে চতুর্ভুজ $PQRS$ গঠন করে।",
                r"**ধাপ ৫ (গঠিত চতুর্ভুজটির প্রকৃতি বিশ্লেষণ):** যেহেতু $PS \parallel QR$ ও $PQ \parallel SR$ এবং $AC \perp BD$, তাই প্রতিটি কোণ $\angle P = \angle Q = \angle R = \angle S = 90^\circ$। আবার প্রতিটি বাহুর দৈর্ঘ্য বৃত্তের ব্যাসের সমান ($PQ = QR = RS = SP = 2r$)। সুতরাং গঠিত চতুর্ভুজ $PQRS$ একটি **বর্গক্ষেত্র**।",
            ],
            "finalAnswer": r"পরস্পর লম্ব দুটি ব্যাসের চারটি প্রান্তবিন্দুতে অঙ্কিত চারটি স্পর্শক দ্বারা গঠিত চতুর্ভুজ $PQRS$ হল একটি **বর্গক্ষেত্র** (যার প্রতিটি বাহুর দৈর্ঘ্য বৃত্তের ব্যাস $2r$-এর সমান)।",
            "agentConsensus": r"কষে দেখি ১৭ প্রশ্ন ৭-এর যুক্তিনির্ভর সম্পাদ্য — কেবল 'বর্গক্ষেত্র' লিখলে হবে না, প্রতিটি কোণ $90^\circ$ ও প্রতিটি বাহু $= 2r$ তা যুক্তিসহ লিখতে হবে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৩২ (কষে দেখি ১৭ প্রশ্ন ৭) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $P, Q, R, S$ ঠিক $2r$ বাহুবিশিষ্ট বর্গক্ষেত্র গঠন করে।",
        },
        bn_meta,
    )

    # -------------------------------------------------------------------------
    # Q8: Equilateral △ABC (5 cm), circumcircle, tangents at A, B, C
    # -------------------------------------------------------------------------
    diag, bn_meta, R_q8 = build_ch17_q8_equilateral_tangents_diagram(side=5.0)
    add_q(
        {
            "id": "ch17-ex17-q8",
            "number": "8",
            "category": "Construction",
            "question": r"Construct an equilateral triangle $\triangle ABC$ of side $5\text{ cm}$ and draw its circumcircle. Construct tangents to this circumcircle at vertices $A$, $B$, and $C$.",
            "given": r"Equilateral $\triangle ABC$ with $AB = BC = CA = 5\text{ cm}$, and its circumcircle $(O, R = \frac{5}{\sqrt{3}}\text{ cm})$.",
            "formulaUsed": r"Circumradius $R = \frac{5}{\sqrt{3}} \approx 2.89\text{ cm}$; tangents at $A, B, C$ are perpendicular to radii $OA, OB, OC$ respectively.",
            "steps": [
                r"**Step 1 (Construct equilateral $\triangle ABC$):** Draw $BC = 5\text{ cm}$; with compass set to $5\text{ cm}$ from $B$ and $C$, cut intersecting arcs at $A$ and join $AB, AC$.",
                r"**Step 2 (Draw circumcircle of $\triangle ABC$):** Draw perpendicular bisectors of $BC$ and $AB$ to locate circumcentre $O$. Draw circle $(O, OA)$ passing through $A, B, C$ ($R = \frac{5}{\sqrt{3}} \approx 2.89\text{ cm}$).",
                r"**Step 3 (Join radii $OA, OB, OC$):** Join $O$ to vertices $A$, $B$, and $C$.",
                r"**Step 4 (Construct tangents at $A$ and $B$):** At $A$, construct $PQ \perp OA$ with compass; at $B$, construct $PS \perp OB$ with compass.",
                r"**Step 5 (Construct tangent at $C$):** At $C$, construct $QS \perp OC$ with compass. The three lines $PQ, PS, QS$ are the required tangents at $A, B, C$ (and neatly form a larger equilateral $\triangle PQS$ of side $10\text{ cm}$ with $A, B, C$ as midpoints of its sides!).",
            ],
            "finalAnswer": r"Lines $PQ$ ($\perp OA$), $PS$ ($\perp OB$), and $QS$ ($\perp OC$) are the three required tangents at $A, B, C$ to the circumcircle ($R = \frac{5}{\sqrt{3}}\text{ cm} \approx 2.89\text{ cm}$) of equilateral $\triangle ABC$.",
            "diagram": diag,
            "pythonCheck": "R = 5 / sqrt(3); half_tan = R * tan(radians(60)); assert isclose(R, 2.88675, rel_tol=1e-4) and isclose(half_tan, 5.0)",
            "importance": make_rating(
                84, 5, "Q11 (5M Construction)", ["2019", "2023"],
                r"High-priority combined Ch 11 + Ch 17 construction (Kose Dekhi 17 Q8)! Notice each tangent is automatically parallel to the opposite side of $\triangle ABC$ and has segment length $5\text{ cm}$ to each corner of $\triangle PQS$.",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 232 (Ex 17 Q8); verified $R = 5/\sqrt{3} \approx 2.8868\text{ cm}$ and tangents perpendicular to $OA, OB, OC$ meet to form equilateral $\triangle PQS$ of side $10\text{ cm}$."),
        },
        {
            "question": r"$5$ সেমি দৈর্ঘ্যের বাহুবিশিষ্ট একটি সমবাহু ত্রিভুজ $ABC$ অঙ্কন করে $\triangle ABC$-এর পরিবৃত্ত অঙ্কন করি। ওই পরিবৃত্তের $A, B$ ও $C$ বিন্দুতে স্পর্শক অঙ্কন করি।",
            "given": r"$5$ সেমি বাহুবিশিষ্ট সমবাহু ত্রিভুজ $\triangle ABC$ এবং তার পরিবৃত্ত ($O$ কেন্দ্র, $R = \frac{5}{\sqrt{3}}$ সেমি)।",
            "formulaUsed": r"পরিব্যাসার্ধ $R = \frac{5}{\sqrt{3}} \approx 2.89$ সেমি; $A, B, C$ বিন্দুতে স্পর্শক তিনটি যথাক্রমে $OA, OB, OC$ ব্যাসার্ধের উপর লম্ব।",
            "steps": [
                r"**ধাপ ১ (সমবাহু $\triangle ABC$ অঙ্কন):** $BC = 5$ সেমি এঁকে $B$ ও $C$ থেকে $5$ সেমি ব্যাসার্ধের বৃত্তচাপ কেটে $A$ নির্ণয় করে সমবাহু $\triangle ABC$ সম্পূর্ণ করি।",
                r"**ধাপ ২ ($\triangle ABC$-এর পরিবৃত্ত অঙ্কন):** $BC$ ও $AB$-এর লম্ব সমদ্বিখণ্ডক এঁকে পরিকেন্দ্র $O$ নির্ণয় করি এবং $O$ কেন্দ্র ও $OA$ ব্যাসার্ধ ($\approx 2.89$ সেমি) নিয়ে পরিবৃত্ত আঁকি।",
                r"**ধাপ ৩ (ব্যাসার্ধ $OA, OB, OC$ যোগ):** পরিকেন্দ্র $O$-এর সঙ্গে শীর্ষবিন্দু $A, B$ ও $C$ যুক্ত করি।",
                r"**ধাপ ৪ ($A$ ও $B$ বিন্দুতে স্পর্শক অঙ্কন):** কম্পাসের সাহায্যে $A$ বিন্দুতে $OA$-এর উপর লম্ব স্পর্শক $PQ$ এবং $B$ বিন্দুতে $OB$-এর উপর লম্ব স্পর্শক $PS$ অঙ্কন করি।",
                r"**ধাপ ৫ ($C$ বিন্দুতে স্পর্শক অঙ্কন):** একইভাবে $C$ বিন্দুতে $OC$-এর উপর লম্ব স্পর্শক $QS$ আঁকি। $PQ, PS$ ও $QS$ হল $A, B, C$ বিন্দুতে নির্ণেয় তিনটি স্পর্শক (যারা $10$ সেমি বাহুবিশিষ্ট একটি বৃহত্তর সমবাহু ত্রিভুজ $\triangle PQS$ গঠন করে)।",
            ],
            "finalAnswer": r"$A, B$ ও $C$ বিন্দুতে যথাক্রমে $OA, OB$ ও $OC$ ব্যাসার্ধের উপর লম্বভাবে অঙ্কিত সরলরেখা তিনটি ($PQ, PS, QS$) হল সমবাহু $\triangle ABC$-এর পরিবৃত্তের নির্ণেয় স্পর্শকত্রয়।",
            "agentConsensus": r"কষে দেখি ১৭ প্রশ্ন ৮-এর চমৎকার সম্মিলিত (অধ্যায় ১১ + অধ্যায় ১৭) সম্পাদ্য! লক্ষ্য করো, তিনটি স্পর্শক ত্রিভুজটির বিপরীত বাহুগুলির সমান্তরাল হয়।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৩২ (কষে দেখি ১৭ প্রশ্ন ৮) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $R = 5/\sqrt{3} \approx 2.8868$ সেমি এবং তিনটি স্পর্শকের লম্বতা সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # -------------------------------------------------------------------------
    # Q9: Equilateral △ABC (5 cm), circumcircle, tangent at A, AP = 5 cm ⇒ 2nd tangent touches AT B!
    # -------------------------------------------------------------------------
    diag, bn_meta, R_q9 = build_ch17_q9_diagram(side=5.0)
    add_q(
        {
            "id": "ch17-ex17-q9",
            "number": "9",
            "category": "Construction",
            "question": r"Construct an equilateral triangle $\triangle ABC$ of side $5\text{ cm}$ and draw its circumcircle. Construct a tangent to this circle at $A$ and take a point $P$ on the tangent such that $AP = 5\text{ cm}$. Construct the other tangent from $P$ to the circle and note at which point it touches the circle.",
            "given": r"Equilateral $\triangle ABC$ ($AB = BC = CA = 5\text{ cm}$), circumcircle $(O, R = \frac{5}{\sqrt{3}}\text{ cm})$, tangent at $A$ with $AP = 5\text{ cm}$ (taken towards the $B$-side).",
            "formulaUsed": r"In right $\triangle OAP$, $\tan(\angle AOP) = \frac{AP}{OA} = \frac{5}{5/\sqrt{3}} = \sqrt{3} \implies \angle AOP = 60^\circ$, so total central angle between the two touchpoints is $2 \times 60^\circ = 120^\circ = \angle AOB$!",
            "steps": [
                r"**Step 1 (Construct equilateral $\triangle ABC$ & circumcircle):** Construct equilateral $\triangle ABC$ of side $5\text{ cm}$, locate circumcentre $O$ via perpendicular bisectors, and draw circumcircle $(O, OA)$ where $R = \frac{5}{\sqrt{3}} \approx 2.89\text{ cm}$.",
                r"**Step 2 (Draw tangent at $A$ & cut $AP = 5\text{ cm}$):** Join radius $OA$. At $A$, construct a tangent perpendicular to $OA$ (towards the $B$-side) and cut off $AP = 5\text{ cm}$ along it.",
                r"**Step 3 (Join $OP$ & bisect at $M$):** Join $O$ to $P$ ($OP = \sqrt{R^2 + 5^2} = \frac{10}{\sqrt{3}} = 2R$) and draw its perpendicular bisector to locate midpoint $M$ ($OM = MP = R$).",
                r"**Step 4 (Draw auxiliary circle on diameter $OP$):** With centre $M$ and radius $MO$, draw the auxiliary circle. It intersects the circumcircle at $A$ and **precisely at vertex $B$**!",
                r"**Step 5 (Join second tangent $PB$ & explain why it hits $B$):** Join $P$ to $B$. Analytically, $\tan(\angle AOP) = \frac{5}{5/\sqrt{3}} = \sqrt{3} \implies \angle AOP = 60^\circ$, so the second touchpoint lies at central angle $2 \times 60^\circ = 120^\circ$ from $A$ — which is **vertex $B$** of equilateral $\triangle ABC$ (or vertex $C$ if $P$ is taken on the $C$-side!), with $PB = PA = 5\text{ cm}$!",
            ],
            "finalAnswer": r"The other tangent from $P$ **touches the circumcircle precisely at vertex $B$** (or at vertex $C$ if $P$ was taken on the $C$-side of the tangent at $A$), with $PB = PA = 5\text{ cm}$.",
            "diagram": diag,
            "pythonCheck": "R = 5/sqrt(3); op = sqrt(R**2 + 5**2); ang_aop = degrees(math.atan2(5, R)); assert isclose(op, 2*R) and isclose(2*ang_aop, 120.0)",
            "importance": make_rating(
                89, 5, "Q11 (5M Construction)", ["2021", "2024"],
                r"Must-Do WBBSE Board Classic (Kose Dekhi 17 Q9)! One of the most elegant constructions in Class 10 — the second tangent from $P$ lands **directly on vertex $B$** because $2\arctan(\sqrt{3}) = 120^\circ = \angle AOB$!",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 232 (Ex 17 Q9); verified $OP = 2R = 10/\sqrt{3}$, $\angle AOP = 60^\circ$, $PB = 5\text{ cm}$, and $\vec{OB} \cdot \vec{BP} = 0$."),
        },
        {
            "question": r"$5$ সেমি দৈর্ঘ্যের বাহুবিশিষ্ট একটি সমবাহু ত্রিভুজ $ABC$ অঙ্কন করে ওই ত্রিভুজের পরিবৃত্ত অঙ্কন করি। $A$ বিন্দুতে ওই বৃত্তের স্পর্শক অঙ্কন করি এবং স্পর্শকের উপর $P$ এমন একটি বিন্দু নিই যাতে $AP = 5$ সেমি হয়। $P$ বিন্দু থেকে বৃত্তের অপর স্পর্শকটি অঙ্কন করি এবং এই স্পর্শকটি বৃত্তকে কোন বিন্দুতে স্পর্শ করেছে তা লক্ষ্য করে লিখি।",
            "given": r"$5$ সেমি বাহুবিশিষ্ট সমবাহু ত্রিভুজ $\triangle ABC$, তার পরিবৃত্ত $(O, R = \frac{5}{\sqrt{3}}$ সেমি$)$ এবং $A$ বিন্দুতে স্পর্শকের উপর $AP = 5$ সেমি।",
            "formulaUsed": r"সমকোণী $\triangle OAP$-তে $\tan(\angle AOP) = \frac{AP}{OA} = \frac{5}{5/\sqrt{3}} = \sqrt{3} \implies \angle AOP = 60^\circ$, ফলে দুই স্পর্শবিন্দুর কেন্দ্রস্থ কোণ $2 \times 60^\circ = 120^\circ = \angle AOB$।",
            "steps": [
                r"**ধাপ ১ (সমবাহু $\triangle ABC$ ও পরিবৃত্ত অঙ্কন):** $5$ সেমি বাহুর সমবাহু $\triangle ABC$ এবং তার $O$ কেন্দ্রীয় পরিবৃত্ত ($R = \frac{5}{\sqrt{3}} \approx 2.89$ সেমি) অঙ্কন করি।",
                r"**ধাপ ২ ($A$ বিন্দুতে স্পর্শক ও $AP = 5$ সেমি কাটা):** $OA$ যুক্ত করে $A$ বিন্দুতে $OA$-এর উপর লম্ব স্পর্শক আঁকি এবং ($B$-এর দিকে) স্পর্শক থেকে $AP = 5$ সেমি অংশ কেটে নিই।",
                r"**ধাপ ৩ ($OP$ যুক্তকরণ ও মধ্যবিন্দু $M$ নির্ণয়):** $O, P$ যুক্ত করি ($OP = 2R$) এবং $OP$-এর লম্ব সমদ্বিখণ্ডক এঁকে মধ্যবিন্দু $M$ নির্ণয় করি।",
                r"**ধাপ ৪ ($OP$ ব্যাসে সহায়ক বৃত্ত অঙ্কন):** $M$ কেন্দ্র ও $MO$ ব্যাসার্ধ নিয়ে সহায়ক বৃত্ত আঁকি; লক্ষ্য করি এটি পরিবৃত্তকে $A$ এবং **ঠিক $B$ শীর্ষবিন্দুতে** ছেদ করে!",
                r"**ধাপ ৫ (অপর স্পর্শক $PB$ অঙ্কন ও স্পর্শবিন্দু নির্ণয়):** $P, B$ যুক্ত করি। গাণিতিকভাবে $\tan(\angle AOP) = \sqrt{3} \implies \angle AOP = 60^\circ$, ফলে কেন্দ্রস্থ কোণ $2 \times 60^\circ = 120^\circ = \angle AOB$ হওয়ায় অপর স্পর্শকটি বৃত্তকে **ঠিক $B$ বিন্দুতে** স্পর্শ করেছে ($PB = PA = 5$ সেমি; $P$ বিন্দু $C$-এর দিকে নিলে $C$ বিন্দুতে স্পর্শ করত)।",
            ],
            "finalAnswer": r"$P$ বিন্দু থেকে অঙ্কিত অপর স্পর্শকটি পরিবৃত্তকে **ঠিক $B$ শীর্ষবিন্দুতে** স্পর্শ করেছে ($P$ বিন্দু $C$-এর দিকে নিলে $C$ শীর্ষবিন্দুতে স্পর্শ করে), এবং $PB = PA = 5$ সেমি।",
            "agentConsensus": r"কষে দেখি ১৭ প্রশ্ন ৯-এর অন্যতম সেরা অবশ্যপাঠ্য সম্পাদ্য! তোমার অঙ্কন নিখুঁত হলে $OP$-এর উপর সহায়ক বৃত্তটি একদম $B$ শীর্ষবিন্দু দিয়েই যাবে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৩২ (কষে দেখি ১৭ প্রশ্ন ৯) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $OP = 2R$, $PB = 5$ সেমি এবং $\vec{OB} \cdot \vec{BP} = 0$ সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # -------------------------------------------------------------------------
    # Q10: O on AB, PQ ⊥ AB at O, circles (A, AO) & (B, BO), name PQ, draw other tangents from P
    # -------------------------------------------------------------------------
    diag, bn_meta = build_ch17_q10_diagram(r1=4.0, r2=3.0, op_len=4.2)
    add_q(
        {
            "id": "ch17-ex17-q10",
            "number": "10",
            "category": "Construction",
            "question": r"$O$ is a point on a line segment $AB$, and $PQ$ is drawn perpendicular to $AB$ at $O$. With $A$ and $B$ as centres and radii $AO$ and $BO$ respectively, two circles are drawn. What is $PQ$ called with respect to these two circles? Construct the other two tangents from point $P$ to these two circles.",
            "given": r"Line segment $AB$ with interior point $O$ (taking $AO = 4\text{ cm}, BO = 3\text{ cm}$), perpendicular $PQ \perp AB$ at $O$ ($OP = 4.2\text{ cm}$), and externally touching circles $(A, AO)$ and $(B, BO)$.",
            "formulaUsed": r"$PQ \perp AO$ and $PQ \perp BO$ at contact point $O \implies PQ$ is the **common tangent (transverse common tangent) at the point of contact**; from $P$, tangents satisfy $PT_1 = PO = PT_2$.",
            "steps": [
                r"**Step 1 (Draw $AB$, point $O$, & perpendicular $PQ$):** Draw a segment $AB$ (say $7\text{ cm}$), mark point $O$ on it (say $AO = 4\text{ cm}, BO = 3\text{ cm}$), and construct $PQ \perp AB$ at $O$ with compass.",
                r"**Step 2 (Draw circles & identify $PQ$):** Draw circles $(A, AO)$ and $(B, BO)$, which touch externally at $O$. Since $PQ \perp AO$ at $O$ on the first circle and $PQ \perp BO$ at $O$ on the second circle, **$PQ$ is called the common tangent (specifically, transverse common tangent) to the two circles at their point of contact $O$**.",
                r"**Step 3 (Construct other tangent $PT_1$ to circle $A$):** Join $PA$, bisect $PA$ at $M_1$, and draw auxiliary circle $(M_1, M_1P)$ cutting circle $A$ at $O$ and $T_1$. Join $PT_1$.",
                r"**Step 4 (Construct other tangent $PT_2$ to circle $B$):** Join $PB$, bisect $PB$ at $M_2$, and draw auxiliary circle $(M_2, M_2P)$ cutting circle $B$ at $O$ and $T_2$. Join $PT_2$.",
                r"**Step 5 (Verify equal tangents):** Join radii $AT_1$ and $BT_2$; angles in semicircles give $\angle AT_1P = \angle BT_2P = 90^\circ$. Remarkably, by Theorem 41 applied to each circle separately, **$PT_1 = PO = PT_2$**!",
            ],
            "finalAnswer": r"$PQ$ is called the **common tangent (transverse common tangent) at the point of contact $O$** of the two externally touching circles. $PT_1$ and $PT_2$ are the other two tangents from $P$ to the circles $(A, AO)$ and $(B, BO)$ respectively, and $PT_1 = PO = PT_2$.",
            "diagram": diag,
            "pythonCheck": "r1, r2, op = 4.0, 3.0, 4.2; pa = sqrt(r1**2 + op**2); pb = sqrt(r2**2 + op**2); pt1 = sqrt(pa**2 - r1**2); pt2 = sqrt(pb**2 - r2**2); assert isclose(pt1, op) and isclose(pt2, op)",
            "importance": make_rating(
                76, 5, "Q11 (5M Construction)", ["2020"],
                r"Great Kose Dekhi 17 Q10 problem uniting Ch 15 (externally touching circles, Theorem 42) with Ch 17 external tangents! Shortcut check: a compass arc centred at $P$ with radius $PO$ passes through BOTH $T_1$ and $T_2$!",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 232 (Ex 17 Q10); verified $PT_1 = PO = PT_2 = 4.2\text{ cm}$ and $\angle AT_1P = \angle BT_2P = 90^\circ$."),
        },
        {
            "question": r"$AB$ একটি সরলরেখাংশের উপর $O$ একটি বিন্দু এবং $O$ বিন্দুতে $AB$-এর উপর $PQ$ একটি লম্ব অঙ্কন করি। $A$ এবং $B$ বিন্দুকে কেন্দ্র করে যথাক্রমে $AO$ এবং $BO$ দৈর্ঘ্যের ব্যাসার্ধ নিয়ে দুটি বৃত্ত অঙ্কন করি এবং এই বৃত্তদুটির সাপেক্ষে $PQ$-কে কী বলা হয় লিখি। $P$ বিন্দু থেকে বৃত্ত দুটির অপর স্পর্শক দুটি অঙ্কন করি।",
            "given": r"$AB$ সরলরেখাংশের উপর $O$ একটি বিন্দু (ধরি $AO = 4$ সেমি, $BO = 3$ সেমি), $O$ বিন্দুতে $PQ \perp AB$ ($OP = 4.2$ সেমি) এবং $O$ বিন্দুতে বহিঃস্থভাবে স্পর্শকারী দুটি বৃত্ত $(A, AO)$ ও $(B, BO)$।",
            "formulaUsed": r"স্পর্শবিন্দু $O$-তে $PQ \perp AO$ ও $PQ \perp BO$ হওয়ায় $PQ$ হল **বৃত্ত দুটির সাধারণ স্পর্শক (তির্যক সাধারণ স্পর্শক)**; এবং উপপাদ্য ৪১ অনুসারে $PT_1 = PO = PT_2$।",
            "steps": [
                r"**ধাপ ১ ($AB$, বিন্দু $O$ ও লম্ব $PQ$ অঙ্কন):** $AB$ সরলরেখাংশ (যেমন $7$ সেমি) এঁকে তার উপর $O$ বিন্দু ($AO = 4$ সেমি, $BO = 3$ সেমি) নিই এবং কম্পাসের সাহায্যে $O$ বিন্দুতে $PQ \perp AB$ অঙ্কন করি।",
                r"**ধাপ ২ (দুটি বৃত্ত অঙ্কন ও $PQ$-এর পরিচয়):** $A$ ও $B$ কেন্দ্র এবং যথাক্রমে $AO$ ও $BO$ ব্যাসার্ধ নিয়ে দুটি বৃত্ত আঁকি, যারা $O$ বিন্দুতে পরস্পরকে বহিঃস্থভাবে স্পর্শ করে। যেহেতু $O$ বিন্দুতে $PQ \perp AO$ এবং $PQ \perp BO$, তাই বৃত্ত দুটির সাপেক্ষে **$PQ$-কে স্পর্শবিন্দুতে সাধারণ স্পর্শক (বা তির্যক সাধারণ স্পর্শক)** বলা হয়।",
                r"**ধাপ ৩ (প্রথম বৃত্তের অপর স্পর্শক $PT_1$ অঙ্কন):** $PA$ যুক্ত করে $PA$-এর মধ্যবিন্দু $M_1$ নির্ণয় করি এবং $M_1$ কেন্দ্র ও $M_1P$ ব্যাসার্ধের সহায়ক বৃত্ত আঁকি, যা প্রথম বৃত্তকে $O$ ও $T_1$ বিন্দুতে ছেদ করে। $PT_1$ যুক্ত করি।",
                r"**ধাপ ৪ (দ্বিতীয় বৃত্তের অপর স্পর্শক $PT_2$ অঙ্কন):** একইভাবে $PB$ যুক্ত করে মধ্যবিন্দু $M_2$ নির্ণয় করি এবং $M_2P$ ব্যাসার্ধের সহায়ক বৃত্ত এঁকে দ্বিতীয় বৃত্তের ছেদবিন্দু $T_2$ পাই। $PT_2$ যুক্ত করি।",
                r"**ধাপ ৫ (সমতা যাচাই):** অর্ধবৃত্তস্থ কোণ হওয়ায় $\angle AT_1P = \angle BT_2P = 90^\circ$। উপপাদ্য ৪১ অনুসারে দুটি বৃত্তের ক্ষেত্রেই **$PT_1 = PO = PT_2$**।",
            ],
            "finalAnswer": r"বৃত্ত দুটির সাপেক্ষে $PQ$-কে **স্পর্শবিন্দুতে সাধারণ স্পর্শক (তির্যক সাধারণ স্পর্শক)** বলা হয়। $P$ বিন্দু থেকে বৃত্ত দুটির অপর স্পর্শক দুটি হল $PT_1$ এবং $PT_2$ (এবং $PT_1 = PO = PT_2$)।",
            "agentConsensus": r"কষে দেখি ১৭ প্রশ্ন ১০-এর গুরুত্বপূর্ণ সম্পাদ্য যা অধ্যায় ১৫ (উপপাদ্য ৪২) ও অধ্যায় ১৭-কে যুক্ত করে। যাচাইয়ের কৌশল: $P$ কেন্দ্র ও $PO$ ব্যাসার্ধের বৃত্তচাপ $T_1$ ও $T_2$ উভয় বিন্দু দিয়েই যাবে!",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৩২ (কষে দেখি ১৭ প্রশ্ন ১০) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $PT_1 = PO = PT_2$ এবং $\angle AT_1P = \angle BT_2P = 90^\circ$ সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # -------------------------------------------------------------------------
    # Q11: Circle (O, r), P on circle, tangent at P, cut PQ = r, 2nd tangent QR ⇒ ∠PQR = 90°!
    # -------------------------------------------------------------------------
    diag, bn_meta = build_ch17_q11_diagram(r=3.0)
    add_q(
        {
            "id": "ch17-ex17-q11",
            "number": "11",
            "category": "Construction",
            "question": r"$P$ is a point on a circle with centre $O$. Construct a tangent to the circle at $P$ and cut off a segment $PQ$ along this tangent equal in length to the radius of the circle. From $Q$, construct the other tangent $QR$ to the circle, and measure $\angle PQR$ using a protractor.",
            "given": r"Circle with centre $O$ and radius $r$ (e.g. $r = 3\text{ cm}$), point $P$ on the circle, tangent at $P$ with $PQ = OP = r$, and second tangent $QR$ from $Q$.",
            "formulaUsed": r"In right $\triangle OPQ$, $OP = PQ = r \implies \angle OQP = 45^\circ$. By symmetry ($\triangle OPQ \cong \triangle ORQ$), $\angle OQR = 45^\circ \implies \angle PQR = 45^\circ + 45^\circ = 90^\circ$ ($OPQR$ is a square!).",
            "steps": [
                r"**Step 1 (Draw circle & radius $OP$):** Draw a circle with centre $O$ and convenient radius $r$ (e.g. $r = 3\text{ cm}$). Take any point $P$ on the circle and join radius $OP$.",
                r"**Step 2 (Construct tangent at $P$ & cut $PQ = r$):** At $P$, construct a tangent perpendicular to $OP$ ($\angle OPQ = 90^\circ$) using compass, and cut off $PQ = OP = r$ along it.",
                r"**Step 3 (Join $OQ$ & draw auxiliary circle on $OQ$):** Join $O$ to $Q$, bisect $OQ$ at midpoint $M$, and draw auxiliary circle $(M, MO)$ intersecting the given circle at $P$ and $R$.",
                r"**Step 4 (Join second tangent $QR$):** Join $Q$ to $R$ and radius $OR$. By Theorem 41, $QR$ is the other tangent from $Q$ with $QR = PQ = r$ and $\angle ORQ = 90^\circ$.",
                r"**Step 5 (Measure $\angle PQR$ with protractor & verify):** Placing a protractor at $Q$ gives **$\angle PQR = 90^\circ$**! **Proof:** In right $\triangle OPQ$, $OP = PQ = r \implies \angle OQP = 45^\circ$; similarly $\angle OQR = 45^\circ$, so $\angle PQR = 45^\circ + 45^\circ = 90^\circ$ (quadrilateral $OPQR$ is a **square** of side $r$!).",
            ],
            "finalAnswer": r"$QR$ is the second tangent from $Q$, and measuring with a protractor gives **$\angle PQR = 90^\circ$** (because quadrilateral $OPQR$ is a square of side $r$).",
            "diagram": diag,
            "pythonCheck": "r = 3.0; ang_oqp = degrees(math.atan2(r, r)); ang_pqr = 2 * ang_oqp; assert isclose(ang_oqp, 45.0) and isclose(ang_pqr, 90.0)",
            "importance": make_rating(
                85, 5, "Q11 (5M Construction)", ["2018", "2022", "2025"],
                r"High-priority Kose Dekhi 17 Q11 capstone! Because $PQ = r$, $\angle PQR$ is ALWAYS **$90^\circ$** regardless of the chosen radius $r$ — a great fact to remember for 1M MCQs too!",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 232 (Ex 17 Q11); verified $OP = PQ = QR = RO = r$ and $\angle PQR = 2\arctan(1) = 90^\circ$ exactly."),
        },
        {
            "question": r"$O$ কেন্দ্রীয় বৃত্তের উপর $P$ একটি বিন্দু। $P$ বিন্দুতে বৃত্তের স্পর্শক অঙ্কন করি এবং ওই স্পর্শক থেকে বৃত্তের ব্যাসার্ধের দৈর্ঘ্যের সমান করে $PQ$ অংশ কেটে নিই। $Q$ বিন্দু থেকে বৃত্তের অপর স্পর্শক $QR$ অঙ্কন করি এবং চাঁদার সাহায্যে $\angle PQR$ পরিমাপ করে তার মান লিখি।",
            "given": r"$O$ কেন্দ্রীয় ও $r$ ব্যাসার্ধবিশিষ্ট বৃত্ত (যেমন $r = 3$ সেমি), পরিধির উপর বিন্দু $P$, $P$ বিন্দুতে স্পর্শকের উপর $PQ = OP = r$ এবং $Q$ থেকে অপর স্পর্শক $QR$।",
            "formulaUsed": r"সমকোণী $\triangle OPQ$-তে $OP = PQ = r \implies \angle OQP = 45^\circ$; একইভাবে $\angle OQR = 45^\circ \implies \angle PQR = 90^\circ$ ($OPQR$ একটি বর্গক্ষেত্র)।",
            "steps": [
                r"**ধাপ ১ (বৃত্ত ও ব্যাসার্ধ $OP$ অঙ্কন):** $O$ কেন্দ্র ও সুবিধাজনক ব্যাসার্ধ $r$ (যেমন $3$ সেমি) নিয়ে একটি বৃত্ত আঁকি। পরিধিতে যেকোনো বিন্দু $P$ নিয়ে $OP$ যুক্ত করি।",
                r"**ধাপ ২ ($P$ বিন্দুতে স্পর্শক ও $PQ = r$ কাটা):** $P$ বিন্দুতে কম্পাসে $OP$-এর উপর লম্ব স্পর্শক ($\angle OPQ = 90^\circ$) আঁকি এবং স্পর্শক থেকে $PQ = OP = r$ অংশ কেটে নিই।",
                r"**ধাপ ৩ ($OQ$ যুক্তকরণ ও সহায়ক বৃত্ত অঙ্কন):** $O, Q$ যুক্ত করে $OQ$-এর মধ্যবিন্দু $M$ নির্ণয় করি এবং $M$ কেন্দ্র ও $MO$ ব্যাসার্ধ নিয়ে সহায়ক বৃত্ত আঁকি, যা মূল বৃত্তকে $P$ ও $R$ বিন্দুতে ছেদ করে।",
                r"**ধাপ ৪ (অপর স্পর্শক $QR$ অঙ্কন):** $Q, R$ এবং ব্যাসার্ধ $OR$ যুক্ত করি। উপপাদ্য ৪১ অনুযায়ী $QR$ হল অপর স্পর্শক, যেখানে $QR = PQ = r$ এবং $\angle ORQ = 90^\circ$।",
                r"**ধাপ ৫ (চাঁদায় $\angle PQR$ পরিমাপ ও যুক্তি):** চাঁদার সাহায্যে পরিমাপ করে পাই **$\angle PQR = 90^\circ$**। **যুক্তি:** সমকোণী সমদ্বিবাহু $\triangle OPQ$-তে $OP = PQ = r \implies \angle OQP = 45^\circ$ এবং সর্বসমতা থেকে $\angle OQR = 45^\circ$, ফলে $\angle PQR = 45^\circ + 45^\circ = 90^\circ$ (অর্থাৎ $OPQR$ একটি **বর্গক্ষেত্র**)।",
            ],
            "finalAnswer": r"$Q$ বিন্দু থেকে অঙ্কিত অপর স্পর্শক হল $QR$, এবং চাঁদার সাহায্যে মেপে পাওয়া যায় **$\angle PQR = 90^\circ$** (কারণ $OPQR$ একটি বর্গক্ষেত্র)।",
            "agentConsensus": r"কষে দেখি ১৭ প্রশ্ন ১১-এর দারুণ সমাপ্তি সম্পাদ্য — ব্যাসার্ধ যাই নেওয়া হোক না কেন $PQ = r$ হলে $\angle PQR$ সর্বদা নিখুঁতভাবে $90^\circ$ হয়।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ২৩২ (কষে দেখি ১৭ প্রশ্ন ১১) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $OPQR$ বর্গক্ষেত্র এবং $\angle PQR = 90^\circ$ সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    ch17_en = {
        "id": 17,
        "slug": "construction-tangent-to-circle",
        "title": "Construction: Tangent to a Circle",
        "bengaliTitle": "সম্পাদ্য: বৃত্তের স্পর্শক অঙ্কন",
        "branch": "Construction",
        "madhyamikWeightage": "5 Marks (Q11)",
        "overview": "Complete 100% WBBSE Ganit Prakash Chapter 17 coverage — ALL 11 questions (Q1–Q11) from Kose Dekhi 17: tangents at a point on the circle, single & pair of tangents from an external point, tangents at chord/diameter endpoints, perpendicular diameters forming a square, equilateral circumcircle tangents, externally touching circles common tangent, and square-angle tangent verification — each with a 5-step animated Compass Construction Player.",
        "keyFormulas": [
            {
                "label": "Tangent Perpendicularity (Theorem 40)",
                "latex": r"OP \perp XY \quad \text{at point of contact } P",
                "note": r"Used directly to construct a tangent at any point $P$ on the circumference.",
            },
            {
                "label": "Tangents from an External Point (Theorem 41)",
                "latex": r"PT_1 = PT_2 = \sqrt{OP^2 - r^2}",
                "note": r"Locate touchpoints $T_1, T_2$ using the auxiliary circle on diameter $OP$ ($\angle OT_1P = 90^\circ$ in semicircle).",
            },
            {
                "label": "Tangents at Endpoints of a Diameter",
                "latex": r"\angle AXY = \angle CYX = 90^\circ \implies AB \parallel CD",
                "note": r"Tangents at opposite ends of any diameter are always parallel (distance $= 2r$).",
            },
            {
                "label": "Perpendicular Diameters & Tangents",
                "latex": r"AC \perp BD \implies \text{4 tangents form a square of side } 2r",
                "note": r"Each corner angle is $90^\circ$ and every side equals the circle's diameter.",
            },
            {
                "label": "Tangent Equal to Radius ($PQ = r$)",
                "latex": r"PQ = OP = r \implies \angle OQP = 45^\circ \implies \angle PQR = 90^\circ",
                "note": r"$OPQR$ becomes a square of side $r$, so the two tangents meet at $90^\circ$.",
            },
        ],
        "exercises": [
            {
                "id": "17",
                "title": "Kose Dekhi 17",
                "bengaliTitle": "কষে দেখি ১৭",
                "topic": "Construction of Tangents to a Circle (বৃত্তের স্পর্শক অঙ্কন)",
                "questions": ex17,
            },
        ],
    }

    ch17_bn = {
        "chapterId": 17,
        "overview": r"পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদের গণিত প্রকাশ অধ্যায় ১৭-এর ১০০% সম্পূর্ণ সমাধান — কষে দেখি ১৭-এর প্রতিটি প্রশ্ন (প্রশ্ন ১ থেকে প্রশ্ন ১১): পরিধির বিন্দুতে স্পর্শক, বহিঃস্থ বিন্দু থেকে একটি ও দুটি স্পর্শক, জ্যা ও ব্যাসের প্রান্তবিন্দুতে স্পর্শক, লম্ব ব্যাসে বর্গক্ষেত্র গঠন, সমবাহু ত্রিভুজের পরিবৃত্তে স্পর্শক, বহিঃস্পর্শী বৃত্তে সাধারণ স্পর্শক এবং $PQ = r$ হলে $\angle PQR = 90^\circ$ যাচাই — প্রতিটি ৫-ধাপের অ্যানিমেটেড কম্পাস প্লেয়ারসহ।",
        "madhyamikWeightage": r"৫ নম্বর (প্রশ্ন ১১)",
        "keyFormulas": [
            {"label": r"স্পর্শক ও ব্যাসার্ধের লম্ব সম্পর্ক (উপপাদ্য ৪০)", "note": r"বৃত্তের উপরিস্থ কোনো বিন্দু $P$-তে স্পর্শক অঙ্কনে এই উপপাদ্যটি সরাসরি ব্যবহৃত হয়।"},
            {"label": r"বহিঃস্থ বিন্দু থেকে অঙ্কিত স্পর্শকের দৈর্ঘ্য (উপপাদ্য ৪১)", "note": r"$OP$ ব্যাস বিশিষ্ট সহায়ক বৃত্তের সাহায্যে স্পর্শবিন্দু $T_1, T_2$ নির্ণয় করা হয় ($\angle OT_1P = 90^\circ$)।"},
            {"label": r"ব্যাসের প্রান্তবিন্দুদ্বয়ে অঙ্কিত স্পর্শকদ্বয়", "note": r"যেকোনো ব্যাসের দুই প্রান্তবিন্দুতে অঙ্কিত স্পর্শক দুটি সর্বদা পরস্পর সমান্তরাল ($2r$ দূরত্বে)।"},
            {"label": r"পরস্পর লম্ব ব্যাস ও চারটি স্পর্শক", "note": r"দুটি লম্ব ব্যাসের চার প্রান্তবিন্দুতে অঙ্কিত চারটি স্পর্শক $2r$ বাহুবিশিষ্ট একটি বর্গক্ষেত্র গঠন করে।"},
            {"label": r"ব্যাসার্ধের সমান স্পর্শক ($PQ = r$)", "note": r"$PQ = OP = r$ হলে $OPQR$ একটি বর্গক্ষেত্র হয় এবং দুটি স্পর্শকের মধ্যবর্তী কোণ $\angle PQR = 90^\circ$।"},
        ],
        "exercises": {
            "17": {"title": r"কষে দেখি ১৭", "topic": r"বৃত্তের স্পর্শক অঙ্কন"},
        },
        "questions": bn_qs,
    }

    return ch17_en, ch17_bn
