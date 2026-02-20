#set matrix zero 

nums=[[7,9,2,3],[20,8,0,10],[29,0,-10,5],[4,14,6,7]]

def set_zero(nums):
    
    row=len(nums)
    colm=len(nums[0])

    for i in range(0,row):
        for j in range(0,colm): #-time comp=O(n*m)
            if nums[i][j]==0:
                mark_inf(nums,i,j) #time comp= O(2n)~ O(n)
    for i in range(0,row):
        for j in range(0,colm): #time comp =O(n*m)
            if nums[i][j]==float('inf'):
                nums[i][j]==0

    return nums

def mark_inf(nums,row,col):
    c=len(nums[0])
    r=len(nums)
    for i in range(0,r): # changing into the row part and the column was constant
        if nums[i][col]!=0:
            nums[i][col]==float('inf')
    for j in range(0,c): # changing into the column part and the row was constant
        if nums[row][j]!=0:
            nums[row][j]==float('inf')
         #optimal approach 
    return nums
result=set_zero(nums)

print("the result matrix is:")
for row in result:
    print(row) 





