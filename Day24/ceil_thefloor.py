#ceil the floor , ceil= smallest nu in array >=target 
#floor=largest num in tghe array<=target

nums=[3,4,4,4,8,9,9,10,12,12,14,15]
targt=2

def find(nums,target):
    low=0
    high=(len(nums))-1
    
    floor=-1
    ceil=-1

    while(low<=high):
        mid=(low+high)//2
        
        if(nums[mid]<target):
            floor=nums[mid]
            low=mid+1
        elif(nums[mid]>target):
            ceil=nums[mid]
            high=mid-1
        elif(nums[mid]==target):
            floor=nums[mid]
            ceil=nums[mid]
            return [floor,ceil]
    return [floor,ceil]


print('floor and ceilling is-',find(nums,targt))

# time comp= O(log2 N) (log base 2)
# space comp=O(1)



