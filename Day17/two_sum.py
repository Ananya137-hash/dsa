#two sum problem 
nums=[5,6,1,2,4,15,9,3]
target=13
#only use elements at ones

#only one solution exist 

def two_sum(nums,trgt):
    n=len(nums) 
    i=0
    j=n
    result_map={} #using hash map-dictionary for store
    for i in range(0,n):
        remaining=target-nums[i]
        if remaining in result_map: #checking the remaining element is exist in dict with the idex of their list as the key-value 
            return [result_map[remaining],i] 
        
        result_map[nums[i]]=i #if not exist , we add that in dict with their idex 'i' as the 

    
            

            














print(f" {target} is sum of :",two_sum(nums,target))