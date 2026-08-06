class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()

        def dfs(i, c, total):
            if total == target:
                res.append(c.copy())
                return
            
            if total > target or i == len(candidates):
                return
            
            c.append(candidates[i])
            dfs(i + 1, c, total + candidates[i])
            c.pop()

            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            dfs(i + 1, c, total)
        
        dfs(0, [], 0)

        return res
        