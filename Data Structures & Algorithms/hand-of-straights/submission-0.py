from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hand.sort()
        freq = Counter(hand)

        for i, card in enumerate(hand):
            if freq[card] > 0:
                for j in range(groupSize):
                    if freq[card+j] > 0:
                        freq[card+j] -= 1
                    else:
                        return False

        return True
            


        