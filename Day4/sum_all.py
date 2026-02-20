def sum_all(*args): #using * for variable length arguments , '*args' collects all positional arguments into a tuple
    print(args) #<-- This will print the tuple of all arguments passed
    
    print(*args) #<-- This will unpack the tuple and print all arguments
    
    print("The sum is:", sum(args)) #<-- This will print the sum of all arguments
    
    for i in args:
        print(i*2)
    return None #function returns None by default if no return statement is provided
                  
    
    
sum_all(1,2,3,4,5) #function call with multiple arguments
print(sum_all(1,2,3,4,5,6,7,8)) #function call within print statement to show that function returns None by default if no return statement is provided

