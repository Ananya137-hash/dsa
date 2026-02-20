#optimal approach of set matrix zero 
MATRIX=[[7,9,2,3],[20,8,0,10],[29,0,-10,5],[4,14,6,7]]

def set_zero(matrix):
    r=len(matrix)
    c=len(matrix[0])
    row_track=[0 for _ in range(r)]
    colm_track=[0 for _ in range(c)]
    for i in range(0,r):
        for j in range(0,c):
            if matrix[i][j]==0:
                row_track[i]=-1
                colm_track[j]=-1
    for i in range(0,r):
        for j in range(0,c): 
            if row_track[i]==-1 or colm_track[j]==-1:
                matrix[i][j]=0
            
    
    return matrix

result= set_zero(MATRIX)
print("the result matrix is:")
for row in result:
    print(row) 
