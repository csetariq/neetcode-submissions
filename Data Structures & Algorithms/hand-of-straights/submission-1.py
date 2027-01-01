class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)

        for card in sorted(count):
            groups = count[card]
            if groups == 0:
                continue
            
            for offset in range(1, groupSize):
                nxt = card + offset
                if count[nxt] < groups:
                    return False
                count[nxt] -= groups
        
        return True
