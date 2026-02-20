nums=[1,0,-1,0,-2,2,5,9]
target=0

def match_Bruteforce(nums,target):
    n=len(nums)
    if n<4:
        return nums
    hash_list=[]          

    for i in range(0,n):
        
        for j in range(i+1,n):
            
            for k in range(j+1,n):
                
                for l in range(k+1,n):
                    total=nums[i]+nums[j]+nums[k]+nums[l]
                    if total==target:
                        temp=[nums[i],nums[j],nums[k],nums[l]]
                        temp.sort()
                        hash_list.append(tuple(temp))

    return hash_list  #it shows all the expected lists #timecomp=N^4


def match_optimized(nums,target):
    n=len(nums)
    if n<4:
        return nums
    my_set=set()

    for i in range(0,n):
        
        for j in range(i+1,n):
            hash_set=set()   
            for k in range(j+1,n):
               
                fourth=target-(nums[i]+nums[j]+nums[k])

                if fourth in hash_set:
                    temp=[nums[i],nums[j],nums[k],fourth]
                    temp.sort()
                    my_set.add(tuple(temp)) 
                    
                hash_set.add(nums[k])
    result=[]
    for ans in my_set:
        result.append(list(ans))  #timecomp-O(n^3)
    return result 
'''
def match_optimal(nums,target):
    n=len(nums)
    if n<4:
        return nums
    my_set=set()
    
    for i in range(0,n):
        
        for j in range(i+1,n):
            hash_set=[]    
            for k in range(j+1,n):
               
                fourth=target-(nums[i]+nums[j]+nums[k])

                if fourth in nums:
                    temp=[nums[i],nums[j],nums[k],fourth]
                    temp.sort()
                    hash_set.append(temp) 
                if nums[k] not in my_set:    
                    my_set.add(nums[k])
    return hash_set
            
 '''           
def match_optimal(nums,target):
    nums.sort()
    n=len(nums)
    
    

















lst=[1,1,1,1,2,2,4,4,3,3,5,6,5,5,6]
result=match_optimized(lst,target)
print("the 4sum is:",result)