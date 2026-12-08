"""
Master Full-Textbook Builder for Trigonometry Chapters 20, 23, and 24:
- ch20.json & ch20.bn.json (Kose Dekhi 20 — 100% Q1–Q15 & ALL sub-parts)
- ch23.json & ch23.bn.json (Kose Dekhi 23.1 Q1–Q9, 23.2 Q1–Q11, 23.3 Q1–Q10 & ALL sub-parts)
- ch24.json & ch24.bn.json (Kose Dekhi 24 — 100% Q1–Q13 & ALL sub-parts)

Performs pre-write string/KaTeX/Bengali-outside-math/PythonCheck audits and writes all
6 JSON files atomically (.tmp -> os.replace).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from _trig_helpers import (
    EN_DIR,
    BN_DIR,
    audit_string_integrity,
    run_python_checks,
    write_json_atomic,
)
from _full_ch20 import build_ch20
from _full_ch23_b import build_ch23
from _full_ch24 import build_ch24


def main() -> None:
    builders = [
        (20, build_ch20),
        (23, build_ch23),
        (24, build_ch24),
    ]

    all_errors: list[str] = []
    summary: dict[str, dict[str, int]] = {}
    total_q = 0
    total_must_do = 0

    outputs: list[tuple[Path, dict, Path, dict]] = []

    for cid, fn in builders:
        en_ch, bn_ch = fn()
        audit_string_integrity(en_ch, f"ch{cid:02d}.json", all_errors)
        audit_string_integrity(bn_ch, f"ch{cid:02d}.bn.json", all_errors)
        py_passed = run_python_checks(en_ch, all_errors)

        q_count = sum(len(ex["questions"]) for ex in en_ch["exercises"])
        must_do = sum(
            1
            for ex in en_ch["exercises"]
            for q in ex["questions"]
            if q["importance"]["score"] >= 88
        )
        total_q += q_count
        total_must_do += must_do
        summary[f"ch{cid:02d}"] = {
            "exercises": len(en_ch["exercises"]),
            "questions": q_count,
            "mustDo": must_do,
            "pyChecksPassed": py_passed,
        }
        outputs.append((EN_DIR / f"ch{cid:02d}.json", en_ch, BN_DIR / f"ch{cid:02d}.bn.json", bn_ch))

    if all_errors:
        print(json.dumps({"errorCount": len(all_errors), "errors": all_errors[:50]}, indent=2, ensure_ascii=False))
        sys.exit(1)

    for en_path, en_ch, bn_path, bn_ch in outputs:
        write_json_atomic(en_path, en_ch)
        write_json_atomic(bn_path, bn_ch)

    print(
        json.dumps(
            {
                "status": "OK",
                "totalQuestions": total_q,
                "totalMustDo": total_must_do,
                "mustDoPct": round(100.0 * total_must_do / total_q, 1),
                "chapters": summary,
            },
            indent=2,
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
