import re
import pandas as pd
from sklearn.model_selection import train_test_split


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", str(text)).strip()
    return text


def document_split(frame: pd.DataFrame, test_size: float = 0.2, random_state: int = 42):
    """Split by document_id to reduce clause leakage between datasets."""
    if frame.empty:
        return frame.iloc[:0], frame.iloc[:0], frame.iloc[:0]
    documents = list(frame["document_id"].dropna().unique())
    if len(documents) < 2:
        train = frame.copy()
        train["clause_text"] = train["clause_text"].map(clean_text)
        return train, frame.iloc[:0].copy(), frame.iloc[:0].copy()
    test_count = max(1, int(round(len(documents) * test_size)))
    test_count = min(test_count, len(documents) - 1)
    train_docs, test_docs = train_test_split(documents, test_size=test_count, random_state=random_state)
    if len(train_docs) >= 2:
        train_docs, val_docs = train_test_split(train_docs, test_size=max(1, int(round(len(train_docs) * 0.25))), random_state=random_state)
    else:
        val_docs = []
    train = frame[frame["document_id"].isin(train_docs)].copy()
    val = frame[frame["document_id"].isin(val_docs)].copy()
    test = frame[frame["document_id"].isin(test_docs)].copy()
    train["clause_text"] = train["clause_text"].map(clean_text)
    val["clause_text"] = val["clause_text"].map(clean_text)
    test["clause_text"] = test["clause_text"].map(clean_text)
    return train, val, test
