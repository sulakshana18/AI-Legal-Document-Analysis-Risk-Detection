from src.database.db import save_analysis, list_analyses, get_analysis, delete_analysis


def test_database_crud():
    report={"clauses":[{"clause_id":"C1"}],"findings":[{"risk_level":"High"}]}
    analysis_id=save_analysis("test_contract.txt", report)
    assert get_analysis(analysis_id)["document_name"] == "test_contract.txt"
    assert any(a["id"] == analysis_id for a in list_analyses())
    delete_analysis(analysis_id)
    assert get_analysis(analysis_id) is None
