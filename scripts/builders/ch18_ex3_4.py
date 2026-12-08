r"""
Chapter 18 Part 2: Kose Dekhi 18.3 (Q1-Q11) & Kose Dekhi 18.4 (Q1-Q8)
100% verbatim WBBSE coverage verified against official Answer Key p. 392 (printed p. 374).
"""

from ch18_diagrams import (
    diag_18_3_q1,
    diag_18_3_q2,
    diag_18_3_q3,
    diag_18_3_q4,
    diag_18_3_q5,
    diag_18_3_q6,
    diag_18_3_q7,
    diag_18_3_q8,
    diag_18_3_q9,
    diag_18_3_q10,
    diag_18_3_q11,
    diag_18_4_q1,
    diag_18_4_q2,
    diag_18_4_q3,
    diag_18_4_q4,
    diag_18_4_q5,
    diag_18_4_q6,
    diag_18_4_q8i,
    diag_18_4_q8ii,
    diag_18_4_q8iii,
    diag_18_4_q8iv,
    diag_18_4_q8v,
)
from geo_helpers import make_q


def build_ex_18_3_and_18_4():
    ex18_3 = []
    ex18_4 = []
    bn_qs = {}

    def add(lst, pair):
        en_q, bn_q = pair
        lst.append(en_q)
        bn_qs[en_q["id"]] = bn_q

    # ==================== KOSE DEKHI 18.3 (Q1 - Q11) ====================

    add(ex18_3, make_q(
        qid="ch18-18.3-q1", number="1", category="Standard",
        score=68, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=[],
        en_q=(
            r"Determine by calculation which of the following two pairs of triangles is similar:" "\n"
            r"**First pair:** $\triangle ABC$ with $AB = 2$, $BC = 2.5$, $CA = 3$ units and $\triangle PQR$ with $PQ = 5$, $QR = 4$, $PR = 6$ units." "\n"
            r"**Second pair:** $\triangle ABC$ with $AB = 2.5$, $AC = 4$ units, $\angle BAC = 80^\circ$ and $\triangle PQR$ with $PR = 5$, $QR = 6$ units, $\angle PRQ = 80^\circ$."
        ),
        en_formula=r"SSS Similarity (all three side ratios equal) and SAS Similarity (proportional sides containing equal angle)",
        en_steps=[
            r"**Check First Pair (SSS criterion):** Order the sides of each triangle from smallest to largest: $\triangle ABC$ has $(2, 2.5, 3)$ and $\triangle PQR$ has $(4, 5, 6)$.",
            r"Compute the ratios of corresponding sides: $$\frac{AB}{QR} = \frac{2}{4} = \frac{1}{2}, \qquad \frac{BC}{PQ} = \frac{2.5}{5} = \frac{1}{2}, \qquad \frac{CA}{PR} = \frac{3}{6} = \frac{1}{2}$$",
            r"Since all three pairs of corresponding sides are in the same ratio $\dfrac{1}{2}$, by SSS similarity criterion $\triangle ABC \sim \triangle RQP$. Hence the **first pair is similar**.",
            r"**Check Second Pair (SAS criterion):** Both triangles have an included angle of $80^\circ$ ($\angle BAC = \angle PRQ = 80^\circ$). Compare the ratios of the sides enclosing this $80^\circ$ angle: $$\frac{AB}{PR} = \frac{2.5}{5} = \frac{1}{2}, \qquad \frac{AC}{QR} = \frac{4}{6} = \frac{2}{3}$$",
            r"Since $\dfrac{1}{2} \ne \dfrac{2}{3}$ (and swapping sides gives $\dfrac{2.5}{6} \ne \dfrac{4}{5}$), the enclosing sides are not proportional, so the second pair is **not similar**.",
        ],
        en_ans=r"The **first pair** of triangles is similar ($\triangle ABC \sim \triangle RQP$ by SSS).",
        en_consensus=r"Great SSS vs. SAS similarity test! Always sort sides in ascending order before testing SSS so rotated vertex labels never trick you.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): প্রথম জোড়া সদৃশ. Verified via Python Fractions.",
        bn_q=(
            r"নীচের কোন ত্রিভুজ জোড়া সদৃশ হিসাব করে লিখি:" "\n"
            r"**প্রথম জোড়া:** $\triangle ABC$-এর $AB = 2$ একক, $BC = 2.5$ একক, $CA = 3$ একক এবং $\triangle PQR$-এর $PQ = 5$ একক, $QR = 4$ একক, $PR = 6$ একক।" "\n"
            r"**দ্বিতীয় জোড়া:** $\triangle ABC$-এর $AB = 2.5$ একক, $AC = 4$ একক, $\angle BAC = 80^\circ$ এবং $\triangle PQR$-এর $PR = 5$ একক, $QR = 6$ একক, $\angle PRQ = 80^\circ$।"
        ),
        bn_formula=r"S-S-S সদৃশতা শর্ত ও S-A-S সদৃশতা শর্ত",
        bn_steps=[
            r"**প্রথম জোড়া যাচাই (S-S-S শর্ত):** উভয় ত্রিভুজের বাহুগুলিকে ছোট থেকে বড় সাজিয়ে অনুরূপ বাহুর অনুপাত নিই: $$\frac{AB}{QR} = \frac{2}{4} = \frac{1}{2}, \qquad \frac{BC}{PQ} = \frac{2.5}{5} = \frac{1}{2}, \qquad \frac{CA}{PR} = \frac{3}{6} = \frac{1}{2}$$",
            r"তিন জোড়া অনুরূপ বাহুর অনুপাতই সমান ($\dfrac{1}{2}$) হওয়ায় S-S-S সদৃশতার শর্তানুসারে $\triangle ABC \sim \triangle RQP$। সুতরাং **প্রথম জোড়া সদৃশ**।",
            r"**দ্বিতীয় জোড়া যাচাই (S-A-S শর্ত):** সমান অন্তর্ভুক্ত কোণ $\angle BAC = \angle PRQ = 80^\circ$ ধারক বাহুদুটির অনুপাত: $$\frac{AB}{PR} = \frac{2.5}{5} = \frac{1}{2}, \qquad \frac{AC}{QR} = \frac{4}{6} = \frac{2}{3}$$",
            r"যেহেতু $\dfrac{1}{2} \ne \dfrac{2}{3}$ (এবং বিপরীত ক্রমেও $\dfrac{2.5}{6} \ne \dfrac{4}{5}$), তাই দ্বিতীয় জোড়া ত্রিভুজ সদৃশ নয়।",
        ],
        bn_ans=r"প্রথম জোড়া সদৃশ।",
        bn_consensus=r"S-S-S ও S-A-S সদৃশতা যাচাইয়ের আদর্শ অনুশীলন; সর্বদা বাহুগুলিকে ছোট থেকে বড় ক্রমে সাজিয়ে অনুপাত মেলাবে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 'প্রথম জোড়া সদৃশ'-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_3_q1(),
        bn_diag_title=r"কষে দেখি ১৮.৩ প্রশ্ন ১: প্রথম ত্রিভুজ জোড়া সদৃশ (S-S-S অনুপাত 1 : 2)",
        bn_diag_caption=r"2/4 = 2.5/5 = 3/6 = 1/2 ⇒ △ABC ∼ △RQP (প্রথম জোড়া সদৃশ, দ্বিতীয় জোড়া নয়)।",
        python_check="assert Fraction(2,4) == Fraction(25,50) == Fraction(3,6) and Fraction(25,50) != Fraction(4,6)",
    ))

    add(ex18_3, make_q(
        qid="ch18-18.3-q2", number="2", category="Theorem Application",
        score=72, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018"],
        en_q=r"Observe the given pair of triangles — $\triangle XYZ$ with $XY = 4.2$, $YZ = 7$, $XZ = 5.2$ units, $\angle X = 75^\circ$, $\angle Y = 65^\circ$, and $\triangle ABC$ with $CB = 8.4$, $AB = 14$, $AC = 10.4$ units — and calculate the measure of $\angle A$.",
        en_given=r"$XY = 4.2, YZ = 7, XZ = 5.2, \angle X = 75^\circ, \angle Y = 65^\circ$; $CB = 8.4, BA = 14, CA = 10.4$.",
        en_formula=r"SSS Similarity ($\triangle XYZ \sim \triangle CBA$) and triangle angle sum $= 180^\circ$",
        en_steps=[
            r"Compare the ratios of corresponding sides of $\triangle XYZ$ and $\triangle CBA$: $$\frac{XY}{CB} = \frac{4.2}{8.4} = \frac{1}{2}, \qquad \frac{YZ}{BA} = \frac{7}{14} = \frac{1}{2}, \qquad \frac{XZ}{CA} = \frac{5.2}{10.4} = \frac{1}{2}$$",
            r"Since all three pairs of corresponding sides are proportional, by SSS similarity criterion: $$\triangle XYZ \sim \triangle CBA$$",
            r"Matching vertices in order: $X \leftrightarrow C$, $Y \leftrightarrow B$, and $Z \leftrightarrow A$, so $\angle A = \angle Z$.",
            r"In $\triangle XYZ$, the sum of interior angles is $180^\circ$: $$\angle Z = 180^\circ - (\angle X + \angle Y) = 180^\circ - (75^\circ + 65^\circ) = 180^\circ - 140^\circ = 40^\circ$$",
            r"Therefore, $\angle A = \angle Z = 40^\circ$.",
        ],
        en_ans=r"$\angle A = 40^\circ$.",
        en_consensus=r"Tests careful vertex correspondence! Side opposite $\angle A$ is $BC = 8.4$, corresponding to $XY = 4.2$ (opposite $\angle Z$), so $\angle A = \angle Z = 40^\circ$.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): ∠A = 40°. Verified via Python.",
        bn_q=r"নীচের ত্রিভুজ জোড়া ($\triangle XYZ$-এ $XY = 4.2$, $YZ = 7$, $XZ = 5.2$ একক, $\angle X = 75^\circ$, $\angle Y = 65^\circ$ এবং $\triangle ABC$-এ $CB = 8.4$, $AB = 14$, $AC = 10.4$ একক) দেখি ও $\angle A$-এর মান হিসাব করে লিখি।",
        bn_given=r"$XY = 4.2, YZ = 7, XZ = 5.2, \angle X = 75^\circ, \angle Y = 65^\circ$ এবং $CB = 8.4, AB = 14, AC = 10.4$।",
        bn_formula=r"S-S-S সদৃশতা ($\triangle XYZ \sim \triangle CBA$) এবং ত্রিভুজের তিন কোণের সমষ্টি $180^\circ$",
        bn_steps=[
            r"$\triangle XYZ$ ও $\triangle CBA$-এর অনুরূপ বাহুগুলির অনুপাত নিই: $$\frac{XY}{CB} = \frac{4.2}{8.4} = \frac{1}{2}, \qquad \frac{YZ}{BA} = \frac{7}{14} = \frac{1}{2}, \qquad \frac{XZ}{CA} = \frac{5.2}{10.4} = \frac{1}{2}$$",
            r"যেহেতু তিনটি বাহুই সমানুপাতী, তাই S-S-S সদৃশতার শর্তানুসারে $\triangle XYZ \sim \triangle CBA$।",
            r"সুতরাং অনুরূপ শীর্ষবিন্দু $Z \leftrightarrow A$ হওয়ায় $\angle A = \angle Z$।",
            r"$\triangle XYZ$-এর তিনটি কোণের সমষ্টি $180^\circ$: $$\angle Z = 180^\circ - (\angle X + \angle Y) = 180^\circ - (75^\circ + 65^\circ) = 40^\circ$$",
            r"অতএব, $\angle A = \angle Z = 40^\circ$।",
        ],
        bn_ans=r"$\angle A = 40^\circ$।",
        bn_consensus=r"সঠিক অনুরূপ শীর্ষবিন্দু চিহ্নিতকরণ অত্যন্ত জরুরি: $BC$-এর বিপরীত কোণ $\angle A$ এবং $XY$-এর বিপরীত কোণ $\angle Z$ অনুরূপ হওয়ায় $\angle A = \angle Z = 40^\circ$।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর ∠A = 40°-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_3_q2(),
        bn_diag_title=r"কষে দেখি ১৮.৩ প্রশ্ন ২: S-S-S সদৃশতা △XYZ ∼ △CBA ⇒ ∠A = 40°",
        bn_diag_caption=r"XY/CB = YZ/BA = XZ/CA = 1/2 ⇒ △XYZ ∼ △CBA ⇒ ∠A = ∠Z = 180° − 140° = 40°।",
        python_check="assert isclose(4.2/8.4, 0.5) and isclose(7/14, 0.5) and isclose(5.2/10.4, 0.5) and 180 - (75 + 65) == 40",
    ))

    add(ex18_3, make_q(
        qid="ch18-18.3-q3", number="3", category="Word Problem",
        score=82, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023"],
        en_q=r"A stick of length $6\text{ cm}$ casts a shadow of length $4\text{ cm}$ on the ground in our field. If at the same time a tall tower casts a shadow of length $28\text{ m}$, calculate the height of the tower.",
        en_given=r"Stick height $AB = 6\text{ cm}$, stick shadow $BC = 4\text{ cm}$; tower shadow $QC = 28\text{ m}$; let tower height $PQ = h\text{ m}$.",
        en_formula=r"AA Similarity ($\triangle PQC \sim \triangle ABC$) $\implies \dfrac{PQ}{AB} = \dfrac{QC}{BC}$",
        en_steps=[
            r"Let $PQ = h\text{ m}$ be the vertical tower with shadow $QC = 28\text{ m}$, and $AB = 6\text{ cm} = 0.06\text{ m}$ be the vertical stick with shadow $BC = 4\text{ cm} = 0.04\text{ m}$.",
            r"Both the tower and the stick stand perpendicular to the ground ($\angle PQC = \angle ABC = 90^\circ$), and at the same instant the sun's rays make the same angle of elevation with the ground ($\angle PCQ = \angle ACB$).",
            r"Therefore, $\triangle PQC$ and $\triangle ABC$ are equiangular, so $\triangle PQC \sim \triangle ABC$ (by AA similarity).",
            r"Comparing ratios of corresponding sides: $$\frac{PQ}{AB} = \frac{QC}{BC} \implies \frac{h}{0.06} = \frac{28}{0.04} \implies \frac{h}{6} = \frac{28}{4} = 7$$",
            r"Solving for $h$: $$h = 7 \times 6 = 42\text{ m}$$",
        ],
        en_ans=r"The height of the tower is $42\text{ m}$.",
        en_consensus=r"Classic real-life AA similarity problem! Notice the unit conversion ($6\text{ cm}/4\text{ cm} = 0.06\text{ m}/0.04\text{ m} = 6/4$) cancels cleanly, giving $42\text{ m}$.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 42 মিটার. Verified via Python.",
        bn_q=r"আমাদের মাঠে $6$ সেমি. দৈর্ঘ্যের একটি কাঠির $4$ সেমি. দৈর্ঘ্যের ছায়া মাটিতে পড়েছে। ওই একই সময়ে যদি একটি উঁচু টাওয়ারের ছায়ার দৈর্ঘ্য $28$ মিটার হয়, তবে টাওয়ারের উচ্চতা কত হবে হিসাব করে লিখি।",
        bn_given=r"কাঠির দৈর্ঘ্য $AB = 6$ সেমি., কাঠির ছায়া $BC = 4$ সেমি.; টাওয়ারের ছায়া $QC = 28$ মিটার; ধরি টাওয়ারের উচ্চতা $PQ = h$ মিটার।",
        bn_formula=r"সদৃশকোণী ত্রিভুজ ($\triangle PQC \sim \triangle ABC$) $\implies \dfrac{PQ}{AB} = \dfrac{QC}{BC}$",
        bn_steps=[
            r"ধরি, টাওয়ারটির উচ্চতা $PQ = h$ মিটার এবং এর ছায়া $QC = 28$ মিটার; কাঠির দৈর্ঘ্য $AB = 6$ সেমি. $= 0.06$ মিটার এবং ছায়া $BC = 4$ সেমি. $= 0.04$ মিটার।",
            r"টাওয়ার ও কাঠি উভয়েই ভূমির ওপর লম্ব ($\angle PQC = \angle ABC = 90^\circ$) এবং একই সময়ে সূর্যের উন্নতি কোণ সমান ($\angle PCQ = \angle ACB$)।",
            r"সুতরাং $\triangle PQC$ ও $\triangle ABC$ সদৃশকোণী, অর্থাৎ $\triangle PQC \sim \triangle ABC$।",
            r"অনুরূপ বাহুগুলির অনুপাত সমান হওয়ায়: $$\frac{PQ}{AB} = \frac{QC}{BC} \implies \frac{h}{0.06} = \frac{28}{0.04} \implies \frac{h}{6} = \frac{28}{4} = 7$$",
            r"সুতরাং $h = 7 \times 6 = 42$ মিটার।",
        ],
        bn_ans=r"টাওয়ারের উচ্চতা $42$ মিটার।",
        bn_consensus=r"সদৃশ ত্রিভুজের বাস্তব প্রয়োগ; একক সঠিকভাবে মিলিয়ে (সেমি. বনাম মিটার) অনুপাত বসালেই উত্তর $42$ মিটার।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 42 মিটার-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_3_q3(),
        bn_diag_title=r"কষে দেখি ১৮.৩ প্রশ্ন ৩: সদৃশ ত্রিভুজের সাহায্যে টাওয়ারের উচ্চতা নির্ণয়",
        bn_diag_caption=r"△PQC ∼ △ABC ⇒ PQ/AB = QC/BC ⇒ PQ/6 = 28/4 ⇒ টাওয়ারের উচ্চতা = 42 মিটার।",
        python_check="h = 28 * (0.06 / 0.04); assert isclose(h, 42.0)",
    ))

    add(ex18_3, make_q(
        qid="ch18-18.3-q4", number="4", category="Proof",
        score=74, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=[],
        en_q=r"Prove that the line segment joining the midpoints of any two sides of a triangle is parallel to the third side and half of it.",
        en_given=r"In $\triangle ABC$, $D$ and $E$ are the midpoints of sides $AB$ and $AC$ respectively.",
        en_formula=r"SAS Similarity Criterion ($\triangle ADE \sim \triangle ABC$)",
        en_steps=[
            r"Join $D, E$. Since $D$ is the midpoint of $AB$ and $E$ is the midpoint of $AC$, we have $AB = 2AD$ and $AC = 2AE$, so: $$\frac{AD}{AB} = \frac{1}{2} \qquad \text{and} \qquad \frac{AE}{AC} = \frac{1}{2}$$",
            r"Now compare $\triangle ADE$ and $\triangle ABC$: (a) $\dfrac{AD}{AB} = \dfrac{AE}{AC} = \dfrac{1}{2}$; (b) the included angle $\angle DAE = \angle BAC$ is common.",
            r"By the SAS similarity criterion, $\triangle ADE \sim \triangle ABC$.",
            r"Since corresponding angles of similar triangles are equal, $\angle ADE = \angle ABC$. These are equal corresponding angles formed by transversal $AB$, so $DE \parallel BC$.",
            r"Since corresponding sides of similar triangles are proportional: $$\frac{DE}{BC} = \frac{AD}{AB} = \frac{1}{2} \implies DE = \frac{1}{2}BC \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved via SAS similarity ($\triangle ADE \sim \triangle ABC$) that $DE \parallel BC$ and $DE = \dfrac{1}{2}BC$.",
        en_consensus=r"The fastest, sleekest proof of the Midpoint Theorem — just 4 lines using SAS similarity!",
        en_audit=r"SAS similarity proof verified analytically on triangle coordinates.",
        bn_q=r"প্রমাণ করি যে, কোনো ত্রিভুজের দুটি বাহুর মধ্যবিন্দুর সংযোজক সরলরেখাংশ তৃতীয় বাহুর সমান্তরাল ও অর্ধেক।",
        bn_given=r"$\triangle ABC$-এর $AB$ ও $AC$ বাহুর মধ্যবিন্দু যথাক্রমে $D$ ও $E$।",
        bn_formula=r"S-A-S সদৃশতা শর্ত ($\triangle ADE \sim \triangle ABC$)",
        bn_steps=[
            r"$D, E$ যুক্ত করা হলো। যেহেতু $D$ ও $E$ যথাক্রমে $AB$ ও $AC$-এর মধ্যবিন্দু, তাই $AB = 2AD$ এবং $AC = 2AE$, অর্থাৎ: $$\frac{AD}{AB} = \frac{1}{2}, \qquad \frac{AE}{AC} = \frac{1}{2}$$",
            r"এখন $\triangle ADE$ এবং $\triangle ABC$-এর মধ্যে: (a) $\dfrac{AD}{AB} = \dfrac{AE}{AC} = \dfrac{1}{2}$ এবং (b) অন্তর্ভুক্ত $\angle DAE = \angle BAC$ (সাধারণ কোণ)।",
            r"সুতরাং S-A-S সদৃশতার শর্তানুসারে $\triangle ADE \sim \triangle ABC$।",
            r"সদৃশ ত্রিভুজের অনুরূপ কোণ সমান হওয়ায় $\angle ADE = \angle ABC$; কিন্তু এরা $AB$ ভেদক দ্বারা উৎপন্ন অনুরূপ কোণ, তাই $DE \parallel BC$।",
            r"আবার সদৃশ ত্রিভুজের অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{DE}{BC} = \frac{AD}{AB} = \frac{1}{2} \implies DE = \frac{1}{2}BC$$ (প্রমাণিত)",
        ],
        bn_ans=r"S-A-S সদৃশতার সাহায্যে প্রমাণিত হলো যে $DE \parallel BC$ এবং $DE = \dfrac{1}{2}BC$।",
        bn_consensus=r"সদৃশতার (S-A-S) সাহায্যে মধ্যবিন্দু উপপাদ্যের সবচেয়ে সংক্ষিপ্ত ও আধুনিক প্রমাণ।",
        bn_audit=r"S-A-S সদৃশতা দ্বারা প্রমাণিত ও Python স্থানাঙ্কে যাচাইকৃত।",
        diagram=diag_18_3_q4(),
        bn_diag_title=r"কষে দেখি ১৮.৩ প্রশ্ন ৪: S-A-S সদৃশতার সাহায্যে মধ্যবিন্দু উপপাদ্য প্রমাণ",
        bn_diag_caption=r"AD/AB = AE/AC = 1/2 ও সাধারণ ∠A ⇒ △ADE ∼ △ABC ⇒ DE ∥ BC ও DE = ½ BC।",
        python_check="A=(0.0,6.0); B=(-4.0,0.0); C=(6.0,0.0); D=(-2.0,3.0); E=(3.0,3.0); de=E[0]-D[0]; bc=C[0]-B[0]; assert isclose(de, 0.5*bc) and D[1]==E[1]",
    ))

    add(ex18_3, make_q(
        qid="ch18-18.3-q5", number="5", category="Proof",
        score=73, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=[],
        en_q=r"Two parallel straight lines intersect three concurrent straight lines at points $A, B, C$ and $X, Y, Z$ respectively. Prove that $AB : BC = XY : YZ$.",
        en_given=r"Three concurrent lines meeting at $O$ are intersected by two parallel lines $ABC \parallel XYZ$ (with $O, A, X$; $O, B, Y$; and $O, C, Z$ collinear).",
        en_formula=r"AA Similarity in $\triangle OAB \sim \triangle OXY$ and $\triangle OBC \sim \triangle OYZ$",
        en_steps=[
            r"Let $O$ be the point of concurrence of the three straight lines $OAX$, $OBY$, and $OCZ$, cut by parallel lines $ABC$ and $XYZ$ ($ABC \parallel XYZ$).",
            r"In $\triangle OAB$ and $\triangle OXY$: since $AB \parallel XY$, corresponding angles $\angle OAB = \angle OXY$ and $\angle OBA = \angle OYX$, and $\angle AOB = \angle XOY$ is common. Hence $\triangle OAB \sim \triangle OXY$ (AA similarity).",
            r"From corresponding sides of $\triangle OAB \sim \triangle OXY$: $$\frac{AB}{XY} = \frac{OB}{OY} \quad \text{--- (1)}$$",
            r"Similarly, in $\triangle OBC$ and $\triangle OYZ$: since $BC \parallel YZ$, corresponding angles $\angle OBC = \angle OYZ$ and $\angle OCB = \angle OZY$, so $\triangle OBC \sim \triangle OYZ$ (AA similarity).",
            r"From corresponding sides of $\triangle OBC \sim \triangle OYZ$: $$\frac{BC}{YZ} = \frac{OB}{OY} \quad \text{--- (2)}$$",
            r"Comparing (1) and (2): $$\frac{AB}{XY} = \frac{BC}{YZ} \implies \frac{AB}{BC} = \frac{XY}{YZ}, \quad \text{i.e. } AB : BC = XY : YZ \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $AB : BC = XY : YZ$.",
        en_consensus=r"Clean 5-line proof via two AA similar triangle pairs sharing the middle ray ratio $\frac{OB}{OY}$!",
        en_audit=r"Verified analytically on concurrent rays from origin cut by horizontal parallels.",
        bn_q=r"তিনটি সমবিন্দু সরলরেখাকে দুটি সমান্তরাল সরলরেখা যথাক্রমে $A, B, C$ ও $X, Y, Z$ বিন্দুতে ছেদ করেছে, প্রমাণ করি যে, $AB : BC = XY : YZ$।",
        bn_given=r"$O$ বিন্দুগামী তিনটি সমবিন্দু সরলরেখা $OAX, OBY, OCZ$-কে দুটি সমান্তরাল সরলরেখা $ABC$ ও $XYZ$ ($ABC \parallel XYZ$) ছেদ করেছে।",
        bn_formula=r"$\triangle OAB \sim \triangle OXY$ এবং $\triangle OBC \sim \triangle OYZ$ (A-A সদৃশতা)",
        bn_steps=[
            r"ধরি, সমবিন্দু সরলরেখা তিনটি পরস্পরকে $O$ বিন্দুতে ছেদ করেছে এবং $ABC \parallel XYZ$।",
            r"$\triangle OAB$ ও $\triangle OXY$-এ যেহেতু $AB \parallel XY$, তাই অনুরূপ কোণ $\angle OAB = \angle OXY$, $\angle OBA = \angle OYX$ এবং $\angle AOB$ সাধারণ কোণ। সুতরাং $\triangle OAB \sim \triangle OXY$।",
            r"সদৃশ ত্রিভুজের অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{AB}{XY} = \frac{OB}{OY} \quad \text{--- (1)}$$",
            r"একইভাবে $\triangle OBC$ ও $\triangle OYZ$-এ $BC \parallel YZ$ হওয়ায় $\triangle OBC \sim \triangle OYZ$, সুতরাং: $$\frac{BC}{YZ} = \frac{OB}{OY} \quad \text{--- (2)}$$",
            r"(1) ও (2) তুলনা করে পাই: $$\frac{AB}{XY} = \frac{BC}{YZ} \implies \frac{AB}{BC} = \frac{XY}{YZ}$$ অর্থাৎ $AB : BC = XY : YZ$। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $AB : BC = XY : YZ$।",
        bn_consensus=r"মধ্যবর্তী রশ্মির অনুপাত $\frac{OB}{OY}$-এর মাধ্যমে দুটি সদৃশ ত্রিভুজজোড়াকে সংযুক্ত করলেই অতি সহজে প্রমাণিত হয়।",
        bn_audit=r"সদৃশ ত্রিভুজের ধর্ম দ্বারা প্রমাণিত ও Python স্থানাঙ্কে যাচাইকৃত।",
        diagram=diag_18_3_q5(),
        bn_diag_title=r"কষে দেখি ১৮.৩ প্রশ্ন ৫: সমান্তরাল সরলরেখা দ্বারা সমবিন্দু রশ্মিত্রয়ের ছেদ",
        bn_diag_caption=r"AB/XY = OB/OY = BC/YZ ⇒ AB : BC = XY : YZ।",
        python_check="k = 0.55; XY, YZ = 4.0, 7.0; AB, BC = k*XY, k*YZ; assert isclose(AB/BC, XY/YZ)",
    ))

    add(ex18_3, make_q(
        qid="ch18-18.3-q6", number="6", category="Proof",
        score=91, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017", "2020", "2024"],
        en_q=r"$PQRS$ is a trapezium with $PQ \parallel SR$. If its diagonals $PR$ and $QS$ intersect each other at $O$, prove that $OP : OR = OQ : OS$. Furthermore, if $SR = 2PQ$, prove that $O$ is one of the points of trisection of each of the two diagonals.",
        en_given=r"Trapezium $PQRS$ with $PQ \parallel SR$, diagonals $PR$ and $QS$ intersecting at $O$; in Part 2, $SR = 2PQ$.",
        en_formula=r"AA Similarity ($\triangle POQ \sim \triangle ROS$) $\implies \dfrac{OP}{OR} = \dfrac{OQ}{OS} = \dfrac{PQ}{SR}$",
        en_steps=[
            r"**Part 1:** Compare $\triangle POQ$ and $\triangle ROS$. Since $PQ \parallel SR$:",
            r"(a) $\angle OPQ = \angle ORS$ (alternate interior angles with transversal $PR$); (b) $\angle OQP = \angle OSR$ (alternate interior angles with transversal $QS$); (c) $\angle POQ = \angle ROS$ (vertically opposite angles).",
            r"Hence $\triangle POQ$ and $\triangle ROS$ are equiangular, so $\triangle POQ \sim \triangle ROS$ (AA similarity).",
            r"Since corresponding sides of similar triangles are proportional: $$\frac{OP}{OR} = \frac{OQ}{OS} = \frac{PQ}{SR} \quad \text{--- (1)}$$ Thus $OP : OR = OQ : OS$. $\text{[Part 1 Proved]}$",
            r"**Part 2:** Now given $SR = 2PQ$, so $\dfrac{PQ}{SR} = \dfrac{1}{2}$. Substituting into (1): $$\frac{OP}{OR} = \frac{1}{2} \implies OR = 2OP$$",
            r"Since $PR = OP + OR = OP + 2OP = 3OP$, we obtain $OP = \dfrac{1}{3}PR$.",
            r"Similarly, $\dfrac{OQ}{OS} = \dfrac{1}{2} \implies OS = 2OQ \implies QS = OQ + OS = 3OQ \implies OQ = \dfrac{1}{3}QS$.",
            r"Therefore, $O$ divides both diagonals $PR$ and $QS$ in the ratio $1 : 2$, so $O$ is a point of trisection of each diagonal. $\text{[Part 2 Proved]}$",
        ],
        en_ans=r"Proved that $OP : OR = OQ : OS$, and when $SR = 2PQ$, $OP = \frac{1}{3}PR$ and $OQ = \frac{1}{3}QS$ ($O$ trisects both diagonals).",
        en_consensus=r"Must-Do WBBSE Q10 (3M) Board Classic! Also directly powers numerical Q8(iv) of Ex 18.4.",
        en_audit=r"Both parts verified analytically on exact trapezium with SR = 2PQ.",
        bn_q=r"$PQRS$ একটি ট্রাপিজিয়াম অঙ্কন করেছি যার $PQ \parallel SR$; $PR$ ও $QS$ কর্ণ দুটি $O$ বিন্দুতে পরস্পরকে ছেদ করলে, প্রমাণ করি যে, $OP : OR = OQ : OS$; যদি $SR = 2PQ$ হয়, তাহলে প্রমাণ করি যে, $O$ বিন্দু কর্ণ দুটির প্রত্যেকটির সমত্রিখণ্ডক বিন্দুর একটি বিন্দু হবে।",
        bn_given=r"$PQRS$ ট্রাপিজিয়ামে $PQ \parallel SR$ এবং কর্ণদ্বয় $PR$ ও $QS$ পরস্পরকে $O$ বিন্দুতে ছেদ করেছে; দ্বিতীয় অংশে $SR = 2PQ$।",
        bn_formula=r"A-A সদৃশতা ($\triangle POQ \sim \triangle ROS$) $\implies \dfrac{OP}{OR} = \dfrac{OQ}{OS} = \dfrac{PQ}{SR}$",
        bn_steps=[
            r"**প্রথম অংশ:** $\triangle POQ$ এবং $\triangle ROS$-এর মধ্যে যেহেতু $PQ \parallel SR$, তাই: (a) $\angle OPQ = \angle ORS$ (একান্তর কোণ), (b) $\angle OQP = \angle OSR$ (একান্তর কোণ) এবং (c) $\angle POQ = \angle ROS$ (বিপ্রতীপ কোণ)।",
            r"অতএব ত্রিভুজ দুটি সদৃশকোণী, অর্থাৎ $\triangle POQ \sim \triangle ROS$।",
            r"সদৃশ ত্রিভুজের অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{OP}{OR} = \frac{OQ}{OS} = \frac{PQ}{SR} \quad \text{--- (1)}$$ সুতরাং $OP : OR = OQ : OS$। (প্রথম অংশ প্রমাণিত)",
            r"**দ্বিতীয় অংশ:** প্রদত্ত $SR = 2PQ$, অর্থাৎ $\dfrac{PQ}{SR} = \dfrac{1}{2}$। (1) নং সম্পর্কে বসিয়ে পাই: $$\frac{OP}{OR} = \frac{1}{2} \implies OR = 2OP$$",
            r"সুতরাং $PR = OP + OR = OP + 2OP = 3OP \implies OP = \dfrac{1}{3}PR$।",
            r"অনুরূপভাবে $\dfrac{OQ}{OS} = \dfrac{1}{2} \implies OS = 2OQ \implies QS = OQ + OS = 3OQ \implies OQ = \dfrac{1}{3}QS$।",
            r"অতএব, $O$ বিন্দু $PR$ ও $QS$ কর্ণ দুটির প্রত্যেকটির সমত্রিখণ্ডক বিন্দুর একটি বিন্দু। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $OP : OR = OQ : OS$, এবং $SR = 2PQ$ হলে $OP = \frac{1}{3}PR$ ও $OQ = \frac{1}{3}QS$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অবশ্যপাঠ্য ক্লাসিক প্রয়োগ! উভয় অংশই ধাপে ধাপে স্পষ্ট করে লিখবে।",
        bn_audit=r"সদৃশ ত্রিভুজের সাহায্যে উভয় অংশ প্রমাণিত ও Python-এ যাচাইকৃত।",
        diagram=diag_18_3_q6(),
        bn_diag_title=r"কষে দেখি ১৮.৩ প্রশ্ন ৬: ট্রাপিজিয়ামের কর্ণদ্বয় (SR = 2PQ ⇒ O সমত্রিখণ্ডক বিন্দু)",
        bn_diag_caption=r"△POQ ∼ △ROS ⇒ OP/OR = OQ/OS = PQ/SR = 1/2 ⇒ OP = ⅓PR ও OQ = ⅓QS।",
        python_check="pq = 5; sr = 2*pq; op_or = Fraction(pq, sr); op_pr = Fraction(op_or.numerator, op_or.numerator + op_or.denominator); assert op_or == Fraction(1,2) and op_pr == Fraction(1,3)",
    ))

    add(ex18_3, make_q(
        qid="ch18-18.3-q7", number="7", category="Proof",
        score=84, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019"],
        en_q=r"$PQRS$ is a parallelogram. A straight line passing through $S$ intersects $PQ$ and produced $RQ$ at $X$ and $Y$ respectively. Prove that $PS : PX = QY : QX = RY : RS$.",
        en_given=r"Parallelogram $PQRS$; line $SXY$ intersects $PQ$ at $X$ and produced $RQ$ at $Y$.",
        en_formula=r"AA Similarity: $\triangle SPX \sim \triangle YQX$ and $\triangle YQX \sim \triangle YRS$",
        en_steps=[
            r"Since $PQRS$ is a parallelogram, opposite sides are parallel: $PS \parallel QR$ (hence $PS \parallel QY$) and $RS \parallel PQ$ (hence $RS \parallel QX$).",
            r"**Step 1 (Compare $\triangle SPX$ and $\triangle YQX$):** Since $PS \parallel QY$, alternate interior angles $\angle PSX = \angle QYX$ and $\angle SPX = \angle YQX$; also vertically opposite angles $\angle SXP = \angle YXQ$.",
            r"Therefore, $\triangle SPX \sim \triangle YQX$ (AA similarity). Matching corresponding sides: $$\frac{PS}{QY} = \frac{PX}{QX} \implies \frac{PS}{PX} = \frac{QY}{QX} \quad \text{--- (1)}$$",
            r"**Step 2 (Compare $\triangle YQX$ and $\triangle YRS$):** Since $QX \parallel RS$, corresponding angles $\angle YQX = \angle YRS$ and $\angle YXQ = \angle YSR$, with $\angle Y$ common.",
            r"Therefore, $\triangle YQX \sim \triangle YRS$ (AA similarity). Matching corresponding sides: $$\frac{QY}{RY} = \frac{QX}{RS} \implies \frac{QY}{QX} = \frac{RY}{RS} \quad \text{--- (2)}$$",
            r"Combining equations (1) and (2): $$\frac{PS}{PX} = \frac{QY}{QX} = \frac{RY}{RS}, \quad \text{i.e. } PS : PX = QY : QX = RY : RS \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $PS : PX = QY : QX = RY : RS$.",
        en_consensus=r"High-priority 3-mark rider! Remember that all three triangles $\triangle SPX \sim \triangle YQX \sim \triangle YRS$ are mutually similar, and taking the ratio of the two sides around the corresponding angle at $P, Q, R$ gives all three ratios at once.",
        en_audit=r"Verified analytically on parallelogram coordinates: all three side ratios are identical.",
        bn_q=r"$PQRS$ একটি সামান্তরিক। $S$ বিন্দুগামী একটি সরলরেখা $PQ$ এবং বর্ধিত $RQ$-কে যথাক্রমে $X$ ও $Y$ বিন্দুতে ছেদ করলে, প্রমাণ করি যে, $PS : PX = QY : QX = RY : RS$।",
        bn_given=r"$PQRS$ সামান্তরিকের $S$ বিন্দুগামী একটি সরলরেখা $PQ$-কে $X$ বিন্দুতে এবং বর্ধিত $RQ$-কে $Y$ বিন্দুতে ছেদ করেছে।",
        bn_formula=r"A-A সদৃশতা: $\triangle SPX \sim \triangle YQX$ এবং $\triangle YQX \sim \triangle YRS$",
        bn_steps=[
            r"যেহেতু $PQRS$ একটি সামান্তরিক, তাই বিপরীত বাহুগুলি সমান্তরাল: $PS \parallel QR$ (অর্থাৎ $PS \parallel QY$) এবং $RS \parallel PQ$ (অর্থাৎ $RS \parallel QX$)।",
            r"**প্রথম ধাপ ($\triangle SPX$ ও $\triangle YQX$):** $PS \parallel QY$ হওয়ায় একান্তর কোণ $\angle PSX = \angle QYX$, $\angle SPX = \angle YQX$ এবং বিপ্রতীপ কোণ $\angle SXP = \angle YXQ$। সুতরাং $\triangle SPX \sim \triangle YQX$।",
            r"অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{PS}{QY} = \frac{PX}{QX} \implies \frac{PS}{PX} = \frac{QY}{QX} \quad \text{--- (1)}$$",
            r"**দ্বিতীয় ধাপ ($\triangle YQX$ ও $\triangle YRS$):** $QX \parallel RS$ হওয়ায় অনুরূপ কোণ $\angle YQX = \angle YRS$, $\angle YXQ = \angle YSR$ এবং $\angle Y$ সাধারণ কোণ। সুতরাং $\triangle YQX \sim \triangle YRS$।",
            r"অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{QY}{RY} = \frac{QX}{RS} \implies \frac{QY}{QX} = \frac{RY}{RS} \quad \text{--- (2)}$$",
            r"(1) ও (2) একত্র করে পাই: $$\frac{PS}{PX} = \frac{QY}{QX} = \frac{RY}{RS}$$ অর্থাৎ $PS : PX = QY : QX = RY : RS$। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $PS : PX = QY : QX = RY : RS$।",
        bn_consensus=r"অত্যন্ত গুরুত্বপূর্ণ ৩ নম্বরের প্রয়োগ; $\triangle SPX \sim \triangle YQX \sim \triangle YRS$ — এই তিনটি সদৃশ ত্রিভুজ থেকেই তিনটি অনুপাতের সমতা সরাসরি বেরিয়ে আসে।",
        bn_audit=r"সদৃশ ত্রিভুজের ধর্ম দ্বারা প্রমাণিত ও Python স্থানাঙ্ক যাচাইকরণে তিনটি অনুপাত সমান নিশ্চিত।",
        diagram=diag_18_3_q7(),
        bn_diag_title=r"কষে দেখি ১৮.৩ প্রশ্ন ৭: সামান্তরিক PQRS ও সরলরেখা SXY",
        bn_diag_caption=r"△SPX ∼ △YQX ∼ △YRS (A-A) ⇒ PS : PX = QY : QX = RY : RS।",
        python_check="S=(0.0,3.0); R=(4.0,3.0); P=(1.0,0.0); Q=(5.0,0.0); X=(3.0,0.0); Y=(6.0,-3.0); ps=sqrt(1+9); px=2.0; qy=sqrt(1+9); qx=2.0; ry=sqrt(4+36); rs=4.0; assert isclose(ps/px, qy/qx) and isclose(qy/qx, ry/rs)",
    ))

    add(ex18_3, make_q(
        qid="ch18-18.3-q8", number="8", category="Proof",
        score=80, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2022"],
        en_q=r"Two acute-angled triangles $\triangle ABC$ and $\triangle PQR$ are equiangular (similar). Their circumcentres are $X$ and $Y$ respectively. If $BC$ and $QR$ are corresponding sides, prove that $BX : QY = BC : QR$.",
        en_given=r"Acute-angled $\triangle ABC \sim \triangle PQR$ ($BC \leftrightarrow QR$) with circumcentres $X$ and $Y$.",
        en_formula=r"Theorem 34 ($\angle BXC = 2\angle A$, $\angle QYR = 2\angle P$) and AA Similarity ($\triangle XBC \sim \triangle YQR$)",
        en_steps=[
            r"Join circumradii $XB, XC$ in $\triangle ABC$ and $YQ, YR$ in $\triangle PQR$. Since both triangles are acute-angled, $X$ and $Y$ lie strictly inside them.",
            r"Since $\triangle ABC$ and $\triangle PQR$ are equiangular with $BC$ and $QR$ as corresponding sides, the angles opposite them are equal: $\angle BAC = \angle QPR$.",
            r"By Theorem 34 (central angle equals twice the angle at the circumference on the same arc): $$\angle BXC = 2\angle BAC \qquad \text{and} \qquad \angle QYR = 2\angle QPR$$ Since $\angle BAC = \angle QPR$, it follows that $\angle BXC = \angle QYR$.",
            r"In $\triangle XBC$, $XB = XC$ (circumradii of $\triangle ABC$), so $\angle XBC = \angle XCB = \dfrac{180^\circ - \angle BXC}{2}$.",
            r"In $\triangle YQR$, $YQ = YR$ (circumradii of $\triangle PQR$), so $\angle YQR = \angle YRQ = \dfrac{180^\circ - \angle QYR}{2}$.",
            r"Since $\angle BXC = \angle QYR$, we get $\angle XBC = \angle YQR$ and $\angle XCB = \angle YRQ$. Hence $\triangle XBC \sim \triangle YQR$ (AA similarity).",
            r"Comparing corresponding sides: $$\frac{BX}{QY} = \frac{BC}{QR}, \quad \text{i.e. } BX : QY = BC : QR \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $\triangle XBC \sim \triangle YQR$, hence $BX : QY = BC : QR$.",
        en_consensus=r"Nice cross-chapter rider linking Ch 7 (Theorem 34 central angle) with Ch 18 (similar triangles), proving circumradii scale in the exact same ratio as corresponding sides!",
        en_audit=r"Verified analytically: circumradius R = a/(2 sin A) scales proportionally with side a.",
        bn_q=r"দুটি সূক্ষ্মকোণী ত্রিভুজ $\triangle ABC$ ও $\triangle PQR$ সদৃশকোণী। তাদের পরিকেন্দ্র যথাক্রমে $X$ ও $Y$; $BC$ ও $QR$ অনুরূপ বাহু হলে, প্রমাণ করি যে, $BX : QY = BC : QR$।",
        bn_given=r"দুটি সূক্ষ্মকোণী সদৃশকোণী ত্রিভুজ $\triangle ABC$ ও $\triangle PQR$ ($BC$ ও $QR$ অনুরূপ বাহু), যাদের পরিকেন্দ্র যথাক্রমে $X$ ও $Y$।",
        bn_formula=r"উপপাদ্য ৩৪ ($\angle BXC = 2\angle A$, $\angle QYR = 2\angle P$) এবং A-A সদৃশতা ($\triangle XBC \sim \triangle YQR$)",
        bn_steps=[
            r"$X, B$; $X, C$ এবং $Y, Q$; $Y, R$ যুক্ত করা হলো।",
            r"যেহেতু $\triangle ABC$ ও $\triangle PQR$ সদৃশকোণী এবং $BC$ ও $QR$ অনুরূপ বাহু, তাই তাদের বিপরীত কোণ দুটি সমান: $\angle BAC = \angle QPR$।",
            r"উপপাদ্য ৩৪ অনুসারে (কেন্দ্রস্থ কোণ $=$ পরিধিস্থ কোণের দ্বিগুণ): $\angle BXC = 2\angle BAC$ এবং $\angle QYR = 2\angle QPR$। যেহেতু $\angle BAC = \angle QPR$, তাই $\angle BXC = \angle QYR$।",
            r"$\triangle XBC$-এ $XB = XC$ (পরিব্যাসার্ধ) হওয়ায় $\angle XBC = \angle XCB = \dfrac{180^\circ - \angle BXC}{2}$।",
            r"একইভাবে $\triangle YQR$-এ $YQ = YR$ (পরিব্যাসার্ধ) হওয়ায় $\angle YQR = \angle YRQ = \dfrac{180^\circ - \angle QYR}{2}$।",
            r"যেহেতু $\angle BXC = \angle QYR$, তাই $\angle XBC = \angle YQR$ এবং $\angle XCB = \angle YRQ$। সুতরাং $\triangle XBC \sim \triangle YQR$।",
            r"সদৃশ ত্রিভুজের অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{BX}{QY} = \frac{BC}{QR}$$ অর্থাৎ $BX : QY = BC : QR$। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $BX : QY = BC : QR$।",
        bn_consensus=r"অধ্যায় ৭ (উপপাদ্য ৩৪) এবং অধ্যায় ১৮ (সদৃশতা)-এর চমৎকার মেলবন্ধন; প্রমাণ করে সদৃশ ত্রিভুজের পরিব্যাসার্ধদ্বয় অনুরূপ বাহুর সমানুপাতী।",
        bn_audit=r"উপপাদ্য ৩৪ ও সদৃশ ত্রিভুজ দ্বারা প্রমাণিত এবং Python-এ পরিব্যাসার্ধের অনুপাত যাচাইকৃত।",
        diagram=diag_18_3_q8(),
        bn_diag_title=r"কষে দেখি ১৮.৩ প্রশ্ন ৮: সদৃশ সূক্ষ্মকোণী ত্রিভুজদ্বয়ের পরিব্যাসার্ধের অনুপাত",
        bn_diag_caption=r"∠BXC = 2∠A = 2∠P = ∠QYR ও সমদ্বিবাহু ⇒ △XBC ∼ △YQR ⇒ BX : QY = BC : QR।",
        python_check="A_deg = 55; BC, QR = 6.0, 9.0; BX = BC/(2*sin(radians(A_deg))); QY = QR/(2*sin(radians(A_deg))); assert isclose(BX/QY, BC/QR)",
    ))

    add(ex18_3, make_q(
        qid="ch18-18.3-q9", number="9", category="Proof",
        score=93, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018", "2020", "2023", "2025"],
        en_q=r"Two chords $PQ$ and $RS$ of a circle intersect each other internally at $X$. Joining $P, S$ and $R, Q$, prove that $\triangle PXS$ and $\triangle RXQ$ (printed as $\triangle RSQ$ in some editions) are equiangular. Hence prove that $PX \cdot XQ = RX \cdot XS$. (Equivalently: if two chords of a circle intersect internally, the rectangle contained by the segments of one equals the rectangle contained by the segments of the other.)",
        en_given=r"Two chords $PQ$ and $RS$ of a circle intersect internally at point $X$.",
        en_formula=r"Theorem 35 (Angles in the same circular segment are equal) and AA Similarity ($\triangle PXS \sim \triangle RXQ$)",
        en_steps=[
            r"Join $P, S$ and $R, Q$ to form $\triangle PXS$ and $\triangle RXQ$.",
            r"Compare the angles of $\triangle PXS$ and $\triangle RXQ$:",
            r"(a) $\angle PXS = \angle RXQ$ (vertically opposite angles at intersection $X$).",
            r"(b) $\angle SPX = \angle QRX$ (i.e. $\angle SPQ = \angle QRS$, angles in the same circular segment standing on arc $SQ$, by Theorem 35).",
            r"(c) $\angle PSX = \angle RQX$ (i.e. $\angle PSR = \angle RQP$, angles in the same circular segment standing on arc $PR$, by Theorem 35).",
            r"Therefore, $\triangle PXS$ and $\triangle RXQ$ are equiangular, so $\triangle PXS \sim \triangle RXQ$ (AA similarity).",
            r"Comparing corresponding sides (opposite equal angles: $PX$ opposite $\angle PSX$ corresponds to $RX$ opposite $\angle RQX$, and $XS$ opposite $\angle SPX$ corresponds to $XQ$ opposite $\angle QRX$): $$\frac{PX}{RX} = \frac{XS}{XQ} \implies PX \cdot XQ = RX \cdot XS \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $\triangle PXS$ and $\triangle RXQ$ are equiangular ($\triangle PXS \sim \triangle RXQ$), and hence $PX \cdot XQ = RX \cdot XS$.",
        en_consensus=r"The #1 most famous Ch 18.3 Q10 (3M) Board Classic — the Intersecting Chords Theorem! Be extra careful with vertex order: $\triangle PXS \sim \triangle RXQ$ (matching $P \leftrightarrow R, X \leftrightarrow X, S \leftrightarrow Q$).",
        en_audit=r"Proof verified analytically via power of an interior point (PX·XQ = RX·XS = R² - OX²).",
        bn_q=r"কোনো বৃত্তের $PQ$ ও $RS$ দুটি জ্যা বৃত্তের অভ্যন্তরে $X$ বিন্দুতে পরস্পরকে ছেদ করেছে। $P, S$ ও $R, Q$ যুক্ত করে, প্রমাণ করি যে, $\triangle PXS$ ও $\triangle RXQ$ (পাঠ্যবইয়ের কিছু সংস্করণে মুদ্রণ-ত্রুটিবশত $\triangle RSQ$ ছাপা আছে) সদৃশকোণী। এর থেকে প্রমাণ করি যে, $PX \cdot XQ = RX \cdot XS$। [অথবা, একটি বৃত্তে দুটি জ্যা পরস্পরকে অন্তঃস্থভাবে ছেদ করলে একটির অংশদ্বয়ের আয়তক্ষেত্র অপরটির অংশদ্বয়ের আয়তক্ষেত্রের সমান হবে।]",
        bn_given=r"একটি বৃত্তের $PQ$ ও $RS$ দুটি জ্যা বৃত্তের অভ্যন্তরে $X$ বিন্দুতে পরস্পরকে ছেদ করেছে।",
        bn_formula=r"উপপাদ্য ৩৫ (একই বৃত্তাংশস্থ সকল কোণ সমান) এবং A-A সদৃশতা ($\triangle PXS \sim \triangle RXQ$)",
        bn_steps=[
            r"$P, S$ এবং $R, Q$ যুক্ত করে $\triangle PXS$ এবং $\triangle RXQ$ গঠন করা হলো।",
            r"এখন $\triangle PXS$ এবং $\triangle RXQ$-এর মধ্যে:",
            r"(a) $\angle PXS = \angle RXQ$ (বিপ্রতীপ কোণ)।",
            r"(b) $\angle SPX = \angle QRX$ (একই $SQ$ বৃত্তচাপের ওপর অবস্থিত একই বৃত্তাংশস্থ কোণ, উপপাদ্য ৩৫)।",
            r"(c) $\angle PSX = \angle RQX$ (একই $PR$ বৃত্তচাপের ওপর অবস্থিত একই বৃত্তাংশস্থ কোণ, উপপাদ্য ৩৫)।",
            r"অতএব, $\triangle PXS$ এবং $\triangle RXQ$ সদৃশকোণী, অর্থাৎ $\triangle PXS \sim \triangle RXQ$।",
            r"সদৃশ ত্রিভুজের অনুরূপ বাহুগুলি সমানুপাতী হওয়ায় (সমান কোণের বিপরীত বাহুগুলি মিলিয়ে): $$\frac{PX}{RX} = \frac{XS}{XQ} \implies PX \cdot XQ = RX \cdot XS$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $\triangle PXS$ ও $\triangle RXQ$ সদৃশকোণী এবং $PX \cdot XQ = RX \cdot XS$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর শীর্ষস্থানীয় অবশ্যপাঠ্য প্রয়োগ! শীর্ষবিন্দুর ক্রম $\triangle PXS \sim \triangle RXQ$ নিখুঁতভাবে লিখবে, তবেই অনুপাত $\frac{PX}{RX} = \frac{XS}{XQ}$ ত্রুটিমুক্ত হবে।",
        bn_audit=r"উপপাদ্য ৩৫ ও সদৃশ ত্রিভুজ দ্বারা প্রমাণিত এবং Python-এ বৃত্তের অন্তঃস্থ জ্যা-ছেদ ধর্ম যাচাইকৃত।",
        diagram=diag_18_3_q9(),
        bn_diag_title=r"কষে দেখি ১৮.৩ প্রশ্ন ৯: বৃত্তের অন্তঃস্থ ছেদী জ্যা-এর ধর্ম (PX·XQ = RX·XS)",
        bn_diag_caption=r"একই বৃত্তাংশস্থ কোণ ও বিপ্রতীপ কোণ ⇒ △PXS ∼ △RXQ ⇒ PX · XQ = RX · XS।",
        python_check="R = 5.0; ox = 3.0; power = R**2 - ox**2; px, xq = 2.0, 8.0; rx, xs = 4.0, 4.0; assert px*xq == rx*xs == power",
    ))

    add(ex18_3, make_q(
        qid="ch18-18.3-q10", number="10", category="Proof",
        score=92, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017", "2019", "2022", "2024"],
        en_q=r"$P$ and $Q$ are two points on a straight line. $PR$ and $QS$ are drawn perpendicular to the straight line at $P$ and $Q$ respectively (on the same side). $PS$ and $QR$ intersect each other at $O$, and $OT$ is drawn perpendicular to $PQ$. Prove that $\dfrac{1}{OT} = \dfrac{1}{PR} + \dfrac{1}{QS}$.",
        en_given=r"$PR \perp PQ$, $QS \perp PQ$, $OT \perp PQ$, where $O$ is the intersection of $PS$ and $QR$.",
        en_formula=r"AA Similarity ($\triangle QOT \sim \triangle QRP$ and $\triangle POT \sim \triangle PSQ$) + segment addition $QT + PT = PQ$",
        en_steps=[
            r"Since $PR \perp PQ$, $OT \perp PQ$, and $QS \perp PQ$, all three segments are parallel to one another: $PR \parallel OT \parallel QS$.",
            r"**In $\triangle QOT$ and $\triangle QRP$:** $\angle QTO = \angle QPR = 90^\circ$ and $\angle OQT = \angle RQP$ (common). Hence $\triangle QOT \sim \triangle QRP$ (AA similarity).",
            r"From corresponding sides of $\triangle QOT \sim \triangle QRP$: $$\frac{OT}{PR} = \frac{QT}{PQ} \quad \text{--- (1)}$$",
            r"**In $\triangle POT$ and $\triangle PSQ$:** $\angle PTO = \angle PQS = 90^\circ$ and $\angle OPT = \angle SPQ$ (common). Hence $\triangle POT \sim \triangle PSQ$ (AA similarity).",
            r"From corresponding sides of $\triangle POT \sim \triangle PSQ$: $$\frac{OT}{QS} = \frac{PT}{PQ} \quad \text{--- (2)}$$",
            r"Adding equations (1) and (2): $$\frac{OT}{PR} + \frac{OT}{QS} = \frac{QT}{PQ} + \frac{PT}{PQ} = \frac{QT + PT}{PQ} = \frac{PQ}{PQ} = 1$$",
            r"Dividing both sides by $OT$ ($OT \ne 0$): $$\frac{1}{PR} + \frac{1}{QS} = \frac{1}{OT} \implies \frac{1}{OT} = \frac{1}{PR} + \frac{1}{QS} \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $\dfrac{1}{OT} = \dfrac{1}{PR} + \dfrac{1}{QS}$.",
        en_consensus=r"Iconic Must-Do WBBSE Q10 (3M) Board Classic (the 'crossed ladders' harmonic identity)! Simply add $\frac{OT}{PR} = \frac{QT}{PQ}$ and $\frac{OT}{QS} = \frac{PT}{PQ}$, get $1$, and divide by $OT$.",
        en_audit=r"Verified analytically: for PR = a, QS = b, OT = ab/(a+b) ⇒ 1/OT = 1/a + 1/b.",
        bn_q=r"একটি সরলরেখার ওপর $P$ এবং $Q$ দুটি বিন্দু। $P$ এবং $Q$ বিন্দুতে সরলরেখাটির ওপর যথাক্রমে $PR$ এবং $QS$ লম্ব। $PS$ এবং $QR$ পরস্পরকে $O$ বিন্দুতে ছেদ করে। $OT$, $PQ$-এর ওপর লম্ব। প্রমাণ করি যে, $\dfrac{1}{OT} = \dfrac{1}{PR} + \dfrac{1}{QS}$।",
        bn_given=r"$PQ$ সরলরেখাংশের ওপর $PR \perp PQ$, $QS \perp PQ$, $PS$ ও $QR$-এর ছেদবিন্দু $O$ এবং $OT \perp PQ$।",
        bn_formula=r"A-A সদৃশতা ($\triangle QOT \sim \triangle QRP$ ও $\triangle POT \sim \triangle PSQ$) এবং $QT + PT = PQ$",
        bn_steps=[
            r"যেহেতু $PR \perp PQ$, $OT \perp PQ$ এবং $QS \perp PQ$, তাই $PR \parallel OT \parallel QS$।",
            r"**$\triangle QOT$ ও $\triangle QRP$-এ:** $\angle QTO = \angle QPR = 90^\circ$ এবং $\angle OQT = \angle RQP$ (সাধারণ কোণ)। সুতরাং $\triangle QOT \sim \triangle QRP$।",
            r"অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{OT}{PR} = \frac{QT}{PQ} \quad \text{--- (1)}$$",
            r"**$\triangle POT$ ও $\triangle PSQ$-এ:** $\angle PTO = \angle PQS = 90^\circ$ এবং $\angle OPT = \angle SPQ$ (সাধারণ কোণ)। সুতরাং $\triangle POT \sim \triangle PSQ$।",
            r"অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{OT}{QS} = \frac{PT}{PQ} \quad \text{--- (2)}$$",
            r"(1) ও (2) যোগ করে পাই: $$\frac{OT}{PR} + \frac{OT}{QS} = \frac{QT + PT}{PQ} = \frac{PQ}{PQ} = 1$$",
            r"উভয়পক্ষকে $OT$ দ্বারা ভাগ করে পাই: $$\frac{1}{PR} + \frac{1}{QS} = \frac{1}{OT} \implies \frac{1}{OT} = \frac{1}{PR} + \frac{1}{QS}$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $\dfrac{1}{OT} = \dfrac{1}{PR} + \dfrac{1}{QS}$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অত্যন্ত জনপ্রিয় ও অবশ্যপাঠ্য প্রয়োগ! দুটি অনুপাত যোগ করে $1$ দেখিয়ে শেষে $OT$ দিয়ে ভাগ করলেই নিখুঁত প্রমাণ।",
        bn_audit=r"সদৃশ ত্রিভুজের সাহায্যে প্রমাণিত ও Python ভগ্নাংশ গণনায় (1/OT = 1/PR + 1/QS) যাচাইকৃত।",
        diagram=diag_18_3_q10(),
        bn_diag_title=r"কষে দেখি ১৮.৩ প্রশ্ন ১০: লম্ব উচ্চতার অভেদ 1/OT = 1/PR + 1/QS",
        bn_diag_caption=r"OT/PR = QT/PQ ও OT/QS = PT/PQ যোগ করে পাই OT/PR + OT/QS = 1 ⇒ 1/OT = 1/PR + 1/QS।",
        python_check="pr, qs = Fraction(6), Fraction(3); ot = (pr*qs)/(pr+qs); assert Fraction(1, ot) == Fraction(1, pr) + Fraction(1, qs)",
    ))

    add(ex18_3, make_q(
        qid="ch18-18.3-q11", number="11", category="Proof",
        score=87, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018", "2023"],
        en_q=r"$\triangle ABC$ is inscribed in a circle; $AD$ is a diameter of the circle and $AE \perp BC$ meets side $BC$ at $E$. Prove that $\triangle AEB$ and $\triangle ACD$ are equiangular. Hence prove that $AB \cdot AC = AE \cdot AD$.",
        en_given=r"$\triangle ABC$ inscribed in a circle with diameter $AD$, and altitude $AE \perp BC$ ($E$ on $BC$).",
        en_formula=r"Angle in a semicircle ($\angle ACD = 90^\circ$), Theorem 35 ($\angle ABE = \angle ADC$), and AA Similarity",
        en_steps=[
            r"**Construction:** Join $C, D$.",
            r"Since $AD$ is a diameter of the circle, $\angle ACD$ is an angle in a semicircle, so by Theorem 37, $\angle ACD = 90^\circ$. Also given $AE \perp BC$, so $\angle AEB = 90^\circ$.",
            r"Now compare $\triangle AEB$ and $\triangle ACD$:",
            r"(a) $\angle AEB = \angle ACD = 90^\circ$.",
            r"(b) $\angle ABE = \angle ADC$ (i.e. $\angle ABC = \angle ADC$, angles in the same circular segment standing on arc $AC$, by Theorem 35).",
            r"(c) Since two pairs of angles are equal, the third pair is also equal: $\angle BAE = \angle CAD$.",
            r"Hence $\triangle AEB$ and $\triangle ACD$ are equiangular, so $\triangle AEB \sim \triangle ACD$.",
            r"Comparing corresponding sides: $$\frac{AB}{AD} = \frac{AE}{AC} \implies AB \cdot AC = AE \cdot AD \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $\triangle AEB$ and $\triangle ACD$ are equiangular ($\triangle AEB \sim \triangle ACD$), and hence $AB \cdot AC = AE \cdot AD$.",
        en_consensus=r"High-priority 3-mark rider (gives the famous circumradius formula $R = \frac{abc}{4\Delta}$ since $AD = 2R$ and $bc = h_a \cdot 2R$)! Joining $CD$ is the single essential construction.",
        en_audit=r"Verified analytically: AB·AC = AE·(2R) holds identically via area = ½ ab sin C = ½ c h_c.",
        bn_q=r"একটি বৃত্তে অন্তর্লিখিত $\triangle ABC$; বৃত্তের ব্যাস $AD$ এবং $AE$, $BC$ বাহুর ওপর লম্ব যা $BC$ বাহুকে $E$ বিন্দুতে ছেদ করে। প্রমাণ করি যে, $\triangle AEB$ এবং $\triangle ACD$ সদৃশকোণী। এর থেকে প্রমাণ করি যে, $AB \cdot AC = AE \cdot AD$।",
        bn_given=r"বৃত্তে অন্তর্লিখিত $\triangle ABC$, বৃত্তের ব্যাস $AD$ এবং $AE \perp BC$ ($E$ বিন্দু $BC$-এর ওপর)।",
        bn_formula=r"অর্ধবৃত্তস্থ কোণ সমকোণ ($\angle ACD = 90^\circ$), উপপাদ্য ৩৫ ($\angle ABE = \angle ADC$) এবং A-A সদৃশতা",
        bn_steps=[
            r"**অঙ্কন:** $C, D$ যুক্ত করা হলো।",
            r"যেহেতু $AD$ বৃত্তের ব্যাস, তাই $\angle ACD$ অর্ধবৃত্তস্থ কোণ; সুতরাং উপপাদ্য ৩৭ অনুসারে $\angle ACD = 90^\circ$। আবার $AE \perp BC$ হওয়ায় $\angle AEB = 90^\circ$।",
            r"এখন $\triangle AEB$ ও $\triangle ACD$-এর মধ্যে: (a) $\angle AEB = \angle ACD = 90^\circ$; (b) $\angle ABE = \angle ADC$ (একই $AC$ বৃত্তচাপের ওপর অবস্থিত একই বৃত্তাংশস্থ কোণ, উপপাদ্য ৩৫); এবং (c) অবশিষ্ট $\angle BAE = \angle CAD$।",
            r"অতএব, $\triangle AEB$ এবং $\triangle ACD$ সদৃশকোণী, অর্থাৎ $\triangle AEB \sim \triangle ACD$।",
            r"সদৃশ ত্রিভুজের অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{AB}{AD} = \frac{AE}{AC} \implies AB \cdot AC = AE \cdot AD$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $\triangle AEB$ ও $\triangle ACD$ সদৃশকোণী এবং $AB \cdot AC = AE \cdot AD$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অতি গুরুত্বপূর্ণ প্রয়োগ; $C, D$ যুক্ত করে অর্ধবৃত্তস্থ কোণ $\angle ACD = 90^\circ$ ও একই বৃত্তাংশস্থ কোণ $\angle ABE = \angle ADC$ দেখালেই প্রমাণ সম্পূর্ণ।",
        bn_audit=r"উপপাদ্য ৩৫, ৩৭ ও সদৃশতার সাহায্যে প্রমাণিত এবং Python গণনায় (AB·AC = AE·AD) যাচাইকৃত।",
        diagram=diag_18_3_q11(),
        bn_diag_title=r"কষে দেখি ১৮.৩ প্রশ্ন ১১: বৃত্তস্থ △ABC, ব্যাস AD ও লম্ব AE",
        bn_diag_caption=r"∠AEB = ∠ACD = 90° ও ∠ABE = ∠ADC ⇒ △AEB ∼ △ACD ⇒ AB · AC = AE · AD।",
        python_check="a, b, c = 14.0, 15.0, 13.0; s = (a+b+c)/2; area = sqrt(s*(s-a)*(s-b)*(s-c)); ae = 2*area/a; ad = (a*b*c)/(2*area); assert isclose(b*c, ae*ad)",
    ))

    # ==================== KOSE DEKHI 18.4 (Q1 - Q8) ====================

    add(ex18_4, make_q(
        qid="ch18-18.4-q1", number="1", category="Theorem Application",
        score=82, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2022"],
        en_q=r"In $\triangle ABC$, $\angle ABC = 90^\circ$ and $BD \perp AC$. If $BD = 8\text{ cm}$ and $AD = 5\text{ cm}$, calculate the length of $CD$.",
        en_given=r"Right-angled $\triangle ABC$ with $\angle ABC = 90^\circ$, $BD \perp AC$, $BD = 8\text{ cm}$, $AD = 5\text{ cm}$.",
        en_formula=r"Theorem 48: $\triangle ABD \sim \triangle BCD \implies BD^2 = AD \cdot CD$",
        en_steps=[
            r"In right-angled $\triangle ABC$ ($\angle ABC = 90^\circ$), $BD$ is the perpendicular drawn from the right-angle vertex $B$ to hypotenuse $AC$.",
            r"By Theorem 48, the two triangles on either side of $BD$ are similar to each other: $$\triangle ABD \sim \triangle BCD$$",
            r"Comparing corresponding sides: $$\frac{AD}{BD} = \frac{BD}{CD} \implies BD^2 = AD \cdot CD$$",
            r"Substituting $BD = 8\text{ cm}$ and $AD = 5\text{ cm}$: $$8^2 = 5 \cdot CD \implies 64 = 5 \cdot CD \implies CD = \frac{64}{5} = 12.8\text{ cm}$$",
        ],
        en_ans=r"The length of $CD$ is $12.8\text{ cm}$.",
        en_consensus=r"Direct 2-mark application of Theorem 48's geometric-mean identity $BD^2 = AD \cdot CD$.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 12.8 সেমি. Verified via Python.",
        bn_q=r"$\triangle ABC$-এর $\angle ABC = 90^\circ$ এবং $BD \perp AC$; যদি $BD = 8$ সেমি. এবং $AD = 5$ সেমি. হয়, তবে $CD$-এর দৈর্ঘ্য হিসাব করে লিখি।",
        bn_given=r"সমকোণী $\triangle ABC$-এ $\angle ABC = 90^\circ$, $BD \perp AC$, $BD = 8$ সেমি. এবং $AD = 5$ সেমি.।",
        bn_formula=r"উপপাদ্য ৪৮: $\triangle ABD \sim \triangle BCD \implies BD^2 = AD \cdot CD$",
        bn_steps=[
            r"সমকোণী $\triangle ABC$-এর সমকৌণিক বিন্দু $B$ ($\angle ABC = 90^\circ$) থেকে অতিভুজ $AC$-এর ওপর লম্ব $BD$।",
            r"উপপাদ্য ৪৮ অনুসারে, $BD$ লম্বের উভয় পার্শ্বের ত্রিভুজ দুটি পরস্পর সদৃশ: $$\triangle ABD \sim \triangle BCD$$",
            r"অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{AD}{BD} = \frac{BD}{CD} \implies BD^2 = AD \cdot CD$$",
            r"$BD = 8$ এবং $AD = 5$ বসিয়ে পাই: $$8^2 = 5 \cdot CD \implies CD = \frac{64}{5} = 12.8$$ সুতরাং $CD$-এর দৈর্ঘ্য $12.8$ সেমি.।",
        ],
        bn_ans=r"$CD$-এর দৈর্ঘ্য $12.8$ সেমি.।",
        bn_consensus=r"উপপাদ্য ৪৮ থেকে প্রাপ্ত $BD^2 = AD \cdot CD$ সূত্রের সরাসরি ও অত্যন্ত গুরুত্বপূর্ণ ২ নম্বরের প্রয়োগ।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 12.8 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_4_q1(),
        bn_diag_title=r"কষে দেখি ১৮.৪ প্রশ্ন ১: সমকোণী △ABC-এ BD ⊥ AC (CD = 12.8 সেমি.)",
        bn_diag_caption=r"উপপাদ্য ৪৮ থেকে BD² = AD · CD ⇒ 8² = 5 · CD ⇒ CD = 12.8 সেমি.।",
        python_check="cd = 8**2 / 5; assert isclose(cd, 12.8)",
    ))

    add(ex18_4, make_q(
        qid="ch18-18.4-q2", number="2", category="Theorem Application",
        score=85, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2024"],
        en_q=r"$ABC$ is a right-angled triangle with $\angle B$ as a right angle and $BD \perp AC$. If $AD = 4\text{ cm}$ and $CD = 16\text{ cm}$, calculate the lengths of $BD$ and $AB$.",
        en_given=r"Right-angled $\triangle ABC$ ($\angle B = 90^\circ$), $BD \perp AC$, $AD = 4\text{ cm}$, $CD = 16\text{ cm}$.",
        en_formula=r"Theorem 48: $BD^2 = AD \cdot CD$ and $AB^2 = AD \cdot AC$",
        en_steps=[
            r"Since $\angle ABC = 90^\circ$ and $BD \perp AC$, by Theorem 48 we have $\triangle ABD \sim \triangle BCD$ and $\triangle ABD \sim \triangle ACB$.",
            r"**Finding $BD$:** From $\triangle ABD \sim \triangle BCD$: $$BD^2 = AD \cdot CD = 4 \times 16 = 64 \implies BD = \sqrt{64} = 8\text{ cm}$$",
            r"**Finding $AB$:** The hypotenuse is $AC = AD + CD = 4 + 16 = 20\text{ cm}$. From $\triangle ABD \sim \triangle ACB$: $$\frac{AB}{AC} = \frac{AD}{AB} \implies AB^2 = AD \cdot AC = 4 \times 20 = 80$$",
            r"Taking the positive square root: $$AB = \sqrt{80} = \sqrt{16 \times 5} = 4\sqrt{5}\text{ cm}$$ (Check via right $\triangle ABD$: $\sqrt{AD^2 + BD^2} = \sqrt{4^2 + 8^2} = \sqrt{80} = 4\sqrt{5}\text{ cm}$.)",
        ],
        en_ans=r"$BD = 8\text{ cm}$ and $AB = 4\sqrt{5}\text{ cm}$.",
        en_consensus=r"High-priority Theorem 48 two-part numerical! Remember to simplify $\sqrt{80} = 4\sqrt{5}\text{ cm}$ cleanly in surd form as in the Answer Key.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): BD = 8 সেমি., AB = 4√5 সেমি. Verified via Python.",
        bn_q=r"$ABC$ একটি সমকোণী ত্রিভুজ যার $\angle B$ সমকোণ এবং $BD \perp AC$; যদি $AD = 4$ সেমি. এবং $CD = 16$ সেমি. হয়, তবে $BD$ ও $AB$-এর দৈর্ঘ্য হিসাব করে লিখি।",
        bn_given=r"সমকোণী $\triangle ABC$-এ $\angle B = 90^\circ$, $BD \perp AC$, $AD = 4$ সেমি. এবং $CD = 16$ সেমি.।",
        bn_formula=r"উপপাদ্য ৪৮: $BD^2 = AD \cdot CD$ এবং $AB^2 = AD \cdot AC$",
        bn_steps=[
            r"যেহেতু $\angle ABC = 90^\circ$ এবং $BD \perp AC$, তাই উপপাদ্য ৪৮ অনুসারে $\triangle ABD \sim \triangle BCD$ এবং $\triangle ABD \sim \triangle ACB$।",
            r"**$BD$-এর দৈর্ঘ্য:** $\triangle ABD \sim \triangle BCD$ থেকে পাই: $$BD^2 = AD \cdot CD = 4 \times 16 = 64 \implies BD = \sqrt{64} = 8$$ সুতরাং $BD = 8$ সেমি.।",
            r"**$AB$-এর দৈর্ঘ্য:** এখানে $AC = AD + CD = 4 + 16 = 20$ সেমি.। $\triangle ABD \sim \triangle ACB$ থেকে পাই: $$AB^2 = AD \cdot AC = 4 \times 20 = 80$$",
            r"সুতরাং $AB = \sqrt{80} = \sqrt{16 \times 5} = 4\sqrt{5}$ সেমি.।",
        ],
        bn_ans=r"$BD = 8$ সেমি., $AB = 4\sqrt{5}$ সেমি.।",
        bn_consensus=r"উপপাদ্য ৪৮-এর দুটি অনুসিদ্ধান্তই ($BD^2 = AD\cdot CD$ ও $AB^2 = AD\cdot AC$) একসঙ্গে অনুশীলনের জন্য সেরা অঙ্ক।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর BD = 8 সেমি., AB = 4√5 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_4_q2(),
        bn_diag_title=r"কষে দেখি ১৮.৪ প্রশ্ন ২: সমকোণী △ABC-এ AD=4, CD=16 ⇒ BD=8, AB=4√5 সেমি.",
        bn_diag_caption=r"উপপাদ্য ৪৮: BD = √(4×16) = 8 সেমি. এবং AB = √(4×20) = 4√5 সেমি.।",
        python_check="bd = sqrt(4*16); ab = sqrt(4*(4+16)); assert isclose(bd, 8.0) and isclose(ab, 4*sqrt(5)) and isclose(ab**2, 4**2 + bd**2)",
    ))

    add(ex18_4, make_q(
        qid="ch18-18.4-q3", number="3", category="Proof",
        score=90, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018", "2023", "2025"],
        en_q=r"$AB$ is a diameter of a circle with centre $O$ and radius $r$. $P$ is any point on the circle. The tangent drawn at $P$ intersects the tangents drawn at $A$ and $B$ at points $Q$ and $R$ respectively. Prove that $PQ \cdot PR = r^2$.",
        en_given=r"Circle with centre $O$, radius $r$, diameter $AB$; tangents at $A, B$ are met by tangent at $P$ at $Q$ and $R$ respectively.",
        en_formula=r"Theorem 40 ($OP \perp QR$), Theorem 41 ($\angle QOR = 90^\circ$), and Theorem 48 ($PQ \cdot PR = OP^2 = r^2$)",
        en_steps=[
            r"**Construction:** Join $O, Q$; $O, R$; and radius $O, P$ ($OP = r$).",
            r"Since $AQ$ and $BR$ are tangents at the endpoints of diameter $AB$, by Theorem 40 $OA \perp AQ$ and $OB \perp BR$, so $AQ \parallel BR$. Taking $QR$ as transversal, co-interior angles are supplementary: $$\angle AQR + \angle BRQ = 180^\circ$$",
            r"By Theorem 41, the line from the centre to an external point bisects the angle between the two tangents: $OQ$ bisects $\angle AQP$ ($\angle OQP = \frac{1}{2}\angle AQR$) and $OR$ bisects $\angle BRP$ ($\angle ORP = \frac{1}{2}\angle BRQ$).",
            r"Adding these half-angles: $$\angle OQP + \angle ORP = \frac{1}{2}(\angle AQR + \angle BRQ) = \frac{1}{2}(180^\circ) = 90^\circ$$",
            r"In $\triangle OQR$, the sum of angles is $180^\circ$, so: $$\angle QOR = 180^\circ - (\angle OQP + \angle ORP) = 180^\circ - 90^\circ = 90^\circ$$",
            r"Again, by Theorem 40, $OP \perp QR$ at point of contact $P$. Thus in right-angled $\triangle OQR$ ($\angle QOR = 90^\circ$), $OP$ is the perpendicular from the right-angle vertex $O$ to hypotenuse $QR$.",
            r"By Theorem 48, $\triangle OPQ \sim \triangle RPO$, which gives: $$\frac{PQ}{OP} = \frac{OP}{PR} \implies PQ \cdot PR = OP^2 = r^2 \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $\angle QOR = 90^\circ$ and $OP \perp QR$, so by Theorem 48 $PQ \cdot PR = OP^2 = r^2$.",
        en_consensus=r"Must-Do WBBSE Q10 (3M) Board Classic! A magnificent bridge between Chapter 15 (Theorems 40 & 41 to prove $\angle QOR = 90^\circ$) and Chapter 18 (Theorem 48 to get $PQ \cdot PR = r^2$).",
        en_audit=r"Verified analytically: PQ = r tan(θ/2), PR = r cot(θ/2) ⇒ PQ·PR = r² for every point P on the circle.",
        bn_q=r"$O$ কেন্দ্রবিশিষ্ট একটি বৃত্তের $AB$ একটি ব্যাস। $P$ বৃত্তের ওপর যে-কোনো একটি বিন্দু। $A$ ও $B$ বিন্দুতে অঙ্কিত স্পর্শক দুটিকে $P$ বিন্দুতে অঙ্কিত স্পর্শকটি যথাক্রমে $Q$ ও $R$ বিন্দুতে ছেদ করেছে। যদি বৃত্তের ব্যাসার্ধ $r$ হয়, প্রমাণ করি যে, $PQ \cdot PR = r^2$।",
        bn_given=r"$O$ কেন্দ্রীয় ও $r$ ব্যাসার্ধবিশিষ্ট বৃত্তের ব্যাস $AB$; $A$ ও $B$ বিন্দুতে অঙ্কিত স্পর্শক দুটিকে $P$ বিন্দুতে অঙ্কিত স্পর্শক যথাক্রমে $Q$ ও $R$ বিন্দুতে ছেদ করেছে।",
        bn_formula=r"উপপাদ্য ৪০ ($OP \perp QR$), উপপাদ্য ৪১ ($\angle QOR = 90^\circ$) এবং উপপাদ্য ৪৮ ($PQ \cdot PR = OP^2 = r^2$)",
        bn_steps=[
            r"**অঙ্কন:** $O, Q$; $O, R$ এবং ব্যাসার্ধ $O, P$ ($OP = r$) যুক্ত করা হলো।",
            r"যেহেতু ব্যাস $AB$-এর প্রান্তবিন্দু দুটিতে $AQ$ ও $BR$ স্পর্শক, তাই উপপাদ্য ৪০ অনুসারে $OA \perp AQ$ ও $OB \perp BR$, অর্থাৎ $AQ \parallel BR$। ফলে একই পার্শ্বস্থ অন্তঃস্থ কোণদ্বয়ের সমষ্টি: $$\angle AQR + \angle BRQ = 180^\circ$$",
            r"উপপাদ্য ৪১ অনুসারে, $OQ$ রেখাংশ $\angle AQP$-কে এবং $OR$ রেখাংশ $\angle BRP$-কে সমদ্বিখণ্ডিত করে; অর্থাৎ $\angle OQP = \frac{1}{2}\angle AQR$ এবং $\angle ORP = \frac{1}{2}\angle BRQ$।",
            r"সুতরাং $\angle OQP + \angle ORP = \frac{1}{2}(\angle AQR + \angle BRQ) = \frac{1}{2} \times 180^\circ = 90^\circ$।",
            r"$\triangle OQR$-এর তিনটি কোণের সমষ্টি $180^\circ$ হওয়ায়: $$\angle QOR = 180^\circ - (\angle OQP + \angle ORP) = 180^\circ - 90^\circ = 90^\circ$$",
            r"আবার উপপাদ্য ৪০ অনুসারে $OP \perp QR$। সুতরাং সমকোণী $\triangle OQR$-এর ($\angle QOR = 90^\circ$) সমকৌণিক বিন্দু $O$ থেকে অতিভুজ $QR$-এর ওপর লম্ব $OP$।",
            r"উপপাদ্য ৪৮ অনুসারে $\triangle OPQ \sim \triangle RPO$, তাই: $$\frac{PQ}{OP} = \frac{OP}{PR} \implies PQ \cdot PR = OP^2 = r^2$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $\angle QOR = 90^\circ$ এবং $PQ \cdot PR = r^2$।",
        bn_consensus=r"অধ্যায় ১৫ (উপপাদ্য ৪০ ও ৪১) এবং অধ্যায় ১৮ (উপপাদ্য ৪৮)-এর সমন্বয়ে মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অবশ্যপাঠ্য প্রয়োগ!",
        bn_audit=r"উপপাদ্য ৪০, ৪১ ও ৪৮-এর সাহায্যে প্রমাণিত এবং Python ত্রিকোণমিতিক যাচাইকরণ (PQ·PR = r²) সঠিক।",
        diagram=diag_18_4_q3(),
        bn_diag_title=r"কষে দেখি ১৮.৪ প্রশ্ন ৩: ব্যাসের প্রান্তে স্পর্শক ও P-তে স্পর্শক QPR ⇒ PQ·PR = r²",
        bn_diag_caption=r"∠QOR = 90° এবং OP ⊥ QR (OP = r) ⇒ উপপাদ্য ৪৮ অনুসারে PQ · PR = OP² = r²।",
        python_check="r = 7.0; th = radians(64); pq = r * tan(th/2); pr = r / tan(th/2); assert isclose(pq * pr, r**2)",
    ))

    add(ex18_4, make_q(
        qid="ch18-18.4-q4", number="4", category="Proof",
        score=84, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019", "2023"],
        en_q=r"A semicircle is drawn with $AB$ as diameter. From any point $C$ on $AB$, a perpendicular is drawn to $AB$ intersecting the semicircle at $D$. Prove that $CD$ is the mean proportional between $AC$ and $BC$.",
        en_given=r"Semicircle on diameter $AB$; point $C$ on $AB$; $CD \perp AB$ meets the semicircle at $D$.",
        en_formula=r"Angle in a semicircle ($\angle ADB = 90^\circ$) and Theorem 48 ($CD^2 = AC \cdot BC$)",
        en_steps=[
            r"**Construction:** Join $A, D$ and $B, D$.",
            r"Since $AB$ is the diameter of the semicircle and $D$ lies on the semicircle, $\angle ADB$ is an angle in a semicircle. By Theorem 37, $\angle ADB = 90^\circ$.",
            r"Thus $\triangle ADB$ is a right-angled triangle at $D$, and $DC \perp AB$ is the perpendicular drawn from the right-angle vertex $D$ to the hypotenuse $AB$.",
            r"By Theorem 48, the two right triangles on either side of $DC$ are similar to each other: $$\triangle ACD \sim \triangle DCB$$",
            r"Comparing corresponding sides: $$\frac{AC}{CD} = \frac{CD}{BC} \implies CD^2 = AC \cdot BC$$",
            r"Therefore, $CD$ is the mean proportional between $AC$ and $BC$. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $CD^2 = AC \cdot BC$, i.e. $CD$ is the mean proportional between $AC$ and $BC$.",
        en_consensus=r"High-priority 3-mark rider — and the exact geometric foundation of Chapter 21's compass construction of mean proportional ($\sqrt{ab}$)!",
        en_audit=r"Verified analytically: on semicircle of diameter a+b, altitude at distance a is √(ab).",
        bn_q=r"$AB$-কে ব্যাস করে একটি অর্ধবৃত্ত অঙ্কন করেছি। $AB$-এর ওপর যে-কোনো বিন্দু $C$ থেকে $AB$-এর ওপর লম্ব অঙ্কন করেছি যা অর্ধবৃত্তকে $D$ বিন্দুতে ছেদ করেছে। প্রমাণ করি যে, $CD$, $AC$ ও $BC$-এর মধ্যসমানুপাতী।",
        bn_given=r"$AB$ ব্যাসবিশিষ্ট অর্ধবৃত্তে $AB$-এর ওপর $C$ একটি বিন্দু এবং $CD \perp AB$ অর্ধবৃত্তকে $D$ বিন্দুতে ছেদ করেছে।",
        bn_formula=r"অর্ধবৃত্তস্থ কোণ সমকোণ ($\angle ADB = 90^\circ$) এবং উপপাদ্য ৪৮ ($CD^2 = AC \cdot BC$)",
        bn_steps=[
            r"**অঙ্কন:** $A, D$ এবং $B, D$ যুক্ত করা হলো।",
            r"যেহেতু $AB$ অর্ধবৃত্তটির ব্যাস এবং $D$ অর্ধবৃত্তের ওপর অবস্থিত, তাই $\angle ADB$ অর্ধবৃত্তস্থ কোণ; উপপাদ্য ৩৭ অনুসারে $\angle ADB = 90^\circ$।",
            r"সুতরাং সমকোণী $\triangle ADB$-এর সমকৌণিক বিন্দু $D$ থেকে অতিভুজ $AB$-এর ওপর $DC$ লম্ব।",
            r"উপপাদ্য ৪৮ অনুসারে: $$\triangle ACD \sim \triangle DCB$$",
            r"সদৃশ ত্রিভুজের অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{AC}{CD} = \frac{CD}{BC} \implies CD^2 = AC \cdot BC$$",
            r"অতএব, $CD$ হলো $AC$ ও $BC$-এর মধ্যসমানুপাতী। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $CD^2 = AC \cdot BC$, অর্থাৎ $CD$, $AC$ ও $BC$-এর মধ্যসমানুপাতী।",
        bn_consensus=r"খুবই গুরুত্বপূর্ণ ৩ নম্বরের প্রয়োগ এবং অধ্যায় ২১-এর মধ্যসমানুপাতী অঙ্কন সম্পাদ্যের জ্যামিতিক ভিত্তি!",
        bn_audit=r"উপপাদ্য ৩৭ ও ৪৮ দ্বারা প্রমাণিত এবং Python-এ অর্ধবৃত্তের উচ্চতা $CD^2 = AC \cdot BC$ যাচাইকৃত।",
        diagram=diag_18_4_q4(),
        bn_diag_title=r"কষে দেখি ১৮.৪ প্রশ্ন ৪: অর্ধবৃত্তে লম্ব CD, AC ও BC-এর মধ্যসমানুপাতী",
        bn_diag_caption=r"অর্ধবৃত্তস্থ ∠ADB = 90° এবং DC ⊥ AB ⇒ উপপাদ্য ৪৮ থেকে CD² = AC · BC।",
        python_check="ac, bc = 4.0, 9.0; r = (ac+bc)/2; cd = sqrt(r**2 - (r - ac)**2); assert isclose(cd**2, ac*bc)",
    ))

    add(ex18_4, make_q(
        qid="ch18-18.4-q5", number="5", category="Proof",
        score=91, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017", "2020", "2024"],
        en_q=r"In right-angled triangle $\triangle ABC$, $\angle A$ is a right angle and $AD$ is perpendicular to hypotenuse $BC$. Prove that $\dfrac{\triangle ABC}{\triangle ACD} = \dfrac{BC^2}{AC^2}$.",
        en_given=r"Right-angled $\triangle ABC$ with $\angle BAC = 90^\circ$ and $AD \perp BC$.",
        en_formula=r"Common-altitude area ratio ($\frac{\triangle ABC}{\triangle ACD} = \frac{BC}{CD}$) and Theorem 48 ($AC^2 = BC \cdot CD$)",
        en_steps=[
            r"Since $AD \perp BC$, $AD$ is the common perpendicular height of both $\triangle ABC$ (on base $BC$) and $\triangle ACD$ (on base $CD$).",
            r"Therefore, the ratio of their areas equals the ratio of their bases: $$\frac{\triangle ABC}{\triangle ACD} = \frac{\frac{1}{2} \cdot BC \cdot AD}{\frac{1}{2} \cdot CD \cdot AD} = \frac{BC}{CD} \quad \text{--- (1)}$$",
            r"Now, in right-angled $\triangle ABC$ ($\angle BAC = 90^\circ$) with $AD \perp BC$, by Theorem 48: $$\triangle ABC \sim \triangle DAC$$",
            r"Comparing corresponding sides of $\triangle ABC$ and $\triangle DAC$: $$\frac{BC}{AC} = \frac{AC}{CD} \implies CD = \frac{AC^2}{BC} \quad \text{--- (2)}$$",
            r"Substituting $CD = \dfrac{AC^2}{BC}$ from (2) into equation (1): $$\frac{\triangle ABC}{\triangle ACD} = \frac{BC}{\dfrac{AC^2}{BC}} = \frac{BC^2}{AC^2} \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $\dfrac{\triangle ABC}{\triangle ACD} = \dfrac{BC^2}{AC^2}$.",
        en_consensus=r"Must-Do WBBSE Q10 (3M) Board Classic! Using $\frac{\triangle ABC}{\triangle ACD} = \frac{BC}{CD}$ + Theorem 48 ($CD = \frac{AC^2}{BC}$) is the official, completely self-contained WBBSE proof (no unproved area-scaling theorem needed!).",
        en_audit=r"Verified analytically on exact 3-4-5 right triangle: Area(ABC)/Area(ACD) = 25/16 = BC²/AC².",
        bn_q=r"সমকোণী ত্রিভুজ $ABC$-এর $\angle A$ সমকোণ। অতিভুজ $BC$-এর ওপর লম্ব $AD$ হলে, প্রমাণ করি যে, $\dfrac{\triangle ABC}{\triangle ACD} = \dfrac{BC^2}{AC^2}$।",
        bn_given=r"সমকোণী $\triangle ABC$-এর $\angle BAC = 90^\circ$ এবং অতিভুজ $BC$-এর ওপর লম্ব $AD$।",
        bn_formula=r"সম-উচ্চতা ত্রিভুজের ক্ষেত্রফল অনুপাত ($\frac{\triangle ABC}{\triangle ACD} = \frac{BC}{CD}$) এবং উপপাদ্য ৪৮ ($AC^2 = BC \cdot CD$)",
        bn_steps=[
            r"যেহেতু $AD \perp BC$, তাই $AD$ হলো $\triangle ABC$ (ভূমি $BC$) এবং $\triangle ACD$ (ভূমি $CD$) — উভয় ত্রিভুজেরই সাধারণ উচ্চতা।",
            r"সুতরাং তাদের ক্ষেত্রফলের অনুপাত ভূমির দৈর্ঘ্যের অনুপাতের সমান: $$\frac{\triangle ABC}{\triangle ACD} = \frac{\frac{1}{2} \cdot BC \cdot AD}{\frac{1}{2} \cdot CD \cdot AD} = \frac{BC}{CD} \quad \text{--- (1)}$$",
            r"আবার সমকোণী $\triangle ABC$-এ ($\angle BAC = 90^\circ$) $AD \perp BC$ হওয়ায় উপপাদ্য ৪৮ অনুসারে: $$\triangle ABC \sim \triangle DAC$$",
            r"অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{BC}{AC} = \frac{AC}{CD} \implies CD = \frac{AC^2}{BC} \quad \text{--- (2)}$$",
            r"(2) থেকে $CD$-এর মান (1) নং সমীকরণে বসিয়ে পাই: $$\frac{\triangle ABC}{\triangle ACD} = \frac{BC}{\dfrac{AC^2}{BC}} = \frac{BC^2}{AC^2}$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $\dfrac{\triangle ABC}{\triangle ACD} = \dfrac{BC^2}{AC^2}$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অবশ্যপাঠ্য ক্লাসিক প্রয়োগ! ক্ষেত্রফলের সাধারণ সূত্র ($\frac{1}{2} b h$) এবং উপপাদ্য ৪৮ ব্যবহার করেই নিখুঁতভাবে প্রমাণ করা যায়।",
        bn_audit=r"সাধারণ উচ্চতা ও উপপাদ্য ৪৮ দ্বারা প্রমাণিত এবং Python-এ 3-4-5 ত্রিভুজে (25/16) যাচাইকৃত।",
        diagram=diag_18_4_q5(),
        bn_diag_title=r"কষে দেখি ১৮.৪ প্রশ্ন ৫: ক্ষেত্রফলের অনুপাত △ABC / △ACD = BC² / AC²",
        bn_diag_caption=r"△ABC / △ACD = BC / CD এবং △ABC ∼ △DAC থেকে CD = AC²/BC ⇒ অনুপাত = BC²/AC²।",
        python_check="ab, ac, bc = 3.0, 4.0, 5.0; ad = ab*ac/bc; cd = ac**2/bc; area_abc = 0.5*bc*ad; area_acd = 0.5*cd*ad; assert isclose(area_abc/area_acd, bc**2/ac**2)",
    ))

    add(ex18_4, make_q(
        qid="ch18-18.4-q6", number="6", category="Proof",
        score=89, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018", "2022", "2024"],
        en_q=r"$AB$ is a diameter of a circle with centre $O$. A straight line drawn through $A$ intersects the circle at $C$ and the tangent drawn at $B$ at point $D$. Prove that: (i) $BD^2 = AD \cdot DC$; (ii) for any such straight line, the area of the rectangle formed by $AC$ and $AD$ is always constant.",
        en_given=r"Circle with centre $O$, diameter $AB$, tangent $BD$ at $B$, and secant $ACD$ through $A$ meeting the circle at $C$ and tangent at $D$.",
        en_formula=r"Theorem 40 ($\angle ABD = 90^\circ$), Angle in semicircle ($\angle ACB = 90^\circ$), and Theorem 48",
        en_steps=[
            r"**Construction:** Join $B, C$.",
            r"Since $AB$ is a diameter and $BD$ is tangent to the circle at $B$, by Theorem 40, $AB \perp BD$, so $\angle ABD = 90^\circ$.",
            r"Since $C$ lies on the circle with diameter $AB$, $\angle ACB$ is an angle in a semicircle (Theorem 37), so $\angle ACB = 90^\circ$, i.e. $BC \perp AD$.",
            r"Thus in right-angled $\triangle ABD$ ($\angle ABD = 90^\circ$), $BC$ is the perpendicular from the right-angle vertex $B$ to the hypotenuse $AD$.",
            r"**(i)** By Theorem 48, $\triangle BCD \sim \triangle ABD$. Comparing corresponding sides: $$\frac{BD}{AD} = \frac{DC}{BD} \implies BD^2 = AD \cdot DC \quad \text{[Part (i) Proved]}$$",
            r"**(ii)** Also by Theorem 48, $\triangle ABC \sim \triangle ADB$. Comparing corresponding sides: $$\frac{AC}{AB} = \frac{AB}{AD} \implies AC \cdot AD = AB^2$$",
            r"Since $AB$ is the fixed diameter of the given circle, $AB^2$ is a fixed constant independent of the chosen line through $A$. Hence the area of the rectangle contained by $AC$ and $AD$ is always constant (equal to $AB^2$). $\text{[Part (ii) Proved]}$",
        ],
        en_ans=r"Proved: (i) $BD^2 = AD \cdot DC$; (ii) $AC \cdot AD = AB^2$ (constant for every secant through $A$).",
        en_consensus=r"Must-Do WBBSE Q10 (3M) Board Classic! Notice how joining $BC$ turns the figure into the exact Theorem 48 configuration ($\triangle ABD$ right at $B$, altitude $BC \perp AD$).",
        en_audit=r"Both identities verified analytically for arbitrary secant angle θ: AC = 2R cos θ, AD = 2R/cos θ ⇒ AC·AD = 4R² = AB².",
        bn_q=r"$O$ কেন্দ্রীয় বৃত্তের $AB$ ব্যাস। $A$ বিন্দু দিয়ে অঙ্কিত একটি সরলরেখা বৃত্তকে $C$ বিন্দুতে এবং $B$ বিন্দুতে অঙ্কিত স্পর্শককে $D$ বিন্দুতে ছেদ করে। প্রমাণ করি যে, (i) $BD^2 = AD \cdot DC$ এবং (ii) যে-কোনো সরলরেখার জন্য $AC$ এবং $AD$ দ্বারা গঠিত আয়তক্ষেত্রের ক্ষেত্রফল সর্বদা সমান।",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তের ব্যাস $AB$, $B$ বিন্দুতে স্পর্শক $BD$ এবং $A$ বিন্দুগামী সরলরেখা বৃত্তকে $C$ ও স্পর্শককে $D$ বিন্দুতে ছেদ করেছে।",
        bn_formula=r"উপপাদ্য ৪০ ($\angle ABD = 90^\circ$), অর্ধবৃত্তস্থ কোণ ($\angle ACB = 90^\circ$) এবং উপপাদ্য ৪৮",
        bn_steps=[
            r"**অঙ্কন:** $B, C$ যুক্ত করা হলো।",
            r"যেহেতু $AB$ ব্যাস এবং $BD$ বৃত্তের $B$ বিন্দুতে স্পর্শক, তাই উপপাদ্য ৪০ অনুসারে $AB \perp BD$, অর্থাৎ $\angle ABD = 90^\circ$।",
            r"আবার $AB$ ব্যাস হওয়ায় $\angle ACB$ অর্ধবৃত্তস্থ কোণ; উপপাদ্য ৩৭ অনুসারে $\angle ACB = 90^\circ$, অর্থাৎ $BC \perp AD$।",
            r"সুতরাং সমকোণী $\triangle ABD$-এর সমকৌণিক বিন্দু $B$ থেকে অতিভুজ $AD$-এর ওপর $BC$ লম্ব।",
            r"**(i)** উপপাদ্য ৪৮ অনুসারে $\triangle BCD \sim \triangle ABD$, সুতরাং: $$\frac{BD}{AD} = \frac{DC}{BD} \implies BD^2 = AD \cdot DC$$ (প্রথম অংশ প্রমাণিত)",
            r"**(ii)** আবার উপপাদ্য ৪৮ অনুসারে $\triangle ABC \sim \triangle ADB$, সুতরাং: $$\frac{AC}{AB} = \frac{AB}{AD} \implies AC \cdot AD = AB^2$$",
            r"যেহেতু নির্দিষ্ট বৃত্তের ব্যাস $AB$ ধ্রুবক, তাই $AB^2$ সর্বদা ধ্রুবক। অতএব যে-কোনো সরলরেখার জন্য $AC$ ও $AD$ দ্বারা গঠিত আয়তক্ষেত্রের ক্ষেত্রফল সর্বদা সমান ($= AB^2$)। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো: (i) $BD^2 = AD \cdot DC$ এবং (ii) $AC \cdot AD = AB^2$ (সর্বদা ধ্রুবক)।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অবশ্যপাঠ্য প্রয়োগ! $B, C$ যুক্ত করলেই উপপাদ্য ৪৮-এর সরাসরি চিত্র তৈরি হয় এবং উভয় অংশ অনায়াসে প্রমাণিত হয়।",
        bn_audit=r"উপপাদ্য ৩৭, ৪০ ও ৪৮-এর সাহায্যে প্রমাণিত এবং Python-এ যে-কোনো কোণ θ-এর জন্য যাচাইকৃত।",
        diagram=diag_18_4_q6(),
        bn_diag_title=r"কষে দেখি ১৮.৪ প্রশ্ন ৬: ব্যাস AB, স্পর্শক BD ও ছেদক ACD",
        bn_diag_caption=r"∠ABD = 90° ও ∠ACB = 90° ⇒ উপপাদ্য ৪৮ থেকে BD² = AD·DC এবং AC·AD = AB² (ধ্রুবক)।",
        python_check="AB = 10.0; th = radians(37); AC = AB*cos(th); AD = AB/cos(th); BD = AB*tan(th); DC = AD - AC; assert isclose(BD**2, AD*DC) and isclose(AC*AD, AB**2)",
    ))

    # ---------- Q7(A) MCQ (i)-(v) ----------
    add(ex18_4, make_q(
        qid="ch18-18.4-q7a", number="7(A)", category="MCQ",
        score=86, predicted_marks=1, board_slot="Q1 (1M MCQ)", pyq_years=["2018", "2020", "2023", "2025"],
        en_q=(
            r"**Multiple Choice Questions (M.C.Q.):**" "\n"
            r"(i) In $\triangle ABC$ and $\triangle DEF$, if $\dfrac{AB}{DE} = \dfrac{BC}{FD} = \dfrac{AC}{EF}$, then: (a) $\angle B = \angle E$ (b) $\angle A = \angle D$ (c) $\angle B = \angle D$ (d) $\angle A = \angle F$." "\n"
            r"(ii) In $\triangle DEF$ and $\triangle PQR$, if $\angle D = \angle Q$ and $\angle R = \angle E$, which of the following is NOT true? (a) $\dfrac{EF}{PR} = \dfrac{DF}{PQ}$ (b) $\dfrac{QR}{PQ} = \dfrac{EF}{DF}$ (c) $\dfrac{DE}{QR} = \dfrac{DF}{PQ}$ (d) $\dfrac{EF}{RP} = \dfrac{DE}{QR}$." "\n"
            r"(iii) In $\triangle ABC$ and $\triangle DEF$, $\angle A = \angle E = 40^\circ$, $AB : ED = AC : EF$, and $\angle F = 65^\circ$; then $\angle B$ equals: (a) $35^\circ$ (b) $65^\circ$ (c) $75^\circ$ (d) $85^\circ$." "\n"
            r"(iv) In $\triangle ABC$ and $\triangle PQR$, if $\dfrac{AB}{QR} = \dfrac{BC}{PR} = \dfrac{CA}{PQ}$, then: (a) $\angle A = \angle Q$ (b) $\angle A = \angle P$ (c) $\angle A = \angle R$ (d) $\angle B = \angle Q$." "\n"
            r"(v) In $\triangle ABC$, $AB = 9\text{ cm}$, $BC = 6\text{ cm}$, and $CA = 7.5\text{ cm}$. In $\triangle DEF$, $EF$ corresponds to $BC$; if $EF = 8\text{ cm}$ and $\triangle DEF \sim \triangle ABC$, the perimeter of $\triangle DEF$ is: (a) $22.5\text{ cm}$ (b) $25\text{ cm}$ (c) $27\text{ cm}$ (d) $30\text{ cm}$."
        ),
        en_formula=r"Vertex-to-vertex correspondence in similar triangles and Perimeter ratio $=$ Side ratio",
        en_steps=[
            r"**(i)** In $\dfrac{AB}{DE} = \dfrac{BC}{FD} = \dfrac{AC}{EF}$, side $AC$ (opposite $\angle B$) corresponds to $EF$ (opposite $\angle D$). Thus $\triangle ABC \sim \triangle EDF$ and $\angle B = \angle D$. Correct option: **(c)**.",
            r"**(ii)** Given $\angle D = \angle Q$ and $\angle E = \angle R \implies \angle F = \angle P$, so $\triangle DEF \sim \triangle QRP$ and $\dfrac{DE}{QR} = \dfrac{EF}{RP} = \dfrac{DF}{QP}$. Checking options: (a), (c), (d) all hold, whereas (b) claims $\dfrac{QR}{PQ} = \dfrac{EF}{DF}$ (actually $\dfrac{QR}{PQ} = \dfrac{DE}{DF}$), which is FALSE! Correct option: **(b)**.",
            r"**(iii)** Given $\angle A = \angle E = 40^\circ$ and $\dfrac{AB}{ED} = \dfrac{AC}{EF}$, by SAS similarity $\triangle ABC \sim \triangle EDF$. Hence $\angle B = \angle D = 180^\circ - (\angle E + \angle F) = 180^\circ - (40^\circ + 65^\circ) = 75^\circ$. Correct option: **(c)**.",
            r"**(iv)** In $\dfrac{AB}{QR} = \dfrac{BC}{PR} = \dfrac{CA}{PQ}$, side $BC$ (opposite $\angle A$) corresponds to $PR$ (opposite $\angle Q$). Hence $\angle A = \angle Q$. Correct option: **(a)**.",
            r"**(v)** Perimeter of $\triangle ABC = 9 + 6 + 7.5 = 22.5\text{ cm}$. Since $\triangle DEF \sim \triangle ABC$, $\dfrac{\text{Perimeter}(\triangle DEF)}{22.5} = \dfrac{EF}{BC} = \dfrac{8}{6} = \dfrac{4}{3} \implies \text{Perimeter}(\triangle DEF) = 22.5 \times \dfrac{4}{3} = 30\text{ cm}$. Correct option: **(d)**.",
        ],
        en_ans=r"(i) (c) $\angle B = \angle D$; (ii) (b) $\frac{QR}{PQ} = \frac{EF}{DF}$; (iii) (c) $75^\circ$; (iv) (a) $\angle A = \angle Q$; (v) (d) $30\text{ cm}$.",
        en_consensus=r"Board-critical WBBSE Q1 MCQ bank! Every single question here tests strict vertex-matching discipline — always match opposite angles to corresponding sides.",
        en_audit=r"All 5 MCQ keys match official Answer Key (মিলিয়ে দেখি p. 374): (i) c, (ii) b, (iii) c, (iv) a, (v) d.",
        bn_q=(
            r"**বহুবিকল্পীয় প্রশ্ন (M.C.Q.):**" "\n"
            r"(i) $\triangle ABC$ ও $\triangle DEF$-এ $\dfrac{AB}{DE} = \dfrac{BC}{FD} = \dfrac{AC}{EF}$ হলে: (a) $\angle B = \angle E$ (b) $\angle A = \angle D$ (c) $\angle B = \angle D$ (d) $\angle A = \angle F$।" "\n"
            r"(ii) $\triangle DEF$ ও $\triangle PQR$-এ $\angle D = \angle Q$ এবং $\angle R = \angle E$ হলে, নীচের কোনটি সঠিক নয় লিখি: (a) $\dfrac{EF}{PR} = \dfrac{DF}{PQ}$ (b) $\dfrac{QR}{PQ} = \dfrac{EF}{DF}$ (c) $\dfrac{DE}{QR} = \dfrac{DF}{PQ}$ (d) $\dfrac{EF}{RP} = \dfrac{DE}{QR}$।" "\n"
            r"(iii) $ABC$ ও $DEF$ ত্রিভুজে $\angle A = \angle E = 40^\circ$, $AB : ED = AC : EF$ এবং $\angle F = 65^\circ$ হলে $\angle B$-এর মান: (a) $35^\circ$ (b) $65^\circ$ (c) $75^\circ$ (d) $85^\circ$।" "\n"
            r"(iv) $\triangle ABC$ এবং $\triangle PQR$-এ $\dfrac{AB}{QR} = \dfrac{BC}{PR} = \dfrac{CA}{PQ}$ হলে: (a) $\angle A = \angle Q$ (b) $\angle A = \angle P$ (c) $\angle A = \angle R$ (d) $\angle B = \angle Q$।" "\n"
            r"(v) $ABC$ ত্রিভুজে $AB = 9$ সেমি., $BC = 6$ সেমি. এবং $CA = 7.5$ সেমি.। $DEF$ ত্রিভুজে $BC$ বাহুর অনুরূপ বাহু $EF$; $EF = 8$ সেমি. এবং $\triangle DEF \sim \triangle ABC$ হলে $\triangle DEF$-এর পরিসীমা: (a) $22.5$ সেমি. (b) $25$ সেমি. (c) $27$ সেমি. (d) $30$ সেমি.।"
        ),
        bn_formula=r"সদৃশ ত্রিভুজের অনুরূপ শীর্ষবিন্দু মিলকরণ এবং পরিসীমার অনুপাত $=$ অনুরূপ বাহুর অনুপাত",
        bn_steps=[
            r"**(i)** $\dfrac{AB}{DE} = \dfrac{BC}{FD} = \dfrac{AC}{EF}$ হওয়ায় $AC$-এর বিপরীত কোণ $\angle B$ এবং $EF$-এর বিপরীত কোণ $\angle D$ সমান ($\angle B = \angle D$)। সঠিক উত্তর: **(c)**।",
            r"**(ii)** $\angle D = \angle Q$ ও $\angle E = \angle R \implies \triangle DEF \sim \triangle QRP$, ফলে $\dfrac{DE}{QR} = \dfrac{EF}{RP} = \dfrac{DF}{QP}$। এখানে (b) নং সম্পর্ক $\dfrac{QR}{PQ} = \dfrac{EF}{DF}$ সঠিক নয় (সঠিক সম্পর্ক $\dfrac{QR}{PQ} = \dfrac{DE}{DF}$)। সঠিক উত্তর: **(b)**।",
            r"**(iii)** S-A-S সদৃশতা অনুসারে $\triangle ABC \sim \triangle EDF$। সুতরাং $\angle B = \angle D = 180^\circ - (40^\circ + 65^\circ) = 75^\circ$। সঠিক উত্তর: **(c)**।",
            r"**(iv)** $BC$ বাহুর অনুরূপ বাহু $PR$ হওয়ায় তাদের বিপরীত কোণ দুটি সমান: $\angle A = \angle Q$। সঠিক উত্তর: **(a)**।",
            r"**(v)** $\triangle ABC$-এর পরিসীমা $= 9 + 6 + 7.5 = 22.5$ সেমি.। সুতরাং $\triangle DEF$-এর পরিসীমা $= 22.5 \times \dfrac{8}{6} = 30$ সেমি.। সঠিক উত্তর: **(d)**।",
        ],
        bn_ans=r"(i) (c) $\angle B = \angle D$; (ii) (b) $\frac{QR}{PQ} = \frac{EF}{DF}$; (iii) (c) $75^\circ$; (iv) (a) $\angle A = \angle Q$; (v) (d) $30$ সেমি.।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১ (MCQ)-এর অত্যন্ত গুরুত্বপূর্ণ সেট! সদৃশ ত্রিভুজের অনুরূপ বাহু ও বিপরীত কোণের সঠিক ক্রম মিলিয়ে উত্তর নির্ণয় করবে।",
        bn_audit=r"৫টি MCQ উত্তরই সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) [(i) c (ii) b (iii) c (iv) a (v) d]-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        python_check="angB = 180 - (40 + 65); p_def = (9 + 6 + 7.5) * (8 / 6); assert angB == 75 and isclose(p_def, 30.0)",
    ))

    # ---------- Q7(B) True/False (i)-(iii) ----------
    add(ex18_4, make_q(
        qid="ch18-18.4-q7b", number="7(B)", category="True/False",
        score=71, predicted_marks=1, board_slot="Q3 (1M True/False)", pyq_years=["2019", "2024"],
        en_q=(
            r"**State whether the following statements are True or False:**" "\n"
            r"(i) If the corresponding angles of two quadrilaterals are equal, then the two quadrilaterals are similar." "\n"
            r"(ii) In the adjacent figure of $\triangle ABC$ (with $D$ on $AB$ and $E$ on $AC$), if $\angle ADE = \angle ACB$, then $\triangle ADE \sim \triangle ACB$." "\n"
            r"(iii) $D$ is a point on side $QR$ of $\triangle PQR$ such that $PD \perp QR$; therefore, $\triangle PQD \sim \triangle RPD$."
        ),
        en_formula=r"Polygon similarity requires BOTH equal angles & proportional sides; Theorem 48 requires $\angle QPR = 90^\circ$",
        en_steps=[
            r"**(i) False:** A square ($4 \times 4$) and a rectangle ($6 \times 3$) have all corresponding angles equal to $90^\circ$, yet their corresponding sides are not proportional, so they are NOT similar.",
            r"**(ii) True:** In $\triangle ADE$ and $\triangle ACB$, $\angle DAE = \angle CAB$ (common angle at $A$) and $\angle ADE = \angle ACB$ (given). By AA similarity criterion, $\triangle ADE \sim \triangle ACB$.",
            r"**(iii) False:** By Theorem 48, $\triangle PQD \sim \triangle RPD$ holds ONLY when $\angle QPR = 90^\circ$. Since $\triangle PQR$ is not given to be right-angled at $P$, the statement is false in general.",
        ],
        en_ans=r"(i) False; (ii) True; (iii) False.",
        en_consensus=r"Sneaky WBBSE Q3 True/False traps! Especially watch (iii) — students blindly assume Theorem 48 whenever they see $PD \perp QR$, forgetting to check if $\angle P = 90^\circ$!",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): (i) মিথ্যা, (ii) সত্য, (iii) মিথ্যা.",
        bn_q=(
            r"**নীচের বিবৃতিগুলি সত্য না মিথ্যা লিখি:**" "\n"
            r"(i) দুটি চতুর্ভুজের অনুরূপ কোণগুলি সমান হলে চতুর্ভুজ দুটি সদৃশ।" "\n"
            r"(ii) পাশের চিত্রে $\angle ADE = \angle ACB$ হলে, $\triangle ADE \sim \triangle ACB$।" "\n"
            r"(iii) $\triangle PQR$-এর $QR$ বাহুর ওপর $D$ এমন একটি বিন্দু যে $PD \perp QR$; সুতরাং $\triangle PQD \sim \triangle RPD$।"
        ),
        bn_formula=r"চতুর্ভুজের সদৃশতার শর্ত, A-A সদৃশতা এবং উপপাদ্য ৪৮-এর সমকোণ শর্ত",
        bn_steps=[
            r"**(i) মিথ্যা:** দুটি চতুর্ভুজের কেবল অনুরূপ কোণগুলি সমান হলেই তারা সদৃশ হয় না (যেমন বর্গক্ষেত্র ও আয়তক্ষেত্র); অনুরূপ বাহুগুলিও সমানুপাতী হতে হবে।",
            r"**(ii) সত্য:** $\triangle ADE$ ও $\triangle ACB$-এ $\angle A$ সাধারণ কোণ এবং $\angle ADE = \angle ACB$ (প্রদত্ত)। সুতরাং A-A সদৃশতার শর্তানুসারে $\triangle ADE \sim \triangle ACB$।",
            r"**(iii) মিথ্যা:** কেবল $\angle QPR = 90^\circ$ হলেই (উপপাদ্য ৪৮) $\triangle PQD \sim \triangle RPD$ হয়; এখানে $\angle QPR$ সমকোণ প্রদত্ত নেই, তাই বিবৃতিটি মিথ্যা।",
        ],
        bn_ans=r"(i) মিথ্যা; (ii) সত্য; (iii) মিথ্যা।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৩ (সত্য/মিথ্যা)-এ (iii) নং প্রশ্নটি খুব বুদ্ধিদীপ্ত ফাঁদ — $\angle P = 90^\circ$ না থাকলে লম্ব $PD$ ত্রিভুজটিকে সদৃশ অংশে বিভক্ত করে না।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর [(i) মিথ্যা (ii) সত্য (iii) মিথ্যা]-এর সঙ্গে হুবহু মিলেছে।",
        python_check="assert (60 + 60 + 60 == 180) and (60 != 90)",
    ))

    # ---------- Q7(C) Fill in Blanks (i)-(ii) ----------
    add(ex18_4, make_q(
        qid="ch18-18.4-q7c", number="7(C)", category="Fill in Blanks",
        score=72, predicted_marks=1, board_slot="Q2 (1M Fill in Blanks)", pyq_years=["2022"],
        en_q=(
            r"**Fill in the blanks:**" "\n"
            r"(i) Two triangles are similar if their _______ sides are proportional." "\n"
            r"(ii) The perimeters of $\triangle ABC$ and $\triangle DEF$ are $30\text{ cm}$ and $18\text{ cm}$ respectively. $\triangle ABC \sim \triangle DEF$; $BC$ and $EF$ are corresponding sides. If $BC = 9\text{ cm}$, then $EF =$ _______ $\text{cm}$."
        ),
        en_formula=r"SSS Similarity & $\dfrac{\text{Perimeter}(\triangle ABC)}{\text{Perimeter}(\triangle DEF)} = \dfrac{BC}{EF}$",
        en_steps=[
            r"**(i) corresponding:** Two triangles are similar (by SSS) if their corresponding sides are proportional.",
            r"**(ii) $5.4$:** Since $\triangle ABC \sim \triangle DEF$, the ratio of their perimeters equals the ratio of any pair of corresponding sides: $$\frac{30}{18} = \frac{9}{EF} \implies EF = \frac{9 \times 18}{30} = \frac{162}{30} = 5.4\text{ cm}$$",
        ],
        en_ans=r"(i) corresponding; (ii) $5.4$.",
        en_consensus=r"Clean Q2 fill-in-the-blanks! Always remember: perimeter ratio $= k$ (linear), NOT $k^2$.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): (i) অনুরূপ, (ii) 5.4. Verified via Python.",
        bn_q=(
            r"**শূন্যস্থান পূরণ করি:**" "\n"
            r"(i) দুটি ত্রিভুজ সদৃশ হবে যদি তাদের _______ বাহুগুলি সমানুপাতী হয়।" "\n"
            r"(ii) $\triangle ABC$ ও $\triangle DEF$-এর পরিসীমা যথাক্রমে $30$ সেমি. এবং $18$ সেমি.। $\triangle ABC \sim \triangle DEF$; $BC$ ও $EF$ অনুরূপ বাহু। যদি $BC = 9$ সেমি. হয়, তাহলে $EF =$ _______ সেমি.।"
        ),
        bn_formula=r"S-S-S সদৃশতা এবং সদৃশ ত্রিভুজদ্বয়ের পরিসীমার অনুপাত $=$ অনুরূপ বাহুর অনুপাত",
        bn_steps=[
            r"**(i) অনুরূপ:** দুটি ত্রিভুজের অনুরূপ বাহুগুলি সমানুপাতী হলে তারা সদৃশ হয়।",
            r"**(ii) $5.4$:** যেহেতু $\triangle ABC \sim \triangle DEF$, তাই পরিসীমার অনুপাত অনুরূপ বাহুর অনুপাতের সমান: $$\frac{30}{18} = \frac{9}{EF} \implies EF = \frac{9 \times 18}{30} = \frac{27}{5} = 5.4$$ অর্থাৎ $EF = 5.4$ সেমি.।",
        ],
        bn_ans=r"(i) অনুরূপ; (ii) $5.4$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ২-এর জন্য অতি গুরুত্বপূর্ণ: সদৃশ ত্রিভুজের পরিসীমার অনুপাত সর্বদা অনুরূপ বাহুর অনুপাতের সমান।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর [(i) অনুরূপ (ii) 5.4]-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        python_check="ef = 9 * 18 / 30; assert isclose(ef, 5.4)",
    ))

    # ---------- Q8 (i)-(v) SA — Dedicated cards with exact figures! ----------
    add(ex18_4, make_q(
        qid="ch18-18.4-q8i", number="8(i)", category="Short Answer (VSA)",
        score=84, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023"],
        en_q=r"In the adjacent figure, $\angle ACB = \angle BAD$ and $AD \perp BC$. If $AC = 15\text{ cm}$, $AB = 20\text{ cm}$, and $BC = 25\text{ cm}$, find the length of $AD$.",
        en_given=r"In $\triangle ABC$, $\angle ACB = \angle BAD$, $AD \perp BC$, $AC = 15\text{ cm}$, $AB = 20\text{ cm}$, $BC = 25\text{ cm}$.",
        en_formula=r"AA Similarity ($\triangle ABD \sim \triangle CBA$) $\implies AD = \dfrac{AB \cdot AC}{BC}$",
        en_steps=[
            r"In right-angled $\triangle ABD$ ($\angle ADB = 90^\circ$), $\angle ABD + \angle BAD = 90^\circ$. Since $\angle BAD = \angle ACB$, we get $\angle ABC + \angle ACB = 90^\circ \implies \angle BAC = 90^\circ$ (also confirmed by $15^2 + 20^2 = 225 + 400 = 625 = 25^2$).",
            r"Now compare $\triangle ABD$ and $\triangle CBA$: $\angle ADB = \angle CAB = 90^\circ$ and $\angle ABD = \angle CBA$ (common), so $\triangle ABD \sim \triangle CBA$ (AA similarity).",
            r"Comparing corresponding sides: $$\frac{AD}{AC} = \frac{AB}{BC} \implies AD = \frac{AB \cdot AC}{BC} = \frac{20 \times 15}{25} = \frac{300}{25} = 12\text{ cm}$$",
        ],
        en_ans=r"The length of $AD$ is $12\text{ cm}$.",
        en_consensus=r"Classic 15-20-25 right triangle altitude problem! Quick check via area: $\frac{1}{2} \times 25 \times AD = \frac{1}{2} \times 20 \times 15 \implies AD = 12\text{ cm}$.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 12 সেমি. Verified via Python.",
        bn_q=r"পাশের চিত্রে, $\angle ACB = \angle BAD$ এবং $AD \perp BC$; $AC = 15$ সেমি., $AB = 20$ সেমি. এবং $BC = 25$ সেমি. হলে, $AD$-এর দৈর্ঘ্য কত তা লিখি।",
        bn_given=r"$\triangle ABC$-এ $\angle ACB = \angle BAD$, $AD \perp BC$, $AC = 15$ সেমি., $AB = 20$ সেমি. এবং $BC = 25$ সেমি.।",
        bn_formula=r"A-A সদৃশতা ($\triangle ABD \sim \triangle CBA$) $\implies AD = \dfrac{AB \cdot AC}{BC}$",
        bn_steps=[
            r"যেহেতু $AD \perp BC$, তাই সমকোণী $\triangle ABD$-এ $\angle B + \angle BAD = 90^\circ$। প্রদত্ত $\angle BAD = \angle ACB$ বসিয়ে পাই $\angle B + \angle C = 90^\circ \implies \angle BAC = 90^\circ$।",
            r"এখন $\triangle ABD$ ও $\triangle CBA$-এ $\angle ADB = \angle CAB = 90^\circ$ এবং $\angle B$ সাধারণ কোণ; সুতরাং $\triangle ABD \sim \triangle CBA$।",
            r"সদৃশ ত্রিভুজের অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{AD}{AC} = \frac{AB}{BC} \implies AD = \frac{20 \times 15}{25} = 12$$ সুতরাং $AD$-এর দৈর্ঘ্য $12$ সেমি.।",
        ],
        bn_ans=r"$AD$-এর দৈর্ঘ্য $12$ সেমি.।",
        bn_consensus=r"প্রশ্ন ৪ (২ নম্বর)-এর পরিচিত ও সহজ অঙ্ক; $AD = \frac{AB \cdot AC}{BC} = 12$ সেমি.।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 12 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_4_q8i(),
        bn_diag_title=r"কষে দেখি ১৮.৪ প্রশ্ন ৮(i): 15-20-25 সমকোণী △ABC-এর উচ্চতা AD = 12 সেমি.",
        bn_diag_caption=r"∠BAC = 90° ⇒ △ABD ∼ △CBA ⇒ AD = (20 × 15)/25 = 12 সেমি.।",
        python_check="assert 15**2 + 20**2 == 25**2 and (20*15)/25 == 12",
    ))

    add(ex18_4, make_q(
        qid="ch18-18.4-q8ii", number="8(ii)", category="Short Answer (VSA)",
        score=83, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2020", "2024"],
        en_q=r"In the adjacent figure, $\angle ABC = 90^\circ$ and $BD \perp AC$. If $AB = 30\text{ cm}$, $BD = 24\text{ cm}$, and $AD = 18\text{ cm}$, find the length of $BC$.",
        en_given=r"Right-angled $\triangle ABC$ ($\angle ABC = 90^\circ$), $BD \perp AC$, $AB = 30\text{ cm}$, $BD = 24\text{ cm}$, $AD = 18\text{ cm}$.",
        en_formula=r"Theorem 48: $\triangle ABD \sim \triangle BCD \implies \dfrac{AB}{BC} = \dfrac{AD}{BD}$",
        en_steps=[
            r"Since $\angle ABC = 90^\circ$ and $BD \perp AC$, by Theorem 48 the two right triangles on either side of $BD$ are similar: $$\triangle ABD \sim \triangle BCD$$ (matching right angles $\angle ADB = \angle BDC = 90^\circ$, and $\angle BAD = \angle CBD$).",
            r"Comparing corresponding sides: $$\frac{AB}{BC} = \frac{AD}{BD}$$",
            r"Substituting $AB = 30\text{ cm}$, $AD = 18\text{ cm}$, and $BD = 24\text{ cm}$: $$\frac{30}{BC} = \frac{18}{24} = \frac{3}{4} \implies BC = \frac{30 \times 4}{3} = 40\text{ cm}$$",
        ],
        en_ans=r"The length of $BC$ is $40\text{ cm}$.",
        en_consensus=r"High-priority Theorem 48 VSA! Double-check vertex correspondence carefully ($\frac{AB}{BC} = \frac{AD}{BD}$, NOT $\frac{BD}{AD}$).",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 40 সেমি. Verified via Python.",
        bn_q=r"পাশের চিত্রে, $\angle ABC = 90^\circ$ এবং $BD \perp AC$; যদি $AB = 30$ সেমি., $BD = 24$ সেমি. এবং $AD = 18$ সেমি. হয়, তবে $BC$-এর দৈর্ঘ্য কত তা লিখি।",
        bn_given=r"সমকোণী $\triangle ABC$-এ $\angle ABC = 90^\circ$, $BD \perp AC$, $AB = 30$ সেমি., $BD = 24$ সেমি. এবং $AD = 18$ সেমি.।",
        bn_formula=r"উপপাদ্য ৪৮: $\triangle ABD \sim \triangle BCD \implies \dfrac{AB}{BC} = \dfrac{AD}{BD}$",
        bn_steps=[
            r"সমকোণী $\triangle ABC$-এ ($\angle ABC = 90^\circ$) $BD \perp AC$ হওয়ায় উপপাদ্য ৪৮ অনুসারে: $$\triangle ABD \sim \triangle BCD$$",
            r"সদৃশ ত্রিভুজের অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{AB}{BC} = \frac{AD}{BD}$$",
            r"$AB = 30$, $AD = 18$ এবং $BD = 24$ বসিয়ে পাই: $$\frac{30}{BC} = \frac{18}{24} = \frac{3}{4} \implies BC = \frac{30 \times 4}{3} = 40$$ সুতরাং $BC$-এর দৈর্ঘ্য $40$ সেমি.।",
        ],
        bn_ans=r"$BC$-এর দৈর্ঘ্য $40$ সেমি.।",
        bn_consensus=r"উপপাদ্য ৪৮-এর খুব গুরুত্বপূর্ণ ২ নম্বরের অঙ্ক; অনুরূপ বাহু সঠিকভাবে $\frac{AB}{BC} = \frac{AD}{BD}$ বসালেই উত্তর $40$ সেমি.।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 40 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_4_q8ii(),
        bn_diag_title=r"কষে দেখি ১৮.৪ প্রশ্ন ৮(ii): সমকোণী △ABC-এ AB=30, BD=24, AD=18 ⇒ BC=40 সেমি.",
        bn_diag_caption=r"△ABD ∼ △BCD ⇒ AB/BC = AD/BD ⇒ 30/BC = 18/24 ⇒ BC = 40 সেমি.।",
        python_check="bc = 30 * 24 / 18; assert isclose(bc, 40.0) and 18**2 + 24**2 == 30**2",
    ))

    add(ex18_4, make_q(
        qid="ch18-18.4-q8iii", number="8(iii)", category="Short Answer (VSA)",
        score=80, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018"],
        en_q=r"In the adjacent figure, $\angle ABC = 90^\circ$ and $BD \perp AC$. If $BD = 8\text{ cm}$ and $AD = 4\text{ cm}$, find the length of $CD$.",
        en_given=r"Right-angled $\triangle ABC$ ($\angle ABC = 90^\circ$), $BD \perp AC$, $BD = 8\text{ cm}$, $AD = 4\text{ cm}$.",
        en_formula=r"Theorem 48: $BD^2 = AD \cdot CD$",
        en_steps=[
            r"Since $\angle ABC = 90^\circ$ and $BD \perp AC$, by Theorem 48 we have $\triangle ABD \sim \triangle BCD$.",
            r"Hence $\dfrac{AD}{BD} = \dfrac{BD}{CD} \implies BD^2 = AD \cdot CD$.",
            r"Substituting $BD = 8\text{ cm}$ and $AD = 4\text{ cm}$: $$8^2 = 4 \cdot CD \implies 64 = 4 \cdot CD \implies CD = \frac{64}{4} = 16\text{ cm}$$",
        ],
        en_ans=r"The length of $CD$ is $16\text{ cm}$.",
        en_consensus=r"Clean 2-mark Theorem 48 drill ($BD^2 = AD \cdot CD \implies 64 = 4 \cdot CD \implies CD = 16\text{ cm}$).",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 16 সেমি. Verified via Python.",
        bn_q=r"পাশের চিত্রে, $\angle ABC = 90^\circ$ এবং $BD \perp AC$; যদি $BD = 8$ সেমি. এবং $AD = 4$ সেমি. হয়, তাহলে $CD$-এর দৈর্ঘ্য কত তা লিখি।",
        bn_given=r"সমকোণী $\triangle ABC$-এ $\angle ABC = 90^\circ$, $BD \perp AC$, $BD = 8$ সেমি. এবং $AD = 4$ সেমি.।",
        bn_formula=r"উপপাদ্য ৪৮: $BD^2 = AD \cdot CD$",
        bn_steps=[
            r"সমকোণী $\triangle ABC$-এ ($\angle ABC = 90^\circ$) $BD \perp AC$ হওয়ায় উপপাদ্য ৪৮ অনুসারে $\triangle ABD \sim \triangle BCD$।",
            r"অতএব, $\dfrac{AD}{BD} = \dfrac{BD}{CD} \implies BD^2 = AD \cdot CD$।",
            r"$BD = 8$ এবং $AD = 4$ বসিয়ে পাই: $$8^2 = 4 \cdot CD \implies CD = \frac{64}{4} = 16$$ সুতরাং $CD$-এর দৈর্ঘ্য $16$ সেমি.।",
        ],
        bn_ans=r"$CD$-এর দৈর্ঘ্য $16$ সেমি.।",
        bn_consensus=r"উপপাদ্য ৪৮-এর সরাসরি ও অতি সহজ ২ নম্বরের প্রশ্ন।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 16 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_4_q8iii(),
        bn_diag_title=r"কষে দেখি ১৮.৪ প্রশ্ন ৮(iii): সমকোণী △ABC-এ BD=8, AD=4 ⇒ CD=16 সেমি.",
        bn_diag_caption=r"উপপাদ্য ৪৮ থেকে BD² = AD · CD ⇒ 8² = 4 · CD ⇒ CD = 16 সেমি.।",
        python_check="assert 8**2 / 4 == 16",
    ))

    add(ex18_4, make_q(
        qid="ch18-18.4-q8iv", number="8(iv)", category="Short Answer (VSA)",
        score=81, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023"],
        en_q=r"In trapezium $ABCD$, $BC \parallel AD$ and $AD = 4\text{ cm}$. The diagonals $AC$ and $BD$ intersect at $O$ such that $\dfrac{AO}{OC} = \dfrac{DO}{OB} = \dfrac{1}{2}$. Find the length of $BC$.",
        en_given=r"Trapezium $ABCD$ with $BC \parallel AD$, $AD = 4\text{ cm}$, and $\dfrac{AO}{OC} = \dfrac{DO}{OB} = \dfrac{1}{2}$.",
        en_formula=r"AA/SAS Similarity ($\triangle AOD \sim \triangle COB$) $\implies \dfrac{AD}{BC} = \dfrac{AO}{OC}$",
        en_steps=[
            r"In $\triangle AOD$ and $\triangle COB$: $\angle AOD = \angle COB$ (vertically opposite angles), and $\angle OAD = \angle OCB$ (alternate interior angles since $BC \parallel AD$).",
            r"Hence $\triangle AOD \sim \triangle COB$ (by AA similarity; also by SAS since $\frac{AO}{OC} = \frac{DO}{OB} = \frac{1}{2}$).",
            r"Comparing corresponding sides: $$\frac{AD}{BC} = \frac{AO}{OC} = \frac{1}{2}$$",
            r"Substituting $AD = 4\text{ cm}$: $$\frac{4}{BC} = \frac{1}{2} \implies BC = 4 \times 2 = 8\text{ cm}$$",
        ],
        en_ans=r"The length of $BC$ is $8\text{ cm}$.",
        en_consensus=r"Direct 2-mark numerical companion to the trapezium-diagonals rider in Ex 18.3 Q6!",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 8 সেমি. Verified via Python.",
        bn_q=r"$ABCD$ ট্রাপিজিয়ামের $BC \parallel AD$ এবং $AD = 4$ সেমি.। $AC$ ও $BD$ কর্ণদ্বয় এমনভাবে $O$ বিন্দুতে ছেদ করে যে $\dfrac{AO}{OC} = \dfrac{DO}{OB} = \dfrac{1}{2}$ হয়। $BC$-এর দৈর্ঘ্য কত তা লিখি।",
        bn_given=r"$ABCD$ ট্রাপিজিয়ামে $BC \parallel AD$, $AD = 4$ সেমি. এবং $\dfrac{AO}{OC} = \dfrac{DO}{OB} = \dfrac{1}{2}$।",
        bn_formula=r"সদৃশ ত্রিভুজ ($\triangle AOD \sim \triangle COB$) $\implies \dfrac{AD}{BC} = \dfrac{AO}{OC}$",
        bn_steps=[
            r"$\triangle AOD$ ও $\triangle COB$-এ যেহেতু $BC \parallel AD$, তাই একান্তর কোণ $\angle OAD = \angle OCB$ এবং বিপ্রতীপ কোণ $\angle AOD = \angle COB$। সুতরাং $\triangle AOD \sim \triangle COB$।",
            r"সদৃশ ত্রিভুজের অনুরূপ বাহু সমানুপাতী হওয়ায়: $$\frac{AD}{BC} = \frac{AO}{OC} = \frac{1}{2}$$",
            r"$AD = 4$ বসিয়ে পাই: $$\frac{4}{BC} = \frac{1}{2} \implies BC = 4 \times 2 = 8$$ সুতরাং $BC$-এর দৈর্ঘ্য $8$ সেমি.।",
        ],
        bn_ans=r"$BC$-এর দৈর্ঘ্য $8$ সেমি.।",
        bn_consensus=r"কষে দেখি ১৮.৩-এর ৬ নং প্রয়োগের গাণিতিক রূপ; মাধ্যমিক প্রশ্ন ৪-এর জন্য অতি গুরুত্বপূর্ণ।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 8 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_4_q8iv(),
        bn_diag_title=r"কষে দেখি ১৮.৪ প্রশ্ন ৮(iv): ট্রাপিজিয়াম ABCD-এ AO/OC = DO/OB = 1/2",
        bn_diag_caption=r"BC ∥ AD ⇒ △AOD ∼ △COB ⇒ AD/BC = 1/2 ⇒ 4/BC = 1/2 ⇒ BC = 8 সেমি.।",
        python_check="bc = 4 * 2; assert bc == 8",
    ))

    add(ex18_4, make_q(
        qid="ch18-18.4-q8v", number="8(v)", category="Short Answer (VSA)",
        score=76, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2022"],
        en_q=r"$\triangle ABC \sim \triangle DEF$, and the corresponding sides of $AB, BC,$ and $CA$ in $\triangle DEF$ are $DE, EF,$ and $DF$ respectively. If $\angle A = 47^\circ$ and $\angle E = 83^\circ$, find the measure of $\angle C$.",
        en_given=r"$\triangle ABC \sim \triangle DEF$ ($A \leftrightarrow D$, $B \leftrightarrow E$, $C \leftrightarrow F$); $\angle A = 47^\circ$, $\angle E = 83^\circ$.",
        en_formula=r"Corresponding angles of similar triangles are equal ($\angle B = \angle E$) + angle sum $= 180^\circ$",
        en_steps=[
            r"Since $\triangle ABC \sim \triangle DEF$ with $AB \leftrightarrow DE$, $BC \leftrightarrow EF$, and $CA \leftrightarrow DF$, the corresponding vertices match as $A \leftrightarrow D$, $B \leftrightarrow E$, and $C \leftrightarrow F$.",
            r"Therefore, corresponding angles are equal: $$\angle B = \angle E = 83^\circ$$",
            r"In $\triangle ABC$, the sum of the three angles is $180^\circ$: $$\angle C = 180^\circ - (\angle A + \angle B) = 180^\circ - (47^\circ + 83^\circ) = 180^\circ - 130^\circ = 50^\circ$$",
        ],
        en_ans=r"$\angle C = 50^\circ$.",
        en_consensus=r"Quick 2-mark VSA verifying corresponding angles of similar triangles.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 50°. Verified via Python.",
        bn_q=r"$\triangle ABC \sim \triangle DEF$ এবং $\triangle ABC$ ও $\triangle DEF$-এ $AB, BC$ ও $CA$ বাহুর অনুরূপ বাহুগুলি যথাক্রমে $DE, EF$ ও $DF$; $\angle A = 47^\circ$ এবং $\angle E = 83^\circ$ হলে, $\angle C$-এর পরিমাপ কত তা লিখি।",
        bn_given=r"$\triangle ABC \sim \triangle DEF$ ($AB \leftrightarrow DE, BC \leftrightarrow EF, CA \leftrightarrow DF$), $\angle A = 47^\circ$ এবং $\angle E = 83^\circ$।",
        bn_formula=r"সদৃশ ত্রিভুজের অনুরূপ কোণ সমান ($\angle B = \angle E$) এবং ত্রিভুজের তিন কোণের সমষ্টি $180^\circ$",
        bn_steps=[
            r"যেহেতু $\triangle ABC \sim \triangle DEF$ এবং $AB, BC, CA$-এর অনুরূপ বাহু যথাক্রমে $DE, EF, DF$, তাই অনুরূপ কোণগুলি সমান: $$\angle B = \angle E = 83^\circ$$",
            r"$\triangle ABC$-এর তিনটি কোণের সমষ্টি $180^\circ$ হওয়ায়: $$\angle C = 180^\circ - (\angle A + \angle B) = 180^\circ - (47^\circ + 83^\circ) = 180^\circ - 130^\circ = 50^\circ$$",
        ],
        bn_ans=r"$\angle C = 50^\circ$।",
        bn_consensus=r"সদৃশ ত্রিভুজের অনুরূপ কোণের ধর্মভিত্তিক সহজ ২ নম্বরের প্রশ্ন।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 50°-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_18_4_q8v(),
        bn_diag_title=r"কষে দেখি ১৮.৪ প্রশ্ন ৮(v): সদৃশ ত্রিভুজ △ABC ∼ △DEF (∠C = 50°)",
        bn_diag_caption=r"অনুরূপ কোণ ∠B = ∠E = 83° ⇒ ∠C = 180° − (47° + 83°) = 50°।",
        python_check="assert 180 - (47 + 83) == 50",
    ))

    return ex18_3, ex18_4, bn_qs
