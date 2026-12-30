class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowSet = {x: set() for x in range(len(board))}
        colSet = {x: set() for x in range(len(board))}
        boxSet = {(br, bc): set() for br in range(3) for bc in range(3)}

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == '.':
                    continue
                if val in rowSet[r]:
                    return False
                if val in colSet[c]:
                    return False
                box = (r//3,c//3)
                if val in boxSet[box]:
                    return False


                rowSet[r].add(val)
                colSet[c].add(val)
                boxSet[box].add(val)

        return True