from functools import cache
class Solution:
    def climbStairs(self, n: int) -> int:
        @cache
        def _climbingStairs(i):

            if i > n:
                return 0

            if i == n:
                return 1

            return _climbingStairs(i+1) + _climbingStairs(i+2)

        return _climbingStairs(0)
            