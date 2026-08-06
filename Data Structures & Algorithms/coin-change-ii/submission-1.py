class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)

        t = [[0] * (amount + 1) for _ in range(n)]

        for k in range(amount + 1):
            t[0][k] = int(k % coins[0] == 0)
        
        for i in range(1, n):
            for k in range(amount + 1):
                drop = t[i - 1][k]
                pick = 0
                if coins[i] <= k:
                    pick = t[i][k - coins[i]]
                
                t[i][k] = pick + drop
        
        return t[n - 1][k]
