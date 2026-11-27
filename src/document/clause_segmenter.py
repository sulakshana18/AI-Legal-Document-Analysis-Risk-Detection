import re
from typing import Iterable

SECTION_PATTERN = re.compile(r"^\s*(?P<number>(?:\d+(?:\.\d+)*|[A-Z])(?:[.)]|$))\s*(?P<title>[A-Z][A-Z0-9 \-/&,.'()]{3,})$", re.I)


def split_paragraphs(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def segment_clauses(text: str, pages: list[dict] | None = None) -> list[dict]:
    """Segment text into paragraph/section-based clauses without naive sentence splitting."""
    if not text or not text.strip():
        return []
    paragraphs = split_paragraphs(text)
    clauses: list[dict] = []
    char_offset = 0
    current_title = "General"
    for index, paragraph in enumerate(paragraphs, start=1):
        lines = [line.strip() for line in paragraph.splitlines() if line.strip()]
        match = SECTION_PATTERN.match(lines[0]) if lines else None
        if match:
            current_title = f"{match.group('number')} {match.group('title')}".strip()
            remaining = " ".join(lines[1:]).strip()
            clause_text = remaining or lines[0]
        else:
            clause_text = " ".join(lines)
        page_number = 1
        if pages:
            for page in pages:
                if page["text"] and clause_text[:80] in page["text"]:
                    page_number = page["page_number"]
                    break
        clauses.append({
            "clause_id": f"C{index:03d}",
            "clause_number": index,
            "section_title": current_title,
            "text": clause_text,
            "page_number": page_number,
            "char_start": char_offset,
            "char_end": char_offset + len(clause_text),
        })
        char_offset += len(paragraph) + 2
    return clauses
