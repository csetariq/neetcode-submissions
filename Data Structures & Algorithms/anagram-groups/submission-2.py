class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def histogram(s):
            frequency = [0] * 26
            for c in s:
                frequency[ord(c) - ord("a")] += 1
            
            return tuple(frequency)
        
        group = {}

        for s in strs:
            key = histogram(s)
            if key not in group:
                group[key] = []
            
            group[key].append(s)
        
        return list(group.values())
