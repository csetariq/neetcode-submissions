class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        tot_sum = sum(nums)

        if (tot_sum - target) % 2:
            return 0

        target = abs(tot_sum - target) // 2
        
        n = len(nums)

        t = [[0] * (target + 1) for _ in range(n)]

        if nums[0] <= target:
            t[0][nums[0]] = 1
        
        t[0][0] = 1 + int(nums[0] == 0)

        for i in range(1, n):
            for k in range(target + 1):
                drop = t[i - 1][k]
                pick = 0
                if nums[i] <= k:
                    pick = t[i - 1][k - nums[i]]
                
                t[i][k] = pick + drop
        
        return t[n - 1][target]
