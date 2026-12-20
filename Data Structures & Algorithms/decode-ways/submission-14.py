class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        res = 0
        dp1 = 1
        dp2 = 0

        for i in range(n-1,-1,-1):
            res = 0

            if s[i] != "0":
                res = dp1
                                
            if i+1<n and 10 <= int(s[i:i+2]) <= 26:
                res += dp2
            
            dp2 = dp1
            dp1 = res
        
        return res