class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)

        for index, num in enumerate(nums):
            n ^= index
            n ^= num
        
        return n
        