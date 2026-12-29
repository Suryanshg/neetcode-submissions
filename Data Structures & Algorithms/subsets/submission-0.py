class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []

        def dfs(nums):
            result.append(subset.copy())

            if len(nums) == 0:
                return
            
            for i in range(len(nums)):
                subset.append(nums[i])
                dfs(nums[i + 1:])
                subset.pop()

            
        dfs(nums)

        return result