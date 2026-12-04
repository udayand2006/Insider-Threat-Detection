# src/dashboard/utils.py
import streamlit as st

def severity_color(sev):
    if sev == "HIGH":
        return "🔴 HIGH"
    elif sev == "MEDIUM":
        return "🟠 MEDIUM"
    return "🟢 LOW"

def auto_refresh(seconds=10):
    st.experimental_rerun()
