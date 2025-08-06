import mysql.connector
def getDB():
    mydb = mysql.connector.co (
        host="localhost",
        user="root",
        password="roottoor",
        database="user_db"
    )
    return mydb