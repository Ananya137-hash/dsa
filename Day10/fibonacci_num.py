#find fibonacci number in a given range 
#fibonacci num of n= (n-1)+(n-2) 
class Solution:
    def is_fibonacci(self,num): 
        if(num==2 or num==1):
            return 1

        return self.is_fibonacci(num-1) + self.is_fibonacci(num-2)

    def fib(self,n:int):
        
        ans= self.is_fibonacci(n)
        print("fibonacci number is:", ans)
        return ans

Solution().fib(9)