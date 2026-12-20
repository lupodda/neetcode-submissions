class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        n_palindrom = 0
        def checkAroundCenter(l,r):
            nonlocal n_palindrom
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
                n_palindrom += 1
        
        for i in range(n):
            for i0 in [0,1]:
                checkAroundCenter(i, i+i0)

        return n_palindrom