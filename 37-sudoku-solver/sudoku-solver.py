class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        empty_cells = []

        for row in range(9):
            for col in range(9):
                num = board[row][col]

                if num != ".":
                    rows[row].add(num)
                    cols[col].add(num)
                    boxes[(row//3)*3 + col//3].add(num)
                else:
                    empty_cells.append((row, col))

        def is_safe(grid,row,col,num): #a[1][2]   num = 5

            #check if the number is not repeated in the row
            if num in rows[row]:
                return False

            #check if the number is not repeated in the column
            if num in cols[col]:
                return False

            #check if the number is not repeated in the 3*3 subgrid
            box = (row//3)*3 + col//3

            if num in boxes[box]:
                return False

            return True


        def solve(grid):

            best_options = None
            best_row = -1
            best_col = -1

            # Find the empty cell with minimum possible numbers
            for row, col in empty_cells:

                if grid[row][col] == ".":
                    options = []

                    for num in range(1,10):
                        num = str(num)

                        if is_safe(grid,row,col,num):
                            options.append(num)

                    if len(options) == 0:
                        return False

                    if best_options is None or len(options) < len(best_options):
                        best_options = options
                        best_row = row
                        best_col = col

                    if len(best_options) == 1:
                        break

            if best_options is None:
                return True

            row = best_row
            col = best_col
            box = (row//3)*3 + col//3

            for num in best_options:

                grid[row][col] = num

                rows[row].add(num)
                cols[col].add(num)
                boxes[box].add(num)

                if solve(grid):
                    return True

                grid[row][col] = "."

                rows[row].remove(num)
                cols[col].remove(num)
                boxes[box].remove(num)

            return False

        solve(board)

