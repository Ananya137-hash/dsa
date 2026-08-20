#always doing on sorted array 

# search a element in an list

nums=[2,4,6,7,9,11,18,19]
target=int(input("enter targeted value:"))

# iterative approach 
def binary_search(nums,target):

    n=len(nums)

    low=0
    high=n-1

    while(low<=high):

        mid=(low+high)//2  #calculating mid value 

        if nums[mid]==target: 

            return mid
        elif target>nums[mid]:

            low=mid+1
        else:
            high=mid-1

    return -1
#time complexity=O(log n) base 2 and space complexity=O(1) for iterative approach and O(log n) for recursive approach

print(f"The {target} element in : ",binary_search(nums,target)," th position.")


# recursive approach 
def recursive_binary_search(nums,target,low,high):

    mid=(low+high)//2

    if low>high:
        return -1

    if nums[mid]==target:

        return mid
    if nums[mid]>target:
        return recursive_binary_search(nums,target,low,mid-1)
    else:
        return recursive_binary_search(nums,target,mid+1,high)

    #time complexity=O(log n) base 2 and space complexity=O(1) for iterative approach and O(log n) for recursive approach

low=0
high=len(nums)-1
print(  f"The {target} element in : ",recursive_binary_search(nums,target,low,high)," th position.")


    



