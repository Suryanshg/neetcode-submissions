class Solution:
    def countVowelPermutation(self, n: int) -> int:
        # state: dp[i, prev] = # of ways to add i more letters, given last letter was prev
        # choice and conditions: at each step, we choose one from a,e,i,o,u depending on the rules
        # recurrence: dp[i, prev] = sum(dp[i - 1, c] for c in next_chars[prev])
        # base case: dp[0, *] = 1

        MOD = 10**9 + 7

        next_chars = {
            '': ['a', 'e', 'i', 'o', 'u'],
            'a': ['e'],
            'e': ['a', 'i'],
            'i': ['a', 'e', 'o', 'u'],
            'o': ['i', 'u'],
            'u': ['a']
        }

        dp = [{ch: 0 for ch in next_chars} for _ in range(n + 1)]
        dp[0] = {ch: 1 for ch in next_chars}

        for i in range(1, n + 1):
            for prev in next_chars:
                dp[i][prev] = sum(dp[i - 1][c] for c in next_chars[prev]) % MOD
        

        return dp[n][''] % MOD
        
