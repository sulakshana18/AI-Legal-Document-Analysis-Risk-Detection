import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Risk Analysis", layout="wide")
st.title("Risk Analysis")
report = st.session_state.get("latest_report")
if not report:
    st.info("Analyze a contract first.")
else:
    findings = report["findings"]
    levels = ["All","High","Medium","Low"]
    level = st.selectbox("Risk level", levels)
    category = st.text_input("Filter by risk category")
    filtered = findings
    if level != "All": filtered = [f for f in filtered if f["risk_level"] == level]
    if category: filtered = [f for f in filtered if category.lower() in f["risk_category"].lower()]
    counts = {x:sum(1 for f in findings if f["risk_level"] == x) for x in ("High","Medium","Low")}
    st.plotly_chart(px.bar(x=list(counts), y=list(counts.values()), labels={"x":"Risk level","y":"Count"}), width="stretch")
    for finding in filtered:
        with st.expander(f"{finding['risk_level']} — {finding['risk_title']}", expanded=finding["risk_level"] == "High"):
            st.write(f"**Type:** {finding['finding_type']}")
            st.write(finding["explanation"])
            st.write("**Evidence:**")
            st.write(finding["evidence"])
            st.write(f"**Suggested human review question:** {finding['suggested_review_question']}")
            st.caption(f"Clause: {finding.get('clause_id') or 'N/A'} | Page: {finding.get('page_number') or 'N/A'}")
