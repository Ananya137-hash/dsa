#4-sum problem

arr=[-1,0,1,2,-2,-4,5,9]
target=0
def better_solution(arr,target):
    
    result=set()
    n=len(arr)
    
    #k=n-1
    for i in range (0,n):
        
        for j in range(i+1,n):
            myset=set()
            for k in range(j+1,n):
                fourth= target-(arr[i]+arr[j]+arr[k])
                # If temp was seen between index i and j, we found a valid triple

                if fourth  in myset:
                    
                    sum=[arr[i],arr[j],arr[k],fourth]
                    sum.sort()
                    result.add(tuple(sum))

                myset.add(arr[k])
             
    return list(result)

print(better_solution(arr,target)) #time complexity=O(n^3) and space complexity=O(n)


def optimal_solun(arr,target):
    n=len(arr)
    arr.sort()
    result=[]
    

    for i in range(0,n-3):
        j=i+1
        
        if i>0 and arr[i]==arr[i-1]:
            continue
        for j in range(i+1,n-2):
            if j>i+1 and arr[j]==arr[j-1]:
                continue

            k=j+1
            l=n-1
            while  k<l:

                sum=arr[i]+arr[j]+arr[k]+arr[l]

                if sum==target:

                    result.append(tuple([arr[i],arr[j],arr[k],arr[l]]))
                
                    k+=1
                    l-=1
                elif sum<target:
                    k+=1
                elif sum>target:
                    l-=1
                while k<l and arr[k]==arr[k-1]:
                    k+=1
                while k<l and arr[l]==arr[l+1]:
                    l-=1
                
            j+=1

    return result

print(optimal_solun(arr,target)) #time complexity=O(n^3) and space complexity=O(1)
                

