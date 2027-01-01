class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        res = []
        path = []
        def backtrack(i, t):
            if t == 0:
                res.append(path.copy())
                return
            
            if i >= len(candidates):
                return
            
            if (candidates[i] <= t):
                path.append(candidates[i])
                backtrack(i + 1, t - candidates[i])
                path.pop()

            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1    
            backtrack(i + 1, t)
        
        backtrack(0, target)

        return res
