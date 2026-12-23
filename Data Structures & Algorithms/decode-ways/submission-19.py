from functools import cache

class Solution:
    def numDecodings(self, s: str) -> int:
        @cache
        def _numDecodings(i):
            ways = 0
            if i == len(s):
                return 1
            
            if s[i] == "0":
                return 0
            
            ways += _numDecodings(i+1)

            if i+2 <= len(s) and int(s[i:i+2]) <= 26:
                ways += _numDecodings(i+2)
            
            return ways
        
        return _numDecodings(0)

        #MAIN TAKEWAYS
        # Always check the bounderies and also the types
        # remeber to check for a 2 digits number i ca use the i+2 index but checking if it is in the bounderies

        #time & space complexity
        # time: O(n)
        # Space: O(n)
        


            
            
        