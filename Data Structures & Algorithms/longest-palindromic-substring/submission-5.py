from functools import cache
class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        def checkAroundCenter(l, r):
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
            return l+1, r

        longest = 0
        for i in range(n):
            for i0 in [0,1]:
                l, r = checkAroundCenter(i, i+i0)
                if r-l > longest:
                    longest = r-l
                    start, end = l, r
        
        return s[start:end]


