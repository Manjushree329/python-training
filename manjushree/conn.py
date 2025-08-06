import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="roottoor",
    database="manju_cse"
)
print(mydb)