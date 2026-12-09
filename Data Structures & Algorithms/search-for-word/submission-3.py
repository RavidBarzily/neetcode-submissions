class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        def dfs(i, j, k):
            if i < 0 or i == len(board) or j < 0 or j == len(board[0]) or board[i][j] != word[k] or (i, j) in visited:
                return False

            if k + 1 == len(word):
                return True

            visited.add((i, j))

            if not (dfs(i + 1, j, k + 1) or dfs(i - 1, j, k + 1) or dfs(i, j + 1, k + 1) or dfs(i, j - 1, k + 1)):
                visited.discard((i, j))
                return False
            
            return True
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                visited = set()
                if dfs(i, j, 0):
                    return True
        
        return False
