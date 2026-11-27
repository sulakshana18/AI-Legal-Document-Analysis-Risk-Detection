import io
from datetime import datetime, timezone
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors


def generate_pdf_report(report: dict) -> bytes:
    buffer = io.BytesIO()
    document = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    styles = getSampleStyleSheet()
    story = [
        Paragraph("AI Legal Document Analysis & Risk Detection Report", styles["Title"]),
        Spacer(1, 12),
        Paragraph(f"Document: {report.get('document_name', 'Unknown')}", styles["Heading2"]),
        Paragraph(f"Analysis date: {report.get('analysis_date', datetime.now(timezone.utc).isoformat())}", styles["Normal"]),
        Spacer(1, 12),
        Paragraph("Overall Risk Summary", styles["Heading2"]),
        Paragraph(str(report.get("risk_summary", {})), styles["Normal"]),
        Spacer(1, 12),
        Paragraph("Clause Classifications", styles["Heading2"]),
    ]
    for clause in report.get("clauses", []):
        story.append(Paragraph(
            f"<b>{clause['clause_id']}</b> — {clause['category']} (confidence {clause['confidence']:.2f}) — Page {clause.get('page_number', 'N/A')}",
            styles["Heading4"]))
        story.append(Paragraph(clause["text"][:2500].replace("&", "&amp;"), styles["Normal"]))
        story.append(Spacer(1, 6))
    story.append(Paragraph("Risk Findings", styles["Heading2"]))
    for finding in report.get("findings", []):
        story.append(Paragraph(f"<b>{finding['risk_level']} — {finding['risk_title']}</b>", styles["Heading4"]))
        story.append(Paragraph(f"{finding['explanation']}<br/><b>Evidence:</b> {finding['evidence']}", styles["Normal"]))
        story.append(Paragraph(f"<b>Review question:</b> {finding['suggested_review_question']}", styles["Normal"]))
        story.append(Spacer(1, 8))
    story.append(Paragraph("Model and Method", styles["Heading2"]))
    story.append(Paragraph(str(report.get("model_info", {})), styles["Normal"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph("Disclaimer", styles["Heading2"]))
    story.append(Paragraph("This report provides automated document analysis for human review only. It does not provide legal advice, determine enforceability, or replace a qualified legal professional.", styles["Normal"]))
    document.build(story)
    return buffer.getvalue()
