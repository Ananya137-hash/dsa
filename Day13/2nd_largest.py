def Secnd_lrgst(nums):
          largest=float("-inf")
          s_largest=float("-inf")
          for i in range(0,len(nums)):
                largest=max(largest,nums[i])
                i+=1
          for i in range(0,len(nums)):
            if(nums[i]>s_largest and nums[i]!=largest):
                   s_largest=nums[i]
            i+=1

          return s_largest #TC- o(N) & SC-O(1)

#optimal solution
def optimal(nums):
    largest=float("-inf")
    s_largest=float("-inf")
    for i in range(0,len(nums)):
        if(nums[i]>largest):
            s_largest=largest
            largest=nums[i]
        elif nums[i]>s_largest and nums[i] != largest :
            s_largest =nums[i]
    return s_largest 


nums1=[55,32,97,78,3,49,99,0]
nums2=[-678,-80,-890,-67,-456,-43,-1,-468.29,0.89]
print("Largest element of the array :",optimal(nums1)) 