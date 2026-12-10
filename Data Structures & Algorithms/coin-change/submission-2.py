class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # state? -> estimate f(amount) = min coins needed from available denomination to achieve amount
        # choices and their conditions? -> chose a denomination and find f(amount - denomination) and the take min of all
        # base case? -> f(0) = 0, f(amount < 0) = inf
        cache = {}

        def f(amount):
            if amount == 0:
                return 0

            if amount < 0:
                return float('inf')

            if amount in cache:
                return cache[amount]

            cache[amount] = min(1 + f(amount - d) for d in coins)
            return cache[amount]


        result = f(amount)
        if result == float('inf'):
            return -1
        return result