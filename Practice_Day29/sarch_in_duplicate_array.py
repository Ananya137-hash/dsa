#search in rotated sorted array (with duplicates)

nums1=[7,7,7,7,7,7,7,1,2,3,4,5,7,7] # its a rotated array
nums=[1,3,4,5,6,8,9,10,11,13,14,15,17,18,20]
target=3


def searching(nums,target):
        n=len(nums)
    
        low=0
        high=n-1
        idx=False
        while(low<=high):
            mid=(low+high)//2
    
            if(nums[mid]==target):
    
                idx=True
                return idx
            if nums[mid]==nums[low]==nums[high]:
                 high-=1
                 low+=1
                 continue
            if nums[mid]<=nums[high]:
    
                if nums[mid]<=target<=nums[high]:
    
                    low=mid+1
    
                    
                else:
                     high= mid-1
    
            else:
    
                if nums[low]<=target<=nums[mid]:
                
                        high=mid-1
                
                                #time complexity=O(log2 n) Space comp=O(1)
                else:
                        low=mid+1
    
        return idx
print("the searching num is in rotated sorted array (with duplicates):", searching(nums,target))
