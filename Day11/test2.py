l = [1,3,5,7,9,12]
r = [2,4,5,6,8,10]
arr = [9,6,46,7,9,3,2,36,6,8,434,23,89,0,434,22,15,45,7,4]

def merg_array(left, right):
    result = []
    i,j=0,0
    len_l,len_r=len(left),len(right)
    while i<len_l and j<len_r:
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    if i<len_l:
        while i<len_l:
            result.append(left[i])
            i+=1

    if j<len_r:
        while j<len_r:
            result.append(right[j])
            j+=1
    return result

# merg_array(l,r)

def merg_sort(array):
    if len(array)<=1:
        return array
    mid = len(array)//2
    left_arr = array[:mid]
    right_arr = array[mid:]
    left = merg_sort(left_arr)
    right = merg_sort(right_arr)

    return merg_array(left,right)


print(merg_sort(arr))