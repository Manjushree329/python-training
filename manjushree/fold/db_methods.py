from db_config import getDB
class Dbmethods:
    def insertdata(id,name,email):
        mydb=getDB()
        mycursor=mydb.cursor()
        sql="INSERT INTO user1 (id,name,email)VALUES(%s,%s,%s))"
        val=(id,name,email)
        mycursor.execute (sql,val)

        mydb.commit()
        mycursor.close()
        mydb.close()
        print("data is inserted")

    def deletedata(self,id):
        