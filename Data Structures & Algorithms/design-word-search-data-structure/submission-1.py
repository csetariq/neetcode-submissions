class TrieNode:
    def __init__(self):
        self.children = {}
        self.end_of_word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for char in word:
            if char not in curr.children:
                curr.children[char] = TrieNode()
            curr = curr.children[char]
        curr.end_of_word = True

    def search(self, word: str) -> bool:
        def dfs(i, node):
            if node.end_of_word and i == len(word):
                return True
            
            if i >= len(word):
                return False

            char = word[i]
            if char == ".":
                if any(dfs(i + 1, next_node) for next_node in node.children.values()):
                    return True
                else:
                    return False
            else:
                if char not in node.children:
                    return False
                return dfs(i + 1, node.children[char])

        return dfs(0, self.root)
