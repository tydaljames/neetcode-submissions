class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        print = lambda *args, **kwargs: None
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
                if i >= 0 and (s[i] == p[j] or p[j] == '.'):
                    print("matched")
                    if dp[i + 1][j + 1]:
                        dp[i][j] = True

                elif p[j] == '*':
                    print("starry", i, j)
                    j -= 1
                    k = i
                    # if dp[i + 1][j + 2]:
                    #     dp[i + 1][j] = True
                    if dp[i][j + 2]:
                        print("**slammed it down to it**", i, j)
                        dp[i][j] = True
                    
                    while k >= 0 and (p[j] == '.' or s[k] == p[j]):
                        print(s[k], k, p[j], j)

                        if dp[k + 1][j]:
                            print("hit it", k, j, dp[k + 1][j + 2])
                            dp[k][j] = True
                            # print(dp[k][j], dp)
                        k -= 1

                # else:
                #     break

                print(dp, i, j)

     
        print(dp, i, j)
        return dp[0][0]

