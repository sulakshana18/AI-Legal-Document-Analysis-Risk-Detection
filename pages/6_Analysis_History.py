import streamlit as st
from src.database.db import list_analyses, get_analysis, delete_analysis
from src.reports.export import report_to_json, report_to_csv
from src.reports.pdf_report import generate_pdf_report

st.set_page_config(page_title="Analysis History", layout="wide")
st.title("Analysis History")
analyses=list_analyses()
if not analyses:
    st.info("No saved analyses.")
else:
    selected=st.selectbox("Select analysis", analyses, format_func=lambda x:f"#{x['id']} — {x['document_name']} — {x['analyzed_at']}")
    detail=get_analysis(selected["id"])
    c1,c2,c3=st.columns(3)
    c1.metric("Clauses",selected["clause_count"]); c2.metric("High risk",selected["high_risk_count"]); c3.metric("Medium risk",selected["medium_risk_count"])
    if detail and detail["report"]:
        report=detail["report"]
        if st.button("Open in current session"):
            st.session_state["latest_report"]=report
            st.success("Report loaded")
        st.download_button("Download JSON",report_to_json(report),file_name="legal_report.json",mime="application/json")
        st.download_button("Download CSV",report_to_csv(report),file_name="legal_report.csv",mime="text/csv")
        st.download_button("Download PDF",generate_pdf_report(report),file_name="legal_report.pdf",mime="application/pdf")
    if st.button("Delete analysis",type="secondary"):
        delete_analysis(selected["id"])
        st.rerun()
