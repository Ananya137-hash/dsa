"""Input: for a 2-D matrix"""
'''
R = int(input().strip())
C = int(input().strip())

matrix=[list(map(int,input().split()))for _ in range(R)]  
print(matrix)
'''

#(map(int,0)) - which will convert the input into integer and then
#  we will convert it into list using list() function. => list(map(int,input().split( )))

matx=[[1,2,3],[4,5,6],[7,8,9]]

# how to itreat a matrix 


def iterate_matrix(matrix):
    row=len(matrix)
    column=len(matrix[0])
    print("Iterating a matrix is : ")

    for i in range(row):
        for j in range(column):
            print(matrix[i][j],end=" ")
        print(" ")
iterate_matrix(matx)


# print a upper triangle of a matrix 

def print_upper_triangle(matrix): 
    row=len(matrix)
    column=len(matrix[0])
    print("Upper triangle of a matrix is : ")
    for i in range(row):
        for j in range(column):
                if i<=j:
                    print(matrix[i][j],end=" ")
                else:
                    print("*",end=" ")
        print(" ")
print_upper_triangle(matx)

#print lower traingle of a matrix
def print_lower_triangle(matrix):

     row=len(matrix)
     column=len(matrix[0])
     print("Lower triangle of a matrix is : ")   
     for i in range(row):
        for j in range(column):
                if i>=j:
                    print(matrix[i][j],end=" ")
                else:
                    print("*",end=" ")
        print(" ")

print_lower_triangle(matx)

#print diagonal of a matrix
def print_diagonal(matrix):
        row=len(matrix)
        column=len(matrix[0])
        print("Diagonal of a matrix is : ")
        for i in range(row):
             for j in range(column):
                     if i==j:
                         print(matrix[i][j],end=" ")
                     else:
                         print("*",end=" ")
             print(" ")

print_diagonal(matx)

# print reverse diagonal of a matrix
def print_reverse_diagonal(matrix):
    row=len(matrix)
    column=len(matrix[0])
    
    print(" Reverse Diagonal of a matrix is : ")
    for i in range(row):
        for j in range(column):
                if i+j==2:
                    print(matrix[i][j],end=" ")
                else:

                              print("*",end=" ")
        print(" ")

print_reverse_diagonal(matx)



#transpose of a matrix 
matx2=[[5,9,1],[2,3,7]]
def transpose_matrix(matrix):
    row=len(matrix)
    column=len(matrix[0])
    print("Transpose of a matrix is : ")
    for j in range(column):
        for i in range(row):
            print(matrix[i][j],end=" ")
        print(" ")

transpose_matrix(matx2)

# other way to transpose a matrix
matx3=[[5,9,1],[2,3,8]]
def transpose_matrix2(matrix):
    row=len(matrix)
    column=len(matrix[0])
    result=[[[0]*row] for _ in range (column)]
    for i in range(row):
        for j in range(column):
            result[j][i] = matrix[i][j] # showing error in this part 
    return result

print(transpose_matrix2(matx3))