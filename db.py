import sqlite3

import flask


# Python Library _> Database  Now Python can talk with our database
# if database.db exist in our project so kinldy open it
# else if not exist kindly you can create this file for us
# Cursor - > moouse, keyboard to make change or insert data in table
# Commit -  To Save changes in the database
# Close - > To make Sure memory Will not leak and Free Up Memory
def create_database(): # table - >
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT not NULL,
                    email TEXT UNIQUE,
                    password TEXT
                   )
    ''')
    conn.commit()
    conn.close()
    print("Database is Created Successfully")

create_database()
app = flask.Flask(__name__)
