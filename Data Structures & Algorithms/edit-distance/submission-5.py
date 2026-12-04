class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1)
        n = len(word2)

        memo = [[-1 for _ in range(n)] for _ in range(m)]

        def dfs(i, j):
            if i == m or j == n:
                # print("returning", abs(i -j), "for", i, j)
                return abs((m - i) - (n - j))

            # print(i, word1[i], j, word2[j], memo)

            if memo[i][j] != -1:
                return memo[i][j]

            if word1[i] == word2[j]:
                memo[i][j] = dfs(i + 1, j + 1)
                return memo[i][j]

            memo[i][j] = min(
                dfs(i + 1, j),
                dfs(i, j + 1),
                dfs(i + 1, j + 1)
            ) + 1

            return memo[i][j]

        return dfs(0, 0)

        # stay (j + 1)
        # skip (i + 1)
        # replace (i + 1, j + 1)
        