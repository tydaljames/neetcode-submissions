class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m = len(s)
        n = len(p)
        
        memo = [[-1 for _ in range(n)] for _ in range(m)]

        def dfs(i, j):
            if i == m and j == n:
                return True
            if j == n:
                return False
            if i == m:
                while j + 1 < n and p[j + 1] == "*":
                    j += 2
                if j == n:
                    return True
                return False

            if memo[i][j] != -1:
                return memo[i][j]

            # memo[i][j] = False
            if j + 1 < n and p[j + 1] == "*":
                k = i
                if dfs(k, j + 2):
                    memo[i][j] = True
                    return memo[i][j]

                while k < m and (p[j] == "." or s[k] == p[j]):
                    if dfs(k + 1, j + 2):
                        memo[i][j] = True
                        return memo[i][j]
                    k += 1


            elif s[i] == p[j] or p[j] == ".":
                if dfs(i + 1, j + 1):
                    memo[i][j] = True
                    return memo[i][j]

            memo[i][j] = False
            return memo[i][j]


        return dfs(0, 0)