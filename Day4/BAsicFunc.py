#BAsics Function syntax
 
 
 #Qs- calculate and return the square of a number 
def square(num):
    return num**2


num=int(input("Enter a number:"))
result=square(num)
print("the square of",num,"is:",result)  #function returns None by default if no return statement is provided

#Qs-  create a function that returns both the area and circumference of a circle given its radius.
import math 
def circle(radius):
    area=math.pi*radius**2
    circumference=2*math.pi*radius
    return area,circumference

radius=4
area,circumference=circle(radius)
print("For a circle with radius",radius,"the area is:",area,"and the circumference is:",circumference)



