#age group catgorization 

def age_group(age):
    for i in age:
        print(i, " is ", end="")
        if i <10:
            print(i," a child")
        elif 10<=i<20:
            print(i," a teenager")
        elif 20<=i<60:
            print(i," an adult")
        else:
            print(i," a senior citizen")
                                         
age=[]              
for i in range(5):
              n=int(input("Enter your age: "))
              age.append(n)
print(age)
age_group(age)



