#maximum subarray sum:
nums=[-2,1,-3,4,-1,2,1,-5,4]

def max_sum(nums): #its the kadane algorithm
              
    n=len(nums)
    maxSum=float("-inf")
    sum=0
    for i in range(0,n):
        sum+=nums[i]
        maxSum=max(sum,maxSum)
        if (sum<0): #if the sum is -ve , so assign sum=0 again , main part of kadane algo 
            sum=0

    return maxSum
              





print("max subarray sum=",max_sum(nums))