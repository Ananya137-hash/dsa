
def is_armstrong(num):
        sum=0
        temp=num
        #print(type(str(num)))
        count=len(str(num)) #counting the number of digits
        while(temp>0):
            dig=(temp%10)**count #raising each digit to the power of count
            sum=sum+dig
            temp=temp//10
        if num == sum : return True 
        else : return False 
num=int(input("Enter a number: "))
print(is_armstrong(num))