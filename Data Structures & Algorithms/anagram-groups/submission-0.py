class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        r = defaultdict(list)
        for s in strs:
            h = self.sloppy_hash(s)
            r[h].append(s)
        
        return r.values()

    def sloppy_hash(self, s):
        f = [0] * 26
        for c in s:
            f[ord(c) - ord('a')] += 1

        h = 0;
        for i in range(len(f)):
            h = h * 31 + f[i]
        
        return h