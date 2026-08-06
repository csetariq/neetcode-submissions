class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        m = [[-1] * (amount + 1) for _ in range(n)]

        def f(i, k):
            if i == 0:
                return int(k % coins[0] == 0)
            if m[i][k] != -1:
                return m[i][k]

            drop = f(i - 1, k)
            pick = 0
            if coins[i] <= k:
                pick = f(i, k - coins[i])
            
            m[i][k] = pick + drop
            return m[i][k]
        
        return f(len(coins) - 1, amount)
