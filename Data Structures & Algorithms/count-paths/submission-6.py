class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        visited = [[False for _ in range(n)] for _ in range(m)]
        memo = [[-1 for _ in range(n)] for _ in range(m)]


        def dfs(row, col):
            if (row < 0 or row >= m or
                col < 0 or col >= n or
                visited[row][col]):
                    return 0
            
            if memo[row][col] != -1:
                return memo[row][col]

            # print(row, col)
            if row == m - 1 and col == n - 1:
                # print("finished")
                return 1

            # visited[row][col] = True
            
            memo[row][col] = dfs(row, col + 1) + dfs(row + 1, col)

            # visited[row][col] = False

            return memo[row][col]


        return dfs(0, 0)