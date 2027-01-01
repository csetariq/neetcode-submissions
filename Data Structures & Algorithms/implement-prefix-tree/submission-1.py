class TrieNode:
    __slots__ = ("children", "end_of_word")

    def __init__(self):
        self.children = {}
        self.end_of_word = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        for char in word:
            if char not in curr.children:
                curr.children[char] = TrieNode()
            curr = curr.children[char]
        curr.end_of_word = True
    
    def _prefix(self, word: str) -> TrieNode | None:
        curr = self.root
        for char in word:
            if char not in curr.children:
                return None
            curr = curr.children[char]
        return curr

    def search(self, word: str) -> bool:
        prefixNode = self._prefix(word)

        return prefixNode.end_of_word if prefixNode else False

    def startsWith(self, prefix: str) -> bool:
        return self._prefix(prefix) != None