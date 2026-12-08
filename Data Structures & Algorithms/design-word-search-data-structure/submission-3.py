class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]

        curr.end = True

    def search(self, word: str) -> bool:
        curr = self.root

        def dfs(curr,i):
            if i == len(word):
                return curr.end
            if word[i] != '.':
                if word[i] not in curr.children:
                    return False
                return dfs(curr.children[word[i]], i + 1)
            else:
                for child in curr.children.values():
                    if dfs(child, i + 1):
                        return True

            return False

        return dfs(curr,0)


