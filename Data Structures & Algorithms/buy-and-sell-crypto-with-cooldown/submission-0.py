class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        memo = [[-1 for _ in range(2)] for _ in range(n)]

        def profit(i, coin):
            if i >= n:
                return 0

            if memo[i][coin] != -1:
                return memo[i][coin]

            price = prices[i]

            if coin:
                memo[i][coin] = profit(i + 2, False) + price
            else:
                memo[i][coin] = profit(i + 1, True) - price

            memo[i][coin] = max(profit(i + 1, coin), memo[i][coin])
            return memo[i][coin]

        return profit(0, False)


