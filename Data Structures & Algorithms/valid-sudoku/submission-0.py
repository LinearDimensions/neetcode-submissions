class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row, col, sqr = {}, {}, {}
        for r,rv in enumerate(board):
            for c,v in enumerate(rv):
                if v == ".": continue
                row[(r,v)] = row.get((r,v),0) + 1
                if row[(r,v)] > 1: return False
                col[(c,v)] = col.get((c,v),0) + 1
                if col[(c,v)] > 1: return False
                s = 3*(r//3) + c//3
                sqr[(s,v)] = sqr.get((s,v),0) + 1
                if sqr[(s,v)] > 1: return False
        return True