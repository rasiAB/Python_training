def my_func():
    print("Hi , my name is Rasika")

my_func()

#argument
def thisfunc(fname):
    print(fname + " Refsnes")

thisfunc('rasika')
thisfunc('karan')

#parameter
def my_function(name): # name is a parameter
  print("Good to see you", name)

my_function("Priyank") # "Priyank" is an argument,

#*args-> If you do not know how many arguments will be passed into your function, add a * before the parameter name

def fun(*kids):
   print("The oldest child is",kids[3])

fun("Emil", "Tobias", "Linus", "Rasika")

#add
def add(*nums):
   sum=0
   for num in nums:
      sum+=num
   return sum

print(add(1,3,3,3,4))

#lambda
x = lambda a : a + 10
print(x(90))

y=lambda p,q:p*q
print(y(8,9))

def my(n):
  return lambda a : a * n

mytripler = my(3)

print(mytripler(11))

numbers = [1, 2, 3, 4, 5]
square=list(map(lambda i:i**2,numbers))
print(square)


def thisfunction(a):
   if a%2==0:
      print("Even")
   else:
      print("Odd")
thisfunction(5)

#positional
def student1(name, age):
    print(name, age)

student1("Rasika", 22)

#keyword argument
def student2(name, age):
    print(name, age)

student2(age=23, name="Rasika")

#default
def greet(name="User"):
    print("Hello", name)

greet()
greet("Rasika")