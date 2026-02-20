
#take pivot to their correct position
def partition(nums,low,high):
    pivot=nums[low]
    i=low
    j=high
    while i<j:
        while nums[i]<=pivot and i<=high-1:  #check the nums[i] is less then of pivot,if yes then it will stop
            i+=1
        while nums[j]>pivot and j>=low+1: #check the nums[j] is greater then the pivot,if yes then it will stop
            j-=1   
        if i<j: #check if the idex i is less then index j
            nums[i],nums[j]=nums[j],nums[i] #if yes then swap between two 

    nums[low],nums[j]=nums[j],nums[low]
    return j


def quick_sort(nums,low,high):
    if low<high:
      fixed_pivot_indx=partition(nums,low,high)
      quick_sort(nums,low,fixed_pivot_indx-1)
      quick_sort(nums,fixed_pivot_indx+1,high)
    
    return nums


    
nums=[3,1,2,4,1,5,2,6,4,890,56,346,98,24,900,89.98]
n=len(nums)
sort_arr=quick_sort(nums,0,len(nums)-1)
print("Sorted array is:", sort_arr)  #time complexity- O(NlogN)  [in best case ]
#space complexity-O(1)
#worst case TM-  O(n*2)