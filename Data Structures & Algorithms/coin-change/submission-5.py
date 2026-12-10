class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # state? -> estimate f(amount) = min coins needed from available denomination to achieve amount
        # choices and their conditions? -> chose a denomination and find f(amount - denomination) and the take min of all
        # base case? -> f(0) = 0, f(amount < 0) = inf
        
        # dp[a] -> min coins needed to achieve amount a
        # dp[a] = min(1 + dp[a - d] for d in coins), its lower index so we loop forward
        # dp[0] = 0, all else start from "inf"

        dp = [float("inf") for _ in range(amount + 1)]
        dp[0] = 0
        for a in range(1, amount + 1):
            for d in coins:
                if a - d >= 0:
                    dp[a] = min(dp[a], 1 + dp[a - d])

        if dp[amount] == float("inf"):
            return -1
        return dp[amount]