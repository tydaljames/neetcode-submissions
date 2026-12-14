class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        ROWS = len(matrix)
        COLS = len(matrix[0])
        path = []
        seen = [[False for _ in range(COLS)] for _ in range(ROWS)]

        def dfs(row, col, dir):
            if (row < 0 or row == ROWS or
                col < 0 or col == COLS or
                seen[row][col]):
                return False

            path.append(matrix[row][col])
            seen[row][col] = True

            if dir == "right" and not dfs(row, col + 1, dir):
                dfs(row + 1, col, "down")
            if dir == "down" and not dfs(row + 1, col, dir):
                dir = "left"
            if dir == "left" and not dfs(row, col - 1, dir):
                dir = "up"
            if dir == "up" and not dfs(row - 1, col, dir):
                dir = "right"
                dfs(row, col + 1, dir)


        dfs(0, 0, "right")

        for row in matrix:
            print(row)

        return path