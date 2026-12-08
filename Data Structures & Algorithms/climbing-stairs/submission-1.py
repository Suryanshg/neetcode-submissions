class Solution:
    def climbStairs(self, n: int) -> int:
        cache = {1: 1, 2: 2}

        def recurse(n):
            if n in cache:
                return cache[n]
            
            cache[n] = recurse(n - 1) + recurse(n - 2)

            return cache[n]
        
        return recurse(n)


        