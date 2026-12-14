class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        print = lambda *args, **kwargs: None

        ROWS = len(matrix)
        COLS = len(matrix[0])
        zeroCol = [False] * COLS
        zeroRow = [False] * ROWS

        for row in matrix:
            print(row)

        print("\n\n")

        def fillRow(baseRow, baseCol):
            zeroRow[baseRow] = True
            # zeroCol[baseCol] = True

            for col in range(COLS):
                if col == baseCol:
                    continue
                if matrix[baseRow][col] == 0 and not zeroCol[col]:
                    fillCol(baseRow, col)
                matrix[baseRow][col] = 0

        def fillCol(baseRow, baseCol):
            # zeroRow[baseRow] = True
            zeroCol[baseCol] = True

            for row in range(ROWS):
                if row == baseRow:
                    continue
                if matrix[row][baseCol] == 0 and not zeroRow[row]:
                    fillRow(row, baseCol)
                matrix[row][baseCol] = 0

        for row in range(ROWS):
            if zeroRow[row]:
                continue
            for col in range(COLS):
                if not zeroCol[col] and matrix[row][col] == 0:
                    zeroCol[col] = True

                    fillRow(row, col)
                    fillCol(row, col)
                    break


        for row in matrix:
            print(row)