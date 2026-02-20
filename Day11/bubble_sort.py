#bubble sort 
def bubble_sort(nums):
            n=len(nums)
            for i in range(n-2,0,-1):
                is_swap=False

                    

                for j in range(0,i+1):
                        if(nums[j]>nums[j+1]):
                            nums[j],nums[j+1]=nums[j+1],nums[j]
                            is_swap=True
                
                if is_swap==False:
                       print("list is already sorted:")  #best case TM- O(n)
                       break
            return nums
                

#Insertion sort
def Insertion_sort(nums):
       n=len(nums)

       for i in range(1,n):
            key=nums[i] 
            j=i-1
            while(j>=0 and nums[j]>key):
                nums[j+1]=nums[j]
                j-=1
            
            nums[j+1]=key
        
              
nums=[5,3,8,6,7,10,2,1,4]
Insertion_sort(nums)
print("insertion-sorted array is:",nums)
print("Bubble_Sorted array is:",bubble_sort(nums) )  #O(n^2) 