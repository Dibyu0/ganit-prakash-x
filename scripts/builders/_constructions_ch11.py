# -*- coding: utf-8 -*-
"""
Chapter 11 (অধ্যায় ১১): সম্পাদ্য: ত্রিভুজের পরিবৃত্ত ও অন্তর্বৃত্ত অঙ্কন
Complete 100% textbook coverage:
  - Kose Dekhi 11.1 (Pages 176-177): Q1(i)-(vi), Q2, Q3, Q4, Q5, Q6  (11 questions)
  - Kose Dekhi 11.2 (Page 178):      Q1(i)-(viii)                    (8 questions)
Total: 19 complete bilingual construction questions, every one with an exact
Python-computed 5-step animated geometry diagram and pythonCheck.
"""

import math
from _constructions_geom import (
    build_ch11_1_q2_diagram,
    build_ch11_1_q3_diagram,
    build_ch11_1_q4_diagram,
    build_ch11_1_q6_diagram,
    build_circumcircle_diagram,
    build_equilateral_both_circles_diagram,
    build_incircle_diagram,
    make_rating,
    make_verification,
    triangle_from_asa,
    triangle_from_sas,
    triangle_from_sss,
)


def build_ch11_pair() -> tuple[dict, dict]:
    ex11_1: list[dict] = []
    ex11_2: list[dict] = []
    bn_qs: dict[str, dict] = {}

    def add_q(target_list: list[dict], en_q: dict, bn_q: dict, bn_diag_meta: dict):
        target_list.append(en_q)
        merged_bn = dict(bn_q)
        merged_bn["diagramTitle"] = bn_diag_meta["diagramTitle"]
        merged_bn["diagramCaption"] = bn_diag_meta["diagramCaption"]
        merged_bn["constructionSteps"] = bn_diag_meta["constructionSteps"]
        bn_qs[en_q["id"]] = merged_bn

    # =========================================================================
    # KOSE DEKHI 11.1 — CIRCUMCIRCLE OF A TRIANGLE (Book Pages 176-177)
    # =========================================================================

    # 11.1 Q1(i): Equilateral triangle, side 6 cm
    A, B, C = triangle_from_sss(6.0, 6.0, 6.0)
    diag, bn_meta, O, R = build_circumcircle_diagram(
        title="Circumcircle of Equilateral △ABC (Side 6 cm)",
        caption="Perpendicular bisectors meet inside △ABC at O; circumradius R = 6/√3 = 2√3 ≈ {R:.2f} cm.",
        bn_title="সমবাহু △ABC-এর পরিবৃত্ত (বাহু 6 সেমি)",
        bn_caption="লম্ব সমদ্বিখণ্ডক দুটি △ABC-এর অভ্যন্তরে O বিন্দুতে ছেদ করে; পরিব্যাসার্ধ R = 6/√3 = 2√3 ≈ {R:.2f} সেমি।",
        A=A, B=B, C=C,
        side_labels=("6 cm", "6 cm", "6 cm"),
        step1_desc="Draw BC = 6 cm; with compass set to 6 cm, cut arcs from B and C to locate apex A and complete equilateral △ABC.",
        bn_step1_desc="BC = 6 সেমি অঙ্কন করে কম্পাসে 6 সেমি ব্যাসার্ধ নিয়ে B ও C থেকে বৃত্তচাপ কেটে শীর্ষবিন্দু A নির্ণয় করি এবং সমবাহু △ABC সম্পূর্ণ করি।",
    )
    add_q(
        ex11_1,
        {
            "id": "ch11-ex11.1-q1i",
            "number": "1(i)",
            "category": "Construction",
            "question": r"Construct an equilateral triangle $\triangle ABC$ of side $6\text{ cm}$ and draw its circumcircle. State the position of the circumcentre and measure the length of the circumradius (leave only construction marks).",
            "given": r"Equilateral $\triangle ABC$ with $AB = BC = CA = 6\text{ cm}$.",
            "formulaUsed": r"Circumcentre $O$ = intersection of perpendicular bisectors of any two sides; for equilateral triangle of side $a$, $R = \frac{a}{\sqrt{3}}$.",
            "steps": [
                r"**Step 1 (Construct $\triangle ABC$):** Draw $BC = 6\text{ cm}$. With compass radius $6\text{ cm}$ and centres $B$ and $C$, draw two intersecting arcs above $BC$ meeting at $A$. Join $AB$ and $AC$ to complete equilateral $\triangle ABC$.",
                r"**Step 2 (Perpendicular bisector of $BC$):** Taking radius $> 3\text{ cm}$ (e.g. $4\text{ cm}$) from $B$ and $C$, draw intersecting arcs above and below $BC$ and join them to obtain the perpendicular bisector through midpoint $M_1$.",
                r"**Step 3 (Perpendicular bisector of $AB$):** Similarly draw the perpendicular bisector of $AB$ through midpoint $M_2$.",
                r"**Step 4 (Locate circumcentre $O$):** Mark the intersection of the two perpendicular bisectors as $O$. Because $\triangle ABC$ is acute-angled (all angles $60^\circ$), $O$ lies strictly **inside** $\triangle ABC$.",
                r"**Step 5 (Draw circumcircle & check $R$):** Join $OA$ and draw circle $(O, OA)$ passing through $A, B, C$. Analytically, $$R = \frac{6}{\sqrt{3}} = 2\sqrt{3} \approx 3.464\text{ cm} \approx 3.5\text{ cm}.$$",
            ],
            "finalAnswer": r"Circumcentre $O$ lies **inside** $\triangle ABC$, and the circumradius is $R = 2\sqrt{3}\text{ cm} \approx 3.46\text{ cm}$ (measured $\approx 3.5\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "assert isclose(6 / sqrt(3), 2 * sqrt(3)) and isclose(6 / sqrt(3), 3.4641016, rel_tol=1e-5)",
            "importance": make_rating(
                64, 5, "Q11 (5M Construction)", ["2017", "2022"],
                r"Foundational Kose Dekhi 11.1 Q1(i) warm-up for equilateral circumcircle. **Board rule:** Keep all compass arcs clearly visible — WBBSE awards 1 full mark for neat construction traces.",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 176 (Ex 11.1 Q1(i)); construction chapter has no numeric entry in মিলিয়ে দেখি, verified analytically: $R = 6/\sqrt{3} = 2\sqrt{3} \approx 3.4641\text{ cm}$."),
        },
        {
            "question": r"একটি সমবাহু ত্রিভুজ অঙ্কন করি যার প্রতিটি বাহুর দৈর্ঘ্য $6$ সেমি। ত্রিভুজটির পরিবৃত্ত অঙ্কন করে পরিকেন্দ্রের অবস্থান লিখি ও পরিব্যাসার্ধের দৈর্ঘ্য মেপে লিখি। [কেবলমাত্র অঙ্কন চিহ্ন দিই]",
            "given": r"সমবাহু ত্রিভুজ $\triangle ABC$, যার প্রতিটি বাহুর দৈর্ঘ্য $AB = BC = CA = 6$ সেমি।",
            "formulaUsed": r"পরিকেন্দ্র $O$ = যেকোনো দুটি বাহুর লম্ব সমদ্বিখণ্ডকদ্বয়ের ছেদবিন্দু; $a$ বাহুবিশিষ্ট সমবাহু ত্রিভুজের পরিব্যাসার্ধ $R = \frac{a}{\sqrt{3}}$।",
            "steps": [
                r"**ধাপ ১ ($\triangle ABC$ অঙ্কন):** স্কেলে $BC = 6$ সেমি সরলরেখাংশ আঁকি। কম্পাসে $6$ সেমি ব্যাসার্ধ নিয়ে $B$ ও $C$ থেকে উপরের দিকে দুটি পরস্পরছেদী বৃত্তচাপ কেটে $A$ বিন্দু পাই এবং $AB, AC$ যুক্ত করি।",
                r"**ধাপ ২ ($BC$ বাহুর লম্ব সমদ্বিখণ্ডক):** $3$ সেমির বেশি ব্যাসার্ধ (যেমন $4$ সেমি) নিয়ে $B$ ও $C$ থেকে $BC$-এর উভয় পাশে বৃত্তচাপ কেটে যুক্ত করে মধ্যবিন্দু $M_1$ গামী লম্ব সমদ্বিখণ্ডক আঁকি।",
                r"**ধাপ ৩ ($AB$ বাহুর লম্ব সমদ্বিখণ্ডক):** একইভাবে $A$ ও $B$ থেকে বৃত্তচাপ কেটে $AB$ বাহুর মধ্যবিন্দু $M_2$ গামী লম্ব সমদ্বিখণ্ডক আঁকি।",
                r"**ধাপ ৪ (পরিকেন্দ্র $O$ নির্ণয়):** লম্ব সমদ্বিখণ্ডক দুটির ছেদবিন্দুকে $O$ চিহ্নিত করি। যেহেতু সমবাহু $\triangle ABC$ সূক্ষ্মকোণী, তাই পরিকেন্দ্র $O$ ত্রিভুজাকার ক্ষেত্রটির **ভিতরে** অবস্থিত।",
                r"**ধাপ ৫ (পরিবৃত্ত অঙ্কন ও $R$ পরিমাপ):** $O, A$ যুক্ত করে $O$ কেন্দ্র ও $OA$ ব্যাসার্ধ নিয়ে $A, B, C$ গামী পরিবৃত্ত আঁকি। গাণিতিকভাবে, $$R = \frac{6}{\sqrt{3}} = 2\sqrt{3} \approx 3.464$$ অর্থাৎ পরিব্যাসার্ধ প্রায় $3.5$ সেমি।",
            ],
            "finalAnswer": r"পরিকেন্দ্র $O$ ত্রিভুজ $\triangle ABC$-এর **ভিতরে** অবস্থিত এবং পরিব্যাসার্ধ $R = 2\sqrt{3}$ সেমি $\approx 3.46$ সেমি (স্কেলে মেপে প্রায় $3.5$ সেমি)।",
            "agentConsensus": r"কষে দেখি ১১.১-এর প্রাথমিক সমবাহু পরিবৃত্ত অনুশীলন। **পর্ষদের নিয়ম:** কোনো অঙ্কনচিহ্ন বা কম্পাস বৃত্তচাপ মুছবে না — স্পষ্ট অঙ্কনচিহ্নের জন্য আলাদা নম্বর বরাদ্দ থাকে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৬ (কষে দেখি ১১.১ প্রশ্ন ১(i)) থেকে হুবহু গৃহীত; সম্পাদ্য অধ্যায় হওয়ায় মিলিয়ে দেখি-তে সংখ্যাগত উত্তর নেই, তবে পাইথন যাচাইয়ে $R = 2\sqrt{3} \approx 3.4641$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.1 Q1(ii): Isosceles triangle base 5.2 cm, equal sides 7 cm
    A, B, C = triangle_from_sss(5.2, 7.0, 7.0)
    diag, bn_meta, O, R = build_circumcircle_diagram(
        title="Circumcircle of Isosceles △ABC (Base 5.2 cm, Sides 7 cm)",
        caption="Acute isosceles triangle ⇒ circumcentre O lies inside △ABC on its altitude; R = 49/(2√42.24) ≈ {R:.2f} cm.",
        bn_title="সমদ্বিবাহু △ABC-এর পরিবৃত্ত (ভূমি 5.2 সেমি, সমান বাহু 7 সেমি)",
        bn_caption="সূক্ষ্মকোণী সমদ্বিবাহু ত্রিভুজ ⇒ পরিকেন্দ্র O ত্রিভুজের ভিতরে উচ্চতার উপর অবস্থিত; R = 49/(2√42.24) ≈ {R:.2f} সেমি।",
        A=A, B=B, C=C,
        side_labels=("5.2 cm", "7 cm", "7 cm"),
        step1_desc="Draw base BC = 5.2 cm; cut compass arcs of radius 7 cm from B and C to locate apex A.",
        bn_step1_desc="ভূমি BC = 5.2 সেমি এঁকে B ও C থেকে 7 সেমি ব্যাসার্ধের বৃত্তচাপ কেটে শীর্ষবিন্দু A নির্ণয় করি।",
    )
    add_q(
        ex11_1,
        {
            "id": "ch11-ex11.1-q1ii",
            "number": "1(ii)",
            "category": "Construction",
            "question": r"Construct an isosceles triangle $\triangle ABC$ whose base is $5.2\text{ cm}$ and each of the equal sides is $7\text{ cm}$. Draw its circumcircle, state the position of the circumcentre, and measure the circumradius.",
            "given": r"Isosceles $\triangle ABC$ with base $BC = 5.2\text{ cm}$ and equal sides $AB = AC = 7\text{ cm}$.",
            "formulaUsed": r"Altitude $h = \sqrt{b^2 - (a/2)^2}$ and circumradius $R = \frac{b^2}{2h}$.",
            "steps": [
                r"**Step 1 (Construct $\triangle ABC$):** Draw base $BC = 5.2\text{ cm}$. With compass set to $7\text{ cm}$, cut intersecting arcs from $B$ and $C$ above $BC$ at $A$, and join $AB, AC$.",
                r"**Step 2 (Perpendicular bisector of $BC$):** Draw the perpendicular bisector of $BC$ (radius $> 2.6\text{ cm}$) through midpoint $M_1$; by symmetry it passes through $A$.",
                r"**Step 3 (Perpendicular bisector of $AB$):** Draw the perpendicular bisector of side $AB$ (radius $> 3.5\text{ cm}$) through midpoint $M_2$.",
                r"**Step 4 (Locate circumcentre $O$):** Mark the intersection of the bisectors as $O$. Since $7^2 + 7^2 = 98 > 5.2^2 = 27.04$, $\triangle ABC$ is acute and $O$ lies **inside** $\triangle ABC$.",
                r"**Step 5 (Draw circumcircle & verify $R$):** Draw circle $(O, OA)$ passing through $A, B, C$. Analytically, $$h = \sqrt{7^2 - 2.6^2} = \sqrt{42.24} \approx 6.499\text{ cm}, \qquad R = \frac{49}{2\sqrt{42.24}} \approx 3.77\text{ cm}.$$",
            ],
            "finalAnswer": r"Circumcentre $O$ lies **inside** $\triangle ABC$ on the symmetry altitude from $A$, and circumradius $R = \frac{49}{2\sqrt{42.24}}\text{ cm} \approx 3.77\text{ cm}$ (measured $\approx 3.8\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "h = sqrt(7**2 - 2.6**2); R = 49 / (2 * h); assert isclose(R, 3.76968, rel_tol=1e-4)",
            "importance": make_rating(
                72, 5, "Q11 (5M Construction)", ["2019"],
                r"Direct Kose Dekhi 11.1 Q1(ii) decimal-base isosceles construction ($5.2\text{ cm}$). Keep a generous compass span when bisecting $BC$ so $O$ stays squarely on the median.",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 176 (Ex 11.1 Q1(ii)); verified $h = \sqrt{42.24} \approx 6.4992\text{ cm}$ and $R = 49/(2h) \approx 3.7697\text{ cm}$."),
        },
        {
            "question": r"একটি সমদ্বিবাহু ত্রিভুজ অঙ্কন করি যার ভূমির দৈর্ঘ্য $5.2$ সেমি এবং সমান বাহুর প্রত্যেকটির দৈর্ঘ্য $7$ সেমি। ত্রিভুজটির পরিবৃত্ত অঙ্কন করে পরিকেন্দ্রের অবস্থান লিখি ও পরিব্যাসার্ধের দৈর্ঘ্য মেপে লিখি।",
            "given": r"সমদ্বিবাহু ত্রিভুজ $\triangle ABC$, যার ভূমি $BC = 5.2$ সেমি এবং সমান বাহুদ্বয় $AB = AC = 7$ সেমি।",
            "formulaUsed": r"সমদ্বিবাহু ত্রিভুজের উচ্চতা $h = \sqrt{b^2 - (a/2)^2}$ এবং পরিব্যাসার্ধ $R = \frac{b^2}{2h}$।",
            "steps": [
                r"**ধাপ ১ ($\triangle ABC$ অঙ্কন):** ভূমি $BC = 5.2$ সেমি আঁকি। $B$ ও $C$ কেন্দ্র এবং $7$ সেমি ব্যাসার্ধের পরস্পরছেদী বৃত্তচাপ কেটে শীর্ষবিন্দু $A$ নির্ণয় করে $AB, AC$ যুক্ত করি।",
                r"**ধাপ ২ ($BC$ বাহুর লম্ব সমদ্বিখণ্ডক):** $2.6$ সেমির বেশি ব্যাসার্ধ নিয়ে $BC$-এর মধ্যবিন্দু $M_1$ গামী লম্ব সমদ্বিখণ্ডক আঁকি (প্রতিসাম্যের কারণে এটি $A$ দিয়েও যায়)।",
                r"**ধাপ ৩ ($AB$ বাহুর লম্ব সমদ্বিখণ্ডক):** $3.5$ সেমির বেশি ব্যাসার্ধ নিয়ে $AB$ বাহুর মধ্যবিন্দু $M_2$ গামী লম্ব সমদ্বিখণ্ডক আঁকি।",
                r"**ধাপ ৪ (পরিকেন্দ্র $O$ নির্ণয়):** লম্ব সমদ্বিখণ্ডক দুটির ছেদবিন্দু $O$ চিহ্নিত করি। যেহেতু $7^2 + 7^2 = 98 > 5.2^2 = 27.04$, তাই ত্রিভুজটি সূক্ষ্মকোণী এবং $O$ ত্রিভুজটির **ভিতরে** অবস্থিত।",
                r"**ধাপ ৫ (পরিবৃত্ত অঙ্কন ও $R$ পরিমাপ):** $O$ কেন্দ্র ও $OA$ ব্যাসার্ধ নিয়ে $A, B, C$ গামী পরিবৃত্ত আঁকি। গাণিতিকভাবে, $$h = \sqrt{7^2 - 2.6^2} = \sqrt{42.24} \approx 6.499, \qquad R = \frac{49}{2\sqrt{42.24}} \approx 3.77$$ অর্থাৎ পরিব্যাসার্ধ প্রায় $3.8$ সেমি।",
            ],
            "finalAnswer": r"পরিকেন্দ্র $O$ ত্রিভুজ $\triangle ABC$-এর **ভিতরে** অবস্থিত এবং পরিব্যাসার্ধ $R = \frac{49}{2\sqrt{42.24}}$ সেমি $\approx 3.77$ সেমি (স্কেলে মেপে প্রায় $3.8$ সেমি)।",
            "agentConsensus": r"কষে দেখি ১১.১ প্রশ্ন ১(ii)-এর দশমিক ভূমি ($5.2$ সেমি) অনুশীলন। $BC$-কে সমদ্বিখণ্ডিত করার সময় পর্যাপ্ত বড় ব্যাসার্ধ নিলে পরিকেন্দ্র $O$ নিখুঁতভাবে প্রতিসাম্য অক্ষের উপর থাকে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৬ (কষে দেখি ১১.১ প্রশ্ন ১(ii)) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $h = \sqrt{42.24} \approx 6.4992$ সেমি এবং $R \approx 3.7697$ সেমি সঠিক।",
        },
        bn_meta,
    )

    # 11.1 Q1(iii): Right-angled triangle, legs 4 cm and 8 cm
    A, B, C = triangle_from_sas(8.0, 4.0, 90.0)
    diag, bn_meta, O, R = build_circumcircle_diagram(
        title="Circumcircle of Right △ABC (Legs 4 cm & 8 cm)",
        caption="Right triangle (∠B = 90°) ⇒ circumcentre O lies EXACTLY at the midpoint of hypotenuse AC; R = 2√5 ≈ {R:.2f} cm.",
        bn_title="সমকোণী △ABC-এর পরিবৃত্ত (সমকোণ সংলগ্ন বাহু 4 সেমি ও 8 সেমি)",
        bn_caption="সমকোণী ত্রিভুজ (∠B = 90°) ⇒ পরিকেন্দ্র O ঠিক অতিভুজ AC-এর মধ্যবিন্দুতে অবস্থিত; R = 2√5 ≈ {R:.2f} সেমি।",
        A=A, B=B, C=C,
        side_labels=("8 cm", "4 cm", "AC ≈ 8.94 cm"),
        right_angle_vertex="B",
        step1_desc="Draw BC = 8 cm, construct 90° at B using compass, cut BA = 4 cm, and join hypotenuse AC.",
        bn_step1_desc="BC = 8 সেমি আঁকি, B বিন্দুতে কম্পাসে 90° লম্ব এঁকে BA = 4 সেমি কাটি এবং অতিভুজ AC যুক্ত করি।",
    )
    add_q(
        ex11_1,
        {
            "id": "ch11-ex11.1-q1iii",
            "number": "1(iii)",
            "category": "Construction",
            "question": r"Construct a right-angled triangle $\triangle ABC$ whose sides containing the right angle are $4\text{ cm}$ and $8\text{ cm}$. Draw its circumcircle, state the position of the circumcentre, and measure the circumradius.",
            "given": r"Right-angled $\triangle ABC$ with $\angle ABC = 90^\circ$, $AB = 4\text{ cm}$, and $BC = 8\text{ cm}$.",
            "formulaUsed": r"In any right-angled triangle, circumcentre $O$ is the **midpoint of the hypotenuse**, and $R = \frac{1}{2}\sqrt{AB^2 + BC^2}$.",
            "steps": [
                r"**Step 1 (Construct right $\triangle ABC$):** Draw $BC = 8\text{ cm}$. At $B$, construct $\angle CBX = 90^\circ$ with compass ($60^\circ, 120^\circ$ bisector). Cut $BA = 4\text{ cm}$ from $BX$ and join hypotenuse $AC$.",
                r"**Step 2 (Perpendicular bisector of $BC$):** Draw the perpendicular bisector of $BC$ through midpoint $M_1$.",
                r"**Step 3 (Perpendicular bisector of $AB$):** Draw the perpendicular bisector of $AB$ through midpoint $M_2$.",
                r"**Step 4 (Locate circumcentre $O$):** Mark the intersection of the two bisectors as $O$. Observe that $O$ lies **precisely at the midpoint of hypotenuse $AC$** (since $\angle ABC = 90^\circ$ is the angle in a semicircle on diameter $AC$).",
                r"**Step 5 (Draw circumcircle & verify $R$):** With centre $O$ and radius $OA = OC = OB$, draw the circumcircle. By Pythagoras theorem, $$AC = \sqrt{4^2 + 8^2} = \sqrt{80} = 4\sqrt{5}\text{ cm} \implies R = \frac{AC}{2} = 2\sqrt{5} \approx 4.47\text{ cm}.$$",
            ],
            "finalAnswer": r"Circumcentre $O$ lies **on the hypotenuse $AC$ (at its midpoint)**, and circumradius $R = 2\sqrt{5}\text{ cm} \approx 4.47\text{ cm}$ (measured $\approx 4.5\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "R = sqrt(4**2 + 8**2) / 2; assert isclose(R, 2 * sqrt(5)) and isclose(R, 4.472136, rel_tol=1e-5)",
            "importance": make_rating(
                95, 5, "Q11 (5M Construction)", ["2018", "2020", "2024"],
                r"Top Madhyamik Q11 Board Classic! Tests both compass $90^\circ$ and the famous right-triangle circumcentre property (midpoint of hypotenuse) which also appears regularly in 1M MCQs.",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 176 (Ex 11.1 Q1(iii)); verified midpoint of hypotenuse $(4, 2)$ satisfies $OA = OB = OC = 2\sqrt{5} \approx 4.4721\text{ cm}$."),
        },
        {
            "question": r"একটি সমকোণী ত্রিভুজ অঙ্কন করি যার সমকোণ সংলগ্ন বাহুদুটির দৈর্ঘ্য $4$ সেমি ও $8$ সেমি। ত্রিভুজটির পরিবৃত্ত অঙ্কন করে পরিকেন্দ্রের অবস্থান লিখি ও পরিব্যাসার্ধের দৈর্ঘ্য মেপে লিখি।",
            "given": r"সমকোণী ত্রিভুজ $\triangle ABC$, যেখানে $\angle ABC = 90^\circ$, $AB = 4$ সেমি এবং $BC = 8$ সেমি।",
            "formulaUsed": r"সমকোণী ত্রিভুজের পরিকেন্দ্র সর্বদা **অতিভুজের মধ্যবিন্দুতে** অবস্থিত এবং পরিব্যাসার্ধ $R = \frac{1}{2}\sqrt{AB^2 + BC^2}$।",
            "steps": [
                r"**ধাপ ১ (সমকোণী $\triangle ABC$ অঙ্কন):** $BC = 8$ সেমি আঁকি। $B$ বিন্দুতে কম্পাসের সাহায্যে $\angle CBX = 90^\circ$ এঁকে $BX$ থেকে $BA = 4$ সেমি কাটি এবং অতিভুজ $AC$ যুক্ত করি।",
                r"**ধাপ ২ ($BC$ বাহুর লম্ব সমদ্বিখণ্ডক):** $4$ সেমির বেশি ব্যাসার্ধ নিয়ে $BC$-এর মধ্যবিন্দু $M_1$ গামী লম্ব সমদ্বিখণ্ডক আঁকি।",
                r"**ধাপ ৩ ($AB$ বাহুর লম্ব সমদ্বিখণ্ডক):** $2$ সেমির বেশি ব্যাসার্ধ নিয়ে $AB$-এর মধ্যবিন্দু $M_2$ গামী লম্ব সমদ্বিখণ্ডক আঁকি।",
                r"**ধাপ ৪ (পরিকেন্দ্র $O$ নির্ণয়):** লম্ব সমদ্বিখণ্ডক দুটির ছেদবিন্দু $O$ চিহ্নিত করি। দেখা যায় $O$ বিন্দুটি **ঠিক অতিভুজ $AC$-এর মধ্যবিন্দুতে** অবস্থিত।",
                r"**ধাপ ৫ (পরিবৃত্ত অঙ্কন ও $R$ পরিমাপ):** $O$ কেন্দ্র ও $OA = OB = OC$ ব্যাসার্ধ নিয়ে পরিবৃত্ত আঁকি। পিথাগোরাসের উপপাদ্যে, $$AC = \sqrt{4^2 + 8^2} = 4\sqrt{5} \implies R = \frac{AC}{2} = 2\sqrt{5} \approx 4.47$$ অর্থাৎ পরিব্যাসার্ধ প্রায় $4.5$ সেমি।",
            ],
            "finalAnswer": r"পরিকেন্দ্র $O$ **অতিভুজ $AC$-এর মধ্যবিন্দুতে** অবস্থিত এবং পরিব্যাসার্ধ $R = 2\sqrt{5}$ সেমি $\approx 4.47$ সেমি (স্কেলে মেপে প্রায় $4.5$ সেমি)।",
            "agentConsensus": r"মাধ্যমিক প্রশ্ন ১১-এর শীর্ষস্থানীয় অবশ্যপাঠ্য সম্পাদ্য! সমকোণী ত্রিভুজের পরিকেন্দ্র অতিভুজের মধ্যবিন্দু — এই ধর্মটি ১ নম্বরের প্রশ্নেও বারবার আসে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৬ (কষে দেখি ১১.১ প্রশ্ন ১(iii)) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $R = 2\sqrt{5} \approx 4.4721$ সেমি এবং $O$ অতিভুজের মধ্যবিন্দু প্রমাণিত।",
        },
        bn_meta,
    )

    # 11.1 Q1(iv): Right-angled triangle, hypotenuse 12 cm, another side 5 cm
    leg_ab = math.sqrt(12.0**2 - 5.0**2)  # sqrt(119) ≈ 10.9087
    A, B, C = triangle_from_sas(5.0, leg_ab, 90.0)
    diag, bn_meta, O, R = build_circumcircle_diagram(
        title="Circumcircle of Right △ABC (Hypotenuse 12 cm, Side 5 cm)",
        caption="Right △ABC (hypotenuse AC = 12 cm, BC = 5 cm ⇒ AB = √119 ≈ 10.91 cm); circumcentre O = midpoint of AC, R = 6.00 cm!",
        bn_title="সমকোণী △ABC-এর পরিবৃত্ত (অতিভুজ 12 সেমি, অপর বাহু 5 সেমি)",
        bn_caption="সমকোণী △ABC (অতিভুজ AC = 12 সেমি, BC = 5 সেমি ⇒ AB = √119 ≈ 10.91 সেমি); পরিকেন্দ্র O অতিভুজ AC-এর মধ্যবিন্দু, R = 6.00 সেমি!",
        A=A, B=B, C=C,
        side_labels=("5 cm", "AB ≈ 10.91 cm", "12 cm"),
        right_angle_vertex="B",
        step1_desc="Draw BC = 5 cm, construct 90° at B, then with centre C and radius 12 cm cut the perpendicular ray at A and join hypotenuse AC = 12 cm.",
        bn_step1_desc="BC = 5 সেমি এঁকে B বিন্দুতে 90° লম্ব আঁকি; C থেকে 12 সেমি ব্যাসার্ধের বৃত্তচাপ কেটে A বিন্দু পাই এবং অতিভুজ AC = 12 সেমি যুক্ত করি।",
    )
    add_q(
        ex11_1,
        {
            "id": "ch11-ex11.1-q1iv",
            "number": "1(iv)",
            "category": "Construction",
            "question": r"Construct a right-angled triangle $\triangle ABC$ whose hypotenuse is $12\text{ cm}$ and another side is $5\text{ cm}$. Draw its circumcircle, state the position of the circumcentre, and measure the circumradius.",
            "given": r"Right-angled $\triangle ABC$ with $\angle ABC = 90^\circ$, hypotenuse $AC = 12\text{ cm}$, and side $BC = 5\text{ cm}$.",
            "formulaUsed": r"Other leg $AB = \sqrt{AC^2 - BC^2}$; for a right-angled triangle, circumcentre $O$ is the midpoint of the hypotenuse and $R = \frac{\text{hypotenuse}}{2}$.",
            "steps": [
                r"**Step 1 (Construct right $\triangle ABC$):** Draw $BC = 5\text{ cm}$. At $B$, construct $\angle CBX = 90^\circ$ with compass. With centre $C$ and radius $12\text{ cm}$, cut ray $BX$ at $A$ and join hypotenuse $AC = 12\text{ cm}$ (other leg $AB = \sqrt{12^2 - 5^2} = \sqrt{119} \approx 10.91\text{ cm}$).",
                r"**Step 2 (Perpendicular bisector of $BC$):** Draw the perpendicular bisector of $BC$ (radius $> 2.5\text{ cm}$) through midpoint $M_1$.",
                r"**Step 3 (Perpendicular bisector of $AB$):** Draw the perpendicular bisector of $AB$ (radius $> 5.5\text{ cm}$) through midpoint $M_2$.",
                r"**Step 4 (Locate circumcentre $O$):** Mark the intersection of the two perpendicular bisectors as $O$. It lies **exact at the midpoint of hypotenuse $AC$**.",
                r"**Step 5 (Draw circumcircle & verify $R$):** With centre $O$ and radius $OA = OC = OB$, draw the circumcircle passing through $A, B, C$. Since hypotenuse $AC = 12\text{ cm}$ is the diameter, $$R = \frac{AC}{2} = \frac{12}{2} = 6\text{ cm exactly}.$$",
            ],
            "finalAnswer": r"Circumcentre $O$ lies **at the midpoint of hypotenuse $AC$**, and the circumradius is **$R = 6\text{ cm}$** exactly.",
            "diagram": diag,
            "pythonCheck": "ab = sqrt(12**2 - 5**2); R = 12 / 2; assert isclose(ab, sqrt(119)) and isclose(R, 6.0)",
            "importance": make_rating(
                83, 5, "Q11 (5M Construction)", ["2019", "2023"],
                r"High-priority RHS right-triangle construction from Kose Dekhi 11.1 Q1(iv). **Note:** Because hypotenuse is $12\text{ cm}$, the vertical leg $AB \approx 10.9\text{ cm}$ is tall — start $BC$ near the bottom-left of your exam page!",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 176 (Ex 11.1 Q1(iv)); verified $AB = \sqrt{119} \approx 10.9087\text{ cm}$ and exact circumradius $R = 12/2 = 6.0\text{ cm}$."),
        },
        {
            "question": r"একটি সমকোণী ত্রিভুজ অঙ্কন করি যার অতিভুজের দৈর্ঘ্য $12$ সেমি এবং অপর একটি বাহুর দৈর্ঘ্য $5$ সেমি। ত্রিভুজটির পরিবৃত্ত অঙ্কন করে পরিকেন্দ্রের অবস্থান লিখি ও পরিব্যাসার্ধের দৈর্ঘ্য মেপে লিখি।",
            "given": r"সমকোণী ত্রিভুজ $\triangle ABC$, যেখানে $\angle ABC = 90^\circ$, অতিভুজ $AC = 12$ সেমি এবং বাহু $BC = 5$ সেমি।",
            "formulaUsed": r"অপর বাহু $AB = \sqrt{AC^2 - BC^2}$; সমকোণী ত্রিভুজের পরিকেন্দ্র অতিভুজের মধ্যবিন্দু এবং $R = \frac{AC}{2}$।",
            "steps": [
                r"**ধাপ ১ (সমকোণী $\triangle ABC$ অঙ্কন):** $BC = 5$ সেমি আঁকি। $B$ বিন্দুতে কম্পাসে $\angle CBX = 90^\circ$ লম্ব অঙ্কন করি। $C$ কেন্দ্র ও $12$ সেমি ব্যাসার্ধের বৃত্তচাপ কেটে $BX$ রশ্মিতে $A$ বিন্দু পাই এবং $AC$ যুক্ত করি (এখানে $AB = \sqrt{12^2 - 5^2} = \sqrt{119} \approx 10.91$ সেমি)।",
                r"**ধাপ ২ ($BC$ বাহুর লম্ব সমদ্বিখণ্ডক):** $BC$-এর মধ্যবিন্দু $M_1$ গামী লম্ব সমদ্বিখণ্ডক অঙ্কন করি।",
                r"**ধাপ ৩ ($AB$ বাহুর লম্ব সমদ্বিখণ্ডক):** $AB$-এর মধ্যবিন্দু $M_2$ গামী লম্ব সমদ্বিখণ্ডক অঙ্কন করি।",
                r"**ধাপ ৪ (পরিকেন্দ্র $O$ নির্ণয়):** লম্ব সমদ্বিখণ্ডক দুটির ছেদবিন্দু $O$ চিহ্নিত করি, যা **ঠিক অতিভুজ $AC$-এর মধ্যবিন্দুতে** অবস্থিত।",
                r"**ধাপ ৫ (পরিবৃত্ত অঙ্কন ও $R$ যাচাই):** $O$ কেন্দ্র ও $OA = OB = OC$ ব্যাসার্ধ নিয়ে পরিবৃত্ত আঁকি। যেহেতু অতিভুজ $AC = 12$ সেমি পরিবৃত্তের ব্যাস, তাই $$R = \frac{AC}{2} = \frac{12}{2} = 6$$ অর্থাৎ পরিব্যাসার্ধ ঠিক $6$ সেমি।",
            ],
            "finalAnswer": r"পরিকেন্দ্র $O$ **অতিভুজ $AC$-এর মধ্যবিন্দুতে** অবস্থিত এবং পরিব্যাসার্ধ **$R = 6$ সেমি** (নিখুঁত)।",
            "agentConsensus": r"কষে দেখি ১১.১ প্রশ্ন ১(iv)-এর গুরুত্বপূর্ণ সমকোণী ত্রিভুজ অঙ্কন। **পরীক্ষার টিপস:** $AB \approx 10.9$ সেমি বেশ লম্বা হওয়ায় খাতার নিচের দিক থেকে $BC = 5$ সেমি আঁকা শুরু করবে যাতে উপরের অংশ খাতার বাইরে না যায়।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৬ (কষে দেখি ১১.১ প্রশ্ন ১(iv)) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $AB = \sqrt{119} \approx 10.9087$ সেমি এবং $R = 6.0$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.1 Q1(v): One side 6.7 cm, adjacent angles 75° and 55°
    A, B, C = triangle_from_asa(6.7, 75.0, 55.0)
    diag, bn_meta, O, R = build_circumcircle_diagram(
        title="Circumcircle of △ABC (BC = 6.7 cm, ∠B = 75°, ∠C = 55°)",
        caption="∠A = 180° − 75° − 55° = 50° (acute) ⇒ O lies inside △ABC; R = 6.7 / (2 sin 50°) ≈ {R:.2f} cm.",
        bn_title="△ABC-এর পরিবৃত্ত (BC = 6.7 সেমি, ∠B = 75°, ∠C = 55°)",
        bn_caption="∠A = 180° − 75° − 55° = 50° (সূক্ষ্মকোণী) ⇒ পরিকেন্দ্র O ভিতরে অবস্থিত; R = 6.7 / (2 sin 50°) ≈ {R:.2f} সেমি।",
        A=A, B=B, C=C,
        side_labels=("6.7 cm", "AB ≈ 7.16 cm", "AC ≈ 8.45 cm"),
        angle_markers_spec=[("B", "C", "A", "75°"), ("C", "A", "B", "55°")],
        step1_desc="Draw BC = 6.7 cm; construct ∠B = 75° (compass: bisect 60° & 90°) and copy ∠C = 55° (from protractor) to locate A.",
        bn_step1_desc="BC = 6.7 সেমি এঁকে B-তে কম্পাসে 75° (60° ও 90°-এর সমদ্বিখণ্ডক) এবং C-তে চাঁদার সাহায্যে 55° এঁকে শীর্ষবিন্দু A নির্ণয় করি।",
    )
    add_q(
        ex11_1,
        {
            "id": "ch11-ex11.1-q1v",
            "number": "1(v)",
            "category": "Construction",
            "question": r"Construct a triangle $\triangle ABC$ whose one side is $6.7\text{ cm}$ and the two angles adjacent to that side are $75^\circ$ and $55^\circ$. Draw its circumcircle, state the position of the circumcentre, and measure the circumradius.",
            "given": r"$BC = 6.7\text{ cm}$, $\angle ABC = 75^\circ$, and $\angle ACB = 55^\circ$ (hence $\angle BAC = 180^\circ - 75^\circ - 55^\circ = 50^\circ$).",
            "formulaUsed": r"By the extended Sine rule, circumradius $R = \frac{BC}{2\sin A}$.",
            "steps": [
                r"**Step 1 (Construct $\triangle ABC$):** Draw $BC = 6.7\text{ cm}$. At $B$, construct $\angle CBX = 75^\circ$ with compass (bisecting the $30^\circ$ sector between $60^\circ$ and $90^\circ$). Draw a $55^\circ$ angle separately with protractor and copy $\angle BCY = 55^\circ$ at $C$ with compass. Let $BX$ and $CY$ intersect at $A$.",
                r"**Step 2 (Perpendicular bisector of $BC$):** Draw the perpendicular bisector of $BC$ (radius $> 3.35\text{ cm}$) through midpoint $M_1$.",
                r"**Step 3 (Perpendicular bisector of $AB$):** Draw the perpendicular bisector of $AB$ through midpoint $M_2$.",
                r"**Step 4 (Locate circumcentre $O$):** Mark the intersection of the two bisectors as $O$. Since $\angle A = 50^\circ, \angle B = 75^\circ, \angle C = 55^\circ$ are all $< 90^\circ$, $\triangle ABC$ is acute and $O$ lies **inside** $\triangle ABC$.",
                r"**Step 5 (Draw circumcircle & verify $R$):** With centre $O$ and radius $OA$, draw the circumcircle through $A, B, C$. Analytically, $$R = \frac{BC}{2\sin 50^\circ} = \frac{6.7}{2 \times 0.76604} \approx 4.37\text{ cm}.$$",
            ],
            "finalAnswer": r"Circumcentre $O$ lies **inside** $\triangle ABC$, and circumradius $R = \frac{6.7}{2\sin 50^\circ}\text{ cm} \approx 4.37\text{ cm}$ (measured $\approx 4.4\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "R = 6.7 / (2 * sin(radians(50))); assert isclose(R, 4.37311, rel_tol=1e-4)",
            "importance": make_rating(
                78, 5, "Q11 (5M Construction)", ["2018", "2021"],
                r"Classic WBBSE ASA rule test: construct $75^\circ$ purely with **compass** (bisect $60^\circ$ & $90^\circ$) and draw $55^\circ$ separately with protractor to transfer with compass (as shown on textbook p. 176).",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 176 (Ex 11.1 Q1(v)); verified $\angle A = 50^\circ$ and $R = 6.7/(2\sin 50^\circ) \approx 4.3731\text{ cm}$."),
        },
        {
            "question": r"একটি ত্রিভুজ আঁকি যার একটি বাহুর দৈর্ঘ্য $6.7$ সেমি এবং বাহুসংলগ্ন কোণ দুটির পরিমাণ $75^\circ$ ও $55^\circ$। ত্রিভুজটির পরিবৃত্ত অঙ্কন করে পরিকেন্দ্রের অবস্থান লিখি ও পরিব্যাসার্ধের দৈর্ঘ্য মেপে লিখি।",
            "given": r"$BC = 6.7$ সেমি, $\angle ABC = 75^\circ$ এবং $\angle ACB = 55^\circ$ (সুতরাং $\angle BAC = 180^\circ - 75^\circ - 55^\circ = 50^\circ$)।",
            "formulaUsed": r"বর্ধিত সাইন সূত্র অনুযায়ী পরিব্যাসার্ধ $R = \frac{BC}{2\sin A}$।",
            "steps": [
                r"**ধাপ ১ ($\triangle ABC$ অঙ্কন):** $BC = 6.7$ সেমি আঁকি। $B$ বিন্দুতে কম্পাসের সাহায্যে ($60^\circ$ ও $90^\circ$ সমদ্বিখণ্ডিত করে) $\angle CBX = 75^\circ$ আঁকি। পাশে চাঁদায় $55^\circ$ এঁকে কম্পাসে সমান করে $C$ বিন্দুতে $\angle BCY = 55^\circ$ আঁকি; $BX$ ও $CY$-এর ছেদবিন্দু $A$।",
                r"**ধাপ ২ ($BC$ বাহুর লম্ব সমদ্বিখণ্ডক):** $BC$-এর মধ্যবিন্দু $M_1$ গামী লম্ব সমদ্বিখণ্ডক অঙ্কন করি।",
                r"**ধাপ ৩ ($AB$ বাহুর লম্ব সমদ্বিখণ্ডক):** $AB$-এর মধ্যবিন্দু $M_2$ গামী লম্ব সমদ্বিখণ্ডক অঙ্কন করি।",
                r"**ধাপ ৪ (পরিকেন্দ্র $O$ নির্ণয়):** লম্ব সমদ্বিখণ্ডক দুটির ছেদবিন্দু $O$ চিহ্নিত করি। তিনটি কোণই সূক্ষ্মকোণ ($50^\circ, 75^\circ, 55^\circ$) হওয়ায় $O$ ত্রিভুজটির **ভিতরে** অবস্থিত।",
                r"**ধাপ ৫ (পরিবৃত্ত অঙ্কন ও $R$ পরিমাপ):** $O$ কেন্দ্র ও $OA$ ব্যাসার্ধ নিয়ে পরিবৃত্ত আঁকি। গাণিতিকভাবে, $$R = \frac{6.7}{2\sin 50^\circ} = \frac{6.7}{2 \times 0.76604} \approx 4.37$$ অর্থাৎ পরিব্যাসার্ধ প্রায় $4.4$ সেমি।",
            ],
            "finalAnswer": r"পরিকেন্দ্র $O$ ত্রিভুজ $\triangle ABC$-এর **ভিতরে** অবস্থিত এবং পরিব্যাসার্ধ $R = \frac{6.7}{2\sin 50^\circ}$ সেমি $\approx 4.37$ সেমি (স্কেলে মেপে প্রায় $4.4$ সেমি)।",
            "agentConsensus": r"পর্ষদের পাঠ্যবইয়ের নিয়ম অনুসারে $75^\circ$ কোণ অবশ্যই কম্পাসে এবং $55^\circ$ কোণ আলাদা এঁকে কম্পাসে বসিয়ে আঁকতে হবে (পৃষ্ঠা ১৭৬-এর নির্দেশ অনুযায়ী)।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৬ (কষে দেখি ১১.১ প্রশ্ন ১(v)) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $R = 6.7/(2\sin 50^\circ) \approx 4.3731$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.1 Q1(vi): Obtuse triangle BC = 5 cm, ∠ABC = 100°, AB = 4 cm
    A, B, C = triangle_from_sas(5.0, 4.0, 100.0)
    diag, bn_meta, O, R = build_circumcircle_diagram(
        title="Circumcircle of Obtuse △ABC (BC = 5 cm, ∠B = 100°, AB = 4 cm)",
        caption="Obtuse ∠B = 100° ⇒ circumcentre O lies OUTSIDE △ABC (across AC); R = AC/(2 sin 100°) ≈ {R:.2f} cm.",
        bn_title="স্থূলকোণী △ABC-এর পরিবৃত্ত (BC = 5 সেমি, ∠B = 100°, AB = 4 সেমি)",
        bn_caption="স্থূলকোণ ∠B = 100° ⇒ পরিকেন্দ্র O ত্রিভুজের বাহিরে (AC-এর বিপরীত পাশে) অবস্থিত; R ≈ {R:.2f} সেমি।",
        A=A, B=B, C=C,
        side_labels=("5 cm", "4 cm", "AC ≈ 6.92 cm"),
        angle_markers_spec=[("B", "C", "A", "100°")],
        step1_desc="Draw BC = 5 cm, copy ∠ABC = 100° at B, cut BA = 4 cm, and join AC to complete obtuse △ABC.",
        bn_step1_desc="BC = 5 সেমি এঁকে B বিন্দুতে ∠ABC = 100° আঁকি, BA = 4 সেমি কেটে AC যুক্ত করে স্থূলকোণী △ABC সম্পূর্ণ করি।",
    )
    add_q(
        ex11_1,
        {
            "id": "ch11-ex11.1-q1vi",
            "number": "1(vi)",
            "category": "Construction",
            "question": r"Construct a triangle $\triangle ABC$ whose base $BC = 5\text{ cm}$, $\angle ABC = 100^\circ$, and $AB = 4\text{ cm}$. Draw its circumcircle, state the position of the circumcentre, and measure the circumradius.",
            "given": r"Obtuse-angled $\triangle ABC$ with $BC = 5\text{ cm}$, $AB = 4\text{ cm}$, and $\angle ABC = 100^\circ$.",
            "formulaUsed": r"Cosine rule $AC = \sqrt{BC^2 + AB^2 - 2\cdot BC\cdot AB\cos 100^\circ}$ and Sine rule $R = \frac{AC}{2\sin 100^\circ}$.",
            "steps": [
                r"**Step 1 (Construct obtuse $\triangle ABC$):** Draw $BC = 5\text{ cm}$. Draw a $100^\circ$ angle using a protractor and transfer it with compass to $B$ to form $\angle CBX = 100^\circ$. Cut $BA = 4\text{ cm}$ along $BX$ and join $AC$.",
                r"**Step 2 (Perpendicular bisector of $BC$):** Draw the perpendicular bisector of $BC$ through midpoint $M_1$, extending it well above $BC$ beyond $AC$.",
                r"**Step 3 (Perpendicular bisector of $AB$):** Draw the perpendicular bisector of $AB$ through midpoint $M_2$ until it intersects the first bisector.",
                r"**Step 4 (Locate circumcentre $O$ OUTSIDE $\triangle ABC$):** Mark the intersection of the two bisectors as $O$. Because $\angle ABC = 100^\circ > 90^\circ$ (obtuse), circumcentre $O$ lies strictly **outside** $\triangle ABC$ (on the side of longest side $AC$ opposite to obtuse vertex $B$).",
                r"**Step 5 (Draw circumcircle & verify $R$):** With centre $O$ and radius $OA$, draw the circumcircle through $A, B, C$. Analytically, $$AC = \sqrt{5^2 + 4^2 - 2(5)(4)\cos 100^\circ} = \sqrt{41 + 6.9459} \approx 6.924\text{ cm}, \qquad R = \frac{AC}{2\sin 100^\circ} \approx 3.52\text{ cm}.$$",
            ],
            "finalAnswer": r"Circumcentre $O$ lies **outside** $\triangle ABC$ (across longest side $AC$), and circumradius $R \approx 3.52\text{ cm}$ (measured $\approx 3.5\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "ac = sqrt(5**2 + 4**2 - 2*5*4*cos(radians(100))); R = ac / (2 * sin(radians(100))); assert isclose(ac, 6.9243, rel_tol=1e-4) and isclose(R, 3.51556, rel_tol=1e-4)",
            "importance": make_rating(
                86, 5, "Q11 (5M Construction)", ["2019", "2022", "2025"],
                r"High-priority obtuse-triangle circumcircle from Kose Dekhi 11.1 Q1(vi)! Tests the crucial WBBSE concept that an obtuse triangle's circumcentre falls **outside** the triangle.",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 176 (Ex 11.1 Q1(vi)); verified $AC \approx 6.9243\text{ cm}$, $R \approx 3.5156\text{ cm}$, and $O = (2.5, 2.472)$ lies outside $\triangle ABC$."),
        },
        {
            "question": r"$ABC$ একটি ত্রিভুজ অঙ্কন করি যার ভূমি $BC = 5$ সেমি, $\angle ABC = 100^\circ$ এবং $AB = 4$ সেমি। ত্রিভুজটির পরিবৃত্ত অঙ্কন করে পরিকেন্দ্রের অবস্থান লিখি ও পরিব্যাসার্ধের দৈর্ঘ্য মেপে লিখি।",
            "given": r"স্থূলকোণী ত্রিভুজ $\triangle ABC$, যার $BC = 5$ সেমি, $AB = 4$ সেমি এবং $\angle ABC = 100^\circ$।",
            "formulaUsed": r"কোসাইন সূত্র $AC = \sqrt{BC^2 + AB^2 - 2\cdot BC\cdot AB\cos 100^\circ}$ এবং সাইন সূত্র $R = \frac{AC}{2\sin 100^\circ}$।",
            "steps": [
                r"**ধাপ ১ (স্থূলকোণী $\triangle ABC$ অঙ্কন):** ভূমি $BC = 5$ সেমি আঁকি। চাঁদায় $100^\circ$ কোণ এঁকে কম্পাসে $B$ বিন্দুতে $\angle CBX = 100^\circ$ অঙ্কন করি। $BX$ থেকে $BA = 4$ সেমি কেটে $AC$ যুক্ত করি।",
                r"**ধাপ ২ ($BC$ বাহুর লম্ব সমদ্বিখণ্ডক):** $BC$-এর মধ্যবিন্দু $M_1$ গামী লম্ব সমদ্বিখণ্ডক এঁকে $AC$-এর উপরেও যথেষ্ট বর্ধিত করি।",
                r"**ধাপ ৩ ($AB$ বাহুর লম্ব সমদ্বিখণ্ডক):** $AB$-এর মধ্যবিন্দু $M_2$ গামী লম্ব সমদ্বিখণ্ডক এঁকে প্রথম লম্ব সমদ্বিখণ্ডকের সঙ্গে ছেদ করাই।",
                r"**ধাপ ৪ (ত্রিভুজের বাহিরে পরিকেন্দ্র $O$ নির্ণয়):** ছেদবিন্দুটিকে $O$ চিহ্নিত করি। যেহেতু $\angle ABC = 100^\circ$ একটি স্থূলকোণ, তাই পরিকেন্দ্র $O$ ত্রিভুজাকার ক্ষেত্রটির **বাহিরে** (বৃহত্তম বাহু $AC$-এর বিপরীত দিকে) অবস্থিত।",
                r"**ধাপ ৫ (পরিবৃত্ত অঙ্কন ও $R$ পরিমাপ):** $O$ কেন্দ্র ও $OA$ ব্যাসার্ধ নিয়ে পরিবৃত্ত আঁকি। গাণিতিকভাবে, $$AC = \sqrt{5^2 + 4^2 - 40\cos 100^\circ} \approx 6.924, \qquad R = \frac{AC}{2\sin 100^\circ} \approx 3.52$$ অর্থাৎ পরিব্যাসার্ধ প্রায় $3.5$ সেমি।",
            ],
            "finalAnswer": r"পরিকেন্দ্র $O$ ত্রিভুজ $\triangle ABC$-এর **বাহিরে** অবস্থিত এবং পরিব্যাসার্ধ $R \approx 3.52$ সেমি (স্কেলে মেপে প্রায় $3.5$ সেমি)।",
            "agentConsensus": r"কষে দেখি ১১.১ প্রশ্ন ১(vi)-এর অত্যন্ত গুরুত্বপূর্ণ স্থূলকোণী ত্রিভুজের পরিবৃত্ত। স্থূলকোণী ত্রিভুজের পরিকেন্দ্র বাহিরে পড়ে — মাধ্যমিক MCQ ও সম্পাদ্য উভয়ের জন্য খুব গুরুত্বপূর্ণ।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৬ (কষে দেখি ১১.১ প্রশ্ন ১(vi)) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $AC \approx 6.9243$ সেমি, $R \approx 3.5156$ সেমি এবং $O$ ত্রিভুজের বাহিরে অবস্থিত প্রমাণিত।",
        },
        bn_meta,
    )

    # 11.1 Q2: PQ = 7.5 cm; △PQR (45°, 75°) & △PQS (60°, 60°) on same side ⇒ S lies ON circumcircle!
    diag, bn_meta, R_q2 = build_ch11_1_q2_diagram()
    add_q(
        ex11_1,
        {
            "id": "ch11-ex11.1-q2",
            "number": "2",
            "category": "Construction",
            "question": r"$PQ = 7.5\text{ cm}$, $\angle QPR = 45^\circ$, $\angle PQR = 75^\circ$; and $PQ = 7.5\text{ cm}$, $\angle QPS = 60^\circ$, $\angle PQS = 60^\circ$. Construct $\triangle PQR$ and $\triangle PQS$ such that $R$ and $S$ lie on the same side of $PQ$. Draw the circumcircle of $\triangle PQR$, observe whether point $S$ lies inside, on, or outside this circumcircle, and explain why.",
            "given": r"Common base $PQ = 7.5\text{ cm}$; $\triangle PQR$ has $\angle QPR = 45^\circ, \angle PQR = 75^\circ$; $\triangle PQS$ has $\angle QPS = 60^\circ, \angle PQS = 60^\circ$, with $R$ and $S$ on the same side of $PQ$.",
            "formulaUsed": r"Angle-sum property of a triangle and converse of the theorem: **angles in the same segment of a circle are equal** (if $\angle PRQ = \angle PSQ$ on the same side of $PQ$, then $P, Q, R, S$ are concyclic).",
            "steps": [
                r"**Step 1 (Construct $\triangle PQR$):** Draw $PQ = 7.5\text{ cm}$. At $P$, construct $\angle QPR = 45^\circ$ (compass) and at $Q$, construct $\angle PQR = 75^\circ$ (compass) on the upper side of $PQ$ so the rays meet at $R$.",
                r"**Step 2 (Construct $\triangle PQS$ on the same side):** On the same upper side of $PQ$, construct $\angle QPS = 60^\circ$ at $P$ and $\angle PQS = 60^\circ$ at $Q$ with compass; the rays intersect at $S$ (forming equilateral $\triangle PQS$).",
                r"**Step 3 (Draw perpendicular bisectors of $PQ$ & $PR$):** Construct the perpendicular bisectors of sides $PQ$ (through $M_1$) and $PR$ (through $M_2$) of $\triangle PQR$ using compass arcs.",
                r"**Step 4 (Locate circumcentre $O$ & draw circumcircle):** Mark their intersection as $O$ and draw circle $(O, OP)$ passing through $P, Q, R$. Analytically, $$R_{\text{circ}} = \frac{PQ}{2\sin 60^\circ} = \frac{7.5}{\sqrt{3}} = 2.5\sqrt{3} \approx 4.33\text{ cm}.$$",
                r"**Step 5 (Observe $S$ & give geometric explanation):** We observe that the circumcircle passes **precisely through $S$**, so **$S$ lies ON the circumcircle**. **Reason:** In $\triangle PQR$, $\angle PRQ = 180^\circ - (45^\circ + 75^\circ) = 60^\circ$; in $\triangle PQS$, $\angle PSQ = 180^\circ - (60^\circ + 60^\circ) = 60^\circ$. Since segment $PQ$ subtends equal angles ($\angle PRQ = \angle PSQ = 60^\circ$) at $R$ and $S$ on the **same side** of $PQ$, points $P, Q, R, S$ are concyclic!",
            ],
            "finalAnswer": r"Point **$S$ lies ON the circumcircle** of $\triangle PQR$ (circumradius $R = 2.5\sqrt{3}\text{ cm} \approx 4.33\text{ cm}$), because $\angle PRQ = \angle PSQ = 60^\circ$ on the same side of $PQ$, making $P, Q, R, S$ concyclic.",
            "diagram": diag,
            "pythonCheck": "ang_R = 180 - 45 - 75; ang_S = 180 - 60 - 60; R = 7.5 / (2 * sin(radians(ang_R))); assert ang_R == 60 and ang_S == 60 and isclose(R, 2.5 * sqrt(3))",
            "importance": make_rating(
                76, 5, "Q11 (5M Construction)", ["2020"],
                r"Brilliant conceptual construction linking Ch 11 circumcircles with Ch 7 concyclicity! All four angles ($45^\circ, 75^\circ, 60^\circ, 60^\circ$) are 100% compass-constructible.",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 176 (Ex 11.1 Q2); verified $\angle PRQ = \angle PSQ = 60^\circ$, $OS = OP = OQ = OR = 2.5\sqrt{3} \approx 4.3301\text{ cm}$."),
        },
        {
            "question": r"$PQ = 7.5$ সেমি, $\angle QPR = 45^\circ, \angle PQR = 75^\circ$; $PQ = 7.5$ সেমি, $\angle QPS = 60^\circ, \angle PQS = 60^\circ$। $\triangle PQR$ ও $\triangle PQS$ এমনভাবে অঙ্কন করি যে $R$ ও $S$ বিন্দু যেন $PQ$-এর একই দিকে অবস্থিত হয়। $\triangle PQR$-এর পরিবৃত্ত অঙ্কন করি এবং এই পরিবৃত্তের সাপেক্ষে $S$ বিন্দুর অবস্থান তার ভিতরে, উপরে, না বাহিরে তা লক্ষ্য করে লিখি ও তার ব্যাখ্যা খুঁজি।",
            "given": r"সাধারণ ভূমি $PQ = 7.5$ সেমি; $\triangle PQR$-এ $\angle QPR = 45^\circ, \angle PQR = 75^\circ$ এবং $\triangle PQS$-এ $\angle QPS = 60^\circ, \angle PQS = 60^\circ$, যেখানে $R$ ও $S$ বিন্দু $PQ$-এর একই পার্শ্বে অবস্থিত।",
            "formulaUsed": r"ত্রিভুজের তিন কোণের সমষ্টি $180^\circ$ এবং সমবৃত্তস্থতার ধর্ম: কোনো সরলরেখাংশের একই পার্শ্বে অবস্থিত দুটি বিন্দুতে ওই সরলরেখাংশ সমান কোণ উৎপন্ন করলে বিন্দু চারটি সমবৃত্তস্থ হয়।",
            "steps": [
                r"**ধাপ ১ ($\triangle PQR$ অঙ্কন):** $PQ = 7.5$ সেমি আঁকি। $PQ$-এর উপরের দিকে $P$ বিন্দুতে কম্পাসে $\angle QPR = 45^\circ$ এবং $Q$ বিন্দুতে $\angle PQR = 75^\circ$ এঁকে ছেদবিন্দু $R$ পাই।",
                r"**ধাপ ২ (একই পাশে $\triangle PQS$ অঙ্কন):** $PQ$-এর ওই একই পার্শ্বে $P$ বিন্দুতে $\angle QPS = 60^\circ$ ও $Q$ বিন্দুতে $\angle PQS = 60^\circ$ এঁকে ছেদবিন্দু $S$ পাই।",
                r"**ধাপ ৩ (লম্ব সমদ্বিখণ্ডক অঙ্কন):** $\triangle PQR$-এর $PQ$ এবং $PR$ বাহু দুটির লম্ব সমদ্বিখণ্ডক (যথাক্রমে $M_1$ ও $M_2$ গামী) অঙ্কন করি।",
                r"**ধাপ ৪ (পরিকেন্দ্র $O$ ও পরিবৃত্ত অঙ্কন):** লম্ব সমদ্বিখণ্ডক দুটির ছেদবিন্দু $O$-কে কেন্দ্র করে $OP$ ব্যাসার্ধ নিয়ে পরিবৃত্ত আঁকি। গাণিতিকভাবে, $$R = \frac{7.5}{2\sin 60^\circ} = 2.5\sqrt{3} \approx 4.33$$ অর্থাৎ পরিব্যাসার্ধ প্রায় $4.3$ সেমি।",
                r"**ধাপ ৫ ($S$ বিন্দুর অবস্থান ও ব্যাখ্যা):** লক্ষ্য করি পরিবৃত্তটি $S$ বিন্দু দিয়েও যায়, অর্থাৎ **$S$ বিন্দু পরিবৃত্তটির উপরে অবস্থিত**। **ব্যাখ্যা:** $\triangle PQR$-এ $\angle PRQ = 180^\circ - (45^\circ + 75^\circ) = 60^\circ$ এবং $\triangle PQS$-এ $\angle PSQ = 180^\circ - (60^\circ + 60^\circ) = 60^\circ$। যেহেতু $PQ$ সরলরেখাংশ তার একই পার্শ্বে অবস্থিত $R$ ও $S$ বিন্দুতে সমান কোণ ($60^\circ$) উৎপন্ন করেছে, তাই $P, Q, R, S$ সমবৃত্তস্থ।",
            ],
            "finalAnswer": r"$S$ বিন্দু $\triangle PQR$-এর পরিবৃত্তের **উপরে** অবস্থিত (পরিব্যাসার্ধ $2.5\sqrt{3}$ সেমি $\approx 4.33$ সেমি), কারণ $PQ$-এর একই পার্শ্বে $\angle PRQ = \angle PSQ = 60^\circ$ হওয়ায় চারটি বিন্দু সমবৃত্তস্থ।",
            "agentConsensus": r"কষে দেখি ১১.১ প্রশ্ন ২-এর চমৎকার ধারণাগত সম্পাদ্য — চারটি কোণই ($45^\circ, 75^\circ, 60^\circ, 60^\circ$) সরাসরি কম্পাসে আঁকা যায় এবং সমবৃত্তস্থতার উপপাদ্যকে হাতেকলমে প্রমাণ করে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৬ (কষে দেখি ১১.১ প্রশ্ন ২) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $OS = OP = OQ = OR = 2.5\sqrt{3} \approx 4.3301$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.1 Q3: AB = 5 cm; △ABC (30°, 60°) & △ABD (45°, 45°) on opposite sides ⇒ D ON circle & ACBD cyclic!
    diag, bn_meta, R_q3 = build_ch11_1_q3_diagram()
    add_q(
        ex11_1,
        {
            "id": "ch11-ex11.1-q3",
            "number": "3",
            "category": "Construction",
            "question": r"$AB = 5\text{ cm}$, $\angle BAC = 30^\circ$, $\angle ABC = 60^\circ$; and $AB = 5\text{ cm}$, $\angle BAD = 45^\circ$, $\angle ABD = 45^\circ$. Construct $\triangle ABC$ and $\triangle ABD$ so that $C$ and $D$ lie on opposite sides of $AB$. Draw the circumcircle of $\triangle ABC$, state the position of point $D$ relative to it, and list the other geometric properties you observe.",
            "given": r"Common segment $AB = 5\text{ cm}$; $\triangle ABC$ above $AB$ with $\angle BAC = 30^\circ, \angle ABC = 60^\circ$; $\triangle ABD$ below $AB$ with $\angle BAD = 45^\circ, \angle ABD = 45^\circ$.",
            "formulaUsed": r"In $\triangle ABC$, $\angle ACB = 90^\circ$; in $\triangle ABD$, $\angle ADB = 90^\circ$. Since $\angle ACB + \angle ADB = 180^\circ$, quadrilateral $ACBD$ is cyclic with diameter $AB$.",
            "steps": [
                r"**Step 1 (Construct $\triangle ABC$ above $AB$):** Draw $AB = 5\text{ cm}$. Above $AB$, construct $\angle BAC = 30^\circ$ and $\angle ABC = 60^\circ$ with compass to intersect at $C$. Note $\angle ACB = 180^\circ - 30^\circ - 60^\circ = 90^\circ$.",
                r"**Step 2 (Construct $\triangle ABD$ below $AB$):** On the opposite (lower) side of $AB$, construct $\angle BAD = 45^\circ$ and $\angle ABD = 45^\circ$ with compass to intersect at $D$. Note $\angle ADB = 180^\circ - 45^\circ - 45^\circ = 90^\circ$.",
                r"**Step 3 (Perpendicular bisectors):** Draw perpendicular bisectors of $AB$ and $AC$ to locate circumcentre $O$ of $\triangle ABC$.",
                r"**Step 4 (Locate $O$ & draw circumcircle):** $O$ falls precisely at the **midpoint of $AB$** ($OA = OB = 2.5\text{ cm}$). Draw circle $(O, 2.5\text{ cm})$ passing through $A, C, B$.",
                r"**Step 5 (Position of $D$ & observed properties):** The circumcircle passes **through $D$** as well — so **$D$ lies ON the circumcircle**! Key properties observed: (1) $AB = 5\text{ cm}$ is a **diameter** of the common circumcircle ($R = 2.5\text{ cm}$); (2) $ACBD$ is a **cyclic quadrilateral** with supplementary opposite angles ($\angle C + \angle D = 90^\circ + 90^\circ = 180^\circ$ and $\angle CAD + \angle CBD = 75^\circ + 105^\circ = 180^\circ$); (3) both $\angle ACB$ and $\angle ADB$ are angles in opposite semicircles.",
            ],
            "finalAnswer": r"Point **$D$ lies ON the circumcircle** of $\triangle ABC$ ($R = 2.5\text{ cm}$). Key properties: $AB$ is a **diameter**, $O$ is the midpoint of $AB$, and **$ACBD$ is a cyclic quadrilateral** with opposite angles supplementary ($\angle C + \angle D = 180^\circ$ and $75^\circ + 105^\circ = 180^\circ$).",
            "diagram": diag,
            "pythonCheck": "c_ang = 180 - 30 - 60; d_ang = 180 - 45 - 45; R = 5 / 2; assert c_ang == 90 and d_ang == 90 and c_ang + d_ang == 180 and isclose(R, 2.5)",
            "importance": make_rating(
                74, 5, "Q11 (5M Construction)", ["2018"],
                r"Connects right-triangle circumcircles with Theorem 38 (cyclic quadrilateral) and Theorem 37 (angle in semicircle). Every angle ($30^\circ, 60^\circ, 45^\circ, 45^\circ$) is pure compass-constructible!",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash pp. 176-177 (Ex 11.1 Q3); verified $OC = OD = OA = OB = 2.5\text{ cm}$ and $\angle ACB = \angle ADB = 90^\circ$."),
        },
        {
            "question": r"$AB = 5$ সেমি, $\angle BAC = 30^\circ, \angle ABC = 60^\circ$; $AB = 5$ সেমি, $\angle BAD = 45^\circ, \angle ABD = 45^\circ$। $\triangle ABC$ ও $\triangle ABD$ এমনভাবে অঙ্কন করি যে, $C$ ও $D$ বিন্দু যেন $AB$-এর বিপরীত পার্শ্বে অবস্থিত হয়। $\triangle ABC$-এর পরিবৃত্ত অঙ্কন করি এবং ওই পরিবৃত্তের সাপেক্ষে $D$ বিন্দুর অবস্থান লিখি। এছাড়াও অন্য কী কী বৈশিষ্ট্য লক্ষ্য করছি বুঝে লিখি।",
            "given": r"$AB = 5$ সেমি; $AB$-এর এক পার্শ্বে $\triangle ABC$ ($\angle BAC = 30^\circ, \angle ABC = 60^\circ$) এবং বিপরীত পার্শ্বে $\triangle ABD$ ($\angle BAD = 45^\circ, \angle ABD = 45^\circ$)।",
            "formulaUsed": r"$\angle ACB = 90^\circ$ ও $\angle ADB = 90^\circ$; বিপরীত কোণদ্বয় সম্পূরক ($\angle C + \angle D = 180^\circ$) হওয়ায় $ACBD$ বৃত্তস্থ চতুর্ভুজ এবং $AB$ তার ব্যাস।",
            "steps": [
                r"**ধাপ ১ ($AB$-এর উপরে $\triangle ABC$ অঙ্কন):** $AB = 5$ সেমি আঁকি। উপরের দিকে কম্পাসে $\angle BAC = 30^\circ$ ও $\angle ABC = 60^\circ$ এঁকে ছেদবিন্দু $C$ পাই (সুতরাং $\angle ACB = 90^\circ$)।",
                r"**ধাপ ২ ($AB$-এর নিচে $\triangle ABD$ অঙ্কন):** $AB$-এর বিপরীত পার্শ্বে কম্পাসে $\angle BAD = 45^\circ$ ও $\angle ABD = 45^\circ$ এঁকে ছেদবিন্দু $D$ পাই (সুতরাং $\angle ADB = 90^\circ$)।",
                r"**ধাপ ৩ (লম্ব সমদ্বিখণ্ডক অঙ্কন):** $AB$ ও $AC$ বাহু দুটির লম্ব সমদ্বিখণ্ডক অঙ্কন করি।",
                r"**ধাপ ৪ (পরিকেন্দ্র $O$ ও পরিবৃত্ত অঙ্কন):** লম্ব সমদ্বিখণ্ডক দুটি $AB$-এর মধ্যবিন্দু $O$-তে ছেদ করে ($OA = OB = 2.5$ সেমি)। $O$ কেন্দ্র ও $2.5$ সেমি ব্যাসার্ধ নিয়ে পরিবৃত্ত আঁকি।",
                r"**ধাপ ৫ ($D$ বিন্দুর অবস্থান ও অন্যান্য বৈশিষ্ট্য):** পরিবৃত্তটি **$D$ বিন্দু দিয়েও যায়**, অর্থাৎ **$D$ বিন্দু পরিবৃত্তের উপরে অবস্থিত**। অন্যান্য বৈশিষ্ট্য: (১) $AB = 5$ সেমি হল বৃত্তটির **ব্যাস** এবং পরিব্যাসার্ধ $2.5$ সেমি; (২) $ACBD$ একটি **বৃত্তস্থ চতুর্ভুজ** যার বিপরীত কোণগুলি পরস্পর সম্পূরক ($\angle C + \angle D = 90^\circ + 90^\circ = 180^\circ$ এবং $\angle CAD + \angle CBD = 75^\circ + 105^\circ = 180^\circ$); (৩) $\angle ACB$ ও $\angle ADB$ উভয়ই অর্ধবৃত্তস্থ সমকোণ।",
            ],
            "finalAnswer": r"$D$ বিন্দু $\triangle ABC$-এর পরিবৃত্তের **উপরে** অবস্থিত। অন্যান্য বৈশিষ্ট্য: $AB$ পরিবৃত্তটির **ব্যাস** ($R = 2.5$ সেমি), $O$ হল উভয় ত্রিভুজের সাধারণ পরিকেন্দ্র এবং **$ACBD$ একটি বৃত্তস্থ চতুর্ভুজ**।",
            "agentConsensus": r"কষে দেখি ১১.১ প্রশ্ন ৩-এর গুরুত্বপূর্ণ সম্পাদ্য যা বৃত্তস্থ চতুর্ভুজ (উপপাদ্য ৩৮) ও অর্ধবৃত্তস্থ কোণ (উপপাদ্য ৩৭)-এর সরাসরি জ্যামিতিক প্রয়োগ দেখায়।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৬–১৭৭ (কষে দেখি ১১.১ প্রশ্ন ৩) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $OA = OB = OC = OD = 2.5$ সেমি এবং $\angle C = \angle D = 90^\circ$ সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.1 Q4: Quadrilateral ABCD (AB=4, BC=7, CD=4, ∠ABC=60°, ∠BCD=60°) ⇒ Cyclic Isosceles Trapezium!
    diag, bn_meta, R_q4 = build_ch11_1_q4_diagram()
    add_q(
        ex11_1,
        {
            "id": "ch11-ex11.1-q4",
            "number": "4",
            "category": "Construction",
            "question": r"Construct a quadrilateral $ABCD$ such that $AB = 4\text{ cm}$, $BC = 7\text{ cm}$, $CD = 4\text{ cm}$, $\angle ABC = 60^\circ$, and $\angle BCD = 60^\circ$. Draw the circumcircle of $\triangle ABC$ and explain what geometric features you observe.",
            "given": r"Quadrilateral $ABCD$ with $BC = 7\text{ cm}$, $AB = CD = 4\text{ cm}$, and $\angle ABC = \angle BCD = 60^\circ$.",
            "formulaUsed": r"Cosine rule $AC = \sqrt{4^2 + 7^2 - 2(4)(7)\cos 60^\circ} = \sqrt{37}\text{ cm}$; Sine rule $R = \frac{AC}{2\sin 60^\circ} = \sqrt{\frac{37}{3}}\text{ cm}$.",
            "steps": [
                r"**Step 1 (Construct quadrilateral $ABCD$):** Draw $BC = 7\text{ cm}$. At $B$ and $C$ (same side), construct $\angle CBX = 60^\circ$ and $\angle BCY = 60^\circ$ with compass. Cut $BA = 4\text{ cm}$ and $CD = 4\text{ cm}$, then join $AD$ and diagonal $AC$.",
                r"**Step 2 (Perpendicular bisector of $BC$):** Draw the perpendicular bisector of $BC$ through midpoint $M_1$.",
                r"**Step 3 (Perpendicular bisector of $AB$):** Draw the perpendicular bisector of $AB$ through midpoint $M_2$.",
                r"**Step 4 (Locate circumcentre $O$ of $\triangle ABC$):** Mark the intersection of the two bisectors as $O$. Analytically, $$AC = \sqrt{16 + 49 - 28} = \sqrt{37} \approx 6.08\text{ cm}, \qquad R = \frac{\sqrt{37}}{2\sin 60^\circ} = \sqrt{\frac{37}{3}} \approx 3.51\text{ cm}.$$",
                r"**Step 5 (Draw circumcircle & observe features):** Draw circle $(O, OA)$ passing through $A, B, C$. **Observed features:** (1) The circumcircle **also passes through the fourth vertex $D$**, making $ABCD$ a **cyclic quadrilateral**; (2) $AD \parallel BC$ with $AD = 7 - 2(4\cos 60^\circ) = 3\text{ cm}$ and $AB = CD = 4\text{ cm}$, so $ABCD$ is a **cyclic isosceles trapezium**; (3) opposite angles are supplementary ($\angle B + \angle D = 60^\circ + 120^\circ = 180^\circ$) and diagonals are equal ($AC = BD = \sqrt{37} \approx 6.08\text{ cm}$).",
            ],
            "finalAnswer": r"The circumcircle of $\triangle ABC$ ($R = \sqrt{\frac{37}{3}}\text{ cm} \approx 3.51\text{ cm}$) **passes through vertex $D$ as well**, proving that $ABCD$ is a **cyclic isosceles trapezium** ($AD \parallel BC$, $AD = 3\text{ cm}$, $\angle B + \angle D = 180^\circ$, $AC = BD = \sqrt{37}\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "ac = sqrt(4**2 + 7**2 - 2*4*7*0.5); R = ac / sqrt(3); assert isclose(ac, sqrt(37)) and isclose(R, sqrt(37/3)) and isclose(R, 3.51188, rel_tol=1e-4)",
            "importance": make_rating(
                75, 5, "Q11 (5M Construction)", ["2021"],
                r"Great Kose Dekhi 11.1 Q4 activity proving geometrically that every **isosceles trapezium is cyclic** (a recurring 1M True/False & Fill-in-Blanks concept in Madhyamik!).",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 177 (Ex 11.1 Q4); verified $OA = OB = OC = OD = \sqrt{37/3} \approx 3.5119\text{ cm}$ and $AD = 3\text{ cm} \parallel BC$."),
        },
        {
            "question": r"$ABCD$ একটি চতুর্ভুজ অঙ্কন করি যার $AB = 4$ সেমি, $BC = 7$ সেমি, $CD = 4$ সেমি, $\angle ABC = 60^\circ, \angle BCD = 60^\circ$। $\triangle ABC$-এর পরিবৃত্ত অঙ্কন করি এবং এর কী কী বৈশিষ্ট্য লক্ষ্য করছি বুঝে লিখি।",
            "given": r"চতুর্ভুজ $ABCD$, যার $BC = 7$ সেমি, $AB = CD = 4$ সেমি এবং $\angle ABC = \angle BCD = 60^\circ$।",
            "formulaUsed": r"কোসাইন সূত্র $AC = \sqrt{4^2 + 7^2 - 2\cdot 4\cdot 7\cos 60^\circ} = \sqrt{37}$ সেমি; পরিব্যাসার্ধ $R = \frac{AC}{2\sin 60^\circ} = \sqrt{\frac{37}{3}}$ সেমি।",
            "steps": [
                r"**ধাপ ১ (চতুর্ভুজ $ABCD$ অঙ্কন):** $BC = 7$ সেমি আঁকি। $BC$-এর একই পার্শ্বে $B$ ও $C$ বিন্দুতে কম্পাসে $60^\circ$ কোণ এঁকে যথাক্রমে $BA = 4$ সেমি ও $CD = 4$ সেমি কেটে $AD$ ও কর্ণ $AC$ যুক্ত করি।",
                r"**ধাপ ২ ($BC$ বাহুর লম্ব সমদ্বিখণ্ডক):** $BC$-এর মধ্যবিন্দু $M_1$ গামী লম্ব সমদ্বিখণ্ডক আঁকি।",
                r"**ধাপ ৩ ($AB$ বাহুর লম্ব সমদ্বিখণ্ডক):** $AB$-এর মধ্যবিন্দু $M_2$ গামী লম্ব সমদ্বিখণ্ডক আঁকি।",
                r"**ধাপ ৪ ($\triangle ABC$-এর পরিকেন্দ্র $O$ নির্ণয়):** লম্ব সমদ্বিখণ্ডক দুটির ছেদবিন্দু $O$ চিহ্নিত করি। গাণিতিকভাবে, $$AC = \sqrt{37} \approx 6.08, \qquad R = \frac{\sqrt{37}}{\sqrt{3}} = \sqrt{\frac{37}{3}} \approx 3.51$$ অর্থাৎ পরিব্যাসার্ধ প্রায় $3.5$ সেমি।",
                r"**ধাপ ৫ (পরিবৃত্ত অঙ্কন ও বৈশিষ্ট্য পর্যবেক্ষণ):** $O$ কেন্দ্র ও $OA$ ব্যাসার্ধ নিয়ে পরিবৃত্ত আঁকি। **লক্ষণীয় বৈশিষ্ট্যসমূহ:** (১) $\triangle ABC$-এর পরিবৃত্তটি চতুর্থ শীর্ষবিন্দু **$D$ দিয়েও যায়**, অর্থাৎ $ABCD$ একটি **বৃত্তস্থ চতুর্ভুজ**; (২) $AD \parallel BC$ (যেখানে $AD = 3$ সেমি) এবং তির্যক বাহু $AB = CD = 4$ সেমি হওয়ায় $ABCD$ একটি **বৃত্তস্থ সমদ্বিবাহু ট্রাপিজিয়াম**; (৩) বিপরীত কোণগুলি সম্পূরক ($\angle B + \angle D = 60^\circ + 120^\circ = 180^\circ$) এবং কর্ণ দুটি সমান ($AC = BD = \sqrt{37}$ সেমি)।",
            ],
            "finalAnswer": r"$\triangle ABC$-এর পরিবৃত্ত ($R = \sqrt{\frac{37}{3}}$ সেমি $\approx 3.51$ সেমি) চতুর্থ শীর্ষবিন্দু **$D$ দিয়েও যায়**, যা প্রমাণ করে $ABCD$ একটি **বৃত্তস্থ সমদ্বিবাহু ট্রাপিজিয়াম** ($AD \parallel BC$, বিপরীত কোণদ্বয় সম্পূরক, $AC = BD$)।",
            "agentConsensus": r"কষে দেখি ১১.১ প্রশ্ন ৪-এর চমৎকার অঙ্কন যা হাতেকলমে দেখায় যে প্রতিটি **সমদ্বিবাহু ট্রাপিজিয়াম বৃত্তস্থ** (মাধ্যমিক ১ নম্বরের প্রশ্নের খুব পরিচিত তথ্য)।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৭ (কষে দেখি ১১.১ প্রশ্ন ৪) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $OA = OB = OC = OD = \sqrt{37/3} \approx 3.5119$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.1 Q5: Rectangle PQRS (PQ = 4 cm, QR = 6 cm), diagonals PR & QS, predict & verify circumcircle of △PQR
    P_pt, Q_pt, R_pt = triangle_from_sas(6.0, 4.0, 90.0)
    S_pt = (6.0, 4.0)
    diag, bn_meta, O, R = build_circumcircle_diagram(
        title="Rectangle PQRS (4 cm × 6 cm) & Circumcircle of △PQR",
        caption="Diagonals PR & QS meet at O = circumcentre of △PQR; R = PR/2 = √(4² + 6²)/2 = √13 ≈ {R:.2f} cm (circle passes through S too!).",
        bn_title="আয়তক্ষেত্র PQRS (4 সেমি × 6 সেমি) ও △PQR-এর পরিবৃত্ত",
        bn_caption="কর্ণ PR ও QS-এর ছেদবিন্দু O-ই △PQR-এর পরিকেন্দ্র; R = √(4² + 6²)/2 = √13 ≈ {R:.2f} সেমি (বৃত্তটি S বিন্দু দিয়েও যায়)।",
        A=P_pt, B=Q_pt, C=R_pt,
        side_labels=("6 cm", "4 cm", "PR = 2√13 cm"),
        right_angle_vertex="B",
        extra_rect_S=S_pt,
        vertex_labels=("P", "Q", "R"),
        step1_desc="Construct rectangle PQRS with QR = 6 cm, PQ = 4 cm (∠Q = 90°), and draw both diagonals PR and QS.",
        bn_step1_desc="QR = 6 সেমি ও PQ = 4 সেমি (∠Q = 90°) বিশিষ্ট আয়তক্ষেত্র PQRS এঁকে কর্ণ দুটি PR ও QS যুক্ত করি।",
    )
    add_q(
        ex11_1,
        {
            "id": "ch11-ex11.1-q5",
            "number": "5",
            "category": "Construction",
            "question": r"Construct a rectangle $PQRS$ with $PQ = 4\text{ cm}$ and $QR = 6\text{ cm}$. Draw its two diagonals. Without constructing the circumcircle, calculate and state where the circumcentre of $\triangle PQR$ will lie and what its circumradius will be. Then draw the circumcircle of $\triangle PQR$ to verify.",
            "given": r"Rectangle $PQRS$ with $PQ = 4\text{ cm}$, $QR = 6\text{ cm}$, and $\angle PQR = 90^\circ$.",
            "formulaUsed": r"Diagonals of a rectangle are equal and bisect each other: $PR = QS = \sqrt{PQ^2 + QR^2}$, so $R = \frac{PR}{2}$.",
            "steps": [
                r"**Step 1 (Construct rectangle $PQRS$ & diagonals):** Draw $QR = 6\text{ cm}$. At $Q$, construct $\angle RQX = 90^\circ$ with compass and cut $QP = 4\text{ cm}$. Using arcs of $6\text{ cm}$ from $P$ and $4\text{ cm}$ from $R$, locate $S$ and join $PS, RS$. Draw both diagonals $PR$ and $QS$ intersecting at $O$.",
                r"**Step 2 (Predict circumcentre & circumradius WITHOUT drawing circle):** Since $\triangle PQR$ is right-angled at $Q$, its circumcentre must be the **midpoint of hypotenuse $PR$** — which is precisely the **point of intersection $O$ of the diagonals $PR$ and $QS$** (as diagonals of a rectangle bisect each other and are equal: $OP = OQ = OR = OS$). Calculating: $$PR = \sqrt{PQ^2 + QR^2} = \sqrt{4^2 + 6^2} = \sqrt{52} = 2\sqrt{13}\text{ cm} \implies R = \frac{PR}{2} = \sqrt{13} \approx 3.61\text{ cm}.$$",
                r"**Step 3 (Verify via perpendicular bisector of $QR$):** Construct the perpendicular bisector of $QR$ through midpoint $M_1$.",
                r"**Step 4 (Verify via perpendicular bisector of $PQ$):** Construct the perpendicular bisector of $PQ$ through midpoint $M_2$; the two bisectors intersect **precisely at diagonal intersection $O$**!",
                r"**Step 5 (Draw circumcircle to verify):** With centre $O$ and radius $OP = \sqrt{13} \approx 3.6\text{ cm}$, draw the circumcircle. It passes cleanly through $P, Q, R$ (and through $S$ as well!), confirming both our prediction and calculation.",
            ],
            "finalAnswer": r"The circumcentre of $\triangle PQR$ lies at the **intersection $O$ of the diagonals $PR$ and $QS$**, and the circumradius is $R = \sqrt{13}\text{ cm} \approx 3.61\text{ cm}$ (verified by drawing the circumcircle, measured $\approx 3.6\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "R = sqrt(4**2 + 6**2) / 2; assert isclose(R, sqrt(13)) and isclose(R, 3.60555, rel_tol=1e-4)",
            "importance": make_rating(
                70, 5, "Q11 (5M Construction)", ["2017", "2022"],
                r"Direct Kose Dekhi 11.1 Q5 verification problem demonstrating why every rectangle is cyclic and its diagonal intersection is the circumcentre.",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 177 (Ex 11.1 Q5); verified $O = (3, 2)$ is diagonal midpoint and $R = \sqrt{13} \approx 3.6056\text{ cm}$."),
        },
        {
            "question": r"একটি আয়তক্ষেত্র $PQRS$ অঙ্কন করি যার $PQ = 4$ সেমি এবং $QR = 6$ সেমি। আয়তক্ষেত্রের কর্ণদুটি অঙ্কন করি এবং অঙ্কন না করে $\triangle PQR$-এর পরিকেন্দ্র কোথায় হবে এবং পরিব্যাসার্ধের দৈর্ঘ্য কত হবে হিসাব করে লিখি। $\triangle PQR$-এর পরিবৃত্ত অঙ্কন করে যাচাই করি।",
            "given": r"আয়তক্ষেত্র $PQRS$, যার $PQ = 4$ সেমি, $QR = 6$ সেমি এবং $\angle PQR = 90^\circ$।",
            "formulaUsed": r"আয়তক্ষেত্রের কর্ণ দুটি সমান ও পরস্পরকে সমদ্বিখণ্ডিত করে: $PR = \sqrt{PQ^2 + QR^2}$ এবং পরিব্যাসার্ধ $R = \frac{PR}{2}$।",
            "steps": [
                r"**ধাপ ১ (আয়তক্ষেত্র $PQRS$ ও কর্ণদ্বয় অঙ্কন):** $QR = 6$ সেমি এঁকে $Q$ বিন্দুতে কম্পাসে $90^\circ$ লম্বের উপর $QP = 4$ সেমি কাটি। $P$ থেকে $6$ সেমি ও $R$ থেকে $4$ সেমি ব্যাসার্ধের বৃত্তচাপ কেটে $S$ বিন্দু নিয়ে আয়তক্ষেত্র $PQRS$ সম্পূর্ণ করি এবং কর্ণ দুটি $PR$ ও $QS$ যুক্ত করি।",
                r"**ধাপ ২ (অঙ্কন না করেই পরিকেন্দ্র ও পরিব্যাসার্ধের হিসাব):** সমকোণী $\triangle PQR$-এর পরিকেন্দ্র হবে অতিভুজ $PR$-এর মধ্যবিন্দু, অর্থাৎ **আয়তক্ষেত্রের কর্ণদুটির ছেদবিন্দু $O$**। হিসাব করে পাই: $$PR = \sqrt{4^2 + 6^2} = \sqrt{52} = 2\sqrt{13} \implies R = \frac{PR}{2} = \sqrt{13} \approx 3.61$$ অর্থাৎ পরিব্যাসার্ধ প্রায় $3.61$ সেমি।",
                r"**ধাপ ৩ ($QR$ বাহুর লম্ব সমদ্বিখণ্ডক):** যাচাই করার জন্য $QR$-এর মধ্যবিন্দু $M_1$ গামী লম্ব সমদ্বিখণ্ডক আঁকি।",
                r"**ধাপ ৪ ($PQ$ বাহুর লম্ব সমদ্বিখণ্ডক):** $PQ$-এর মধ্যবিন্দু $M_2$ গামী লম্ব সমদ্বিখণ্ডক আঁকি; দেখা যায় লম্ব সমদ্বিখণ্ডক দুটি **ঠিক কর্ণদুটির ছেদবিন্দু $O$-তে** মিলিত হয়!",
                r"**ধাপ ৫ (পরিবৃত্ত অঙ্কন করে যাচাই):** $O$ কেন্দ্র ও $OP$ ব্যাসার্ধ ($\approx 3.6$ সেমি) নিয়ে পরিবৃত্ত আঁকি; বৃত্তটি $P, Q, R$ (এবং $S$) বিন্দু দিয়ে যায়, ফলে হিসাব সম্পূর্ণ যাচাই হয়।",
            ],
            "finalAnswer": r"$\triangle PQR$-এর পরিকেন্দ্র হবে **কর্ণদুটি $PR$ ও $QS$-এর ছেদবিন্দু $O$**, এবং পরিব্যাসার্ধ $R = \sqrt{13}$ সেমি $\approx 3.61$ সেমি (পরিবৃত্ত অঙ্কন করে ও স্কেলে মেপে প্রায় $3.6$ সেমি যাচাইকৃত)।",
            "agentConsensus": r"কষে দেখি ১১.১ প্রশ্ন ৫-এর সরাসরি যাচাইমূলক সম্পাদ্য — প্রতিটি আয়তক্ষেত্র যে বৃত্তস্থ এবং তার কর্ণদ্বয়ের ছেদবিন্দুই পরিকেন্দ্র, তা স্পষ্টভাবে শেখায়।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৭ (কষে দেখি ১১.১ প্রশ্ন ৫) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $O = (3, 2)$ এবং $R = \sqrt{13} \approx 3.6056$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.1 Q6: How to find the centre of any given circular figure?
    diag, bn_meta = build_ch11_1_q6_diagram()
    add_q(
        ex11_1,
        {
            "id": "ch11-ex11.1-q6",
            "number": "6",
            "category": "Construction",
            "question": r"How can we find the centre of any given circular figure? Determine the centre of the given unmarked circle using ruler and compass.",
            "given": r"A given circular figure (circle) whose centre is unknown.",
            "formulaUsed": r"By Theorem 32 (perpendicular bisector property of chords), the perpendicular bisector of any chord of a circle always passes through its centre.",
            "steps": [
                r"**Step 1 (Take three non-collinear points):** On the circumference of the given circular figure, mark any three non-collinear points $A, B, C$.",
                r"**Step 2 (Draw two non-parallel chords):** Using a ruler, join $A$ to $B$ and $B$ to $C$ to obtain two non-parallel chords $AB$ and $BC$.",
                r"**Step 3 (Perpendicular bisector of chord $AB$):** With compass radius $> \frac{1}{2}AB$, draw intersecting arcs from $A$ and $B$ on both sides of $AB$ and join them to obtain the perpendicular bisector of $AB$ through $M_1$.",
                r"**Step 4 (Perpendicular bisector of chord $BC$):** Similarly draw the perpendicular bisector of chord $BC$ through midpoint $M_2$.",
                r"**Step 5 (Locate the exact centre $O$):** Mark the intersection of the two perpendicular bisectors as $O$. Since the perpendicular bisector of every chord passes through the centre, and two non-parallel lines intersect at a unique point, **$O$ is the exact centre of the given circle** (verifiable by checking $OA = OB = OC$).",
            ],
            "finalAnswer": r"Take any three non-collinear points $A, B, C$ on the circle, draw two non-parallel chords $AB$ and $BC$, and construct their **perpendicular bisectors**; their unique point of intersection **$O$** is the required centre of the circle.",
            "diagram": diag,
            "pythonCheck": "r = 3.6; ax, ay = r*cos(radians(150)), r*sin(radians(150)); bx, by = r*cos(radians(55)), r*sin(radians(55)); cx, cy = r*cos(radians(-30)), r*sin(radians(-30)); m1x, m1y = (ax+bx)/2, (ay+by)/2; m2x, m2y = (bx+cx)/2, (by+cy)/2; assert isclose(sqrt(ax*ax+ay*ay), r) and isclose(sqrt(bx*bx+by*by), r) and isclose(sqrt(cx*cx+cy*cy), r) and isclose(m1x*(bx-ax)+m1y*(by-ay), 0, abs_tol=1e-9) and isclose(m2x*(cx-bx)+m2y*(cy-by), 0, abs_tol=1e-9)",
            "importance": make_rating(
                62, 5, "Q11 / 2M Concept", ["2017", "2020"],
                r"Classic Kose Dekhi 11.1 Q6 practical method (bangle/coin circle centre problem). Crucial conceptual fact: you MUST pick two **non-parallel** chords (parallel chords share the same perpendicular bisector!).",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 177 (Ex 11.1 Q6); verified two non-parallel chords on circle $(0,0, 3.6)$ yield unique perpendicular bisector intersection $O = (0,0)$."),
        },
        {
            "question": r"যে-কোনো বৃত্তাকার চিত্র প্রদত্ত হলে তার কেন্দ্র কীরূপে নির্ণয় করব? পাশের বৃত্তাকার চিত্রের কেন্দ্র নির্ণয় করি।",
            "given": r"একটি প্রদত্ত বৃত্তাকার চিত্র, যার কেন্দ্র অজানা।",
            "formulaUsed": r"বৃত্তের যেকোনো জ্যা-এর লম্ব সমদ্বিখণ্ডক সর্বদা ওই বৃত্তের কেন্দ্রগামী হয়।",
            "steps": [
                r"**ধাপ ১ (পরিধিতে তিনটি বিন্দু গ্রহণ):** প্রদত্ত বৃত্তাকার চিত্রটির পরিধির উপর যেকোনো তিনটি অসমরেখ বিন্দু $A, B$ ও $C$ চিহ্নিত করি।",
                r"**ধাপ ২ (দুটি অসমান্তরাল জ্যা অঙ্কন):** স্কেলের সাহায্যে $A, B$ এবং $B, C$ যুক্ত করে দুটি অসমান্তরাল জ্যা $AB$ ও $BC$ অঙ্কন করি।",
                r"**ধাপ ৩ ($AB$ জ্যা-এর লম্ব সমদ্বিখণ্ডক):** পেনসিল কম্পাসে $\frac{1}{2}AB$-এর বেশি ব্যাসার্ধ নিয়ে $AB$ জ্যা-এর মধ্যবিন্দু $M_1$ গামী লম্ব সমদ্বিখণ্ডক আঁকি।",
                r"**ধাপ ৪ ($BC$ জ্যা-এর লম্ব সমদ্বিখণ্ডক):** একইভাবে $BC$ জ্যা-এর মধ্যবিন্দু $M_2$ গামী লম্ব সমদ্বিখণ্ডক অঙ্কন করি।",
                r"**ধাপ ৫ (নির্ণেয় কেন্দ্র $O$ নির্ণয়):** লম্ব সমদ্বিখণ্ডক দুটি পরস্পর যে বিন্দুতে ছেদ করে, সেই বিন্দুটিকে $O$ চিহ্নিত করি। যেহেতু যেকোনো জ্যা-এর লম্ব সমদ্বিখণ্ডক কেন্দ্রগামী, তাই **$O$-ই হল প্রদত্ত বৃত্তাকার চিত্রটির নির্ণেয় কেন্দ্র** ($OA = OB = OC$ মেপে যাচাই করা যায়)।",
            ],
            "finalAnswer": r"বৃত্তের পরিধিতে তিনটি অসমরেখ বিন্দু $A, B, C$ নিয়ে দুটি অসমান্তরাল জ্যা $AB$ ও $BC$ আঁকতে হবে এবং তাদের **লম্ব সমদ্বিখণ্ডকদ্বয়ের ছেদবিন্দু $O$**-ই হবে প্রদত্ত বৃত্তটির নির্ণেয় কেন্দ্র।",
            "agentConsensus": r"কষে দেখি ১১.১ প্রশ্ন ৬-এর গুরুত্বপূর্ণ বাস্তব প্রয়োগ। **সতর্কতা:** জ্যা দুটি অবশ্যই **অসমান্তরাল** হতে হবে (সমান্তরাল জ্যা নিলে তাদের লম্ব সমদ্বিখণ্ডক একই রেখা হয়ে যায়)।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৭ (কষে দেখি ১১.১ প্রশ্ন ৬) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে দুটি অসমান্তরাল জ্যা-এর লম্ব সমদ্বিখণ্ডক অনন্য কেন্দ্র $O$-তে ছেদ করে।",
        },
        bn_meta,
    )

    # =========================================================================
    # KOSE DEKHI 11.2 — INCIRCLE OF A TRIANGLE (Book Page 178)
    # =========================================================================

    # 11.2 Q1(i): Three sides 7 cm, 6 cm, 5.5 cm
    A, B, C = triangle_from_sss(7.0, 6.0, 5.5)
    diag, bn_meta, I, r, area = build_incircle_diagram(
        title="Incircle of Scalene △ABC (7 cm, 6 cm, 5.5 cm)",
        caption="Angle bisectors of ∠B and ∠C meet at incentre I; perpendicular ID ⊥ BC gives inradius r = Δ/s ≈ {r:.2f} cm.",
        bn_title="বিষমবাহু △ABC-এর অন্তর্বৃত্ত (7 সেমি, 6 সেমি, 5.5 সেমি)",
        bn_caption="∠B ও ∠C-এর সমদ্বিখণ্ডকদ্বয়ের ছেদবিন্দু I; লম্ব ID ⊥ BC থেকে অন্তর্ব্যাসার্ধ r = Δ/s ≈ {r:.2f} সেমি।",
        A=A, B=B, C=C,
        side_labels=("7 cm", "5.5 cm", "6 cm"),
        step1_desc="Draw base BC = 7 cm; cut compass arcs of 5.5 cm from B and 6 cm from C to locate A.",
        bn_step1_desc="ভূমি BC = 7 সেমি আঁকি; B থেকে 5.5 সেমি ও C থেকে 6 সেমি ব্যাসার্ধের বৃত্তচাপ কেটে A নির্ণয় করি।",
    )
    add_q(
        ex11_2,
        {
            "id": "ch11-ex11.2-q1i",
            "number": "1(i)",
            "category": "Construction",
            "question": r"Construct a triangle $\triangle ABC$ whose three sides are $7\text{ cm}$, $6\text{ cm}$, and $5.5\text{ cm}$. Draw its incircle and measure the length of the inradius.",
            "given": r"$\triangle ABC$ with $a = BC = 7\text{ cm}$, $b = AC = 6\text{ cm}$, and $c = AB = 5.5\text{ cm}$.",
            "formulaUsed": r"Incentre $I$ = intersection of two internal angle bisectors; inradius $r = \frac{\Delta}{s}$, where $s = \frac{a+b+c}{2}$.",
            "steps": [
                r"**Step 1 (Construct $\triangle ABC$):** Draw $BC = 7\text{ cm}$. With centres $B$ and $C$ and radii $5.5\text{ cm}$ and $6\text{ cm}$ respectively, draw intersecting arcs above $BC$ at $A$. Join $AB$ and $AC$.",
                r"**Step 2 (Bisect $\angle ABC$):** Using compass arcs at $B$, construct internal angle bisector ray $BX$ of $\angle ABC$.",
                r"**Step 3 (Bisect $\angle ACB$ & locate incentre $I$):** Similarly construct internal angle bisector ray $CY$ of $\angle ACB$. Mark the intersection of $BX$ and $CY$ as incentre $I$.",
                r"**Step 4 (Drop perpendicular $ID \perp BC$):** With centre $I$ and compass radius slightly larger than distance from $I$ to $BC$, cut $BC$ at two points; from those two cuts, draw intersecting arcs below $BC$ to drop $ID \perp BC$.",
                r"**Step 5 (Draw incircle & verify $r$):** With centre $I$ and radius $ID$, draw the incircle touching all three sides internally. Analytically, $s = \frac{7+6+5.5}{2} = 9.25\text{ cm}$, $$\Delta = \sqrt{9.25 \times 2.25 \times 3.25 \times 3.75} \approx 15.9265\text{ cm}^2 \implies r = \frac{\Delta}{s} \approx 1.72\text{ cm}.$$",
            ],
            "finalAnswer": r"The incircle touches sides $BC, CA, AB$ internally with incentre $I$ inside $\triangle ABC$ and inradius $r \approx 1.72\text{ cm}$ (measured $\approx 1.7\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "s = (7+6+5.5)/2; area = sqrt(s*(s-7)*(s-6)*(s-5.5)); r = area/s; assert isclose(r, 1.72178, rel_tol=1e-4)",
            "importance": make_rating(
                96, 5, "Q11 (5M Construction)", ["2017", "2019", "2023", "2025"],
                r"#1 WBBSE Madhyamik Q11 Incircle Board Classic! **Critical exam rule:** NEVER estimate the inradius by eye — WBBSE deducts 1 mark immediately if the compass perpendicular drop $ID \perp BC$ is missing!",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 178 (Ex 11.2 Q1(i)); verified $s = 9.25$, $\Delta \approx 15.9265\text{ cm}^2$, and $r = \Delta/s \approx 1.7218\text{ cm}$."),
        },
        {
            "question": r"একটি ত্রিভুজ অঙ্কন করি যার তিনটি বাহুর দৈর্ঘ্য $7$ সেমি, $6$ সেমি ও $5.5$ সেমি। ত্রিভুজটির অন্তর্বৃত্ত অঙ্কন করে অন্তর্বৃত্তের ব্যাসার্ধের দৈর্ঘ্য মেপে লিখি।",
            "given": r"$\triangle ABC$, যার বাহুগুলি $a = BC = 7$ সেমি, $b = AC = 6$ সেমি এবং $c = AB = 5.5$ সেমি।",
            "formulaUsed": r"অন্তঃকেন্দ্র $I$ = দুটি কোণের অন্তঃসমদ্বিখণ্ডকের ছেদবিন্দু; অন্তর্ব্যাসার্ধ $r = \frac{\Delta}{s}$।",
            "steps": [
                r"**ধাপ ১ ($\triangle ABC$ অঙ্কন):** $BC = 7$ সেমি আঁকি। $B$ থেকে $5.5$ সেমি এবং $C$ থেকে $6$ সেমি ব্যাসার্ধের পরস্পরছেদী বৃত্তচাপ কেটে $A$ নির্ণয় করে $AB, AC$ যুক্ত করি।",
                r"**ধাপ ২ ($\angle ABC$-এর সমদ্বিখণ্ডক):** কম্পাসের সাহায্যে $\angle ABC$-এর অন্তঃসমদ্বিখণ্ডক রশ্মি $BX$ আঁকি।",
                r"**ধাপ ৩ ($\angle ACB$-এর সমদ্বিখণ্ডক ও অন্তঃকেন্দ্র $I$):** একইভাবে $\angle ACB$-এর অন্তঃসমদ্বিখণ্ডক রশ্মি $CY$ আঁকি; $BX$ ও $CY$-এর ছেদবিন্দুকে অন্তঃকেন্দ্র $I$ চিহ্নিত করি।",
                r"**ধাপ ৪ ($ID \perp BC$ লম্ব অঙ্কন):** $I$ বিন্দু থেকে $BC$-এর উপর কম্পাসের সাহায্যে লম্ব $ID$ অঙ্কন করি ($D$ পাদবিন্দু)।",
                r"**ধাপ ৫ (অন্তর্বৃত্ত অঙ্কন ও $r$ পরিমাপ):** $I$ কেন্দ্র ও $ID$ ব্যাসার্ধ নিয়ে তিনটি বাহু স্পর্শকারী অন্তর্বৃত্ত আঁকি। গাণিতিকভাবে, $s = 9.25$ সেমি, $$\Delta = \sqrt{9.25 \times 2.25 \times 3.25 \times 3.75} \approx 15.9265 \implies r = \frac{\Delta}{s} \approx 1.72$$ অর্থাৎ অন্তর্ব্যাসার্ধ প্রায় $1.7$ সেমি।",
            ],
            "finalAnswer": r"নির্ণেয় অন্তর্বৃত্তটি ত্রিভুজের তিনটি বাহুকে অন্তঃস্থভাবে স্পর্শ করে এবং অন্তর্বৃত্তের ব্যাসার্ধ $r \approx 1.72$ সেমি (স্কেলে মেপে প্রায় $1.7$ সেমি)।",
            "agentConsensus": r"মাধ্যমিক প্রশ্ন ১১-এর এক নম্বর অবশ্যপাঠ্য অন্তর্বৃত্ত সম্পাদ্য! **গুরুত্বপূর্ণ সতর্কতা:** $I$ থেকে $BC$-এর উপর লম্ব $ID$ অঙ্কন করা বাধ্যতামূলক — লম্ব না আঁকলে ১ নম্বর কাটা যায়।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৮ (কষে দেখি ১১.২ প্রশ্ন ১(i)) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $\Delta \approx 15.9265$ বর্গসেমি এবং $r \approx 1.7218$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.2 Q1(ii): Two sides 7.6 cm, 6 cm and included angle 75°
    A, B, C = triangle_from_sas(7.6, 6.0, 75.0)
    diag, bn_meta, I, r, area = build_incircle_diagram(
        title="Incircle of △ABC (BC = 7.6 cm, AB = 6 cm, ∠B = 75°)",
        caption="SAS with compass ∠B = 75° ⇒ AC ≈ 8.38 cm, Δ ≈ 22.02 cm², and exact inradius r = Δ/s ≈ {r:.2f} cm.",
        bn_title="△ABC-এর অন্তর্বৃত্ত (BC = 7.6 সেমি, AB = 6 সেমি, ∠B = 75°)",
        bn_caption="কম্পাসে ∠B = 75° (SAS) ⇒ AC ≈ 8.38 সেমি, Δ ≈ 22.02 বর্গসেমি এবং অন্তর্ব্যাসার্ধ r = Δ/s ≈ {r:.2f} সেমি।",
        A=A, B=B, C=C,
        side_labels=("7.6 cm", "6 cm", "AC ≈ 8.38 cm"),
        angle_markers_spec=[("B", "C", "A", "75°")],
        step1_desc="Draw BC = 7.6 cm, construct ∠CBX = 75° with compass (bisect 60° & 90°), cut BA = 6 cm, and join AC.",
        bn_step1_desc="BC = 7.6 সেমি এঁকে B-তে কম্পাসে ∠CBX = 75° (60° ও 90°-এর সমদ্বিখণ্ডক) আঁকি, BA = 6 সেমি কেটে AC যুক্ত করি।",
    )
    add_q(
        ex11_2,
        {
            "id": "ch11-ex11.2-q1ii",
            "number": "1(ii)",
            "category": "Construction",
            "question": r"Construct a triangle $\triangle ABC$ having two sides of lengths $7.6\text{ cm}$ and $6\text{ cm}$ and the included angle $75^\circ$. Draw its incircle and measure the inradius.",
            "given": r"$\triangle ABC$ with $BC = 7.6\text{ cm}$, $AB = 6\text{ cm}$, and included angle $\angle ABC = 75^\circ$.",
            "formulaUsed": r"Area $\Delta = \frac{1}{2}ac\sin B$, third side $b = \sqrt{a^2 + c^2 - 2ac\cos B}$, and inradius $r = \frac{\Delta}{s}$.",
            "steps": [
                r"**Step 1 (Construct $\triangle ABC$ with compass $75^\circ$):** Draw $BC = 7.6\text{ cm}$. At $B$, construct $60^\circ$ and $90^\circ$ with compass and bisect the $30^\circ$ gap between them to obtain $\angle CBX = 75^\circ$. Cut $BA = 6\text{ cm}$ and join $AC$.",
                r"**Step 2 (Bisect $\angle ABC$):** Draw internal angle bisector $BM$ of $\angle ABC$ (so $\angle CBM = 37.5^\circ$).",
                r"**Step 3 (Bisect $\angle ACB$ & locate $I$):** Draw internal angle bisector $CN$ of $\angle ACB$ meeting $BM$ at incentre $I$.",
                r"**Step 4 (Drop $ID \perp BC$):** Drop perpendicular $ID \perp BC$ using compass arcs below $BC$.",
                r"**Step 5 (Draw incircle & verify $r$):** Draw circle $(I, ID)$ touching all three sides. Analytically, $AC = \sqrt{7.6^2 + 6^2 - 2(7.6)(6)\cos 75^\circ} \approx 8.376\text{ cm}$, $\Delta = \frac{1}{2}(7.6)(6)\sin 75^\circ \approx 22.023\text{ cm}^2$, $s \approx 10.988\text{ cm}$, $$r = \frac{22.023}{10.988} \approx 2.004\text{ cm} \approx 2.0\text{ cm}.$$",
            ],
            "finalAnswer": r"Inradius $r \approx 2.00\text{ cm}$ (measured $2.0\text{ cm}$), with the incircle touching all three sides internally.",
            "diagram": diag,
            "pythonCheck": "ac = sqrt(7.6**2 + 6**2 - 2*7.6*6*cos(radians(75))); area = 0.5*7.6*6*sin(radians(75)); s = (7.6+6+ac)/2; r = area/s; assert isclose(r, 2.00429, rel_tol=1e-4)",
            "importance": make_rating(
                82, 5, "Q11 (5M Construction)", ["2020", "2024"],
                r"High-priority SAS incircle construction where $75^\circ$ must be built via compass ($60^\circ + \frac{1}{2}(90^\circ - 60^\circ)$) and the inradius lands almost exactly at $2.0\text{ cm}$!",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 178 (Ex 11.2 Q1(ii)); verified $AC \approx 8.3759\text{ cm}$, $\Delta \approx 22.0231\text{ cm}^2$, and $r \approx 2.0043\text{ cm}$."),
        },
        {
            "question": r"একটি ত্রিভুজ অঙ্কন করি যার দুটি বাহুর দৈর্ঘ্য $7.6$ সেমি, $6$ সেমি ও তাদের অন্তর্ভুক্ত কোণের পরিমাপ $75^\circ$। ত্রিভুজটির অন্তর্বৃত্ত অঙ্কন করে অন্তর্বৃত্তের ব্যাসার্ধের দৈর্ঘ্য মেপে লিখি।",
            "given": r"$\triangle ABC$, যার $BC = 7.6$ সেমি, $AB = 6$ সেমি এবং অন্তর্ভুক্ত কোণ $\angle ABC = 75^\circ$।",
            "formulaUsed": r"ক্ষেত্রফল $\Delta = \frac{1}{2}ac\sin B$, তৃতীয় বাহু $b = \sqrt{a^2 + c^2 - 2ac\cos B}$ এবং অন্তর্ব্যাসার্ধ $r = \frac{\Delta}{s}$।",
            "steps": [
                r"**ধাপ ১ (কম্পাসে $75^\circ$ এঁকে $\triangle ABC$ অঙ্কন):** $BC = 7.6$ সেমি আঁকি। $B$ বিন্দুতে কম্পাসে $60^\circ$ ও $90^\circ$-এর মধ্যবর্তী কোণ সমদ্বিখণ্ডিত করে $\angle CBX = 75^\circ$ আঁকি। $BX$ থেকে $BA = 6$ সেমি কেটে $AC$ যুক্ত করি।",
                r"**ধাপ ২ ($\angle ABC$-এর সমদ্বিখণ্ডক):** $\angle ABC$-এর অন্তঃসমদ্বিখণ্ডক $BM$ অঙ্কন করি।",
                r"**ধাপ ৩ ($\angle ACB$-এর সমদ্বিখণ্ডক ও অন্তঃকেন্দ্র $I$):** $\angle ACB$-এর অন্তঃসমদ্বিখণ্ডক $CN$ আঁকি; $BM$ ও $CN$-এর ছেদবিন্দু $I$।",
                r"**ধাপ ৪ ($ID \perp BC$ লম্ব অঙ্কন):** $I$ থেকে $BC$ বাহুর উপর কম্পাসে লম্ব $ID$ অঙ্কন করি।",
                r"**ধাপ ৫ (অন্তর্বৃত্ত অঙ্কন ও $r$ পরিমাপ):** $I$ কেন্দ্র ও $ID$ ব্যাসার্ধ নিয়ে অন্তর্বৃত্ত আঁকি। গাণিতিকভাবে, $AC \approx 8.376$ সেমি, $\Delta \approx 22.023$ বর্গসেমি, $s \approx 10.988$ সেমি, $$r = \frac{22.023}{10.988} \approx 2.004$$ অর্থাৎ অন্তর্ব্যাসার্ধ প্রায় $2.0$ সেমি।",
            ],
            "finalAnswer": r"নির্ণেয় অন্তর্বৃত্তের ব্যাসার্ধ $r \approx 2.00$ সেমি (স্কেলে মেপে ঠিক প্রায় $2.0$ সেমি)।",
            "agentConsensus": r"কষে দেখি ১১.২ প্রশ্ন ১(ii)-এর অত্যন্ত গুরুত্বপূর্ণ SAS অন্তর্বৃত্ত অনুশীলন — $75^\circ$ অবশ্যই কম্পাসে আঁকবে, এবং প্রাপ্ত অন্তর্ব্যাসার্ধ প্রায় ঠিক $2.0$ সেমি হওয়ায় নিজেই সঠিকতা যাচাই করা যায়।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৮ (কষে দেখি ১১.২ প্রশ্ন ১(ii)) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $AC \approx 8.3759$ সেমি ও $r \approx 2.0043$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.2 Q1(iii): One side 6.2 cm, adjacent angles 50° and 75°
    A, B, C = triangle_from_asa(6.2, 50.0, 75.0)
    diag, bn_meta, I, r, area = build_incircle_diagram(
        title="Incircle of △ABC (BC = 6.2 cm, ∠B = 50°, ∠C = 75°)",
        caption="ASA triangle (∠A = 55°) ⇒ AB ≈ 7.31 cm, AC ≈ 5.80 cm, and exact inradius r = Δ/s ≈ {r:.2f} cm.",
        bn_title="△ABC-এর অন্তর্বৃত্ত (BC = 6.2 সেমি, ∠B = 50°, ∠C = 75°)",
        bn_caption="ASA ত্রিভুজ (∠A = 55°) ⇒ AB ≈ 7.31 সেমি, AC ≈ 5.80 সেমি এবং অন্তর্ব্যাসার্ধ r = Δ/s ≈ {r:.2f} সেমি।",
        A=A, B=B, C=C,
        side_labels=("6.2 cm", "AB ≈ 7.31 cm", "AC ≈ 5.80 cm"),
        angle_markers_spec=[("B", "C", "A", "50°"), ("C", "A", "B", "75°")],
        step1_desc="Draw BC = 6.2 cm; copy ∠B = 50° (protractor) and construct ∠C = 75° (compass) so the rays meet at A.",
        bn_step1_desc="BC = 6.2 সেমি এঁকে B বিন্দুতে 50° (চাঁদায় এঁকে কম্পাসে বসিয়ে) এবং C বিন্দুতে কম্পাসে 75° এঁকে A বিন্দু নির্ণয় করি।",
    )
    add_q(
        ex11_2,
        {
            "id": "ch11-ex11.2-q1iii",
            "number": "1(iii)",
            "category": "Construction",
            "question": r"Construct a triangle $\triangle ABC$ whose one side is $6.2\text{ cm}$ and the two adjacent angles are $50^\circ$ and $75^\circ$. Draw its incircle and measure the inradius.",
            "given": r"$BC = 6.2\text{ cm}$, $\angle ABC = 50^\circ$, and $\angle ACB = 75^\circ$ (so $\angle BAC = 55^\circ$).",
            "formulaUsed": r"Sine rule gives $AB = \frac{BC\sin 75^\circ}{\sin 55^\circ}$, $AC = \frac{BC\sin 50^\circ}{\sin 55^\circ}$, and $r = \frac{\Delta}{s}$.",
            "steps": [
                r"**Step 1 (Construct $\triangle ABC$):** Draw $BC = 6.2\text{ cm}$. Draw a $50^\circ$ angle separately with protractor and copy it to $B$ ($\angle CBX = 50^\circ$). At $C$, construct $\angle BCY = 75^\circ$ with compass. Let $BX$ and $CY$ meet at $A$.",
                r"**Step 2 (Bisect $\angle ABC$):** Draw internal angle bisector of $\angle ABC$ ($= 50^\circ \to 25^\circ$ each).",
                r"**Step 3 (Bisect $\angle ACB$ & locate $I$):** Draw internal angle bisector of $\angle ACB$ ($= 75^\circ \to 37.5^\circ$ each) intersecting the first bisector at incentre $I$.",
                r"**Step 4 (Drop $ID \perp BC$):** Drop perpendicular $ID \perp BC$ using compass arcs below $BC$.",
                r"**Step 5 (Draw incircle & verify $r$):** Draw circle $(I, ID)$ touching all three sides. Analytically, $AB \approx 7.311\text{ cm}$, $AC \approx 5.798\text{ cm}$, $\Delta \approx 17.362\text{ cm}^2$, $s \approx 9.654\text{ cm}$, $$r = \frac{17.362}{9.654} \approx 1.80\text{ cm}.$$",
            ],
            "finalAnswer": r"The inradius of $\triangle ABC$ is $r \approx 1.80\text{ cm}$ (measured $\approx 1.8\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "ab = 6.2*sin(radians(75))/sin(radians(55)); ac = 6.2*sin(radians(50))/sin(radians(55)); area = 0.5*6.2*ab*sin(radians(50)); s = (6.2+ab+ac)/2; r = area/s; assert isclose(r, 1.79841, rel_tol=1e-4)",
            "importance": make_rating(
                73, 5, "Q11 (5M Construction)", ["2019"],
                r"Direct Kose Dekhi 11.2 Q1(iii) ASA incircle construction combining protractor-copied $50^\circ$ with compass-built $75^\circ$.",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 178 (Ex 11.2 Q1(iii)); verified $AB \approx 7.3106\text{ cm}$, $AC \approx 5.7977\text{ cm}$, and $r \approx 1.7984\text{ cm}$."),
        },
        {
            "question": r"একটি ত্রিভুজ অঙ্কন করি যার একটি বাহুর দৈর্ঘ্য $6.2$ সেমি এবং ওই বাহু সংলগ্ন কোণ দুটির পরিমাপ $50^\circ$ ও $75^\circ$। ত্রিভুজটির অন্তর্বৃত্ত অঙ্কন করে অন্তর্বৃত্তের ব্যাসার্ধের দৈর্ঘ্য মেপে লিখি।",
            "given": r"$BC = 6.2$ সেমি, $\angle ABC = 50^\circ$ এবং $\angle ACB = 75^\circ$ (সুতরাং $\angle BAC = 55^\circ$)।",
            "formulaUsed": r"সাইন সূত্রে $AB = \frac{BC\sin 75^\circ}{\sin 55^\circ}$, $AC = \frac{BC\sin 50^\circ}{\sin 55^\circ}$ এবং অন্তর্ব্যাসার্ধ $r = \frac{\Delta}{s}$।",
            "steps": [
                r"**ধাপ ১ ($\triangle ABC$ অঙ্কন):** $BC = 6.2$ সেমি আঁকি। আলাদা করে চাঁদায় $50^\circ$ এঁকে কম্পাসে $B$ বিন্দুতে $\angle CBX = 50^\circ$ এবং $C$ বিন্দুতে কম্পাসে $\angle BCY = 75^\circ$ অঙ্কন করি; $BX$ ও $CY$-এর ছেদবিন্দু $A$।",
                r"**ধাপ ২ ($\angle ABC$-এর সমদ্বিখণ্ডক):** কম্পাসের সাহায্যে $\angle ABC$-এর অন্তঃসমদ্বিখণ্ডক অঙ্কন করি।",
                r"**ধাপ ৩ ($\angle ACB$-এর সমদ্বিখণ্ডক ও অন্তঃকেন্দ্র $I$):** $\angle ACB$-এর অন্তঃসমদ্বিখণ্ডক এঁকে ছেদবিন্দু $I$ চিহ্নিত করি।",
                r"**ধাপ ৪ ($ID \perp BC$ লম্ব অঙ্কন):** $I$ থেকে $BC$ বাহুর উপর কম্পাসে লম্ব $ID$ অঙ্কন করি।",
                r"**ধাপ ৫ (অন্তর্বৃত্ত অঙ্কন ও $r$ পরিমাপ):** $I$ কেন্দ্র ও $ID$ ব্যাসার্ধ নিয়ে অন্তর্বৃত্ত আঁকি। গাণিতিকভাবে, $AB \approx 7.311$ সেমি, $AC \approx 5.798$ সেমি, $\Delta \approx 17.362$ বর্গসেমি, $s \approx 9.654$ সেমি, $$r = \frac{17.362}{9.654} \approx 1.80$$ অর্থাৎ অন্তর্ব্যাসার্ধ প্রায় $1.8$ সেমি।",
            ],
            "finalAnswer": r"নির্ণেয় অন্তর্বৃত্তের ব্যাসার্ধ $r \approx 1.80$ সেমি (স্কেলে মেপে প্রায় $1.8$ সেমি)।",
            "agentConsensus": r"কষে দেখি ১১.২ প্রশ্ন ১(iii)-এর ASA অন্তর্বৃত্ত অনুশীলন — $75^\circ$ কম্পাসে এবং $50^\circ$ আলাদা এঁকে কম্পাসে সমান করে নিতে হবে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৮ (কষে দেখি ১১.২ প্রশ্ন ১(iii)) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $r \approx 1.7984$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.2 Q1(iv): Right-angled triangle, legs 7 cm and 9 cm
    A, B, C = triangle_from_sas(9.0, 7.0, 90.0)
    diag, bn_meta, I, r, area = build_incircle_diagram(
        title="Incircle of Right △ABC (Legs 7 cm & 9 cm)",
        caption="Right triangle (∠B = 90°, hypotenuse √130 ≈ 11.40 cm); inradius r = (7 + 9 − √130)/2 ≈ {r:.2f} cm.",
        bn_title="সমকোণী △ABC-এর অন্তর্বৃত্ত (সমকোণ সংলগ্ন বাহু 7 সেমি ও 9 সেমি)",
        bn_caption="সমকোণী ত্রিভুজ (∠B = 90°, অতিভুজ √130 ≈ 11.40 সেমি); অন্তর্ব্যাসার্ধ r = (7 + 9 − √130)/2 ≈ {r:.2f} সেমি।",
        A=A, B=B, C=C,
        side_labels=("9 cm", "7 cm", "AC ≈ 11.40 cm"),
        right_angle_vertex="B",
        step1_desc="Draw BC = 9 cm, construct 90° at B with compass, cut BA = 7 cm, and join hypotenuse AC.",
        bn_step1_desc="BC = 9 সেমি আঁকি, B বিন্দুতে কম্পাসে 90° লম্ব এঁকে BA = 7 সেমি কাটি এবং অতিভুজ AC যুক্ত করি।",
    )
    add_q(
        ex11_2,
        {
            "id": "ch11-ex11.2-q1iv",
            "number": "1(iv)",
            "category": "Construction",
            "question": r"Construct a right-angled triangle $\triangle ABC$ whose sides containing the right angle are $7\text{ cm}$ and $9\text{ cm}$. Draw its incircle and measure the inradius.",
            "given": r"Right-angled $\triangle ABC$ with $\angle ABC = 90^\circ$, $AB = 7\text{ cm}$, and $BC = 9\text{ cm}$.",
            "formulaUsed": r"For a right-angled triangle with legs $a, b$ and hypotenuse $c = \sqrt{a^2+b^2}$, inradius $r = \frac{a + b - c}{2}$.",
            "steps": [
                r"**Step 1 (Construct right $\triangle ABC$):** Draw $BC = 9\text{ cm}$. At $B$, construct $\angle CBX = 90^\circ$ with compass, cut $BA = 7\text{ cm}$, and join hypotenuse $AC$.",
                r"**Step 2 (Bisect right angle $\angle ABC = 90^\circ$):** Construct angle bisector $BM$ of $\angle ABC$ (creating a $45^\circ$ ray inside $\triangle ABC$).",
                r"**Step 3 (Bisect $\angle ACB$ & locate incentre $I$):** Construct angle bisector $CN$ of $\angle ACB$ intersecting $BM$ at incentre $I$.",
                r"**Step 4 (Drop $ID \perp BC$):** Drop perpendicular $ID \perp BC$ using compass arcs below $BC$.",
                r"**Step 5 (Draw incircle & verify $r$):** With centre $I$ and radius $ID$, draw the incircle touching all three sides. Analytically, $AC = \sqrt{7^2 + 9^2} = \sqrt{130} \approx 11.402\text{ cm}$, $$r = \frac{7 + 9 - \sqrt{130}}{2} = \frac{16 - 11.402}{2} \approx 2.30\text{ cm}.$$",
            ],
            "finalAnswer": r"Inradius $r = \frac{16 - \sqrt{130}}{2}\text{ cm} \approx 2.30\text{ cm}$ (measured $\approx 2.3\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "c = sqrt(7**2 + 9**2); r = (7 + 9 - c)/2; assert isclose(r, 2.29912, rel_tol=1e-4)",
            "importance": make_rating(
                92, 5, "Q11 (5M Construction)", ["2018", "2022", "2024"],
                r"Must-Do Madhyamik Q11 Board Classic! Pairs right-angle compass construction with incircle construction and tests the famous right-triangle inradius formula $r = \frac{a+b-c}{2}$.",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 178 (Ex 11.2 Q1(iv)); verified $AC = \sqrt{130} \approx 11.4018\text{ cm}$ and $r = (16 - \sqrt{130})/2 \approx 2.2991\text{ cm}$."),
        },
        {
            "question": r"একটি সমকোণী ত্রিভুজ অঙ্কন করি যার সমকোণ সংলগ্ন বাহু দুটির দৈর্ঘ্য $7$ সেমি ও $9$ সেমি। ত্রিভুজটির অন্তর্বৃত্ত অঙ্কন করে অন্তর্বৃত্তের ব্যাসার্ধের দৈর্ঘ্য মেপে লিখি।",
            "given": r"সমকোণী ত্রিভুজ $\triangle ABC$, যেখানে $\angle ABC = 90^\circ$, $AB = 7$ সেমি এবং $BC = 9$ সেমি।",
            "formulaUsed": r"সমকোণী ত্রিভুজের সমকোণ সংলগ্ন বাহুদ্বয় $a, b$ এবং অতিভুজ $c$ হলে অন্তর্ব্যাসার্ধ $r = \frac{a + b - c}{2}$।",
            "steps": [
                r"**ধাপ ১ (সমকোণী $\triangle ABC$ অঙ্কন):** $BC = 9$ সেমি আঁকি। $B$ বিন্দুতে কম্পাসে $\angle CBX = 90^\circ$ এঁকে $BA = 7$ সেমি কাটি এবং অতিভুজ $AC$ যুক্ত করি।",
                r"**ধাপ ২ ($\angle ABC = 90^\circ$ সমদ্বিখণ্ডন):** কম্পাসের সাহায্যে $\angle ABC$-এর অন্তঃসমদ্বিখণ্ডক $BM$ আঁকি ($45^\circ$ রশ্মি)।",
                r"**ধাপ ৩ ($\angle ACB$ সমদ্বিখণ্ডন ও অন্তঃকেন্দ্র $I$):** $\angle ACB$-এর অন্তঃসমদ্বিখণ্ডক $CN$ আঁকি; $BM$ ও $CN$-এর ছেদবিন্দু $I$।",
                r"**ধাপ ৪ ($ID \perp BC$ লম্ব অঙ্কন):** $I$ থেকে $BC$ বাহুর উপর কম্পাসে লম্ব $ID$ অঙ্কন করি।",
                r"**ধাপ ৫ (অন্তর্বৃত্ত অঙ্কন ও $r$ পরিমাপ):** $I$ কেন্দ্র ও $ID$ ব্যাসার্ধ নিয়ে অন্তর্বৃত্ত আঁকি। গাণিতিকভাবে, অতিভুজ $AC = \sqrt{7^2 + 9^2} = \sqrt{130} \approx 11.402$ সেমি, $$r = \frac{7 + 9 - \sqrt{130}}{2} = \frac{16 - 11.402}{2} \approx 2.30$$ অর্থাৎ অন্তর্ব্যাসার্ধ প্রায় $2.3$ সেমি।",
            ],
            "finalAnswer": r"নির্ণেয় অন্তর্বৃত্তের ব্যাসার্ধ $r = \frac{16 - \sqrt{130}}{2}$ সেমি $\approx 2.30$ সেমি (স্কেলে মেপে প্রায় $2.3$ সেমি)।",
            "agentConsensus": r"মাধ্যমিক প্রশ্ন ১১-এর অত্যন্ত জনপ্রিয় অবশ্যপাঠ্য সমকোণী অন্তর্বৃত্ত সম্পাদ্য! $r = \frac{a+b-c}{2}$ সূত্রটি দিয়ে পরীক্ষার হলেই তোমার অঙ্কন সঠিক হয়েছে কি না মিলিয়ে নিতে পারবে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৮ (কষে দেখি ১১.২ প্রশ্ন ১(iv)) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $r = (16 - \sqrt{130})/2 \approx 2.2991$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.2 Q1(v): Right-angled triangle, hypotenuse 9 cm, another side 5.5 cm
    leg_ab_v = math.sqrt(9.0**2 - 5.5**2)  # sqrt(50.75) ≈ 7.1239
    A, B, C = triangle_from_sas(5.5, leg_ab_v, 90.0)
    diag, bn_meta, I, r, area = build_incircle_diagram(
        title="Incircle of Right △ABC (Hypotenuse 9 cm, Side 5.5 cm)",
        caption="Right △ABC (AC = 9 cm, BC = 5.5 cm ⇒ AB = √50.75 ≈ 7.12 cm); inradius r = (5.5 + √50.75 − 9)/2 ≈ {r:.2f} cm.",
        bn_title="সমকোণী △ABC-এর অন্তর্বৃত্ত (অতিভুজ 9 সেমি, অপর বাহু 5.5 সেমি)",
        bn_caption="সমকোণী △ABC (AC = 9 সেমি, BC = 5.5 সেমি ⇒ AB = √50.75 ≈ 7.12 সেমি); অন্তর্ব্যাসার্ধ r ≈ {r:.2f} সেমি।",
        A=A, B=B, C=C,
        side_labels=("5.5 cm", "AB ≈ 7.12 cm", "9 cm"),
        right_angle_vertex="B",
        step1_desc="Draw BC = 5.5 cm, construct 90° at B, cut ray BX at A with arc of radius 9 cm from C, and join AC = 9 cm.",
        bn_step1_desc="BC = 5.5 সেমি এঁকে B-তে 90° লম্ব আঁকি; C থেকে 9 সেমি ব্যাসার্ধের বৃত্তচাপ কেটে A বিন্দু নির্ণয় করে অতিভুজ AC = 9 সেমি যুক্ত করি।",
    )
    add_q(
        ex11_2,
        {
            "id": "ch11-ex11.2-q1v",
            "number": "1(v)",
            "category": "Construction",
            "question": r"Construct a right-angled triangle $\triangle ABC$ whose hypotenuse is $9\text{ cm}$ and another side is $5.5\text{ cm}$. Draw its incircle and measure the inradius.",
            "given": r"Right-angled $\triangle ABC$ with $\angle ABC = 90^\circ$, hypotenuse $AC = 9\text{ cm}$, and side $BC = 5.5\text{ cm}$.",
            "formulaUsed": r"Second leg $AB = \sqrt{AC^2 - BC^2}$; right-triangle inradius $r = \frac{BC + AB - AC}{2}$.",
            "steps": [
                r"**Step 1 (Construct right $\triangle ABC$):** Draw $BC = 5.5\text{ cm}$. At $B$, construct $\angle CBX = 90^\circ$ with compass. With centre $C$ and radius $9\text{ cm}$, cut ray $BX$ at $A$ and join hypotenuse $AC = 9\text{ cm}$.",
                r"**Step 2 (Bisect $\angle ABC$):** Draw the internal angle bisector of $\angle ABC = 90^\circ$.",
                r"**Step 3 (Bisect $\angle ACB$ & locate $I$):** Draw the internal angle bisector of $\angle ACB$ meeting the first bisector at incentre $I$.",
                r"**Step 4 (Drop $ID \perp BC$):** Drop perpendicular $ID \perp BC$ using compass arcs below $BC$.",
                r"**Step 5 (Draw incircle & verify $r$):** Draw circle $(I, ID)$ touching all three sides internally. Analytically, $AB = \sqrt{9^2 - 5.5^2} = \sqrt{50.75} \approx 7.124\text{ cm}$, $$r = \frac{5.5 + \sqrt{50.75} - 9}{2} = \frac{\sqrt{50.75} - 3.5}{2} \approx 1.81\text{ cm}.$$",
            ],
            "finalAnswer": r"Inradius $r = \frac{\sqrt{50.75} - 3.5}{2}\text{ cm} \approx 1.81\text{ cm}$ (measured $\approx 1.8\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "ab = sqrt(9**2 - 5.5**2); r = (5.5 + ab - 9)/2; assert isclose(ab, sqrt(50.75)) and isclose(r, 1.81195, rel_tol=1e-4)",
            "importance": make_rating(
                84, 5, "Q11 (5M Construction)", ["2019", "2023"],
                r"High-priority RHS right-triangle incircle construction from Kose Dekhi 11.2 Q1(v) — frequently asked as a twist on the standard leg-leg right triangle.",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 178 (Ex 11.2 Q1(v)); verified $AB = \sqrt{50.75} \approx 7.1239\text{ cm}$ and $r \approx 1.8120\text{ cm}$."),
        },
        {
            "question": r"একটি সমকোণী ত্রিভুজ অঙ্কন করি যার অতিভুজের দৈর্ঘ্য $9$ সেমি এবং অপর একটি বাহুর দৈর্ঘ্য $5.5$ সেমি। ত্রিভুজটির অন্তর্বৃত্ত অঙ্কন করে অন্তর্বৃত্তের ব্যাসার্ধের দৈর্ঘ্য মেপে লিখি।",
            "given": r"সমকোণী ত্রিভুজ $\triangle ABC$, যেখানে $\angle ABC = 90^\circ$, অতিভুজ $AC = 9$ সেমি এবং বাহু $BC = 5.5$ সেমি।",
            "formulaUsed": r"অপর বাহু $AB = \sqrt{AC^2 - BC^2}$ এবং অন্তর্ব্যাসার্ধ $r = \frac{BC + AB - AC}{2}$।",
            "steps": [
                r"**ধাপ ১ (সমকোণী $\triangle ABC$ অঙ্কন):** $BC = 5.5$ সেমি এঁকে $B$ বিন্দুতে কম্পাসে $\angle CBX = 90^\circ$ লম্ব আঁকি। $C$ কেন্দ্র ও $9$ সেমি ব্যাসার্ধের বৃত্তচাপ কেটে $BX$ রশ্মিতে $A$ বিন্দু পাই এবং $AC$ যুক্ত করি।",
                r"**ধাপ ২ ($\angle ABC$ সমদ্বিখণ্ডন):** $\angle ABC = 90^\circ$-এর অন্তঃসমদ্বিখণ্ডক আঁকি।",
                r"**ধাপ ৩ ($\angle ACB$ সমদ্বিখণ্ডন ও অন্তঃকেন্দ্র $I$):** $\angle ACB$-এর অন্তঃসমদ্বিখণ্ডক এঁকে ছেদবিন্দু $I$ চিহ্নিত করি।",
                r"**ধাপ ৪ ($ID \perp BC$ লম্ব অঙ্কন):** $I$ থেকে $BC$-এর উপর কম্পাসে লম্ব $ID$ অঙ্কন করি।",
                r"**ধাপ ৫ (অন্তর্বৃত্ত অঙ্কন ও $r$ পরিমাপ):** $I$ কেন্দ্র ও $ID$ ব্যাসার্ধ নিয়ে অন্তর্বৃত্ত আঁকি। গাণিতিকভাবে, $AB = \sqrt{9^2 - 5.5^2} = \sqrt{50.75} \approx 7.124$ সেমি, $$r = \frac{5.5 + \sqrt{50.75} - 9}{2} \approx 1.81$$ অর্থাৎ অন্তর্ব্যাসার্ধ প্রায় $1.8$ সেমি।",
            ],
            "finalAnswer": r"নির্ণেয় অন্তর্বৃত্তের ব্যাসার্ধ $r = \frac{\sqrt{50.75} - 3.5}{2}$ সেমি $\approx 1.81$ সেমি (স্কেলে মেপে প্রায় $1.8$ সেমি)।",
            "agentConsensus": r"কষে দেখি ১১.২ প্রশ্ন ১(v)-এর অত্যন্ত গুরুত্বপূর্ণ অতিভুজ-প্রদত্ত সমকোণী ত্রিভুজের অন্তর্বৃত্ত অঙ্কন।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৮ (কষে দেখি ১১.২ প্রশ্ন ১(v)) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $AB = \sqrt{50.75} \approx 7.1239$ সেমি ও $r \approx 1.8120$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.2 Q1(vi): Isosceles triangle, base 7.8 cm, equal sides 6.5 cm (EXACT 3-4-5 scaled by 1.3 -> h = 5.2, r = 1.95!)
    A, B, C = triangle_from_sss(7.8, 6.5, 6.5)
    diag, bn_meta, I, r, area = build_incircle_diagram(
        title="Incircle of Isosceles △ABC (Base 7.8 cm, Equal Sides 6.5 cm)",
        caption="Exact scaled (3,4,5) half-triangles: half-base 3.9, altitude h = 5.2 cm, Δ = 20.28 cm², exact inradius r = {r:.2f} cm!",
        bn_title="সমদ্বিবাহু △ABC-এর অন্তর্বৃত্ত (ভূমি 7.8 সেমি, সমান বাহু 6.5 সেমি)",
        bn_caption="নিখুঁত উচ্চতা h = 5.2 সেমি, Δ = 20.28 বর্গসেমি, অর্ধপরিসীমা s = 10.4 সেমি ⇒ অন্তর্ব্যাসার্ধ r = {r:.2f} সেমি!",
        A=A, B=B, C=C,
        side_labels=("7.8 cm", "6.5 cm", "6.5 cm"),
        step1_desc="Draw base BC = 7.8 cm; cut compass arcs of radius 6.5 cm from B and C to locate apex A.",
        bn_step1_desc="ভূমি BC = 7.8 সেমি এঁকে B ও C থেকে 6.5 সেমি ব্যাসার্ধের বৃত্তচাপ কেটে শীর্ষবিন্দু A নির্ণয় করি।",
    )
    add_q(
        ex11_2,
        {
            "id": "ch11-ex11.2-q1vi",
            "number": "1(vi)",
            "category": "Construction",
            "question": r"Construct an isosceles triangle $\triangle ABC$ whose base is $7.8\text{ cm}$ and each of the equal sides is $6.5\text{ cm}$. Draw its incircle and measure the inradius.",
            "given": r"Isosceles $\triangle ABC$ with base $BC = 7.8\text{ cm}$ and equal sides $AB = AC = 6.5\text{ cm}$.",
            "formulaUsed": r"Altitude $h = \sqrt{b^2 - (a/2)^2}$, area $\Delta = \frac{1}{2}ah$, semi-perimeter $s = \frac{a+2b}{2}$, and inradius $r = \frac{\Delta}{s}$.",
            "steps": [
                r"**Step 1 (Construct isosceles $\triangle ABC$):** Draw $BC = 7.8\text{ cm}$. With compass radius $6.5\text{ cm}$ from $B$ and $C$, cut intersecting arcs above $BC$ at $A$ and join $AB, AC$.",
                r"**Step 2 (Bisect $\angle ABC$):** Construct internal angle bisector of $\angle ABC$ using compass arcs.",
                r"**Step 3 (Bisect $\angle ACB$ & locate $I$):** Construct internal angle bisector of $\angle ACB$; by symmetry, the intersection $I$ lies squarely on the altitude-median from $A$ to $BC$.",
                r"**Step 4 (Drop $ID \perp BC$):** Drop perpendicular $ID \perp BC$ (here $D$ is the exact midpoint of $BC$, $BD = DC = 3.9\text{ cm}$!).",
                r"**Step 5 (Draw incircle & verify exact $r$):** Draw circle $(I, ID)$ touching all three sides. Analytically, $(3.9, 5.2, 6.5) = 1.3 \times (3, 4, 5)$, so $h = 5.2\text{ cm}$, $\Delta = \frac{1}{2}(7.8)(5.2) = 20.28\text{ cm}^2$, $s = \frac{7.8 + 13}{2} = 10.4\text{ cm}$, $$r = \frac{20.28}{10.4} = 1.95\text{ cm exactly}.$$",
            ],
            "finalAnswer": r"The exact inradius is **$r = 1.95\text{ cm}$** (measured $\approx 2.0\text{ cm}$), with incentre $I$ on the symmetry altitude and foot $D$ at the midpoint of $BC$.",
            "diagram": diag,
            "pythonCheck": "h = sqrt(6.5**2 - 3.9**2); area = 0.5*7.8*h; s = (7.8+6.5+6.5)/2; r = area/s; assert isclose(h, 5.2) and isclose(r, 1.95)",
            "importance": make_rating(
                79, 5, "Q11 (5M Construction)", ["2018", "2021"],
                r"High-priority decimal isosceles incircle from Kose Dekhi 11.2 Q1(vi) featuring an exact scaled $(3, 4, 5)$ Pythagorean triple giving exact $h = 5.2\text{ cm}$ and $r = 1.95\text{ cm}$!",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 178 (Ex 11.2 Q1(vi)); verified exact rational altitude $h = 5.2\text{ cm}$, $\Delta = 20.28\text{ cm}^2$, and $r = 1.95\text{ cm}$."),
        },
        {
            "question": r"একটি সমদ্বিবাহু ত্রিভুজ অঙ্কন করি যার ভূমির দৈর্ঘ্য $7.8$ সেমি এবং সমান বাহু দুটির প্রত্যেকটির দৈর্ঘ্য $6.5$ সেমি। ত্রিভুজটির অন্তর্বৃত্ত অঙ্কন করে অন্তর্বৃত্তের ব্যাসার্ধের দৈর্ঘ্য মেপে লিখি।",
            "given": r"সমদ্বিবাহু ত্রিভুজ $\triangle ABC$, যার ভূমি $BC = 7.8$ সেমি এবং সমান বাহুদ্বয় $AB = AC = 6.5$ সেমি।",
            "formulaUsed": r"উচ্চতা $h = \sqrt{b^2 - (a/2)^2}$, ক্ষেত্রফল $\Delta = \frac{1}{2}ah$, অর্ধপরিসীমা $s = \frac{a+2b}{2}$ এবং $r = \frac{\Delta}{s}$।",
            "steps": [
                r"**ধাপ ১ (সমদ্বিবাহু $\triangle ABC$ অঙ্কন):** ভূমি $BC = 7.8$ সেমি আঁকি। $B$ ও $C$ থেকে $6.5$ সেমি ব্যাসার্ধের পরস্পরছেদী বৃত্তচাপ কেটে $A$ নির্ণয় করে $AB, AC$ যুক্ত করি।",
                r"**ধাপ ২ ($\angle ABC$ সমদ্বিখণ্ডন):** $\angle ABC$-এর অন্তঃসমদ্বিখণ্ডক অঙ্কন করি।",
                r"**ধাপ ৩ ($\angle ACB$ সমদ্বিখণ্ডন ও অন্তঃকেন্দ্র $I$):** $\angle ACB$-এর অন্তঃসমদ্বিখণ্ডক আঁকি; প্রতিসাম্যের কারণে ছেদবিন্দু $I$ ঠিক $A$ থেকে অঙ্কিত উচ্চতার উপর পড়ে।",
                r"**ধাপ ৪ ($ID \perp BC$ লম্ব অঙ্কন):** $I$ থেকে $BC$-এর উপর লম্ব $ID$ আঁকি (এখানে $D$ হল $BC$-এর মধ্যবিন্দু, $BD = DC = 3.9$ সেমি)।",
                r"**ধাপ ৫ (অন্তর্বৃত্ত অঙ্কন ও সঠিক $r$ যাচাই):** $I$ কেন্দ্র ও $ID$ ব্যাসার্ধ নিয়ে অন্তর্বৃত্ত আঁকি। গাণিতিকভাবে, $h = \sqrt{6.5^2 - 3.9^2} = \sqrt{27.04} = 5.2$ সেমি, $\Delta = \frac{1}{2} \times 7.8 \times 5.2 = 20.28$ বর্গসেমি, $s = 10.4$ সেমি, $$r = \frac{20.28}{10.4} = 1.95$$ অর্থাৎ অন্তর্ব্যাসার্ধ নিখুঁতভাবে $1.95$ সেমি (প্রায় $2.0$ সেমি)।",
            ],
            "finalAnswer": r"নির্ণেয় অন্তর্বৃত্তের ব্যাসার্ধ ঠিক **$r = 1.95$ সেমি** (স্কেলে মেপে প্রায় $2.0$ সেমি)।",
            "agentConsensus": r"কষে দেখি ১১.২ প্রশ্ন ১(vi)-এর অত্যন্ত সুন্দর সমদ্বিবাহু ত্রিভুজ — $(3.9, 5.2, 6.5)$ ত্রয়ীর কারণে $r = 1.95$ সেমি নিখুঁত মূলদ সংখ্যা আসে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৮ (কষে দেখি ১১.২ প্রশ্ন ১(vi)) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $h = 5.2$ সেমি এবং $r = 1.95$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.2 Q1(vii): Isosceles triangle, base 10 cm, one of equal angles 45° (Isosceles Right Triangle!)
    A, B, C = triangle_from_asa(10.0, 45.0, 45.0)
    diag, bn_meta, I, r, area = build_incircle_diagram(
        title="Incircle of Isosceles Right △ABC (Base 10 cm, Base Angles 45°)",
        caption="∠B = ∠C = 45° ⇒ ∠A = 90°, AB = AC = 5√2 ≈ 7.07 cm; exact inradius r = 5(√2 − 1) ≈ {r:.2f} cm.",
        bn_title="সমদ্বিবাহু সমকোণী △ABC-এর অন্তর্বৃত্ত (ভূমি 10 সেমি, ভূমি সংলগ্ন কোণ 45°)",
        bn_caption="∠B = ∠C = 45° ⇒ ∠A = 90°, AB = AC = 5√2 ≈ 7.07 সেমি; অন্তর্ব্যাসার্ধ r = 5(√2 − 1) ≈ {r:.2f} সেমি।",
        A=A, B=B, C=C,
        side_labels=("10 cm", "5√2 ≈ 7.07 cm", "5√2 ≈ 7.07 cm"),
        angle_markers_spec=[("B", "C", "A", "45°"), ("C", "A", "B", "45°")],
        right_angle_vertex="A",
        step1_desc="Draw base BC = 10 cm; construct ∠B = 45° and ∠C = 45° with compass (bisect 90°) so they meet at right-angled apex A.",
        bn_step1_desc="ভূমি BC = 10 সেমি এঁকে B ও C বিন্দুতে কম্পাসে 45° কোণ (90°-এর সমদ্বিখণ্ডক) এঁকে শীর্ষবিন্দু A (∠A = 90°) পাই।",
    )
    add_q(
        ex11_2,
        {
            "id": "ch11-ex11.2-q1vii",
            "number": "1(vii)",
            "category": "Construction",
            "question": r"Construct an isosceles triangle $\triangle ABC$ whose base is $10\text{ cm}$ and one of the equal base angles is $45^\circ$. Draw its incircle and measure the inradius.",
            "given": r"Isosceles $\triangle ABC$ with base $BC = 10\text{ cm}$ and $\angle ABC = \angle ACB = 45^\circ$ (so $\angle BAC = 90^\circ$).",
            "formulaUsed": r"Equal sides $AB = AC = \frac{10}{\sqrt{2}} = 5\sqrt{2}\text{ cm}$; right-triangle inradius $r = \frac{AB + AC - BC}{2} = 5(\sqrt{2} - 1)\text{ cm}$.",
            "steps": [
                r"**Step 1 (Construct isosceles right $\triangle ABC$):** Draw base $BC = 10\text{ cm}$. At both $B$ and $C$, construct $90^\circ$ with compass and bisect them to obtain $\angle ABC = 45^\circ$ and $\angle ACB = 45^\circ$; their rays meet at $A$ (automatically giving $\angle BAC = 90^\circ$!).",
                r"**Step 2 (Bisect $\angle ABC = 45^\circ$):** Construct the internal angle bisector of $\angle ABC$ ($22.5^\circ$ each).",
                r"**Step 3 (Bisect $\angle ACB = 45^\circ$ & locate $I$):** Construct the internal angle bisector of $\angle ACB$; the two bisectors intersect at incentre $I$.",
                r"**Step 4 (Drop $ID \perp BC$):** Drop perpendicular $ID \perp BC$ (foot $D$ is the midpoint of $BC$, $BD = DC = 5\text{ cm}$).",
                r"**Step 5 (Draw incircle & verify $r$):** Draw circle $(I, ID)$ touching all three sides. Analytically, $AB = AC = 5\sqrt{2} \approx 7.071\text{ cm}$, $$r = \frac{5\sqrt{2} + 5\sqrt{2} - 10}{2} = 5(\sqrt{2} - 1) \approx 5 \times 0.4142 = 2.07\text{ cm}.$$",
            ],
            "finalAnswer": r"Inradius $r = 5(\sqrt{2} - 1)\text{ cm} \approx 2.07\text{ cm}$ (measured $\approx 2.1\text{ cm}$).",
            "diagram": diag,
            "pythonCheck": "r = 5 * (sqrt(2) - 1); assert isclose(r, 2.071068, rel_tol=1e-4)",
            "importance": make_rating(
                77, 5, "Q11 (5M Construction)", ["2020", "2023"],
                r"Clever Kose Dekhi 11.2 Q1(vii) compass-only construction: base angles $45^\circ, 45^\circ$ automatically create an isosceles right triangle with exact inradius $5(\sqrt{2} - 1) \approx 2.07\text{ cm}$.",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 178 (Ex 11.2 Q1(vii)); verified $\angle A = 90^\circ$, $AB = AC = 5\sqrt{2}\text{ cm}$, and $r = 5(\sqrt{2}-1) \approx 2.0711\text{ cm}$."),
        },
        {
            "question": r"একটি সমদ্বিবাহু ত্রিভুজ অঙ্কন করি যার ভূমির দৈর্ঘ্য $10$ সেমি এবং সমান কোণের একটির পরিমাপ $45^\circ$। ত্রিভুজটির অন্তর্বৃত্ত অঙ্কন করে অন্তর্বৃত্তের ব্যাসার্ধের দৈর্ঘ্য মেপে লিখি।",
            "given": r"সমদ্বিবাহু ত্রিভুজ $\triangle ABC$, যার ভূমি $BC = 10$ সেমি এবং $\angle ABC = \angle ACB = 45^\circ$ (সুতরাং $\angle BAC = 90^\circ$)।",
            "formulaUsed": r"সমান বাহু $AB = AC = 5\sqrt{2}$ সেমি; সমকোণী ত্রিভুজের অন্তর্ব্যাসার্ধ $r = \frac{AB + AC - BC}{2} = 5(\sqrt{2} - 1)$ সেমি।",
            "steps": [
                r"**ধাপ ১ (সমদ্বিবাহু সমকোণী $\triangle ABC$ অঙ্কন):** ভূমি $BC = 10$ সেমি আঁকি। $B$ ও $C$ বিন্দুতে কম্পাসে $90^\circ$ এঁকে সমদ্বিখণ্ডিত করে $\angle ABC = 45^\circ$ ও $\angle ACB = 45^\circ$ অঙ্কন করি; রশ্মিদ্বয়ের ছেদবিন্দু $A$ ($\angle BAC = 90^\circ$)।",
                r"**ধাপ ২ ($\angle ABC$ সমদ্বিখণ্ডন):** $\angle ABC = 45^\circ$-এর অন্তঃসমদ্বিখণ্ডক অঙ্কন করি।",
                r"**ধাপ ৩ ($\angle ACB$ সমদ্বিখণ্ডন ও অন্তঃকেন্দ্র $I$):** $\angle ACB = 45^\circ$-এর অন্তঃসমদ্বিখণ্ডক এঁকে ছেদবিন্দু $I$ চিহ্নিত করি।",
                r"**ধাপ ৪ ($ID \perp BC$ লম্ব অঙ্কন):** $I$ থেকে $BC$-এর উপর লম্ব $ID$ অঙ্কন করি ($D$ হল $BC$-এর মধ্যবিন্দু)।",
                r"**ধাপ ৫ (অন্তর্বৃত্ত অঙ্কন ও $r$ পরিমাপ):** $I$ কেন্দ্র ও $ID$ ব্যাসার্ধ নিয়ে অন্তর্বৃত্ত আঁকি। গাণিতিকভাবে, $AB = AC = 5\sqrt{2}$ সেমি, $$r = \frac{5\sqrt{2} + 5\sqrt{2} - 10}{2} = 5(\sqrt{2} - 1) \approx 2.07$$ অর্থাৎ অন্তর্ব্যাসার্ধ প্রায় $2.1$ সেমি।",
            ],
            "finalAnswer": r"নির্ণেয় অন্তর্বৃত্তের ব্যাসার্ধ $r = 5(\sqrt{2} - 1)$ সেমি $\approx 2.07$ সেমি (স্কেলে মেপে প্রায় $2.1$ সেমি)।",
            "agentConsensus": r"কষে দেখি ১১.২ প্রশ্ন ১(vii)-এর সম্পূর্ণ কম্পাস-ভিত্তিক সমদ্বিবাহু সমকোণী অন্তর্বৃত্ত অনুশীলন — $45^\circ$ অবশ্যই কম্পাসে আঁকতে হবে।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৮ (কষে দেখি ১১.২ প্রশ্ন ১(vii)) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $r = 5(\sqrt{2}-1) \approx 2.0711$ সেমি সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    # 11.2 Q1(viii): Equilateral triangle side 7 cm — BOTH circumcircle AND incircle, verify R = 2r!
    diag, bn_meta, R_eq, r_eq = build_equilateral_both_circles_diagram(7.0)
    add_q(
        ex11_2,
        {
            "id": "ch11-ex11.2-q1viii",
            "number": "1(viii)",
            "category": "Construction",
            "question": r"Construct an equilateral triangle $\triangle ABC$ of side $7\text{ cm}$. Draw both the circumcircle and the incircle of this triangle, measure the lengths of the circumradius and inradius with a scale, and state whether there is any relation between them.",
            "given": r"Equilateral $\triangle ABC$ with $AB = BC = CA = 7\text{ cm}$.",
            "formulaUsed": r"In an equilateral triangle of side $a$, $R = \frac{a}{\sqrt{3}}$ and $r = \frac{a}{2\sqrt{3}}$, so $R = 2r$ (and circumcentre $\equiv$ incentre).",
            "steps": [
                r"**Step 1 (Construct equilateral $\triangle ABC$):** Draw $BC = 7\text{ cm}$. With compass radius $7\text{ cm}$ from $B$ and $C$, cut intersecting arcs at $A$ and join $AB, AC$.",
                r"**Step 2 (Draw bisectors of $BC$ & $AB$):** Construct perpendicular bisectors of $BC$ (passing through $A$ and midpoint $D$) and $AB$ (passing through $C$ and midpoint $M$). In an equilateral triangle, perpendicular bisectors of sides are ALSO the internal angle bisectors and medians!",
                r"**Step 3 (Locate common centre $O$):** Mark their intersection as $O$. Notice that $O$ is **simultaneously the circumcentre and the incentre** (the two circles are **concentric**!), and $OD \perp BC$ gives the inradius while $OA$ gives the circumradius.",
                r"**Step 4 (Draw the incircle):** With centre $O$ and compass radius $OD$, draw the incircle touching all three sides internally. Measuring gives $r \approx 2.0\text{ cm}$ (exact: $r = \frac{7}{2\sqrt{3}} \approx 2.021\text{ cm}$).",
                r"**Step 5 (Draw the circumcircle & state relation):** With the SAME centre $O$ and compass radius $OA$, draw the circumcircle passing through $A, B, C$. Measuring gives $R \approx 4.0\text{ cm}$ (exact: $R = \frac{7}{\sqrt{3}} \approx 4.041\text{ cm}$). Hence, **the circumradius is exactly twice the inradius**: $$R = 2r \iff R : r = 2 : 1.$$",
            ],
            "finalAnswer": r"Circumradius $R = \frac{7}{\sqrt{3}}\text{ cm} \approx 4.04\text{ cm}$ (measured $\approx 4.0\text{ cm}$) and inradius $r = \frac{7}{2\sqrt{3}}\text{ cm} \approx 2.02\text{ cm}$ (measured $\approx 2.0\text{ cm}$). **Relation:** The circumcircle and incircle are concentric, and **$R = 2r$** (circumradius is twice the inradius; area ratio $4 : 1$).",
            "diagram": diag,
            "pythonCheck": "R = 7 / sqrt(3); r = 7 / (2 * sqrt(3)); assert isclose(R, 2 * r) and isclose(R, 4.04145, rel_tol=1e-4) and isclose(r, 2.02073, rel_tol=1e-4)",
            "importance": make_rating(
                89, 5, "Q11 (5M Construction)", ["2017", "2021", "2024"],
                r"Must-Do WBBSE Board Classic! Tests BOTH circumcircle and incircle in a single figure AND proves $R = 2r$ (a super-frequent 1M MCQ and 2M VSA identity in Madhyamik!).",
            ),
            "verification": make_verification(r"Verbatim from WBBSE Ganit Prakash p. 178 (Ex 11.2 Q1(viii)); verified concentric centre $O = I$, $R = 7/\sqrt{3} \approx 4.0415\text{ cm}$, $r = 7/(2\sqrt{3}) \approx 2.0207\text{ cm}$, and $R = 2r$."),
        },
        {
            "question": r"$7$ সেমি বাহুবিশিষ্ট সমবাহু ত্রিভুজ অঙ্কন করি। ওই ত্রিভুজের পরিবৃত্ত ও অন্তর্বৃত্ত অঙ্কন করে স্কেলের সাহায্যে পরিব্যাসার্ধের ও অন্তঃব্যাসার্ধের দৈর্ঘ্য নির্ণয় করি এবং তাদের মধ্যে কোনো সম্পর্ক আছে কিনা লিখি।",
            "given": r"সমবাহু ত্রিভুজ $\triangle ABC$, যার প্রতিটি বাহুর দৈর্ঘ্য $AB = BC = CA = 7$ সেমি।",
            "formulaUsed": r"$a$ বাহুবিশিষ্ট সমবাহু ত্রিভুজের পরিব্যাসার্ধ $R = \frac{a}{\sqrt{3}}$ এবং অন্তর্ব্যাসার্ধ $r = \frac{a}{2\sqrt{3}}$, সুতরাং $R = 2r$ (এবং পরিকেন্দ্র ও অন্তঃকেন্দ্র একই বিন্দু)।",
            "steps": [
                r"**ধাপ ১ ($7$ সেমি বাহুর সমবাহু $\triangle ABC$ অঙ্কন):** $BC = 7$ সেমি এঁকে $B$ ও $C$ থেকে $7$ সেমি ব্যাসার্ধের বৃত্তচাপ কেটে $A$ নির্ণয় করে সমবাহু $\triangle ABC$ সম্পূর্ণ করি।",
                r"**ধাপ ২ ($BC$ ও $AB$-এর লম্ব সমদ্বিখণ্ডক অঙ্কন):** $BC$ বাহুর লম্ব সমদ্বিখণ্ডক ($A$ ও মধ্যবিন্দু $D$ গামী) এবং $AB$ বাহুর লম্ব সমদ্বিখণ্ডক ($C$ ও মধ্যবিন্দু $M$ গামী) আঁকি। সমবাহু ত্রিভুজে এগুলিই কোণের অন্তঃসমদ্বিখণ্ডক ও মধ্যমা!",
                r"**ধাপ ৩ (সাধারণ কেন্দ্র $O$ চিহ্নিতকরণ):** লম্ব সমদ্বিখণ্ডক দুটির ছেদবিন্দু $O$ চিহ্নিত করি। এখানে $O$-ই একইসঙ্গে পরিকেন্দ্র ও অন্তঃকেন্দ্র (অর্থাৎ পরিবৃত্ত ও অন্তর্বৃত্ত **এককেন্দ্রীয়**), $OD \perp BC$ হল অন্তর্ব্যাসার্ধ এবং $OA$ হল পরিব্যাসার্ধ।",
                r"**ধাপ ৪ (অন্তর্বৃত্ত অঙ্কন ও পরিমাপ):** $O$ কেন্দ্র ও $OD$ ব্যাসার্ধ নিয়ে তিনটি বাহু স্পর্শকারী অন্তর্বৃত্ত আঁকি। স্কেলে মেপে পাই $r \approx 2.0$ সেমি (সঠিক মান $r = \frac{7}{2\sqrt{3}} \approx 2.021$ সেমি)।",
                r"**ধাপ ৫ (পরিবৃত্ত অঙ্কন, পরিমাপ ও সম্পর্ক):** একই কেন্দ্র $O$ ও $OA$ ব্যাসার্ধ নিয়ে $A, B, C$ গামী পরিবৃত্ত আঁকি। স্কেলে মেপে পাই $R \approx 4.0$ সেমি (সঠিক মান $R = \frac{7}{\sqrt{3}} \approx 4.041$ সেমি)। সুতরাং তাদের সম্পর্ক হল — **পরিব্যাসার্ধ সর্বদা অন্তর্ব্যাসার্ধের দ্বিগুণ**: $$R = 2r \iff R : r = 2 : 1$$",
            ],
            "finalAnswer": r"পরিব্যাসার্ধ $R = \frac{7}{\sqrt{3}}$ সেমি $\approx 4.04$ সেমি (স্কেলে মেপে প্রায় $4.0$ সেমি) এবং অন্তর্ব্যাসার্ধ $r = \frac{7}{2\sqrt{3}}$ সেমি $\approx 2.02$ সেমি (স্কেলে মেপে প্রায় $2.0$ সেমি)। **সম্পর্ক:** পরিবৃত্ত ও অন্তর্বৃত্ত এককেন্দ্রীয় এবং **$R = 2r$** (পরিব্যাসার্ধ, অন্তর্ব্যাসার্ধের দ্বিগুণ)।",
            "agentConsensus": r"মাধ্যমিক প্রশ্ন ১১-এর শীর্ষস্থানীয় অবশ্যপাঠ্য সম্পাদ্য! একই চিত্রে পরিবৃত্ত ও অন্তর্বৃত্ত অঙ্কন এবং $R = 2r$ সম্পর্কটি ১ ও ২ নম্বরের প্রশ্নেও অত্যন্ত প্রিয়।",
            "auditNote": r"সরকারি গণিত প্রকাশ পৃষ্ঠা ১৭৮ (কষে দেখি ১১.২ প্রশ্ন ১(viii)) থেকে হুবহু গৃহীত; পাইথন যাচাইয়ে $R = 7/\sqrt{3} \approx 4.0415$ সেমি, $r = 7/(2\sqrt{3}) \approx 2.0207$ সেমি এবং $R = 2r$ সম্পূর্ণ সঠিক।",
        },
        bn_meta,
    )

    ch11_en = {
        "id": 11,
        "slug": "construction-circumcircle-incircle",
        "title": "Construction: Circumcircle & Incircle of a Triangle",
        "bengaliTitle": "সম্পাদ্য: ত্রিভুজের পরিবৃত্ত ও অন্তর্বৃত্ত অঙ্কন",
        "branch": "Construction",
        "madhyamikWeightage": "5 Marks (Q11)",
        "overview": "Complete 100% WBBSE Ganit Prakash Chapter 11 coverage — EVERY question and sub-part from Kose Dekhi 11.1 (Circumcircle, Q1(i)–(vi) & Q2–Q6) and Kose Dekhi 11.2 (Incircle, Q1(i)–(viii)) — each with an exact Python-computed 5-step animated Compass Construction Player.",
        "keyFormulas": [
            {
                "label": "Circumcentre & Circumradius",
                "latex": r"R = \frac{abc}{4\Delta} = \frac{a}{2\sin A}",
                "note": r"Circumcentre $O$ = intersection of perpendicular bisectors of any two sides.",
            },
            {
                "label": "Incentre & Inradius",
                "latex": r"r = \frac{\Delta}{s}, \quad s = \frac{a+b+c}{2}",
                "note": r"Incentre $I$ = intersection of internal angle bisectors; always drop $ID \perp BC$ for exact radius $r$.",
            },
            {
                "label": "Right-Angled Triangle Special Formulas",
                "latex": r"R = \frac{c}{2}, \qquad r = \frac{a + b - c}{2}",
                "note": r"For right $\triangle$ with legs $a, b$ and hypotenuse $c$, circumcentre is the midpoint of $c$.",
            },
            {
                "label": "Equilateral Triangle Relation",
                "latex": r"R = \frac{a}{\sqrt{3}}, \quad r = \frac{a}{2\sqrt{3}} \implies R = 2r",
                "note": r"In an equilateral triangle, circumcentre, incentre, and centroid coincide.",
            },
            {
                "label": "Position of Circumcentre vs Incentre",
                "latex": r"\text{Acute: } O \text{ inside} \mid \text{Right: } O \text{ on hyp.} \mid \text{Obtuse: } O \text{ outside}",
                "note": r"Incentre $I$ ALWAYS lies strictly inside every triangle.",
            },
        ],
        "exercises": [
            {
                "id": "11.1",
                "title": "Kose Dekhi 11.1",
                "bengaliTitle": "কষে দেখি ১১.১",
                "topic": "Construction of Circumcircle of a Triangle (ত্রিভুজের পরিবৃত্ত অঙ্কন)",
                "questions": ex11_1,
            },
            {
                "id": "11.2",
                "title": "Kose Dekhi 11.2",
                "bengaliTitle": "কষে দেখি ১১.২",
                "topic": "Construction of Incircle of a Triangle (ত্রিভুজের অন্তর্বৃত্ত অঙ্কন)",
                "questions": ex11_2,
            },
        ],
    }

    ch11_bn = {
        "chapterId": 11,
        "overview": r"পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদের গণিত প্রকাশ অধ্যায় ১১-এর ১০০% সম্পূর্ণ সমাধান — কষে দেখি ১১.১ (পরিবৃত্ত অঙ্কন, প্রশ্ন ১(i)–(vi) ও প্রশ্ন ২–৬) এবং কষে দেখি ১১.২ (অন্তর্বৃত্ত অঙ্কন, প্রশ্ন ১(i)–(viii))-এর প্রতিটি প্রশ্ন ও উপ-প্রশ্ন, ৫-ধাপের অ্যানিমেটেড কম্পাস অঙ্কন প্লেয়ারসহ।",
        "madhyamikWeightage": r"৫ নম্বর (প্রশ্ন ১১)",
        "keyFormulas": [
            {"label": r"পরিকেন্দ্র ও পরিব্যাসার্ধ", "note": r"পরিকেন্দ্র $O$ = যেকোনো দুটি বাহুর লম্ব সমদ্বিখণ্ডকদ্বয়ের ছেদবিন্দু।"},
            {"label": r"অন্তঃকেন্দ্র ও অন্তর্ব্যাসার্ধ", "note": r"অন্তঃকেন্দ্র $I$ = ত্রিভুজের দুটি কোণের অন্তঃসমদ্বিখণ্ডকদ্বয়ের ছেদবিন্দু; সঠিক ব্যাসার্ধ $r$ পাওয়ার জন্য সর্বদা $ID \perp BC$ লম্ব অঙ্কন করতে হয়।"},
            {"label": r"সমকোণী ত্রিভুজের বিশেষ সূত্র", "note": r"সমকোণ সংলগ্ন বাহুদ্বয় $a, b$ এবং অতিভুজ $c$ বিশিষ্ট সমকোণী ত্রিভুজের পরিকেন্দ্র সর্বদা অতিভুজ $c$-এর মধ্যবিন্দুতে অবস্থিত।"},
            {"label": r"সমবাহু ত্রিভুজের সম্পর্ক", "note": r"সমবাহু ত্রিভুজের ক্ষেত্রে পরিকেন্দ্র, অন্তঃকেন্দ্র এবং ভরকেন্দ্র একই বিন্দুতে সমাপতিত হয় এবং $R = 2r$।"},
            {"label": r"পরিকেন্দ্র বনাম অন্তঃকেন্দ্রের অবস্থান", "note": r"সূক্ষ্মকোণী ত্রিভুজের পরিকেন্দ্র ভিতরে, সমকোণীর অতিভুজের মধ্যবিন্দুতে এবং স্থূলকোণীর বাহিরে থাকে; কিন্তু অন্তঃকেন্দ্র $I$ সর্বদাই ভিতরে অবস্থিত।"},
        ],
        "exercises": {
            "11.1": {"title": r"কষে দেখি ১১.১", "topic": r"ত্রিভুজের পরিবৃত্ত অঙ্কন"},
            "11.2": {"title": r"কষে দেখি ১১.২", "topic": r"ত্রিভুজের অন্তর্বৃত্ত অঙ্কন"},
        },
        "questions": bn_qs,
    }

    return ch11_en, ch11_bn
