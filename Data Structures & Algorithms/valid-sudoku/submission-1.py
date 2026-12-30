class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_map = {}
        col_map = {}
        square_map = {}

        # for each row, column index
        # check if number is in row_map, col_map, square_map
        # if not, add number to row_numbers, col_numbers, and square_numbers
        # then add row_numbers, col_numbers, and square_numbers to map
        for i in range(len(board)):
            for j in range(len(board[i])):
                current_val = board[i][j]

                # skip empty cells
                if current_val == ".":
                    continue
                
                # calculate square index based on i,j
                square_index = (i//3) * 3 + (j//3)

                # create seen numbers list for current col, current square, and current row indices
                col_numbers = col_map.get(j, [])
                square_numbers = square_map.get(square_index, [])
                row_numbers = row_map.get(i, [])

                # check if current_val is already seen in the current row, col, or square
                if (current_val in row_numbers 
                    or current_val in col_numbers 
                    or current_val in square_numbers):
                    return False

                # add new unseen cell to seen map
                row_numbers.append(current_val)
                row_map[i] = row_numbers
                col_numbers.append(current_val)
                col_map[j] = col_numbers
                square_numbers.append(current_val)
                square_map[square_index] = square_numbers
            
        return True
                
        

        