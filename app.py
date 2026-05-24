import streamlit as st
import os
from database.db import init_db

# Initialize Application
st.set_page_config(page_title="HealthAI Dashboard", page_icon="⚕️", layout="wide")

# Ensure required directories exist
os.makedirs("uploads", exist_ok=True)

# Initialize Database
init_db()

# Load Custom CSS
with open("assets/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Session State Initialization
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False
if 'username' not in st.session_state:
    st.session_state['username'] = ''
if 'role' not in st.session_state:
    st.session_state['role'] = ''

if not st.session_state['logged_in']:
    st.title("⚕️ Welcome to HealthAI")
    st.markdown("Please use the sidebar to *Login* or *Signup* to access the Multimodal Diagnostic System.")
    st.info("System Ready. Database connected.")
else:
    st.title(f"Welcome Dr. {st.session_state['username']}")
    st.success("Authentication successful. Navigate via the sidebar.")