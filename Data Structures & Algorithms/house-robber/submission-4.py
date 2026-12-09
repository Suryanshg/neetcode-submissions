class Solution:
    def rob(self, nums: List[int]) -> int:
        # DP
        # state: from house i, how to maximize amount of money to rob 
        # choices: either skip and rob next one or rob this and move to next to next
        # gain of each choice: 
        # any small state for recursion: skip and rob(i + 1) or rob now and i + 2
        # how to combine: take max of skip and rob
        # base case:

        dp = [0 for _ in range(len(nums) + 2)]

        for i in range(len(nums) - 1, -1 , -1):
            dp[i] = max(dp[i + 1], nums[i] + dp[i + 2])
        
        return dp[0]