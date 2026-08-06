class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        V = E = len(edges)
        par = [x for x in range(V + 1)]
        rank = [0] * (V + 1)

        def find(x):
            if par[x] == x:
                return x
            else:
                par[x] = find(par[x])
                return par[x]
        
        def union(x, y):
            par_x, par_y = find(x), find(y)

            if rank[par_y] > rank[par_x]:
                rank[par_y] += rank[par_x]
                par[par_x] = par_y
            else:
                rank[par_x] += rank[par_y]
                par[par_y] = par_x
            
            return par_x == par_y
        
        for u, v in edges:
            if union(u, v):
                return [u, v]