class Node():
    def __init__(self, val=1, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev


class Solution:
    def maxCoins(self, nums: List[int]) -> int: 
        n = len(nums)

        nums.append(1)
        nums.insert(0, 1)


        dp = [[0 for _ in range(n + 2)] for _ in range(n + 2)]

        for size in range(2, n + 3):
            for left in range(n + 2 - size):
                right = left + size
                # print(left, right, size)

                for i in range(left + 1, right):
                    balloon = nums[i]

                    pop = balloon * nums[left] * nums[right]
                    popleft = dp[left][i]
                    popright = dp[i][right]

                    dp[left][right] = max(pop + popleft + popright, dp[left][right])

                    # print(nums[left], nums[i], nums[right], " | ", pop, popleft, popright, " | ", dp[left][right], size)

                # return memo[left][right]


        # def dfs(left, right):
        #     if right - left == 1:
        #         return 0

        #     if memo[left][right] != -1:
        #         return memo[left][right]

        #     for i in range(left + 1, right):
        #         balloon = nums[i]

        #         pop = balloon * nums[left] * nums[right]
        #         popleft = dfs(left, i)
        #         popright = dfs(i, right)

        #         memo[left][right] = max(pop + popleft + popright, memo[left][right])

        #     return memo[left][right]

        # return dfs(0, n + 1)

        return dp[0][n + 1]

