class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        max_heap = stones.copy()
        heapq.heapify_max(max_heap)

        while len(max_heap) > 1:
            x, y = heapq.heappop_max(max_heap), heapq.heappop_max(max_heap)

            if x == y:
                continue
            
            heapq.heappush_max(max_heap, abs(x - y))
        
        return max_heap[0] if len(max_heap) else 0
