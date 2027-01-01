class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        max_heap = []
        res = []
        l = 0
        for r in range(len(nums)):
            if r >= k:
                l += 1
                while max_heap and max_heap[0][1] < l:
                    heapq.heappop_max(max_heap)
            
            heapq.heappush_max(max_heap, (nums[r], r))
            
            if r >= k - 1:
                res.append(max_heap[0][0])
        
        return res
