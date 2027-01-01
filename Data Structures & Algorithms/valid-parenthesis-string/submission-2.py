class Solution:
    def checkValidString(self, s: str) -> bool:
        low, high = 0, 0

        for c in s:
            if c == "(":
                low += 1
                high += 1
            elif c == ")":
                high -= 1
                if high < 0:
                    return False
                else:
                    low = max(0, low - 1)
            else:
                high += 1
                low = max(0, low - 1)


        return low <= 0 <= high
