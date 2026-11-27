from src.ml.evaluate import evaluate
from src.ml.predict import load_baseline


def get_model_status() -> dict:
    model = load_baseline()
    return {
        "baseline_available": model is not None,
        "advanced_available": False,
        "advanced_note": "Transformers are optional and are not downloaded automatically.",
    }
