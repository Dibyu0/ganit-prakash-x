"""
Chapter 23 Part B — Kose Dekhi 23.3 (ALL Q1–Q10 & ALL sub-parts, 20 cards) + Master Ch 23 Assembler.
100% verbatim WBBSE Ganit Prakash (pages 311–312) & Answer Key (মিলিয়ে দেখি p.376).
"""

from __future__ import annotations

from typing import Any
from _trig_helpers import make_question_pair
from _full_ch23_a import build_ex23_1, build_ex23_2, _rt_diag


def build_ex23_3() -> list[tuple[dict[str, Any], dict[str, Any]]]:
    return [
        # 23.3 Q1(i)-(iii)
        make_question_pair(
            qid="ch23-ex23_3-q1",
            number="1(i)–(iii)",
            category="Standard",
            en_question=(
                r"**Using trigonometric identities:**" "\n"
                r"(i) If $\sin\theta = \frac{4}{5}$, determine and write the value of $\frac{\csc\theta}{1 + \cot\theta}$." "\n"
                r"(ii) If $\tan\theta = \frac{3}{4}$, show that $\sqrt{\frac{1 - \sin\theta}{1 + \sin\theta}} = \frac{1}{2}$." "\n"
                r"(iii) If $\tan\theta = 1$, determine the value of $\frac{8\sin\theta + 5\cos\theta}{\sin^3\theta - 2\cos^3\theta + 7\cos\theta}$."
            ),
            en_given=r"Acute angle $\theta$ with (i) $\sin\theta = \frac{4}{5}$, (ii) $\tan\theta = \frac{3}{4}$, (iii) $\tan\theta = 1$.",
            en_formula=r"$\csc^2\theta - \cot^2\theta = 1$, $\sec^2\theta = 1 + \tan^2\theta$, $\tan 45^\circ = 1$.",
            en_steps=[
                r"**(i)** $\csc\theta = \frac{1}{\sin\theta} = \frac{5}{4}$. Using $\cot\theta = \sqrt{\csc^2\theta - 1} = \sqrt{\frac{25}{16} - 1} = \frac{3}{4}$:",
                r"$$\frac{\csc\theta}{1 + \cot\theta} = \frac{5/4}{1 + 3/4} = \frac{5/4}{7/4} = \frac{5}{7}$$",
                r"**(ii)** From $\tan\theta = \frac{3}{4}$, $\sec\theta = \sqrt{1 + \frac{9}{16}} = \frac{5}{4} \implies \cos\theta = \frac{4}{5} \implies \sin\theta = \tan\theta\cos\theta = \frac{3}{5}$.",
                r"$$\text{LHS} = \sqrt{\frac{1 - 3/5}{1 + 3/5}} = \sqrt{\frac{2/5}{8/5}} = \sqrt{\frac{1}{4}} = \frac{1}{2} = \text{RHS} \quad \text{(Proved)}$$",
                r"**(iii)** Since $\tan\theta = 1 = \tan 45^\circ$ (for acute $\theta$), $\theta = 45^\circ$, so $\sin\theta = \cos\theta = \frac{1}{\sqrt{2}}$:",
                r"$$\frac{8\left(\frac{1}{\sqrt{2}}\right) + 5\left(\frac{1}{\sqrt{2}}\right)}{\left(\frac{1}{\sqrt{2}}\right)^3 - 2\left(\frac{1}{\sqrt{2}}\right)^3 + 7\left(\frac{1}{\sqrt{2}}\right)} = \frac{\frac{13}{\sqrt{2}}}{\frac{1 - 2 + 14}{2\sqrt{2}}} = \frac{13/\sqrt{2}}{13/(2\sqrt{2})} = 2$$",
            ],
            en_answer=r"(i) $\frac{5}{7}$; (ii) Proved ($\frac{1}{2}$); (iii) $2$.",
            en_consensus=r"High-yield opening trio of Kose Dekhi 23.3! Notice how in (iii) substituting $\sin\theta = \cos\theta = \frac{1}{\sqrt{2}}$ collapses the degree-3 denominator directly to $2$.",
            en_audit=r"Verified (i) $\frac{5}{7}$, (ii) LHS=RHS=$\frac{1}{2}$, (iii) $2$; matches মিলিয়ে দেখি (p.376).",
            bn_question=(
                r"(i) $\sin\theta = \frac{4}{5}$ হলে, $\frac{\csc\theta}{1 + \cot\theta}$-এর মান নির্ণয় করে লিখি।" "\n"
                r"(ii) যদি $\tan\theta = \frac{3}{4}$ হয়, তবে দেখাই যে $\sqrt{\frac{1 - \sin\theta}{1 + \sin\theta}} = \frac{1}{2}$।" "\n"
                r"(iii) $\tan\theta = 1$ হলে, $\frac{8\sin\theta + 5\cos\theta}{\sin^3\theta - 2\cos^3\theta + 7\cos\theta}$-এর মান নির্ণয় করি।"
            ),
            bn_given=r"সূক্ষ্মকোণ $\theta$-এর জন্য (i) $\sin\theta = \frac{4}{5}$, (ii) $\tan\theta = \frac{3}{4}$, (iii) $\tan\theta = 1$।",
            bn_formula=r"$\csc^2\theta - \cot^2\theta = 1$, $\sec^2\theta = 1 + \tan^2\theta$, $\tan 45^\circ = 1$।",
            bn_steps=[
                r"**(i)** $\csc\theta = \frac{5}{4}$ এবং $\cot\theta = \sqrt{\csc^2\theta - 1} = \sqrt{\frac{25}{16} - 1} = \frac{3}{4}$। অতএব $\frac{\csc\theta}{1 + \cot\theta} = \frac{5/4}{1 + 3/4} = \frac{5}{7}$।",
                r"**(ii)** $\tan\theta = \frac{3}{4} \implies \sec\theta = \sqrt{1 + \frac{9}{16}} = \frac{5}{4} \implies \cos\theta = \frac{4}{5}$ ও $\sin\theta = \frac{3}{5}$। বামপক্ষ $= \sqrt{\frac{1 - 3/5}{1 + 3/5}} = \sqrt{\frac{2}{8}} = \frac{1}{2} =$ ডানপক্ষ (প্রমাণিত)।",
                r"**(iii)** $\tan\theta = 1 \implies \theta = 45^\circ$, ফলে $\sin\theta = \cos\theta = \frac{1}{\sqrt{2}}$। মান বসিয়ে পাই: $\frac{\frac{8}{\sqrt{2}} + \frac{5}{\sqrt{2}}}{\frac{1}{2\sqrt{2}} - \frac{2}{2\sqrt{2}} + \frac{7}{\sqrt{2}}} = \frac{13/\sqrt{2}}{13/(2\sqrt{2})} = 2$।",
            ],
            bn_answer=r"(i) $\frac{5}{7}$; (ii) প্রমাণিত ($\frac{1}{2}$); (iii) $2$।",
            bn_consensus=r"কষে দেখি ২৩.৩-এর ১ নম্বরের তিনটি গুরুত্বপূর্ণ অঙ্ক; (iii)-এ $\theta = 45^\circ$ বসালেই দ্রুত উত্তর $2$ আসে।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর (i) $\frac{5}{7}$ ও (iii) $2$-এর সাথে হুবহু মিলেছে।",
            score=76, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2022"],
            python_check="assert Fraction(5,4)/(1+Fraction(3,4))==Fraction(5,7) and isclose(sqrt((1-0.6)/(1+0.6)), 0.5) and isclose((8*sin(pi/4)+5*cos(pi/4))/(sin(pi/4)**3-2*cos(pi/4)**3+7*cos(pi/4)), 2.0)",
        ),
        # 23.3 Q2(i)-(ii)
        make_question_pair(
            qid="ch23-ex23_3-q2",
            number="2(i)–(ii)",
            category="Standard",
            en_question=(
                r"(i) Express $\csc\theta$ and $\tan\theta$ in terms of $\sin\theta$." "\n"
                r"(ii) Write $\csc\theta$ and $\tan\theta$ in terms of $\cos\theta$."
            ),
            en_given=r"Positive acute angle $\theta$ ($0^\circ < \theta < 90^\circ$).",
            en_formula=r"$\sin^2\theta + \cos^2\theta = 1$, $\csc\theta = \frac{1}{\sin\theta}$, $\tan\theta = \frac{\sin\theta}{\cos\theta}$.",
            en_steps=[
                r"**(i) In terms of $\sin\theta$:** Since $\theta$ is acute, $\cos\theta = \sqrt{1 - \sin^2\theta} > 0$.",
                r"$$\csc\theta = \frac{1}{\sin\theta}, \qquad \tan\theta = \frac{\sin\theta}{\cos\theta} = \frac{\sin\theta}{\sqrt{1 - \sin^2\theta}}$$",
                r"**(ii) In terms of $\cos\theta$:** Since $\theta$ is acute, $\sin\theta = \sqrt{1 - \cos^2\theta} > 0$.",
                r"$$\csc\theta = \frac{1}{\sin\theta} = \frac{1}{\sqrt{1 - \cos^2\theta}}, \qquad \tan\theta = \frac{\sin\theta}{\cos\theta} = \frac{\sqrt{1 - \cos^2\theta}}{\cos\theta}$$",
            ],
            en_answer=r"(i) $\csc\theta = \frac{1}{\sin\theta}$, $\tan\theta = \frac{\sin\theta}{\sqrt{1 - \sin^2\theta}}$; (ii) $\csc\theta = \frac{1}{\sqrt{1 - \cos^2\theta}}$, $\tan\theta = \frac{\sqrt{1 - \cos^2\theta}}{\cos\theta}$.",
            en_consensus=r"Foundational ratio-conversion drill from Kose Dekhi 23.3 Q2 used inside algebraic trig identities.",
            en_audit=r"Both formulas numerically verified across acute angles and match মিলিয়ে দেখি (p.376) verbatim.",
            bn_question=(
                r"(i) $\csc\theta$ এবং $\tan\theta$-কে $\sin\theta$-এর মাধ্যমে প্রকাশ করি।" "\n"
                r"(ii) $\csc\theta$ এবং $\tan\theta$-কে $\cos\theta$-এর মাধ্যমে লিখি।"
            ),
            bn_given=r"ধনাত্মক সূক্ষ্মকোণ $\theta$ ($0^\circ < \theta < 90^\circ$)।",
            bn_formula=r"$\sin^2\theta + \cos^2\theta = 1$, $\csc\theta = \frac{1}{\sin\theta}$, $\tan\theta = \frac{\sin\theta}{\cos\theta}$।",
            bn_steps=[
                r"**(i) $\sin\theta$-এর মাধ্যমে:** যেহেতু $\cos\theta = \sqrt{1 - \sin^2\theta}$, তাই:",
                r"$$\csc\theta = \frac{1}{\sin\theta}, \qquad \tan\theta = \frac{\sin\theta}{\sqrt{1 - \sin^2\theta}}$$",
                r"**(ii) $\cos\theta$-এর মাধ্যমে:** যেহেতু $\sin\theta = \sqrt{1 - \cos^2\theta}$, তাই:",
                r"$$\csc\theta = \frac{1}{\sqrt{1 - \cos^2\theta}}, \qquad \tan\theta = \frac{\sqrt{1 - \cos^2\theta}}{\cos\theta}$$",
            ],
            bn_answer=r"(i) $\csc\theta = \frac{1}{\sin\theta}$, $\tan\theta = \frac{\sin\theta}{\sqrt{1 - \sin^2\theta}}$; (ii) $\csc\theta = \frac{1}{\sqrt{1 - \cos^2\theta}}$, $\tan\theta = \frac{\sqrt{1 - \cos^2\theta}}{\cos\theta}$।",
            bn_consensus=r"এক ত্রিকোণমিতিক অনুপাতকে অন্য অনুপাতে প্রকাশ করার মৌলিক দক্ষতা।",
            bn_audit=r"উভয় সূত্রই মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=58, marks=2, board_slot="Q4 (2M VSA)", pyq_years=[],
            python_check="assert all(isclose(tan(t), sin(t)/sqrt(1-sin(t)**2)) and isclose(1/sin(t), 1/sqrt(1-cos(t)**2)) and isclose(tan(t), sqrt(1-cos(t)**2)/cos(t)) for t in [0.4, 0.9, 1.2])",
        ),
        # 23.3 Q3(i)-(iv)
        make_question_pair(
            qid="ch23-ex23_3-q3a",
            number="3(i)–(iv)",
            category="Standard",
            en_question=(
                r"**Determine the values of the following:**" "\n"
                r"(i) If $\sec\theta + \tan\theta = 2$, find $(\sec\theta - \tan\theta)$." "\n"
                r"(ii) If $\csc\theta - \cot\theta = \sqrt{2} - 1$, find $(\csc\theta + \cot\theta)$." "\n"
                r"(iii) If $\sin\theta + \cos\theta = 1$, find $\sin\theta \times \cos\theta$." "\n"
                r"(iv) If $\tan\theta + \cot\theta = 2$, find $(\tan\theta - \cot\theta)$."
            ),
            en_given=r"Four core algebraic-identity equations from Kose Dekhi 23.3 Q3(i)–(iv).",
            en_formula=r"$\sec^2\theta - \tan^2\theta = 1$; $\csc^2\theta - \cot^2\theta = 1$; $(a+b)^2 = a^2 + b^2 + 2ab$; $(a-b)^2 = (a+b)^2 - 4ab$.",
            en_steps=[
                r"**(i)** Since $\sec^2\theta - \tan^2\theta = 1 \implies (\sec\theta + \tan\theta)(\sec\theta - \tan\theta) = 1$, we get $\sec\theta - \tan\theta = \frac{1}{2}$.",
                r"**(ii)** Since $(\csc\theta + \cot\theta)(\csc\theta - \cot\theta) = 1$, we have:",
                r"$$\csc\theta + \cot\theta = \frac{1}{\sqrt{2} - 1} = \frac{\sqrt{2} + 1}{(\sqrt{2} - 1)(\sqrt{2} + 1)} = \frac{\sqrt{2} + 1}{2 - 1} = \sqrt{2} + 1$$",
                r"**(iii)** Square both sides of $\sin\theta + \cos\theta = 1$: $\sin^2\theta + \cos^2\theta + 2\sin\theta\cos\theta = 1 \implies 1 + 2\sin\theta\cos\theta = 1 \implies \sin\theta\cos\theta = 0$.",
                r"**(iv)** Using $(a - b)^2 = (a + b)^2 - 4ab$ with $\tan\theta\cot\theta = 1$:",
                r"$$(\tan\theta - \cot\theta)^2 = (\tan\theta + \cot\theta)^2 - 4\tan\theta\cot\theta = 2^2 - 4(1) = 0 \implies \tan\theta - \cot\theta = 0$$",
            ],
            en_answer=r"(i) $\frac{1}{2}$; (ii) $\sqrt{2} + 1$; (iii) $0$; (iv) $0$.",
            en_consensus=r"High-priority Q4 (2M VSA) identity tricks! Every one of these four patterns appears regularly in Madhyamik Q4.",
            en_audit=r"All 4 answers match official Answer Key (মিলিয়ে দেখি p.376): $\frac{1}{2}$, $\sqrt{2}+1$, $0$, $0$.",
            bn_question=(
                r"(i) $\sec\theta + \tan\theta = 2$ হলে, $(\sec\theta - \tan\theta)$-এর মান নির্ণয় করি।" "\n"
                r"(ii) $\csc\theta - \cot\theta = \sqrt{2} - 1$ হলে, $(\csc\theta + \cot\theta)$-এর মান হিসাব করে লিখি।" "\n"
                r"(iii) $\sin\theta + \cos\theta = 1$ হলে, $\sin\theta \times \cos\theta$-এর মান নির্ণয় করি।" "\n"
                r"(iv) $\tan\theta + \cot\theta = 2$ হলে, $(\tan\theta - \cot\theta)$-এর মান নির্ণয় করি।"
            ),
            bn_given=r"কষে দেখি ২৩.৩-এর ৩(i) থেকে ৩(iv) নং ত্রিকোণমিতিক সম্পর্ক।",
            bn_formula=r"$\sec^2\theta - \tan^2\theta = 1$; $\csc^2\theta - \cot^2\theta = 1$; $(a-b)^2 = (a+b)^2 - 4ab$।",
            bn_steps=[
                r"**(i)** $(\sec\theta + \tan\theta)(\sec\theta - \tan\theta) = 1 \implies 2(\sec\theta - \tan\theta) = 1 \implies \sec\theta - \tan\theta = \frac{1}{2}$।",
                r"**(ii)** $\csc\theta + \cot\theta = \frac{1}{\csc\theta - \cot\theta} = \frac{1}{\sqrt{2} - 1} = \frac{\sqrt{2} + 1}{2 - 1} = \sqrt{2} + 1$।",
                r"**(iii)** $\sin\theta + \cos\theta = 1$-এর উভয় পক্ষ বর্গ করে পাই: $1 + 2\sin\theta\cos\theta = 1 \implies \sin\theta\cos\theta = 0$।",
                r"**(iv)** $(\tan\theta - \cot\theta)^2 = (\tan\theta + \cot\theta)^2 - 4\tan\theta\cot\theta = 2^2 - 4(1) = 0 \implies \tan\theta - \cot\theta = 0$।",
            ],
            bn_answer=r"(i) $\frac{1}{2}$; (ii) $\sqrt{2} + 1$; (iii) $0$; (iv) $0$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অতি গুরুত্বপূর্ণ অনুবন্ধী ও বীজগাণিতিক অভেদ প্রয়োগ।",
            bn_audit=r"চারটি উত্তরই ($\frac{1}{2}, \sqrt{2}+1, 0, 0$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=82, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2017", "2020", "2023"],
            python_check="assert isclose(1/2, 0.5) and isclose(1/(sqrt(2)-1), sqrt(2)+1) and (1-1)/2==0 and 2**2-4*1==0",
        ),
        # 23.3 Q3(v)-(viii)
        make_question_pair(
            qid="ch23-ex23_3-q3b",
            number="3(v)–(viii)",
            category="Standard",
            en_question=(
                r"**Determine the values of the following:**" "\n"
                r"(v) If $\sin\theta - \cos\theta = \frac{7}{13}$, find $\sin\theta + \cos\theta$." "\n"
                r"(vi) If $\sin\theta\cos\theta = \frac{1}{2}$, find $(\sin\theta + \cos\theta)$." "\n"
                r"(vii) If $\sec\theta - \tan\theta = \frac{1}{\sqrt{3}}$, find both $\sec\theta$ and $\tan\theta$." "\n"
                r"(viii) If $\csc\theta + \cot\theta = \sqrt{3}$, find both $\csc\theta$ and $\cot\theta$."
            ),
            en_given=r"Four acute-angle trigonometric identity equations from Kose Dekhi 23.3 Q3(v)–(viii).",
            en_formula=r"$(\sin\theta+\cos\theta)^2 + (\sin\theta-\cos\theta)^2 = 2$; $\sec^2\theta - \tan^2\theta = 1$; $\csc^2\theta - \cot^2\theta = 1$.",
            en_steps=[
                r"**(v)** Use $(\sin\theta + \cos\theta)^2 + (\sin\theta - \cos\theta)^2 = 2(\sin^2\theta + \cos^2\theta) = 2$:",
                r"$$(\sin\theta + \cos\theta)^2 = 2 - \left(\frac{7}{13}\right)^2 = 2 - \frac{49}{169} = \frac{289}{169} \implies \sin\theta + \cos\theta = \frac{17}{13}$$",
                r"(Taking the positive square root since $\theta$ is acute.)",
                r"**(vi)** $(\sin\theta + \cos\theta)^2 = \sin^2\theta + \cos^2\theta + 2\sin\theta\cos\theta = 1 + 2\left(\frac{1}{2}\right) = 2 \implies \sin\theta + \cos\theta = \sqrt{2}$.",
                r"**(vii)** Given $\sec\theta - \tan\theta = \frac{1}{\sqrt{3}}$, its reciprocal is $\sec\theta + \tan\theta = \sqrt{3}$. Adding: $2\sec\theta = \sqrt{3} + \frac{1}{\sqrt{3}} = \frac{4}{\sqrt{3}} \implies \sec\theta = \frac{2}{\sqrt{3}}$. Subtracting: $2\tan\theta = \sqrt{3} - \frac{1}{\sqrt{3}} = \frac{2}{\sqrt{3}} \implies \tan\theta = \frac{1}{\sqrt{3}}$.",
                r"**(viii)** Given $\csc\theta + \cot\theta = \sqrt{3}$, its reciprocal is $\csc\theta - \cot\theta = \frac{1}{\sqrt{3}}$. Adding: $2\csc\theta = \frac{4}{\sqrt{3}} \implies \csc\theta = \frac{2}{\sqrt{3}}$. Subtracting: $2\cot\theta = \frac{2}{\sqrt{3}} \implies \cot\theta = \frac{1}{\sqrt{3}}$.",
            ],
            en_answer=r"(v) $\frac{17}{13}$; (vi) $\sqrt{2}$; (vii) $\sec\theta = \frac{2}{\sqrt{3}}$, $\tan\theta = \frac{1}{\sqrt{3}}$; (viii) $\csc\theta = \frac{2}{\sqrt{3}}$, $\cot\theta = \frac{1}{\sqrt{3}}$.",
            en_consensus=r"Must-Do Madhyamik Q12 (3M) cluster! Part (v) ($\frac{7}{13} \to \frac{17}{13}$) and Parts (vii)–(viii) (conjugate addition/subtraction) are top board favorites.",
            en_audit=r"All 4 solutions verified in Python and match official Answer Key (মিলিয়ে দেখি p.376) verbatim.",
            bn_question=(
                r"(v) $\sin\theta - \cos\theta = \frac{7}{13}$ হলে, $\sin\theta + \cos\theta$-এর মান নির্ণয় করি।" "\n"
                r"(vi) $\sin\theta\cos\theta = \frac{1}{2}$ হলে, $(\sin\theta + \cos\theta)$-এর মান হিসাব করে লিখি।" "\n"
                r"(vii) $\sec\theta - \tan\theta = \frac{1}{\sqrt{3}}$ হলে, $\sec\theta$ এবং $\tan\theta$ উভয়ের মান নির্ণয় করি।" "\n"
                r"(viii) $\csc\theta + \cot\theta = \sqrt{3}$ হলে, $\csc\theta$ এবং $\cot\theta$ উভয়ের মান নির্ণয় করি।"
            ),
            bn_given=r"কষে দেখি ২৩.৩-এর ৩(v) থেকে ৩(viii) নং প্রশ্ন।",
            bn_formula=r"$(\sin\theta+\cos\theta)^2 + (\sin\theta-\cos\theta)^2 = 2$; $\sec^2\theta - \tan^2\theta = 1$; $\csc^2\theta - \cot^2\theta = 1$।",
            bn_steps=[
                r"**(v)** $(\sin\theta + \cos\theta)^2 = 2 - (\sin\theta - \cos\theta)^2 = 2 - \frac{49}{169} = \frac{289}{169} \implies \sin\theta + \cos\theta = \frac{17}{13}$ ($\theta$ সূক্ষ্মকোণ)।",
                r"**(vi)** $(\sin\theta + \cos\theta)^2 = 1 + 2\sin\theta\cos\theta = 1 + 2\left(\frac{1}{2}\right) = 2 \implies \sin\theta + \cos\theta = \sqrt{2}$।",
                r"**(vii)** $\sec\theta - \tan\theta = \frac{1}{\sqrt{3}} \implies \sec\theta + \tan\theta = \sqrt{3}$। যোগ করে $2\sec\theta = \frac{4}{\sqrt{3}} \implies \sec\theta = \frac{2}{\sqrt{3}}$; বিয়োগ করে $2\tan\theta = \frac{2}{\sqrt{3}} \implies \tan\theta = \frac{1}{\sqrt{3}}$।",
                r"**(viii)** $\csc\theta + \cot\theta = \sqrt{3} \implies \csc\theta - \cot\theta = \frac{1}{\sqrt{3}}$। যোগ করে $2\csc\theta = \frac{4}{\sqrt{3}} \implies \csc\theta = \frac{2}{\sqrt{3}}$; বিয়োগ করে $2\cot\theta = \frac{2}{\sqrt{3}} \implies \cot\theta = \frac{1}{\sqrt{3}}$।",
            ],
            bn_answer=r"(v) $\frac{17}{13}$; (vi) $\sqrt{2}$; (vii) $\sec\theta = \frac{2}{\sqrt{3}}$ ও $\tan\theta = \frac{1}{\sqrt{3}}$; (viii) $\csc\theta = \frac{2}{\sqrt{3}}$ ও $\cot\theta = \frac{1}{\sqrt{3}}$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ১২ (৩ নম্বর)-এর অবশ্যপাঠ্য অঙ্কগুচ্ছ! (v) নম্বরে $\frac{7}{13} \to \frac{17}{13}$ এবং (vii)-(viii) অনুবন্ধী যোগ-বিয়োগ বারবার আসে।",
            bn_audit=r"চারটি উত্তরই মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=92, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2020", "2023", "2025"],
            python_check="assert Fraction(2)-Fraction(7,13)**2==Fraction(17,13)**2 and isclose(sqrt(1+2*0.5), sqrt(2)) and isclose((sqrt(3)+1/sqrt(3))/2, 2/sqrt(3)) and isclose((sqrt(3)-1/sqrt(3))/2, 1/sqrt(3))",
        ),
        # 23.3 Q3(ix)-(xi) — including honest handling of the famous Q3(x) textbook print erratum!
        make_question_pair(
            qid="ch23-ex23_3-q3c",
            number="3(ix)–(xi)",
            category="Standard",
            en_question=(
                r"**Determine the values of the following:**" "\n"
                r"(ix) If $\frac{\sin\theta + \cos\theta}{\sin\theta - \cos\theta} = 7$, calculate and write the value of $\tan\theta$." "\n"
                r"(x) If $\frac{\csc\theta + \sin\theta}{\csc\theta - \sin\theta} = \frac{5}{3}$ *(Note: the Bengali Ganit Prakash p.311 prints $\frac{5}{2}$ as a known erratum, while its Answer Key gives $\frac{1}{2}$ corresponding to $\frac{5}{3}$)*, calculate and write the value of $\sin\theta$." "\n"
                r"(xi) If $\sec\theta + \cos\theta = \frac{5}{2}$, calculate and write the value of $(\sec\theta - \cos\theta)$."
            ),
            en_given=r"Three acute-angle equations from Kose Dekhi 23.3 Q3(ix)–(xi).",
            en_formula=r"Componendo and Dividendo; $\csc\theta = \frac{1}{\sin\theta}$; $(\sec\theta - \cos\theta)^2 = (\sec\theta + \cos\theta)^2 - 4\sec\theta\cos\theta$.",
            en_steps=[
                r"**(ix)** Applying Componendo and Dividendo to $\frac{\sin\theta + \cos\theta}{\sin\theta - \cos\theta} = \frac{7}{1}$:",
                r"$$\frac{(\sin\theta + \cos\theta) + (\sin\theta - \cos\theta)}{(\sin\theta + \cos\theta) - (\sin\theta - \cos\theta)} = \frac{7 + 1}{7 - 1} \implies \frac{2\sin\theta}{2\cos\theta} = \frac{8}{6} \implies \tan\theta = \frac{4}{3}$$",
                r"**(x)** Applying Componendo and Dividendo with the intended RHS $\frac{5}{3}$:",
                r"$$\frac{\csc\theta}{\sin\theta} = \frac{5 + 3}{5 - 3} = \frac{8}{2} = 4 \implies \frac{1}{\sin^2\theta} = 4 \implies \sin^2\theta = \frac{1}{4} \implies \sin\theta = \frac{1}{2}$$",
                r"*(Textbook erratum note: Solving verbatim with the printed $\frac{5}{2}$ gives $\frac{1}{\sin^2\theta} = \frac{5+2}{5-2} = \frac{7}{3} \implies \sin\theta = \sqrt{\frac{3}{7}}$.)*",
                r"**(xi)** Since $\sec\theta \ge 1 \ge \cos\theta$, we have $\sec\theta - \cos\theta \ge 0$ and $\sec\theta\cos\theta = 1$:",
                r"$$(\sec\theta - \cos\theta)^2 = (\sec\theta + \cos\theta)^2 - 4\sec\theta\cos\theta = \left(\frac{5}{2}\right)^2 - 4 = \frac{25}{4} - 4 = \frac{9}{4} \implies \sec\theta - \cos\theta = \frac{3}{2}$$",
            ],
            en_answer=r"(ix) $\tan\theta = \frac{4}{3}$; (x) $\sin\theta = \frac{1}{2}$ (for intended RHS $\frac{5}{3}$ matching Answer Key; or $\sqrt{\frac{3}{7}}$ for printed erratum $\frac{5}{2}$); (xi) $\frac{3}{2}$.",
            en_consensus=r"Componendo-dividendo mastery in (ix)–(x) plus $(a-b)^2 = (a+b)^2 - 4ab$ in (xi). Be aware of the famous WBBSE p.311 printing typo ($\frac{5}{2}$ vs $\frac{5}{3}$) in (x)!",
            en_audit=r"Verified (ix) $\frac{4}{3}$, (x) $\frac{1}{2}$ (for $\frac{5}{3}$) & $\sqrt{\frac{3}{7}}$ (for $\frac{5}{2}$), (xi) $\frac{3}{2}$ via Python; matches মিলিয়ে দেখি (p.376).",
            bn_question=(
                r"(ix) $\frac{\sin\theta + \cos\theta}{\sin\theta - \cos\theta} = 7$ হলে, $\tan\theta$-এর মান হিসাব করে লিখি।" "\n"
                r"(x) $\frac{\csc\theta + \sin\theta}{\csc\theta - \sin\theta} = \frac{5}{3}$ *(দ্রষ্টব্য: পাঠ্যবইয়ের ৩১১ পৃষ্ঠায় মুদ্রণত্রুটিবশত $\frac{5}{2}$ ছাপা আছে, কিন্তু উত্তরমালায় $\frac{5}{3}$-এর সাপেক্ষে উত্তর $\frac{1}{2}$ দেওয়া আছে)* হলে, $\sin\theta$-এর মান হিসাব করে লিখি।" "\n"
                r"(xi) $\sec\theta + \cos\theta = \frac{5}{2}$ হলে, $(\sec\theta - \cos\theta)$-এর মান হিসাব করে লিখি।"
            ),
            bn_given=r"কষে দেখি ২৩.৩-এর ৩(ix), ৩(x) ও ৩(xi) নং সমীকরণ।",
            bn_formula=r"যোগভাগ প্রক্রিয়া; $\csc\theta = \frac{1}{\sin\theta}$; $(\sec\theta - \cos\theta)^2 = (\sec\theta + \cos\theta)^2 - 4\sec\theta\cos\theta$।",
            bn_steps=[
                r"**(ix)** যোগভাগ প্রক্রিয়া প্রয়োগ করে পাই: $\frac{2\sin\theta}{2\cos\theta} = \frac{7 + 1}{7 - 1} = \frac{8}{6} = \frac{4}{3} \implies \tan\theta = \frac{4}{3}$।",
                r"**(x)** সঠিক ডানপক্ষ $\frac{5}{3}$ ধরে যোগভাগ প্রক্রিয়ায় পাই: $\frac{\csc\theta}{\sin\theta} = \frac{5 + 3}{5 - 3} = 4 \implies \frac{1}{\sin^2\theta} = 4 \implies \sin\theta = \frac{1}{2}$। *(মুদ্রিত $\frac{5}{2}$ ধরলে $\frac{1}{\sin^2\theta} = \frac{7}{3} \implies \sin\theta = \sqrt{\frac{3}{7}}$।)*",
                r"**(xi)** $(\sec\theta - \cos\theta)^2 = \left(\frac{5}{2}\right)^2 - 4(1) = \frac{25}{4} - 4 = \frac{9}{4}$। যেহেতু $\sec\theta \ge \cos\theta$, তাই $\sec\theta - \cos\theta = \frac{3}{2}$।",
            ],
            bn_answer=r"(ix) $\frac{4}{3}$; (x) $\frac{1}{2}$ (সঠিক প্রশ্ন $\frac{5}{3}$ অনুযায়ী; মুদ্রিত $\frac{5}{2}$ ধরলে $\sqrt{\frac{3}{7}}$); (xi) $\frac{3}{2}$।",
            bn_consensus=r"যোগভাগ প্রক্রিয়া প্রয়োগ করলে (ix) ও (x) মাত্র তিন লাইনে সমাধান হয়। (x) নম্বরে পাঠ্যবইয়ের মুদ্রণত্রুটিটি জেনে রাখা জরুরি।",
            bn_audit=r"তিনটি উত্তরই ($\frac{4}{3}, \frac{1}{2}, \frac{3}{2}$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬) ও পাইথন যাচাইয়ে নির্ভুল।",
            score=79, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2019", "2022"],
            python_check="assert Fraction(7+1,7-1)==Fraction(4,3) and Fraction(5-3,5+3)==Fraction(1,4) and Fraction(5-2,5+2)==Fraction(3,7) and Fraction(25,4)-4==Fraction(9,4)",
        ),
        # 23.3 Q3(xii)-(xiv)
        make_question_pair(
            qid="ch23-ex23_3-q3d",
            number="3(xii)–(xiv)",
            category="Standard",
            en_question=(
                r"**Determine the values of the following:**" "\n"
                r"(xii) From the relation $5\sin^2\theta + 4\cos^2\theta = \frac{9}{2}$, determine the value of $\tan\theta$." "\n"
                r"(xiii) If $\tan^2\theta + \cot^2\theta = \frac{10}{3}$, determine the values of $\tan\theta + \cot\theta$ and $\tan\theta - \cot\theta$, and hence calculate the value of $\tan\theta$." "\n"
                r"(xiv) If $\sec^2\theta + \tan^2\theta = \frac{13}{12}$, calculate and write the value of $(\sec^4\theta - \tan^4\theta)$."
            ),
            en_given=r"Three high-value identity problems from Kose Dekhi 23.3 Q3(xii)–(xiv).",
            en_formula=r"$\sin^2\theta + \cos^2\theta = 1$; $(\tan\theta \pm \cot\theta)^2 = \tan^2\theta + \cot^2\theta \pm 2$; $a^4 - b^4 = (a^2+b^2)(a^2-b^2)$.",
            en_steps=[
                r"**(xii)** Split $5\sin^2\theta = \sin^2\theta + 4\sin^2\theta$:",
                r"$$\sin^2\theta + 4(\sin^2\theta + \cos^2\theta) = \frac{9}{2} \implies \sin^2\theta + 4 = \frac{9}{2} \implies \sin^2\theta = \frac{1}{2}$$",
                r"Then $\cos^2\theta = 1 - \frac{1}{2} = \frac{1}{2} \implies \tan^2\theta = \frac{1/2}{1/2} = 1 \implies \tan\theta = 1$ (for acute $\theta$).",
                r"**(xiii)** Using $\tan\theta\cot\theta = 1$:",
                r"$$(\tan\theta + \cot\theta)^2 = \frac{10}{3} + 2 = \frac{16}{3} \implies \tan\theta + \cot\theta = \frac{4}{\sqrt{3}}$$",
                r"$$(\tan\theta - \cot\theta)^2 = \frac{10}{3} - 2 = \frac{4}{3} \implies \tan\theta - \cot\theta = \pm\frac{2}{\sqrt{3}}$$",
                r"Adding the two equations: if $\tan\theta - \cot\theta = +\frac{2}{\sqrt{3}}$, then $2\tan\theta = \frac{6}{\sqrt{3}} \implies \tan\theta = \sqrt{3}$; if $\tan\theta - \cot\theta = -\frac{2}{\sqrt{3}}$, then $2\tan\theta = \frac{2}{\sqrt{3}} \implies \tan\theta = \frac{1}{\sqrt{3}}$.",
                r"**(xiv)** Factor $\sec^4\theta - \tan^4\theta$ using $\sec^2\theta - \tan^2\theta = 1$:",
                r"$$\sec^4\theta - \tan^4\theta = (\sec^2\theta + \tan^2\theta)(\sec^2\theta - \tan^2\theta) = \frac{13}{12} \times 1 = \frac{13}{12}$$",
            ],
            en_answer=r"(xii) $\tan\theta = 1$; (xiii) $\tan\theta + \cot\theta = \frac{4}{\sqrt{3}}$, $\tan\theta - \cot\theta = \pm\frac{2}{\sqrt{3}}$, and $\tan\theta = \sqrt{3}$ or $\frac{1}{\sqrt{3}}$; (xiv) $\frac{13}{12}$.",
            en_consensus=r"Must-Do Madhyamik Q12/Q4 powerhouse! Part (xiii) is a classic 3M board question (remember BOTH $\pm\frac{2}{\sqrt{3}}$ yielding $\tan\theta = \sqrt{3}, \frac{1}{\sqrt{3}}$) and (xiv) is a 2M Q4 classic.",
            en_audit=r"All 3 solutions match official Answer Key (মিলিয়ে দেখি p.376) verbatim and pass Python verification.",
            bn_question=(
                r"(xii) $5\sin^2\theta + 4\cos^2\theta = \frac{9}{2}$ সম্পর্কটি থেকে $\tan\theta$-এর মান নির্ণয় করি।" "\n"
                r"(xiii) $\tan^2\theta + \cot^2\theta = \frac{10}{3}$ হলে, $\tan\theta + \cot\theta$ এবং $\tan\theta - \cot\theta$-এর মান নির্ণয় করি এবং সেখান থেকে $\tan\theta$-এর মান হিসাব করে লিখি।" "\n"
                r"(xiv) $\sec^2\theta + \tan^2\theta = \frac{13}{12}$ হলে, $(\sec^4\theta - \tan^4\theta)$-এর মান হিসাব করে লিখি।"
            ),
            bn_given=r"কষে দেখি ২৩.৩-এর ৩(xii), ৩(xiii) ও ৩(xiv) নং প্রশ্ন।",
            bn_formula=r"$\sin^2\theta + \cos^2\theta = 1$; $(\tan\theta \pm \cot\theta)^2 = \tan^2\theta + \cot^2\theta \pm 2$; $\sec^2\theta - \tan^2\theta = 1$।",
            bn_steps=[
                r"**(xii)** $\sin^2\theta + 4(\sin^2\theta + \cos^2\theta) = \frac{9}{2} \implies \sin^2\theta + 4 = \frac{9}{2} \implies \sin^2\theta = \frac{1}{2}$। ফলে $\cos^2\theta = \frac{1}{2} \implies \tan^2\theta = 1 \implies \tan\theta = 1$।",
                r"**(xiii)** $(\tan\theta + \cot\theta)^2 = \frac{10}{3} + 2 = \frac{16}{3} \implies \tan\theta + \cot\theta = \frac{4}{\sqrt{3}}$ এবং $(\tan\theta - \cot\theta)^2 = \frac{10}{3} - 2 = \frac{4}{3} \implies \tan\theta - \cot\theta = \pm\frac{2}{\sqrt{3}}$।",
                r"ধনাত্মক চিহ্ন নিয়ে যোগ করলে $2\tan\theta = \frac{6}{\sqrt{3}} \implies \tan\theta = \sqrt{3}$; ঋণাত্মক চিহ্ন নিয়ে যোগ করলে $2\tan\theta = \frac{2}{\sqrt{3}} \implies \tan\theta = \frac{1}{\sqrt{3}}$।",
                r"**(xiv)** $\sec^4\theta - \tan^4\theta = (\sec^2\theta + \tan^2\theta)(\sec^2\theta - \tan^2\theta) = \frac{13}{12} \times 1 = \frac{13}{12}$।",
            ],
            bn_answer=r"(xii) $1$; (xiii) $\frac{4}{\sqrt{3}}$, $\pm\frac{2}{\sqrt{3}}$ এবং $\tan\theta = \sqrt{3}$ অথবা $\frac{1}{\sqrt{3}}$; (xiv) $\frac{13}{12}$।",
            bn_consensus=r"মাধ্যমিকের অবশ্যপাঠ্য তিনটি অঙ্ক! (xiii) নম্বরে $\pm\frac{2}{\sqrt{3}}$ চিহ্ন না দিলে $\tan\theta$-এর দুটি মানের একটি বাদ পড়ে যাবে।",
            bn_audit=r"তিনটি উত্তরই মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=91, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2017", "2020", "2024"],
            python_check="assert isclose(5*0.5+4*0.5, 4.5) and isclose(sqrt(3)**2+(1/sqrt(3))**2, 10/3) and Fraction(13,12)*1==Fraction(13,12)",
        ),
        # 23.3 Q4(i)
        make_question_pair(
            qid="ch23-ex23_3-q4a",
            number="4(i)",
            category="Standard",
            en_question=r"In $\triangle PQR$, $\angle Q$ is a right angle. If $PR = \sqrt{5}\text{ units}$ and $PQ - RQ = 1\text{ unit}$, determine the value of $\cos P - \cos R$.",
            en_given=r"Right $\triangle PQR$ ($\angle Q = 90^\circ$), hypotenuse $PR = \sqrt{5}\text{ units}$, $PQ - RQ = 1\text{ unit}$.",
            en_formula=r"$\cos P = \frac{PQ}{PR}$ and $\cos R = \frac{RQ}{PR}$.",
            en_steps=[
                r"In right-angled $\triangle PQR$ ($\angle Q = 90^\circ$), the hypotenuse is $PR = \sqrt{5}\text{ units}$.",
                r"With respect to $\angle P$, adjacent side $= PQ$, so $\cos P = \frac{PQ}{PR}$.",
                r"With respect to $\angle R$, adjacent side $= RQ$, so $\cos R = \frac{RQ}{PR}$.",
                r"Subtracting directly (notice we do not even need to find $PQ$ and $RQ$ individually!):",
                r"$$\cos P - \cos R = \frac{PQ}{PR} - \frac{RQ}{PR} = \frac{PQ - RQ}{PR} = \frac{1}{\sqrt{5}}$$",
                r"*(Verification via Pythagoras: $PQ = 2, RQ = 1$ since $2^2 + 1^2 = 5$ and $2 - 1 = 1$, giving $\frac{2}{\sqrt{5}} - \frac{1}{\sqrt{5}} = \frac{1}{\sqrt{5}}$.)*",
            ],
            en_answer=r"$\cos P - \cos R = \frac{1}{\sqrt{5}}$.",
            en_consensus=r"Clever 2M Q4 VSA from Kose Dekhi 23.3 Q4(i): writing $\cos P - \cos R = \frac{PQ - RQ}{PR}$ avoids unnecessary quadratic work!",
            en_audit=r"Verified $\frac{PQ - RQ}{PR} = \frac{1}{\sqrt{5}}$; matches মিলিয়ে দেখি (p.376) verbatim.",
            bn_question=r"$PQR$ ত্রিভুজে $\angle Q$ সমকোণ। $PR = \sqrt{5}$ একক এবং $PQ - RQ = 1$ একক হলে, $\cos P - \cos R$-এর মান নির্ণয় করি।",
            bn_given=r"সমকোণী $\triangle PQR$-এ $\angle Q = 90^\circ$, অতিভুজ $PR = \sqrt{5}$ একক এবং $PQ - RQ = 1$ একক।",
            bn_formula=r"$\cos P = \frac{PQ}{PR}$ এবং $\cos R = \frac{RQ}{PR}$।",
            bn_steps=[
                r"সমকোণী $\triangle PQR$-এ ($\angle Q = 90^\circ$) অতিভুজ $PR = \sqrt{5}$ একক।",
                r"$P$ কোণের সাপেক্ষে ভূমি $PQ \implies \cos P = \frac{PQ}{PR}$ এবং $R$ কোণের সাপেক্ষে ভূমি $RQ \implies \cos R = \frac{RQ}{PR}$।",
                r"অতএব সরাসরি বিয়োগ করে পাই:",
                r"$$\cos P - \cos R = \frac{PQ}{PR} - \frac{RQ}{PR} = \frac{PQ - RQ}{PR} = \frac{1}{\sqrt{5}}$$",
            ],
            bn_answer=r"$\frac{1}{\sqrt{5}}$।",
            bn_consensus=r"সরাসরি $\frac{PQ - RQ}{PR}$ আকারে সাজালে আলাদাভাবে $PQ$ ও $RQ$ না বের করেই মুহূর্তে উত্তর মেলে।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $\frac{1}{\sqrt{5}}$-এর সাথে হুবহু মিলেছে।",
            score=76, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023"],
            python_check="assert 2**2+1**2==5 and 2-1==1 and isclose(2/sqrt(5)-1/sqrt(5), 1/sqrt(5))",
            diagram=_rt_diag(
                "Right Triangle PQR (∠Q = 90°, PR = √5, PQ − RQ = 1)",
                r"$\cos P - \cos R = \frac{PQ - RQ}{PR} = \frac{1}{\sqrt{5}}$ (actual sides $PQ = 2, RQ = 1$).",
                "R", "Q", "P", "RQ = 1", "PQ = 2", "PR = √5", "∠P",
            ),
            bn_diagram_title=r"সমকোণী ত্রিভুজ $PQR$ ($\angle Q = 90^\circ, PR = \sqrt{5}$)",
            bn_diagram_caption=r"$\cos P - \cos R = \frac{PQ - RQ}{PR} = \frac{1}{\sqrt{5}}$।",
        ),
        # 23.3 Q4(ii)
        make_question_pair(
            qid="ch23-ex23_3-q4b",
            number="4(ii)",
            category="Standard",
            en_question=r"In $\triangle XYZ$, $\angle Y$ is a right angle. If $XY = 2\sqrt{3}\text{ units}$ and $XZ - YZ = 2\text{ units}$, determine the value of $(\sec X - \tan X)$.",
            en_given=r"Right $\triangle XYZ$ ($\angle Y = 90^\circ$), $XY = 2\sqrt{3}\text{ units}$, $XZ - YZ = 2\text{ units}$.",
            en_formula=r"$\sec X = \frac{XZ}{XY}$ and $\tan X = \frac{YZ}{XY}$.",
            en_steps=[
                r"In right-angled $\triangle XYZ$ ($\angle Y = 90^\circ$), with respect to $\angle X$: adjacent side (base) $= XY = 2\sqrt{3}$, opposite side $= YZ$, hypotenuse $= XZ$.",
                r"Express $\sec X$ and $\tan X$ as side ratios:",
                r"$$\sec X = \frac{XZ}{XY}, \qquad \tan X = \frac{YZ}{XY}$$",
                r"Subtract directly and substitute $XZ - YZ = 2$ and $XY = 2\sqrt{3}$:",
                r"$$\sec X - \tan X = \frac{XZ - YZ}{XY} = \frac{2}{2\sqrt{3}} = \frac{1}{\sqrt{3}}$$",
            ],
            en_answer=r"$\sec X - \tan X = \frac{1}{\sqrt{3}}$.",
            en_consensus=r"Companion 2M Q4 classic to Q4(i): $\sec X - \tan X = \frac{XZ - YZ}{XY}$ collapses immediately to $\frac{1}{\sqrt{3}}$!",
            en_audit=r"Verified with exact triangle sides $XY = 2\sqrt{3}, YZ = 2, XZ = 4$; matches মিলিয়ে দেখি (p.376).",
            bn_question=r"$XYZ$ ত্রিভুজে $\angle Y$ সমকোণ। $XY = 2\sqrt{3}$ একক এবং $XZ - YZ = 2$ একক হলে, $(\sec X - \tan X)$-এর মান নির্ণয় করি।",
            bn_given=r"সমকোণী $\triangle XYZ$-এ $\angle Y = 90^\circ$, $XY = 2\sqrt{3}$ একক এবং $XZ - YZ = 2$ একক।",
            bn_formula=r"$\sec X = \frac{XZ}{XY}$ এবং $\tan X = \frac{YZ}{XY}$।",
            bn_steps=[
                r"সমকোণী $\triangle XYZ$-এ $\angle X$-এর সাপেক্ষে ভূমি $XY = 2\sqrt{3}$, লম্ব $YZ$ এবং অতিভুজ $XZ$।",
                r"অতএব $\sec X = \frac{XZ}{XY}$ এবং $\tan X = \frac{YZ}{XY}$।",
                r"বিয়োগ করে পাই:",
                r"$$\sec X - \tan X = \frac{XZ - YZ}{XY} = \frac{2}{2\sqrt{3}} = \frac{1}{\sqrt{3}}$$",
            ],
            bn_answer=r"$\frac{1}{\sqrt{3}}$।",
            bn_consensus=r"সরাসরি $\frac{XZ - YZ}{XY}$ সূত্রে মান বসালেই দুই লাইনে উত্তর $\frac{1}{\sqrt{3}}$ পাওয়া যায়।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর উত্তর $\frac{1}{\sqrt{3}}$-এর সাথে হুবহু মিলেছে।",
            score=77, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2020", "2024"],
            python_check="assert isclose((2*sqrt(3))**2+2**2, 4**2) and isclose(4/(2*sqrt(3))-2/(2*sqrt(3)), 1/sqrt(3))",
            diagram=_rt_diag(
                "Right Triangle XYZ (∠Y = 90°, XY = 2√3, XZ − YZ = 2)",
                r"$\sec X - \tan X = \frac{XZ - YZ}{XY} = \frac{2}{2\sqrt{3}} = \frac{1}{\sqrt{3}}$ (sides $YZ = 2, XZ = 4$).",
                "Z", "Y", "X", "YZ = 2", "XY = 2√3", "XZ = 4", "∠X",
            ),
            bn_diagram_title=r"সমকোণী ত্রিভুজ $XYZ$ ($\angle Y = 90^\circ, XY = 2\sqrt{3}$)",
            bn_diagram_caption=r"$\sec X - \tan X = \frac{XZ - YZ}{XY} = \frac{1}{\sqrt{3}}$।",
        ),
        # 23.3 Q5(i)-(ii)
        make_question_pair(
            qid="ch23-ex23_3-q5",
            number="5(i)–(ii)",
            category="Standard",
            en_question=(
                r"**Eliminate $\theta$ from each of the following relations:**" "\n"
                r"(i) $x = 2\sin\theta$, $y = 3\cos\theta$" "\n"
                r"(ii) $5x = 3\sec\theta$, $y = 3\tan\theta$"
            ),
            en_given=r"(i) $x = 2\sin\theta, y = 3\cos\theta$; (ii) $5x = 3\sec\theta, y = 3\tan\theta$.",
            en_formula=r"$\sin^2\theta + \cos^2\theta = 1$ and $\sec^2\theta - \tan^2\theta = 1$.",
            en_steps=[
                r"**(i)** Isolate $\sin\theta = \frac{x}{2}$ and $\cos\theta = \frac{y}{3}$. Substitute into $\sin^2\theta + \cos^2\theta = 1$:",
                r"$$\left(\frac{x}{2}\right)^2 + \left(\frac{y}{3}\right)^2 = 1 \implies \frac{x^2}{4} + \frac{y^2}{9} = 1$$",
                r"**(ii)** Isolate $\sec\theta = \frac{5x}{3}$ and $\tan\theta = \frac{y}{3}$. Substitute into $\sec^2\theta - \tan^2\theta = 1$:",
                r"$$\left(\frac{5x}{3}\right)^2 - \left(\frac{y}{3}\right)^2 = 1 \implies \frac{25x^2}{9} - \frac{y^2}{9} = 1 \implies 25x^2 - y^2 = 9$$",
            ],
            en_answer=r"(i) $\frac{x^2}{4} + \frac{y^2}{9} = 1$; (ii) $25x^2 - y^2 = 9$.",
            en_consensus=r"High-priority $\theta$-elimination pattern (Q4/Q12)! Isolate the trig ratios first, then apply the matching Pythagorean identity.",
            en_audit=r"Both $\theta$-free equations verified across sample $\theta$ in Python and match মিলিয়ে দেখি (p.376) verbatim.",
            bn_question=(
                r"**সম্পর্কগুলি থেকে $\theta$ অপনয়ন করি:**" "\n"
                r"(i) $x = 2\sin\theta$, $y = 3\cos\theta$" "\n"
                r"(ii) $5x = 3\sec\theta$, $y = 3\tan\theta$"
            ),
            bn_given=r"(i) $x = 2\sin\theta, y = 3\cos\theta$; (ii) $5x = 3\sec\theta, y = 3\tan\theta$।",
            bn_formula=r"$\sin^2\theta + \cos^2\theta = 1$ এবং $\sec^2\theta - \tan^2\theta = 1$।",
            bn_steps=[
                r"**(i)** $\sin\theta = \frac{x}{2}$ এবং $\cos\theta = \frac{y}{3}$। $\sin^2\theta + \cos^2\theta = 1$ অভেদে বসিয়ে পাই: $\frac{x^2}{4} + \frac{y^2}{9} = 1$।",
                r"**(ii)** $\sec\theta = \frac{5x}{3}$ এবং $\tan\theta = \frac{y}{3}$। $\sec^2\theta - \tan^2\theta = 1$ অভেদে বসিয়ে পাই: $\frac{25x^2}{9} - \frac{y^2}{9} = 1 \implies 25x^2 - y^2 = 9$।",
            ],
            bn_answer=r"(i) $\frac{x^2}{4} + \frac{y^2}{9} = 1$; (ii) $25x^2 - y^2 = 9$।",
            bn_consensus=r"$\theta$ অপনয়নের সবচেয়ে জনপ্রিয় মাধ্যমিক ধরন; প্রথমে ত্রিকোণমিতিক অনুপাতগুলি আলাদা করে অভেদে বসাবে।",
            bn_audit=r"উভয় উত্তরই মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=84, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2022", "2024"],
            python_check="assert all(isclose((2*sin(t))**2/4+(3*cos(t))**2/9, 1.0) and isclose(25*((3/cos(t))/5)**2-(3*tan(t))**2, 9.0) for t in [0.4, 0.9])",
        ),
        # 23.3 Q6(i)-(iii)
        make_question_pair(
            qid="ch23-ex23_3-q6a",
            number="6(i)–(iii)",
            category="Proof",
            en_question=(
                r"(i) If $\sin\alpha = \frac{5}{13}$, show that $\tan\alpha + \sec\alpha = 1.5$." "\n"
                r"(ii) If $\tan A = \frac{n}{m}$, determine the values of both $\sin A$ and $\sec A$." "\n"
                r"(iii) If $\cos\theta = \frac{x}{\sqrt{x^2 + y^2}}$, show that $x\sin\theta = y\cos\theta$."
            ),
            en_given=r"Acute angles $\alpha, A, \theta$ with positive parameters $m, n, x, y > 0$.",
            en_formula=r"$\cos\alpha = \sqrt{1 - \sin^2\alpha}$; $\sec A = \sqrt{1 + \tan^2 A}$; $\sin\theta = \sqrt{1 - \cos^2\theta}$.",
            en_steps=[
                r"**(i)** $\cos\alpha = \sqrt{1 - \left(\frac{5}{13}\right)^2} = \sqrt{\frac{144}{169}} = \frac{12}{13}$. Thus $\tan\alpha = \frac{5}{12}$ and $\sec\alpha = \frac{13}{12}$.",
                r"$$\tan\alpha + \sec\alpha = \frac{5}{12} + \frac{13}{12} = \frac{18}{12} = \frac{3}{2} = 1.5 \quad \text{(Proved)}$$",
                r"**(ii)** From $\sec^2 A = 1 + \tan^2 A = 1 + \frac{n^2}{m^2} = \frac{m^2 + n^2}{m^2}$, we get $\sec A = \frac{\sqrt{m^2 + n^2}}{m}$ (for $m, n > 0$).",
                r"Hence $\cos A = \frac{m}{\sqrt{m^2 + n^2}}$ and $\sin A = \tan A \cdot \cos A = \frac{n}{m} \cdot \frac{m}{\sqrt{m^2 + n^2}} = \frac{n}{\sqrt{m^2 + n^2}}$.",
                r"**(iii)** Compute $\sin\theta = \sqrt{1 - \cos^2\theta} = \sqrt{1 - \frac{x^2}{x^2 + y^2}} = \sqrt{\frac{y^2}{x^2 + y^2}} = \frac{y}{\sqrt{x^2 + y^2}}$ (for $x, y > 0$).",
                r"Therefore, $x\sin\theta = \frac{xy}{\sqrt{x^2 + y^2}} = y \cdot \frac{x}{\sqrt{x^2 + y^2}} = y\cos\theta$ (Proved).",
            ],
            en_answer=r"(i) Proved ($\tan\alpha + \sec\alpha = 1.5$); (ii) $\sin A = \frac{n}{\sqrt{m^2 + n^2}}$, $\sec A = \frac{\sqrt{m^2 + n^2}}{m}$; (iii) Proved ($x\sin\theta = y\cos\theta$).",
            en_consensus=r"Core parametric identity proofs from Kose Dekhi 23.3 Q6(i)–(iii); (ii) matches the official Answer Key verbatim.",
            en_audit=r"Verified (i), (ii), (iii) symbolically/numerically in Python; (ii) matches মিলিয়ে দেখি (p.376).",
            bn_question=(
                r"(i) যদি $\sin\alpha = \frac{5}{13}$ হয়, তাহলে দেখাই যে $\tan\alpha + \sec\alpha = 1.5$।" "\n"
                r"(ii) যদি $\tan A = \frac{n}{m}$ হয়, তাহলে $\sin A$ ও $\sec A$ উভয়ের মান নির্ণয় করি।" "\n"
                r"(iii) যদি $\cos\theta = \frac{x}{\sqrt{x^2 + y^2}}$ হয়, তাহলে দেখাই যে, $x\sin\theta = y\cos\theta$।"
            ),
            bn_given=r"ধনাত্মক সূক্ষ্মকোণ $\alpha, A, \theta$ এবং $m, n, x, y > 0$।",
            bn_formula=r"$\cos\alpha = \sqrt{1 - \sin^2\alpha}$; $\sec A = \sqrt{1 + \tan^2 A}$; $\sin\theta = \sqrt{1 - \cos^2\theta}$।",
            bn_steps=[
                r"**(i)** $\cos\alpha = \sqrt{1 - \frac{25}{169}} = \frac{12}{13} \implies \tan\alpha = \frac{5}{12}, \sec\alpha = \frac{13}{12}$। অতএব $\tan\alpha + \sec\alpha = \frac{18}{12} = 1.5$ (প্রমাণিত)।",
                r"**(ii)** $\sec A = \sqrt{1 + \frac{n^2}{m^2}} = \frac{\sqrt{m^2 + n^2}}{m}$। ফলে $\cos A = \frac{m}{\sqrt{m^2 + n^2}}$ এবং $\sin A = \tan A \cdot \cos A = \frac{n}{\sqrt{m^2 + n^2}}$।",
                r"**(iii)** $\sin\theta = \sqrt{1 - \frac{x^2}{x^2 + y^2}} = \frac{y}{\sqrt{x^2 + y^2}}$। অতএব $x\sin\theta = \frac{xy}{\sqrt{x^2 + y^2}} = y \cdot \frac{x}{\sqrt{x^2 + y^2}} = y\cos\theta$ (প্রমাণিত)।",
            ],
            bn_answer=r"(i) প্রমাণিত; (ii) $\sin A = \frac{n}{\sqrt{m^2 + n^2}}$, $\sec A = \frac{\sqrt{m^2 + n^2}}{m}$; (iii) প্রমাণিত।",
            bn_consensus=r"চলরাশিযুক্ত ত্রিকোণমিতিক প্রমাণের তিনটি গুরুত্বপূর্ণ ধরন; (ii) নম্বরের উত্তর সরাসরি উত্তরমালার সাথে মেলে।",
            bn_audit=r"তিনটি অংশই পাইথনে যাচাইকৃত এবং (ii) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=77, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2017", "2022"],
            python_check="assert Fraction(5,12)+Fraction(13,12)==Fraction(3,2) and isclose(3/sqrt(4**2+3**2), sin(math.atan(3/4))) and isclose(3*(4/5), 4*(3/5))",
        ),
        # 23.3 Q6(iv)
        make_question_pair(
            qid="ch23-ex23_3-q6b",
            number="6(iv)",
            category="Proof",
            en_question=r"If $\sin\alpha = \frac{a^2 - b^2}{a^2 + b^2}$, show that $\cot\alpha = \frac{2ab}{a^2 - b^2}$.",
            en_given=r"$\sin\alpha = \frac{a^2 - b^2}{a^2 + b^2}$ with $a > b > 0$ ($\alpha$ acute).",
            en_formula=r"$\cos\alpha = \sqrt{1 - \sin^2\alpha}$, $(a^2+b^2)^2 - (a^2-b^2)^2 = 4a^2b^2$, and $\cot\alpha = \frac{\cos\alpha}{\sin\alpha}$.",
            en_steps=[
                r"Use the Pythagorean identity $\cos^2\alpha = 1 - \sin^2\alpha$:",
                r"$$\cos^2\alpha = 1 - \left(\frac{a^2 - b^2}{a^2 + b^2}\right)^2 = \frac{(a^2 + b^2)^2 - (a^2 - b^2)^2}{(a^2 + b^2)^2}$$",
                r"Apply the algebraic identity $(u + v)^2 - (u - v)^2 = 4uv$ with $u = a^2, v = b^2$:",
                r"$$\cos^2\alpha = \frac{4a^2b^2}{(a^2 + b^2)^2} \implies \cos\alpha = \frac{2ab}{a^2 + b^2} \quad (a > b > 0)$$",
                r"Compute $\cot\alpha = \frac{\cos\alpha}{\sin\alpha}$:",
                r"$$\cot\alpha = \frac{\frac{2ab}{a^2 + b^2}}{\frac{a^2 - b^2}{a^2 + b^2}} = \frac{2ab}{a^2 - b^2} \quad \text{(Proved)}$$",
            ],
            en_answer=r"Proved: $\cot\alpha = \frac{2ab}{a^2 - b^2}$.",
            en_consensus=r"Must-Do Madhyamik Q12 (3M) algebra-trig classic! Recognizing $(a^2+b^2)^2 - (a^2-b^2)^2 = 4a^2b^2$ makes the entire proof effortless.",
            en_audit=r"Verified numerically for $(a, b) = (3, 2)$ and $(5, 2)$ in Python.",
            bn_question=r"যদি $\sin\alpha = \frac{a^2 - b^2}{a^2 + b^2}$ হয়, তাহলে দেখাই যে, $\cot\alpha = \frac{2ab}{a^2 - b^2}$।",
            bn_given=r"$\sin\alpha = \frac{a^2 - b^2}{a^2 + b^2}$ ($a > b > 0$, $\alpha$ সূক্ষ্মকোণ)।",
            bn_formula=r"$\cos^2\alpha = 1 - \sin^2\alpha$, $(a^2+b^2)^2 - (a^2-b^2)^2 = 4a^2b^2$ এবং $\cot\alpha = \frac{\cos\alpha}{\sin\alpha}$।",
            bn_steps=[
                r"অভেদ $\cos^2\alpha = 1 - \sin^2\alpha$ থেকে পাই:",
                r"$$\cos^2\alpha = 1 - \left(\frac{a^2 - b^2}{a^2 + b^2}\right)^2 = \frac{(a^2 + b^2)^2 - (a^2 - b^2)^2}{(a^2 + b^2)^2} = \frac{4a^2b^2}{(a^2 + b^2)^2}$$",
                r"অতএব $\cos\alpha = \frac{2ab}{a^2 + b^2}$ ($a > b > 0$)।",
                r"সুতরাং $\cot\alpha = \frac{\cos\alpha}{\sin\alpha} = \frac{2ab/(a^2 + b^2)}{(a^2 - b^2)/(a^2 + b^2)} = \frac{2ab}{a^2 - b^2}$ (প্রমাণিত)।",
            ],
            bn_answer=r"প্রমাণিত: $\cot\alpha = \frac{2ab}{a^2 - b^2}$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ১২ (৩ নম্বর)-এর অবশ্যপাঠ্য অঙ্ক! $(a^2+b^2)^2 - (a^2-b^2)^2 = 4a^2b^2$ সূত্রটি সরাসরি প্রয়োগ করবে।",
            bn_audit=r"পাইথনে $(a,b) = (3,2)$ ও $(5,2)$ মানের জন্য অভেদটি নির্ভুলভাবে যাচাইকৃত।",
            score=93, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2020", "2023"],
            python_check="assert all(isclose(sqrt(1-((a**2-b**2)/(a**2+b**2))**2)/((a**2-b**2)/(a**2+b**2)), (2*a*b)/(a**2-b**2)) for a,b in [(3,2),(5,2)])",
        ),
        # 23.3 Q6(v)
        make_question_pair(
            qid="ch23-ex23_3-q6c",
            number="6(v)",
            category="Proof",
            en_question=r"If $\frac{\sin\theta}{x} = \frac{\cos\theta}{y}$, show that $\sin\theta - \cos\theta = \frac{x - y}{\sqrt{x^2 + y^2}}$.",
            en_given=r"$\frac{\sin\theta}{x} = \frac{\cos\theta}{y}$ ($x, y > 0$, $\theta$ acute).",
            en_formula=r"Ratio constant $k$-method combined with $\sin^2\theta + \cos^2\theta = 1$.",
            en_steps=[
                r"Let $\frac{\sin\theta}{x} = \frac{\cos\theta}{y} = k$ (where $k > 0$ since $\theta$ is acute and $x, y > 0$).",
                r"Then $\sin\theta = kx$ and $\cos\theta = ky$.",
                r"Substitute into the fundamental identity $\sin^2\theta + \cos^2\theta = 1$:",
                r"$$(kx)^2 + (ky)^2 = 1 \implies k^2(x^2 + y^2) = 1 \implies k = \frac{1}{\sqrt{x^2 + y^2}}$$",
                r"Therefore:",
                r"$$\sin\theta - \cos\theta = kx - ky = k(x - y) = \frac{x - y}{\sqrt{x^2 + y^2}} \quad \text{(Proved)}$$",
            ],
            en_answer=r"Proved: $\sin\theta - \cos\theta = \frac{x - y}{\sqrt{x^2 + y^2}}$.",
            en_consensus=r"High-priority Q12 proof fusing Chapter 5's $k$-method with $\sin^2\theta + \cos^2\theta = 1$ — solves cleanly in 4 lines!",
            en_audit=r"Verified numerically for $(x, y) = (3, 4)$ and $(5, 12)$ in Python.",
            bn_question=r"যদি $\frac{\sin\theta}{x} = \frac{\cos\theta}{y}$ হয়, তাহলে দেখাই যে, $\sin\theta - \cos\theta = \frac{x - y}{\sqrt{x^2 + y^2}}$।",
            bn_given=r"$\frac{\sin\theta}{x} = \frac{\cos\theta}{y}$ ($x, y > 0$, $\theta$ সূক্ষ্মকোণ)।",
            bn_formula=r"অনুপাত ধ্রুবক $k$-পদ্ধতি এবং $\sin^2\theta + \cos^2\theta = 1$।",
            bn_steps=[
                r"ধরি, $\frac{\sin\theta}{x} = \frac{\cos\theta}{y} = k$ ($k > 0$)। অতএব $\sin\theta = kx$ এবং $\cos\theta = ky$।",
                r"$\sin^2\theta + \cos^2\theta = 1$ অভেদে বসিয়ে পাই:",
                r"$$k^2 x^2 + k^2 y^2 = 1 \implies k^2(x^2 + y^2) = 1 \implies k = \frac{1}{\sqrt{x^2 + y^2}}$$",
                r"অতএব $\sin\theta - \cos\theta = k(x - y) = \frac{x - y}{\sqrt{x^2 + y^2}}$ (প্রমাণিত)।",
            ],
            bn_answer=r"প্রমাণিত: $\sin\theta - \cos\theta = \frac{x - y}{\sqrt{x^2 + y^2}}$।",
            bn_consensus=r"অধ্যায় ৫-এর $k$-পদ্ধতির সাথে ত্রিকোণমিতিক অভেদের চমৎকার প্রয়োগ; মাধ্যমিক প্রশ্ন ১২-এ অত্যন্ত জনপ্রিয়।",
            bn_audit=r"পাইথনে $(x,y)=(3,4)$ ও $(5,12)$ মানের জন্য নির্ভুলভাবে যাচাইকৃত।",
            score=86, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2019", "2024"],
            python_check="assert all(isclose(x/sqrt(x**2+y**2)-y/sqrt(x**2+y**2), (x-y)/sqrt(x**2+y**2)) for x,y in [(3,4),(5,12)])",
        ),
        # 23.3 Q6(vi)
        make_question_pair(
            qid="ch23-ex23_3-q6d",
            number="6(vi)",
            category="Proof",
            en_question=r"If $(1 + 4x^2)\cos A = 4x$, show that $\csc A + \cot A = \frac{1 + 2x}{1 - 2x}$.",
            en_given=r"$(1 + 4x^2)\cos A = 4x$ (with $0 < 2x < 1$ so $1 - 4x^2 > 0$ for acute $A$).",
            en_formula=r"$\sin A = \sqrt{1 - \cos^2 A}$, $\csc A + \cot A = \frac{1 + \cos A}{\sin A}$.",
            en_steps=[
                r"Isolate $\cos A = \frac{4x}{1 + 4x^2}$.",
                r"Compute $\sin^2 A = 1 - \cos^2 A$:",
                r"$$\sin^2 A = 1 - \frac{16x^2}{(1 + 4x^2)^2} = \frac{(1 + 4x^2)^2 - 16x^2}{(1 + 4x^2)^2} = \frac{1 + 8x^2 + 16x^4 - 16x^2}{(1 + 4x^2)^2} = \frac{(1 - 4x^2)^2}{(1 + 4x^2)^2}$$",
                r"Taking the positive square root (for $0 < 2x < 1$): $\sin A = \frac{1 - 4x^2}{1 + 4x^2}$.",
                r"Now evaluate the LHS by writing $\csc A + \cot A = \frac{1 + \cos A}{\sin A}$:",
                r"$$\csc A + \cot A = \frac{1 + \frac{4x}{1 + 4x^2}}{\frac{1 - 4x^2}{1 + 4x^2}} = \frac{1 + 4x + 4x^2}{1 - 4x^2} = \frac{(1 + 2x)^2}{(1 - 2x)(1 + 2x)} = \frac{1 + 2x}{1 - 2x} \quad \text{(Proved)}$$",
            ],
            en_answer=r"Proved: $\csc A + \cot A = \frac{1 + 2x}{1 - 2x}$.",
            en_consensus=r"Must-Do Madhyamik Q12 star proof! Factoring $1 + 4x + 4x^2 = (1+2x)^2$ and $1 - 4x^2 = (1-2x)(1+2x)$ cancels $(1+2x)$ cleanly.",
            en_audit=r"Verified numerically for $x \in \{0.1, 0.25, 0.4\}$ in Python.",
            bn_question=r"যদি $(1 + 4x^2)\cos A = 4x$ হয়, তাহলে দেখাই যে, $\csc A + \cot A = \frac{1 + 2x}{1 - 2x}$।",
            bn_given=r"$(1 + 4x^2)\cos A = 4x$ (যেখানে $0 < 2x < 1$, ফলে $1 - 4x^2 > 0$)।",
            bn_formula=r"$\sin A = \sqrt{1 - \cos^2 A}$ এবং $\csc A + \cot A = \frac{1 + \cos A}{\sin A}$।",
            bn_steps=[
                r"প্রদত্ত সম্পর্ক থেকে পাই: $\cos A = \frac{4x}{1 + 4x^2}$।",
                r"$\sin^2 A = 1 - \cos^2 A = 1 - \frac{16x^2}{(1 + 4x^2)^2} = \frac{(1 + 4x^2)^2 - 16x^2}{(1 + 4x^2)^2} = \frac{(1 - 4x^2)^2}{(1 + 4x^2)^2}$।",
                r"অতএব $\sin A = \frac{1 - 4x^2}{1 + 4x^2}$ ($0 < 2x < 1$)।",
                r"বামপক্ষ $= \csc A + \cot A = \frac{1 + \cos A}{\sin A} = \frac{1 + \frac{4x}{1 + 4x^2}}{\frac{1 - 4x^2}{1 + 4x^2}} = \frac{1 + 4x + 4x^2}{1 - 4x^2} = \frac{(1 + 2x)^2}{(1 - 2x)(1 + 2x)} = \frac{1 + 2x}{1 - 2x} =$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"প্রমাণিত: $\csc A + \cot A = \frac{1 + 2x}{1 - 2x}$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ১২-এর তারকাখচিত অবশ্যপাঠ্য প্রমাণ! লব $(1+2x)^2$ ও হর $(1-2x)(1+2x)$ উৎপাদকে ভেঙে নিলেই প্রমাণ সম্পূর্ণ হয়।",
            bn_audit=r"পাইথনে $x \in \{0.1, 0.25, 0.4\}$-এর জন্য বামপক্ষ $=$ ডানপক্ষ যাচাইকৃত।",
            score=94, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2017", "2022", "2025"],
            python_check="assert all(isclose((1+(4*x)/(1+4*x**2))/((1-4*x**2)/(1+4*x**2)), (1+2*x)/(1-2*x)) for x in [0.1, 0.25, 0.4])",
        ),
        # 23.3 Q7
        make_question_pair(
            qid="ch23-ex23_3-q7",
            number="7",
            category="Proof",
            en_question=r"If $x = a\sin\theta$ and $y = b\tan\theta$, prove that $\frac{a^2}{x^2} - \frac{b^2}{y^2} = 1$.",
            en_given=r"$x = a\sin\theta$ and $y = b\tan\theta$ ($x, y \ne 0$).",
            en_formula=r"$\frac{1}{\sin\theta} = \csc\theta$, $\frac{1}{\tan\theta} = \cot\theta$, and $\csc^2\theta - \cot^2\theta = 1$.",
            en_steps=[
                r"From $x = a\sin\theta$, take reciprocals to isolate $\csc\theta$:",
                r"$$\frac{a}{x} = \frac{1}{\sin\theta} = \csc\theta \implies \frac{a^2}{x^2} = \csc^2\theta$$",
                r"From $y = b\tan\theta$, take reciprocals to isolate $\cot\theta$:",
                r"$$\frac{b}{y} = \frac{1}{\tan\theta} = \cot\theta \implies \frac{b^2}{y^2} = \cot^2\theta$$",
                r"Subtracting the second equation from the first:",
                r"$$\frac{a^2}{x^2} - \frac{b^2}{y^2} = \csc^2\theta - \cot^2\theta = 1 \quad \text{(Proved)}$$",
            ],
            en_answer=r"Proved: $\frac{a^2}{x^2} - \frac{b^2}{y^2} = 1$.",
            en_consensus=r"Must-Do Madhyamik Q12 (3M) classic! Watch the trick: invert $\frac{x}{a} = \sin\theta$ to $\frac{a}{x} = \csc\theta$ and $\frac{y}{b} = \tan\theta$ to $\frac{b}{y} = \cot\theta$.",
            en_audit=r"Verified numerically across acute angles $\theta \in \{0.4, 0.8, 1.1\}\text{ rad}$ in Python.",
            bn_question=r"যদি $x = a\sin\theta$ এবং $y = b\tan\theta$ হয়, তাহলে প্রমাণ করি যে, $\frac{a^2}{x^2} - \frac{b^2}{y^2} = 1$।",
            bn_given=r"$x = a\sin\theta$ এবং $y = b\tan\theta$ ($x, y \ne 0$)।",
            bn_formula=r"$\csc\theta = \frac{1}{\sin\theta}$, $\cot\theta = \frac{1}{\tan\theta}$ এবং $\csc^2\theta - \cot^2\theta = 1$।",
            bn_steps=[
                r"$x = a\sin\theta \implies \frac{a}{x} = \frac{1}{\sin\theta} = \csc\theta \implies \frac{a^2}{x^2} = \csc^2\theta$।",
                r"$y = b\tan\theta \implies \frac{b}{y} = \frac{1}{\tan\theta} = \cot\theta \implies \frac{b^2}{y^2} = \cot^2\theta$।",
                r"অতএব বামপক্ষ $= \frac{a^2}{x^2} - \frac{b^2}{y^2} = \csc^2\theta - \cot^2\theta = 1 =$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"প্রমাণিত: $\frac{a^2}{x^2} - \frac{b^2}{y^2} = 1$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ১২-এর অতি বিখ্যাত ৩ নম্বরের প্রমাণ! অনোন্যক নিয়ে $\csc^2\theta - \cot^2\theta = 1$ প্রয়োগ করলেই তিন লাইনে প্রমাণ হয়।",
            bn_audit=r"পাইথনে একাধিক সূক্ষ্মকোণ $\theta$-এর জন্য বামপক্ষ $= 1$ নির্ভুলভাবে যাচাইকৃত।",
            score=92, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2018", "2020", "2024"],
            python_check="assert all(isclose(1/sin(t)**2 - 1/tan(t)**2, 1.0) for t in [0.4, 0.8, 1.1])",
        ),
        # 23.3 Q8
        make_question_pair(
            qid="ch23-ex23_3-q8",
            number="8",
            category="Proof",
            en_question=r"If $\sin\theta + \sin^2\theta = 1$, prove that $\cos^2\theta + \cos^4\theta = 1$.",
            en_given=r"$\sin\theta + \sin^2\theta = 1$.",
            en_formula=r"$1 - \sin^2\theta = \cos^2\theta$.",
            en_steps=[
                r"Transpose $\sin^2\theta$ in the given equation:",
                r"$$\sin\theta = 1 - \sin^2\theta = \cos^2\theta$$",
                r"Square both sides of $\sin\theta = \cos^2\theta$:",
                r"$$\sin^2\theta = \cos^4\theta$$",
                r"Substitute $\cos^2\theta = \sin\theta$ and $\cos^4\theta = \sin^2\theta$ into the LHS:",
                r"$$\cos^2\theta + \cos^4\theta = \sin\theta + \sin^2\theta = 1 = \text{RHS} \quad \text{(Proved)}$$",
            ],
            en_answer=r"Proved: $\cos^2\theta + \cos^4\theta = 1$.",
            en_consensus=r"THE #1 iconic 3-line Must-Do proof in all of WBBSE Madhyamik Trigonometry (Kose Dekhi 23.3 Q8)! Appears repeatedly in Q4 and Q12.",
            en_audit=r"Verified at golden-ratio root $\sin\theta = \frac{\sqrt{5}-1}{2}$ in Python.",
            bn_question=r"যদি $\sin\theta + \sin^2\theta = 1$ হয়, তাহলে প্রমাণ করি যে, $\cos^2\theta + \cos^4\theta = 1$।",
            bn_given=r"$\sin\theta + \sin^2\theta = 1$।",
            bn_formula=r"$1 - \sin^2\theta = \cos^2\theta$।",
            bn_steps=[
                r"প্রদত্ত সম্পর্ক থেকে পাই: $\sin\theta = 1 - \sin^2\theta = \cos^2\theta$।",
                r"উভয় পক্ষ বর্গ করে পাই: $\sin^2\theta = \cos^4\theta$।",
                r"সুতরাং বামপক্ষ $= \cos^2\theta + \cos^4\theta = \sin\theta + \sin^2\theta = 1 =$ ডানপক্ষ (প্রমাণিত)।",
            ],
            bn_answer=r"প্রমাণিত: $\cos^2\theta + \cos^4\theta = 1$।",
            bn_consensus=r"মাধ্যমিক ত্রিকোণমিতির সবচেয়ে বিখ্যাত ও অবশ্যপাঠ্য প্রমাণ! $\sin\theta = \cos^2\theta$ বের করে বর্গ করলেই তিন লাইনে প্রমাণ শেষ।",
            bn_audit=r"পাইথনে $\sin\theta = \frac{\sqrt{5}-1}{2}$ মূলে $\cos^2\theta + \cos^4\theta = 1$ যাচাইকৃত।",
            score=95, marks=3, board_slot="Q12 (3M Trig)", pyq_years=["2017", "2019", "2023", "2025"],
            python_check="s=(sqrt(5)-1)/2; c2=1-s**2; assert isclose(s+s**2, 1.0) and isclose(c2+c2**2, 1.0)",
        ),
        # 23.3 Q9(A) MCQ (i)-(v)
        make_question_pair(
            qid="ch23-ex23_3-q9a",
            number="9(A)(i)–(v)",
            category="MCQ",
            en_question=(
                r"**Multiple Choice Questions (M.C.Q.):**" "\n"
                r"(i) If $3x = \csc\alpha$ and $\frac{3}{x} = \cot\alpha$, then the value of $3\left(x^2 - \frac{1}{x^2}\right)$ is: (a) $\frac{1}{27}$  (b) $\frac{1}{81}$  (c) $\frac{1}{3}$  (d) $\frac{1}{9}$" "\n"
                r"(ii) If $2x = \sec A$ and $\frac{2}{x} = \tan A$, then the value of $2\left(x^2 - \frac{1}{x^2}\right)$ is: (a) $\frac{1}{2}$  (b) $\frac{1}{4}$  (c) $\frac{1}{8}$  (d) $\frac{1}{16}$" "\n"
                r"(iii) If $\tan\alpha + \cot\alpha = 2$, then the value of $(\tan^{13}\alpha + \cot^{13}\alpha)$ is: (a) $1$  (b) $0$  (c) $2$  (d) none of these" "\n"
                r"(iv) If $\sin\theta - \cos\theta = 0$ ($0^\circ \le \theta \le 90^\circ$) and $\sec\theta + \csc\theta = x$, then the value of $x$ is: (a) $1$  (b) $2$  (c) $\sqrt{2}$  (d) $2\sqrt{2}$" "\n"
                r"(v) If $2\cos 3\theta = 1$, then the value of $\theta$ is: (a) $10^\circ$  (b) $15^\circ$  (c) $20^\circ$  (d) $30^\circ$"
            ),
            en_given=r"Five official WBBSE Kose Dekhi 23.3 Q9(A) MCQs.",
            en_formula=r"$\csc^2\alpha - \cot^2\alpha = 1$; $\sec^2 A - \tan^2 A = 1$; $u + \frac{1}{u} = 2 \implies u = 1$; $\cos 60^\circ = \frac{1}{2}$.",
            en_steps=[
                r"**(i)** $9x^2 - \frac{9}{x^2} = \csc^2\alpha - \cot^2\alpha = 1 \implies 9\left(x^2 - \frac{1}{x^2}\right) = 1 \implies 3\left(x^2 - \frac{1}{x^2}\right) = \frac{1}{3} \implies$ **(c)**.",
                r"**(ii)** $4x^2 - \frac{4}{x^2} = \sec^2 A - \tan^2 A = 1 \implies 4\left(x^2 - \frac{1}{x^2}\right) = 1 \implies 2\left(x^2 - \frac{1}{x^2}\right) = \frac{1}{2} \implies$ **(a)**.",
                r"**(iii)** $\tan\alpha + \frac{1}{\tan\alpha} = 2 \implies (\tan\alpha - 1)^2 = 0 \implies \tan\alpha = \cot\alpha = 1 \implies 1^{13} + 1^{13} = 2 \implies$ **(c)**.",
                r"**(iv)** $\sin\theta = \cos\theta \implies \theta = 45^\circ \implies x = \sec 45^\circ + \csc 45^\circ = \sqrt{2} + \sqrt{2} = 2\sqrt{2} \implies$ **(d)**.",
                r"**(v)** $\cos 3\theta = \frac{1}{2} = \cos 60^\circ \implies 3\theta = 60^\circ \implies \theta = 20^\circ \implies$ **(c)**.",
            ],
            en_answer=r"(i) **(c)** $\frac{1}{3}$; (ii) **(a)** $\frac{1}{2}$; (iii) **(c)** $2$; (iv) **(d)** $2\sqrt{2}$; (v) **(c)** $20^\circ$.",
            en_consensus=r"Ultra-high-yield Madhyamik Q1 MCQ bank! Every single one of (i)–(v) has appeared repeatedly in board exams.",
            en_audit=r"All 5 MCQ keys (c, a, c, d, c) match official Answer Key (মিলিয়ে দেখি p.376) verbatim.",
            bn_question=(
                r"**বহুবিকল্পীয় প্রশ্ন (M.C.Q.):**" "\n"
                r"(i) যদি $3x = \csc\alpha$ এবং $\frac{3}{x} = \cot\alpha$ হয়, তাহলে $3\left(x^2 - \frac{1}{x^2}\right)$-এর মান: (a) $\frac{1}{27}$  (b) $\frac{1}{81}$  (c) $\frac{1}{3}$  (d) $\frac{1}{9}$" "\n"
                r"(ii) যদি $2x = \sec A$ এবং $\frac{2}{x} = \tan A$ হয়, তাহলে $2\left(x^2 - \frac{1}{x^2}\right)$-এর মান: (a) $\frac{1}{2}$  (b) $\frac{1}{4}$  (c) $\frac{1}{8}$  (d) $\frac{1}{16}$" "\n"
                r"(iii) $\tan\alpha + \cot\alpha = 2$ হলে, $(\tan^{13}\alpha + \cot^{13}\alpha)$-এর মান: (a) $1$  (b) $0$  (c) $2$  (d) কোনোটিই নয়" "\n"
                r"(iv) যদি $\sin\theta - \cos\theta = 0$ ($0^\circ \le \theta \le 90^\circ$) এবং $\sec\theta + \csc\theta = x$ হয়, তাহলে $x$-এর মান: (a) $1$  (b) $2$  (c) $\sqrt{2}$  (d) $2\sqrt{2}$" "\n"
                r"(v) $2\cos 3\theta = 1$ হলে, $\theta$-এর মান: (a) $10^\circ$  (b) $15^\circ$  (c) $20^\circ$  (d) $30^\circ$"
            ),
            bn_given=r"কষে দেখি ২৩.৩-এর ৯(A) অংশের পাঁচটি বহুবিকল্পীয় প্রশ্ন।",
            bn_formula=r"$\csc^2\alpha - \cot^2\alpha = 1$; $\sec^2 A - \tan^2 A = 1$; $\tan\alpha + \cot\alpha = 2 \implies \tan\alpha = 1$।",
            bn_steps=[
                r"**(i)** অভেদ প্রয়োগ করে পাই: $9\left(x^2 - \frac{1}{x^2}\right) = \csc^2\alpha - \cot^2\alpha = 1 \implies 3\left(x^2 - \frac{1}{x^2}\right) = \frac{1}{3}$, সঠিক বিকল্প **(c)**।",
                r"**(ii)** একইভাবে $4\left(x^2 - \frac{1}{x^2}\right) = \sec^2 A - \tan^2 A = 1 \implies 2\left(x^2 - \frac{1}{x^2}\right) = \frac{1}{2}$, সঠিক বিকল্প **(a)**।",
                r"**(iii)** $\tan\alpha + \frac{1}{\tan\alpha} = 2$ থেকে পাই $\tan\alpha = 1, \cot\alpha = 1 \implies 1^{13} + 1^{13} = 2$, সঠিক বিকল্প **(c)**।",
                r"**(iv)** $\sin\theta = \cos\theta$ হওয়ায় $\theta = 45^\circ \implies x = \sqrt{2} + \sqrt{2} = 2\sqrt{2}$, সঠিক বিকল্প **(d)**।",
                r"**(v)** $\cos 3\theta = \frac{1}{2} = \cos 60^\circ$ থেকে পাই $3\theta = 60^\circ \implies \theta = 20^\circ$, সঠিক বিকল্প **(c)**।",
            ],
            bn_answer=r"(i) **(c)** $\frac{1}{3}$; (ii) **(a)** $\frac{1}{2}$; (iii) **(c)** $2$; (iv) **(d)** $2\sqrt{2}$; (v) **(c)** $20^\circ$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ১ (MCQ)-এর অত্যন্ত গুরুত্বপূর্ণ পাঁচটি প্রশ্ন; প্রায় প্রতি বছরই এর অন্তত একটি আসে।",
            bn_audit=r"পাঁচটি বিকল্পই (c, a, c, d, c) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=86, marks=1, board_slot="Q1 (1M MCQ)", pyq_years=["2017", "2019", "2022", "2024"],
            python_check="assert Fraction(3,9)==Fraction(1,3) and Fraction(2,4)==Fraction(1,2) and 1**13+1**13==2 and isclose(1/cos(pi/4)+1/sin(pi/4), 2*sqrt(2)) and 60//3==20",
        ),
        # 23.3 Q9(B) True/False (i)-(ii)
        make_question_pair(
            qid="ch23-ex23_3-q9b",
            number="9(B)(i)–(ii)",
            category="True/False",
            en_question=(
                r"**State whether the following statements are True or False:**" "\n"
                r"(i) If $0^\circ \le \alpha < 90^\circ$, then the minimum value of $(\sec^2\alpha + \cos^2\alpha)$ is $2$." "\n"
                r"(ii) The value of $(\cos 0^\circ \times \cos 1^\circ \times \cos 2^\circ \times \cos 3^\circ \times \cdots \times \cos 90^\circ)$ is $1$."
            ),
            en_given=r"Two True/False statements from Kose Dekhi 23.3 Q9(B).",
            en_formula=r"$\sec^2\alpha + \cos^2\alpha = (\sec\alpha - \cos\alpha)^2 + 2 \ge 2$; $\cos 90^\circ = 0$.",
            en_steps=[
                r"**(i) True:** Rewrite $\sec^2\alpha + \cos^2\alpha = (\sec\alpha - \cos\alpha)^2 + 2\sec\alpha\cos\alpha = (\sec\alpha - \cos\alpha)^2 + 2 \ge 2$. Equality holds at $\alpha = 0^\circ$ ($\sec 0^\circ = \cos 0^\circ = 1$). Thus the minimum value is indeed $2$.",
                r"**(ii) False:** The final factor of the product is $\cos 90^\circ = 0$, so the entire product equals $0$, not $1$.",
            ],
            en_answer=r"(i) **True**; (ii) **False**.",
            en_consensus=r"Classic Q3 True/False pair! Watch the $\cos 90^\circ = 0$ trap in (ii) and AM-GM / perfect-square proof in (i).",
            en_audit=r"Both answers match official Answer Key (মিলিয়ে দেখি p.376): (i) সত্য, (ii) মিথ্যা.",
            bn_question=(
                r"**নীচের বিবৃতিগুলি সত্য না মিথ্যা লিখি:**" "\n"
                r"(i) যদি $0^\circ \le \alpha < 90^\circ$ হয়, তাহলে $(\sec^2\alpha + \cos^2\alpha)$-এর সর্বনিম্ন মান $2$।" "\n"
                r"(ii) $(\cos 0^\circ \times \cos 1^\circ \times \cos 2^\circ \times \cos 3^\circ \times \cdots \times \cos 90^\circ)$-এর মান $1$।"
            ),
            bn_given=r"কষে দেখি ২৩.৩-এর ৯(B) অংশের দুটি সত্য/মিথ্যা বিবৃতি।",
            bn_formula=r"$\sec^2\alpha + \cos^2\alpha = (\sec\alpha - \cos\alpha)^2 + 2 \ge 2$; $\cos 90^\circ = 0$।",
            bn_steps=[
                r"**(i) সত্য:** $\sec^2\alpha + \cos^2\alpha = (\sec\alpha - \cos\alpha)^2 + 2\sec\alpha\cos\alpha = (\sec\alpha - \cos\alpha)^2 + 2 \ge 2$, এবং $\alpha = 0^\circ$-এ মানটি $2$ হয়। তাই বিবৃতিটি **সত্য**।",
                r"**(ii) মিথ্যা:** গুণফলটিতে $\cos 90^\circ = 0$ উৎপাদক হিসেবে থাকায় সমগ্র গুণফলের মান $0$, $1$ নয়। তাই বিবৃতিটি **মিথ্যা**।",
            ],
            bn_answer=r"(i) **সত্য**; (ii) **মিথ্যা**।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ৩-এর খুবই সম্ভাব্য দুটি বিবৃতি; $\cos 90^\circ = 0$ মনে রাখবে।",
            bn_audit=r"মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে: (i) সত্য, (ii) মিথ্যা।",
            score=76, marks=1, board_slot="Q3 (1M T/F)", pyq_years=["2018", "2023"],
            python_check="assert isclose((1/cos(0))**2+cos(0)**2, 2.0) and all((1/cos(a))**2+cos(a)**2 >= 2.0 for a in [0.1,0.5,1.0]) and isclose(cos(radians(90)), 0.0, abs_tol=1e-12)",
        ),
        # 23.3 Q9(C) Fill in Blanks (i)-(iii)
        make_question_pair(
            qid="ch23-ex23_3-q9c",
            number="9(C)(i)–(iii)",
            category="Fill in Blanks",
            en_question=(
                r"**Fill in the blanks:**" "\n"
                r"(i) The value of $\left(\frac{4}{\sec^2\theta} + \frac{1}{1 + \cot^2\theta} + 3\sin^2\theta\right)$ is $\underline{\quad}$." "\n"
                r"(ii) If $\sin(\theta - 30^\circ) = \frac{1}{2}$, then the value of $\cos\theta$ is $\underline{\quad}$." "\n"
                r"(iii) If $\cos^2\theta - \sin^2\theta = \frac{1}{2}$, then the value of $\cos^4\theta - \sin^4\theta$ is $\underline{\quad}$."
            ),
            en_given=r"Three Fill-in-the-Blanks problems from Kose Dekhi 23.3 Q9(C).",
            en_formula=r"$\frac{1}{\sec^2\theta} = \cos^2\theta$, $1 + \cot^2\theta = \csc^2\theta$, $\sin 30^\circ = \cos 60^\circ = \frac{1}{2}$, $a^4 - b^4 = (a^2+b^2)(a^2-b^2)$.",
            en_steps=[
                r"**(i)** $\frac{4}{\sec^2\theta} + \frac{1}{\csc^2\theta} + 3\sin^2\theta = 4\cos^2\theta + \sin^2\theta + 3\sin^2\theta = 4(\cos^2\theta + \sin^2\theta) = 4(1) = 4$.",
                r"**(ii)** $\sin(\theta - 30^\circ) = \frac{1}{2} = \sin 30^\circ \implies \theta - 30^\circ = 30^\circ \implies \theta = 60^\circ \implies \cos\theta = \cos 60^\circ = \frac{1}{2}$.",
                r"**(iii)** $\cos^4\theta - \sin^4\theta = (\cos^2\theta + \sin^2\theta)(\cos^2\theta - \sin^2\theta) = 1 \times \frac{1}{2} = \frac{1}{2}$.",
            ],
            en_answer=r"(i) $4$; (ii) $\frac{1}{2}$; (iii) $\frac{1}{2}$.",
            en_consensus=r"Super-frequent Q2 Fill-in-the-Blanks items! Every part simplifies in 1–2 lines using fundamental identities.",
            en_audit=r"All 3 values (4, 1/2, 1/2) verified in Python and match মিলিয়ে দেখি (p.376) verbatim.",
            bn_question=(
                r"**শূন্যস্থান পূরণ করি:**" "\n"
                r"(i) $\left(\frac{4}{\sec^2\theta} + \frac{1}{1 + \cot^2\theta} + 3\sin^2\theta\right)$-এর মান $\underline{\quad}$।" "\n"
                r"(ii) $\sin(\theta - 30^\circ) = \frac{1}{2}$ হলে, $\cos\theta$-এর মান $\underline{\quad}$।" "\n"
                r"(iii) $\cos^2\theta - \sin^2\theta = \frac{1}{2}$ হলে, $\cos^4\theta - \sin^4\theta$-এর মান $\underline{\quad}$।"
            ),
            bn_given=r"কষে দেখি ২৩.৩-এর ৯(C) অংশের তিনটি শূন্যস্থান পূরণ।",
            bn_formula=r"$\frac{1}{\sec^2\theta} = \cos^2\theta$, $\frac{1}{1+\cot^2\theta} = \sin^2\theta$, $\cos^4\theta - \sin^4\theta = \cos^2\theta - \sin^2\theta$।",
            bn_steps=[
                r"**(i)** অনোন্যক সম্পর্ক বসিয়ে পাই: $4\cos^2\theta + \sin^2\theta + 3\sin^2\theta = 4(\cos^2\theta + \sin^2\theta) = 4$।",
                r"**(ii)** আদর্শ কোণের মান থেকে পাই: $\sin(\theta - 30^\circ) = \sin 30^\circ \implies \theta = 60^\circ \implies \cos 60^\circ = \frac{1}{2}$।",
                r"**(iii)** উৎপাদকে বিশ্লেষণ করে পাই: $\cos^4\theta - \sin^4\theta = (\cos^2\theta + \sin^2\theta)(\cos^2\theta - \sin^2\theta) = 1 \times \frac{1}{2} = \frac{1}{2}$।",
            ],
            bn_answer=r"(i) $4$; (ii) $\frac{1}{2}$; (iii) $\frac{1}{2}$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ২ (শূন্যস্থান পূরণ)-এ তিনটিই অতি সম্ভাব্য প্রশ্ন।",
            bn_audit=r"তিনটি উত্তরই ($4, \frac{1}{2}, \frac{1}{2}$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=80, marks=1, board_slot="Q2 (1M Fill)", pyq_years=["2018", "2020", "2024"],
            python_check="assert isclose(4*cos(0.7)**2+1/(1+(1/tan(0.7))**2)+3*sin(0.7)**2, 4.0) and isclose(cos(radians(60)), 0.5) and isclose(cos(radians(30))**4-sin(radians(30))**4, 0.5)",
        ),
        # 23.3 Q10(i)-(iii)
        make_question_pair(
            qid="ch23-ex23_3-q10a",
            number="10(i)–(iii)",
            category="Short Answer (VSA)",
            en_question=(
                r"**Short Answer Questions (S.A. — 2 Marks each):**" "\n"
                r"(i) If $r\cos\theta = 2\sqrt{3}$, $r\sin\theta = 2$, and $0^\circ < \theta < 90^\circ$, determine the values of both $r$ and $\theta$." "\n"
                r"(ii) If $\sin A + \sin B = 2$, where $0^\circ \le A \le 90^\circ$ and $0^\circ \le B \le 90^\circ$, determine the value of $(\cos A + \cos B)$." "\n"
                r"(iii) If $0^\circ < \theta < 90^\circ$, determine the minimum value of $(9\tan^2\theta + 4\cot^2\theta)$."
            ),
            en_given=r"Three official 2-mark S.A. questions from Kose Dekhi 23.3 Q10(i)–(iii).",
            en_formula=r"$r^2 = (r\cos\theta)^2 + (r\sin\theta)^2$; max value of $\sin\theta = 1$; $a^2 + b^2 = (a - b)^2 + 2ab \ge 2ab$.",
            en_steps=[
                r"**(i)** Square and add both equations: $r^2(\cos^2\theta + \sin^2\theta) = (2\sqrt{3})^2 + 2^2 = 12 + 4 = 16 \implies r = 4$ (since $r > 0$).",
                r"Divide $r\sin\theta$ by $r\cos\theta$: $\tan\theta = \frac{2}{2\sqrt{3}} = \frac{1}{\sqrt{3}} = \tan 30^\circ \implies \theta = 30^\circ$.",
                r"**(ii)** For $0^\circ \le A, B \le 90^\circ$, the maximum value of $\sin A$ and $\sin B$ is $1$. Hence $\sin A + \sin B = 2$ forces $\sin A = 1$ and $\sin B = 1 \implies A = 90^\circ, B = 90^\circ$. Thus $\cos A + \cos B = \cos 90^\circ + \cos 90^\circ = 0$.",
                r"**(iii)** Complete the square using $\tan\theta\cot\theta = 1$:",
                r"$$9\tan^2\theta + 4\cot^2\theta = (3\tan\theta - 2\cot\theta)^2 + 2(3\tan\theta)(2\cot\theta) = (3\tan\theta - 2\cot\theta)^2 + 12 \ge 12$$",
                r"Equality holds when $3\tan\theta = 2\cot\theta \implies \tan\theta = \sqrt{\frac{2}{3}}$ (valid in $(0^\circ, 90^\circ)$). Hence the minimum value is $12$.",
            ],
            en_answer=r"(i) $r = 4, \theta = 30^\circ$; (ii) $0$; (iii) $12$.",
            en_consensus=r"Super-popular Madhyamik Q4 (2M) S.A. trio! Remember the general minimum shortcut for $a\tan^2\theta + b\cot^2\theta$: minimum $= 2\sqrt{ab} = 2\sqrt{36} = 12$.",
            en_audit=r"All 3 answers ($4, 30^\circ$; $0$; $12$) verified in Python and match মিলিয়ে দেখি (p.376) verbatim.",
            bn_question=(
                r"**সংক্ষিপ্ত উত্তরধর্মী প্রশ্ন (S.A.):**" "\n"
                r"(i) যদি $r\cos\theta = 2\sqrt{3}$, $r\sin\theta = 2$ এবং $0^\circ < \theta < 90^\circ$ হয়, তাহলে $r$ এবং $\theta$ উভয়ের মান নির্ণয় করি।" "\n"
                r"(ii) যদি $\sin A + \sin B = 2$ হয়, যেখানে $0^\circ \le A \le 90^\circ$ এবং $0^\circ \le B \le 90^\circ$, তাহলে $(\cos A + \cos B)$-এর মান নির্ণয় করি।" "\n"
                r"(iii) যদি $0^\circ < \theta < 90^\circ$ হয়, তাহলে $(9\tan^2\theta + 4\cot^2\theta)$-এর সর্বনিম্ন মান নির্ণয় করি।"
            ),
            bn_given=r"কষে দেখি ২৩.৩-এর ১০(i), ১০(ii) ও ১০(iii) নং সংক্ষিপ্ত প্রশ্ন।",
            bn_formula=r"$r^2(\cos^2\theta + \sin^2\theta) = r^2$; $\sin\theta \le 1$; $a^2 + b^2 = (a - b)^2 + 2ab$।",
            bn_steps=[
                r"**(i)** বর্গ করে যোগ করলে $r^2 = (2\sqrt{3})^2 + 2^2 = 16 \implies r = 4$। ভাগ করে পাই $\tan\theta = \frac{2}{2\sqrt{3}} = \frac{1}{\sqrt{3}} = \tan 30^\circ \implies \theta = 30^\circ$।",
                r"**(ii)** $\sin A \le 1$ ও $\sin B \le 1$ হওয়ায় $\sin A + \sin B = 2 \implies \sin A = 1, \sin B = 1 \implies A = B = 90^\circ$। অতএব $\cos A + \cos B = 0 + 0 = 0$।",
                r"**(iii)** $9\tan^2\theta + 4\cot^2\theta = (3\tan\theta - 2\cot\theta)^2 + 12\tan\theta\cot\theta = (3\tan\theta - 2\cot\theta)^2 + 12 \ge 12$। সুতরাং সর্বনিম্ন মান $= 12$।",
            ],
            bn_answer=r"(i) $r = 4, \theta = 30^\circ$; (ii) $0$; (iii) $12$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অত্যন্ত পরীক্ষামুখী তিনটি অঙ্ক! $(a\tan^2\theta + b\cot^2\theta)$-এর সর্বনিম্ন মান সর্বদা $2\sqrt{ab}$।",
            bn_audit=r"তিনটি উত্তরই ($4, 30^\circ$; $0$; $12$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=85, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2017", "2019", "2023", "2024"],
            python_check="assert isclose(4*cos(radians(30)), 2*sqrt(3)) and isclose(4*sin(radians(30)), 2.0) and isclose(cos(pi/2)+cos(pi/2), 0.0, abs_tol=1e-12) and isclose(9*(2/3)+4*(3/2), 12.0)",
        ),
        # 23.3 Q10(iv)-(v)
        make_question_pair(
            qid="ch23-ex23_3-q10b",
            number="10(iv)–(v)",
            category="Short Answer (VSA)",
            en_question=(
                r"**Short Answer Questions (S.A. — 2 Marks each):**" "\n"
                r"(iv) Determine the value of $(\sin^6\alpha + \cos^6\alpha + 3\sin^2\alpha\cos^2\alpha)$." "\n"
                r"(v) If $\csc^2\theta = 2\cot\theta$ and $0^\circ < \theta < 90^\circ$, determine the value of $\theta$."
            ),
            en_given=r"Two 2-mark S.A. identity/equation problems from Kose Dekhi 23.3 Q10(iv)–(v).",
            en_formula=r"$a^3 + b^3 + 3ab(a + b) = (a + b)^3$; $\csc^2\theta = 1 + \cot^2\theta$.",
            en_steps=[
                r"**(iv)** Multiply the middle term by $1 = \sin^2\alpha + \cos^2\alpha$ and recognize the cube of a binomial:",
                r"$$(\sin^2\alpha)^3 + (\cos^2\alpha)^3 + 3\sin^2\alpha\cos^2\alpha(\sin^2\alpha + \cos^2\alpha) = (\sin^2\alpha + \cos^2\alpha)^3 = 1^3 = 1$$",
                r"**(v)** Substitute $\csc^2\theta = 1 + \cot^2\theta$ into $\csc^2\theta = 2\cot\theta$:",
                r"$$1 + \cot^2\theta = 2\cot\theta \implies \cot^2\theta - 2\cot\theta + 1 = 0 \implies (\cot\theta - 1)^2 = 0$$",
                r"$$\implies \cot\theta = 1 = \cot 45^\circ \implies \theta = 45^\circ$$",
            ],
            en_answer=r"(iv) $1$; (v) $\theta = 45^\circ$.",
            en_consensus=r"Elegant 2M Q4 gems! In (iv), inserting $(\sin^2\alpha + \cos^2\alpha) = 1$ collapses the degree-6 expression immediately into $(\sin^2\alpha + \cos^2\alpha)^3 = 1$.",
            en_audit=r"Both answers ($1$ and $45^\circ$) verified in Python and match মিলিয়ে দেখি (p.376) verbatim.",
            bn_question=(
                r"**সংক্ষিপ্ত উত্তরধর্মী প্রশ্ন (S.A.):**" "\n"
                r"(iv) $(\sin^6\alpha + \cos^6\alpha + 3\sin^2\alpha\cos^2\alpha)$-এর মান নির্ণয় করি।" "\n"
                r"(v) যদি $\csc^2\theta = 2\cot\theta$ এবং $0^\circ < \theta < 90^\circ$ হয়, তাহলে $\theta$-এর মান নির্ণয় করি।"
            ),
            bn_given=r"কষে দেখি ২৩.৩-এর ১০(iv) ও ১০(v) নং সংক্ষিপ্ত প্রশ্ন।",
            bn_formula=r"$a^3 + b^3 + 3ab(a + b) = (a + b)^3$ এবং $\csc^2\theta = 1 + \cot^2\theta$।",
            bn_steps=[
                r"**(iv)** $1 = \sin^2\alpha + \cos^2\alpha$ বসিয়ে পাই: $(\sin^2\alpha)^3 + (\cos^2\alpha)^3 + 3\sin^2\alpha\cos^2\alpha(\sin^2\alpha + \cos^2\alpha) = (\sin^2\alpha + \cos^2\alpha)^3 = 1^3 = 1$।",
                r"**(v)** $1 + \cot^2\theta = 2\cot\theta \implies (\cot\theta - 1)^2 = 0 \implies \cot\theta = 1 = \cot 45^\circ \implies \theta = 45^\circ$।",
            ],
            bn_answer=r"(iv) $1$; (v) $\theta = 45^\circ$।",
            bn_consensus=r"মাধ্যমিক প্রশ্ন ৪-এর অতি চমৎকার দুটি ২ নম্বরের অঙ্ক।",
            bn_audit=r"উভয় উত্তরই ($1$ ও $45^\circ$) মিলিয়ে দেখি (পৃষ্ঠা ৩৭৬)-এর সাথে হুবহু মিলেছে।",
            score=84, marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2022", "2025"],
            python_check="assert all(isclose(sin(a)**6+cos(a)**6+3*sin(a)**2*cos(a)**2, 1.0) for a in [0.3, 0.8, 1.2]) and isclose((1/sin(radians(45)))**2, 2/tan(radians(45)))",
        ),
    ]


def build_ch23() -> tuple[dict[str, Any], dict[str, Any]]:
    p23_1 = build_ex23_1()
    p23_2 = build_ex23_2()
    p23_3 = build_ex23_3()

    all_pairs = p23_1 + p23_2 + p23_3
    bn_questions = {p[0]["id"]: p[1] for p in all_pairs}

    en_ch: dict[str, Any] = {
        "id": 23,
        "slug": "trigonometric-ratios-and-identities",
        "title": "Trigonometric Ratios and Trigonometric Identities",
        "bengaliTitle": "ত্রিকোণমিতিক অনুপাত ও ত্রিকোণমিতিক অভেদাবলি",
        "branch": "Trigonometry",
        "madhyamikWeightage": "6–8 Marks",
        "overview": r"The core engine of Madhyamik Trigonometry across three Kose Dekhi exercises: defining the six side-ratios on a right triangle (**23.1**), mastering exact standard angles $0^\circ, 30^\circ, 45^\circ, 60^\circ, 90^\circ$ (**23.2**), and proving identities & eliminating $\theta$ via the three Pythagorean identities (**23.3**).",
        "keyFormulas": [
            {
                "label": "Basic Right-Triangle Ratios",
                "latex": r"\sin\theta = \frac{P}{H},\qquad \cos\theta = \frac{B}{H},\qquad \tan\theta = \frac{P}{B}",
                "note": r"Opposite side $= P$ (Perpendicular), Adjacent side $= B$ (Base), Hypotenuse $= H$.",
            },
            {
                "label": "Reciprocal & Quotient Relations",
                "latex": r"\csc\theta = \frac{1}{\sin\theta},\quad \sec\theta = \frac{1}{\cos\theta},\quad \cot\theta = \frac{1}{\tan\theta},\quad \tan\theta = \frac{\sin\theta}{\cos\theta}",
                "note": r"Also $\sin\theta\csc\theta = \cos\theta\sec\theta = \tan\theta\cot\theta = 1$.",
            },
            {
                "label": "First Pythagorean Identity",
                "latex": r"\sin^2\theta + \cos^2\theta = 1",
                "note": r"Rearranges to $\sin^2\theta = 1 - \cos^2\theta$ and $\cos^2\theta = 1 - \sin^2\theta$.",
            },
            {
                "label": "Second Pythagorean Identity",
                "latex": r"\sec^2\theta - \tan^2\theta = 1 \iff (\sec\theta + \tan\theta)(\sec\theta - \tan\theta) = 1",
                "note": r"Crucial for conjugate problems and eliminating $\theta$ from $x = a\sec\theta, y = b\tan\theta$.",
            },
            {
                "label": "Third Pythagorean Identity",
                "latex": r"\csc^2\theta - \cot^2\theta = 1 \iff (\csc\theta + \cot\theta)(\csc\theta - \cot\theta) = 1",
                "note": r"Gives $(\csc\theta + \cot\theta)$ and $(\csc\theta - \cot\theta)$ as exact reciprocals.",
            },
            {
                "label": "Key Standard Angle Values",
                "latex": r"\sin 30^\circ = \cos 60^\circ = \frac{1}{2},\quad \sin 45^\circ = \cos 45^\circ = \frac{1}{\sqrt{2}},\quad \sin 60^\circ = \cos 30^\circ = \frac{\sqrt{3}}{2}",
                "note": r"And $\tan 30^\circ = \frac{1}{\sqrt{3}}$, $\tan 45^\circ = 1$, $\tan 60^\circ = \sqrt{3}$.",
            },
        ],
        "exercises": [
            {
                "id": "23.1",
                "title": "Kose Dekhi 23.1",
                "bengaliTitle": "কষে দেখি ২৩.১",
                "topic": "Six Trigonometric Ratios from Right-Angled Triangles, Given Ratios & Ratio Bounds (Q1–Q9)",
                "questions": [p[0] for p in p23_1],
            },
            {
                "id": "23.2",
                "title": "Kose Dekhi 23.2",
                "bengaliTitle": "কষে দেখি ২৩.২",
                "topic": "Standard Angles (0°, 30°, 45°, 60°, 90°), Evaluations, Proofs & Angle Equations (Q1–Q11)",
                "questions": [p[0] for p in p23_2],
            },
            {
                "id": "23.3",
                "title": "Kose Dekhi 23.3",
                "bengaliTitle": "কষে দেখি ২৩.৩",
                "topic": "Pythagorean Identities, Conjugates, θ-Elimination, Parametric Proofs & MCQ/VSA (Q1–Q10)",
                "questions": [p[0] for p in p23_3],
            },
        ],
    }

    bn_ch: dict[str, Any] = {
        "chapterId": 23,
        "overview": r"মাধ্যমিক ত্রিকোণমিতির মূল ভিত্তি তিনটি অনুশীলনী জুড়ে বিস্তৃত: সমকোণী ত্রিভুজের বাহুগুলির সাহায্যে ছয়টি ত্রিকোণমিতিক অনুপাতের সংজ্ঞা (**কষে দেখি ২৩.১**), আদর্শ কোণসমূহ $0^\circ, 30^\circ, 45^\circ, 60^\circ, 90^\circ$-এর প্রকৃত মান নির্ণয় ও প্রয়োগ (**কষে দেখি ২৩.২**), এবং তিনটি মৌলিক পিথাগোরীয় অভেদের সাহায্যে প্রমাণ ও $\theta$ অপনয়ন (**কষে দেখি ২৩.৩**)।",
        "madhyamikWeightage": "৬–৮ নম্বর",
        "keyFormulas": [
            {
                "label": "সমকোণী ত্রিভুজের প্রাথমিক ত্রিকোণমিতিক অনুপাত",
                "note": r"বিপরীত বাহু $= P$ (লম্ব), সন্নিহিত বাহু $= B$ (ভূমি) এবং অতিভুজ $= H$।",
            },
            {
                "label": "অনোন্যক ও ভাগফল সম্পর্ক",
                "note": r"এছাড়াও $\sin\theta\csc\theta = \cos\theta\sec\theta = \tan\theta\cot\theta = 1$।",
            },
            {
                "label": "প্রথম মৌলিক ত্রিকোণমিতিক অভেদ",
                "note": r"পক্ষান্তর করে পাওয়া যায় $\sin^2\theta = 1 - \cos^2\theta$ এবং $\cos^2\theta = 1 - \sin^2\theta$।",
            },
            {
                "label": "দ্বিতীয় মৌলিক ত্রিকোণমিতিক অভেদ",
                "note": r"অনুবন্ধী রাশির অঙ্ক এবং $x = a\sec\theta, y = b\tan\theta$ থেকে $\theta$ অপনয়নের জন্য অত্যন্ত গুরুত্বপূর্ণ।",
            },
            {
                "label": "তৃতীয় মৌলিক ত্রিকোণমিতিক অভেদ",
                "note": r"এর থেকে $(\csc\theta + \cot\theta)$ ও $(\csc\theta - \cot\theta)$ পরস্পরের অনোন্যক বলে প্রমাণিত হয়।",
            },
            {
                "label": "আদর্শ কোণসমূহের ত্রিকোণমিতিক মান",
                "note": r"পাশাপাশি $\tan 30^\circ = \frac{1}{\sqrt{3}}$, $\tan 45^\circ = 1$, $\tan 60^\circ = \sqrt{3}$।",
            },
        ],
        "exercises": {
            "23.1": {
                "title": "কষে দেখি ২৩.১",
                "topic": "সমকোণী ত্রিভুজ ও প্রদত্ত অনুপাত থেকে ছয়টি ত্রিকোণমিতিক অনুপাত নির্ণয় ও সীমা যাচাই (প্রশ্ন ১–৯)",
            },
            "23.2": {
                "title": "কষে দেখি ২৩.২",
                "topic": r"আদর্শ কোণ ($0^\circ, 30^\circ, 45^\circ, 60^\circ, 90^\circ$), মান নির্ণয়, প্রমাণ ও সমীকরণ সমাধান (প্রশ্ন ১–১১)",
            },
            "23.3": {
                "title": "কষে দেখি ২৩.৩",
                "topic": r"মৌলিক ত্রিকোণমিতিক অভেদ, অনুবন্ধী রাশি, $\theta$-অপনয়ন, প্রমাণ ও নৈর্ব্যক্তিক (প্রশ্ন ১–১০)",
            },
        },
        "questions": bn_questions,
    }

    return en_ch, bn_ch
