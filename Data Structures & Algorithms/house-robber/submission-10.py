class Solution:
    def rob(self, nums: List[int]) -> int:
        l = len(nums)
        dp = [0]*(l+2)

        for i in range(l-1, -1, -1):
            dp[i] = max(nums[i]+dp[i+2], dp[i+1])

        return dp[0]

        #nums = [1,1,3,3]
        #dp   = [4,4,3,3,0,0]

