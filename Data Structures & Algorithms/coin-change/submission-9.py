class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # state: dp[a] = min # of coins needed to achieve amount a 
        # choices: choose from any denomination from the coins
        # recurrence: dp[a] = min(1 + dp[a - d] for d in coins)
        # base case: dp[0] = 0, dp[*] = float("inf")

        dp = [float("inf") for _ in range(amount + 1)]
        dp[0] = 0
        for a in range(1, amount + 1):
            for d in coins:
                if a - d >= 0:
                    dp[a] = min(dp[a], 1 + dp[a - d])
                    
        if dp[amount] == float("inf"):
            return -1
        return dp[amount]