List = [
    [1, 2, 3, 4, 5, 6],
    [20, 21, 22, 23, 24, 7],
    [19, 32, 33, 34, 25, 8],
    [18, 31, 36, 35, 26, 9],
    [17, 30, 29, 28, 27, 10],
    [16, 15, 14, 13, 12, 11]
]

def spiral_matrix(matrix):
    # Handle the edge case of an empty matrix
    if not matrix or not matrix[0]:
        return []

    result = []
    
    # Initialize pointers for the boundaries of the matrix
    top = 0
    left = 0
    bottom = len(matrix) - 1  # Corrected: Use last valid index
    right = len(matrix[0]) - 1 # Corrected: Use last valid index

    # Traverse the matrix in a spiral order
    while top <= bottom and left <= right:
        # 1. Traverse from left to right across the top row
        for i in range(left, right + 1): # Corrected: Include the last element
            result.append(matrix[top][i])
        top += 1

        # 2. Traverse from top to bottom along the right column
        for i in range(top, bottom + 1): # Corrected: Include the last element
            result.append(matrix[i][right])
        right -= 1

        # 3. Traverse from right to left across the bottom row (if still valid)
        if top <= bottom: # This check is crucial for non-square matrices
            for i in range(right, left - 1, -1):
                result.append(matrix[bottom][i])
            bottom -= 1

        # 4. Traverse from bottom to top along the left column (if still valid)
        if left <= right: # This check is crucial for non-square matrices
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1
            
    return result

result = spiral_matrix(List)
print("Spiral matrix is:", result)