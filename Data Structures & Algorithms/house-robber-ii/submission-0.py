class Solution:
    def rob(self, nums: List[int]) -> int:

        def robber(start, end):
            rob_t2, rob_t1 = 0, 0

            for i in range(start, end):
                rob_temp = max(nums[i] + rob_t2, rob_t1)
                rob_t2 = rob_t1
                rob_t1 = rob_temp
            
            return rob_t1

        return max(nums[0], robber(0, len(nums) - 1), robber(1, len(nums)))
        