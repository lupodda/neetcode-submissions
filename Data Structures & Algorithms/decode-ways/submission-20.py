class Solution:
    def numDecodings(self, s: str) -> int:
        dp1 = 1
        dp2 = 0 
        ways = 0

        for i in range(len(s)-1, -1, -1):
            ways = 0
            if s[i] == "0":
                dp2 = dp1
                dp1 = 0
                continue

            ways += dp1
            if i <= len(s)-2 and int(s[i:i+2]) <= 26:
                ways += dp2
            
            dp2 = dp1
            dp1 = ways

        return ways