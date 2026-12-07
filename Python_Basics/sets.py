#create
thisset={"Rasika","Tanu","Harish","Rish","Anya","Nish","Nitin","Nitin"}
print(thisset)
print(len(thisset))

my_set=set(("Sakshi","Kanchan","Siddhi"))
print(my_set)

#access
print("Tanu" not in thisset)

#add
thisset.add("Kalidas")
print(thisset)

#add sets
thisset.update(my_set)
print(thisset)

#remove
my_set.remove("Sakshi")
print(my_set)

my_set.clear()
print(my_set)

#join sts
set1={"prathesh","Kamyansh","Sarvenshen"}
set2={"Piyarika","Janidhwesha","prathesh"}
set3=set1.union(set2)
print(set3)

set4=set1 | set2
print(set4)

#union
x={"a","b","c"}
y=(1,2,3)
z=x.union(y)
print(z)

#update
set1.update(set2)
print(set1)

#intersection
intersec=set1.intersection(set2)
print(intersec)

#difference -> will contain only the items from the first set that are not present in the other set
new_set=set1.difference(set2)
print(new_set)

#frozenset
a=frozenset({"Piya","Siya","Jiya"})
print(a)
print(type(a))