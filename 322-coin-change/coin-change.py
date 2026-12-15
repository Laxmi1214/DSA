class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        
        dp = [[amount + 1] * (amount + 1) for _ in range(len(coins))]

        for i in range(len(coins)):
            dp[i][0] = 0
        
        for j in range(1, amount + 1):
            if j % coins[0] == 0:
                dp[0][j] = j // coins[0]

        for i in range(1, len(coins)):
            for j in range(1, amount + 1):

                if j < coins[i]:
                    dp[i][j] = dp[i - 1][j]
                
                else:
                    dp[i][j] = min(1 + dp[i][j - coins[i]], dp[i - 1][j])

        if dp[-1][-1] == amount + 1:
            return -1

        return dp[-1][-1]