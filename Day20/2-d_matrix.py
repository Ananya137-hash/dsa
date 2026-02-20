#2-D list /matrix 

nums=[[5,10,8],[7,6,3],[2,1,9]]

row=len(nums)

colm=len(nums[0])

# loop iteration 
for i in range(0,row):
    
    for j in range(0,colm):
        print(nums[i][j],end=' ')
    
    print( )

#print upper traingel 

print('upper traingel')

for i in range(0,row):
    
    for j in range(0,colm):
       
       if(j>=i):
           print(nums[i][j],end=' ')
       else:
           print('*',end=' ')
    
    print() 



#print lower traingel
print(' lower traingel')
for i in range(0,row):
    
    for j in range(0,colm):
       
       if(j>i):
           print('*',end=' ')
       else:
           print(nums[i][j],end=' ')
    
    print() 

#print diagonal 
print(' diagonal ')
for i in range(0,row):
    
    for j in range(0,colm):
       
       if(j==i):
           
           print(nums[i][j],end=' ')
       else:
           print('*',end=' ')
    
    print() 

#print reverse diagonal 
print(' reverse diagonal ')
for i in range(0,row):
    
    for j in range(0,colm):
       
       if(j+i==2):
           
           print(nums[i][j],end=' ')
       else:
           print('*',end=' ')
    
    print() 

# Transpose of matrix 

result=[ [0]*row for _ in range(colm)] # create an empty matrix

for i in range(0,row):
    for j in range(0,colm):
        
        result[j][i]=nums[i][j]
print('result')
for i in range(0,row):
    
    for j in range(0,colm):
        print(result[i][j],end=' ')
    
    print( )


