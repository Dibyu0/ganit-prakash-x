"""
Validates all 26 WBBSE Bengali overlay files (src/data/bn/ch01.bn.json .. ch26.bn.json):
1. Checks every chapter 1..26 has a corresponding chXX.bn.json.
2. Checks 100% coverage of every keyFormula, theorem, exercise, question, and constructionStep!
3. Verifies Bengali Unicode characters exist in every translated question, steps, and finalAnswer (prevents untranslated English copies!).
4. Checks LaTeX dollar-sign balance and zero control-character escape bugs (\t, \f, \b, \r).
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN_DIR = ROOT / "src" / "data" / "chapters"
BN_DIR = ROOT / "src" / "data" / "bn"
BN_RE = re.compile(r"[\u0980-\u09FF]")


def check_text(text: str, ctx: str, errors: list[str], require_bn: bool = True):
    if not isinstance(text, str) or not text.strip():
        errors.append(f"[Empty] {ctx} is empty")
        return
    for ch, name in [
        ("\t", "\\t"),
        ("\f", "\\f"),
        ("\b", "\\b"),
        ("\r", "\\r"),
    ]:
        if ch in text:
            errors.append(f"[LaTeX Escape Bug] {name} control char in {ctx}: {text[:70]!r}")
    cleaned = text.replace("\\$", "").replace("$$", "")
    if cleaned.count("$") % 2 != 0:
        errors.append(f"[LaTeX] Unbalanced '$' in {ctx}: {text[:80]!r}")
    if require_bn and not BN_RE.search(text):
        # Allow pure math answers like "$x = 3$" only if text has no English prose words >= 4 letters
        non_math = re.sub(r"\$\$[\s\S]*?\$\$|\$[^$]*\$", "", text)
        if re.search(r"[A-Za-z]{4,}", non_math):
            errors.append(f"[Not Translated] English prose without Bengali in {ctx}: {text[:80]!r}")


def validate_one(cid: int):
    errors: list[str] = []
    stats = {"questions": 0, "theorems": 0, "exercises": 0, "constructions": 0}
    en_path = EN_DIR / f"ch{cid:02d}.json"
    bn_path = BN_DIR / f"ch{cid:02d}.bn.json"

    if not bn_path.exists():
        return [f"[Missing] {bn_path.name} not found"], stats

    en = json.loads(en_path.read_text(encoding="utf-8"))
    try:
        bn = json.loads(bn_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"[JSON] Failed to parse {bn_path.name}: {exc}"], stats

    if bn.get("chapterId") != cid:
        errors.append(f"[Schema] {bn_path.name}: expected chapterId={cid}, got {bn.get('chapterId')}")

    check_text(bn.get("overview", ""), f"ch{cid:02d}.overview", errors)

    bn_formulas = bn.get("keyFormulas", [])
    if len(bn_formulas) != len(en.get("keyFormulas", [])):
        errors.append(f"[Coverage] ch{cid:02d}.keyFormulas length {len(bn_formulas)} != {len(en.get('keyFormulas', []))}")
    for i, bf in enumerate(bn_formulas):
        check_text(bf.get("label", ""), f"ch{cid:02d}.keyFormulas[{i}].label", errors)

    bn_theorems = bn.get("theorems", {})
    for th in en.get("theorems", []):
        stats["theorems"] += 1
        key = str(th["number"])
        bth = bn_theorems.get(key)
        if not bth:
            errors.append(f"[Missing Theorem] ch{cid:02d} Theorem {key}")
            continue
        ctx = f"ch{cid:02d}#Th{key}"
        for fld in ("title", "statement", "given", "toProve", "agentConsensus", "auditNote"):
            check_text(bth.get(fld, ""), f"{ctx}.{fld}", errors)
        if th.get("construction"):
            check_text(bth.get("construction", ""), f"{ctx}.construction", errors)
        if not bth.get("proofSteps"):
            errors.append(f"[Empty] {ctx}.proofSteps")
        for idx, st in enumerate(bth.get("proofSteps", [])):
            check_text(st, f"{ctx}.proofSteps[{idx}]", errors)

    bn_ex = bn.get("exercises", {})
    bn_qs = bn.get("questions", {})

    for ex in en.get("exercises", []):
        stats["exercises"] += 1
        eid = str(ex["id"])
        if eid not in bn_ex:
            errors.append(f"[Missing Exercise] ch{cid:02d} Exercise {eid}")
        else:
            check_text(bn_ex[eid].get("title", ""), f"ch{cid:02d}.ex[{eid}].title", errors)
            check_text(bn_ex[eid].get("topic", ""), f"ch{cid:02d}.ex[{eid}].topic", errors)

        for q in ex.get("questions", []):
            stats["questions"] += 1
            qid = q["id"]
            bq = bn_qs.get(qid)
            if not bq:
                errors.append(f"[Missing Question] ch{cid:02d}#{qid}")
                continue
            ctx = f"ch{cid:02d}#{qid}"
            check_text(bq.get("question", ""), f"{ctx}.question", errors)
            check_text(bq.get("finalAnswer", ""), f"{ctx}.finalAnswer", errors, require_bn=False)
            # Check finalAnswer still has Bengali if English had English words
            if re.search(r"[A-Za-z]{4,}", re.sub(r"\$[^$]*\$", "", bq.get("finalAnswer", ""))):
                if not BN_RE.search(bq.get("finalAnswer", "")):
                    errors.append(f"[Not Translated] {ctx}.finalAnswer still English: {bq.get('finalAnswer', '')[:70]!r}")
            check_text(bq.get("agentConsensus", ""), f"{ctx}.agentConsensus", errors)
            check_text(bq.get("auditNote", ""), f"{ctx}.auditNote", errors)

            if not bq.get("steps") or not isinstance(bq["steps"], list):
                errors.append(f"[Empty] {ctx}.steps")
            else:
                for idx, st in enumerate(bq["steps"]):
                    check_text(st, f"{ctx}.steps[{idx}]", errors, require_bn=False)
                # Ensure overall steps contain Bengali prose
                if not BN_RE.search(" ".join(bq["steps"])):
                    errors.append(f"[Not Translated] {ctx}.steps has zero Bengali text")

            if q.get("given") and bq.get("given"):
                check_text(bq["given"], f"{ctx}.given", errors, require_bn=False)
            if q.get("formulaUsed") and bq.get("formulaUsed"):
                check_text(bq["formulaUsed"], f"{ctx}.formulaUsed", errors, require_bn=False)
            if q.get("diagram") and q["diagram"].get("type") == "geometry" and q["diagram"].get("constructionSteps"):
                stats["constructions"] += 1
                bcs = bq.get("constructionSteps", [])
                if len(bcs) != len(q["diagram"]["constructionSteps"]):
                    errors.append(f"[Coverage] {ctx}.constructionSteps length {len(bcs)} != {len(q['diagram']['constructionSteps'])}")
                else:
                    for cs in bcs:
                        check_text(cs.get("title", ""), f"{ctx}.cs[{cs.get('step')}].title", errors)
                        check_text(cs.get("description", ""), f"{ctx}.cs[{cs.get('step')}].description", errors)

    return errors, stats


def main():
    args = sys.argv[1:]
    cids = [int(a) for a in args] if args else list(range(1, 27))
    all_errors = []
    totals = {"chapters": 0, "exercises": 0, "questions": 0, "theorems": 0, "constructions": 0}
    for cid in cids:
        errs, st = validate_one(cid)
        totals["chapters"] += 1
        for k in ("exercises", "questions", "theorems", "constructions"):
            totals[k] += st[k]
        all_errors.extend(errs)
    print(json.dumps({"totals": totals, "errorCount": len(all_errors), "errors": all_errors[:80]}, indent=2, ensure_ascii=False))
    sys.exit(1 if all_errors else 0)


if __name__ == "__main__":
    main()
