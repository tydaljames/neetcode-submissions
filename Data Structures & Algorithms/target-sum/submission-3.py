class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        memo = {}
        # memo = [[-1 for _ in range(100000)] for _ in range(n)]

        def dfs(i, total):
            # print(i, total)
            if i >= n:
                return 1 if total == 0 else 0
            # if total == 0:
            #     return 1

            if (i, total) in memo:
                return memo[(i, total)]

            memo[(i, total)] = dfs(i + 1, total + nums[i]) + dfs(i + 1, total - nums[i])
            return memo[(i, total)]


        return dfs(0, target)
