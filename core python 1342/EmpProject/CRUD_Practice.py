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
cus=customer_info()
cus.insertdata()    