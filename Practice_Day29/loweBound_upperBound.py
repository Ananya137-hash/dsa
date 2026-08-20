# Lower and Upper Bound in Python

nums=[1,1,1,2,2,3,3,5,6,6,7,7,7,7,9,12,12,14]
target=20

def lower_bound(nums,target):
    n=len(nums)
    print("the leangth of list:",n)
    lowr_idx=n # by default value is n (length of list)
    low=0
    high=n-1
    while(low<=high):

        mid=(low+high)//2

        if nums[mid]>=target:
            lowr_idx=mid
            high=mid-1
        else:
            
            low=mid+1
    return lowr_idx



print("lowe_bound is :",lower_bound(nums,target))


# lower bound tells from which position the element is started , 
# upper bound tells , from which position the elements stops

def upper_bound(nums,target):
    n=len(nums)
    uppr_idx=n # by default value is n (length of list)
    low=0
    high=n-1
    while(low<=high):

        mid=(low+high)//2

        if target<nums[mid]:
            uppr_idx=mid
            high=mid-1
        else:
            low=mid+1

    return uppr_idx

print("upper bound is: ",upper_bound(nums,target))


#time complexity is = (log2 N) 
#space comp=O(1)