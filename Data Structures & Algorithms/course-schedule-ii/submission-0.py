class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = [0] * numCourses
        deps = {i:[] for i in range(numCourses)}

        for src, dep in prerequisites:
            indegree[src] += 1
            deps[dep].append(src)
        
        q = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        
        res = []
        while q:
            cur = q.popleft()
            for node in deps[cur]:
                indegree[node] -= 1
                if indegree[node] == 0:
                    q.append(node)
            res.append(cur)

        return res if len(res) == numCourses else []
