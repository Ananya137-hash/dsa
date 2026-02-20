#perameterized & functional Recursion 
#sum of 1 to N

# by creating a flow,functional recurion 
def head_recursive_sum(n):
    if n==0:
        return 0
    
    return n + head_recursive_sum(n-1) # Recursive call with decremented n (its creating a flow)

print(head_recursive_sum(10))  

#peramiterized way 

def func(sum,i,n):
    if i>n:
        print("sum of 1 to 10 is:", sum)
        return 
        
    
    return func(sum+i,i+1,n) # o(n)
func(0,1,4)


#factorial of a number 
def factorial(n):
    if n==1 or n==0:
        return 1

    return n* factorial(n-1)  ##o(n)

print('factorial(5):', factorial(5))