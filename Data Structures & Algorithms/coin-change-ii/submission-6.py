class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        memo = [[-1 for _ in range(amount)] for _ in range(n)]



        def dfs(i, total):
            # print(i, total)
            if i >= n or total > amount:
                return 0
            if total == amount:
                return 1

            if memo[i][total] != -1:
                return memo[i][total]

            take = dfs(i, total + coins[i])
            skip = dfs(i + 1, total)

            memo[i][total] = take + skip
            return take + skip


        # print(seen)
        return dfs(0, 0)
                
            