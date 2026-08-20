## Ceil the Floor
# ceil = smallest no of array >=target
# floor= largest no in array<=target

nums=[3,4,4,4,8,9,9,10,12,12,14,15]
target=13
def ceil_floor(nums,target):

    n=len(nums)
    ceil=-1
    floor=-1
    low=0
    high=n-1

    while(low<=high):

        mid=(low+high)//2

        if(nums[mid]== target):
            ceil=nums[mid]
            floor=nums[mid]
            return floor,ceil
        elif(nums[mid]>target):
            ceil=nums[mid]
            high=mid-1
        else:
            floor=nums[mid]
            low=mid+1
    return floor,ceil
print("Ceil and Floor is :",ceil_floor(nums,target))