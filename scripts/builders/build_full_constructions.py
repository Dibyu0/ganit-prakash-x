# -*- coding: utf-8 -*-
"""
Master Atomic Bilingual Builder for ALL 3 WBBSE Class 10 Ganit Prakash
Geometric Construction Chapters (100% Full Textbook Coverage):
  - Chapter 11: সম্পাদ্য: ত্রিভুজের পরিবৃত্ত ও অন্তর্বৃত্ত অঙ্কন (Ex 11.1 + 11.2 = 19 questions)
  - Chapter 17: সম্পাদ্য: বৃত্তের স্পর্শক অঙ্কন                   (Ex 17         = 11 questions)
  - Chapter 21: সম্পাদ্য: মধ্যসমানুপাতী নির্ণয়                   (Ex 21         = 23 questions)
Total: 53 construction questions, EVERY SINGLE ONE with an exact Python-computed
5-step animated geometry diagram in BOTH English (chXX.json) and Bengali (chXX.bn.json).
"""

import json
import os
import sys
from pathlib import Path

# Allow running from any working directory
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _constructions_ch11 import build_ch11_pair
from _constructions_ch17 import build_ch17_pair
from _constructions_ch21 import build_ch21_pair
from _constructions_geom import assert_no_bn_in_katex

ROOT = SCRIPT_DIR.parent.parent
EN_DIR = ROOT / "src" / "data" / "chapters"
BN_DIR = ROOT / "src" / "data" / "bn"
EN_DIR.mkdir(parents=True, exist_ok=True)
BN_DIR.mkdir(parents=True, exist_ok=True)


def write_json_atomic(path: Path, payload: dict):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def main():
    builders = [
        (11, build_ch11_pair),
        (17, build_ch17_pair),
        (21, build_ch21_pair),
    ]
    summary = {}
    for cid, fn in builders:
        en_data, bn_data = fn()
        # Enforce zero Bengali inside KaTeX $...$ / $$...$$ before writing
        assert_no_bn_in_katex(en_data, f"ch{cid:02d}.json")
        assert_no_bn_in_katex(bn_data, f"ch{cid:02d}.bn.json")

        en_path = EN_DIR / f"ch{cid:02d}.json"
        bn_path = BN_DIR / f"ch{cid:02d}.bn.json"
        write_json_atomic(en_path, en_data)
        write_json_atomic(bn_path, bn_data)

        q_count = sum(len(ex["questions"]) for ex in en_data["exercises"])
        bn_count = len(bn_data["questions"])
        assert q_count == bn_count, f"EN/BN count mismatch in ch{cid:02d}: {q_count} vs {bn_count}"
        must_do = sum(
            1
            for ex in en_data["exercises"]
            for q in ex["questions"]
            if q["importance"]["score"] >= 88
        )
        summary[f"ch{cid:02d}"] = {
            "exercises": [ex["id"] for ex in en_data["exercises"]],
            "questions": q_count,
            "mustDoCount": must_do,
            "enFile": str(en_path),
            "bnFile": str(bn_path),
        }

    total_q = sum(v["questions"] for v in summary.values())
    total_must = sum(v["mustDoCount"] for v in summary.values())
    print(
        json.dumps(
            {
                "status": "OK",
                "totalQuestions": total_q,
                "totalMustDo": total_must,
                "mustDoPct": round(100.0 * total_must / total_q, 1),
                "chapters": summary,
            },
            indent=2,
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
