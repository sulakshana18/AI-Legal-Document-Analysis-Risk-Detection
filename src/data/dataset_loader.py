import json
from pathlib import Path
import pandas as pd

CUAD_LABELS = ["Termination","Confidentiality","Indemnification","Limitation of Liability","Governing Law","Renewal","Audit Rights","Insurance","Assignment","Dispute Resolution"]
CATEGORY_ALIASES = {
    "termination": "Termination", "confidentiality": "Confidentiality",
    "indemnification": "Indemnification", "limitation of liability": "Limitation of Liability",
    "governing law": "Governing Law", "renewal": "Renewal",
    "audit": "Audit Rights", "insurance": "Insurance", "assignment": "Assignment",
    "dispute resolution": "Dispute Resolution", "arbitration": "Dispute Resolution",
}


def load_cuad(path: str | Path) -> pd.DataFrame:
    """Load official CUAD JSON and flatten title/text/answer annotations safely."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"CUAD file not found: {path}")
    with path.open("r", encoding="utf-8") as handle:
        payload = json.load(handle)
    data = payload.get("data", payload if isinstance(payload, list) else [])
    rows = []
    for document in data:
        document_title = document.get("title", "Unknown contract")
        paragraphs = document.get("paragraphs", [])
        for paragraph in paragraphs:
            context = str(paragraph.get("context", ""))
            document_id = f"{document_title}::{paragraph.get('qas', [{}])[0].get('id', '')}" if paragraph.get("qas") else document_title
            qas = paragraph.get("qas", [])
            for qa in qas:
                question = str(qa.get("question", ""))
                normalized_question = question.lower()
                label = "General"
                for alias, category in CATEGORY_ALIASES.items():
                    if alias in normalized_question:
                        label = category
                        break
                answers = qa.get("answers", [])
                for answer in answers:
                    raw_answer = answer.get("text") if isinstance(answer, dict) else None
                    answer_text = raw_answer.strip() if isinstance(raw_answer, str) else ""
                    if answer_text:
                        rows.append({"document_id": document_title, "clause_text": answer_text,
                                     "category": label, "question": question,
                                     "answer_start": answer.get("answer_start")})
    return pd.DataFrame(rows, columns=["document_id","clause_text","category","question","answer_start"])


def load_sample(path: str | Path) -> pd.DataFrame:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Sample dataset not found: {path}")
    payload = json.loads(path.read_text(encoding="utf-8"))
    return pd.DataFrame(payload)
