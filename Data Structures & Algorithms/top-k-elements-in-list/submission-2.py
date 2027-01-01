class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        for num in nums:
            count[num] += 1
        
        max_heap = []
        for num, freq in count.items():
            heapq.heappush_max(max_heap, (freq, num))
        
        res = []
        i = 0
        while i < k:
            res.append(heapq.heappop_max(max_heap)[1])
            i += 1
            
        return res
