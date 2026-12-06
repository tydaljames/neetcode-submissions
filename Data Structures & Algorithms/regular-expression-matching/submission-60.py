class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        print = lambda *args, **kwargs: None
        m = len(s)
        n = len(p)
        
        dp = [[False for _ in range(n + 1)] for _ in range(m + 1)]
        dp[m][n] = True

        for j in range(n - 1, -1, -2):
            if p[j] != '*':
                break
            dp[m][j - 1] = True

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                match = s[i] == p[j] or p[j] == '.'

                if j + 1 < n and p[j + 1] == '*':
                    if dp[i][j + 2]:
                        dp[i][j] = True
                        continue
                    
                    if match:
                        if dp[i + 1][j]:
                            dp[i][j] = True
                
                elif match:
                    if dp[i + 1][j + 1]:
                        dp[i][j] = True
     
        return dp[0][0]

