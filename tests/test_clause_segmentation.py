from src.document.clause_segmenter import segment_clauses


def test_clause_segmentation_preserves_text_and_ids():
    text = "This Agreement begins on January 1.\n\nTermination. Either party may terminate with notice."
    clauses = segment_clauses(text)
    assert len(clauses) == 2
    assert clauses[0]["clause_id"] == "C001"
    assert "January 1" in clauses[0]["text"]
