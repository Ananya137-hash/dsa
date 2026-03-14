#practice array problem 1

'''

from collections import Counter

def count_non_repeating(arr):
    # This counts everything once: O(n)
        n = len(arr)
        counts=Counter(arr) 
    # Filter elements that appeared only once
        ans=[ x for x in arr if counts[x]==1 ]
        
        return ans if ans else 0
            
    
 
# Test Cases
print(count_non_repeating([-1, 2, -1, 3, 2])) # Output: 1 (Only 3 is non-repeating)
print(count_non_repeating([1, 1, 1]))          # Output: 0
'''

#Input: arr[] = {1, 2, 3, 4, 5, 6}, d = 2
#Output: {3, 4, 5, 6, 1, 2}
#Explanation: After first left rotation, arr[] becomes {2, 3, 4, 5, 6, 1} and after the second rotation, arr[] becomes {3, 4, 5, 6, 1, 2}
lis=[1, 2, 3, 4, 5, 6]
d = 2
def rotation(arr,d):















rotation(lis,d)





