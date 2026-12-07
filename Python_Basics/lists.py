my_list=["kiran","henry","steve","raju","hiranakaran","prathekshesh"]
print(my_list)
print(my_list[0])
print(my_list[-1])
print(my_list[:4])
print(len(my_list))
print(my_list[1:5])
print(type(my_list))

#change of list
my_list[3]="Kyankanshish"
print(my_list)

my_list[1:4]=["syomresh","Panidhen","Rajesh"]
print(my_list)

#insert
my_list.insert(2,"Lamada")
print(my_list)

#append
my_list.append("Harishesh")
print(my_list)

#extend -> to append from another list to current list
new_list=["Karan","Shirish","Jadhav"]
my_list.extend(new_list)
print(my_list)

#remove list
my_list.remove("Lamada")
print(my_list)

#pop -> removes specified index
my_list.pop(2)
print(my_list)

# [print(x) for x in my_list]

#without comprehension
# new_new_list=[]
# for x in my_list:
#     if "k" in x:
#         new_new_list.append(x)
# print(new_new_list)

#comprehension
new_new_list=[x for x in my_list if "h" in x]
print(new_new_list)

#join list
very_new_list=["Pratham","soham","roham"]
print(my_list+very_new_list)