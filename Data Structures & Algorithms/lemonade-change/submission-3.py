class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        tens, fives = 0, 0
        for bill in bills:
            if bill == 5:
                fives += 1
            elif bill == 10:
                tens, fives = tens + 1, fives - 1
            else:
                if tens > 0:
                    tens, fives = tens - 1, fives -1
                else:
                    fives -= 3
            if fives < 0:
                return False
        return True
