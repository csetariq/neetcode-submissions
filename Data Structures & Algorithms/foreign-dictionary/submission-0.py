class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        if not words:
            return ""
        
        present = [False] * 26
        for word in words:
            for c in word:
                present[ord(c) - ord("a")] = True
        
        total_unique = sum(present)

        adj = [[] for _ in range(26)]
        ind = [0] * 26

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            min_len = min(len(w1), len(w2))

            if len(w1) > len(w2) and w1.startswith(w2):
                return ""

            for j in range(min_len):
                if w1[j] != w2[j]:
                    u = ord(w1[j]) - ord("a")
                    v = ord(w2[j]) - ord("a")
                    adj[u].append(v)
                    ind[v] += 1
                    break
        
        q = deque([u for u in range(26) if present[u] and not ind[u]])

        res = []
        while q:
            u = q.popleft()
            res.append(chr(ord("a") + u))

            for v in adj[u]:
                ind[v] -= 1
                if not ind[v]:
                    q.append(v)
        
        return "".join(res) if len(res) == total_unique else ""
