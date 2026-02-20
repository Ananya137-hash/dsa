
#"head - Recursion "
def greet():
    global count # Declare count as a global variable
    if count==4:
        return 0
    print("hello!!  ")
    count+=1
    greet()
    
#"Tail - Recursion" - it also known as Back tracking
def tail_greet():
    global count
    if count ==4:
        return 0
    count+=1
    tail_greet()
    print("hello ananya")
    
    
count=0
tail_greet()
greet()