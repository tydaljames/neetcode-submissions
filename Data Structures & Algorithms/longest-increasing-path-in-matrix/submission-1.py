class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ROWS = len(matrix)
        COLS = len(matrix[0])

        memo = [[-1 for _ in range(COLS)] for _ in range(ROWS)]
        seen = [[False for _ in range(COLS)] for _ in range(ROWS)]
        

        def dfs(row, col, prev):
            if (row < 0 or row >= ROWS or
                col < 0 or col >= COLS or
                seen[row][col] or
                matrix[row][col] <= prev):
                return 0

            # print(row, col, prev, memo)

            if memo[row][col] != -1:
                return memo[row][col]

            seen[row][col] = True

            memo[row][col] = max(
                dfs(row, col + 1, matrix[row][col]),
                dfs(row + 1, col, matrix[row][col]),
                dfs(row, col - 1, matrix[row][col]),
                dfs(row - 1, col, matrix[row][col])
            ) + 1

            seen[row][col] = False

            return memo[row][col]

        maxx = 0
        for row in range(ROWS):
            for col in range(COLS):
                maxx = max(dfs(row, col, float('-inf')), maxx)

        return maxx

        # [5,5,3],
        # [2,3,6],
        # [1,1,1]
        