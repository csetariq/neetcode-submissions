class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for i in range(len(nums) + 1)]

        count = defaultdict(int)
        for n in nums:
            count[n] += 1
        
        for n, c in count.items():
            freq[c].append(n)
        
        ans = []
        for i in range(len(nums), 0, -1):
            for e in freq[i]:
                ans.append(e)
                if len(ans) == k:
                    return ans
