#search in roatated sorted array


nums=[1,3,4,5,6,8,9,10,11,13,14,15,17,18,20]
target=3
k=3 # reverse /rotated the array in k places

def reverse(nums,strt,end): #using reverse an array 
    
    while(strt<end):
        nums[strt],nums[end]=nums[end],nums[strt]
        strt+=1
        end-=1

n=len(nums)
reverse(nums,n-k,n-1) #reverse last k elements
reverse(nums,0,n-k-1) #reverse remaining element


def searched_element(nums,target):
    n=len(nums)

    low=0
    high=n-1
    idx=-1
    while(low<=high):
        mid=(low+high)//2

        if(nums[mid]==target):

            
            return mid
            
        if nums[mid]<=nums[high]:

            if nums[mid]<=target<=nums[high]:

                low=mid+1
    
            else:
                 high= mid-1

        else:

            if nums[low]<=target<=nums[mid]:
            
                    high=mid-1
            
                            #time complexity=O(logn) Space comp=O(1)
            else:
                    low=mid+1

    return idx
reverse(nums,n-k,n-1) #reverse last k elements
reverse(nums,0,n-k-1) #reverse remaining element
reverse(nums,0,n-1) #reverse whole array


print(nums)

print(searched_element(nums,target))


####### using class : solution 
class Solution:

  def reverse(self, nums: list[int], start: int, end: int) -> None:
    """Helper method to reverse elements in-place from index start to end."""
    while start < end:
      nums[start], nums[end] = nums[end], nums[start]
      start += 1
      end -= 1

  def rotate_array(self, nums: list[int], k: int) -> None:
    """Right-rotates the array by k places in-place."""
    n = len(nums)
    k = k % n  # Edge case: k larger than array length

    self.reverse(nums, 0, n - 1)
    self.reverse(nums, 0, k - 1)
    self.reverse(nums, k, n - 1)

  def search_rotated(self, nums: list[int], target: int) -> int:
    """Searches for target in a rotated sorted array in O(log N) time."""
    low, high = 0, len(nums) - 1

    while low <= high:
      mid = (low + high) // 2

      if nums[mid] == target:
        return mid

      # Check if right half is sorted
      if nums[mid] <= nums[high]:
        if nums[mid] < target <= nums[high]:
          low = mid + 1  # Target lies in sorted right half
        else:
          high = mid - 1  # Target lies in left half

      # Otherwise, left half must be sorted
      else:
        if nums[low] <= target < nums[mid]:
          high = mid - 1  # Target lies in sorted left half
        else:
          low = mid + 1  # Target lies in right half

    return -1


# --- Test Execution ---
nums = [1, 3, 4, 5, 6, 8, 9, 10, 11, 13, 14, 15, 17, 18, 20]
target = 3
k = 3

sol = Solution()

# 1. Rotate the array
sol.rotate_array(nums, k)
print("Rotated Array:", nums)

# 2. Search for the target
result_idx = sol.search_rotated(nums, target)
print(f"Target {target} found at index: {result_idx}")