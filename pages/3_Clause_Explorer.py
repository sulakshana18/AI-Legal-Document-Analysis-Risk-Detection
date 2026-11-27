import streamlit as st

st.set_page_config(page_title="Clause Explorer", layout="wide")
st.title("Clause Explorer")
report = st.session_state.get("latest_report")
if not report:
    st.info("Analyze a contract first.")
else:
    clauses = report["clauses"]
    categories = ["All"] + sorted(set(c["category"] for c in clauses))
    selected = st.selectbox("Filter by category", categories)
    query = st.text_input("Search clause text")
    filtered = clauses
    if selected != "All": filtered = [c for c in filtered if c["category"] == selected]
    if query: filtered = [c for c in filtered if query.lower() in c["text"].lower()]
    rows = [{"Clause":c["clause_number"],"Category":c["category"],"Confidence":round(c["confidence"],3),"Page":c.get("page_number"),"Section":c["section_title"]} for c in filtered]
    st.dataframe(rows, width="stretch")
    if filtered:
        chosen = st.selectbox("Open clause", [f"{c['clause_id']} — {c['section_title']}" for c in filtered])
        clause = filtered[[f"{c['clause_id']} — {c['section_title']}" for c in filtered].index(chosen)]
        st.markdown("**Original clause text**")
        st.write(clause["text"])
        st.caption(f"Model: {clause['model_used']} | Page: {clause.get('page_number','N/A')}")
