class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS = len(matrix)
        COLS = len(matrix[0])
        topRow = matrix[0][0]
        # leftCol = matrix[0][0]

        def fillRow(baseRow):
            for col in range(COLS):
                matrix[baseRow][col] = 0

        def fillCol(baseCol):
            for row in range(ROWS):
                matrix[row][baseCol] = 0

        for col in range(COLS):
            if matrix[0][col] == 0:
                topRow = 0
                break

        for row in range(1, ROWS):
            if matrix[row][0] == 0:
                matrix[0][0] = 0
                break

        for row in range(1, ROWS):
            for col in range(1, COLS):
                if matrix[row][col] == 0:
                    matrix[row][0] = 0
                    matrix[0][col] = 0


        for row in range(1, ROWS):
            if matrix[row][0] == 0:
                fillRow(row)

        for col in range(1, COLS):
            if matrix[0][col] == 0:
                fillCol(col)
               

        if matrix[0][0] == 0:
            fillCol(0)

        if topRow == 0:
            fillRow(0)

