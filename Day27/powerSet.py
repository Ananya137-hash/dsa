#power set -print all subsets (bit manupulation)

def powerSet(nums):
              n=len(nums)
              total_subset= 1<<n # or , 2**n
              result=[]
              count=0
              for num in range(0,total_subset):
                      lst=[]
                      for i in range(0,n):
                        if num& (1<<i)!=0:
                                lst.append(nums[i])
                      result.append(lst)
                      count+=1
                              
              print(count)
              return result 


nums=[1,2,3]
print('possible sub-sets are:',powerSet(nums))





