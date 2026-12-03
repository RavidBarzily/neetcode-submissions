class TrieNode:
    def __init__(self):
        self.children = {}  
        self.end = False   

    def insert(root, word):
        cur = root                      
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()                
            cur = cur.children[ch]

        cur.end = True

    def has_prefix(root, prefix):
        cur = root           
        for ch in prefix:
            if ch not in cur.children:
                return False            
            cur = cur.children[ch]
            
        return True                      

    def search(root, word):
        cur = root                     
        for ch in word:
            if ch not in cur.children:
                return False
            cur = cur.children[ch]

        return cur.end
        
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            root.insert(word)

        sol = list()
        def dfs(i,j, word,curr):
            if (i,j) in visited or i < 0 or i == len(board) or j < 0 or j == len(board[0]):
                return

            visited.add((i,j))
            word += board[i][j]
        
            if board[i][j] not in curr.children:
                visited.remove((i,j))
                return 

            elif board[i][j] in curr.children and curr.children[board[i][j]].end and word not in sol:
                sol.append(word)

            curr = curr.children[board[i][j]]
            dfs(i + 1,j, word,curr)
            dfs(i - 1,j, word,curr)
            dfs(i,j + 1, word,curr)
            dfs(i,j - 1, word,curr)

            visited.remove((i,j))

        for i in range(len(board)):
            visited = set()
            for j in (range(len(board[0]))):
                dfs(i,j,"",root)
    
        return sol