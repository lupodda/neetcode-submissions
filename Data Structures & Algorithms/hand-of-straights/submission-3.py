from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        #compute the frequences
        #sort hand
        # for all the elements if the freq is 0 it means i have already used it
        # if its freq is bigger check if i can build a group from it, if yes good if not return False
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
        