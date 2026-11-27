from pathlib import Path
from docx import Document


def extract_docx(path: str | Path) -> dict:
    """Extract paragraphs from a DOCX file."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"DOCX not found: {path}")
    document = Document(str(path))
    paragraphs = [p.text.strip() for p in document.paragraphs if p.text.strip()]
    text = "\n".join(paragraphs)
    return {"text": text, "pages": [{"page_number": 1, "text": text}], "ocr_required": False}
