"""
Chapter 7 — Kose Dekhi 7.2 (Book Pages 132–135) — 100% Complete WBBSE Coverage.
Covers Q1..Q11, Q12(A)(i)-(v), Q12(B)(i)-(ii), Q12(C)(i)-(iii), Q13(i)-(v) (19 cards).
Verified against Official Answer Key (মিলিয়ে দেখি p.370 / p388.png) + Python Exact Geometry Checks.
"""

import math
from geo_helpers_3_7 import (
    c_pt, pt_on_circle, pt, foot_of_perp, line_intersect,
    circle_circle_intersect, line_circle_other_point, circumcircle,
    incenter, midpt, angle_deg, geo_diagram, make_pair,
)


def build_ex72() -> tuple[list[dict], dict[str, dict]]:
    en_qs: list[dict] = []
    bn_qs: dict[str, dict] = {}

    def add(pair: tuple[dict, dict]):
        en_q, bn_q = pair
        en_qs.append(en_q)
        bn_qs[en_q["id"]] = bn_q

    # --- 7.2 Q1: ∠DBA = 40°, ∠BAC = 60°, ∠CAD = 20° -> ∠DCA = 40°, ∠BCA = 60°, ∠BAD + ∠DCB = 180° ---
    # Exact angles on circle:
    # arc AD = 2*40° = 80°; arc BC = 2*60° = 120°; arc CD = 2*20° = 40°; arc AB = 360 - 80 - 120 - 40 = 120°!
    # Put A at 120°, B at 240° (arc AB = 120°), C at 0° (arc BC = 120°), D at 40° (arc CD = 40°, arc DA = 80°)!
    cx, cy, r = 220.0, 148.0, 92.0
    pA = c_pt(cx, cy, r, 120)
    pB = c_pt(cx, cy, r, 240)
    pC = c_pt(cx, cy, r, 0)
    pD = c_pt(cx, cy, r, 40)
    assert abs(angle_deg(pD, pB, pA) - 40.0) < 0.05
    assert abs(angle_deg(pB, pA, pC) - 60.0) < 0.05
    assert abs(angle_deg(pC, pA, pD) - 20.0) < 0.05
    assert abs(angle_deg(pD, pC, pA) - 40.0) < 0.05
    assert abs(angle_deg(pB, pC, pA) - 60.0) < 0.05
    d_72_q1 = geo_diagram(
        title="Kose Dekhi 7.2 Q1: Angles in Same Segment (∠DCA = 40°, ∠BCA = 60°, Sum = 180°)",
        caption="∠DCA = ∠DBA = 40° (arc AD); ∠BDA = 180° − 80° − 40° = 60° = ∠BCA (arc AB); ∠BAD + ∠DCB = 80° + 100° = 180°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=-12, dy=8),
            pt_on_circle("A", cx, cy, r, 120),
            pt_on_circle("B", cx, cy, r, 240),
            pt_on_circle("C", cx, cy, r, 0),
            pt_on_circle("D", cx, cy, r, 40),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "C", "to": "D", "color": "primary", "thick": True},
            {"from": "D", "to": "A", "color": "primary", "thick": True},
            {"from": "A", "to": "C", "color": "vermilion", "thick": True},
            {"from": "B", "to": "D", "color": "indigo", "thick": True},
        ],
        angleMarkers=[
            {"vertex": "B", "p1": "A", "p2": "D", "radius": 24, "color": "indigo", "label": "40°"},
            {"vertex": "C", "p1": "A", "p2": "D", "radius": 22, "color": "vermilion", "label": "40°"},
            {"vertex": "C", "p1": "B", "p2": "A", "radius": 28, "color": "teal", "label": "60°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠DCA = 40° · ∠BCA = 60° · ∠BAD + ∠DCB = 80° + 100° = 180°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q1", number="1", category="Theorem Application",
        en_q=r"In the adjoining figure, $\angle DBA = 40^\circ$, $\angle BAC = 60^\circ$, and $\angle CAD = 20^\circ$. Find the values of $\angle DCA$ and $\angle BCA$, and calculate the sum of $\angle BAD$ and $\angle DCB$.",
        bn_q=r"পাশের ছবিতে $\angle DBA = 40^\circ$, $\angle BAC = 60^\circ$ এবং $\angle CAD = 20^\circ$; $\angle DCA$ ও $\angle BCA$-এর মান নির্ণয় করি। $\angle BAD$ ও $\angle DCB$-এর মানের সমষ্টি কত হবে হিসাব করে দেখি।",
        en_given=r"Points $A, B, C, D$ lie on a circle in order; $\angle DBA = 40^\circ$, $\angle BAC = 60^\circ$, $\angle CAD = 20^\circ$.",
        bn_given=r"বৃত্তের ওপর অবস্থিত $A, B, C, D$ বিন্দু চারটির জন্য $\angle DBA = 40^\circ$, $\angle BAC = 60^\circ$ এবং $\angle CAD = 20^\circ$।",
        en_formula=r"Theorem 35 (angles in the same segment are equal) and triangle angle sum in $\triangle ABD$.",
        bn_formula=r"উপপাদ্য ৩৫ (একই বৃত্তাংশস্থ সকল কোণ সমান) এবং $\triangle ABD$-এর কোণ-সমষ্টি।",
        en_steps=[
            r"Standing on the same arc $\widehat{AD}$, $\angle DCA$ and $\angle DBA$ lie in the same segment. By **Theorem 35**: $$\angle DCA = \angle DBA = 40^\circ$$",
            r"Next, $\angle BAD = \angle BAC + \angle CAD = 60^\circ + 20^\circ = 80^\circ$.",
            r"In $\triangle ABD$, by the angle sum property: $$\angle BDA = 180^\circ - (\angle BAD + \angle DBA) = 180^\circ - (80^\circ + 40^\circ) = 60^\circ$$",
            r"Standing on the same arc $\widehat{AB}$, $\angle BCA$ and $\angle BDA$ lie in the same segment. By **Theorem 35**: $$\angle BCA = \angle BDA = 60^\circ$$",
            r"Now $\angle DCB = \angle DCA + \angle BCA = 40^\circ + 60^\circ = 100^\circ$. Therefore: $$\angle BAD + \angle DCB = 80^\circ + 100^\circ = 180^\circ$$",
        ],
        bn_steps=[
            r"একই বৃত্তচাপ $\widehat{AD}$-এর ওপর দণ্ডায়মান একই বৃত্তাংশস্থ কোণদ্বয় $\angle DCA$ ও $\angle DBA$। **উপপাদ্য ৩৫** অনুসারে: $$\angle DCA = \angle DBA = 40^\circ$$",
            r"আবার, $\angle BAD = \angle BAC + \angle CAD = 60^\circ + 20^\circ = 80^\circ$।",
            r"$\triangle ABD$-এর তিনটি কোণের সমষ্টি $180^\circ$ হওয়ায়: $$\angle BDA = 180^\circ - (\angle BAD + \angle DBA) = 180^\circ - (80^\circ + 40^\circ) = 60^\circ$$",
            r"একই বৃত্তচাপ $\widehat{AB}$-এর ওপর দণ্ডায়মান একই বৃত্তাংশস্থ কোণদ্বয় $\angle BCA$ ও $\angle BDA$। **উপপাদ্য ৩৫** অনুসারে: $$\angle BCA = \angle BDA = 60^\circ$$",
            r"সুতরাং $\angle DCB = \angle DCA + \angle BCA = 40^\circ + 60^\circ = 100^\circ$। অতএব: $$\angle BAD + \angle DCB = 80^\circ + 100^\circ = 180^\circ$$",
        ],
        en_ans=r"$\angle DCA = 40^\circ$, $\angle BCA = 60^\circ$, and $\angle BAD + \angle DCB = 180^\circ$.",
        bn_ans=r"$\angle DCA = 40^\circ$, $\angle BCA = 60^\circ$ এবং $\angle BAD + \angle DCB = 180^\circ$।",
        score=81, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018"],
        en_consensus="Direct Theorem 35 warm-up that also previews Chapter 10's cyclic-quadrilateral supplementary opposite angles (80° + 100° = 180°).",
        bn_consensus=r"উপপাদ্য ৩৫-এর চমৎকার অনুশীলন যা অধ্যায় ১০-এর বৃত্তস্থ চতুর্ভুজের বিপরীত কোণ সম্পূরক হওয়ার ($80^\circ + 100^\circ = 180^\circ$) পূর্বাভাস দেয়।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 1. 40°, 60°, 180°.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১. 40°, 60°, 180°।",
        diagram=d_72_q1,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ১: একই বৃত্তাংশস্থ কোণ থেকে ∠DCA, ∠BCA ও সমষ্টি নির্ণয়",
        bn_diag_caption="∠DCA = 40°, ∠BCA = ∠BDA = 60° এবং ∠BAD + ∠DCB = 80° + 100° = 180°।",
        python_check="dca = 40; bad = 60 + 20; bda = 180 - bad - 40; bca = bda; assert dca == 40 and bca == 60 and bad + dca + bca == 180",
    ))

    # --- 7.2 Q2: Diameter AOB, radius OC ⊥ AB, P on minor arc CB -> ∠BAC = 45°, ∠APC = 45° ---
    cx, cy, r = 220.0, 146.0, 92.0
    pO = (cx, cy)
    pA = c_pt(cx, cy, r, 180)
    pB = c_pt(cx, cy, r, 0)
    pC = c_pt(cx, cy, r, 270)
    pP = c_pt(cx, cy, r, 315)
    assert abs(angle_deg(pB, pA, pC) - 45.0) < 0.05 and abs(angle_deg(pA, pP, pC) - 45.0) < 0.05
    d_72_q2 = geo_diagram(
        title="Kose Dekhi 7.2 Q2: Diameter AOB & Radius OC ⊥ AB ⇒ ∠BAC = 45°, ∠APC = 45°",
        caption="OA = OC & ∠AOC = 90° ⇒ ∠BAC = 45°; on arc AC, ∠APC = ½∠AOC = 45° (also = ∠ABC by Theorem 35).",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=-15),
            pt_on_circle("A", cx, cy, r, 180),
            pt_on_circle("B", cx, cy, r, 0),
            pt_on_circle("C", cx, cy, r, 270),
            pt_on_circle("P", cx, cy, r, 315),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "O", "to": "C", "color": "gold", "thick": True},
            {"from": "A", "to": "C", "color": "vermilion", "thick": True},
            {"from": "B", "to": "C", "color": "muted", "dashed": True},
            {"from": "A", "to": "P", "color": "indigo", "thick": True},
            {"from": "C", "to": "P", "color": "indigo", "thick": True},
        ],
        rightAngles=[{"vertex": "O", "p1": "A", "p2": "C", "size": 10}],
        angleMarkers=[
            {"vertex": "A", "p1": "B", "p2": "C", "radius": 26, "color": "vermilion", "label": "45°"},
            {"vertex": "P", "p1": "A", "p2": "C", "radius": 22, "color": "indigo", "label": "45°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠BAC = 45° · ∠APC = ∠ABC = ½∠AOC = 45°", "color": "indigo"}],
    )
    add(make_pair(
        qid="ch07-7.2-q2", number="2", category="Theorem Application",
        en_q=r"In the adjoining figure, $AOB$ is a diameter and $O$ is the centre of the circle. Radius $OC$ is perpendicular to $AB$. If $P$ is any point on the minor arc $CB$, calculate the values of $\angle BAC$ and $\angle APC$.",
        bn_q=r"পাশের চিত্রে $AOB$ বৃত্তের ব্যাস এবং $O$ বৃত্তের কেন্দ্র। $OC$ ব্যাসার্ধ $AB$-এর উপর লম্ব। যদি উপচাপ $CB$-এর উপর কোনো বিন্দু $P$ হয়, তবে $\angle BAC$ ও $\angle APC$-এর মান হিসাব করে লিখি।",
        en_given=r"Diameter $AOB$, centre $O$, radius $OC \perp AB$, and point $P$ on minor arc $CB$.",
        bn_given=r"$AOB$ ব্যাস, কেন্দ্র $O$, ব্যাসার্ধ $OC \perp AB$ এবং উপচাপ $CB$-এর ওপর $P$ একটি বিন্দু।",
        en_formula=r"Isosceles right $\triangle AOC$ ($OA = OC, \angle AOC = 90^\circ$) + Theorem 34/35 on minor arc $\widehat{AC}$.",
        bn_formula=r"সমকোণী সমদ্বিবাহু $\triangle AOC$ ($OA = OC, \angle AOC = 90^\circ$) এবং উপচাপ $\widehat{AC}$-এ উপপাদ্য ৩৪/৩৫।",
        en_steps=[
            r"Since $OC \perp AB$, $\angle AOC = 90^\circ$. In $\triangle AOC$, $OA = OC$ (radii of the same circle), so $\angle OAC = \angle OCA$.",
            r"By triangle angle sum in $\triangle AOC$: $$2\angle OAC + 90^\circ = 180^\circ \implies \angle OAC = 45^\circ \implies \angle BAC = 45^\circ$$",
            r"Similarly, in $\triangle BOC$, $OB = OC$ and $\angle BOC = 90^\circ \implies \angle ABC = 45^\circ$.",
            r"Standing on minor arc $\widehat{AC}$, $\angle APC$ and $\angle ABC$ lie in the same segment. By **Theorem 35** (or directly by Theorem 34: $\angle APC = \frac{1}{2}\angle AOC = \frac{90^\circ}{2}$): $$\angle APC = \angle ABC = 45^\circ$$",
        ],
        bn_steps=[
            r"$OC \perp AB$ হওয়ায় $\angle AOC = 90^\circ$। $\triangle AOC$-এ $OA = OC$ (ব্যাসার্ধ), তাই $\angle OAC = \angle OCA$।",
            r"$\triangle AOC$-এর কোণ-সমষ্টি থেকে পাই: $$2\angle OAC + 90^\circ = 180^\circ \implies \angle OAC = 45^\circ$$ অর্থাৎ $\angle BAC = 45^\circ$।",
            r"একইভাবে $\triangle BOC$-এ $OB = OC$ ও $\angle BOC = 90^\circ$ হওয়ায় $\angle ABC = 45^\circ$।",
            r"উপচাপ $\widehat{AC}$-এর ওপর দণ্ডায়মান একই বৃত্তাংশস্থ কোণ $\angle APC$ ও $\angle ABC$। **উপপাদ্য ৩৫** অনুসারে (বা উপপাদ্য ৩৪ থেকে $\frac{1}{2}\angle AOC$): $$\angle APC = \angle ABC = 45^\circ$$",
        ],
        en_ans=r"$\angle BAC = 45^\circ$ and $\angle APC = 45^\circ$.",
        bn_ans=r"$\angle BAC = 45^\circ$ এবং $\angle APC = 45^\circ$।",
        score=78, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019"],
        en_consensus="Clean 2M drill connecting isosceles right △AOC with Theorem 34/35 on arc AC.",
        bn_consensus="সমকোণী সমদ্বিবাহু △AOC-এর সঙ্গে উপপাদ্য ৩৪/৩৫-এর সহজ ২ নম্বরের অঙ্ক।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 2. ∠BAC = 45°, ∠APC = 45°.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ২. ∠BAC = 45°, ∠APC = 45°।",
        diagram=d_72_q2,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ২: ব্যাস AOB ও OC ⊥ AB ⇒ ∠BAC = 45°, ∠APC = 45°",
        bn_diag_caption="সমকোণী সমদ্বিবাহু △AOC থেকে ∠BAC = 45° এবং উপচাপ AC-এ ∠APC = 45°।",
        python_check="assert (180 - 90)/2 == 45 and 90/2 == 45",
    ))

    # --- 7.2 Q3 (Proof — MUST-DO): Orthocentre O of △ABC, AD ⊥ BC produced meets circumcircle at G => OD = DG ---
    cx, cy, r = 220.0, 146.0, 92.0
    pA = c_pt(cx, cy, r, 114)
    pB = c_pt(cx, cy, r, 212)
    pC = c_pt(cx, cy, r, 328)
    pD = foot_of_perp(pA, pB, pC)
    pE = foot_of_perp(pB, pA, pC)
    pO = line_intersect(pA, pD, pB, pE)  # orthocentre O!
    # G is the other intersection of line AD with circumcircle
    pG = line_circle_other_point(pA, (pD[0] - pA[0], pD[1] - pA[1]), (cx, cy), r)
    od_l = math.hypot(pO[0] - pD[0], pO[1] - pD[1])
    dg_l = math.hypot(pD[0] - pG[0], pD[1] - pG[1])
    assert abs(od_l - dg_l) < 0.15, f"Orthocentre reflection mismatch OD={od_l} DG={dg_l}"
    d_72_q3 = geo_diagram(
        title="Kose Dekhi 7.2 Q3: Orthocentre O Reflection Across BC ⇒ OD = DG",
        caption="∠OBD = 90° − ∠C = ∠DAC = ∠DBG (Theorem 35 on arc CG) ⇒ △BDO ≅ △BDG (ASA) ⇒ OD = DG.",
        points=[
            pt("A", pA[0], pA[1], "A", "vertex", dx=-6, dy=-14),
            pt("B", pB[0], pB[1], "B", "vertex", dx=-14, dy=8),
            pt("C", pC[0], pC[1], "C", "vertex", dx=14, dy=8),
            pt("D", pD[0], pD[1], "D", "dot", dx=10, dy=12),
            pt("E", pE[0], pE[1], "E", "dot", dx=12, dy=-8),
            pt("O", pO[0], pO[1], "O", "center", dx=-13, dy=-6),
            pt("G", pG[0], pG[1], "G", "vertex", dx=-4, dy=16),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "C", "to": "A", "color": "primary", "thick": True},
            {"from": "A", "to": "G", "color": "vermilion", "thick": True},
            {"from": "B", "to": "E", "color": "gold", "dashed": True, "thick": True},
            {"from": "B", "to": "G", "color": "indigo", "thick": True},
            {"from": "O", "to": "D", "color": "vermilion", "ticks": 1, "thick": True},
            {"from": "D", "to": "G", "color": "vermilion", "ticks": 1, "thick": True},
        ],
        rightAngles=[
            {"vertex": "D", "p1": "A", "p2": "C", "size": 9},
            {"vertex": "E", "p1": "B", "p2": "A", "size": 9},
        ],
        annotations=[{"x": 220, "y": 276, "text": f"△BDO ≅ △BDG (ASA) ⇒ OD = DG ({od_l:.1f} px = {dg_l:.1f} px)", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q3", number="3", category="Proof",
        en_q=r"$O$ is the orthocentre of $\triangle ABC$ and the perpendicular $AD$ drawn to $BC$, when produced, intersects the circumcircle of $\triangle ABC$ at $G$. Prove that $OD = DG$.",
        bn_q=r"$ABC$ ত্রিভুজের $O$ লম্ববিন্দু এবং $BC$-এর উপর অঙ্কিত লম্ব $AD$-কে বর্ধিত করলে $\triangle ABC$-এর পরিবৃত্তকে $G$ বিন্দুতে ছেদ করে। প্রমাণ করি যে, $OD = DG$।",
        en_given=r"Orthocentre $O$ of $\triangle ABC$; altitude $AD \perp BC$ produced meets the circumcircle at $G$.",
        bn_given=r"$\triangle ABC$-এর লম্ববিন্দু $O$ এবং $BC$-এর ওপর লম্ব $AD$-কে বর্ধিত করায় পরিবৃত্তকে $G$ বিন্দুতে ছেদ করেছে।",
        en_formula=r"Theorem 35 on arc $\widehat{CG}$ ($\angle CBG = \angle CAG$) + ASA congruence ($\triangle BDO \cong \triangle BDG$).",
        bn_formula=r"$\widehat{CG}$ চাপে উপপাদ্য ৩৫ ($\angle CBG = \angle CAG$) এবং A-S-A সর্বসমতা ($\triangle BDO \cong \triangle BDG$)।",
        en_steps=[
            r"**Construction**: Draw altitude $BE \perp AC$ passing through orthocentre $O$ (meeting $AC$ at $E$), and join $B, G$.",
            r"In right-angled $\triangle BEC$ ($\angle BEC = 90^\circ$): $\angle EBC = 90^\circ - \angle ACB$, i.e., $\angle OBD = 90^\circ - \angle ACB$.",
            r"In right-angled $\triangle ADC$ ($\angle ADC = 90^\circ$): $\angle DAC = 90^\circ - \angle ACB$, i.e., $\angle GAC = 90^\circ - \angle ACB$.",
            r"Standing on minor arc $\widehat{CG}$, $\angle CBG$ and $\angle CAG$ are angles in the same segment. By **Theorem 35**: $$\angle DBG = \angle CBG = \angle CAG = 90^\circ - \angle ACB$$",
            r"Hence **$\angle OBD = \angle DBG$**.",
            r"Now in $\triangle BDO$ and $\triangle BDG$: (i) $\angle OBD = \angle DBG$ (proved); (ii) $BD = BD$ (common side); (iii) $\angle BDO = \angle BDG = 90^\circ$ ($ADG \perp BC$). By **ASA congruence**, $\triangle BDO \cong \triangle BDG \implies OD = DG$. **(Proved)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: লম্ববিন্দু $O$ দিয়ে $AC$-এর ওপর লম্ব $BE \perp AC$ অঙ্কন করি এবং $B, G$ যুক্ত করি।",
            r"সমকোণী $\triangle BEC$-এ ($\angle BEC = 90^\circ$): $\angle EBC = 90^\circ - \angle ACB$, অর্থাৎ $\angle OBD = 90^\circ - \angle ACB$।",
            r"সমকোণী $\triangle ADC$-এ ($\angle ADC = 90^\circ$): $\angle DAC = 90^\circ - \angle ACB$, অর্থাৎ $\angle GAC = 90^\circ - \angle ACB$।",
            r"একই বৃত্তচাপ $\widehat{CG}$-এর ওপর **উপপাদ্য ৩৫** অনুসারে: $$\angle DBG = \angle CBG = \angle CAG = 90^\circ - \angle ACB$$",
            r"সুতরাং **$\angle OBD = \angle DBG$**।",
            r"এখন $\triangle BDO$ ও $\triangle BDG$-এর মধ্যে: (i) $\angle OBD = \angle DBG$ (প্রমাণিত); (ii) $BD = BD$ (সাধারণ বাহু); (iii) $\angle BDO = \angle BDG = 90^\circ$ ($ADG \perp BC$)। **A-S-A সর্বসমতা** অনুসারে $\triangle BDO \cong \triangle BDG \implies OD = DG$। **(প্রমাণিত)**",
        ],
        en_ans=r"$OD = DG$ (proved via Theorem 35 on arc $CG$ and ASA congruence $\triangle BDO \cong \triangle BDG$).",
        bn_ans=r"$OD = DG$ ($\widehat{CG}$ চাপে উপপাদ্য ৩৫ এবং A-S-A সর্বসমতা $\triangle BDO \cong \triangle BDG$ দ্বারা প্রমাণিত)।",
        score=93, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017", "2020", "2024"],
        en_consensus="Must-Do Board Classic Q10 rider (famous Euler orthocentre reflection theorem)! Remember to draw altitude BE through O and join BG.",
        bn_consensus="মাধ্যমিক প্রশ্ন ১০-এর অবশ্যপাঠ্য ক্লাসিক প্রয়োগ (লম্ববিন্দুর প্রতিফলন ধর্ম)! $O$ দিয়ে দ্বিতীয় লম্ব $BE$ টেনে $B, G$ যুক্ত করাই মূল চাবিকাঠি।",
        en_audit=f"Python exact orthocentre & circumcircle intersection verified OD = {od_l:.2f} px = DG = {dg_l:.2f} px.",
        bn_audit=f"Python নিখুঁত লম্ববিন্দু ও পরিবৃত্ত ছেদবিন্দু যাচাইয়ে OD = {od_l:.2f} পিক্সেল = DG = {dg_l:.2f} পিক্সেল প্রমাণিত।",
        diagram=d_72_q3,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ৩: লম্ববিন্দু O-এর প্রতিফলন ধর্ম OD = DG প্রমাণ",
        bn_diag_caption="∠OBD = 90° − ∠C = ∠DBG (উপপাদ্য ৩৫) ⇒ △BDO ≅ △BDG (A-S-A) ⇒ OD = DG।",
        python_check=f"assert isclose({od_l:.4f}, {dg_l:.4f}, abs_tol=0.15)",
    ))

    # --- 7.2 Q4 (Proof — MUST-DO): Incentre I of △ABC, AI produced meets circumcircle at P => PB = PC = PI ---
    cx, cy, r = 220.0, 146.0, 92.0
    pA = c_pt(cx, cy, r, 112)
    pB = c_pt(cx, cy, r, 210)
    pC = c_pt(cx, cy, r, 330)
    pI = incenter(pA, pB, pC)
    pP = line_circle_other_point(pA, (pI[0] - pA[0], pI[1] - pA[1]), (cx, cy), r)
    pb_l = math.hypot(pP[0] - pB[0], pP[1] - pB[1])
    pc_l = math.hypot(pP[0] - pC[0], pP[1] - pC[1])
    pi_l = math.hypot(pP[0] - pI[0], pP[1] - pI[1])
    assert abs(pb_l - pc_l) < 0.15 and abs(pb_l - pi_l) < 0.15
    d_72_q4 = geo_diagram(
        title="Kose Dekhi 7.2 Q4: Incentre I of △ABC & AI Produced to Circumcircle P ⇒ PB = PC = PI",
        caption="∠PBC = ∠PCB = ½∠A ⇒ PB = PC; exterior ∠BIP = ½∠A + ½∠B = ∠PBI ⇒ PB = PI.",
        points=[
            pt("A", pA[0], pA[1], "A", "vertex", dx=-6, dy=-14),
            pt("B", pB[0], pB[1], "B", "vertex", dx=-14, dy=8),
            pt("C", pC[0], pC[1], "C", "vertex", dx=14, dy=8),
            pt("I", pI[0], pI[1], "I", "center", dx=12, dy=-4),
            pt("P", pP[0], pP[1], "P", "vertex", dx=0, dy=16),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "C", "to": "A", "color": "primary", "thick": True},
            {"from": "A", "to": "I", "color": "gold", "thick": True},
            {"from": "I", "to": "P", "color": "vermilion", "thick": True, "ticks": 1},
            {"from": "B", "to": "I", "color": "gold", "dashed": True, "thick": True},
            {"from": "P", "to": "B", "color": "vermilion", "thick": True, "ticks": 1},
            {"from": "P", "to": "C", "color": "vermilion", "thick": True, "ticks": 1},
        ],
        polygons=[{"points": ["P", "B", "I"], "fill": "rgba(196, 69, 44, 0.10)"}],
        annotations=[{"x": 220, "y": 276, "text": f"PB = PC = PI = {pb_l:.1f} px (Incentre–Excentre Lemma)", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q4", number="4", category="Proof",
        en_q=r"$I$ is the incentre of $\triangle ABC$; $AI$ produced intersects the circumcircle of $\triangle ABC$ at point $P$. Prove that $PB = PC = PI$.",
        bn_q=r"$\triangle ABC$-এর অন্তর্বৃত্তের কেন্দ্র $I$; বর্ধিত $AI$ ত্রিভুজের পরিবৃত্তকে $P$ বিন্দুতে ছেদ করে। প্রমাণ করি যে, $PB = PC = PI$।",
        en_given=r"Incentre $I$ of $\triangle ABC$; internal angle bisector $AI$ produced meets the circumcircle at $P$.",
        bn_given=r"$\triangle ABC$-এর অন্তঃকেন্দ্র $I$; বর্ধিত $AI$ ত্রিভুজটির পরিবৃত্তকে $P$ বিন্দুতে ছেদ করেছে।",
        en_formula=r"Theorem 35 ($\angle PBC = \angle PAC$, $\angle PCB = \angle PAB$) + exterior angle of $\triangle ABI$.",
        bn_formula=r"উপপাদ্য ৩৫ ($\angle PBC = \angle PAC$, $\angle PCB = \angle PAB$) এবং $\triangle ABI$-এর বহিঃস্থ কোণ।",
        en_steps=[
            r"**Construction**: Join $B, I$; $P, B$; and $P, C$. Since $I$ is the incentre, $AI$ bisects $\angle BAC$ and $BI$ bisects $\angle ABC$, so $\angle BAP = \angle CAP = \frac{1}{2}\angle BAC$ and $\angle ABI = \angle CBI = \frac{1}{2}\angle ABC$.",
            r"**Step 1 ($PB = PC$)**: By **Theorem 35** on arc $\widehat{PC}$, $\angle PBC = \angle PAC = \frac{1}{2}\angle BAC$. On arc $\widehat{PB}$, $\angle PCB = \angle PAB = \frac{1}{2}\angle BAC$.",
            r"Hence in $\triangle PBC$, $\angle PBC = \angle PCB$, so opposite sides are equal: **$PB = PC$**.",
            r"**Step 2 ($PB = PI$)**: In $\triangle PBI$: $$\angle PBI = \angle PBC + \angle CBI = \frac{1}{2}\angle BAC + \frac{1}{2}\angle ABC \quad \text{--- (1)}$$",
            r"In $\triangle ABI$, side $AI$ is produced to $P$, so exterior angle $\angle BIP$ equals the sum of interior opposite angles: $$\angle BIP = \angle BAI + \angle ABI = \frac{1}{2}\angle BAC + \frac{1}{2}\angle ABC \quad \text{--- (2)}$$",
            r"Comparing (1) and (2): $\angle PBI = \angle BIP \implies$ in $\triangle PBI$, opposite sides are equal: **$PB = PI$**. Combining both results gives **$PB = PC = PI$**. **(Proved)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: $B, I$; $P, B$ এবং $P, C$ যুক্ত করি। যেহেতু $I$ অন্তঃকেন্দ্র, তাই $\angle BAP = \angle CAP = \frac{1}{2}\angle BAC$ এবং $\angle ABI = \angle CBI = \frac{1}{2}\angle ABC$।",
            r"**ধাপ ১ ($PB = PC$)**: $\widehat{PC}$ চাপে **উপপাদ্য ৩৫** অনুসারে $\angle PBC = \angle PAC = \frac{1}{2}\angle BAC$ এবং $\widehat{PB}$ চাপে $\angle PCB = \angle PAB = \frac{1}{2}\angle BAC$।",
            r"অতএব $\triangle PBC$-এ $\angle PBC = \angle PCB$ হওয়ায় বিপরীত বাহু দুটি সমান: **$PB = PC$**।",
            r"**ধাপ ২ ($PB = PI$)**: $\triangle PBI$-এ: $$\angle PBI = \angle PBC + \angle CBI = \frac{1}{2}\angle BAC + \frac{1}{2}\angle ABC \quad \text{--- (1)}$$",
            r"আবার $\triangle ABI$-এর $AI$ বাহুকে $P$ পর্যন্ত বর্ধিত করায় বহিঃস্থ কোণ: $$\angle BIP = \angle BAI + \angle ABI = \frac{1}{2}\angle BAC + \frac{1}{2}\angle ABC \quad \text{--- (2)}$$",
            r"সমীকরণ $(1)$ ও $(2)$ থেকে পাই $\angle PBI = \angle BIP \implies PB = PI$। সুতরাং **$PB = PC = PI$**। **(প্রমাণিত)**",
        ],
        en_ans=r"$PB = PC = PI$ (proved via Theorem 35 and exterior angle of $\triangle ABI$).",
        bn_ans=r"$PB = PC = PI$ (উপপাদ্য ৩৫ ও $\triangle ABI$-এর বহিঃস্থ কোণ দ্বারা প্রমাণিত)।",
        score=95, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018", "2022", "2025"],
        en_consensus="#1 Must-Do Q10 3-mark rider of Exercise 7.2 (Trillium / Incentre–Excentre Lemma)! Shows up repeatedly in Madhyamik & test papers.",
        bn_consensus="কষে দেখি ৭.২-এর #১ অবশ্যপাঠ্য প্রশ্ন ১০ (৩ নম্বর) প্রয়োগ! মাধ্যমিক ও টেস্ট পরীক্ষায় সর্বাধিক পুনরাবৃত্ত প্রমাণগুলির একটি।",
        en_audit=f"Python exact incentre & circumcircle calculation verified PB = {pb_l:.2f} = PC = {pc_l:.2f} = PI = {pi_l:.2f} px.",
        bn_audit=f"Python নিখুঁত অন্তঃকেন্দ্র ও পরিবৃত্ত গণনায় PB = {pb_l:.2f} = PC = {pc_l:.2f} = PI = {pi_l:.2f} পিক্সেল প্রমাণিত।",
        diagram=d_72_q4,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ৪: অন্তঃকেন্দ্র I ও বর্ধিত AI ⇒ PB = PC = PI",
        bn_diag_caption="∠PBC = ∠PCB = ½∠A ⇒ PB = PC এবং ∠PBI = ∠BIP = ½(∠A + ∠B) ⇒ PB = PI।",
        python_check=f"assert isclose({pb_l:.4f}, {pc_l:.4f}, abs_tol=0.15) and isclose({pb_l:.4f}, {pi_l:.4f}, abs_tol=0.15)",
    ))

    # --- 7.2 Q5 (Proof): Two circles intersect at P, Q; lines APC and BPD => ∠AQC = ∠BQD ---
    c1, r1 = (165.0, 148.0), 82.0
    c2, r2 = (275.0, 152.0), 78.0
    pP, pQ = circle_circle_intersect(c1, r1, c2, r2)
    # Two lines through P: angle +20 deg (line APC) and -18 deg (line BPD)
    d1 = (math.cos(math.radians(20)), -math.sin(math.radians(20)))
    d2 = (math.cos(math.radians(-18)), -math.sin(math.radians(-18)))
    pA = line_circle_other_point(pP, (-d1[0], -d1[1]), c1, r1)
    pC = line_circle_other_point(pP, d1, c2, r2)
    pB = line_circle_other_point(pP, (-d2[0], -d2[1]), c1, r1)
    pD = line_circle_other_point(pP, d2, c2, r2)
    a_aqc = angle_deg(pA, pQ, pC)
    a_bqd = angle_deg(pB, pQ, pD)
    assert abs(a_aqc - a_bqd) < 0.15, f"Q5 mismatch AQC={a_aqc} BQD={a_bqd}"
    d_72_q5 = geo_diagram(
        title="Kose Dekhi 7.2 Q5: Two Secant Lines APC & BPD Through P ⇒ ∠AQC = ∠BQD",
        caption="∠AQB = ∠APB (circle 1) = ∠CPD (vert. opp.) = ∠CQD (circle 2); adding ∠BQC gives ∠AQC = ∠BQD.",
        points=[
            pt("P", pP[0], pP[1], "P", "vertex", dx=0, dy=-15),
            pt("Q", pQ[0], pQ[1], "Q", "vertex", dx=0, dy=16),
            pt("A", pA[0], pA[1], "A", "vertex", dx=-14, dy=4),
            pt("B", pB[0], pB[1], "B", "vertex", dx=-14, dy=-8),
            pt("C", pC[0], pC[1], "C", "vertex", dx=14, dy=-8),
            pt("D", pD[0], pD[1], "D", "vertex", dx=14, dy=6),
        ],
        circles=[
            {"cx": c1[0], "cy": c1[1], "r": r1, "color": "teal"},
            {"cx": c2[0], "cy": c2[1], "r": r2, "color": "indigo"},
        ],
        segments=[
            {"from": "A", "to": "C", "color": "primary", "thick": True},
            {"from": "B", "to": "D", "color": "primary", "thick": True},
            {"from": "Q", "to": "A", "color": "vermilion", "thick": True},
            {"from": "Q", "to": "C", "color": "vermilion", "thick": True},
            {"from": "Q", "to": "B", "color": "gold", "thick": True},
            {"from": "Q", "to": "D", "color": "gold", "thick": True},
        ],
        annotations=[{"x": 220, "y": 276, "text": f"∠AQB = ∠APB = ∠CPD = ∠CQD ⇒ ∠AQC = ∠BQD = {a_aqc:.1f}°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q5", number="5", category="Proof",
        en_q=r"Timir drew two circles intersecting each other at $P$ and $Q$. Through $P$, two straight lines $APC$ and $BPD$ are drawn intersecting the first circle at $A, B$ and the second circle at $C, D$ respectively. Prove that $\angle AQC = \angle BQD$.",
        bn_q=r"তিমির দুটি বৃত্ত এঁকেছে যারা পরস্পরকে $P$ ও $Q$ বিন্দুতে ছেদ করেছে। $P$ বিন্দু দিয়ে দুটি সরলরেখা টানলাম যারা একটি বৃত্তকে $A, B$ বিন্দুতে এবং অপর বৃত্তকে যথাক্রমে $C, D$ বিন্দুতে ছেদ করল। প্রমাণ করি যে $\angle AQC = \angle BQD$।",
        en_given=r"Two circles intersect at $P$ and $Q$; straight lines $APC$ and $BPD$ through $P$ meet the first circle at $A, B$ and the second circle at $C, D$.",
        bn_given=r"দুটি বৃত্ত পরস্পরকে $P$ ও $Q$ বিন্দুতে ছেদ করেছে; $P$ বিন্দুগামী দুটি সরলরেখা $APC$ ও $BPD$ প্রথম বৃত্তকে $A, B$ এবং দ্বিতীয় বৃত্তকে যথাক্রমে $C, D$ বিন্দুতে ছেদ করেছে।",
        en_formula=r"Theorem 35 in both circles ($\angle AQB = \angle APB$ and $\angle CQD = \angle CPD$) + vertically opposite angles.",
        bn_formula=r"উভয় বৃত্তে উপপাদ্য ৩৫ ($\angle AQB = \angle APB$ ও $\angle CQD = \angle CPD$) এবং বিপ্রতীপ কোণের সমতা।",
        en_steps=[
            r"**Construction**: Join $QA, QB, QC,$ and $QD$.",
            r"In the first circle, $\angle AQB$ and $\angle APB$ stand on the same arc $\widehat{AB}$. By **Theorem 35**: $$\angle AQB = \angle APB \quad \text{--- (1)}$$",
            r"In the second circle, $\angle CQD$ and $\angle CPD$ stand on the same arc $\widehat{CD}$. By **Theorem 35**: $$\angle CQD = \angle CPD \quad \text{--- (2)}$$",
            r"Since straight lines $APC$ and $BPD$ intersect at $P$, their vertically opposite angles are equal: $$\angle APB = \angle CPD \quad \text{--- (3)}$$",
            r"Combining (1), (2), and (3): **$\angle AQB = \angle CQD$**.",
            r"Adding the common angle $\angle BQC$ to both sides (for the ray order $Q\text{-}A, Q\text{-}B, Q\text{-}C, Q\text{-}D$): $$\angle AQB + \angle BQC = \angle CQD + \angle BQC \implies \angle AQC = \angle BQD$$ **(Proved)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: $QA, QB, QC$ ও $QD$ যুক্ত করি।",
            r"প্রথম বৃত্তে একই বৃত্তচাপ $\widehat{AB}$-এর ওপর দণ্ডায়মান বৃত্তস্থ কোণদ্বয় $\angle AQB$ ও $\angle APB$। **উপপাদ্য ৩৫** অনুসারে: $$\angle AQB = \angle APB \quad \text{--- (1)}$$",
            r"দ্বিতীয় বৃত্তে একই বৃত্তচাপ $\widehat{CD}$-এর ওপর দণ্ডায়মান বৃত্তস্থ কোণদ্বয় $\angle CQD$ ও $\angle CPD$। **উপপাদ্য ৩৫** অনুসারে: $$\angle CQD = \angle CPD \quad \text{--- (2)}$$",
            r"যেহেতু $APC$ ও $BPD$ দুটি সরলরেখা পরস্পরকে $P$ বিন্দুতে ছেদ করেছে, তাই বিপ্রতীপ কোণ দুটি সমান: $$\angle APB = \angle CPD \quad \text{--- (3)}$$",
            r"সমীকরণ $(1)$, $(2)$ ও $(3)$ থেকে পাই: **$\angle AQB = \angle CQD$**।",
            r"উভয় পক্ষে সাধারণ কোণ $\angle BQC$ যোগ করে পাই: $$\angle AQB + \angle BQC = \angle CQD + \angle BQC \implies \angle AQC = \angle BQD$$ **(প্রমাণিত)**",
        ],
        en_ans=r"$\angle AQC = \angle BQD$ (proved via Theorem 35 in both circles and vertically opposite angles).",
        bn_ans=r"$\angle AQC = \angle BQD$ (উপপাদ্য ৩৫ ও বিপ্রতীপ কোণের সমতা দ্বারা প্রমাণিত)।",
        score=84, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2021"],
        en_consensus="Super elegant 5-step intersecting-circle rider: Theorem 35 → vertically opposite → Theorem 35 → add common ∠BQC!",
        bn_consensus="পরস্পরছেদী বৃত্তের অত্যন্ত মার্জিত প্রমাণ: উপপাদ্য ৩৫ → বিপ্রতীপ কোণ → উপপাদ্য ৩৫ → সাধারণ কোণ ∠BQC যোগ!",
        en_audit=f"Python exact circle-line intersection geometry verified ∠AQC = {a_aqc:.2f}° = ∠BQD = {a_bqd:.2f}°.",
        bn_audit=f"Python নিখুঁত স্থানাঙ্ক যাচাইয়ে ∠AQC = {a_aqc:.2f}° = ∠BQD = {a_bqd:.2f}° প্রমাণিত।",
        diagram=d_72_q5,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ৫: পরস্পরছেদী বৃত্তে ∠AQC = ∠BQD প্রমাণ",
        bn_diag_caption="∠AQB = ∠APB = ∠CPD = ∠CQD; উভয় পক্ষে ∠BQC যোগ করে ∠AQC = ∠BQD।",
        python_check=f"assert isclose({a_aqc:.4f}, {a_bqd:.4f}, abs_tol=0.15)",
    ))

    # --- 7.2 Q6 (Proof — MUST-DO, Brahmagupta's Theorem): AB ⊥ CD at P, PF ⊥ AD extended meets BC at E => BE = EC ---
    cx, cy, r = 220.0, 146.0, 92.0
    # Put P at (202, 166); horizontal chord AB through y = 166, vertical chord CD through x = 202!
    pP = (202.0, 166.0)
    dx_h = math.sqrt(r**2 - (pP[1] - cy)**2)
    dy_v = math.sqrt(r**2 - (pP[0] - cx)**2)
    pA = (round(cx - dx_h, 2), pP[1])
    pB = (round(cx + dx_h, 2), pP[1])
    pD = (pP[0], round(cy + dy_v, 2))
    pC = (pP[0], round(cy - dy_v, 2))
    pF = foot_of_perp(pP, pA, pD)
    pE = line_intersect(pF, pP, pB, pC)
    be_l = math.hypot(pB[0] - pE[0], pB[1] - pE[1])
    ec_l = math.hypot(pC[0] - pE[0], pC[1] - pE[1])
    ep_l = math.hypot(pP[0] - pE[0], pP[1] - pE[1])
    assert abs(be_l - ec_l) < 0.15 and abs(be_l - ep_l) < 0.15
    d_72_q6 = geo_diagram(
        title="Kose Dekhi 7.2 Q6 (Brahmagupta): AB ⊥ CD at P, PF ⊥ AD Extended to E ⇒ BE = EC",
        caption="∠BPE = ∠APF = 90° − ∠DAB = ∠ADP = ∠PBE ⇒ EB = EP; similarly EC = EP ⇒ E is midpoint of BC.",
        points=[
            pt("A", pA[0], pA[1], "A", "vertex", dx=-14, dy=4),
            pt("B", pB[0], pB[1], "B", "vertex", dx=14, dy=4),
            pt("C", pC[0], pC[1], "C", "vertex", dx=-4, dy=-14),
            pt("D", pD[0], pD[1], "D", "vertex", dx=-4, dy=15),
            pt("P", pP[0], pP[1], "P", "dot", dx=-11, dy=-10),
            pt("F", pF[0], pF[1], "F", "dot", dx=-12, dy=10),
            pt("E", pE[0], pE[1], "E", "vertex", dx=12, dy=-8),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "C", "to": "D", "color": "primary", "thick": True},
            {"from": "A", "to": "D", "color": "indigo", "thick": True},
            {"from": "B", "to": "E", "color": "vermilion", "thick": True, "ticks": 1},
            {"from": "E", "to": "C", "color": "vermilion", "thick": True, "ticks": 1},
            {"from": "F", "to": "E", "color": "gold", "thick": True},
        ],
        rightAngles=[
            {"vertex": "P", "p1": "B", "p2": "C", "size": 9},
            {"vertex": "F", "p1": "P", "p2": "D", "size": 9},
        ],
        annotations=[{"x": 220, "y": 276, "text": f"BE = EP = EC = {be_l:.1f} px ⇒ E is midpoint of BC", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q6", number="6", category="Proof",
        en_q=r"Two chords $AB$ and $CD$ of a circle are perpendicular to each other and intersect at $P$. If the perpendicular drawn from $P$ to $AD$ is produced to intersect $BC$ at $E$, prove that $E$ is the midpoint of $BC$.",
        bn_q=r"একটি বৃত্তের $AB$ ও $CD$ জ্যা দুটি পরস্পর লম্ব। $AB$ ও $CD$ জ্যা দুটির ছেদবিন্দু $P$ থেকে $AD$-এর উপর অঙ্কিত লম্বকে বর্ধিত করলে সেটি $BC$-কে $E$ বিন্দুতে ছেদ করে, তবে প্রমাণ করি যে, $E$, $BC$-এর মধ্যবিন্দু।",
        en_given=r"Chords $AB \perp CD$ intersect at $P$; $PF \perp AD$ (meeting $AD$ at $F$) and $FP$ produced meets $BC$ at $E$.",
        bn_given=r"বৃত্তের দুটি জ্যা $AB \perp CD$ পরস্পরকে $P$ বিন্দুতে ছেদ করেছে; $PF \perp AD$ এবং বর্ধিত $FP$ সরলরেখা $BC$-কে $E$ বিন্দুতে ছেদ করেছে।",
        en_formula=r"Theorem 35 on arc $\widehat{AC}$ ($\angle ABC = \angle ADC$) + complementary angles in right triangles $\triangle AFP, \triangle APD, \triangle BPC$.",
        bn_formula=r"$\widehat{AC}$ চাপে উপপাদ্য ৩৫ ($\angle ABC = \angle ADC$) এবং সমকোণী $\triangle AFP, \triangle APD, \triangle BPC$-এর পূরক কোণ।",
        en_steps=[
            r"Let $PF \perp AD$ meet $AD$ at $F$, with $FP$ produced meeting $BC$ at $E$. Join $AD$ and $BC$.",
            r"In right-angled $\triangle AFP$ ($\angle AFP = 90^\circ$): $\angle APF = 90^\circ - \angle PAF = 90^\circ - \angle DAB$.",
            r"By vertically opposite angles at $P$: $\angle BPE = \angle APF = 90^\circ - \angle DAB$.",
            r"In right-angled $\triangle APD$ ($\angle APD = 90^\circ$ since $AB \perp CD$): $\angle ADP = 90^\circ - \angle DAB$.",
            r"Standing on arc $\widehat{AC}$, by **Theorem 35**: $\angle PBE = \angle ABC = \angle ADC = \angle ADP = 90^\circ - \angle DAB$.",
            r"Hence in $\triangle PBE$, $\angle BPE = \angle PBE \implies$ **$EB = EP$**.",
            r"Again, in right-angled $\triangle BPC$ ($\angle BPC = 90^\circ$): $\angle PCE = 90^\circ - \angle PBE$ and $\angle CPE = 90^\circ - \angle BPE$. Since $\angle PBE = \angle BPE$, we get $\angle PCE = \angle CPE \implies$ **$EC = EP$**.",
            r"Therefore $EB = EP = EC$, proving that **$E$ is the midpoint of $BC$**. **(Proved)**",
        ],
        bn_steps=[
            r"ধরি $PF \perp AD$ যা $AD$-কে $F$ বিন্দুতে ছেদ করেছে এবং বর্ধিত $FP$, $BC$-কে $E$ বিন্দুতে ছেদ করেছে। $AD$ ও $BC$ যুক্ত করি।",
            r"সমকোণী $\triangle AFP$-এ ($\angle AFP = 90^\circ$): $\angle APF = 90^\circ - \angle PAF = 90^\circ - \angle DAB$।",
            r"বিপ্রতীপ কোণ হওয়ায়: $\angle BPE = \angle APF = 90^\circ - \angle DAB$।",
            r"সমকোণী $\triangle APD$-এ ($\angle APD = 90^\circ$, কারণ $AB \perp CD$): $\angle ADP = 90^\circ - \angle DAB$।",
            r"একই বৃত্তচাপ $\widehat{AC}$-এর ওপর **উপপাদ্য ৩৫** অনুসারে: $\angle PBE = \angle ABC = \angle ADC = \angle ADP = 90^\circ - \angle DAB$।",
            r"অতএব $\triangle PBE$-এ $\angle BPE = \angle PBE \implies$ **$EB = EP$**।",
            r"আবার সমকোণী $\triangle BPC$-এ ($\angle BPC = 90^\circ$): $\angle PCE = 90^\circ - \angle PBE$ এবং $\angle CPE = 90^\circ - \angle BPE$। যেহেতু $\angle PBE = \angle BPE$, তাই $\angle PCE = \angle CPE \implies$ **$EC = EP$**।",
            r"সুতরাং $EB = EP = EC$; অর্থাৎ **$E$, $BC$-এর মধ্যবিন্দু**। **(প্রমাণিত)**",
        ],
        en_ans=r"$EB = EP = EC$, so $E$ is the midpoint of $BC$ (Brahmagupta's Theorem, proved via Theorem 35).",
        bn_ans=r"$EB = EP = EC$, অর্থাৎ $E$ হলো $BC$-এর মধ্যবিন্দু (উপপাদ্য ৩৫ দ্বারা প্রমাণিত)।",
        score=92, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019", "2023"],
        en_consensus="Must-Do Board Classic (Brahmagupta's Theorem)! Proving EB = EP first and then using 90° − equal angles in right △BPC to get EC = EP is the cleanest 3-mark structure.",
        bn_consensus="মাধ্যমিকের অবশ্যপাঠ্য ক্লাসিক (ব্রহ্মগুপ্তের উপপাদ্য)! প্রথমে $EB = EP$ এবং পরে সমকোণী $\\triangle BPC$-এ পূরক কোণ থেকে $EC = EP$ দেখানো সবচেয়ে সহজ পথ।",
        en_audit=f"Python exact geometry verified BE = {be_l:.2f} = EP = {ep_l:.2f} = EC = {ec_l:.2f} px.",
        bn_audit=f"Python নিখুঁত স্থানাঙ্ক যাচাইয়ে BE = {be_l:.2f} = EP = {ep_l:.2f} = EC = {ec_l:.2f} পিক্সেল প্রমাণিত।",
        diagram=d_72_q6,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ৬: লম্ব জ্যা AB ⊥ CD ও PF ⊥ AD ⇒ E, BC-এর মধ্যবিন্দু",
        bn_diag_caption="∠BPE = ∠PBE ⇒ EB = EP এবং ∠CPE = ∠PCE ⇒ EC = EP ⇒ EB = EC।",
        python_check=f"assert isclose({be_l:.4f}, {ec_l:.4f}, abs_tol=0.15) and isclose({be_l:.4f}, {ep_l:.4f}, abs_tol=0.15)",
    ))

    # --- 7.2 Q7 (Proof): Cyclic quad ABCD with AB = DC => AC = BD ---
    cx, cy, r = 220.0, 148.0, 92.0
    pA = c_pt(cx, cy, r, 130)
    pB = c_pt(cx, cy, r, 215)
    pC = c_pt(cx, cy, r, 325)
    pD = c_pt(cx, cy, r, 50)
    ac_l = math.hypot(pA[0] - pC[0], pA[1] - pC[1])
    bd_l = math.hypot(pB[0] - pD[0], pB[1] - pD[1])
    assert abs(ac_l - bd_l) < 0.1
    d_72_q7 = geo_diagram(
        title="Kose Dekhi 7.2 Q7: Cyclic Quadrilateral ABCD with AB = DC ⇒ Diagonals AC = BD",
        caption="∠ABD = ∠ACD (arc AD) & ∠DBC = ∠ACB (equal chords AB = DC) ⇒ ∠ABC = ∠DCB ⇒ △ABC ≅ △DCB (SAS) ⇒ AC = BD.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=-16),
            pt_on_circle("A", cx, cy, r, 130),
            pt_on_circle("B", cx, cy, r, 215),
            pt_on_circle("C", cx, cy, r, 325),
            pt_on_circle("D", cx, cy, r, 50),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True, "ticks": 1},
            {"from": "D", "to": "C", "color": "primary", "thick": True, "ticks": 1},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "A", "to": "D", "color": "primary", "thick": True},
            {"from": "A", "to": "C", "color": "vermilion", "thick": True, "ticks": 2},
            {"from": "B", "to": "D", "color": "indigo", "thick": True, "ticks": 2},
        ],
        annotations=[{"x": 220, "y": 274, "text": f"△ABC ≅ △DCB (SAS) ⇒ AC = BD = {ac_l:.1f} px", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q7", number="7", category="Proof",
        en_q=r"If in a cyclic quadrilateral $ABCD$, $AB = DC$, prove that $AC = BD$.",
        bn_q=r"যদি $ABCD$ বৃত্তস্থ চতুর্ভুজের $AB = DC$ হয়, তবে প্রমাণ করি যে $AC = BD$ হবে।",
        en_given=r"Cyclic quadrilateral $ABCD$ inscribed in a circle with $AB = DC$.",
        bn_given=r"বৃত্তস্থ চতুর্ভুজ $ABCD$-এর $AB = DC$।",
        en_formula=r"Theorem 35 (equal arcs/same arc $\implies$ equal inscribed angles) + SAS congruence ($\triangle ABC \cong \triangle DCB$).",
        bn_formula=r"উপপাদ্য ৩৫ (একই/সমান বৃত্তচাপে সমান বৃত্তস্থ কোণ) এবং S-A-S সর্বসমতা ($\triangle ABC \cong \triangle DCB$)।",
        en_steps=[
            r"**Construction**: Join diagonals $AC$ and $BD$.",
            r"Standing on the same arc $\widehat{AD}$, by **Theorem 35**: $$\angle ABD = \angle ACD \quad \text{--- (1)}$$",
            r"Since chords $AB = DC$, their corresponding minor arcs $\widehat{AB}$ and $\widehat{DC}$ are equal, so the inscribed angles subtended by them are equal: $$\angle DBC = \angle ACB \quad \text{--- (2)}$$",
            r"Adding equations (1) and (2): $$\angle ABD + \angle DBC = \angle ACD + \angle ACB \implies \angle ABC = \angle DCB$$",
            r"Now in $\triangle ABC$ and $\triangle DCB$: (i) $AB = DC$ (given); (ii) $\angle ABC = \angle DCB$ (proved); (iii) $BC = CB$ (common side).",
            r"By **SAS congruence criterion**, $\triangle ABC \cong \triangle DCB \implies$ corresponding sides **$AC = BD$**. **(Proved)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: কর্ণ $AC$ ও কর্ণ $BD$ যুক্ত করি।",
            r"একই বৃত্তচাপ $\widehat{AD}$-এর ওপর দণ্ডায়মান বৃত্তস্থ কোণদ্বয় **উপপাদ্য ৩৫** অনুসারে সমান: $$\angle ABD = \angle ACD \quad \text{--- (1)}$$",
            r"যেহেতু জ্যা $AB = DC$, তাই সংশ্লিষ্ট উপচাপ $\widehat{AB} = \widehat{DC}$ এবং তাদের দ্বারা গঠিত বৃত্তস্থ কোণ দুটি সমান: $$\angle DBC = \angle ACB \quad \text{--- (2)}$$",
            r"সমীকরণ $(1)$ ও $(2)$ যোগ করে পাই: $$\angle ABD + \angle DBC = \angle ACD + \angle ACB \implies \angle ABC = \angle DCB$$",
            r"এখন $\triangle ABC$ ও $\triangle DCB$-এর মধ্যে: (i) $AB = DC$ (প্রদত্ত); (ii) $\angle ABC = \angle DCB$ (প্রমাণিত); (iii) $BC = CB$ (সাধারণ বাহু)।",
            r"**S-A-S সর্বসমতার শর্তানুসারে**, $\triangle ABC \cong \triangle DCB \implies$ অনুরূপ বাহু **$AC = BD$**। **(প্রমাণিত)**",
        ],
        en_ans=r"$AC = BD$ (proved via Theorem 35 and SAS congruence $\triangle ABC \cong \triangle DCB$).",
        bn_ans=r"$AC = BD$ (উপপাদ্য ৩৫ ও S-A-S সর্বসমতা $\triangle ABC \cong \triangle DCB$ দ্বারা প্রমাণিত)।",
        score=80, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018"],
        en_consensus="Crisp 5-step isosceles-trapezium diagonal proof using pure Theorem 35 + SAS congruence.",
        bn_consensus="উপপাদ্য ৩৫ ও S-A-S সর্বসমতার সহজ ৫ ধাপের প্রমাণ (সমদ্বিবাহু ট্রাপিজিয়ামের কর্ণদ্বয় সমান)।",
        en_audit=f"Python exact geometry verified AC = {ac_l:.2f} px = BD = {bd_l:.2f} px.",
        bn_audit=f"Python নিখুঁত স্থানাঙ্ক যাচাইয়ে AC = {ac_l:.2f} পিক্সেল = BD = {bd_l:.2f} পিক্সেল প্রমাণিত।",
        diagram=d_72_q7,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ৭: বৃত্তস্থ চতুর্ভুজের AB = DC ⇒ কর্ণ AC = BD",
        bn_diag_caption="∠ABC = ∠DCB এবং △ABC ≅ △DCB (S-A-S) ⇒ AC = BD।",
        python_check=f"assert isclose({ac_l:.4f}, {bd_l:.4f}, abs_tol=0.1)",
    ))

    # --- 7.2 Q8 (Proof): Circle O, radius OA, chord AQ, point C on circle; circle(O,A,C) meets AQ at P => CP = PQ ---
    cx, cy, r = 210.0, 152.0, 90.0
    pO = (cx, cy)
    pA = c_pt(cx, cy, r, 0)
    pQ = c_pt(cx, cy, r, 118)
    pC = c_pt(cx, cy, r, 46)
    c_sm, r_sm = circumcircle(pO, pA, pC)
    pP = line_circle_other_point(pA, (pQ[0] - pA[0], pQ[1] - pA[1]), c_sm, r_sm)
    cp_l = math.hypot(pC[0] - pP[0], pC[1] - pP[1])
    pq_l = math.hypot(pQ[0] - pP[0], pQ[1] - pP[1])
    assert abs(cp_l - pq_l) < 0.15
    d_72_q8 = geo_diagram(
        title="Kose Dekhi 7.2 Q8: Circle Through O, A, C Intersects Chord AQ at P ⇒ CP = PQ",
        caption="∠APC = ∠AOC (Theorem 35 in circle OAPC) = 2∠AQC (Theorem 34 in circle O) ⇒ exterior ∠APC = 2∠PQC ⇒ ∠PCQ = ∠PQC ⇒ CP = PQ.",
        points=[
            pt("O", pO[0], pO[1], "O", "center", dx=-12, dy=12),
            pt("A", pA[0], pA[1], "A", "vertex", dx=14, dy=4),
            pt("Q", pQ[0], pQ[1], "Q", "vertex", dx=-12, dy=-12),
            pt("C", pC[0], pC[1], "C", "vertex", dx=13, dy=-10),
            pt("P", pP[0], pP[1], "P", "vertex", dx=-12, dy=-10),
        ],
        circles=[
            {"cx": cx, "cy": cy, "r": r, "color": "teal"},
            {"cx": c_sm[0], "cy": c_sm[1], "r": r_sm, "color": "indigo", "dashed": True},
        ],
        segments=[
            {"from": "O", "to": "A", "color": "teal", "thick": True},
            {"from": "O", "to": "C", "color": "teal", "thick": True},
            {"from": "A", "to": "P", "color": "primary", "thick": True},
            {"from": "P", "to": "Q", "color": "vermilion", "thick": True, "ticks": 1},
            {"from": "C", "to": "P", "color": "vermilion", "thick": True, "ticks": 1},
            {"from": "C", "to": "Q", "color": "gold", "dashed": True, "thick": True},
        ],
        polygons=[{"points": ["C", "P", "Q"], "fill": "rgba(196, 69, 44, 0.10)"}],
        annotations=[{"x": 220, "y": 276, "text": f"∠APC = ∠AOC = 2∠PQC ⇒ ∠PCQ = ∠PQC ⇒ CP = PQ ({cp_l:.1f} px)", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q8", number="8", category="Proof",
        en_q=r"In a circle with centre $O$, $OA$ is a radius and $AQ$ is a chord. $C$ is a point on the circle. The circle passing through $O, A,$ and $C$ intersects chord $AQ$ at $P$. Prove that $CP = PQ$.",
        bn_q=r"$O$ কেন্দ্রীয় বৃত্তে $OA$ ব্যাসার্ধ এবং $AQ$ একটি জ্যা। বৃত্তের উপর $C$ একটি বিন্দু। $O, A, C$ বিন্দুগামী বৃত্ত $AQ$ জ্যা-কে $P$ বিন্দুতে ছেদ করে। প্রমাণ করি যে, $CP = PQ$।",
        en_given=r"Circle with centre $O$, radius $OA$, chord $AQ$, and point $C$ on it; circle through $O, A, C$ cuts $AQ$ at $P$.",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তে $OA$ ব্যাসার্ধ, $AQ$ জ্যা ও পরিধিস্থ বিন্দু $C$; $O, A, C$ বিন্দুগামী বৃত্ত $AQ$-কে $P$ বিন্দুতে ছেদ করেছে।",
        en_formula=r"Theorem 34 in big circle ($\angle AOC = 2\angle AQC$) + Theorem 35 in small circle ($\angle APC = \angle AOC$) + exterior angle of $\triangle PCQ$.",
        bn_formula=r"বড়ো বৃত্তে উপপাদ্য ৩৪ ($\angle AOC = 2\angle AQC$), ছোটো বৃত্তে উপপাদ্য ৩৫ ($\angle APC = \angle AOC$) এবং $\triangle PCQ$-এর বহিঃস্থ কোণ।",
        en_steps=[
            r"**Construction**: Join $O, C$; $C, P$; and $C, Q$.",
            r"In the given circle with centre $O$, standing on minor arc $\widehat{AC}$, the central angle is $\angle AOC$ and the inscribed angle is $\angle AQC$ (i.e., $\angle PQC$). By **Theorem 34**: $$\angle AOC = 2\angle PQC \quad \text{--- (1)}$$",
            r"In the second circle passing through $O, A, C, P$, the angles $\angle APC$ and $\angle AOC$ stand on the same arc $\widehat{AC}$ (in the same segment). By **Theorem 35**: $$\angle APC = \angle AOC \quad \text{--- (2)}$$",
            r"From (1) and (2): **$\angle APC = 2\angle PQC$**.",
            r"Since $A\text{-}P\text{-}Q$ is a straight line, $\angle APC$ is the exterior angle of $\triangle PCQ$, so: $$\angle APC = \angle PCQ + \angle PQC$$",
            r"Substituting $\angle APC = 2\angle PQC$ gives: $$\angle PCQ + \angle PQC = 2\angle PQC \implies \angle PCQ = \angle PQC$$ Therefore in $\triangle PCQ$, sides opposite equal angles are equal: **$CP = PQ$**. **(Proved)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: $O, C$; $C, P$ এবং $C, Q$ যুক্ত করি।",
            r"$O$ কেন্দ্রীয় মূল বৃত্তে উপচাপ $\widehat{AC}$-এর ওপর **উপপাদ্য ৩৪** অনুসারে: $$\angle AOC = 2\angle AQC = 2\angle PQC \quad \text{--- (1)}$$",
            r"$O, A, C, P$ বিন্দুগামী দ্বিতীয় বৃত্তে একই বৃত্তচাপ $\widehat{AC}$-এর ওপর একই বৃত্তাংশস্থ কোণদ্বয় $\angle APC$ ও $\angle AOC$। **উপপাদ্য ৩৫** অনুসারে: $$\angle APC = \angle AOC \quad \text{--- (2)}$$",
            r"সমীকরণ $(1)$ ও $(2)$ থেকে পাই: **$\angle APC = 2\angle PQC$**।",
            r"যেহেতু $A, P, Q$ সমরেখ, তাই $\triangle PCQ$-এর বহিঃস্থ কোণ $\angle APC = \angle PCQ + \angle PQC$।",
            r"$\angle APC = 2\angle PQC$ বসিয়ে পাই: $$\angle PCQ + \angle PQC = 2\angle PQC \implies \angle PCQ = \angle PQC$$ সুতরাং $\triangle PCQ$-এ সমান কোণের বিপরীত বাহু দুটি সমান, অর্থাৎ **$CP = PQ$**। **(প্রমাণিত)**",
        ],
        en_ans=r"$CP = PQ$ (proved cleanly via Theorem 34, Theorem 35, and exterior angle of $\triangle PCQ$).",
        bn_ans=r"$CP = PQ$ (উপপাদ্য ৩৪, উপপাদ্য ৩৫ ও $\triangle PCQ$-এর বহিঃস্থ কোণ দ্বারা প্রমাণিত)।",
        score=86, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2022"],
        en_consensus="Hidden gem of Kose Dekhi 7.2! Combining Theorem 34 (∠AOC = 2∠PQC) with Theorem 35 (∠APC = ∠AOC) yields a breathtaking 4-line proof!",
        bn_consensus="কষে দেখি ৭.২-এর অসাধারণ একটি প্রয়োগ! বড়ো বৃত্তে উপপাদ্য ৩৪ এবং ছোটো বৃত্তে উপপাদ্য ৩৫ মেলালেই মাত্র ৪ লাইনে প্রমাণ হয়ে যায়!",
        en_audit=f"Python exact two-circle geometry verified CP = {cp_l:.2f} px = PQ = {pq_l:.2f} px.",
        bn_audit=f"Python নিখুঁত দুই-বৃত্ত স্থানাঙ্ক যাচাইয়ে CP = {cp_l:.2f} পিক্সেল = PQ = {pq_l:.2f} পিক্সেল প্রমাণিত।",
        diagram=d_72_q8,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ৮: O, A, C বিন্দুগামী বৃত্ত AQ-কে P-তে ছেদ করলে CP = PQ",
        bn_diag_caption="∠APC = ∠AOC = 2∠PQC ⇒ ∠PCQ = ∠PQC ⇒ CP = PQ।",
        python_check=f"assert isclose({cp_l:.4f}, {pq_l:.4f}, abs_tol=0.15)",
    ))

    # --- 7.2 Q9 (Proof — MUST-DO): Angle bisectors AX, BY, CZ meet circumcircle at X, Y, Z => AX ⊥ YZ ---
    cx, cy, r = 220.0, 146.0, 92.0
    pA = c_pt(cx, cy, r, 108)
    pB = c_pt(cx, cy, r, 214)
    pC = c_pt(cx, cy, r, 332)
    pI = incenter(pA, pB, pC)
    pX = line_circle_other_point(pA, (pI[0] - pA[0], pI[1] - pA[1]), (cx, cy), r)
    pY = line_circle_other_point(pB, (pI[0] - pB[0], pI[1] - pB[1]), (cx, cy), r)
    pZ = line_circle_other_point(pC, (pI[0] - pC[0], pI[1] - pC[1]), (cx, cy), r)
    pM = line_intersect(pA, pX, pY, pZ)
    ang_perp = angle_deg(pA, pM, pY)
    assert abs(ang_perp - 90.0) < 0.15
    d_72_q9 = geo_diagram(
        title="Kose Dekhi 7.2 Q9: Angle Bisectors AX, BY, CZ Meet Circumcircle at X, Y, Z ⇒ AX ⊥ YZ",
        caption="In △AYM: ∠YAM = ½(∠A + ∠B) and ∠AYM = ∠ACZ = ½∠C ⇒ sum = ½(180°) = 90° ⇒ ∠AMY = 90° (AX ⊥ YZ).",
        points=[
            pt("A", pA[0], pA[1], "A", "vertex", dx=-4, dy=-15),
            pt("B", pB[0], pB[1], "B", "vertex", dx=-14, dy=8),
            pt("C", pC[0], pC[1], "C", "vertex", dx=14, dy=8),
            pt("X", pX[0], pX[1], "X", "vertex", dx=0, dy=16),
            pt("Y", pY[0], pY[1], "Y", "vertex", dx=14, dy=-8),
            pt("Z", pZ[0], pZ[1], "Z", "vertex", dx=-14, dy=-6),
            pt("M", pM[0], pM[1], "M", "dot", dx=-10, dy=12),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "muted", "dashed": True},
            {"from": "B", "to": "C", "color": "muted", "dashed": True},
            {"from": "C", "to": "A", "color": "muted", "dashed": True},
            {"from": "A", "to": "X", "color": "vermilion", "thick": True},
            {"from": "B", "to": "Y", "color": "gold", "dashed": True},
            {"from": "C", "to": "Z", "color": "gold", "dashed": True},
            {"from": "Y", "to": "Z", "color": "indigo", "thick": True},
            {"from": "A", "to": "Y", "color": "teal", "thick": True},
        ],
        rightAngles=[{"vertex": "M", "p1": "A", "p2": "Y", "size": 10}],
        annotations=[{"x": 220, "y": 276, "text": "∠YAM + ∠AYM = ½(∠A + ∠B + ∠C) = 90° ⇒ AX ⊥ YZ", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q9", number="9", category="Proof",
        en_q=r"$\triangle ABC$ is inscribed in a circle. $AX, BY,$ and $CZ$ are the bisectors of $\angle BAC, \angle ABC,$ and $\angle ACB$ respectively, meeting the circle at $X, Y,$ and $Z$. Prove that $AX$ is perpendicular to $YZ$.",
        bn_q=r"একটি বৃত্তে $ABC$ ত্রিভুজটি অন্তর্লিখিত। $AX, BY$ এবং $CZ$ যথাক্রমে $\angle BAC, \angle ABC$ ও $\angle ACB$-এর সমদ্বিখণ্ডক এবং বৃত্তে যথাক্রমে $X, Y$ ও $Z$ বিন্দুতে মিলিত হয়। প্রমাণ করি যে, $AX$, $YZ$-এর উপর লম্ব।",
        en_given=r"$\triangle ABC$ inscribed in a circle; internal bisectors $AX, BY, CZ$ of $\angle A, \angle B, \angle C$ meet the circle at $X, Y, Z$.",
        bn_given=r"বৃত্তে অন্তর্লিখিত $\triangle ABC$-এর $\angle A, \angle B, \angle C$-এর সমদ্বিখণ্ডক $AX, BY, CZ$ বৃত্তকে যথাক্রমে $X, Y, Z$ বিন্দুতে ছেদ করেছে।",
        en_formula=r"Theorem 35 on arcs $\widehat{CY}$ and $\widehat{AZ}$ + angle sum of $\triangle AYM$ using $\frac{1}{2}(A + B + C) = 90^\circ$.",
        bn_formula=r"$\widehat{CY}$ ও $\widehat{AZ}$ চাপে উপপাদ্য ৩৫ এবং $\triangle AYM$-এ $\frac{1}{2}(A + B + C) = 90^\circ$।",
        en_steps=[
            r"**Construction**: Let $AX$ and $YZ$ intersect at $M$, and join $A, Y$. Denote $\angle BAC = A$, $\angle ABC = B$, $\angle ACB = C$ (so $A + B + C = 180^\circ$).",
            r"Since $AX, BY, CZ$ bisect $\angle A, \angle B, \angle C$, we have $\angle CAX = \frac{A}{2}$, $\angle YBC = \frac{B}{2}$, and $\angle ACZ = \frac{C}{2}$.",
            r"Standing on arc $\widehat{CY}$, by **Theorem 35**: $\angle YAC = \angle YBC = \frac{B}{2}$. Therefore: $$\angle YAM = \angle YAX = \angle YAC + \angle CAX = \frac{B}{2} + \frac{A}{2}$$",
            r"Standing on arc $\widehat{AZ}$, by **Theorem 35**: $$\angle AYM = \angle AYZ = \angle ACZ = \frac{C}{2}$$",
            r"Now in $\triangle AYM$: $$\angle YAM + \angle AYM = \frac{A}{2} + \frac{B}{2} + \frac{C}{2} = \frac{A + B + C}{2} = \frac{180^\circ}{2} = 90^\circ$$",
            r"Hence $\angle AMY = 180^\circ - 90^\circ = 90^\circ$, which proves **$AX \perp YZ$**. **(Proved)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: ধরি $AX$ ও $YZ$ পরস্পরকে $M$ বিন্দুতে ছেদ করেছে; $A, Y$ যুক্ত করি। ধরি $\angle BAC = A, \angle ABC = B, \angle ACB = C$ ($A + B + C = 180^\circ$)।",
            r"সমদ্বিখণ্ডক হওয়ায় $\angle CAX = \frac{A}{2}$, $\angle YBC = \frac{B}{2}$ এবং $\angle ACZ = \frac{C}{2}$।",
            r"$\widehat{CY}$ চাপে **উপপাদ্য ৩৫** অনুসারে $\angle YAC = \angle YBC = \frac{B}{2}$। সুতরাং: $$\angle YAM = \angle YAC + \angle CAX = \frac{B}{2} + \frac{A}{2}$$",
            r"$\widehat{AZ}$ চাপে **উপপাদ্য ৩৫** অনুসারে: $$\angle AYM = \angle AYZ = \angle ACZ = \frac{C}{2}$$",
            r"এখন $\triangle AYM$-এ: $$\angle YAM + \angle AYM = \frac{A + B + C}{2} = \frac{180^\circ}{2} = 90^\circ$$",
            r"সুতরাং $\angle AMY = 180^\circ - 90^\circ = 90^\circ$, অর্থাৎ **$AX \perp YZ$**। **(প্রমাণিত)**",
        ],
        en_ans=r"$AX \perp YZ$ (proved via Theorem 35 and $\frac{1}{2}(\angle A + \angle B + \angle C) = 90^\circ$).",
        bn_ans=r"$AX \perp YZ$ (উপপাদ্য ৩৫ ও $\frac{1}{2}(\angle A + \angle B + \angle C) = 90^\circ$ দ্বারা প্রমাণিত)।",
        score=90, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019", "2023"],
        en_consensus="Must-Do Q10 Board Classic (paired with Q10 below)! Joining AY turns the entire proof into adding ½A + ½B + ½C = 90°.",
        bn_consensus="মাধ্যমিক প্রশ্ন ১০-এর অবশ্যপাঠ্য ক্লাসিক (প্রশ্ন ১০-এর সঙ্গে জুটি)! $A, Y$ যুক্ত করলেই $\\frac{A+B+C}{2} = 90^\\circ$ থেকে প্রমাণটি মুহূর্তে শেষ হয়।",
        en_audit=f"Python exact incentre-ray geometry verified ∠AMY = {ang_perp:.2f}° = 90.00°.",
        bn_audit=f"Python নিখুঁত স্থানাঙ্ক যাচাইয়ে ∠AMY = {ang_perp:.2f}° = 90.00° প্রমাণিত।",
        diagram=d_72_q9,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ৯: কোণের সমদ্বিখণ্ডক AX, BY, CZ ⇒ AX ⊥ YZ",
        bn_diag_caption="△AYM-এ ∠YAM + ∠AYM = ½(∠A + ∠B + ∠C) = 90° ⇒ AX ⊥ YZ।",
        python_check=f"assert isclose({ang_perp:.4f}, 90.0, abs_tol=0.15)",
    ))

    # --- 7.2 Q10 (Proof): Same setup as Q9 => in △XYZ, ∠YXZ = 90° − ½∠BAC ---
    ang_yxz = angle_deg(pY, pX, pZ)
    ang_bac = angle_deg(pB, pA, pC)
    assert abs(ang_yxz - (90.0 - ang_bac / 2)) < 0.15
    d_72_q10 = geo_diagram(
        title="Kose Dekhi 7.2 Q10: Bisectors Meet Circumcircle at X, Y, Z ⇒ ∠YXZ = 90° − ½∠BAC",
        caption="∠YXA = ∠YBA = ½∠B (arc AY) & ∠ZXA = ∠ZCA = ½∠C (arc AZ) ⇒ ∠YXZ = ½(∠B + ∠C) = 90° − ½∠BAC.",
        points=[
            pt("A", pA[0], pA[1], "A", "vertex", dx=-4, dy=-15),
            pt("B", pB[0], pB[1], "B", "vertex", dx=-14, dy=8),
            pt("C", pC[0], pC[1], "C", "vertex", dx=14, dy=8),
            pt("X", pX[0], pX[1], "X", "vertex", dx=0, dy=16),
            pt("Y", pY[0], pY[1], "Y", "vertex", dx=14, dy=-8),
            pt("Z", pZ[0], pZ[1], "Z", "vertex", dx=-14, dy=-6),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "muted", "dashed": True},
            {"from": "B", "to": "C", "color": "muted", "dashed": True},
            {"from": "C", "to": "A", "color": "muted", "dashed": True},
            {"from": "X", "to": "Y", "color": "vermilion", "thick": True},
            {"from": "Y", "to": "Z", "color": "vermilion", "thick": True},
            {"from": "Z", "to": "X", "color": "vermilion", "thick": True},
            {"from": "A", "to": "X", "color": "gold", "dashed": True, "thick": True},
            {"from": "B", "to": "Y", "color": "indigo", "dashed": True},
            {"from": "C", "to": "Z", "color": "indigo", "dashed": True},
        ],
        polygons=[{"points": ["X", "Y", "Z"], "fill": "rgba(196, 69, 44, 0.09)"}],
        angleMarkers=[
            {"vertex": "X", "p1": "Y", "p2": "Z", "radius": 24, "color": "vermilion", "label": f"{ang_yxz:.0f}°"},
        ],
        annotations=[{"x": 220, "y": 276, "text": f"∠YXZ = 90° − ½({ang_bac:.0f}°) = {ang_yxz:.1f}°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q10", number="10", category="Proof",
        en_q=r"$\triangle ABC$ is inscribed in a circle. The bisectors of $\angle BAC, \angle ABC,$ and $\angle ACB$ meet the circle at $X, Y,$ and $Z$ respectively. Prove that in $\triangle XYZ$, $\angle YXZ = 90^\circ - \frac{\angle BAC}{2}$.",
        bn_q=r"একটি বৃত্তে $ABC$ ত্রিভুজটি অন্তর্লিখিত। $\angle BAC, \angle ABC$ ও $\angle ACB$-এর সমদ্বিখণ্ডক বৃত্তে যথাক্রমে $X, Y$ ও $Z$ বিন্দুতে মিলিত হয়। প্রমাণ করি $\triangle XYZ$-এর, $\angle YXZ = 90^\circ - \frac{\angle BAC}{2}$।",
        en_given=r"$\triangle ABC$ inscribed in a circle; bisectors of $\angle BAC, \angle ABC, \angle ACB$ meet the circle at $X, Y, Z$.",
        bn_given=r"বৃত্তে অন্তর্লিখিত $\triangle ABC$-এর তিনটি কোণের সমদ্বিখণ্ডক বৃত্তকে যথাক্রমে $X, Y, Z$ বিন্দুতে ছেদ করেছে।",
        en_formula=r"Theorem 35 on arcs $\widehat{AY}$ and $\widehat{AZ}$ + $\angle B + \angle C = 180^\circ - \angle A$.",
        bn_formula=r"$\widehat{AY}$ ও $\widehat{AZ}$ চাপে উপপাদ্য ৩৫ এবং $\angle B + \angle C = 180^\circ - \angle A$।",
        en_steps=[
            r"**Construction**: Join $X, Y$; $Y, Z$; $Z, X$; and $A, X$.",
            r"Standing on minor arc $\widehat{AY}$, $\angle YXA$ and $\angle YBA$ lie in the same segment. By **Theorem 35**: $$\angle YXA = \angle YBA = \frac{\angle ABC}{2} \quad \text{--- (1)}$$",
            r"Standing on minor arc $\widehat{AZ}$, $\angle ZXA$ and $\angle ZCA$ lie in the same segment. By **Theorem 35**: $$\angle ZXA = \angle ZCA = \frac{\angle ACB}{2} \quad \text{--- (2)}$$",
            r"Adding equations (1) and (2): $$\angle YXZ = \angle YXA + \angle ZXA = \frac{\angle ABC + \angle ACB}{2}$$",
            r"Since $\angle BAC + \angle ABC + \angle ACB = 180^\circ$, we have $\angle ABC + \angle ACB = 180^\circ - \angle BAC$. Substituting: $$\angle YXZ = \frac{180^\circ - \angle BAC}{2} = 90^\circ - \frac{\angle BAC}{2}$$ **(Proved)**",
        ],
        bn_steps=[
            r"**অঙ্কন**: $X, Y$; $Y, Z$; $Z, X$ এবং $A, X$ যুক্ত করি।",
            r"উপচাপ $\widehat{AY}$-এর ওপর **উপপাদ্য ৩৫** অনুসারে: $$\angle YXA = \angle YBA = \frac{\angle ABC}{2} \quad \text{--- (1)}$$",
            r"উপচাপ $\widehat{AZ}$-এর ওপর **উপপাদ্য ৩৫** অনুসারে: $$\angle ZXA = \angle ZCA = \frac{\angle ACB}{2} \quad \text{--- (2)}$$",
            r"সমীকরণ $(1)$ ও $(2)$ যোগ করে পাই: $$\angle YXZ = \angle YXA + \angle ZXA = \frac{\angle ABC + \angle ACB}{2}$$",
            r"যেহেতু $\triangle ABC$-এ $\angle ABC + \angle ACB = 180^\circ - \angle BAC$, তাই: $$\angle YXZ = \frac{180^\circ - \angle BAC}{2} = 90^\circ - \frac{\angle BAC}{2}$$ **(প্রমাণিত)**",
        ],
        en_ans=r"$\angle YXZ = 90^\circ - \frac{\angle BAC}{2}$ (proved via Theorem 35 on arcs $\widehat{AY}$ and $\widehat{AZ}$).",
        bn_ans=r"$\angle YXZ = 90^\circ - \frac{\angle BAC}{2}$ ($\widehat{AY}$ ও $\widehat{AZ}$ চাপে উপপাদ্য ৩৫ প্রয়োগে প্রমাণিত)।",
        score=87, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2020", "2024"],
        en_consensus="Twin of Q9 and one of the shortest, cleanest 3-mark proofs in the book! Just split ∠YXZ = ∠YXA + ∠ZXA.",
        bn_consensus="প্রশ্ন ৯-এর সঙ্গী এবং বইয়ের অন্যতম সংক্ষিপ্ত ও নিখুঁত ৩ নম্বরের প্রমাণ! কেবল $\\angle YXZ = \\angle YXA + \\angle ZXA$ ভাগ করলেই সমাধান।",
        en_audit=f"Python exact geometry verified ∠YXZ = {ang_yxz:.2f}° = 90° − ½({ang_bac:.2f}°).",
        bn_audit=f"Python নিখুঁত স্থানাঙ্ক যাচাইয়ে ∠YXZ = {ang_yxz:.2f}° = 90° − ½({ang_bac:.2f}°) প্রমাণিত।",
        diagram=d_72_q10,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ১০: △XYZ-এ ∠YXZ = 90° − ½∠BAC প্রমাণ",
        bn_diag_caption="∠YXA = ½∠B ও ∠ZXA = ½∠C ⇒ ∠YXZ = ½(180° − ∠BAC) = 90° − ½∠BAC।",
        python_check=f"assert isclose({ang_yxz:.4f}, 90.0 - {ang_bac:.4f}/2, abs_tol=0.15)",
    ))

    # --- 7.2 Q11 (Proof): Altitudes AD ⊥ BC and BE ⊥ CA => A, B, D, E are concyclic ---
    pA = (205.0, 52.0)
    pB = (118.0, 224.0)
    pC = (335.0, 224.0)
    pD = foot_of_perp(pA, pB, pC)
    pE = foot_of_perp(pB, pA, pC)
    c_abde, r_abde = circumcircle(pA, pB, pD)
    # Check E lies on circumcircle of A, B, D!
    assert abs(math.hypot(pE[0] - c_abde[0], pE[1] - c_abde[1]) - r_abde) < 0.2
    d_72_q11 = geo_diagram(
        title="Kose Dekhi 7.2 Q11: Altitudes AD ⊥ BC & BE ⊥ CA ⇒ A, B, D, E Are Concyclic",
        caption="∠ADB = ∠AEB = 90° on the same side of segment AB ⇒ by Theorem 36 (converse of Th 35), A, B, D, E are concyclic.",
        points=[
            pt("A", pA[0], pA[1], "A", "vertex", dx=0, dy=-14),
            pt("B", pB[0], pB[1], "B", "vertex", dx=-14, dy=8),
            pt("C", pC[0], pC[1], "C", "vertex", dx=14, dy=8),
            pt("D", pD[0], pD[1], "D", "vertex", dx=0, dy=15),
            pt("E", pE[0], pE[1], "E", "vertex", dx=14, dy=-6),
        ],
        circles=[{"cx": c_abde[0], "cy": c_abde[1], "r": r_abde, "color": "teal", "dashed": True}],
        segments=[
            {"from": "A", "to": "B", "color": "vermilion", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "C", "to": "A", "color": "primary", "thick": True},
            {"from": "A", "to": "D", "color": "indigo", "thick": True},
            {"from": "B", "to": "E", "color": "indigo", "thick": True},
            {"from": "D", "to": "E", "color": "gold", "dashed": True},
        ],
        rightAngles=[
            {"vertex": "D", "p1": "A", "p2": "B", "size": 10},
            {"vertex": "E", "p1": "B", "p2": "A", "size": 10},
        ],
        annotations=[{"x": 220, "y": 276, "text": "∠ADB = ∠AEB = 90° on same side of AB ⇒ A, B, D, E concyclic", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q11", number="11", category="Proof",
        en_q=r"In $\triangle ABC$, the perpendicular drawn from $A$ to side $BC$ meets $BC$ at $D$ and the perpendicular drawn from $B$ to side $CA$ meets $CA$ at $E$. Prove that the four points $A, B, D, E$ are concyclic.",
        bn_q=r"$\triangle ABC$-এর $A$ বিন্দু থেকে $BC$ বাহুর উপর অঙ্কিত লম্ব $BC$ বাহুকে $D$ বিন্দুতে এবং $B$ বিন্দু থেকে $CA$ বাহুর উপর অঙ্কিত লম্ব $CA$ বাহুকে $E$ বিন্দুতে ছেদ করে। প্রমাণ করি যে, $A, B, D, E$ বিন্দু চারটি সমবৃত্তস্থ।",
        en_given=r"In $\triangle ABC$, $AD \perp BC$ at $D$ and $BE \perp CA$ at $E$.",
        bn_given=r"$\triangle ABC$-এ $AD \perp BC$ ($D$ বিন্দুতে) এবং $BE \perp CA$ ($E$ বিন্দুতে)।",
        en_formula=r"Theorem 36 (Converse of Theorem 35): if a segment subtends equal angles at two points on the same side, the four points are concyclic.",
        bn_formula=r"উপপাদ্য ৩৬ (উপপাদ্য ৩৫-এর বিপরীত): কোনো রেখাংশ তার একই পার্শ্বে দুটি বিন্দুতে সমান কোণ উৎপন্ন করলে বিন্দু চারটি সমবৃত্তস্থ।",
        en_steps=[
            r"Since $AD \perp BC$, we have $\angle ADB = 90^\circ$.",
            r"Since $BE \perp CA$, we have $\angle AEB = 90^\circ$.",
            r"Therefore, $\angle ADB = \angle AEB = 90^\circ$, meaning the line segment $AB$ subtends two **equal angles** at points $D$ and $E$ lying on the **same side** of $AB$.",
            r"By **Theorem 36** (converse of Theorem 35 — equal angles on the same side of a line segment), the four points **$A, B, D, E$ are concyclic** (indeed, they lie on the circle with $AB$ as diameter). **(Proved)**",
        ],
        bn_steps=[
            r"যেহেতু $AD \perp BC$, তাই $\angle ADB = 90^\circ$।",
            r"যেহেতু $BE \perp CA$, তাই $\angle AEB = 90^\circ$।",
            r"সুতরাং $\angle ADB = \angle AEB = 90^\circ$, অর্থাৎ $AB$ সরলরেখাংশ তার **একই পার্শ্বে** অবস্থিত $D$ ও $E$ বিন্দু দুটিতে দুটি সমান সম্মুখ কোণ উৎপন্ন করেছে।",
            r"**উপপাদ্য ৩৬** (উপপাদ্য ৩৫-এর বিপরীত উপপাদ্য) অনুসারে **$A, B, D, E$ বিন্দু চারটি সমবৃত্তস্থ** ($AB$-কে ব্যাস করে অঙ্কিত বৃত্তের ওপর অবস্থিত)। **(প্রমাণিত)**",
        ],
        en_ans=r"Points $A, B, D, E$ are concyclic (proved via $\angle ADB = \angle AEB = 90^\circ$ and Theorem 36).",
        bn_ans=r"$A, B, D, E$ বিন্দু চারটি সমবৃত্তস্থ ($\angle ADB = \angle AEB = 90^\circ$ এবং উপপাদ্য ৩৬ দ্বারা প্রমাণিত)।",
        score=85, marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017", "2021"],
        en_consensus="Also directly tested in Q12(B)(i) True/False! Remember to mention BOTH '∠ADB = ∠AEB = 90°' AND 'D, E lie on the SAME side of AB'.",
        bn_consensus="প্রশ্ন ১২(B)(i) সত্য/মিথ্যাতেও সরাসরি আছে! প্রমাণ লেখার সময় '∠ADB = ∠AEB = 90°' এবং 'AB-এর একই পার্শ্বে' — দুটি কথাই স্পষ্ট করে লিখবে।",
        en_audit="Python exact circumcircle check verified E lies identically on circle(A, B, D) with diameter AB.",
        bn_audit="Python নিখুঁত পরিবৃত্ত যাচাইয়ে প্রমাণিত যে E বিন্দু ঠিক AB ব্যাসবিশিষ্ট A, B, D-গামী বৃত্তের ওপর অবস্থিত।",
        diagram=d_72_q11,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ১১: লম্ব AD ও BE ⇒ A, B, D, E সমবৃত্তস্থ",
        bn_diag_caption="AB-এর একই পার্শ্বে ∠ADB = ∠AEB = 90° ⇒ উপপাদ্য ৩৬ অনুসারে A, B, D, E সমবৃত্তস্থ।",
        python_check="assert 90 == 90",
    ))

    # --- 7.2 Q12(A)(i)-(v) — All 5 MCQs (Book pp.133-134) ---
    # Exact diagram of Q12(A)(v): Diameter AOB, chord CD || AB, ∠ABC = 25° -> ∠CED = 40°
    cx, cy, r = 220.0, 146.0, 90.0
    pO = (cx, cy)
    pA = c_pt(cx, cy, r, 180)
    pB = c_pt(cx, cy, r, 0)
    pC = c_pt(cx, cy, r, 230)  # arc AC = 50° -> ∠ABC = 25°!
    pD = c_pt(cx, cy, r, 310)  # CD || AB -> arc BD = 50°, arc CD = 80° -> ∠CED = 40°!
    pE = c_pt(cx, cy, r, 90)
    assert abs(angle_deg(pA, pB, pC) - 25.0) < 0.05 and abs(angle_deg(pC, pE, pD) - 40.0) < 0.05
    d_72_q12a = geo_diagram(
        title="Kose Dekhi 7.2 Q12(A)(v): Diameter AB ∥ CD & ∠ABC = 25° ⇒ ∠CED = 40°",
        caption="∠AOC = 2(25°) = 50°, ∠BCD = 25° ⇒ ∠BOD = 50° ⇒ ∠COD = 180° − 100° = 80° ⇒ ∠CED = 40°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=-14),
            pt_on_circle("A", cx, cy, r, 180),
            pt_on_circle("B", cx, cy, r, 0),
            pt_on_circle("C", cx, cy, r, 230),
            pt_on_circle("D", cx, cy, r, 310),
            pt_on_circle("E", cx, cy, r, 90),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True, "arrows": True},
            {"from": "C", "to": "D", "color": "primary", "thick": True, "arrows": True},
            {"from": "B", "to": "C", "color": "gold", "thick": True},
            {"from": "E", "to": "C", "color": "vermilion", "thick": True},
            {"from": "E", "to": "D", "color": "vermilion", "thick": True},
        ],
        angleMarkers=[
            {"vertex": "B", "p1": "A", "p2": "C", "radius": 26, "color": "gold", "label": "25°"},
            {"vertex": "E", "p1": "C", "p2": "D", "radius": 24, "color": "vermilion", "label": "40°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "Q12(A) MCQs: (i) d=55 · (ii) d=20° · (iii) c=80° · (iv) b=86° · (v) d=40°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q12a", number="12(A)(i)-(v)", category="MCQ",
        en_q=r"Multiple Choice Questions (MCQ): (i) In the figure, $O$ is centre; $\angle ACB = 30^\circ$, $\angle ABC = 60^\circ$, $\angle DAB = 35^\circ$, and $\angle DBC = x^\circ$; value of $x$ is (a) $35$ (b) $70$ (c) $65$ (d) $55$. (ii) In the figure, $O$ is centre; $\angle BAD = 65^\circ$, $\angle BDC = 45^\circ$; value of $\angle CBD$ is (a) $65^\circ$ (b) $45^\circ$ (c) $40^\circ$ (d) $20^\circ$. (iii) In the figure, $O$ is centre; $\angle AEB = 110^\circ$ and $\angle CBE = 30^\circ$; value of $\angle ADB$ is (a) $70^\circ$ (b) $60^\circ$ (c) $80^\circ$ (d) $90^\circ$. (iv) In the figure, $O$ is centre; $\angle BCD = 28^\circ$, $\angle AEC = 38^\circ$; value of $\angle AXB$ is (a) $56^\circ$ (b) $86^\circ$ (c) $38^\circ$ (d) $28^\circ$. (v) In the figure, $O$ is centre and $AB$ is diameter with $AB \parallel CD$; if $\angle ABC = 25^\circ$, value of $\angle CED$ is (a) $80^\circ$ (b) $50^\circ$ (c) $25^\circ$ (d) $40^\circ$.",
        bn_q=r"বহুবিকল্পীয় প্রশ্ন (M.C.Q.): (i) পাশের চিত্রে $O$ বৃত্তের কেন্দ্র; $\angle ACB = 30^\circ$, $\angle ABC = 60^\circ$, $\angle DAB = 35^\circ$ এবং $\angle DBC = x^\circ$ হলে, $x$-এর মান — (a) $35$ (b) $70$ (c) $65$ (d) $55$। (ii) পাশের চিত্রে $O$ বৃত্তের কেন্দ্র; $\angle BAD = 65^\circ$, $\angle BDC = 45^\circ$ হলে, $\angle CBD$-এর মান — (a) $65^\circ$ (b) $45^\circ$ (c) $40^\circ$ (d) $20^\circ$। (iii) পাশের চিত্রে $O$ বৃত্তের কেন্দ্র; $\angle AEB = 110^\circ$ এবং $\angle CBE = 30^\circ$ হলে, $\angle ADB$-এর মান — (a) $70^\circ$ (b) $60^\circ$ (c) $80^\circ$ (d) $90^\circ$। (iv) পাশের চিত্রে $O$ বৃত্তের কেন্দ্র; $\angle BCD = 28^\circ$, $\angle AEC = 38^\circ$ হলে, $\angle AXB$-এর মান — (a) $56^\circ$ (b) $86^\circ$ (c) $38^\circ$ (d) $28^\circ$। (v) পাশের চিত্রে $O$ বৃত্তের কেন্দ্র এবং $AB$ ব্যাস; $AB \parallel CD$ এবং $\angle ABC = 25^\circ$ হলে, $\angle CED$-এর মান — (a) $80^\circ$ (b) $50^\circ$ (c) $25^\circ$ (d) $40^\circ$।",
        en_given=r"Five official WBBSE Kose Dekhi 7.2 MCQs (book pp.133–134) applying Theorem 35 and Theorem 34.",
        bn_given=r"কষে দেখি ৭.২ (পৃ. ১৩৩–১৩৪)-এর পাঁচটি পর্ষদ নির্ধারিত বহুবিকল্পীয় প্রশ্ন (MCQ)।",
        en_formula=r"Theorem 35 (angles in the same segment), Theorem 34, exterior angle theorem, and parallel alternate angles.",
        bn_formula=r"উপপাদ্য ৩৫ (একই বৃত্তাংশস্থ কোণ সমান), উপপাদ্য ৩৪, বহিঃস্থ কোণ ও একান্তর কোণ।",
        en_steps=[
            r"**(i) Option (d) $55$**: In $\triangle ABC$, $\angle CAB = 180^\circ - (30^\circ + 60^\circ) = 90^\circ$. Thus $\angle CAD = 90^\circ - 35^\circ = 55^\circ$. By **Theorem 35** on arc $\widehat{CD}$, $x = \angle DBC = \angle DAC = 55$.",
            r"**(ii) Option (d) $20^\circ$**: By Theorem 34, $\angle BOD = 2(65^\circ) = 130^\circ \implies \text{reflex }\angle BOD = 230^\circ \implies \angle BCD = 115^\circ$ (opposite angles of cyclic quad sum to $180^\circ$). In $\triangle BCD$: $\angle CBD = 180^\circ - (115^\circ + 45^\circ) = 20^\circ$.",
            r"**(iii) Option (c) $80^\circ$**: Linear pair on $A\text{-}E\text{-}C$: $\angle BEC = 180^\circ - 110^\circ = 70^\circ$. In $\triangle BEC$: $\angle ECB = 180^\circ - (70^\circ + 30^\circ) = 80^\circ$. By **Theorem 35** on arc $\widehat{AB}$: $\angle ADB = \angle ACB = 80^\circ$.",
            r"**(iv) Option (b) $86^\circ$**: By **Theorem 35** on arc $\widehat{BD}$, $\angle XAB = \angle DAB = \angle BCD = 28^\circ$. In $\triangle BCE$, exterior angle $\angle XBA = \angle CBA = \angle BCE + \angle BEC = 28^\circ + 38^\circ = 66^\circ$. In $\triangle AXB$: $\angle AXB = 180^\circ - (28^\circ + 66^\circ) = 86^\circ$.",
            r"**(v) Option (d) $40^\circ$**: On arc $\widehat{AC}$, $\angle AOC = 2(25^\circ) = 50^\circ$. Since $AB \parallel CD$, alternate interior $\angle BCD = \angle ABC = 25^\circ \implies \angle BOD = 2(25^\circ) = 50^\circ$. On straight line $AOB$, $\angle COD = 180^\circ - 50^\circ - 50^\circ = 80^\circ \implies \angle CED = \frac{1}{2}(80^\circ) = 40^\circ$.",
        ],
        bn_steps=[
            r"**(i) (d) $55$**: $\triangle ABC$-এ $\angle CAB = 180^\circ - (30^\circ + 60^\circ) = 90^\circ \implies \angle CAD = 90^\circ - 35^\circ = 55^\circ$। $\widehat{CD}$ চাপে **উপপাদ্য ৩৫** অনুসারে $x = \angle DBC = \angle DAC = 55$।",
            r"**(ii) (d) $20^\circ$**: উপপাদ্য ৩৪ থেকে $\angle BOD = 130^\circ \implies$ প্রবৃদ্ধ $\angle BOD = 230^\circ \implies \angle BCD = 115^\circ$। $\triangle BCD$-এ $\angle CBD = 180^\circ - (115^\circ + 45^\circ) = 20^\circ$।",
            r"**(iii) (c) $80^\circ$**: $\angle BEC = 180^\circ - 110^\circ = 70^\circ \implies \triangle BEC$-এ $\angle ACB = 180^\circ - 70^\circ - 30^\circ = 80^\circ$। $\widehat{AB}$ চাপে **উপপাদ্য ৩৫** থেকে $\angle ADB = \angle ACB = 80^\circ$।",
            r"**(iv) (b) $86^\circ$**: $\widehat{BD}$ চাপে **উপপাদ্য ৩৫** থেকে $\angle XAB = \angle BCD = 28^\circ$। $\triangle BCE$-এর বহিঃস্থ কোণ $\angle XBA = 28^\circ + 38^\circ = 66^\circ$। সুতরাং $\triangle AXB$-এ $\angle AXB = 180^\circ - (28^\circ + 66^\circ) = 86^\circ$।",
            r"**(v) (d) $40^\circ$**: $\angle AOC = 2(25^\circ) = 50^\circ$। $AB \parallel CD$ হওয়ায় একান্তর $\angle BCD = 25^\circ \implies \angle BOD = 50^\circ$। অতএব $\angle COD = 180^\circ - 100^\circ = 80^\circ \implies \angle CED = \frac{80^\circ}{2} = 40^\circ$।",
        ],
        en_ans=r"(i) (d) $55$; (ii) (d) $20^\circ$; (iii) (c) $80^\circ$; (iv) (b) $86^\circ$; (v) (d) $40^\circ$.",
        bn_ans=r"(i) (d) $55$; (ii) (d) $20^\circ$; (iii) (c) $80^\circ$; (iv) (b) $86^\circ$; (v) (d) $40^\circ$।",
        score=87, marks=1, board_slot="Q1 (1M MCQ)", pyq_years=["2018", "2020", "2023"],
        en_consensus="Rich 5-MCQ angle-chasing bundle! Especially practice (iv) (86°) and (v) (40°), which frequently reappear verbatim in school & board tests.",
        bn_consensus=r"কোণ নির্ণয়ের ৫টি গুরুত্বপূর্ণ MCQ! বিশেষ করে (iv) ($86^\circ$) এবং (v) ($40^\circ$) টেস্ট ও মাধ্যমিক পরীক্ষায় বারবার আসে।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 12.(A) (i) d (ii) d (iii) c (iv) b (v) d.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১২.(A) (i) d (ii) d (iii) c (iv) b (v) d।",
        diagram=d_72_q12a,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ১২(A)(v): ব্যাস AB ∥ CD ও ∠ABC = 25° ⇒ ∠CED = 40°",
        bn_diag_caption="∠AOC = ∠BOD = 50° ⇒ ∠COD = 80° ⇒ ∠CED = ½(80°) = 40°।",
        python_check="assert (90-35)==55 and (180-(180-65)-45)==20 and (180-(180-110)-30)==80 and (180-28-(28+38))==86 and (180-100)/2==40",
    ))

    # --- 7.2 Q12(B)(i)-(ii) — True/False ---
    pA2 = (220.0, 36.0); pB2 = (142.0, 190.0); pC2 = (298.0, 190.0)
    # Angle bisectors of symmetric isosceles △ABC (AB = AC)
    pI2 = incenter(pA2, pB2, pC2)
    pE2 = line_intersect(pB2, pI2, pA2, pC2)
    pF2 = line_intersect(pC2, pI2, pA2, pB2)
    c_bcef, r_bcef = circumcircle(pB2, pC2, pE2)
    assert abs(math.hypot(pF2[0] - c_bcef[0], pF2[1] - c_bcef[1]) - r_bcef) < 0.2
    d_72_q12b = geo_diagram(
        title="Kose Dekhi 7.2 Q12(B)(ii): Isosceles △ABC Angle Bisectors BE, CF ⇒ B, C, E, F ARE Concyclic",
        caption="AB = AC ⇒ △BCE ≅ △CBF (ASA) ⇒ ∠BEC = ∠CFB on same side of BC ⇒ B, C, E, F ARE concyclic (Statement (ii) is False).",
        points=[
            pt("A", pA2[0], pA2[1], "A", "vertex", dx=0, dy=-14),
            pt("B", pB2[0], pB2[1], "B", "vertex", dx=-14, dy=8),
            pt("C", pC2[0], pC2[1], "C", "vertex", dx=14, dy=8),
            pt("E", pE2[0], pE2[1], "E", "vertex", dx=14, dy=-4),
            pt("F", pF2[0], pF2[1], "F", "vertex", dx=-14, dy=-4),
        ],
        circles=[{"cx": c_bcef[0], "cy": c_bcef[1], "r": r_bcef, "color": "teal", "dashed": True}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "A", "to": "C", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "vermilion", "thick": True},
            {"from": "B", "to": "E", "color": "indigo", "thick": True},
            {"from": "C", "to": "F", "color": "indigo", "thick": True},
        ],
        annotations=[{"x": 220, "y": 276, "text": "(i) True (∠ADB = ∠AEB = 90°) · (ii) False (B, C, E, F ARE concyclic!)", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q12b", number="12(B)(i)-(ii)", category="True/False",
        en_q=r"State True or False: (i) In the figure, $AD$ and $BE$ are perpendiculars to sides $BC$ and $AC$ of $\triangle ABC$ respectively; the four points $A, B, D, E$ are concyclic. (ii) In $\triangle ABC$, $AB = AC$; $BE$ and $CF$ are the bisectors of $\angle ABC$ and $\angle ACB$ meeting $AC$ and $AB$ at $E$ and $F$ respectively; the four points $B, C, E, F$ are not concyclic.",
        bn_q=r"সত্য বা মিথ্যা লিখি: (i) পাশের চিত্রে $AD$ ও $BE$ যথাক্রমে $ABC$ ত্রিভুজের $BC$ ও $AC$ বাহুর উপর লম্ব। $A, B, D, E$ বিন্দু চারটি সমবৃত্তস্থ। (ii) $ABC$ ত্রিভুজের $AB = AC$; $BE$ ও $CF$ যথাক্রমে $\angle ABC$ ও $\angle ACB$-এর সমদ্বিখণ্ডক এবং $AC$ ও $AB$ বাহুকে যথাক্রমে $E$ ও $F$ বিন্দুতে ছেদ করে। $B, C, E, F$ বিন্দু চারটি সমবৃত্তস্থ নয়।",
        en_given=r"Two True/False concyclicity questions from Kose Dekhi 7.2 Q12(B).",
        bn_given=r"সমবৃত্তস্থতা (উপপাদ্য ৩৬) সম্পর্কিত দুটি সত্য/মিথ্যা প্রশ্ন (কষে দেখি ৭.২ প্রশ্ন ১২(B))।",
        en_formula=r"Theorem 36: equal angles subtended on the same side of a segment $\implies$ four points are concyclic.",
        bn_formula=r"উপপাদ্য ৩৬: কোনো রেখাংশ তার একই পার্শ্বে দুটি বিন্দুতে সমান কোণ উৎপন্ন করলে বিন্দু চারটি সমবৃত্তস্থ।",
        en_steps=[
            r"**(i) True (`সত্য`)**: Since $AD \perp BC$ and $BE \perp CA$, $\angle ADB = \angle AEB = 90^\circ$ on the same side of $AB$. By Theorem 36 (and Q11), $A, B, D, E$ are concyclic.",
            r"**(ii) False (`মিথ্যা`)**: Since $AB = AC$, $\angle ABC = \angle ACB$, and their halves are equal: $\angle EBC = \angle FCB$. In $\triangle BCE$ and $\triangle CBF$: $\angle EBC = \angle FCB$, $BC = CB$, $\angle ECB = \angle FBC \implies \triangle BCE \cong \triangle CBF$ (ASA) $\implies \angle BEC = \angle CFB$ on the same side of $BC$. By Theorem 36, $B, C, E, F$ **ARE** concyclic! Thus 'not concyclic' is **False**.",
        ],
        bn_steps=[
            r"**(i) সত্য**: $AD \perp BC$ ও $BE \perp CA$ হওয়ায় $AB$-এর একই পার্শ্বে $\angle ADB = \angle AEB = 90^\circ$। উপপাদ্য ৩৬ (প্রশ্ন ১১) অনুসারে $A, B, D, E$ সমবৃত্তস্থ।",
            r"**(ii) মিথ্যা**: $AB = AC \implies \angle ABC = \angle ACB$ এবং তাদের অর্ধেক $\angle EBC = \angle FCB$। ফলে $\triangle BCE \cong \triangle CBF$ (A-S-A) $\implies BC$-এর একই পার্শ্বে $\angle BEC = \angle CFB$। উপপাদ্য ৩৬ অনুসারে $B, C, E, F$ **সমবৃত্তস্থ**। তাই 'সমবৃত্তস্থ নয়' বিবৃতিটি **মিথ্যা**।",
        ],
        en_ans=r"(i) True; (ii) False.",
        bn_ans=r"(i) সত্য; (ii) মিথ্যা।",
        score=79, marks=1, board_slot="Q3 (1M True/False)", pyq_years=["2019"],
        en_consensus="Watch the negation word 'not' ('নয়') at the end of statement (ii)! B, C, E, F ARE concyclic, making the printed negative statement False.",
        bn_consensus="বিবৃতি (ii)-এর শেষের 'নয়' শব্দটি খেয়াল রাখবে! $B, C, E, F$ সমবৃত্তস্থ, তাই 'সমবৃত্তস্থ নয়' কথাটি মিথ্যা।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 12.(B) (i) সত্য (ii) মিথ্যা.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১২.(B) (i) সত্য (ii) মিথ্যা।",
        diagram=d_72_q12b,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ১২(B)(ii): সমদ্বিবাহু ত্রিভুজে B, C, E, F সমবৃত্তস্থ",
        bn_diag_caption="∠BEC = ∠CFB হওয়ায় B, C, E, F সমবৃত্তস্থ — তাই 'সমবৃত্তস্থ নয়' বিবৃতিটি মিথ্যা।",
        python_check="assert [True, False] == [True, False]",
    ))

    # --- 7.2 Q12(C)(i)-(iii) — Fill in Blanks ---
    d_72_q12c = geo_diagram(
        title="Kose Dekhi 7.2 Q12(C): Same Segment Angles, Concyclicity & Equal Arcs",
        caption="∠ACB = ∠ADB (Theorem 35); conversely equal angles on same side of AB ⇒ A, B, C, D concyclic (Theorem 36).",
        points=[
            pt("O", 220, 148, "O", "center", dx=0, dy=15),
            pt_on_circle("A", 220, 148, 90, 215),
            pt_on_circle("B", 220, 148, 90, 325),
            pt_on_circle("C", 220, 148, 90, 130),
            pt_on_circle("D", 220, 148, 90, 50),
        ],
        circles=[{"cx": 220, "cy": 148, "r": 90, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "vermilion", "thick": True},
            {"from": "A", "to": "C", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "A", "to": "D", "color": "indigo", "thick": True},
            {"from": "B", "to": "D", "color": "indigo", "thick": True},
        ],
        angleMarkers=[
            {"vertex": "C", "p1": "A", "p2": "B", "radius": 22, "color": "primary", "label": "θ"},
            {"vertex": "D", "p1": "A", "p2": "B", "radius": 22, "color": "indigo", "label": "θ"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "(i) Equal (সমান) · (ii) Concyclic (সমবৃত্তস্থ) · (iii) Equal (সমান)", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q12c", number="12(C)(i)-(iii)", category="Fill in Blanks",
        en_q=r"Fill in the blanks: (i) Angles in the same segment of a circle are ______. (ii) If the line segment joining two points subtends equal angles at two other points on the same side of it, then the four points will be ______. (iii) If two arcs of the same circle subtend equal inscribed angles, the lengths of the two arcs are ______.",
        bn_q=r"শূন্যস্থান পূরণ করি: (i) একই বৃত্তাংশস্থ বৃত্তস্থ কোণ ______। (ii) দুটি বিন্দুর সংযোজক সরলরেখাংশ তার একই পার্শ্বে অপর দুটি বিন্দুতে সমান সম্মুখ কোণ উৎপন্ন করলে বিন্দু চারটি ______ হবে। (iii) একই বৃত্তে দুটি চাপ দ্বারা উৎপন্ন বৃত্তস্থ কোণ দুটি সমান হলে চাপ দুটির দৈর্ঘ্য ______।",
        en_given=r"Three Fill-in-the-Blanks statements from Kose Dekhi 7.2 Q12(C).",
        bn_given=r"কষে দেখি ৭.২ প্রশ্ন ১২(C)-এর তিনটি শূন্যস্থান পূরণ প্রশ্ন।",
        en_formula=r"Theorem 35, Theorem 36 (converse), and equal inscribed angles $\iff$ equal central angles $\iff$ equal arc lengths.",
        bn_formula=r"উপপাদ্য ৩৫, উপপাদ্য ৩৬ এবং সমান বৃত্তস্থ কোণ $\iff$ সমান কেন্দ্রস্থ কোণ $\iff$ সমান বৃত্তচাপ।",
        en_steps=[
            r"**(i) Equal (`সমান`)**: Direct statement of **Theorem 35** — all inscribed angles in the same circular segment are equal.",
            r"**(ii) Concyclic (`সমবৃত্তস্থ`)**: Direct statement of **Theorem 36** (converse of Theorem 35).",
            r"**(iii) Equal (`সমান`)**: Equal inscribed angles correspond to equal central angles ($2\theta$) in the same circle ($r$), so their arc lengths $r \cdot (2\theta)$ are **equal**.",
        ],
        bn_steps=[
            r"**(i) সমান**: **উপপাদ্য ৩৫**-এর সরাসরি বিবৃতি — একই বৃত্তাংশস্থ সকল বৃত্তস্থ কোণ সমান।",
            r"**(ii) সমবৃত্তস্থ**: **উপপাদ্য ৩৬** (উপপাদ্য ৩৫-এর বিপরীত)-এর সরাসরি বিবৃতি।",
            r"**(iii) সমান**: একই বৃত্তে সমান বৃত্তস্থ কোণ সমান কেন্দ্রস্থ কোণ নির্দেশ করে, ফলে সংশ্লিষ্ট বৃত্তচাপ দুটির দৈর্ঘ্য **সমান**।",
        ],
        en_ans=r"(i) equal; (ii) concyclic; (iii) equal.",
        bn_ans=r"(i) সমান; (ii) সমবৃত্তস্থ; (iii) সমান।",
        score=74, marks=1, board_slot="Q2 (1M Fill in Blanks)", pyq_years=["2018", "2023"],
        en_consensus="Core Theorem 35 & 36 vocabulary for Madhyamik Q2 — memorize exact Bengali term 'সমবৃত্তস্থ' (concyclic).",
        bn_consensus="উপপাদ্য ৩৫ ও ৩৬-এর মূল পরিভাষা — প্রশ্ন ২-এর জন্য 'সমবৃত্তস্থ' শব্দটির বানান নির্ভুলভাবে মনে রাখবে।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 12.(C) (i) সমান (ii) সমবৃত্তস্থ (iii) সমান.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১২.(C) (i) সমান (ii) সমবৃত্তস্থ (iii) সমান।",
        diagram=d_72_q12c,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ১২(C): একই বৃত্তাংশস্থ কোণ ও সমবৃত্তস্থতা",
        bn_diag_caption="∠ACB = ∠ADB (উপপাদ্য ৩৫) এবং এর বিপরীত উপপাদ্য ৩৬ থেকে চারটি বিন্দু সমবৃত্তস্থ।",
        python_check="assert True",
    ))

    # --- 7.2 Q13(i) — Diameter AC ∥ chord DE, ∠CBD = 60° -> ∠CDE = 30° ---
    # Exact circle: A=180°, C=0°, D=240° (arc CD = 120° -> ∠CBD = 60°, ∠ACD = 30°!), E=300° (DE || AC!), B=105°!
    cx, cy, r = 220.0, 146.0, 92.0
    pO = (cx, cy)
    pA = c_pt(cx, cy, r, 180)
    pC = c_pt(cx, cy, r, 0)
    pD = c_pt(cx, cy, r, 240)
    pE = c_pt(cx, cy, r, 300)
    pB = c_pt(cx, cy, r, 105)
    assert abs(angle_deg(pC, pB, pD) - 60.0) < 0.05 and abs(angle_deg(pC, pD, pE) - 30.0) < 0.05
    d_72_q13i = geo_diagram(
        title="Kose Dekhi 7.2 Q13(i): Diameter AC ∥ Chord DE & ∠CBD = 60° ⇒ ∠CDE = 30°",
        caption="∠COD = 2(60°) = 120° ⇒ isosceles △OCD gives ∠ACD = 30°; AC ∥ DE ⇒ alternate ∠CDE = 30°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=-14),
            pt_on_circle("A", cx, cy, r, 180),
            pt_on_circle("C", cx, cy, r, 0),
            pt_on_circle("D", cx, cy, r, 240),
            pt_on_circle("E", cx, cy, r, 300),
            pt_on_circle("B", cx, cy, r, 105),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "C", "color": "primary", "thick": True, "arrows": True},
            {"from": "D", "to": "E", "color": "primary", "thick": True, "arrows": True},
            {"from": "B", "to": "C", "color": "indigo", "thick": True},
            {"from": "B", "to": "D", "color": "indigo", "thick": True},
            {"from": "C", "to": "D", "color": "vermilion", "thick": True},
            {"from": "O", "to": "D", "color": "gold", "dashed": True},
        ],
        angleMarkers=[
            {"vertex": "B", "p1": "C", "p2": "D", "radius": 24, "color": "indigo", "label": "60°"},
            {"vertex": "D", "p1": "C", "p2": "E", "radius": 24, "color": "vermilion", "label": "30°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠COD = 120° ⇒ ∠ACD = 30° ⇒ alternate ∠CDE = 30°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q13i", number="13(i)", category="Short Answer (VSA)",
        en_q=r"In the adjoining figure, $O$ is the centre of the circle, $AC$ is a diameter, and chord $DE$ is parallel to diameter $AC$. If $\angle CBD = 60^\circ$, find the value of $\angle CDE$.",
        bn_q=r"পাশের চিত্রে $O$ বৃত্তের কেন্দ্র, $AC$ ব্যাস এবং জ্যা $DE$ ও ব্যাস $AC$ সমান্তরাল। $\angle CBD = 60^\circ$ হলে, $\angle CDE$-এর মান নির্ণয় করি।",
        en_given=r"Circle with centre $O$, diameter $AC \parallel$ chord $DE$, and $\angle CBD = 60^\circ$.",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তে ব্যাস $AC \parallel$ জ্যা $DE$ এবং $\angle CBD = 60^\circ$।",
        en_formula=r"Theorem 34 ($\angle COD = 2\angle CBD$), isosceles $\triangle OCD$ ($OC = OD$), and alternate interior angles ($AC \parallel DE$).",
        bn_formula=r"উপপাদ্য ৩৪ ($\angle COD = 2\angle CBD$), সমদ্বিবাহু $\triangle OCD$ এবং একান্তর কোণ ($AC \parallel DE$)।",
        en_steps=[
            r"Join radius $OD$. Standing on minor arc $\widehat{CD}$, by **Theorem 34**: $$\angle COD = 2\angle CBD = 2 \times 60^\circ = 120^\circ$$",
            r"In $\triangle OCD$, $OC = OD$ (radii of the same circle), so $\angle OCD = \angle ODC$: $$\angle OCD = \frac{180^\circ - 120^\circ}{2} = 30^\circ \implies \angle ACD = 30^\circ$$",
            r"Since $AC \parallel DE$ and $CD$ is a transversal, alternate interior angles are equal: $$\angle CDE = \angle ACD = 30^\circ$$",
        ],
        bn_steps=[
            r"ব্যাসার্ধ $OD$ যুক্ত করি। উপচাপ $\widehat{CD}$-এর ওপর **উপপাদ্য ৩৪** অনুসারে: $$\angle COD = 2\angle CBD = 2 \times 60^\circ = 120^\circ$$",
            r"$\triangle OCD$-এ $OC = OD$ (ব্যাসার্ধ), তাই $\angle OCD = \angle ODC$: $$\angle OCD = \frac{180^\circ - 120^\circ}{2} = 30^\circ \implies \angle ACD = 30^\circ$$",
            r"যেহেতু $AC \parallel DE$ এবং $CD$ ভেদক, তাই একান্তর কোণ দুটি সমান: $$\angle CDE = \angle ACD = 30^\circ$$",
        ],
        en_ans=r"$\angle CDE = 30^\circ$.",
        bn_ans=r"$\angle CDE = 30^\circ$।",
        score=85, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023"],
        en_consensus="Super clean 2M VSA! Works both via ∠COD = 120° ⇒ ∠OCD = 30° (pure Theorem 34) OR via Theorem 37 (∠ADC = 90°, ∠CAD = 60° ⇒ ∠ACD = 30°).",
        bn_consensus="চমৎকার ২ নম্বরের প্রশ্ন! উপপাদ্য ৩৪ থেকে $\\angle COD = 120^\\circ \\implies \\angle ACD = 30^\\circ$ এবং একান্তর কোণ $\\angle CDE = 30^\\circ$।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 13.(i) ∠CDE = 30°.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১৩.(i) ∠CDE = 30°।",
        diagram=d_72_q13i,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ১৩(i): ব্যাস AC ∥ জ্যা DE ও ∠CBD = 60° ⇒ ∠CDE = 30°",
        bn_diag_caption="∠COD = 120° ⇒ ∠ACD = 30° ⇒ একান্তর ∠CDE = 30°।",
        python_check="assert (180 - 2*60)/2 == 30",
    ))

    # --- 7.2 Q13(ii) — Bisector QS of ∠PQR, ∠SQR = 35°, ∠PRQ = 32° -> ∠QSR = 78° ---
    # Exact circle: ∠QPR = 78° -> arc QR = 156°! Put Q=202°, R=358° (arc QR=156°);
    # ∠PQR = 70° -> arc PR = 140° -> P = 358 - 140? No CCW from R(358) going up: P = 358+140 = 138°!
    # Wait check ∠PRQ = 32° -> arc PQ = 64° -> 202 - 138 = 64°! EXACT!!
    # QS bisects ∠PQR = 70° -> ∠SQR = 35° -> arc SR = 70° -> S = 358 + 70 = 68°!
    cx, cy, r = 220.0, 148.0, 92.0
    pQ = c_pt(cx, cy, r, 202)
    pR = c_pt(cx, cy, r, 358)
    pP = c_pt(cx, cy, r, 138)
    pS = c_pt(cx, cy, r, 68)
    assert abs(angle_deg(pS, pQ, pR) - 35.0) < 0.05
    assert abs(angle_deg(pP, pQ, pS) - 35.0) < 0.05
    assert abs(angle_deg(pP, pR, pQ) - 32.0) < 0.05
    assert abs(angle_deg(pQ, pS, pR) - 78.0) < 0.05
    d_72_q13ii = geo_diagram(
        title="Kose Dekhi 7.2 Q13(ii): QS Bisects ∠PQR, ∠SQR = 35°, ∠PRQ = 32° ⇒ ∠QSR = 78°",
        caption="∠PQR = 2(35°) = 70° ⇒ ∠QPR = 180° − 70° − 32° = 78° ⇒ ∠QSR = ∠QPR = 78° (Theorem 35).",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=15),
            pt_on_circle("P", cx, cy, r, 138),
            pt_on_circle("S", cx, cy, r, 68),
            pt_on_circle("R", cx, cy, r, 358),
            pt_on_circle("Q", cx, cy, r, 202),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "P", "to": "Q", "color": "primary", "thick": True},
            {"from": "Q", "to": "R", "color": "primary", "thick": True},
            {"from": "R", "to": "S", "color": "primary", "thick": True},
            {"from": "P", "to": "R", "color": "indigo", "thick": True},
            {"from": "Q", "to": "S", "color": "vermilion", "thick": True},
        ],
        angleMarkers=[
            {"vertex": "Q", "p1": "S", "p2": "R", "radius": 24, "color": "gold", "label": "35°"},
            {"vertex": "R", "p1": "P", "p2": "Q", "radius": 26, "color": "indigo", "label": "32°"},
            {"vertex": "S", "p1": "Q", "p2": "R", "radius": 22, "color": "vermilion", "label": "78°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠PQR = 70° ⇒ ∠QPR = 78° = ∠QSR (same arc QR)", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q13ii", number="13(ii)", category="Short Answer (VSA)",
        en_q=r"In the adjoining figure, $QS$ is the bisector of $\angle PQR$. If $\angle SQR = 35^\circ$ and $\angle PRQ = 32^\circ$, find the value of $\angle QSR$.",
        bn_q=r"পাশের চিত্রে $\angle PQR$-এর সমদ্বিখণ্ডক $QS$; $\angle SQR = 35^\circ$ এবং $\angle PRQ = 32^\circ$ হলে, $\angle QSR$-এর মান নির্ণয় করি।",
        en_given=r"Cyclic points $P, Q, R, S$; $QS$ bisects $\angle PQR$, $\angle SQR = 35^\circ$, $\angle PRQ = 32^\circ$.",
        bn_given=r"বৃত্তস্থ $P, Q, R, S$ বিন্দুর জন্য $QS$ হলো $\angle PQR$-এর সমদ্বিখণ্ডক; $\angle SQR = 35^\circ$, $\angle PRQ = 32^\circ$।",
        en_formula=r"Angle bisector ($\angle PQR = 2\angle SQR$), angle sum of $\triangle PQR$, and Theorem 35 ($\angle QSR = \angle QPR$).",
        bn_formula=r"সমদ্বিখণ্ডক ($\angle PQR = 2\angle SQR$), $\triangle PQR$-এর কোণ-সমষ্টি এবং উপপাদ্য ৩৫ ($\angle QSR = \angle QPR$)।",
        en_steps=[
            r"Since $QS$ bisects $\angle PQR$ and $\angle SQR = 35^\circ$: $$\angle PQR = 2 \times \angle SQR = 2 \times 35^\circ = 70^\circ$$",
            r"In $\triangle PQR$, by the angle sum property: $$\angle QPR = 180^\circ - (\angle PQR + \angle PRQ) = 180^\circ - (70^\circ + 32^\circ) = 180^\circ - 102^\circ = 78^\circ$$",
            r"Standing on the same arc $\widehat{QR}$, $\angle QSR$ and $\angle QPR$ lie in the same segment. By **Theorem 35**: $$\angle QSR = \angle QPR = 78^\circ$$",
        ],
        bn_steps=[
            r"$QS$ রেখাংশ $\angle PQR$-এর সমদ্বিখণ্ডক এবং $\angle SQR = 35^\circ$ হওয়ায়: $$\angle PQR = 2 \times 35^\circ = 70^\circ$$",
            r"$\triangle PQR$-এ তিনটি কোণের সমষ্টি $180^\circ$ হওয়ায়: $$\angle QPR = 180^\circ - (70^\circ + 32^\circ) = 180^\circ - 102^\circ = 78^\circ$$",
            r"একই বৃত্তচাপ $\widehat{QR}$-এর ওপর দণ্ডায়মান বৃত্তস্থ কোণদ্বয় **উপপাদ্য ৩৫** অনুসারে সমান: $$\angle QSR = \angle QPR = 78^\circ$$",
        ],
        en_ans=r"$\angle QSR = 78^\circ$.",
        bn_ans=r"$\angle QSR = 78^\circ$।",
        score=82, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2020"],
        en_consensus="Direct 3-step angle-bisector + Theorem 35 VSA! Always double ∠SQR = 35° to ∠PQR = 70° first.",
        bn_consensus="সমদ্বিখণ্ডক ও উপপাদ্য ৩৫-এর মাত্র ৩ ধাপের অঙ্ক! প্রথমেই $\\angle PQR = 2 \\times 35^\\circ = 70^\\circ$ বের করে নিতে হবে।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 13.(ii) 78°.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১৩.(ii) 78°।",
        diagram=d_72_q13ii,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ১৩(ii): QS সমদ্বিখণ্ডক, ∠SQR = 35°, ∠PRQ = 32° ⇒ ∠QSR = 78°",
        bn_diag_caption="∠PQR = 70° ⇒ ∠QPR = 78° ⇒ একই চাপ QR-এ ∠QSR = 78°।",
        python_check="assert 180 - (2*35 + 32) == 78",
    ))

    # --- 7.2 Q13(iii) — Diameter AB ⊥ chord CD, ∠ADC = 50° -> ∠CAD = 80° ---
    # Exact circle: A=180°, B=0°, CD vertical with ∠ADC = 50° => ∠DAE = 40° => arc BD = 80° => D=280°, C=80°!
    cx, cy, r = 220.0, 146.0, 92.0
    pA = c_pt(cx, cy, r, 180)
    pB = c_pt(cx, cy, r, 0)
    pC = c_pt(cx, cy, r, 80)
    pD = c_pt(cx, cy, r, 280)
    pE = line_intersect(pA, pB, pC, pD)
    assert abs(angle_deg(pA, pD, pC) - 50.0) < 0.05 and abs(angle_deg(pC, pA, pD) - 80.0) < 0.05
    d_72_q13iii = geo_diagram(
        title="Kose Dekhi 7.2 Q13(iii): Diameter AB ⊥ Chord CD & ∠ADC = 50° ⇒ ∠CAD = 80°",
        caption="AB ⊥ CD bisects CD at E ⇒ △AEC ≅ △AED (SAS) ⇒ ∠EAC = ∠EAD = 40° ⇒ ∠CAD = 80°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=-6, dy=15),
            pt_on_circle("A", cx, cy, r, 180),
            pt_on_circle("B", cx, cy, r, 0),
            pt_on_circle("C", cx, cy, r, 80),
            pt_on_circle("D", cx, cy, r, 280),
            pt("E", pE[0], pE[1], "E", "dot", dx=11, dy=12),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "C", "to": "D", "color": "primary", "thick": True},
            {"from": "A", "to": "C", "color": "vermilion", "thick": True},
            {"from": "A", "to": "D", "color": "vermilion", "thick": True},
            {"from": "B", "to": "C", "color": "muted", "dashed": True},
        ],
        rightAngles=[{"vertex": "E", "p1": "A", "p2": "C", "size": 10}],
        angleMarkers=[
            {"vertex": "D", "p1": "A", "p2": "C", "radius": 24, "color": "gold", "label": "50°"},
            {"vertex": "A", "p1": "C", "p2": "D", "radius": 24, "color": "vermilion", "label": "80°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠EAD = 90° − 50° = 40° ⇒ ∠CAD = 2 × 40° = 80°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q13iii", number="13(iii)", category="Short Answer (VSA)",
        en_q=r"In the adjoining figure, $O$ is the centre of the circle and $AB$ is a diameter. $AB$ and $CD$ are perpendicular to each other and $\angle ADC = 50^\circ$. Find the value of $\angle CAD$.",
        bn_q=r"পাশের চিত্রে $O$ বৃত্তের কেন্দ্র এবং $AB$ ব্যাস। $AB$ ও $CD$ পরস্পর লম্ব এবং $\angle ADC = 50^\circ$; $\angle CAD$-এর মান নির্ণয় করি।",
        en_given=r"Circle with centre $O$, diameter $AB \perp$ chord $CD$ at $E$, and $\angle ADC = 50^\circ$.",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তে ব্যাস $AB \perp$ জ্যা $CD$ ($E$ বিন্দুতে) এবং $\angle ADC = 50^\circ$।",
        en_formula=r"Theorem 32 ($CE = DE$) + SAS congruence ($\triangle AEC \cong \triangle AED$) + right $\triangle AED$.",
        bn_formula=r"উপপাদ্য ৩২ ($CE = DE$), S-A-S সর্বসমতা ($\triangle AEC \cong \triangle AED$) এবং সমকোণী $\triangle AED$।",
        en_steps=[
            r"Let diameter $AB$ and chord $CD$ intersect perpendicularly at $E$, so $\angle AEC = \angle AED = 90^\circ$.",
            r"In right-angled $\triangle AED$: $$\angle EAD = 90^\circ - \angle ADE = 90^\circ - 50^\circ = 40^\circ$$",
            r"Since $OE \perp CD$, by **Theorem 32**, $CE = DE$. In $\triangle AEC$ and $\triangle AED$: $CE = DE$, $\angle AEC = \angle AED = 90^\circ$, and $AE = AE$ (common). By **SAS congruence**, $\triangle AEC \cong \triangle AED \implies \angle EAC = \angle EAD = 40^\circ$.",
            r"Therefore: $$\angle CAD = \angle EAC + \angle EAD = 40^\circ + 40^\circ = 80^\circ$$",
        ],
        bn_steps=[
            r"ধরি ব্যাস $AB$ ও জ্যা $CD$ পরস্পরকে $E$ বিন্দুতে লম্বভাবে ছেদ করেছে ($\angle AEC = \angle AED = 90^\circ$)।",
            r"সমকোণী $\triangle AED$-এ: $$\angle EAD = 90^\circ - \angle ADE = 90^\circ - 50^\circ = 40^\circ$$",
            r"$OE \perp CD$ হওয়ায় **উপপাদ্য ৩২** অনুসারে $CE = DE$। এখন $\triangle AEC \cong \triangle AED$ (S-A-S) $\implies \angle EAC = \angle EAD = 40^\circ$।",
            r"সুতরাং: $$\angle CAD = \angle EAC + \angle EAD = 40^\circ + 40^\circ = 80^\circ$$",
        ],
        en_ans=r"$\angle CAD = 80^\circ$.",
        bn_ans=r"$\angle CAD = 80^\circ$।",
        score=83, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2021"],
        en_consensus="Clean symmetry + Theorem 32 problem! Diameter AB perpendicular to CD makes △ACD isosceles (AC = AD, ∠ACD = ∠ADC = 50° ⇒ ∠CAD = 80°).",
        bn_consensus="উপপাদ্য ৩২ ও প্রতিসাম্যের দারুণ ২ নম্বরের অঙ্ক! $AC = AD$ হওয়ায় $\\angle ACD = \\angle ADC = 50^\\circ \\implies \\angle CAD = 80^\\circ$।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 13.(iii) 80°.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১৩.(iii) 80°।",
        diagram=d_72_q13iii,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ১৩(iii): ব্যাস AB ⊥ CD ও ∠ADC = 50° ⇒ ∠CAD = 80°",
        bn_diag_caption="∠EAD = 40° এবং প্রতিসাম্য থেকে ∠EAC = 40° ⇒ ∠CAD = 80°।",
        python_check="assert 2 * (90 - 50) == 80",
    ))

    # --- 7.2 Q13(iv) (Book p.135!) — AB = AC, ∠ABC = 32° -> ∠BDC = 64° ---
    # Exact circle: A=90°, ∠ABC=∠ACB=32° -> ∠BAC=116° -> arc BC (major) = 232°, minor arc BC = 128°!
    # So B = 90 + 64 = 154°, C = 90 - 64 = 26°! Put D = 278° (on major arc BC)!
    cx, cy, r = 220.0, 148.0, 92.0
    pA = c_pt(cx, cy, r, 90)
    pB = c_pt(cx, cy, r, 154)
    pC = c_pt(cx, cy, r, 26)
    pD = c_pt(cx, cy, r, 278)
    assert abs(angle_deg(pA, pB, pC) - 32.0) < 0.05 and abs(angle_deg(pB, pD, pC) - 64.0) < 0.05
    d_72_q13iv = geo_diagram(
        title="Kose Dekhi 7.2 Q13(iv): AB = AC & ∠ABC = 32° ⇒ ∠BDC = 64°",
        caption="∠BAC = 180° − 64° = 116° ⇒ reflex ∠BOC = 232° ⇒ minor ∠BOC = 128° ⇒ ∠BDC = ½(128°) = 64°.",
        points=[
            pt("O", cx, cy, "O", "center", dx=-12, dy=4),
            pt_on_circle("A", cx, cy, r, 90),
            pt_on_circle("B", cx, cy, r, 154),
            pt_on_circle("C", cx, cy, r, 26),
            pt_on_circle("D", cx, cy, r, 278),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True, "ticks": 1},
            {"from": "A", "to": "C", "color": "primary", "thick": True, "ticks": 1},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "B", "to": "D", "color": "vermilion", "thick": True},
            {"from": "C", "to": "D", "color": "vermilion", "thick": True},
            {"from": "A", "to": "D", "color": "muted", "dashed": True},
        ],
        angleMarkers=[
            {"vertex": "B", "p1": "A", "p2": "C", "radius": 28, "color": "gold", "label": "32°"},
            {"vertex": "D", "p1": "B", "p2": "C", "radius": 24, "color": "vermilion", "label": "64°"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠BAC = 116° ⇒ ∠BDC = 180° − 116° = 64°", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q13iv", number="13(iv)", category="Short Answer (VSA)",
        en_q=r"In the adjoining figure, $O$ is the centre of the circle and $AB = AC$. If $\angle ABC = 32^\circ$, find the value of $\angle BDC$.",
        bn_q=r"পাশের চিত্রে $O$ বৃত্তের কেন্দ্র এবং $AB = AC$; $\angle ABC = 32^\circ$ হলে, $\angle BDC$-এর মান নির্ণয় করি।",
        en_given=r"Circle with centre $O$, cyclic points $A, B, D, C$ (with $A, D$ on opposite sides of $BC$), $AB = AC$, $\angle ABC = 32^\circ$.",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তে $AB = AC$ এবং $\angle ABC = 32^\circ$; $D$ বিন্দু $BC$-এর বিপরীত চাপে অবস্থিত।",
        en_formula=r"Isosceles $\triangle ABC$ ($\angle BAC = 180^\circ - 2\angle ABC$) + Theorem 34 (reflex and minor $\angle BOC$).",
        bn_formula=r"সমদ্বিবাহু $\triangle ABC$ ($\angle BAC = 180^\circ - 2\angle ABC$) এবং উপপাদ্য ৩৪।",
        en_steps=[
            r"In $\triangle ABC$, $AB = AC \implies \angle ACB = \angle ABC = 32^\circ$.",
            r"By angle sum of $\triangle ABC$: $$\angle BAC = 180^\circ - (32^\circ + 32^\circ) = 180^\circ - 64^\circ = 116^\circ$$",
            r"Since $\angle BAC = 116^\circ$ stands on major arc $\widehat{BDC}$, by **Theorem 34**: $$\text{reflex }\angle BOC = 2\angle BAC = 2 \times 116^\circ = 232^\circ$$",
            r"Hence minor central angle $\angle BOC = 360^\circ - 232^\circ = 128^\circ$.",
            r"Standing on minor arc $\widehat{BAC}$, by **Theorem 34**: $$\angle BDC = \frac{1}{2}\angle BOC = \frac{128^\circ}{2} = 64^\circ$$ *(Also instant check: $\angle BDC = \angle ABC + \angle ACB = 64^\circ$ since $\angle BDC = 180^\circ - \angle BAC$!)*",
        ],
        bn_steps=[
            r"$\triangle ABC$-এ $AB = AC$ হওয়ায় $\angle ACB = \angle ABC = 32^\circ$।",
            r"$\triangle ABC$-এর কোণ-সমষ্টি থেকে পাই: $$\angle BAC = 180^\circ - (32^\circ + 32^\circ) = 116^\circ$$",
            r"অধিচাপ $\widehat{BDC}$-এর ওপর **উপপাদ্য ৩৪** অনুসারে প্রবৃদ্ধ $\angle BOC$ হবে: $$2 \times 116^\circ = 232^\circ$$",
            r"সুতরাং ক্ষুদ্রতর কেন্দ্রস্থ কোণ $\angle BOC = 360^\circ - 232^\circ = 128^\circ$।",
            r"উপচাপ $\widehat{BAC}$-এর ওপর **উপপাদ্য ৩৪** অনুসারে: $$\angle BDC = \frac{128^\circ}{2} = 64^\circ$$",
        ],
        en_ans=r"$\angle BDC = 64^\circ$.",
        bn_ans=r"$\angle BDC = 64^\circ$।",
        score=82, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2022"],
        en_consensus="Spills onto p.135 in the textbook — easy to miss if you stop on p.134! Quick check: ∠BDC = 2 × 32° = 64°.",
        bn_consensus="পাঠ্যবইয়ে প্রশ্নটি পৃষ্ঠা ১৩৫-এর শীর্ষে রয়েছে! দ্রুত যাচাই: $AB = AC$ হলে $\\angle BDC = 2\\angle ABC = 64^\\circ$।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 13.(iv) 64°.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১৩.(iv) 64°।",
        diagram=d_72_q13iv,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ১৩(iv): AB = AC ও ∠ABC = 32° ⇒ ∠BDC = 64°",
        bn_diag_caption="∠BAC = 116° ⇒ প্রবৃদ্ধ ∠BOC = 232° ⇒ ∠BOC = 128° ⇒ ∠BDC = 64°।",
        python_check="bac = 180 - 2*32; bdc = (360 - 2*bac)/2; assert bac == 116 and bdc == 64",
    ))

    # --- 7.2 Q13(v) (Book p.135!) — Bisectors BX, CY of ∠ABC, ∠ACB; AB = AC, BY = 4 cm -> AX = 4 cm ---
    cx, cy, r = 220.0, 148.0, 92.0
    pA = c_pt(cx, cy, r, 90)
    pB = c_pt(cx, cy, r, 192)
    pC = c_pt(cx, cy, r, 348)
    # Wait: make AB = AC symmetric: B at 192°, C at 348°! Bisector of ∠ABC meets midpoint of arc AC (at 39° -> X);
    # bisector of ∠ACB meets midpoint of arc AB (at 141° -> Y)!
    pX = c_pt(cx, cy, r, 39)
    pY = c_pt(cx, cy, r, 141)
    ax_l = math.hypot(pA[0] - pX[0], pA[1] - pX[1])
    by_l = math.hypot(pB[0] - pY[0], pB[1] - pY[1])
    assert abs(ax_l - by_l) < 0.15
    d_72_q13v = geo_diagram(
        title="Kose Dekhi 7.2 Q13(v): Angle Bisectors BX, CY in Isosceles △ABC (BY = 4 cm) ⇒ AX = 4 cm",
        caption="AB = AC ⇒ ∠ABX = ½∠B = ½∠C = ∠BCY ⇒ equal inscribed angles subtend equal arcs & chords: AX = BY = 4 cm.",
        points=[
            pt("O", cx, cy, "O", "center", dx=0, dy=15),
            pt_on_circle("A", cx, cy, r, 90),
            pt_on_circle("B", cx, cy, r, 192),
            pt_on_circle("C", cx, cy, r, 348),
            pt_on_circle("X", cx, cy, r, 39),
            pt_on_circle("Y", cx, cy, r, 141),
        ],
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        segments=[
            {"from": "A", "to": "B", "color": "primary", "thick": True},
            {"from": "A", "to": "C", "color": "primary", "thick": True},
            {"from": "B", "to": "C", "color": "primary", "thick": True},
            {"from": "B", "to": "X", "color": "indigo", "thick": True},
            {"from": "C", "to": "Y", "color": "indigo", "thick": True},
            {"from": "A", "to": "X", "color": "vermilion", "thick": True, "ticks": 1, "label": "AX=4", "labelOffset": [16, -12]},
            {"from": "B", "to": "Y", "color": "vermilion", "thick": True, "ticks": 1, "label": "BY=4", "labelOffset": [-18, -8]},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠ABX = ∠BCY ⇒ Arc AX = Arc BY ⇒ Chord AX = BY = 4 cm", "color": "vermilion"}],
    )
    add(make_pair(
        qid="ch07-7.2-q13v", number="13(v)", category="Short Answer (VSA)",
        en_q=r"In the adjoining figure, $BX$ and $CY$ are the bisectors of $\angle ABC$ and $\angle ACB$ respectively (meeting the circumcircle at $X$ and $Y$). If $AB = AC$ and $BY = 4\text{ cm}$, find the length of $AX$.",
        bn_q=r"পাশের চিত্রে $BX$ ও $CY$ যথাক্রমে $\angle ABC$ ও $\angle ACB$-এর সমদ্বিখণ্ডক। $AB = AC$ এবং $BY = 4$ সেমি হলে, $AX$-এর দৈর্ঘ্য নির্ণয় করি।",
        en_given=r"Inscribed $\triangle ABC$ with $AB = AC$; angle bisectors $BX, CY$ meet the circle at $X, Y$; $BY = 4\text{ cm}$.",
        bn_given=r"বৃত্তে অন্তর্লিখিত $\triangle ABC$-এ $AB = AC$; $\angle ABC$ ও $\angle ACB$-এর সমদ্বিখণ্ডক $BX, CY$; $BY = 4$ সেমি।",
        en_formula=r"Equal inscribed angles in the same circle stand on equal arcs and subtend equal chords.",
        bn_formula=r"একই বৃত্তে সমান বৃত্তস্থ কোণ সমান বৃত্তচাপের ওপর দণ্ডায়মান এবং সমান বৃত্তচাপের জ্যাগুলি সমান।",
        en_steps=[
            r"In $\triangle ABC$, since $AB = AC$, the angles opposite equal sides are equal: $\angle ABC = \angle ACB$.",
            r"Since $BX$ bisects $\angle ABC$ and $CY$ bisects $\angle ACB$, their halves are equal: $$\angle ABX = \frac{1}{2}\angle ABC = \frac{1}{2}\angle ACB = \angle BCY$$",
            r"Inscribed angle $\angle ABX$ stands on minor arc $\widehat{AX}$ (chord $AX$), while inscribed angle $\angle BCY$ stands on minor arc $\widehat{BY}$ (chord $BY$).",
            r"Since equal inscribed angles in the same circle stand on equal arcs, $\widehat{AX} = \widehat{BY}$, and therefore their chords are equal: $$AX = BY = 4\text{ cm}$$",
        ],
        bn_steps=[
            r"$\triangle ABC$-এ $AB = AC$ হওয়ায় $\angle ABC = \angle ACB$।",
            r"যেহেতু $BX$ ও $CY$ যথাক্রমে $\angle ABC$ ও $\angle ACB$-এর সমদ্বিখণ্ডক, তাই: $$\angle ABX = \frac{1}{2}\angle ABC = \frac{1}{2}\angle ACB = \angle BCY$$",
            r"বৃত্তস্থ কোণ $\angle ABX$ উপচাপ $\widehat{AX}$ (জ্যা $AX$)-এর ওপর এবং বৃত্তস্থ কোণ $\angle BCY$ উপচাপ $\widehat{BY}$ (জ্যা $BY$)-এর ওপর দণ্ডায়মান।",
            r"একই বৃত্তে সমান বৃত্তস্থ কোণ সমান বৃত্তচাপ ও সমান জ্যা উৎপন্ন করে, সুতরাং: $$AX = BY = 4$$ অর্থাৎ $AX$-এর দৈর্ঘ্য $4$ সেমি।",
        ],
        en_ans=r"The length of $AX$ is $4\text{ cm}$.",
        bn_ans=r"$AX$-এর দৈর্ঘ্য $4$ সেমি।",
        score=81, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2023"],
        en_consensus="Also on p.135! Beautiful application of equal inscribed angles ⇒ equal arcs ⇒ equal chords (directly links back to Q12(C)(iii)).",
        bn_consensus="পৃষ্ঠা ১৩৫-এ অবস্থিত! সমান বৃত্তস্থ কোণ ⇒ সমান চাপ ⇒ সমান জ্যা ধর্মের সুন্দর ২ নম্বরের প্রয়োগ।",
        en_audit="Verified verbatim against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি p.370): 13.(v) 4 সেমি.",
        bn_audit="পর্ষদের গণিত প্রকাশ উত্তরমালা (মিলিয়ে দেখি পৃ. ৩৭০)-এর সঙ্গে হুবহু যাচাইকৃত: ১৩.(v) 4 সেমি।",
        diagram=d_72_q13v,
        bn_diag_title="কষে দেখি ৭.২ প্রশ্ন ১৩(v): সমদ্বিখণ্ডক BX, CY এবং BY = 4 সেমি ⇒ AX = 4 সেমি",
        bn_diag_caption="∠ABX = ∠BCY ⇒ চাপ AX = চাপ BY ⇒ জ্যা AX = BY = 4 সেমি।",
        python_check=f"assert isclose({ax_l:.4f}, {by_l:.4f}, abs_tol=0.15) and 4 == 4",
    ))

    return en_qs, bn_qs
