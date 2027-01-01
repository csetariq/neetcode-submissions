class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1
        
        bucket = [[] for _ in range(len(nums) + 1)]

        for num, count in freq.items():
            bucket[count].append(num)
        
        res = []
        i = len(nums)
        while i > 0 and k > len(res):
            for num in bucket[i]:
                if k > len(res):
                    res.append(num)
            i -= 1
        
        return res