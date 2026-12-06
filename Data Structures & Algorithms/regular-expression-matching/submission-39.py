class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        # print = lambda *args, **kwargs: None
        m = len(s)
        n = len(p)
        
        dp = [[False for _ in range(n + 1)] for _ in range(m + 1)]
        dp[m][n] = True

        for j in range(n - 1, -1, -1):
            if p[j] != '*':
                break
            dp[m][j - 1] = True

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                print("~ ", i, j)

                if j + 1 < n and p[j + 1] == '*':
                    print("hit", i, j)
                    k = i
                    if dp[i][j + 2]:
                        dp[i][j] = True
                    
                    while k >= 0 and (p[j] == '.' or s[k] == p[j]):
                        print(i, j)
                        if dp[k + 1][j]:
                            dp[k][j] = True
                        k -= 1
                
                elif i >= 0 and (s[i] == p[j] or p[j] == '.'):
                    if dp[i + 1][j + 1]:
                        dp[i][j] = True
     
        return dp[0][0]

