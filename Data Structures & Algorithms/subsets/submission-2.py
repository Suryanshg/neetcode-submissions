class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []

        def dfs(i):
            # Base Case:
            if i >= len(nums):
                result.append(subset.copy())
                return
            
            # Choose to include element @ i and explore from next element
            subset.append(nums[i])
            dfs(i + 1)

            # Choose to not include element @ i and explore from next element
            subset.pop()
            dfs(i + 1)
            
        dfs(0)

        return result