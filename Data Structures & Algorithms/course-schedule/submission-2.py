class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        ind = [0] * numCourses

        for v, u in prerequisites:
            adj[u].append(v)
            ind[v] += 1
        
        processed = 0
        q = deque(u for u in range(numCourses) if not ind[u])
        while q:
            u = q.popleft()

            for v in adj[u]:
                ind[v] -= 1
                if not ind[v]:
                    q.append(v)
            
            processed += 1
        
        return processed == numCourses
        