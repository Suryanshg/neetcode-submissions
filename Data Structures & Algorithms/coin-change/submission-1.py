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
            
            fs = []
            for d in coins:
                if amount - d in cache:
                    fs.append(1 + cache[amount - d])
                else:
                    cache[amount - d] = f(amount - d)
                    fs.append(1 + cache[amount - d]) 
            return min(fs)

        result = f(amount)
        if result == float('inf'):
            return -1
        return result