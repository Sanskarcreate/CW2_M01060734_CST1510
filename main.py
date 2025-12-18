import bcrypt
import sqlite3
import pandas as pd

from project_app.db import conn
from project_app.users import add_user, get_user
from hashing import generate_hash, valid_hash

def register_user(conn):
    name = input("Enter your name: ")
    password = input("Enter your password: ")

    hash_password = generate_hash(password)
    add_user(conn, name, hash_password)

def user_log_in():
    name = input("Enter your name: ")
    password = input("Enter your password: ")
    id, user_name, user_hash = get_user(conn, name)
    print(f'Welcome {user_name}')
    if name == user_name and valid_hash(password, user_hash):
            return True
    return False

def main():
    while True:
        print('Welcome to the system')
        print("Choose from the following options: ")
        print('1. To Register')
        print('2. To Log In')
        print('3. To Exit')
        
        choice = input(': >')

        if choice == '1':
            register_user(conn) 
        elif choice == '2':
            if user_log_in:
                print("Log in successfull !!")
            else:
                print("Try Again!")
        elif choice == '3':
            print("Goodbye !!!")
            break
