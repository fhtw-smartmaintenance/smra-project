"""Project dashboard template - adapt texts, plots and inputs to your dataset.

Start:  uv run streamlit run app/app.py
"""

import sys
from pathlib import Path

import joblib
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from lifelines import KaplanMeierFitter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from features import transform  # noqa: E402

import smra_data  # noqa: E402

MODEL_PATH = ROOT / "models" / "model.joblib"

st.set_page_config(page_title="SMRA project dashboard", layout="wide")


@st.cache_resource
def load_bundle():
    return joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None


@st.cache_data
def load_data(dataset_id: str) -> pd.DataFrame:
    return smra_data.load(dataset_id)


bundle = load_bundle()
if bundle is None:
    st.warning("No trained model found. Run notebooks/02_models.ipynb first (it saves models/model.joblib).")
    st.stop()

df = load_data(bundle["dataset_id"])
st.title(f"Survival dashboard · {bundle['dataset_id']}")
tab_data, tab_predict = st.tabs(["Data analysis", "Survival prediction"])

with tab_data:
    c1, c2, c3 = st.columns(3)
    c1.metric("rows", f"{len(df):,}")
    c2.metric("events", f"{int((df['event'] > 0).sum()):,}")
    c3.metric("censored", f"{(df['event'] == 0).mean():.0%}")
    categorical = [c for c in bundle["state"]["categorical"] if df[c].nunique() <= 8]
    by = st.selectbox("Kaplan-Meier stratified by", ["(none)", *categorical])
    fig = go.Figure()
    groups = [("all", df)] if by == "(none)" else df.groupby(by, observed=True)
    for name, g in groups:
        km = KaplanMeierFitter().fit(g["time"], g["event"] > 0, label=str(name))
        fig.add_trace(go.Scatter(x=km.survival_function_.index, y=km.survival_function_.iloc[:, 0],
                                 line_shape="hv", name=f"{name} (n={len(g)})"))
    fig.update_layout(xaxis_title="time", yaxis_title="survival probability", yaxis_range=[0, 1.02])
    st.plotly_chart(fig, width="stretch")
    missing = df.isna().mean()
    st.plotly_chart(px.bar(missing[missing > 0], title="Missing values"), width="stretch")

with tab_predict:
    st.write("Enter the characteristics of a unit to predict its survival curve.")
    state = bundle["state"]
    inputs = {}
    cols = st.columns(3)
    for i, col in enumerate(state["numeric"] + state["categorical"]):
        with cols[i % 3]:
            if col in state["numeric"]:
                inputs[col] = st.number_input(col, value=float(state["medians"][col]))
            else:
                inputs[col] = st.selectbox(col, sorted(df[col].dropna().unique()))
    x = transform(pd.DataFrame([inputs]), state)
    model = bundle["model"]
    surv = model.predict_survival_function(x)
    fig = go.Figure(go.Scatter(x=surv.index, y=surv.iloc[:, 0], line_shape="hv", name="prediction"))
    fig.update_layout(xaxis_title="time", yaxis_title="S(t)", yaxis_range=[0, 1.02])
    st.plotly_chart(fig, width="stretch")
    st.metric("relative risk (partial hazard)", f"{float(model.predict_partial_hazard(x).iloc[0]):.2f}")
