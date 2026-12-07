#student management system
class student:
    def __init__(self,id,name,age,marks):
        self.id=id
        self.name=name
        self.age=age
        self.marks=marks
students=[]

def add_student():
        id=input("enter id:")
        name=input("enter name:")
        age=input("enter age:") 
        marks=int(input("enter marks:"))

        new_student=student(id,name,age,marks)

        students.append(new_student)
        print("student added")

def display_student():
        for i in students:
            print (f"id:{i.id},name:{i.name},age:{i.age},marks:{i.marks}")
add_student()
display_student()  

#bank management  system
class Account:
      def __init__(self,account_no,name,balance):
            self.account_no=account_no
            self.name=name
            self.balance=balance
            self.history=[]
      def deposite(self,amount):
            self.balance+=amount
            self.history.append(("deposite",amount))
            print(f"deposited amoount{amount} new balance{self.balance}")
      def  withdraw(self,amount):
            if amount>self.balance:
              print("insufficient balance")  
            else:
                 self.balance-=amount
                 self.history.append("withdraw",amount)
                 print(f"withdraw {amount} new balance {self.balance}")

                  
                        

            