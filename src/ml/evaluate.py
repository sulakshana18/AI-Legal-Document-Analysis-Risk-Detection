import json
from pathlib import Path
import joblib
import pandas as pd
from sklearn.metrics import classification_report, confusion_matrix, f1_score

from config.settings import MODEL_DIR, EVALUATION_DIR


def evaluate() -> dict:
    model_path = MODEL_DIR / "baseline.joblib"
    test_path = MODEL_DIR / "test_records.csv"
    if not model_path.exists() or not test_path.exists():
        return {"status": "Training required", "message": "Train the baseline model before evaluation."}
    model = joblib.load(model_path)
    test = pd.read_csv(test_path)
    if test.empty:
        return {"status": "Insufficient data", "message": "The test split contains no records."}
    predictions = model.predict(test["clause_text"])
    report = classification_report(test["category"], predictions, output_dict=True, zero_division=0)
    labels = sorted(set(test["category"]) | set(predictions))
    matrix = confusion_matrix(test["category"], predictions, labels=labels).tolist()
    result = {
        "status": "Evaluated",
        "macro_f1": f1_score(test["category"], predictions, average="macro", zero_division=0),
        "micro_f1": f1_score(test["category"], predictions, average="micro", zero_division=0),
        "per_class": report,
        "labels": labels,
        "confusion_matrix": matrix,
    }
    EVALUATION_DIR.mkdir(parents=True, exist_ok=True)
    (EVALUATION_DIR / "baseline_evaluation.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result
