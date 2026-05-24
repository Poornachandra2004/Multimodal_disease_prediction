import streamlit as st
import pandas as pd
from database.db import fetch_data

if not st.session_state.get('logged_in'):
    st.warning("Please log in to view patient history.")
    st.stop()

st.title("🗂️ Prediction History")

data = fetch_data("""
    SELECT p.name, pr.nlp_score, pr.lab_score, pr.img_score, pr.final_risk, pr.timestamp 
    FROM predictions pr 
    JOIN patients p ON pr.patient_id = p.id
    ORDER BY pr.timestamp DESC
""")

if data:
    df = pd.DataFrame(data)
    df['Confidence %'] = (df['final_risk'] * 100).round(2)
    st.dataframe(df, use_container_width=True)
else:
    st.info("No prediction data available yet.")