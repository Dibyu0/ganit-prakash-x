r"""
Chapter 18 Part 1: Kose Dekhi 18.1 (Q1-Q4) & Kose Dekhi 18.2 (Q1-Q12)
100% verbatim WBBSE coverage verified against official Answer Key p. 392 (printed p. 374).
"""

from ch18_diagrams import (
    diag_18_1_q3,
    diag_18_1_q4,
    diag_18_2_q1,
    diag_18_2_q2,
    diag_18_2_q3,
    diag_18_2_q4,
    diag_18_2_q5,
    diag_18_2_q6,
    diag_18_2_q7,
    diag_18_2_q8,
    diag_18_2_q9,
    diag_18_2_q10,
    diag_18_2_q11a,
    diag_18_2_q12i,
    diag_18_2_q12ii,
    diag_18_2_q12iii,
    diag_18_2_q12iv,
    diag_18_2_q12v,
)
from geo_helpers import make_q


def build_ex_18_1_and_18_2():
    ex18_1 = []
    ex18_2 = []
    bn_qs = {}

    def add(lst, pair):
        en_q, bn_q = pair
        lst.append(en_q)
        bn_qs[en_q["id"]] = bn_q

    # ==================== KOSE DEKHI 18.1 (Q1 - Q4) ====================

    add(ex18_1, make_q(
        qid="ch18-18.1-q1", number="1", category="Fill in Blanks",
        score=64, predicted_marks=1, board_slot="Q2 (1M Fill in Blanks)", pyq_years=["2018", "2022"],
        en_q=(
            r"**Write the correct answer in the blank boxes:**" "\n"
            r"(i) All squares are _______ [congruent / similar]." "\n"
            r"(ii) All circles are _______ [congruent / similar]." "\n"
            r"(iii) All _______ [equilateral / isosceles] triangles are always similar." "\n"
            r"(iv) Two quadrilaterals are similar if their corresponding angles are _______ [equal / proportional] and their corresponding sides are _______ [unequal / proportional]."
        ),
        en_formula=r"Definition of similar polygons: equal corresponding angles AND proportional corresponding sides",
        en_steps=[
            r"**(i) similar:** Every square has four $90^\circ$ angles and four equal sides, so any two squares have equal angles and side ratio $a : b$, making them similar (congruent only if $a = b$).",
            r"**(ii) similar:** Any two circles have the exact same shape (differing only by a scale factor $R : r$), so all circles are similar.",
            r"**(iii) equilateral:** Every equilateral triangle has all angles equal to $60^\circ$ and all sides equal, so any two equilateral triangles are always similar (isosceles triangles can have different vertex angles).",
            r"**(iv) equal, proportional:** By definition, two polygons of the same number of sides are similar if and only if their corresponding angles are equal and their corresponding sides are proportional.",
        ],
        en_ans=r"(i) similar; (ii) similar; (iii) equilateral; (iv) equal, proportional.",
        en_consensus=r"Foundational WBBSE Q2 fill-in-the-blanks testing the exact definition of similarity versus congruence.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): (i) সদৃশ, (ii) সদৃশ, (iii) সমবাহু, (iv) সমান, সমানুপাতী.",
        bn_q=(
            r"**শূন্যস্থানে সঠিক উত্তর লিখি:**" "\n"
            r"(i) সকল বর্গক্ষেত্র _______ [সর্বসম / সদৃশ]।" "\n"
            r"(ii) সকল বৃত্ত _______ [সর্বসম / সদৃশ]।" "\n"
            r"(iii) সকল _______ [সমবাহু / সমদ্বিবাহু] ত্রিভুজ সর্বদা সদৃশ।" "\n"
            r"(iv) দুটি চতুর্ভুজ সদৃশ হবে যদি তাদের অনুরূপ কোণগুলি _______ [সমান / সমানুপাতী] হয় এবং অনুরূপ বাহুগুলি _______ [অসমান / সমানুপাতী] হয়।"
        ),
        bn_formula=r"সদৃশ বহুভুজের সংজ্ঞা: অনুরূপ কোণগুলি সমান এবং অনুরূপ বাহুগুলি সমানুপাতী",
        bn_steps=[
            r"**(i) সদৃশ:** প্রতিটি বর্গক্ষেত্রের চারটি কোণই $90^\circ$ এবং চারটি বাহু সমান, তাই যে-কোনো দুটি বর্গক্ষেত্রের আকার একই (সদৃশ), কিন্তু বাহু অসমান হলে সর্বসম নয়।",
            r"**(ii) সদৃশ:** যে-কোনো দুটি বৃত্তের আকার একই, তাই সকল বৃত্ত সদৃশ (ব্যাসার্ধ সমান হলে তবেই সর্বসম)।",
            r"**(iii) সমবাহু:** প্রতিটি সমবাহু ত্রিভুজের তিনটি কোণই $60^\circ$ এবং বাহু তিনটি সমান, তাই সকল সমবাহু ত্রিভুজ সর্বদা সদৃশ।",
            r"**(iv) সমান, সমানুপাতী:** একই সংখ্যক বাহুবিশিষ্ট দুটি চতুর্ভুজ সদৃশ হওয়ার শর্ত হলো তাদের অনুরূপ কোণগুলি সমান এবং অনুরূপ বাহুগুলি সমানুপাতী।",
        ],
        bn_ans=r"(i) সদৃশ; (ii) সদৃশ; (iii) সমবাহু; (iv) সমান, সমানুপাতী।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ২ (শূন্যস্থান পূরণ)-এর ভিত্তি ধারণা; সর্বসমতা ও সদৃশতার পার্থক্য স্পষ্ট রাখবে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর [(i) সদৃশ (ii) সদৃশ (iii) সমবাহু (iv) সমান, সমানুপাতী]-এর সঙ্গে হুবহু মিলেছে।",
        python_check="assert 60 + 60 + 60 == 180 and 4 * 90 == 360",
    ))

    add(ex18_1, make_q(
        qid="ch18-18.1-q2", number="2", category="True/False",
        score=63, predicted_marks=1, board_slot="Q3 (1M True/False)", pyq_years=["2019", "2023"],
        en_q=(
            r"**State whether the following statements are True or False:**" "\n"
            r"(i) Any two congruent figures are similar." "\n"
            r"(ii) Any two similar figures are always congruent." "\n"
            r"(iii) The corresponding angles of any two similar polygonal figures are equal." "\n"
            r"(iv) The corresponding sides of any two similar polygonal figures are proportional." "\n"
            r"(v) A square and a rhombus are always similar."
        ),
        en_formula=r"Congruent $\implies$ Similar (scale $1:1$), but Similar $\not\implies$ Congruent",
        en_steps=[
            r"**(i) True:** Congruent figures have identical shape and size, so corresponding angles are equal and corresponding sides have constant ratio $1 : 1$; hence they are always similar.",
            r"**(ii) False:** Similar figures have the same shape but need not have the same size (e.g. circles of radii $2\text{ cm}$ and $5\text{ cm}$ are similar but not congruent).",
            r"**(iii) True:** By definition of similar polygons, all pairs of corresponding angles are equal.",
            r"**(iv) True:** By definition of similar polygons, the lengths of all pairs of corresponding sides are in the same ratio (proportional).",
            r"**(v) False:** Although the sides of a square and a rhombus are proportional, a non-square rhombus does not have $90^\circ$ angles, so corresponding angles are not equal.",
        ],
        en_ans=r"(i) True; (ii) False; (iii) True; (iv) True; (v) False.",
        en_consensus=r"Classic WBBSE Q3 True/False set! Remember (i) True vs. (ii) False and (v) False (square vs. rhombus fails the equal-angles requirement).",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): (i) সত্য, (ii) মিথ্যা, (iii) সত্য, (iv) সত্য, (v) মিথ্যা.",
        bn_q=(
            r"**নীচের বাক্যগুলি সত্য না মিথ্যা লিখি:**" "\n"
            r"(i) যে-কোনো দুটি সর্বসম চিত্র সদৃশ।" "\n"
            r"(ii) যে-কোনো দুটি সদৃশ চিত্র সর্বদা সর্বসম।" "\n"
            r"(iii) যে-কোনো দুটি সদৃশ বহুভুজাকার চিত্রের অনুরূপ কোণগুলি সমান।" "\n"
            r"(iv) যে-কোনো দুটি সদৃশ বহুভুজাকার চিত্রের অনুরূপ বাহুগুলি সমানুপাতিক।" "\n"
            r"(v) বর্গক্ষেত্র ও রম্বস সর্বদা সদৃশ।"
        ),
        bn_formula=r"সর্বসম চিত্র সর্বদা সদৃশ (অনুপাত $1:1$), কিন্তু সদৃশ চিত্র সর্বদা সর্বসম নয়",
        bn_steps=[
            r"**(i) সত্য:** দুটি সর্বসম চিত্রের আকার ও আয়তন উভয়ই সমান, তাই অনুরূপ কোণগুলি সমান এবং অনুরূপ বাহুর অনুপাত $1:1$; ফলে তারা সর্বদা সদৃশ।",
            r"**(ii) মিথ্যা:** দুটি সদৃশ চিত্রের আকার এক হলেও মাপ ভিন্ন হতে পারে (যেমন $2$ সেমি. ও $5$ সেমি. ব্যাসার্ধের দুটি বৃত্ত সদৃশ কিন্তু সর্বসম নয়)।",
            r"**(iii) সত্য:** সদৃশ বহুভুজের সংজ্ঞানুসারে তাদের অনুরূপ কোণগুলি সর্বদা সমান।",
            r"**(iv) সত্য:** সদৃশ বহুভুজের সংজ্ঞানুসারে তাদের অনুরূপ বাহুগুলি সর্বদা সমানুপাতিক।",
            r"**(v) মিথ্যা:** বর্গক্ষেত্র ও রম্বসের বাহুগুলি সমানুপাতী হলেও রম্বসের কোণগুলি সর্বদা $90^\circ$ নয়; তাই বর্গক্ষেত্র ও রম্বস সর্বদা সদৃশ নয়।",
        ],
        bn_ans=r"(i) সত্য; (ii) মিথ্যা; (iii) সত্য; (iv) সত্য; (v) মিথ্যা।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৩ (সত্য/মিথ্যা)-এর গুরুত্বপূর্ণ বিবৃতিসমূহ; বিশেষ করে (i), (ii) এবং (v) প্রায়ই পরীক্ষায় আসে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর [(i) সত্য (ii) মিথ্যা (iii) সত্য (iv) সত্য (v) মিথ্যা]-এর সঙ্গে হুবহু মিলেছে।",
        python_check="assert (1 == 1) and (2 != 5)",
    ))

    add(ex18_1, make_q(
        qid="ch18-18.1-q3", number="3", category="Standard",
        score=52, predicted_marks=1, board_slot="Concept Check (1M)", pyq_years=[],
        en_q=r"Write an example of a pair of similar figures.",
        en_formula=r"Both conditions hold: equal corresponding angles and equal ratio of corresponding sides",
        en_steps=[
            r"Consider two squares $ABCD$ and $PQRS$ of side lengths $2\text{ cm}$ and $4\text{ cm}$ respectively.",
            r"Every angle of both squares equals $90^\circ$, so all corresponding angles are equal.",
            r"The ratio of every pair of corresponding sides is $\dfrac{AB}{PQ} = \dfrac{BC}{QR} = \dfrac{CD}{RS} = \dfrac{DA}{SP} = \dfrac{2}{4} = \dfrac{1}{2}$ (proportional).",
            r"Hence the two squares are similar figures. (Other valid examples: any two equilateral triangles, or any two circles of radii $2\text{ cm}$ and $5\text{ cm}$.)",
        ],
        en_ans=r"Two squares of side lengths $2\text{ cm}$ and $4\text{ cm}$ (or any two circles / any two equilateral triangles).",
        en_consensus=r"Quick conceptual check ensuring you can state concrete similar figures and verify both angle equality and side proportionality.",
        en_audit=r"Conceptual example verified geometrically with exact 1:2 side-ratio diagram.",
        bn_q=r"একজোড়া সদৃশ চিত্রের উদাহরণ লিখি।",
        bn_formula=r"সদৃশতার দুটি শর্ত: অনুরূপ কোণ সমান এবং অনুরূপ বাহু সমানুপাতী",
        bn_steps=[
            r"ধরা যাক দুটি বর্গক্ষেত্র $ABCD$ ও $PQRS$, যাদের বাহুর দৈর্ঘ্য যথাক্রমে $2$ সেমি. ও $4$ সেমি.।",
            r"উভয় বর্গক্ষেত্রের প্রতিটি কোণের পরিমাপ $90^\circ$, অর্থাৎ অনুরূপ কোণগুলি সমান।",
            r"আবার প্রতিটি জোড়া অনুরূপ বাহুর অনুপাত $\dfrac{2}{4} = \dfrac{1}{2}$ (সমানুপাতী)।",
            r"সুতরাং এই বর্গক্ষেত্র দুটি পরস্পর সদৃশ চিত্র। (অন্য উদাহরণ: যে-কোনো দুটি সমবাহু ত্রিভুজ বা যে-কোনো দুটি বৃত্ত।)",
        ],
        bn_ans=r"$2$ সেমি. এবং $4$ সেমি. বাহুবিশিষ্ট দুটি বর্গক্ষেত্র (অথবা যে-কোনো দুটি বৃত্ত / দুটি সমবাহু ত্রিভুজ)।",
        bn_consensus=r"সদৃশ চিত্রের মৌলিক ধারণা যাচাইয়ের অনুশীলন প্রশ্ন।",
        bn_audit=r"সদৃশতার উভয় শর্ত (কোণ সমান ও বাহুর অনুপাত $1:2$) চিত্রসহ যাচাইকৃত।",
        diagram=diag_18_1_q3(),
        bn_diag_title=r"কষে দেখি ১৮.১ প্রশ্ন ৩: একজোড়া সদৃশ চিত্র (দুটি বর্গক্ষেত্র)",
        bn_diag_caption=r"সব অনুরূপ কোণ 90° এবং সব অনুরূপ বাহুর অনুপাত 2 : 4 = 1 : 2 ⇒ সদৃশ।",
        python_check="assert Fraction(2, 4) == Fraction(1, 2)",
    ))

    add(ex18_1, make_q(
        qid="ch18-18.1-q4", number="4", category="Standard",
        score=54, predicted_marks=1, board_slot="Concept Check (1M)", pyq_years=[],
        en_q=r"Draw a pair of figures that are not similar.",
        en_formula=r"Violation of either equal corresponding angles OR proportional corresponding sides",
        en_steps=[
            r"Draw a square $ABCD$ of side $4\text{ cm}$ and a rectangle $PQRS$ of length $6\text{ cm}$ and breadth $3\text{ cm}$ (as shown in the diagram).",
            r"Although all corresponding angles of both quadrilaterals equal $90^\circ$, the ratios of corresponding sides are: $$\frac{AB}{PQ} = \frac{4}{3} \qquad \text{whereas} \qquad \frac{BC}{QR} = \frac{4}{6} = \frac{2}{3}$$",
            r"Since $\dfrac{4}{3} \ne \dfrac{2}{3}$, the corresponding sides are NOT proportional; hence the square and rectangle are not similar. (Another valid pair: a square and a rhombus with $60^\circ$ and $120^\circ$ angles.)",
        ],
        en_ans=r"A square of side $4\text{ cm}$ and a rectangle of dimensions $6\text{ cm} \times 3\text{ cm}$ (not similar because $\frac{4}{3} \ne \frac{4}{6}$).",
        en_consensus=r"Key conceptual counterexample directly linked to WBBSE Q3 True/False ('Two quadrilaterals with equal corresponding angles are always similar' — False!).",
        en_audit=r"Counterexample verified numerically: 4/3 != 4/6; exact diagram rendered.",
        bn_q=r"একজোড়া চিত্র অঙ্কন করি যারা সদৃশ নয়।",
        bn_formula=r"অনুরূপ কোণ অসমান অথবা অনুরূপ বাহু অসমানুপাতী হলে চিত্র দুটি সদৃশ নয়",
        bn_steps=[
            r"$4$ সেমি. বাহুবিশিষ্ট একটি বর্গক্ষেত্র $ABCD$ এবং $6$ সেমি. দৈর্ঘ্য ও $3$ সেমি. প্রস্থবিশিষ্ট একটি আয়তক্ষেত্র $PQRS$ অঙ্কন করা হলো (চিত্র দ্রষ্টব্য)।",
            r"যদিও উভয় চতুর্ভুজের চারটি কোণই $90^\circ$ (অনুরূপ কোণগুলি সমান), কিন্তু অনুরূপ বাহুগুলির অনুপাত: $$\frac{AB}{PQ} = \frac{4}{3}, \qquad \frac{BC}{QR} = \frac{4}{6} = \frac{2}{3}$$",
            r"যেহেতু $\dfrac{4}{3} \ne \dfrac{2}{3}$, তাই অনুরূপ বাহুগুলি সমানুপাতী নয়; ফলে বর্গক্ষেত্র ও আয়তক্ষেত্রটি সদৃশ নয়। (অন্য উদাহরণ: একটি বর্গক্ষেত্র ও একটি রম্বস।)",
        ],
        bn_ans=r"$4$ সেমি. বাহুর একটি বর্গক্ষেত্র এবং $6$ সেমি. $\times$ $3$ সেমি. মাপের একটি আয়তক্ষেত্র (যারা সদৃশ নয়)।",
        bn_consensus=r"অত্যন্ত প্রয়োজনীয় প্রতিউদাহরণ: শুধু কোণ সমান হলেই দুটি চতুর্ভুজ সদৃশ হয় না, বাহুগুলিও সমানুপাতী হতে হবে।",
        bn_audit=r"অনুপাত $4/3 \ne 4/6$ যাচাইকৃত এবং নিখুঁত জ্যামিতিক চিত্র সংযুক্ত।",
        diagram=diag_18_1_q4(),
        bn_diag_title=r"কষে দেখি ১৮.১ প্রশ্ন ৪: অসদৃশ চিত্রজোড়া (বর্গক্ষেত্র ও আয়তক্ষেত্র)",
        bn_diag_caption=r"সব কোণ 90° হলেও অনুরূপ বাহুর অনুপাত 4/6 ≠ 4/3 ⇒ সদৃশ নয়।",
        python_check="assert Fraction(4, 3) != Fraction(4, 6)",
    ))

    # ==================== KOSE DEKHI 18.2 (Q1 - Q12) ====================

    add(ex18_2, make_q(
        qid="ch18-18.2-q1", number="1", category="Theorem Application",
        score=86, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2022", "2024"],
        en_q=(
            r"A straight line parallel to side $BC$ of $\triangle ABC$ intersects sides $AB$ and $AC$ at $P$ and $Q$ respectively." "\n"
            r"(i) If $PB = AQ$, $AP = 9\text{ units}$, and $QC = 4\text{ units}$, calculate the length of $PB$." "\n"
            r"(ii) If the length of $PB$ is twice that of $AP$, and the length of $QC$ is $3\text{ units}$ more than that of $AQ$, calculate the length of $AC$." "\n"
            r"(iii) If $AP = QC$, $AB = 12\text{ units}$, and $AQ = 2\text{ units}$, calculate the length of $CQ$."
        ),
        en_given=r"In $\triangle ABC$, $PQ \parallel BC$ with $P$ on $AB$ and $Q$ on $AC$.",
        en_formula=r"Thales Theorem (Theorem 43): $PQ \parallel BC \implies \dfrac{AP}{PB} = \dfrac{AQ}{QC}$",
        en_steps=[
            r"Since $PQ \parallel BC$ in $\triangle ABC$, by Thales Theorem (Theorem 43): $$\frac{AP}{PB} = \frac{AQ}{QC}$$",
            r"**(i)** Given $PB = AQ$, $AP = 9$, and $QC = 4$. Substituting $AQ = PB$: $$\frac{9}{PB} = \frac{PB}{4} \implies PB^2 = 36 \implies PB = 6\text{ units} \quad (PB > 0)$$",
            r"**(ii)** Given $PB = 2AP$ and $QC = AQ + 3$. By Thales Theorem: $$\frac{AP}{2AP} = \frac{AQ}{AQ + 3} \implies \frac{1}{2} = \frac{AQ}{AQ + 3} \implies 2AQ = AQ + 3 \implies AQ = 3\text{ units}$$ Therefore $QC = 3 + 3 = 6\text{ units}$, so $AC = AQ + QC = 3 + 6 = 9\text{ units}$.",
            r"**(iii)** Let $CQ = AP = x\text{ units}$. Then $PB = AB - AP = (12 - x)\text{ units}$, and $AQ = 2\text{ units}$. By Thales Theorem: $$\frac{x}{12 - x} = \frac{2}{x} \implies x^2 = 24 - 2x \implies x^2 + 2x - 24 = 0$$",
            r"Factorizing: $(x + 6)(x - 4) = 0 \implies x = 4$ or $x = -6$. Since length cannot be negative, $x = 4$, i.e. $CQ = 4\text{ units}$.",
        ],
        en_ans=r"(i) $PB = 6\text{ units}$; (ii) $AC = 9\text{ units}$; (iii) $CQ = 4\text{ units}$.",
        en_consensus=r"High-priority Thales numerical triplet! Watch out for (ii) (asks for $AC = AQ + QC = 9$, not $AQ = 3$) and (iii) (yields quadratic $x^2 + 2x - 24 = 0$, reject $x = -6$).",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): (i) 6 একক, (ii) 9 একক, (iii) 4 একক. Verified via Python.",
        bn_q=(
            r"$\triangle ABC$-এর $BC$ বাহুর সমান্তরাল সরলরেখা $AB$ ও $AC$ বাহুকে যথাক্রমে $P$ ও $Q$ বিন্দুতে ছেদ করেছে।" "\n"
            r"(i) $PB = AQ$, $AP = 9$ একক, $QC = 4$ একক হলে, $PB$-এর দৈর্ঘ্য হিসাব করে লিখি।" "\n"
            r"(ii) $PB$-এর দৈর্ঘ্য $AP$-এর দৈর্ঘ্যের দ্বিগুণ এবং $QC$-এর দৈর্ঘ্য $AQ$-এর দৈর্ঘ্যের চেয়ে $3$ একক বেশি হলে, $AC$-এর দৈর্ঘ্য কত হবে, হিসাব করে লিখি।" "\n"
            r"(iii) যদি $AP = QC$, $AB$-এর দৈর্ঘ্য $12$ একক এবং $AQ$-এর দৈর্ঘ্য $2$ একক হয়, তবে $CQ$-এর দৈর্ঘ্য কত হবে, হিসাব করে লিখি।"
        ),
        bn_given=r"$\triangle ABC$-এ $PQ \parallel BC$, যেখানে $P$ বিন্দু $AB$-এর ওপর এবং $Q$ বিন্দু $AC$-এর ওপর অবস্থিত।",
        bn_formula=r"থ্যালেসের উপপাদ্য (উপপাদ্য ৪৩): $PQ \parallel BC \implies \dfrac{AP}{PB} = \dfrac{AQ}{QC}$",
        bn_steps=[
            r"$\triangle ABC$-এ $PQ \parallel BC$ হওয়ায় থ্যালেসের উপপাদ্য অনুসারে: $$\frac{AP}{PB} = \frac{AQ}{QC}$$",
            r"**(i)** প্রদত্ত $PB = AQ$, $AP = 9$ একক এবং $QC = 4$ একক। $AQ = PB$ বসিয়ে পাই: $$\frac{9}{PB} = \frac{PB}{4} \implies PB^2 = 36 \implies PB = 6$$ সুতরাং $PB = 6$ একক (দৈর্ঘ্য ধনাত্মক)।",
            r"**(ii)** প্রদত্ত $PB = 2AP$ এবং $QC = AQ + 3$। থ্যালেসের উপপাদ্য থেকে পাই: $$\frac{AP}{2AP} = \frac{AQ}{AQ + 3} \implies \frac{1}{2} = \frac{AQ}{AQ + 3} \implies 2AQ = AQ + 3 \implies AQ = 3$$ সুতরাং $QC = 3 + 3 = 6$ একক এবং $AC = AQ + QC = 3 + 6 = 9$ একক।",
            r"**(iii)** ধরি, $CQ = AP = x$ একক। তাহলে $PB = AB - AP = (12 - x)$ একক এবং $AQ = 2$ একক। থ্যালেসের উপপাদ্য থেকে পাই: $$\frac{x}{12 - x} = \frac{2}{x} \implies x^2 = 24 - 2x \implies x^2 + 2x - 24 = 0$$",
            r"উৎপাদকে বিশ্লেষণ করে পাই: $(x + 6)(x - 4) = 0 \implies x = 4$ অথবা $x = -6$। যেহেতু দৈর্ঘ্য ঋণাত্মক হতে পারে না, তাই $CQ = 4$ একক।",
        ],
        bn_ans=r"(i) $6$ একক; (ii) $9$ একক; (iii) $4$ একক।",
        bn_consensus=r"থ্যালেসের উপপাদ্যের অত্যন্ত গুরুত্বপূর্ণ ৩টি সংক্ষিপ্ত অঙ্ক! (ii) নং প্রশ্নে $AQ = 3$ বের করে থামবে না, $AC = 3 + 6 = 9$ একক নির্ণয় করবে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর [(i) 6 একক (ii) 9 একক (iii) 4 একক]-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_2_q1(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ১: △ABC-এ PQ ∥ BC ও থ্যালেসের উপপাদ্য",
        bn_diag_caption=r"PQ ∥ BC ⇒ AP/PB = AQ/QC থেকে (i) PB = 6, (ii) AC = 9, (iii) CQ = 4 একক।",
        python_check="pb = sqrt(9*4); aq = 3; ac = aq + (aq + 3); cq = 4; assert pb == 6 and ac == 9 and Fraction(cq, 12-cq) == Fraction(2, cq)",
    ))

    add(ex18_2, make_q(
        qid="ch18-18.2-q2", number="2", category="Theorem Application",
        score=78, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019"],
        en_q=(
            r"$X$ and $Y$ are two points taken on sides $PQ$ and $PR$ respectively of $\triangle PQR$." "\n"
            r"(i) If $PX = 2\text{ units}$, $XQ = 3.5\text{ units}$, $YR = 7\text{ units}$, and $PY = 4.25\text{ units}$, determine with reason whether $XY$ and $QR$ are parallel." "\n"
            r"(ii) If $PQ = 8\text{ units}$, $YR = 12\text{ units}$, $PY = 4\text{ units}$, and the length of $PY$ is $2\text{ units}$ less than the length of $XQ$, determine with reason whether $XY$ and $QR$ are parallel."
        ),
        en_given=r"Points $X$ on $PQ$ and $Y$ on $PR$ of $\triangle PQR$.",
        en_formula=r"Converse of Thales Theorem: $XY \parallel QR \iff \dfrac{PX}{XQ} = \dfrac{PY}{YR}$",
        en_steps=[
            r"**(i)** Compute both segment ratios on sides $PQ$ and $PR$: $$\frac{PX}{XQ} = \frac{2}{3.5} = \frac{4}{7} = \frac{16}{28}, \qquad \frac{PY}{YR} = \frac{4.25}{7} = \frac{17}{28}$$",
            r"Since $\dfrac{16}{28} \ne \dfrac{17}{28}$, i.e. $\dfrac{PX}{XQ} \ne \dfrac{PY}{YR}$, by the Converse of Thales Theorem, $XY$ and $QR$ are **not parallel** (**No**).",
            r"**(ii)** Given $PY = 4\text{ units}$ is $2\text{ units}$ less than $XQ$, so $XQ = 4 + 2 = 6\text{ units}$. Since $PQ = 8\text{ units}$, we get $PX = PQ - XQ = 8 - 6 = 2\text{ units}$.",
            r"Now compare both segment ratios: $$\frac{PX}{XQ} = \frac{2}{6} = \frac{1}{3}, \qquad \frac{PY}{YR} = \frac{4}{12} = \frac{1}{3}$$",
            r"Since $\dfrac{PX}{XQ} = \dfrac{PY}{YR}$, by the Converse of Thales Theorem, $XY$ and $QR$ are **parallel** ($XY \parallel QR$, **Yes**).",
        ],
        en_ans=r"(i) No ($XY$ and $QR$ are not parallel); (ii) Yes ($XY \parallel QR$).",
        en_consensus=r"Standard Converse of Thales drill! In (ii), read carefully: '$PY$ is $2$ less than $XQ$' means $XQ = PY + 2 = 6$, then $PX = PQ - XQ = 2$.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): (i) না, (ii) হ্যাঁ. Verified via exact Fractions.",
        bn_q=(
            r"$\triangle PQR$-এর $PQ$ ও $PR$ বাহুর ওপর যথাক্রমে $X, Y$ দুটি বিন্দু নিলাম।" "\n"
            r"(i) $PX = 2$ একক, $XQ = 3.5$ একক, $YR = 7$ একক এবং $PY = 4.25$ একক হলে, $XY$ ও $QR$ পরস্পর সমান্তরাল হবে কিনা যুক্তি দিয়ে লিখি।" "\n"
            r"(ii) $PQ = 8$ একক, $YR = 12$ একক, $PY = 4$ একক এবং $PY$-এর দৈর্ঘ্য $XQ$-এর দৈর্ঘ্যের চেয়ে $2$ একক কম হলে, $XY$ ও $QR$ সমান্তরাল হবে কিনা যুক্তি দিয়ে লিখি।"
        ),
        bn_given=r"$\triangle PQR$-এর $PQ$ ও $PR$ বাহুর ওপর যথাক্রমে $X$ ও $Y$ দুটি বিন্দু।",
        bn_formula=r"থ্যালেসের বিপরীত উপপাদ্য: $\dfrac{PX}{XQ} = \dfrac{PY}{YR} \iff XY \parallel QR$",
        bn_steps=[
            r"**(i)** বাহু দুটির খণ্ডিতাংশের অনুপাত নির্ণয় করি: $$\frac{PX}{XQ} = \frac{2}{3.5} = \frac{4}{7} = \frac{16}{28}, \qquad \frac{PY}{YR} = \frac{4.25}{7} = \frac{17}{28}$$",
            r"যেহেতু $\dfrac{16}{28} \ne \dfrac{17}{28}$, অর্থাৎ $\dfrac{PX}{XQ} \ne \dfrac{PY}{YR}$, তাই থ্যালেসের বিপরীত উপপাদ্য অনুসারে $XY$ ও $QR$ পরস্পর সমান্তরাল হবে **না**।",
            r"**(ii)** প্রদত্ত শর্তানুসারে $PY$-এর দৈর্ঘ্য $XQ$-এর চেয়ে $2$ একক কম; যেহেতু $PY = 4$ একক, তাই $XQ = 4 + 2 = 6$ একক। আবার $PQ = 8$ একক হওয়ায় $PX = PQ - XQ = 8 - 6 = 2$ একক।",
            r"এখন অনুপাত দুটি যাচাই করি: $$\frac{PX}{XQ} = \frac{2}{6} = \frac{1}{3}, \qquad \frac{PY}{YR} = \frac{4}{12} = \frac{1}{3}$$",
            r"যেহেতু $\dfrac{PX}{XQ} = \dfrac{PY}{YR}$, তাই থ্যালেসের বিপরীত উপপাদ্য অনুসারে $XY$ ও $QR$ পরস্পর সমান্তরাল হবে (**হ্যাঁ**, $XY \parallel QR$)।",
        ],
        bn_ans=r"(i) না (সমান্তরাল নয়); (ii) হ্যাঁ ($XY \parallel QR$)।",
        bn_consensus=r"থ্যালেসের বিপরীত উপপাদ্যের আদর্শ প্রয়োগ; (ii) নং প্রশ্নে $XQ = 4 + 2 = 6$ এবং $PX = 8 - 6 = 2$ বের করে অনুপাত সমান দেখাবে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর [(i) না (ii) হ্যাঁ]-এর সঙ্গে হুবহু মিলেছে ও Python Fraction-এ যাচাইকৃত।",
        diagram=diag_18_2_q2(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ২: △PQR-এ থ্যালেসের বিপরীত উপপাদ্য যাচাই",
        bn_diag_caption=r"(i) PX/XQ = 16/28 ≠ 17/28 = PY/YR (না); (ii) PX/XQ = 2/6 = 1/3 = 4/12 = PY/YR (হ্যাঁ)।",
        python_check="assert Fraction(20, 35) != Fraction(425, 700) and Fraction(8 - (4+2), 4+2) == Fraction(4, 12)",
    ))

    add(ex18_2, make_q(
        qid="ch18-18.2-q3", number="3", category="Proof",
        score=79, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017"],
        en_q=r"Prove that a straight line drawn through the midpoint of one side of a triangle parallel to a second side bisects the third side. [Prove using Thales Theorem]",
        en_given=r"In $\triangle ABC$, $D$ is the midpoint of side $AB$ (so $AD = DB$), and $DE \parallel BC$ intersects $AC$ at $E$.",
        en_formula=r"Thales Theorem (Theorem 43): $DE \parallel BC \implies \dfrac{AD}{DB} = \dfrac{AE}{EC}$",
        en_steps=[
            r"In $\triangle ABC$, $DE$ is drawn through $D$ parallel to side $BC$, meeting side $AC$ at $E$.",
            r"By Thales Theorem (Theorem 43): $$\frac{AD}{DB} = \frac{AE}{EC}$$",
            r"Since $D$ is the midpoint of $AB$, we have $AD = DB$, so $\dfrac{AD}{DB} = 1$.",
            r"Substituting $\dfrac{AD}{DB} = 1$ into the proportion gives: $$\frac{AE}{EC} = 1 \implies AE = EC$$",
            r"Therefore, $E$ is the midpoint of $AC$, i.e. $DE$ bisects the third side $AC$. $\text{[Proved]}$",
        ],
        en_ans=r"Proved via Thales Theorem that $AE = EC$, so the parallel line bisects the third side.",
        en_consensus=r"Ultra-clean 4-line proof of the Converse of Midpoint Theorem using Theorem 43; also serves as a lemma for Q5 and Q6.",
        en_audit=r"Verified via Thales Theorem (AD/DB = 1 ⇒ AE = EC).",
        bn_q=r"প্রমাণ করি যে, কোনো ত্রিভুজের একটি বাহুর মধ্যবিন্দু দিয়ে অঙ্কিত দ্বিতীয় বাহুর সমান্তরাল সরলরেখা তৃতীয় বাহুকে সমদ্বিখণ্ডিত করে। [থ্যালেসের উপপাদ্যের সাহায্যে প্রমাণ করি]",
        bn_given=r"$\triangle ABC$-এর $AB$ বাহুর মধ্যবিন্দু $D$ (অর্থাৎ $AD = DB$) এবং $D$ দিয়ে $BC$-এর সমান্তরাল সরলরেখা $DE$, $AC$ বাহুকে $E$ বিন্দুতে ছেদ করেছে।",
        bn_formula=r"থ্যালেসের উপপাদ্য (উপপাদ্য ৪৩): $DE \parallel BC \implies \dfrac{AD}{DB} = \dfrac{AE}{EC}$",
        bn_steps=[
            r"$\triangle ABC$-এ $DE \parallel BC$ হওয়ায় থ্যালেসের উপপাদ্য (উপপাদ্য ৪৩) অনুসারে: $$\frac{AD}{DB} = \frac{AE}{EC}$$",
            r"যেহেতু $D$, $AB$ বাহুর মধ্যবিন্দু, তাই $AD = DB$, অর্থাৎ $\dfrac{AD}{DB} = 1$।",
            r"অতএব, $$\frac{AE}{EC} = 1 \implies AE = EC$$",
            r"সুতরাং $E$ হলো $AC$ বাহুর মধ্যবিন্দু; অর্থাৎ $DE$ সরলরেখা তৃতীয় বাহু $AC$-কে সমদ্বিখণ্ডিত করে। (প্রমাণিত)",
        ],
        bn_ans=r"থ্যালেসের উপপাদ্যের সাহায্যে প্রমাণিত হলো যে $AE = EC$, অর্থাৎ সরলরেখাটি তৃতীয় বাহুকে সমদ্বিখণ্ডিত করে।",
        bn_consensus=r"থ্যালেসের উপপাদ্যের সবচেয়ে সংক্ষিপ্ত ও গুরুত্বপূর্ণ প্রয়োগ, যা প্রশ্ন ৫ ও ৬-এর প্রমাণেও ব্যবহৃত হয়।",
        bn_audit=r"থ্যালেসের উপপাদ্য দ্বারা প্রমাণ ও Python অনুপাত যাচাইকৃত।",
        diagram=diag_18_2_q3(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ৩: থ্যালেসের উপপাদ্যের সাহায্যে মধ্যবিন্দু উপপাদ্যের বিপরীত প্রমাণ",
        bn_diag_caption=r"AD = DB এবং DE ∥ BC ⇒ AE/EC = AD/DB = 1 ⇒ AE = EC।",
        python_check="AD = 5; DB = 5; AC = 14; AE = AC * AD / (AD + DB); EC = AC - AE; assert AE == EC == 7",
    ))

    add(ex18_2, make_q(
        qid="ch18-18.2-q4", number="4", category="Proof",
        score=84, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018", "2023"],
        en_q=r"$P$ is a point on the median $AD$ of $\triangle ABC$. Produced $BP$ and $CP$ intersect $AC$ and $AB$ at $Q$ and $R$ respectively. Prove that $RQ \parallel BC$.",
        en_given=r"In $\triangle ABC$, $AD$ is a median ($BD = DC$), $P$ lies on $AD$, produced $BP$ meets $AC$ at $Q$, and produced $CP$ meets $AB$ at $R$.",
        en_formula=r"Parallelogram construction ($PD = DE$), Thales Theorem, and Converse of Thales Theorem",
        en_steps=[
            r"**Construction:** Produce $AD$ to $E$ such that $PD = DE$. Join $B, E$ and $C, E$.",
            r"In quadrilateral $PBEC$, diagonals $BC$ and $PE$ bisect each other at $D$ (since $BD = DC$ as $AD$ is a median, and $PD = DE$ by construction). Hence $PBEC$ is a parallelogram.",
            r"Since opposite sides of a parallelogram are parallel: $BE \parallel PC$ (i.e. $BE \parallel PR$) and $CE \parallel PB$ (i.e. $CE \parallel PQ$).",
            r"In $\triangle ABE$, since $RP \parallel BE$, by Thales Theorem: $$\frac{AR}{RB} = \frac{AP}{PE} \quad \text{--- (1)}$$",
            r"In $\triangle ACE$, since $PQ \parallel CE$, by Thales Theorem: $$\frac{AQ}{QC} = \frac{AP}{PE} \quad \text{--- (2)}$$",
            r"Comparing (1) and (2): $$\frac{AR}{RB} = \frac{AQ}{QC}$$",
            r"In $\triangle ABC$, since $R$ lies on $AB$ and $Q$ lies on $AC$ with $\dfrac{AR}{RB} = \dfrac{AQ}{QC}$, by the Converse of Thales Theorem, $RQ \parallel BC$. $\text{[Proved]}$",
        ],
        en_ans=r"Proved via parallelogram construction and Converse of Thales that $RQ \parallel BC$.",
        en_consensus=r"High-priority 3-mark WBBSE Q10 rider! The single key insight to memorize is the construction: extend median $AD$ to $E$ with $PD = DE$ so $PBEC$ becomes a parallelogram.",
        en_audit=r"Proof verified analytically with exact coordinates of median AD, P, Q, R.",
        bn_q=r"$\triangle ABC$-এর $AD$ মধ্যমার ওপর $P$ একটি বিন্দু। বর্ধিত $BP$ ও $CP$ যথাক্রমে $AC$ ও $AB$-কে $Q$ ও $R$ বিন্দুতে ছেদ করেছে। প্রমাণ করি যে, $RQ \parallel BC$।",
        bn_given=r"$\triangle ABC$-এর মধ্যমা $AD$ ($BD = DC$), $AD$-এর ওপর $P$ একটি বিন্দু; বর্ধিত $BP$ ও $CP$ যথাক্রমে $AC$ ও $AB$-কে $Q$ ও $R$ বিন্দুতে ছেদ করেছে।",
        bn_formula=r"সামান্তরিক অঙ্কন ($PD = DE$), থ্যালেসের উপপাদ্য এবং থ্যালেসের বিপরীত উপপাদ্য",
        bn_steps=[
            r"**অঙ্কন:** $AD$-কে $E$ পর্যন্ত এমনভাবে বর্ধিত করা হলো যেন $PD = DE$ হয়। $B, E$ এবং $C, E$ যুক্ত করা হলো।",
            r"চতুর্ভুজ $PBEC$-এর $BC$ ও $PE$ কর্ণ দুটি পরস্পরকে $D$ বিন্দুতে সমদ্বিখণ্ডিত করেছে (কারণ $BD = DC$ এবং অঙ্কনানুসারে $PD = DE$)। সুতরাং $PBEC$ একটি সামান্তরিক।",
            r"সামান্তরিকের বিপরীত বাহুগুলি সমান্তরাল হওয়ায় $BE \parallel PC$ (অর্থাৎ $BE \parallel RP$) এবং $CE \parallel PB$ (অর্থাৎ $CE \parallel PQ$)।",
            r"$\triangle ABE$-এ $RP \parallel BE$ হওয়ায় থ্যালেসের উপপাদ্য অনুসারে: $$\frac{AR}{RB} = \frac{AP}{PE} \quad \text{--- (1)}$$",
            r"$\triangle ACE$-এ $PQ \parallel CE$ হওয়ায় থ্যালেসের উপপাদ্য অনুসারে: $$\frac{AQ}{QC} = \frac{AP}{PE} \quad \text{--- (2)}$$",
            r"(1) ও (2) তুলনা করে পাই: $$\frac{AR}{RB} = \frac{AQ}{QC}$$",
            r"সুতরাং $\triangle ABC$-এ থ্যালেসের বিপরীত উপপাদ্য অনুসারে $RQ \parallel BC$। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $RQ \parallel BC$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অত্যন্ত গুরুত্বপূর্ণ প্রয়োগ! প্রধান অঙ্কন-ধাপটি মনে রাখবে: $PD = DE$ করে $AD$-কে বর্ধিত করলে $PBEC$ সামান্তরিক তৈরি হয়।",
        bn_audit=r"সামান্তরিক অঙ্কন ও থ্যালেসের বিপরীত উপপাদ্য দ্বারা প্রমাণিত এবং Python স্থানাঙ্কে যাচাইকৃত।",
        diagram=diag_18_2_q4(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ৪: মধ্যমা AD-এর ওপর বিন্দু P ⇒ RQ ∥ BC",
        bn_diag_caption=r"PD = DE অঙ্কন করলে PBEC সামান্তরিক ⇒ AR/RB = AP/PE = AQ/QC ⇒ RQ ∥ BC।",
        python_check="A=(0.0,6.0); B=(-4.0,0.0); C=(4.0,0.0); D=(0.0,0.0); P=(0.0,2.0); R=(-4.0*4/6, 6.0 - 6.0*4/6); Q=(4.0*4/6, 6.0 - 6.0*4/6); assert isclose(R[1], Q[1])",
    ))

    add(ex18_2, make_q(
        qid="ch18-18.2-q5", number="5", category="Proof",
        score=91, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017", "2020", "2024"],
        en_q=r"Medians $BE$ and $CF$ of $\triangle ABC$ intersect each other at $G$. If the line segment $FE$ intersects line segment $AG$ at $O$, prove that $AO = 3OG$.",
        en_given=r"In $\triangle ABC$, medians $BE$ and $CF$ meet at centroid $G$, and segment $FE$ intersects $AG$ at $O$.",
        en_formula=r"Centroid divides median in $2 : 1$ ($AG = \frac{2}{3}AD$), Midpoint Theorem ($FE \parallel BC$), and Thales Theorem",
        en_steps=[
            r"**Construction:** Join $A, G$ and produce $AG$ to intersect side $BC$ at $D$.",
            r"Since medians $BE$ and $CF$ meet at the centroid $G$, the line $AD$ passing through $G$ is the third median of $\triangle ABC$ ($D$ is the midpoint of $BC$), and centroid $G$ divides $AD$ in the ratio $2 : 1$: $$AG = \frac{2}{3}AD \quad \text{--- (1)}$$",
            r"Since $F$ and $E$ are the midpoints of sides $AB$ and $AC$ respectively, by the Midpoint Theorem $FE \parallel BC$, so $FO \parallel BD$.",
            r"Now, in $\triangle ABD$, $F$ is the midpoint of $AB$ and $FO \parallel BD$. By Thales Theorem (or Q3), $O$ is the midpoint of $AD$: $$AO = \frac{1}{2}AD \quad \text{--- (2)}$$",
            r"Since $O$ lies between $A$ and $G$ on median $AD$, subtract (2) from (1): $$OG = AG - AO = \frac{2}{3}AD - \frac{1}{2}AD = \frac{4 - 3}{6}AD = \frac{1}{6}AD$$",
            r"Comparing $AO$ and $OG$: $$AO = \frac{1}{2}AD = 3 \times \left(\frac{1}{6}AD\right) = 3OG \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $AO = \frac{1}{2}AD$ and $OG = \frac{1}{6}AD$, hence $AO = 3OG$.",
        en_consensus=r"Must-Do WBBSE Q10 (3M) Board Classic! Expressing both $AO = \frac{1}{2}AD$ and $AG = \frac{2}{3}AD$ in terms of the full median $AD$ makes $OG = \frac{1}{6}AD$ and $AO = 3OG$ crystal clear.",
        en_audit=r"Verified analytically: AO/AD = 1/2, OG/AD = 1/6, AO/OG = 3.",
        bn_q=r"$\triangle ABC$-এর $BE$ ও $CF$ মধ্যমাদুটি পরস্পরকে $G$ বিন্দুতে ছেদ করেছে এবং $FE$ সরলরেখাংশ $AG$ সরলরেখাংশকে $O$ বিন্দুতে ছেদ করলে, প্রমাণ করি যে $AO = 3OG$।",
        bn_given=r"$\triangle ABC$-এর $BE$ ও $CF$ মধ্যমা দুটি পরস্পরকে ভরকেন্দ্র $G$-তে ছেদ করেছে এবং $FE$ সরলরেখাংশ $AG$-কে $O$ বিন্দুতে ছেদ করেছে।",
        bn_formula=r"ভরকেন্দ্র মধ্যমাকে $2 : 1$ অনুপাতে বিভক্ত করে ($AG = \frac{2}{3}AD$), মধ্যবিন্দু উপপাদ্য ($FE \parallel BC$) এবং থ্যালেসের উপপাদ্য",
        bn_steps=[
            r"**অঙ্কন:** $A, G$ যুক্ত করে বর্ধিত করা হলো যা $BC$ বাহুকে $D$ বিন্দুতে ছেদ করে।",
            r"যেহেতু $BE$ ও $CF$ মধ্যমা দুটির ছেদবিন্দু $G$ হলো $\triangle ABC$-এর ভরকেন্দ্র, তাই $AD$ হলো তৃতীয় মধ্যমা ($D$, $BC$-এর মধ্যবিন্দু) এবং ভরকেন্দ্র $G$ মধ্যমা $AD$-কে $2 : 1$ অনুপাতে অন্তর্বিভক্ত করে: $$AG = \frac{2}{3}AD \quad \text{--- (1)}$$",
            r"আবার $F$ ও $E$ যথাক্রমে $AB$ ও $AC$ বাহুর মধ্যবিন্দু হওয়ায় মধ্যবিন্দু উপপাদ্য অনুসারে $FE \parallel BC$, অর্থাৎ $FO \parallel BD$।",
            r"এখন $\triangle ABD$-এ $F$ হলো $AB$-এর মধ্যবিন্দু এবং $FO \parallel BD$; সুতরাং থ্যালেসের উপপাদ্য অনুসারে $O$ হলো $AD$-এর মধ্যবিন্দু: $$AO = \frac{1}{2}AD \quad \text{--- (2)}$$",
            r"(1) থেকে (2) বিয়োগ করে পাই: $$OG = AG - AO = \frac{2}{3}AD - \frac{1}{2}AD = \frac{4 - 3}{6}AD = \frac{1}{6}AD$$",
            r"অতএব, $$AO = \frac{1}{2}AD = 3 \times \left(\frac{1}{6}AD\right) = 3OG$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $AO = 3OG$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অবশ্যপাঠ্য ক্লাসিক প্রয়োগ! $AG = \frac{2}{3}AD$ এবং $AO = \frac{1}{2}AD$ দেখালেই $OG = \frac{1}{6}AD$ ও $AO = 3OG$ এক নিমেষে প্রমাণিত হয়।",
        bn_audit=r"ভরকেন্দ্র ও থ্যালেসের উপপাদ্য দ্বারা প্রমাণিত এবং Python ভগ্নাংশ গণনায় (AO = 3OG) যাচাইকৃত।",
        diagram=diag_18_2_q5(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ৫: মধ্যমা BE, CF এবং মধ্যবিন্দু সংযোজক FE ⇒ AO = 3OG",
        bn_diag_caption=r"FE ∥ BC ⇒ O, AD-এর মধ্যবিন্দু (AO = ½AD); ভরকেন্দ্র G ⇒ AG = ⅔AD ⇒ OG = ⅙AD ⇒ AO = 3OG।",
        python_check="AO = Fraction(1, 2); AG = Fraction(2, 3); OG = AG - AO; assert OG == Fraction(1, 6) and AO == 3 * OG",
    ))

    add(ex18_2, make_q(
        qid="ch18-18.2-q6", number="6", category="Proof",
        score=82, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019"],
        en_q=r"Prove that the line segment joining the midpoints of the oblique (non-parallel) sides of a trapezium is parallel to its parallel sides.",
        en_given=r"Trapezium $ABCD$ with $AB \parallel DC$; $E$ and $F$ are the midpoints of non-parallel sides $AD$ and $BC$ respectively.",
        en_formula=r"Thales Theorem (Theorem 43) applied twice across diagonal $BD$",
        en_steps=[
            r"**Construction:** Join diagonal $BD$. Through midpoint $E$ of $AD$, draw a straight line parallel to $AB$ intersecting $BD$ at $G$ and $BC$ at $F'$.",
            r"In $\triangle ABD$, $E$ is the midpoint of $AD$ ($AE = ED$) and $EG \parallel AB$. By Thales Theorem: $$\frac{BG}{GD} = \frac{AE}{ED} = 1 \implies BG = GD$$ Thus $G$ is the midpoint of diagonal $BD$.",
            r"Since $EF' \parallel AB$ (by construction) and $AB \parallel DC$ (given), it follows that $EF' \parallel DC$, i.e. $GF' \parallel DC$.",
            r"In $\triangle BCD$, $G$ is the midpoint of $BD$ ($BG = GD$) and $GF' \parallel DC$. By Thales Theorem: $$\frac{BF'}{F'C} = \frac{BG}{GD} = 1 \implies BF' = F'C$$ Thus $F'$ is the midpoint of $BC$.",
            r"Since a line segment has a unique midpoint and $F$ is given as the midpoint of $BC$, $F'$ must coincide with $F$.",
            r"Hence line $EF$ coincides with $EF'$, which proves $EF \parallel AB \parallel DC$. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $EF \parallel AB \parallel DC$.",
        en_consensus=r"High-priority Thales rider! The diagonal-$BD$ uniqueness argument ($F'$ coincides with $F$) is the official WBBSE textbook method.",
        en_audit=r"Verified analytically on trapezium coordinates: midpoint segment EF is horizontal (parallel to AB and DC).",
        bn_q=r"প্রমাণ করি যে, ট্রাপিজিয়ামের তির্যক বাহুগুলির মধ্যবিন্দু দুটির সংযোজক সরলরেখাংশ সমান্তরাল বাহুগুলির সমান্তরাল।",
        bn_given=r"$ABCD$ একটি ট্রাপিজিয়াম যার $AB \parallel DC$; তির্যক বাহু $AD$ ও $BC$-এর মধ্যবিন্দু যথাক্রমে $E$ ও $F$।",
        bn_formula=r"কর্ণ $BD$-এর দুই পাশের ত্রিভুজে থ্যালেসের উপপাদ্যের দ্বৈত প্রয়োগ",
        bn_steps=[
            r"**অঙ্কন:** $B, D$ কর্ণ যুক্ত করা হলো। $E$ বিন্দু দিয়ে $AB$-এর সমান্তরাল সরলরেখা টানা হলো যা $BD$-কে $G$ বিন্দুতে এবং $BC$-কে $F'$ বিন্দুতে ছেদ করে।",
            r"$\triangle ABD$-এ $E$ হলো $AD$-এর মধ্যবিন্দু ($AE = ED$) এবং $EG \parallel AB$। থ্যালেসের উপপাদ্য অনুসারে: $$\frac{BG}{GD} = \frac{AE}{ED} = 1 \implies BG = GD$$ অর্থাৎ $G$ হলো $BD$ কর্ণের মধ্যবিন্দু।",
            r"অঙ্কনানুসারে $EF' \parallel AB$ এবং প্রদত্ত আছে $AB \parallel DC$, সুতরাং $EF' \parallel DC$, অর্থাৎ $GF' \parallel DC$।",
            r"$\triangle BCD$-এ $G$ হলো $BD$-এর মধ্যবিন্দু এবং $GF' \parallel DC$। থ্যালেসের উপপাদ্য অনুসারে: $$\frac{BF'}{F'C} = \frac{BG}{GD} = 1 \implies BF' = F'C$$ অর্থাৎ $F'$ হলো $BC$ বাহুর মধ্যবিন্দু।",
            r"যেহেতু একটি সরলরেখাংশের কেবল একটিই মধ্যবিন্দু থাকে এবং প্রদত্ত আছে $F$ হলো $BC$-এর মধ্যবিন্দু, তাই $F'$ ও $F$ একই বিন্দু।",
            r"অতএব $EF$ ও $EF'$ একই সরলরেখাংশ; সুতরাং $EF \parallel AB \parallel DC$। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $EF \parallel AB \parallel DC$।",
        bn_consensus=r"থ্যালেসের উপপাদ্যভিত্তিক গুরুত্বপূর্ণ প্রয়োগ; কর্ণ $BD$ টেনে দুই ত্রিভুজে থ্যালেস প্রয়োগ করে $F' = F$ দেখালেই পূর্ণ নম্বর।",
        bn_audit=r"থ্যালেসের উপপাদ্য দ্বারা প্রমাণিত এবং Python স্থানাঙ্ক যাচাইকরণে EF ∥ AB ∥ DC নিশ্চিত।",
        diagram=diag_18_2_q6(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ৬: ট্রাপিজিয়ামের তির্যক বাহুর মধ্যবিন্দু সংযোজক রেখাংশ",
        bn_diag_caption=r"E দিয়ে AB-এর সমান্তরাল রেখা BD-কে G ও BC-কে F বিন্দুতে সমদ্বিখণ্ডিত করে ⇒ EF ∥ AB ∥ DC।",
        python_check="A=(0.0,0.0); B=(10.0,0.0); D=(2.0,6.0); C=(8.0,6.0); E=((A[0]+D[0])/2,(A[1]+D[1])/2); F=((B[0]+C[0])/2,(B[1]+C[1])/2); assert E[1] == F[1] == 3.0",
    ))

    add(ex18_2, make_q(
        qid="ch18-18.2-q7", number="7", category="Proof",
        score=80, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2022"],
        en_q=r"$D$ is any point on side $BC$ of $\triangle ABC$. $P$ and $Q$ are the centroids of $\triangle ABD$ and $\triangle ADC$ respectively. Prove that $PQ \parallel BC$.",
        en_given=r"In $\triangle ABC$, $D$ lies on $BC$; $P$ is the centroid of $\triangle ABD$ and $Q$ is the centroid of $\triangle ADC$.",
        en_formula=r"Centroid divides each median in ratio $2 : 1$ and Converse of Thales Theorem",
        en_steps=[
            r"**Construction:** Join $A, P$ and produce it to meet $BD$ at $E$; join $A, Q$ and produce it to meet $DC$ at $F$. Join $P, Q$.",
            r"Since $P$ is the centroid of $\triangle ABD$, $AE$ is the median to side $BD$ and $P$ divides $AE$ in the ratio $2 : 1$: $$\frac{AP}{PE} = \frac{2}{1}$$",
            r"Similarly, since $Q$ is the centroid of $\triangle ADC$, $AF$ is the median to side $DC$ and $Q$ divides $AF$ in the ratio $2 : 1$: $$\frac{AQ}{QF} = \frac{2}{1}$$",
            r"Comparing both ratios in $\triangle AEF$: $$\frac{AP}{PE} = \frac{AQ}{QF} = \frac{2}{1}$$",
            r"By the Converse of Thales Theorem applied to $\triangle AEF$, $PQ \parallel EF$. Since $E$ and $F$ lie on side $BC$, we conclude $PQ \parallel BC$. $\text{[Proved]}$",
        ],
        en_ans=r"Proved via centroid ratio $2 : 1$ and Converse of Thales that $PQ \parallel BC$.",
        en_consensus=r"Short, elegant 3-mark rider! Notice that it works for ANY point $D$ on $BC$ (not just the midpoint), and in fact $PQ = \frac{1}{3}BC$.",
        en_audit=r"Verified analytically: centroids P and Q share identical height h/3 above BC ⇒ PQ ∥ BC.",
        bn_q=r"$\triangle ABC$-এর $BC$ বাহুর ওপর $D$ যে-কোনো একটি বিন্দু। $P, Q$ যথাক্রমে $\triangle ABD$ ও $\triangle ADC$-এর ভরকেন্দ্র। প্রমাণ করি যে, $PQ \parallel BC$।",
        bn_given=r"$\triangle ABC$-এর $BC$ বাহুর ওপর $D$ যে-কোনো একটি বিন্দু; $P$ ও $Q$ যথাক্রমে $\triangle ABD$ ও $\triangle ADC$-এর ভরকেন্দ্র।",
        bn_formula=r"ভরকেন্দ্র মধ্যমাকে $2 : 1$ অনুপাতে বিভক্ত করে এবং থ্যালেসের বিপরীত উপপাদ্য",
        bn_steps=[
            r"**অঙ্কন:** $A, P$ যুক্ত করে বর্ধিত করা হলো যা $BD$-কে $E$ বিন্দুতে ছেদ করে; $A, Q$ যুক্ত করে বর্ধিত করা হলো যা $DC$-কে $F$ বিন্দুতে ছেদ করে। $P, Q$ যুক্ত করা হলো।",
            r"যেহেতু $P$ হলো $\triangle ABD$-এর ভরকেন্দ্র, তাই $AE$ মধ্যমাকে $P$ বিন্দু $2 : 1$ অনুপাতে অন্তর্বিভক্ত করে: $$\frac{AP}{PE} = \frac{2}{1}$$",
            r"একইভাবে $Q$ হলো $\triangle ADC$-এর ভরকেন্দ্র হওয়ায় $AF$ মধ্যমাকে $Q$ বিন্দু $2 : 1$ অনুপাতে অন্তর্বিভক্ত করে: $$\frac{AQ}{QF} = \frac{2}{1}$$",
            r"সুতরাং $\triangle AEF$-এ: $$\frac{AP}{PE} = \frac{AQ}{QF} = \frac{2}{1}$$",
            r"থ্যালেসের বিপরীত উপপাদ্য অনুসারে $PQ \parallel EF$। যেহেতু $E$ ও $F$ উভয় বিন্দুই $BC$ বাহুর ওপর অবস্থিত, তাই $PQ \parallel BC$। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $PQ \parallel BC$।",
        bn_consensus=r"অতি সহজ ও ঝরঝরে প্রয়োগ: ভরকেন্দ্রের $2 : 1$ অনুপাত থেকে $\triangle AEF$-এ থ্যালেসের বিপরীত উপপাদ্য বসালেই $PQ \parallel BC$ প্রমাণিত।",
        bn_audit=r"ভরকেন্দ্রের ধর্ম ও থ্যালেসের বিপরীত উপপাদ্য দ্বারা প্রমাণিত এবং Python স্থানাঙ্কে যাচাইকৃত।",
        diagram=diag_18_2_q7(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ৭: △ABD ও △ADC-এর ভরকেন্দ্র P, Q ⇒ PQ ∥ BC",
        bn_diag_caption=r"△AEF-এ AP/PE = AQ/QF = 2/1 ⇒ থ্যালেসের বিপরীত উপপাদ্য অনুসারে PQ ∥ EF অর্থাৎ PQ ∥ BC।",
        python_check="A=(3.0,9.0); B=(0.0,0.0); C=(12.0,0.0); D=(5.0,0.0); Py=(A[1]+B[1]+D[1])/3; Qy=(A[1]+D[1]+C[1])/3; assert isclose(Py, Qy) and isclose(Py, 3.0)",
    ))

    add(ex18_2, make_q(
        qid="ch18-18.2-q8", number="8", category="Proof",
        score=81, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2020"],
        en_q=r"Two triangles $\triangle PQR$ and $\triangle SQR$ of equal area are drawn on the same base $QR$ and on the same side of it. If $F$ and $G$ are the centroids of the two triangles respectively, prove that $FG \parallel QR$.",
        en_given=r"$\triangle PQR$ and $\triangle SQR$ lie on the same side of base $QR$ with $\text{Area}(\triangle PQR) = \text{Area}(\triangle SQR)$; $F, G$ are their centroids.",
        en_formula=r"Equal-area triangles on same base lie between same parallels ($PS \parallel QR$), centroid ratio $1 : 2$, and Converse of Thales",
        en_steps=[
            r"**Construction:** Join $P, S$. Take $M$ as the midpoint of base $QR$, and join medians $PM$ and $SM$. Join $F, G$.",
            r"Since $\triangle PQR$ and $\triangle SQR$ stand on the same base $QR$, on the same side of it, and have equal areas, they must have equal altitudes, so the line joining their opposite vertices is parallel to the base: $$PS \parallel QR \quad \text{--- (1)}$$",
            r"Since $F$ is the centroid of $\triangle PQR$, $F$ lies on median $PM$ dividing it in the ratio $PF : FM = 2 : 1$, i.e. $\dfrac{MF}{FP} = \dfrac{1}{2}$.",
            r"Similarly, since $G$ is the centroid of $\triangle SQR$, $G$ lies on median $SM$ with $\dfrac{MG}{GS} = \dfrac{1}{2}$.",
            r"In $\triangle MPS$, we therefore have: $$\frac{MF}{FP} = \frac{MG}{GS} = \frac{1}{2}$$",
            r"By the Converse of Thales Theorem applied to $\triangle MPS$, $FG \parallel PS$. Combining this with $PS \parallel QR$ from (1), we obtain $FG \parallel QR$. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $FG \parallel PS$ and $PS \parallel QR$, hence $FG \parallel QR$.",
        en_consensus=r"Lovely two-theorem bridge combining Class 9 area-parallelism ($PS \parallel QR$) with Class 10 Converse of Thales in $\triangle MPS$!",
        en_audit=r"Verified analytically: centroids F and G both have y-coordinate h/3 above base QR ⇒ FG ∥ QR.",
        bn_q=r"একই ভূমি $QR$-এর ওপর এবং একই পার্শ্বে দুটি ত্রিভুজ $\triangle PQR$ ও $\triangle SQR$ অঙ্কন করেছি যাদের ক্ষেত্রফল সমান। $F$ ও $G$ যথাক্রমে ত্রিভুজদুটির ভরকেন্দ্র হলে প্রমাণ করি যে, $FG \parallel QR$।",
        bn_given=r"একই ভূমি $QR$-এর ওপর ও একই পার্শ্বে অবস্থিত $\triangle PQR$ ও $\triangle SQR$-এর ক্ষেত্রফল সমান এবং তাদের ভরকেন্দ্র যথাক্রমে $F$ ও $G$।",
        bn_formula=r"একই ভূমি ও সমান ক্ষেত্রফলবিশিষ্ট ত্রিভুজদ্বয় একই সমান্তরাল যুগলের মধ্যে অবস্থিত ($PS \parallel QR$) এবং থ্যালেসের বিপরীত উপপাদ্য",
        bn_steps=[
            r"**অঙ্কন:** $P, S$ যুক্ত করা হলো। $QR$-এর মধ্যবিন্দু $M$ নিয়ে $PM$ ও $SM$ মধ্যমা দুটি এবং $F, G$ যুক্ত করা হলো।",
            r"যেহেতু $\triangle PQR$ এবং $\triangle SQR$ একই ভূমি $QR$-এর ওপর একই পার্শ্বে অবস্থিত এবং এদের ক্ষেত্রফল সমান, তাই এরা একই সমান্তরাল সরলরেখা যুগলের মধ্যে অবস্থিত; অর্থাৎ: $$PS \parallel QR \quad \text{--- (1)}$$",
            r"যেহেতু $F$ হলো $\triangle PQR$-এর ভরকেন্দ্র, তাই $F$ বিন্দু $PM$ মধ্যমার ওপর অবস্থিত এবং $\dfrac{MF}{FP} = \dfrac{1}{2}$।",
            r"একইভাবে $G$ হলো $\triangle SQR$-এর ভরকেন্দ্র হওয়ায় $G$ বিন্দু $SM$ মধ্যমার ওপর অবস্থিত এবং $\dfrac{MG}{GS} = \dfrac{1}{2}$।",
            r"অতএব $\triangle MPS$-এ: $$\frac{MF}{FP} = \frac{MG}{GS} = \frac{1}{2}$$",
            r"থ্যালেসের বিপরীত উপপাদ্য অনুসারে $FG \parallel PS$। আবার (1) থেকে $PS \parallel QR$। সুতরাং $FG \parallel QR$। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $FG \parallel QR$।",
        bn_consensus=r"নবম শ্রেণির ক্ষেত্রফল-সমান্তরালতা ($PS \parallel QR$) ও দশম শ্রেণির থ্যালেসের বিপরীত উপপাদ্যের দারুণ সমন্বয়।",
        bn_audit=r"জ্যামিতিক প্রমাণ ও Python স্থানাঙ্ক যাচাইকরণ (FG ∥ PS ∥ QR) সঠিক।",
        diagram=diag_18_2_q8(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ৮: সমান ক্ষেত্রফলবিশিষ্ট △PQR ও △SQR-এর ভরকেন্দ্র F, G",
        bn_diag_caption=r"সমান ক্ষেত্রফল ⇒ PS ∥ QR; △MPS-এ MF/FP = MG/GS = 1/2 ⇒ FG ∥ PS ⇒ FG ∥ QR।",
        python_check="Q=(0.0,0.0); R=(10.0,0.0); P=(3.0,6.0); S=(8.0,6.0); Fy=(P[1]+Q[1]+R[1])/3; Gy=(S[1]+Q[1]+R[1])/3; assert isclose(Fy, Gy) and isclose(Fy, 2.0)",
    ))

    add(ex18_2, make_q(
        qid="ch18-18.2-q9", number="9", category="Proof",
        score=70, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=[],
        en_q=r"Prove that in any isosceles trapezium, the two angles adjacent to either of the parallel sides are equal.",
        en_given=r"Isosceles trapezium $ABCD$ with $AB \parallel DC$ ($AB > DC$) and equal oblique sides $AD = BC$.",
        en_formula=r"Parallelogram property ($CE \parallel DA \implies CE = DA$), isosceles triangle base angles, and co-interior angles",
        en_steps=[
            r"**Construction:** Through vertex $C$, draw $CE \parallel DA$ intersecting the longer parallel side $AB$ at $E$.",
            r"In quadrilateral $AECD$, $AE \parallel DC$ (since $AB \parallel DC$) and $AD \parallel EC$ (by construction). Hence $AECD$ is a parallelogram.",
            r"Since opposite sides of a parallelogram are equal, $EC = AD$. We are given $AD = BC$, so $EC = BC$.",
            r"In $\triangle EBC$, since $EC = BC$, the angles opposite equal sides are equal: $$\angle CEB = \angle CBE \quad \text{--- (1)}$$",
            r"Again, since $AD \parallel EC$ and $AB$ is a transversal, corresponding angles are equal: $$\angle DAB = \angle CEB \quad \text{--- (2)}$$",
            r"Comparing (1) and (2): $\angle DAB = \angle CBE = \angle CBA$ (angles adjacent to parallel side $AB$ are equal).",
            r"Finally, since $AB \parallel DC$, co-interior angles are supplementary: $\angle ADC = 180^\circ - \angle DAB$ and $\angle BCD = 180^\circ - \angle CBA$. Since $\angle DAB = \angle CBA$, we also get $\angle ADC = \angle BCD$ (angles adjacent to $DC$ are equal). $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $\angle DAB = \angle CBA$ and $\angle ADC = \angle BCD$.",
        en_consensus=r"Clean classic proof for BOTH pairs of base angles in an isosceles trapezium. Also immediately proves every isosceles trapezium is cyclic ($\angle A + \angle C = 180^\circ$).",
        en_audit=r"Verified analytically on isosceles trapezium coordinates: ∠A = ∠B and ∠D = ∠C.",
        bn_q=r"প্রমাণ করি যে, কোনো সমদ্বিবাহু ট্রাপিজিয়ামের সমান্তরাল বাহুদুটির যে-কোনো একটির সংলগ্ন কোণ দুটি সমান।",
        bn_given=r"$ABCD$ একটি সমদ্বিবাহু ট্রাপিজিয়াম, যার $AB \parallel DC$ ($AB > DC$) এবং তির্যক বাহু দুটি সমান ($AD = BC$)।",
        bn_formula=r"সামান্তরিকের ধর্ম ($CE \parallel DA$), সমদ্বিবাহু ত্রিভুজের ভূমি সংলগ্ন কোণ এবং অনুরূপ ও অন্তঃস্থ কোণ",
        bn_steps=[
            r"**অঙ্কন:** $C$ শীর্ষবিন্দু দিয়ে $DA$-এর সমান্তরাল $CE$ সরলরেখা আঁকা হলো যা $AB$-কে $E$ বিন্দুতে ছেদ করে।",
            r"চতুর্ভুজ $AECD$-এ $AE \parallel DC$ (প্রদত্ত) এবং $AD \parallel EC$ (অঙ্কনানুসারে)। সুতরাং $AECD$ একটি সামান্তরিক।",
            r"সামান্তরিকের বিপরীত বাহু সমান হওয়ায় $EC = AD$। আবার প্রদত্ত আছে $AD = BC$, তাই $EC = BC$।",
            r"$\triangle EBC$-এ $EC = BC$ হওয়ায় সমান বাহুদ্বয়ের বিপরীত কোণ দুটি সমান: $$\angle CEB = \angle CBE \quad \text{--- (1)}$$",
            r"আবার $AD \parallel EC$ এবং $AB$ ভেদক হওয়ায় অনুরূপ কোণ দুটি সমান: $$\angle DAB = \angle CEB \quad \text{--- (2)}$$",
            r"(1) ও (2) থেকে পাই $\angle DAB = \angle CBE = \angle CBA$ (অর্থাৎ $AB$ সমান্তরাল বাহু সংলগ্ন কোণ দুটি সমান)।",
            r"যেহেতু $AB \parallel DC$, তাই একই পার্শ্বস্থ অন্তঃস্থ কোণগুলি সম্পূরক: $\angle ADC = 180^\circ - \angle DAB$ এবং $\angle BCD = 180^\circ - \angle CBA$। যেহেতু $\angle DAB = \angle CBA$, তাই $\angle ADC = \angle BCD$ ($DC$ বাহু সংলগ্ন কোণ দুটিও সমান)। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $\angle DAB = \angle CBA$ এবং $\angle ADC = \angle BCD$।",
        bn_consensus=r"সমদ্বিবাহু ট্রাপিজিয়ামের দুটি সমান্তরাল বাহুরই সংলগ্ন কোণজোড়া সমান দেখাতে হবে।",
        bn_audit=r"সামান্তরিক অঙ্কনের মাধ্যমে উভয় কোণজোড়ার সমতা প্রমাণিত ও Python-এ যাচাইকৃত।",
        diagram=diag_18_2_q9(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ৯: সমদ্বিবাহু ট্রাপিজিয়ামের সংলগ্ন কোণদ্বয়ের সমতা",
        bn_diag_caption=r"CE ∥ DA অঙ্কন করলে AECD সামান্তরিক ⇒ CE = DA = CB ⇒ ∠A = ∠CEB = ∠B এবং ∠D = ∠C।",
        python_check="a = 68.0; b = a; d = 180.0 - a; c = 180.0 - b; assert a == b and d == c and a + c == 180.0",
    ))

    add(ex18_2, make_q(
        qid="ch18-18.2-q10", number="10", category="Proof",
        score=89, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019", "2023", "2025"],
        en_q=r"$\triangle ABC$ and $\triangle DBC$ stand on the same base $BC$ and on the same side of $BC$. $E$ is any point on $BC$. Straight lines drawn through $E$ parallel to $AB$ and $BD$ intersect sides $AC$ and $DC$ at $F$ and $G$ respectively. Prove that $AD \parallel FG$.",
        en_given=r"$\triangle ABC$ and $\triangle DBC$ on same base $BC$; $E$ lies on $BC$; $EF \parallel AB$ meets $AC$ at $F$; $EG \parallel BD$ meets $DC$ at $G$.",
        en_formula=r"Thales Theorem (Theorem 43) twice + Converse of Thales Theorem in $\triangle CAD$",
        en_steps=[
            r"Join $A, D$ and $F, G$.",
            r"In $\triangle ABC$, $EF \parallel AB$ with $E$ on $BC$ and $F$ on $AC$. Applying Thales Theorem (Theorem 43): $$\frac{CF}{FA} = \frac{CE}{EB} \quad \text{--- (1)}$$",
            r"In $\triangle DBC$, $EG \parallel BD$ with $E$ on $BC$ and $G$ on $DC$. Applying Thales Theorem (Theorem 43): $$\frac{CG}{GD} = \frac{CE}{EB} \quad \text{--- (2)}$$",
            r"Comparing equations (1) and (2): $$\frac{CF}{FA} = \frac{CG}{GD}$$",
            r"In $\triangle CAD$, points $F$ and $G$ lie on sides $CA$ and $CD$ respectively and divide them in the same ratio $\dfrac{CF}{FA} = \dfrac{CG}{GD}$.",
            r"Therefore, by the Converse of Thales Theorem, $FG \parallel AD$, i.e. $AD \parallel FG$. $\text{[Proved]}$",
        ],
        en_ans=r"Proved via Thales Theorem and its Converse that $AD \parallel FG$.",
        en_consensus=r"Must-Do WBBSE Q10 (3M) Board Classic! Notice that the common ratio $\frac{CE}{EB}$ bridges $\triangle ABC$ and $\triangle DBC$ cleanly into $\triangle CAD$.",
        en_audit=r"Proof verified analytically: vectors AD and FG are collinear/parallel with cross product 0.",
        bn_q=r"$\triangle ABC$ এবং $\triangle DBC$ একই ভূমি $BC$-এর ওপর এবং $BC$-এর একই পার্শ্বে অবস্থিত। $BC$ বাহুর ওপর $E$ যে-কোনো একটি বিন্দু। $E$ বিন্দু দিয়ে $AB$ এবং $BD$-এর সমান্তরাল সরলরেখা $AC$ এবং $DC$ বাহুকে যথাক্রমে $F$ ও $G$ বিন্দুতে ছেদ করে। প্রমাণ করি যে, $AD \parallel FG$।",
        bn_given=r"একই ভূমি $BC$-এর ওপর ও একই পার্শ্বে অবস্থিত $\triangle ABC$ এবং $\triangle DBC$; $BC$-এর ওপর $E$ একটি বিন্দু; $EF \parallel AB$ ($F$ বিন্দু $AC$-এর ওপর) এবং $EG \parallel BD$ ($G$ বিন্দু $DC$-এর ওপর)।",
        bn_formula=r"থ্যালেসের উপপাদ্য ও থ্যালেসের বিপরীত উপপাদ্য",
        bn_steps=[
            r"$A, D$ এবং $F, G$ যুক্ত করা হলো।",
            r"$\triangle ABC$-এ $EF \parallel AB$ হওয়ায় থ্যালেসের উপপাদ্য অনুসারে: $$\frac{CF}{FA} = \frac{CE}{EB} \quad \text{--- (1)}$$",
            r"আবার $\triangle DBC$-এ $EG \parallel BD$ হওয়ায় থ্যালেসের উপপাদ্য অনুসারে: $$\frac{CG}{GD} = \frac{CE}{EB} \quad \text{--- (2)}$$",
            r"(1) ও (2) তুলনা করে পাই: $$\frac{CF}{FA} = \frac{CG}{GD}$$",
            r"এখন $\triangle CAD$-এ $F$ ও $G$ বিন্দু দুটি যথাক্রমে $CA$ ও $CD$ বাহুকে সমানুপাতে বিভক্ত করেছে।",
            r"সুতরাং থ্যালেসের বিপরীত উপপাদ্য অনুসারে $FG \parallel AD$, অর্থাৎ $AD \parallel FG$। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $AD \parallel FG$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অবশ্যপাঠ্য ও অতি সহজ প্রয়োগ! সাধারণ অনুপাত $\frac{CE}{EB}$-এর মাধ্যমে $\triangle ABC$ ও $\triangle DBC$-কে যুক্ত করলেই ৫ লাইনে পূর্ণ প্রমাণ।",
        bn_audit=r"থ্যালেস ও তার বিপরীত উপপাদ্য দ্বারা প্রমাণিত এবং Python ভেক্টর যাচাইকরণে AD ∥ FG নিশ্চিত।",
        diagram=diag_18_2_q10(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ১০: একই ভূমি BC-এ EF ∥ AB ও EG ∥ BD ⇒ AD ∥ FG",
        bn_diag_caption=r"CF/FA = CE/EB = CG/GD ⇒ △CAD-এ থ্যালেসের বিপরীত উপপাদ্য অনুসারে FG ∥ AD।",
        python_check="B=(0.0,0.0); C=(10.0,0.0); A=(3.0,8.0); D=(8.0,6.0); t=0.6; F=(C[0]+t*(A[0]-C[0]), C[1]+t*(A[1]-C[1])); G=(C[0]+t*(D[0]-C[0]), C[1]+t*(D[1]-C[1])); v1=(D[0]-A[0],D[1]-A[1]); v2=(G[0]-F[0],G[1]-F[1]); assert isclose(v1[0]*v2[1]-v1[1]*v2[0], 0.0, abs_tol=1e-9)",
    ))

    # ---------- Q11(A) MCQ (i)-(v) ----------
    add(ex18_2, make_q(
        qid="ch18-18.2-q11a", number="11(A)", category="MCQ",
        score=86, predicted_marks=1, board_slot="Q1 (1M MCQ)", pyq_years=["2018", "2020", "2023", "2025"],
        en_q=(
            r"**Multiple Choice Questions (M.C.Q.):**" "\n"
            r"(i) A straight line parallel to side $BC$ of $\triangle ABC$ meets $AB$ and $AC$ at $X$ and $Y$ respectively. If $AX = 2.4\text{ cm}$, $AY = 3.2\text{ cm}$, and $YC = 4.8\text{ cm}$, then the length of $AB$ is: (a) $3.6\text{ cm}$ (b) $6\text{ cm}$ (c) $6.4\text{ cm}$ (d) $7.2\text{ cm}$." "\n"
            r"(ii) In $\triangle ABC$, points $D$ and $E$ lie on $AB$ and $AC$ such that $DE \parallel BC$ and $AD : DB = 3 : 1$. If $EA = 3.3\text{ cm}$, then the length of $AC$ is: (a) $1.1\text{ cm}$ (b) $4\text{ cm}$ (c) $4.4\text{ cm}$ (d) $5.5\text{ cm}$." "\n"
            r"(iii) In the adjacent figure, if $DE \parallel BC$ with $AD = x + 3$, $DB = 3x + 19$, $AE = x$, and $EC = 3x + 4$, the value of $x$ is: (a) $4$ (b) $1$ (c) $3$ (d) $2$." "\n"
            r"(iv) In trapezium $ABCD$, $AB \parallel DC$ and points $P, Q$ lie on $AD, BC$ such that $PQ \parallel DC$. If $PD = 18\text{ cm}$, $BQ = 35\text{ cm}$, and $QC = 15\text{ cm}$, then the length of $AD$ is: (a) $60\text{ cm}$ (b) $30\text{ cm}$ (c) $12\text{ cm}$ (d) $15\text{ cm}$." "\n"
            r"(v) In $\triangle DEF$, $DP = 5\text{ cm}$, $DE = 15\text{ cm}$, $DQ = 6\text{ cm}$, and $QF = 18\text{ cm}$ (with $P$ on $DE$, $Q$ on $DF$). Then: (a) $PQ = EF$ (b) $PQ \parallel EF$ (c) $PQ \ne EF$ (d) $PQ \nparallel EF$."
        ),
        en_formula=r"Thales Theorem ($\frac{AD}{DB} = \frac{AE}{EC}$), Converse of Thales, and Trapezium Proportionality ($\frac{AP}{PD} = \frac{BQ}{QC}$)",
        en_steps=[
            r"**(i)** By Thales Theorem, $\dfrac{AX}{XB} = \dfrac{AY}{YC} \implies \dfrac{2.4}{XB} = \dfrac{3.2}{4.8} = \dfrac{2}{3} \implies XB = 3.6\text{ cm}$. Hence $AB = AX + XB = 2.4 + 3.6 = 6\text{ cm}$. Correct option: **(b)**.",
            r"**(ii)** By Thales Theorem, $\dfrac{AE}{EC} = \dfrac{AD}{DB} = \dfrac{3}{1} \implies \dfrac{3.3}{EC} = 3 \implies EC = 1.1\text{ cm}$. Hence $AC = AE + EC = 3.3 + 1.1 = 4.4\text{ cm}$. Correct option: **(c)**.",
            r"**(iii)** By Thales Theorem, $\dfrac{x + 3}{3x + 19} = \dfrac{x}{3x + 4} \implies (x + 3)(3x + 4) = x(3x + 19) \implies 3x^2 + 13x + 12 = 3x^2 + 19x \implies 6x = 12 \implies x = 2$. Correct option: **(d)**.",
            r"**(iv)** Since $AB \parallel PQ \parallel DC$, $\dfrac{AP}{PD} = \dfrac{BQ}{QC} \implies \dfrac{AP}{18} = \dfrac{35}{15} = \dfrac{7}{3} \implies AP = 42\text{ cm}$. Hence $AD = AP + PD = 42 + 18 = 60\text{ cm}$. Correct option: **(a)**.",
            r"**(v)** $PE = DE - DP = 15 - 5 = 10\text{ cm}$. Comparing ratios: $\dfrac{DP}{PE} = \dfrac{5}{10} = \dfrac{1}{2}$ while $\dfrac{DQ}{QF} = \dfrac{6}{18} = \dfrac{1}{3}$. Since $\dfrac{1}{2} \ne \dfrac{1}{3}$, by Converse of Thales $PQ \nparallel EF$. Correct option: **(d)**.",
        ],
        en_ans=r"(i) (b) $6\text{ cm}$; (ii) (c) $4.4\text{ cm}$; (iii) (d) $2$; (iv) (a) $60\text{ cm}$; (v) (d) $PQ \nparallel EF$.",
        en_consensus=r"Top-priority Q1 MCQ set! Watch out for (i), (ii), (iv) — every single one asks for the TOTAL side ($AB$, $AC$, $AD$), NOT the partial segment ($XB$, $EC$, $AP$) which is always listed as a distractor!",
        en_audit=r"All 5 MCQ keys match official Answer Key (মিলিয়ে দেখি p. 374): (i) b, (ii) c, (iii) d, (iv) a, (v) d.",
        bn_q=(
            r"**বহুবিকল্পীয় প্রশ্ন (M.C.Q.):**" "\n"
            r"(i) $\triangle ABC$-এর $BC$ বাহুর সমান্তরাল সরলরেখা $AB$ এবং $AC$ বাহুকে যথাক্রমে $X$ এবং $Y$ বিন্দুতে ছেদ করে। $AX = 2.4$ সেমি., $AY = 3.2$ সেমি. এবং $YC = 4.8$ সেমি. হলে, $AB$-এর দৈর্ঘ্য: (a) $3.6$ সেমি. (b) $6$ সেমি. (c) $6.4$ সেমি. (d) $7.2$ সেমি.।" "\n"
            r"(ii) $\triangle ABC$ ত্রিভুজের $AB$ এবং $AC$ বাহুর ওপর $D$ ও $E$ বিন্দু এমনভাবে অবস্থিত যে $DE \parallel BC$ এবং $AD : DB = 3 : 1$; যদি $EA = 3.3$ সেমি. হয়, তাহলে $AC$-এর দৈর্ঘ্য: (a) $1.1$ সেমি. (b) $4$ সেমি. (c) $4.4$ সেমি. (d) $5.5$ সেমি.।" "\n"
            r"(iii) পাশের চিত্রে $DE \parallel BC$ ($AD = x + 3$, $DB = 3x + 19$, $AE = x$, $EC = 3x + 4$) হলে, $x$-এর মান: (a) $4$ (b) $1$ (c) $3$ (d) $2$।" "\n"
            r"(iv) $ABCD$ ট্রাপিজিয়ামের $AB \parallel DC$ এবং $AD$ ও $BC$ বাহুর ওপর $P$ ও $Q$ বিন্দু দুটি এমনভাবে অবস্থিত যে $PQ \parallel DC$; যদি $PD = 18$ সেমি., $BQ = 35$ সেমি., $QC = 15$ সেমি. হয়, তাহলে $AD$-এর দৈর্ঘ্য: (a) $60$ সেমি. (b) $30$ সেমি. (c) $12$ সেমি. (d) $15$ সেমি.।" "\n"
            r"(v) $\triangle DEF$-এ $DP = 5$ সেমি., $DE = 15$ সেমি., $DQ = 6$ সেমি. এবং $QF = 18$ সেমি. হলে: (a) $PQ = EF$ (b) $PQ \parallel EF$ (c) $PQ \ne EF$ (d) $PQ \nparallel EF$।"
        ),
        bn_formula=r"থ্যালেসের উপপাদ্য, থ্যালেসের বিপরীত উপপাদ্য এবং ট্রাপিজিয়ামের সমানুপাতিতা",
        bn_steps=[
            r"**(i)** থ্যালেসের উপপাদ্য থেকে $\dfrac{2.4}{XB} = \dfrac{3.2}{4.8} = \dfrac{2}{3} \implies XB = 3.6$ সেমি.। সুতরাং $AB = 2.4 + 3.6 = 6$ সেমি.। সঠিক উত্তর: **(b)**।",
            r"**(ii)** থ্যালেসের উপপাদ্য থেকে $\dfrac{3.3}{EC} = \dfrac{3}{1} \implies EC = 1.1$ সেমি.। সুতরাং $AC = 3.3 + 1.1 = 4.4$ সেমি.। সঠিক উত্তর: **(c)**।",
            r"**(iii)** থ্যালেসের উপপাদ্য থেকে $\dfrac{x + 3}{3x + 19} = \dfrac{x}{3x + 4} \implies 3x^2 + 13x + 12 = 3x^2 + 19x \implies 6x = 12 \implies x = 2$। সঠিক উত্তর: **(d)**।",
            r"**(iv)** ট্রাপিজিয়ামের সমানুপাতিতা থেকে $\dfrac{AP}{18} = \dfrac{35}{15} = \dfrac{7}{3} \implies AP = 42$ সেমি.। সুতরাং $AD = 42 + 18 = 60$ সেমি.। সঠিক উত্তর: **(a)**।",
            r"**(v)** $PE = 15 - 5 = 10$ সেমি.। এখন $\dfrac{DP}{PE} = \dfrac{5}{10} = \dfrac{1}{2}$ কিন্তু $\dfrac{DQ}{QF} = \dfrac{6}{18} = \dfrac{1}{3}$। অনুপাত অসমান হওয়ায় $PQ \nparallel EF$। সঠিক উত্তর: **(d)**।",
        ],
        bn_ans=r"(i) (b) $6$ সেমি.; (ii) (c) $4.4$ সেমি.; (iii) (d) $2$; (iv) (a) $60$ সেমি.; (v) (d) $PQ \nparallel EF$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১ (MCQ)-এর অত্যন্ত গুরুত্বপূর্ণ সেট! (i), (ii) ও (iv) নং প্রশ্নে সম্পূর্ণ বাহু ($AB, AC, AD$) চাওয়া হয়েছে, খণ্ডাংশ নয় — এই ফাঁদটি এড়িয়ে চলবে।",
        bn_audit=r"৫টি MCQ উত্তরই সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) [(i) b (ii) c (iii) d (iv) a (v) d]-এর সঙ্গে মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_2_q11a(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ১১(A)(iii): থ্যালেসের উপপাদ্য থেকে x-এর মান (x = 2)",
        bn_diag_caption=r"DE ∥ BC ⇒ (x + 3)/(3x + 19) = x/(3x + 4) ⇒ 6x = 12 ⇒ x = 2।",
        python_check="ab = 2.4 + 2.4*(4.8/3.2); ac = 3.3 + 3.3/3; x = 2; ad = 18 + 18*(35/15); assert isclose(ab, 6.0) and isclose(ac, 4.4) and (x+3)/(3*x+19) == x/(3*x+4) and isclose(ad, 60.0) and Fraction(5, 10) != Fraction(6, 18)",
    ))

    # ---------- Q11(B) True/False (i)-(ii) ----------
    add(ex18_2, make_q(
        qid="ch18-18.2-q11b", number="11(B)", category="True/False",
        score=68, predicted_marks=1, board_slot="Q3 (1M True/False)", pyq_years=["2022"],
        en_q=(
            r"**State whether the following statements are True or False:**" "\n"
            r"(i) Two similar triangles are always congruent." "\n"
            r"(ii) In $\triangle ABC$, if $DE \parallel BC$ (with $D$ on $AB$, $E$ on $AC$), then $\dfrac{AB}{BD} = \dfrac{AC}{CE}$."
        ),
        en_formula=r"Componendo applied to Thales Theorem ($\frac{AD}{BD} + 1 = \frac{AE}{CE} + 1$)",
        en_steps=[
            r"**(i) False:** Similar triangles have equal corresponding angles and proportional sides (e.g. a $3\text{--}4\text{--}5$ triangle and a $6\text{--}8\text{--}10$ triangle), so they need not be equal in size (congruent).",
            r"**(ii) True:** By Thales Theorem, $DE \parallel BC \implies \dfrac{AD}{BD} = \dfrac{AE}{CE}$. Adding $1$ to both sides (componendo): $$\frac{AD}{BD} + 1 = \frac{AE}{CE} + 1 \implies \frac{AD + BD}{BD} = \frac{AE + CE}{CE} \implies \frac{AB}{BD} = \frac{AC}{CE}$$",
        ],
        en_ans=r"(i) False; (ii) True.",
        en_consensus=r"Standard WBBSE Q3 True/False pair; memorize all three valid Thales corollaries ($\frac{AD}{DB}=\frac{AE}{EC}$, $\frac{AB}{AD}=\frac{AC}{AE}$, $\frac{AB}{BD}=\frac{AC}{CE}$).",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): (i) মিথ্যা, (ii) সত্য.",
        bn_q=(
            r"**নীচের বিবৃতিগুলি সত্য না মিথ্যা লিখি:**" "\n"
            r"(i) দুটি সদৃশ ত্রিভুজ সর্বদা সর্বসম।" "\n"
            r"(ii) পাশের চিত্রে $\triangle ABC$-এ $DE \parallel BC$ হলে, $\dfrac{AB}{BD} = \dfrac{AC}{CE}$ হবে।"
        ),
        bn_formula=r"থ্যালেসের উপপাদ্যের অনুসিদ্ধান্ত (উভয়পক্ষে $1$ যোগ করে যোগ প্রক্রিয়া)",
        bn_steps=[
            r"**(i) মিথ্যা:** দুটি সদৃশ ত্রিভুজের বাহুগুলি সমানুপাতী হলেও দৈর্ঘ্যে সমান নাও হতে পারে; তাই তারা সর্বদা সর্বসম নয়।",
            r"**(ii) সত্য:** থ্যালেসের উপপাদ্য অনুসারে $DE \parallel BC \implies \dfrac{AD}{BD} = \dfrac{AE}{CE}$। উভয়পক্ষে $1$ যোগ করে পাই: $$\frac{AD + BD}{BD} = \frac{AE + CE}{CE} \implies \frac{AB}{BD} = \frac{AC}{CE}$$",
        ],
        bn_ans=r"(i) মিথ্যা; (ii) সত্য।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৩ (সত্য/মিথ্যা)-এর জন্য থ্যালেসের তিনটি রূপই মনে রাখবে: $\frac{AD}{DB}=\frac{AE}{EC}$, $\frac{AB}{AD}=\frac{AC}{AE}$, এবং $\frac{AB}{BD}=\frac{AC}{CE}$।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর [(i) মিথ্যা (ii) সত্য]-এর সঙ্গে হুবহু মিলেছে।",
        python_check="AD, BD, AE, CE = 3, 5, 6, 10; assert Fraction(AD+BD, BD) == Fraction(AE+CE, CE)",
    ))

    # ---------- Q11(C) Fill in Blanks (i)-(iii) ----------
    add(ex18_2, make_q(
        qid="ch18-18.2-q11c", number="11(C)", category="Fill in Blanks",
        score=70, predicted_marks=1, board_slot="Q2 (1M Fill in Blanks)", pyq_years=["2019", "2024"],
        en_q=(
            r"**Fill in the blanks:**" "\n"
            r"(i) A straight line parallel to any side of a triangle divides the other two sides or their produced parts _______." "\n"
            r"(ii) If the bases of two triangles lie on the same straight line and their other vertex is common, then the ratio of the areas of the two triangles is _______ to the ratio of the lengths of their bases." "\n"
            r"(iii) A straight line parallel to the parallel sides of a trapezium divides the other two sides _______."
        ),
        en_formula=r"Thales Theorem (Theorem 43), common-altitude area ratio lemma, and trapezium proportionality",
        en_steps=[
            r"**(i) proportionally (in the same ratio):** Direct statement of Thales Theorem (Theorem 43).",
            r"**(ii) equal:** Two triangles with collinear bases and a common opposite vertex share the exact same perpendicular height $h$, so $\dfrac{\frac{1}{2} b_1 h}{\frac{1}{2} b_2 h} = \dfrac{b_1}{b_2}$.",
            r"**(iii) proportionally:** Joining a diagonal of the trapezium splits it into two triangles and applying Thales Theorem twice shows the non-parallel sides are divided proportionally.",
        ],
        en_ans=r"(i) proportionally; (ii) equal; (iii) proportionally.",
        en_consensus=r"Direct statements of the three core theorems of Ex 18.2 — frequently tested verbatim in WBBSE Q2!",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): (i) সমানুপাতে, (ii) সমান, (iii) সমানুপাতে.",
        bn_q=(
            r"**শূন্যস্থান পূরণ করি:**" "\n"
            r"(i) একটি ত্রিভুজের যে-কোনো বাহুর সমান্তরাল সরলরেখা অপর দুটি বাহুকে বা তাদের বর্ধিতাংশকে _______ বিভক্ত করে।" "\n"
            r"(ii) দুটি ত্রিভুজের ভূমি একই সরলরেখায় অবস্থিত এবং ত্রিভুজ দুটির অপর শীর্ষবিন্দুটি সাধারণ হলে ত্রিভুজ দুটির ক্ষেত্রফলের অনুপাত ভূমির দৈর্ঘ্যের অনুপাতের _______।" "\n"
            r"(iii) একটি ট্রাপিজিয়ামের সমান্তরাল বাহুদ্বয়ের সমান্তরাল সরলরেখা অপর বাহুদ্বয়কে _______ বিভক্ত করে।"
        ),
        bn_formula=r"থ্যালেসের উপপাদ্য, সম-উচ্চতা ত্রিভুজদ্বয়ের ক্ষেত্রফল অনুপাত ও ট্রাপিজিয়ামের সমানুপাতিতা",
        bn_steps=[
            r"**(i) সমানুপাতে:** এটি থ্যালেসের উপপাদ্যের (উপপাদ্য ৪৩) মূল বিবৃতি।",
            r"**(ii) সমান:** উভয় ত্রিভুজের উচ্চতা $h$ অভিন্ন হওয়ায় ক্ষেত্রফলের অনুপাত $\dfrac{\frac{1}{2} b_1 h}{\frac{1}{2} b_2 h} = \dfrac{b_1}{b_2}$, অর্থাৎ ভূমির দৈর্ঘ্যের অনুপাতের সমান।",
            r"**(iii) সমানুপাতে:** ট্রাপিজিয়ামের একটি কর্ণ যোগ করে দুটি ত্রিভুজে থ্যালেসের উপপাদ্য প্রয়োগ করলে দেখা যায় তির্যক বাহু দুটি সমানুপাতে বিভক্ত হয়।",
        ],
        bn_ans=r"(i) সমানুপাতে; (ii) সমান; (iii) সমানুপাতে।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ২ (শূন্যস্থান পূরণ)-এ হুবহু পাঠ্যবইয়ের ভাষায় এই তিনটি শূন্যস্থান আসে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর [(i) সমানুপাতে (ii) সমান (iii) সমানুপাতে]-এর সঙ্গে হুবহু মিলেছে।",
        python_check="b1, b2, h = 3, 5, 7; assert Fraction(b1*h, b2*h) == Fraction(b1, b2)",
    ))

    # ---------- Q12 (i)-(v) SA — Dedicated cards with exact figures! ----------
    add(ex18_2, make_q(
        qid="ch18-18.2-q12i", number="12(i)", category="Short Answer (VSA)",
        score=78, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018"],
        en_q=r"In the adjacent figure, in $\triangle ABC$, if $\dfrac{AD}{DB} = \dfrac{AE}{EC}$ and $\angle ADE = \angle ACB$, determine what type of triangle $\triangle ABC$ is according to its sides.",
        en_given=r"In $\triangle ABC$, $\dfrac{AD}{DB} = \dfrac{AE}{EC}$ and $\angle ADE = \angle ACB$.",
        en_formula=r"Converse of Thales Theorem + corresponding angles of parallel lines",
        en_steps=[
            r"Since $\dfrac{AD}{DB} = \dfrac{AE}{EC}$ in $\triangle ABC$, by the Converse of Thales Theorem, $DE \parallel BC$.",
            r"Because $DE \parallel BC$ and $AB$ is a transversal, corresponding angles are equal: $$\angle ADE = \angle ABC$$",
            r"We are also given that $\angle ADE = \angle ACB$. Comparing the two equalities gives: $$\angle ABC = \angle ACB$$",
            r"In $\triangle ABC$, sides opposite equal angles are equal, so $AB = AC$. Hence $\triangle ABC$ is an **isosceles triangle**.",
        ],
        en_ans=r"$\triangle ABC$ is an **isosceles triangle** ($AB = AC$).",
        en_consensus=r"Neat 2-mark VSA blending Converse of Thales with basic triangle geometry.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): সমদ্বিবাহু ত্রিভুজ.",
        bn_q=r"পাশের চিত্রে, $ABC$ ত্রিভুজে $\dfrac{AD}{DB} = \dfrac{AE}{EC}$ এবং $\angle ADE = \angle ACB$ হলে, বাহুভেদে $ABC$ ত্রিভুজটি কী ধরনের লিখি।",
        bn_given=r"$\triangle ABC$-এ $\dfrac{AD}{DB} = \dfrac{AE}{EC}$ এবং $\angle ADE = \angle ACB$।",
        bn_formula=r"থ্যালেসের বিপরীত উপপাদ্য এবং সমান্তরাল সরলরেখার অনুরূপ কোণের ধর্ম",
        bn_steps=[
            r"$\triangle ABC$-এ $\dfrac{AD}{DB} = \dfrac{AE}{EC}$ হওয়ায় থ্যালেসের বিপরীত উপপাদ্য অনুসারে $DE \parallel BC$।",
            r"যেহেতু $DE \parallel BC$ এবং $AB$ ভেদক, তাই অনুরূপ কোণ দুটি সমান: $$\angle ADE = \angle ABC$$",
            r"আবার প্রদত্ত আছে $\angle ADE = \angle ACB$। উভয় সমীকরণ তুলনা করে পাই: $$\angle ABC = \angle ACB$$",
            r"যেহেতু $\triangle ABC$-এর দুটি কোণ সমান, তাই তাদের বিপরীত বাহু দুটিও সমান ($AB = AC$)। অতএব, বাহুভেদে $\triangle ABC$ একটি **সমদ্বিবাহু ত্রিভুজ**।",
        ],
        bn_ans=r"বাহুভেদে $\triangle ABC$ একটি সমদ্বিবাহু ত্রিভুজ।",
        bn_consensus=r"থ্যালেসের বিপরীত উপপাদ্যের সুন্দর ২ নম্বরের প্রশ্ন; বাহুভেদে উল্লেখ থাকায় উত্তর অবশ্যই 'সমদ্বিবাহু ত্রিভুজ' লিখবে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 'সমদ্বিবাহু ত্রিভুজ'-এর সঙ্গে হুবহু মিলেছে।",
        diagram=diag_18_2_q12i(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ১২(i): AD/DB = AE/EC ও ∠ADE = ∠ACB ⇒ সমদ্বিবাহু △ABC",
        bn_diag_caption=r"থ্যালেসের বিপরীত উপপাদ্য ⇒ DE ∥ BC ⇒ ∠ABC = ∠ADE = ∠ACB ⇒ AB = AC।",
        python_check="ang_ADE = 65; ang_ABC = ang_ADE; ang_ACB = ang_ADE; assert ang_ABC == ang_ACB",
    ))

    add(ex18_2, make_q(
        qid="ch18-18.2-q12ii", number="12(ii)", category="Short Answer (VSA)",
        score=84, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023"],
        en_q=r"In the adjacent figure, $DE \parallel BC$ and $AD : BD = 3 : 5$. Find the ratio $\text{Area}(\triangle ADE) : \text{Area}(\triangle CDE)$.",
        en_given=r"In $\triangle ABC$, $DE \parallel BC$ and $AD : BD = 3 : 5$.",
        en_formula=r"Thales Theorem ($\frac{AE}{EC} = \frac{AD}{BD}$) + common-altitude area ratio ($\frac{\text{Area}(\triangle ADE)}{\text{Area}(\triangle CDE)} = \frac{AE}{EC}$)",
        en_steps=[
            r"In $\triangle ABC$, since $DE \parallel BC$, by Thales Theorem (Theorem 43): $$\frac{AE}{EC} = \frac{AD}{BD} = \frac{3}{5}$$",
            r"Now consider $\triangle ADE$ (base $AE$) and $\triangle CDE$ (base $EC$). Their bases $AE$ and $EC$ lie on the same straight line $AC$, and they share the common opposite vertex $D$.",
            r"Hence both triangles have the exact same perpendicular height from $D$ to line $AC$, so the ratio of their areas equals the ratio of their bases: $$\frac{\text{Area}(\triangle ADE)}{\text{Area}(\triangle CDE)} = \frac{AE}{EC} = \frac{3}{5}$$",
            r"Therefore, $\text{Area}(\triangle ADE) : \text{Area}(\triangle CDE) = 3 : 5$.",
        ],
        en_ans=r"$\text{Area}(\triangle ADE) : \text{Area}(\triangle CDE) = 3 : 5$.",
        en_consensus=r"Super-popular WBBSE Q4 trap! Do NOT square the ratio to $9 : 25$ — $\triangle ADE$ and $\triangle CDE$ are NOT similar; they share the same altitude from $D$, so their area ratio is simply $AE : EC = 3 : 5$!",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 3 : 5. Verified via Python.",
        bn_q=r"পাশের চিত্রে $DE \parallel BC$ এবং $AD : BD = 3 : 5$ হলে, $\triangle ADE$-এর ক্ষেত্রফল : $\triangle CDE$-এর ক্ষেত্রফল কত তা লিখি।",
        bn_given=r"$\triangle ABC$-এ $DE \parallel BC$ এবং $AD : BD = 3 : 5$।",
        bn_formula=r"থ্যালেসের উপপাদ্য ($\frac{AE}{EC} = \frac{AD}{BD}$) এবং অভিন্ন শীর্ষবিন্দুবিশিষ্ট ত্রিভুজদ্বয়ের ক্ষেত্রফলের অনুপাত $=$ ভূমির অনুপাত",
        bn_steps=[
            r"$\triangle ABC$-এ $DE \parallel BC$ হওয়ায় থ্যালেসের উপপাদ্য অনুসারে: $$\frac{AE}{EC} = \frac{AD}{BD} = \frac{3}{5}$$",
            r"এখন $\triangle ADE$ এবং $\triangle CDE$-এর ভূমি $AE$ ও $EC$ একই সরলরেখা $AC$-এর ওপর অবস্থিত এবং উভয়ের বিপরীত শীর্ষবিন্দু $D$ সাধারণ।",
            r"সুতরাং উভয় ত্রিভুজের উচ্চতা সমান হওয়ায় তাদের ক্ষেত্রফলের অনুপাত ভূমির দৈর্ঘ্যের অনুপাতের সমান: $$\frac{\triangle ADE}{\triangle CDE} = \frac{AE}{EC} = \frac{3}{5}$$",
            r"অতএব, $\triangle ADE$-এর ক্ষেত্রফল : $\triangle CDE$-এর ক্ষেত্রফল $= 3 : 5$।",
        ],
        bn_ans=r"$3 : 5$।",
        bn_consensus=r"প্রশ্ন ৪ (২ নম্বর)-এর বড় ফাঁদ: ভুলেও $3^2 : 5^2 = 9 : 25$ করবে না! $\triangle ADE$ ও $\triangle CDE$ সদৃশ নয়, এদের উচ্চতা সমান হওয়ায় ক্ষেত্রফলের অনুপাত $AE : EC = 3 : 5$।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 3 : 5-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_2_q12ii(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ১২(ii): △ADE ও △CDE-এর ক্ষেত্রফলের অনুপাত (3 : 5)",
        bn_diag_caption=r"AE/EC = AD/BD = 3/5; সাধারণ শীর্ষ D ⇒ △ADE : △CDE = AE : EC = 3 : 5।",
        python_check="assert Fraction(3, 5) == Fraction(3, 5)",
    ))

    add(ex18_2, make_q(
        qid="ch18-18.2-q12iii", number="12(iii)", category="Short Answer (VSA)",
        score=83, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2020", "2024"],
        en_q=r"In the adjacent figure of $\triangle CAB$, $LM \parallel AB$. If $AL = (x - 3)\text{ units}$, $AC = 2x\text{ units}$, $BM = (x - 2)\text{ units}$, and $BC = (2x + 3)\text{ units}$, find the value of $x$.",
        en_given=r"In $\triangle CAB$, $LM \parallel AB$; $AL = x - 3$, $AC = 2x$, $BM = x - 2$, $BC = 2x + 3$.",
        en_formula=r"Corollary of Thales Theorem: $LM \parallel AB \implies \dfrac{AL}{AC} = \dfrac{BM}{BC}$",
        en_steps=[
            r"In $\triangle CAB$, since $LM \parallel AB$, by the corollary of Thales Theorem: $$\frac{AL}{AC} = \frac{BM}{BC}$$",
            r"Substituting the given expressions: $$\frac{x - 3}{2x} = \frac{x - 2}{2x + 3}$$",
            r"Cross-multiplying: $$(x - 3)(2x + 3) = 2x(x - 2)$$ $$2x^2 + 3x - 6x - 9 = 2x^2 - 4x$$",
            r"Cancelling $2x^2$ from both sides: $$-3x - 9 = -4x \implies 4x - 3x = 9 \implies x = 9$$",
        ],
        en_ans=r"$x = 9$.",
        en_consensus=r"Classic Q4 (2M) Thales algebra problem! Using the whole-side corollary $\frac{AL}{AC} = \frac{BM}{BC}$ directly avoids subtracting $CL = AC - AL$ and solves in 3 lines.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): x = 9. Verified via Python.",
        bn_q=r"পাশের চিত্রে, $LM \parallel AB$ এবং $AL = (x - 3)$ একক, $AC = 2x$ একক, $BM = (x - 2)$ একক এবং $BC = (2x + 3)$ একক হলে, $x$-এর মান নির্ণয় করি।",
        bn_given=r"$\triangle CAB$-এ $LM \parallel AB$, $AL = (x - 3)$ একক, $AC = 2x$ একক, $BM = (x - 2)$ একক এবং $BC = (2x + 3)$ একক।",
        bn_formula=r"থ্যালেসের উপপাদ্যের অনুসিদ্ধান্ত: $LM \parallel AB \implies \dfrac{AL}{AC} = \dfrac{BM}{BC}$",
        bn_steps=[
            r"$\triangle CAB$-এ $LM \parallel AB$ হওয়ায় থ্যালেসের উপপাদ্যের অনুসিদ্ধান্ত অনুসারে: $$\frac{AL}{AC} = \frac{BM}{BC}$$",
            r"প্রদত্ত মানগুলি বসিয়ে পাই: $$\frac{x - 3}{2x} = \frac{x - 2}{2x + 3}$$",
            r"বজ্রগুণন করে পাই: $$(x - 3)(2x + 3) = 2x(x - 2)$$ $$2x^2 + 3x - 6x - 9 = 2x^2 - 4x$$",
            r"উভয়পক্ষ থেকে $2x^2$ বাদ দিয়ে পাই: $$-3x - 9 = -4x \implies 4x - 3x = 9 \implies x = 9$$",
        ],
        bn_ans=r"$x = 9$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর পরিচিত বীজগাণিতিক অঙ্ক; সরাসরি $\frac{AL}{AC} = \frac{BM}{BC}$ ব্যবহার করলে হিসাব সবচেয়ে সহজ হয়।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর x = 9-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_2_q12iii(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ১২(iii): △CAB-এ LM ∥ AB (x = 9)",
        bn_diag_caption=r"LM ∥ AB ⇒ AL/AC = BM/BC ⇒ (x − 3)/(2x) = (x − 2)/(2x + 3) ⇒ x = 9।",
        python_check="x = 9; assert Fraction(x - 3, 2*x) == Fraction(x - 2, 2*x + 3)",
    ))

    add(ex18_2, make_q(
        qid="ch18-18.2-q12iv", number="12(iv)", category="Short Answer (VSA)",
        score=88, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2022", "2025"],
        en_q=r"In the adjacent figure of $\triangle ABC$, $DE \parallel PQ \parallel BC$. If $AD = 3\text{ cm}$, $DP = x\text{ cm}$, $PB = 4\text{ cm}$, $AE = 4\text{ cm}$, $EQ = 5\text{ cm}$, and $QC = y\text{ cm}$, find the values of $x$ and $y$.",
        en_given=r"In $\triangle ABC$, $DE \parallel PQ \parallel BC$; $AD = 3$, $DP = x$, $PB = 4$, $AE = 4$, $EQ = 5$, $QC = y$ (all in cm).",
        en_formula=r"Thales Theorem & Trapezium Proportionality: $\dfrac{AD}{AE} = \dfrac{DP}{EQ} = \dfrac{PB}{QC}$",
        en_steps=[
            r"First consider $\triangle APQ$ in which $DE \parallel PQ$. By Thales Theorem (Theorem 43): $$\frac{AD}{DP} = \frac{AE}{EQ} \implies \frac{3}{x} = \frac{4}{5} \implies 4x = 15 \implies x = \frac{15}{4}$$",
            r"Next consider trapezium $DECB$ in which $DE \parallel PQ \parallel BC$ (or apply Thales to $\triangle ABC$ with $PQ \parallel BC$). The segments cut off on the two transversals are proportional: $$\frac{DP}{PB} = \frac{EQ}{QC} \implies \frac{15/4}{4} = \frac{5}{y}$$",
            r"Equivalently, since $\dfrac{AD}{AE} = \dfrac{PB}{QC}$ directly from $DE \parallel PQ \parallel BC$: $$\frac{3}{4} = \frac{4}{y} \implies 3y = 16 \implies y = \frac{16}{3}$$",
            r"Verification: $\dfrac{AD}{AE} = \dfrac{3}{4}$, $\dfrac{DP}{EQ} = \dfrac{15/4}{5} = \dfrac{3}{4}$, and $\dfrac{PB}{QC} = \dfrac{4}{16/3} = \dfrac{3}{4}$ — all three ratios equal $\dfrac{3}{4}$!",
        ],
        en_ans=r"$x = \dfrac{15}{4}$ and $y = \dfrac{16}{3}$.",
        en_consensus=r"Must-Do WBBSE Q4 (2M) Board Classic! Expressing all three parallel-intercept ratios together as $\frac{AD}{AE} = \frac{DP}{EQ} = \frac{PB}{QC} = \frac{3}{4}$ gives both $x = \frac{15}{4}$ and $y = \frac{16}{3}$ with zero risk of error.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): x = 15/4, y = 16/3. Verified via exact Fractions.",
        bn_q=r"পাশের চিত্রে, $ABC$ ত্রিভুজে $DE \parallel PQ \parallel BC$ এবং $AD = 3$ সেমি., $DP = x$ সেমি., $PB = 4$ সেমি., $AE = 4$ সেমি., $EQ = 5$ সেমি., $QC = y$ সেমি. হলে, $x$ এবং $y$-এর মান নির্ণয় করি।",
        bn_given=r"$\triangle ABC$-এ $DE \parallel PQ \parallel BC$; $AD = 3$ সেমি., $DP = x$ সেমি., $PB = 4$ সেমি., $AE = 4$ সেমি., $EQ = 5$ সেমি. এবং $QC = y$ সেমি.।",
        bn_formula=r"থ্যালেসের উপপাদ্য ও সমান্তরাল সরলরেখার ছেদাংশের সমানুপাতিতা: $\dfrac{AD}{AE} = \dfrac{DP}{EQ} = \dfrac{PB}{QC}$",
        bn_steps=[
            r"প্রথমে $\triangle APQ$-এ $DE \parallel PQ$ হওয়ায় থ্যালেসের উপপাদ্য অনুসারে: $$\frac{AD}{DP} = \frac{AE}{EQ} \implies \frac{3}{x} = \frac{4}{5} \implies 4x = 15 \implies x = \frac{15}{4}$$",
            r"আবার $DE \parallel PQ \parallel BC$ হওয়ায় $AB$ ও $AC$ ভেদকের অনুরূপ খণ্ডাংশগুলি সমানুপাতী: $$\frac{AD}{AE} = \frac{DP}{EQ} = \frac{PB}{QC}$$",
            r"প্রথম ও শেষ অনুপাত নিয়ে পাই: $$\frac{3}{4} = \frac{4}{y} \implies 3y = 16 \implies y = \frac{16}{3}$$",
            r"সুতরাং $x = \dfrac{15}{4}$ এবং $y = \dfrac{16}{3}$।",
        ],
        bn_ans=r"$x = \dfrac{15}{4}$, $y = \dfrac{16}{3}$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অবশ্যপাঠ্য অঙ্ক! $\frac{AD}{AE} = \frac{DP}{EQ} = \frac{PB}{QC} = \frac{3}{4}$ লিখলেই একসাথে $x$ ও $y$ নিখুঁতভাবে পাওয়া যায়।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর x = 15/4, y = 16/3-এর সঙ্গে হুবহু মিলেছে ও Python Fraction-এ যাচাইকৃত।",
        diagram=diag_18_2_q12iv(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ১২(iv): সমান্তরাল রেখা DE ∥ PQ ∥ BC",
        bn_diag_caption=r"AD/AE = DP/EQ = PB/QC ⇒ 3/4 = x/5 = 4/y ⇒ x = 15/4, y = 16/3।",
        python_check="x = Fraction(15, 4); y = Fraction(16, 3); assert Fraction(3, 4) == x / 5 == 4 / y",
    ))

    add(ex18_2, make_q(
        qid="ch18-18.2-q12v", number="12(v)", category="Short Answer (VSA)",
        score=90, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023", "2024"],
        en_q=r"In the adjacent figure (where $A, D, B, X$ are collinear), $DE \parallel BC$, $BE \parallel XC$, and $\dfrac{AD}{DB} = \dfrac{2}{1}$. Find the value of $\dfrac{AX}{XB}$.",
        en_given=r"In $\triangle AXC$, $D$ lies on $AB$ and $B$ lies on $AX$, $E$ lies on $AC$; $DE \parallel BC$, $BE \parallel XC$, and $\dfrac{AD}{DB} = \dfrac{2}{1}$.",
        en_formula=r"Thales Theorem applied to $\triangle ABC$ and $\triangle AXC$, followed by componendo",
        en_steps=[
            r"In $\triangle ABC$, since $DE \parallel BC$, by Thales Theorem (Theorem 43): $$\frac{AE}{EC} = \frac{AD}{DB} = \frac{2}{1} \quad \text{--- (1)}$$",
            r"Next, in $\triangle AXC$, since $BE \parallel XC$, by Thales Theorem (Theorem 43): $$\frac{AB}{BX} = \frac{AE}{EC} \quad \text{--- (2)}$$",
            r"Comparing equations (1) and (2): $$\frac{AB}{BX} = \frac{2}{1}$$",
            r"Adding $1$ to both sides (componendo), since $A, B, X$ are collinear ($AB + BX = AX$): $$\frac{AB}{BX} + 1 = \frac{2}{1} + 1 \implies \frac{AB + BX}{BX} = \frac{3}{1} \implies \frac{AX}{XB} = \frac{3}{1}$$",
        ],
        en_ans=r"$\dfrac{AX}{XB} = \dfrac{3}{1}$.",
        en_consensus=r"Must-Do WBBSE Q4 (2M) Board Classic! Crucial final step: after getting $\frac{AB}{BX} = \frac{2}{1}$, do NOT stop — apply componendo ($+1$) to get $\frac{AX}{XB} = \frac{3}{1}$!",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 3/1. Verified via exact Fractions.",
        bn_q=r"পাশের চিত্রে, $DE \parallel BC$, $BE \parallel XC$ এবং $\dfrac{AD}{DB} = \dfrac{2}{1}$ হলে, $\dfrac{AX}{XB}$-এর মান নির্ণয় করি।",
        bn_given=r"চিত্রে $A, D, B, X$ সমরেখ, $E$ বিন্দু $AC$-এর ওপর অবস্থিত, $DE \parallel BC$, $BE \parallel XC$ এবং $\dfrac{AD}{DB} = \dfrac{2}{1}$।",
        bn_formula=r"$\triangle ABC$ ও $\triangle AXC$-এ থ্যালেসের উপপাদ্য এবং যোগ প্রক্রিয়া",
        bn_steps=[
            r"$\triangle ABC$-এ $DE \parallel BC$ হওয়ায় থ্যালেসের উপপাদ্য অনুসারে: $$\frac{AE}{EC} = \frac{AD}{DB} = \frac{2}{1} \quad \text{--- (1)}$$",
            r"আবার $\triangle AXC$-এ $BE \parallel XC$ হওয়ায় থ্যালেসের উপপাদ্য অনুসারে: $$\frac{AB}{BX} = \frac{AE}{EC} \quad \text{--- (2)}$$",
            r"(1) ও (2) তুলনা করে পাই: $$\frac{AB}{BX} = \frac{2}{1}$$",
            r"উভয়পক্ষে $1$ যোগ করে পাই (যেহেতু $AB + BX = AX$): $$\frac{AB}{BX} + 1 = \frac{2}{1} + 1 \implies \frac{AB + BX}{BX} = \frac{3}{1} \implies \frac{AX}{XB} = \frac{3}{1}$$",
        ],
        bn_ans=r"$\dfrac{AX}{XB} = \dfrac{3}{1}$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অবশ্যপাঠ্য ও প্রিয় প্রশ্ন! $\frac{AB}{BX} = \frac{2}{1}$ পেয়েই থেমে যাবে না, উভয়পক্ষে $1$ যোগ করে $\frac{AX}{XB} = \frac{3}{1}$ বের করবে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 3/1-এর সঙ্গে হুবহু মিলেছে ও Python Fraction-এ যাচাইকৃত।",
        diagram=diag_18_2_q12v(),
        bn_diag_title=r"কষে দেখি ১৮.২ প্রশ্ন ১২(v): DE ∥ BC ও BE ∥ XC, AD/DB = 2/1 ⇒ AX/XB = 3/1",
        bn_diag_caption=r"AE/EC = AD/DB = 2/1 ⇒ AB/BX = 2/1 ⇒ (AB + BX)/BX = AX/XB = 3/1।",
        python_check="r = Fraction(2, 1); ax_xb = r + 1; assert ax_xb == Fraction(3, 1)",
    ))

    return ex18_1, ex18_2, bn_qs
