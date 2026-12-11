import mysql.connector

con=mysql.connector.connect(
    host="localhost",
    username="root",
    password="root",
    database="batch1342"
)

cor=con.cursor()
query = """CREATE TABLE student (id INT,name VARCHAR(50),age INT,city VARCHAR(50))"""
query = """INSERT INTO student VALUES (1, 'Rahul', 23, 'nashik')"""
cor.execute(query)
con.commit()
print("Data inserted successfully")



'''if con.is_connected():
    print("db connected...")
else:
    print("db not connected...")'''