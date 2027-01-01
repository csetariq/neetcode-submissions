class Solution:
    def jump(self, nums: List[int]) -> int:
        global_max, curr_jump_max = 0, 0

        jumps = 0
        for i in range(len(nums) - 1):
            global_max = max(global_max, i + nums[i])

            if i == curr_jump_max:
                curr_jump_max = global_max
                jumps += 1
        
        return jumps
