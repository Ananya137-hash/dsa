# A complete, correct, and runnable implementation of Merge Sort

def merge_array(left_half, right_half):
    """Merges two sorted lists into one sorted list."""
    
    result = []
    i = 0  # Index for left_half
    j = 0  # Index for right_half
    
    # Loop while both lists have elements to compare
    while i < len(left_half) and j < len(right_half):
        if left_half[i] <= right_half[j]:
            result.append(left_half[i])
            i += 1
        else:
            result.append(right_half[j])
            j += 1
            
    # At this point, one of the lists is exhausted.
    # The remaining elements in the other list are already sorted,
    # so we can append them all at once.
    result.extend(left_half[i:])
    result.extend(right_half[j:])
    
    return result

def merge_sort(arr):
    """Sorts a list using the merge sort algorithm."""
    
    # Base case: A list with 0 or 1 element is already sorted.
    if len(arr) <= 1:
        return arr
        
    # 1. Divide: Split the list into two halves.
    mid = len(arr) // 2 
    left_arr = arr[:mid]
    right_arr = arr[mid:] 

    # 2. Conquer: Recursively sort both halves.
    sorted_left = merge_sort(left_arr)
    sorted_right = merge_sort(right_arr)

    # 3. Combine: Merge the two sorted halves.
    return merge_array(sorted_left, sorted_right)

# --- Main part of the script ---
#if __name__ == "__main__":
nums = [3, 1, 2, 4, 1, 5, 2, 6, 4]
sorted_nums = merge_sort(nums)
print("Original array:", nums)
print("Sorted array is:", sorted_nums)