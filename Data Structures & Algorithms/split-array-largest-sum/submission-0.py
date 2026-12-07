class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        
        def can_split(largest_sum):
            current_sum = 0
            num_subarrays = 0

            for n in nums:
                current_sum += n
                if current_sum > largest_sum:
                    num_subarrays += 1
                    current_sum = n

            num_subarrays += 1
            
            return num_subarrays <= k


        l = max(nums)
        r = sum(nums)
        result = r
        while l <= r:
            mid = (l + r) // 2
            if can_split(mid):
                result = mid
                r = mid - 1
            else:
                l = mid + 1
        
        return result