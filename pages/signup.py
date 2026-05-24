import streamlit as st
from auth.auth import register_user

st.title("Register Medical Staff")

with st.form("signup_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["Doctor", "Admin"])
    submit = st.form_submit_button("Register")

if submit:
    if register_user(username, password, role):
        st.success("User registered! You can now log in.")
    else:
        st.error("Username may already exist.")