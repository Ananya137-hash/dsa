#count occurances of a number/char in a array

#list of sorted intergers

nums=[1,2,3,3,3,3,3,5,6,8,9,9,10]

target=3

def first_last_occurences(nums,target):

    n=len(nums)
    first=-1
    last=n
    low=0
    high=n-1

    # if we do (upper bound - lower bound) , so the occurences  will come 

    while(low<=high):
    
            mid=(low+high)//2
    
            if nums[mid]>=target:
                first=mid
                high=mid-1
    
            else:
                low=mid+1
    low=0
    high=n-1
    while(low<=high):
            mid=(low+high)//2
            
            if nums[mid]>target:
                        last=mid
                        high=mid-1
            
            else:
                        low=mid+1
    return (last-first)

print("total occurances is-",first_last_occurences(nums,target))