def add_user(conn, username, password_hash):
    cur = conn.cursor()
    sql = '''INSERT INTO users (username, password_hash) VALUES (?, ?) '''
    param = (username, password_hash)
    cur.execute(sql, param)
    conn.commit()

def migrate_user(conn):
    with open('DATA/user.txt', 'r') as f:
        users = f.readlines()

    for user in users:
        name, hash = user.strip().split(',')
        add_user(conn, name, hash)

def get_all_users(conn):
    cur = conn.cursor()
    sql = '''SELECT * FROM users'''
    param = (sql)
    cur.execute()
    users = cur.fetchall()
    conn.close()
    return(users)

def get_user(conn, name):
    cur = conn.cursor()
    sql = '''SELECT * FROM users WHERE username = ?'''
    param = (name,)
    cur.execute(sql,param)
    user = cur.fetchone()
    conn.close()
    return(user)

def update_user(conn, old_name, new_name):
    cur = conn.cursor()
    sql = 'UPDATE users SET username = ? WHERE username = ?'
    param = (new_name, old_name)
    cur.execute(sql, param)
    cur.commit()

def delete_user(conn, user_name):
    cur = conn.cursor()
    sql = 'DELETE FROM users WHERE username = ?'
    param = (user_name,)
    cur.execute(sql, param)
    cur.commit()