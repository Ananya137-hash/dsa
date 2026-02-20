def largest_elem(nums):
        #larg_ele=nums[0]
        larg_ele=float("-inf") # take the smallest value -infinite
        #print(larg_ele)

        for i in range(0,len(nums)-1):
            larg_ele=max(larg_ele,nums[i])  #using max() & min() is as simple use of If-else , instead of that 
        return larg_ele



                      

nums1=[55,32,97,78,3,49,99,0]
nums2=[-678,-80,-890,-67,-456,-43,-1,-468.29,0.89]
print("Largest element of the array :",largest_elem(nums2))