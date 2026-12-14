# r->read , a-> append(opens file for appending , craetes file if not exists)
#w ->write , x->create teh specified file

f=open("demo.txt")
print(f.read())

file = open("C:/Users/rasika.a.borade/Downloads/pipeline.txt")
print(file.read())

#with -> when we use with we dont have to care for closing the file

with open("C:/Users/rasika.a.borade/Downloads/pipeline.txt") as i:
    print(i.read(200))

with open("C:/Users/rasika.a.borade/Downloads/pipeline.txt") as j:
    print(j.readline())

with open("demofile.txt", "a") as f:
  f.write("Now the file has more content!")

#open and read the file after the appending:
with open("demofile.txt") as f:
  print(f.read())

import os
if os.path.exists("demofile.txt"):
   os.remove("demofile.txt")