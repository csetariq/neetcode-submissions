class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = [0] * 26
        for task in tasks:
            count[ord(task) - ord("A")] += 1
        
        max_heap = [frequency for ordinal, frequency in enumerate(count) if frequency]
        heapq.heapify_max(max_heap)

        q = deque()

        cycle = 0
        while max_heap or q:
            cycle += 1

            if max_heap:
                frequency = heapq.heappop_max(max_heap) - 1
                if frequency:
                    q.append((cycle + n, frequency))

            if q and q[0][0] == cycle:
                heapq.heappush_max(max_heap, q.popleft()[1])
        
        return cycle
