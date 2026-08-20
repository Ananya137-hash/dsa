'''
R=int(input("enter number of rows:").strip())
C=int(input("enter number of columns:").strip())

matrix=[list(map(int,input().split())) for _ in range(R)]
#print("The given matrix is : ",matrix) '''
matx= [[3, 7, 9, 8], [4, 12, 0, 4], [3, 2, 10, 9], [5, 0, 7, 12]]

def set_zero_matrix(matrix):
    row=len(matrix)
    colm=len(matrix[0])

    for i in range(0,row):

        for j in range(0,colm):

            if matrix[i][j]==0:

                matrix= set_infinity(matrix,i,j)
    for i in range(0,row):
    
            for j in range(0,colm):
    
                if matrix[i][j]==float("inf"):
    
                   matrix[i][j]=0
    return matrix

def set_infinity(matrix,R,C): # R - for row  # C= for column 
    row=len(matrix)
    colm=len(matrix[0])
    for k in range(0,row):  #for set the j'th column 
        if matrix[k][C]!=0:
            matrix[k][C]=float("inf")

    for j in range(0,colm): # set the i'th row
            if matrix[R][j]!=0:

                matrix[R][j]= float("inf")

    return matrix

                          
#print(set_zero_matrix(matx))   # time complexity => O(((n+m)*(n*m)) + O(n*m))  
# space comp=> O(1)
#print(set_infinity(matx,1,2))


#// set matrix zer0 - optimal approach// 


def set_all_zero(matrix):
    row=len(matrix)
    colm=len(matrix[0])
    row_track=[0 for _ in range(row)]
    colm_track=[0 for _ in range(colm)]

    for i in range(row):


         for j in range(colm):

              if matrix[i][j]==0:

                   row_track[i]=-1
                   colm_track[j]=-1

    for i in range (0,row): 
          for j in range(colm):
               if row_track[i]==-1 or colm_track[j]==-1:
                    matrix[i][j]=0

    return matrix  # time complexity = O(n*m)
# space comp= O(n+m)   [n= no. of rows && m= no. of columns]



# print the ans, in matrix form 
result=set_all_zero(matx)
i=len(result)
j=len(result[0])
for k in range(i):
     for m in range(j):
        print(result[k][m],end=" ")

     print(" ")
     
     













