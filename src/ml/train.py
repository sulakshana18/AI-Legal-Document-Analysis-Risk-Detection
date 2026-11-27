import argparse
import sys
import joblib
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.svm import LinearSVC

from config.settings import MODEL_DIR
from src.data.dataset_loader import load_cuad, load_sample
from src.data.preprocessing import document_split


def build_model():
    word = TfidfVectorizer(analyzer="word", ngram_range=(1, 2), min_df=1, sublinear_tf=True)
    char = TfidfVectorizer(analyzer="char", ngram_range=(3, 5), min_df=1, sublinear_tf=True)
    features = FeatureUnion([("word", word), ("char", char)])
    return Pipeline([("features", features), ("classifier", LinearSVC())])


def train(input_path: str, is_cuad: bool = True) -> dict:
    frame = load_cuad(input_path) if is_cuad else load_sample(input_path)
    if frame.empty:
        raise ValueError("The selected dataset contains no usable annotated clauses")
    train, val, test = document_split(frame)
    if train.empty:
        raise ValueError("Document split produced no training records")
    model = build_model()
    model.fit(train["clause_text"], train["category"])
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_DIR / "baseline.joblib")
    train.to_csv(MODEL_DIR / "train_records.csv", index=False)
    val.to_csv(MODEL_DIR / "validation_records.csv", index=False)
    test.to_csv(MODEL_DIR / "test_records.csv", index=False)
    return {"trained_records": len(train), "validation_records": len(val), "test_records": len(test), "classes": sorted(model.classes_.tolist())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("dataset", help="Path to CUAD JSON or sample JSON")
    parser.add_argument("--sample", action="store_true", help="Load sample JSON format")
    args = parser.parse_args()
    print(train(args.dataset, is_cuad=not args.sample))
