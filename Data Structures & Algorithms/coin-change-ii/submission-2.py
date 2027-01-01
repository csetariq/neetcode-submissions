class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = [[-1] * (amount + 1) for _ in range(len(coins))]

        def f(start, remaining):
            if remaining == 0:
                return 1

            if memo[start][remaining] != -1:
                return memo[start][remaining]

            ways = 0
            for i in range(start, len(coins)):
                if remaining - coins[i] >= 0:
                    ways += f(i, remaining - coins[i])
            memo[start][remaining] = ways
            return ways
        
        return f(0, amount)
