#Find the first and last occurrence of an element in a sorted array
nums=[3,4,4,4,8,9,9,10,12,12,14,15]
target=12

def first_last_occurrence(nums,target):
    n=len(nums)

    first=-1
    last=n
    low=0
    high=n-1

    while(low<=high):

        mid=(low+high)//2

        if nums[mid]>=target:
            first=mid
            high=mid-1

        else:
            low=mid+1
    low=0
    high=n-1
    while(low<=high):
        mid=(low+high)//2
        
        if nums[mid]>target:
                    last=mid
                    high=mid-1
        
        else:
                    low=mid+1
    return [first,last-1]

print("first & last occurrence is ,", first_last_occurrence(nums,target))


class Solution:

  def find_first(self, nums: list[int], target: int) -> int:
    """Helper method to find the first occurrence using binary search."""
    low, high = 0, len(nums) - 1
    first = -1

    while low <= high:
      mid = (low + high) // 2
      if nums[mid] == target:
        first = mid
        high = mid - 1  # Keep searching on the left side
      elif nums[mid] < target:
        low = mid + 1
      else:
        high = mid - 1

    return first

  def find_last(self, nums: list[int], target: int) -> int:
    """Helper method to find the last occurrence using binary search."""
    low, high = 0, len(nums) - 1
    last = -1

    while low <= high:
      mid = (low + high) // 2
      if nums[mid] == target:
        last = mid
        low = mid + 1  # Keep searching on the right side
      elif nums[mid] < target:
        low = mid + 1
      else:
        high = mid - 1

    return last

  def search_range(self, nums: list[int], target: int) -> list[int]:
    """Main method to get the first and last occurrence."""
    if not nums:
      return [-1, -1]

    first = self.find_first(nums, target)

    # Optimization: If target isn't found at all, return [-1, -1] immediately
    if first == -1:
      return [-1, -1]

    last = self.find_last(nums, target)
    return [first, last]


# --- User Input & Execution ---
if __name__ == "__main__":
  sol = Solution()

  # Taking array input from user
  raw_input = input("Enter sorted numbers separated by spaces: ")
  nums = list(map(int, raw_input.split()))

  # Taking target input
  target = int(input("Enter target number: "))

  # Calculating and printing result
  result = sol.search_range(nums, target)
  print(f"First & Last occurrence of {target}: {result}")
