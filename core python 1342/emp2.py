class employee():
    def emp_details(self):
        self.name="anuja"
        self.age=22
        self.salary=50000
        self.department="data analytics"

    def display(self):
        print("employeename-->",self.name)
        print("age-->",self.age)
        print("salary-->",self.salary)
        print("department-->",self.department)

    def bonus(self):
        b=self.salary*10/100
        print("bonus-->",b)

'''emp=employee()
emp.emp_details()
emp.display()
emp.bonus()'''        

           