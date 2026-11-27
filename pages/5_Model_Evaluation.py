import streamlit as st
import pandas as pd
import plotly.express as px
from src.ml.evaluate import evaluate

st.set_page_config(page_title="Model Evaluation", layout="wide")
st.title("Model Evaluation")
result = evaluate()
if result["status"] != "Evaluated":
    st.warning(f"{result['status']}: {result['message']}")
    st.code(".venv\\Scripts\\python.exe src\\ml\\train.py data\\sample\\sample_clauses.json --sample")
else:
    c1,c2=st.columns(2); c1.metric("Macro F1", f"{result['macro_f1']:.3f}"); c2.metric("Micro F1", f"{result['micro_f1']:.3f}")
    per_class = []
    for label, metrics in result["per_class"].items():
        if isinstance(metrics, dict) and "precision" in metrics:
            per_class.append({"Class":label,"Precision":metrics["precision"],"Recall":metrics["recall"],"F1":metrics["f1-score"],"Support":metrics["support"]})
    st.dataframe(pd.DataFrame(per_class), width="stretch")
    labels=result["labels"]
    fig=px.imshow(result["confusion_matrix"],x=labels,y=labels,aspect="auto",text_auto=True,title="Confusion Matrix")
    st.plotly_chart(fig, width="stretch")
