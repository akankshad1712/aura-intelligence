import os
import requests
import pandas as pd
import plotly.express as px
import streamlit as st

API = os.getenv("AURA_API_URL", "http://localhost:8000")
KEY = os.getenv("AURA_API_KEY", "change-me")
HEADERS = {"X-API-Key": KEY}

st.set_page_config(page_title="AURA Intelligence", page_icon="📊", layout="wide")
st.title("AURA Intelligence")
st.caption("Demand forecasting · anomaly detection · inventory risk · grounded business knowledge")

def api_get(path):
    try:
        r = requests.get(API + path, timeout=15)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        st.error(f"API unavailable: {e}")
        return None

def api_post(path, **kwargs):
    try:
        r = requests.post(API + path, headers=HEADERS, timeout=120, **kwargs)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        st.error(f"Request failed: {e}")
        return None

with st.sidebar:
    st.header("Data operations")
    upload = st.file_uploader("Upload sales & inventory CSV", type=["csv"])
    if upload and st.button("Ingest CSV"):
        result = api_post("/api/v1/data/ingest", files={"file": (upload.name, upload.getvalue(), "text/csv")})
        if result: st.success(result)
    if st.button("Train forecasting model"):
        result = api_post("/api/v1/models/train")
        if result: st.json(result)
    if st.button("Refresh risk analytics"):
        result = api_post("/api/v1/analytics/refresh")
        if result: st.success("Analytics refreshed.")

overview = api_get("/api/v1/analytics/overview")
if overview:
    cols = st.columns(5)
    for col, label, key in zip(cols, ["Sales records", "SKUs", "Units sold", "Inventory units", "High-risk SKUs"],
                               ["records", "sku_count", "units_sold", "inventory_units_latest_sum", "high_risk_skus"]):
        col.metric(label, overview.get(key, 0))

st.subheader("Inventory risk register")
risks = api_get("/api/v1/analytics/risks")
if risks:
    df = pd.DataFrame(risks)
    if not df.empty:
        st.dataframe(df[["sku","forecast_daily_demand","days_of_cover","risk_score","risk_level","anomaly"]],
                     use_container_width=True, hide_index=True)
        st.plotly_chart(px.bar(df, x="sku", y="risk_score", color="risk_level",
                               title="SKU risk score (0–100)"), use_container_width=True)
        with st.expander("Create human-reviewed replenishment proposal"):
            sku = st.selectbox("SKU", df["sku"].tolist())
            if st.button("Generate proposal"):
                proposal = api_post("/api/v1/actions/propose", params={"sku": sku})
                if proposal: st.json(proposal)

st.subheader("Human approval queue")
actions = api_get("/api/v1/actions")
if actions:
    st.dataframe(pd.DataFrame(actions), use_container_width=True, hide_index=True)
    pending = [a for a in actions if a["status"] == "PENDING"]
    if pending:
        with st.form("decision_form"):
            selected = st.selectbox("Pending proposal", [a["id"] for a in pending])
            actor = st.text_input("Reviewer", value="portfolio-reviewer")
            note = st.text_input("Decision note")
            decision = st.selectbox("Decision", ["APPROVED", "REJECTED"])
            submitted = st.form_submit_button("Submit decision")
        if submitted:
            result = api_post(f"/api/v1/actions/{selected}/decision",
                              json={"decision": decision, "actor": actor, "note": note})
            if result: st.success(result)

st.subheader("Business knowledge assistant (RAG)")
doc = st.file_uploader("Add policy / supplier / product knowledge (.txt or .md)", type=["txt","md"], key="doc")
if doc and st.button("Index knowledge document"):
    result = api_post("/api/v1/knowledge/ingest", files={"file": (doc.name, doc.getvalue())})
    if result: st.success(result)
question = st.text_input("Ask a question about indexed business documents")
if st.button("Ask AURA") and question:
    result = api_post("/api/v1/knowledge/ask", json={"question": question})
    if result:
        st.write(result["answer"])
        st.caption(f"Retrieval mode: {result['mode']}")
        st.json(result["sources"])
