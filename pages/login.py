import streamlit as st
from auth.auth import authenticate_user

st.title("Login to HealthAI")

with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submit = st.form_submit_button("Login")

if submit:
    user = authenticate_user(username, password)
    if user:
        st.session_state['logged_in'] = True
        st.session_state['username'] = user['username']
        st.session_state['role'] = user['role']
        st.success("Logged in successfully! Redirecting....")
        st.switch_page("pages/dashboard.py")
    else:
        st.error("Invalid credentials.")