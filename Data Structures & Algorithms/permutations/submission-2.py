class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        used = [False] * len(nums)

        res, path = [], []
        def backtrack(i):
            if i == len(nums):
                res.append(path.copy())
                return
            
            for j in range(len(nums)):
                if not used[j]:
                    used[j] = True
                    path.append(nums[j])
                    backtrack(i + 1)
                    path.pop()
                    used[j] = False

        backtrack(0)

        return res
