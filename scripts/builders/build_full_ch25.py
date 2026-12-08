"""
Full-Textbook Builder for WBBSE Class 10 Ganit Prakash — Chapter 25
Application of Trigonometric Ratios: Heights and Distances (ত্রিকোণমিতিক অনুপাতের প্রয়োগ: উচ্চতা ও দূরত্ব)
Covers 100% of Kose Dekhi 25: Q1–Q23 individually + Q24(A)(B)(C) + Q25(i)–(v) individually (31 cards).
Every single question includes a custom `heights` diagram, executable `pythonCheck`,
and verbatim verification against the official back-of-book Answer Key (মিলিয়ে দেখি, p. 377).
"""

import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EN_OUT = ROOT / "src" / "data" / "chapters" / "ch25.json"
BN_OUT = ROOT / "src" / "data" / "bn" / "ch25.bn.json"

VER_METHOD = "Verified against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি) + Python Exact Check"


def atomic_write_json(path: Path, data: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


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
    diag_scene: str,
    diag_title_en: str,
    diag_caption_en: str,
    diag_title_bn: str,
    diag_caption_bn: str,
    diag_labels: dict[str, str],
    py_check: str,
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
        "diagram": {
            "type": "heights",
            "title": diag_title_en,
            "caption": diag_caption_en,
            "scene": diag_scene,
            "labels": diag_labels,
        },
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
    bn_obj = {
        "question": bn_q,
        "given": bn_given,
        "formulaUsed": bn_formula,
        "steps": bn_steps,
        "finalAnswer": bn_ans,
        "diagramTitle": diag_title_bn,
        "diagramCaption": diag_caption_bn,
        "agentConsensus": bn_consensus,
        "auditNote": bn_audit,
    }
    return en_obj, bn_obj


def build_questions():
    items = []

    # Q1
    items.append(make_q(
        qid="ch25-ex25-q1", number="1", category="Word Problem",
        score=56, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2017"],
        en_q=r"If the angle of elevation of the top of a coconut tree from a point on the horizontal plane $20\text{ m}$ away from the foot of the tree is $60^\circ$, find the height of the coconut tree.",
        en_given=r"Horizontal distance $BC = 20\text{ m}$, angle of elevation $\angle ACB = 60^\circ$.",
        en_formula=r"In right $\triangle ABC$: $\tan 60^\circ = \frac{AB}{BC} = \sqrt{3}$.",
        en_steps=[
            r"Let $AB = h\text{ m}$ be the vertical coconut tree and $C$ be the observation point on the horizontal plane such that $BC = 20\text{ m}$ and $\angle ACB = 60^\circ$.",
            r"In right-angled $\triangle ABC$ ($\angle B = 90^\circ$): $$\tan 60^\circ = \frac{AB}{BC} \implies \sqrt{3} = \frac{h}{20}$$",
            r"Solving for $h$: $$h = 20\sqrt{3}\text{ m}$$",
            r"(Decimal approximation using $\sqrt{3} \approx 1.732$: $h \approx 20 \times 1.732 = 34.64\text{ m}$.)"
        ],
        en_ans=r"Height of the coconut tree $= 20\sqrt{3}\text{ m}$ ($\approx 34.64\text{ m}$).",
        en_consensus=r"Opening single-triangle exercise of Kose Dekhi 25 (Q1), suited for Q4 (2M VSA) and diagram warm-up. Always draw a neatly labelled right triangle.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $20\sqrt{3}$ m; Python verified $20\tan 60^\circ = 20\sqrt{3}$.",
        bn_q=r"একটি নারকেল গাছের গোড়া থেকে অনুভূমিক তলে $20$ মিটার দূরের একটি বিন্দুর সাপেক্ষে গাছটির অগ্রভাগের উন্নতি কোণ যদি $60^\circ$ হয়, তাহলে গাছটির উচ্চতা নির্ণয় করি।",
        bn_given=r"অনুভূমিক দূরত্ব $BC = 20$ মিটার, উন্নতি কোণ $\angle ACB = 60^\circ$।",
        bn_formula=r"সমকোণী $\triangle ABC$-এ $\tan 60^\circ = \frac{AB}{BC} = \sqrt{3}$।",
        bn_steps=[
            r"ধরি, $AB = h$ মিটার উল্লম্ব নারকেল গাছ এবং অনুভূমিক তলের উপর $C$ একটি বিন্দু, যেখানে $BC = 20$ মিটার এবং উন্নতি কোণ $\angle ACB = 60^\circ$।",
            r"সমকোণী $\triangle ABC$ ($\angle B = 90^\circ$) থেকে পাই: $$\tan 60^\circ = \frac{AB}{BC} \implies \sqrt{3} = \frac{h}{20}$$",
            r"অতএব, $h = 20\sqrt{3}$ মিটার।",
            r"($\sqrt{3} \approx 1.732$ ধরে আসন্ন মান: $20 \times 1.732 = 34.64$ মিটার প্রায়।)"
        ],
        bn_ans=r"নারকেল গাছটির উচ্চতা $= 20\sqrt{3}$ মিটার।",
        bn_consensus=r"কষে দেখি ২৫-এর প্রাথমিক একক-ত্রিভুজ সমস্যা, যা ২ নম্বরের সংক্ষিপ্ত প্রশ্ন ও চিত্র অনুশীলনের জন্য উপযোগী।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $20\sqrt{3}$ মিটার।",
        diag_scene="single-tower",
        diag_title_en="Coconut Tree Height from 20 m Distance (60° Elevation)",
        diag_caption_en=r"Right $\triangle ABC$ with base $BC = 20\text{ m}$ and $\angle ACB = 60^\circ \implies AB = 20\sqrt{3}\text{ m}$.",
        diag_title_bn="২০ মিটার দূর থেকে নারকেল গাছের উচ্চতা (৬০° উন্নতি কোণ)",
        diag_caption_bn=r"সমকোণী $\triangle ABC$-এ ভূমি $BC = 20$ মিটার এবং $\angle ACB = 60^\circ \implies AB = 20\sqrt{3}$ মিটার।",
        diag_labels={"topLabel": "A (Tree Top)", "footLabel": "B", "p1Label": "C", "angle1": "60°", "height": "20√3 m", "base": "20 m"},
        py_check="assert isclose(20 * tan(radians(60)), 20 * sqrt(3))"
    ))

    # Q2
    items.append(make_q(
        qid="ch25-ex25-q2", number="2", category="Word Problem",
        score=54, marks=2, board_slot="Q4 (2M VSA)", pyqs=[],
        en_q=r"When the angle of elevation of the Sun is $30^\circ$, the length of the shadow of a pillar is $9\text{ m}$. Calculate the height of the pillar.",
        en_given=r"Shadow length $BC = 9\text{ m}$, angle of elevation of the Sun $\angle ACB = 30^\circ$.",
        en_formula=r"In right $\triangle ABC$: $\tan 30^\circ = \frac{AB}{BC} = \frac{1}{\sqrt{3}}$.",
        en_steps=[
            r"Let $AB = h\text{ m}$ be the vertical pillar and $BC = 9\text{ m}$ be its horizontal shadow when the Sun's angle of elevation is $\angle ACB = 30^\circ$.",
            r"In right-angled $\triangle ABC$ ($\angle B = 90^\circ$): $$\tan 30^\circ = \frac{AB}{BC} \implies \frac{1}{\sqrt{3}} = \frac{h}{9}$$",
            r"Solve for $h$ and rationalize the denominator: $$h = \frac{9}{\sqrt{3}} = \frac{9\sqrt{3}}{3} = 3\sqrt{3}\text{ m}$$"
        ],
        en_ans=r"Height of the pillar $= 3\sqrt{3}\text{ m}$.",
        en_consensus=r"Direct single-triangle shadow calculation testing rationalization of $\frac{9}{\sqrt{3}} = 3\sqrt{3}$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $3\sqrt{3}$ m; Python verified $9\tan 30^\circ = 3\sqrt{3}$.",
        bn_q=r"সূর্যের উন্নতি কোণ যখন $30^\circ$ তখন একটি স্তম্ভের ছায়ার দৈর্ঘ্য $9$ মিটার হয়। স্তম্ভটির উচ্চতা হিসাব করে লিখি।",
        bn_given=r"ছায়ার দৈর্ঘ্য $BC = 9$ মিটার, সূর্যের উন্নতি কোণ $\angle ACB = 30^\circ$।",
        bn_formula=r"সমকোণী $\triangle ABC$-এ $\tan 30^\circ = \frac{AB}{BC} = \frac{1}{\sqrt{3}}$।",
        bn_steps=[
            r"ধরি, $AB = h$ মিটার উল্লম্ব স্তম্ভ এবং সূর্যের উন্নতি কোণ $\angle ACB = 30^\circ$ হলে তার ছায়ার দৈর্ঘ্য $BC = 9$ মিটার।",
            r"সমকোণী $\triangle ABC$ ($\angle B = 90^\circ$) থেকে পাই: $$\tan 30^\circ = \frac{AB}{BC} \implies \frac{1}{\sqrt{3}} = \frac{h}{9}$$",
            r"হরের করণী নিরসন করে পাই: $$h = \frac{9}{\sqrt{3}} = \frac{9\sqrt{3}}{3} = 3\sqrt{3}$$",
            r"অতএব, স্তম্ভটির উচ্চতা $= 3\sqrt{3}$ মিটার।"
        ],
        bn_ans=r"স্তম্ভটির উচ্চতা $= 3\sqrt{3}$ মিটার।",
        bn_consensus=r"সহজ একক-ত্রিভুজ ছায়া সংক্রান্ত অঙ্ক; হরের করণী নিরসন করে $\frac{9}{\sqrt{3}} = 3\sqrt{3}$ লেখা জরুরি।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $3\sqrt{3}$ মিটার।",
        diag_scene="single-tower",
        diag_title_en="Pillar Height from 9 m Shadow (Sun Elevation 30°)",
        diag_caption_en=r"With shadow $BC = 9\text{ m}$ and Sun elevation $30^\circ$, pillar height $AB = 9\tan 30^\circ = 3\sqrt{3}\text{ m}$.",
        diag_title_bn="৯ মিটার ছায়া থেকে স্তম্ভের উচ্চতা (৩০° উন্নতি কোণ)",
        diag_caption_bn=r"ছায়া $BC = 9$ মিটার এবং সূর্যের উন্নতি কোণ $30^\circ$ হওয়ায় স্তম্ভের উচ্চতা $AB = 3\sqrt{3}$ মিটার।",
        diag_labels={"topLabel": "A (Pillar)", "footLabel": "B", "p1Label": "C", "angle1": "30°", "height": "3√3 m", "base": "9 m"},
        py_check="assert isclose(9 * tan(radians(30)), 3 * sqrt(3))"
    ))

    # Q3
    items.append(make_q(
        qid="ch25-ex25-q3", number="3", category="Word Problem",
        score=60, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2018", "2022"],
        en_q=r"A kite is flown from a field using a $150\text{ m}$ long taut string. If the kite flies such that the string makes an angle of $60^\circ$ with the horizontal line, calculate how high the kite is above the field.",
        en_given=r"String length (hypotenuse) $AC = 150\text{ m}$, angle of elevation $\angle ACB = 60^\circ$.",
        en_formula=r"In right $\triangle ABC$: $\sin 60^\circ = \frac{AB}{AC} = \frac{\sqrt{3}}{2}$.",
        en_steps=[
            r"Let $A$ be the position of the kite, $AB = h\text{ m}$ its vertical height above the field, and $AC = 150\text{ m}$ the taut string anchored at $C$ with $\angle ACB = 60^\circ$.",
            r"Since the string is the **hypotenuse** and we need the perpendicular $AB$, apply $\sin 60^\circ$: $$\sin 60^\circ = \frac{AB}{AC} \implies \frac{\sqrt{3}}{2} = \frac{h}{150}$$",
            r"Solve for $h$: $$h = 150 \times \frac{\sqrt{3}}{2} = 75\sqrt{3}\text{ m}$$"
        ],
        en_ans=r"Height of the kite above the field $= 75\sqrt{3}\text{ m}$.",
        en_consensus=r"Classic Q4 (2M VSA) drill testing $\sin\theta$ instead of $\tan\theta$. Common trap: students mistakenly treat the $150\text{ m}$ string as the horizontal base.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $75\sqrt{3}$ m; Python verified $150\sin 60^\circ = 75\sqrt{3}$.",
        bn_q=r"$150$ মি. লম্বা সুতো দিয়ে একটি মাঠ থেকে ঘুড়ি ওড়ানো হয়েছে। ঘুড়িটি যদি অনুভূমিক রেখার সঙ্গে $60^\circ$ কোণ করে উড়তে থাকে, তাহলে ঘুড়িটি মাঠ থেকে কত উঁচুতে রয়েছে হিসাব করে লিখি।",
        bn_given=r"সুতোর দৈর্ঘ্য (অতিভুজ) $AC = 150$ মিটার, উন্নতি কোণ $\angle ACB = 60^\circ$।",
        bn_formula=r"সমকোণী $\triangle ABC$-এ $\sin 60^\circ = \frac{AB}{AC} = \frac{\sqrt{3}}{2}$।",
        bn_steps=[
            r"ধরি, $A$ বিন্দুতে ঘুড়িটি উড়ছে, মাঠ থেকে ঘুড়িটির উল্লম্ব উচ্চতা $AB = h$ মিটার এবং ভূমির $C$ বিন্দু থেকে টানটান সুতোর দৈর্ঘ্য $AC = 150$ মিটার, যেখানে $\angle ACB = 60^\circ$।",
            r"যেহেতু সুতোটি **অতিভুজ** এবং **লম্ব** $AB$ নির্ণয় করতে হবে, তাই $\sin 60^\circ$ প্রয়োগ করি: $$\sin 60^\circ = \frac{AB}{AC} \implies \frac{\sqrt{3}}{2} = \frac{h}{150}$$",
            r"অতএব, $h = 150 \times \frac{\sqrt{3}}{2} = 75\sqrt{3}$ মিটার।"
        ],
        bn_ans=r"ঘুড়িটি মাঠ থেকে $75\sqrt{3}$ মিটার উঁচুতে রয়েছে।",
        bn_consensus=r"২ নম্বরের প্রশ্নের জন্য গুরুত্বপূর্ণ, যেখানে $\tan\theta$-এর বদলে $\sin\theta$ ব্যবহার করতে হয়। সতর্কতা: $150$ মিটার হলো অতিভুজ, ভূমি নয়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $75\sqrt{3}$ মিটার।",
        diag_scene="single-tower",
        diag_title_en="Kite on 150 m Taut String (60° Elevation)",
        diag_caption_en=r"String $AC = 150\text{ m}$ is the hypotenuse; $\sin 60^\circ = \frac{h}{150} \implies h = 75\sqrt{3}\text{ m}$.",
        diag_title_bn="১৫০ মিটার সুতোয় উড়ন্ত ঘুড়ি (৬০° উন্নতি কোণ)",
        diag_caption_bn=r"সুতো $AC = 150$ মিটার হলো অতিভুজ; $\sin 60^\circ = \frac{h}{150} \implies h = 75\sqrt{3}$ মিটার।",
        diag_labels={"topLabel": "A (Kite)", "footLabel": "B", "p1Label": "C", "angle1": "60°", "height": "75√3 m", "base": "BC", "hypotenuse": "150 m"},
        py_check="assert isclose(150 * sin(radians(60)), 75 * sqrt(3))"
    ))

    # Q4
    items.append(make_q(
        qid="ch25-ex25-q4", number="4", category="Word Problem",
        score=58, marks=2, board_slot="Q4 (2M VSA)", pyqs=[],
        en_q=r"A post is fixed on one bank of a river directly opposite a palm tree standing on the other bank. Walking $7\sqrt{3}\text{ m}$ along the river bank from that post, the foot of the palm tree is observed at an angle of $60^\circ$ with the bank. Find the width of the river in metres.",
        en_given=r"Distance along bank $BC = 7\sqrt{3}\text{ m}$, $\angle ABC = 90^\circ$, $\angle ACB = 60^\circ$.",
        en_formula=r"In right $\triangle ABC$: $\tan 60^\circ = \frac{AB}{BC} = \sqrt{3}$.",
        en_steps=[
            r"Let $A$ be the foot of the palm tree on one bank, $B$ be the post directly opposite it on the other bank (so river width $= AB$), and $C$ be the point along the bank at distance $BC = 7\sqrt{3}\text{ m}$ with $\angle ACB = 60^\circ$.",
            r"Since $AB$ is perpendicular to the straight river bank $BC$, $\triangle ABC$ is right-angled at $B$.",
            r"Apply $\tan 60^\circ$: $$\tan 60^\circ = \frac{AB}{BC} \implies \sqrt{3} = \frac{AB}{7\sqrt{3}}$$",
            r"Solve for $AB$: $$AB = 7\sqrt{3} \times \sqrt{3} = 7 \times 3 = 21\text{ m}$$"
        ],
        en_ans=r"Width of the river $= 21\text{ m}$.",
        en_consensus=r"Horizontal plan right-triangle problem measuring river width; note how $\sqrt{3} \times \sqrt{3} = 3$ produces an exact integer.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $21$ m; Python verified $7\sqrt{3}\tan 60^\circ = 21$.",
        bn_q=r"একটি নদীর একটি পাড়ের একটি তালগাছের সোজাসুজি অপর পাড়ে একটি খুঁটি পুঁতলাম। এবার নদীর পাড় ধরে ওই খুঁটি থেকে $7\sqrt{3}$ মিটার সরে গিয়ে দেখছি নদীর পাড়ের পরিপ্রেক্ষিতে গাছটির পাদদেশ $60^\circ$ কোণে রয়েছে। নদীটি কত মিটার চওড়া নির্ণয় করি।",
        bn_given=r"পাড় বরাবর দূরত্ব $BC = 7\sqrt{3}$ মিটার, $\angle ABC = 90^\circ$, $\angle ACB = 60^\circ$।",
        bn_formula=r"সমকোণী $\triangle ABC$-এ $\tan 60^\circ = \frac{AB}{BC} = \sqrt{3}$।",
        bn_steps=[
            r"ধরি, নদীর এক পাড়ে তালগাছের গোড়া $A$, তার সোজাসুজি অপর পাড়ে পোঁতা খুঁটি $B$ (অর্থাৎ নদীর প্রস্থ $= AB$) এবং পাড় ধরে $B$ থেকে $7\sqrt{3}$ মিটার দূরে অবস্থিত বিন্দু $C$, যেখানে $\angle ACB = 60^\circ$।",
            r"যেহেতু $AB \perp BC$, তাই $\triangle ABC$ একটি সমকোণী ত্রিভুজ যার $\angle B = 90^\circ$।",
            r"সমকোণী $\triangle ABC$ থেকে পাই: $$\tan 60^\circ = \frac{AB}{BC} \implies \sqrt{3} = \frac{AB}{7\sqrt{3}}$$",
            r"অতএব, $AB = 7\sqrt{3} \times \sqrt{3} = 7 \times 3 = 21$ মিটার।"
        ],
        bn_ans=r"নদীটি $21$ মিটার চওড়া।",
        bn_consensus=r"অনুভূমিক তলে সমকোণী ত্রিভুজ গঠনের সহজ প্রয়োগ; $\sqrt{3} \times \sqrt{3} = 3$ হয়ে পূর্ণসংখ্যা উত্তর আসে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $21$ মিটার।",
        diag_scene="right-triangle",
        diag_title_en="River Width from Opposite Bank Post (60° Sight Line)",
        diag_caption_en=r"Horizontal plan $\triangle ABC$: river width $AB = BC\tan 60^\circ = 7\sqrt{3}\times\sqrt{3} = 21\text{ m}$.",
        diag_title_bn="নদীর পাড়ের খুঁটি থেকে নদীর প্রস্থ নির্ণয় (৬০° কোণ)",
        diag_caption_bn=r"অনুভূমিক $\triangle ABC$-এ নদীর প্রস্থ $AB = 7\sqrt{3}\times\sqrt{3} = 21$ মিটার।",
        diag_labels={"topLabel": "A (Palm Tree)", "footLabel": "B (Post)", "p1Label": "C", "angle1": "60°", "height": "21 m (Width)", "base": "7√3 m (Bank)"},
        py_check="assert isclose(7 * sqrt(3) * tan(radians(60)), 21.0)"
    ))

    # Q5
    items.append(make_q(
        qid="ch25-ex25-q5", number="5", category="Word Problem",
        score=94, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2017", "2020", "2023"],
        en_q=r"Due to a storm, a telegraph post breaks at some height above the ground so that its top touches the ground at a distance of $8\sqrt{3}\text{ m}$ from its foot and makes an angle of $30^\circ$ with the horizontal line. Calculate how high above the ground it broke and what the total height of the post was.",
        en_given=r"Ground distance $CD = 8\sqrt{3}\text{ m}$, angle with ground $\angle BDC = 30^\circ$.",
        en_formula=r"Standing part $BC = CD\tan 30^\circ$; broken slant part $BD = \frac{CD}{\cos 30^\circ}$; total height $= BC + BD$.",
        en_steps=[
            r"Let the original vertical telegraph post be $AC$, which broke at $B$ so the upper portion $AB$ bent over and touched the ground at $D$ ($AB = BD$).",
            r"In right-angled $\triangle BCD$ ($\angle C = 90^\circ$), $CD = 8\sqrt{3}\text{ m}$ and $\angle BDC = 30^\circ$.",
            r"Find the standing height $BC = h_1$ using $\tan 30^\circ$: $$\tan 30^\circ = \frac{BC}{CD} \implies \frac{1}{\sqrt{3}} = \frac{h_1}{8\sqrt{3}} \implies h_1 = 8\text{ m}$$",
            r"Find the broken slant length $BD = h_2$ using $\cos 30^\circ$: $$\cos 30^\circ = \frac{CD}{BD} \implies \frac{\sqrt{3}}{2} = \frac{8\sqrt{3}}{h_2} \implies h_2 = 16\text{ m}$$",
            r"Original total height of the post $= BC + AB = BC + BD = 8 + 16 = 24\text{ m}$."
        ],
        en_ans=r"Height at which the post broke $= 8\text{ m}$; original total height of the post $= 24\text{ m}$.",
        en_consensus=r"Must-Do WBBSE Q13 Board Classic! The #1 marking trap is stopping at $BC = 8\text{ m}$ and forgetting to add the fallen hypotenuse $BD = 16\text{ m}$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $8$ m, $24$ m; Pythagoras check $8^2 + (8\sqrt{3})^2 = 256 = 16^2$.",
        bn_q=r"ঝড়ে একটি টেলিগ্রাফপোস্ট মাটি থেকে কিছু উপরে মচকে যাওয়ায় তার অগ্রভাগ গোড়া থেকে $8\sqrt{3}$ মিটার দূরে মাটি স্পর্শ করেছে এবং অনুভূমিক রেখার সঙ্গে $30^\circ$ কোণ উৎপন্ন করেছে। পোস্টটি মাটি থেকে কত উপরে মচকে ছিল এবং পোস্টটির উচ্চতা কত ছিল হিসাব করে লিখি।",
        bn_given=r"গোড়া থেকে অগ্রভাগের দূরত্ব $CD = 8\sqrt{3}$ মিটার, ভূমির সঙ্গে কোণ $\angle BDC = 30^\circ$।",
        bn_formula=r"দণ্ডায়মান অংশ $BC = CD\tan 30^\circ$; ভাঙা অংশ $BD = \frac{CD}{\cos 30^\circ}$; মোট উচ্চতা $= BC + BD$।",
        bn_steps=[
            r"ধরি, সম্পূর্ণ উল্লম্ব টেলিগ্রাফপোস্টটি ছিল $AC$, যা মাটি থেকে $BC = h_1$ মিটার উপরে $B$ বিন্দুতে মচকে গিয়ে উপরের অংশ $AB$ মাটির $D$ বিন্দুতে স্পর্শ করেছে (সুতরাং $AB = BD = h_2$)।",
            r"সমকোণী $\triangle BCD$ ($\angle C = 90^\circ$)-এ $CD = 8\sqrt{3}$ মিটার এবং $\angle BDC = 30^\circ$।",
            r"$\tan 30^\circ$ প্রয়োগ করে দণ্ডায়মান অংশ নির্ণয় করি: $$\tan 30^\circ = \frac{BC}{CD} \implies \frac{1}{\sqrt{3}} = \frac{h_1}{8\sqrt{3}} \implies h_1 = 8$$ অর্থাৎ পোস্টটি মাটি থেকে $8$ মিটার উপরে মচকে ছিল।",
            r"$\cos 30^\circ$ প্রয়োগ করে ভাঙা অংশ $BD$ নির্ণয় করি: $$\cos 30^\circ = \frac{CD}{BD} \implies \frac{\sqrt{3}}{2} = \frac{8\sqrt{3}}{h_2} \implies h_2 = 16$$ অর্থাৎ ভাঙা অংশ $= 16$ মিটার।",
            r"সুতরাং পোস্টটির মোট উচ্চতা $= BC + BD = 8 + 16 = 24$ মিটার।"
        ],
        bn_ans=r"পোস্টটি মাটি থেকে $8$ মিটার উপরে মচকে ছিল এবং পোস্টটির উচ্চতা ছিল $24$ মিটার।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৩ (৫ নম্বর)-এর অবশ্যপাঠ্য বোর্ড ক্লাসিক! দণ্ডায়মান অংশ $8$ মিটার বের করেই থেমে যেও না—ভাঙা অতিভুজ $16$ মিটার যোগ করে মোট উচ্চতা $24$ মিটার দেখাতে হবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $8$ মিটার, $24$ মিটার।",
        diag_scene="broken-tree",
        diag_title_en="Storm-Broken Telegraph Post Touching Ground at 30°",
        diag_caption_en=r"Standing part $BC = 8\text{ m}$, broken slant $BD = 16\text{ m}$, total height $= 8 + 16 = 24\text{ m}$.",
        diag_title_bn="ঝড়ে মচকে যাওয়া টেলিগ্রাফপোস্ট (৩০° কোণে ভূমি স্পর্শ)",
        diag_caption_bn=r"দণ্ডায়মান অংশ $BC = 8$ মিটার, ভাঙা অংশ $BD = 16$ মিটার, মোট উচ্চতা $= 8 + 16 = 24$ মিটার।",
        diag_labels={"angle1": "30°", "standing": "8 m", "broken": "16 m", "base": "8√3 m"},
        py_check="assert isclose(8*sqrt(3)*tan(radians(30)), 8.0) and isclose(8*sqrt(3)/cos(radians(30)), 16.0) and isclose(8+16, 24.0)"
    ))

    # Q6
    items.append(make_q(
        qid="ch25-ex25-q6", number="6", category="Word Problem",
        score=86, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2018", "2022"],
        en_q=r"Two houses stand opposite each other on the two sides of a street in our locality. Keeping the foot of a ladder $6\text{ m}$ away from the foot of the wall of the first house and leaning it against that wall makes an angle of $30^\circ$ with the horizontal. Keeping the foot of the ladder at the same point and leaning it against the wall of the second house makes an angle of $60^\circ$ with the horizontal. Find: (i) the length of the ladder, (ii) the distance of the foot of the ladder from the foot of the second house's wall, (iii) the width of the street, and (iv) the height on the second house where the top of the ladder touches.",
        en_given=r"Distance from 1st wall $BP = 6\text{ m}$, angle with 1st wall side $= 30^\circ$, angle with 2nd wall side $= 60^\circ$; same ladder length $L$.",
        en_formula=r"$\cos 30^\circ = \frac{6}{L}$; $PD = L\cos 60^\circ$; Street width $= BP + PD$; Height on 2nd wall $= L\sin 60^\circ$.",
        en_steps=[
            r"Let $AB$ and $CD$ be the walls of the first and second houses across the horizontal street $BD$, and let $P$ be the fixed foot of the ladder on $BD$ such that $BP = 6\text{ m}$, $\angle APB = 30^\circ$, and $\angle CPD = 60^\circ$. Let the ladder length be $AP = CP = L\text{ m}$.",
            r"**(i) Length of the ladder:** In right $\triangle ABP$, $$\cos 30^\circ = \frac{BP}{AP} \implies \frac{\sqrt{3}}{2} = \frac{6}{L} \implies L = \frac{12}{\sqrt{3}} = \frac{12\sqrt{3}}{3} = 4\sqrt{3}\text{ m}$$",
            r"**(ii) Distance of ladder's foot from second wall ($PD$):** In right $\triangle CDP$, $$\cos 60^\circ = \frac{PD}{CP} \implies \frac{1}{2} = \frac{PD}{4\sqrt{3}} \implies PD = 2\sqrt{3}\text{ m}$$",
            r"**(iii) Width of the street ($BD$):** $$BD = BP + PD = 6 + 2\sqrt{3} = 2(3 + \sqrt{3})\text{ m}$$",
            r"**(iv) Height touched on second house ($CD$):** In right $\triangle CDP$, $$\sin 60^\circ = \frac{CD}{CP} \implies \frac{\sqrt{3}}{2} = \frac{CD}{4\sqrt{3}} \implies CD = \frac{4 \times 3}{2} = 6\text{ m}$$"
        ],
        en_ans=r"(i) $4\sqrt{3}\text{ m}$; (ii) $2\sqrt{3}\text{ m}$; (iii) $2(3 + \sqrt{3})\text{ m}$; (iv) $6\text{ m}$.",
        en_consensus=r"Multi-part 5-mark favourite in Kose Dekhi 25 testing $\cos 30^\circ$, $\cos 60^\circ$, and $\sin 60^\circ$ with a shared hypotenuse $L = 4\sqrt{3}\text{ m}$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): (i) $4\sqrt{3}$ m, (ii) $2\sqrt{3}$ m, (iii) $2(3+\sqrt{3})$ m, (iv) $6$ m.",
        bn_q=r"আমাদের পাড়ায় রাস্তার দু-পাশে পরস্পর বিপরীত দিকে দুটি বাড়ি আছে। প্রথম বাড়ির দেয়ালের গোড়া থেকে $6$ মিটার দূরে একটি মই-এর গোড়া রেখে যদি মইটিকে দেয়ালে ঠেকানো যায়, তবে তা অনুভূমিক রেখার সঙ্গে $30^\circ$ কোণ উৎপন্ন করে। কিন্তু মইটিকে যদি একই জায়গায় রেখে দ্বিতীয় বাড়ির দেয়ালে লাগানো যায়, তাহলে অনুভূমিক রেখার সঙ্গে $60^\circ$ কোণ উৎপন্ন করে। (i) মইটির দৈর্ঘ্য নির্ণয় করি। (ii) দ্বিতীয় বাড়ির দেয়ালের গোড়া থেকে মইটির গোড়া কত দূরে রয়েছে হিসাব করে লিখি। (iii) রাস্তাটি কত চওড়া নির্ণয় করি। (iv) দ্বিতীয় বাড়ির কত উঁচুতে মইটির অগ্রভাগ স্পর্শ করবে নির্ণয় করি।",
        bn_given=r"প্রথম দেয়াল থেকে দূরত্ব $BP = 6$ মিটার, প্রথম ক্ষেত্রে কোণ $30^\circ$, দ্বিতীয় ক্ষেত্রে কোণ $60^\circ$; মইটির দৈর্ঘ্য $AP = CP = L$।",
        bn_formula=r"$\cos 30^\circ = \frac{6}{L}$; $PD = L\cos 60^\circ$; রাস্তার প্রস্থ $= BP + PD$; দ্বিতীয় দেয়ালের উচ্চতা $= L\sin 60^\circ$।",
        bn_steps=[
            r"ধরি, রাস্তার দুই পাশে দুটি বাড়ির দেয়াল $AB$ ও $CD$, রাস্তার প্রস্থ $BD$ এবং $BD$-এর উপর $P$ বিন্দুতে মইয়ের গোড়া স্থির আছে, যেখানে $BP = 6$ মিটার, $\angle APB = 30^\circ$, $\angle CPD = 60^\circ$ এবং মইটির দৈর্ঘ্য $AP = CP = L$ মিটার।",
            r"**(i) মইটির দৈর্ঘ্য:** সমকোণী $\triangle ABP$ থেকে পাই: $$\cos 30^\circ = \frac{BP}{AP} \implies \frac{\sqrt{3}}{2} = \frac{6}{L} \implies L = \frac{12}{\sqrt{3}} = 4\sqrt{3}$$ অর্থাৎ মইটির দৈর্ঘ্য $= 4\sqrt{3}$ মিটার।",
            r"**(ii) দ্বিতীয় বাড়ির দেয়ালের গোড়া থেকে দূরত্ব ($PD$):** সমকোণী $\triangle CDP$ থেকে পাই: $$\cos 60^\circ = \frac{PD}{CP} \implies \frac{1}{2} = \frac{PD}{4\sqrt{3}} \implies PD = 2\sqrt{3}$$ অর্থাৎ দূরত্ব $= 2\sqrt{3}$ মিটার।",
            r"**(iii) রাস্তাটির প্রস্থ ($BD$):** $$BD = BP + PD = 6 + 2\sqrt{3} = 2(3 + \sqrt{3})$$ অর্থাৎ রাস্তাটি $2(3 + \sqrt{3})$ মিটার চওড়া।",
            r"**(iv) দ্বিতীয় বাড়ির কত উঁচুতে মই স্পর্শ করবে ($CD$):** সমকোণী $\triangle CDP$ থেকে পাই: $$\sin 60^\circ = \frac{CD}{CP} \implies \frac{\sqrt{3}}{2} = \frac{CD}{4\sqrt{3}} \implies CD = \frac{4 \times 3}{2} = 6$$ অর্থাৎ দ্বিতীয় বাড়ির $6$ মিটার উঁচুতে স্পর্শ করবে।"
        ],
        bn_ans=r"(i) $4\sqrt{3}$ মিটার; (ii) $2\sqrt{3}$ মিটার; (iii) $2(3 + \sqrt{3})$ মিটার; (iv) $6$ মিটার।",
        bn_consensus=r"চার-অংশবিশিষ্ট গুরুত্বপূর্ণ ৫ নম্বরের প্রশ্ন, যেখানে একই মইয়ের দৈর্ঘ্য $4\sqrt{3}$ মিটার উভয় সমকোণী ত্রিভুজের অতিভুজ হিসেবে কাজ করে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: (i) $4\sqrt{3}$ মিটার, (ii) $2\sqrt{3}$ মিটার, (iii) $2(3+\sqrt{3})$ মিটার, (iv) $6$ মিটার।",
        diag_scene="two-towers",
        diag_title_en="Ladder Leaning Between Two Opposite Houses Across a Street",
        diag_caption_en=r"Ladder length $L = 4\sqrt{3}\text{ m}$ spans street width $6 + 2\sqrt{3} = 2(3+\sqrt{3})\text{ m}$ and reaches $6\text{ m}$ on the second wall.",
        diag_title_bn="রাস্তার দু-পাশের দুটি বাড়ির দেয়ালে মই ঠেকানো (৩০° ও ৬০°)",
        diag_caption_bn=r"মইটির দৈর্ঘ্য $4\sqrt{3}$ মিটার, রাস্তার প্রস্থ $2(3+\sqrt{3})$ মিটার এবং দ্বিতীয় বাড়ির উচ্চতা $6$ মিটার।",
        diag_labels={"height1": "Wall 1", "height2": "6 m (Wall 2)", "base": "2(3+√3) m", "angle1": "60°", "angle2": "30°"},
        py_check="L = 6/cos(radians(30)); d2 = L*cos(radians(60)); h2 = L*sin(radians(60)); assert isclose(L, 4*sqrt(3)) and isclose(d2, 2*sqrt(3)) and isclose(6+d2, 2*(3+sqrt(3))) and isclose(h2, 6.0)"
    ))

    # Q7
    items.append(make_q(
        qid="ch25-ex25-q7", number="7", category="Word Problem",
        score=91, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2018", "2023"],
        en_q=r"If the angle of elevation of the top of a chimney from a point on the same horizontal plane as its foot is $60^\circ$, and from another point $24\text{ m}$ further away on the same straight line with that point and the foot of the chimney the angle of elevation is $30^\circ$, calculate the height of the chimney (correct to three decimal places taking $\sqrt{3} \approx 1.732$).",
        en_given=r"Same-side observations: $\angle ACB = 60^\circ$, $\angle ADB = 30^\circ$, $CD = 24\text{ m}$, $\sqrt{3} \approx 1.732$.",
        en_formula=r"$BC = h\cot 60^\circ$, $BD = h\cot 30^\circ$, $BD - BC = 24$.",
        en_steps=[
            r"Let $AB = h\text{ m}$ be the vertical chimney, $C$ be the nearer point with $\angle ACB = 60^\circ$ at distance $BC = x\text{ m}$, and $D$ be the farther point with $CD = 24\text{ m}$ and $\angle ADB = 30^\circ$.",
            r"In right $\triangle ABC$: $$\tan 60^\circ = \frac{h}{x} \implies \sqrt{3} = \frac{h}{x} \implies x = \frac{h}{\sqrt{3}}$$",
            r"In right $\triangle ABD$: $$\tan 30^\circ = \frac{h}{x + 24} \implies \frac{1}{\sqrt{3}} = \frac{h}{x + 24} \implies x + 24 = h\sqrt{3}$$",
            r"Substitute $x = \frac{h}{\sqrt{3}}$: $$\frac{h}{\sqrt{3}} + 24 = h\sqrt{3} \implies h\left(\sqrt{3} - \frac{1}{\sqrt{3}}\right) = 24 \implies \frac{2h}{\sqrt{3}} = 24$$",
            r"Solve for $h$: $$h = 12\sqrt{3} \approx 12 \times 1.732 = 20.784\text{ m}$$"
        ],
        en_ans=r"Height of the chimney $= 12\sqrt{3}\text{ m} \approx 20.784\text{ m}$.",
        en_consensus=r"Must-Do two-triangle same-side classic for Q13 (5M). Remember: larger angle ($60^\circ$) is always closer to the chimney foot than $30^\circ$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $20.784$ m; Python verified $12 \times 1.732 = 20.784$.",
        bn_q=r"যদি একটি চিমনির গোড়ার সঙ্গে সমতলে অবস্থিত একটি বিন্দুর সাপেক্ষে চিমনির চূড়ার উন্নতি কোণ $60^\circ$ হয় এবং সেই বিন্দু ও চিমনির গোড়ার সঙ্গে একই সরলরেখায় অবস্থিত ওই বিন্দু থেকে আরও $24$ মিটার দূরের অপর একটি বিন্দুর সাপেক্ষে চিমনির চূড়ার উন্নতি কোণ $30^\circ$ হয়, তাহলে চিমনির উচ্চতা হিসাব করে লিখি। [$\sqrt{3}$-এর আসন্ন মান $1.732$ ধরে তিন দশমিক স্থান পর্যন্ত আসন্ন মান নির্ণয় করি]",
        bn_given=r"একই দিকে উন্নতি কোণ $\angle ACB = 60^\circ$ ও $\angle ADB = 30^\circ$, বিন্দু দুটির দূরত্ব $CD = 24$ মিটার, $\sqrt{3} \approx 1.732$।",
        bn_formula=r"$BC = h\cot 60^\circ$, $BD = h\cot 30^\circ$, $BD - BC = 24$।",
        bn_steps=[
            r"ধরি, চিমনির উচ্চতা $AB = h$ মিটার, নিকটবর্তী বিন্দু $C$-এর দূরত্ব $BC = x$ মিটার ($\angle ACB = 60^\circ$) এবং $C$ থেকে আরও $24$ মিটার দূরে অবস্থিত বিন্দু $D$ ($\angle ADB = 30^\circ$)।",
            r"সমকোণী $\triangle ABC$ থেকে পাই: $$\tan 60^\circ = \frac{h}{x} \implies \sqrt{3} = \frac{h}{x} \implies x = \frac{h}{\sqrt{3}}$$",
            r"সমকোণী $\triangle ABD$ থেকে পাই: $$\tan 30^\circ = \frac{h}{x + 24} \implies \frac{1}{\sqrt{3}} = \frac{h}{x + 24} \implies x + 24 = h\sqrt{3}$$",
            r"$x = \frac{h}{\sqrt{3}}$ বসিয়ে পাই: $$\frac{h}{\sqrt{3}} + 24 = h\sqrt{3} \implies h\left(\sqrt{3} - \frac{1}{\sqrt{3}}\right) = 24 \implies \frac{2h}{\sqrt{3}} = 24$$",
            r"অতএব, $h = 12\sqrt{3} \approx 12 \times 1.732 = 20.784$ মিটার।"
        ],
        bn_ans=r"চিমনিটির উচ্চতা $= 20.784$ মিটার (প্রায়)।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৩-এর অবশ্যপাঠ্য দ্বি-ত্রিভুজ সমস্যা। বড় কোণ ($60^\circ$) সর্বদা চিমনির গোড়ার কাছে এবং ছোট কোণ ($30^\circ$) দূরে থাকে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $20.784$ মিটার।",
        diag_scene="two-points-same-side",
        diag_title_en="Chimney Observed from Two Points 24 m Apart (60° and 30°)",
        diag_caption_en=r"$BD - BC = 24\text{ m} \implies h(\cot 30^\circ - \cot 60^\circ) = 24 \implies h = 12\sqrt{3} \approx 20.784\text{ m}$.",
        diag_title_bn="২৪ মিটার ব্যবধানে দুটি বিন্দু থেকে চিমনির উন্নতি কোণ (৬০° ও ৩০°)",
        diag_caption_bn=r"$CD = 24$ মিটার হওয়ায় $h(\cot 30^\circ - \cot 60^\circ) = 24 \implies h = 12\sqrt{3} \approx 20.784$ মিটার।",
        diag_labels={"topLabel": "A", "footLabel": "B", "p1Label": "C", "p2Label": "D", "angle2": "60°", "angle1": "30°", "height": "12√3 m", "base1": "x", "distBetween": "24 m"},
        py_check="h = 24 / (1/tan(radians(30)) - 1/tan(radians(60))); assert isclose(h, 12*sqrt(3)) and isclose(12*1.732, 20.784)"
    ))

    # Q8
    items.append(make_q(
        qid="ch25-ex25-q8", number="8", category="Word Problem",
        score=95, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2018", "2020", "2024"],
        en_q=r"When the angle of elevation of the Sun increases from $45^\circ$ to $60^\circ$, the length of the shadow of a vertical post decreases by $3\text{ m}$. Find the height of the post (correct to three decimal places taking $\sqrt{3} = 1.732$).",
        en_given=r"Elevations $\angle ADB = 45^\circ$ and $\angle ACB = 60^\circ$, shadow reduction $CD = 3\text{ m}$, $\sqrt{3} = 1.732$.",
        en_formula=r"$BD = h\cot 45^\circ = h$; $BC = h\cot 60^\circ = \frac{h}{\sqrt{3}}$; $BD - BC = 3$.",
        en_steps=[
            r"Let $AB = h\text{ m}$ be the vertical post, $BD$ its shadow when the Sun's altitude is $45^\circ$, and $BC$ its shorter shadow when the altitude increases to $60^\circ$, so $CD = BD - BC = 3\text{ m}$.",
            r"In right $\triangle ABD$: $$\tan 45^\circ = \frac{h}{BD} \implies 1 = \frac{h}{BD} \implies BD = h$$",
            r"In right $\triangle ABC$: $$\tan 60^\circ = \frac{h}{BC} \implies \sqrt{3} = \frac{h}{BC} \implies BC = \frac{h}{\sqrt{3}}$$",
            r"Use $BD - BC = 3$: $$h - \frac{h}{\sqrt{3}} = 3 \implies h\left(\frac{\sqrt{3} - 1}{\sqrt{3}}\right) = 3 \implies h = \frac{3\sqrt{3}}{\sqrt{3} - 1}$$",
            r"Rationalize the denominator by multiplying top and bottom by $(\sqrt{3} + 1)$: $$h = \frac{3\sqrt{3}(\sqrt{3} + 1)}{3 - 1} = \frac{9 + 3\sqrt{3}}{2}$$",
            r"Substitute $\sqrt{3} = 1.732$: $$h = \frac{9 + 3 \times 1.732}{2} = \frac{9 + 5.196}{2} = \frac{14.196}{2} = 7.098\text{ m}$$"
        ],
        en_ans=r"Height of the post $= 7.098\text{ m}$ (approx.).",
        en_consensus=r"Top-frequency Madhyamik Q13 classic! Rationalizing $\frac{3\sqrt{3}}{\sqrt{3}-1} = \frac{9+3\sqrt{3}}{2}$ BEFORE substituting $\sqrt{3} = 1.732$ avoids ugly decimal long division.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $7.098$ m; Python verified $(9 + 3\times 1.732)/2 = 7.098$.",
        bn_q=r"সূর্যের উন্নতি কোণ $45^\circ$ থেকে বৃদ্ধি পেয়ে $60^\circ$ হলে, একটি খুঁটির ছায়ার দৈর্ঘ্য $3$ মিটার কমে যায়। খুঁটিটির উচ্চতা নির্ণয় করি। [$\sqrt{3} = 1.732$ ধরে তিন দশমিক স্থান পর্যন্ত আসন্ন মান নির্ণয় করি]",
        bn_given=r"সূর্যের উন্নতি কোণ $\angle ADB = 45^\circ$ থেকে বেড়ে $\angle ACB = 60^\circ$, ছায়ার হ্রাস $CD = 3$ মিটার, $\sqrt{3} = 1.732$।",
        bn_formula=r"$BD = h\cot 45^\circ = h$; $BC = h\cot 60^\circ = \frac{h}{\sqrt{3}}$; $BD - BC = 3$।",
        bn_steps=[
            r"ধরি, খুঁটির উচ্চতা $AB = h$ মিটার। সূর্যের উন্নতি কোণ $45^\circ$ হলে ছায়ার দৈর্ঘ্য $BD$ এবং $60^\circ$ হলে ছায়ার দৈর্ঘ্য $BC$, যেখানে $CD = BD - BC = 3$ মিটার।",
            r"সমকোণী $\triangle ABD$ থেকে পাই: $$\tan 45^\circ = \frac{h}{BD} \implies 1 = \frac{h}{BD} \implies BD = h$$",
            r"সমকোণী $\triangle ABC$ থেকে পাই: $$\tan 60^\circ = \frac{h}{BC} \implies \sqrt{3} = \frac{h}{BC} \implies BC = \frac{h}{\sqrt{3}}$$",
            r"শর্তানুসারে $BD - BC = 3$: $$h - \frac{h}{\sqrt{3}} = 3 \implies h\left(\frac{\sqrt{3} - 1}{\sqrt{3}}\right) = 3 \implies h = \frac{3\sqrt{3}}{\sqrt{3} - 1}$$",
            r"হরের করণী নিরসন করে পাই: $$h = \frac{3\sqrt{3}(\sqrt{3} + 1)}{(\sqrt{3})^2 - 1^2} = \frac{9 + 3\sqrt{3}}{2}$$",
            r"$\sqrt{3} = 1.732$ বসিয়ে পাই: $$h = \frac{9 + 3 \times 1.732}{2} = \frac{9 + 5.196}{2} = \frac{14.196}{2} = 7.098$$ অর্থাৎ খুঁটিটির উচ্চতা $= 7.098$ মিটার।"
        ],
        bn_ans=r"খুঁটিটির উচ্চতা $= 7.098$ মিটার (প্রায়)।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৩-এর সর্বোচ্চ গুরুত্বপূর্ণ অঙ্ক! $\sqrt{3} = 1.732$ বসানোর আগে অবশ্যই হরের করণী নিরসন করে $\frac{9+3\sqrt{3}}{2}$ আকারে আনবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $7.098$ মিটার।",
        diag_scene="two-points-same-side",
        diag_title_en="Post Shadow Shortening by 3 m as Sun Rises from 45° to 60°",
        diag_caption_en=r"As elevation rises $45^\circ \to 60^\circ$, shadow drops by $CD = 3\text{ m} \implies h = \frac{9+3\sqrt{3}}{2} = 7.098\text{ m}$.",
        diag_title_bn="সূর্যের উন্নতি কোণ ৪৫° থেকে ৬০° হওয়ায় খুঁটির ছায়া ৩ মিটার হ্রাস",
        diag_caption_bn=r"ছায়ার হ্রাস $CD = 3$ মিটার হওয়ায় $h = \frac{9+3\sqrt{3}}{2} = 7.098$ মিটার।",
        diag_labels={"topLabel": "A", "footLabel": "B", "p1Label": "C", "p2Label": "D", "angle2": "60°", "angle1": "45°", "height": "7.098 m", "base1": "h/√3", "distBetween": "3 m"},
        py_check="h = 3 / (1/tan(radians(45)) - 1/tan(radians(60))); assert isclose(h, (9+3*sqrt(3))/2) and isclose((9+3*1.732)/2, 7.098)"
    ))

    # Q9
    items.append(make_q(
        qid="ch25-ex25-q9", number="9", category="Word Problem",
        score=70, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2017"],
        en_q=r"From the roof of a $9\sqrt{3}\text{ m}$ high three-storey house, the angle of elevation of the top of a factory chimney situated $30\text{ m}$ away is $30^\circ$. Calculate the height of the chimney.",
        en_given=r"House height $AB = 9\sqrt{3}\text{ m}$, horizontal distance $BD = 30\text{ m}$, elevation from roof $\angle CAE = 30^\circ$.",
        en_formula=r"Extra height $CE = AE\tan 30^\circ$; total chimney height $CD = CE + AB$.",
        en_steps=[
            r"Let $AB = 9\sqrt{3}\text{ m}$ be the three-storey house and $CD$ be the factory chimney at horizontal distance $BD = 30\text{ m}$. Draw horizontal line $AE \perp CD$, so $AE = BD = 30\text{ m}$ and $ED = AB = 9\sqrt{3}\text{ m}$.",
            r"In right $\triangle AEC$ ($\angle CAE = 30^\circ$): $$\tan 30^\circ = \frac{CE}{AE} \implies \frac{1}{\sqrt{3}} = \frac{CE}{30}$$",
            r"Solve for $CE$ and rationalize: $$CE = \frac{30}{\sqrt{3}} = \frac{30\sqrt{3}}{3} = 10\sqrt{3}\text{ m}$$",
            r"Add the lower part $ED = 9\sqrt{3}\text{ m}$ to obtain the full height of the chimney: $$CD = CE + ED = 10\sqrt{3} + 9\sqrt{3} = 19\sqrt{3}\text{ m}$$"
        ],
        en_ans=r"Height of the chimney $= 19\sqrt{3}\text{ m}$.",
        en_consensus=r"Clean two-structure elevation problem emphasizing the horizontal auxiliary line from the roof; remember to add the house height $9\sqrt{3}\text{ m}$ at the end.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $19\sqrt{3}$ m; Python verified $9\sqrt{3} + 30\tan 30^\circ = 19\sqrt{3}$.",
        bn_q=r"$9\sqrt{3}$ মিটার উঁচু তিনতলা বাড়ির ছাদ থেকে দেখলে $30$ মিটার দূরে অবস্থিত একটি কারখানার চিমনির উন্নতি কোণ $30^\circ$ হয়। চিমনির উচ্চতা হিসাব করে লিখি।",
        bn_given=r"বাড়ির উচ্চতা $AB = 9\sqrt{3}$ মিটার, অনুভূমিক দূরত্ব $BD = 30$ মিটার, উন্নতি কোণ $\angle CAE = 30^\circ$।",
        bn_formula=r"ছাদের উপরের উচ্চতা $CE = AE\tan 30^\circ$; চিমনির মোট উচ্চতা $CD = CE + AB$।",
        bn_steps=[
            r"ধরি, তিনতলা বাড়ির উচ্চতা $AB = 9\sqrt{3}$ মিটার এবং $BD = 30$ মিটার দূরে অবস্থিত কারখানার চিমনি $CD$। ছাদ $A$ থেকে $AE \perp CD$ অনুভূমিক রেখা টানি, ফলে $AE = BD = 30$ মিটার এবং $ED = AB = 9\sqrt{3}$ মিটার।",
            r"সমকোণী $\triangle AEC$-এ ($\angle CAE = 30^\circ$): $$\tan 30^\circ = \frac{CE}{AE} \implies \frac{1}{\sqrt{3}} = \frac{CE}{30}$$",
            r"হরের করণী নিরসন করে পাই: $$CE = \frac{30}{\sqrt{3}} = \frac{30\sqrt{3}}{3} = 10\sqrt{3}$$ অর্থাৎ $CE = 10\sqrt{3}$ মিটার।",
            r"অতএব চিমনিটির সম্পূর্ণ উচ্চতা: $$CD = CE + ED = 10\sqrt{3} + 9\sqrt{3} = 19\sqrt{3}$$ অর্থাৎ চিমনির উচ্চতা $= 19\sqrt{3}$ মিটার।"
        ],
        bn_ans=r"চিমনিটির উচ্চতা $= 19\sqrt{3}$ মিটার।",
        bn_consensus=r"বাড়ির ছাদ থেকে অনুভূমিক সহায়ক রেখা টানার পরিচ্ছন্ন অঙ্ক; শেষে বাড়ির উচ্চতা $9\sqrt{3}$ মিটার যোগ করতে ভুলবে না।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $19\sqrt{3}$ মিটার।",
        diag_scene="two-towers",
        diag_title_en="Three-Storey House (9√3 m) Viewing Chimney 30 m Away at 30°",
        diag_caption_en=r"Extra height above roof $CE = 30\tan 30^\circ = 10\sqrt{3}\text{ m}$; total chimney height $= 9\sqrt{3} + 10\sqrt{3} = 19\sqrt{3}\text{ m}$.",
        diag_title_bn="৯√৩ মিটার বাড়ি থেকে ৩০ মিটার দূরের চিমনি দর্শন (৩০° উন্নতি কোণ)",
        diag_caption_bn=r"ছাদের উপরের অংশ $CE = 10\sqrt{3}$ মিটার, মোট উচ্চতা $= 9\sqrt{3} + 10\sqrt{3} = 19\sqrt{3}$ মিটার।",
        diag_labels={"height1": "9√3 m", "height2": "19√3 m", "base": "30 m", "angle1": "30°"},
        py_check="assert isclose(9*sqrt(3) + 30*tan(radians(30)), 19*sqrt(3))"
    ))

    # Q10
    items.append(make_q(
        qid="ch25-ex25-q10", number="10", category="Word Problem",
        score=93, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2017", "2019", "2023"],
        en_q=r"From a lighthouse, the angles of depression of the bases of the masts of two ships lying in the same straight line with the lighthouse are $60^\circ$ and $30^\circ$ respectively. If the mast of the nearer ship is $150\text{ m}$ away from the lighthouse, calculate how far the mast of the farther ship is from the lighthouse and find the height of the lighthouse.",
        en_given=r"Angles of depression $60^\circ$ (nearer ship $C$) and $30^\circ$ (farther ship $D$); $BC = 150\text{ m}$.",
        en_formula=r"Alternate interior angles give $\angle ACB = 60^\circ, \angle ADB = 30^\circ$; $AB = BC\tan 60^\circ$; $BD = AB\cot 30^\circ$.",
        en_steps=[
            r"Let $AB = h\text{ m}$ be the vertical lighthouse and $C, D$ be the bases of the masts of the nearer and farther ships respectively along a straight line with foot $B$. By alternate interior angles with the top horizontal eye-level line, $\angle ACB = 60^\circ$ and $\angle ADB = 30^\circ$.",
            r"In right $\triangle ABC$ with $BC = 150\text{ m}$: $$\tan 60^\circ = \frac{AB}{BC} \implies \sqrt{3} = \frac{h}{150} \implies h = 150\sqrt{3}\text{ m}$$",
            r"In right $\triangle ABD$ (note that the distance $BD$ from the lighthouse depends only on $h$ and $30^\circ$, whether $C$ and $D$ are on the same side or opposite sides): $$\tan 30^\circ = \frac{AB}{BD} \implies \frac{1}{\sqrt{3}} = \frac{150\sqrt{3}}{BD}$$",
            r"Solve for $BD$: $$BD = 150\sqrt{3} \times \sqrt{3} = 150 \times 3 = 450\text{ m}$$"
        ],
        en_ans=r"Distance of the farther ship's mast from the lighthouse $= 450\text{ m}$; height of the lighthouse $= 150\sqrt{3}\text{ m}$.",
        en_consensus=r"Must-Do WBBSE Kose Dekhi 25 Q10 classic! Read carefully: it asks the distance of the FARTHER ship from the LIGHTHOUSE ($BD = 450\text{ m}$), not the distance between the two ships.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $450$ m, $150\sqrt{3}$ m; Python verified $150\tan 60^\circ = 150\sqrt{3}$ and $150\sqrt{3}\cot 30^\circ = 450$.",
        bn_q=r"একটি লাইট হাউস থেকে তার সঙ্গে একই সরলরেখায় অবস্থিত দুটি জাহাজের মাস্তুলের গোড়ার অবনতি কোণ যদি যথাক্রমে $60^\circ$ ও $30^\circ$ হয় এবং কাছের জাহাজের মাস্তুল যদি লাইট হাউস থেকে $150$ মিটার দূরত্বে থাকে, তাহলে দূরের জাহাজের মাস্তুল লাইট হাউস থেকে কত দূরত্বে রয়েছে এবং লাইট হাউসটির উচ্চতা হিসাব করে লিখি।",
        bn_given=r"নিকটবর্তী ও দূরবর্তী জাহাজের অবনতি কোণ যথাক্রমে $60^\circ$ ও $30^\circ$; কাছের জাহাজের দূরত্ব $BC = 150$ মিটার।",
        bn_formula=r"একান্তর কোণ অনুসারে $\angle ACB = 60^\circ, \angle ADB = 30^\circ$; $AB = BC\tan 60^\circ$; $BD = AB\cot 30^\circ$।",
        bn_steps=[
            r"ধরি, লাইট হাউসের উচ্চতা $AB = h$ মিটার এবং এর গোড়া $B$-এর সাথে একই সরলরেখায় কাছের ও দূরের জাহাজের মাস্তুলের গোড়া যথাক্রমে $C$ ও $D$। শীর্ষবিন্দু $A$-এ অঙ্কিত অনুভূমিক রেখার সাথে একান্তর কোণ সমান হওয়ায় $\angle ACB = 60^\circ$ এবং $\angle ADB = 30^\circ$।",
            r"সমকোণী $\triangle ABC$-এ $BC = 150$ মিটার: $$\tan 60^\circ = \frac{AB}{BC} \implies \sqrt{3} = \frac{h}{150} \implies h = 150\sqrt{3}$$ অর্থাৎ লাইট হাউসটির উচ্চতা $= 150\sqrt{3}$ মিটার।",
            r"সমকোণী $\triangle ABD$ থেকে পাই: $$\tan 30^\circ = \frac{AB}{BD} \implies \frac{1}{\sqrt{3}} = \frac{150\sqrt{3}}{BD}$$",
            r"অতএব, $BD = 150\sqrt{3} \times \sqrt{3} = 150 \times 3 = 450$ মিটার।"
        ],
        bn_ans=r"দূরের জাহাজের মাস্তুল লাইট হাউস থেকে $450$ মিটার দূরত্বে রয়েছে এবং লাইট হাউসটির উচ্চতা $150\sqrt{3}$ মিটার।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৩-এর অবশ্যপাঠ্য অঙ্ক! প্রশ্নটি মনোযোগ দিয়ে পড়বে: এখানে লাইট হাউস থেকে দূরের জাহাজের দূরত্ব ($450$ মিটার) চাওয়া হয়েছে, জাহাজ দুটির মধ্যবর্তী দূরত্ব নয়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $450$ মিটার, $150\sqrt{3}$ মিটার।",
        diag_scene="depression-two-objects",
        diag_title_en="Lighthouse Observing Two Ships at 60° and 30° Depression",
        diag_caption_en=r"Nearer ship $BC = 150\text{ m} \implies h = 150\sqrt{3}\text{ m}$; farther ship distance from lighthouse $BD = 450\text{ m}$.",
        diag_title_bn="লাইট হাউস থেকে দুটি জাহাজের অবনতি কোণ (৬০° ও ৩০°)",
        diag_caption_bn=r"কাছের জাহাজ $BC = 150$ মিটার $\implies h = 150\sqrt{3}$ মিটার; দূরের জাহাজের দূরত্ব $BD = 450$ মিটার।",
        diag_labels={"topLabel": "A", "footLabel": "B", "p1Label": "C", "p2Label": "D", "angle2": "60°", "angle1": "30°", "height": "150√3 m", "base1": "150 m", "distBetween": "CD = 300 m (BD=450 m)"},
        py_check="h = 150 * tan(radians(60)); d2 = h / tan(radians(30)); assert isclose(h, 150*sqrt(3)) and isclose(d2, 450.0)"
    ))

    # Q11
    items.append(make_q(
        qid="ch25-ex25-q11", number="11", category="Word Problem",
        score=97, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2017", "2019", "2022", "2024"],
        en_q=r"From a point on the roof of a five-storey house, the angle of elevation of the top of a monument and the angle of depression of its foot are $60^\circ$ and $30^\circ$ respectively. If the height of the house is $16\text{ m}$, calculate the height of the monument and the distance of the house from the monument.",
        en_given=r"House height $AB = 16\text{ m}$, elevation to monument top $\angle CAE = 60^\circ$, depression to monument foot $\angle EAD = 30^\circ$.",
        en_formula=r"Horizontal distance $d = AB\cot 30^\circ$; upper part $CE = d\tan 60^\circ$; total height $CD = CE + AB$.",
        en_steps=[
            r"Let $AB = 16\text{ m}$ be the five-storey house and $CD = H\text{ m}$ be the monument at horizontal distance $BD = d\text{ m}$. Draw horizontal line $AE \perp CD$, so $AE = BD = d$ and $ED = AB = 16\text{ m}$.",
            r"In right $\triangle AED$ (using angle of depression $\angle EAD = 30^\circ$): $$\tan 30^\circ = \frac{ED}{AE} \implies \frac{1}{\sqrt{3}} = \frac{16}{d} \implies d = 16\sqrt{3}\text{ m}$$",
            r"In right $\triangle AEC$ (using angle of elevation $\angle CAE = 60^\circ$): $$\tan 60^\circ = \frac{CE}{AE} \implies \sqrt{3} = \frac{CE}{16\sqrt{3}} \implies CE = 16\sqrt{3} \times \sqrt{3} = 48\text{ m}$$",
            r"Total height of the monument: $$H = CE + ED = 48 + 16 = 64\text{ m}$$"
        ],
        en_ans=r"Height of the monument $= 64\text{ m}$; distance of the house from the monument $= 16\sqrt{3}\text{ m}$.",
        en_consensus=r"Absolute #1 Madhyamik Q13 Board Classic! Trap: students stop at $CE = 48\text{ m}$ and forget to add the house height $16\text{ m}$ to get $64\text{ m}$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $64$ m, $16\sqrt{3}$ m; Python verified $d = 16\sqrt{3}$ and $H = 64$.",
        bn_q=r"একটি পাঁচতলা বাড়ির ছাদের কোনো বিন্দু থেকে দেখলে মনুমেন্টের চূড়ার উন্নতি কোণ ও গোড়ার অবনতি কোণ যথাক্রমে $60^\circ$ ও $30^\circ$; বাড়িটির উচ্চতা $16$ মিটার হলে, মনুমেন্টের উচ্চতা এবং বাড়িটি মনুমেন্ট থেকে কত দূরে অবস্থিত হিসাব করে লিখি।",
        bn_given=r"বাড়ির উচ্চতা $AB = 16$ মিটার, মনুমেন্টের চূড়ার উন্নতি কোণ $\angle CAE = 60^\circ$, গোড়ার অবনতি কোণ $\angle EAD = 30^\circ$।",
        bn_formula=r"অনুভূমিক দূরত্ব $d = AB\cot 30^\circ$; উপরের অংশ $CE = d\tan 60^\circ$; মোট উচ্চতা $CD = CE + AB$।",
        bn_steps=[
            r"ধরি, পাঁচতলা বাড়ি $AB = 16$ মিটার এবং মনুমেন্ট $CD = H$ মিটার, যাদের মধ্যবর্তী দূরত্ব $BD = d$ মিটার। ছাদ $A$ থেকে $AE \perp CD$ অনুভূমিক রেখা টানি, ফলে $AE = BD = d$ এবং $ED = AB = 16$ মিটার।",
            r"সমকোণী $\triangle AED$-এ (অবনতি কোণ $\angle EAD = 30^\circ$): $$\tan 30^\circ = \frac{ED}{AE} \implies \frac{1}{\sqrt{3}} = \frac{16}{d} \implies d = 16\sqrt{3}$$ অর্থাৎ বাড়িটি মনুমেন্ট থেকে $16\sqrt{3}$ মিটার দূরে অবস্থিত।",
            r"সমকোণী $\triangle AEC$-এ (উন্নতি কোণ $\angle CAE = 60^\circ$): $$\tan 60^\circ = \frac{CE}{AE} \implies \sqrt{3} = \frac{CE}{16\sqrt{3}} \implies CE = 16\sqrt{3} \times \sqrt{3} = 48$$",
            r"সুতরাং মনুমেন্টের সম্পূর্ণ উচ্চতা: $$H = CE + ED = 48 + 16 = 64$$ অর্থাৎ মনুমেন্টের উচ্চতা $= 64$ মিটার।"
        ],
        bn_ans=r"মনুমেন্টের উচ্চতা $= 64$ মিটার এবং বাড়িটি মনুমেন্ট থেকে $16\sqrt{3}$ মিটার দূরে অবস্থিত।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৩ (৫ নম্বর)-এর এক নম্বর অবশ্যপাঠ্য বোর্ড ক্লাসিক! $CE = 48$ মিটার বের করার পর বাড়ির উচ্চতা $16$ মিটার যোগ করে $64$ মিটার নির্ণয় করতে ভুলবে না।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $64$ মিটার, $16\sqrt{3}$ মিটার।",
        diag_scene="two-towers",
        diag_title_en="Five-Storey House (16 m) Observing Monument (60° Elev, 30° Depr)",
        diag_caption_en=r"Depression $30^\circ$ gives $d = 16\sqrt{3}\text{ m}$; elevation $60^\circ$ gives $CE = 48\text{ m}$, so total height $H = 64\text{ m}$.",
        diag_title_bn="১৬ মিটার পাঁচতলা বাড়ি থেকে মনুমেন্ট দর্শন (৬০° উন্নতি, ৩০° অবনতি)",
        diag_caption_bn=r"$30^\circ$ অবনতি থেকে দূরত্ব $16\sqrt{3}$ মিটার এবং $60^\circ$ উন্নতি থেকে $CE = 48$ মিটার; মোট উচ্চতা $64$ মিটার।",
        diag_labels={"height1": "16 m", "height2": "64 m", "base": "16√3 m", "angle1": "60°", "angle2": "30°"},
        py_check="d = 16 / tan(radians(30)); H = 16 + d * tan(radians(60)); assert isclose(d, 16*sqrt(3)) and isclose(H, 64.0)"
    ))

    # Q12
    items.append(make_q(
        qid="ch25-ex25-q12", number="12", category="Word Problem",
        score=64, marks=5, board_slot="Q13 (5M Heights)", pyqs=[],
        en_q=r"I am flying a kite with a $250\text{ m}$ long string. Calculate how high the kite is above me in each case when the string makes an angle of $60^\circ$ with the horizontal and when it makes an angle of $45^\circ$ with the horizontal. Determine in which of these two cases the kite is at a greater height.",
        en_given=r"String length (hypotenuse) $L = 250\text{ m}$; Case 1: $\theta_1 = 60^\circ$; Case 2: $\theta_2 = 45^\circ$.",
        en_formula=r"Height $= L\sin\theta$; compare $\sqrt{3} > \sqrt{2}$.",
        en_steps=[
            r"**Case 1 (Angle of elevation $= 60^\circ$):** Let vertical height be $h_1$. Using $\sin 60^\circ = \frac{h_1}{250}$: $$h_1 = 250 \times \frac{\sqrt{3}}{2} = 125\sqrt{3}\text{ m}$$",
            r"**Case 2 (Angle of elevation $= 45^\circ$):** Let vertical height be $h_2$. Using $\sin 45^\circ = \frac{h_2}{250}$: $$h_2 = 250 \times \frac{1}{\sqrt{2}} = \frac{250\sqrt{2}}{2} = 125\sqrt{2}\text{ m}$$",
            r"**Comparison:** Since $3 > 2$, we have $\sqrt{3} > \sqrt{2}$, and therefore $125\sqrt{3} > 125\sqrt{2}$.",
            r"Hence, the kite is at a greater height in the **first case** (when the angle is $60^\circ$)."
        ],
        en_ans=r"$125\sqrt{3}\text{ m}$ (at $60^\circ$), $125\sqrt{2}\text{ m}$ (at $45^\circ$); higher in the **first case**.",
        en_consensus=r"Clean comparison problem reinforcing $\sin 60^\circ = \frac{\sqrt{3}}{2}$ vs. $\sin 45^\circ = \frac{1}{\sqrt{2}}$ and rationalizing $\frac{250}{\sqrt{2}} = 125\sqrt{2}$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $125\sqrt{3}$ m, $125\sqrt{2}$ m, first case (প্রথম ক্ষেত্রে).",
        bn_q=r"$250$ মিটার লম্বা সুতো দিয়ে একটি ঘুড়ি ওড়াচ্ছি। সুতোটি যখন অনুভূমিক রেখার সঙ্গে $60^\circ$ কোণ করে থাকে এবং সুতোটি যখন অনুভূমিক রেখার সঙ্গে $45^\circ$ কোণ করে তখন প্রতিক্ষেত্রে ঘুড়িটি আমার থেকে কত উপরে থাকবে হিসাব করে লিখি। এদের মধ্যে কোন ক্ষেত্রে ঘুড়িটি বেশি উঁচুতে থাকবে নির্ণয় করি।",
        bn_given=r"সুতোর দৈর্ঘ্য (অতিভুজ) $L = 250$ মিটার; প্রথম ক্ষেত্র: $\theta_1 = 60^\circ$; দ্বিতীয় ক্ষেত্র: $\theta_2 = 45^\circ$।",
        bn_formula=r"উচ্চতা $= L\sin\theta$; এবং $\sqrt{3} > \sqrt{2}$ তুলনা।",
        bn_steps=[
            r"**প্রথম ক্ষেত্রে (উন্নতি কোণ $60^\circ$):** ধরি ঘুড়ির উচ্চতা $h_1$ মিটার। $$\sin 60^\circ = \frac{h_1}{250} \implies h_1 = 250 \times \frac{\sqrt{3}}{2} = 125\sqrt{3}$$ অর্থাৎ উচ্চতা $= 125\sqrt{3}$ মিটার।",
            r"**দ্বিতীয় ক্ষেত্রে (উন্নতি কোণ $45^\circ$):** ধরি ঘুড়ির উচ্চতা $h_2$ মিটার। $$\sin 45^\circ = \frac{h_2}{250} \implies h_2 = \frac{250}{\sqrt{2}} = \frac{250\sqrt{2}}{2} = 125\sqrt{2}$$ অর্থাৎ উচ্চতা $= 125\sqrt{2}$ মিটার।",
            r"**তুলনা:** যেহেতু $\sqrt{3} > \sqrt{2}$, তাই $125\sqrt{3} > 125\sqrt{2}$।",
            r"অতএব, **প্রথম ক্ষেত্রে** ($60^\circ$ কোণে) ঘুড়িটি বেশি উঁচুতে থাকবে।"
        ],
        bn_ans=r"$125\sqrt{3}$ মিটার, $125\sqrt{2}$ মিটার; **প্রথম ক্ষেত্রে** ঘুড়িটি বেশি উঁচুতে থাকবে।",
        bn_consensus=r"একই অতিভুজ $250$ মিটারের জন্য $60^\circ$ ও $45^\circ$-এ উচ্চতার তুলনা; $\frac{250}{\sqrt{2}} = 125\sqrt{2}$ করণী নিরসন করে দেখাতে হবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $125\sqrt{3}$ মিটার, $125\sqrt{2}$ মিটার, প্রথম ক্ষেত্রে।",
        diag_scene="single-tower",
        diag_title_en="250 m Kite String at 60° vs. 45° Elevation",
        diag_caption_en=r"With hypotenuse $250\text{ m}$: $h_1 = 250\sin 60^\circ = 125\sqrt{3}\text{ m} > h_2 = 250\sin 45^\circ = 125\sqrt{2}\text{ m}$.",
        diag_title_bn="২৫০ মিটার সুতোয় ঘুড়ির উচ্চতা (৬০° বনাম ৪৫°)",
        diag_caption_bn=r"অতিভুজ $250$ মিটারের জন্য $h_1 = 125\sqrt{3}$ মিটার $> h_2 = 125\sqrt{2}$ মিটার (প্রথম ক্ষেত্রে বেশি উঁচু)।",
        diag_labels={"topLabel": "A (Kite)", "footLabel": "B", "p1Label": "C", "angle1": "60° / 45°", "height": "125√3 vs 125√2 m", "base": "Ground", "hypotenuse": "250 m"},
        py_check="h1 = 250*sin(radians(60)); h2 = 250*sin(radians(45)); assert isclose(h1, 125*sqrt(3)) and isclose(h2, 125*sqrt(2)) and h1 > h2"
    ))

    # Q13
    items.append(make_q(
        qid="ch25-ex25-q13", number="13", category="Word Problem",
        score=87, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2019", "2024"],
        en_q=r"A passenger in an aeroplane sees Howrah Station on one side and Shaheed Minar directly on the opposite side at angles of depression $60^\circ$ and $30^\circ$ respectively at a certain instant. If the aeroplane is at a height of $545\sqrt{3}\text{ m}$ at that moment, find the distance between Howrah Station and Shaheed Minar.",
        en_given=r"Aeroplane height $AB = 545\sqrt{3}\text{ m}$; opposite-side angles of depression $60^\circ$ and $30^\circ$.",
        en_formula=r"Opposite sides: $CD = BC + BD = h(\cot 60^\circ + \cot 30^\circ)$.",
        en_steps=[
            r"Let the aeroplane be at $A$ vertically above point $B$ on the ground at height $AB = 545\sqrt{3}\text{ m}$. Let Howrah Station be at $C$ and Shaheed Minar at $D$ on **opposite sides** of $B$. By alternate interior angles, $\angle ACB = 60^\circ$ and $\angle ADB = 30^\circ$.",
            r"In right $\triangle ABC$: $$\tan 60^\circ = \frac{AB}{BC} \implies \sqrt{3} = \frac{545\sqrt{3}}{BC} \implies BC = 545\text{ m}$$",
            r"In right $\triangle ABD$: $$\tan 30^\circ = \frac{AB}{BD} \implies \frac{1}{\sqrt{3}} = \frac{545\sqrt{3}}{BD} \implies BD = 545\sqrt{3} \times \sqrt{3} = 545 \times 3 = 1635\text{ m}$$",
            r"Since the two landmarks lie on **opposite sides** of the aeroplane, add the two distances: $$CD = BC + BD = 545 + 1635 = 2180\text{ m}$$"
        ],
        en_ans=r"Distance between Howrah Station and Shaheed Minar $= 2180\text{ m}$.",
        en_consensus=r"Iconic Kolkata-themed Must-Do WBBSE Q13 classic (opposite sides = ADD bases)! Note how $\sqrt{3}$ cancels cleanly in both triangles.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $2180$ m; Python verified $545 + 1635 = 2180$.",
        bn_q=r"উড়ো জাহাজের একজন যাত্রী কোনো এক সময় তাঁর এক পাশে হাওড়া স্টেশনটি এবং ঠিক বিপরীত পাশে শহিদ মিনারটি যথাক্রমে $60^\circ$ ও $30^\circ$ অবনতি কোণে দেখতে পান। ওই সময়ে উড়োজাহাজটি যদি $545\sqrt{3}$ মিটার উঁচুতে থাকে, তাহলে হাওড়া স্টেশন ও শহিদ মিনারের দূরত্ব নির্ণয় করি।",
        bn_given=r"উড়োজাহাজের উচ্চতা $AB = 545\sqrt{3}$ মিটার; বিপরীত পাশে অবনতি কোণ যথাক্রমে $60^\circ$ ও $30^\circ$।",
        bn_formula=r"বিপরীত পাশে অবস্থান: $CD = BC + BD = h(\cot 60^\circ + \cot 30^\circ)$।",
        bn_steps=[
            r"ধরি, উড়োজাহাজের অবস্থান $A$, ভূমির উপর লম্বপাদবিন্দু $B$ ($AB = 545\sqrt{3}$ মিটার), এবং $B$-এর **বিপরীত পাশে** হাওড়া স্টেশন $C$ ও শহিদ মিনার $D$ অবস্থিত। অনুভূমিক রেখার সাথে একান্তর কোণ সমান হওয়ায় $\angle ACB = 60^\circ$ এবং $\angle ADB = 30^\circ$।",
            r"সমকোণী $\triangle ABC$ থেকে পাই: $$\tan 60^\circ = \frac{AB}{BC} \implies \sqrt{3} = \frac{545\sqrt{3}}{BC} \implies BC = 545$$ অর্থাৎ $BC = 545$ মিটার।",
            r"সমকোণী $\triangle ABD$ থেকে পাই: $$\tan 30^\circ = \frac{AB}{BD} \implies \frac{1}{\sqrt{3}} = \frac{545\sqrt{3}}{BD} \implies BD = 545 \times 3 = 1635$$ অর্থাৎ $BD = 1635$ মিটার।",
            r"যেহেতু স্থান দুটি উড়োজাহাজের বিপরীত পাশে অবস্থিত, তাই দূরত্ব দুটি যোগ করে পাই: $$CD = BC + BD = 545 + 1635 = 2180$$ অর্থাৎ হাওড়া স্টেশন ও শহিদ মিনারের দূরত্ব $= 2180$ মিটার।"
        ],
        bn_ans=r"হাওড়া স্টেশন ও শহিদ মিনারের দূরত্ব $= 2180$ মিটার।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৩-এর বিখ্যাত অবশ্যপাঠ্য অঙ্ক (বিপরীত পাশে থাকলে দূরত্ব যোগ হয়)। উভয় ত্রিভুজেই $\sqrt{3}$ কেটে নিখুঁত পূর্ণসংখ্যা উত্তর আসে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $2180$ মিটার।",
        diag_scene="two-points-opposite",
        diag_title_en="Aeroplane at 545√3 m Observing Howrah Station & Shaheed Minar",
        diag_caption_en=r"Opposite-side depressions $60^\circ$ and $30^\circ$ yield $BC = 545\text{ m}$ and $BD = 1635\text{ m}$, total $CD = 2180\text{ m}$.",
        diag_title_bn="৫৪৫√৩ মিটার উঁচু উড়োজাহাজ থেকে হাওড়া স্টেশন ও শহিদ মিনার দর্শন",
        diag_caption_bn=r"বিপরীত পাশে $60^\circ$ ও $30^\circ$ অবনতি কোণে $BC = 545$ মিটার, $BD = 1635$ মিটার এবং মোট দূরত্ব $= 2180$ মিটার।",
        diag_labels={"topLabel": "A (Plane)", "footLabel": "B", "p1Label": "C (Howrah)", "p2Label": "D (Minar)", "angle1": "60°", "angle2": "30°", "height": "545√3 m", "base1": "545 m", "base2": "1635 m"},
        py_check="h = 545*sqrt(3); assert isclose(h/tan(radians(60)) + h/tan(radians(30)), 2180.0)"
    ))

    # Q14
    items.append(make_q(
        qid="ch25-ex25-q14", number="14", category="Word Problem",
        score=82, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2018", "2023"],
        en_q=r"A flagstaff of length $3.3\text{ m}$ stands on the roof of a three-storey house. From a point on the street, the angles of elevation of the top and the foot of the flagstaff are $50^\circ$ and $45^\circ$ respectively. Calculate the height of the three-storey house. [Given $\tan 50^\circ = 1.192$]",
        en_given=r"Flagstaff length $AB = 3.3\text{ m}$, elevation to roof $\angle BDC = 45^\circ$, elevation to flag top $\angle ADC = 50^\circ$, $\tan 50^\circ = 1.192$.",
        en_formula=r"$\tan 45^\circ = \frac{h}{d} \implies d = h$; $\tan 50^\circ = \frac{h + 3.3}{d}$.",
        en_steps=[
            r"Let $BC = h\text{ m}$ be the height of the three-storey house, $AB = 3.3\text{ m}$ be the flagstaff on its roof, and $D$ be the observation point on the street at distance $CD = d\text{ m}$.",
            r"In right $\triangle BCD$ ($\angle BDC = 45^\circ$): $$\tan 45^\circ = \frac{BC}{CD} \implies 1 = \frac{h}{d} \implies d = h$$",
            r"In full right $\triangle ACD$ ($\angle ADC = 50^\circ$): $$\tan 50^\circ = \frac{AC}{CD} \implies 1.192 = \frac{h + 3.3}{h}$$",
            r"Solve the linear equation for $h$: $$1.192h = h + 3.3 \implies 0.192h = 3.3$$",
            r"Divide carefully: $$h = \frac{3.3}{0.192} = \frac{3300}{192} = \frac{275}{16} = 17.1875 \approx 17.19\text{ m}$$"
        ],
        en_ans=r"Height of the three-storey house $= 17.19\text{ m}$ (approx.).",
        en_consensus=r"Unique Kose Dekhi 25 flagstaff problem using a non-standard angle ($50^\circ$, given $\tan 50^\circ = 1.192$). Remember $\tan 50^\circ$ uses the TOTAL height $(h + 3.3)$, not just $3.3$!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $17.19$ m (প্রায়); exact fraction $275/16 = 17.1875 \approx 17.19$.",
        bn_q=r"একটি তিনতলা বাড়ির ছাদে $3.3$ মিটার দৈর্ঘ্যের একটি পতাকা আছে। রাস্তার কোনো এক স্থান থেকে দেখলে পতাকা দণ্ডটির চূড়া ও পাদদেশের উন্নতি কোণ যথাক্রমে $50^\circ$ ও $45^\circ$ হয়। তিনতলা বাড়িটির উচ্চতা হিসাব করে লিখি। [ধরি, $\tan 50^\circ = 1.192$]",
        bn_given=r"পতাকা দণ্ডের দৈর্ঘ্য $AB = 3.3$ মিটার, ছাদের উন্নতি কোণ $\angle BDC = 45^\circ$, পতাকার চূড়ার উন্নতি কোণ $\angle ADC = 50^\circ$, $\tan 50^\circ = 1.192$।",
        bn_formula=r"$\tan 45^\circ = \frac{h}{d} \implies d = h$; $\tan 50^\circ = \frac{h + 3.3}{d}$।",
        bn_steps=[
            r"ধরি, তিনতলা বাড়িটির উচ্চতা $BC = h$ মিটার, ছাদের উপর পতাকা দণ্ডের দৈর্ঘ্য $AB = 3.3$ মিটার এবং রাস্তার উপর পর্যবেক্ষণ বিন্দু $D$-এর দূরত্ব $CD = d$ মিটার।",
            r"সমকোণী $\triangle BCD$-এ ($\angle BDC = 45^\circ$): $$\tan 45^\circ = \frac{BC}{CD} \implies 1 = \frac{h}{d} \implies d = h$$",
            r"সম্পূর্ণ সমকোণী $\triangle ACD$-এ ($\angle ADC = 50^\circ$): $$\tan 50^\circ = \frac{AC}{CD} \implies 1.192 = \frac{h + 3.3}{h}$$",
            r"সমীকরণটি সমাধান করে পাই: $$1.192h = h + 3.3 \implies 0.192h = 3.3$$",
            r"অতএব, $$h = \frac{3.3}{0.192} = \frac{3300}{192} = \frac{275}{16} = 17.1875 \approx 17.19$$ অর্থাৎ তিনতলা বাড়িটির উচ্চতা $= 17.19$ মিটার (প্রায়)।"
        ],
        bn_ans=r"তিনতলা বাড়িটির উচ্চতা $= 17.19$ মিটার (প্রায়)।",
        bn_consensus=r"অপ্রচলিত কোণ ($50^\circ$) ও প্রদত্ত $\tan 50^\circ = 1.192$ ব্যবহার করে পতাকাদণ্ডের গুরুত্বপূর্ণ অঙ্ক। $\tan 50^\circ$-এ সম্পূর্ণ উচ্চতা $(h + 3.3)$ বসাতে হবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $17.19$ মিটার (প্রায়)।",
        diag_scene="tower-with-flagstaff",
        diag_title_en="3.3 m Flagstaff on Three-Storey House (45° and 50° Elevations)",
        diag_caption_en=r"$d = h$ from $45^\circ$ elevation; $\frac{h + 3.3}{h} = 1.192 \implies h = \frac{3.3}{0.192} \approx 17.19\text{ m}$.",
        diag_title_bn="তিনতলা বাড়ির ছাদে ৩.৩ মিটার পতাকা (৪৫° ও ৫০° উন্নতি কোণ)",
        diag_caption_bn=r"$45^\circ$ থেকে $d = h$ এবং $50^\circ$ থেকে $\frac{h+3.3}{h} = 1.192 \implies h \approx 17.19$ মিটার।",
        diag_labels={"flagHeight": "3.3 m", "height": "h ≈ 17.19 m", "base": "d = h", "angle1": "45°", "angle2": "50°"},
        py_check="h = 3.3 / (1.192 - 1.0); assert isclose(h, 275/16) and round(h, 2) == 17.19"
    ))

    # Q15
    items.append(make_q(
        qid="ch25-ex25-q15", number="15", category="Word Problem",
        score=78, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2019", "2022"],
        en_q=r"The heights of two pillars are $180\text{ m}$ and $60\text{ m}$ respectively. If the angle of elevation of the top of the first pillar from the foot of the second pillar is $60^\circ$, calculate the angle of elevation of the top of the second pillar from the foot of the first pillar.",
        en_given=r"First pillar $AB = 180\text{ m}$, second pillar $CD = 60\text{ m}$, $\angle ADB = 60^\circ$.",
        en_formula=r"Common base $BD = AB\cot 60^\circ$; required elevation $\tan\theta = \frac{CD}{BD}$.",
        en_steps=[
            r"Let $AB = 180\text{ m}$ and $CD = 60\text{ m}$ be the two vertical pillars standing on horizontal ground at distance $BD = d\text{ m}$ apart. Given $\angle ADB = 60^\circ$; let $\angle CBD = \theta$.",
            r"In right $\triangle ABD$: $$\tan 60^\circ = \frac{AB}{BD} \implies \sqrt{3} = \frac{180}{d} \implies d = \frac{180}{\sqrt{3}} = 60\sqrt{3}\text{ m}$$",
            r"In right $\triangle CBD$: $$\tan\theta = \frac{CD}{BD} = \frac{60}{60\sqrt{3}} = \frac{1}{\sqrt{3}}$$",
            r"Since $\tan 30^\circ = \frac{1}{\sqrt{3}}$, we obtain $\theta = 30^\circ$."
        ],
        en_ans=r"Angle of elevation of the top of the second pillar from the foot of the first pillar $= 30^\circ$.",
        en_consensus=r"High-priority WBBSE Q13/Q4 favourite! Shortcut check: $\frac{\tan\theta_1}{\tan\theta_2} = \frac{h_1}{h_2} = \frac{180}{60} = 3 \implies \tan\theta_2 = \frac{\sqrt{3}}{3} = \frac{1}{\sqrt{3}} \implies 30^\circ$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $30^\circ$; Python verified $\arctan(60/(180/\sqrt{3})) = 30^\circ$.",
        bn_q=r"দুটি স্তম্ভের উচ্চতা যথাক্রমে $180$ মিটার ও $60$ মিটার। দ্বিতীয় স্তম্ভটির গোড়া থেকে প্রথমটির চূড়ার উন্নতি কোণ $60^\circ$ হলে, প্রথমটির গোড়া থেকে দ্বিতীয়টির চূড়ার উন্নতি কোণ হিসাব করে লিখি।",
        bn_given=r"প্রথম স্তম্ভ $AB = 180$ মিটার, দ্বিতীয় স্তম্ভ $CD = 60$ মিটার, $\angle ADB = 60^\circ$।",
        bn_formula=r"সাধারণ ভূমি $BD = AB\cot 60^\circ$; নির্ণেয় উন্নতি কোণ $\tan\theta = \frac{CD}{BD}$।",
        bn_steps=[
            r"ধরি, অনুভূমিক তলের উপর $BD = d$ মিটার ব্যবধানে অবস্থিত দুটি স্তম্ভ $AB = 180$ মিটার ও $CD = 60$ মিটার। প্রদত্ত $\angle ADB = 60^\circ$; ধরি প্রথমটির গোড়া $B$ থেকে দ্বিতীয়টির চূড়া $C$-এর উন্নতি কোণ $\angle CBD = \theta$।",
            r"সমকোণী $\triangle ABD$ থেকে পাই: $$\tan 60^\circ = \frac{AB}{BD} \implies \sqrt{3} = \frac{180}{d} \implies d = \frac{180}{\sqrt{3}} = 60\sqrt{3}$$ অর্থাৎ স্তম্ভ দুটির গোড়ার দূরত্ব $= 60\sqrt{3}$ মিটার।",
            r"সমকোণী $\triangle CBD$ থেকে পাই: $$\tan\theta = \frac{CD}{BD} = \frac{60}{60\sqrt{3}} = \frac{1}{\sqrt{3}}$$",
            r"যেহেতু $\tan 30^\circ = \frac{1}{\sqrt{3}}$, তাই $\theta = 30^\circ$।"
        ],
        bn_ans=r"প্রথম স্তম্ভের গোড়া থেকে দ্বিতীয়টির চূড়ার উন্নতি কোণ $= 30^\circ$।",
        bn_consensus=r"গুরুত্বপূর্ণ দ্বি-স্তম্ভ সমস্যা! দ্রুত যাচাই: একই ভূমি হওয়ায় $\frac{\tan 60^\circ}{\tan\theta} = \frac{180}{60} = 3 \implies \tan\theta = \frac{1}{\sqrt{3}} \implies \theta = 30^\circ$।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $30^\circ$।",
        diag_scene="two-towers",
        diag_title_en="Two Pillars of Heights 180 m and 60 m Across Horizontal Ground",
        diag_caption_en=r"Base $BD = 180\cot 60^\circ = 60\sqrt{3}\text{ m}$; hence $\tan\theta = \frac{60}{60\sqrt{3}} = \frac{1}{\sqrt{3}} \implies \theta = 30^\circ$.",
        diag_title_bn="১৮০ মিটার ও ৬০ মিটার উচ্চতার দুটি স্তম্ভের উন্নতি কোণ",
        diag_caption_bn=r"ভূমি $BD = 60\sqrt{3}$ মিটার হওয়ায় $\tan\theta = \frac{60}{60\sqrt{3}} = \frac{1}{\sqrt{3}} \implies \theta = 30^\circ$।",
        diag_labels={"height1": "60 m", "height2": "180 m", "base": "60√3 m", "angle1": "60°", "angle2": "θ = 30°"},
        py_check="d = 180 / tan(radians(60)); assert isclose(degrees(math.atan(60 / d)), 30.0)"
    ))

    # Q16
    items.append(make_q(
        qid="ch25-ex25-q16", number="16", category="Word Problem",
        score=87, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2018", "2022"],
        en_q=r"The length of the shadow of a pillar on a horizontal plane when the angle of elevation of the Sun is $30^\circ$ is $60\text{ m}$ longer than its shadow when the angle of elevation is $45^\circ$. Find the height of the pillar.",
        en_given=r"Elevations $45^\circ$ and $30^\circ$, shadow increase $CD = 60\text{ m}$.",
        en_formula=r"$BC = h\cot 45^\circ = h$; $BD = h\cot 30^\circ = h\sqrt{3}$; $BD - BC = 60$.",
        en_steps=[
            r"Let $AB = h\text{ m}$ be the vertical pillar, $BC$ be its shadow at $45^\circ$ Sun elevation, and $BD = BC + 60$ be its shadow at $30^\circ$ Sun elevation.",
            r"In right $\triangle ABC$: $$\tan 45^\circ = \frac{h}{BC} \implies 1 = \frac{h}{BC} \implies BC = h$$",
            r"In right $\triangle ABD$: $$\tan 30^\circ = \frac{h}{BD} \implies \frac{1}{\sqrt{3}} = \frac{h}{h + 60} \implies h + 60 = h\sqrt{3}$$",
            r"Solve for $h$ and rationalize: $$h(\sqrt{3} - 1) = 60 \implies h = \frac{60}{\sqrt{3} - 1} = \frac{60(\sqrt{3} + 1)}{3 - 1} = 30(\sqrt{3} + 1)\text{ m}$$",
            r"Using $\sqrt{3} \approx 1.732$: $$h \approx 30(1.732 + 1) = 30 \times 2.732 = 81.96\text{ m}$$"
        ],
        en_ans=r"Height of the pillar $= 30(\sqrt{3} + 1)\text{ m} \approx 81.96\text{ m}$ (approx.).",
        en_consensus=r"Must-Do WBBSE Q13 classic featuring $\frac{1}{\sqrt{3}-1} = \frac{\sqrt{3}+1}{2}$ rationalization before plugging in $\sqrt{3} \approx 1.732$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $81.96$ m (প্রায়); Python verified $30 \times 2.732 = 81.96$.",
        bn_q=r"সূর্যের উন্নতি কোণ $45^\circ$ হলে, কোনো সমতলে অবস্থিত একটি স্তম্ভের ছায়ার দৈর্ঘ্য যা হয়, উন্নতি কোণ $30^\circ$ হলে, ছায়ার দৈর্ঘ্য তার চেয়ে $60$ মিটার বেশি হয়। স্তম্ভটির উচ্চতা নির্ণয় করি।",
        bn_given=r"উন্নতি কোণ $45^\circ$ ও $30^\circ$, ছায়ার দৈর্ঘ্যের বৃদ্ধি $CD = 60$ মিটার।",
        bn_formula=r"$BC = h\cot 45^\circ = h$; $BD = h\cot 30^\circ = h\sqrt{3}$; $BD - BC = 60$।",
        bn_steps=[
            r"ধরি, স্তম্ভটির উচ্চতা $AB = h$ মিটার। সূর্যের উন্নতি কোণ $45^\circ$ হলে ছায়ার দৈর্ঘ্য $BC$ এবং $30^\circ$ হলে ছায়ার দৈর্ঘ্য $BD = BC + 60$ মিটার।",
            r"সমকোণী $\triangle ABC$ থেকে পাই: $$\tan 45^\circ = \frac{h}{BC} \implies 1 = \frac{h}{BC} \implies BC = h$$",
            r"সমকোণী $\triangle ABD$ থেকে পাই: $$\tan 30^\circ = \frac{h}{BD} \implies \frac{1}{\sqrt{3}} = \frac{h}{h + 60} \implies h + 60 = h\sqrt{3}$$",
            r"হরের করণী নিরসন করে পাই: $$h(\sqrt{3} - 1) = 60 \implies h = \frac{60}{\sqrt{3} - 1} = \frac{60(\sqrt{3} + 1)}{3 - 1} = 30(\sqrt{3} + 1)$$",
            r"$\sqrt{3} \approx 1.732$ বসিয়ে পাই: $$h \approx 30(1.732 + 1) = 30 \times 2.732 = 81.96$$ অর্থাৎ স্তম্ভটির উচ্চতা $= 81.96$ মিটার (প্রায়)।"
        ],
        bn_ans=r"স্তম্ভটির উচ্চতা $= 30(\sqrt{3} + 1)$ মিটার $\approx 81.96$ মিটার (প্রায়)।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৩-এর অবশ্যপাঠ্য অঙ্ক; $\frac{60}{\sqrt{3}-1}$-এর করণী নিরসন করে $30(\sqrt{3}+1)$ বের করার পর $\sqrt{3} \approx 1.732$ বসাবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $81.96$ মিটার (প্রায়)।",
        diag_scene="two-points-same-side",
        diag_title_en="Pillar Shadow Increasing by 60 m as Sun Drops 45° to 30°",
        diag_caption_en=r"$h(\sqrt{3}-1) = 60 \implies h = 30(\sqrt{3}+1) \approx 81.96\text{ m}$.",
        diag_title_bn="সূর্যের উন্নতি কোণ ৪৫° থেকে ৩০° হওয়ায় স্তম্ভের ছায়া ৬০ মিটার বৃদ্ধি",
        diag_caption_bn=r"$h(\sqrt{3}-1) = 60 \implies h = 30(\sqrt{3}+1) \approx 81.96$ মিটার।",
        diag_labels={"topLabel": "A", "footLabel": "B", "p1Label": "C", "p2Label": "D", "angle2": "45°", "angle1": "30°", "height": "81.96 m", "base1": "h", "distBetween": "60 m"},
        py_check="h = 60 / (1/tan(radians(30)) - 1/tan(radians(45))); assert isclose(h, 30*(sqrt(3)+1)) and isclose(30*2.732, 81.96)"
    ))

    # Q17
    items.append(make_q(
        qid="ch25-ex25-q17", number="17", category="Word Problem",
        score=80, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2017", "2020"],
        en_q=r"On walking $50\text{ m}$ towards a chimney along a horizontal straight line in the same plane as its foot, the angle of elevation of its top changes from $30^\circ$ to $60^\circ$. Calculate the height of the chimney.",
        en_given=r"Distance walked $CD = 50\text{ m}$, initial elevation $\angle ADB = 30^\circ$, final elevation $\angle ACB = 60^\circ$.",
        en_formula=r"$CD = h(\cot 30^\circ - \cot 60^\circ) = \frac{2h}{\sqrt{3}}$.",
        en_steps=[
            r"Let $AB = h\text{ m}$ be the vertical chimney. From point $D$, walking $CD = 50\text{ m}$ towards foot $B$ reaches point $C$, with $\angle ADB = 30^\circ$ and $\angle ACB = 60^\circ$. Let $BC = x\text{ m}$.",
            r"In right $\triangle ABC$: $$\tan 60^\circ = \frac{h}{x} \implies \sqrt{3} = \frac{h}{x} \implies x = \frac{h}{\sqrt{3}}$$",
            r"In right $\triangle ABD$: $$\tan 30^\circ = \frac{h}{x + 50} \implies \frac{1}{\sqrt{3}} = \frac{h}{x + 50} \implies x + 50 = h\sqrt{3}$$",
            r"Substitute $x = \frac{h}{\sqrt{3}}$: $$\frac{h}{\sqrt{3}} + 50 = h\sqrt{3} \implies h\left(\sqrt{3} - \frac{1}{\sqrt{3}}\right) = 50 \implies \frac{2h}{\sqrt{3}} = 50 \implies h = 25\sqrt{3}\text{ m}$$"
        ],
        en_ans=r"Height of the chimney $= 25\sqrt{3}\text{ m}$.",
        en_consensus=r"Clean walking-towards-chimney archetype (same mathematical kernel as Q7 with $d = 50 \implies h = \frac{d\sqrt{3}}{2} = 25\sqrt{3}\text{ m}$).",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $25\sqrt{3}$ m; Python verified $50/(\sqrt{3}-1/\sqrt{3}) = 25\sqrt{3}$.",
        bn_q=r"একটি চিমনির সঙ্গে একই সমতলে অবস্থিত অনুভূমিক সরলরেখায় কোনো এক বিন্দু থেকে চিমনির দিকে $50$ মিটার এগিয়ে যাওয়ায় তার চূড়ার উন্নতি কোণ $30^\circ$ থেকে $60^\circ$ হলো। চিমনির উচ্চতা হিসাব করে লিখি।",
        bn_given=r"অগ্রসর দূরত্ব $CD = 50$ মিটার, প্রাথমিক উন্নতি কোণ $\angle ADB = 30^\circ$, পরবর্তী উন্নতি কোণ $\angle ACB = 60^\circ$।",
        bn_formula=r"$CD = h(\cot 30^\circ - \cot 60^\circ) = \frac{2h}{\sqrt{3}}$।",
        bn_steps=[
            r"ধরি, চিমনির উচ্চতা $AB = h$ মিটার। $D$ বিন্দু থেকে চিমনির গোড়া $B$-এর দিকে $CD = 50$ মিটার এগিয়ে $C$ বিন্দুতে পৌঁছানো হলো, যেখানে $\angle ADB = 30^\circ$, $\angle ACB = 60^\circ$ এবং ধরি $BC = x$ মিটার।",
            r"সমকোণী $\triangle ABC$ থেকে পাই: $$\tan 60^\circ = \frac{h}{x} \implies \sqrt{3} = \frac{h}{x} \implies x = \frac{h}{\sqrt{3}}$$",
            r"সমকোণী $\triangle ABD$ থেকে পাই: $$\tan 30^\circ = \frac{h}{x + 50} \implies \frac{1}{\sqrt{3}} = \frac{h}{x + 50} \implies x + 50 = h\sqrt{3}$$",
            r"$x = \frac{h}{\sqrt{3}}$ বসিয়ে পাই: $$\frac{h}{\sqrt{3}} + 50 = h\sqrt{3} \implies \frac{2h}{\sqrt{3}} = 50 \implies h = 25\sqrt{3}$$ অর্থাৎ চিমনির উচ্চতা $= 25\sqrt{3}$ মিটার।"
        ],
        bn_ans=r"চিমনিটির উচ্চতা $= 25\sqrt{3}$ মিটার।",
        bn_consensus=r"একই দিকে এগিয়ে যাওয়ার আদর্শ দ্বি-ত্রিভুজ সমস্যা; $30^\circ \to 60^\circ$ পরিবর্তনের ক্ষেত্রে সর্বদা $h = \frac{\sqrt{3}}{2} \times CD = 25\sqrt{3}$ মিটার হয়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $25\sqrt{3}$ মিটার।",
        diag_scene="two-points-same-side",
        diag_title_en="Walking 50 m Towards Chimney (Elevation 30° to 60°)",
        diag_caption_en=r"Walking $CD = 50\text{ m}$ towards foot $B$ raises elevation $30^\circ \to 60^\circ$, giving $h = 25\sqrt{3}\text{ m}$.",
        diag_title_bn="চিমনির দিকে ৫০ মিটার অগ্রসর হওয়া (উন্নতি কোণ ৩০° থেকে ৬০°)",
        diag_caption_bn=r"$CD = 50$ মিটার এগিয়ে যাওয়ায় $\frac{2h}{\sqrt{3}} = 50 \implies h = 25\sqrt{3}$ মিটার।",
        diag_labels={"topLabel": "A", "footLabel": "B", "p1Label": "C", "p2Label": "D", "angle2": "60°", "angle1": "30°", "height": "25√3 m", "base1": "x", "distBetween": "50 m"},
        py_check="assert isclose(50 / (1/tan(radians(30)) - 1/tan(radians(60))), 25*sqrt(3))"
    ))

    # Q18
    items.append(make_q(
        qid="ch25-ex25-q18", number="18", category="Word Problem",
        score=85, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2019", "2023"],
        en_q=r"A vertical post $126\text{ dm}$ high bends and breaks at some height above the ground so that its upper part leans over and its top touches the ground making an angle of $30^\circ$ with the ground. Calculate at what height above the ground the post broke and how far from its foot the top touched the ground.",
        en_given=r"Total original height $AC = 126\text{ dm}$, angle with ground $\angle BDC = 30^\circ$.",
        en_formula=r"Standing part $BC = h$, bent part $BD = 126 - h$; $\sin 30^\circ = \frac{h}{126 - h}$; $CD = h\cot 30^\circ$.",
        en_steps=[
            r"Let the original vertical post be $AC = 126\text{ dm}$. Suppose it broke at $B$ at height $BC = h\text{ dm}$ above the ground, so the fallen slant part has length $BD = AB = (126 - h)\text{ dm}$, with $\angle BDC = 30^\circ$.",
            r"In right $\triangle BCD$ ($\angle C = 90^\circ$): $$\sin 30^\circ = \frac{BC}{BD} \implies \frac{1}{2} = \frac{h}{126 - h}$$",
            r"Cross-multiply and solve for $h$: $$126 - h = 2h \implies 3h = 126 \implies h = 42\text{ dm}$$",
            r"Find the distance $CD$ from the foot of the post using $\tan 30^\circ$: $$\tan 30^\circ = \frac{BC}{CD} \implies \frac{1}{\sqrt{3}} = \frac{42}{CD} \implies CD = 42\sqrt{3}\text{ dm}$$"
        ],
        en_ans=r"The post broke at a height of $42\text{ dm}$ above the ground, and its top touched the ground $42\sqrt{3}\text{ dm}$ away from its foot.",
        en_consensus=r"Inverse broken-post classic (companion to Q5)! Here TOTAL height $126\text{ dm}$ is given, so set standing part $= h$ and hypotenuse $= 126 - h$. Watch the unit: decimetres ($\text{dm}$), NOT metres!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $42$ dm, $42\sqrt{3}$ dm; check $42^2 + (42\sqrt{3})^2 = 42^2 \times 4 = 84^2 = (126-42)^2$.",
        bn_q=r"$126$ ডেসিমি উঁচু একটি উল্লম্ব খুঁটি মাটি থেকে কিছু উপরে দুমড়ে গিয়ে উপরের অংশ কাত হয়ে পড়ায় তার অগ্রভাগ মাটি স্পর্শ করে ভূমির সঙ্গে $30^\circ$ কোণ উৎপন্ন করেছে। খুঁটিটি কত উপরে দুমড়ে গিয়েছিল এবং তার অগ্রভাগ গোড়া থেকে কত দূরে মাটি স্পর্শ করেছিল হিসাব করে লিখি।",
        bn_given=r"খুঁটির মোট উচ্চতা $AC = 126$ ডেসিমি, ভূমির সঙ্গে কোণ $\angle BDC = 30^\circ$।",
        bn_formula=r"দণ্ডায়মান অংশ $BC = h$, ভাঙা অংশ $BD = 126 - h$; $\sin 30^\circ = \frac{h}{126 - h}$; $CD = h\cot 30^\circ$।",
        bn_steps=[
            r"ধরি, সম্পূর্ণ খুঁটিটি $AC = 126$ ডেসিমিটার। খুঁটিটি মাটি থেকে $BC = h$ ডেসিমিটার উপরে $B$ বিন্দুতে দুমড়ে গিয়ে উপরের অংশ $AB = BD = (126 - h)$ ডেসিমিটার ভূমির $D$ বিন্দুতে $30^\circ$ কোণে স্পর্শ করেছে।",
            r"সমকোণী $\triangle BCD$ ($\angle C = 90^\circ$) থেকে পাই: $$\sin 30^\circ = \frac{BC}{BD} \implies \frac{1}{2} = \frac{h}{126 - h}$$",
            r"বজ্রগুণন করে পাই: $$126 - h = 2h \implies 3h = 126 \implies h = 42$$ অর্থাৎ খুঁটিটি মাটি থেকে $42$ ডেসিমিটার উপরে দুমড়ে গিয়েছিল।",
            r"এবার গোড়া থেকে দূরত্ব $CD$ নির্ণয় করি: $$\tan 30^\circ = \frac{BC}{CD} \implies \frac{1}{\sqrt{3}} = \frac{42}{CD} \implies CD = 42\sqrt{3}$$ অর্থাৎ অগ্রভাগটি গোড়া থেকে $42\sqrt{3}$ ডেসিমিটার দূরে মাটি স্পর্শ করেছিল।"
        ],
        bn_ans=r"খুঁটিটি মাটি থেকে $42$ ডেসিমিটার উপরে দুমড়ে গিয়েছিল এবং অগ্রভাগ গোড়া থেকে $42\sqrt{3}$ ডেসিমিটার দূরে মাটি স্পর্শ করেছিল।",
        bn_consensus=r"৫ নম্বরের বিপরীত ধরন—এখানে মোট উচ্চতা $126$ ডেসিমি দেওয়া আছে। একক খেয়াল রাখবে: মিটার নয়, ডেসিমিটার লিখতে হবে!",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $42$ ডেসিমিটার, $42\sqrt{3}$ ডেসিমিটার।",
        diag_scene="broken-tree",
        diag_title_en="126 dm Post Broken at 42 dm Touching Ground at 30°",
        diag_caption_en=r"With $BC + BD = 126\text{ dm}$ and $\sin 30^\circ = \frac{1}{2}$, standing height $h = 42\text{ dm}$, slant $= 84\text{ dm}$, base $= 42\sqrt{3}\text{ dm}$.",
        diag_title_bn="১২৬ ডেসিমি খুঁটি ৪২ ডেসিমি উপরে দুমড়ে ৩০° কোণে মাটি স্পর্শ",
        diag_caption_bn=r"দণ্ডায়মান অংশ $42$ ডেসিমি, ভাঙা অংশ $84$ ডেসিমি এবং গোড়া থেকে দূরত্ব $42\sqrt{3}$ ডেসিমি।",
        diag_labels={"angle1": "30°", "standing": "42 dm", "broken": "84 dm", "base": "42√3 dm"},
        py_check="h = 126 / (1 + 1/sin(radians(30))); d = h / tan(radians(30)); assert isclose(h, 42.0) and isclose(d, 42*sqrt(3))"
    ))

    # Q19
    items.append(make_q(
        qid="ch25-ex25-q19", number="19", category="Word Problem",
        score=92, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2019", "2023", "2025"],
        en_q=r"Standing in the middle of a field, Mohit first sees a flying bird to the north at an angle of elevation of $30^\circ$, and $2\text{ minutes}$ later sees it to the south at an angle of elevation of $60^\circ$. If the bird flies along a straight horizontal line at a constant height of $50\sqrt{3}\text{ m}$, find its speed in kilometres per hour ($\text{km/h}$).",
        en_given=r"Constant height $h = 50\sqrt{3}\text{ m}$, north elevation $30^\circ$, south elevation $60^\circ$, time $t = 2\text{ min}$.",
        en_formula=r"Opposite directions (North to South): total distance $d = h(\cot 30^\circ + \cot 60^\circ)$; speed $= \frac{d}{2\text{ min}} \times 60\text{ min}$.",
        en_steps=[
            r"Let Mohit stand at $O$ on the horizontal field, and let $A$ (north) and $B$ (south) be the two positions of the bird along a horizontal line at constant altitude $h = 50\sqrt{3}\text{ m}$ above ground points $M$ and $N$ respectively (so $AM = BN = 50\sqrt{3}\text{ m}$, $\angle AOM = 30^\circ$, $\angle BON = 60^\circ$).",
            r"In right $\triangle AOM$ (north side): $$\tan 30^\circ = \frac{50\sqrt{3}}{OM} \implies \frac{1}{\sqrt{3}} = \frac{50\sqrt{3}}{OM} \implies OM = 50 \times 3 = 150\text{ m}$$",
            r"In right $\triangle BON$ (south side): $$\tan 60^\circ = \frac{50\sqrt{3}}{ON} \implies \sqrt{3} = \frac{50\sqrt{3}}{ON} \implies ON = 50\text{ m}$$",
            r"Since north and south are **opposite directions**, the total distance flown in $2\text{ minutes}$ is: $$AB = MN = OM + ON = 150 + 50 = 200\text{ m}$$",
            r"Convert speed to $\text{km/h}$: In $2\text{ min}$ the bird flies $200\text{ m}$, so in $1\text{ min}$ it flies $100\text{ m}$, and in $60\text{ min}$ ($1\text{ hour}$) it flies: $$100 \times 60 = 6000\text{ m} = 6\text{ km/h}$$"
        ],
        en_ans=r"Speed of the bird $= 6\text{ km/h}$.",
        en_consensus=r"Must-Do WBBSE Q13 speed-trigonometry classic (modeled on Proyog 13)! Watch the direction cue: North to South means OPPOSITE sides, so ADD $150 + 50 = 200\text{ m}$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $6$ km/h; Python verified $(150 + 50)/(2/60)/1000 = 6.0$.",
        bn_q=r"মাঠের মাঝখানে দাঁড়িয়ে মোহিত একটি উড়ন্ত পাখিকে প্রথমে উত্তরদিকে $30^\circ$ উন্নতি কোণে এবং $2$ মিনিট পরে দক্ষিণদিকে $60^\circ$ উন্নতি কোণে দেখতে পেল। পাখিটি যদি একই সরলরেখা বরাবর $50\sqrt{3}$ মিটার উঁচুতে উড়ে থাকে, তবে তার গতিবেগ কিলোমিটার প্রতি ঘণ্টায় নির্ণয় করি।",
        bn_given=r"স্থির উচ্চতা $h = 50\sqrt{3}$ মিটার, উত্তরদিকে উন্নতি কোণ $30^\circ$, দক্ষিণদিকে উন্নতি কোণ $60^\circ$, সময় $= 2$ মিনিট।",
        bn_formula=r"বিপরীত দিক (উত্তর থেকে দক্ষিণ): মোট দূরত্ব $d = h(\cot 30^\circ + \cot 60^\circ)$; $1$ ঘণ্টা $= 60$ মিনিট।",
        bn_steps=[
            r"ধরি, মাঠের মাঝখানে $O$ বিন্দুতে মোহিত দাঁড়িয়ে আছে এবং ভূমি থেকে $50\sqrt{3}$ মিটার স্থির উচ্চতায় পাখিটির উত্তর ও দক্ষিণ দিকের অবস্থান যথাক্রমে $A$ ও $B$, যাদের লম্বপাদবিন্দু $M$ ও $N$ (সুতরাং $AM = BN = 50\sqrt{3}$ মিটার, $\angle AOM = 30^\circ$, $\angle BON = 60^\circ$)।",
            r"সমকোণী $\triangle AOM$ (উত্তর দিক) থেকে পাই: $$\tan 30^\circ = \frac{50\sqrt{3}}{OM} \implies \frac{1}{\sqrt{3}} = \frac{50\sqrt{3}}{OM} \implies OM = 50 \times 3 = 150$$ অর্থাৎ $OM = 150$ মিটার।",
            r"সমকোণী $\triangle BON$ (দক্ষিণ দিক) থেকে পাই: $$\tan 60^\circ = \frac{50\sqrt{3}}{ON} \implies \sqrt{3} = \frac{50\sqrt{3}}{ON} \implies ON = 50$$ অর্থাৎ $ON = 50$ মিটার।",
            r"উত্তর ও দক্ষিণ বিপরীত দিক হওয়ায় $2$ মিনিটে পাখিটির অতিক্রান্ত মোট দূরত্ব: $$AB = MN = OM + ON = 150 + 50 = 200$$ অর্থাৎ $200$ মিটার।",
            r"অতএব $1$ মিনিটে পাখিটি যায় $\frac{200}{2} = 100$ মিটার এবং $60$ মিনিটে ($1$ ঘণ্টায়) যায়: $$100 \times 60 = 6000$$ অর্থাৎ $6000$ মিটার $= 6$ কিমি/ঘণ্টা।"
        ],
        bn_ans=r"পাখিটির গতিবেগ $= 6$ কিমি/ঘণ্টা।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১৩-এর অবশ্যপাঠ্য গতিবেগ-ত্রিকোণমিতি অঙ্ক! উত্তর ও দক্ষিণ বিপরীত দিক হওয়ায় $150 + 50 = 200$ মিটার যোগ করতে হয়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $6$ কিমি./ঘণ্টা।",
        diag_scene="flying-object",
        diag_title_en="Bird Flying North to South at 50√3 m Altitude (30° to 60°)",
        diag_caption_en=r"Opposite-direction horizontal path: $150 + 50 = 200\text{ m}$ in $2\text{ min} \implies 6000\text{ m/h} = 6\text{ km/h}$.",
        diag_title_bn="৫০√৩ মিটার উচ্চতায় উড়ন্ত পাখির উত্তর থেকে দক্ষিণে গতিবেগ",
        diag_caption_bn=r"উত্তর ও দক্ষিণে মোট দূরত্ব $150 + 50 = 200$ মিটার ($2$ মিনিটে), ফলে গতিবেগ $= 6$ কিমি/ঘণ্টা।",
        diag_labels={"height": "50√3 m", "distBetween": "200 m (2 min)", "angle1": "30° (N)", "angle2": "60° (S)"},
        py_check="h = 50*sqrt(3); d = h/tan(radians(30)) + h/tan(radians(60)); assert isclose(d, 200.0) and isclose((d/2)*60/1000, 6.0)"
    ))

    # Q20
    items.append(make_q(
        qid="ch25-ex25-q20", number="20", category="Word Problem",
        score=83, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2020", "2024"],
        en_q=r"Standing on a railway overbridge $5\sqrt{3}\text{ m}$ high, Amita didi first sees the engine of a train on one side of the bridge at an angle of depression of $30^\circ$. Just $2\text{ seconds}$ later, she sees the same engine on the other side of the bridge at an angle of depression of $45^\circ$. Calculate the speed of the train in metres per second ($\text{m/s}$).",
        en_given=r"Overbridge height $AB = 5\sqrt{3}\text{ m}$, opposite-side depressions $30^\circ$ and $45^\circ$, time $t = 2\text{ s}$.",
        en_formula=r"Opposite sides: total distance $CD = h(\cot 30^\circ + \cot 45^\circ)$; speed $= \frac{CD}{2}$.",
        en_steps=[
            r"Let Amita didi stand at $A$ on the overbridge of height $AB = 5\sqrt{3}\text{ m}$ above the track at $B$. Let $C$ and $D$ be the two positions of the train engine on **opposite sides** of the bridge, so by alternate interior angles $\angle ACB = 30^\circ$ and $\angle ADB = 45^\circ$.",
            r"In right $\triangle ABC$: $$\tan 30^\circ = \frac{5\sqrt{3}}{BC} \implies \frac{1}{\sqrt{3}} = \frac{5\sqrt{3}}{BC} \implies BC = 5 \times 3 = 15\text{ m}$$",
            r"In right $\triangle ABD$: $$\tan 45^\circ = \frac{5\sqrt{3}}{BD} \implies 1 = \frac{5\sqrt{3}}{BD} \implies BD = 5\sqrt{3}\text{ m}$$",
            r"Total distance covered by the engine in $2\text{ seconds}$: $$CD = BC + BD = 15 + 5\sqrt{3} \approx 15 + 5(1.732) = 15 + 8.66 = 23.66\text{ m}$$",
            r"Speed of the train: $$v = \frac{23.66}{2} = 11.83\text{ m/s}$$"
        ],
        en_ans=r"Speed of the train $= \frac{15 + 5\sqrt{3}}{2}\text{ m/s} \approx 11.83\text{ m/s}$ (approx.).",
        en_consensus=r"High-priority opposite-side speed problem! Notice the answer is requested directly in $\text{m/s}$, so do NOT convert to $\text{km/h}$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $11.83$ m/s (প্রায়); Python verified $(15 + 5\times 1.732)/2 = 11.83$.",
        bn_q=r"$5\sqrt{3}$ মিটার উঁচু একটি রেলওয়ে ওভারব্রিজে দাঁড়িয়ে অমিতাদিদি প্রথমে একটি ট্রেনের ইঞ্জিনকে ব্রিজের এপারে $30^\circ$ অবনতি কোণে দেখলেন। কিন্তু $2$ সেকেন্ড পরই ওই ইঞ্জিনকে ব্রিজের ওপারে $45^\circ$ অবনতি কোণে দেখলেন। ট্রেনটির গতিবেগ মিটার প্রতি সেকেন্ডে হিসাব করে লিখি।",
        bn_given=r"ওভারব্রিজের উচ্চতা $AB = 5\sqrt{3}$ মিটার, বিপরীত পাড়ে অবনতি কোণ $30^\circ$ ও $45^\circ$, সময় $= 2$ সেকেন্ড।",
        bn_formula=r"বিপরীত দিক: মোট দূরত্ব $CD = h(\cot 30^\circ + \cot 45^\circ)$; গতিবেগ $= \frac{CD}{2}$।",
        bn_steps=[
            r"ধরি, রেলওয়ে ওভারব্রিজের উচ্চতা $AB = 5\sqrt{3}$ মিটার এবং ব্রিজের দুই পাশে ইঞ্জিনটির দুটি অবস্থান $C$ ও $D$। একান্তর কোণ অনুসারে $\angle ACB = 30^\circ$ এবং $\angle ADB = 45^\circ$।",
            r"সমকোণী $\triangle ABC$ থেকে পাই: $$\tan 30^\circ = \frac{5\sqrt{3}}{BC} \implies \frac{1}{\sqrt{3}} = \frac{5\sqrt{3}}{BC} \implies BC = 15$$ অর্থাৎ $BC = 15$ মিটার।",
            r"সমকোণী $\triangle ABD$ থেকে পাই: $$\tan 45^\circ = \frac{5\sqrt{3}}{BD} \implies 1 = \frac{5\sqrt{3}}{BD} \implies BD = 5\sqrt{3}$$ অর্থাৎ $BD = 5\sqrt{3}$ মিটার।",
            r"$2$ সেকেন্ডে ট্রেনটির অতিক্রান্ত মোট দূরত্ব ($\sqrt{3} \approx 1.732$ ধরে): $$CD = BC + BD = 15 + 5\sqrt{3} \approx 15 + 5 \times 1.732 = 15 + 8.66 = 23.66$$ অর্থাৎ $23.66$ মিটার।",
            r"অতএব ট্রেনটির গতিবেগ: $$v = \frac{23.66}{2} = 11.83$$ অর্থাৎ $11.83$ মিটার/সেকেন্ড (প্রায়)।"
        ],
        bn_ans=r"ট্রেনটির গতিবেগ $= 11.83$ মিটার/সেকেন্ড (প্রায়)।",
        bn_consensus=r"অতি গুরুত্বপূর্ণ বিপরীত-পার্শ্ব গতিবেগের অঙ্ক। এখানে উত্তর মিটার/সেকেন্ডে চাওয়া হয়েছে, তাই কিমি/ঘণ্টায় রূপান্তরের প্রয়োজন নেই।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $11.83$ মিটার/সেকেন্ড (প্রায়)।",
        diag_scene="two-points-opposite",
        diag_title_en="5√3 m Railway Overbridge Viewing Train Engine (30° and 45°)",
        diag_caption_en=r"Engine travels $15 + 5\sqrt{3} \approx 23.66\text{ m}$ across the bridge in $2\text{ s}$, giving speed $11.83\text{ m/s}$.",
        diag_title_bn="৫√৩ মিটার ওভারব্রিজ থেকে ট্রেনের ইঞ্জিনের গতিবেগ নির্ণয়",
        diag_caption_bn=r"$2$ সেকেন্ডে ট্রেনটি $15 + 5\sqrt{3} \approx 23.66$ মিটার যায়; গতিবেগ $= 11.83$ মিটার/সেকেন্ড।",
        diag_labels={"topLabel": "A (Bridge)", "footLabel": "B", "p1Label": "C (t=0s)", "p2Label": "D (t=2s)", "angle1": "30°", "angle2": "45°", "height": "5√3 m", "base1": "15 m", "base2": "5√3 m"},
        py_check="h = 5*sqrt(3); v = (h/tan(radians(30)) + h/tan(radians(45))) / 2; assert isclose((15 + 5*1.732)/2, 11.83) and round(v, 2) == 11.83"
    ))

    # Q21
    items.append(make_q(
        qid="ch25-ex25-q21", number="21", category="Word Problem",
        score=85, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2019", "2023"],
        en_q=r"A bridge stands perpendicular to the bank of a river. Walking a certain distance along the bank from one end of the bridge, the opposite end of the bridge is seen at an angle of $45^\circ$; walking $400\text{ m}$ further along the bank, that opposite end is seen at an angle of $30^\circ$. Find the length of the bridge.",
        en_given=r"Bridge $AB \perp$ bank $BD$; $\angle ACB = 45^\circ$, $\angle ADB = 30^\circ$, $CD = 400\text{ m}$.",
        en_formula=r"$BC = h\cot 45^\circ = h$; $BD = h\cot 30^\circ = h\sqrt{3}$; $BD - BC = 400$.",
        en_steps=[
            r"Let $AB = h\text{ m}$ be the length of the bridge perpendicular to the straight river bank $BD$. Let $C$ and $D$ be the two points along the bank such that $CD = 400\text{ m}$, $\angle ACB = 45^\circ$, and $\angle ADB = 30^\circ$.",
            r"In right $\triangle ABC$: $$\tan 45^\circ = \frac{h}{BC} \implies 1 = \frac{h}{BC} \implies BC = h$$",
            r"In right $\triangle ABD$: $$\tan 30^\circ = \frac{h}{BD} \implies \frac{1}{\sqrt{3}} = \frac{h}{h + 400} \implies h + 400 = h\sqrt{3}$$",
            r"Solve for $h$ and rationalize the denominator: $$h(\sqrt{3} - 1) = 400 \implies h = \frac{400}{\sqrt{3} - 1} = \frac{400(\sqrt{3} + 1)}{3 - 1} = 200(\sqrt{3} + 1)\text{ m}$$"
        ],
        en_ans=r"Length of the bridge $= 200(\sqrt{3} + 1)\text{ m}$.",
        en_consensus=r"Authentic WBBSE Kose Dekhi 25 Q21! Keep the exact surd form $200(\sqrt{3} + 1)\text{ m}$ as printed in মিলিয়ে দেখি (and optionally note $\approx 546.4\text{ m}$).",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $200(\sqrt{3}+1)$ m; Python verified $400/(\sqrt{3}-1) = 200(\sqrt{3}+1)$.",
        bn_q=r"একটি নদীর পাড়ের সঙ্গে লম্বভাবে একটি সেতু আছে। সেতুটির একটি পাড়ের প্রান্ত থেকে নদীর পাড় ধরে কিছু দূর গেলে সেতুর অপর প্রান্তটি $45^\circ$ কোণে দেখা যায় এবং পাড় ধরে আরও $400$ মিটার দূরে সরে গেলে সেই প্রান্তটি $30^\circ$ কোণে দেখা যায়। সেতুটির দৈর্ঘ্য নির্ণয় করি।",
        bn_given=r"সেতু $AB \perp$ নদীর পাড় $BD$; $\angle ACB = 45^\circ$, $\angle ADB = 30^\circ$, $CD = 400$ মিটার।",
        bn_formula=r"$BC = h\cot 45^\circ = h$; $BD = h\cot 30^\circ = h\sqrt{3}$; $BD - BC = 400$।",
        bn_steps=[
            r"ধরি, নদীর পাড় $BD$-এর উপর লম্ব সেতুটির দৈর্ঘ্য $AB = h$ মিটার। পাড় বরাবর দুটি বিন্দু $C$ ও $D$ এমনভাবে অবস্থিত যাতে $CD = 400$ মিটার, $\angle ACB = 45^\circ$ এবং $\angle ADB = 30^\circ$।",
            r"সমকোণী $\triangle ABC$ থেকে পাই: $$\tan 45^\circ = \frac{h}{BC} \implies 1 = \frac{h}{BC} \implies BC = h$$",
            r"সমকোণী $\triangle ABD$ থেকে পাই: $$\tan 30^\circ = \frac{h}{BD} \implies \frac{1}{\sqrt{3}} = \frac{h}{h + 400} \implies h + 400 = h\sqrt{3}$$",
            r"হরের করণী নিরসন করে পাই: $$h(\sqrt{3} - 1) = 400 \implies h = \frac{400}{\sqrt{3} - 1} = \frac{400(\sqrt{3} + 1)}{3 - 1} = 200(\sqrt{3} + 1)$$ অর্থাৎ সেতুটির দৈর্ঘ্য $= 200(\sqrt{3} + 1)$ মিটার।"
        ],
        bn_ans=r"সেতুটির দৈর্ঘ্য $= 200(\sqrt{3} + 1)$ মিটার।",
        bn_consensus=r"কষে দেখি ২৫-এর ২১ নম্বর অতি গুরুত্বপূর্ণ অঙ্ক। করণী নিরসন করে $200(\sqrt{3}+1)$ মিটার আকারে উত্তর রাখবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $200(\sqrt{3}+1)$ মিটার।",
        diag_scene="two-points-same-side",
        diag_title_en="River Bridge Length from Two Bank Points 400 m Apart (45°, 30°)",
        diag_caption_en=r"Horizontal plan: $h(\sqrt{3}-1) = 400 \implies h = 200(\sqrt{3}+1)\text{ m}$.",
        diag_title_bn="নদীর পাড়ের দুটি বিন্দু থেকে সেতুর দৈর্ঘ্য নির্ণয় (৪৫° ও ৩০°)",
        diag_caption_bn=r"$CD = 400$ মিটার হওয়ায় $h(\sqrt{3}-1) = 400 \implies h = 200(\sqrt{3}+1)$ মিটার।",
        diag_labels={"topLabel": "A (Far End)", "footLabel": "B (Near End)", "p1Label": "C", "p2Label": "D", "angle2": "45°", "angle1": "30°", "height": "200(√3+1) m", "base1": "h", "distBetween": "400 m"},
        py_check="assert isclose(400 / (1/tan(radians(30)) - 1/tan(radians(45))), 200*(sqrt(3)+1))"
    ))

    # Q22
    items.append(make_q(
        qid="ch25-ex25-q22", number="22", category="Word Problem",
        score=86, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2018", "2022"],
        en_q=r"From the roof of a $15\text{ m}$ high house at one end of a park, the foot and the top of a brick-kiln chimney on the other side of the park are seen at an angle of depression of $30^\circ$ and an angle of elevation of $60^\circ$ respectively. Find the height of the brick-kiln chimney and the distance between the brick-kiln and the house.",
        en_given=r"House height $AB = 15\text{ m}$, depression to foot $\angle EAD = 30^\circ$, elevation to top $\angle CAE = 60^\circ$.",
        en_formula=r"Distance $d = AB\cot 30^\circ$; upper height $CE = d\tan 60^\circ$; total chimney height $= 15 + CE$.",
        en_steps=[
            r"Let $AB = 15\text{ m}$ be the house and $CD = H\text{ m}$ be the brick-kiln chimney across the park of width $BD = d\text{ m}$. Draw horizontal line $AE \perp CD$, so $AE = BD = d$ and $ED = AB = 15\text{ m}$.",
            r"In right $\triangle AED$ (angle of depression $\angle EAD = 30^\circ$): $$\tan 30^\circ = \frac{ED}{AE} \implies \frac{1}{\sqrt{3}} = \frac{15}{d} \implies d = 15\sqrt{3}\text{ m}$$",
            r"In right $\triangle AEC$ (angle of elevation $\angle CAE = 60^\circ$): $$\tan 60^\circ = \frac{CE}{AE} \implies \sqrt{3} = \frac{CE}{15\sqrt{3}} \implies CE = 15\sqrt{3} \times \sqrt{3} = 45\text{ m}$$",
            r"Total height of the brick-kiln chimney: $$H = CE + ED = 45 + 15 = 60\text{ m}$$"
        ],
        en_ans=r"Height of the brick-kiln chimney $= 60\text{ m}$; distance between the brick-kiln and the house $= 15\sqrt{3}\text{ m}$.",
        en_consensus=r"Twin of Q11 ($15\text{ m}$ house instead of $16\text{ m}$, yielding $4 \times 15 = 60\text{ m}$ chimney height). Always remember to add $15\text{ m}$ to $45\text{ m}$!",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $60$ m, $15\sqrt{3}$ m; Python verified $d = 15\sqrt{3}$ and $H = 60$.",
        bn_q=r"একটি পার্কের একপ্রান্তে অবস্থিত $15$ মিটার উঁচু একটি বাড়ির ছাদ থেকে পার্কের অপর পারে অবস্থিত একটি ইটভাটার চিমনির পাদদেশ ও অগ্রভাগ যথাক্রমে $30^\circ$ অবনতি কোণ ও $60^\circ$ উন্নতি কোণে দেখা যায়। ইটভাটার চিমনির উচ্চতা এবং ইটভাটা ও বাড়ির মধ্যে দূরত্ব নির্ণয় করি।",
        bn_given=r"বাড়ির উচ্চতা $AB = 15$ মিটার, চিমনির গোড়ার অবনতি কোণ $\angle EAD = 30^\circ$, অগ্রভাগের উন্নতি কোণ $\angle CAE = 60^\circ$।",
        bn_formula=r"দূরত্ব $d = AB\cot 30^\circ$; উপরের অংশ $CE = d\tan 60^\circ$; চিমনির মোট উচ্চতা $= 15 + CE$।",
        bn_steps=[
            r"ধরি, বাড়ি $AB = 15$ মিটার এবং পার্কের অপর পারে অবস্থিত ইটভাটার চিমনি $CD = H$ মিটার, এদের মধ্যবর্তী দূরত্ব $BD = d$ মিটার। $A$ থেকে $AE \perp CD$ অনুভূমিক রেখা টানি, ফলে $AE = BD = d$ এবং $ED = AB = 15$ মিটার।",
            r"সমকোণী $\triangle AED$-এ ($\angle EAD = 30^\circ$): $$\tan 30^\circ = \frac{ED}{AE} \implies \frac{1}{\sqrt{3}} = \frac{15}{d} \implies d = 15\sqrt{3}$$ অর্থাৎ ইটভাটা ও বাড়ির মধ্যে দূরত্ব $= 15\sqrt{3}$ মিটার।",
            r"সমকোণী $\triangle AEC$-এ ($\angle CAE = 60^\circ$): $$\tan 60^\circ = \frac{CE}{AE} \implies \sqrt{3} = \frac{CE}{15\sqrt{3}} \implies CE = 15 \times 3 = 45$$",
            r"অতএব ইটভাটার চিমনির সম্পূর্ণ উচ্চতা: $$H = CE + ED = 45 + 15 = 60$$ অর্থাৎ চিমনির উচ্চতা $= 60$ মিটার।"
        ],
        bn_ans=r"ইটভাটার চিমনির উচ্চতা $= 60$ মিটার এবং ইটভাটা ও বাড়ির মধ্যে দূরত্ব $= 15\sqrt{3}$ মিটার।",
        bn_consensus=r"১১ নম্বর প্রশ্নের অনুরূপ অতি গুরুত্বপূর্ণ অঙ্ক; $CE = 45$ মিটারের সাথে বাড়ির উচ্চতা $15$ মিটার যোগ করে $60$ মিটার লিখবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $60$ মিটার, $15\sqrt{3}$ মিটার।",
        diag_scene="two-towers",
        diag_title_en="15 m House Viewing Brick-Kiln Chimney Across Park (60° Elev, 30° Depr)",
        diag_caption_en=r"$d = 15\cot 30^\circ = 15\sqrt{3}\text{ m}$; upper segment $CE = 45\text{ m} \implies H = 60\text{ m}$.",
        diag_title_bn="১৫ মিটার বাড়ি থেকে পার্কের ওপারের ইটভাটার চিমনি দর্শন",
        diag_caption_bn=r"দূরত্ব $15\sqrt{3}$ মিটার এবং উপরের অংশ $45$ মিটার হওয়ায় চিমনির উচ্চতা $= 60$ মিটার।",
        diag_labels={"height1": "15 m", "height2": "60 m", "base": "15√3 m", "angle1": "60°", "angle2": "30°"},
        py_check="d = 15 / tan(radians(30)); H = 15 + d * tan(radians(60)); assert isclose(d, 15*sqrt(3)) and isclose(H, 60.0)"
    ))

    # Q23
    items.append(make_q(
        qid="ch25-ex25-q23", number="23", category="Word Problem",
        score=91, marks=5, board_slot="Q13 (5M Heights)", pyqs=["2017", "2020", "2025"],
        en_q=r"From an aeroplane, the angles of depression of two consecutive kilometre stones on a straight road are $60^\circ$ and $30^\circ$ respectively. Find the height of the aeroplane: (i) when the two stones are on opposite sides of the aeroplane, and (ii) when the two stones are on the same side of the aeroplane.",
        en_given=r"Distance between consecutive kilometre stones $CD = 1\text{ km} = 1000\text{ m}$; angles of depression $60^\circ$ and $30^\circ$.",
        en_formula=r"(i) Opposite sides: $1000 = h(\cot 60^\circ + \cot 30^\circ)$; (ii) Same side: $1000 = h(\cot 30^\circ - \cot 60^\circ)$.",
        en_steps=[
            r"Two consecutive kilometre stones $C$ and $D$ on a straight road are $1\text{ km} = 1000\text{ m}$ apart. Let $AB = h\text{ m}$ be the height of the aeroplane vertically above $B$ on the road. By alternate interior angles, $\angle ACB = 60^\circ$ and $\angle ADB = 30^\circ$.",
            r"In right $\triangle ABC$: $BC = h\cot 60^\circ = \frac{h}{\sqrt{3}}$. In right $\triangle ABD$: $BD = h\cot 30^\circ = h\sqrt{3}$.",
            r"**(i) When the two kilometre stones are on OPPOSITE sides of the aeroplane:** $$BC + BD = 1000 \implies \frac{h}{\sqrt{3}} + h\sqrt{3} = 1000 \implies \frac{h + 3h}{\sqrt{3}} = 1000 \implies \frac{4h}{\sqrt{3}} = 1000$$ $$h = \frac{1000\sqrt{3}}{4} = 250\sqrt{3}\text{ m}$$",
            r"**(ii) When the two kilometre stones are on the SAME side of the aeroplane:** $$BD - BC = 1000 \implies h\sqrt{3} - \frac{h}{\sqrt{3}} = 1000 \implies \frac{3h - h}{\sqrt{3}} = 1000 \implies \frac{2h}{\sqrt{3}} = 1000$$ $$h = \frac{1000\sqrt{3}}{2} = 500\sqrt{3}\text{ m}$$"
        ],
        en_ans=r"(i) Opposite sides: $250\sqrt{3}\text{ m}$; (ii) Same side: $500\sqrt{3}\text{ m}$.",
        en_consensus=r"Must-Do capstone problem of Kose Dekhi 25 comparing opposite-side ($+$) vs. same-side ($-$) in one problem! Hidden given: consecutive kilometre stones are $1000\text{ m}$ apart.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): (i) $250\sqrt{3}$ m, (ii) $500\sqrt{3}$ m.",
        bn_q=r"একটি উড়োজাহাজ থেকে রাস্তায় পরপর দুটি কিলোমিটার ফলকের অবনতি কোণ যথাক্রমে $60^\circ$ ও $30^\circ$ হলে, উড়োজাহাজটির উচ্চতা নির্ণয় করি, (i) যখন ফলক দুটি উড়োজাহাজের বিপরীত পাশে অবস্থিত, (ii) যখন ফলক দুটি উড়োজাহাজের একই পাশে অবস্থিত।",
        bn_given=r"পরপর দুটি কিলোমিটার ফলকের দূরত্ব $CD = 1$ কিমি $= 1000$ মিটার; অবনতি কোণ যথাক্রমে $60^\circ$ ও $30^\circ$।",
        bn_formula=r"(i) বিপরীত পাশে: $1000 = h(\cot 60^\circ + \cot 30^\circ)$; (ii) একই পাশে: $1000 = h(\cot 30^\circ - \cot 60^\circ)$।",
        bn_steps=[
            r"রাস্তায় পরপর দুটি কিলোমিটার ফলক $C$ ও $D$-এর মধ্যবর্তী দূরত্ব $= 1$ কিমি $= 1000$ মিটার। ধরি, উড়োজাহাজের উচ্চতা $AB = h$ মিটার। একান্তর কোণ অনুসারে $\angle ACB = 60^\circ$ এবং $\angle ADB = 30^\circ$।",
            r"সমকোণী $\triangle ABC$ থেকে পাই $BC = h\cot 60^\circ = \frac{h}{\sqrt{3}}$ এবং সমকোণী $\triangle ABD$ থেকে পাই $BD = h\cot 30^\circ = h\sqrt{3}$।",
            r"**(i) ফলক দুটি উড়োজাহাজের বিপরীত পাশে অবস্থিত হলে:** $$BC + BD = 1000 \implies \frac{h}{\sqrt{3}} + h\sqrt{3} = 1000 \implies \frac{4h}{\sqrt{3}} = 1000 \implies h = 250\sqrt{3}$$ অর্থাৎ উড়োজাহাজের উচ্চতা $= 250\sqrt{3}$ মিটার।",
            r"**(ii) ফলক দুটি উড়োজাহাজের একই পাশে অবস্থিত হলে:** $$BD - BC = 1000 \implies h\sqrt{3} - \frac{h}{\sqrt{3}} = 1000 \implies \frac{2h}{\sqrt{3}} = 1000 \implies h = 500\sqrt{3}$$ অর্থাৎ উড়োজাহাজের উচ্চতা $= 500\sqrt{3}$ মিটার।"
        ],
        bn_ans=r"(i) $250\sqrt{3}$ মিটার; (ii) $500\sqrt{3}$ মিটার।",
        bn_consensus=r"কষে দেখি ২৫-এর চূড়ান্ত অবশ্যপাঠ্য অঙ্ক, যা একই সাথে বিপরীত পার্শ্ব (যোগ) ও একই পার্শ্ব (বিয়োগ) যাচাই করে। মনে রাখবে: পরপর দুটি কিলোমিটার ফলকের দূরত্ব $1000$ মিটার।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: (i) $250\sqrt{3}$ মিটার, (ii) $500\sqrt{3}$ মিটার।",
        diag_scene="two-points-opposite",
        diag_title_en="Aeroplane Above Two Consecutive Kilometre Stones (1000 m Apart)",
        diag_caption_en=r"Opposite sides give $h = 250\sqrt{3}\text{ m}$ ($BC+BD = 1000\text{ m}$); same side gives $h = 500\sqrt{3}\text{ m}$ ($BD-BC = 1000\text{ m}$).",
        diag_title_bn="পরপর দুটি কিলোমিটার ফলকের উপরে উড়োজাহাজের উচ্চতা (৬০° ও ৩০°)",
        diag_caption_bn=r"বিপরীত পাশে $h = 250\sqrt{3}$ মিটার এবং একই পাশে $h = 500\sqrt{3}$ মিটার (মোট ব্যবধান $1000$ মিটার)।",
        diag_labels={"topLabel": "A (Plane)", "footLabel": "B", "p1Label": "C (Stone 1)", "p2Label": "D (Stone 2)", "angle1": "60°", "angle2": "30°", "height": "250√3 / 500√3 m", "base1": "h/√3", "base2": "h√3"},
        py_check="h1 = 1000/(1/tan(radians(60))+1/tan(radians(30))); h2 = 1000/(1/tan(radians(30))-1/tan(radians(60))); assert isclose(h1, 250*sqrt(3)) and isclose(h2, 500*sqrt(3))"
    ))

    # Q24(A) — All 5 MCQs
    items.append(make_q(
        qid="ch25-ex25-q24a", number="24(A)", category="MCQ",
        score=82, marks=1, board_slot="Q1 (1M MCQ)", pyqs=["2017", "2019", "2022", "2024"],
        en_q=(
            r"**Multiple Choice Questions (MCQ) — Solve all 5 sub-parts:**" "\n"
            r"(i) From a point on a field, the angle of elevation of the top of a mobile tower is $60^\circ$ and the distance of the point from the foot of the tower is $10\text{ m}$. The height of the tower is: (a) $10\text{ m}$  (b) $10\sqrt{3}\text{ m}$  (c) $\frac{10}{\sqrt{3}}\text{ m}$  (d) $100\text{ m}$" "\n"
            r"(ii) In a right-angled triangle with vertical side $5\text{ m}$ and horizontal base $5\sqrt{3}\text{ m}$, the angle of elevation $\theta$ opposite the $5\text{ m}$ side is: (a) $30^\circ$  (b) $45^\circ$  (c) $60^\circ$  (d) $75^\circ$" "\n"
            r"(iii) The angle at which a box lying on the ground is seen from the roof of a three-storey house such that the height of the house equals the distance of the box from the house is: (a) $15^\circ$  (b) $30^\circ$  (c) $45^\circ$  (d) $60^\circ$" "\n"
            r"(iv) The height of a tower is $100\sqrt{3}\text{ m}$. The angle of elevation of the top of the tower from a point $100\text{ m}$ away from its foot is: (a) $30^\circ$  (b) $45^\circ$  (c) $60^\circ$  (d) None of these" "\n"
            r"(v) If the length of the shadow of a post on horizontal ground is $\sqrt{3}$ times the height of the post, the angle of elevation of the Sun is: (a) $30^\circ$  (b) $45^\circ$  (c) $60^\circ$  (d) None of these"
        ),
        en_given=r"Five standard right-triangle elevation/depression MCQ problems using $\tan 30^\circ = \frac{1}{\sqrt{3}}$, $\tan 45^\circ = 1$, $\tan 60^\circ = \sqrt{3}$.",
        en_formula=r"$\tan\theta = \frac{\text{Perpendicular (Height)}}{\text{Base (Horizontal Distance)}}$.",
        en_steps=[
            r"**(i)** $\tan 60^\circ = \frac{h}{10} \implies \sqrt{3} = \frac{h}{10} \implies h = 10\sqrt{3}\text{ m}$ $\implies$ **(b)**.",
            r"**(ii)** $\tan\theta = \frac{5}{5\sqrt{3}} = \frac{1}{\sqrt{3}} = \tan 30^\circ \implies \theta = 30^\circ$ $\implies$ **(a)**.",
            r"**(iii)** Height $=$ Distance $\implies \tan\theta = \frac{h}{h} = 1 = \tan 45^\circ \implies \theta = 45^\circ$ $\implies$ **(c)**.",
            r"**(iv)** $\tan\theta = \frac{100\sqrt{3}}{100} = \sqrt{3} = \tan 60^\circ \implies \theta = 60^\circ$ $\implies$ **(c)**.",
            r"**(v)** Shadow $= \sqrt{3} \times \text{Height} \implies \tan\theta = \frac{h}{\sqrt{3}h} = \frac{1}{\sqrt{3}} = \tan 30^\circ \implies \theta = 30^\circ$ $\implies$ **(a)**."
        ],
        en_ans=r"(i) **(b)** $10\sqrt{3}\text{ m}$; (ii) **(a)** $30^\circ$; (iii) **(c)** $45^\circ$; (iv) **(c)** $60^\circ$; (v) **(a)** $30^\circ$.",
        en_consensus=r"High-frequency Madhyamik Q1 MCQ bank directly from Kose Dekhi 25 Q24(A). Trap in (v): shadow is $\sqrt{3}$ times height, so $\tan\theta = \frac{1}{\sqrt{3}}$ ($30^\circ$), NOT $60^\circ$!",
        en_audit=r"All 5 options match মিলিয়ে দেখি (p. 377) verbatim: (i) b, (ii) a, (iii) c, (iv) c, (v) a.",
        bn_q=(
            r"**বহুবিকল্পীয় প্রশ্ন (M.C.Q.) — ৫টি উপপ্রশ্নের সম্পূর্ণ সমাধান:**" "\n"
            r"(i) মাঠের উপর একটি বিন্দু থেকে মোবাইল টাওয়ারের চূড়ার উন্নতি কোণ $60^\circ$ এবং টাওয়ারের গোড়া থেকে ওই বিন্দুর দূরত্ব $10$ মিটার। টাওয়ারের উচ্চতা: (a) $10$ মিটার  (b) $10\sqrt{3}$ মিটার  (c) $\frac{10}{\sqrt{3}}$ মিটার  (d) $100$ মিটার" "\n"
            r"(ii) একটি সমকোণী ত্রিভুজের লম্ব $5$ মিটার ও ভূমি $5\sqrt{3}$ মিটার হলে, উন্নতি কোণ $\theta$-এর মান: (a) $30^\circ$  (b) $45^\circ$  (c) $60^\circ$  (d) $75^\circ$" "\n"
            r"(iii) তিনতলা বাড়ির ছাদ থেকে মাটিতে পড়ে থাকা একটি বাক্সকে যত কোণে দেখলে বাড়ির উচ্চতা ও বাড়ি থেকে বাক্সটির দূরত্ব সমান হয় তা হলো: (a) $15^\circ$  (b) $30^\circ$  (c) $45^\circ$  (d) $60^\circ$" "\n"
            r"(iv) একটি টাওয়ারের উচ্চতা $100\sqrt{3}$ মিটার। টাওয়ারের পাদবিন্দু থেকে $100$ মিটার দূরে একটি বিন্দু থেকে টাওয়ারের চূড়ার উন্নতি কোণ: (a) $30^\circ$  (b) $45^\circ$  (c) $60^\circ$  (d) কোনোটিই নয়" "\n"
            r"(v) একটি পোস্টের ভূমিতলে ছায়ার দৈর্ঘ্য পোস্টের উচ্চতার $\sqrt{3}$ গুণ হলে, সূর্যের উন্নতি কোণ: (a) $30^\circ$  (b) $45^\circ$  (c) $60^\circ$  (d) কোনোটিই নয়"
        ),
        bn_given=r"পাঁচটি সমকোণী ত্রিভুজভিত্তিক বহুবিকল্পীয় প্রশ্ন ($\tan 30^\circ = \frac{1}{\sqrt{3}}$, $\tan 45^\circ = 1$, $\tan 60^\circ = \sqrt{3}$)।",
        bn_formula=r"$\tan\theta = \frac{p}{b}$ (লম্ব ও ভূমির অনুপাত)।",
        bn_steps=[
            r"**(i)** $\tan 60^\circ = \frac{h}{10} \implies \sqrt{3} = \frac{h}{10} \implies h = 10\sqrt{3}$ মিটার $\implies$ সঠিক উত্তর **(b)**।",
            r"**(ii)** $\tan\theta = \frac{5}{5\sqrt{3}} = \frac{1}{\sqrt{3}} = \tan 30^\circ \implies \theta = 30^\circ$ $\implies$ সঠিক উত্তর **(a)**।",
            r"**(iii)** উচ্চতা $=$ দূরত্ব $\implies \tan\theta = \frac{h}{h} = 1 = \tan 45^\circ \implies \theta = 45^\circ$ $\implies$ সঠিক উত্তর **(c)**।",
            r"**(iv)** $\tan\theta = \frac{100\sqrt{3}}{100} = \sqrt{3} = \tan 60^\circ \implies \theta = 60^\circ$ $\implies$ সঠিক উত্তর **(c)**।",
            r"**(v)** ছায়া $= \sqrt{3} \times$ উচ্চতা $\implies \tan\theta = \frac{h}{\sqrt{3}h} = \frac{1}{\sqrt{3}} = \tan 30^\circ \implies \theta = 30^\circ$ $\implies$ সঠিক উত্তর **(a)**।"
        ],
        bn_ans=r"(i) **(b)** $10\sqrt{3}$ মিটার; (ii) **(a)** $30^\circ$; (iii) **(c)** $45^\circ$; (iv) **(c)** $60^\circ$; (v) **(a)** $30^\circ$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১ (MCQ)-এর অত্যন্ত সম্ভাব্য ৫টি প্রশ্ন। (v) নম্বরে সতর্কতা: ছায়া উচ্চতার $\sqrt{3}$ গুণ, তাই $\tan\theta = \frac{1}{\sqrt{3}} \implies 30^\circ$।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে ৫টি উত্তরই হুবহু মিলেছে: (i) b, (ii) a, (iii) c, (iv) c, (v) a।",
        diag_scene="right-triangle",
        diag_title_en="Q24(A)(ii) Reference Right Triangle (Height 5 m, Base 5√3 m)",
        diag_caption_en=r"Visual for Q24(A)(ii): $\tan\theta = \frac{5}{5\sqrt{3}} = \frac{1}{\sqrt{3}} \implies \theta = 30^\circ$ (and analogous $\tan\theta$ ratios for all 5 MCQs).",
        diag_title_bn="প্রশ্ন ২৪(A)(ii)-এর সমকোণী ত্রিভুজ (লম্ব ৫ মিটার, ভূমি ৫√৩ মিটার)",
        diag_caption_bn=r"২৪(A)(ii)-এ $\tan\theta = \frac{5}{5\sqrt{3}} = \frac{1}{\sqrt{3}} \implies \theta = 30^\circ$ এবং একইভাবে ৫টি MCQ সমাধান।",
        diag_labels={"topLabel": "A", "footLabel": "B", "p1Label": "C", "angle1": "θ = 30°", "height": "5 m", "base": "5√3 m"},
        py_check="assert isclose(10*tan(radians(60)), 10*sqrt(3)) and isclose(degrees(math.atan(5/(5*sqrt(3)))), 30.0) and isclose(degrees(math.atan(1)), 45.0) and isclose(degrees(math.atan(sqrt(3))), 60.0) and isclose(degrees(math.atan(1/sqrt(3))), 30.0)"
    ))

    # Q24(B) — True/False
    items.append(make_q(
        qid="ch25-ex25-q24b", number="24(B)", category="True/False",
        score=68, marks=1, board_slot="Q3 (1M T/F)", pyqs=["2018", "2023"],
        en_q=(
            r"**Write whether the following statements are True or False:**" "\n"
            r"(i) In $\triangle ABC$, if $\angle B = 90^\circ$ and $AB = BC$, then $\angle C = 60^\circ$." "\n"
            r"(ii) $PQ$ is the height of a house and $QR$ is the horizontal ground. The angle of depression of point $R$ from point $P$ is $\angle SPR$; therefore, $\angle SPR = \angle PRQ$."
        ),
        en_given=r"(i) Right isosceles triangle $ABC$ ($AB = BC, \angle B = 90^\circ$); (ii) Horizontal ray $PS \parallel QR$ with transversal $PR$.",
        en_formula=r"(i) $\tan C = \frac{AB}{BC} = 1 \implies \angle C = 45^\circ$; (ii) Alternate interior angles between parallel lines are equal.",
        en_steps=[
            r"**(i)** In right $\triangle ABC$ ($\angle B = 90^\circ$), since $AB = BC$, we have $\tan C = \frac{AB}{BC} = 1 = \tan 45^\circ \implies \angle C = 45^\circ \neq 60^\circ$. Hence statement (i) is **False**.",
            r"**(ii)** The horizontal line of sight $PS$ from $P$ is parallel to the horizontal ground $QR$ ($PS \parallel QR$), and the line of sight $PR$ acts as a transversal. Therefore, the alternate interior angles are equal: $\angle SPR = \angle PRQ$. Hence statement (ii) is **True**."
        ],
        en_ans=r"(i) **False**; (ii) **True**.",
        en_consensus=r"Core conceptual True/False pair for Q3 (1M): tests isosceles right triangle angle ($45^\circ$) and the foundational alternate-interior-angle identity for depression.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): (i) মিথ্যা (False), (ii) সত্য (True).",
        bn_q=(
            r"**নীচের বিবৃতিগুলি সত্য না মিথ্যা লিখি:**" "\n"
            r"(i) $\triangle ABC$-এর $\angle B = 90^\circ$, $AB = BC$ হলে, $\angle C = 60^\circ$।" "\n"
            r"(ii) $PQ$ একটি বাড়ির উচ্চতা, $QR$ ভূমি। $P$ বিন্দু থেকে $R$ বিন্দুর অবনতি কোণ $\angle SPR$; সুতরাং, $\angle SPR = \angle PRQ$।"
        ),
        bn_given=r"(i) সমকোণী $\triangle ABC$-এ $\angle B = 90^\circ, AB = BC$; (ii) অনুভূমিক দৃষ্টিরেখা $PS \parallel QR$ এবং ছেদক $PR$।",
        bn_formula=r"(i) $\tan C = \frac{AB}{BC} = 1 \implies \angle C = 45^\circ$; (ii) সমান্তরাল সরলরেখার একান্তর কোণ পরস্পর সমান।",
        bn_steps=[
            r"**(i)** $\triangle ABC$-এ $\angle B = 90^\circ$ এবং $AB = BC$ হওয়ায় $\tan C = \frac{AB}{BC} = 1 = \tan 45^\circ \implies \angle C = 45^\circ \neq 60^\circ$। সুতরাং বিবৃতিটি **মিথ্যা**।",
            r"**(ii)** $P$ বিন্দু দিয়ে অঙ্কিত অনুভূমিক রেখা $PS$ ভূমি $QR$-এর সমান্তরাল ($PS \parallel QR$) এবং $PR$ এদের ছেদক। তাই একান্তর কোণ হিসেবে $\angle SPR = \angle PRQ$। সুতরাং বিবৃতিটি **সত্য**।"
        ],
        bn_ans=r"(i) **মিথ্যা**; (ii) **সত্য**।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৩ (সত্য/মিথ্যা)-এর মৌলিক ধারণা যাচাই: সমদ্বিবাহু সমকোণী ত্রিভুজের সূক্ষ্মকোণ $45^\circ$ এবং অবনতি কোণ $=$ একান্তর উন্নতি কোণ।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: (i) মিথ্যা, (ii) সত্য।",
        diag_scene="depression-two-objects",
        diag_title_en="Q24(B)(ii) Angle of Depression Equals Alternate Elevation (∠SPR = ∠PRQ)",
        diag_caption_en=r"Horizontal ray $PS \parallel QR$ makes $\angle SPR = \angle PRQ$ (alternate interior angles), proving statement (ii) True.",
        diag_title_bn="প্রশ্ন ২৪(B)(ii)-এ অবনতি কোণ = একান্তর উন্নতি কোণ",
        diag_caption_bn=r"অনুভূমিক রেখা $PS \parallel QR$ হওয়ায় একান্তর কোণ $\angle SPR = \angle PRQ$ (সত্য)।",
        diag_labels={"topLabel": "P", "footLabel": "Q", "p1Label": "R", "p2Label": "Ground", "angle1": "∠SPR = ∠PRQ", "angle2": "∠PRQ", "height": "PQ", "base1": "QR", "distBetween": " "},
        py_check="assert degrees(math.atan(1)) == 45.0 and 45.0 != 60.0"
    ))

    # Q24(C) — Fill in Blanks
    items.append(make_q(
        qid="ch25-ex25-q24c", number="24(C)", category="Fill in Blanks",
        score=72, marks=1, board_slot="Q2 (1M Fill)", pyqs=["2017", "2020", "2024"],
        en_q=(
            r"**Fill in the blanks:**" "\n"
            r"(i) When the angle of elevation of the Sun increases from $30^\circ$ to $60^\circ$, the length of the shadow of a post _____ (decreases / increases)." "\n"
            r"(ii) When the angle of elevation of the Sun is $45^\circ$, the length of a post and the length of its shadow will be _____." "\n"
            r"(iii) When the angle of elevation of the Sun is _____ $45^\circ$, the length of the shadow of a pillar is less than the height of the pillar."
        ),
        en_given=r"Shadow length $s = h\cot\theta$ is a strictly decreasing function of $\theta \in (0^\circ, 90^\circ)$.",
        en_formula=r"$s = h\cot\theta$: at $\theta = 45^\circ$, $s = h$; for $\theta > 45^\circ$, $\cot\theta < 1 \implies s < h$.",
        en_steps=[
            r"**(i)** Shadow length $s = h\cot\theta$. As $\theta$ increases from $30^\circ$ to $60^\circ$, $\cot\theta$ decreases from $\sqrt{3}$ to $\frac{1}{\sqrt{3}}$, so the shadow length **decreases** (হ্রাস).",
            r"**(ii)** At $\theta = 45^\circ$, $\tan 45^\circ = 1 \implies \frac{\text{Height}}{\text{Shadow}} = 1 \implies \text{Height} = \text{Shadow}$, so they are **equal** (সমান).",
            r"**(iii)** For shadow $s < h$, we need $h\cot\theta < h \implies \cot\theta < 1 = \cot 45^\circ \implies \theta > 45^\circ$, i.e., **greater than** (বেশি) $45^\circ$."
        ],
        en_ans=r"(i) **decreases**; (ii) **equal**; (iii) **greater than**.",
        en_consensus=r"Frequently repeated Q2 (1M Fill-in-Blanks) trio testing monotonic behavior of shadow $s = h\cot\theta$ around the pivot angle $45^\circ$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): (i) হ্রাস (decreases), (ii) সমান (equal), (iii) বেশি (greater than).",
        bn_q=(
            r"**শূন্যস্থান পূরণ করি:**" "\n"
            r"(i) সূর্যের উন্নতি কোণ $30^\circ$ থেকে বৃদ্ধি পেয়ে $60^\circ$ হলে, একটি পোস্টের ছায়ার দৈর্ঘ্য _____ পায়। (হ্রাস/বৃদ্ধি)" "\n"
            r"(ii) সূর্যের উন্নতি কোণ $45^\circ$ হলে, একটি পোস্টের দৈর্ঘ্য ও তার ছায়ার দৈর্ঘ্য _____ হবে।" "\n"
            r"(iii) যখন সূর্যের উন্নতি কোণ $45^\circ$-এর _____ তখন একটি স্তম্ভের ছায়ার দৈর্ঘ্য স্তম্ভের উচ্চতা থেকে কম।"
        ),
        bn_given=r"ছায়ার দৈর্ঘ্য $s = h\cot\theta$, যা $0^\circ < \theta < 90^\circ$ পরিসরে কোণ বৃদ্ধির সাথে ক্রমহ্রাসমান।",
        bn_formula=r"$s = h\cot\theta$: $\theta = 45^\circ$ হলে $s = h$ এবং $\theta > 45^\circ$ হলে $s < h$।",
        bn_steps=[
            r"**(i)** ছায়ার দৈর্ঘ্য $s = h\cot\theta$। সূর্যের উন্নতি কোণ $30^\circ$ থেকে বেড়ে $60^\circ$ হলে ছায়ার দৈর্ঘ্য $h\sqrt{3}$ থেকে কমে $\frac{h}{\sqrt{3}}$ হয়, অর্থাৎ **হ্রাস** পায়।",
            r"**(ii)** সূর্যের উন্নতি কোণ $45^\circ$ হলে $\tan 45^\circ = 1 \implies$ পোস্টের দৈর্ঘ্য $=$ ছায়ার দৈর্ঘ্য, অর্থাৎ **সমান** হবে।",
            r"**(iii)** ছায়ার দৈর্ঘ্য $<$ উচ্চতা হলে $\tan\theta > 1 = \tan 45^\circ \implies \theta > 45^\circ$, অর্থাৎ $45^\circ$-এর **বেশি**।"
        ],
        bn_ans=r"(i) **হ্রাস**; (ii) **সমান**; (iii) **বেশি**।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ২ (শূন্যস্থান পূরণ)-এর অতি পরিচিত তিনটি প্রশ্ন; $45^\circ$ কোণকে ভিত্তি ধরে ছায়া ও উচ্চতার সম্পর্ক মনে রাখবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: (i) হ্রাস, (ii) সমান, (iii) বেশি।",
        diag_scene="two-points-same-side",
        diag_title_en="Shadow Length Decreases as Sun Elevation Increases (30° to 60°)",
        diag_caption_en=r"$s = h\cot\theta$: as $\theta$ increases ($30^\circ \to 45^\circ \to 60^\circ$), shadow shrinks ($h\sqrt{3} \to h \to h/\sqrt{3}$).",
        diag_title_bn="উন্নতি কোণ বৃদ্ধির সাথে ছায়ার দৈর্ঘ্য হ্রাস (৩০° থেকে ৬০°)",
        diag_caption_bn=r"কোণ $30^\circ \to 45^\circ \to 60^\circ$ বাড়লে ছায়ার দৈর্ঘ্য $h\sqrt{3} \to h \to h/\sqrt{3}$ কমে।",
        diag_labels={"topLabel": "A", "footLabel": "B", "p1Label": "C (60°)", "p2Label": "D (30°)", "angle2": "60°", "angle1": "30°", "height": "h", "base1": "h/√3", "distBetween": "Shadow drops"},
        py_check="assert 1/tan(radians(60)) < 1/tan(radians(45)) < 1/tan(radians(30)) and isclose(1/tan(radians(45)), 1.0)"
    ))

    # Q25(i)
    items.append(make_q(
        qid="ch25-ex25-q25i", number="25(i)", category="Short Answer (VSA)",
        score=76, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2018", "2023"],
        en_q=r"If the angle of elevation of a kite is $60^\circ$ and the length of the taut string is $20\sqrt{3}\text{ m}$, calculate the height of the kite above the ground.",
        en_given=r"String length (hypotenuse) $AC = 20\sqrt{3}\text{ m}$, angle of elevation $\angle ACB = 60^\circ$.",
        en_formula=r"$\sin 60^\circ = \frac{AB}{AC} = \frac{\sqrt{3}}{2}$.",
        en_steps=[
            r"Let $AB = h\text{ m}$ be the height of the kite above the ground and $AC = 20\sqrt{3}\text{ m}$ be the length of the string with $\angle ACB = 60^\circ$.",
            r"In right $\triangle ABC$: $$\sin 60^\circ = \frac{h}{20\sqrt{3}} \implies \frac{\sqrt{3}}{2} = \frac{h}{20\sqrt{3}}$$",
            r"Solve for $h$: $$h = \frac{20\sqrt{3} \times \sqrt{3}}{2} = 10 \times 3 = 30\text{ m}$$"
        ],
        en_ans=r"Height of the kite above the ground $= 30\text{ m}$.",
        en_consensus=r"High-priority 2-mark Q4 SA! Clean integer output via $\sqrt{3} \times \sqrt{3} = 3$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $30$ m; Python verified $20\sqrt{3}\sin 60^\circ = 30$.",
        bn_q=r"একটি ঘুড়ির উন্নতি কোণ $60^\circ$ এবং সুতোর দৈর্ঘ্য $20\sqrt{3}$ মিটার হলে, ঘুড়িটি মাটি থেকে কত উচ্চতায় আছে হিসাব করি।",
        bn_given=r"সুতোর দৈর্ঘ্য (অতিভুজ) $AC = 20\sqrt{3}$ মিটার, উন্নতি কোণ $\angle ACB = 60^\circ$।",
        bn_formula=r"$\sin 60^\circ = \frac{AB}{AC} = \frac{\sqrt{3}}{2}$।",
        bn_steps=[
            r"ধরি, মাটি থেকে ঘুড়িটির উচ্চতা $AB = h$ মিটার এবং সুতোর দৈর্ঘ্য $AC = 20\sqrt{3}$ মিটার, যেখানে $\angle ACB = 60^\circ$।",
            r"সমকোণী $\triangle ABC$ থেকে পাই: $$\sin 60^\circ = \frac{h}{20\sqrt{3}} \implies \frac{\sqrt{3}}{2} = \frac{h}{20\sqrt{3}}$$",
            r"অতএব, $h = \frac{20\sqrt{3} \times \sqrt{3}}{2} = 10 \times 3 = 30$ মিটার।"
        ],
        bn_ans=r"ঘুড়িটি মাটি থেকে $30$ মিটার উচ্চতায় আছে।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অতি গুরুত্বপূর্ণ সংক্ষিপ্ত প্রশ্ন।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $30$ মিটার।",
        diag_scene="single-tower",
        diag_title_en="Kite on 20√3 m String at 60° Elevation (Height 30 m)",
        diag_caption_en=r"$h = 20\sqrt{3}\sin 60^\circ = 20\sqrt{3} \times \frac{\sqrt{3}}{2} = 30\text{ m}$.",
        diag_title_bn="২০√৩ মিটার সুতোয় ঘুড়ির উচ্চতা (৬০° উন্নতি কোণ)",
        diag_caption_bn=r"$h = 20\sqrt{3}\sin 60^\circ = 30$ মিটার।",
        diag_labels={"topLabel": "A (Kite)", "footLabel": "B", "p1Label": "C", "angle1": "60°", "height": "30 m", "base": "BC", "hypotenuse": "20√3 m"},
        py_check="assert isclose(20 * sqrt(3) * sin(radians(60)), 30.0)"
    ))

    # Q25(ii)
    items.append(make_q(
        qid="ch25-ex25-q25ii", number="25(ii)", category="Short Answer (VSA)",
        score=71, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2019"],
        en_q=r"In a right-angled triangular field $ABC$, the hypotenuse $AC = 100\text{ m}$ and side $AB = 50\sqrt{3}\text{ m}$. Find the value of $\angle C$.",
        en_given=r"Right $\triangle ABC$ ($\angle B = 90^\circ$), hypotenuse $AC = 100\text{ m}$, opposite side $AB = 50\sqrt{3}\text{ m}$.",
        en_formula=r"$\sin C = \frac{AB}{AC}$.",
        en_steps=[
            r"In right-angled $\triangle ABC$ with hypotenuse $AC = 100\text{ m}$, the right angle is $\angle B = 90^\circ$, and $AB = 50\sqrt{3}\text{ m}$ is the side opposite to $\angle C$.",
            r"Apply the sine ratio for $\angle C$: $$\sin C = \frac{AB}{AC} = \frac{50\sqrt{3}}{100} = \frac{\sqrt{3}}{2}$$",
            r"Since $\sin 60^\circ = \frac{\sqrt{3}}{2}$, we obtain $\angle C = 60^\circ$."
        ],
        en_ans=r"$\angle C = 60^\circ$.",
        en_consensus=r"Clean 2-mark Q4 inverse-sine problem; verify which side is opposite $\angle C$ ($AB$, not $BC$).",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $60^\circ$; Python verified $\arcsin(50\sqrt{3}/100) = 60^\circ$.",
        bn_q=r"একটি সমকোণী ত্রিভুজাকারক্ষেত্র $ABC$-এর অতিভুজ $AC$-এর দৈর্ঘ্য $100$ মিটার এবং $AB = 50\sqrt{3}$ মিটার হলে, $\angle C$-এর মান নির্ণয় করি।",
        bn_given=r"সমকোণী $\triangle ABC$-এর অতিভুজ $AC = 100$ মিটার ($\angle B = 90^\circ$) এবং $AB = 50\sqrt{3}$ মিটার।",
        bn_formula=r"$\sin C = \frac{AB}{AC}$।",
        bn_steps=[
            r"সমকোণী $\triangle ABC$-এর অতিভুজ $AC$ হওয়ায় $\angle B = 90^\circ$ এবং $\angle C$-এর বিপরীত বাহু (লম্ব) $= AB = 50\sqrt{3}$ মিটার।",
            r"সুতরাং, $$\sin C = \frac{AB}{AC} = \frac{50\sqrt{3}}{100} = \frac{\sqrt{3}}{2}$$",
            r"যেহেতু $\sin 60^\circ = \frac{\sqrt{3}}{2}$, তাই $\angle C = 60^\circ$।"
        ],
        bn_ans=r"$\angle C = 60^\circ$।",
        bn_consensus=r"২ নম্বরের পরিচ্ছন্ন সংক্ষিপ্ত প্রশ্ন; $\angle C$-এর বিপরীত বাহু $AB$ হওয়ায় $\sin C$ ব্যবহার করতে হবে।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $60^\circ$।",
        diag_scene="right-triangle",
        diag_title_en="Right Triangle ABC with Hypotenuse 100 m and AB = 50√3 m",
        diag_caption_en=r"$\sin C = \frac{AB}{AC} = \frac{50\sqrt{3}}{100} = \frac{\sqrt{3}}{2} \implies \angle C = 60^\circ$.",
        diag_title_bn="সমকোণী ত্রিভুজ ABC-এ AC = ১০০ মিটার ও AB = ৫০√৩ মিটার",
        diag_caption_bn=r"$\sin C = \frac{50\sqrt{3}}{100} = \frac{\sqrt{3}}{2} \implies \angle C = 60^\circ$।",
        diag_labels={"topLabel": "A", "footLabel": "B", "p1Label": "C", "angle1": "60°", "height": "50√3 m", "base": "BC", "hypotenuse": "100 m"},
        py_check="assert isclose(degrees(math.asin(50*sqrt(3)/100)), 60.0)"
    ))

    # Q25(iii)
    items.append(make_q(
        qid="ch25-ex25-q25iii", number="25(iii)", category="Short Answer (VSA)",
        score=74, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2020"],
        en_q=r"A tree breaks in a storm and its top touches the ground in such a way that the distance of the top from the foot of the tree equals its remaining standing height. Calculate the angle that the broken top of the tree makes with the ground.",
        en_given=r"In right $\triangle BCD$, standing height $BC =$ ground distance $CD = x$.",
        en_formula=r"$\tan\theta = \frac{BC}{CD} = 1 \implies \theta = 45^\circ$.",
        en_steps=[
            r"Let the remaining standing height of the broken tree be $BC = x$ and the horizontal distance from the foot $C$ to the point $D$ where the top touches the ground be $CD = x$.",
            r"Let $\angle BDC = \theta$ be the angle made by the bent upper portion $BD$ with the horizontal ground $CD$.",
            r"In right-angled $\triangle BCD$: $$\tan\theta = \frac{BC}{CD} = \frac{x}{x} = 1 = \tan 45^\circ \implies \theta = 45^\circ$$"
        ],
        en_ans=r"The broken top of the tree makes an angle of $45^\circ$ with the ground.",
        en_consensus=r"Compact 2-mark broken-tree variation frequently chosen for Madhyamik Q4.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $45^\circ$; Python verified $\arctan(1) = 45^\circ$.",
        bn_q=r"ঝড়ে একটি গাছ মচকে গিয়ে তার অগ্রভাগ এমনভাবে ভূমি স্পর্শ করেছে যে গাছটির অগ্রভাগ থেকে গোড়ার দূরত্ব এবং বর্তমান উচ্চতা সমান। গাছটির অগ্রভাগ ভূমির সাথে কত কোণ করেছে হিসাব করি।",
        bn_given=r"সমকোণী $\triangle BCD$-এ বর্তমান দণ্ডায়মান উচ্চতা $BC =$ গোড়া থেকে দূরত্ব $CD = x$।",
        bn_formula=r"$\tan\theta = \frac{BC}{CD} = 1 \implies \theta = 45^\circ$।",
        bn_steps=[
            r"ধরি, গাছটির বর্তমান দণ্ডায়মান উচ্চতা $BC = x$ এবং গোড়া $C$ থেকে অগ্রভাগের স্পর্শবিন্দু $D$-এর দূরত্ব $CD = x$।",
            r"ধরি, গাছটির ভাঙা অগ্রভাগ $BD$ ভূমির সাথে $\angle BDC = \theta$ কোণ উৎপন্ন করেছে।",
            r"সমকোণী $\triangle BCD$ থেকে পাই: $$\tan\theta = \frac{BC}{CD} = \frac{x}{x} = 1 = \tan 45^\circ \implies \theta = 45^\circ$$"
        ],
        bn_ans=r"গাছটির অগ্রভাগ ভূমির সাথে $45^\circ$ কোণ করেছে।",
        bn_consensus=r"২ নম্বরের জন্য অত্যন্ত উপযোগী ভাঙা গাছের সংক্ষিপ্ত সমস্যা।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $45^\circ$।",
        diag_scene="broken-tree",
        diag_title_en="Broken Tree with Equal Standing Height and Base Distance (45°)",
        diag_caption_en=r"Since $BC = CD = x$, right $\triangle BCD$ is isosceles, giving $\angle BDC = 45^\circ$.",
        diag_title_bn="ভাঙা গাছের বর্তমান উচ্চতা ও গোড়ার দূরত্ব সমান (৪৫° কোণ)",
        diag_caption_bn=r"$BC = CD = x$ হওয়ায় $\tan\theta = 1 \implies \theta = 45^\circ$।",
        diag_labels={"angle1": "45°", "standing": "x", "broken": "x√2", "base": "x"},
        py_check="assert isclose(degrees(math.atan(1.0)), 45.0)"
    ))

    # Q25(iv)
    items.append(make_q(
        qid="ch25-ex25-q25iv", number="25(iv)", category="Short Answer (VSA)",
        score=87, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2017", "2022", "2024"],
        en_q=r"In a right-angled triangle $ABC$ with $\angle B = 90^\circ$, $D$ is a point on side $AB$ such that $AB : BC : BD = \sqrt{3} : 1 : 1$. Find the value of $\angle ACD$.",
        en_given=r"$\angle B = 90^\circ$, $D$ lies on $AB$, $AB : BC : BD = \sqrt{3} : 1 : 1$.",
        en_formula=r"$\angle ACD = \angle ACB - \angle DCB$; compute both via $\tan$.",
        en_steps=[
            r"Since $AB : BC : BD = \sqrt{3} : 1 : 1$, let $AB = \sqrt{3}k$, $BC = k$, and $BD = k$ (where $k > 0$).",
            r"In right-angled $\triangle ABC$: $$\tan(\angle ACB) = \frac{AB}{BC} = \frac{\sqrt{3}k}{k} = \sqrt{3} = \tan 60^\circ \implies \angle ACB = 60^\circ$$",
            r"In right-angled $\triangle DBC$: $$\tan(\angle DCB) = \frac{BD}{BC} = \frac{k}{k} = 1 = \tan 45^\circ \implies \angle DCB = 45^\circ$$",
            r"Since point $D$ lies between $A$ and $B$, subtract the two angles: $$\angle ACD = \angle ACB - \angle DCB = 60^\circ - 45^\circ = 15^\circ$$"
        ],
        en_ans=r"$\angle ACD = 15^\circ$.",
        en_consensus=r"Star 2-mark Q4 Board Favourite in Chapter 25! Express all three sides using a common proportional constant $k > 0$, then subtract $60^\circ - 45^\circ = 15^\circ$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $15^\circ$; Python verified $\arctan(\sqrt{3}) - \arctan(1) = 15^\circ$.",
        bn_q=r"$ABC$ সমকোণী ত্রিভুজ $\angle B = 90^\circ$, $AB$-র উপর $D$ এমন একটি বিন্দু যে $AB : BC : BD = \sqrt{3} : 1 : 1$, $\angle ACD$-এর মান নির্ণয় করি।",
        bn_given=r"$\angle B = 90^\circ$, $AB$ বাহুর উপর $D$ বিন্দু অবস্থিত এবং $AB : BC : BD = \sqrt{3} : 1 : 1$।",
        bn_formula=r"$\angle ACD = \angle ACB - \angle DCB$।",
        bn_steps=[
            r"ধরি, $AB = \sqrt{3}k$, $BC = k$ এবং $BD = k$ (যেখানে $k > 0$ একটি আনুপাতিক ধ্রুবক)।",
            r"সমকোণী $\triangle ABC$ থেকে পাই: $$\tan(\angle ACB) = \frac{AB}{BC} = \frac{\sqrt{3}k}{k} = \sqrt{3} = \tan 60^\circ \implies \angle ACB = 60^\circ$$",
            r"সমকোণী $\triangle DBC$ থেকে পাই: $$\tan(\angle DCB) = \frac{BD}{BC} = \frac{k}{k} = 1 = \tan 45^\circ \implies \angle DCB = 45^\circ$$",
            r"অতএব, $$\angle ACD = \angle ACB - \angle DCB = 60^\circ - 45^\circ = 15^\circ$$"
        ],
        bn_ans=r"$\angle ACD = 15^\circ$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অন্যতম সেরা তারকা প্রশ্ন! দুটি সমকোণী ত্রিভুজ থেকে $60^\circ$ ও $45^\circ$ বের করে বিয়োগ করলেই $15^\circ$ পাওয়া যায়।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $15^\circ$।",
        diag_scene="tower-with-flagstaff",
        diag_title_en="Right Triangle ABC with Point D on AB (∠ACD = 60° − 45° = 15°)",
        diag_caption_en=r"With $BD = BC = k$ and $AB = \sqrt{3}k$: $\angle DCB = 45^\circ$, $\angle ACB = 60^\circ \implies \angle ACD = 15^\circ$.",
        diag_title_bn="সমকোণী ত্রিভুজ ABC-এ AB-র উপর D বিন্দু (∠ACD = ১৫°)",
        diag_caption_bn=r"$BD = BC = k$ ও $AB = \sqrt{3}k$ হওয়ায় $\angle ACB = 60^\circ$, $\angle DCB = 45^\circ \implies \angle ACD = 15^\circ$।",
        diag_labels={"flagHeight": "AD = (√3−1)k", "height": "BD = k", "base": "BC = k", "angle1": "45°", "angle2": "60° (diff 15°)"},
        py_check="assert isclose(degrees(math.atan(sqrt(3))) - degrees(math.atan(1)), 15.0)"
    ))

    # Q25(v)
    items.append(make_q(
        qid="ch25-ex25-q25v", number="25(v)", category="Short Answer (VSA)",
        score=78, marks=2, board_slot="Q4 (2M VSA)", pyqs=["2018", "2023"],
        en_q=r"If the ratio of the length of the shadow of a pillar to the height of the pillar is $\sqrt{3} : 1$, find the angle of elevation of the Sun.",
        en_given=r"$\text{Shadow} : \text{Height} = \sqrt{3} : 1$.",
        en_formula=r"$\tan\theta = \frac{\text{Height}}{\text{Shadow}}$.",
        en_steps=[
            r"Let the length of the shadow be $BC = \sqrt{3}k$ and the height of the pillar be $AB = k$ (where $k > 0$).",
            r"Let $\theta = \angle ACB$ be the Sun's angle of elevation. In right $\triangle ABC$: $$\tan\theta = \frac{AB}{BC} = \frac{k}{\sqrt{3}k} = \frac{1}{\sqrt{3}}$$",
            r"Since $\tan 30^\circ = \frac{1}{\sqrt{3}}$, we obtain $\theta = 30^\circ$."
        ],
        en_ans=r"Angle of elevation of the Sun $= 30^\circ$.",
        en_consensus=r"Classic ratio-order trap for Q4 (2M VSA)! Note that **Shadow : Height** $= \sqrt{3} : 1$ (NOT Height : Shadow), so $\tan\theta = \frac{1}{\sqrt{3}} \implies 30^\circ$.",
        en_audit=r"Matches মিলিয়ে দেখি (p. 377): $30^\circ$; Python verified $\arctan(1/\sqrt{3}) = 30^\circ$.",
        bn_q=r"একটি স্তম্ভের ছায়ার দৈর্ঘ্য এবং স্তম্ভের উচ্চতার অনুপাত $\sqrt{3} : 1$ হলে, সূর্যের উন্নতি কোণ নির্ণয় করি।",
        bn_given=r"ছায়ার দৈর্ঘ্য : স্তম্ভের উচ্চতা $= \sqrt{3} : 1$।",
        bn_formula=r"$\tan\theta = \frac{AB}{BC}$ (স্তম্ভের উচ্চতা ও ছায়ার দৈর্ঘ্যের অনুপাত)।",
        bn_steps=[
            r"ধরি, স্তম্ভের ছায়ার দৈর্ঘ্য $BC = \sqrt{3}k$ এবং স্তম্ভের উচ্চতা $AB = k$ ($k > 0$)।",
            r"ধরি, সূর্যের উন্নতি কোণ $\angle ACB = \theta$। সমকোণী $\triangle ABC$ থেকে পাই: $$\tan\theta = \frac{AB}{BC} = \frac{k}{\sqrt{3}k} = \frac{1}{\sqrt{3}}$$",
            r"যেহেতু $\tan 30^\circ = \frac{1}{\sqrt{3}}$, তাই সূর্যের উন্নতি কোণ $\theta = 30^\circ$।"
        ],
        bn_ans=r"সূর্যের উন্নতি কোণ $= 30^\circ$।",
        bn_consensus=r"২ নম্বরের প্রশ্নের পরিচিত অনুপাত-ফাঁদ! এখানে **ছায়া : উচ্চতা** $= \sqrt{3} : 1$ দেওয়া আছে, তাই $\tan\theta = \frac{1}{\sqrt{3}} \implies 30^\circ$।",
        bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৭)-এর সাথে হুবহু মিলেছে: $30^\circ$।",
        diag_scene="single-tower",
        diag_title_en="Shadow to Pillar Height Ratio √3 : 1 (Sun Elevation 30°)",
        diag_caption_en=r"With shadow $BC = \sqrt{3}k$ and height $AB = k$, $\tan\theta = \frac{1}{\sqrt{3}} \implies \theta = 30^\circ$.",
        diag_title_bn="ছায়া ও স্তম্ভের উচ্চতার অনুপাত √৩ : ১ (৩০° উন্নতি কোণ)",
        diag_caption_bn=r"ছায়া $BC = \sqrt{3}k$ ও উচ্চতা $AB = k$ হওয়ায় $\tan\theta = \frac{1}{\sqrt{3}} \implies \theta = 30^\circ$।",
        diag_labels={"topLabel": "A", "footLabel": "B", "p1Label": "C", "angle1": "30°", "height": "k", "base": "√3 k"},
        py_check="assert isclose(degrees(math.atan(1/sqrt(3))), 30.0)"
    ))

    return items


def main():
    pairs = build_questions()
    en_qs = [p[0] for p in pairs]
    bn_qs = {p[0]["id"]: p[1] for p in pairs}

    en_data = {
        "id": 25,
        "slug": "heights-and-distances",
        "title": "Application of Trigonometric Ratios: Heights and Distances",
        "bengaliTitle": "ত্রিকোণমিতিক অনুপাতের প্রয়োগ: উচ্চতা ও দূরত্ব",
        "branch": "Trigonometry",
        "madhyamikWeightage": "5–7 Marks (Q13 Compulsory)",
        "overview": "Direct real-world application of right-triangle trigonometry to measure inaccessible heights, river widths, bridge lengths, and flying speeds using **Angles of Elevation** and **Angles of Depression**. Accounts for the compulsory 5-mark long-answer slot **Q13** plus 1–2 marks in objectives/VSA in every WBBSE Madhyamik paper. This edition solves **100% of Kose Dekhi 25 (Q1–Q25)** verbatim against the official *মিলিয়ে দেখি* Answer Key.",
        "keyFormulas": [
            {
                "label": "Height–Distance Tangent Law",
                "latex": r"\tan\theta = \frac{\text{Vertical Height}}{\text{Horizontal Distance}}",
                "note": "Primary ratio when vertical height and horizontal ground distance are involved."
            },
            {
                "label": "Slant Length (String, Ladder, Broken Tree)",
                "latex": r"\sin\theta = \frac{\text{Vertical Height}}{\text{Slant Length}},\qquad \cos\theta = \frac{\text{Horizontal Base}}{\text{Slant Length}}",
                "note": r"Use $\sin\theta$ and $\cos\theta$ whenever the hypotenuse is given or required."
            },
            {
                "label": "Angle of Depression = Alternate Elevation",
                "latex": r"\angle\text{Depression (top to ground)} = \angle\text{Elevation (ground to top)}",
                "note": "Always draw the horizontal eye-level dashed ray at the observer's top position."
            },
            {
                "label": "Two Observations on Same vs. Opposite Sides",
                "latex": r"\text{Same side: } d = h(\cot\alpha - \cot\beta);\qquad \text{Opposite sides: } D = h(\cot\alpha + \cot\beta)",
                "note": r"Here $\alpha < \beta$ ($\beta$ is always the closer observation point)."
            },
            {
                "label": "Essential WBBSE Surd & Speed Constants",
                "latex": r"\sqrt{3} \approx 1.732,\quad \sqrt{2} \approx 1.414,\quad 1\text{ m/s} = \frac{18}{5}\text{ km/h}",
                "note": r"Always rationalize $\frac{1}{\sqrt{3}-1} = \frac{\sqrt{3}+1}{2}$ before decimal evaluation."
            }
        ],
        "exercises": [
            {
                "id": "25",
                "title": "Kose Dekhi 25",
                "bengaliTitle": "কষে দেখি ২৫",
                "topic": "Complete Exercise Q1–Q25: Elevation, Depression, Broken Posts, Two-Triangle Systems, Speeds & Objectives",
                "questions": en_qs
            }
        ]
    }

    bn_data = {
        "chapterId": 25,
        "madhyamikWeightage": "৫–৭ নম্বর (প্রশ্ন ১৩ বাধ্যতামূলক)",
        "overview": "**উন্নতি কোণ** এবং **অবনতি কোণের** ধারণা প্রয়োগ করে সমকোণী ত্রিভুজের ত্রিকোণমিতিক অনুপাতের সাহায্যে দুর্গম বস্তুর উচ্চতা, নদীর প্রস্থ, সেতুর দৈর্ঘ্য ও উড়ন্ত বস্তুর গতিবেগ নির্ণয়ের বাস্তব সমস্যা এই অধ্যায়ে আলোচিত হয়েছে। প্রতি বছর মাধ্যমিক পরীক্ষায় প্রশ্ন ১৩-এ বাধ্যতামূলক ৫ নম্বর এবং নৈর্ব্যক্তিক ও সংক্ষিপ্ত অংশে ১–২ নম্বর থাকে। এখানে **কষে দেখি ২৫-এর ১ থেকে ২৫ পর্যন্ত প্রতিটি প্রশ্ন ও উপপ্রশ্ন** পর্ষদের মূল *মিলিয়ে দেখি* উত্তরমালার সাথে মিলিয়ে সম্পূর্ণ সমাধান করা হয়েছে।",
        "keyFormulas": [
            {
                "label": "উচ্চতা ও দূরত্বের ট্যানজেন্ট সূত্র",
                "note": "উল্লম্ব উচ্চতা ও অনুভূমিক দূরত্ব সম্পর্কিত সমস্যায় সর্বাধিক ব্যবহৃত অনুপাত।"
            },
            {
                "label": "তির্যক দৈর্ঘ্য (ঘুড়ির সুতো, মই, ঝড়ে ভাঙা গাছ)",
                "note": r"অতিভুজের মান দেওয়া থাকলে বা নির্ণয় করতে হলে $\sin\theta$ এবং $\cos\theta$ ব্যবহার করতে হয়।"
            },
            {
                "label": "অবনতি কোণ = একান্তর উন্নতি কোণ",
                "note": "উপরের পর্যবেক্ষণ বিন্দুতে সর্বদা অনুভূমিক দৃষ্টিরেখা (ডটেড রেখা) এঁকে একান্তর কোণ দেখাবে।"
            },
            {
                "label": "একই পাশে বনাম বিপরীত পাশে দুটি পর্যবেক্ষণ বিন্দু",
                "note": r"এখানে $\alpha < \beta$ ($\beta$ কোণটি সর্বদা পাদবিন্দুর নিকটবর্তী পর্যবেক্ষণ বিন্দুতে উৎপন্ন হয়)।"
            },
            {
                "label": "প্রয়োজনীয় করণী ও গতিবেগ রূপান্তর ধ্রুবক",
                "note": r"দশমিক মান বসানোর আগে সর্বদা হরের করণী নিরসন করবে, যেমন $\frac{1}{\sqrt{3}-1} = \frac{\sqrt{3}+1}{2}$।"
            }
        ],
        "theorems": {},
        "exercises": {
            "25": {
                "title": "কষে দেখি ২৫",
                "topic": "সম্পূর্ণ অনুশীলনী ১–২৫: উন্নতি ও অবনতি কোণ, ঝড়ে ভাঙা খুঁটি, দ্বি-ত্রিভুজ, গতিবেগ ও অতিসংক্ষিপ্ত প্রশ্ন"
            }
        },
        "questions": bn_qs
    }

    atomic_write_json(EN_OUT, en_data)
    atomic_write_json(BN_OUT, bn_data)
    print(f"Wrote {EN_OUT.name} ({len(en_qs)} questions) and {BN_OUT.name} ({len(bn_qs)} translations).")


if __name__ == "__main__":
    main()
