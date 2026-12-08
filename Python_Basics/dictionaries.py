thisdict={
    "brand":"Ford",
    "model":"Mustang",
    "year":1960
}
print(thisdict)

#dict items
print(thisdict["brand"])
print(len(thisdict))

#access
x=thisdict.get("year")
print(x)

y=thisdict.keys()
print(y)

thisdict["year"]=1988
print(thisdict) 

print(thisdict.values())
print(thisdict.items())

#update
thisdict.update({"brand":"Mercedes"})
thisdict.update({"model":"AMG"})
print(thisdict)

#add items
thisdict["color"]="Red"
print(thisdict)

#remove
thisdict.pop("color")
print(thisdict)

for x in thisdict:
    print(x)

for x, y in thisdict.items():
    print(x,y)

#copy dict
my_dict=thisdict.copy()
print(my_dict)

#nested
child1 = {
  "name" : "Devansh",
  "year" : 2004
}
child2 = {
  "name" : "Saransh",
  "year" : 2007
}
child3 = {
  "name" : "Priyansh",
  "year" : 2011
}

myfamily = {
  "child1" : child1,
  "child2" : child2,
  "child3" : child3
}

print(myfamily["child2"]["name"])