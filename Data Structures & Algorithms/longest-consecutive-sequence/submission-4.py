class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)

        res = 0
        for num in nums:
            if num - 1 not in num_set:
                run = 1
                for i in range(num + 1, num + len(nums)):
                    if i not in num_set:
                        break
                    
                    run += 1
                res = max(res, run)
        
        return res