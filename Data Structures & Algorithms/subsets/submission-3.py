class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []

        def dfs(i):
            # Base case, when no nums left and all routes are explored
            # Append the current subset
            if i >= len(nums):
                result.append(subset.copy())
                return
            
            # Choose nums[i] and explore
            subset.append(nums[i])
            dfs(i + 1) # Explore from i + 1

            # Do not choose nums[i] and explore
            subset.pop()
            dfs(i + 1) # Explore from i + 1
        
        dfs(0)

        return result 