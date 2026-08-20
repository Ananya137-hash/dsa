matx=[[1,2,3,4,5,6],[20,21,22,23,24,7],[19,32,33,34,25,8],[18,31,36,35,26,9],[17,30,29,28,27,10],[16,15,14,13,12,11]]


def spiral_matrix(matrix):
    if not matrix: # checking if the matrix is empty or not
        return []

    result=[]
    row=len(matrix)
    colm=len(matrix[0])
    # initializing the boundaries
    top=0
    left=0
    bottom=row-1
    right=colm-1

    # traversing the matrix in spiral order
    while left<=right and bottom>=top:
         
         for i in range (left,right+1):#move left to right accross the top row
            result.append(matrix[top][i])

         top+=1
         for j in range (top,bottom+1): # move top to bottom accross the right-last column
            result.append(matrix[j][right])

         right-=1
         if top<=bottom:  # checking if the top row is less than or equal to bottom row
          for k in range (right,left-1,-1):# move right to left accross the bottom row
             result.append(matrix[bottom][k])

         bottom-=1
         if left<=right:  # checking if the left column is less than or equal to right column
          for l in range (bottom,top-1,-1):# move bottom to top accross the left column
             result.append(matrix[l][left])
         left+=1

    return result   # time complexity => O((n*M))

spiral=spiral_matrix(matx)
print(spiral)
