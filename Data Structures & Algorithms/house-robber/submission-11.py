class Solution:
    def rob(self, nums: List[int]) -> int:
        dp1 = 0
        dp2 = 0
        res = 0
        l = len(nums)

        for i in range(l-1, -1, -1):
            res = max(nums[i]+dp2, dp1)
            dp2 = dp1
            dp1 = res

        return res