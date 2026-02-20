#finding missing number in an array 
nums=[9,0,6,4,2,3,5,7,1]

def find_missing(nums): #optimized approach
    n=len(nums)
    #brute force  - time comp O(N^2) ,space comp O(1)
    #for i in range (0,n+1): # N
        #if i not in nums: # N
            #return i

    #Optimal solun

    hash_map={key : 0 for key in range(n+1)} #n+1 means the loop goes up to (n+1)-1 ,O(n)
     
    print (hash_map)

    for num in nums: #it update the frequency
        hash_map[num]=1 #O(n)

    for k,v in hash_map.items():
        if v==0: ##O(n)
            return k 
# so thew time complexity  O(3n) ~ O(n)
#optimal approach 

def optimal(nums):
    sum=0
    n=len(nums)
    

    
    

    for num in nums:
        sum+=num


    return (n*(n+1))/2-sum   #timecomplexity-O(n) ,space o(1)




#print("the missing element",find_missing(nums))
print("the missing element",optimal(nums))