class Solution:
    def countVowelPermutation(self, n: int) -> int:
        # state: dp[i][prev] -> different ways to have i-length string based on prev
        # choices: Any char from vowels based on the rules
        # recurrence: dp[i][prev] = sum(dp[i - 1][c] for c in next_vowel[prev])
        # base case: dp[0][*] = 1

        MOD = 10**9 + 7

        next_vowel = {
            "": ['a', 'e', 'i', 'o', 'u'],
            'a': ['e'],
            'e': ['a', 'i'],
            'i': ['a', 'e', 'o', 'u'],
            'o': ['i', 'u'],
            'u': ['a']
        }

        dp = [{v: 0 for v in next_vowel} for _ in range(n + 1)]
        
        dp[0] = {v: 1 for v in next_vowel}

        for i in range(1, n + 1):
            for prev in next_vowel:
                dp[i][prev] = sum(dp[i - 1][c] for c in next_vowel[prev]) % MOD

        return dp[n][""]
