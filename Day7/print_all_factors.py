# Brute force approach

def all_factors(num):
        factors=[] #list to store all factors,taking extra space
        for i in range(1,num//2+1):
            if(num%i==0):
                factors.append(i)
                i+=1
        factors.append(num) #including the number itself as a factor
        return factors

#optimal solution

def all_factors_optimized(num):
        factors=[]
        for i in range(1,int(num**0.5)+1): #looping till square root of num
            if(num%i==0):
                factors.append(i)
                if i != num//i: #checking for perfect squares
                    factors.append(num//i)
        factors.sort()
        return factors

num=int(input("Enter a number: "))
print(all_factors(num)) #TC- O(n)
print(all_factors_optimized(num)) #TC- O(sqrt(n))