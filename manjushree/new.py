import sqlite3
conn = sqlite3.connect("mydat.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER
        )
    """)
n=int(input("enter the number of table u want"))
for i in range (n):
    name=input("enter name")
    age=int(input("enter age"))
for i in range (n):
   cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Alice", 25))

conn.commit()
conn.close()