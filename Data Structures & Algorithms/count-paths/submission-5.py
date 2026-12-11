from functools import cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        @cache
        def _uniquePaths(r,c):
            if r == 0 and c == 0:
                return 1
            
            if r == -1 or c == -1:
                return 0
            
            return _uniquePaths(r-1, c) + _uniquePaths(r, c-1)
        
        return _uniquePaths(m-1, n-1)