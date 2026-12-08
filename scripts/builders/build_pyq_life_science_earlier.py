#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builder script for WBBSE Madhyamik Life Science (জীবনবিজ্ঞান ও পরিবেশ) PYQ JSON papers
for exam years 2017, 2018, 2019, 2020, and 2022.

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

from _life_2017 import build_2017
from _life_2018 import build_2018
from _life_2019 import build_2019
from _life_2020 import build_2020
from _life_2022 import build_2022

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
    # 1. Gamete counts: 2017 Q1.8 (YyRr -> 4), 2019 Q1.8 (RRYY -> 1)
    assert len({a + b for a in ("Y", "y") for b in ("R", "r")}) == 4
    assert len({a + b for a in ("R", "R") for b in ("Y", "Y")}) == 1

    # 2. Dihybrid cross F2 (YyRr x YyRr & BbSs x BbSs): 2018 Q2.23 & Q4.3, 2019 Q4.3, 2020 Q3.9, 2022 Q3.17
    gametes = ["YR", "Yr", "yR", "yr"]
    f2_counts = Counter(canonical_genotype(m, f) for m, f in product(gametes, gametes))
    assert sum(f2_counts.values()) == 16
    yellow_round = {k: v for k, v in f2_counts.items() if "Y" in k and "R" in k}
    assert yellow_round == {"YYRR": 1, "YYRr": 2, "YyRR": 2, "YyRr": 4}
    assert sum(yellow_round.values()) == 9
    assert len(yellow_round) == 4
    assert f2_counts["yyrr"] == 1  # single genotype for double recessive

    phenos = Counter(("Y" in g, "R" in g) for g, c in f2_counts.items() for _ in range(c))
    assert (phenos[(True, True)], phenos[(True, False)], phenos[(False, True)], phenos[(False, False)]) == (9, 3, 3, 1)

    # 3. Monohybrid test crosses: 2017 Q4.3 (Bb x bb -> 1:1), 2022 Q1.14 (Tt x tt -> 50% tall, 50% dwarf)
    tc = Counter("".join(sorted([m, f])) for m in ("T", "t") for f in ("t", "t"))
    assert tc["Tt"] == 2 and tc["tt"] == 2

    # 4. Incomplete dominance F2: 2017 Q3.9, 2018 Q1.9, 2020 Q4.3 OR, 2022 Q3.12 (1:2:1)
    inc = Counter("".join(sorted([m, f])) for m in ("R", "r") for f in ("R", "r"))
    assert (inc["RR"], inc["Rr"], inc["rr"]) == (1, 2, 1)

    # 5. X-linked recessive crosses
    # (a) 2017 Q1.9 & 2020 Q1.9: Carrier mother (XHXh) x Normal father (XHY) -> 0% affected daughters, 50% affected sons
    c1 = [(m, f) for m in ("XH", "Xh") for f in ("XH", "Y")]
    daughters1 = [p for p in c1 if "Y" not in p]
    sons1 = [p for p in c1 if "Y" in p]
    assert sum(1 for p in daughters1 if p == ("Xh", "Xh")) == 0
    assert sum(1 for p in sons1 if p == ("Xh", "Y")) / len(sons1) == 0.5

    # (b) 2019 Q3.9: Carrier mother (XCXc) x Colour-blind father (XcY) -> 50% of daughters colour-blind
    c2 = [(m, f) for m in ("XC", "Xc") for f in ("Xc", "Y")]
    daughters2 = [p for p in c2 if "Y" not in p]
    assert sum(1 for p in daughters2 if p == ("Xc", "Xc")) / len(daughters2) == 0.5

    # (c) 2020 Q4.3 OR: Colour-blind mother (XcXc) x Normal father (XCY) -> 100% sons colour-blind, 0% daughters colour-blind
    c3 = [(m, f) for m in ("Xc", "Xc") for f in ("XC", "Y")]
    daughters3 = [p for p in c3 if "Y" not in p]
    sons3 = [p for p in c3 if "Y" in p]
    assert all(p == ("Xc", "Y") for p in sons3)
    assert all(set(p) == {"XC", "Xc"} for p in daughters3)

    # 6. Autosomal recessive thalassaemia crosses: 2022 Q4.6
    th1 = Counter("".join(sorted([m, f])) for m in ("t", "t") for f in ("T", "t"))
    assert th1["Tt"] == 2 and th1["tt"] == 2  # 50% carrier, 50% affected
    th2 = Counter("".join(sorted([m, f])) for m in ("T", "t") for f in ("T", "t"))
    assert (th2["TT"], th2["Tt"], th2["tt"]) == (1, 2, 1)  # 25% normal, 50% carrier, 25% affected

    # 7. Mitotic gamete autosome count: 2020 Q2.2 (44 + 44 = 88)
    assert 44 + 44 == 88

    # 8. Human cranial & spinal nerves: 2017 Q3.4, 2019 Q1.3
    assert 12 + 31 == 43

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
        (2017, build_2017),
        (2018, build_2018),
        (2019, build_2019),
        (2020, build_2020),
        (2022, build_2022),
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

    print(f"Done! 5 papers written: {total_q} total questions, {total_d} interactive science diagrams.")


if __name__ == "__main__":
    main()
