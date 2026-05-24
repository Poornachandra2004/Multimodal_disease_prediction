import streamlit as st
import pandas as pd
from database.db import fetch_data

if not st.session_state.get('logged_in') or st.session_state.get('role') != 'Admin':
    st.error("Access Denied. Administrator privileges required.")
    st.stop()

st.title("⚙️ Admin Control Panel")

st.subheader("Registered System Users")
users = fetch_data("SELECT id, username, role FROM users")
if users:
    st.table(pd.DataFrame(users))
else:
    st.info("No registered users found in the system.")