class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        count = [0] * 1001

        for h in hand:
            count[h] += 1
        
        while True:
            i = 0
            while i < len(count) and count[i] == 0:
                i += 1
            
            if i == len(count):
                break
            
            t = 0
            while t < groupSize:
                if count[i] == 0 or i >= len(count):
                    return False
                count[i] -= 1
                i += 1
                t += 1
        
        return True
