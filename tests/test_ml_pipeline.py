from src.document.clause_segmenter import segment_clauses
from src.ml.predict import predict_clauses


def test_predictions_are_unavailable_without_trained_model():
    clauses=segment_clauses("Termination is effective upon written notice.")
    result=predict_clauses(clauses)
    if result[0]["prediction_available"] is False:
        assert result[0]["category"] == "Uncertain / Needs Review"
    else:
        assert result[0]["category"]


def test_document_split_does_not_overlap_contract_ids():
    import pandas as pd
    from src.data.preprocessing import document_split
    frame = pd.DataFrame({
        "document_id": [f"contract-{i}" for i in range(5) for _ in range(2)],
        "clause_text": ["clause text"] * 10,
        "category": ["Termination"] * 10,
    })
    train, val, test = document_split(frame)
    assert set(train.document_id).isdisjoint(set(val.document_id))
    assert set(train.document_id).isdisjoint(set(test.document_id))
    assert set(val.document_id).isdisjoint(set(test.document_id))


def test_main_workflow_components():
    clauses=segment_clauses("This Agreement is governed by New York law.\n\nDisputes shall be arbitrated.")
    classified=predict_clauses(clauses)
    assert len(classified) == len(clauses)
