class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS = len(matrix)
        COLS = len(matrix[0])
        zeroCol = [False] * COLS
        zeroRow = [False] * ROWS

        def fillRow(baseRow):
            for col in range(COLS):
                if matrix[baseRow][col] == 0 and not zeroCol[col]:
                    zeroCol[col] = True
                    fillCol(col)
                matrix[baseRow][col] = 0

        def fillCol(baseCol):
            for row in range(ROWS):
                if matrix[row][baseCol] == 0 and not zeroRow[row]:
                    zeroRow[row] = True
                    fillRow(row)
                matrix[row][baseCol] = 0

        for row in range(ROWS):
            if zeroRow[row]:
                continue
            for col in range(COLS):
                if not zeroCol[col] and matrix[row][col] == 0:
                    zeroCol[col] = True
                    zeroRow[row] = True


                    fillRow(row)
                    fillCol(col)
                    break
