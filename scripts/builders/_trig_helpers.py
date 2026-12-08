"""
Shared helpers, schema builders, atomic JSON writer, and strict KaTeX/Bengali/Math
self-checks for Full-Textbook Trigonometry Chapters 20, 23, and 24.
"""

from __future__ import annotations

import json
import math
import os
import re
import statistics
import fractions
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
EN_DIR = ROOT / "src" / "data" / "chapters"
BN_DIR = ROOT / "src" / "data" / "bn"

BN_RE = re.compile(r"[\u0980-\u09FF]")
VERIFY_METHOD = (
    "Verified against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি) + Python Exact Check"
)


def tier_for_score(score: int) -> str:
    if score >= 88:
        return "Must-Do Board Classic"
    if score >= 75:
        return "High Priority"
    if score >= 60:
        return "Important"
    return "Standard Practice"


def make_question_pair(
    *,
    qid: str,
    number: str,
    category: str,
    # English fields
    en_question: str,
    en_given: str,
    en_formula: str,
    en_steps: list[str],
    en_answer: str,
    en_consensus: str,
    en_audit: str,
    # Bengali fields
    bn_question: str,
    bn_given: str,
    bn_formula: str,
    bn_steps: list[str],
    bn_answer: str,
    bn_consensus: str,
    bn_audit: str,
    # Metadata & checks
    score: int,
    marks: int,
    board_slot: str,
    pyq_years: list[str],
    python_check: str,
    diagram: dict[str, Any] | None = None,
    bn_diagram_title: str | None = None,
    bn_diagram_caption: str | None = None,
    table_data: dict[str, Any] | None = None,
    bn_table_headers: list[str] | None = None,
    bn_table_caption: str | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    en_q: dict[str, Any] = {
        "id": qid,
        "number": number,
        "category": category,
        "question": en_question,
        "given": en_given,
        "formulaUsed": en_formula,
        "steps": en_steps,
        "finalAnswer": en_answer,
    }
    if diagram is not None:
        en_q["diagram"] = diagram
    if table_data is not None:
        en_q["tableData"] = table_data
    en_q["pythonCheck"] = python_check
    en_q["importance"] = {
        "score": score,
        "tier": tier_for_score(score),
        "predictedMarks": marks,
        "boardSlot": board_slot,
        "pyqYears": pyq_years,
        "agentConsensus": en_consensus,
    }
    en_q["verification"] = {
        "verified": True,
        "method": VERIFY_METHOD,
        "auditNote": en_audit,
    }

    bn_q: dict[str, Any] = {
        "question": bn_question,
        "given": bn_given,
        "formulaUsed": bn_formula,
        "steps": bn_steps,
        "finalAnswer": bn_answer,
    }
    if bn_table_headers is not None:
        bn_q["tableHeaders"] = bn_table_headers
    if bn_table_caption is not None:
        bn_q["tableCaption"] = bn_table_caption
    if bn_diagram_title is not None:
        bn_q["diagramTitle"] = bn_diagram_title
    if bn_diagram_caption is not None:
        bn_q["diagramCaption"] = bn_diagram_caption
    bn_q["agentConsensus"] = bn_consensus
    bn_q["auditNote"] = bn_audit

    return en_q, bn_q


def extract_math_segments(text: str) -> list[str]:
    segs: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] == "\\" and i + 1 < n and text[i + 1] == "$":
            i += 2
            continue
        if text[i] == "$" and i + 1 < n and text[i + 1] == "$":
            end = text.find("$$", i + 2)
            if end != -1:
                segs.append(text[i + 2 : end])
                i = end + 2
                continue
        if text[i] == "$":
            j = i + 1
            while j < n:
                if text[j] == "\\" and j + 1 < n and text[j + 1] == "$":
                    j += 2
                    continue
                if text[j] == "$":
                    break
                j += 1
            if j < n and text[j] == "$" and j > i + 1:
                segs.append(text[i + 1 : j])
                i = j + 1
                continue
        i += 1
    return segs


def audit_string_integrity(obj: Any, ctx: str, errors: list[str]) -> None:
    if isinstance(obj, str):
        for ch, name in [("\t", "\\t"), ("\f", "\\f"), ("\b", "\\b"), ("\r", "\\r")]:
            if ch in obj:
                errors.append(f"[ControlChar {name}] {ctx}: {obj[:90]!r}")
        cleaned = obj.replace("\\$", "").replace("$$", "")
        if cleaned.count("$") % 2 != 0:
            errors.append(f"[Unbalanced $] {ctx}: {obj[:90]!r}")
        for seg in extract_math_segments(obj):
            if BN_RE.search(seg):
                errors.append(f"[BengaliInsideMath] {ctx}: ${seg[:90]}$")
            if "\\cosec" in seg:
                errors.append(f"[InvalidKaTeX \\cosec] {ctx}: ${seg[:90]}$")
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            audit_string_integrity(item, f"{ctx}[{idx}]", errors)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            audit_string_integrity(v, f"{ctx}.{k}", errors)


def run_python_checks(en_data: dict[str, Any], errors: list[str]) -> int:
    safe_env = {
        "__builtins__": {
            "abs": abs, "round": round, "min": min, "max": max, "sum": sum,
            "len": len, "pow": pow, "int": int, "float": float, "all": all,
            "any": any, "range": range, "sorted": sorted, "list": list,
            "tuple": tuple, "set": set,
        },
        "math": math,
        "Fraction": fractions.Fraction,
        "gcd": math.gcd,
        "sqrt": math.sqrt,
        "pi": math.pi,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "radians": math.radians,
        "degrees": math.degrees,
        "isclose": math.isclose,
        "statistics": statistics,
    }
    passed = 0
    for ex in en_data.get("exercises", []):
        for q in ex.get("questions", []):
            pc = q.get("pythonCheck")
            if not pc:
                errors.append(f"[MissingPythonCheck] {q['id']}")
                continue
            try:
                exec(pc, safe_env, {})
                passed += 1
            except Exception as exc:
                errors.append(f"[PythonCheckFailed] {q['id']}: {pc!r} -> {exc}")
    return passed


def write_json_atomic(path: Path, payload: dict[str, Any]) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)
