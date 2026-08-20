#find minimum in rotated sorted array

nums=[4,5,6,7,8,9,-6,1,2]

def find_minimum(nums):
    n=len(nums)

    mini=float("inf")

    low=0
    high=n-1
    while(low<=high):

        mid=(low+high)//2


        
        if nums[mid]<=nums[high]:
                mini=min(mini,nums[mid])

                high=mid-1
        else:
                mini=min(mini,nums[low])
                low=mid+1
        
    return mini  

print("minimum element in this sorted array is-", find_minimum(nums))       


#time complexity=O(logn n) / space complexity=> O(1)

find_minimum(nums) 



