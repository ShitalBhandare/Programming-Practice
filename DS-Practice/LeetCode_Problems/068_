'''
According to Wikipedia's article: "The Game of Life, also known simply as Life, is a cellular automaton devised by the British mathematician John Horton Conway in 1970."

The board is made up of an m x n grid of cells, where each cell has an initial state: live (represented by a 1) or dead (represented by a 0). Each cell interacts with its eight neighbors (horizontal, vertical, diagonal) using the following four rules (taken from the above Wikipedia article):

Any live cell with fewer than two live neighbors dies as if caused by under-population.
Any live cell with two or three live neighbors lives on to the next generation.
Any live cell with more than three live neighbors dies, as if by over-population.
Any dead cell with exactly three live neighbors becomes a live cell, as if by reproduction.
The next state of the board is determined by applying the above rules simultaneously to every cell in the current state of the m x n grid board. In this process, births and deaths occur simultaneously.

Given the current state of the board, update the board to reflect its next state.

Note that you do not need to return anything.

'''

class Solution:
  def gameOfLife(self, board: list[list[int]]) -> None:
    rows, cols = len(board), len(board[0])

    # First pass: mark transitions using 2 (live -> dead) and -1 (dead -> live)
    for r in range(rows):
      for c in range(cols):
        live_neighbors = 0
        for nr in range(r - 1, r + 2):
          for nc in range(c - 1, c + 2):
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and not (nr == r and nc == c)
            ):
              if board[nr][nc] > 0:  # 1 or 2 means originally alive
                live_neighbors += 1

        if board[r][c] == 1 and (live_neighbors < 2 or live_neighbors > 3):
          board[r][c] = 2
        elif board[r][c] == 0 and live_neighbors == 3:
          board[r][c] = -1

    # Second pass: finalize states
    for r in range(rows):
      for c in range(cols):
        if board[r][c] == 2:
          board[r][c] = 0
        elif board[r][c] == -1:
          board[r][c] = 1
