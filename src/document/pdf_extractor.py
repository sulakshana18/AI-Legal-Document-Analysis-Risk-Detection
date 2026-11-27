from pathlib import Path
from typing import Any

import pymupdf


def extract_pdf(path: str | Path) -> dict[str, Any]:
    """Extract PDF text while retaining page numbers."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {path}")
    pages: list[dict[str, Any]] = []
    with pymupdf.open(path) as document:
        for number, page in enumerate(document, start=1):
            text = page.get_text("text").strip()
            pages.append({"page_number": number, "text": text})
    text = "\n\n".join(page["text"] for page in pages if page["text"])
    return {"text": text, "pages": pages, "ocr_required": not bool(text.strip())}
