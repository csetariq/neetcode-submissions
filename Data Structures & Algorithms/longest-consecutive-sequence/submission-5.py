class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)

        res = 0
        for num in nums:
            if num - 1 not in num_set:
                run = 0
                curr = num
                while curr in num_set:
                    curr += 1
                    run += 1
                res = max(res, run)
        
        return res