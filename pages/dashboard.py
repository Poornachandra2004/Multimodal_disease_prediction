import streamlit as st
import pandas as pd
import time
from database.db import execute_query
from utils.file_handler import save_uploaded_file, extract_text_from_pdf, parse_lab_csv
from models.nlp_model import ClinicalNLPModel
from models.lab_model import LabAnalysisModel
from models.image_model import MedicalImageCNN
from models.fusion_model import MultimodalFusionEngine
from utils.visualization import create_risk_gauge
from utils.report_generator import generate_summary_text

if not st.session_state.get('logged_in'):
    st.warning("Please log in to view the dashboard.")
    st.stop()

st.title("⚕️ Multimodal Patient Dashboard")
st.markdown("Upload patient modalities to generate unified AI predictions.")

patient_name = st.text_input("Patient Name")

col1, col2, col3 = st.columns(3)
with col1:
    st.subheader("📝 Clinical Notes")
    notes_file = st.file_uploader("Upload Notes (TXT/PDF)", type=["txt", "pdf"])
with col2:
    st.subheader("🧪 Lab Reports")
    lab_file = st.file_uploader("Upload Labs (CSV)", type=["csv"])
with col3:
    st.subheader("🩻 Medical Imaging")
    img_file = st.file_uploader("Upload Scan (JPG/PNG)", type=["jpg", "png", "jpeg"])

if st.button("Generate Risk Prediction", type="primary"):
    if not patient_name:
        st.error("Please enter a patient name.")
    else:
        with st.spinner("Processing Multimodal AI Pipelines..."):
            # Initialize Models
            nlp_ai = ClinicalNLPModel()
            lab_ai = LabAnalysisModel()
            vision_ai = MedicalImageCNN()
            fusion_ai = MultimodalFusionEngine()
            
            nlp_score, lab_score, img_score = 0.0, 0.0, 0.0
            
            # Progress Bar Simulation
            progress_bar = st.progress(0)
            
            # Process Notes
            if notes_file:
                path = save_uploaded_file(notes_file)
                text = extract_text_from_pdf(path) if path.endswith('.pdf') else notes_file.getvalue().decode('utf-8')
                nlp_score = nlp_ai.predict_risk(text)
            progress_bar.progress(33)
                
            # Process Labs
            if lab_file:
                path = save_uploaded_file(lab_file)
                df = parse_lab_csv(path)
                lab_score = lab_ai.predict_risk(df)
            progress_bar.progress(66)
                
            # Process Images
            if img_file:
                path = save_uploaded_file(img_file)
                img_score = vision_ai.predict_risk(path)
            progress_bar.progress(100)
            time.sleep(0.5)
            
            # Fusion
            final_risk, conf, category = fusion_ai.fuse_predictions(nlp_score, lab_score, img_score)
            
            # Save dummy patient and prediction
            execute_query("INSERT INTO patients (name) VALUES (?)", (patient_name,))
            # Real deployment would fetch patient ID here, hardcoding 1 for demo resilience
            execute_query("INSERT INTO predictions (patient_id, nlp_score, lab_score, img_score, final_risk) VALUES (?, ?, ?, ?, ?)",
                          (1, nlp_score, lab_score, img_score, final_risk))
            
            st.success("Analysis Complete!")
            
            # Visualizations
            st.markdown("---")
        st.plotly_chart(create_risk_gauge(conf, category), use_container_width=True)
        
        # Add this dynamic alert system right here:
        if final_risk >= 0.7:
            st.error(f"⚠️ CRITICAL: {category} Detected. Immediate medical review required.")
        elif final_risk >= 0.3:
            st.warning(f"⚠️ MODERATE: {category} anomalies detected. Further testing recommended.")
        else:
            st.success("✅ LOW RISK: Patient parameters are within normal thresholds.")
            
            c1, c2, c3 = st.columns(3)
            c1.metric("NLP Notes Risk", f"{nlp_score:.2f}")
            c2.metric("Lab Data Risk", f"{lab_score:.2f}")
            c3.metric("Imaging CNN Risk", f"{img_score:.2f}")
            
            # Report Gen
            report = generate_summary_text(patient_name, nlp_score, lab_score, img_score, conf, category)
            st.download_button("Download Patient Summary", data=report, file_name=f"{patient_name}_report.txt")