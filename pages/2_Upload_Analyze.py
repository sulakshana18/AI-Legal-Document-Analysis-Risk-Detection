import tempfile
from datetime import datetime, timezone
from pathlib import Path
import streamlit as st

from src.utils.validation import validate_upload
from src.document.pdf_extractor import extract_pdf
from src.document.docx_extractor import extract_docx
from src.document.clause_segmenter import segment_clauses
from src.ml.predict import predict_clauses
from src.risk.risk_engine import analyze_risk, summarize_risk
from src.database.db import save_analysis

st.set_page_config(page_title="Upload & Analyze", layout="wide")
st.title("Upload & Analyze")
st.caption("Local processing; the uploaded file is removed after analysis.")
uploaded = st.file_uploader("Upload a contract", type=["pdf","docx","txt"], help="Maximum 20 MB")

if uploaded:
    valid, message = validate_upload(uploaded.name, uploaded.size)
    if not valid:
        st.error(message)
    else:
        with st.spinner("Extracting text..."):
            suffix = Path(uploaded.name).suffix.lower()
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp:
                temp.write(uploaded.getbuffer())
                temp_path = Path(temp.name)
            try:
                if suffix == ".pdf":
                    extracted = extract_pdf(temp_path)
                elif suffix == ".docx":
                    extracted = extract_docx(temp_path)
                else:
                    text = temp_path.read_text(encoding="utf-8", errors="replace")
                    extracted = {"text": text, "pages": [{"page_number":1,"text":text}], "ocr_required":False}
            finally:
                temp_path.unlink(missing_ok=True)
        if not extracted["text"].strip():
            if extracted.get("ocr_required"):
                st.error("No extractable text was found. This may be a scanned PDF; OCR is required. Install Tesseract and add OCR separately.")
            else:
                st.error("The document contains no usable text.")
        else:
            st.success("Text extracted successfully")
            st.text_area("Extracted text preview", extracted["text"][:5000], height=220)
            if st.button("Analyze Contract", type="primary"):
                progress = st.progress(0, text="Segmenting clauses...")
                clauses = segment_clauses(extracted["text"], extracted.get("pages", []))
                progress.progress(35, text="Classifying clauses...")
                clauses = predict_clauses(clauses)
                progress.progress(70, text="Evaluating risk rules...")
                findings = analyze_risk(clauses)
                summary = summarize_risk(findings)
                progress.progress(100, text="Complete")
                report = {
                    "document_name": uploaded.name,
                    "analysis_date": datetime.now(timezone.utc).isoformat(),
                    "clauses": clauses,
                    "findings": findings,
                    "risk_summary": summary,
                    "model_info": {"baseline": "TF-IDF word/character n-grams + LinearSVC", "advanced": "Unavailable / disabled"},
                }
                st.session_state["latest_report"] = report
                st.session_state["latest_document_name"] = uploaded.name
                save_analysis(uploaded.name, report)
                st.success(f"Analysis complete: {len(clauses)} clauses, {len(findings)} findings")
                st.json(summary)
