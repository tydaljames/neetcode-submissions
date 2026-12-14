class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS = len(matrix)
        COLS = len(matrix[0])
        zeroCol = [False] * COLS
        zeroRow = [False] * ROWS

        def fillRow(baseRow):
            zeroRow[baseRow] = True

            for col in range(COLS):
                if matrix[baseRow][col] == 0 and not zeroCol[col]:
                    zeroCol[col] = True
                    fillCol(baseRow, col)
                matrix[baseRow][col] = 0

        def fillCol(baseRow, baseCol):
            zeroCol[baseCol] = True

            for row in range(ROWS):
                if row == baseRow:
                    continue
                if matrix[row][baseCol] == 0 and not zeroRow[row]:
                    fillRow(row)
                matrix[row][baseCol] = 0

        for row in range(ROWS):
            if zeroRow[row]:
                continue
            for col in range(COLS):
                if not zeroCol[col] and matrix[row][col] == 0:
                    zeroCol[col] = True

                    fillRow(row)
                    fillCol(row, col)
                    break
