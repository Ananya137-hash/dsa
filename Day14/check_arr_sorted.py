#check if the array was sorted or not

nums1=[3,5,6,8,9,10,23]
nums2=[1,2,3,5,3,7,8,19,23]
def is_sorted(nums):
            sort=True
            for i in range(0,len(nums)-1):
                    if(nums[i]>nums[i+1]):
                        sort=False
                    
                        break
            return sort


                      
print("the arr is sorted:",is_sorted(nums1))#TM C-O(n) ,SC-O(1)




















