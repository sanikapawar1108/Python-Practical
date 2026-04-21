#string1
str="gcekarad"
#length of string
print(len(str))
#string in uppercase
print(str.upper())
#string in lowercase
print(str.lower())
#string indexing,slicing
print(str[0])
print(str[3:7])
print(str[::-1])
#string 2
str1="hello world"
#string concatenation
print(str1+str)
#string replacing
print(str1.replace("world","geck"))
print(str1[-1])

name="Sanika"
mname=input("enter middle name")
lname=input("enter last name")
print(f"my name is {name}{mname}{lname}")