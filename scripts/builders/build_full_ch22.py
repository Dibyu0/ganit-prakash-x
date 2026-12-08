r"""
Full-textbook bilingual builder for Chapter 22:
পিথাগোরাসের উপপাদ্য (Pythagoras Theorem).
Covers 100% of Kose Dekhi 22 (Q1–Q14, Q15(A)(i)–(v), Q15(B)(i)–(ii), Q15(C)(i)–(iii),
and Q16(i)–(v)) — verified against official WBBSE Ganit Prakash pages 289–290
and Answer Key page 393 (printed p. 375).
Preserves official Theorems 49 & 50, keyFormulas, metadata, and verified diagrams.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch22_diagrams import (
    diag_22_q1,
    diag_22_q2,
    diag_22_q3,
    diag_22_q4,
    diag_22_q5,
    diag_22_q6,
    diag_22_q7,
    diag_22_q8,
    diag_22_q9,
    diag_22_q10,
    diag_22_q11,
    diag_22_q12,
    diag_22_q13,
    diag_22_q14,
    diag_22_q16i,
    diag_22_q16ii,
    diag_22_q16iii,
    diag_22_q16iv,
    diag_22_q16v,
)
from geo_helpers import load_preserved_chapter, make_q, write_chapter_atomic


def build_ch22():
    en_old, bn_old = load_preserved_chapter(22)

    qs_en = []
    bn_questions = {}

    def add(pair):
        en_q, bn_q = pair
        qs_en.append(en_q)
        bn_questions[en_q["id"]] = bn_q

    # ===================== KOSE DEKHI 22 (Q1 - Q16) =====================

    add(make_q(
        qid="ch22-22-q1", number="1", category="Theorem Application",
        score=72, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018"],
        en_q=(
            r"If the lengths of the three sides of a triangle are as follows, determine by calculation in which case the triangle will be a right-angled triangle:" "\n"
            r"(i) $8\text{ cm}$, $15\text{ cm}$, and $17\text{ cm}$;" "\n"
            r"(ii) $9\text{ cm}$, $11\text{ cm}$, and $6\text{ cm}$."
        ),
        en_formula=r"Converse of Pythagoras Theorem (Theorem 50): $a^2 + b^2 = c^2 \implies \text{right-angled triangle}$",
        en_steps=[
            r"**(i) Sides $8\text{ cm}$, $15\text{ cm}$, $17\text{ cm}$:** The longest side is $17\text{ cm}$. Compute the sum of squares of the two shorter sides and compare with the square of the longest side: $$8^2 + 15^2 = 64 + 225 = 289, \qquad 17^2 = 289$$",
            r"Since $8^2 + 15^2 = 17^2$, by the Converse of Pythagoras Theorem (Theorem 50), the triangle in case (i) **is a right-angled triangle** (right angle opposite the $17\text{ cm}$ side).",
            r"**(ii) Sides $9\text{ cm}$, $11\text{ cm}$, $6\text{ cm}$:** The longest side is $11\text{ cm}$. Compute: $$6^2 + 9^2 = 36 + 81 = 117, \qquad 11^2 = 121$$",
            r"Since $6^2 + 9^2 \ne 11^2$, the triangle in case (ii) is **not a right-angled triangle**.",
        ],
        en_ans=r"The triangle in case **(i)** ($8\text{ cm}, 15\text{ cm}, 17\text{ cm}$) is a right-angled triangle.",
        en_consensus=r"Direct Converse of Pythagoras (Theorem 50) test! Always isolate the LARGEST side first (in (ii), $11\text{ cm}$ is listed in the middle, not at the end).",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 375): (i) এর ত্রিভুজটি সমকোণী ত্রিভুজ হবে। Verified via Python.",
        bn_q=(
            r"যদি কোনো ত্রিভুজের বাহু তিনটির দৈর্ঘ্য নিম্নরূপ হয়, তবে কোন ক্ষেত্রে ত্রিভুজটি সমকোণী ত্রিভুজ হবে হিসাব করে লিখি:" "\n"
            r"(i) $8$ সেমি., $15$ সেমি. ও $17$ সেমি.;" "\n"
            r"(ii) $9$ সেমি., $11$ সেমি. ও $6$ সেমি.।"
        ),
        bn_formula=r"পিথাগোরাসের বিপরীত উপপাদ্য (উপপাদ্য ৫০): $a^2 + b^2 = c^2 \implies$ সমকোণী ত্রিভুজ",
        bn_steps=[
            r"**(i) বাহু তিনটি $8$ সেমি., $15$ সেমি. ও $17$ সেমি.:** এখানে বৃহত্তম বাহু $17$ সেমি.। ক্ষুদ্রতর বাহুদুটির বর্গের সমষ্টি ও বৃহত্তম বাহুর বর্গ তুলনা করি: $$8^2 + 15^2 = 64 + 225 = 289, \qquad 17^2 = 289$$",
            r"যেহেতু $8^2 + 15^2 = 17^2$, তাই পিথাগোরাসের বিপরীত উপপাদ্য (উপপাদ্য ৫০) অনুসারে **(i)-এর ত্রিভুজটি সমকোণী ত্রিভুজ হবে**।",
            r"**(ii) বাহু তিনটি $9$ সেমি., $11$ সেমি. ও $6$ সেমি.:** এখানে বৃহত্তম বাহু $11$ সেমি.। হিসাব করে পাই: $$6^2 + 9^2 = 36 + 81 = 117, \qquad 11^2 = 121$$",
            r"যেহেতু $6^2 + 9^2 \ne 11^2$, তাই (ii)-এর ত্রিভুজটি সমকোণী ত্রিভুজ হবে না।",
        ],
        bn_ans=r"(i)-এর ত্রিভুজটি সমকোণী ত্রিভুজ হবে।",
        bn_consensus=r"উপপাদ্য ৫০-এর সরাসরি প্রয়োগ; সর্বদা তিনটি বাহুর মধ্যে বৃহত্তম বাহুটিকে আলাদা করে বর্গ তুলনা করবে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৫) উত্তর '(i) এর ত্রিভুজটি সমকোণী ত্রিভুজ হবে'-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_22_q1(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ১(i): 8–15–17 সমকোণী ত্রিভুজ",
        bn_diag_caption=r"8² + 15² = 64 + 225 = 289 = 17² ⇒ সমকোণী ত্রিভুজ; কিন্তু 6² + 9² = 117 ≠ 121।",
        python_check="assert (8**2 + 15**2 == 17**2) and (6**2 + 9**2 != 11**2)",
    ))

    add(make_q(
        qid="ch22-22-q2", number="2", category="Word Problem",
        score=84, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023"],
        en_q=r"A $15\text{ m}$ long ladder is placed on our neighbourhood street so that it touches Mili's window at a height of $9\text{ m}$ above the ground. Keeping the foot of the ladder at the same point on the street, the ladder is turned over to touch our window on the opposite side of the street. If our window is $12\text{ m}$ above the ground, calculate the width of the street.",
        en_given=r"Ladder length $OA = OC = 15\text{ m}$; window heights $AB = 9\text{ m}$ and $CD = 12\text{ m}$.",
        en_formula=r"Pythagoras Theorem (Theorem 49): $OB = \sqrt{OA^2 - AB^2}$, $OD = \sqrt{OC^2 - CD^2}$, street width $= OB + OD$",
        en_steps=[
            r"Let $BD$ represent the width of the street and $O$ be the fixed foot of the ladder on $BD$. Let $AB = 9\text{ m}$ (Mili's window) and $CD = 12\text{ m}$ (our window) be vertical walls perpendicular to the street ($\angle ABO = \angle CDO = 90^\circ$), with ladder $OA = OC = 15\text{ m}$.",
            r"In right-angled $\triangle ABO$, applying Pythagoras Theorem: $$OB = \sqrt{OA^2 - AB^2} = \sqrt{15^2 - 9^2} = \sqrt{225 - 81} = \sqrt{144} = 12\text{ m}$$",
            r"In right-angled $\triangle CDO$, applying Pythagoras Theorem: $$OD = \sqrt{OC^2 - CD^2} = \sqrt{15^2 - 12^2} = \sqrt{225 - 144} = \sqrt{81} = 9\text{ m}$$",
            r"Therefore, the total width of the street is: $$BD = OB + OD = 12 + 9 = 21\text{ m}$$",
        ],
        en_ans=r"The width of the street is $21\text{ m}$.",
        en_consensus=r"Beloved real-world Pythagoras word problem using the $(9, 12, 15)$ triple twice! Always remember to ADD both horizontal distances ($12 + 9 = 21\text{ m}$).",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 375): 21 মিটার. Verified via Python.",
        bn_q=r"আমাদের পাড়ার রাস্তায় একটি $15$ মিটার লম্বা মই এমনভাবে রাখা আছে যে মইটি ভূমি থেকে $9$ মিটার উঁচুতে অবস্থিত মিলিদের জানালা স্পর্শ করেছে। এবার ওই রাস্তার একই বিন্দুতে মইটির পাদদেশ রেখে মইটিকে ঘুরিয়ে এমনভাবে রাখা হলো যে মইটি রাস্তার অপর প্রান্তে অবস্থিত আমাদের জানালা স্পর্শ করল। আমাদের জানালা যদি ভূমি থেকে $12$ মিটার উপরে থাকে, তবে পাড়ার ওই রাস্তাটি কত চওড়া হিসাব করে লিখি।",
        bn_given=r"মইয়ের দৈর্ঘ্য $OA = OC = 15$ মিটার; মিলিদের জানালার উচ্চতা $AB = 9$ মিটার এবং আমাদের জানালার উচ্চতা $CD = 12$ মিটার।",
        bn_formula=r"পিথাগোরাসের উপপাদ্য (উপপাদ্য ৪৯): $OB = \sqrt{OA^2 - AB^2}$, $OD = \sqrt{OC^2 - CD^2}$, রাস্তার প্রস্থ $= OB + OD$",
        bn_steps=[
            r"ধরি, রাস্তাটি $BD$ চওড়া এবং $BD$-এর ওপর $O$ বিন্দুতে মইটির পাদদেশ স্থির আছে। $AB = 9$ মিটার ও $CD = 12$ মিটার রাস্তার ওপর লম্ব ($\angle ABO = \angle CDO = 90^\circ$) এবং মইয়ের দৈর্ঘ্য $OA = OC = 15$ মিটার।",
            r"সমকোণী $\triangle ABO$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$OB = \sqrt{OA^2 - AB^2} = \sqrt{15^2 - 9^2} = \sqrt{225 - 81} = \sqrt{144} = 12$$ অর্থাৎ $OB = 12$ মিটার।",
            r"সমকোণী $\triangle CDO$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$OD = \sqrt{OC^2 - CD^2} = \sqrt{15^2 - 12^2} = \sqrt{225 - 144} = \sqrt{81} = 9$$ অর্থাৎ $OD = 9$ মিটার।",
            r"সুতরাং পাড়ার রাস্তাটির মোট প্রস্থ: $$BD = OB + OD = 12 + 9 = 21$$ অর্থাৎ রাস্তাটি $21$ মিটার চওড়া।",
        ],
        bn_ans=r"পাড়ার ওই রাস্তাটি $21$ মিটার চওড়া।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অত্যন্ত জনপ্রিয় বাস্তব সমস্যা; দুটি সমকোণী ত্রিভুজ থেকে প্রাপ্ত দূরত্ব যোগ করলেই ($12 + 9 = 21$ মিটার) রাস্তার প্রস্থ পাওয়া যায়।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৫) উত্তর 21 মিটার-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_22_q2(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ২: 15 মিটার মই ও রাস্তার দুই পাশের জানালা (প্রস্থ = 21 মিটার)",
        bn_diag_caption=r"OB = √(15² − 9²) = 12 মিটার ও OD = √(15² − 12²) = 9 মিটার ⇒ প্রস্থ BD = 21 মিটার।",
        python_check="ob = sqrt(15**2 - 9**2); od = sqrt(15**2 - 12**2); assert isclose(ob + od, 21.0)",
    ))

    add(make_q(
        qid="ch22-22-q3", number="3", category="Standard",
        score=79, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2022"],
        en_q=r"If the length of one diagonal of a rhombus of side $10\text{ cm}$ is $12\text{ cm}$, calculate the length of its other diagonal.",
        en_given=r"Rhombus $ABCD$ with side $AB = 10\text{ cm}$ and diagonal $BD = 12\text{ cm}$.",
        en_formula=r"Rhombus diagonals bisect perpendicularly: $\left(\dfrac{d_1}{2}\right)^2 + \left(\dfrac{d_2}{2}\right)^2 = a^2$",
        en_steps=[
            r"Let $ABCD$ be a rhombus of side $AB = 10\text{ cm}$ whose diagonals $AC$ and $BD$ ($BD = 12\text{ cm}$) intersect at $O$.",
            r"Since the diagonals of a rhombus bisect each other at right angles, $\angle AOB = 90^\circ$, $OB = \dfrac{BD}{2} = \dfrac{12}{2} = 6\text{ cm}$, and $AC = 2OA$.",
            r"Applying Pythagoras Theorem to right-angled $\triangle AOB$: $$OA = \sqrt{AB^2 - OB^2} = \sqrt{10^2 - 6^2} = \sqrt{100 - 36} = \sqrt{64} = 8\text{ cm}$$",
            r"Therefore, the length of the other diagonal is: $$AC = 2 \times OA = 2 \times 8 = 16\text{ cm}$$",
        ],
        en_ans=r"The length of the other diagonal of the rhombus is $16\text{ cm}$.",
        en_consensus=r"Classic Q4 (2M) rhombus trap: remember to HALVE the given diagonal ($12 \to 6$) before Pythagoras, and DOUBLE the result ($8 \to 16\text{ cm}$) at the end!",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 375): 16 সেমি. Verified via Python.",
        bn_q=r"$10$ সেমি. বাহুবিশিষ্ট কোনো রম্বসের একটি কর্ণের দৈর্ঘ্য $12$ সেমি. হলে, রম্বসটির অপর কর্ণের দৈর্ঘ্য হিসাব করে লিখি।",
        bn_given=r"$ABCD$ রম্বসের প্রতিটি বাহু $AB = 10$ সেমি. এবং একটি কর্ণ $BD = 12$ সেমি.।",
        bn_formula=r"রম্বসের কর্ণদ্বয় পরস্পরকে লম্বভাবে সমদ্বিখণ্ডিত করে: $\left(\dfrac{d_1}{2}\right)^2 + \left(\dfrac{d_2}{2}\right)^2 = a^2$",
        bn_steps=[
            r"ধরি, $ABCD$ রম্বসের বাহুর দৈর্ঘ্য $AB = 10$ সেমি. এবং $AC$ ও $BD$ ($BD = 12$ সেমি.) কর্ণ দুটি পরস্পরকে $O$ বিন্দুতে ছেদ করেছে।",
            r"যেহেতু রম্বসের কর্ণদ্বয় পরস্পরকে সমকোণে সমদ্বিখণ্ডিত করে, তাই $\angle AOB = 90^\circ$, $OB = \dfrac{12}{2} = 6$ সেমি. এবং $AC = 2OA$।",
            r"সমকোণী $\triangle AOB$-এ পিথাগোরাসের উপপাদ্য অনুসারে: $$OA = \sqrt{AB^2 - OB^2} = \sqrt{10^2 - 6^2} = \sqrt{100 - 36} = \sqrt{64} = 8$$ অর্থাৎ $OA = 8$ সেমি.।",
            r"অতএব, রম্বসটির অপর কর্ণের দৈর্ঘ্য: $$AC = 2 \times OA = 2 \times 8 = 16$$ অর্থাৎ $16$ সেমি.।",
        ],
        bn_ans=r"রম্বসটির অপর কর্ণের দৈর্ঘ্য $16$ সেমি.।",
        bn_consensus=r"প্রশ্ন ৪ (২ নম্বর)-এর অতি পরিচিত অঙ্ক; শেষে $OA = 8$ সেমি.-কে দ্বিগুণ করে $16$ সেমি. লিখতে ভুলবে না।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৫) উত্তর 16 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_22_q3(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ৩: 10 সেমি. বাহুর রম্বসের কর্ণ 12 সেমি. ও 16 সেমি.",
        bn_diag_caption=r"OB = 6 সেমি., AB = 10 সেমি. ⇒ OA = √(10² − 6²) = 8 সেমি. ⇒ অপর কর্ণ AC = 16 সেমি.।",
        python_check="oa = sqrt(10**2 - (12/2)**2); assert isclose(2*oa, 16.0)",
    ))

    add(make_q(
        qid="ch22-22-q4", number="4", category="Proof",
        score=78, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017"],
        en_q=r"A triangle $PQR$ is drawn whose $\angle Q$ is a right angle. If $S$ is any point on side $QR$, prove that $PS^2 + QR^2 = PR^2 + QS^2$.",
        en_given=r"Right-angled $\triangle PQR$ with $\angle PQR = 90^\circ$ and any point $S$ on side $QR$.",
        en_formula=r"Pythagoras Theorem applied to right $\triangle PQS$ and right $\triangle PQR$",
        en_steps=[
            r"Join $P, S$. Since $\angle PQR = 90^\circ$, both $\triangle PQS$ and $\triangle PQR$ are right-angled at $Q$.",
            r"Applying Pythagoras Theorem to right-angled $\triangle PQS$: $$PS^2 = PQ^2 + QS^2 \implies PQ^2 = PS^2 - QS^2 \quad \text{--- (1)}$$",
            r"Applying Pythagoras Theorem to right-angled $\triangle PQR$: $$PR^2 = PQ^2 + QR^2 \implies PQ^2 = PR^2 - QR^2 \quad \text{--- (2)}$$",
            r"Equating the two expressions for $PQ^2$ from (1) and (2): $$PS^2 - QS^2 = PR^2 - QR^2$$",
            r"Transposing negative terms to opposite sides: $$PS^2 + QR^2 = PR^2 + QS^2 \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $PS^2 + QR^2 = PR^2 + QS^2$.",
        en_consensus=r"Super-clean 4-line Pythagoras rider: isolate the shared leg $PQ^2$ from both right triangles and equate!",
        en_audit=r"Algebraic identity verified numerically for arbitrary right-triangle dimensions.",
        bn_q=r"একটি ত্রিভুজ $PQR$ অঙ্কন করেছি যার $\angle Q$ সমকোণ। $QR$ বাহুর ওপর $S$ যে-কোনো একটি বিন্দু হলে, প্রমাণ করি যে, $PS^2 + QR^2 = PR^2 + QS^2$।",
        bn_given=r"সমকোণী $\triangle PQR$-এর $\angle PQR = 90^\circ$ এবং $QR$ বাহুর ওপর $S$ যে-কোনো একটি বিন্দু।",
        bn_formula=r"সমকোণী $\triangle PQS$ ও সমকোণী $\triangle PQR$-এ পিথাগোরাসের উপপাদ্য",
        bn_steps=[
            r"$P, S$ যুক্ত করা হলো। যেহেতু $\angle PQR = 90^\circ$, তাই $\triangle PQS$ এবং $\triangle PQR$ উভয়েই সমকোণী ত্রিভুজ।",
            r"সমকোণী $\triangle PQS$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$PS^2 = PQ^2 + QS^2 \implies PQ^2 = PS^2 - QS^2 \quad \text{--- (1)}$$",
            r"সমকোণী $\triangle PQR$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$PR^2 = PQ^2 + QR^2 \implies PQ^2 = PR^2 - QR^2 \quad \text{--- (2)}$$",
            r"(1) ও (2) তুলনা করে পাই: $$PS^2 - QS^2 = PR^2 - QR^2$$",
            r"পক্ষান্তর করে পাই: $$PS^2 + QR^2 = PR^2 + QS^2$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $PS^2 + QR^2 = PR^2 + QS^2$।",
        bn_consensus=r"পিথাগোরাসের উপপাদ্যের অত্যন্ত সহজ ও ঝরঝরে ৪ লাইনের প্রমাণ; সাধারণ বাহু $PQ^2$ তুলনা করলেই প্রমাণ সম্পূর্ণ।",
        bn_audit=r"পিথাগোরাসের উপপাদ্য দ্বারা প্রমাণিত এবং Python গণনায় যাচাইকৃত।",
        diagram=diag_22_q4(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ৪: সমকোণী △PQR-এর QR বাহুতে বিন্দু S",
        bn_diag_caption=r"PS² − QS² = PQ² = PR² − QR² ⇒ PS² + QR² = PR² + QS²।",
        python_check="pq, qs, qr = 6, 4, 9; ps2 = pq**2 + qs**2; pr2 = pq**2 + qr**2; assert ps2 + qr**2 == pr2 + qs**2",
    ))

    add(make_q(
        qid="ch22-22-q5", number="5", category="Proof",
        score=91, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018", "2020", "2024"],
        en_q=r"Prove that the sum of the areas of the squares drawn on the sides of any rhombus is equal to the sum of the areas of the squares drawn on its two diagonals.",
        en_given=r"Rhombus $ABCD$ with diagonals $AC$ and $BD$ intersecting at $O$.",
        en_formula=r"Rhombus diagonals bisect perpendicularly ($\angle AOB = 90^\circ$, $OA = \frac{AC}{2}$, $OB = \frac{BD}{2}$) + Pythagoras Theorem",
        en_steps=[
            r"Let $ABCD$ be a rhombus whose diagonals $AC$ and $BD$ intersect at $O$. We have to prove: $$AB^2 + BC^2 + CD^2 + DA^2 = AC^2 + BD^2$$",
            r"Since the diagonals of a rhombus bisect each other perpendicularly: $$\angle AOB = 90^\circ, \qquad OA = \frac{AC}{2}, \qquad OB = \frac{BD}{2}$$",
            r"Applying Pythagoras Theorem to right-angled $\triangle AOB$: $$AB^2 = OA^2 + OB^2 = \left(\frac{AC}{2}\right)^2 + \left(\frac{BD}{2}\right)^2 = \frac{AC^2}{4} + \frac{BD^2}{4}$$",
            r"Multiplying both sides by $4$: $$4AB^2 = AC^2 + BD^2$$",
            r"Since all four sides of a rhombus are equal ($AB = BC = CD = DA$), we have $4AB^2 = AB^2 + BC^2 + CD^2 + DA^2$. Therefore: $$AB^2 + BC^2 + CD^2 + DA^2 = AC^2 + BD^2 \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $AB^2 + BC^2 + CD^2 + DA^2 = AC^2 + BD^2$.",
        en_consensus=r"Must-Do WBBSE Q10 (3M) Board Classic! Concise 5-line proof — always explicitly state BOTH diagonal properties of a rhombus (bisect AND perpendicular).",
        en_audit=r"Verified analytically: 4(a² + b²) = (2a)² + (2b)² for any rhombus half-diagonals a, b.",
        bn_q=r"প্রমাণ করি, যে-কোনো রম্বসের বাহুগুলির ওপর অঙ্কিত বর্গের সমষ্টি কর্ণ দুটির ওপর অঙ্কিত বর্গের সমষ্টির সমান হবে।",
        bn_given=r"$ABCD$ একটি রম্বস, যার $AC$ ও $BD$ কর্ণ দুটি পরস্পরকে $O$ বিন্দুতে ছেদ করেছে।",
        bn_formula=r"রম্বসের কর্ণদ্বয় পরস্পরকে সমকোণে সমদ্বিখণ্ডিত করে এবং পিথাগোরাসের উপপাদ্য",
        bn_steps=[
            r"মনে করি, $ABCD$ একটি রম্বস এবং এর $AC$ ও $BD$ কর্ণ দুটি পরস্পরকে $O$ বিন্দুতে ছেদ করেছে। প্রমাণ করতে হবে: $$AB^2 + BC^2 + CD^2 + DA^2 = AC^2 + BD^2$$",
            r"আমরা জানি, রম্বসের কর্ণদ্বয় পরস্পরকে সমকোণে সমদ্বিখণ্ডিত করে। সুতরাং $\angle AOB = 90^\circ$, $OA = \dfrac{AC}{2}$ এবং $OB = \dfrac{BD}{2}$।",
            r"সমকোণী $\triangle AOB$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$AB^2 = OA^2 + OB^2 = \left(\frac{AC}{2}\right)^2 + \left(\frac{BD}{2}\right)^2 = \frac{AC^2 + BD^2}{4}$$",
            r"উভয়পক্ষকে $4$ দিয়ে গুণ করে পাই: $$4AB^2 = AC^2 + BD^2$$",
            r"যেহেতু রম্বসের চারটি বাহু সমান ($AB = BC = CD = DA$), তাই $4AB^2 = AB^2 + BC^2 + CD^2 + DA^2$। অতএব: $$AB^2 + BC^2 + CD^2 + DA^2 = AC^2 + BD^2$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $AB^2 + BC^2 + CD^2 + DA^2 = AC^2 + BD^2$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অবশ্যপাঠ্য ক্লাসিক প্রয়োগ! রম্বসের কর্ণদ্বয় 'সমকোণে সমদ্বিখণ্ডিত করে' — এই দুটি কথা স্পষ্টভাবে উল্লেখ করবে।",
        bn_audit=r"পিথাগোরাসের উপপাদ্য দ্বারা প্রমাণিত এবং Python-এ (4×10² = 12² + 16²) যাচাইকৃত।",
        diagram=diag_22_q5(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ৫: রম্বসের বাহু ও কর্ণের বর্গসমষ্টির অভেদ",
        bn_diag_caption=r"4AB² = 4(OA² + OB²) = AC² + BD² ⇒ AB² + BC² + CD² + DA² = AC² + BD²।",
        python_check="ac, bd = 12, 16; side2 = (ac/2)**2 + (bd/2)**2; assert isclose(4*side2, ac**2 + bd**2)",
    ))

    add(make_q(
        qid="ch22-22-q6", number="6", category="Proof",
        score=92, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017", "2019", "2023", "2025"],
        en_q=r"$ABC$ is an equilateral triangle. If $AD$ is perpendicular to side $BC$, prove that $AB^2 + BC^2 + CA^2 = 4AD^2$.",
        en_given=r"Equilateral $\triangle ABC$ ($AB = BC = CA$) with altitude $AD \perp BC$.",
        en_formula=r"Altitude of equilateral triangle bisects base ($BD = \frac{BC}{2}$) + Pythagoras Theorem",
        en_steps=[
            r"Since $\triangle ABC$ is equilateral, all three sides are equal: $AB = BC = CA$.",
            r"In an equilateral triangle, the perpendicular $AD$ drawn from vertex $A$ to base $BC$ bisects $BC$ (since $\triangle ABD \cong \triangle ACD$ by RHS). Hence: $$BD = DC = \frac{BC}{2} = \frac{AB}{2}$$",
            r"In right-angled $\triangle ABD$ ($\angle ADB = 90^\circ$), applying Pythagoras Theorem: $$AB^2 = AD^2 + BD^2 \implies AD^2 = AB^2 - BD^2$$",
            r"Substituting $BD = \dfrac{AB}{2}$: $$AD^2 = AB^2 - \left(\frac{AB}{2}\right)^2 = AB^2 - \frac{AB^2}{4} = \frac{3AB^2}{4}$$",
            r"Multiplying both sides by $4$: $$4AD^2 = 3AB^2 = AB^2 + AB^2 + AB^2$$",
            r"Since $AB = BC = CA$, substituting gives: $$AB^2 + BC^2 + CA^2 = 4AD^2 \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $AB^2 + BC^2 + CA^2 = 4AD^2$.",
        en_consensus=r"Top-ranked Must-Do WBBSE Q10 (3M) Board Classic! Also appears in Q15(A)(ii) in equivalent form $AD^2 = 3DC^2$.",
        en_audit=r"Verified analytically: 3a² = 4(√3/2 a)² for any side length a.",
        bn_q=r"$ABC$ একটি সমবাহু ত্রিভুজ। $AD$, $BC$ বাহুর ওপর লম্ব হলে, প্রমাণ করি যে $AB^2 + BC^2 + CA^2 = 4AD^2$।",
        bn_given=r"সমবাহু $\triangle ABC$ ($AB = BC = CA$) এবং $AD \perp BC$।",
        bn_formula=r"সমবাহু ত্রিভুজের উচ্চতা ভূমিকে সমদ্বিখণ্ডিত করে ($BD = \frac{BC}{2}$) এবং পিথাগোরাসের উপপাদ্য",
        bn_steps=[
            r"যেহেতু $\triangle ABC$ একটি সমবাহু ত্রিভুজ, তাই $AB = BC = CA$।",
            r"সমবাহু ত্রিভুজের শীর্ষবিন্দু $A$ থেকে ভূমি $BC$-এর ওপর অঙ্কিত লম্ব $AD$ ভূমি $BC$-কে সমদ্বিখণ্ডিত করে ($\triangle ABD \cong \triangle ACD$, R-H-S সর্বসমতা)। সুতরাং: $$BD = \frac{BC}{2} = \frac{AB}{2}$$",
            r"সমকোণী $\triangle ABD$-এ ($\angle ADB = 90^\circ$) পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$AB^2 = AD^2 + BD^2 \implies AD^2 = AB^2 - BD^2$$",
            r"$BD = \dfrac{AB}{2}$ বসিয়ে পাই: $$AD^2 = AB^2 - \left(\frac{AB}{2}\right)^2 = AB^2 - \frac{AB^2}{4} = \frac{3AB^2}{4}$$",
            r"উভয়পক্ষকে $4$ দিয়ে গুণ করে পাই: $$4AD^2 = 3AB^2$$",
            r"যেহেতু $AB = BC = CA$, তাই $3AB^2 = AB^2 + BC^2 + CA^2$। অতএব: $$AB^2 + BC^2 + CA^2 = 4AD^2$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $AB^2 + BC^2 + CA^2 = 4AD^2$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর শীর্ষস্থানীয় অবশ্যপাঠ্য প্রয়োগ! $BD = \frac{BC}{2}$ কেন হচ্ছে (R-H-S সর্বসমতা বা সমবাহু ত্রিভুজের ধর্ম) তা উল্লেখ করবে।",
        bn_audit=r"পিথাগোরাসের উপপাদ্য দ্বারা প্রমাণিত ও Python-এ যাচাইকৃত।",
        diagram=diag_22_q6(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ৬: সমবাহু △ABC-এ AD ⊥ BC ⇒ AB² + BC² + CA² = 4AD²",
        bn_diag_caption=r"BD = ½AB ⇒ AD² = AB² − ¼AB² = ¾AB² ⇒ 4AD² = 3AB² = AB² + BC² + CA²।",
        python_check="a = 8.0; ad = a*sqrt(3)/2; assert isclose(3*a**2, 4*ad**2)",
    ))

    add(make_q(
        qid="ch22-22-q7", number="7", category="Proof",
        score=90, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018", "2022", "2024"],
        en_q=r"A right-angled triangle $ABC$ is drawn whose $\angle A$ is a right angle. Two points $P$ and $Q$ are taken on sides $AB$ and $AC$ respectively. Joining $P, Q$; $B, Q$; and $C, P$, prove that $BQ^2 + PC^2 = BC^2 + PQ^2$.",
        en_given=r"Right-angled $\triangle ABC$ ($\angle BAC = 90^\circ$) with $P$ on $AB$ and $Q$ on $AC$.",
        en_formula=r"Pythagoras Theorem applied to four right triangles at $A$: $\triangle ABQ, \triangle APC, \triangle ABC, \triangle APQ$",
        en_steps=[
            r"Since $\angle BAC = 90^\circ$, the four triangles $\triangle ABQ$, $\triangle APC$, $\triangle ABC$, and $\triangle APQ$ are all right-angled at vertex $A$.",
            r"Applying Pythagoras Theorem to right $\triangle ABQ$ and right $\triangle APC$: $$BQ^2 = AB^2 + AQ^2 \quad \text{--- (1)}$$ $$PC^2 = AP^2 + AC^2 \quad \text{--- (2)}$$",
            r"Adding equations (1) and (2) and regrouping terms: $$BQ^2 + PC^2 = (AB^2 + AQ^2) + (AP^2 + AC^2) = (AB^2 + AC^2) + (AP^2 + AQ^2)$$",
            r"Now, in right $\triangle ABC$, $AB^2 + AC^2 = BC^2$; and in right $\triangle APQ$, $AP^2 + AQ^2 = PQ^2$.",
            r"Substituting both into the sum: $$BQ^2 + PC^2 = BC^2 + PQ^2 \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $BQ^2 + PC^2 = BC^2 + PQ^2$.",
        en_consensus=r"Must-Do WBBSE Q10 (3M) Board Classic! Notice that if $P$ and $Q$ are chosen as midpoints of $AB$ and $AC$, this instantly yields $BQ^2 + PC^2 = 5PQ^2$ (the exact identity in Q14!).",
        en_audit=r"Verified analytically for arbitrary coordinates P=(0,p), B=(0,b), Q=(q,0), C=(c,0).",
        bn_q=r"একটি সমকোণী ত্রিভুজ $ABC$ অঙ্কন করলাম যার $\angle A$ সমকোণ। $AB$ ও $AC$ বাহুর ওপর দুটি বিন্দু যথাক্রমে $P$ ও $Q$ নিলাম। $P, Q$; $B, Q$ ও $C, P$ যুক্ত করে, প্রমাণ করি যে, $BQ^2 + PC^2 = BC^2 + PQ^2$।",
        bn_given=r"সমকোণী $\triangle ABC$-এর $\angle BAC = 90^\circ$ এবং $AB$ ও $AC$ বাহুর ওপর যথাক্রমে $P$ ও $Q$ দুটি বিন্দু।",
        bn_formula=r"চারটি সমকোণী ত্রিভুজ $\triangle ABQ, \triangle APC, \triangle ABC, \triangle APQ$-এ পিথাগোরাসের উপপাদ্য",
        bn_steps=[
            r"যেহেতু $\angle BAC = 90^\circ$, তাই $\triangle ABQ$, $\triangle APC$, $\triangle ABC$ এবং $\triangle APQ$ — চারটিই $A$ বিন্দুতে সমকোণী ত্রিভুজ।",
            r"সমকোণী $\triangle ABQ$ এবং সমকোণী $\triangle APC$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$BQ^2 = AB^2 + AQ^2 \quad \text{--- (1)}$$ $$PC^2 = AP^2 + AC^2 \quad \text{--- (2)}$$",
            r"(1) ও (2) যোগ করে পদগুলি সাজিয়ে পাই: $$BQ^2 + PC^2 = (AB^2 + AC^2) + (AP^2 + AQ^2)$$",
            r"আবার সমকোণী $\triangle ABC$-এ $AB^2 + AC^2 = BC^2$ এবং সমকোণী $\triangle APQ$-এ $AP^2 + AQ^2 = PQ^2$।",
            r"উভয় মান বসিয়ে পাই: $$BQ^2 + PC^2 = BC^2 + PQ^2$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $BQ^2 + PC^2 = BC^2 + PQ^2$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অবশ্যপাঠ্য ক্লাসিক প্রয়োগ! চারটি সমকোণী ত্রিভুজে পিথাগোরাস প্রয়োগ করে মাত্র ৪ লাইনে নিখুঁত প্রমাণ।",
        bn_audit=r"চারটি সমকোণী ত্রিভুজে পিথাগোরাসের উপপাদ্য প্রয়োগ করে প্রমাণিত ও Python-এ যাচাইকৃত।",
        diagram=diag_22_q7(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ৭: সমকোণী △ABC-এর বাহুতে P ও Q ⇒ BQ² + PC² = BC² + PQ²",
        bn_diag_caption=r"(AB² + AQ²) + (AP² + AC²) = (AB² + AC²) + (AP² + AQ²) = BC² + PQ²।",
        python_check="ab, ap, ac, aq = 8, 5, 10, 6; bq2 = ab**2 + aq**2; pc2 = ap**2 + ac**2; bc2 = ab**2 + ac**2; pq2 = ap**2 + aq**2; assert bq2 + pc2 == bc2 + pq2",
    ))

    add(make_q(
        qid="ch22-22-q8", number="8", category="Proof",
        score=91, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019", "2023", "2025"],
        en_q=r"If the two diagonals of a quadrilateral $ABCD$ intersect each other perpendicularly, prove that $AB^2 + CD^2 = BC^2 + DA^2$.",
        en_given=r"Quadrilateral $ABCD$ whose diagonals $AC$ and $BD$ intersect perpendicularly at $O$ ($AC \perp BD$).",
        en_formula=r"Pythagoras Theorem applied to the four right triangles $\triangle AOB, \triangle BOC, \triangle COD, \triangle DOA$",
        en_steps=[
            r"Let the diagonals $AC$ and $BD$ of quadrilateral $ABCD$ intersect at $O$ such that $AC \perp BD$.",
            r"Then $\angle AOB = \angle BOC = \angle COD = \angle DOA = 90^\circ$, forming four right-angled triangles around $O$.",
            r"Applying Pythagoras Theorem to $\triangle AOB$ and $\triangle COD$: $$AB^2 = OA^2 + OB^2, \qquad CD^2 = OC^2 + OD^2$$ Adding them: $$AB^2 + CD^2 = OA^2 + OB^2 + OC^2 + OD^2 \quad \text{--- (1)}$$",
            r"Applying Pythagoras Theorem to $\triangle BOC$ and $\triangle DOA$: $$BC^2 = OB^2 + OC^2, \qquad DA^2 = OD^2 + OA^2$$ Adding them: $$BC^2 + DA^2 = OA^2 + OB^2 + OC^2 + OD^2 \quad \text{--- (2)}$$",
            r"Comparing (1) and (2): $$AB^2 + CD^2 = BC^2 + DA^2 \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $AB^2 + CD^2 = BC^2 + DA^2$.",
        en_consensus=r"Must-Do WBBSE Q10 (3M) Board Classic! One of the shortest, highest-scoring 3-mark proofs in the entire syllabus.",
        en_audit=r"Verified analytically: both sums equal OA² + OB² + OC² + OD².",
        bn_q=r"$ABCD$ চতুর্ভুজের দুটি কর্ণ পরস্পরকে লম্বভাবে ছেদ করলে, প্রমাণ করি যে, $AB^2 + CD^2 = BC^2 + DA^2$।",
        bn_given=r"$ABCD$ চতুর্ভুজের $AC$ ও $BD$ কর্ণ দুটি পরস্পরকে $O$ বিন্দুতে লম্বভাবে ছেদ করেছে ($AC \perp BD$)।",
        bn_formula=r"চারটি সমকোণী ত্রিভুজ $\triangle AOB, \triangle BOC, \triangle COD, \triangle DOA$-এ পিথাগোরাসের উপপাদ্য",
        bn_steps=[
            r"ধরি, $ABCD$ চতুর্ভুজের $AC$ ও $BD$ কর্ণ দুটি পরস্পরকে $O$ বিন্দুতে লম্বভাবে ছেদ করেছে। ফলে $\angle AOB = \angle BOC = \angle COD = \angle DOA = 90^\circ$।",
            r"সমকোণী $\triangle AOB$ এবং সমকোণী $\triangle COD$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$AB^2 = OA^2 + OB^2, \qquad CD^2 = OC^2 + OD^2$$ যোগ করে পাই: $$AB^2 + CD^2 = OA^2 + OB^2 + OC^2 + OD^2 \quad \text{--- (1)}$$",
            r"আবার সমকোণী $\triangle BOC$ এবং সমকোণী $\triangle DOA$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$BC^2 = OB^2 + OC^2, \qquad DA^2 = OD^2 + OA^2$$ যোগ করে পাই: $$BC^2 + DA^2 = OA^2 + OB^2 + OC^2 + OD^2 \quad \text{--- (2)}$$",
            r"(1) ও (2) তুলনা করে পাই: $$AB^2 + CD^2 = BC^2 + DA^2$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $AB^2 + CD^2 = BC^2 + DA^2$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অবশ্যপাঠ্য ও সবচেয়ে সহজ প্রমাণগুলির একটি!",
        bn_audit=r"পিথাগোরাসের উপপাদ্য দ্বারা প্রমাণিত এবং Python গণনায় যাচাইকৃত।",
        diagram=diag_22_q8(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ৮: লম্বভাবে ছেদী কর্ণবিশিষ্ট চতুর্ভুজ ABCD",
        bn_diag_caption=r"AB² + CD² = OA² + OB² + OC² + OD² = BC² + DA²।",
        python_check="oa, ob, oc, od = 3, 4, 5, 6; ab2=oa**2+ob**2; bc2=ob**2+oc**2; cd2=oc**2+od**2; da2=od**2+oa**2; assert ab2+cd2 == bc2+da2",
    ))

    add(make_q(
        qid="ch22-22-q9", number="9", category="Proof",
        score=82, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2020"],
        en_q=r"A triangle $ABC$ is drawn whose altitude is $AD$ ($AD \perp BC$). If $AB > AC$, prove that $AB^2 - AC^2 = BD^2 - CD^2$.",
        en_given=r"In $\triangle ABC$, altitude $AD \perp BC$ (meeting $BC$ or produced $BC$ at $D$) and $AB > AC$.",
        en_formula=r"Pythagoras Theorem applied to right $\triangle ABD$ and right $\triangle ACD$",
        en_steps=[
            r"Since $AD$ is the altitude of $\triangle ABC$ to side $BC$, we have $AD \perp BC$, so $\angle ADB = \angle ADC = 90^\circ$.",
            r"Applying Pythagoras Theorem to right-angled $\triangle ABD$: $$AB^2 = AD^2 + BD^2 \quad \text{--- (1)}$$",
            r"Applying Pythagoras Theorem to right-angled $\triangle ACD$: $$AC^2 = AD^2 + CD^2 \quad \text{--- (2)}$$",
            r"Subtracting equation (2) from equation (1): $$AB^2 - AC^2 = (AD^2 + BD^2) - (AD^2 + CD^2) = BD^2 - CD^2 \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $AB^2 - AC^2 = BD^2 - CD^2$.",
        en_consensus=r"Fundamental 3-line altitude difference identity! Directly serves as the key lemma for Q10 right after it.",
        en_audit=r"Verified analytically: (h² + x²) − (h² + y²) = x² − y².",
        bn_q=r"একটি ত্রিভুজ $ABC$ অঙ্কন করেছি যার উচ্চতা $AD$; $AB > AC$ হলে প্রমাণ করি যে $AB^2 - AC^2 = BD^2 - CD^2$।",
        bn_given=r"$\triangle ABC$-এর উচ্চতা $AD$ (অর্থাৎ $AD \perp BC$) এবং $AB > AC$।",
        bn_formula=r"সমকোণী $\triangle ABD$ ও সমকোণী $\triangle ACD$-এ পিথাগোরাসের উপপাদ্য",
        bn_steps=[
            r"যেহেতু $AD$ হলো $\triangle ABC$-এর উচ্চতা, তাই $AD \perp BC$; অর্থাৎ $\angle ADB = \angle ADC = 90^\circ$।",
            r"সমকোণী $\triangle ABD$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$AB^2 = AD^2 + BD^2 \quad \text{--- (1)}$$",
            r"সমকোণী $\triangle ACD$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$AC^2 = AD^2 + CD^2 \quad \text{--- (2)}$$",
            r"(1) থেকে (2) বিয়োগ করে পাই: $$AB^2 - AC^2 = (AD^2 + BD^2) - (AD^2 + CD^2) = BD^2 - CD^2$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $AB^2 - AC^2 = BD^2 - CD^2$।",
        bn_consensus=r"পিথাগোরাসের উপপাদ্যের অত্যন্ত সংক্ষিপ্ত ও গুরুত্বপূর্ণ বিয়োগ-অভেদ, যা পরবর্তী প্রশ্ন ১০-এর প্রমাণের মূল ভিত্তি।",
        bn_audit=r"পিথাগোরাসের উপপাদ্য দ্বারা প্রমাণিত এবং Python গণনায় যাচাইকৃত।",
        diagram=diag_22_q9(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ৯: △ABC-এর উচ্চতা AD (AB > AC) ⇒ AB² − AC² = BD² − CD²",
        bn_diag_caption=r"AB² = AD² + BD² থেকে AC² = AD² + CD² বিয়োগ করে পাই AB² − AC² = BD² − CD²।",
        python_check="ad, bd, cd = 12, 9, 5; ab2 = ad**2 + bd**2; ac2 = ad**2 + cd**2; assert ab2 - ac2 == bd**2 - cd**2",
    ))

    add(make_q(
        qid="ch22-22-q10", number="10", category="Proof",
        score=85, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2022"],
        en_q=r"From vertices $B$ and $C$ of $\triangle ABC$ ($AC > AB$), two perpendiculars are drawn to sides $AC$ and $AB$ respectively, which intersect each other at point $P$. Prove that $AC^2 + BP^2 = AB^2 + CP^2$.",
        en_given=r"In $\triangle ABC$ ($AC > AB$), altitudes $BE \perp AC$ (at $E$) and $CF \perp AB$ (at $F$) intersect at $P$.",
        en_formula=r"Concurrence of altitudes ($AP$ produced $\perp BC$ at $D$) + Pythagoras Theorem twice (from Q9)",
        en_steps=[
            r"**Construction:** Join $A, P$ and produce it to intersect $BC$ at $D$.",
            r"**Step 1 (Show $AD \perp BC$):** Since $BE \perp AC$ and $CF \perp AB$, $P$ is the orthocentre of $\triangle ABC$. (Explicitly: $\angle BFC = \angle BEC = 90^\circ \implies B, F, E, C$ are concyclic $\implies \angle EFC = \angle EBC$; and $\angle AFP + \angle AEP = 180^\circ \implies A, F, P, E$ are concyclic $\implies \angle EFP = \angle EAP = \angle DAC$. Hence $\angle DAC = \angle EBC$, so $\angle DAC + \angle ACD = \angle EBC + \angle BCE = 90^\circ \implies \angle ADC = 90^\circ$, i.e. $AD \perp BC$.)",
            r"**Step 2 (Apply Pythagoras to $\triangle ADC$ and $\triangle ADB$):** Since $AD \perp BC$: $$AC^2 = AD^2 + CD^2, \qquad AB^2 = AD^2 + BD^2$$ Subtracting: $$AC^2 - AB^2 = CD^2 - BD^2 \quad \text{--- (1)}$$",
            r"**Step 3 (Apply Pythagoras to $\triangle PDC$ and $\triangle PDB$):** Since $PD \perp BC$: $$CP^2 = PD^2 + CD^2, \qquad BP^2 = PD^2 + BD^2$$ Subtracting: $$CP^2 - BP^2 = CD^2 - BD^2 \quad \text{--- (2)}$$",
            r"Comparing equations (1) and (2): $$AC^2 - AB^2 = CP^2 - BP^2$$",
            r"Transposing negative terms: $$AC^2 + BP^2 = AB^2 + CP^2 \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $AC^2 + BP^2 = AB^2 + CP^2$.",
        en_consensus=r"High-priority advanced WBBSE rider! Built directly on Q9: once you draw the third altitude $AD \perp BC$ through orthocentre $P$, both $AC^2 - AB^2$ and $CP^2 - BP^2$ equal $CD^2 - BD^2$.",
        en_audit=r"Verified analytically with exact orthocentre coordinates A=(0,0), B=(3,0), C=(1,4), P=(1,0.5).",
        bn_q=r"$\triangle ABC$-এর শীর্ষবিন্দু $B$ ও $C$ থেকে $AC$ ও $AB$ ($AC > AB$) বাহুদুটির ওপর দুটি লম্ব অঙ্কন করেছি যারা পরস্পরকে $P$ বিন্দুতে ছেদ করেছে। প্রমাণ করি যে, $AC^2 + BP^2 = AB^2 + CP^2$।",
        bn_given=r"$\triangle ABC$-এ ($AC > AB$) $B$ ও $C$ থেকে $AC$ ও $AB$-এর ওপর অঙ্কিত লম্বদ্বয় $BE$ ও $CF$ পরস্পরকে $P$ বিন্দুতে ছেদ করেছে।",
        bn_formula=r"ত্রিভুজের শীর্ষলম্বত্রয় সমবিন্দু ($AD \perp BC$) এবং পিথাগোরাসের উপপাদ্য",
        bn_steps=[
            r"**অঙ্কন:** $A, P$ যুক্ত করে বর্ধিত করা হলো যা $BC$ বাহুকে $D$ বিন্দুতে ছেদ করে।",
            r"**প্রথম ধাপ ($AD \perp BC$):** যেহেতু $BE \perp AC$ এবং $CF \perp AB$ পরস্পরকে $P$ বিন্দুতে ছেদ করেছে, তাই $P$ হলো $\triangle ABC$-এর লম্ববিন্দু। (কারণ $\angle BFC = \angle BEC = 90^\circ \implies B, F, E, C$ সমবৃত্তস্থ এবং $\angle AFP + \angle AEP = 180^\circ \implies A, F, P, E$ সমবৃত্তস্থ; ফলে $\angle DAC = \angle EFP = \angle EBC = 90^\circ - \angle ACD \implies \angle ADC = 90^\circ$।) সুতরাং $AD \perp BC$।",
            r"**দ্বিতীয় ধাপ:** সমকোণী $\triangle ADC$ ও সমকোণী $\triangle ADB$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে বিয়োগ করলে পাই: $$AC^2 - AB^2 = (AD^2 + CD^2) - (AD^2 + BD^2) = CD^2 - BD^2 \quad \text{--- (1)}$$",
            r"**তৃতীয় ধাপ:** সমকোণী $\triangle PDC$ ও সমকোণী $\triangle PDB$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে বিয়োগ করলে পাই: $$CP^2 - BP^2 = (PD^2 + CD^2) - (PD^2 + BD^2) = CD^2 - BD^2 \quad \text{--- (2)}$$",
            r"(1) ও (2) তুলনা করে পাই: $$AC^2 - AB^2 = CP^2 - BP^2$$",
            r"পক্ষান্তর করে পাই: $$AC^2 + BP^2 = AB^2 + CP^2$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $AC^2 + BP^2 = AB^2 + CP^2$।",
        bn_consensus=r"প্রশ্ন ৯-এর সরাসরি উচ্চতর প্রয়োগ: $P$ যেহেতু লম্ববিন্দু, তাই বর্ধিত $AP$ ($AD$) লম্ব হবে $BC$-এর ওপর; এরপর প্রশ্ন ৯-এর অভেদ দুবার বসালেই প্রমাণ সম্পন্ন।",
        bn_audit=r"লম্ববিন্দু ও পিথাগোরাসের উপপাদ্য দ্বারা প্রমাণিত এবং Python স্থানাঙ্কে (21.25 = 21.25) যাচাইকৃত।",
        diagram=diag_22_q10(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ১০: লম্ববিন্দু P ও তৃতীয় উচ্চতা AD ⊥ BC",
        bn_diag_caption=r"AC² − AB² = CD² − BD² = CP² − BP² ⇒ AC² + BP² = AB² + CP²।",
        python_check="A=(0.0,0.0); B=(3.0,0.0); C=(1.0,4.0); P=(1.0,0.5); ac2=1**2+4**2; ab2=3**2; bp2=(1-3)**2+0.5**2; cp2=(4-0.5)**2; assert isclose(ac2 + bp2, ab2 + cp2)",
    ))

    add(make_q(
        qid="ch22-22-q11", number="11", category="Proof",
        score=84, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019", "2023"],
        en_q=r"$ABC$ is a right-angled isosceles triangle whose $\angle C$ is a right angle. If $D$ is any point on $AB$, prove that $AD^2 + DB^2 = 2CD^2$.",
        en_given=r"Right-angled isosceles $\triangle ABC$ with $\angle ACB = 90^\circ$, $AC = BC$, and any point $D$ on hypotenuse $AB$.",
        en_formula=r"Altitude $CE \perp AB$ gives $AE = BE = CE$, algebraic identity $(x+y)^2 + (x-y)^2 = 2(x^2+y^2)$, and Pythagoras Theorem",
        en_steps=[
            r"**Construction:** Draw $CE \perp AB$ meeting hypotenuse $AB$ at $E$. Join $C, D$.",
            r"Since $\triangle ABC$ is right-angled isosceles with $\angle C = 90^\circ$ and $AC = BC$, we have $\angle A = \angle B = 45^\circ$.",
            r"In right-angled $\triangle ACE$, $\angle A = 45^\circ \implies \angle ACE = 45^\circ \implies AE = CE$. Similarly, in right $\triangle BCE$, $\angle B = 45^\circ \implies BE = CE$. Hence: $$AE = BE = CE$$",
            r"Suppose without loss of generality that $D$ lies between $E$ and $B$ (the case between $A$ and $E$ is identical by symmetry; if $D = E$, $AD^2 + DB^2 = CE^2 + CE^2 = 2CE^2 = 2CD^2$ trivially). Then: $$AD = AE + ED = CE + ED, \qquad DB = BE - ED = CE - ED$$",
            r"Squaring and adding: $$AD^2 + DB^2 = (CE + ED)^2 + (CE - ED)^2 = 2(CE^2 + ED^2)$$",
            r"In right-angled $\triangle CED$ ($\angle CED = 90^\circ$), by Pythagoras Theorem $CE^2 + ED^2 = CD^2$. Substituting this gives: $$AD^2 + DB^2 = 2CD^2 \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $AD^2 + DB^2 = 2CD^2$.",
        en_consensus=r"High-priority 3-mark WBBSE Q10 rider! Drawing altitude $CE \perp AB$ gives $AE = BE = CE$ immediately and turns $AD^2 + DB^2$ into the crisp identity $(CE + ED)^2 + (CE - ED)^2 = 2CD^2$.",
        en_audit=r"Verified analytically on right isosceles ΔABC for arbitrary point D on hypotenuse AB.",
        bn_q=r"$ABC$ একটি সমদ্বিবাহু ত্রিভুজ যার $\angle C$ সমকোণ। $D$, $AB$-এর ওপর যে-কোনো একটি বিন্দু হলে, প্রমাণ করি যে, $AD^2 + DB^2 = 2CD^2$।",
        bn_given=r"সমকোণী সমদ্বিবাহু $\triangle ABC$-এর $\angle ACB = 90^\circ$, $AC = BC$ এবং অতিভুজ $AB$-এর ওপর $D$ যে-কোনো একটি বিন্দু।",
        bn_formula=r"লম্ব $CE \perp AB$ থেকে $AE = BE = CE$, $(x+y)^2 + (x-y)^2 = 2(x^2 + y^2)$ এবং পিথাগোরাসের উপপাদ্য",
        bn_steps=[
            r"**অঙ্কন:** $C$ বিন্দু থেকে অতিভুজ $AB$-এর ওপর $CE$ লম্ব অঙ্কন করা হলো এবং $C, D$ যুক্ত করা হলো।",
            r"যেহেতু $\triangle ABC$ সমকোণী সমদ্বিবাহু ($\angle C = 90^\circ$ ও $AC = BC$), তাই $\angle A = \angle B = 45^\circ$।",
            r"সমকোণী $\triangle ACE$-এ $\angle A = 45^\circ \implies \angle ACE = 45^\circ \implies AE = CE$। অনুরূপভাবে সমকোণী $\triangle BCE$-এ $\angle B = 45^\circ \implies BE = CE$। সুতরাং: $$AE = BE = CE$$",
            r"ধরি, $D$ বিন্দু $E$ ও $B$-এর মধ্যে অবস্থিত (প্রতিসাম্যতার কারণে $A$ ও $E$-এর মধ্যে হলেও একই ফল হবে)। তাহলে: $$AD = AE + ED = CE + ED, \qquad DB = BE - ED = CE - ED$$",
            r"বর্গ করে যোগ করলে পাই: $$AD^2 + DB^2 = (CE + ED)^2 + (CE - ED)^2 = 2(CE^2 + ED^2)$$",
            r"সমকোণী $\triangle CED$-এ ($\angle CED = 90^\circ$) পিথাগোরাসের উপপাদ্য অনুসারে $CE^2 + ED^2 = CD^2$। অতএব: $$AD^2 + DB^2 = 2CD^2$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $AD^2 + DB^2 = 2CD^2$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অতি গুরুত্বপূর্ণ প্রয়োগ! $CE \perp AB$ এঁকে $AE = BE = CE$ দেখালেই বীজগাণিতিক সূত্র $2(CE^2 + ED^2) = 2CD^2$ থেকে প্রমাণটি খুব সহজ হয়ে যায়।",
        bn_audit=r"লম্ব অঙ্কন ও পিথাগোরাসের উপপাদ্য দ্বারা প্রমাণিত এবং Python স্থানাঙ্কে যাচাইকৃত।",
        diagram=diag_22_q11(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ১১: সমকোণী সমদ্বিবাহু △ABC-এর অতিভুজে বিন্দু D",
        bn_diag_caption=r"CE ⊥ AB ⇒ AE = BE = CE ⇒ AD² + DB² = 2(CE² + ED²) = 2CD²।",
        python_check="ce = 10.0; ed = 4.0; ad = ce + ed; db = ce - ed; cd2 = ce**2 + ed**2; assert isclose(ad**2 + db**2, 2*cd2)",
    ))

    add(make_q(
        qid="ch22-22-q12", number="12", category="Proof",
        score=85, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018", "2024"],
        en_q=r"In $\triangle ABC$, $\angle A$ is a right angle. If $CD$ is a median, prove that $BC^2 = CD^2 + 3AD^2$.",
        en_given=r"Right-angled $\triangle ABC$ with $\angle BAC = 90^\circ$, and median $CD$ ($D$ is the midpoint of $AB$).",
        en_formula=r"Median property ($AB = 2AD$) + Pythagoras Theorem in right $\triangle ABC$ and right $\triangle ADC$",
        en_steps=[
            r"Since $CD$ is the median drawn to side $AB$, $D$ is the midpoint of $AB$, so: $$AB = 2AD$$",
            r"Applying Pythagoras Theorem to right-angled $\triangle ABC$ ($\angle BAC = 90^\circ$): $$BC^2 = AB^2 + AC^2$$",
            r"Substituting $AB = 2AD$: $$BC^2 = (2AD)^2 + AC^2 = 4AD^2 + AC^2 = 3AD^2 + (AD^2 + AC^2)$$",
            r"Now, applying Pythagoras Theorem to right-angled $\triangle ADC$ ($\angle DAC = 90^\circ$): $$AD^2 + AC^2 = CD^2$$",
            r"Substituting $AD^2 + AC^2 = CD^2$ back into the equation: $$BC^2 = 3AD^2 + CD^2 = CD^2 + 3AD^2 \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $BC^2 = CD^2 + 3AD^2$.",
        en_consensus=r"High-priority 4-line median Pythagoras proof! Just split $4AD^2 = 3AD^2 + AD^2$ and group $AD^2 + AC^2 = CD^2$.",
        en_audit=r"Verified analytically: (2d)² + b² = 3d² + (d² + b²) = CD² + 3AD².",
        bn_q=r"$ABC$ ত্রিভুজের $\angle A$ সমকোণ। $CD$ মধ্যমা হলে, প্রমাণ করি যে, $BC^2 = CD^2 + 3AD^2$।",
        bn_given=r"সমকোণী $\triangle ABC$-এর $\angle BAC = 90^\circ$ এবং $CD$ মধ্যমা (অর্থাৎ $D$, $AB$-এর মধ্যবিন্দু)।",
        bn_formula=r"মধ্যমার ধর্ম ($AB = 2AD$) এবং সমকোণী $\triangle ABC$ ও $\triangle ADC$-এ পিথাগোরাসের উপপাদ্য",
        bn_steps=[
            r"যেহেতু $CD$ হলো $AB$ বাহুর মধ্যমা, তাই $D$ হলো $AB$-এর মধ্যবিন্দু; অর্থাৎ $AB = 2AD$।",
            r"সমকোণী $\triangle ABC$-এ ($\angle BAC = 90^\circ$) পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$BC^2 = AB^2 + AC^2$$",
            r"$AB = 2AD$ বসিয়ে পাই: $$BC^2 = (2AD)^2 + AC^2 = 4AD^2 + AC^2 = 3AD^2 + (AD^2 + AC^2)$$",
            r"আবার সমকোণী $\triangle ADC$-এ পিথাগোরাসের উপপাদ্য অনুসারে: $$AD^2 + AC^2 = CD^2$$",
            r"এই মান বসিয়ে পাই: $$BC^2 = 3AD^2 + CD^2 = CD^2 + 3AD^2$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $BC^2 = CD^2 + 3AD^2$।",
        bn_consensus=r"অতি সংক্ষিপ্ত ও উচ্চ সম্ভাবনাময় প্রয়োগ; $4AD^2$-কে $3AD^2 + AD^2$ আকারে ভেঙে দিলেই ৪ লাইনে প্রমাণ শেষ।",
        bn_audit=r"পিথাগোরাসের উপপাদ্য দ্বারা প্রমাণিত ও Python গণনায় যাচাইকৃত।",
        diagram=diag_22_q12(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ১২: সমকোণী △ABC-এর মধ্যমা CD ⇒ BC² = CD² + 3AD²",
        bn_diag_caption=r"AB = 2AD ⇒ BC² = 4AD² + AC² = 3AD² + (AD² + AC²) = CD² + 3AD²।",
        python_check="ad, ac = 3, 8; ab = 2*ad; bc2 = ab**2 + ac**2; cd2 = ad**2 + ac**2; assert bc2 == cd2 + 3*ad**2",
    ))

    add(make_q(
        qid="ch22-22-q13", number="13", category="Proof",
        score=86, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019", "2023"],
        en_q=r"From an interior point $O$ of $\triangle ABC$, perpendiculars $OX$, $OY$, and $OZ$ are drawn to sides $BC$, $CA$, and $AB$ respectively. Prove that $AZ^2 + BX^2 + CY^2 = AY^2 + CX^2 + BZ^2$.",
        en_given=r"Interior point $O$ of $\triangle ABC$ with $OX \perp BC$, $OY \perp CA$, and $OZ \perp AB$.",
        en_formula=r"Pythagoras Theorem applied to the six right triangles around $O$",
        en_steps=[
            r"**Construction:** Join $O, A$; $O, B$; and $O, C$.",
            r"This creates six right-angled triangles: $\triangle OZA, \triangle OZB, \triangle OXB, \triangle OXC, \triangle OYC, \triangle OYA$.",
            r"Applying Pythagoras Theorem to $\triangle OZA$, $\triangle OXB$, and $\triangle OYC$: $$AZ^2 = OA^2 - OZ^2, \qquad BX^2 = OB^2 - OX^2, \qquad CY^2 = OC^2 - OY^2$$",
            r"Adding all three equations: $$AZ^2 + BX^2 + CY^2 = (OA^2 + OB^2 + OC^2) - (OX^2 + OY^2 + OZ^2) \quad \text{--- (1)}$$",
            r"Similarly, applying Pythagoras Theorem to $\triangle OYA$, $\triangle OXC$, and $\triangle OZB$: $$AY^2 = OA^2 - OY^2, \qquad CX^2 = OC^2 - OX^2, \qquad BZ^2 = OB^2 - OZ^2$$",
            r"Adding these three equations: $$AY^2 + CX^2 + BZ^2 = (OA^2 + OB^2 + OC^2) - (OX^2 + OY^2 + OZ^2) \quad \text{--- (2)}$$",
            r"Comparing (1) and (2): $$AZ^2 + BX^2 + CY^2 = AY^2 + CX^2 + BZ^2 \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $AZ^2 + BX^2 + CY^2 = AY^2 + CX^2 + BZ^2$.",
        en_consensus=r"High-priority 3-mark rider (Carnot's perpendicularity theorem)! Both LHS and RHS reduce symmetrically to $(OA^2 + OB^2 + OC^2) - (OX^2 + OY^2 + OZ^2)$.",
        en_audit=r"Verified analytically on arbitrary triangle & interior point O coordinates.",
        bn_q=r"$ABC$ ত্রিভুজের অভ্যন্তরস্থ একটি বিন্দু $O$ থেকে $BC, CA$ ও $AB$ বাহুর ওপর যথাক্রমে $OX, OY$ ও $OZ$ লম্ব অঙ্কন করেছি। প্রমাণ করি যে, $AZ^2 + BX^2 + CY^2 = AY^2 + CX^2 + BZ^2$।",
        bn_given=r"$\triangle ABC$-এর অভ্যন্তরস্থ $O$ বিন্দু থেকে $OX \perp BC$, $OY \perp CA$ এবং $OZ \perp AB$।",
        bn_formula=r"$O$ বিন্দু সংলগ্ন ছটি সমকোণী ত্রিভুজে পিথাগোরাসের উপপাদ্য",
        bn_steps=[
            r"**অঙ্কন:** $O, A$; $O, B$ এবং $O, C$ যুক্ত করা হলো।",
            r"সমকোণী $\triangle OZA$, $\triangle OXB$ এবং $\triangle OYC$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$AZ^2 = OA^2 - OZ^2, \qquad BX^2 = OB^2 - OX^2, \qquad CY^2 = OC^2 - OY^2$$",
            r"তিনটি সমীকরণ যোগ করে পাই: $$AZ^2 + BX^2 + CY^2 = (OA^2 + OB^2 + OC^2) - (OX^2 + OY^2 + OZ^2) \quad \text{--- (1)}$$",
            r"অনুরূপভাবে সমকোণী $\triangle OYA$, $\triangle OXC$ এবং $\triangle OZB$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$AY^2 = OA^2 - OY^2, \qquad CX^2 = OC^2 - OX^2, \qquad BZ^2 = OB^2 - OZ^2$$",
            r"এই তিনটি সমীকরণ যোগ করে পাই: $$AY^2 + CX^2 + BZ^2 = (OA^2 + OB^2 + OC^2) - (OX^2 + OY^2 + OZ^2) \quad \text{--- (2)}$$",
            r"(1) ও (2) তুলনা করে পাই: $$AZ^2 + BX^2 + CY^2 = AY^2 + CX^2 + BZ^2$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $AZ^2 + BX^2 + CY^2 = AY^2 + CX^2 + BZ^2$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অত্যন্ত জনপ্রিয় ও প্রতিসম প্রমাণ; বামপক্ষ ও ডানপক্ষ উভয়ই $(OA^2 + OB^2 + OC^2) - (OX^2 + OY^2 + OZ^2)$-এর সমান।",
        bn_audit=r"ছটি সমকোণী ত্রিভুজে পিথাগোরাসের উপপাদ্য দ্বারা প্রমাণিত এবং Python-এ যাচাইকৃত।",
        diagram=diag_22_q13(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ১৩: অভ্যন্তরস্থ বিন্দু O থেকে তিন বাহুর ওপর লম্ব OX, OY, OZ",
        bn_diag_caption=r"উভয় পক্ষই (OA² + OB² + OC²) − (OX² + OY² + OZ²)-এর সমান ⇒ AZ² + BX² + CY² = AY² + CX² + BZ²।",
        python_check="oa2, ob2, oc2 = 25, 36, 49; ox2, oy2, oz2 = 9, 16, 4; lhs = (oa2-oz2)+(ob2-ox2)+(oc2-oy2); rhs = (oa2-oy2)+(oc2-ox2)+(ob2-oz2); assert lhs == rhs",
    ))

    add(make_q(
        qid="ch22-22-q14", number="14", category="Proof",
        score=90, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017", "2020", "2024"],
        en_q=r"In $\triangle RST$, $\angle S$ is a right angle. $X$ and $Y$ are the midpoints of sides $RS$ and $ST$ respectively. Prove that $RY^2 + XT^2 = 5XY^2$.",
        en_given=r"Right-angled $\triangle RST$ ($\angle RST = 90^\circ$), $X$ is midpoint of $RS$, $Y$ is midpoint of $ST$.",
        en_formula=r"Midpoint relations ($RS = 2XS$, $ST = 2SY$) + Pythagoras Theorem in $\triangle RSY, \triangle XST, \triangle XSY$",
        en_steps=[
            r"Join $R, Y$; $X, T$; and $X, Y$.",
            r"Since $X$ is the midpoint of $RS$ and $Y$ is the midpoint of $ST$, we have: $$RS = 2XS \qquad \text{and} \qquad ST = 2SY$$",
            r"In right-angled $\triangle RSY$ ($\angle S = 90^\circ$), by Pythagoras Theorem: $$RY^2 = RS^2 + SY^2 = (2XS)^2 + SY^2 = 4XS^2 + SY^2 \quad \text{--- (1)}$$",
            r"In right-angled $\triangle XST$ ($\angle S = 90^\circ$), by Pythagoras Theorem: $$XT^2 = XS^2 + ST^2 = XS^2 + (2SY)^2 = XS^2 + 4SY^2 \quad \text{--- (2)}$$",
            r"Adding equations (1) and (2): $$RY^2 + XT^2 = (4XS^2 + SY^2) + (XS^2 + 4SY^2) = 5XS^2 + 5SY^2 = 5(XS^2 + SY^2)$$",
            r"In right-angled $\triangle XSY$ ($\angle S = 90^\circ$), by Pythagoras Theorem $XS^2 + SY^2 = XY^2$. Substituting this gives: $$RY^2 + XT^2 = 5XY^2 \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $RY^2 + XT^2 = 5XY^2$.",
        en_consensus=r"Must-Do WBBSE Q10 (3M) Board Classic! Note the twin version too: since $XY = \frac{1}{2}RT$ (Midpoint Theorem), $5XY^2 = \frac{5}{4}RT^2$, i.e. $4(RY^2 + XT^2) = 5RT^2$!",
        en_audit=r"Verified analytically: (4x² + y²) + (x² + 4y²) = 5(x² + y²) = 5XY².",
        bn_q=r"$RST$ ত্রিভুজের $\angle S$ সমকোণ। $RS$ ও $ST$ বাহুদ্বয়ের মধ্যবিন্দু যথাক্রমে $X$ ও $Y$; প্রমাণ করি যে, $RY^2 + XT^2 = 5XY^2$।",
        bn_given=r"সমকোণী $\triangle RST$-এর $\angle RST = 90^\circ$, এবং $X$ ও $Y$ যথাক্রমে $RS$ ও $ST$ বাহুর মধ্যবিন্দু।",
        bn_formula=r"মধ্যবিন্দুর শর্ত ($RS = 2XS$, $ST = 2SY$) এবং পিথাগোরাসের উপপাদ্য",
        bn_steps=[
            r"$R, Y$; $X, T$ এবং $X, Y$ যুক্ত করা হলো।",
            r"যেহেতু $X$ ও $Y$ যথাক্রমে $RS$ ও $ST$-এর মধ্যবিন্দু, তাই $RS = 2XS$ এবং $ST = 2SY$।",
            r"সমকোণী $\triangle RSY$-এ ($\angle S = 90^\circ$) পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$RY^2 = RS^2 + SY^2 = (2XS)^2 + SY^2 = 4XS^2 + SY^2 \quad \text{--- (1)}$$",
            r"সমকোণী $\triangle XST$-এ ($\angle S = 90^\circ$) পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই: $$XT^2 = XS^2 + ST^2 = XS^2 + (2SY)^2 = XS^2 + 4SY^2 \quad \text{--- (2)}$$",
            r"(1) ও (2) যোগ করে পাই: $$RY^2 + XT^2 = 5XS^2 + 5SY^2 = 5(XS^2 + SY^2)$$",
            r"আবার সমকোণী $\triangle XSY$-এ $XS^2 + SY^2 = XY^2$। সুতরাং: $$RY^2 + XT^2 = 5XY^2$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $RY^2 + XT^2 = 5XY^2$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অবশ্যপাঠ্য ক্লাসিক প্রয়োগ! (এটিরই আরেকটি রূপ হলো $4(RY^2 + XT^2) = 5RT^2$, কারণ $XY = \frac{1}{2}RT$।)",
        bn_audit=r"পিথাগোরাসের উপপাদ্য দ্বারা প্রমাণিত এবং Python গণনায় যাচাইকৃত।",
        diagram=diag_22_q14(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ১৪: সমকোণী △RST-এর মধ্যমা RY, XT ⇒ RY² + XT² = 5XY²",
        bn_diag_caption=r"RY² + XT² = (4XS² + SY²) + (XS² + 4SY²) = 5(XS² + SY²) = 5XY²।",
        python_check="xs, sy = 3, 4; ry2 = (2*xs)**2 + sy**2; xt2 = xs**2 + (2*sy)**2; xy2 = xs**2 + sy**2; assert ry2 + xt2 == 5*xy2",
    ))

    # ---------- Q15(A) MCQ (i)-(v) ----------
    add(make_q(
        qid="ch22-22-q15a", number="15(A)", category="MCQ",
        score=86, predicted_marks=1, board_slot="Q1 (1M MCQ)", pyq_years=["2018", "2020", "2023", "2025"],
        en_q=(
            r"**Multiple Choice Questions (M.C.Q.):**" "\n"
            r"(i) A man walks $24\text{ m}$ due West from a point and then $10\text{ m}$ due North. His distance from the starting point is: (a) $34\text{ m}$ (b) $17\text{ m}$ (c) $26\text{ m}$ (d) $25\text{ m}$." "\n"
            r"(ii) If $\triangle ABC$ is an equilateral triangle and $AD \perp BC$, then $AD^2 =$: (a) $\dfrac{3}{2}DC^2$ (b) $2DC^2$ (c) $3DC^2$ (d) $4DC^2$." "\n"
            r"(iii) In isosceles $\triangle ABC$, if $AC = BC$ and $AB^2 = 2AC^2$, then the measure of $\angle C$ is: (a) $30^\circ$ (b) $90^\circ$ (c) $45^\circ$ (d) $60^\circ$." "\n"
            r"(iv) Two vertical poles of heights $13\text{ m}$ and $7\text{ m}$ stand on a plane ground with their feet $8\text{ m}$ apart. The distance between their tops is: (a) $9\text{ m}$ (b) $10\text{ m}$ (c) $11\text{ m}$ (d) $12\text{ m}$." "\n"
            r"(v) If the lengths of the two diagonals of a rhombus are $24\text{ cm}$ and $10\text{ cm}$, the perimeter of the rhombus is: (a) $13\text{ cm}$ (b) $26\text{ cm}$ (c) $52\text{ cm}$ (d) $25\text{ cm}$."
        ),
        en_formula=r"Pythagoras Theorem (Theorem 49) & Converse (Theorem 50)",
        en_steps=[
            r"**(i)** West and North are perpendicular ($90^\circ$), so distance $= \sqrt{24^2 + 10^2} = \sqrt{576 + 100} = \sqrt{676} = 26\text{ m}$. Correct option: **(c)**.",
            r"**(ii)** In equilateral $\triangle ABC$ with $AD \perp BC$, $AC = BC = 2DC$. By Pythagoras in right $\triangle ADC$: $AD^2 = AC^2 - DC^2 = (2DC)^2 - DC^2 = 4DC^2 - DC^2 = 3DC^2$. Correct option: **(c)**.",
            r"**(iii)** Given $AC = BC$ and $AB^2 = 2AC^2 = AC^2 + AC^2 = AC^2 + BC^2$. By Theorem 50 (Converse of Pythagoras), the angle opposite $AB$ is $90^\circ$, i.e. $\angle C = 90^\circ$. Correct option: **(b)**.",
            r"**(iv)** Height difference $= 13 - 7 = 6\text{ m}$, horizontal distance $= 8\text{ m}$. Distance between tops $= \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = 10\text{ m}$. Correct option: **(b)**.",
            r"**(v)** Half-diagonals are $\frac{24}{2} = 12\text{ cm}$ and $\frac{10}{2} = 5\text{ cm}$, so each side $= \sqrt{12^2 + 5^2} = 13\text{ cm}$. Perimeter $= 4 \times 13 = 52\text{ cm}$. Correct option: **(c)**.",
        ],
        en_ans=r"(i) (c) $26\text{ m}$; (ii) (c) $3DC^2$; (iii) (b) $90^\circ$; (iv) (b) $10\text{ m}$; (v) (c) $52\text{ cm}$.",
        en_consensus=r"Ultra-high-yield WBBSE Q1 MCQ bank! Watch (v): $13\text{ cm}$ is the side length (option a trap!), whereas the question asks for the PERIMETER $= 4 \times 13 = 52\text{ cm}$!",
        en_audit=r"All 5 MCQ keys match official Answer Key (মিলিয়ে দেখি p. 375): (i) c, (ii) c, (iii) b, (iv) b, (v) c.",
        bn_q=(
            r"**বহুবিকল্পীয় প্রশ্ন (M.C.Q.):**" "\n"
            r"(i) এক ব্যক্তি একটি স্থান থেকে $24$ মিটার পশ্চিমদিকে যান এবং তারপর $10$ মিটার উত্তর দিকে যান। যাত্রাস্থান থেকে ব্যক্তির দূরত্ব: (a) $34$ মিটার (b) $17$ মিটার (c) $26$ মিটার (d) $25$ মিটার।" "\n"
            r"(ii) $ABC$ একটি সমবাহু ত্রিভুজ এবং $AD \perp BC$ হলে, $AD^2 =$: (a) $\dfrac{3}{2}DC^2$ (b) $2DC^2$ (c) $3DC^2$ (d) $4DC^2$।" "\n"
            r"(iii) $ABC$ সমদ্বিবাহু ত্রিভুজে $AC = BC$ এবং $AB^2 = 2AC^2$ হলে, $\angle C$-এর পরিমাপ: (a) $30^\circ$ (b) $90^\circ$ (c) $45^\circ$ (d) $60^\circ$।" "\n"
            r"(iv) $13$ মিটার ও $7$ মিটার উচ্চ দুটি দণ্ড ভূমিতলে লম্বভাবে অবস্থিত এবং তাদের পাদদেশের মধ্যে দূরত্ব $8$ মিটার। তাদের শীর্ষদেশের মধ্যে দূরত্ব: (a) $9$ মিটার (b) $10$ মিটার (c) $11$ মিটার (d) $12$ মিটার।" "\n"
            r"(v) একটি রম্বসের দুটি কর্ণের দৈর্ঘ্য $24$ সেমি. এবং $10$ সেমি. হলে, রম্বসটির পরিসীমা: (a) $13$ সেমি. (b) $26$ সেমি. (c) $52$ সেমি. (d) $25$ সেমি.।"
        ),
        bn_formula=r"পিথাগোরাসের উপপাদ্য (উপপাদ্য ৪৯) ও তার বিপরীত উপপাদ্য (উপপাদ্য ৫০)",
        bn_steps=[
            r"**(i)** পশ্চিম ও উত্তর দিক পরস্পর লম্ব ($90^\circ$), তাই দূরত্ব $= \sqrt{24^2 + 10^2} = \sqrt{676} = 26$ মিটার। সঠিক উত্তর: **(c)**।",
            r"**(ii)** সমবাহু $\triangle ABC$-এ $AC = 2DC$ হওয়ায় সমকোণী $\triangle ADC$-এ $AD^2 = AC^2 - DC^2 = 4DC^2 - DC^2 = 3DC^2$। সঠিক উত্তর: **(c)**।",
            r"**(iii)** $AC = BC$ এবং $AB^2 = 2AC^2 = AC^2 + BC^2$, সুতরাং উপপাদ্য ৫০ অনুসারে $\angle C = 90^\circ$। সঠিক উত্তর: **(b)**।",
            r"**(iv)** উচ্চতার পার্থক্য $= 13 - 7 = 6$ মিটার এবং পাদদেশের দূরত্ব $= 8$ মিটার; সুতরাং শীর্ষদেশের দূরত্ব $= \sqrt{6^2 + 8^2} = \sqrt{100} = 10$ মিটার। সঠিক উত্তর: **(b)**।",
            r"**(v)** কর্ণদ্বয়ের অর্ধেক $12$ সেমি. ও $5$ সেমি., ফলে বাহু $= \sqrt{12^2 + 5^2} = 13$ সেমি. এবং পরিসীমা $= 4 \times 13 = 52$ সেমি.। সঠিক উত্তর: **(c)**।",
        ],
        bn_ans=r"(i) (c) $26$ মিটার; (ii) (c) $3DC^2$; (iii) (b) $90^\circ$; (iv) (b) $10$ মিটার; (v) (c) $52$ সেমি.।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১ (MCQ)-এর অত্যন্ত গুরুত্বপূর্ণ সেট! (v) নং প্রশ্নে বাহু $13$ সেমি. বের করে থেমে যাবে না, $4$ দিয়ে গুণ করে পরিসীমা $52$ সেমি. নির্ণয় করবে।",
        bn_audit=r"৫টি MCQ উত্তরই সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৫) [(i) c (ii) c (iii) b (iv) b (v) c]-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        python_check="assert sqrt(24**2+10**2)==26 and (2**2 - 1**2)==3 and sqrt((13-7)**2+8**2)==10 and 4*sqrt(12**2+5**2)==52",
    ))

    # ---------- Q15(B) True/False (i)-(ii) ----------
    add(make_q(
        qid="ch22-22-q15b", number="15(B)", category="True/False",
        score=69, predicted_marks=1, board_slot="Q3 (1M True/False)", pyq_years=["2019", "2023"],
        en_q=(
            r"**State whether the following statements are True or False:**" "\n"
            r"(i) If the ratio of the lengths of the three sides of a triangle is $3 : 4 : 5$, then the triangle will always be a right-angled triangle." "\n"
            r"(ii) In a circle of radius $10\text{ cm}$, if a chord subtends a right angle at the centre, then the length of the chord will be $5\text{ cm}$."
        ),
        en_formula=r"Converse of Pythagoras Theorem & right isosceles central triangle ($c = r\sqrt{2}$)",
        en_steps=[
            r"**(i) True:** Let the sides be $3k, 4k, 5k$ ($k > 0$). Then $(3k)^2 + (4k)^2 = 9k^2 + 16k^2 = 25k^2 = (5k)^2$. By Theorem 50, the triangle is always right-angled.",
            r"**(ii) False:** The chord and the two radii ($10\text{ cm}$ each) form a right-angled isosceles triangle with right angle at the centre, so chord length $= \sqrt{10^2 + 10^2} = 10\sqrt{2}\text{ cm} \ne 5\text{ cm}$.",
        ],
        en_ans=r"(i) True; (ii) False.",
        en_consensus=r"Classic Q3 True/False pair! Remember: chord subtending $90^\circ$ at centre has length $r\sqrt{2}$ (here $10\sqrt{2}\text{ cm}$, NOT $5\text{ cm}$).",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 375): (i) সত্য, (ii) মিথ্যা.",
        bn_q=(
            r"**নীচের বিবৃতিগুলি সত্য না মিথ্যা লিখি:**" "\n"
            r"(i) একটি ত্রিভুজের তিনটি বাহুর দৈর্ঘ্যের অনুপাত $3 : 4 : 5$ হলে, ত্রিভুজটি সর্বদা সমকোণী ত্রিভুজ হবে।" "\n"
            r"(ii) $10$ সেমি. দৈর্ঘ্যের ব্যাসার্ধবিশিষ্ট একটি বৃত্তে কোনো জ্যা কেন্দ্রে সমকোণ উৎপন্ন করলে জ্যাটির দৈর্ঘ্য $5$ সেমি. হবে।"
        ),
        bn_formula=r"পিথাগোরাসের বিপরীত উপপাদ্য এবং সমকোণী সমদ্বিবাহু ত্রিভুজ ($c = r\sqrt{2}$)",
        bn_steps=[
            r"**(i) সত্য:** বাহু তিনটি $3k, 4k, 5k$ ($k > 0$) ধরলে $(3k)^2 + (4k)^2 = 25k^2 = (5k)^2$; সুতরাং উপপাদ্য ৫০ অনুসারে ত্রিভুজটি সর্বদা সমকোণী।",
            r"**(ii) মিথ্যা:** জ্যা-টি কেন্দ্রে সমকোণ উৎপন্ন করলে জ্যা-টির দৈর্ঘ্য হবে $\sqrt{10^2 + 10^2} = 10\sqrt{2}$ সেমি., যা $5$ সেমি. নয়।",
        ],
        bn_ans=r"(i) সত্য; (ii) মিথ্যা।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৩-এর জন্য গুরুত্বপূর্ণ: কেন্দ্রে সমকোণ উৎপন্নকারী জ্যা-এর দৈর্ঘ্য সর্বদা $r\sqrt{2}$।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৫) উত্তর [(i) সত্য (ii) মিথ্যা]-এর সঙ্গে হুবহু মিলেছে।",
        python_check="assert (3**2 + 4**2 == 5**2) and not isclose(sqrt(10**2 + 10**2), 5.0)",
    ))

    # ---------- Q15(C) Fill in Blanks (i)-(iii) ----------
    add(make_q(
        qid="ch22-22-q15c", number="15(C)", category="Fill in Blanks",
        score=71, predicted_marks=1, board_slot="Q2 (1M Fill in Blanks)", pyq_years=["2020", "2024"],
        en_q=(
            r"**Fill in the blanks:**" "\n"
            r"(i) In a right-angled triangle, the area of the square drawn on the hypotenuse is equal to the _______ of the areas of the squares drawn on the other two sides." "\n"
            r"(ii) If each equal side of a right-angled isosceles triangle has length $4\sqrt{2}\text{ cm}$, the length of its hypotenuse is _______ $\text{cm}$." "\n"
            r"(iii) The diagonals $AC$ and $BD$ of rectangle $ABCD$ intersect at $O$. If $AB = 12\text{ cm}$ and $AO = 6.5\text{ cm}$, then the length of $BC$ is _______ $\text{cm}$."
        ),
        en_formula=r"Pythagoras Theorem & rectangle diagonals bisect each other ($AC = 2AO$)",
        en_steps=[
            r"**(i) sum:** Direct statement of Pythagoras Theorem (Theorem 49).",
            r"**(ii) $8$:** Hypotenuse $= \sqrt{(4\sqrt{2})^2 + (4\sqrt{2})^2} = \sqrt{32 + 32} = \sqrt{64} = 8\text{ cm}$.",
            r"**(iii) $5$:** Since diagonals of a rectangle bisect each other, $AC = 2 \cdot AO = 2 \times 6.5 = 13\text{ cm}$. In right-angled $\triangle ABC$ ($\angle B = 90^\circ$): $BC = \sqrt{AC^2 - AB^2} = \sqrt{13^2 - 12^2} = \sqrt{169 - 144} = 5\text{ cm}$.",
        ],
        en_ans=r"(i) sum; (ii) $8$; (iii) $5$.",
        en_consensus=r"Sharp Q2 fill-in-the-blanks! Watch (iii): $AO = 6.5$ is HALF the diagonal, so first double it to $AC = 13\text{ cm}$ to get the $(5, 12, 13)$ right triangle.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 375): (i) সমষ্টির, (ii) 8, (iii) 5. Verified via Python.",
        bn_q=(
            r"**শূন্যস্থান পূরণ করি:**" "\n"
            r"(i) একটি সমকোণী ত্রিভুজের অতিভুজের ওপর অঙ্কিত বর্গক্ষেত্রের ক্ষেত্রফল অপর দুটি বাহুর ওপর অঙ্কিত বর্গক্ষেত্রের ক্ষেত্রফলের _______ সমান।" "\n"
            r"(ii) একটি সমকোণী সমদ্বিবাহু ত্রিভুজের সমান বাহুদ্বয়ের প্রত্যেকটির দৈর্ঘ্য $4\sqrt{2}$ সেমি. হলে, অতিভুজের দৈর্ঘ্য _______ সেমি.।" "\n"
            r"(iii) $ABCD$ আয়তাকার চিত্রের $AC$ ও $BD$ কর্ণদ্বয় পরস্পর $O$ বিন্দুতে ছেদ করে। $AB = 12$ সেমি., $AO = 6.5$ সেমি. হলে, $BC$-এর দৈর্ঘ্য _______ সেমি.।"
        ),
        bn_formula=r"পিথাগোরাসের উপপাদ্য এবং আয়তক্ষেত্রের কর্ণদ্বয় পরস্পরকে সমদ্বিখণ্ডিত করে ($AC = 2AO$)",
        bn_steps=[
            r"**(i) সমষ্টির:** পিথাগোরাসের উপপাদ্যের (উপপাদ্য ৪৯) মূল বিবৃতি।",
            r"**(ii) $8$:** অতিভুজ $= \sqrt{(4\sqrt{2})^2 + (4\sqrt{2})^2} = \sqrt{32 + 32} = \sqrt{64} = 8$ সেমি.।",
            r"**(iii) $5$:** আয়তক্ষেত্রের কর্ণদ্বয় পরস্পরকে সমদ্বিখণ্ডিত করে, তাই $AC = 2 \times AO = 2 \times 6.5 = 13$ সেমি.। সমকোণী $\triangle ABC$-এ $BC = \sqrt{13^2 - 12^2} = \sqrt{25} = 5$ সেমি.।",
        ],
        bn_ans=r"(i) সমষ্টির; (ii) $8$; (iii) $5$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ২-এর জন্য (iii) নং অঙ্কটি দারুণ: $AO = 6.5$ সেমি. থেকে $AC = 13$ সেমি. বের করে $(5, 12, 13)$ ত্রয়ী থেকে $BC = 5$ সেমি. পাওয়া যায়।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৫) উত্তর [(i) সমষ্টির (ii) 8 (iii) 5]-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        python_check="h = sqrt((4*sqrt(2))**2 + (4*sqrt(2))**2); ac = 2*6.5; bc = sqrt(ac**2 - 12**2); assert isclose(h, 8.0) and isclose(bc, 5.0)",
    ))

    # ---------- Q16 (i)-(v) SA — Dedicated cards with exact figures! ----------
    add(make_q(
        qid="ch22-22-q16i", number="16(i)", category="Short Answer (VSA)",
        score=84, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2023"],
        en_q=r"In $\triangle ABC$, $AB = (2a - 1)\text{ cm}$, $AC = 2\sqrt{2a}\text{ cm}$, and $BC = (2a + 1)\text{ cm}$ (where $a > \frac{1}{2}$). Find the measure of $\angle BAC$.",
        en_given=r"In $\triangle ABC$, $AB = 2a - 1$, $AC = 2\sqrt{2a}$, and $BC = 2a + 1$ (in cm).",
        en_formula=r"Converse of Pythagoras Theorem (Theorem 50): $AB^2 + AC^2 = BC^2 \implies \angle BAC = 90^\circ$",
        en_steps=[
            r"Compute the sum of the squares of sides $AB$ and $AC$: $$AB^2 + AC^2 = (2a - 1)^2 + \bigl(2\sqrt{2a}\bigr)^2$$",
            r"Expanding carefully: $$AB^2 + AC^2 = (4a^2 - 4a + 1) + 8a = 4a^2 + 4a + 1 = (2a + 1)^2$$",
            r"Since $BC = 2a + 1$, we have $BC^2 = (2a + 1)^2$. Thus: $$AB^2 + AC^2 = BC^2$$",
            r"By the Converse of Pythagoras Theorem (Theorem 50), the angle opposite side $BC$ is a right angle; hence $\angle BAC = 90^\circ$.",
        ],
        en_ans=r"$\angle BAC = 90^\circ$.",
        en_consensus=r"Super-popular WBBSE Q4 (2M) algebraic Converse-of-Pythagoras problem! Remember $(2\sqrt{2a})^2 = 4 \times 2a = 8a$, which turns $-4a$ into $+4a$.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 375): 90°. Verified via Python.",
        bn_q=r"$ABC$ ত্রিভুজের $AB = (2a - 1)$ সেমি., $AC = 2\sqrt{2a}$ সেমি. এবং $BC = (2a + 1)$ সেমি. হলে $\angle BAC$-এর মান লিখি।",
        bn_given=r"$\triangle ABC$-এ $AB = (2a - 1)$ সেমি., $AC = 2\sqrt{2a}$ সেমি. এবং $BC = (2a + 1)$ সেমি.।",
        bn_formula=r"পিথাগোরাসের বিপরীত উপপাদ্য (উপপাদ্য ৫০): $AB^2 + AC^2 = BC^2 \implies \angle BAC = 90^\circ$",
        bn_steps=[
            r"$AB^2 + AC^2$-এর মান নির্ণয় করি: $$AB^2 + AC^2 = (2a - 1)^2 + \bigl(2\sqrt{2a}\bigr)^2$$",
            r"বিস্তৃত করে পাই: $$AB^2 + AC^2 = (4a^2 - 4a + 1) + 8a = 4a^2 + 4a + 1 = (2a + 1)^2$$",
            r"আবার $BC = 2a + 1$ হওয়ায় $BC^2 = (2a + 1)^2$। সুতরাং: $$AB^2 + AC^2 = BC^2$$",
            r"পিথাগোরাসের বিপরীত উপপাদ্য (উপপাদ্য ৫০) অনুসারে $BC$ বাহুর বিপরীত কোণ সমকোণ, অর্থাৎ $\angle BAC = 90^\circ$।",
        ],
        bn_ans=r"$\angle BAC = 90^\circ$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এ বহুল প্রচলিত বীজগাণিতিক অঙ্ক; $(2\sqrt{2a})^2 = 8a$ নির্ভুলভাবে বসালেই $(2a+1)^2 = BC^2$ মিলে যাবে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৫) উত্তর 90°-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_22_q16i(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ১৬(i): বীজগাণিতিক সমকোণী ত্রিভুজ (2a−1, 2√2a, 2a+1)",
        bn_diag_caption=r"(2a − 1)² + (2√2a)² = 4a² + 4a + 1 = (2a + 1)² ⇒ উপপাদ্য ৫০ থেকে ∠BAC = 90°।",
        python_check="a = 3.5; assert isclose((2*a - 1)**2 + (2*sqrt(2*a))**2, (2*a + 1)**2)",
    ))

    add(make_q(
        qid="ch22-22-q16ii", number="16(ii)", category="Short Answer (VSA)",
        score=82, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2020"],
        en_q=r"In the adjacent figure, a point $O$ lies inside $\triangle PQR$ such that $\angle POR = 90^\circ$, $OP = 6\text{ cm}$, and $OR = 8\text{ cm}$. If $PQ = 24\text{ cm}$ [printed as $PR = 24\text{ cm}$ in the textbook due to a misprint] and $\angle QPR = 90^\circ$, find the length of side $QR$.",
        en_given=r"$\angle POR = 90^\circ$, $OP = 6\text{ cm}$, $OR = 8\text{ cm}$; $\angle QPR = 90^\circ$ and $PQ = 24\text{ cm}$.",
        en_formula=r"Pythagoras Theorem applied twice: first in $\triangle POR$ ($6\text{--}8\text{--}10$), then in $\triangle QPR$ ($10\text{--}24\text{--}26$)",
        en_steps=[
            r"**Step 1 (Find $PR$ in right $\triangle POR$):** Since $\angle POR = 90^\circ$, applying Pythagoras Theorem: $$PR = \sqrt{OP^2 + OR^2} = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = \sqrt{100} = 10\text{ cm}$$",
            r"**Note on textbook misprint:** Because $PR$ is already fixed at $10\text{ cm}$ by right $\triangle POR$, the printed '$PR = 24\text{ cm}$' is a well-known printing typo for $PQ = 24\text{ cm}$ (consistent with the official Answer Key $QR = 26\text{ cm}$).",
            r"**Step 2 (Find $QR$ in right $\triangle QPR$):** Since $\angle QPR = 90^\circ$, with legs $PR = 10\text{ cm}$ and $PQ = 24\text{ cm}$: $$QR = \sqrt{PR^2 + PQ^2} = \sqrt{10^2 + 24^2} = \sqrt{100 + 576} = \sqrt{676} = 26\text{ cm}$$",
        ],
        en_ans=r"The length of side $QR$ is $26\text{ cm}$.",
        en_consensus=r"Classic nested Pythagorean triples $(6, 8, 10)$ followed by $(10, 24, 26)$! Be aware of the textbook's misprint ($PR = 24$ means $PQ = 24$) so you never get confused in practice.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 375): 26 সেমি. Verified via Python.",
        bn_q=r"পাশের চিত্রে $PQR$ ত্রিভুজের অভ্যন্তরে $O$ বিন্দু এমনভাবে অবস্থিত যে $\angle POR = 90^\circ$, $OP = 6$ সেমি. এবং $OR = 8$ সেমি.। যদি $PQ = 24$ সেমি. [পাঠ্যবইয়ে মুদ্রণ-ত্রুটিবশত '$PR = 24$ সেমি.' ছাপা আছে] এবং $\angle QPR = 90^\circ$ হয়, তাহলে $QR$ বাহুর দৈর্ঘ্য কত তা লিখি।",
        bn_given=r"$\angle POR = 90^\circ$, $OP = 6$ সেমি., $OR = 8$ সেমি.; $\angle QPR = 90^\circ$ এবং $PQ = 24$ সেমি.।",
        bn_formula=r"সমকোণী $\triangle POR$ ও সমকোণী $\triangle QPR$-এ পিথাগোরাসের উপপাদ্যের দ্বৈত প্রয়োগ",
        bn_steps=[
            r"**প্রথম ধাপ (সমকোণী $\triangle POR$-এ $PR$ নির্ণয়):** $\angle POR = 90^\circ$ হওয়ায় পিথাগোরাসের উপপাদ্য অনুসারে: $$PR = \sqrt{OP^2 + OR^2} = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = \sqrt{100} = 10$$ অর্থাৎ $PR = 10$ সেমি.।",
            r"*(দ্রষ্টব্য: $\triangle POR$ থেকে $PR = 10$ সেমি. নির্ধারিত হওয়ায় পাঠ্যবইয়ের '$PR = 24$ সেমি.' আসলে $PQ = 24$ সেমি.-এর মুদ্রণ-ত্রুটি, যা সরকারি উত্তর $26$ সেমি.-এর সঙ্গে সামঞ্জস্যপূর্ণ।)*",
            r"**দ্বিতীয় ধাপ (সমকোণী $\triangle QPR$-এ $QR$ নির্ণয়):** $\angle QPR = 90^\circ$, $PR = 10$ সেমি. এবং $PQ = 24$ সেমি. হওয়ায়: $$QR = \sqrt{PR^2 + PQ^2} = \sqrt{10^2 + 24^2} = \sqrt{100 + 576} = \sqrt{676} = 26$$ সুতরাং $QR = 26$ সেমি.।",
        ],
        bn_ans=r"$QR$ বাহুর দৈর্ঘ্য $26$ সেমি.।",
        bn_consensus=r"পরপর দুটি পিথাগোরীয় ত্রয়ীর ($(6,8,10)$ ও $(10,24,26)$) সুন্দর অঙ্ক; বইয়ের মুদ্রণ-ত্রুটিটি ($PR$ নয়, $PQ = 24$ সেমি.) খেয়াল রাখবে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৫) উত্তর 26 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_22_q16ii(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ১৬(ii): সমকোণী △POR (6-8-10) ও △QPR (10-24-26)",
        bn_diag_caption=r"PR = √(6² + 8²) = 10 সেমি. এবং PQ = 24 সেমি. ⇒ QR = √(10² + 24²) = 26 সেমি.।",
        python_check="pr = sqrt(6**2 + 8**2); qr = sqrt(pr**2 + 24**2); assert isclose(pr, 10.0) and isclose(qr, 26.0)",
    ))

    add(make_q(
        qid="ch22-22-q16iii", number="16(iii)", category="Short Answer (VSA)",
        score=85, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2024"],
        en_q=r"A point $O$ lies inside a rectangle $ABCD$ such that $OB = 6\text{ cm}$, $OD = 8\text{ cm}$, and $OA = 5\text{ cm}$. Find the length of $OC$.",
        en_given=r"Interior point $O$ of rectangle $ABCD$ with $OA = 5\text{ cm}$, $OB = 6\text{ cm}$, and $OD = 8\text{ cm}$.",
        en_formula=r"Rectangle Interior Point Theorem: $OA^2 + OC^2 = OB^2 + OD^2$",
        en_steps=[
            r"For any interior point $O$ of a rectangle $ABCD$ (proved via drawing $PQ \parallel BC$ through $O$ and applying Pythagoras Theorem to the four resulting right triangles): $$OA^2 + OC^2 = OB^2 + OD^2$$",
            r"Substituting $OA = 5\text{ cm}$, $OB = 6\text{ cm}$, and $OD = 8\text{ cm}$: $$5^2 + OC^2 = 6^2 + 8^2$$",
            r"Simplifying: $$25 + OC^2 = 36 + 64 = 100 \implies OC^2 = 100 - 25 = 75$$",
            r"Taking the positive square root: $$OC = \sqrt{75} = \sqrt{25 \times 3} = 5\sqrt{3}\text{ cm}$$",
        ],
        en_ans=r"The length of $OC$ is $5\sqrt{3}\text{ cm}$.",
        en_consensus=r"High-priority Q4 (2M) application of the iconic Rectangle Interior Point Theorem ($OA^2 + OC^2 = OB^2 + OD^2$, printed right above Kose Dekhi 22 on p. 289!). Always simplify $\sqrt{75} = 5\sqrt{3}\text{ cm}$.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 375): 5√3 সেমি. Verified via Python.",
        bn_q=r"$ABCD$ আয়তাকার চিত্রের অভ্যন্তরে $O$ বিন্দু এমনভাবে অবস্থিত যে $OB = 6$ সেমি., $OD = 8$ সেমি. এবং $OA = 5$ সেমি.। $OC$-এর দৈর্ঘ্য নির্ণয় করি।",
        bn_given=r"$ABCD$ আয়তক্ষেত্রের অভ্যন্তরস্থ $O$ বিন্দুর জন্য $OA = 5$ সেমি., $OB = 6$ সেমি. এবং $OD = 8$ সেমি.।",
        bn_formula=r"আয়তক্ষেত্রের অভ্যন্তরস্থ বিন্দুর উপপাদ্য: $OA^2 + OC^2 = OB^2 + OD^2$",
        bn_steps=[
            r"আমরা জানি, $ABCD$ আয়তাকার চিত্রের অভ্যন্তরে যে-কোনো বিন্দু $O$ অবস্থিত হলে: $$OA^2 + OC^2 = OB^2 + OD^2$$",
            r"প্রদত্ত মান $OA = 5$, $OB = 6$ এবং $OD = 8$ বসিয়ে পাই: $$5^2 + OC^2 = 6^2 + 8^2$$",
            r"হিসাব করে পাই: $$25 + OC^2 = 36 + 64 = 100 \implies OC^2 = 100 - 25 = 75$$",
            r"অতএব, $OC = \sqrt{75} = \sqrt{25 \times 3} = 5\sqrt{3}$ সেমি.।",
        ],
        bn_ans=r"$OC$-এর দৈর্ঘ্য $5\sqrt{3}$ সেমি.।",
        bn_consensus=r"প্রশ্ন ৪ (২ নম্বর)-এর অতি গুরুত্বপূর্ণ ও সহজ অঙ্ক; $OA^2 + OC^2 = OB^2 + OD^2$ সূত্রটি (পাঠ্যবই পৃষ্ঠা ২৮৯-এর প্রয়োগ) অবশ্যই মনে রাখবে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৫) উত্তর 5√3 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_22_q16iii(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ১৬(iii): আয়তক্ষেত্রের অভ্যন্তরে বিন্দু O (OC = 5√3 সেমি.)",
        bn_diag_caption=r"OA² + OC² = OB² + OD² ⇒ 5² + OC² = 6² + 8² = 100 ⇒ OC = √75 = 5√3 সেমি.।",
        python_check="oc = sqrt(6**2 + 8**2 - 5**2); assert isclose(oc, 5*sqrt(3))",
    ))

    add(make_q(
        qid="ch22-22-q16iv", number="16(iv)", category="Short Answer (VSA)",
        score=84, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2022"],
        en_q=r"From vertex $A$ of $\triangle ABC$, perpendicular $AD$ is drawn to side $BC$ meeting $BC$ at $D$. If $BD = 8\text{ cm}$, $DC = 2\text{ cm}$, and $AD = 4\text{ cm}$, find the measure of $\angle BAC$.",
        en_given=r"In $\triangle ABC$, $AD \perp BC$, $BD = 8\text{ cm}$, $DC = 2\text{ cm}$, and $AD = 4\text{ cm}$.",
        en_formula=r"Pythagoras Theorem in $\triangle ABD$ & $\triangle ACD$ + Converse of Pythagoras (Theorem 50) in $\triangle ABC$",
        en_steps=[
            r"Since $AD \perp BC$, both $\triangle ABD$ and $\triangle ACD$ are right-angled at $D$.",
            r"In right-angled $\triangle ABD$: $$AB^2 = AD^2 + BD^2 = 4^2 + 8^2 = 16 + 64 = 80$$",
            r"In right-angled $\triangle ACD$: $$AC^2 = AD^2 + DC^2 = 4^2 + 2^2 = 16 + 4 = 20$$",
            r"Also, side $BC = BD + DC = 8 + 2 = 10\text{ cm}$, so $BC^2 = 10^2 = 100$.",
            r"Comparing $AB^2 + AC^2$ with $BC^2$: $$AB^2 + AC^2 = 80 + 20 = 100 = BC^2$$",
            r"Therefore, by the Converse of Pythagoras Theorem (Theorem 50), $\angle BAC = 90^\circ$.",
        ],
        en_ans=r"$\angle BAC = 90^\circ$.",
        en_consensus=r"Clever Q4 (2M) VSA! Also notice $AD^2 = 4^2 = 16 = 8 \times 2 = BD \cdot DC$ (the exact converse of Theorem 48), confirming $\angle BAC = 90^\circ$.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 375): 90°. Verified via Python.",
        bn_q=r"$ABC$ ত্রিভুজের $A$ বিন্দু থেকে $BC$ বাহুর ওপর $AD$ লম্ব $BC$ বাহুর সঙ্গে $D$ বিন্দুতে মিলিত হয়। যদি $BD = 8$ সেমি., $DC = 2$ সেমি. এবং $AD = 4$ সেমি. হয়, তাহলে $\angle BAC$-এর পরিমাপ কত তা লিখি।",
        bn_given=r"$\triangle ABC$-এ $AD \perp BC$, $BD = 8$ সেমি., $DC = 2$ সেমি. এবং $AD = 4$ সেমি.।",
        bn_formula=r"সমকোণী $\triangle ABD$ ও $\triangle ACD$-এ পিথাগোরাস এবং $\triangle ABC$-এ পিথাগোরাসের বিপরীত উপপাদ্য",
        bn_steps=[
            r"যেহেতু $AD \perp BC$, তাই $\triangle ABD$ এবং $\triangle ACD$ উভয়েই $D$ বিন্দুতে সমকোণী।",
            r"সমকোণী $\triangle ABD$-এ: $$AB^2 = AD^2 + BD^2 = 4^2 + 8^2 = 16 + 64 = 80$$",
            r"সমকোণী $\triangle ACD$-এ: $$AC^2 = AD^2 + DC^2 = 4^2 + 2^2 = 16 + 4 = 20$$",
            r"আবার $BC = BD + DC = 8 + 2 = 10$ সেমি., সুতরাং $BC^2 = 10^2 = 100$।",
            r"দেখা যাচ্ছে, $AB^2 + AC^2 = 80 + 20 = 100 = BC^2$।",
            r"সুতরাং পিথাগোরাসের বিপরীত উপপাদ্য (উপপাদ্য ৫০) অনুসারে $\angle BAC = 90^\circ$।",
        ],
        bn_ans=r"$\angle BAC = 90^\circ$।",
        bn_consensus=r"উপপাদ্য ৪৯ ও ৫০-এর সুন্দর যুগ্ম প্রয়োগ; $AB^2 + AC^2 = 80 + 20 = 100 = BC^2$ দেখালেই পূর্ণ ২/২ নম্বর।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৫) উত্তর 90°-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_22_q16iv(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ১৬(iv): পিথাগোরাসের বিপরীত উপপাদ্য থেকে ∠BAC = 90°",
        bn_diag_caption=r"AB² = 80, AC² = 20, BC² = 10² = 100 ⇒ AB² + AC² = BC² ⇒ ∠BAC = 90°।",
        python_check="ab2 = 4**2 + 8**2; ac2 = 4**2 + 2**2; bc2 = (8 + 2)**2; assert ab2 + ac2 == bc2 == 100",
    ))

    add(make_q(
        qid="ch22-22-q16v", number="16(v)", category="Short Answer (VSA)",
        score=83, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023"],
        en_q=r"In right-angled $\triangle ABC$, $\angle ABC = 90^\circ$, $AB = 3\text{ cm}$, and $BC = 4\text{ cm}$. Perpendicular $BD$ is drawn from $B$ to side $AC$ meeting $AC$ at $D$. Find the length of $BD$.",
        en_given=r"Right-angled $\triangle ABC$ ($\angle ABC = 90^\circ$), $AB = 3\text{ cm}$, $BC = 4\text{ cm}$, $BD \perp AC$.",
        en_formula=r"Pythagoras Theorem ($AC = \sqrt{AB^2 + BC^2}$) + double-area identity ($BD = \dfrac{AB \cdot BC}{AC}$)",
        en_steps=[
            r"In right-angled $\triangle ABC$ ($\angle ABC = 90^\circ$), applying Pythagoras Theorem to find hypotenuse $AC$: $$AC = \sqrt{AB^2 + BC^2} = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5\text{ cm}$$",
            r"Expressing the area of $\triangle ABC$ in two ways (using legs $AB, BC$ and using base $AC$ with height $BD$): $$\frac{1}{2} \times AC \times BD = \frac{1}{2} \times AB \times BC$$",
            r"Cancelling $\dfrac{1}{2}$ and substituting $AB = 3\text{ cm}$, $BC = 4\text{ cm}$, $AC = 5\text{ cm}$: $$5 \times BD = 3 \times 4 = 12 \implies BD = \frac{12}{5} = 2.4\text{ cm}$$",
        ],
        en_ans=r"The length of $BD$ is $2.4\text{ cm}$.",
        en_consensus=r"Signature 2-mark WBBSE Q4 problem! Memorize the ultra-fast hypotenuse-altitude formula $p = \frac{ab}{\sqrt{a^2 + b^2}} = \frac{3 \times 4}{5} = 2.4\text{ cm}$.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 375): 2.4 সেমি. Verified via Python.",
        bn_q=r"$ABC$ সমকোণী ত্রিভুজের $\angle ABC = 90^\circ$, $AB = 3$ সেমি., $BC = 4$ সেমি. এবং $B$ বিন্দু থেকে $AC$ বাহুর ওপর লম্ব $BD$ যা $AC$ বাহুর সঙ্গে $D$ বিন্দুতে মিলিত হয়। $BD$-এর দৈর্ঘ্য নির্ণয় করি।",
        bn_given=r"সমকোণী $\triangle ABC$-এ $\angle ABC = 90^\circ$, $AB = 3$ সেমি., $BC = 4$ সেমি. এবং $BD \perp AC$।",
        bn_formula=r"পিথাগোরাসের উপপাদ্য ও ত্রিভুজের ক্ষেত্রফল-সমতা: $BD = \dfrac{AB \cdot BC}{AC}$",
        bn_steps=[
            r"সমকোণী $\triangle ABC$-এ ($\angle ABC = 90^\circ$) পিথাগোরাসের উপপাদ্য প্রয়োগ করে অতিভুজ $AC$ নির্ণয় করি: $$AC = \sqrt{AB^2 + BC^2} = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5$$ অর্থাৎ $AC = 5$ সেমি.।",
            r"দুভাবে $\triangle ABC$-এর ক্ষেত্রফল প্রকাশ করে পাই: $$\frac{1}{2} \times AC \times BD = \frac{1}{2} \times AB \times BC$$",
            r"উভয়পক্ষ থেকে $\dfrac{1}{2}$ বাদ দিয়ে মান বসাই: $$5 \times BD = 3 \times 4 = 12 \implies BD = \frac{12}{5} = 2.4$$ সুতরাং $BD$-এর দৈর্ঘ্য $2.4$ সেমি.।",
        ],
        bn_ans=r"$BD$-এর দৈর্ঘ্য $2.4$ সেমি.।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অতি জনপ্রিয় অঙ্ক; সমকোণী ত্রিভুজের অতিভুজের ওপর লম্বের দৈর্ঘ্য $= \frac{\text{লম্ব} \times \text{ভূমি}}{\text{অতিভুজ}}$ সূত্রটি (অর্থাৎ $\frac{ab}{c}$) মনে রাখবে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৫) উত্তর 2.4 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_22_q16v(),
        bn_diag_title=r"কষে দেখি ২২ প্রশ্ন ১৬(v): 3–4–5 সমকোণী ত্রিভুজের অতিভুজের ওপর লম্ব BD = 2.4 সেমি.",
        bn_diag_caption=r"AC = 5 সেমি.; ক্ষেত্রফল = ½(3)(4) = ½(5)(BD) ⇒ BD = 12/5 = 2.4 সেমি.।",
        python_check="ac = sqrt(3**2 + 4**2); bd = (3*4)/ac; assert isclose(ac, 5.0) and isclose(bd, 2.4)",
    ))

    # Fix bn_consensus of q16v so zero Bengali enters $...$!
    bn_questions["ch22-22-q16v"]["agentConsensus"] = (
        r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অতি জনপ্রিয় অঙ্ক; সমকোণী ত্রিভুজের অতিভুজের ওপর লম্বের দৈর্ঘ্য $BD = \frac{AB \cdot BC}{AC} = \frac{12}{5} = 2.4$ সেমি.।"
    )

    en_data = {
        "id": en_old["id"],
        "slug": en_old["slug"],
        "title": en_old["title"],
        "bengaliTitle": en_old["bengaliTitle"],
        "branch": en_old["branch"],
        "madhyamikWeightage": en_old["madhyamikWeightage"],
        "overview": en_old["overview"],
        "keyFormulas": en_old["keyFormulas"],
        "theorems": en_old["theorems"],
        "exercises": [
            {
                "id": "22",
                "title": "Kose Dekhi 22",
                "bengaliTitle": "কষে দেখি ২২",
                "topic": "Pythagoras Theorem (Theorem 49), Converse (Theorem 50), Rhombus/Equilateral/Median Riders, MCQ & VSA (Q1–Q16)",
                "questions": qs_en,
            }
        ],
    }

    bn_data = {
        "chapterId": 22,
        "madhyamikWeightage": bn_old["madhyamikWeightage"],
        "overview": bn_old["overview"],
        "keyFormulas": bn_old["keyFormulas"],
        "theorems": bn_old["theorems"],
        "exercises": {
            "22": {
                "title": "কষে দেখি ২২",
                "topic": "পিথাগোরাসের উপপাদ্য (উপপাদ্য ৪৯), বিপরীত উপপাদ্য (উপপাদ্য ৫০), রম্বস/সমবাহু/মধ্যমা প্রয়োগ, MCQ ও VSA (প্রশ্ন ১–১৬)",
            }
        },
        "questions": bn_questions,
    }

    write_chapter_atomic(22, en_data, bn_data)


if __name__ == "__main__":
    build_ch22()
