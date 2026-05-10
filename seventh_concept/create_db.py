import sqlite3
conn=sqlite3.connect('site.db')  #this will create an sql database if there is no database if we have this named database it will just connect it
cursor=conn.cursor()

cursor.execute('''
CREATE TABLE users(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               email TEXT UNIQUE NOT NULL
               )           
   ''')

conn.commit()
conn.close()

#here we create database in that we create table with 3 columns