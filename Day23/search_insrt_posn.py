nums=[1,3,4,5,8,9,14,15,19,20,21]
target=30


def search(nums,target):
    n=len(nums)
    low=0
    high=n-1
    insrt=0


    while(low<=high):
        mid=(low+high)//2
        
        if (nums[mid]>=target):
              insrt=mid
              high=mid-1
        else:
             
             low=mid+1
             
    return insrt



# time comp= O(log2 N) (log base 2)
# space comp=O(1)

rslt=search(nums,target)
print("target value will insert in ",rslt," position")