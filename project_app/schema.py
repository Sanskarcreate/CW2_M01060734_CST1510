def create_user_table(conn):
    cur = conn.cursor()
    sql = '''CREATE TABLE USERS (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXTNOT NULL):
    '''
    cur.execute()
    conn.commit()