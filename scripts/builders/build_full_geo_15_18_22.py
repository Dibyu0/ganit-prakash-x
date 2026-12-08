r"""
Master builder for WBBSE Madhyamik Geometry Batch (Chapters 15, 18, 22):
- Chapter 15: বৃত্তের স্পর্শক সংক্রান্ত উপপাদ্য (Ex 15.1, 15.2) — Theorems 40, 41, 42 preserved
- Chapter 18: সদৃশতা (Ex 18.1, 18.2, 18.3, 18.4) — Theorems 43, 48 preserved
- Chapter 22: পিথাগোরাসের উপপাদ্য (Ex 22) — Theorems 49, 50 preserved
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_full_ch15 import build_ch15
from build_full_ch18 import build_ch18
from build_full_ch22 import build_ch22


def main():
    build_ch15()
    build_ch18()
    build_ch22()
    print("[DONE] All 3 geometry chapters (Ch 15, Ch 18, Ch 22) built cleanly.")


if __name__ == "__main__":
    main()
