class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None
    
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()

        for word in words:
            curr = root
            for ch in word:
                if ch not in curr.children:
                    curr.children[ch] = TrieNode()
                curr = curr.children[ch]
            
            curr.word = word
        
        sol = []
        def dfs(i, j, curr):
            if i < 0 or i == len(board) or j < 0 or j == len(board[0]) or (i, j) in visited or board[i][j] not in curr.children:
                return

            visited.add((i, j))
            if curr.children[board[i][j]].word:
                sol.append(curr.children[board[i][j]].word)
                curr.children[board[i][j]].word = None
                
            dfs(i + 1, j, curr.children[board[i][j]])
            dfs(i - 1, j, curr.children[board[i][j]])
            dfs(i, j + 1, curr.children[board[i][j]])
            dfs(i, j - 1, curr.children[board[i][j]])
            
            visited.discard((i, j))
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                visited = set()
                dfs(i, j, root)
        
        return sol

        