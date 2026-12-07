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