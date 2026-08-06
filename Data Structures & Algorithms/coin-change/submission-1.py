class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [-1] * (amount + 1)

        def f(s):
            if s == 0:
                return 0

            if dp[s] != -1:
                return dp[s]

            min_change = None
            for c in coins:
                if c <= s:
                    sub = f(s - c)
                    if sub is not None:
                        min_change = (1 + sub) if min_change is None else min(min_change, 1 + sub)
            dp[s] = min_change
            return dp[s]
        
        ans = f(amount)
        return -1 if ans is None else ans
