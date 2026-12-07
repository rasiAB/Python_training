my_tuple=("Rasika","Tanu","Harish","Rish","Anya","Nish","Nitin")
print(my_tuple)

print(len(my_tuple))
print(my_tuple[2])
print(my_tuple[2:6])

#update
y=list(my_tuple)
y.append("Henry")
my_tuple=tuple(y)
print(my_tuple)

#unpack tuples
(green , blue , pink , yellow,red,teal,black,brown)=my_tuple
print(green)
print(blue)
print(pink)
print(yellow)
print(red)
print(teal)
print(black)
print(brown)

