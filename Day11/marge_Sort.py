#merge sort (Devide & merge )
#merge sort (Devide & merge )
def merge_array(left,right):
    result=[]
    i,j=0,0
    n,m=len(left),len(right)
    while(i<n and j<m):
        if(left[i]<=right[j]): 
            result.append(left[i]) 
            i+=1
        else:
            result.append(right[j])
            j+=1
    #add remaining elements
    if (i<n):
        while i<n :
            result.append(left[i])
            i+=1
    if (j<m):
        while j<m:
            result.append(right[j])
            j+=1
    # result.extend(left[i:])
    # result.extend(right[j:])

    return result

def merge_sort(arr):
    n=len(arr)
    if(n<=1):
        return arr
    mid = len(arr)//2 # it devide the arr ,find the mid index 
    left_arr=arr[:mid] #the left part of the mid is stored in this 
    right_arr=arr[mid:] # the right part of mid stored in this 

    left=merge_sort(left_arr)
    right=merge_sort(right_arr)

    return merge_array(left,right)
    









nums=[3,1,2,4,1,5,2,6,4,890,56,346,98,24,900,89.98]
sort_arr=merge_sort(nums)
print("Sorted array is:", sort_arr)   #TM: o(logN * N) = O(N logN)