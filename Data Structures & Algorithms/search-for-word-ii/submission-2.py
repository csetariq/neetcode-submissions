class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    DIRS = ((0, -1), (0, 1), (-1, 0), (1, 0))
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        m, n = len(board), len(board[0])

        res = []

        def dfs(r, c, parent):
            char = board[r][c]
            curr = parent.children[char]

            if curr.word:
                res.append(curr.word)
                curr.word = None

            board[r][c] = "#"
            for dr, dc in self.DIRS:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < m
                    and 0 <= nc < n
                    and board[nr][nc] in curr.children
                ):
                    dfs(nr, nc, curr)

            board[r][c] = char

            if not curr.children:
                del parent.children[char]

        root = TrieNode()

        for word in words:
            curr = root
            for char in word:
                if char not in curr.children:
                    curr.children[char] = TrieNode()
                curr = curr.children[char]
            curr.word = word

        for r in range(m):
            for c in range(n):
                if board[r][c] in root.children:
                    dfs(r, c, root)
        
        return res