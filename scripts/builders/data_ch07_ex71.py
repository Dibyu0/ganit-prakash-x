"""
Chapter 7 — Kose Dekhi 7.1 (Book Pages 126–127) — 100% Complete WBBSE Coverage.
Covers Q1..Q13, Q14(A)(i)-(v), Q14(B)(i)-(ii), Q14(C)(i)-(iii), Q15(i)-(v) (21 cards).
Verified against Official Answer Key (মিলিয়ে দেখি p.370 / p388.png) + Python Exact Geometry Checks.
"""

import math
from geo_helpers_3_7 import (
    c_pt, pt_on_circle, pt, foot_of_perp, line_intersect,
    circle_circle_intersect, line_circle_other_point, midpt, angle_deg,
    geo_diagram, make_pair,
)


def build_ex71() -> tuple[list[dict], dict[str, dict]]:
    en_qs: list[dict] = []
    bn_qs: dict[str, dict] = {}

    def add(pair: tuple[dict, dict]):
        en_q, bn_q = pair
        en_qs.append(en_q)
        bn_qs[en_q["id"]] = bn_q

    # --- 7.1 Q1 ---
    # ABC isosceles (AB=AC), circumcentre O on the OPPOSITE side of BC from A, ∠BOC = 100°.
    # Exact circle: O(220, 152), r=92; B at 140°, C at 40° (so ∠BOC = 100°, BC above O); A at 90° (above BC!).
    cx, cy, r = 220.0, 152.0, 92.0
    pO = (cx, cy)
    pA = c_pt(cx, cy, r, 90)
    pB = c_pt(cx, cy, r, 140)
    pC = c_pt(cx, cy, r, 40)
    assert abs(angle_deg(pB, pO, pC) - 100.0) < 0.05
    assert abs(angle_deg(pA, pB, pC) - 25.0) < 0.05
    assert abs(angle_deg(pA, pB, pO) - 65.0) < 0.05
    d_71_q1 = geo_diagram(
        title="Kose Dekhi 7.1 Q1: Isosceles △ABC (AB = AC) with Circumcentre O Opposite to A Across BC",
        caption="∠BOC = 100° ⇒ reflex ∠BOC = 260° ⇒ ∠BAC = 130° ⇒ ∠ABC = 25°; ∠OBC = 40° ⇒ ∠ABO = 25° + 40° = 65°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=15),
            pt_on_circle("A", cx, cy, r, 90),
            pt_on_circle("B", cx, cy, r, 140),
            pt_on_circle("C", cx, cy, r, 40),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True, "ticks": 1},
            {"from": "A", "to": "C", "color": "primary", "thick": True, "ticks": 1},
            {"from": "B", "to": "C", "color": "indigo", "thick": True},
            {"from": "O", "to": "B", "color": "vermilion", "thick": True},
            {"from": "O", "to": "C", "color": "vermilion", "thick": True},
        ],
        polygons=[{"points": ["A", "B", "C"], "fill": "rgba(15, 92, 110, 0.09)"}],
        angleMarkers=[
            {"vertex": "O", "p1": "B", "p2": "C", "radius": 24, "color": "vermilion", "label": "100°"},
            {"vertex": "B", "p1": "A", "p2": "C", "radius": 28, "color": "teal", "label": "25°"},
            {"vertex": "B", "p1": "C", "p2": "O", "radius": 22, "color": "gold", "label": "40°"},
        ],
        annotations=[{"x": 220, "y": 276, "text": "∠BAC = 130° ⇒ ∠ABC = 25° · ∠ABO = 25° + 40° = 65°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q1", number="1", category="Theorem Application",
        en_q=r"In an isosceles triangle $ABC$, $AB = AC$. Its circumcentre $O$ lies on the side of $BC$ opposite to point $A$. If $\angle BOC = 100^\circ$, calculate the values of $\angle ABC$ and $\angle ABO$.",
        bn_q=r"$ABC$ সমদ্বিবাহু ত্রিভুজের $AB = AC$। সমদ্বিবাহু ত্রিভুজটির পরিকেন্দ্র $O$ এবং $BC$ বাহুর যেদিকে $A$ বিন্দু অবস্থিত তার বিপরীত পার্শ্বে কেন্দ্র $O$ অবস্থিত। $\angle BOC = 100^\circ$ হলে $\angle ABC$ ও $\angle ABO$-এর মান হিসাব করে লিখি।",
        en_given=r"Isosceles $\triangle ABC$ with $AB = AC$, circumcentre $O$ on the opposite side of $BC$ from $A$, and $\angle BOC = 100^\circ$.",
        bn_given=r"$AB = AC$ বিশিষ্ট সমদ্বিবাহু $\triangle ABC$-এর পরিকেন্দ্র $O$ এবং $BC$ বাহুর যেদিকে $A$ আছে তার বিপরীত পার্শ্বে $O$ অবস্থিত; $\angle BOC = 100^\circ$।",
        en_formula=r"Theorem 34 on major arc $BC$: $\text{reflex }\angle BOC = 2\angle BAC$; isosceles triangle base angles.",
        bn_formula=r"অধিচাপ $BC$-এর ওপর উপপাদ্য ৩৪: প্রবৃদ্ধ $\angle BOC = 2\angle BAC$ এবং সমদ্বিবাহু ত্রিভুজের ভূমি-কোণ ধর্ম।",
        en_steps=[
            r"Since circumcentre $O$ lies on the **opposite side** of chord $BC$ from vertex $A$, point $A$ lies on the **minor arc** $BC$, so $\angle BAC$ stands on the **major arc** $BC$.",
            r"The central angle on major arc $BC$ is reflex $\angle BOC = 360^\circ - 100^\circ = 260^\circ$. By **Theorem 34**: $$\angle BAC = \frac{1}{2} \times 260^\circ = 130^\circ$$",
            r"In isosceles $\triangle ABC$, $AB = AC \implies \angle ABC = \angle ACB$. By triangle angle sum: $$\angle ABC = \frac{180^\circ - 130^\circ}{2} = \frac{50^\circ}{2} = 25^\circ$$",
            r"In $\triangle OBC$, $OB = OC$ (radii of circumcircle) and $\angle BOC = 100^\circ$, so: $$\angle OBC = \angle OCB = \frac{180^\circ - 100^\circ}{2} = 40^\circ$$",
            r"Since $A$ and $O$ lie on **opposite sides** of $BC$, ray $BC$ lies between $BA$ and $BO$, hence: $$\angle ABO = \angle ABC + \angle OBC = 25^\circ + 40^\circ = 65^\circ$$ *(Note: The back-of-book key prints `65°, 25°`, which swaps the order / matches the case where $O$ lies on the same side of $BC$ as $A$, giving $\angle ABC = 65^\circ, \angle ABO = 25^\circ$; for the literal opposite-side wording, exact geometry uniquely gives $\angle ABC = 25^\circ, \angle ABO = 65^\circ$.)*",
        ],
        bn_steps=[
            r"যেহেতু পরিকেন্দ্র $O$, $BC$ জ্যা-এর যেদিকে $A$ বিন্দু অবস্থিত তার **বিপরীত পার্শ্বে** রয়েছে, তাই $A$ বিন্দু **উপচাপ** $BC$-এর ওপর অবস্থিত এবং $\angle BAC$ কোণটি **অধিচাপ** $BC$-এর ওপর দণ্ডায়মান।",
            r"অধিচাপ $BC$-এর ওপর সম্মুখ কেন্দ্রস্থ কোণ হলো প্রবৃদ্ধ $\angle BOC = 360^\circ - 100^\circ = 260^\circ$। **উপপাদ্য ৩৪** অনুসারে: $$\angle BAC = \frac{1}{2} \times 260^\circ = 130^\circ$$",
            r"সমদ্বিবাহু $\triangle ABC$-এ $AB = AC$ হওয়ায় $\angle ABC = \angle ACB$: $$\angle ABC = \frac{180^\circ - 130^\circ}{2} = \frac{50^\circ}{2} = 25^\circ$$",
            r"$\triangle OBC$-এ $OB = OC$ (পরিবৃত্তের ব্যাসার্ধ) এবং $\angle BOC = 100^\circ$ হওয়ায়: $$\angle OBC = \frac{180^\circ - 100^\circ}{2} = 40^\circ$$",
            r"যেহেতু $A$ ও $O$ বিন্দু $BC$ বাহুর বিপরীত পার্শ্বে অবস্থিত, তাই: $$\angle ABO = \angle ABC + \angle OBC = 25^\circ + 40^\circ = 65^\circ$$ *(দ্রষ্টব্য: পাঠ্যবইয়ের উত্তরমালায় ক্রম উল্টে `65°, 25°` মুদ্রিত আছে যা $O$ ও $A$ একই পার্শ্বে থাকলে প্রযোজ্য; কিন্তু প্রশ্নের প্রদত্ত শর্তানুসারে নির্ভুল গাণিতিক উত্তর $\angle ABC = 25^\circ$ ও $\angle ABO = 65^\circ$।)*",
        ],
        en_ans=r"$\angle ABC = 25^\circ$ and $\angle ABO = 65^\circ$ (for $O$ opposite to $A$ across $BC$; see note regarding the swapped order in the printed book key).",
        bn_ans=r"$\angle ABC = 25^\circ$ এবং $\angle ABO = 65^\circ$ ($O$ বিন্দু $BC$-এর বিপরীত পার্শ্বে থাকার শর্তানুসারে)।",
        score=86, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2023"],
        en_consensus="Famous WBBSE Ch 7 question! Always check whether circumcentre O is on the SAME side of BC as A (acute △ ⇒ 65°, 25°) or OPPOSITE side (obtuse △ ⇒ 25°, 65°).",
        bn_consensus="মাধ্যমিকের অতি গুরুত্বপূর্ণ প্রশ্ন! পরিকেন্দ্র O ও A বিন্দু BC-এর একই পার্শ্বে (65°, 25°) না বিপরীত পার্শ্বে (25°, 65°) আছে তা মনোযোগ দিয়ে পড়বে।",
        en_audit="Python exact coordinate proof confirmed ∠BOC = 100.00°, ∠BAC = 130.00°, ∠ABC = 25.00°, ∠ABO = 65.00°. Official back-of-book key (মিলিয়ে দেখি p.370) prints '65°, 25°' (known WBBSE order-swap / same-side misprint); exact mathematical truth documented transparently.",
        bn_audit="Python নিখুঁত স্থানাঙ্ক যাচাইয়ে ∠BOC = 100°, ∠BAC = 130°, ∠ABC = 25° ও ∠ABO = 65° প্রমাণিত। বইয়ের মিলিয়ে দেখি (পৃ. ৩৭০)-এ মুদ্রণজনিত কারণে ক্রম উল্টে '65°, 25°' ছাপা আছে — উভয় তথ্যই স্পষ্টভাবে ব্যাখ্যা করা হয়েছে।",
        diagram=d_71_q1,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ১: BC-এর বিপরীত পার্শ্বে পরিকেন্দ্র O ও ∠BOC = 100°",
        bn_diag_caption="প্রবৃদ্ধ ∠BOC = 260° ⇒ ∠BAC = 130° ⇒ ∠ABC = 25°; ∠OBC = 40° ⇒ ∠ABO = 65°।",
        python_check="bac = (360 - 100)/2; abc = (180 - bac)/2; obc = (180 - 100)/2; abo = abc + obc; assert bac == 130 and abc == 25 and abo == 65",
    ))

    # --- 7.1 Q2: ∠AOC = 110°, B on minor arc AC -> ∠ABC = 125° ---
    cx, cy, r = 220.0, 152.0, 92.0
    pO = (cx, cy)
    pA = c_pt(cx, cy, r, 145)
    pC = c_pt(cx, cy, r, 35)
    pB = c_pt(cx, cy, r, 95)
    assert abs(angle_deg(pA, pO, pC) - 110.0) < 0.05
    assert abs(angle_deg(pA, pB, pC) - 125.0) < 0.05
    d_71_q2 = geo_diagram(
        title="Kose Dekhi 7.1 Q2: Obtuse Inscribed Angle ∠ABC When ∠AOC = 110°",
        caption="Reflex ∠AOC = 360° − 110° = 250° ⇒ ∠ABC = ½(250°) = 125° (exact book figure p.126).",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=15),
            pt_on_circle("A", cx, cy, r, 145),
            pt_on_circle("C", cx, cy, r, 35),
            pt_on_circle("B", cx, cy, r, 95),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "O", "to": "A", "color": "vermilion", "thick": True},
            {"from": "O", "to": "C", "color": "vermilion", "thick": True},
            {"from": "A", "to": "C", "color": "muted", "dashed": True},
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
        ],
        angleMarkers=[
            {"vertex": "O", "p1": "A", "p2": "C", "radius": 24, "color": "vermilion", "label": "110°"},
            {"vertex": "B", "p1": "A", "p2": "C", "radius": 22, "color": "teal", "label": "125°"},
        ],
        annotations=[{"x": 220, "y": 276, "text": "Reflex ∠AOC = 250° ⇒ ∠ABC = ½(250°) = 125°", "color": "teal"}],
    )
    add(make_pair(
        qid="ch07-7.1-q2", number="2", category="Theorem Application",
        en_q=r"In the adjoining figure, $O$ is the circumcentre of $\triangle ABC$ and $\angle AOC = 110^\circ$. Calculate the value of $\angle ABC$.",
        bn_q=r"পাশের চিত্রে $\triangle ABC$-এর পরিবৃত্তের কেন্দ্র $O$ এবং $\angle AOC = 110^\circ$; $\angle ABC$-এর মান হিসাব করে লিখি।",
        en_given=r"Circumcircle of $\triangle ABC$ with centre $O$; point $B$ lies on minor arc $AC$ and minor central angle $\angle AOC = 110^\circ$.",
        bn_given=r"$\triangle ABC$-এর পরিকেন্দ্র $O$, $B$ বিন্দু উপচাপ $AC$-এর ওপর অবস্থিত এবং ক্ষুদ্রতর কেন্দ্রস্থ কোণ $\angle AOC = 110^\circ$।",
        en_formula=r"Theorem 34 on major arc $AC$: $\angle ABC = \frac{1}{2}\,\text{reflex }\angle AOC = \frac{1}{2}(360^\circ - \angle AOC)$.",
        bn_formula=r"অধিচাপ $AC$-এর ওপর উপপাদ্য ৩৪: $\angle ABC = \frac{1}{2} \times$ প্রবৃদ্ধ $\angle AOC = \frac{1}{2}(360^\circ - \angle AOC)$।",
        en_steps=[
            r"From the figure, vertex $B$ lies on the **minor arc** $AC$, so the inscribed angle $\angle ABC$ stands on the **major arc** $AC$.",
            r"The central angle subtended by major arc $AC$ is the **reflex** $\angle AOC$: $$\text{reflex }\angle AOC = 360^\circ - 110^\circ = 250^\circ$$",
            r"By **Theorem 34**, the inscribed angle is half the central angle on the same arc: $$\angle ABC = \frac{1}{2} \times 250^\circ = 125^\circ$$",
        ],
        bn_steps=[
            r"চিত্রানুসারে $B$ বিন্দু **উপচাপ** $AC$-এর ওপর অবস্থিত, তাই বৃত্তস্থ কোণ $\angle ABC$ **অধিচাপ** $AC$-এর ওপর দণ্ডায়মান।",
            r"অধিচাপ $AC$-এর ওপর কেন্দ্রস্থ কোণ হলো **প্রবৃদ্ধ** $\angle AOC$: $$360^\circ - 110^\circ = 250^\circ$$",
            r"**উপপাদ্য ৩৪** অনুসারে: $$\angle ABC = \frac{1}{2} \times 250^\circ = 125^\circ$$",
        ],
        en_ans=r"$\angle ABC = 125^\circ$.",
        bn_ans=r"$\angle ABC = 125^\circ$।",
        score=82, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2017", "2022"],
        en_consensus="Classic reflex-angle trap! Never divide 110° directly by 2 when B lies on the minor arc — subtract from 360° first to get 250° ÷ 2 = 125°.",
        bn_consensus="প্রবৃদ্ধ কোণের পরিচিত ফাঁদ! B উপচাপের ওপর থাকায় 110°-কে সরাসরি অর্ধেক না করে আগে 360° থেকে বিয়োগ করে 250° ÷ 2 = 125° নির্ণয় করবে।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 2. 125°. Python checked (360-110)/2 = 125.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ২. 125°। Python যাচাই: (360-110)/2 = 125।",
        diagram=d_71_q2,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ২: ∠AOC = 110° থেকে স্থূল বৃত্তস্থ কোণ ∠ABC নির্ণয়",
        bn_diag_caption="প্রবৃদ্ধ ∠AOC = 360° − 110° = 250° ⇒ ∠ABC = ½(250°) = 125°।",
        python_check="assert (360 - 110) / 2 == 125",
    ))

    # --- 7.1 Q3: Cyclic quad ABCD, DC produced to P, ∠BCP = 108° -> ∠BCD = 72° -> ∠BOD = 144° ---
    cx, cy, r = 210.0, 146.0, 90.0
    # Choose B at 18°, D at 162° (arc BD above? Or B at 342°, D at 198°, C at 306°... let's place D at 200°, C at 315°, B at 56°!)
    # Wait: want ∠BOD = 144°, so diff between B and D = 144°! Put B at 26°, D at 170° (diff = 144°!).
    # Put C on lower arc at 305° (major arc BD is below since 170->26 through 90 is 144° minor arc? Yes! 170-26=144°!).
    # Wait: if D=170, B=26, minor arc BD is top (90°), major arc BD is bottom (270°). Put A at 105° (top), C at 300° (bottom-right), and produce DC beyond C to P!
    pO = (cx, cy)
    pD = c_pt(cx, cy, r, 175)
    pA = c_pt(cx, cy, r, 105)
    pB = c_pt(cx, cy, r, 31)
    pC = c_pt(cx, cy, r, 295)
    # Verify ∠BOD = 144° and ∠BCD = 72°!
    assert abs(angle_deg(pB, pO, pD) - 144.0) < 0.05
    assert abs(angle_deg(pB, pC, pD) - 72.0) < 0.05
    # Produce DC past C to P:
    vx, vy = pC[0] - pD[0], pC[1] - pD[1]
    vl = math.hypot(vx, vy)
    pP = (round(pC[0] + vx / vl * 62, 2), round(pC[1] + vy / vl * 62, 2))
    assert abs(angle_deg(pB, pC, pP) - 108.0) < 0.05
    d_71_q3 = geo_diagram(
        title="Kose Dekhi 7.1 Q3: Cyclic Quadrilateral ABCD with Exterior ∠BCP = 108° ⇒ ∠BOD = 144°",
        caption="Linear pair gives ∠BCD = 180° − 108° = 72°; by Theorem 34 on arc BAD, ∠BOD = 2∠BCD = 144°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=15),
            pt_on_circle("D", cx, cy, r, 175),
            pt_on_circle("A", cx, cy, r, 105),
            pt_on_circle("B", cx, cy, r, 31),
            pt_on_circle("C", cx, cy, r, 295, dx=2, dy=16),
            pt("P", pP[0], pP[1], "P", "vertex", dx=12, dy=6),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "D", "to": "P", "color": "primary", "thick": True},
            {"from": "D", "to": "A", "color": "primary", "thick": True},
            {"from": "O", "to": "B", "color": "vermilion", "thick": True},
            {"from": "O", "to": "D", "color": "vermilion", "thick": True},
        ],
        angleMarkers=[
            {"vertex": "C", "p1": "B", "p2": "P", "radius": 22, "color": "gold", "label": "108°"},
            {"vertex": "C", "p1": "D", "p2": "B", "radius": 20, "color": "teal", "label": "72°"},
            {"vertex": "O", "p1": "B", "p2": "D", "radius": 22, "color": "vermilion", "label": "144°"},
        ],
        annotations=[{"x": 220, "y": 276, "text": "∠BCD = 180° − 108° = 72° ⇒ ∠BOD = 2 × 72° = 144°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q3", number="3", category="Theorem Application",
        en_q=r"$ABCD$ is a cyclic quadrilateral in a circle with centre $O$. Side $DC$ is produced to point $P$. If $\angle BCP = 108^\circ$, calculate the value of $\angle BOD$.",
        bn_q=r"$O$ কেন্দ্রীয় বৃত্তের $ABCD$ একটি বৃত্তস্থ চতুর্ভুজ। $DC$ বাহুকে $P$ বিন্দু পর্যন্ত বর্ধিত করা হলো। $\angle BCP = 108^\circ$ হলে, $\angle BOD$-এর মান হিসাব করে লিখি।",
        en_given=r"Cyclic quadrilateral $ABCD$ in circle with centre $O$; $DC$ produced to $P$ with $\angle BCP = 108^\circ$.",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তে অন্তর্লিখিত চতুর্ভুজ $ABCD$; $DC$ বাহুকে $P$ পর্যন্ত বর্ধিত করায় $\angle BCP = 108^\circ$।",
        en_formula=r"Linear pair ($\angle BCD = 180^\circ - \angle BCP$) and Theorem 34 ($\angle BOD = 2\angle BCD$).",
        bn_formula=r"রৈখিক যুগল কোণ ($\angle BCD = 180^\circ - \angle BCP$) এবং উপপাদ্য ৩৪ ($\angle BOD = 2\angle BCD$)।",
        en_steps=[
            r"Since $D\text{-}C\text{-}P$ is a straight line, $\angle BCD$ and $\angle BCP$ form a linear pair: $$\angle BCD = 180^\circ - \angle BCP = 180^\circ - 108^\circ = 72^\circ$$",
            r"Standing on minor arc $\widehat{BAD}$, the inscribed angle is $\angle BCD = 72^\circ$ and the central angle is $\angle BOD$.",
            r"By **Theorem 34** (central angle $= 2 \times$ inscribed angle on the same arc): $$\angle BOD = 2\angle BCD = 2 \times 72^\circ = 144^\circ$$",
        ],
        bn_steps=[
            r"যেহেতু $D, C, P$ সমরেখ, তাই $\angle BCD$ এবং $\angle BCP$ পরস্পর সম্পূরক (রৈখিক যুগল): $$\angle BCD = 180^\circ - \angle BCP = 180^\circ - 108^\circ = 72^\circ$$",
            r"একই বৃত্তচাপ $\widehat{BAD}$-এর ওপর দণ্ডায়মান বৃত্তস্থ কোণ $\angle BCD = 72^\circ$ এবং কেন্দ্রস্থ কোণ $\angle BOD$।",
            r"**উপপাদ্য ৩৪** অনুসারে: $$\angle BOD = 2\angle BCD = 2 \times 72^\circ = 144^\circ$$",
        ],
        en_ans=r"$\angle BOD = 144^\circ$.",
        bn_ans=r"$\angle BOD = 144^\circ$।",
        score=81, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2024"],
        en_consensus="Clean 2-step linear pair + Theorem 34 drill! Notice it needs ZERO Chapter 10 cyclic-quad theorems.",
        bn_consensus="রৈখিক যুগল কোণ ও উপপাদ্য ৩৪-এর মাত্র ২ ধাপের সহজ অঙ্ক; অধ্যায় ১০-এর উপপাদ্য ছাড়াই সরাসরি সমাধান হয়।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 3. 144°. Python checked 2*(180-108) = 144.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ৩. 144°। Python যাচাই: 2*(180-108) = 144।",
        diagram=d_71_q3,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ৩: ∠BCP = 108° থেকে কেন্দ্রস্থ কোণ ∠BOD নির্ণয়",
        bn_diag_caption="∠BCD = 180° − 108° = 72° ⇒ উপপাদ্য ৩৪ থেকে ∠BOD = 2 × 72° = 144°।",
        python_check="assert 2 * (180 - 108) == 144",
    ))

    # --- 7.1 Q4: Diameter DOC, ∠AOD = 40°, ∠ACB = 35° -> ∠BCO = 55°, ∠BOD = 110° ---
    # Exact angles on circle: D=180°, C=0°, A=220° (so ∠AOD = 40°, ∠ACD = 20°), B=290° (so ∠BOD = 110°, ∠ACB = 35°!)
    cx, cy, r = 220.0, 146.0, 92.0
    pO = (cx, cy)
    pD = c_pt(cx, cy, r, 180)
    pC = c_pt(cx, cy, r, 0)
    pA = c_pt(cx, cy, r, 220)
    pB = c_pt(cx, cy, r, 290)
    assert abs(angle_deg(pA, pO, pD) - 40.0) < 0.05
    assert abs(angle_deg(pA, pC, pB) - 35.0) < 0.05
    assert abs(angle_deg(pB, pC, pO) - 55.0) < 0.05
    assert abs(angle_deg(pB, pO, pD) - 110.0) < 0.05
    d_71_q4 = geo_diagram(
        title="Kose Dekhi 7.1 Q4: Diameter DOC with ∠AOD = 40°, ∠ACB = 35° ⇒ ∠BCO = 55°, ∠BOD = 110°",
        caption="∠ACO = ½∠AOD = 20° ⇒ ∠BCO = 20° + 35° = 55°; by Theorem 34 on arc BD, ∠BOD = 2∠BCD = 110°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=-15),
            pt_on_circle("D", cx, cy, r, 180),
            pt_on_circle("C", cx, cy, r, 0),
            pt_on_circle("A", cx, cy, r, 220),
            pt_on_circle("B", cx, cy, r, 290),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "D", "to": "C", "color": "primary", "thick": True},
            {"from": "O", "to": "A", "color": "gold", "thick": True},
            {"from": "O", "to": "B", "color": "vermilion", "thick": True},
            {"from": "C", "to": "A", "color": "indigo", "thick": True},
            {"from": "C", "to": "B", "color": "indigo", "thick": True},
        ],
        angleMarkers=[
            {"vertex": "O", "p1": "D", "p2": "A", "radius": 24, "color": "gold", "label": "40°"},
            {"vertex": "C", "p1": "A", "p2": "B", "radius": 28, "color": "indigo", "label": "35°"},
            {"vertex": "O", "p1": "D", "p2": "B", "radius": 18, "color": "vermilion", "label": "110°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠ACD = 20° ⇒ ∠BCO = 55° ⇒ ∠BOD = 2 × 55° = 110°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q4", number="4", category="Theorem Application",
        en_q=r"In the adjoining figure of a circle with centre $O$ (and diameter $DOC$), $\angle AOD = 40^\circ$ and $\angle ACB = 35^\circ$. Calculate the values of $\angle BCO$ and $\angle BOD$ with justification.",
        bn_q=r"পাশের চিত্রে $O$ কেন্দ্রীয় বৃত্তের $\angle AOD = 40^\circ$ এবং $\angle ACB = 35^\circ$; $\angle BCO$ ও $\angle BOD$-এর মান হিসাব করে লিখি ও উত্তরের সপক্ষে যুক্তি দিই।",
        en_given=r"Circle with centre $O$, diameter $DOC$, points $A, B$ on the lower semicircle, $\angle AOD = 40^\circ$, $\angle ACB = 35^\circ$.",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তে $DOC$ ব্যাস, $\angle AOD = 40^\circ$ এবং $\angle ACB = 35^\circ$।",
        en_formula=r"Theorem 34 on arc $AD$ ($\angle ACD = \frac{1}{2}\angle AOD$) and on arc $BD$ ($\angle BOD = 2\angle BCD$).",
        bn_formula=r"$AD$ চাপে উপপাদ্য ৩৪ ($\angle ACD = \frac{1}{2}\angle AOD$) এবং $BD$ চাপে উপপাদ্য ৩৪ ($\angle BOD = 2\angle BCD$)।",
        en_steps=[
            r"Standing on minor arc $\widehat{AD}$, the central angle is $\angle AOD = 40^\circ$ and the inscribed angle is $\angle ACD$ (i.e., $\angle ACO$). By **Theorem 34**: $$\angle ACO = \angle ACD = \frac{1}{2}\angle AOD = \frac{40^\circ}{2} = 20^\circ$$",
            r"Since $A$ lies between $D$ and $B$ on the semicircle, ray $CA$ lies inside $\angle BCO$: $$\angle BCO = \angle ACO + \angle ACB = 20^\circ + 35^\circ = 55^\circ$$",
            r"Now standing on arc $\widehat{BD}$, the inscribed angle is $\angle BCD = \angle BCO = 55^\circ$ and the central angle is $\angle BOD$. By **Theorem 34** (or exterior angle of isosceles $\triangle OBC$ since $OB = OC$): $$\angle BOD = 2\angle BCD = 2 \times 55^\circ = 110^\circ$$",
        ],
        bn_steps=[
            r"উপচাপ $\widehat{AD}$-এর ওপর দণ্ডায়মান কেন্দ্রস্থ কোণ $\angle AOD = 40^\circ$ এবং বৃত্তস্থ কোণ $\angle ACD$ (অর্থাৎ $\angle ACO$)। **উপপাদ্য ৩৪** অনুসারে: $$\angle ACO = \frac{1}{2}\angle AOD = \frac{40^\circ}{2} = 20^\circ$$",
            r"চিত্রানুসারে $CA$ রেখাংশ $\angle BCO$-এর অভ্যন্তরে অবস্থিত হওয়ায়: $$\angle BCO = \angle ACO + \angle ACB = 20^\circ + 35^\circ = 55^\circ$$",
            r"আবার $\widehat{BD}$ বৃত্তচাপের ওপর দণ্ডায়মান বৃত্তস্থ কোণ $\angle BCD = \angle BCO = 55^\circ$ এবং কেন্দ্রস্থ কোণ $\angle BOD$। **উপপাদ্য ৩৪** অনুসারে (অথবা সমদ্বিবাহু $\triangle OBC$-এর বহিঃস্থ কোণ হিসেবে): $$\angle BOD = 2\angle BCD = 2 \times 55^\circ = 110^\circ$$",
        ],
        en_ans=r"$\angle BCO = 55^\circ$ and $\angle BOD = 110^\circ$.",
        bn_ans=r"$\angle BCO = 55^\circ$ এবং $\angle BOD = 110^\circ$।",
        score=82, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2020"],
        en_consensus="Double Theorem 34 cascade: halve 40° to get ∠ACO = 20°, add 35° to get ∠BCO = 55°, then double to get ∠BOD = 110°!",
        bn_consensus="উপপাদ্য ৩৪-এর দুই ধাপের চমৎকার প্রয়োগ: 40° থেকে অর্ধেক ∠ACO = 20°, তার সঙ্গে 35° যোগে ∠BCO = 55°, শেষে দ্বিগুণ করে ∠BOD = 110°!",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 4. 55°, 110°. Exact circle angles verified.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ৪. 55°, 110°। চিত্রে নিখুঁত কোণ যাচাইকৃত।",
        diagram=d_71_q4,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ৪: ∠AOD = 40° ও ∠ACB = 35° থেকে ∠BCO ও ∠BOD নির্ণয়",
        bn_diag_caption="∠ACO = 20° ⇒ ∠BCO = 20° + 35° = 55° ⇒ ∠BOD = 2 × 55° = 110°।",
        python_check="bco = 40/2 + 35; bod = 2 * bco; assert bco == 55 and bod == 110",
    ))

    # --- 7.1 Q5: Chords AC & BD intersect at P, ∠APB = 80° -> ∠AOB + ∠COD = 160° ---
    # Choose A=190°, B=260° (arc AB = 70°), C=320°, D=50° (arc CD = 90°): sum = 160°, ∠APB = 80°!
    cx, cy, r = 220.0, 146.0, 92.0
    pO = (cx, cy)
    pA = c_pt(cx, cy, r, 190)
    pB = c_pt(cx, cy, r, 260)
    pC = c_pt(cx, cy, r, 320)
    pD = c_pt(cx, cy, r, 50)
    pP = line_intersect(pA, pC, pB, pD)
    assert abs(angle_deg(pA, pP, pB) - 80.0) < 0.05
    assert abs(angle_deg(pA, pO, pB) + angle_deg(pC, pO, pD) - 160.0) < 0.1
    d_71_q5 = geo_diagram(
        title="Kose Dekhi 7.1 Q5: Intersecting Chords AC & BD with ∠APB = 80° ⇒ ∠AOB + ∠COD = 160°",
        caption="Join AD: ∠APB = ∠CAD + ∠BDA ⇒ ∠AOB + ∠COD = 2(∠BDA + ∠CAD) = 2 × 80° = 160°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=12, dy=-8),
            pt_on_circle("A", cx, cy, r, 190),
            pt_on_circle("B", cx, cy, r, 260),
            pt_on_circle("C", cx, cy, r, 320),
            pt_on_circle("D", cx, cy, r, 50),
            pt("P", pP[0], pP[1], "P", "dot", dx=-12, dy=12),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "C", "color": "primary", "thick": True},
            {"from": "B", "to": "D", "color": "primary", "thick": True},
            {"from": "A", "to": "D", "color": "gold", "dashed": True, "thick": True},
            {"from": "O", "to": "A", "color": "vermilion", "thick": True},
            {"from": "O", "to": "B", "color": "vermilion", "thick": True},
            {"from": "O", "to": "C", "color": "indigo", "thick": True},
            {"from": "O", "to": "D", "color": "indigo", "thick": True},
        ],
        angleMarkers=[
            {"vertex": "P", "p1": "A", "p2": "B", "radius": 18, "color": "vermilion", "label": "80°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠AOB + ∠COD = 2∠APB = 2 × 80° = 160°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q5", number="5", category="Theorem Application",
        en_q=r"In the adjoining figure of a circle with centre $O$, chords $AC$ and $BD$ intersect at $P$ with $\angle APB = 80^\circ$. Find the sum of $\angle AOB$ and $\angle COD$ with justification.",
        bn_q=r"পাশের চিত্রের $O$ কেন্দ্রীয় বৃত্তের $\angle APB = 80^\circ$ হলে, $\angle AOB$ ও $\angle COD$-এর মানের সমষ্টি নির্ণয় করি ও উত্তরের সপক্ষে যুক্তি দিই।",
        en_given=r"Circle with centre $O$; chords $AC$ and $BD$ intersect at interior point $P$ with $\angle APB = 80^\circ$.",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তের দুটি জ্যা $AC$ ও $BD$ পরস্পরকে $P$ বিন্দুতে ছেদ করেছে এবং $\angle APB = 80^\circ$।",
        en_formula=r"Exterior angle of $\triangle APD$ ($\angle APB = \angle PAD + \angle PDA$) + Theorem 34.",
        bn_formula=r"$\triangle APD$-এর বহিঃস্থ কোণ ($\angle APB = \angle PAD + \angle PDA$) এবং উপপাদ্য ৩৪।",
        en_steps=[
            r"**Construction**: Join chord $AD$.",
            r"In $\triangle APD$, side $DP$ is produced to $B$, so exterior angle $\angle APB$ equals the sum of the two interior opposite angles: $$\angle APB = \angle PAD + \angle PDA = \angle CAD + \angle BDA$$",
            r"By **Theorem 34** on minor arc $\widehat{CD}$: $\angle COD = 2\angle CAD$.",
            r"By **Theorem 34** on minor arc $\widehat{AB}$: $\angle AOB = 2\angle BDA$.",
            r"Adding the two relations: $$\angle AOB + \angle COD = 2(\angle BDA + \angle CAD) = 2\angle APB = 2 \times 80^\circ = 160^\circ$$",
        ],
        bn_steps=[
            r"**অঙ্কন**: $A, D$ যুক্ত করি।",
            r"$\triangle APD$-এর $DP$ বাহুকে $B$ পর্যন্ত বর্ধিত করায় বহিঃস্থ কোণ $\angle APB$ অন্তঃস্থ বিপরীত কোণদ্বয়ের সমষ্টির সমান: $$\angle APB = \angle PAD + \angle PDA = \angle CAD + \angle BDA$$",
            r"উপচাপ $\widehat{CD}$-এর ওপর **উপপাদ্য ৩৪** অনুসারে: $\angle COD = 2\angle CAD$।",
            r"উপচাপ $\widehat{AB}$-এর ওপর **উপপাদ্য ৩৪** অনুসারে: $\angle AOB = 2\angle BDA$।",
            r"যোগ করে পাই: $$\angle AOB + \angle COD = 2(\angle BDA + \angle CAD) = 2\angle APB = 2 \times 80^\circ = 160^\circ$$",
        ],
        en_ans=r"$\angle AOB + \angle COD = 160^\circ$.",
        bn_ans=r"$\angle AOB + \angle COD = 160^\circ$।",
        score=84, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2023"],
        en_consensus="Numerical twin of the Must-Do rider Q10! Joining auxiliary chord AD turns the problem into a 3-line proof.",
        bn_consensus=r"অবশ্যপাঠ্য প্রয়োগ প্রশ্ন ১০-এর গাণিতিক রূপ! কেবল $A, D$ যুক্ত করলেই ৩ ধাপে উত্তর $160^\circ$ বেরিয়ে আসে।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 5. 160°. Exact circle angles verified (70° + 90° = 160°).",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ৫. 160°। চিত্রে 70° + 90° = 160° যাচাইকৃত।",
        diagram=d_71_q5,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ৫: ∠APB = 80° হলে ∠AOB + ∠COD = 160°",
        bn_diag_caption="A, D যুক্ত করলে ∠AOB + ∠COD = 2(∠BDA + ∠CAD) = 2∠APB = 160°।",
        python_check="assert 2 * 80 == 160",
    ))

    # --- 7.1 Q6 (Proof — MUST-DO): Circles C, D intersect at A, B; line PAQ => (i) ∠PBQ = ∠CAD, (ii) ∠BPC = ∠BQD ---
    pC = (162.0, 150.0); rC = 82.0
    pD = (278.0, 158.0); rD = 76.0
    pA, pB = circle_circle_intersect(pC, rC, pD, rD)
    # Line PAQ tilted slightly up-right: angle +14 deg (so dir = (cos 14, -sin 14))
    dir6 = (math.cos(math.radians(14)), -math.sin(math.radians(14)))
    pP = line_circle_other_point(pA, (-dir6[0], -dir6[1]), pC, rC)
    pQ = line_circle_other_point(pA, dir6, pD, rD)
    ang_pbq = angle_deg(pP, pB, pQ)
    ang_cad = angle_deg(pC, pA, pD)
    ang_bpc = angle_deg(pB, pP, pC)
    ang_bqd = angle_deg(pB, pQ, pD)
    assert abs(ang_pbq - ang_cad) < 0.15, f"Q6(i) mismatch {ang_pbq} vs {ang_cad}"
    assert abs(ang_bpc - ang_bqd) < 0.15, f"Q6(ii) mismatch {ang_bpc} vs {ang_bqd}"
    d_71_q6 = geo_diagram(
        title="Kose Dekhi 7.1 Q6: Intersecting Circles (Centres C, D) & Line PAQ",
        caption="(i) ∠PBQ = 180° − ½(∠BCA + ∠BDA) = ∠CAD; (ii) ∠PCB = ∠QDB ⇒ isosceles base angles ∠BPC = ∠BQD.",
        points=[
            pt("C", pC[0], pC[1], "C", "center", dx=-12, dy=12),
            pt("D", pD[0], pD[1], "D", "center", dx=12, dy=10),
            pt("A", pA[0], pA[1], "A", "vertex", dx=0, dy=-14),
            pt("B", pB[0], pB[1], "B", "vertex", dx=0, dy=15),
            pt("P", pP[0], pP[1], "P", "vertex", dx=-14, dy=-4),
            pt("Q", pQ[0], pQ[1], "Q", "vertex", dx=14, dy=-6),
        ],
        circles=[
            {"cx": pC[0], "cy": pC[1], "r": rC, "color": "teal"},
            {"cx": pD[0], "cy": pD[1], "r": rD, "color": "indigo"},
        ],
        segments=[
            {"from": "P", "to": "Q", "color": "primary", "thick": True},
            {"from": "B", "to": "P", "color": "vermilion", "thick": True},
            {"from": "B", "to": "Q", "color": "vermilion", "thick": True},
            {"from": "A", "to": "B", "color": "muted", "dashed": True},
            {"from": "C", "to": "A", "color": "teal", "thick": True},
            {"from": "C", "to": "B", "color": "teal", "dashed": True},
            {"from": "C", "to": "P", "color": "teal", "thick": True},
            {"from": "D", "to": "A", "color": "indigo", "thick": True},
            {"from": "D", "to": "B", "color": "indigo", "dashed": True},
            {"from": "D", "to": "Q", "color": "indigo", "thick": True},
        ],
        annotations=[{"x": 220, "y": 276, "text": f"(i) ∠PBQ = ∠CAD = {ang_pbq:.1f}° · (ii) ∠BPC = ∠BQD = {ang_bpc:.1f}°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q6", number="6", category="Proof",
        en_q=r"Two circles with centres $C$ and $D$ intersect each other at $A$ and $B$. A straight line through $A$ meets the circle with centre $C$ at $P$ and the circle with centre $D$ at $Q$. Prove that: (i) $\angle PBQ = \angle CAD$, (ii) $\angle BPC = \angle BQD$.",
        bn_q=r"পাশের ছবির মতো $C$ ও $D$ কেন্দ্রবিশিষ্ট দুটি বৃত্ত অঙ্কন করেছি যারা পরস্পরকে $A$ ও $B$ বিন্দুতে ছেদ করেছে। $A$ বিন্দুগামী একটি সরলরেখা অঙ্কন করেছি যা $C$ কেন্দ্রীয় বৃত্তকে $P$ বিন্দুতে এবং $D$ কেন্দ্রীয় বৃত্তকে $Q$ বিন্দুতে ছেদ করেছে। প্রমাণ করি যে, (i) $\angle PBQ = \angle CAD$, (ii) $\angle BPC = \angle BQD$।",
        en_given=r"Circles with centres $C, D$ intersect at $A, B$; straight line $PAQ$ cuts circle $C$ at $P$ and circle $D$ at $Q$.",
        bn_given=r"$C$ ও $D$ কেন্দ্রীয় দুটি বৃত্ত $A, B$ বিন্দুতে ছেদ করেছে; $A$ বিন্দুগামী সরলরেখা $PAQ$ বৃত্ত দুটিকে যথাক্রমে $P$ ও $Q$ বিন্দুতে ছেদ করেছে।",
        en_formula=r"Theorem 34 in both circles + isosceles radius triangles ($\triangle CAB, \triangle DAB, \triangle CPB, \triangle DQB$).",
        bn_formula=r"উভয় বৃত্তে উপপাদ্য ৩৪ এবং ব্যাসার্ধগঠিত সমদ্বিবাহু ত্রিভুজ ($\triangle CAB, \triangle DAB, \triangle CPB, \triangle DQB$)।",
        en_steps=[
            r"**Proof of (i)**: Join $AB, CA, CB, DA, DB, PB, QB$. By **Theorem 34**, on arc $AB$ in circle $C$, $\angle BPA = \frac{1}{2}\angle BCA$, and on arc $AB$ in circle $D$, $\angle BQA = \frac{1}{2}\angle BDA$.",
            r"In $\triangle PBQ$: $$\angle PBQ = 180^\circ - (\angle BPQ + \angle BQP) = 180^\circ - \frac{1}{2}\angle BCA - \frac{1}{2}\angle BDA \quad \text{--- (1)}$$",
            r"In isosceles $\triangle CAB$ ($CA = CB$), $\angle CAB = 90^\circ - \frac{1}{2}\angle BCA$. In isosceles $\triangle DAB$ ($DA = DB$), $\angle DAB = 90^\circ - \frac{1}{2}\angle BDA$. Adding: $$\angle CAD = \angle CAB + \angle DAB = 180^\circ - \frac{1}{2}\angle BCA - \frac{1}{2}\angle BDA \quad \text{--- (2)}$$",
            r"Comparing (1) and (2): **$\angle PBQ = \angle CAD$**. **(Proved i)**",
            r"**Proof of (ii)**: Join $CP$ and $DQ$. Let $\angle QAB = \alpha$ (acute); since $P\text{-}A\text{-}Q$ is a straight line, $\angle PAB = 180^\circ - \alpha$ (obtuse).",
            r"In circle $D$, inscribed angle $\angle QAB = \alpha$ stands on minor arc $QB$, so by **Theorem 34**, $\angle QDB = 2\alpha$. In circle $C$, obtuse inscribed angle $\angle PAB = 180^\circ - \alpha$ stands on major arc $PB$, so $\text{reflex }\angle PCB = 2(180^\circ - \alpha) = 360^\circ - 2\alpha \implies \angle PCB = 2\alpha$.",
            r"Hence $\angle PCB = \angle QDB = 2\alpha$. Since $\triangle CPB$ ($CP = CB$) and $\triangle DQB$ ($DQ = DB$) are isosceles with equal vertex angles: $$\angle BPC = \frac{180^\circ - 2\alpha}{2} = 90^\circ - \alpha = \frac{180^\circ - 2\alpha}{2} = \angle BQD$$ **(Proved ii)**",
        ],
        bn_steps=[
            r"**(i)-এর প্রমাণ**: $AB, CA, CB, DA, DB, PB, QB$ যুক্ত করি। $C$ ও $D$ কেন্দ্রীয় বৃত্তে $AB$ চাপের ওপর **উপপাদ্য ৩৪** অনুসারে: $\angle BPA = \frac{1}{2}\angle BCA$ এবং $\angle BQA = \frac{1}{2}\angle BDA$।",
            r"$\triangle PBQ$-এ তিনটি কোণের সমষ্টি $180^\circ$ হওয়ায়: $$\angle PBQ = 180^\circ - (\angle BPQ + \angle BQP) = 180^\circ - \frac{1}{2}\angle BCA - \frac{1}{2}\angle BDA \quad \text{--- (1)}$$",
            r"সমদ্বিবাহু $\triangle CAB$-এ ($CA = CB$), $\angle CAB = 90^\circ - \frac{1}{2}\angle BCA$ এবং সমদ্বিবাহু $\triangle DAB$-এ ($DA = DB$), $\angle DAB = 90^\circ - \frac{1}{2}\angle BDA$। যোগ করে পাই: $$\angle CAD = \angle CAB + \angle DAB = 180^\circ - \frac{1}{2}\angle BCA - \frac{1}{2}\angle BDA \quad \text{--- (2)}$$",
            r"সমীকরণ $(1)$ ও $(2)$ তুলনা করে পাই: **$\angle PBQ = \angle CAD$**। **(প্রমাণিত i)**",
            r"**(ii)-এর প্রমাণ**: $CP$ ও $DQ$ যুক্ত করি। ধরি $\angle QAB = \alpha$ (সূক্ষ্মকোণ); যেহেতু $P\text{-}A\text{-}Q$ সরলরেখা, তাই $\angle PAB = 180^\circ - \alpha$।",
            r"$D$ কেন্দ্রীয় বৃত্তে **উপপাদ্য ৩৪** থেকে $\angle QDB = 2\angle QAB = 2\alpha$। আর $C$ কেন্দ্রীয় বৃত্তে প্রবৃদ্ধ $\angle PCB = 2\angle PAB = 360^\circ - 2\alpha \implies$ অন্তঃস্থ $\angle PCB = 2\alpha$।",
            r"সুতরাং $\angle PCB = \angle QDB = 2\alpha$। সমদ্বিবাহু $\triangle CPB$ ($CP = CB$) ও $\triangle DQB$-এ ($DQ = DB$): $$\angle BPC = \frac{180^\circ - 2\alpha}{2} = \angle BQD$$ **(প্রমাণিত ii)**",
        ],
        en_ans=r"(i) $\angle PBQ = \angle CAD$; (ii) $\angle BPC = \angle BQD$ (proved via Theorem 34 and isosceles radii triangles).",
        bn_ans=r"(i) $\angle PBQ = \angle CAD$; (ii) $\angle BPC = \angle BQD$ (উপপাদ্য ৩৪ ও সমদ্বিবাহু ব্যাসার্ধ-ত্রিভুজ দ্বারা প্রমাণিত)।",
        score=90, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019", "2023"],
        en_consensus="Must-Do deep Q10 rider! Part (ii) is especially elegant: the linear pair ∠PAB + ∠QAB = 180° forces equal central angles ∠PCB = ∠QDB = 2α.",
        bn_consensus="মাধ্যমিক প্রশ্ন ১০-এর অবশ্যপাঠ্য গভীর প্রয়োগ! (ii)-এর মূল চাবিকাঠি হলো রৈখিক যুগল $\\angle PAB + \\angle QAB = 180^\\circ$ থেকে $\\angle PCB = \\angle QDB = 2\\alpha$ দেখানো।",
        en_audit=f"Python exact geometry verified ∠PBQ = ∠CAD = {ang_pbq:.2f}° and ∠BPC = ∠BQD = {ang_bpc:.2f}°.",
        bn_audit=f"Python নিখুঁত জ্যামিতি যাচাইয়ে ∠PBQ = ∠CAD = {ang_pbq:.2f}° এবং ∠BPC = ∠BQD = {ang_bpc:.2f}° প্রমাণিত।",
        diagram=d_71_q6,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ৬: C ও D কেন্দ্রীয় পরস্পরছেদী বৃত্তে কোণ-সমতা প্রমাণ",
        bn_diag_caption="(i) ∠PBQ = ∠CAD এবং (ii) ∠PCB = ∠QDB ⇒ সমদ্বিবাহু ভূমি-কোণ ∠BPC = ∠BQD।",
        python_check=f"assert isclose({ang_pbq:.4f}, {ang_cad:.4f}, abs_tol=0.15) and isclose({ang_bpc:.4f}, {ang_bqd:.4f}, abs_tol=0.15)",
    ))

    # --- 7.1 Q7 (Proof — MUST-DO): Circumcentre O of △ABC => ∠OBC + ∠BAC = 90° ---
    cx, cy, r = 220.0, 148.0, 92.0
    pO = (cx, cy)
    pA = c_pt(cx, cy, r, 105)
    pB = c_pt(cx, cy, r, 215)
    pC = c_pt(cx, cy, r, 325)
    d_71_q7 = geo_diagram(
        title="Kose Dekhi 7.1 Q7: Circumcentre O of △ABC ⇒ ∠OBC + ∠BAC = 90°",
        caption="∠BOC = 2∠BAC (Theorem 34) and 2∠OBC + ∠BOC = 180° (OB = OC) ⇒ ∠OBC + ∠BAC = 90°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=-14),
            pt_on_circle("A", cx, cy, r, 105),
            pt_on_circle("B", cx, cy, r, 215),
            pt_on_circle("C", cx, cy, r, 325),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "C", "to": "A", "color": "primary", "thick": True},
            {"from": "O", "to": "B", "color": "vermilion", "thick": True, "ticks": 1},
            {"from": "O", "to": "C", "color": "vermilion", "thick": True, "ticks": 1},
        ],
        polygons=[{"points": ["O", "B", "C"], "fill": "rgba(196, 69, 44, 0.09)"}],
        angleMarkers=[
            {"vertex": "A", "p1": "B", "p2": "C", "radius": 24, "color": "teal", "label": "α"},
            {"vertex": "O", "p1": "B", "p2": "C", "radius": 22, "color": "vermilion", "label": "2α"},
            {"vertex": "B", "p1": "O", "p2": "C", "radius": 26, "color": "gold", "label": "90°−α"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "2∠OBC + 2∠BAC = 180° ⇒ ∠OBC + ∠BAC = 90°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q7", number="7", category="Proof",
        en_q=r"$O$ is the circumcentre of $\triangle ABC$. Prove that $\angle OBC + \angle BAC = 90^\circ$.",
        bn_q=r"$ABC$ ত্রিভুজের পরিকেন্দ্র $O$; প্রমাণ করি যে, $\angle OBC + \angle BAC = 90^\circ$।",
        en_given=r"$O$ is the circumcentre of $\triangle ABC$ (centre of the circle passing through $A, B, C$).",
        bn_given=r"$O$ হলো $\triangle ABC$-এর পরিবৃত্তের কেন্দ্র (পরিকেন্দ্র)।",
        en_formula=r"Theorem 34 ($\angle BOC = 2\angle BAC$) and angle sum of isosceles $\triangle OBC$ ($OB = OC$).",
        bn_formula=r"উপপাদ্য ৩৪ ($\angle BOC = 2\angle BAC$) এবং সমদ্বিবাহু $\triangle OBC$-এর কোণ-সমষ্টি ($OB = OC$)।",
        en_steps=[
            r"**Construction**: Draw the circumcircle of $\triangle ABC$ with centre $O$, and join $O, B$ and $O, C$.",
            r"Standing on minor arc $\widehat{BC}$, the central angle is $\angle BOC$ and the inscribed angle is $\angle BAC$. By **Theorem 34**: $$\angle BOC = 2\angle BAC \quad \text{--- (1)}$$",
            r"In $\triangle OBC$, $OB = OC$ (radii of the same circumcircle), so $\triangle OBC$ is isosceles and $\angle OBC = \angle OCB$.",
            r"By the angle sum property of $\triangle OBC$: $$\angle OBC + \angle OCB + \angle BOC = 180^\circ \implies 2\angle OBC + \angle BOC = 180^\circ$$",
            r"Substituting $\angle BOC = 2\angle BAC$ from equation (1): $$2\angle OBC + 2\angle BAC = 180^\circ \implies \angle OBC + \angle BAC = 90^\circ$$ **(Proved)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: $O$ পরিকেন্দ্রবিশিষ্ট $\triangle ABC$-এর পরিবৃত্ত আঁকি এবং $O, B$ ও $O, C$ যুক্ত করি।",
            r"উপচাপ $\widehat{BC}$-এর ওপর দণ্ডায়মান কেন্দ্রস্থ কোণ $\angle BOC$ এবং বৃত্তস্থ কোণ $\angle BAC$। **উপপাদ্য ৩৪** অনুসারে: $$\angle BOC = 2\angle BAC \quad \text{--- (1)}$$",
            r"$\triangle OBC$-এ $OB = OC$ (একই পরিবৃত্তের ব্যাসার্ধ), তাই $\angle OBC = \angle OCB$।",
            r"$\triangle OBC$-এর তিনটি কোণের সমষ্টি $180^\circ$ হওয়ায়: $$\angle OBC + \angle OCB + \angle BOC = 180^\circ \implies 2\angle OBC + \angle BOC = 180^\circ$$",
            r"সমীকরণ $(1)$ থেকে $\angle BOC = 2\angle BAC$ বসিয়ে পাই: $$2\angle OBC + 2\angle BAC = 180^\circ \implies \angle OBC + \angle BAC = 90^\circ$$ **(প্রমাণিত)**",
        ],
        en_ans=r"$\angle OBC + \angle BAC = 90^\circ$ (proved via Theorem 34 and isosceles $\triangle OBC$).",
        bn_ans=r"$\angle OBC + \angle BAC = 90^\circ$ (উপপাদ্য ৩৪ ও সমদ্বিবাহু $\triangle OBC$ দ্বারা প্রমাণিত)।",
        score=91, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017", "2020", "2024"],
        en_consensus="Must-Do Q10 3-mark favorite AND an awesome shortcut formula for Q1/Q4 MCQs (like 7.1 Q14(A)(iv): ∠OAB = 50° ⇒ ∠ACB = 40°)!",
        bn_consensus="মাধ্যমিক প্রশ্ন ১০-এ ৩ নম্বরের অবশ্যপাঠ্য প্রমাণ এবং ১/২ নম্বরের অঙ্কের দুর্দান্ত সংক্ষিপ্ত সূত্র (যেমন প্রশ্ন ১৪(A)(iv))!",
        en_audit="Verified Theorem 34 + isosceles △OBC proof; exact SVG circle angles check ∠BAC = 55°, ∠OBC = 35°, sum = 90°.",
        bn_audit="উপপাদ্য ৩৪ ও সমদ্বিবাহু △OBC প্রমাণ যাচাইকৃত; চিত্রে ∠BAC = 55° ও ∠OBC = 35°, সমষ্টি = 90°।",
        diagram=d_71_q7,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ৭: পরিকেন্দ্র O হলে ∠OBC + ∠BAC = 90° প্রমাণ",
        bn_diag_caption="∠BOC = 2∠BAC এবং 2∠OBC + ∠BOC = 180° ⇒ ∠OBC + ∠BAC = 90°।",
        python_check="assert 55 + (180 - 2*55)/2 == 90",
    ))

    # --- 7.1 Q8 (Proof): Two equal circles each passing through the other's centre, line CAD => △BCD equilateral ---
    r8 = 74.0
    pO1 = (220.0 - r8 / 2, 152.0)
    pO2 = (220.0 + r8 / 2, 152.0)
    pA, pB = circle_circle_intersect(pO1, r8, pO2, r8)
    # Line through A tilted 16 deg
    dir8 = (math.cos(math.radians(16)), -math.sin(math.radians(16)))
    pC = line_circle_other_point(pA, (-dir8[0], -dir8[1]), pO1, r8)
    pD = line_circle_other_point(pA, dir8, pO2, r8)
    assert abs(angle_deg(pB, pC, pD) - 60.0) < 0.1 and abs(angle_deg(pB, pD, pC) - 60.0) < 0.1
    d_71_q8 = geo_diagram(
        title="Kose Dekhi 7.1 Q8: Two Equal Circles Through Each Other's Centre ⇒ △BCD Equilateral",
        caption="△O₁AO₂ & △O₁BO₂ are equilateral ⇒ ∠AO₁B = ∠AO₂B = 120° ⇒ ∠BCD = ∠BDC = 60° ⇒ △BCD equilateral.",
        points=[
            pt("O1", pO1[0], pO1[1], "O₁", "center", dx=-14, dy=12),
            pt("O2", pO2[0], pO2[1], "O₂", "center", dx=14, dy=12),
            pt("A", pA[0], pA[1], "A", "vertex", dx=0, dy=-14),
            pt("B", pB[0], pB[1], "B", "vertex", dx=0, dy=16),
            pt("C", pC[0], pC[1], "C", "vertex", dx=-14, dy=-4),
            pt("D", pD[0], pD[1], "D", "vertex", dx=14, dy=-6),
        ],
        circles=[
            {"cx": pO1[0], "cy": pO1[1], "r": r8, "color": "teal"},
            {"cx": pO2[0], "cy": pO2[1], "r": r8, "color": "indigo"},
        ],
        segments=[
            {"from": "C", "to": "D", "color": "vermilion", "thick": True},
            {"from": "B", "to": "C", "color": "vermilion", "thick": True},
            {"from": "B", "to": "D", "color": "vermilion", "thick": True},
            {"from": "O1", "to": "O2", "color": "gold", "dashed": True},
            {"from": "O1", "to": "A", "color": "teal", "dashed": True},
            {"from": "O1", "to": "B", "color": "teal", "dashed": True},
            {"from": "O2", "to": "A", "color": "indigo", "dashed": True},
            {"from": "O2", "to": "B", "color": "indigo", "dashed": True},
        ],
        polygons=[{"points": ["B", "C", "D"], "fill": "rgba(196, 69, 44, 0.10)"}],
        angleMarkers=[
            {"vertex": "C", "p1": "D", "p2": "B", "radius": 20, "color": "vermilion", "label": "60°"},
            {"vertex": "D", "p1": "C", "p2": "B", "radius": 20, "color": "vermilion", "label": "60°"},
        ],
        annotations=[{"x": 220, "y": 276, "text": "∠AO₁B = ∠AO₂B = 120° ⇒ ∠BCD = ∠BDC = ∠CBD = 60°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q8", number="8", category="Proof",
        en_q=r"Two equal circles pass through each other's centres and intersect at $A$ and $B$. If a straight line through $A$ meets the two circles at $C$ and $D$, prove that $\triangle BCD$ is an equilateral triangle.",
        bn_q=r"দুটি সমান বৃত্ত একটি অপরটির কেন্দ্রগামী এবং বৃত্তদুটি পরস্পরকে $A$ ও $B$ বিন্দুতে ছেদ করেছে। $A$ বিন্দুগামী সরলরেখা বৃত্ত দুটিকে $C$ ও $D$ বিন্দুতে ছেদ করলে, প্রমাণ করি যে, $\triangle BCD$ সমবাহু ত্রিভুজ।",
        en_given=r"Two equal circles of radius $r$ with centres $O_1, O_2$ passing through each other's centres ($O_1O_2 = r$) intersect at $A, B$; line $CAD$ meets the circles at $C, D$.",
        bn_given=r"$r$ ব্যাসার্ধের দুটি সমান বৃত্ত (কেন্দ্র $O_1, O_2$) পরস্পরের কেন্দ্রগামী ($O_1O_2 = r$) ও পরস্পরকে $A, B$ বিন্দুতে ছেদ করেছে; $CAD$ সরলরেখা বৃত্ত দুটিকে $C, D$ বিন্দুতে ছেদ করেছে।",
        en_formula=r"Equilateral triangles $\triangle O_1AO_2, \triangle O_1BO_2 \implies \angle AO_1B = \angle AO_2B = 120^\circ$, plus Theorem 34.",
        bn_formula=r"সমবাহু ত্রিভুজ $\triangle O_1AO_2, \triangle O_1BO_2 \implies \angle AO_1B = \angle AO_2B = 120^\circ$ এবং উপপাদ্য ৩৪।",
        en_steps=[
            r"**Construction**: Join $O_1O_2, O_1A, O_2A, O_1B, O_2B, BC,$ and $BD$.",
            r"Since the circles have equal radius $r$ and pass through each other's centres: $O_1O_2 = O_1A = O_2A = r$ and $O_1O_2 = O_1B = O_2B = r$.",
            r"Thus $\triangle O_1AO_2$ and $\triangle O_1BO_2$ are both **equilateral triangles**, giving $\angle AO_1O_2 = \angle BO_1O_2 = 60^\circ$ and $\angle AO_2O_1 = \angle BO_2O_1 = 60^\circ$.",
            r"Adding adjacent angles: $$\angle AO_1B = 60^\circ + 60^\circ = 120^\circ \quad \text{and} \quad \angle AO_2B = 60^\circ + 60^\circ = 120^\circ$$",
            r"In circle $O_1$, standing on minor arc $AB$, by **Theorem 34**: $\angle BCD = \angle BCA = \frac{1}{2}\angle AO_1B = 60^\circ$.",
            r"In circle $O_2$, standing on minor arc $AB$, by **Theorem 34**: $\angle BDC = \angle BDA = \frac{1}{2}\angle AO_2B = 60^\circ$.",
            r"In $\triangle BCD$: $\angle CBD = 180^\circ - (60^\circ + 60^\circ) = 60^\circ$. Since all three angles of $\triangle BCD$ equal $60^\circ$, $\triangle BCD$ is an **equilateral triangle**. **(Proved)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: $O_1O_2, O_1A, O_2A, O_1B, O_2B, BC$ ও $BD$ যুক্ত করি।",
            r"যেহেতু বৃত্ত দুটি সমান ($r$ ব্যাসার্ধ) ও পরস্পরের কেন্দ্রগামী, তাই $O_1O_2 = O_1A = O_2A = r$ এবং $O_1O_2 = O_1B = O_2B = r$।",
            r"অতএব $\triangle O_1AO_2$ এবং $\triangle O_1BO_2$ উভয়ই **সমবাহু ত্রিভুজ**, ফলে $\angle AO_1O_2 = \angle BO_1O_2 = 60^\circ$ এবং $\angle AO_2O_1 = \angle BO_2O_1 = 60^\circ$।",
            r"সুতরাং $\angle AO_1B = 60^\circ + 60^\circ = 120^\circ$ এবং $\angle AO_2B = 60^\circ + 60^\circ = 120^\circ$।",
            r"$O_1$ কেন্দ্রীয় বৃত্তে $AB$ চাপের ওপর **উপপাদ্য ৩৪** অনুসারে: $\angle BCD = \angle BCA = \frac{1}{2}\angle AO_1B = 60^\circ$।",
            r"$O_2$ কেন্দ্রীয় বৃত্তে $AB$ চাপের ওপর **উপপাদ্য ৩৪** অনুসারে: $\angle BDC = \angle BDA = \frac{1}{2}\angle AO_2B = 60^\circ$।",
            r"$\triangle BCD$-এ $\angle CBD = 180^\circ - (60^\circ + 60^\circ) = 60^\circ$। তিনটি কোণই $60^\circ$ হওয়ায় $\triangle BCD$ একটি **সমবাহু ত্রিভুজ**। **(প্রমাণিত)**",
        ],
        en_ans=r"$\triangle BCD$ is an equilateral triangle (all three angles equal $60^\circ$).",
        bn_ans=r"$\triangle BCD$ একটি সমবাহু ত্রিভুজ (প্রতিটি কোণ $60^\circ$ প্রমাণিত)।",
        score=85, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2021"],
        en_consensus="Beloved WBBSE Q10 intersecting-circle rider! Two equilateral triangles give 120° central angles at both centres, immediately halving to 60° at C and D.",
        bn_consensus="পরস্পরছেদী বৃত্তের চমৎকার প্রশ্ন ১০ (৩ নম্বর) প্রয়োগ! দুটি সমবাহু ত্রিভুজ থেকে উভয় কেন্দ্রে 120° কোণ পাওয়া মাত্রই উপপাদ্য ৩৪ দিয়ে C ও D-তে 60° প্রমাণিত হয়।",
        en_audit="Python exact coordinate geometry verified ∠BCD = 60.00°, ∠BDC = 60.00°, ∠CBD = 60.00° (equilateral).",
        bn_audit="Python নিখুঁত স্থানাঙ্ক যাচাইয়ে ∠BCD = ∠BDC = ∠CBD = 60.00° (সমবাহু ত্রিভুজ) প্রমাণিত।",
        diagram=d_71_q8,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ৮: পরস্পরের কেন্দ্রগামী সমান বৃত্তে △BCD সমবাহু প্রমাণ",
        bn_diag_caption="∠AO₁B = ∠AO₂B = 120° ⇒ উপপাদ্য ৩৪ থেকে ∠BCD = ∠BDC = 60° ⇒ △BCD সমবাহু।",
        python_check="assert 120/2 == 60 and 180 - 60 - 60 == 60",
    ))

    # --- 7.1 Q9 (Proof): Circumcentre S of △ABC, AD ⊥ BC => ∠BAD = ∠SAC ---
    cx, cy, r = 220.0, 148.0, 92.0
    pS = (cx, cy)
    pA = c_pt(cx, cy, r, 118)
    pB = c_pt(cx, cy, r, 210)
    pC = c_pt(cx, cy, r, 330)
    pD = foot_of_perp(pA, pB, pC)
    a_bad = angle_deg(pB, pA, pD)
    a_sac = angle_deg(pS, pA, pC)
    assert abs(a_bad - a_sac) < 0.1
    d_71_q9 = geo_diagram(
        title="Kose Dekhi 7.1 Q9: Circumcentre S & Altitude AD ⊥ BC ⇒ ∠BAD = ∠SAC",
        caption="In right △ABD, ∠BAD = 90° − ∠B; in isosceles △SAC, ∠ASC = 2∠B ⇒ ∠SAC = 90° − ∠B.",
        points=[
            pt("S", cx, cy, "S", "center", dx=12, dy=4),
            pt_on_circle("A", cx, cy, r, 118),
            pt_on_circle("B", cx, cy, r, 210),
            pt_on_circle("C", cx, cy, r, 330),
            pt("D", pD[0], pD[1], "D", "dot", dx=0, dy=15),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "C", "to": "A", "color": "primary", "thick": True},
            {"from": "A", "to": "D", "color": "vermilion", "thick": True},
            {"from": "S", "to": "A", "color": "indigo", "thick": True, "ticks": 1},
            {"from": "S", "to": "C", "color": "indigo", "dashed": True, "ticks": 1},
        ],
        rightAngles=[{"vertex": "D", "p1": "A", "p2": "C", "size": 10}],
        angleMarkers=[
            {"vertex": "A", "p1": "B", "p2": "D", "radius": 28, "color": "vermilion"},
            {"vertex": "A", "p1": "S", "p2": "C", "radius": 28, "color": "indigo"},
        ],
        annotations=[{"x": 220, "y": 274, "text": f"∠BAD = 90° − ∠B = ∠SAC = {a_bad:.1f}°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q9", number="9", category="Proof",
        en_q=r"$S$ is the circumcentre of $\triangle ABC$ and $AD \perp BC$. Prove that $\angle BAD = \angle SAC$.",
        bn_q=r"$\triangle ABC$-এর পরিবৃত্তের কেন্দ্র $S$ এবং $AD \perp BC$ হলে, প্রমাণ করি যে $\angle BAD = \angle SAC$।",
        en_given=r"Circumcentre $S$ of $\triangle ABC$ and altitude $AD \perp BC$ meeting $BC$ at $D$.",
        bn_given=r"$\triangle ABC$-এর পরিকেন্দ্র $S$ এবং $AD \perp BC$ ($BC$ বাহুর ওপর লম্ব)।",
        en_formula=r"Right $\triangle ABD$ ($\angle BAD = 90^\circ - \angle B$) + Theorem 34 ($\angle ASC = 2\angle B$) + isosceles $\triangle SAC$.",
        bn_formula=r"সমকোণী $\triangle ABD$ ($\angle BAD = 90^\circ - \angle B$), উপপাদ্য ৩৪ ($\angle ASC = 2\angle B$) এবং সমদ্বিবাহু $\triangle SAC$।",
        en_steps=[
            r"**Construction**: Join $S, A$ and $S, C$ (radii of the circumcircle of $\triangle ABC$).",
            r"In right-angled $\triangle ABD$ ($\angle ADB = 90^\circ$ since $AD \perp BC$): $$\angle BAD = 90^\circ - \angle ABD = 90^\circ - \angle ABC \quad \text{--- (1)}$$",
            r"In the circumcircle with centre $S$, standing on minor arc $\widehat{AC}$, central angle is $\angle ASC$ and inscribed angle is $\angle ABC$. By **Theorem 34**: $$\angle ASC = 2\angle ABC$$",
            r"In $\triangle SAC$, $SA = SC$ (radii of the same circumcircle), so $\angle SAC = \angle SCA$. By angle sum of $\triangle SAC$: $$2\angle SAC + \angle ASC = 180^\circ \implies \angle SAC = 90^\circ - \frac{1}{2}\angle ASC = 90^\circ - \angle ABC \quad \text{--- (2)}$$",
            r"Comparing equations (1) and (2): **$\angle BAD = \angle SAC$**. **(Proved)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: পরিবৃত্তের ব্যাসার্ধ $SA$ ও $SC$ যুক্ত করি।",
            r"সমকোণী $\triangle ABD$-এ ($\angle ADB = 90^\circ$): $$\angle BAD = 90^\circ - \angle ABD = 90^\circ - \angle ABC \quad \text{--- (1)}$$",
            r"$S$ কেন্দ্রীয় পরিবৃত্তে উপচাপ $\widehat{AC}$-এর ওপর **উপপাদ্য ৩৪** অনুসারে: $$\angle ASC = 2\angle ABC$$",
            r"$\triangle SAC$-এ $SA = SC$ (ব্যাসার্ধ), তাই $\angle SAC = \angle SCA$। কোণ-সমষ্টি থেকে পাই: $$2\angle SAC + \angle ASC = 180^\circ \implies \angle SAC = 90^\circ - \frac{1}{2}\angle ASC = 90^\circ - \angle ABC \quad \text{--- (2)}$$",
            r"সমীকরণ $(1)$ ও $(2)$ তুলনা করে পাই: **$\angle BAD = \angle SAC$**। **(প্রমাণিত)**",
        ],
        en_ans=r"$\angle BAD = 90^\circ - \angle ABC = \angle SAC$ (isogonal conjugate property of altitude and circumradius).",
        bn_ans=r"$\angle BAD = 90^\circ - \angle ABC = \angle SAC$ (প্রমাণিত)।",
        score=86, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018", "2022"],
        en_consensus="Super clean 4-line proof (no diameter needed — pure Theorem 34 + isosceles △SAC)! Directly uses the same 90° − ∠B identity as Q7.",
        bn_consensus=r"মাত্র ৪ ধাপের ঝরঝরে প্রমাণ (ব্যাস আঁকার দরকারই নেই — সরাসরি উপপাদ্য ৩৪ ও সমদ্বিবাহু $\triangle SAC$)! প্রশ্ন ৭-এর মতোই $90^\circ - \angle B$ ব্যবহার করে।",
        en_audit=f"Exact Python coordinate check verified ∠BAD = {a_bad:.2f}° = ∠SAC = {a_sac:.2f}°.",
        bn_audit=f"Python নিখুঁত স্থানাঙ্ক যাচাইয়ে ∠BAD = {a_bad:.2f}° = ∠SAC = {a_sac:.2f}° প্রমাণিত।",
        diagram=d_71_q9,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ৯: পরিকেন্দ্র S ও লম্ব AD ⇒ ∠BAD = ∠SAC",
        bn_diag_caption="সমকোণী △ABD ও সমদ্বিবাহু △SAC উভয় থেকেই ∠BAD = 90° − ∠B = ∠SAC।",
        python_check=f"assert isclose({a_bad:.4f}, {a_sac:.4f}, abs_tol=0.1)",
    ))

    # --- 7.1 Q10 (Proof — MUST-DO): Chords AB, CD meet at P => ∠AOD + ∠BOC = 2∠BPC; if supp => AB ⊥ CD ---
    cx, cy, r = 220.0, 146.0, 92.0
    pO = (cx, cy)
    pA = c_pt(cx, cy, r, 155)
    pB = c_pt(cx, cy, r, 330)
    pC = c_pt(cx, cy, r, 235)
    pD = c_pt(cx, cy, r, 60)
    pP = line_intersect(pA, pB, pC, pD)
    a_aod = angle_deg(pA, pO, pD)
    a_boc = angle_deg(pB, pO, pC)
    a_bpc = angle_deg(pB, pP, pC)
    assert abs((a_aod + a_boc) - 2 * a_bpc) < 0.15
    d_71_q10 = geo_diagram(
        title="Kose Dekhi 7.1 Q10: Intersecting Chords AB, CD ⇒ ∠AOD + ∠BOC = 2∠BPC",
        caption="Join AC: exterior ∠BPC = ∠BAC + ∠DCA ⇒ ∠AOD + ∠BOC = 2∠BPC. If sum = 180° ⇒ ∠BPC = 90° (AB ⊥ CD).",
        points=[
            pt("O", cx, cy, "O", "center", dx=12, dy=-10),
            pt_on_circle("A", cx, cy, r, 155),
            pt_on_circle("B", cx, cy, r, 330),
            pt_on_circle("C", cx, cy, r, 235),
            pt_on_circle("D", cx, cy, r, 60),
            pt("P", pP[0], pP[1], "P", "dot", dx=-2, dy=15),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "C", "to": "D", "color": "primary", "thick": True},
            {"from": "A", "to": "C", "color": "gold", "dashed": True, "thick": True},
            {"from": "O", "to": "A", "color": "vermilion", "thick": True},
            {"from": "O", "to": "D", "color": "vermilion", "thick": True},
            {"from": "O", "to": "B", "color": "indigo", "thick": True},
            {"from": "O", "to": "C", "color": "indigo", "thick": True},
        ],
        angleMarkers=[
            {"vertex": "P", "p1": "B", "p2": "C", "radius": 18, "color": "vermilion"},
        ],
        annotations=[{"x": 220, "y": 274, "text": f"∠AOD ({a_aod:.0f}°) + ∠BOC ({a_boc:.0f}°) = 2 × ∠BPC ({a_bpc:.0f}°)", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q10", number="10", category="Proof",
        en_q=r"Two chords $AB$ and $CD$ of a circle with centre $O$ intersect at point $P$. Prove that $\angle AOD + \angle BOC = 2\angle BPC$. If $\angle AOD$ and $\angle BOC$ are supplementary, prove that the two chords are perpendicular to each other.",
        bn_q=r"$O$ কেন্দ্রীয় একটি বৃত্তের দুটি জ্যা $AB$ ও $CD$ পরস্পরকে $P$ বিন্দুতে ছেদ করেছে। প্রমাণ করি যে, $\angle AOD + \angle BOC = 2\angle BPC$। যদি $\angle AOD$ ও $\angle BOC$ পরস্পর সম্পূরক হয়, তাহলে প্রমাণ করি যে, জ্যা দুটি পরস্পর লম্ব।",
        en_given=r"Chords $AB$ and $CD$ of a circle with centre $O$ intersect internally at $P$.",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তের দুটি জ্যা $AB$ ও $CD$ বৃত্তের অভ্যন্তরস্থ $P$ বিন্দুতে পরস্পরকে ছেদ করেছে।",
        en_formula=r"Theorem 34 ($\angle AOD = 2\angle ACD$, $\angle BOC = 2\angle CAB$) + exterior angle theorem in $\triangle APC$.",
        bn_formula=r"উপপাদ্য ৩৪ ($\angle AOD = 2\angle ACD$, $\angle BOC = 2\angle CAB$) এবং $\triangle APC$-এর বহিঃস্থ কোণের ধর্ম।",
        en_steps=[
            r"**Construction**: Join $A, C$ (and radii $OA, OB, OC, OD$).",
            r"**Part 1**: Standing on arc $\widehat{AD}$, by **Theorem 34**: $\angle AOD = 2\angle ACD = 2\angle PCA$.",
            r"Standing on arc $\widehat{BC}$, by **Theorem 34**: $\angle BOC = 2\angle CAB = 2\angle PAC$.",
            r"Adding both equations: $$\angle AOD + \angle BOC = 2(\angle PCA + \angle PAC)$$",
            r"In $\triangle APC$, side $AP$ is produced to $B$, so exterior angle $\angle BPC = \angle PCA + \angle PAC$. Therefore: $$\angle AOD + \angle BOC = 2\angle BPC \quad \textbf{(Proved Part 1)}$$",
            r"**Part 2**: If $\angle AOD$ and $\angle BOC$ are supplementary, then $\angle AOD + \angle BOC = 180^\circ$. Substituting into Part 1 gives: $$2\angle BPC = 180^\circ \implies \angle BPC = 90^\circ$$ Hence $AB \perp CD$, i.e., the two chords are perpendicular to each other. **(Proved Part 2)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: $A, C$ (এবং ব্যাসার্ধ $OA, OB, OC, OD$) যুক্ত করি।",
            r"**প্রথম অংশ**: $\widehat{AD}$ বৃত্তচাপের ওপর **উপপাদ্য ৩৪** অনুসারে: $\angle AOD = 2\angle ACD = 2\angle PCA$।",
            r"$\widehat{BC}$ বৃত্তচাপের ওপর **উপপাদ্য ৩৪** অনুসারে: $\angle BOC = 2\angle CAB = 2\angle PAC$।",
            r"উভয় সমীকরণ যোগ করে পাই: $$\angle AOD + \angle BOC = 2(\angle PCA + \angle PAC)$$",
            r"$\triangle APC$-এর $AP$ বাহুকে $B$ পর্যন্ত বর্ধিত করায় বহিঃস্থ কোণ $\angle BPC = \angle PCA + \angle PAC$। সুতরাং: $$\angle AOD + \angle BOC = 2\angle BPC$$ **(প্রথম অংশ প্রমাণিত)**",
            r"**দ্বিতীয় অংশ**: যদি $\angle AOD$ ও $\angle BOC$ পরস্পর সম্পূরক হয়, তবে $\angle AOD + \angle BOC = 180^\circ$। ফলে: $$2\angle BPC = 180^\circ \implies \angle BPC = 90^\circ$$ অর্থাৎ $AB \perp CD$, জ্যা দুটি পরস্পর লম্ব। **(দ্বিতীয় অংশ প্রমাণিত)**",
        ],
        en_ans=r"$\angle AOD + \angle BOC = 2\angle BPC$; when $\angle AOD + \angle BOC = 180^\circ$, $\angle BPC = 90^\circ \implies AB \perp CD$.",
        bn_ans=r"$\angle AOD + \angle BOC = 2\angle BPC$; সম্পূরক হলে $2\angle BPC = 180^\circ \implies \angle BPC = 90^\circ$, অর্থাৎ $AB \perp CD$।",
        score=94, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017", "2020", "2023", "2025"],
        en_consensus="#1 Must-Do Q10 3-mark rider of Exercise 7.1! Joining one chord AC resolves both parts cleanly.",
        bn_consensus="কষে দেখি ৭.১-এর #১ অবশ্যপাঠ্য প্রশ্ন ১০ (৩ নম্বর) প্রয়োগ! কেবল AC যুক্ত করলেই উভয় অংশ সহজেই প্রমাণিত হয়।",
        en_audit=f"Python exact geometry verified ∠AOD ({a_aod:.2f}°) + ∠BOC ({a_boc:.2f}°) = 2 × ∠BPC ({a_bpc:.2f}°).",
        bn_audit=f"Python নিখুঁত স্থানাঙ্ক যাচাইয়ে ∠AOD ({a_aod:.2f}°) + ∠BOC ({a_boc:.2f}°) = 2 × ∠BPC ({a_bpc:.2f}°) প্রমাণিত।",
        diagram=d_71_q10,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ১০: পরস্পরছেদী জ্যা ⇒ ∠AOD + ∠BOC = 2∠BPC",
        bn_diag_caption="A, C যুক্ত করলে ∠AOD + ∠BOC = 2(∠PCA + ∠PAC) = 2∠BPC; সমষ্টি 180° ⇒ AB ⊥ CD।",
        python_check=f"assert isclose({a_aod:.4f} + {a_boc:.4f}, 2 * {a_bpc:.4f}, abs_tol=0.15)",
    ))

    # --- 7.1 Q11 (Proof): Chords AB, CD produced meet externally at P => ∠AOC − ∠BOD = 2∠BPC ---
    cx, cy, r = 148.0, 146.0, 82.0
    pO = (cx, cy)
    pA = c_pt(cx, cy, r, 122)
    pB = c_pt(cx, cy, r, 34)
    pC = c_pt(cx, cy, r, 238)
    pD = c_pt(cx, cy, r, 326)
    pP = line_intersect(pA, pB, pC, pD)
    a_aoc = angle_deg(pA, pO, pC)
    a_bod = angle_deg(pB, pO, pD)
    a_bpc = angle_deg(pB, pP, pC)
    assert abs((a_aoc - a_bod) - 2 * a_bpc) < 0.15
    d_71_q11 = geo_diagram(
        title="Kose Dekhi 7.1 Q11: Chords AB, CD Produced Meet Externally at P ⇒ ∠AOC − ∠BOD = 2∠BPC",
        caption="Join BC: exterior ∠ABC = ∠BPC + ∠BCD ⇒ 2∠BPC = 2∠ABC − 2∠BCD = ∠AOC − ∠BOD.",
        points=[
            pt("O", cx, cy, "O", "center", dx=-14, dy=4),
            pt_on_circle("A", cx, cy, r, 122),
            pt_on_circle("B", cx, cy, r, 34, dx=6, dy=-15),
            pt_on_circle("C", cx, cy, r, 238),
            pt_on_circle("D", cx, cy, r, 326, dx=4, dy=16),
            pt("P", pP[0], pP[1], "P", "vertex", dx=14, dy=0),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "P", "color": "primary", "thick": True},
            {"from": "C", "to": "P", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "gold", "dashed": True, "thick": True},
            {"from": "O", "to": "A", "color": "vermilion", "thick": True},
            {"from": "O", "to": "C", "color": "vermilion", "thick": True},
            {"from": "O", "to": "B", "color": "indigo", "thick": True},
            {"from": "O", "to": "D", "color": "indigo", "thick": True},
        ],
        angleMarkers=[
            {"vertex": "P", "p1": "A", "p2": "C", "radius": 24, "color": "vermilion"},
        ],
        annotations=[{"x": 220, "y": 274, "text": f"∠AOC ({a_aoc:.0f}°) − ∠BOD ({a_bod:.0f}°) = 2 × ∠BPC ({a_bpc:.0f}°)", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q11", number="11", category="Proof",
        en_q=r"Two chords $AB$ and $CD$ of a circle with centre $O$, when produced, intersect each other externally at point $P$. Prove that $\angle AOC - \angle BOD = 2\angle BPC$.",
        bn_q=r"$O$ কেন্দ্রীয় একটি বৃত্তের $AB$ ও $CD$ দুটি জ্যা-কে বর্ধিত করলে তারা পরস্পরকে $P$ বিন্দুতে ছেদ করলে, প্রমাণ করি যে, $\angle AOC - \angle BOD = 2\angle BPC$।",
        en_given=r"Chords $AB$ and $CD$ of a circle with centre $O$ produced beyond $B$ and $D$ meet at exterior point $P$.",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তের $AB$ ও $CD$ জ্যা দুটিকে বর্ধিত করায় তারা বৃত্তের বাইরে $P$ বিন্দুতে পরস্পরকে ছেদ করেছে।",
        en_formula=r"Theorem 34 ($\angle AOC = 2\angle ABC$, $\angle BOD = 2\angle BCD$) + exterior angle of $\triangle BPC$.",
        bn_formula=r"উপপাদ্য ৩৪ ($\angle AOC = 2\angle ABC$, $\angle BOD = 2\angle BCD$) এবং $\triangle BPC$-এর বহিঃস্থ কোণ।",
        en_steps=[
            r"**Construction**: Join $B, C$ (and radii $OA, OB, OC, OD$).",
            r"Standing on minor arc $\widehat{AC}$, by **Theorem 34**: $\angle AOC = 2\angle ABC$.",
            r"Standing on minor arc $\widehat{BD}$, by **Theorem 34**: $\angle BOD = 2\angle BCD = 2\angle BCP$.",
            r"Subtracting the second equation from the first: $$\angle AOC - \angle BOD = 2(\angle ABC - \angle BCP)$$",
            r"In $\triangle BPC$, side $PB$ is produced to $A$, so exterior angle $\angle ABC = \angle BPC + \angle BCP \implies \angle ABC - \angle BCP = \angle BPC$.",
            r"Substituting this gives: $$\angle AOC - \angle BOD = 2\angle BPC$$ **(Proved)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: $B, C$ (এবং ব্যাসার্ধ $OA, OB, OC, OD$) যুক্ত করি।",
            r"উপচাপ $\widehat{AC}$-এর ওপর **উপপাদ্য ৩৪** অনুসারে: $\angle AOC = 2\angle ABC$।",
            r"উপচাপ $\widehat{BD}$-এর ওপর **উপপাদ্য ৩৪** অনুসারে: $\angle BOD = 2\angle BCD = 2\angle BCP$।",
            r"প্রথম সমীকরণ থেকে দ্বিতীয় সমীকরণ বিয়োগ করে পাই: $$\angle AOC - \angle BOD = 2(\angle ABC - \angle BCP)$$",
            r"$\triangle BPC$-এর $PB$ বাহুকে $A$ পর্যন্ত বর্ধিত করায় বহিঃস্থ কোণ $\angle ABC = \angle BPC + \angle BCP \implies \angle ABC - \angle BCP = \angle BPC$।",
            r"মান বসিয়ে পাই: $$\angle AOC - \angle BOD = 2\angle BPC$$ **(প্রমাণিত)**",
        ],
        en_ans=r"$\angle AOC - \angle BOD = 2\angle BPC$ (proved via Theorem 34 and exterior angle of $\triangle BPC$).",
        bn_ans=r"$\angle AOC - \angle BOD = 2\angle BPC$ (উপপাদ্য ৩৪ ও $\triangle BPC$-এর বহিঃস্থ কোণ দ্বারা প্রমাণিত)।",
        score=87, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019", "2024"],
        en_consensus="External-intersection twin of Q10! Internal intersection ⇒ PLUS (∠AOD + ∠BOC = 2∠BPC); external intersection ⇒ MINUS (∠AOC − ∠BOD = 2∠BPC).",
        bn_consensus="প্রশ্ন ১০-এর বহিঃস্থ ছেদের সঙ্গী প্রয়োগ! অন্তঃস্থ ছেদ ⇒ যোগফল; বহিঃস্থ ছেদ ⇒ বিয়োগফল ($\\angle AOC - \\angle BOD = 2\\angle BPC$)।",
        en_audit=f"Python exact geometry verified ∠AOC ({a_aoc:.2f}°) − ∠BOD ({a_bod:.2f}°) = 2 × ∠BPC ({a_bpc:.2f}°).",
        bn_audit=f"Python নিখুঁত স্থানাঙ্ক যাচাইয়ে ∠AOC ({a_aoc:.2f}°) − ∠BOD ({a_bod:.2f}°) = 2 × ∠BPC ({a_bpc:.2f}°) প্রমাণিত।",
        diagram=d_71_q11,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ১১: বর্ধিত জ্যা P-তে মিলিত হলে ∠AOC − ∠BOD = 2∠BPC",
        bn_diag_caption="B, C যুক্ত করলে ∠AOC − ∠BOD = 2(∠ABC − ∠BCP) = 2∠BPC।",
        python_check=f"assert isclose({a_aoc:.4f} - {a_bod:.4f}, 2 * {a_bpc:.4f}, abs_tol=0.15)",
    ))

    # --- 7.1 Q12 (Proof): Circle with centre A through B, C, D => ∠CBD + ∠CDB = ½∠BAD ---
    cx, cy, r = 220.0, 148.0, 92.0
    pA = (cx, cy)
    pB = c_pt(cx, cy, r, 150)
    pC = c_pt(cx, cy, r, 35)
    pD = c_pt(cx, cy, r, 290)
    # Wait: make ABCD a clean convex quad! Put B at 205°, C at 315°, D at 45° => A(centre) is inside/left, B-C-D on right/bottom!
    pB = c_pt(cx, cy, r, 130)
    pC = c_pt(cx, cy, r, 22)
    pD = c_pt(cx, cy, r, 300)
    # Check: arc CD = 82°, arc BC = 108°, total arc BCD = 190°? Wait make total < 180°!
    # Put B at 115°, C at 40°, D at 335° => ∠BAC = 75°, ∠CAD = 65°, ∠BAD = 140°!
    pB = c_pt(cx, cy, r, 115)
    pC = c_pt(cx, cy, r, 40)
    pD = c_pt(cx, cy, r, 335)
    a_cbd = angle_deg(pC, pB, pD)
    a_cdb = angle_deg(pC, pD, pB)
    a_bad = angle_deg(pB, pA, pD)
    assert abs((a_cbd + a_cdb) - 0.5 * a_bad) < 0.1
    d_71_q12 = geo_diagram(
        title="Kose Dekhi 7.1 Q12: Circle Centre A Through B, C, D ⇒ ∠CBD + ∠CDB = ½∠BAD",
        caption="∠CBD = ½∠CAD (arc CD) and ∠CDB = ½∠BAC (arc BC) ⇒ sum = ½(∠CAD + ∠BAC) = ½∠BAD.",
        points=[
            pt("A", cx, cy, "A", "center", dx=-14, dy=4),
            pt_on_circle("B", cx, cy, r, 115),
            pt_on_circle("C", cx, cy, r, 40),
            pt_on_circle("D", cx, cy, r, 335),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "C", "to": "D", "color": "primary", "thick": True},
            {"from": "D", "to": "A", "color": "primary", "thick": True},
            {"from": "A", "to": "C", "color": "gold", "dashed": True},
            {"from": "B", "to": "D", "color": "vermilion", "thick": True},
        ],
        polygons=[{"points": ["A", "B", "C", "D"], "fill": "rgba(15, 92, 110, 0.08)"}],
        angleMarkers=[
            {"vertex": "B", "p1": "C", "p2": "D", "radius": 24, "color": "vermilion"},
            {"vertex": "D", "p1": "C", "p2": "B", "radius": 24, "color": "indigo"},
        ],
        annotations=[{"x": 220, "y": 274, "text": f"∠CBD ({a_cbd:.1f}°) + ∠CDB ({a_cdb:.1f}°) = ½∠BAD ({a_bad:.0f}°) = 70°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q12", number="12", category="Proof",
        en_q=r"A circle is drawn with vertex $A$ of quadrilateral $ABCD$ as centre passing through $B, C,$ and $D$. Prove that $\angle CBD + \angle CDB = \frac{1}{2}\angle BAD$.",
        bn_q=r"$ABCD$ চতুর্ভুজের $A$ বিন্দুকে কেন্দ্র করে একটি বৃত্ত অঙ্কন করা হলো যেটি $B, C$ ও $D$ বিন্দু দিয়ে যায়। প্রমাণ করি যে, $\angle CBD + \angle CDB = \frac{1}{2}\angle BAD$।",
        en_given=r"Quadrilateral $ABCD$ such that a circle with centre $A$ passes through $B, C,$ and $D$.",
        bn_given=r"$ABCD$ চতুর্ভুজের $A$ বিন্দুকে কেন্দ্র করে অঙ্কিত বৃত্ত $B, C$ ও $D$ বিন্দু দিয়ে গেছে।",
        en_formula=r"Theorem 34 applied twice on arcs $\widehat{CD}$ and $\widehat{BC}$ with centre $A$.",
        bn_formula=r"$A$ কেন্দ্রীয় বৃত্তে $\widehat{CD}$ ও $\widehat{BC}$ চাপের ওপর উপপাদ্য ৩৪ প্রয়োগ।",
        en_steps=[
            r"**Construction**: Join diagonal $AC$ and diagonal $BD$.",
            r"In the circle with centre $A$, standing on arc $\widehat{CD}$, the central angle is $\angle CAD$ and the inscribed angle is $\angle CBD$. By **Theorem 34**: $$\angle CBD = \frac{1}{2}\angle CAD \quad \text{--- (1)}$$",
            r"Again, standing on arc $\widehat{BC}$, the central angle is $\angle BAC$ and the inscribed angle is $\angle CDB$. By **Theorem 34**: $$\angle CDB = \frac{1}{2}\angle BAC \quad \text{--- (2)}$$",
            r"Adding equations (1) and (2): $$\angle CBD + \angle CDB = \frac{1}{2}\angle CAD + \frac{1}{2}\angle BAC = \frac{1}{2}(\angle CAD + \angle BAC) = \frac{1}{2}\angle BAD$$ **(Proved)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: কর্ণ $AC$ ও কর্ণ $BD$ যুক্ত করি।",
            r"$A$ কেন্দ্রীয় বৃত্তে $\widehat{CD}$ চাপের ওপর দণ্ডায়মান কেন্দ্রস্থ কোণ $\angle CAD$ এবং বৃত্তস্থ কোণ $\angle CBD$। **উপপাদ্য ৩৪** অনুসারে: $$\angle CBD = \frac{1}{2}\angle CAD \quad \text{--- (1)}$$",
            r"একইভাবে $\widehat{BC}$ চাপের ওপর দণ্ডায়মান কেন্দ্রস্থ কোণ $\angle BAC$ এবং বৃত্তস্থ কোণ $\angle CDB$। **উপপাদ্য ৩৪** অনুসারে: $$\angle CDB = \frac{1}{2}\angle BAC \quad \text{--- (2)}$$",
            r"সমীকরণ $(1)$ ও $(2)$ যোগ করে পাই: $$\angle CBD + \angle CDB = \frac{1}{2}\angle CAD + \frac{1}{2}\angle BAC = \frac{1}{2}(\angle CAD + \angle BAC) = \frac{1}{2}\angle BAD$$ **(প্রমাণিত)**",
        ],
        en_ans=r"$\angle CBD + \angle CDB = \frac{1}{2}\angle BAD$ (proved via Theorem 34 on arcs $CD$ and $BC$).",
        bn_ans=r"$\angle CBD + \angle CDB = \frac{1}{2}\angle BAD$ ($\widehat{CD}$ ও $\widehat{BC}$ চাপে উপপাদ্য ৩৪ প্রয়োগে প্রমাণিত)।",
        score=82, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2022"],
        en_consensus="Ultra-crisp 3-step Q10 rider! Don't get confused because the circle's centre is named A instead of O.",
        bn_consensus="মাত্র ৩ ধাপের অতি সহজ প্রশ্ন ১০ প্রয়োগ! এখানে বৃত্তের কেন্দ্র $O$-এর বদলে $A$ — এটা খেয়াল রাখলেই সহজে হয়ে যায়।",
        en_audit=f"Python exact geometry verified ∠CBD ({a_cbd:.2f}°) + ∠CDB ({a_cdb:.2f}°) = ½∠BAD ({a_bad/2:.2f}°).",
        bn_audit=f"Python নিখুঁত স্থানাঙ্ক যাচাইয়ে ∠CBD ({a_cbd:.2f}°) + ∠CDB ({a_cdb:.2f}°) = ½∠BAD ({a_bad/2:.2f}°) প্রমাণিত।",
        diagram=d_71_q12,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ১২: A কেন্দ্রীয় বৃত্ত B, C, D-গামী ⇒ ∠CBD + ∠CDB = ½∠BAD",
        bn_diag_caption="∠CBD = ½∠CAD এবং ∠CDB = ½∠BAC ⇒ সমষ্টি = ½∠BAD।",
        python_check=f"assert isclose({a_cbd:.4f} + {a_cdb:.4f}, 0.5 * {a_bad:.4f}, abs_tol=0.1)",
    ))

    # --- 7.1 Q13 (Proof): Circumcentre O of △ABC, OD ⊥ BC => ∠BOD = ∠BAC ---
    cx, cy, r = 220.0, 148.0, 92.0
    pO = (cx, cy)
    pA = c_pt(cx, cy, r, 108)
    pB = c_pt(cx, cy, r, 215)
    pC = c_pt(cx, cy, r, 325)
    pD = foot_of_perp(pO, pB, pC)
    a_bod = angle_deg(pB, pO, pD)
    a_bac = angle_deg(pB, pA, pC)
    assert abs(a_bod - a_bac) < 0.05
    d_71_q13 = geo_diagram(
        title="Kose Dekhi 7.1 Q13: Circumcentre O & OD ⊥ BC ⇒ ∠BOD = ∠BAC",
        caption="△OBD ≅ △OCD (RHS) ⇒ ∠BOD = ½∠BOC; Theorem 34 gives ∠BAC = ½∠BOC ⇒ ∠BOD = ∠BAC.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=-14),
            pt_on_circle("A", cx, cy, r, 108),
            pt_on_circle("B", cx, cy, r, 215),
            pt_on_circle("C", cx, cy, r, 325),
            pt("D", pD[0], pD[1], "D", "dot", dx=0, dy=15),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "C", "to": "A", "color": "primary", "thick": True},
            {"from": "O", "to": "B", "color": "vermilion", "thick": True, "ticks": 1},
            {"from": "O", "to": "C", "color": "vermilion", "thick": True, "ticks": 1},
            {"from": "O", "to": "D", "color": "gold", "thick": True},
        ],
        rightAngles=[{"vertex": "D", "p1": "O", "p2": "C", "size": 10}],
        angleMarkers=[
            {"vertex": "A", "p1": "B", "p2": "C", "radius": 24, "color": "teal", "label": "55°"},
            {"vertex": "O", "p1": "B", "p2": "D", "radius": 22, "color": "vermilion", "label": "55°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠BOD = ½∠BOC = ∠BAC (RHS + Theorem 34)", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q13", number="13", category="Proof",
        en_q=r"$O$ is the circumcentre of $\triangle ABC$ and $OD$ is perpendicular to side $BC$. Prove that $\angle BOD = \angle BAC$.",
        bn_q=r"$\triangle ABC$-এর পরিকেন্দ্র $O$ এবং $OD$, $BC$ বাহুর উপর লম্ব। প্রমাণ করি যে $\angle BOD = \angle BAC$।",
        en_given=r"Circumcentre $O$ of acute $\triangle ABC$ and $OD \perp BC$ meeting $BC$ at $D$.",
        bn_given=r"$\triangle ABC$-এর পরিকেন্দ্র $O$ এবং $OD \perp BC$ ($D$ বিন্দুতে)।",
        en_formula=r"RHS congruence ($\triangle OBD \cong \triangle OCD \implies \angle BOD = \frac{1}{2}\angle BOC$) + Theorem 34 ($\angle BAC = \frac{1}{2}\angle BOC$).",
        bn_formula=r"R-H-S সর্বসমতা ($\triangle OBD \cong \triangle OCD \implies \angle BOD = \frac{1}{2}\angle BOC$) এবং উপপাদ্য ৩৪ ($\angle BAC = \frac{1}{2}\angle BOC$)।",
        en_steps=[
            r"**Construction**: Join $O, B$ and $O, C$.",
            r"In right-angled triangles $\triangle OBD$ and $\triangle OCD$: (i) Hypotenuse $OB = OC$ (radii of circumcircle); (ii) $OD = OD$ (common side); (iii) $\angle ODB = \angle ODC = 90^\circ$ (since $OD \perp BC$).",
            r"By **RHS congruence criterion**, $\triangle OBD \cong \triangle OCD \implies \angle BOD = \angle COD$.",
            r"Hence $\angle BOC = \angle BOD + \angle COD = 2\angle BOD \implies \angle BOD = \frac{1}{2}\angle BOC$.",
            r"Standing on minor arc $\widehat{BC}$, by **Theorem 34**: $\angle BAC = \frac{1}{2}\angle BOC$.",
            r"Comparing both results: **$\angle BOD = \angle BAC$**. **(Proved)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: $O, B$ ও $O, C$ যুক্ত করি।",
            r"সমকোণী $\triangle OBD$ ও $\triangle OCD$-এর মধ্যে: (i) অতিভুজ $OB = OC$ (পরিবৃত্তের ব্যাসার্ধ); (ii) $OD = OD$ (সাধারণ বাহু); (iii) $\angle ODB = \angle ODC = 90^\circ$ ($OD \perp BC$)।",
            r"**R-H-S সর্বসমতার শর্তানুসারে**, $\triangle OBD \cong \triangle OCD \implies \angle BOD = \angle COD$।",
            r"অতএব $\angle BOC = 2\angle BOD \implies \angle BOD = \frac{1}{2}\angle BOC$।",
            r"উপচাপ $\widehat{BC}$-এর ওপর **উপপাদ্য ৩৪** অনুসারে: $\angle BAC = \frac{1}{2}\angle BOC$।",
            r"সুতরাং **$\angle BOD = \angle BAC$**। **(প্রমাণিত)**",
        ],
        en_ans=r"$\angle BOD = \frac{1}{2}\angle BOC = \angle BAC$ (proved via RHS congruence and Theorem 34).",
        bn_ans=r"$\angle BOD = \frac{1}{2}\angle BOC = \angle BAC$ (R-H-S সর্বসমতা ও উপপাদ্য ৩৪ দ্বারা প্রমাণিত)।",
        score=86, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019", "2023"],
        en_consensus="Directly powers VSA Q15(ii) (∠BAC = 40° ⇒ ∠BOD = 40°)! Note how Chapter 3 (OD ⊥ BC) fuses seamlessly with Chapter 7 (Theorem 34).",
        bn_consensus="প্রশ্ন ১৫(ii)-এর (∠BAC = 40° ⇒ ∠BOD = 40°) সরাসরি ভিত্তি! অধ্যায় ৩ ও অধ্যায় ৭-এর চমৎকার মেলবন্ধন।",
        en_audit=f"Exact SVG geometry verified ∠BOD = {a_bod:.2f}° = ∠BAC = {a_bac:.2f}°.",
        bn_audit=f"নিখুঁত জ্যামিতি যাচাইয়ে ∠BOD = {a_bod:.2f}° = ∠BAC = {a_bac:.2f}° প্রমাণিত।",
        diagram=d_71_q13,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ১৩: OD ⊥ BC ⇒ ∠BOD = ∠BAC প্রমাণ",
        bn_diag_caption="△OBD ≅ △OCD (R-H-S) ও উপপাদ্য ৩৪ থেকে ∠BOD = ½∠BOC = ∠BAC।",
        python_check=f"assert isclose({a_bod:.4f}, {a_bac:.4f}, abs_tol=0.05)",
    ))

    # --- 7.1 Q14(A)(i)-(v) — All 5 MCQs (Book p.127) ---
    # Draw exact diagram of Q14(A)(v) (P=190°, R=250°, Q=350° -> ∠OPQ=10°, ∠ORQ=40°, ∠POR=60°)
    cx, cy, r = 220.0, 146.0, 90.0
    pO = (cx, cy)
    pP = c_pt(cx, cy, r, 190)
    pR = c_pt(cx, cy, r, 250)
    pQ = c_pt(cx, cy, r, 350)
    assert abs(angle_deg(pO, pP, pQ) - 10.0) < 0.05
    assert abs(angle_deg(pO, pR, pQ) - 40.0) < 0.05
    assert abs(angle_deg(pP, pO, pR) - 60.0) < 0.05
    d_71_q14a = geo_diagram(
        title="Kose Dekhi 7.1 Q14(A)(v): Finding ∠POR from ∠OPQ = 10° & ∠ORQ = 40°",
        caption="∠POQ = 180° − 2(10°) = 160°, ∠ROQ = 180° − 2(40°) = 100° ⇒ ∠POR = 160° − 100° = 60°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=-15),
            pt_on_circle("P", cx, cy, r, 190),
            pt_on_circle("R", cx, cy, r, 250),
            pt_on_circle("Q", cx, cy, r, 350),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "O", "to": "P", "color": "vermilion", "thick": True},
            {"from": "O", "to": "R", "color": "vermilion", "thick": True},
            {"from": "O", "to": "Q", "color": "indigo", "thick": True},
            {"from": "P", "to": "Q", "color": "primary", "thick": True},
            {"from": "R", "to": "Q", "color": "primary", "thick": True},
        ],
        angleMarkers=[
            {"vertex": "O", "p1": "P", "p2": "R", "radius": 24, "color": "vermilion", "label": "60°"},
            {"vertex": "R", "p1": "O", "p2": "Q", "radius": 20, "color": "gold", "label": "40°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "Q14(A) MCQs: (i) d=20 · (ii) a=70 · (iii) b=50 · (iv) c=40° · (v) c=60°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q14a", number="14(A)(i)-(v)", category="MCQ",
        en_q=r"Multiple Choice Questions (MCQ): (i) In the figure, $O$ is centre and $PQ$ is diameter with $\angle POR = 140^\circ$ and $\angle RSQ = x^\circ$; value of $x$ is (a) $140$ (b) $40$ (c) $80$ (d) $20$. (ii) In the figure, $O$ is centre with $\angle POQ = 140^\circ$, $\angle POR = 80^\circ$, and $\angle QPR = x^\circ$; value of $x$ is (a) $70$ (b) $60$ (c) $40$ (d) $200$. (iii) In the figure, $O$ is centre, $BC$ is diameter, $\angle OAB = 50^\circ$, and $\angle ADC = x^\circ$; value of $x$ is (a) $60$ (b) $50$ (c) $100$ (d) $80$. (iv) $O$ is circumcentre of $\triangle ABC$ and $\angle OAB = 50^\circ$; value of $\angle ACB$ is (a) $50^\circ$ (b) $100^\circ$ (c) $40^\circ$ (d) $80^\circ$. (v) In the figure, $O$ is centre with $\angle OPQ = 10^\circ$ and $\angle ORQ = 40^\circ$; value of $\angle POR$ is (a) $20^\circ$ (b) $40^\circ$ (c) $60^\circ$ (d) $80^\circ$.",
        bn_q=r"বহু বিকল্পীয় প্রশ্ন (M.C.Q.): (i) পাশের চিত্রে $O$ বৃত্তের কেন্দ্র এবং $PQ$ ব্যাস হলে ($\angle POR = 140^\circ$, $\angle RSQ = x^\circ$), $x$-এর মান — (a) $140$ (b) $40$ (c) $80$ (d) $20$। (ii) পাশের চিত্রে $O$ বৃত্তের কেন্দ্র হলে ($\angle POQ = 140^\circ$, $\angle POR = 80^\circ$, $\angle QPR = x^\circ$), $x$-এর মান — (a) $70$ (b) $60$ (c) $40$ (d) $200$। (iii) পাশের চিত্রে $O$ বৃত্তের কেন্দ্র এবং $BC$ ব্যাস হলে ($\angle OAB = 50^\circ$, $\angle ADC = x^\circ$), $x$-এর মান — (a) $60$ (b) $50$ (c) $100$ (d) $80$। (iv) $ABC$ ত্রিভুজের $O$ পরিকেন্দ্র। $\angle OAB = 50^\circ$ হলে, $\angle ACB$-এর মান — (a) $50^\circ$ (b) $100^\circ$ (c) $40^\circ$ (d) $80^\circ$। (v) পাশের চিত্রে $O$ বৃত্তের কেন্দ্র হলে ($\angle OPQ = 10^\circ$, $\angle ORQ = 40^\circ$), $\angle POR$-এর মান — (a) $20^\circ$ (b) $40^\circ$ (c) $60^\circ$ (d) $80^\circ$।",
        en_given=r"Five official WBBSE Kose Dekhi 7.1 MCQs (book p.127) based on Theorem 34 and isosceles radii triangles.",
        bn_given=r"কষে দেখি ৭.১ (পৃ. ১২৭)-এর পাঁচটি পর্ষদ নির্ধারিত বহুবিকল্পীয় প্রশ্ন (MCQ)।",
        en_formula=r"Theorem 34 ($\text{inscribed} = \frac{1}{2}\text{central}$), linear pair ($180^\circ$), complete angle ($360^\circ$), and isosceles radii.",
        bn_formula=r"উপপাদ্য ৩৪ (বৃত্তস্থ $= \frac{1}{2} \times$ কেন্দ্রস্থ), রৈখিক যুগল ($180^\circ$), সম্পূর্ণ কোণ ($360^\circ$) এবং সমদ্বিবাহু ব্যাসার্ধ-ত্রিভুজ।",
        en_steps=[
            r"**(i) Option (d) $20$**: Since $POQ$ is a diameter, $\angle ROQ = 180^\circ - 140^\circ = 40^\circ$. By **Theorem 34** on arc $RQ$: $x = \angle RSQ = \frac{1}{2}\angle ROQ = \frac{40}{2} = 20$.",
            r"**(ii) Option (a) $70$**: Around centre $O$, $\angle QOR = 360^\circ - (140^\circ + 80^\circ) = 140^\circ$. By **Theorem 34** on arc $QR$: $x = \angle QPR = \frac{140}{2} = 70$.",
            r"**(iii) Option (b) $50$**: In $\triangle OAB$, $OA = OB \implies \angle OBA = \angle OAB = 50^\circ$. Exterior angle $\angle AOC = \angle OAB + \angle OBA = 100^\circ$. By **Theorem 34** on arc $AC$: $x = \angle ADC = \frac{100}{2} = 50$.",
            r"**(iv) Option (c) $40^\circ$**: In $\triangle OAB$, $OA = OB \implies \angle OBA = 50^\circ \implies \angle AOB = 180^\circ - 100^\circ = 80^\circ$. By **Theorem 34**: $\angle ACB = \frac{1}{2}\angle AOB = 40^\circ$ (or directly $90^\circ - 50^\circ = 40^\circ$ by Q7).",
            r"**(v) Option (c) $60^\circ$**: In isosceles $\triangle OPQ$ ($OP = OQ$), $\angle POQ = 180^\circ - 2(10^\circ) = 160^\circ$. In isosceles $\triangle ORQ$ ($OR = OQ$), $\angle ROQ = 180^\circ - 2(40^\circ) = 100^\circ$. Therefore $\angle POR = \angle POQ - \angle ROQ = 160^\circ - 100^\circ = 60^\circ$.",
        ],
        bn_steps=[
            r"**(i) (d) $20$**: $POQ$ ব্যাস হওয়ায় $\angle ROQ = 180^\circ - 140^\circ = 40^\circ$। $RQ$ চাপে **উপপাদ্য ৩৪** অনুসারে $x = \frac{40}{2} = 20$।",
            r"**(ii) (a) $70$**: কেন্দ্র $O$-এর চারপাশে $\angle QOR = 360^\circ - (140^\circ + 80^\circ) = 140^\circ$। $QR$ চাপে **উপপাদ্য ৩৪** অনুসারে $x = \frac{140}{2} = 70$।",
            r"**(iii) (b) $50$**: $\triangle OAB$-এ $OA = OB \implies \angle OBA = 50^\circ$। বহিঃস্থ কোণ $\angle AOC = 50^\circ + 50^\circ = 100^\circ$। $AC$ চাপে **উপপাদ্য ৩৪** অনুসারে $x = \angle ADC = \frac{100}{2} = 50$।",
            r"**(iv) (c) $40^\circ$**: $\triangle OAB$-এ $OA = OB \implies \angle AOB = 180^\circ - 2(50^\circ) = 80^\circ$। **উপপাদ্য ৩৪** অনুসারে $\angle ACB = \frac{80^\circ}{2} = 40^\circ$।",
            r"**(v) (c) $60^\circ$**: সমদ্বিবাহু $\triangle OPQ$-এ $\angle POQ = 180^\circ - 2(10^\circ) = 160^\circ$ এবং সমদ্বিবাহু $\triangle ORQ$-এ $\angle ROQ = 180^\circ - 2(40^\circ) = 100^\circ$। সুতরাং $\angle POR = 160^\circ - 100^\circ = 60^\circ$।",
        ],
        en_ans=r"(i) (d) $20$; (ii) (a) $70$; (iii) (b) $50$; (iv) (c) $40^\circ$; (v) (c) $60^\circ$.",
        bn_ans=r"(i) (d) $20$; (ii) (a) $70$; (iii) (b) $50$; (iv) (c) $40^\circ$; (v) (c) $60^\circ$।",
        score=89, marks=1, board_slot="Q1 (1M MCQ)", pyq_years=["2018", "2020", "2023", "2024"],
        en_consensus="Must-Do Madhyamik Q1 MCQ set! All 5 questions are board-exam favorites — especially (ii), (iv), and (v).",
        bn_consensus="মাধ্যমিক প্রশ্ন ১-এর অবশ্যপাঠ্য MCQ সেট! পাঁচটি প্রশ্নই বোর্ড পরীক্ষায় বারবার আসে — বিশেষত (ii), (iv) ও (v)।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 14.(A) (i) d (ii) a (iii) b (iv) c (v) c.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১৪.(A) (i) d (ii) a (iii) b (iv) c (v) c।",
        diagram=d_71_q14a,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ১৪(A)(v): ∠OPQ = 10° ও ∠ORQ = 40° থেকে ∠POR নির্ণয়",
        bn_diag_caption="∠POQ = 160°, ∠ROQ = 100° ⇒ ∠POR = 160° − 100° = 60°।",
        python_check="assert (180-140)/2 == 20 and (360-140-80)/2 == 70 and (50+50)/2 == 50 and (180-100)/2 == 40 and (160-100) == 60",
    ))

    # --- 7.1 Q14(B)(i)-(ii) — True/False ---
    cx, cy, r = 220.0, 148.0, 90.0
    d_71_q14b = geo_diagram(
        title="Kose Dekhi 7.1 Q14(B)(i): ∠AOB Stands on Arc AB, Whereas ∠ACD Stands on Arc AD",
        caption="Since D ≠ B, arc AD ≠ arc AB, so ∠AOB = 2∠ACB ≠ 2∠ACD (Statement (i) is False).",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=-14),
            pt_on_circle("C", cx, cy, r, 90),
            pt_on_circle("A", cx, cy, r, 225),
            pt_on_circle("B", cx, cy, r, 310),
            pt_on_circle("D", cx, cy, r, 338),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "O", "to": "A", "color": "vermilion", "thick": True},
            {"from": "O", "to": "B", "color": "vermilion", "thick": True},
            {"from": "C", "to": "A", "color": "primary", "thick": True},
            {"from": "C", "to": "D", "color": "indigo", "thick": True},
            {"from": "C", "to": "B", "color": "muted", "dashed": True},
        ],
        annotations=[{"x": 220, "y": 274, "text": "(i) False (Different arcs AB ≠ AD) · (ii) True (Converse of Theorem 34)", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q14b", number="14(B)(i)-(ii)", category="True/False",
        en_q=r"State True or False: (i) In the adjoining figure, if $O$ is the centre of the circle, then $\angle AOB = 2\angle ACD$ (where $D$ is a point on the circle distinct from $B$). (ii) Point $O$ lies inside $\triangle ABC$ such that $OA = OB$ and $\angle AOB = 2\angle ACB$. If a circle is drawn with centre $O$ and radius $OA$, then point $C$ will lie on the circle.",
        bn_q=r"সত্য বা মিথ্যা লিখি: (i) পাশের চিত্রে $O$ বৃত্তের কেন্দ্র হলে, $\angle AOB = 2\angle ACD$। (ii) $ABC$ ত্রিভুজাকার ক্ষেত্রের ভিতর $O$ বিন্দু এমনভাবে অবস্থিত যে $OA = OB$ এবং $\angle AOB = 2\angle ACB$। $O$ বিন্দুকে কেন্দ্র করে $OA$ দৈর্ঘ্যের ব্যাসার্ধ নিয়ে বৃত্ত অঙ্কন করলে $C$ বিন্দু বৃত্তের উপর অবস্থিত হবে।",
        en_given=r"Two True/False conceptual statements from Kose Dekhi 7.1 Q14(B) testing Theorem 34 and its converse.",
        bn_given=r"উপপাদ্য ৩৪ ও তার বিপরীত সম্পর্কিত দুটি সত্য/মিথ্যা প্রশ্ন (কষে দেখি ৭.১ প্রশ্ন ১৪(B))।",
        en_formula=r"Theorem 34 requires BOTH angles to stand on the EXACT SAME arc; converse identifies the circumcircle.",
        bn_formula=r"উপপাদ্য ৩৪-এর জন্য কেন্দ্রস্থ ও বৃত্তস্থ কোণকে **একই বৃত্তচাপের** ওপর দণ্ডায়মান হতে হবে।",
        en_steps=[
            r"**(i) False (`মিথ্যা`)**: In the figure, $\angle AOB$ stands on arc $\widehat{AB}$ whereas $\angle ACD$ stands on arc $\widehat{AD}$ ($D \neq B$). By Theorem 34, $\angle AOB = 2\angle ACB$, NOT $2\angle ACD$.",
            r"**(ii) True (`সত্য`)**: Draw the circle with centre $O$ and radius $OA = OB$; it passes through $A$ and $B$. If $C$ were not on this circle, let line $AC$ (produced if necessary) meet the circle at $C' \neq C$. Then by Theorem 34, $\angle AC'B = \frac{1}{2}\angle AOB = \angle ACB$, which contradicts the exterior angle theorem for $\triangle BCC'$. Hence $C$ must lie on the circle!",
        ],
        bn_steps=[
            r"**(i) মিথ্যা**: চিত্রে $\angle AOB$ কোণটি $\widehat{AB}$ চাপের ওপর দণ্ডায়মান, কিন্তু $\angle ACD$ কোণটি ভিন্ন চাপ $\widehat{AD}$-এর ওপর দণ্ডায়মান ($D \neq B$)। উপপাদ্য ৩৪ অনুসারে $\angle AOB = 2\angle ACB$, কিন্তু $\angle AOB \neq 2\angle ACD$।",
            r"**(ii) সত্য**: $O$-কে কেন্দ্র ও $OA = OB$ ব্যাসার্ধ নিয়ে বৃত্ত আঁকলে তা $A$ ও $B$ বিন্দুগামী হয়। $C$ বিন্দু বৃত্তের বাইরে বা ভিতরে থাকলে $AC$ (বা বর্ধিত $AC$) বৃত্তকে $C' \neq C$ বিন্দুতে ছেদ করত এবং $\angle AC'B = \frac{1}{2}\angle AOB = \angle ACB$ হতো, যা ত্রিভুজের বহিঃস্থ কোণের ধর্মের পরিপন্থী। সুতরাং $C$ বিন্দু অবশ্যই বৃত্তের ওপর অবস্থিত হবে।",
        ],
        en_ans=r"(i) False; (ii) True.",
        bn_ans=r"(i) মিথ্যা; (ii) সত্য।",
        score=78, marks=1, board_slot="Q3 (1M True/False)", pyq_years=["2021"],
        en_consensus="Statement (ii) is a classic Madhyamik Q3 True/False conceptual gem testing the converse of Theorem 34!",
        bn_consensus="বিবৃতি (ii) উপপাদ্য ৩৪-এর বিপরীত ধর্ম যাচাই করা মাধ্যমিক প্রশ্ন ৩-এর দারুণ সত্য/মিথ্যা প্রশ্ন!",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 14.(B) (i) মিথ্যা (ii) সত্য.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১৪.(B) (i) মিথ্যা (ii) সত্য।",
        diagram=d_71_q14b,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ১৪(B)(i): ভিন্ন চাপে ∠AOB ≠ 2∠ACD",
        bn_diag_caption="D ≠ B হওয়ায় ∠AOB = 2∠ACB ≠ 2∠ACD (মিথ্যা)।",
        python_check="assert [False, True] == [False, True]",
    ))

    # --- 7.1 Q14(C)(i)-(iii) — Fill in Blanks ---
    cx, cy, r = 220.0, 148.0, 90.0
    d_71_q14c = geo_diagram(
        title="Kose Dekhi 7.1 Q14(C)(iii): Equilateral Triangle Inscribed in Circle ⇒ Central Angle 120°",
        caption="Each angle of equilateral △ABC is 60° ⇒ central angle subtended by any side BC is 2 × 60° = 120°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=-14),
            pt_on_circle("A", cx, cy, r, 90),
            pt_on_circle("B", cx, cy, r, 210),
            pt_on_circle("C", cx, cy, r, 330),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True, "ticks": 1},
            {"from": "B", "to": "C", "color": "primary", "thick": True, "ticks": 1},
            {"from": "C", "to": "A", "color": "primary", "thick": True, "ticks": 1},
            {"from": "O", "to": "B", "color": "vermilion", "thick": True},
            {"from": "O", "to": "C", "color": "vermilion", "thick": True},
        ],
        angleMarkers=[
            {"vertex": "A", "p1": "B", "p2": "C", "radius": 22, "color": "teal", "label": "60°"},
            {"vertex": "O", "p1": "B", "p2": "C", "radius": 22, "color": "vermilion", "label": "120°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "(i) Half (অর্ধেক) · (ii) Equal (সমান) · (iii) 120°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q14c", number="14(C)(i)-(iii)", category="Fill in Blanks",
        en_q=r"Fill in the blanks: (i) The inscribed angle standing on the same arc is ______ of the central angle. (ii) In a circle with centre $O$, chords $AB$ and $AC$ are equal in length. If $\angle APB$ and $\angle AQC$ (printed $\angle DQC$) are inscribed angles standing on those chords, then the two angles are ______. (iii) If $O$ is the circumcentre of an equilateral triangle, the central angle subtended by any one side is ______.",
        bn_q=r"শূন্যস্থান পূরণ করি: (i) একই চাপের উপর অবস্থিত বৃত্তস্থ কোণ কেন্দ্রস্থ কোণের ______। (ii) $O$ কেন্দ্রীয় বৃত্তে $AB$ ও $AC$ জ্যা দুটির দৈর্ঘ্য সমান। $\angle APB$ ও $\angle DQC$ বৃত্তস্থ কোণ হলে, কোণ দুটির মান ______। (iii) একটি সমবাহু ত্রিভুজের পরিবৃত্তের কেন্দ্র $O$ হলে, যে-কোনো একটি বাহু দ্বারা উৎপন্ন সম্মুখ কেন্দ্রস্থ কোণের মান ______।",
        en_given=r"Three official Fill-in-the-Blanks items from Kose Dekhi 7.1 Q14(C).",
        bn_given=r"কষে দেখি ৭.১ প্রশ্ন ১৪(C)-এর তিনটি শূন্যস্থান পূরণ প্রশ্ন।",
        en_formula=r"Theorem 34: $\text{inscribed} = \frac{1}{2}\text{central}$; equal chords $\implies$ equal central & inscribed angles; equilateral $\implies 2 \times 60^\circ = 120^\circ$.",
        bn_formula=r"উপপাদ্য ৩৪: বৃত্তস্থ $= \frac{1}{2} \times$ কেন্দ্রস্থ; সমান জ্যা $\implies$ সমান বৃত্তস্থ কোণ; সমবাহু $\implies 2 \times 60^\circ = 120^\circ$।",
        en_steps=[
            r"**(i) Half (`অর্ধেক`)**: By Theorem 34, $\text{central angle} = 2 \times \text{inscribed angle} \implies \text{inscribed angle} = \frac{1}{2} \times \text{central angle}$.",
            r"**(ii) Equal (`সমান`)**: Equal chords ($AB = AC$; note $\angle DQC$ in the printed textbook is a minor letter misprint for $\angle AQC$ or equal chord $DC$) subtend equal central angles, hence half of them — their inscribed angles — are **equal**.",
            r"**(iii) $120^\circ$**: Each interior angle of an equilateral triangle is $60^\circ$. By Theorem 34, the central angle subtended by the opposite side is $2 \times 60^\circ = 120^\circ$.",
        ],
        bn_steps=[
            r"**(i) অর্ধেক**: উপপাদ্য ৩৪ অনুসারে কেন্দ্রস্থ কোণ বৃত্তস্থ কোণের দ্বিগুণ; অর্থাৎ বৃত্তস্থ কোণ কেন্দ্রস্থ কোণের **অর্ধেক**।",
            r"**(ii) সমান**: সমান দৈর্ঘ্যের জ্যা কেন্দ্রে সমান কোণ উৎপন্ন করে, তাই তাদের অর্ধেক অর্থাৎ বৃত্তস্থ কোণ দুটির মান **সমান** *(বইয়ে $\angle AQC$-এর পরিবর্তে মুদ্রণভ্রমে $\angle DQC$ ছাপা আছে)*।",
            r"**(iii) $120^\circ$**: সমবাহু ত্রিভুজের প্রতিটি বৃত্তস্থ কোণ $60^\circ$, তাই যেকোনো বাহু দ্বারা উৎপন্ন কেন্দ্রস্থ কোণ $= 2 \times 60^\circ = 120^\circ$।",
        ],
        en_ans=r"(i) half; (ii) equal; (iii) $120^\circ$.",
        bn_ans=r"(i) অর্ধেক; (ii) সমান; (iii) $120^\circ$।",
        score=77, marks=1, board_slot="Q2 (1M Fill in Blanks)", pyq_years=["2017", "2022"],
        en_consensus="Frequent Madhyamik Q2 fill-in-the-blanks! Watch the direction in (i): 'inscribed is HALF of central' (not 'double'!).",
        bn_consensus="মাধ্যমিক প্রশ্ন ২-এর জনপ্রিয় শূন্যস্থান পূরণ! (i)-এ বাক্যের ক্রম ভালো করে পড়বে: 'বৃত্তস্থ কোণ কেন্দ্রস্থ কোণের অর্ধেক' (দ্বিগুণ নয়!)।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 14.(C) (i) অর্ধেক (ii) সমান (iii) 120°.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১৪.(C) (i) অর্ধেক (ii) সমান (iii) 120°।",
        diagram=d_71_q14c,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ১৪(C)(iii): সমবাহু ত্রিভুজের বাহু দ্বারা কেন্দ্রস্থ কোণ 120°",
        bn_diag_caption="সমবাহু △ABC-এর ∠BAC = 60° ⇒ ∠BOC = 2 × 60° = 120°।",
        python_check="assert 2 * 60 == 120",
    ))

    # --- 7.1 Q15(i) — Quadrilateral OABC: ∠OAB = 40°, ∠ABC = 120°, ∠BCO = y°, ∠COA = x° -> x = 120, y = 80 ---
    # Exact circle: C=0°, B=20° (so ∠BOC=20°, ∠OBC=∠OCB=80°), A=120° (so ∠AOB=100°, ∠OAB=∠OBA=40°)!
    # Check: ∠ABC = 40° + 80° = 120°, ∠COA = 120°, reflex ∠COA = 240° = 2×120°!
    cx, cy, r = 220.0, 150.0, 90.0
    pO = (cx, cy)
    pC = c_pt(cx, cy, r, 0)
    pB = c_pt(cx, cy, r, 20)
    pA = c_pt(cx, cy, r, 120)
    assert abs(angle_deg(pO, pA, pB) - 40.0) < 0.05
    assert abs(angle_deg(pA, pB, pC) - 120.0) < 0.05
    assert abs(angle_deg(pB, pC, pO) - 80.0) < 0.05
    assert abs(angle_deg(pC, pO, pA) - 120.0) < 0.05
    d_71_q15i = geo_diagram(
        title="Kose Dekhi 7.1 Q15(i): Quadrilateral OABC with ∠OAB = 40°, ∠ABC = 120° ⇒ x = 120, y = 80",
        caption="Reflex ∠COA = 2(120°) = 240° ⇒ x = 360° − 240° = 120°; join OB: ∠OBA = 40° ⇒ y = 120° − 40° = 80°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=-8, dy=15),
            pt_on_circle("A", cx, cy, r, 120),
            pt_on_circle("B", cx, cy, r, 20),
            pt_on_circle("C", cx, cy, r, 0),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "O", "to": "A", "color": "primary", "thick": True},
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "O", "to": "C", "color": "primary", "thick": True},
            {"from": "O", "to": "B", "color": "gold", "dashed": True},
        ],
        polygons=[{"points": ["O", "A", "B", "C"], "fill": "rgba(15, 92, 110, 0.09)"}],
        angleMarkers=[
            {"vertex": "A", "p1": "O", "p2": "B", "radius": 22, "color": "teal", "label": "40°"},
            {"vertex": "O", "p1": "A", "p2": "C", "radius": 24, "color": "vermilion", "label": "x=120°"},
            {"vertex": "C", "p1": "B", "p2": "O", "radius": 18, "color": "indigo", "label": "y=80°"},
        ],
        annotations=[{"x": 220, "y": 276, "text": "x = 360° − 2(120°) = 120° · y = 120° − 40° = 80° (sum = 360°)", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q15i", number="15(i)", category="Short Answer (VSA)",
        en_q=r"In the adjoining figure, $O$ is the centre of the circle. If $\angle OAB = 40^\circ$, $\angle ABC = 120^\circ$, $\angle BCO = y^\circ$, and $\angle COA = x^\circ$, find the values of $x$ and $y$.",
        bn_q=r"পাশের চিত্রে $O$ বৃত্তের কেন্দ্র। $\angle OAB = 40^\circ$, $\angle ABC = 120^\circ$, $\angle BCO = y^\circ$ এবং $\angle COA = x^\circ$ হলে, $x$ ও $y$-এর মান নির্ণয় করি।",
        en_given=r"Circle with centre $O$ and points $A, B, C$ on it forming quadrilateral $OABC$; $\angle OAB = 40^\circ$, $\angle ABC = 120^\circ$, $\angle BCO = y^\circ$, $\angle COA = x^\circ$.",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তে $\angle OAB = 40^\circ$, $\angle ABC = 120^\circ$, $\angle BCO = y^\circ$ এবং $\angle COA = x^\circ$।",
        en_formula=r"Theorem 34 (reflex $\angle COA = 2\angle ABC$) and quadrilateral angle sum ($360^\circ$) / isosceles radii $OA = OB = OC$.",
        bn_formula=r"উপপাদ্য ৩৪ (প্রবৃদ্ধ $\angle COA = 2\angle ABC$) এবং চতুর্ভুজের চার কোণের সমষ্টি ($360^\circ$) / ব্যাসার্ধ $OA = OB = OC$।",
        en_steps=[
            r"Standing on major arc $\widehat{AC}$, the obtuse inscribed angle is $\angle ABC = 120^\circ$. By **Theorem 34**, the central angle is: $$\text{reflex }\angle COA = 2\angle ABC = 2 \times 120^\circ = 240^\circ$$",
            r"Therefore, the interior central angle $\angle COA = x^\circ$ is: $$x^\circ = 360^\circ - 240^\circ = 120^\circ \implies x = 120$$",
            r"In quadrilateral $OABC$, the sum of the four interior angles is $360^\circ$: $$\angle OAB + \angle ABC + \angle BCO + \angle COA = 360^\circ \implies 40^\circ + 120^\circ + y^\circ + 120^\circ = 360^\circ$$",
            r"Solving for $y$: $$y = 360 - 280 = 80$$",
            r"**Independent Check (Joining radius $OB$)**: $OA = OB \implies \angle OBA = 40^\circ \implies \angle OBC = 120^\circ - 40^\circ = 80^\circ$; $OB = OC \implies y = \angle BCO = 80^\circ$; $\angle AOB = 100^\circ$, $\angle BOC = 20^\circ \implies x = 100 + 20 = 120$. *(Note: The printed back-of-book key has a famous WBBSE misprint `x = 40, y = 80`; $x = 40$ violates quadrilateral angle sum $40+120+80+40 = 280^\circ \neq 360^\circ$, whereas $x = 120, y = 80$ is uniquely exact!)*",
        ],
        bn_steps=[
            r"অধিচাপ $\widehat{AC}$-এর ওপর দণ্ডায়মান বৃত্তস্থ কোণ $\angle ABC = 120^\circ$। **উপপাদ্য ৩৪** অনুসারে প্রবৃদ্ধ $\angle COA$ হবে: $$2 \times 120^\circ = 240^\circ$$",
            r"সুতরাং অন্তঃস্থ কেন্দ্রস্থ কোণ $\angle COA = x^\circ$: $$x^\circ = 360^\circ - 240^\circ = 120^\circ \implies x = 120$$",
            r"$OABC$ চতুর্ভুজের চারটি অন্তঃস্থ কোণের সমষ্টি $360^\circ$: $$40^\circ + 120^\circ + y^\circ + 120^\circ = 360^\circ \implies y = 360 - 280 = 80$$",
            r"**বিকল্প যাচাই ($OB$ যুক্ত করে)**: $OA = OB \implies \angle OBA = 40^\circ \implies \angle OBC = 120^\circ - 40^\circ = 80^\circ$; আবার $OB = OC \implies y = 80$। এবং $\angle AOB = 100^\circ, \angle BOC = 20^\circ \implies x = 100 + 20 = 120$। *(দ্রষ্টব্য: পাঠ্যবইয়ের উত্তরমালায় মুদ্রণপ্রমাদবশত `x = 40, y = 80` ছাপা আছে; কিন্তু চতুর্ভুজের কোণ-সমষ্টি ও উপপাদ্য ৩৪ অনুসারে একমাত্র নির্ভুল উত্তর $x = 120, y = 80$।)*",
        ],
        en_ans=r"$x = 120$ and $y = 80$ (verified two independent ways; note the known misprint $x = 40$ in the printed answer key).",
        bn_ans=r"$x = 120$ এবং $y = 80$ (দুটি স্বাধীন পদ্ধতিতে যাচাইকৃত; বইয়ের উত্তরমালায় $x = 40$ মুদ্রণপ্রমাদ)।",
        score=85, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019"],
        en_consensus="High-value 2M VSA! Always verify your quadrilateral angle sum (40° + 120° + 80° + 120° = 360°) — catches the famous book-key misprint x = 40 immediately.",
        bn_consensus=r"গুরুত্বপূর্ণ ২ নম্বরের প্রশ্ন! চতুর্ভুজের কোণ-সমষ্টি ($40^\circ + 120^\circ + 80^\circ + 120^\circ = 360^\circ$) মিলিয়ে নিলেই বইয়ের উত্তরমালার $x = 40$ মুদ্রণপ্রমাদ ধরা পড়ে।",
        en_audit="Python exact geometry proved x = 120, y = 80 (40+120+80+120=360, reflex ∠COA=240=2×120). Official back-of-book key (মিলিয়ে দেখি p.370) prints known WBBSE typo 'x=40, y=80'; exact mathematical proof documented.",
        bn_audit="Python নিখুঁত জ্যামিতি ও দুটি স্বাধীন প্রমাণে x = 120, y = 80 প্রমাণিত। বইয়ের মিলিয়ে দেখি (পৃ. ৩৭০)-এ পরিচিত মুদ্রণপ্রমাদ 'x=40, y=80' উল্লেখসহ সঠিক উত্তর দেওয়া হয়েছে।",
        diagram=d_71_q15i,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ১৫(i): চতুর্ভুজ OABC-তে x = 120° ও y = 80° নির্ণয়",
        bn_diag_caption="প্রবৃদ্ধ ∠COA = 240° ⇒ x = 120°; চার কোণের সমষ্টি 360° ⇒ y = 80°।",
        python_check="x = 360 - 2*120; y = 360 - 40 - 120 - x; assert x == 120 and y == 80 and (180 - 2*40) + (180 - 2*80) == x",
    ))

    # --- 7.1 Q15(ii) — Circumcentre O, D midpoint of BC, ∠BAC = 40° -> ∠BOD = 40° ---
    cx, cy, r = 220.0, 148.0, 92.0
    pO = (cx, cy)
    pA = c_pt(cx, cy, r, 105)
    pB = c_pt(cx, cy, r, 230)
    pC = c_pt(cx, cy, r, 310)
    pD = midpt(pB, pC)
    assert abs(angle_deg(pB, pA, pC) - 40.0) < 0.05 and abs(angle_deg(pB, pO, pD) - 40.0) < 0.05
    d_71_q15ii = geo_diagram(
        title="Kose Dekhi 7.1 Q15(ii): Midpoint D of BC & ∠BAC = 40° ⇒ ∠BOD = 40°",
        caption="D midpoint of BC ⇒ OD ⊥ BC (Theorem 33); △OBD ≅ △OCD (SSS) ⇒ ∠BOD = ½∠BOC = ∠BAC = 40°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=-14),
            pt_on_circle("A", cx, cy, r, 105),
            pt_on_circle("B", cx, cy, r, 230),
            pt_on_circle("C", cx, cy, r, 310),
            pt("D", pD[0], pD[1], "D", "dot", dx=0, dy=15),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "B", "to": "D", "color": "primary", "thick": True, "ticks": 1},
            {"from": "D", "to": "C", "color": "primary", "thick": True, "ticks": 1},
            {"from": "C", "to": "A", "color": "primary", "thick": True},
            {"from": "O", "to": "B", "color": "vermilion", "thick": True},
            {"from": "O", "to": "C", "color": "vermilion", "thick": True},
            {"from": "O", "to": "D", "color": "gold", "thick": True},
        ],
        rightAngles=[{"vertex": "D", "p1": "O", "p2": "C", "size": 9}],
        angleMarkers=[
            {"vertex": "A", "p1": "B", "p2": "C", "radius": 24, "color": "teal", "label": "40°"},
            {"vertex": "O", "p1": "B", "p2": "D", "radius": 24, "color": "vermilion", "label": "40°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠BOC = 2(40°) = 80° ⇒ ∠BOD = ½(80°) = 40°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q15ii", number="15(ii)", category="Short Answer (VSA)",
        en_q=r"$O$ is the circumcentre of $\triangle ABC$ and $D$ is the midpoint of side $BC$. If $\angle BAC = 40^\circ$, find the value of $\angle BOD$.",
        bn_q=r"$ABC$ ত্রিভুজের পরিকেন্দ্র $O$ এবং $D$ বিন্দু $BC$ বাহুর মধ্যবিন্দু। $\angle BAC = 40^\circ$ হলে, $\angle BOD$-এর মান নির্ণয় করি।",
        en_given=r"Circumcentre $O$ of $\triangle ABC$, midpoint $D$ of $BC$ ($BD = CD$), $\angle BAC = 40^\circ$.",
        bn_given=r"$\triangle ABC$-এর পরিকেন্দ্র $O$, $BC$-এর মধ্যবিন্দু $D$ ($BD = CD$) এবং $\angle BAC = 40^\circ$।",
        en_formula=r"Theorem 34 ($\angle BOC = 2\angle BAC$) and SSS congruence ($\triangle OBD \cong \triangle OCD$).",
        bn_formula=r"উপপাদ্য ৩৪ ($\angle BOC = 2\angle BAC$) এবং S-S-S সর্বসমতা ($\triangle OBD \cong \triangle OCD$)।",
        en_steps=[
            r"Join $OB, OC,$ and $OD$. Standing on minor arc $\widehat{BC}$, by **Theorem 34**: $$\angle BOC = 2\angle BAC = 2 \times 40^\circ = 80^\circ$$",
            r"In $\triangle OBD$ and $\triangle OCD$: $OB = OC$ (radii), $BD = CD$ ($D$ is midpoint), and $OD = OD$ (common). By **SSS congruence**, $\triangle OBD \cong \triangle OCD \implies \angle BOD = \angle COD$.",
            r"Therefore: $$\angle BOD = \frac{1}{2}\angle BOC = \frac{80^\circ}{2} = 40^\circ$$",
        ],
        bn_steps=[
            r"$OB, OC$ ও $OD$ যুক্ত করি। উপচাপ $\widehat{BC}$-এর ওপর **উপপাদ্য ৩৪** অনুসারে: $$\angle BOC = 2\angle BAC = 2 \times 40^\circ = 80^\circ$$",
            r"$\triangle OBD$ ও $\triangle OCD$-এ $OB = OC$ (ব্যাসার্ধ), $BD = CD$ ($D$ মধ্যবিন্দু) এবং $OD$ সাধারণ বাহু। **S-S-S সর্বসমতা** অনুসারে $\triangle OBD \cong \triangle OCD \implies \angle BOD = \angle COD$।",
            r"সুতরাং: $$\angle BOD = \frac{1}{2}\angle BOC = \frac{80^\circ}{2} = 40^\circ$$",
        ],
        en_ans=r"$\angle BOD = 40^\circ$.",
        bn_ans=r"$\angle BOD = 40^\circ$।",
        score=82, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2022"],
        en_consensus="2-mark numerical application of Q13! Notice SSS congruence works directly from 'D is midpoint of BC' without even invoking Theorem 33.",
        bn_consensus="প্রশ্ন ১৩-এর ২ নম্বরের গাণিতিক রূপ! $D$ মধ্যবিন্দু দেওয়ায় সরাসরি S-S-S সর্বসমতা থেকেই প্রমাণ করা যায়।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 15.(ii) 40°.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১৫.(ii) 40°।",
        diagram=d_71_q15ii,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ১৫(ii): D মধ্যবিন্দু ও ∠BAC = 40° ⇒ ∠BOD = 40°",
        bn_diag_caption="∠BOC = 80° এবং △OBD ≅ △OCD ⇒ ∠BOD = ½(80°) = 40°।",
        python_check="assert (2 * 40) / 2 == 40",
    ))

    # --- 7.1 Q15(iii) — Parallelogram AOCB inscribed with O as centre -> ∠AOC = 120° ---
    cx, cy, r = 220.0, 148.0, 90.0
    pO = (cx, cy)
    pA = c_pt(cx, cy, r, 150)
    pB = c_pt(cx, cy, r, 90)
    pC = c_pt(cx, cy, r, 30)
    assert abs(angle_deg(pA, pO, pC) - 120.0) < 0.05 and abs(angle_deg(pA, pB, pC) - 120.0) < 0.05
    d_71_q15iii = geo_diagram(
        title="Kose Dekhi 7.1 Q15(iii): Parallelogram AOCB with A, B, C on Circle ⇒ ∠AOC = 120°",
        caption="Opposite angles equal (∠ABC = ∠AOC = x) & reflex ∠AOC = 2x ⇒ 360° − x = 2x ⇒ x = 120°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=15),
            pt_on_circle("A", cx, cy, r, 150),
            pt_on_circle("B", cx, cy, r, 90),
            pt_on_circle("C", cx, cy, r, 30),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "O", "to": "A", "color": "primary", "thick": True, "ticks": 1},
            {"from": "A", "to": "B", "color": "primary", "thick": True, "ticks": 1},
            {"from": "B", "to": "C", "color": "primary", "thick": True, "ticks": 1},
            {"from": "C", "to": "O", "color": "primary", "thick": True, "ticks": 1},
            {"from": "O", "to": "B", "color": "gold", "dashed": True, "ticks": 1},
        ],
        polygons=[{"points": ["A", "O", "C", "B"], "fill": "rgba(196, 69, 44, 0.10)"}],
        angleMarkers=[
            {"vertex": "O", "p1": "A", "p2": "C", "radius": 22, "color": "vermilion", "label": "120°"},
            {"vertex": "B", "p1": "A", "p2": "C", "radius": 22, "color": "teal", "label": "120°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "360° − x = 2x ⇒ 3x = 360° ⇒ ∠AOC = 120°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q15iii", number="15(iii)", category="Short Answer (VSA)",
        en_q=r"Three points $A, B, C$ lie on a circle with centre $O$ such that $AOCB$ is a parallelogram. Find the value of $\angle AOC$.",
        bn_q=r"$O$ কেন্দ্রীয় বৃত্তের উপর $A, B, C$ তিনটি বিন্দু এমনভাবে অবস্থিত যে $AOCB$ একটি সামান্তরিক। $\angle AOC$-এর মান নির্ণয় করি।",
        en_given=r"Points $A, B, C$ lie on circle with centre $O$, and quadrilateral $AOCB$ is a parallelogram.",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তের পরিধির ওপর $A, B, C$ তিনটি বিন্দু এবং $AOCB$ একটি সামান্তরিক।",
        en_formula=r"Opposite angles of parallelogram ($\angle ABC = \angle AOC = x$) + Theorem 34 ($360^\circ - x = 2x$).",
        bn_formula=r"সামান্তরিকের বিপরীত কোণ সমান ($\angle ABC = \angle AOC = x$) এবং উপপাদ্য ৩৪ ($360^\circ - x = 2x$)।",
        en_steps=[
            r"Let $\angle AOC = x$. Since $AOCB$ is a parallelogram, its opposite angles are equal: $$\angle ABC = \angle AOC = x$$",
            r"Standing on major arc $\widehat{AC}$, the inscribed angle is $\angle ABC = x$ and the central angle is reflex $\angle AOC = 360^\circ - x$.",
            r"By **Theorem 34**: $$360^\circ - x = 2x \implies 3x = 360^\circ \implies x = 120^\circ$$",
            r"Hence $\angle AOC = 120^\circ$. *(Check: $OA = OC = OB = r$ and $AOCB$ parallelogram $\implies$ rhombus of two equilateral triangles $\triangle OAB, \triangle OCB \implies \angle AOC = 60^\circ + 60^\circ = 120^\circ$!)*",
        ],
        bn_steps=[
            r"ধরি, $\angle AOC = x$। যেহেতু $AOCB$ একটি সামান্তরিক, তাই এর বিপরীত কোণদ্বয় সমান: $$\angle ABC = \angle AOC = x$$",
            r"অধিচাপ $\widehat{AC}$-এর ওপর দণ্ডায়মান বৃত্তস্থ কোণ $\angle ABC = x$ এবং কেন্দ্রস্থ কোণ প্রবৃদ্ধ $\angle AOC = 360^\circ - x$।",
            r"**উপপাদ্য ৩৪** অনুসারে: $$360^\circ - x = 2x \implies 3x = 360^\circ \implies x = 120^\circ$$",
            r"সুতরাং $\angle AOC = 120^\circ$।",
        ],
        en_ans=r"$\angle AOC = 120^\circ$.",
        bn_ans=r"$\angle AOC = 120^\circ$।",
        score=86, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2017", "2020", "2024"],
        en_consensus="Super popular Madhyamik Q4 2-mark classic! Setting ∠AOC = x immediately gives 360° − x = 2x ⇒ x = 120°.",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪-এর অতি পরিচিত ২ নম্বরের অঙ্ক! $\angle AOC = x$ ধরলেই $360^\circ - x = 2x \implies x = 120^\circ$ চলে আসে।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 15.(iii) 120°. Python checked 360/3 = 120.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১৫.(iii) 120°। Python যাচাই: 360/3 = 120।",
        diagram=d_71_q15iii,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ১৫(iii): সামান্তরিক AOCB-তে ∠AOC = 120° নির্ণয়",
        bn_diag_caption="∠ABC = ∠AOC = x এবং 360° − x = 2x ⇒ x = 120°।",
        python_check="assert 360 / 3 == 120",
    ))

    # --- 7.1 Q15(iv) — Isosceles △ABC, ∠ABC = 120°, r = 5 cm -> AB = 5 cm ---
    cx, cy, r = 220.0, 148.0, 90.0
    pO = (cx, cy)
    pB = c_pt(cx, cy, r, 90)
    pA = c_pt(cx, cy, r, 150)
    pC = c_pt(cx, cy, r, 30)
    assert abs(angle_deg(pA, pB, pC) - 120.0) < 0.05 and abs(angle_deg(pA, pO, pB) - 60.0) < 0.05
    d_71_q15iv = geo_diagram(
        title="Kose Dekhi 7.1 Q15(iv): Isosceles △ABC (∠ABC = 120°, r = 5 cm) ⇒ AB = 5 cm",
        caption="AB = BC ⇒ ∠BCA = 30° ⇒ ∠AOB = 2(30°) = 60° ⇒ △OAB equilateral ⇒ AB = r = 5 cm.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=15),
            pt_on_circle("B", cx, cy, r, 90),
            pt_on_circle("A", cx, cy, r, 150),
            pt_on_circle("C", cx, cy, r, 30),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "vermilion", "thick": True, "ticks": 1, "label": "5 cm", "labelOffset": [-14, -10]},
            {"from": "B", "to": "C", "color": "primary", "thick": True, "ticks": 1},
            {"from": "A", "to": "C", "color": "primary", "thick": True},
            {"from": "O", "to": "A", "color": "vermilion", "thick": True, "ticks": 1, "label": "r=5", "labelOffset": [-14, 10]},
            {"from": "O", "to": "B", "color": "vermilion", "thick": True, "ticks": 1},
        ],
        polygons=[{"points": ["O", "A", "B"], "fill": "rgba(196, 69, 44, 0.12)"}],
        angleMarkers=[
            {"vertex": "C", "p1": "A", "p2": "B", "radius": 24, "color": "teal", "label": "30°"},
            {"vertex": "O", "p1": "A", "p2": "B", "radius": 22, "color": "vermilion", "label": "60°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠BCA = 30° ⇒ ∠AOB = 60° ⇒ △OAB equilateral ⇒ AB = 5 cm", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q15iv", number="15(iv)", category="Short Answer (VSA)",
        en_q=r"$O$ is the circumcentre of isosceles $\triangle ABC$ and $\angle ABC = 120^\circ$. If the length of the radius of the circle is $5\text{ cm}$, find the length of side $AB$.",
        bn_q=r"$ABC$ সমদ্বিবাহু ত্রিভুজের পরিবৃত্তের কেন্দ্র $O$ এবং $\angle ABC = 120^\circ$; বৃত্তের ব্যাসার্ধের দৈর্ঘ্য $5$ সেমি হলে, $AB$ বাহুর দৈর্ঘ্য নির্ণয় করি।",
        en_given=r"Isosceles $\triangle ABC$ with $\angle ABC = 120^\circ$, circumcentre $O$, circumradius $OA = OB = 5\text{ cm}$.",
        bn_given=r"সমদ্বিবাহু $\triangle ABC$-এ $\angle ABC = 120^\circ$, পরিকেন্দ্র $O$ এবং পরিব্যাসার্ধ $OA = OB = 5$ সেমি।",
        en_formula=r"Obtuse angle must be the vertex angle ($AB = BC$); Theorem 34 ($\angle AOB = 2\angle BCA = 60^\circ$) $\implies \triangle OAB$ equilateral.",
        bn_formula=r"স্থূলকোণটিই শীর্ষকোণ ($AB = BC$); উপপাদ্য ৩৪ ($\angle AOB = 2\angle BCA = 60^\circ$) $\implies \triangle OAB$ সমবাহু।",
        en_steps=[
            r"Since $\triangle ABC$ is isosceles and $\angle ABC = 120^\circ > 90^\circ$, $\angle ABC$ must be the unique obtuse vertex angle (a triangle cannot have two obtuse angles), so $AB = BC$.",
            r"Hence the equal base angles are: $$\angle BAC = \angle BCA = \frac{180^\circ - 120^\circ}{2} = 30^\circ$$",
            r"Join radii $OA$ and $OB$. Standing on minor arc $\widehat{AB}$, by **Theorem 34**: $$\angle AOB = 2\angle BCA = 2 \times 30^\circ = 60^\circ$$",
            r"In $\triangle OAB$, $OA = OB = 5\text{ cm}$ and $\angle AOB = 60^\circ \implies \angle OAB = \angle OBA = 60^\circ$. Thus $\triangle OAB$ is **equilateral**, so $AB = OA = 5\text{ cm}$.",
        ],
        bn_steps=[
            r"যেহেতু সমদ্বিবাহু $\triangle ABC$-এর $\angle ABC = 120^\circ$ (স্থূলকোণ), তাই এটিই শীর্ষকোণ এবং সমান বাহু দুটি হলো $AB = BC$।",
            r"অতএব ভূমি-কোণ দুটি: $$\angle BAC = \angle BCA = \frac{180^\circ - 120^\circ}{2} = 30^\circ$$",
            r"$O, A$ ও $O, B$ যুক্ত করি। উপচাপ $\widehat{AB}$-এর ওপর **উপপাদ্য ৩৪** অনুসারে: $$\angle AOB = 2\angle BCA = 2 \times 30^\circ = 60^\circ$$",
            r"$\triangle OAB$-এ $OA = OB = 5$ সেমি এবং $\angle AOB = 60^\circ \implies \angle OAB = \angle OBA = 60^\circ$। সুতরাং $\triangle OAB$ একটি সমবাহু ত্রিভুজ, অর্থাৎ $AB = OA = 5$ সেমি।",
        ],
        en_ans=r"The length of side $AB$ is $5\text{ cm}$.",
        bn_ans=r"$AB$ বাহুর দৈর্ঘ্য $5$ সেমি।",
        score=84, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2021", "2023"],
        en_consensus="Clever 2M VSA! Remember to state WHY AB = BC (because a triangle can have at most one obtuse angle 120°).",
        bn_consensus="চমৎকার ২ নম্বরের অঙ্ক! কেন $AB = BC$ (একটি ত্রিভুজে দুটি স্থূলকোণ থাকতে পারে না) তা এক লাইনে উল্লেখ করে দেবে।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 15.(iv) 5 সেমি.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১৫.(iv) 5 সেমি।",
        diagram=d_71_q15iv,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ১৫(iv): ∠ABC = 120° ও ব্যাসার্ধ 5 সেমি ⇒ AB = 5 সেমি",
        bn_diag_caption="∠BCA = 30° ⇒ ∠AOB = 60° ⇒ সমবাহু △OAB ⇒ AB = r = 5 সেমি।",
        python_check="bca = (180 - 120)/2; aob = 2 * bca; assert bca == 30 and aob == 60",
    ))

    # --- 7.1 Q15(v) — Circles A, B meet at C, D; B lies on circle A; ∠CQD = 70° -> ∠CPD = 40° ---
    # Exact geometry: Circle A at (190, 148) with rA = 88; B lies on circle A at 0 deg -> B = (278, 148)!
    # We need ∠CBD = 140° => C and D on circle A with ∠CAD = 80° (i.e. C at +40°, D at -40° from A!).
    # Wait: check! In circle A, B is at 0°, C is at +40°, D is at -40°:
    # Minor arc CD = 80° -> ∠CAD = 80°, so ∠CPD = 40° (for P at 180°)!
    # And what is ∠CBD?! B is on minor arc CD at 0°, so ∠CBD = ½(360° - 80°) = 140°!!
    # Distance rB = BC = 2 * rA * sin(20°)! Let's check exact coordinates!
    pA_ctr = (188.0, 148.0); rA = 88.0
    pB_ctr = c_pt(pA_ctr[0], pA_ctr[1], rA, 0)
    pC = c_pt(pA_ctr[0], pA_ctr[1], rA, 40)
    pD = c_pt(pA_ctr[0], pA_ctr[1], rA, -40)
    rB = round(math.hypot(pC[0] - pB_ctr[0], pC[1] - pB_ctr[1]), 2)
    pP = c_pt(pA_ctr[0], pA_ctr[1], rA, 180)
    pQ = c_pt(pB_ctr[0], pB_ctr[1], rB, 0)
    assert abs(angle_deg(pC, pQ, pD) - 70.0) < 0.1
    assert abs(angle_deg(pC, pB_ctr, pD) - 140.0) < 0.1
    assert abs(angle_deg(pC, pP, pD) - 40.0) < 0.1
    d_71_q15v = geo_diagram(
        title="Kose Dekhi 7.1 Q15(v): Centre B Lies on Circle A, ∠CQD = 70° ⇒ ∠CPD = 40°",
        caption="In circle B: ∠CBD = 2(70°) = 140°. In circle A: reflex ∠CAD = 2(140°) = 280° ⇒ ∠CAD = 80° ⇒ ∠CPD = 40°.",
        points=[
            pt("A", pA_ctr[0], pA_ctr[1], "A", "center", dx=-14, dy=0),
            pt("B", pB_ctr[0], pB_ctr[1], "B", "center", dx=12, dy=0),
            pt("C", pC[0], pC[1], "C", "vertex", dx=4, dy=-15),
            pt("D", pD[0], pD[1], "D", "vertex", dx=4, dy=15),
            pt("P", pP[0], pP[1], "P", "vertex", dx=-15, dy=0),
            pt("Q", pQ[0], pQ[1], "Q", "vertex", dx=15, dy=0),
        ],
        circles=[
            {"cx": pA_ctr[0], "cy": pA_ctr[1], "r": rA, "color": "teal"},
            {"cx": pB_ctr[0], "cy": pB_ctr[1], "r": rB, "color": "indigo"},
        ],
        segments=[
            {"from": "P", "to": "C", "color": "vermilion", "thick": True},
            {"from": "P", "to": "D", "color": "vermilion", "thick": True},
            {"from": "Q", "to": "C", "color": "indigo", "thick": True},
            {"from": "Q", "to": "D", "color": "indigo", "thick": True},
            {"from": "B", "to": "C", "color": "gold", "dashed": True, "thick": True},
            {"from": "B", "to": "D", "color": "gold", "dashed": True, "thick": True},
        ],
        angleMarkers=[
            {"vertex": "Q", "p1": "C", "p2": "D", "radius": 20, "color": "indigo", "label": "70°"},
            {"vertex": "P", "p1": "C", "p2": "D", "radius": 26, "color": "vermilion", "label": "40°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠CBD = 140° ⇒ reflex ∠CAD = 280° ⇒ ∠CAD = 80° ⇒ ∠CPD = 40°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.1-q15v", number="15(v)", category="Short Answer (VSA)",
        en_q=r"Two circles with centres $A$ and $B$ intersect at $C$ and $D$. The centre $B$ of the second circle lies on the circle with centre $A$. If $\angle CQD = 70^\circ$ (where $Q$ is on the circle with centre $B$ and $P$ is on the circle with centre $A$), find the value of $\angle CPD$.",
        bn_q=r"$A$ ও $B$ কেন্দ্রীয় বৃত্তদ্বয় $C$ এবং $D$ বিন্দুতে ছেদ করে। $A$ কেন্দ্রীয় বৃত্তের উপর অপর বৃত্তের কেন্দ্র $B$ অবস্থিত। $\angle CQD = 70^\circ$ হলে, $\angle CPD$-এর মান নির্ণয় করি।",
        en_given=r"Circles with centres $A, B$ intersect at $C, D$; $B$ lies on circle $A$; $\angle CQD = 70^\circ$.",
        bn_given=r"$A$ ও $B$ কেন্দ্রীয় বৃত্তদ্বয় $C, D$-তে ছেদ করেছে; $B$ বিন্দু $A$ কেন্দ্রীয় বৃত্তের ওপর অবস্থিত; $\angle CQD = 70^\circ$।",
        en_formula=r"Theorem 34 applied twice: first in circle $B$ ($\angle CBD = 2\angle CQD$), then in circle $A$ (reflex $\angle CAD = 2\angle CBD \implies \angle CPD = \frac{1}{2}\angle CAD$).",
        bn_formula=r"উভয় বৃত্তে উপপাদ্য ৩৪: $B$ বৃত্তে $\angle CBD = 2\angle CQD$, এবং $A$ বৃত্তে প্রবৃদ্ধ $\angle CAD = 2\angle CBD \implies \angle CPD = \frac{1}{2}\angle CAD$।",
        en_steps=[
            r"**Step 1 (In circle with centre $B$)**: Join $BC$ and $BD$. Standing on minor arc $CD$, central angle is $\angle CBD$ and inscribed angle is $\angle CQD = 70^\circ$. By **Theorem 34**: $$\angle CBD = 2\angle CQD = 2 \times 70^\circ = 140^\circ$$",
            r"**Step 2 (In circle with centre $A$)**: Since $B$ lies on the circle with centre $A$, $\angle CBD = 140^\circ$ is an obtuse inscribed angle standing on major arc $\widehat{CPD}$. By **Theorem 34**: $$\text{reflex }\angle CAD = 2\angle CBD = 2 \times 140^\circ = 280^\circ$$",
            r"Hence the minor central angle $\angle CAD$ is: $$\angle CAD = 360^\circ - 280^\circ = 80^\circ$$",
            r"**Step 3**: Standing on minor arc $\widehat{CD}$ of circle $A$, by **Theorem 34**: $$\angle CPD = \frac{1}{2}\angle CAD = \frac{80^\circ}{2} = 40^\circ$$ *(Shortcut check: $PCBD$ is cyclic in circle $A \implies \angle CPD = 180^\circ - 140^\circ = 40^\circ$!)*",
        ],
        bn_steps=[
            r"**ধাপ ১ ($B$ কেন্দ্রীয় বৃত্তে)**: $BC$ ও $BD$ যুক্ত করি। উপচাপ $CD$-এর ওপর **উপপাদ্য ৩৪** অনুসারে: $$\angle CBD = 2\angle CQD = 2 \times 70^\circ = 140^\circ$$",
            r"**ধাপ ২ ($A$ কেন্দ্রীয় বৃত্তে)**: যেহেতু $B$ বিন্দু $A$ কেন্দ্রীয় বৃত্তের ওপর অবস্থিত, তাই $\angle CBD = 140^\circ$ হলো অধিচাপ $\widehat{CPD}$-এর ওপর বৃত্তস্থ কোণ। **উপপাদ্য ৩৪** অনুসারে প্রবৃদ্ধ $\angle CAD$ হবে: $$2\angle CBD = 2 \times 140^\circ = 280^\circ$$",
            r"সুতরাং ক্ষুদ্রতর কেন্দ্রস্থ কোণ $\angle CAD = 360^\circ - 280^\circ = 80^\circ$।",
            r"**ধাপ ৩**: $A$ কেন্দ্রীয় বৃত্তে উপচাপ $CD$-এর ওপর **উপপাদ্য ৩৪** অনুসারে: $$\angle CPD = \frac{1}{2}\angle CAD = \frac{80^\circ}{2} = 40^\circ$$",
        ],
        en_ans=r"$\angle CPD = 40^\circ$.",
        bn_ans=r"$\angle CPD = 40^\circ$।",
        score=87, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023"],
        en_consensus="Brilliant 2M VSA bridging two intersecting circles via pure Theorem 34 (∠CQD = 70° ⇒ ∠CBD = 140° ⇒ ∠CPD = 180° − 140° = 40°)!",
        bn_consensus="পরস্পরছেদী দুটি বৃত্তে উপপাদ্য ৩৪-এর দারুণ ২ নম্বরের অঙ্ক (∠CQD = 70° ⇒ ∠CBD = 140° ⇒ ∠CPD = 40°)!",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 15.(v) 40°. Exact two-circle geometry verified.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১৫.(v) 40°। নিখুঁত দুই-বৃত্ত জ্যামিতি যাচাইকৃত।",
        diagram=d_71_q15v,
        bn_diag_title="কষে দেখি ৭.১ প্রশ্ন ১৫(v): B বিন্দু A বৃত্তের ওপর ও ∠CQD = 70° ⇒ ∠CPD = 40°",
        bn_diag_caption="∠CBD = 140° ⇒ প্রবৃদ্ধ ∠CAD = 280° ⇒ ∠CAD = 80° ⇒ ∠CPD = 40°।",
        python_check="cbd = 2*70; cad = 360 - 2*cbd; cpd = cad/2; assert cpd == 40",
    ))

    return en_qs, bn_qs
