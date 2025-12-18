import sqlite3

def get_connection():
    conn = sqlite3.connect('DATA/my_app_data.db', check_same_thread=False)
    return conn