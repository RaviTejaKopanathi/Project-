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
'''lst1=input("Please enter the list of values with the help of spaces in between")
lst1=lst1.split(" ")
print(lst1)
var1=lst1.pop()
print(var1)
lst1.append(var1)
print(lst1)
lst1.remove("ravi")
print(lst1)'''
#Functions Examples
#Calculating the factorial of a number
'''def factorial1(num):
    j=1
    for i in range(1,num+1):
        j=i*j
    print(j)
num=int(input("Please enter the value"))
factorial1(num)'''

#OPPS concept 
#This concept is regarding Oriented Programming language
#In this we are having Class and Objects
class Calculation:
    def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2
    def Adding(self):
        return self.num1+self.num2
    def Multiplying(self):
        return self.num1*self.num2
    def Divide(self):
        return self.num1/self.num2
Cal1=Calculation(2,3)
print(Cal1.Adding())
print(Cal1.Multiplying())
print(Cal1.Divide())






