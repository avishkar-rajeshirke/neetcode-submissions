class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        # Check rows
        for row in board:
            counter = {}
            for val in row:
                if val != ".":
                    counter[val] = counter.get(val, 0) + 1
            
            if max(counter.values(), default=0) > 1:
                return False

        # Check columns
        for col in range(9):
            counter = {}
            for row in range(9):
                val = board[row][col]
                if val != ".":
                    counter[val] = counter.get(val, 0) + 1
            
            if max(counter.values(), default=0) > 1:
                return False

        # Check 3x3 subgrids
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                counter = {}

                for r in range(box_row, box_row + 3):
                    for c in range(box_col, box_col + 3):
                        val = board[r][c]

                        if val != ".":
                            counter[val] = counter.get(val, 0) + 1

                if max(counter.values(), default=0) > 1:
                    return False

        return True