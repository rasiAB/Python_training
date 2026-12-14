class Car:
    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")

car1=Car()#car 1 is object of class Car
car1.start()
car1.stop()

###1
class Employee:
    def display(self):
        print("Employee details")

e1=Employee()
e1.display() 

class Mobile:
    def __init__(self,brand):
        self.brand=brand

m1=Mobile("apple")
m2=Mobile("Oppo")
print(m1.brand)
print(m2.brand)

class BankAccount:
    def __init__(self,name,account_number,balance):
        self.name=name
        self.account_number=account_number
        self.balance=balance

    def display(self):
        print("account holder name",self.name)
        print("account number",self.account_number)
        print("account balance",self.balance)

b1=BankAccount("Rasika",6565,7575575765)
b1.display()

####
class Calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b

    def add(self):
        return self.a+self.b
    def subtract(self):
        return self.a-self.b 

c1=Calculator(87768,7767)
print(c1.add())
print(c1.subtract())

##################
class Emp:

    company = "InTimeTec"  # Class attribute

    def __init__(self, name, salary):
        self.name = name       # Instance attribute
        self.salary = salary   # Instance attribute

emp1 = Emp("Rasika", 50000)
emp2 = Emp("Priya", 60000)

print(emp1.company)
print(emp2.company)

print(emp1.name)
print(emp2.name)

#