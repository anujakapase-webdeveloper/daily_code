import mysql.connector
class customer_info:
 def insertdata(self):
    self.con=mysql.connector.connect(
      host="localhost",
      username="root",
      password="root",
      database="batch1342"
    )

    cur = self.con.cursor()
    cid = int(input("Enter customer id: "))
    product = input("Enter product: ")
    cur.execute("INSERT INTO customer (cus_id, product) VALUES (%s, %s)",(cid, product))
    self.con.commit()
    print("Data inserted successfully!")
 '''def updatedata(self):
   cur=self.con.cursor()
   cid=int(input("enter cid:"))
   product=input("enter new product:") 
   cur.execute("update customer set product=%s where cus_id=%s",(product,cid))
   self.con.commit()
   print("data update successfully")  '''


cus=customer_info()
cus.insertdata()   
#cus.updatedata() 


 