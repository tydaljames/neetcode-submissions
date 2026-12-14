class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS = len(matrix)
        COLS = len(matrix[0])
        topRow = matrix[0][0]

        def fillRow(baseRow):
            for col in range(COLS):
                matrix[baseRow][col] = 0

        def fillCol(baseCol):
            for row in range(ROWS):
                matrix[row][baseCol] = 0

        for col in range(COLS):
            if not matrix[0][col]:
                topRow = 0
                break

        for row in range(1, ROWS):
            for col in range(COLS):
                if not matrix[row][col]:
                    matrix[row][0] = 0
                    matrix[0][col] = 0

        for row in range(1, ROWS):
            if not matrix[row][0]:
                fillRow(row)

        for col in range(COLS):
            if not matrix[0][col]:
                fillCol(col)

        if not topRow:
            fillRow(0)

