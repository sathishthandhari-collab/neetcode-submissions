class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # rows = [set() for _ in range(9)]
        # cols = [set() for _ in range(9)]
        # submat = [set() for _ in range(9)]

        # for i in range(9):
        #     for j in range(9):
        #         val = board[i][j]
        #         if val == ".":
        #             continue
        #         if val in rows[i]:
        #             return False
        #         rows[i].add(val)

        #         if val in cols[j]:
        #             return False
        #         cols[j].add(val)

        #         idx = (i//3) * 3 + (j//3)

        #         if val in submat[idx]:
        #             return False
        #         submat[idx].add(val)
        # return True

        rows = [0] * 9
        cols = [0] * 9
        submat = [0] * 9

        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    board[i][j] = 0
                if board[i][j] == 0:
                    continue
                val = int(board[i][j])
                pos = 1 << (val - 1)
                if (rows[i] & pos) > 0:
                    return False
                rows[i] |= pos

                if (cols[j] & pos) > 0:
                    return False
                cols[j] |= pos
                
                idx = (i//3) * 3 + (j//3)

                if submat[idx] & pos >0:
                    return False

                submat[idx] |= pos
        return True


