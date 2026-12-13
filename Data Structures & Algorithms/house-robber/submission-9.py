from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:

        @cache
        def _rob(i):
            if i >= len(nums):
                return 0
            
            return max(nums[i] + _rob(i+2), _rob(i+1))
            
        return _rob(0)
            

        