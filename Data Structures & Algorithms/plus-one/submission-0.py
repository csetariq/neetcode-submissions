class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        res = []
        carry = 0
        i = len(digits) - 1
        while i >= 0 or carry:
            total = carry
            if i >= 0:
                total += digits[i]
            
            if i == len(digits) - 1:
                total += 1
            
            res.append(total % 10)
            carry = total // 10

            i -= 1
        
        return res[::-1]
