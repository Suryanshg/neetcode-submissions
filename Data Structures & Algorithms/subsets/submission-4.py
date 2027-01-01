class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []

        def dfs(i):
            # Base Case
            if i >= len(nums):
                result.append(subset.copy())
                return

            # Choose nums[i] and explore
            subset.append(nums[i])
            dfs(i + 1)

            # Exclude nums[i] and explore
            subset.pop()
            dfs(i + 1)
            


        dfs(0)


        return result

