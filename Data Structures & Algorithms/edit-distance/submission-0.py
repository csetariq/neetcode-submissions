class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n, m = len(word1), len(word2)
        def f(i, j):
            if i < 0:
                return j + 1
            if j < 0:
                return i + 1

            if word1[i] == word2[j]:
                return 0 + f(i - 1, j - 1)
            
            ins = f(i, j - 1)
            rem = f(i - 1, j)
            rep = f(i - 1, j - 1)

            return 1 + min(ins, rem, rep)
        
        return f(n - 1, m - 1)
        