import re
from typing import Iterable

from src.risk.risk_rules import RISK_RULES, MISSING_PROVISIONS


def analyze_risk(clauses: list[dict]) -> list[dict]:
    findings: list[dict] = []
    full_text = "\n".join(str(c.get("text", "")) for c in clauses)
    full_lower = full_text.lower()

    for rule_key, rule in RISK_RULES.items():
        for clause in clauses:
            text = str(clause.get("text", ""))
            if any(re.search(pattern, text, re.I | re.S) for pattern in rule["patterns"]):
                findings.append({
                    "risk_id": f"R{len(findings)+1:03d}",
                    "risk_title": rule_key.replace("_", " ").title(),
                    "risk_category": rule["category"],
                    "risk_level": rule["level"],
                    "finding_type": "Detected potentially risky clause",
                    "explanation": f"The text contains conditions associated with potentially concerning {rule['category'].lower()} terms.",
                    "evidence": text[:500],
                    "clause_id": clause["clause_id"],
                    "page_number": clause.get("page_number"),
                    "suggested_review_question": f"Should counsel review the {rule['category'].lower()} provision, its exceptions, and practical impact?",
                })

    for category, (pattern, question) in MISSING_PROVISIONS.items():
        if not re.search(pattern, full_lower, re.I | re.S):
            findings.append({
                "risk_id": f"R{len(findings)+1:03d}",
                "risk_title": f"Potentially missing {category}",
                "risk_category": category,
                "risk_level": "Medium",
                "finding_type": "Possible missing provision",
                "explanation": "This is only a possible gap; the concept may appear under different wording or in a separate document.",
                "evidence": "No confident textual match was identified in the extracted document.",
                "clause_id": None,
                "page_number": None,
                "suggested_review_question": question,
            })

    return findings


def summarize_risk(findings: list[dict]) -> dict:
    counts = {level: sum(1 for f in findings if f["risk_level"] == level) for level in ("High", "Medium", "Low")}
    overall = "High" if counts["High"] else "Medium" if counts["Medium"] else "Low"
    return {"overall_risk": overall, **counts}
