from pathlib import Path
import tempfile
import pymupdf
from docx import Document
from src.document.docx_extractor import extract_docx
from src.utils.validation import validate_upload


def test_docx_extraction():
    with tempfile.NamedTemporaryFile(suffix=".docx", delete=False) as temp:
        path = Path(temp.name)
    doc = Document(); doc.add_paragraph("Termination clause text."); doc.save(path)
    result = extract_docx(path)
    assert "Termination clause text" in result["text"]
    path.unlink()


def test_pdf_extraction_and_empty_pdf_detection():
    from src.document.pdf_extractor import extract_pdf
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as temp:
        path = Path(temp.name)
    pdf = pymupdf.open()
    page = pdf.new_page()
    page.insert_text((72, 72), "Termination upon written notice")
    pdf.save(path)
    pdf.close()
    result = extract_pdf(path)
    assert "Termination" in result["text"]
    assert result["ocr_required"] is False
    path.unlink()


def test_invalid_extension_and_empty_file():
    valid, message = validate_upload("contract.exe", 100)
    assert not valid and "Unsupported" in message
    valid, message = validate_upload("contract.txt", 0)
    assert not valid and "empty" in message
