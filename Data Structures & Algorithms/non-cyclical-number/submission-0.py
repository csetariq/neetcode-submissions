class Solution:
    def isHappy(self, n: int) -> bool:
        def sum_square(num):
            res = 0
            while num:
                lsd = num % 10
                res += lsd * lsd
                num = num // 10
            return res
        
        slow, fast = n, n
        while True:
            slow = sum_square(slow)
            fast = sum_square(sum_square(fast))

            if slow == fast:
                break
        
        return slow == 1
