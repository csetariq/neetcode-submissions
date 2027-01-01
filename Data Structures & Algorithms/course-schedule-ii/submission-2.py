class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        adj = [[] for _ in range(numCourses)]
        ind = [0] * numCourses

        for v, u in prerequisites:
            adj[u].append(v)
            ind[v] += 1
        
        q = deque(u for u in range(numCourses) if not ind[u])

        order = []
        while q:
            u = q.popleft()

            order.append(u)

            for v in adj[u]:
                ind[v] -= 1
                if not ind[v]:
                    q.append(v)
            
        return order if len(order) == numCourses else []
