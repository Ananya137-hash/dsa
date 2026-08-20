# search an iserted position
# -- All elements are unique
#-- Array is sorted 
nums=[1,3,4,5,8,9,14,15,19,20,21]
target=int(input("enter targeted value:"))

def  search_idx(nums,target):
    n=len(nums)
    low=0
    high=n-1
    idx=n
    while(low<=high):
        mid=(low+high)//2

        if nums[mid]==target:
            return mid
        if nums[mid]>target:
            idx=mid
            high=mid-1
        else:
            low=mid+1
    return idx

print("The element will insertes in :",search_idx(nums,target))

#time complexity=O(log2 N)
#space comp=1