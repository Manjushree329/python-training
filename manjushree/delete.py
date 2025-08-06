import sqlite3
conn = sqlite3.connect("mydata.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER
        )
    """)
name=input("enter name")
age=int(input("enter age"))
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", (name, age))
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", (name,age))

conn.commit()
conn.close()