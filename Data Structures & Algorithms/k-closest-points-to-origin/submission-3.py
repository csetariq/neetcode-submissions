class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []

        for i in range(k):
            a, b = points[i]
            heapq.heappush_max(max_heap, (a * a + b * b, points[i]))
        
        for i in range(k, len(points)):
            a, b = points[i]
            heapq.heappushpop_max(max_heap, (a * a + b * b, points[i]))
        
        return [point for _, point in max_heap]
