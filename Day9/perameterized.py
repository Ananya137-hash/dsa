def parameterized_greet(name, count):
    if count == 0:
        return
    print(f"Hello {name}!")
    parameterized_greet(name, count - 1) # Recursive call with decremented count(parameterized)

#name="Ananya"
# count=5
parameterized_greet("ananya" , 4)


#print 1 to n using recursion
def func1(n,i):
    if(i>n):
        return
    print(i)
    func1(n,i+1) # Recursive call with incremented i
    #print(i) #use this after function call , its tail recursion , and it prints N to 1 
func1(9,1)    
    

# print n to 1 using head recursion
def func2(n):

    if (n==0): # Base case
        return
    print(n)
    func2(n-1) # Recursive call with incremented i
print('printing n to 1 using head recursion :')
func2(9)
    
    
# 1-N using tail - Recursion 
def func3(n):
    if(n==0):
        return  
    
    func3(n-1)
    print(n)

print('printing 1 to 9 using tail recursion :')
func3(9)

