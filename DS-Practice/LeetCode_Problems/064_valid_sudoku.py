'''
Problem Description
You need to determine if a given 9×9 Sudoku board is valid. The board is represented as a 2D array where each cell contains either a digit from '1' to '9' or a '.' (representing an empty cell).

A valid Sudoku board must satisfy three rules:

Each row must contain the digits 1-9 without any repetition (considering only filled cells)
Each column must contain the digits 1-9 without any repetition (considering only filled cells)
Each of the nine 3×3 sub-boxes must contain the digits 1-9 without any repetition (considering only filled cells)
Important points to note:

You only need to validate the filled cells according to these rules - empty cells (marked with '.') are ignored
A board can be valid even if it's not completely filled
A valid board doesn't need to be solvable - it just needs to follow the rules for the numbers that are already placed
For example, if a row contains ['5', '.', '.', '3', '.', '.', '.', '.', '5'], this would be invalid because the digit '5' appears twice in the same row.

The 3×3 sub-boxes are the nine non-overlapping squares that divide the 9×9 board:

Top-left box: rows 0-2, columns 0-2
Top-middle box: rows 0-2, columns 3-5
Top-right box: rows 0-2, columns 6-8
And so on for the middle and bottom rows
Your task is to return true if the board configuration is valid according to these rules, or false otherwise.
'''


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Initialize tracking arrays for rows, columns, and 3x3 sub-boxes
        # Each inner array tracks whether digits 1-9 have been seen (index 0-8)
        rows_seen = [[False] * 9 for _ in range(9)]
        cols_seen = [[False] * 9 for _ in range(9)]
        boxes_seen = [[False] * 9 for _ in range(9)]
      
        # Iterate through each cell in the 9x9 board
        for row_idx in range(9):
            for col_idx in range(9):
                cell_value = board[row_idx][col_idx]
              
                # Skip empty cells
                if cell_value == '.':
                    continue
              
                # Convert digit character to 0-based index (1-9 becomes 0-8)
                digit_idx = int(cell_value) - 1
              
                # Calculate which 3x3 sub-box this cell belongs to
                # Formula maps (row, col) to box index 0-8
                box_idx = (row_idx // 3) * 3 + (col_idx // 3)
              
                # Check if this digit already exists in current row, column, or box
                if (rows_seen[row_idx][digit_idx] or 
                    cols_seen[col_idx][digit_idx] or 
                    boxes_seen[box_idx][digit_idx]):
                    return False
              
                # Mark this digit as seen in the current row, column, and box
                rows_seen[row_idx][digit_idx] = True
                cols_seen[col_idx][digit_idx] = True
                boxes_seen[box_idx][digit_idx] = True
      
        # All cells are valid if we reach here
        return True
