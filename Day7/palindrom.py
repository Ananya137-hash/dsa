#check a number is palindrom or not

def is_palindrome(num):
        rev=0
        temp=num
        while(temp>0):
            dig=temp%10
            rev=rev*10+dig
            temp=temp//10
            
        if num == rev : 
            return True
        else : 
            return False
        
num=input("Enter a number: ")
num=int(num)
#convert any input into integer

print(is_palindrome(num))