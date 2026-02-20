def sort(nums):
    n=len(nums)
    for i in range(0,n):
        
        min_index=i
        for j in range(i+1,n):
            if (nums[j]<nums[min_index]): # it checks if j is less then minimum index 
                min_index=j # if yes, so min idex store the j
            else:
                pass
            
        #swap between two
        nums[i],nums[min_index]=nums[min_index],nums[i] # after that for loop iteration ,swap between i & min indx

       

    #return nums
            
            
            
    
    
               
              
nums=[5,3,8,6,7,2,1,4]
sort(nums)
print("Sorted array is:", nums)  #O(n^2) 