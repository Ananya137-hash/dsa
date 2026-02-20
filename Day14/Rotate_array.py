#rotate an array by 1 place
nums=[5,-2,3,9,0,6,10,7]
def rotate_array(nums):
              #using loop ,but canbe using slicing method
    n=len(nums)
    temp=nums[n-1]
    for i in range(n-2,-1,-1):
        nums[i+1]=nums[i]
    
    nums[0]=temp

    return nums
#rotate array by K place #brute force
def rotate_K(nums,k):
    n=len(nums)      #time comp-o(r*n) , space comp-o(1)
    rotations=k%n
    for _ in range(0,rotations):
        end=nums.pop() #pop the last element
        nums.insert(0,end) #insert the last element at 0th index
 
    
#optimized approach (using slicing)
def optimized_rotate(nums,rotations): #time comp- O(n)
    n=len(nums)
    rotations=n%rotations

    nums[:]=nums[n-rotations:] + nums[:n-rotations]

#optimal solution  
def reverse(nums,strt,end): #using reverse an array 
    
    while(strt<end):
        nums[strt],nums[end]=nums[end],nums[strt]
        strt+=1
        end-=1
k=5
n=len(nums)
reverse(nums,n-k,n-1) #reverse last k elements
reverse(nums,0,n-k-1) #reverse remaining element 
reverse(nums,0,n-1) #reverse whole array

print(nums)












print("original array is:",nums)
k=3
print("k place rotate array is(brute force):",rotate_K(nums,k),nums) #time complexity- O(n-1)~ O(n)
#space compl=O(1) cause not using any extra spaces
print("k place rotate array is(optimized):",optimized_rotate(nums,k),nums)







#print("k place rotate array is(optimal):",reverse(nums,n-k,n-1),nums)