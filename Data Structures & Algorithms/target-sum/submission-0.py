class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        tot_sum = sum(nums)

        if (tot_sum - target) % 2:
            return 0

        target = abs(tot_sum - target) // 2
        
        n = len(nums)
        m = [[-1] * (target + 1) for _ in range(n)]

        def f(i, k):
            if i == 0:
                if nums[0] == 0 and k == 0:
                    return 2
                if k == 0:
                    return 1
                return int(nums[0] == k)

            if m[i][k] != -1:
                return m[i][k]

            drop = f(i - 1, k)
            pick = 0
            if nums[i] <= k:
                pick = f(i - 1, k - nums[i])
            
            m[i][k] = pick + drop
            return m[i][k]

        return f(n - 1, target)
