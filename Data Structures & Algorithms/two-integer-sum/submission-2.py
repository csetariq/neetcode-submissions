class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pos = {}

        for i in range(len(nums)):
            lookup = target - nums[i]

            if lookup in pos:
                return [pos[lookup], i]
            
            pos[nums[i]] = i
        
        return [-1, -1]