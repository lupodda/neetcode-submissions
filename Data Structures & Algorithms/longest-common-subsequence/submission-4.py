from functools import cache
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        @cache
        def _longestCommonSubsequence(id1, id2):

            if id1 == len(text1) or id2 == len(text2):
                return 0

            if text1[id1] == text2[id2]:
                return 1 + _longestCommonSubsequence(id1+1,id2+1)
            else:
                return max(_longestCommonSubsequence(id1+1,id2),  _longestCommonSubsequence(id1,id2+1))

        return _longestCommonSubsequence(0,0)