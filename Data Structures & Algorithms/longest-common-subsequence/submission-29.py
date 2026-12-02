class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        len1 = len(text1)
        len2 = len(text2)
        if len2 < len1:
            return self.longestCommonSubsequence(text2, text1)

        dp = [[0 for _ in range(len2 + 1)] for _ in range(len1 + 1)]

        for i in range(len1 -1, -1, -1):
            char1 = text1[i]

            for j in range(len2 -1, -1, -1):
                char2 = text2[j]

                if char1 == char2:
                    print("Match! At", char1, i, j)
                    dp[i][j] = dp[i + 1][j + 1] + 1
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])

        return dp[0][0]
