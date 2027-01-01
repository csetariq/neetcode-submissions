class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = [[-1] * 2 for _ in range(len(prices))]

        def f(i, holding):
            if i >= len(prices):
                return 0

            if memo[i][holding] != - 1:
                return memo[i][holding]

            if holding:
                sell_now = prices[i] + f(i + 2, 1 - holding)
                do_nothing = f(i + 1, holding)
                memo[i][holding] = max(sell_now, do_nothing)
                return memo[i][holding]
            else:
                buy_now = -prices[i] + f(i + 1, 1 - holding)
                do_nothing = f(i + 1, holding)
                memo[i][holding] = max(buy_now, do_nothing)
                return memo[i][holding]
        
        return f(0, 0)
