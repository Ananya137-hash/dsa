#Rotate matrix by 90 degree [in place]

def rotate_matrix(matrix):
    n=len(matrix)
    m=len(matrix[0])
    for i in range(0,n):
        
        for j in range(i+1,m):
            matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]

    for i in range(0,n):
        matrix[i].reverse()

    for row in matrix:
        print(row) 

MATRIX=[[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16] ]
print("the matrix is",MATRIX)
rotate_matrix(MATRIX)
#for row in result:
    #print(row) 