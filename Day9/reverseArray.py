#reverse an array using recursion
def reverse_array(arr,strt,end):
        if strt>=end:
            return
        arr[strt],arr[end]=arr[end],arr[strt]  # Swap elements
        reverse_array(arr,strt+1,end-1) # Recursive call

def reverse_sub_array(arr, start, end): # create a function to return reverse a sub-array
    reverse_array(arr, start, end)
    return arr[start:end+1]   # Return the reversed sub-array


num=[5,7,3,2,6,1,5,9]
reverse_sub_array(num,0,len(num)-1)
reverse_array(num,2,5) # Reverse sub-array from index 2 to 5 
print("Reversed array:", num) #O(n)