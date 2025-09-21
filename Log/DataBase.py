import sqlite3

def connecter():
    connect = sqlite3.connect('Data.db')
    curse = connect.cursor()
    curse.execute("CREATE TABLE IF NOT EXISTS user(id INTEGER PRIMARY KEY , name_user TEXT,password TEXT)")
    connect.commit()
    connect.close()

def add(password,name):
    connect = sqlite3.connect('Data.db')
    curse = connect.cursor()
    curse.execute("INSERT INTO user (name_user,password) VALUES(?,?)",(password,name,))
    connect.commit()
    connect.close()

def read():
    connect = sqlite3.connect('Data.db')
    curse = connect.cursor()
    curse.execute("SELECT name_user,password FROM user")
    row = curse.fetchall()
    return row


connecter()