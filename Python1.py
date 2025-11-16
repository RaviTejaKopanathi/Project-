'''"""Below is the code for taking input from user"""
a=int(input("Please enter the value"))
"""Below code will describe to take list from user"""
b=input("Please enter the values by space")
c=b.split(" ")
print(c)
"""Below code will describe taking list from user but only integers"""
e=input("Please enter values")
f=[]
for i in e.split(" "):
    f.append(int(i))
print(f)'''
'''"""Adding concept of characters"""
name=input("Please enter the name")
print(name)
print(name.capitalize())
print(name.upper())
print(name.lower())
print(name.title())
print(len(name))
print(name.count('r'))
print(name.find('r'))
print(name.replace('ravi','teja'))'''
#List functions
#Accepting input from user
lst1=input("Please enter the list of values with the help of spaces in between")
lst1=lst1.split(" ")
print(lst1)
var1=lst1.pop()
print(var1)
lst1.append(var1)
print(lst1)
lst1.remove("ravi")
print(lst1)

