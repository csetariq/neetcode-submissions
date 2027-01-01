class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)

        memo = [[-1] * (amount + 1) for _ in range(n)]

        def f(start, remaining):
            if start == n or remaining < 0:
                return 0
            if remaining == 0:
                return 1
            
            if memo[start][remaining] != -1:
                return memo[start][remaining]

            take = f(start, remaining - coins[start])
            skip = f(start + 1, remaining)

            memo[start][remaining] = take + skip
            return take + skip
        
        return f(0, amount)
