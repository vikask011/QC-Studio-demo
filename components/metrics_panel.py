import streamlit as st
from services.qc_service import qc_decision

def show_metrics(df):
    st.subheader("Quality Metrics")
    st.dataframe(df)

    result = qc_decision(df)

    st.subheader("QC Decision")

    if result == "PASS":
        st.success("Scan Passed QC")
    else:
        st.error("Scan Failed QC")