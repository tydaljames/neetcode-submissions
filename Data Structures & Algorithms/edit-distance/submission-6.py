class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1)
        n = len(word2)

        dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

        for i in range(m):
            dp[i][n] = abs(m - i)

        for j in range(n):
            dp[m][j] = abs(n - j)

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if word1[i] == word2[j]:
                    dp[i][j] = dp[i + 1][j + 1]
                    continue

                dp[i][j] = min(
                    dp[i + 1][j],
                    dp[i][j + 1],
                    dp[i + 1][j + 1]
                ) + 1

        return dp[0][0]




        def dfs(i, j):
            if i == m or j == n:
                return abs((m - i) - (n - j))

            if dp[i][j] != -1:
                return dp[i][j]

            if word1[i] == word2[j]:
                dp[i][j] = dfs(i + 1, j + 1)
                return dp[i][j]

            dp[i][j] = min(
                dfs(i + 1, j),
                dfs(i, j + 1),
                dfs(i + 1, j + 1)
            ) + 1

            return dp[i][j]

        return dfs(0, 0)
