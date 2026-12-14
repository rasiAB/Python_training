#classes
class MyClass:
    x=5
    
p1=MyClass()#object
p2=MyClass()
p3=MyClass()
print(p1.x)
print(p2.x)
print(p3.x)


#the __init__() method is used to assign values to object properties, or to perform operations that are necessary when the object is being created.
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
p=Person("Rasika",22)
print(p.name)
print(p.age)

#without init
class Person1:
    pass

per1=Person1()
per1.name="Priyansh"
per1.hobby="Dancing"
print(per1.name)
print(per1.hobby)

class Human:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def greet(self):
        print("Hello my name is",self.name,"and my age is" ,self.age)

person1=Human("Queen",22)
person1.greet()

#class properties vs obj properties
class P:
    animal="Cat"#class property

    def __init__(self,name,age):
        self.name=name #instance property
        self.age=age

pers1=P("Sitisha",22)
pers2=P("Kavya",30)

print(pers1.name)
print(pers2.name)

print(pers1.animal)

#class methods -> functions that belong to a class. They define the behavior of objects created from the class.
class Person2:
    def __init__(self,name):
        self.name=name

    def morning(self):
        print("hii , my name is ",self.name)

thisperson=Person2("Queen Rasika")
thisperson.morning()

#method with parameters
class Calculator:
    def add(self,x,y):
        return x+y

    def divide(self,x,y):
        return x/y

calc=Calculator()
print(calc.add(10,20))
print(calc.divide(20,10))
