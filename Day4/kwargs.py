#kwargs is a keyworded variable length argument 
# how to handel key-value pairs in kwargs
def print_kwargs(**kwargs): #this collects all keyword arguments into a dictionary

    for key, value in kwargs.items(): #<-- This will iterate over the key-value pairs in the kwargs dictionary
        print(f"{key}: {value}") #<-- This will print each key-value pair in the format "key: value"

    
print_kwargs(name="Ananya",age=20,city="Bangalore") #function call with multiple key-value pairs as arguments
print_kwargs(name="jhon",age=25,city="Bangalore") #function call within print statement to show that function returns None by default if no return statement is provided
