# rotate a matrix in 90 degree clockwise direction

matx= [[1,2,3,4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
i=len(matx)
j=len(matx[0])
for k in range(i):
     for m in range(j):
        print(matx[k][m],end=" ")

     print(" ")

def rotate_matrix_brute(matrix):

    row=len(matrix)
    colmn=len(matrix[0])
    result=[[0 for _ in range (row)] for _ in range(colmn)]
    print (result)
    for i in range(0,row):
        for j in range(0,colmn):
            result[j][(row-1)-i]= matrix[i][j]
    return result


result=rotate_matrix_brute(matx)
i=len(result)
j=len(result[0])
for k in range(i):
     for m in range(j):
        print(result[k][m],end=" ")

     print(" ")


    # optimal solution of this
def optimal(matrix):
    row=len(matrix)
    colum=len(matrix[0])

    for i in range (0,row-1):
         for j  in range (i+1,colum):  #i+1 cause we don't want to swap the diagonal elements of a matrix

             if i!=j:   # making transpose of a matrix
                 matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]

    
    # now reverse the matrix
    
    for i in range (0,row):
        matrix[i].reverse()
    '''
        l=0
        h=colum-1
        while l<=h:
             matrix[i][l],matrix[i][h]=matrix[i][h],matrix[i][l]
             l+=1
             h-=1
        i+=1 '''
    return matrix  # time complexity => O(n*m)or O(n^2)  and space complexity => O(1)


# printing result matrix

result=optimal(matx)   
i=len(result)
j=len(result[0])
print("After optimal solution of rotate matrix in 90 degree clockwise direction : ")
for k in range(i):
     
     for m in range(j):
        print(result[k][m],end=" ")

     print(" ")  




    









