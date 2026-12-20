from functools import cache
class Solution:
    def numDecodings(self, s: str) -> int:
        # using ord to map the numbers in to stings
        # using chr to map numbers into characters
        # count the valid groups
        # either I split in single characters
        # or I try to group them inn at most pairs and numbers less than 27
        # if i find an invalid group i have discard the whole split (not really optimal)
        # careful that if there is a 0 it has to be grouped because i don't have a 0 char
        # in principle we could use dynamic programming
        @cache
        def _numDecodings(i): # i is the number of decodings up to the ith char
            decodings = 0
            if i == len(s):
                return 1

            if s[i] == "0":
                return 0

            if 10 <= int(s[i:i+2]) <= 26 and i+2 <= len(s):
                decodings += _numDecodings(i+2)
            
            decodings += _numDecodings(i+1) 
            
            return decodings
        
        return _numDecodings(0)
            



