#variables
x,y,x="Rasika","Pratik","Aditya"
print(y)

a=b=c="Shitiksha"
print(a)
print(b)
print(c)

vegetable=["baigan","chilli","onion","potato"]
p,q,r,s=vegetable
print(s)

r="Rasika"
l="is"
m="great"
print(r,l,m)
#or
print(r + l + m )

#global variables
myvar='great'

def myfunc():
    print("Rasika is "+myvar)
myfunc()

#example
thisvar='Super'

def thisfunc():
    thisvar='Ahha'
    print('Paneer bhurji is '+thisvar)

thisfunc()
print("Paneer bhurji is " + thisvar)

#type conversion
num1=1
num2=5.666
num3=3j

a1=float(num1)
b1=int(num2)
c1=complex(num1)

print(a1)
print(b1)
print(c1)

print(type(a1))
print(type(b1))
print(type(c1))

#random
import random
print(random.randrange(1,15))

j=int('8')
print(j)
