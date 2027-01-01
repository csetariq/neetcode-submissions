class Solution:
    ALPHABET = "abcdefghijklmnopqrstuvwxyz"
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordSet = set(wordList)

        level = 1
        q = deque([beginWord])
        while q:
            for _ in range(len(q)):
                currWord = q.popleft()

                for i in range(len(currWord)):
                    for c in self.ALPHABET:
                        if c != currWord[i]:
                            nextWord = currWord[:i] + c + currWord[i + 1:]
                            if nextWord in wordSet:
                                if nextWord == endWord:
                                    return level + 1
                                q.append(nextWord)
                                wordSet.remove(nextWord)
            
            level += 1
        
        return 0