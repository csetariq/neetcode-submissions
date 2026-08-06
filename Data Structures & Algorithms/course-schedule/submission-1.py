class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree = [0] * numCourses
        adj = [[] for i in range(numCourses)]
        
        for src, dep in prerequisites:
            indegree[dep] += 1
            adj[src].append(dep)

        q = deque()
        for crs in range(numCourses):
            if indegree[crs] == 0:
                q.append(crs)
        
        topoSort = []
        while q:
            crs = q.popleft()
            for dep in adj[crs]:
                indegree[dep] -= 1
                if indegree[dep] == 0:
                    q.append(dep)
            topoSort.append(crs)
        
        return len(topoSort) == numCourses