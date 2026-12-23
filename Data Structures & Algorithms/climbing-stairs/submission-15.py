from functools import cache
class Solution:
    def climbStairs(self, n: int) -> int:
        @cache
        def _climbingStairs(i):
            ways = 0

            if i > n:
                return 0

            if i == n:
                return 1
            
            ways += _climbingStairs(i+1)
            ways += _climbingStairs(i+2)

            return ways

        return _climbingStairs(0)
            