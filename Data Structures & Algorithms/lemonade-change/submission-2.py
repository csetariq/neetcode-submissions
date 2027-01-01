class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        tens, fives = 0, 0
        for bill in bills:
            if bill == 5:
                fives += 1
            elif bill == 10:
                tens += 1

            balance = bill - 5

            if balance >= 10 and tens > 0:
                balance -= 10
                tens -= 1
            while balance >= 5 and fives > 0:
                balance -= 5
                fives -= 1
            
            if balance:
                return False
        
        return True
