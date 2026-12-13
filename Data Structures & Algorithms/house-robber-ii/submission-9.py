class Solution:
    def rob(self, nums: List[int]) -> int:

        l = len(nums)
        
        if l == 1:
            return nums[0]

        def _rob(start, end):
            dp1 = 0
            dp2 = 0
            res = 0
            for i in range(end,start,-1):
                res = max(nums[i]+dp2, dp1)
                dp2 = dp1
                dp1 = res

            return res

        return max(_rob(-1, l-2), _rob(0,l-1))
        