class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        for num in nums:
            count[num] += 1
        
        min_heap = []
        for num, freq in count.items():
            if len(min_heap) == k:
                heapq.heappushpop(min_heap, (freq, num))
            else:
                heapq.heappush(min_heap, (freq, num))
        
        return [num for freq, num in min_heap]