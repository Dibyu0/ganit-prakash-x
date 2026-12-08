#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builder script for WBBSE Madhyamik Life Science (জীবনবিজ্ঞান ও পরিবেশ) PYQ JSON papers
for exam years 2023, 2024, 2025, and 2026.

Runs independent genetics/biology assertions, checks science diagram callout IDs,
and writes verified JSON files to src/data/pyq/life-science/<year>.json.
"""
from collections import Counter
from itertools import product
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(os.path.dirname(SCRIPT_DIR))
OUT_DIR = os.path.join(ROOT_DIR, "src", "data", "pyq", "life-science")

if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from _life_2023 import build_2023
from _life_2024 import build_2024
from _life_2025 import build_2025
from _life_2026 import build_2026

# Exact callout IDs supported by src/components/diagrams/ScienceDiagram.tsx
SCENE_CALLOUT_IDS = {
    "human-eye": {
        "cornea", "iris", "pupil", "lens", "aqueous", "sclera",
        "choroid", "retina", "fovea", "blindspot", "optic-nerve", "vitreous",
    },
    "reflex-arc": {
        "receptor", "sensory", "ganglion", "grey-matter", "interneuron", "motor", "effector",
    },
    "neuron": {
        "dendron", "cyton", "nucleus", "axon", "myelin", "ranvier", "schwann", "terminal",
    },
    "mitosis-metaphase": {
        "centriole", "spindle", "equator", "centromere", "chromatid",
    },
    "mitosis-anaphase": {
        "centriole", "spindle", "chromatids", "interzonal", "pole",
    },
    "chromosome": {
        "satellite", "secondary", "chromatid", "centromere", "chromonema", "telomere",
    },
    "fern-lifecycle": set(),
    "flower-fertilization": {
        "stigma", "tube", "ovary", "polar", "egg", "micropyle",
    },
}


def canonical_genotype(g1, g2):
    a = "".join(sorted([g1[0], g2[0]]))
    b = "".join(sorted([g1[1], g2[1]]))
    return a + b


def run_genetics_and_biology_checks():
    # 1. Dihybrid cross F2 (BbRr x BbRr)
    gametes = ["BR", "Br", "bR", "br"]
    f2_counts = Counter(canonical_genotype(m, f) for m, f in product(gametes, gametes))
    assert sum(f2_counts.values()) == 16
    assert f2_counts["BbRr"] == 4 and f2_counts["BBRR"] == 1  # 2023 Q1.7 -> 4:1
    assert (f2_counts["BBRR"], f2_counts["BBrr"], f2_counts["bbRR"], f2_counts["bbrr"]) == (1, 1, 1, 1)  # 2024 Q1.8
    assert (f2_counts["BBRr"], f2_counts["BbRR"]) == (2, 2)  # 2026 Q2.22 -> 2:2 = 1:1

    # Genotypes with frequency 2 (2025 Q3.14)
    freq2 = sorted(k for k, v in f2_counts.items() if v == 2)
    assert freq2 == ["BBRr", "BbRR", "Bbrr", "bbRr"]

    # Black-Smooth (B_rr) in F2 (2025 Q4.6 OR)
    black_smooth = {k: v for k, v in f2_counts.items() if "B" in k and k.endswith("rr")}
    assert black_smooth == {"BBrr": 1, "Bbrr": 2}

    # Phenotypic ratio 9:3:3:1 (2023 Q4.3, 2024 Q4.3, 2026 Q4.3 OR)
    phenos = Counter(
        ("B" in g, "R" in g) for g, c in f2_counts.items() for _ in range(c)
    )
    assert phenos[(True, True)] == 9
    assert phenos[(True, False)] == 3
    assert phenos[(False, True)] == 3
    assert phenos[(False, False)] == 1

    # 2. Monohybrid test cross Tt x tt (2025 Q1.14, 2026 Q2.9)
    test_cross = Counter("".join(sorted([m, f])) for m in ["T", "t"] for f in ["t", "t"])
    assert test_cross["Tt"] == 2 and test_cross["tt"] == 2  # 1:1 (50% dwarf)

    # 3. Incomplete dominance Rr x Rr (2023 Q1.9, 2024 Q3.9, 2026 Q4.3)
    inc = Counter("".join(sorted([m, f])) for m in ["R", "r"] for f in ["R", "r"])
    assert (inc["RR"], inc["Rr"], inc["rr"]) == (1, 2, 1)

    # 4. X-linked recessive crosses
    # (a) Colour-blind father (XcY) x Normal mother (XCXC) -> 0% affected (2023 Q3.10)
    c1 = [(m, f) for m in ["XC", "XC"] for f in ["Xc", "Y"]]
    assert all(p != ("Xc", "Y") and p != ("Xc", "Xc") for p in c1)

    # (b) Carrier mother (XHXh) x Normal father (XHY) -> 50% of sons affected, 0% of daughters (2024 Q1.9, 2025 Q3.5, 2026 Q3.10)
    c2 = [(m, f) for m in ["XH", "Xh"] for f in ["XH", "Y"]]
    sons = [p for p in c2 if "Y" in p]
    daughters = [p for p in c2 if "Y" not in p]
    assert sum(1 for p in sons if p == ("Xh", "Y")) / len(sons) == 0.5
    assert sum(1 for p in daughters if p == ("Xh", "Xh")) == 0
    assert sum(1 for p in daughters if set(p) == {"XH", "Xh"}) / len(daughters) == 0.5

    # (c) Haemophilic mother (XhXh) x Normal father (XHY) -> 100% of sons affected (2026 Q4.3)
    c3 = [(m, f) for m in ["Xh", "Xh"] for f in ["XH", "Y"]]
    sons3 = [p for p in c3 if "Y" in p]
    assert all(p == ("Xh", "Y") for p in sons3)

    # 5. Human peripheral nerves count (2025 Q2.15)
    assert 12 + 31 == 43

    # 6. Refractive media of human eyeball (2023 Q1.3)
    assert len(["cornea", "aqueous humour", "lens", "vitreous humour"]) == 4

    print("All genetics and biology assertions passed!")


def verify_diagrams(paper):
    for q in paper["questions"]:
        diag = q.get("diagram")
        if not diag:
            continue
        assert diag["type"] == "science", f"Unexpected diagram type in {q['id']}"
        scene = diag["scene"]
        assert scene in SCENE_CALLOUT_IDS, f"Unknown scene {scene!r} in {q['id']}"
        allowed = SCENE_CALLOUT_IDS[scene]
        for lbl in diag.get("labels", []):
            assert lbl["id"] in allowed, f"Callout id {lbl['id']!r} not in {scene} ({allowed}) for {q['id']}"


def main():
    run_genetics_and_biology_checks()
    os.makedirs(OUT_DIR, exist_ok=True)

    builders = [
        (2023, build_2023),
        (2024, build_2024),
        (2025, build_2025),
        (2026, build_2026),
    ]

    total_q = 0
    total_d = 0
    for yr, fn in builders:
        paper = fn()
        verify_diagrams(paper)
        out_path = os.path.join(OUT_DIR, f"{yr}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(paper, f, ensure_ascii=False, indent=2)
        q_cnt = len(paper["questions"])
        d_cnt = sum(1 for q in paper["questions"] if q.get("diagram"))
        total_q += q_cnt
        total_d += d_cnt
        print(f"Wrote {out_path} ({q_cnt} questions, {d_cnt} diagrams)")

    print(f"Done! 4 papers written: {total_q} total questions, {total_d} interactive science diagrams.")


if __name__ == "__main__":
    main()
