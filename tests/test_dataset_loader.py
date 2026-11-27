import json
import tempfile
from pathlib import Path

from src.data.dataset_loader import load_cuad


def test_official_cuad_shape_is_loaded_safely():
    payload = {
        "data": [{
            "title": "QA Contract",
            "paragraphs": [{
                "context": "The Agreement may terminate...",
                "qas": [{
                    "question": "Does the clause describe termination?",
                    "answers": [{"text": "terminate upon written notice", "answer_start": 20}],
                }],
            }],
        }]
    }
    with tempfile.NamedTemporaryFile(suffix=".json", mode="w", delete=False, encoding="utf-8") as handle:
        json.dump(payload, handle)
        path = Path(handle.name)
    frame = load_cuad(path)
    path.unlink()
    assert len(frame) == 1
    assert frame.iloc[0]["document_id"] == "QA Contract"
    assert frame.iloc[0]["clause_text"] == "terminate upon written notice"
    assert frame.iloc[0]["category"] == "Termination"


def test_malformed_cuad_record_is_skipped():
    payload = {
        "data": [{
            "title": "Malformed",
            "paragraphs": [{
                "context": "text",
                "qas": [{"question": "Unknown", "answers": [{"text": None, "answer_start": 0}]}],
            }],
        }]
    }
    with tempfile.NamedTemporaryFile(suffix=".json", mode="w", delete=False, encoding="utf-8") as handle:
        json.dump(payload, handle)
        path = Path(handle.name)
    frame = load_cuad(path)
    path.unlink()
    assert frame.empty
