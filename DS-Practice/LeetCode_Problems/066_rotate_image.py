
'''
You are given an n x n 2D matrix representing an image, rotate the image by 90 degrees (clockwise).

You have to rotate the image in-place, which means you have to modify the input 2D matrix directly. DO NOT allocate another 2D matrix and do the rotation.

 

Example 1:


Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [[7,4,1],[8,5,2],[9,6,3]]
'''

class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Rotate the matrix by 90 degrees clockwise in-place.
      
        The algorithm works in two steps:
        1. Flip the matrix horizontally (reverse rows)
        2. Transpose the matrix (swap elements across diagonal)
      
        Args:
            matrix: n x n 2D matrix to be rotated
      
        Returns:
            None (modifies matrix in-place)
        """
        n = len(matrix)
      
        # Step 1: Flip the matrix horizontally (reverse rows)
        # Swap the first half rows with the second half rows
        for i in range(n // 2):
            for j in range(n):
                # Swap element at row i with element at row (n-i-1)
                matrix[i][j], matrix[n - i - 1][j] = matrix[n - i - 1][j], matrix[i][j]
      
        # Step 2: Transpose the matrix
        # Swap elements across the main diagonal
        for i in range(n):
            for j in range(i):
                # Swap element at (i,j) with element at (j,i)
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

