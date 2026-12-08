class Solution:
    def rob(self, nums: List[int]) -> int:
        nxt1 = 0
        nxt2 = 0

        for i in range(len(nums) - 1, -1, -1):
            tmp = nxt1
            nxt1 = max(nxt1, nums[i] + nxt2)
            nxt2 = tmp
        return nxt1