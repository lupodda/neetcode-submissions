class Solution:
    def climbStairs(self, n: int) -> int:
        dp1 = 1
        dp2 = 0

        for i in range(n-1, -1, -1):
            ways = 0
            ways += dp1 + dp2

            dp2 = dp1
            dp1 = ways
        return ways
            