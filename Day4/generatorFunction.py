#generator func - which is generate values
#Qs- write a generator function that yields even numbers up to a specified limit

def even_numb(limit):
    for i in range(2,limit+1,2):
        #print(i) #or we can use "return i"
        
        yield i #yield is used to produce a series of values over time, pausing after each one until the next value is requested.
        
#Example of using the generator function
#for num in even_numb(20): # This will print all even numbers up to 20 by yielding from the generator
     #print(num)


print("Even numbers up to given limit :" )       
even_numb(20)

              
              