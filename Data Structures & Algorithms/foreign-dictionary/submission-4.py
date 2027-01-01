class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        alphabet = set(char for word in words for char in word)

        adj = {char: [] for char in alphabet}
        ind = {char: 0 for char in alphabet}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]

            if w1.startswith(w2) and len(w1) > len(w2):
                return ""
            
            for j in range(min(len(w1), len(w2))):
                if w1[j] != w2[j]:
                    adj[w1[j]].append(w2[j])
                    ind[w2[j]] += 1
                    break
        
        res = []
        q = deque(char for char in ind if not ind[char])
        while q:
            u = q.popleft()
            res.append(u)

            for v in adj[u]:
                ind[v] -= 1
                if not ind[v]:
                    q.append(v)
        
        return "".join(res) if len(res) == len(alphabet) else ""
