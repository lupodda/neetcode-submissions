from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        l = len(nums)

        if l == 1:
            return nums[0]

        @cache
        def _rob(i, end):
            if i >= end:
                return 0
            
            return max(nums[i]+_rob(i+2, end), _rob(i+1, end))
            
        return max(_rob(0, l-1), _rob(1, l))
        