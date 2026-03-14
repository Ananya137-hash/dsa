def Nsum(sum,i,n):
              
            if i>n:
                print(sum)
                return 
            
            Nsum(sum+i,i+1,n)
            


def func(N):
        if N==1:
            return 1
        
        return N+func(N-1)
# find  a factorual .
def functionalRecursion(n):
       if n==0 or n==1 :
              return 1
       
       return( n* functionalRecursion(n-1))


#array reverse 
 
def reverse(num,left,right):
       n=len(num)-1
       if left>right:
              print(num)
              return
       if right>n:
              right=n
       num[left],num[right]=num[right],num[left]
       reverse(num,left+1,right-1)

num=[5,7,3,2,6,1,5,9,1,3]

reverse(num,0,10)


print(functionalRecursion(5))

print(func(4))

Nsum(0,1,10)
              



              








