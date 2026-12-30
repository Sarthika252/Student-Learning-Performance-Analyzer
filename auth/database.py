import mysql.connector
import streamlit as st


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=st.secrets["mysql"]["password"],
        database="student_analyzer_db"
    )