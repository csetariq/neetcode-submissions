class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        sum = 0
        for n in nums:
            sum += n
        
        if sum % 2:
            return False

        def subset_sum(sum):
            N = len(nums)
            W = sum

            t = [[False] * (W + 1) for _ in range(N + 1)]
            t[0][0] = True

            for n in range(N + 1):
                for w in range(W + 1):
                    if w == 0:
                        t[n][w] = True
                        continue
                    
                    t[n][w] = t[n - 1][w]
                    if nums[n - 1] <= w:
                        t[n][w] = t[n][w] or t[n - 1][w - nums[n - 1]]
            
            return t[N][W]
        
        return subset_sum(sum // 2)
