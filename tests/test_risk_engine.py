from src.risk.risk_engine import analyze_risk


def test_detected_risk_and_missing_clause():
    clauses = [{"clause_id":"C001","text":"This Agreement automatically renews unless cancelled.","page_number":1}]
    findings = analyze_risk(clauses)
    titles = [f["risk_title"] for f in findings]
    assert any("Automatic Renewal" in title for title in titles)
    assert any("missing Limitation of Liability" in title for title in titles)


def test_missing_law_is_not_triggered_by_explicit_governing_law():
    clauses = [{"clause_id":"C001","text":"This Agreement is governed by the laws of England and the jurisdiction shall be London.","page_number":1}]
    titles = [f["risk_title"] for f in analyze_risk(clauses)]
    assert not any("Governing Law" in title for title in titles)
