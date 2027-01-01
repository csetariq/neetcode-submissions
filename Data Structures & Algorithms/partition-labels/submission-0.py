class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_occ = [-1] * 26

        for index, char in enumerate(s):
            last_occ[ord(char) - ord("a")] = index

        res = []
        curr_start, curr_end = 0, 0
        for i in range(len(s)):
            curr_end = max(curr_end, last_occ[ord(s[i]) - ord("a")])

            if curr_end == i:
                res.append(curr_end - curr_start + 1)
                curr_start, curr_end = i + 1, i + 1
        
        return res
        