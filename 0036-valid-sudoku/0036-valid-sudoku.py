class Solution(object):
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool
        """
        rows = defaultdict(set)
        cols = defaultdict(set)
        sq = defaultdict(set)
        for i in range(9):
            for j in range(9):
                if board[i][j]==".":
                    continue
                else:
                    val = board[i][j]
                    if val in rows[i] or val in cols[j] or val in sq[(i//3, j//3)]:
                        return False
                    rows[i].add(val)
                    cols[j].add(val)
                    sq[(i//3,j//3)].add(val)
        return True
        