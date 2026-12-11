import mysql.connector
class customer_info:
    con=mysql.connector.connect(
        host="localhost",
        username="root",
        password="root",
        database="batch1342"
    )

    def insertdata(self):
        cur=self.con.cursor()
        cur.execute("insert into customer(cus_id,name,product,city)values(%s,%s,%s,%s)",(102,"aniket",8,"pune"))
        self.con.commit()
        print("inserted...!")
        

    def deletedata(self):
        cur=self.con.cursor()
        cur.execute("delete from customer where cus_id=%s",(101,))
        self.con.commit()
        print("deleted.....!")
        
    
    def updatedata(self):
        cur=self.con.cursor()
        cur.execute("UPDATE customer SET product=%s WHERE cus_id=%s",(10, 102))
        self.con.commit()
        print("updated......")
          

    def getalldata(self):
        cur=self.con.cursor()
        cur.execute("select * from customer")
        record=cur.fetchall()  
        for r  in record:
            print(r)
        cur.close()
        self.con.close()          

cus=customer_info()
cus.insertdata()  
cus.deletedata()  
cus.updatedata()   
cus.getalldata() 