#longest consucutive sequance

nums=[1,99,101,98,102,5,3,99,100]


def  consecutive_seq(nums):
    my_set=set()
    n=len(nums)
    for i in range(0,n):
         my_set.add(nums[i])
    largest=0
    
    for num in my_set:
         if num-1 not in my_set:
              x=num
              count=1
              while x+1 in my_set:
                   count+=1
                   x+=1
              largest=max(largest,count)

    return largest

            






print("num of longest consecutive sequnce:",consecutive_seq(nums))