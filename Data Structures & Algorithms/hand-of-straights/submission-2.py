from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        freq = Counter(hand)
        hand.sort()

        for card in hand:
            if freq[card] == 0:
                continue
            
            for j in range(groupSize):
                if freq[card+j] == 0:
                    return False
                    
                freq[card+j] -= 1

        return True
        