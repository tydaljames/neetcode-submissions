class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m = len(s)
        n = len(t)

        memo = [[-1 for _ in range(n)] for _ in range(m)]

        if m < n:
            return 0

        def dfs(i, j):
            if j == n:
                return 1
            if i >= m:
                return 0

            if memo[i][j] != -1:
                return memo[i][j] 

            # If match
            if s[i] == t[j]:
                memo[i][j] = dfs(i + 1, j + 1)

            memo[i][j] = dfs(i + 1, j) + max(memo[i][j], 0)

            return memo[i][j]

        return dfs(0, 0)