import streamlit as st
import plotly.express as px
from src.database.db import list_analyses

st.set_page_config(page_title="Dashboard", layout="wide")
st.title("Dashboard")
analyses = list_analyses()
clauses = sum(a["clause_count"] for a in analyses)
high = sum(a["high_risk_count"] for a in analyses)
medium = sum(a["medium_risk_count"] for a in analyses)
c1,c2,c3,c4 = st.columns(4)
c1.metric("Saved analyses", len(analyses)); c2.metric("Total clauses", clauses)
c3.metric("High-risk findings", high); c4.metric("Medium-risk findings", medium)
if analyses:
    fig = px.pie(names=["High", "Medium"], values=[high, medium], title="Saved risk distribution")
    st.plotly_chart(fig, width="stretch")
    st.subheader("Recent analysis history")
    st.dataframe([{k:v for k,v in a.items() if k != "report_json"} for a in analyses[:10]], width="stretch")
else:
    st.info("No analyses have been saved yet. Upload a contract to begin.")
