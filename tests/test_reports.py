from src.reports.export import report_to_json, report_to_csv
from src.reports.pdf_report import generate_pdf_report


def test_report_exports():
    report={"document_name":"contract.docx","clauses":[],"findings":[],"risk_summary":{"overall_risk":"Low"},"model_info":{}}
    assert "contract.docx" in report_to_json(report)
    assert b"Type" in report_to_csv(report)
    pdf=generate_pdf_report(report)
    assert pdf.startswith(b"%PDF")
