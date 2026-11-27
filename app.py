import streamlit as st

st.set_page_config(page_title="AI Legal Document Analysis", page_icon="⚖️", layout="wide")
st.title("⚖️ AI Legal Document Analysis & Risk Detection")
st.caption("Local, explainable contract review assistance — not legal advice")
st.info("Upload a contract from the **Upload & Analyze** page. Documents are processed locally and are not stored unless you open a saved analysis.")

col1, col2, col3 = st.columns(3)
col1.metric("Workflow", "Upload → Analyze")
col2.metric("Supported formats", "PDF, DOCX, TXT")
col3.metric("Privacy mode", "Local processing")
st.markdown("### Navigation")
st.write("Use the sidebar to open the dashboard, analyze documents, explore clauses, review risks, inspect model evaluation, or view history.")
