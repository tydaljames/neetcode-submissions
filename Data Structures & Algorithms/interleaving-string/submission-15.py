class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        l1 = len(s1)
        l2 = len(s2)
        l3 = len(s3)

        if l1 + l2 != l3:
            return False

        memo = [[-1 for _ in range(l2 + 1)] for _ in range(l1 + 1)]

        def dfs(i1, i2, i3):
            if i3 >= l3:
                return True

            if memo[i1][i2] != -1:
                return memo[i1][i2] 

            result = False
            
            # if i1 < l1 and s1[i1] == s3[i3] and i2 < l2 and s2[i2] == s3[i3]:
            #     memo[i1][i2] = dfs(i1 + 1, i2, i3 + 1) or dfs(i1, i2 + 1, i3 + 1)
            
            if i1 < l1 and s1[i1] == s3[i3]:
                result = dfs(i1 + 1, i2, i3 + 1)

            if not result and i2 < l2 and s2[i2] == s3[i3]:
                result = dfs(i1, i2 + 1, i3 + 1)

            memo[i1][i2] = result

            return memo[i1][i2]


        return dfs(0, 0, 0)
            

      
