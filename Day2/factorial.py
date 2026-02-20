num=int(input("Enter a number: "))

ans=1
while num>0:
    ans*=num
    num-=1 # Decrement the number 'num--'
print("The factorial is:",ans)

#take user input between 1 and 10

while True: # Infinite loop
    num = int(input("Enter a number between 1 and 10: "))
    if 1 <= num <= 10:
        print('thanks')      
        break
    print("Invalid input. Please try again.")
