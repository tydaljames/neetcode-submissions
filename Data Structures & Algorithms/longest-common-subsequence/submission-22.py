class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        len1 = len(text1)
        len2 = len(text2)
        if len2 < len1:
            return self.longestCommonSubsequence(text2, text1)

        memo = [[-1 for _ in range(len2)] for _ in range(len1)]

        def dfs(i, j):
            if i >= len1 or j >= len2:
                return 0

            if memo[i][j] != -1:
                return memo[i][j]

            char1 = text1[i]
            char2 = text2[j]

            if char1 == char2:
                memo[i][j] = dfs(i + 1, j + 1) + 1
                return memo[i][j]
                
            memo[i][j] = max(dfs(i + 1, j), dfs(i, j + 1), memo[i][j])

            return memo[i][j]

        
        return dfs(0, 0)
