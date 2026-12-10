from functools import cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        @cache
        def _uniquePath(r,c):
            if r == 0 and c == 0:
                return 1
            
            if r < 0 or c < 0:
                return 0
            return _uniquePath(r-1,c)+_uniquePath(r,c-1)
       
        return _uniquePath(m-1, n-1)


        