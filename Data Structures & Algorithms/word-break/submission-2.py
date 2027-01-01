class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        L = max(len(word) for word in wordDict)
        wordSet = set(wordDict)

        memo = [None] * len(s)

        def f(i):
            if i == len(s):
                return True

            if not memo[i] is None:
                return memo[i]

            res = False
            for j in range(i + 1, min(i + L + 1, len(s) + 1)):
                if s[i : j] in wordSet:
                    if f(j):
                        memo[i] = True
                        res = True
            
            memo[i] = res
            return res
        
        return f(0)
