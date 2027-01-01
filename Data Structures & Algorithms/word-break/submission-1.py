class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        L = max(len(word) for word in wordDict)
        wordSet = set(wordDict)

        memo = [None] * len(s)

        def f(i):
            if i == len(s):
                return True

            if memo[i] is not None:
                return memo[i]

            res = False
            for j in range(1, L + 1):
                if i + j <= len(s) and s[i : i + j] in wordSet:
                    res |= f(i + j)
            
            memo[i] = res
            return res
        
        return f(0)
