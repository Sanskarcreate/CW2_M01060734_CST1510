import streamlit as st
import pandas as pd
from project_app.it_tickets import get_all_it_tickets
from project_app.db import get_connection

st.set_page_config (
    page_title="MY APP",
    page_icon="🐐",
    layout="wide"
) 

if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

if not st.session_state['logged_in']:
    st.warning("Please log in to access the dashboard.")
    if st.button("Go to Log in Page"):
        st.session_state['logged_in'] = False
        st.switch_page("home.py")
    st.stop()
else:
    st.success("You are logged in!")


conn = get_connection()
data = get_all_it_tickets(conn)


st.title("Welcome to the It Tickets Dashboard🎫")



with st.sidebar:
    st.header("Navigation")
    priority_ = st.selectbox('Priority Level', data['priority'].unique())

filtered_data = data[data['priority'] == priority_]
data['created_at'] = pd.to_datetime(data['created_at'])

col1, col2 = st.columns(2)

with col1:
    st.subheader(f"It Tickets with Priority: {priority_}")
    st.bar_chart(filtered_data['status'].value_counts())


with col2:
    st.subheader("Status Trend Over Time")
    st.line_chart(filtered_data, x='created_at', y='status')

st.subheader("filtered data")
st.dataframe(filtered_data)

