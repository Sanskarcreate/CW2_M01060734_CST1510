import streamlit as st
from hashing import generate_hash, valid_hash
from project_app.db import get_connection
from project_app.users import add_user, get_user

conn = get_connection()

st.set_page_config(
    page_title="My App",
    page_icon="🐐",
    layout="wide"
)

st.title("Welcome to Main Page")

if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False


tab_login, tab_register = st.tabs(["Login", "Register"])

with tab_login:
    login_username = st.text_input("Username", key="login_username")
    login_password = st.text_input("Password", type="password", key="login_password")

    if st.button("Log In", key="login_button_sidebar"):
        id, user_name, user_hash = get_user(conn, login_username)
        
        if login_username == user_name and valid_hash(login_password, user_hash):
            st.session_state['logged_in'] = True
            st.success("loggeed in successful!")
            st.switch_page("pages/1_Dashboard.py") 
        st.session_state['logged_in'] =  False
         

with tab_register:
    name = st.text_input("New Username")
    password = st.text_input("New Password", type="password")
    hash_password = generate_hash(password)
    
    if st.button("Register"):
        st.session_state['logged_in'] = False
        
        add_user(conn, name, hash_password)
        st.success("Registration successful please log in!")

