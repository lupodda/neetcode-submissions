from functools import cache
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #[1,3,100,0,4]
        i = 0
        limit = len(prices)-1
        
        @cache
        def _maxProfit(i, buying):
            if i > limit:
                return 0
            
            if buying:
                #either I buy or I wait
                return max(_maxProfit(i+1, False) - prices[i], _maxProfit(i+1, True))
            else:
                #either I sell or I wait
                return max(prices[i]+_maxProfit(i+2, True), _maxProfit(i+1, False))

        return _maxProfit(i, True)
