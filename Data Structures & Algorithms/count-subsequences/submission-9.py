class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m = len(s)
        n = len(t)

        dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

        for i in range(m + 1):
            dp[i][n] = 1

        print(dp)

        for i in range(m - 1, -1, -1):
            char1 = s[i]

            for j in range(n - 1, -1, -1):
                char2 = t[j]

                if char1 == char2:
                    dp[i][j] = dp[i + 1][j + 1]

                dp[i][j] += dp[i + 1][j]

        return dp[0][0]
