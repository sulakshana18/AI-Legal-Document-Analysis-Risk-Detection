from pathlib import Path
from typing import Iterable
import joblib

from config.settings import MODEL_DIR, UNCERTAIN_THRESHOLD


def load_baseline():
    path = MODEL_DIR / "baseline.joblib"
    if not path.exists():
        return None
    return joblib.load(path)


def predict_clauses(clauses: list[dict]) -> list[dict]:
    model = load_baseline()
    predictions = []
    texts = [c["text"] for c in clauses]
    if model is None:
        for clause in clauses:
            item = dict(clause)
            item.update({"category": "Uncertain / Needs Review", "confidence": 0.0,
                         "model_used": "No trained model", "prediction_available": False})
            predictions.append(item)
        return predictions

    labels = model.predict(texts)
    raw_decisions = model.decision_function(texts) if hasattr(model, "decision_function") else None
    for index, clause in enumerate(clauses):
        item = dict(clause)
        confidence = 0.0
        if raw_decisions is not None:
            import numpy as np
            values = np.asarray(raw_decisions[index]).reshape(-1)
            if len(values) == 1:
                confidence = float(1 / (1 + np.exp(-abs(values[0]))))
            else:
                exp = np.exp(values - np.max(values))
                confidence = float(exp.max() / exp.sum())
        label = str(labels[index])
        if confidence < UNCERTAIN_THRESHOLD:
            label = "Uncertain / Needs Review"
        item.update({"category": label, "confidence": confidence,
                     "model_used": "TF-IDF + Character N-grams + LinearSVC",
                     "prediction_available": True})
        predictions.append(item)
    return predictions
