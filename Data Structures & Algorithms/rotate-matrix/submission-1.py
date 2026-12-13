class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        ROWS = len(matrix)
        COLS = len(matrix[0])

        grid = [[-1 for _ in range(COLS)] for _ in range(ROWS)]


        for row in range(ROWS // 2):
            for col in range(row, (COLS - 1) - row):
                temp = matrix[row][col]
                print(row, col, matrix[row][col])

                for i in range(3):
                    matrix[row][col] = matrix[(COLS - 1) - col][row]

                    # print(row, col)

                    row, col = (COLS - 1) - col, row
                    # print("~", row, col, "temp:", temp)

                print("$$$", row, col, temp)
                matrix[row][col] = temp
                row, col = (COLS - 1) - col, row
                # matrix[(COLS - 1) - col][row] = temp

        for row in matrix:
            print(row)

# [15,13,2,5],
# [14,3,4,1],
# [12,6,8,9],
# [16,7,10,11]]