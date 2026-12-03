class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [[0 for _ in range(2)] for _ in range(n + 2)]

        for i in range(n - 1, -1, -1):
            price = prices[i]

            buy = dp[i + 1][True] - prices[i]
            skip = dp[i + 1][False]
            dp[i][False] = max(buy, skip)

            sell = dp[i + 2][False] + prices[i]
            skip = dp[i + 1][True]
            dp[i][True] = max(sell, skip)


        return dp[0][False]       