from functools import cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        @cache
        def _uniquePaths(i,j):
            if i == m-1 and j == n-1:
                return 1
            
            if i == m-1:
                return _uniquePaths(i,j+1)

            if j == n-1:
                return _uniquePaths(i+1,j) 

            return _uniquePaths(i+1,j) + _uniquePaths(i,j+1)

        return _uniquePaths(0,0)